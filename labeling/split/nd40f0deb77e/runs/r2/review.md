# Split extraction, a trial — The Value, Benefits, and Concerns of Generative AI-Powered Assistance in Writing (nd40f0deb77e)

Four passes run 2026-12-03 05:48 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 53,870 input and 14,827 output tokens, about $0.29. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Argumentative essay writing | Writing a 200-250 word argumentative essay based on a provided statement within 45 minutes. | U.S. workers on Prolific whose primary language is English | p. 3 ✓ “Argumentative essay writing: Participants were provided with a statement, and they were asked to write an essay to discuss the argument in the statement.” |
| T2 | Creative story writing | Writing a 200-250 word creative story based on a provided prompt within 45 minutes. | U.S. workers on Prolific whose primary language is English | p. 3 ✓ “Creative story writing: Participants were given a prompt, and they were asked to write a story that includes the prompt.” |
| T3 | Pooled writing tasks | Pooled over t1, t2. | U.S. workers on Prolific whose primary language is English | p. 6 ✓ “when we do not differentiate the assigned type of writing jobs (i.e., argumentative essay writing and creative story writing).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_concurrent | Independent | Complete the writing job independently without any assistance from ChatGPT. | Crowd workers |  |  | p. 3 ✓ “Independent writing (Independent): In this writing mode, participants needed to complete the writing job independently without any assistance from ChatGPT.” |
| T1 | T1, T2, T3 |  |  | Human-Primary | Participants take the primary responsibility for writing the article, while ChatGPT is provided to assist in editing and polishing written content. | Crowd workers | 183 | p. 6 ✓ “183 were allocated to the “independent vs. human-primary” treatment” | p. 3 ✓ “Writing with editing assistance from ChatGPT (Human-Primary): In this writing mode, participants were asked to take the primary responsibility for writing the article, while ChatGPT would be provided to assist them in editing and polishing their written content.” |
| T2 | T1, T2, T3 |  |  | AI-Primary | ChatGPT takes the primary responsibility for writing the initial version of the article, and participants provide feedback to steer refinement. | Crowd workers | 196 | p. 6 ✓ “the remaining 196 were placed in the “independent vs. AI-Primary” treatment” | p. 4 ✓ “Collaborative writing with ChatGPT ( AI-Primary): In this writing mode, ChatGPT would take the primary responsibility for writing the initial version of the article.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_wtp | Value of AI assistance | $ | up | behaviour |  | other | worker | Inferred from participants' forced binary choices between job offers at varying wage premiums. | p. 5 ✓ “We measure the value of AI assistance to participants following the econometric methods for estimating “willingness to pay/accept” [30, 32, 40], that is, the maximum amount participants would be willing to pay to acquire different kinds of AI assistance” |
| o_cog | Cognitive load | 1-5 scale | down | subjective |  | secondary_outcome | worker | Average of self-reported levels on a 1 to 5 scale in the exit survey. | p. 5 ✓ “The NASA Task Load Index (NASA TLX) [21] was used to measure the cognitive load that participants experienced during the writing task, including their mental demand, time pressure, amount of effort taken, and frustration level.” |
| o_sat | Satisfaction | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Satisfaction): “I am satisfied with the writing process. ”” |
| o_enj | Enjoyment | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Enjoyment): “I enjoy the writing process. ”” |
| o_ease | Ease | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Ease): “I find it easy to complete the writing process. ”” |
| o_exp | Ability of self-expression | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Ability of self-expression) : “I was able to express my creative goals during the writing process. ”” |
| o_qual | Quality | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Quality): “I am satisfied with the quality of the final article. ”” |
| o_own | Ownership | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Ownership): “I feel ownership over the final article. ”” |
| o_pride | Pride | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Pride): “I’m proud of the final article. ”” |
| o_uniq | Uniqueness | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Uniqueness): “The article I submitted feels unique. ”” |
| o_conf_arg | Change of confidence in argument writing | 1-5 scale difference | up | subjective |  | secondary_outcome | worker | Difference in self-reported confidence on a 5-point scale post-task compared to pre-task. | p. 9 ✓ “change in the confidence of an average participant in writing (a) argumentative essays” |
| o_conf_cre | Change of confidence in creative writing | 1-5 scale difference | up | subjective |  | secondary_outcome | worker | Difference in self-reported confidence on a 5-point scale post-task compared to pre-task. | p. 10 ✓ “confidence boost in completing future creative writing ( adjusted-𝑝 = 0.016) and other writing tasks” |
| o_conf_oth | Change of confidence in other writing | 1-5 scale difference | up | subjective |  | secondary_outcome | worker | Pooled average of confidence increase across four other writing tasks. | p. 10 ✓ “calculated the pooled average of the confidence increase observed across the four types of writing tasks other than argumentative essay writing and creative story writing (i.e., emails/letters, product/book reviews, business reports/proposals, blogs).” |
| o_acc_dec | Accountability: Deceptive content | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Deceptive content): “I’m willing to take the responsibility if my article is criticized for containing deceptive content (e.g., misinformation). ”” |
| o_acc_pla | Accountability: Plagiarism | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Plagiarism): “I’m willing to take the responsibility if my article is criticized for containing content that is highly similar to someone else’s writing. ”” |
| o_acc_pri | Accountability: Privacy invasion | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Privacy invasion): “I’m willing to take the responsibility if my article is criticized for containing content that invades someone else’s privacy. ”” |
| o_acc_dis | Accountability: Discrimination | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale. | p. 5 ✓ “(Discrimination): “I’m willing to take the responsibility if my article is criticized as exhibiting bias and discrimination. ”” |
| o_time | Completion time | minutes | down | performance | duration | productivity_time | worker | Measured in minutes taken to complete the writing task. | p. 11 ✓ “amount of time it took for participants to complete the main writing task in our study” |
| o_gram | Grammar and spelling | count | down | performance | error_count | productivity_quality | output | Number of grammar and spelling mistakes per article identified by LanguageTool. | p. 11 ✓ “utilized LanguageTool, an open-sourced grammar, style, and spell checker, to conduct a grammar and spelling error analysis on the final articles” |
| o_coh | Content coherence | score | up | performance | rating | productivity_quality | output | Semantic similarity between highly-scored words within each topic based on word co-occurrence probabilities. | p. 11 ✓ “compute the “coherence score” of an article, following previous work [39], we first used Latent Dirichlet Allocation (LDA) [6]—a common topic modelling algorithm—to identify latent topics” |
| o_div_rc | Diversity: Remote clique score | score | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Average mean cosine distance of vector embeddings of an article to other articles. | p. 12 ✓ “remote clique score is computed as the average mean distance of an article to other articles in the set” |
| o_div_cd | Diversity: Chamfer distance score | score | up | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Average minimum cosine distance of vector embeddings of an article to other articles. | p. 12 ✓ “Chamfer distance score is defined as the average minimum distance of an article to other articles in the set.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_wtp_pooled_hp | T3 | T1 vs C | o_wtp | full sample |  | ai_vs_no_ai |  | Figure 1, Table 1 | In Pooled writing tasks, Human-Primary versus Independent on Value of AI assistance | p. 6 ✓ “Figure 1a displays the fitted Probit regression models for predicting the likelihood of participants preferring a writing mode with AI assistance over the independent writing mode” |
| e_wtp_pooled_ai | T3 | T2 vs C | o_wtp | full sample |  | ai_vs_no_ai |  | Figure 1, Table 1 | In Pooled writing tasks, AI-Primary versus Independent on Value of AI assistance | p. 6 ✓ “Figure 1a displays the fitted Probit regression models for predicting the likelihood of participants preferring a writing mode with AI assistance over the independent writing mode” |
| e_wtp_t1_hp_full | T1 | T1 vs C | o_wtp | full sample |  | ai_vs_no_ai |  | Figure 1, Table 1 | In Argumentative essay writing, Human-Primary versus Independent on Value of AI assistance | p. 7 ✓ “Figure 1b and Figure 1c show the values that participants attributed to AI assistance when tasked with writing an argumentative essay or a creative story, respectively.” |
| e_wtp_t1_ai_full | T1 | T2 vs C | o_wtp | full sample |  | ai_vs_no_ai |  | Figure 1, Table 1 | In Argumentative essay writing, AI-Primary versus Independent on Value of AI assistance | p. 7 ✓ “Figure 1b and Figure 1c show the values that participants attributed to AI assistance when tasked with writing an argumentative essay or a creative story, respectively.” |
| e_wtp_t1_hp_lc | T1 | T1 vs C | o_wtp | Low writing confidence |  | ai_vs_no_ai |  | Figure 2, Table 1 | In Argumentative essay writing, Human-Primary versus Independent on Value of AI assistance, for Low writing confidence | p. 7 ✓ “Figures 2a and 2b compare the average estimates of the AI assistance’s value between participants with high and low confidence in completing the assigned type of writing tasks” |
| e_wtp_t1_ai_lc | T1 | T2 vs C | o_wtp | Low writing confidence |  | ai_vs_no_ai |  | Figure 2, Table 1 | In Argumentative essay writing, AI-Primary versus Independent on Value of AI assistance, for Low writing confidence | p. 7 ✓ “Figures 2a and 2b compare the average estimates of the AI assistance’s value between participants with high and low confidence in completing the assigned type of writing tasks” |
| e_wtp_t1_hp_hc | T1 | T1 vs C | o_wtp | High writing confidence |  | ai_vs_no_ai |  | Figure 2, Table 1 | In Argumentative essay writing, Human-Primary versus Independent on Value of AI assistance, for High writing confidence | p. 7 ✓ “Figures 2a and 2b compare the average estimates of the AI assistance’s value between participants with high and low confidence in completing the assigned type of writing tasks” |
| e_wtp_t1_ai_hc | T1 | T2 vs C | o_wtp | High writing confidence |  | ai_vs_no_ai |  | Figure 2, Table 1 | In Argumentative essay writing, AI-Primary versus Independent on Value of AI assistance, for High writing confidence | p. 7 ✓ “Figures 2a and 2b compare the average estimates of the AI assistance’s value between participants with high and low confidence in completing the assigned type of writing tasks” |
| e_wtp_t1_hp_lf | T1 | T1 vs C | o_wtp | Low familiarity with ChatGPT |  | ai_vs_no_ai |  | Figure 3, Table 1 | In Argumentative essay writing, Human-Primary versus Independent on Value of AI assistance, for Low familiarity with ChatGPT | p. 7 ✓ “The average estimated values of different types of AI assistance for people who have high or low level of familiarity with ChatGPT are presented in Figure 3.” |
| e_wtp_t1_ai_lf | T1 | T2 vs C | o_wtp | Low familiarity with ChatGPT |  | ai_vs_no_ai |  | Figure 3, Table 1 | In Argumentative essay writing, AI-Primary versus Independent on Value of AI assistance, for Low familiarity with ChatGPT | p. 7 ✓ “The average estimated values of different types of AI assistance for people who have high or low level of familiarity with ChatGPT are presented in Figure 3.” |
| e_wtp_t1_hp_hf | T1 | T1 vs C | o_wtp | High familiarity with ChatGPT |  | ai_vs_no_ai |  | Figure 3, Table 1 | In Argumentative essay writing, Human-Primary versus Independent on Value of AI assistance, for High familiarity with ChatGPT | p. 7 ✓ “The average estimated values of different types of AI assistance for people who have high or low level of familiarity with ChatGPT are presented in Figure 3.” |
| e_wtp_t1_ai_hf | T1 | T2 vs C | o_wtp | High familiarity with ChatGPT |  | ai_vs_no_ai |  | Figure 3, Table 1 | In Argumentative essay writing, AI-Primary versus Independent on Value of AI assistance, for High familiarity with ChatGPT | p. 7 ✓ “The average estimated values of different types of AI assistance for people who have high or low level of familiarity with ChatGPT are presented in Figure 3.” |
| e_wtp_t2_hp_full | T2 | T1 vs C | o_wtp | full sample |  | ai_vs_no_ai |  | Figure 1, Table 1 | In Creative story writing, Human-Primary versus Independent on Value of AI assistance | p. 7 ✓ “Figure 1b and Figure 1c show the values that participants attributed to AI assistance when tasked with writing an argumentative essay or a creative story, respectively.” |
| e_wtp_t2_ai_full | T2 | T2 vs C | o_wtp | full sample |  | ai_vs_no_ai |  | Figure 1, Table 1 | In Creative story writing, AI-Primary versus Independent on Value of AI assistance | p. 7 ✓ “Figure 1b and Figure 1c show the values that participants attributed to AI assistance when tasked with writing an argumentative essay or a creative story, respectively.” |
| e_wtp_t2_hp_lc | T2 | T1 vs C | o_wtp | Low writing confidence |  | ai_vs_no_ai |  | Figure 2, Table 1 | In Creative story writing, Human-Primary versus Independent on Value of AI assistance, for Low writing confidence | p. 7 ✓ “Figures 2a and 2b compare the average estimates of the AI assistance’s value between participants with high and low confidence in completing the assigned type of writing tasks” |
| e_wtp_t2_ai_lc | T2 | T2 vs C | o_wtp | Low writing confidence |  | ai_vs_no_ai |  | Figure 2, Table 1 | In Creative story writing, AI-Primary versus Independent on Value of AI assistance, for Low writing confidence | p. 7 ✓ “Figures 2a and 2b compare the average estimates of the AI assistance’s value between participants with high and low confidence in completing the assigned type of writing tasks” |
| e_wtp_t2_hp_hc | T2 | T1 vs C | o_wtp | High writing confidence |  | ai_vs_no_ai |  | Figure 2, Table 1 | In Creative story writing, Human-Primary versus Independent on Value of AI assistance, for High writing confidence | p. 7 ✓ “Figures 2a and 2b compare the average estimates of the AI assistance’s value between participants with high and low confidence in completing the assigned type of writing tasks” |
| e_wtp_t2_ai_hc | T2 | T2 vs C | o_wtp | High writing confidence |  | ai_vs_no_ai |  | Figure 2, Table 1 | In Creative story writing, AI-Primary versus Independent on Value of AI assistance, for High writing confidence | p. 7 ✓ “Figures 2a and 2b compare the average estimates of the AI assistance’s value between participants with high and low confidence in completing the assigned type of writing tasks” |
| e_wtp_t2_hp_lf | T2 | T1 vs C | o_wtp | Low familiarity with ChatGPT |  | ai_vs_no_ai |  | Figure 3, Table 1 | In Creative story writing, Human-Primary versus Independent on Value of AI assistance, for Low familiarity with ChatGPT | p. 7 ✓ “The average estimated values of different types of AI assistance for people who have high or low level of familiarity with ChatGPT are presented in Figure 3.” |
| e_wtp_t2_ai_lf | T2 | T2 vs C | o_wtp | Low familiarity with ChatGPT |  | ai_vs_no_ai |  | Figure 3, Table 1 | In Creative story writing, AI-Primary versus Independent on Value of AI assistance, for Low familiarity with ChatGPT | p. 7 ✓ “The average estimated values of different types of AI assistance for people who have high or low level of familiarity with ChatGPT are presented in Figure 3.” |
| e_wtp_t2_hp_hf | T2 | T1 vs C | o_wtp | High familiarity with ChatGPT |  | ai_vs_no_ai |  | Figure 3, Table 1 | In Creative story writing, Human-Primary versus Independent on Value of AI assistance, for High familiarity with ChatGPT | p. 7 ✓ “The average estimated values of different types of AI assistance for people who have high or low level of familiarity with ChatGPT are presented in Figure 3.” |
| e_wtp_t2_ai_hf | T2 | T2 vs C | o_wtp | High familiarity with ChatGPT |  | ai_vs_no_ai |  | Figure 3, Table 1 | In Creative story writing, AI-Primary versus Independent on Value of AI assistance, for High familiarity with ChatGPT | p. 7 ✓ “The average estimated values of different types of AI assistance for people who have high or low level of familiarity with ChatGPT are presented in Figure 3.” |
| e_t1_hp_cog | T1 | T1 vs C | o_cog | full sample |  | ai_vs_no_ai |  | Table 1, Figure 4, Table A2 | In Argumentative essay writing, Human-Primary versus Independent on Cognitive load | p. 8 ✓ “Figure 4 illustrates the predicted cognitive load for a worker with average characteristics across various writing modes, when tasked with writing an argumentative essay or a creative story.” |
| e_t1_ai_cog | T1 | T2 vs C | o_cog | full sample |  | ai_vs_no_ai |  | Table 1, Figure 4, Table A2 | In Argumentative essay writing, AI-Primary versus Independent on Cognitive load | p. 8 ✓ “Figure 4 illustrates the predicted cognitive load for a worker with average characteristics across various writing modes, when tasked with writing an argumentative essay or a creative story.” |
| e_t2_hp_cog | T2 | T1 vs C | o_cog | full sample |  | ai_vs_no_ai |  | Table 1, Figure 4, Table A4 | In Creative story writing, Human-Primary versus Independent on Cognitive load | p. 8 ✓ “Figure 4 illustrates the predicted cognitive load for a worker with average characteristics across various writing modes, when tasked with writing an argumentative essay or a creative story.” |
| e_t2_ai_cog | T2 | T2 vs C | o_cog | full sample |  | ai_vs_no_ai |  | Table 1, Figure 4, Table A4 | In Creative story writing, AI-Primary versus Independent on Cognitive load | p. 8 ✓ “Figure 4 illustrates the predicted cognitive load for a worker with average characteristics across various writing modes, when tasked with writing an argumentative essay or a creative story.” |
| e_t1_hp_sat | T1 | T1 vs C | o_sat | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A2 | In Argumentative essay writing, Human-Primary versus Independent on Satisfaction | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t1_ai_sat | T1 | T2 vs C | o_sat | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A2 | In Argumentative essay writing, AI-Primary versus Independent on Satisfaction | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t2_hp_sat | T2 | T1 vs C | o_sat | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A4 | In Creative story writing, Human-Primary versus Independent on Satisfaction | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t2_ai_sat | T2 | T2 vs C | o_sat | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A4 | In Creative story writing, AI-Primary versus Independent on Satisfaction | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t1_hp_enj | T1 | T1 vs C | o_enj | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A2 | In Argumentative essay writing, Human-Primary versus Independent on Enjoyment | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t1_ai_enj | T1 | T2 vs C | o_enj | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A2 | In Argumentative essay writing, AI-Primary versus Independent on Enjoyment | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t2_hp_enj | T2 | T1 vs C | o_enj | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A4 | In Creative story writing, Human-Primary versus Independent on Enjoyment | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t2_ai_enj | T2 | T2 vs C | o_enj | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A4 | In Creative story writing, AI-Primary versus Independent on Enjoyment | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t1_hp_ease | T1 | T1 vs C | o_ease | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A2 | In Argumentative essay writing, Human-Primary versus Independent on Ease | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t1_ai_ease | T1 | T2 vs C | o_ease | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A2 | In Argumentative essay writing, AI-Primary versus Independent on Ease | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t2_hp_ease | T2 | T1 vs C | o_ease | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A4 | In Creative story writing, Human-Primary versus Independent on Ease | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t2_ai_ease | T2 | T2 vs C | o_ease | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A4 | In Creative story writing, AI-Primary versus Independent on Ease | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t1_hp_exp | T1 | T1 vs C | o_exp | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A2 | In Argumentative essay writing, Human-Primary versus Independent on Ability of self-expression | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t1_ai_exp | T1 | T2 vs C | o_exp | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A2 | In Argumentative essay writing, AI-Primary versus Independent on Ability of self-expression | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t2_hp_exp | T2 | T1 vs C | o_exp | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A4 | In Creative story writing, Human-Primary versus Independent on Ability of self-expression | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t2_ai_exp | T2 | T2 vs C | o_exp | full sample |  | ai_vs_no_ai |  | Table 1, Figure 5, Table A4 | In Creative story writing, AI-Primary versus Independent on Ability of self-expression | p. 8 ✓ “In Figure 5, we compared participants’ perceptions on four aspects of the writing processes—their satisfaction with the writing processes” |
| e_t1_hp_qual | T1 | T1 vs C | o_qual | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A2 | In Argumentative essay writing, Human-Primary versus Independent on Quality | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t1_ai_qual | T1 | T2 vs C | o_qual | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A2 | In Argumentative essay writing, AI-Primary versus Independent on Quality | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t2_hp_qual | T2 | T1 vs C | o_qual | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A4 | In Creative story writing, Human-Primary versus Independent on Quality | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t2_ai_qual | T2 | T2 vs C | o_qual | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A4 | In Creative story writing, AI-Primary versus Independent on Quality | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t1_hp_own | T1 | T1 vs C | o_own | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A2 | In Argumentative essay writing, Human-Primary versus Independent on Ownership | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t1_ai_own | T1 | T2 vs C | o_own | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A2 | In Argumentative essay writing, AI-Primary versus Independent on Ownership | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t2_hp_own | T2 | T1 vs C | o_own | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A4 | In Creative story writing, Human-Primary versus Independent on Ownership | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t2_ai_own | T2 | T2 vs C | o_own | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A4 | In Creative story writing, AI-Primary versus Independent on Ownership | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t1_hp_pride | T1 | T1 vs C | o_pride | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A2 | In Argumentative essay writing, Human-Primary versus Independent on Pride | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t1_ai_pride | T1 | T2 vs C | o_pride | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A2 | In Argumentative essay writing, AI-Primary versus Independent on Pride | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t2_hp_pride | T2 | T1 vs C | o_pride | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A4 | In Creative story writing, Human-Primary versus Independent on Pride | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t2_ai_pride | T2 | T2 vs C | o_pride | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A4 | In Creative story writing, AI-Primary versus Independent on Pride | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t1_hp_uniq | T1 | T1 vs C | o_uniq | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A2 | In Argumentative essay writing, Human-Primary versus Independent on Uniqueness | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t1_ai_uniq | T1 | T2 vs C | o_uniq | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A2 | In Argumentative essay writing, AI-Primary versus Independent on Uniqueness | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t2_hp_uniq | T2 | T1 vs C | o_uniq | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A4 | In Creative story writing, Human-Primary versus Independent on Uniqueness | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t2_ai_uniq | T2 | T2 vs C | o_uniq | full sample |  | ai_vs_no_ai |  | Table 1, Figure 6, Table A4 | In Creative story writing, AI-Primary versus Independent on Uniqueness | p. 9 ✓ “Figure 6 compares participants’ perceptions of four aspects of the final writing outcome” |
| e_t1_hp_conf_arg | T1 | T1 vs C | o_conf_arg | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A3 | In Argumentative essay writing, Human-Primary versus Independent on Change of confidence in argument writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t1_ai_conf_arg | T1 | T2 vs C | o_conf_arg | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A3 | In Argumentative essay writing, AI-Primary versus Independent on Change of confidence in argument writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t2_hp_conf_arg | T2 | T1 vs C | o_conf_arg | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A5 | In Creative story writing, Human-Primary versus Independent on Change of confidence in argument writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t2_ai_conf_arg | T2 | T2 vs C | o_conf_arg | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A5 | In Creative story writing, AI-Primary versus Independent on Change of confidence in argument writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t1_hp_conf_cre | T1 | T1 vs C | o_conf_cre | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A3 | In Argumentative essay writing, Human-Primary versus Independent on Change of confidence in creative writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t1_ai_conf_cre | T1 | T2 vs C | o_conf_cre | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A3 | In Argumentative essay writing, AI-Primary versus Independent on Change of confidence in creative writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t2_hp_conf_cre | T2 | T1 vs C | o_conf_cre | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A5 | In Creative story writing, Human-Primary versus Independent on Change of confidence in creative writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t2_ai_conf_cre | T2 | T2 vs C | o_conf_cre | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A5 | In Creative story writing, AI-Primary versus Independent on Change of confidence in creative writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t1_hp_conf_oth | T1 | T1 vs C | o_conf_oth | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A3 | In Argumentative essay writing, Human-Primary versus Independent on Change of confidence in other writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t1_ai_conf_oth | T1 | T2 vs C | o_conf_oth | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A3 | In Argumentative essay writing, AI-Primary versus Independent on Change of confidence in other writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t2_hp_conf_oth | T2 | T1 vs C | o_conf_oth | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A5 | In Creative story writing, Human-Primary versus Independent on Change of confidence in other writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t2_ai_conf_oth | T2 | T2 vs C | o_conf_oth | full sample |  | ai_vs_no_ai |  | Table 1, Figure 7, Table A5 | In Creative story writing, AI-Primary versus Independent on Change of confidence in other writing | p. 9 ✓ “Figures 7a–7c compare participants’ confidence boost in completing future argumentative essay writing, creative story writing, and the other four types of writing tasks” |
| e_t1_hp_acc_dec | T1 | T1 vs C | o_acc_dec | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A3 | In Argumentative essay writing, Human-Primary versus Independent on Accountability: Deceptive content | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t1_ai_acc_dec | T1 | T2 vs C | o_acc_dec | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A3 | In Argumentative essay writing, AI-Primary versus Independent on Accountability: Deceptive content | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t2_hp_acc_dec | T2 | T1 vs C | o_acc_dec | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A5 | In Creative story writing, Human-Primary versus Independent on Accountability: Deceptive content | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t2_ai_acc_dec | T2 | T2 vs C | o_acc_dec | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A5 | In Creative story writing, AI-Primary versus Independent on Accountability: Deceptive content | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t1_hp_acc_pla | T1 | T1 vs C | o_acc_pla | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A3 | In Argumentative essay writing, Human-Primary versus Independent on Accountability: Plagiarism | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t1_ai_acc_pla | T1 | T2 vs C | o_acc_pla | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A3 | In Argumentative essay writing, AI-Primary versus Independent on Accountability: Plagiarism | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t2_hp_acc_pla | T2 | T1 vs C | o_acc_pla | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A5 | In Creative story writing, Human-Primary versus Independent on Accountability: Plagiarism | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t2_ai_acc_pla | T2 | T2 vs C | o_acc_pla | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A5 | In Creative story writing, AI-Primary versus Independent on Accountability: Plagiarism | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t1_hp_acc_pri | T1 | T1 vs C | o_acc_pri | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A3 | In Argumentative essay writing, Human-Primary versus Independent on Accountability: Privacy invasion | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t1_ai_acc_pri | T1 | T2 vs C | o_acc_pri | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A3 | In Argumentative essay writing, AI-Primary versus Independent on Accountability: Privacy invasion | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t2_hp_acc_pri | T2 | T1 vs C | o_acc_pri | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A5 | In Creative story writing, Human-Primary versus Independent on Accountability: Privacy invasion | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t2_ai_acc_pri | T2 | T2 vs C | o_acc_pri | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A5 | In Creative story writing, AI-Primary versus Independent on Accountability: Privacy invasion | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t1_hp_acc_dis | T1 | T1 vs C | o_acc_dis | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A3 | In Argumentative essay writing, Human-Primary versus Independent on Accountability: Discrimination | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t1_ai_acc_dis | T1 | T2 vs C | o_acc_dis | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A3 | In Argumentative essay writing, AI-Primary versus Independent on Accountability: Discrimination | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t2_hp_acc_dis | T2 | T1 vs C | o_acc_dis | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A5 | In Creative story writing, Human-Primary versus Independent on Accountability: Discrimination | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t2_ai_acc_dis | T2 | T2 vs C | o_acc_dis | full sample |  | ai_vs_no_ai |  | Table 1, Figure 8, Table A5 | In Creative story writing, AI-Primary versus Independent on Accountability: Discrimination | p. 10 ✓ “Figure 8 compares the willingness to assume responsibility for these issues across participants in the three writing modes.” |
| e_t1_hp_time | T1 | T1 vs C | o_time | full sample |  | ai_vs_no_ai |  | Table 1, Figure 9, Table A3 | In Argumentative essay writing, Human-Primary versus Independent on Completion time | p. 11 ✓ “Figure 9: Comparing the predicted time taken by participants to complete the two types of writing tasks” |
| e_t1_ai_time | T1 | T2 vs C | o_time | full sample |  | ai_vs_no_ai |  | Table 1, Figure 9, Table A3 | In Argumentative essay writing, AI-Primary versus Independent on Completion time | p. 11 ✓ “Figure 9: Comparing the predicted time taken by participants to complete the two types of writing tasks” |
| e_t2_hp_time | T2 | T1 vs C | o_time | full sample |  | ai_vs_no_ai |  | Table 1, Figure 9, Table A5 | In Creative story writing, Human-Primary versus Independent on Completion time | p. 11 ✓ “Figure 9: Comparing the predicted time taken by participants to complete the two types of writing tasks” |
| e_t2_ai_time | T2 | T2 vs C | o_time | full sample |  | ai_vs_no_ai |  | Table 1, Figure 9, Table A5 | In Creative story writing, AI-Primary versus Independent on Completion time | p. 11 ✓ “Figure 9: Comparing the predicted time taken by participants to complete the two types of writing tasks” |
| e_t1_hp_gram | T1 | T1 vs C | o_gram | full sample |  | ai_vs_no_ai |  | Table 1, Figure 10, Table A3 | In Argumentative essay writing, Human-Primary versus Independent on Grammar and spelling | p. 11 ✓ “Figure 10a compares the predicted average number of grammar and spelling mistakes per article when participants completed argumentative essay or creative story writing tasks” |
| e_t1_ai_gram | T1 | T2 vs C | o_gram | full sample |  | ai_vs_no_ai |  | Table 1, Figure 10, Table A3 | In Argumentative essay writing, AI-Primary versus Independent on Grammar and spelling | p. 11 ✓ “Figure 10a compares the predicted average number of grammar and spelling mistakes per article when participants completed argumentative essay or creative story writing tasks” |
| e_t2_hp_gram | T2 | T1 vs C | o_gram | full sample |  | ai_vs_no_ai |  | Table 1, Figure 10, Table A5 | In Creative story writing, Human-Primary versus Independent on Grammar and spelling | p. 11 ✓ “Figure 10a compares the predicted average number of grammar and spelling mistakes per article when participants completed argumentative essay or creative story writing tasks” |
| e_t2_ai_gram | T2 | T2 vs C | o_gram | full sample |  | ai_vs_no_ai |  | Table 1, Figure 10, Table A5 | In Creative story writing, AI-Primary versus Independent on Grammar and spelling | p. 11 ✓ “Figure 10a compares the predicted average number of grammar and spelling mistakes per article when participants completed argumentative essay or creative story writing tasks” |
| e_t1_hp_coh | T1 | T1 vs C | o_coh | full sample |  | ai_vs_no_ai |  | Table 1, Figure 10, Table A3 | In Argumentative essay writing, Human-Primary versus Independent on Content coherence | p. 11 ✓ “Figure 10b presents the predicted average coherence score of articles that participants produced across the three writing modes.” |
| e_t1_ai_coh | T1 | T2 vs C | o_coh | full sample |  | ai_vs_no_ai |  | Table 1, Figure 10, Table A3 | In Argumentative essay writing, AI-Primary versus Independent on Content coherence | p. 11 ✓ “Figure 10b presents the predicted average coherence score of articles that participants produced across the three writing modes.” |
| e_t2_hp_coh | T2 | T1 vs C | o_coh | full sample |  | ai_vs_no_ai |  | Table 1, Figure 10, Table A5 | In Creative story writing, Human-Primary versus Independent on Content coherence | p. 11 ✓ “Figure 10b presents the predicted average coherence score of articles that participants produced across the three writing modes.” |
| e_t2_ai_coh | T2 | T2 vs C | o_coh | full sample |  | ai_vs_no_ai |  | Table 1, Figure 10, Table A5 | In Creative story writing, AI-Primary versus Independent on Content coherence | p. 11 ✓ “Figure 10b presents the predicted average coherence score of articles that participants produced across the three writing modes.” |
| e_t1_hp_div_rc | T1 | T1 vs C | o_div_rc | full sample |  | ai_vs_no_ai |  | Table 1, Figure 11 | In Argumentative essay writing, Human-Primary versus Independent on Diversity: Remote clique score | p. 12 ✓ “Figure 11 compares the diversity of articles written on the same topics across the three writing modes.” |
| e_t1_ai_div_rc | T1 | T2 vs C | o_div_rc | full sample |  | ai_vs_no_ai |  | Table 1, Figure 11 | In Argumentative essay writing, AI-Primary versus Independent on Diversity: Remote clique score | p. 12 ✓ “Figure 11 compares the diversity of articles written on the same topics across the three writing modes.” |
| e_t2_hp_div_rc | T2 | T1 vs C | o_div_rc | full sample |  | ai_vs_no_ai |  | Table 1, Figure 11 | In Creative story writing, Human-Primary versus Independent on Diversity: Remote clique score | p. 12 ✓ “Figure 11 compares the diversity of articles written on the same topics across the three writing modes.” |
| e_t2_ai_div_rc | T2 | T2 vs C | o_div_rc | full sample |  | ai_vs_no_ai |  | Table 1, Figure 11 | In Creative story writing, AI-Primary versus Independent on Diversity: Remote clique score | p. 12 ✓ “Figure 11 compares the diversity of articles written on the same topics across the three writing modes.” |
| e_t1_hp_div_cd | T1 | T1 vs C | o_div_cd | full sample |  | ai_vs_no_ai |  | Table 1, Figure 11 | In Argumentative essay writing, Human-Primary versus Independent on Diversity: Chamfer distance score | p. 12 ✓ “Figure 11 compares the diversity of articles written on the same topics across the three writing modes.” |
| e_t1_ai_div_cd | T1 | T2 vs C | o_div_cd | full sample |  | ai_vs_no_ai |  | Table 1, Figure 11 | In Argumentative essay writing, AI-Primary versus Independent on Diversity: Chamfer distance score | p. 12 ✓ “Figure 11 compares the diversity of articles written on the same topics across the three writing modes.” |
| e_t2_hp_div_cd | T2 | T1 vs C | o_div_cd | full sample |  | ai_vs_no_ai |  | Table 1, Figure 11 | In Creative story writing, Human-Primary versus Independent on Diversity: Chamfer distance score | p. 12 ✓ “Figure 11 compares the diversity of articles written on the same topics across the three writing modes.” |
| e_t2_ai_div_cd | T2 | T2 vs C | o_div_cd | full sample |  | ai_vs_no_ai |  | Table 1, Figure 11 | In Creative story writing, AI-Primary versus Independent on Diversity: Chamfer distance score | p. 12 ✓ “Figure 11 compares the diversity of articles written on the same topics across the three writing modes.” |
| e_t2_hp_ai_cog | T2 | T1 vs T2 | o_cog | full sample |  | ai_vs_ai |  |  | In Creative story writing, Human-Primary versus AI-Primary on Cognitive load | p. 8 ✓ “those in the “ human-primary” mode who received editing assistance from ChatGPT actually reported the highest level of cognitive load, which was significantly higher than that reported by those in the “AI-primary” writing mode (𝑝 = 0.022).” |
| e_t1_ai_hp_enj | T1 | T2 vs T1 | o_enj | full sample |  | ai_vs_ai |  |  | In Argumentative essay writing, AI-Primary versus Human-Primary on Enjoyment | p. 9 ✓ “participants who received ChatGPT’s content generation assistance in the AI-primary mode reported a significantly lower level of enjoyment during the writing processes compared to those ... who only received editing assistance from ChatGPT” |
| e_t1_ai_hp_exp | T1 | T2 vs T1 | o_exp | full sample |  | ai_vs_ai |  |  | In Argumentative essay writing, AI-Primary versus Human-Primary on Ability of self-expression | p. 9 ✓ “participants who wrote their argumentative essays in the AI-primary mode also reported a significantly lower level of ability to express their creative goals compared to those in the ... human-primary writing modes” |
| e_t1_ai_hp_sat | T1 | T2 vs T1 | o_sat | full sample |  | ai_vs_ai |  |  | In Argumentative essay writing, AI-Primary versus Human-Primary on Satisfaction | p. 9 ✓ “participants in the AI-primary writing mode expressed significantly lower satisfaction with the writing processes than participants in the human-primary writing mode” |
| e_t1_ai_hp_time | T1 | T2 vs T1 | o_time | full sample |  | ai_vs_ai |  |  | In Argumentative essay writing, AI-Primary versus Human-Primary on Completion time | p. 11 ✓ “participants in the AI-primary writing mode took significantly less time to complete the writing compared to ... those in the human-primary writing mode” |
| e_t1_ai_hp_div_rc | T1 | T2 vs T1 | o_div_rc | full sample |  | ai_vs_ai |  |  | In Argumentative essay writing, AI-Primary versus Human-Primary on Diversity: Remote clique score | p. 12 ✓ “diversity of articles generated from theAI-primary writing mode was significantly lower compared to those generated from the independent or human-primary modes” |
| e_t1_ai_hp_div_cd | T1 | T2 vs T1 | o_div_cd | full sample |  | ai_vs_ai |  |  | In Argumentative essay writing, AI-Primary versus Human-Primary on Diversity: Chamfer distance score | p. 12 ✓ “diversity of articles generated from theAI-primary writing mode was significantly lower compared to those generated from the independent or human-primary modes” |
| e_t2_ai_hp_div_rc | T2 | T2 vs T1 | o_div_rc | full sample |  | ai_vs_ai |  |  | In Creative story writing, AI-Primary versus Human-Primary on Diversity: Remote clique score | p. 12 ✓ “diversity of stories produced from the AI-primary writing mode was also significantly lower compared to those produced from ... the human-primary mode” |
| e_t1_ai_hp_pride | T1 | T2 vs T1 | o_pride | full sample |  | ai_vs_ai |  |  | In Argumentative essay writing, AI-Primary versus Human-Primary on Pride | p. 19 ✓ “they expressed a significantly reduced level of pride in the final article relative to ... those who only received editing assistance from ChatGPT” |
| e_t1_ai_hp_uniq | T1 | T2 vs T1 | o_uniq | full sample |  | ai_vs_ai |  |  | In Argumentative essay writing, AI-Primary versus Human-Primary on Uniqueness | p. 19 ✓ “participants in the AI-primary mode reported a noticeable decrease compared to participants who took the independent writing mode ... and those in the human-primary writing mode” |

## b. The exhibits as printed

### Table 1 (p. 13) — A summary of the key findings of this study.

Cells found on the page: 20/20 (table_cells).

| Dependent Variable | Argumentative essay - Human-Primary | Argumentative essay - AI-Primary | Creative story - Human-Primary | Creative story - AI-Primary |
|---|---|---|---|---|
| Value of AI assistance |  |  |  |  |
| All population | $0.17 | $0.45 | $0.06 | $1.24 |
| Low writing confidence | $0.26 | $0.68 | $0.43 | $1.36 |
| High writing confidence | $0.08 | $0.17 | -$0.36 | $1.01 |
| Low familiarity with ChatGPT | $0.27 | $0.80 | -$0.27 | $1.31 |
| High familiarity with ChatGPT | $0.12 | $0.29 | $0.24 | $1.22 |
| Cognitive load NASA Task Load Index | ↓ | ↓ | - | - |
| Perceptions about the writing process |  |  |  |  |
| Satisfaction | - | - | - | - |
| Enjoyment | - | ↓ | - | - |
| Ease | - | - | - | - |
| Ability of self-expression | - | ↓ | - | - |
| Perceptions about the final outcome |  |  |  |  |
| Quality | - | - | - | - |
| Ownership | - | ↓ | - | ↓ |
| Pride | - | ↓ | - | - |
| Uniqueness | - | ↓ | - | - |
| Change of confidence |  |  |  |  |
| Argument writing | ↑ | - | - | ↑ |
| Creative writing | ↑ | ↑ | - | - |
| Other writing | ↑ | ↑ | - | ↑ |
| Perceptions of accountability |  |  |  |  |
| Deceptive content | - | ↓ | - | ↓ |
| Plagiarism | - | - | - | - |
| Privacy invasion | - | ↓ | - | - |
| Discrimination | - | ↓ | - | - |
| Writing performance |  |  |  |  |
| Completion time | - | ↓ | - | - |
| Grammar and spelling | ↓ | ↓ | ↓ | ↓ |
| Content coherence | - | - | - | - |
| Diversity: Remote clique score | - | ↓ | - | ↓ |
| Diversity: Chamfer distance score | - | ↓ | - | ↓ |

*Notes:* A summary of the key findings of this study. In the “Value of AI assistance” row, the average value different subsets of people attach to AI assistance is reported. In other rows, we compare the dependent variables measured in both the human-primary and AI-primary modes with those obtained in the independent mode. The symbols ↓ and ↑ indicate significantly lower and higher values, respectively, in comparison to the independent mode. − denotes no statistical significance was detected. ↓ (↑) denotes desirable changes while ↓ (↑) denotes undesirable changes.

### Table A1 (p. 21) — Details of the demographic backgrounds of our study participants.

Cells found on the page: 49/49 (table_cells).

| Demographics | independent vs. AI-Primary (N = 196) | independent vs. human-primary (N = 183) |
|---|---|---|
| Gender |  |  |
| Male | 52.0% | 56.3% |
| Female | 45.9% | 41.5% |
| Others or prefer not to say | 2.1% | 2.2% |
| Age |  |  |
| Below 35 | 38.3% | 31.7% |
| 35–44 | 33.7% | 32.2% |
| 45 or above | 28.0% | 36.1% |
| Race |  |  |
| White | 74.5% | 78.6% |
| Black | 12.2% | 6.6% |
| Hispanic | 4.1% | 4.4% |
| Others | 9.2% | 10.4% |
| Education |  |  |
| High school or lower | 16.3% | 20.2% |
| Some college | 28.0% | 23.5% |
| Bachelor degree | 38.3% | 40.4% |
| Graduate school or higher | 17.4% | 15.9% |
| Average writing confidence (Pre-task) |  |  |
| Argumentative essay | 3.14 | 3.28 |
| Creative story | 3.32 | 3.46 |
| Other writing tasks | 3.21 | 3.32 |
| ChatGPT usage frequency |  |  |
| Never | 29.1% | 27.9% |
| Rarely | 35.7% | 38.3% |
| Occasionally | 20.4% | 22.4% |
| Frequently | 11.7% | 7.6% |
| Very frequently | 3.1% | 3.8% |
| Average familiarity with ChatGPT | 3.76 | 3.78 |

### Table A2 (p. 22) — Regression models predicting experiences and perceptions of writers who completed argumentative essay writing tasks, considering the writing mode they are in, their demographic information, the payment they could earn in their writing modes, their own writing confidence, and their familiarity with and usage frequency of ChatGPT. Coefficients and standard errors (in parentheses) are reported. ∗,∗∗, and ∗ ∗ ∗ represent significance levels of 0.05, 0.01, and 0.001, respectively ( 𝑝-values are unadjusted).

Cells found on the page: 60/60 (table_cells).

|  | DV1 | DV2 | DV3 | DV4 | DV5 | DV6 | DV7 | DV8 | DV9 |
|---|---|---|---|---|---|---|---|---|---|
| Human-Primary | -0.38 | 0.35* | 0.17 | 0.33 | 0.21 | 0.37* | -0.08 | 0.16 | 0.12 |
| Human-Primary (SE) | (0.19) | (0.16) | (0.20) | (0.17) | (0.20) | (0.16) | (0.18) | (0.19) | (0.21) |
| AI-Primary | -0.31* | -0.17 | -0.48** | -0.15 | -0.59** | 0.05 | -1.32*** | -0.60*** | -0.79*** |
| AI-Primary (SE) | (0.15) | (0.14) | (0.18) | (0.15) | (0.18) | (0.14) | (0.16) | (0.17) | (0.18) |
| ChatGPT usage frequency (high) | -0.37* | 0.04 | 0.10 | 0.37* | -0.21 | -0.07 | 0.01 | -0.15 | -0.02 |
| ChatGPT usage frequency (high) (SE) | (0.15) | (0.14) | (0.18) | (0.15) | (0.18) | (0.14) | (0.16) | (0.17) | (0.18) |
| Gender (female) | -0.07 | 0.01 | 0.05 | 0.21 | -0.27 | 0.19 | 0 | -0.02 | 0.06 |
| Gender (female) (SE) | (0.13) | (0.12) | (0.16) | (0.14) | (0.16) | (0.12) | (0.14) | (0.15) | (0.16) |
| Gender (others) | 0.27 | 0.38 | -0.25 | 0.17 | -0.31 | 0.44 | -0.63 | 0.10 | 0 |
| Gender (others) (SE) | (0.39) | (0.36) | (0.46) | (0.40) | (0.47) | (0.37) | (0.41) | (0.44) | (0.47) |
| Age (35-44) | 0.34* | -0.01 | -0.06 | -0.31 | -0.37 | -0.07 | 0.14 | -0.09 | 0.04 |
| Age (35-44) (SE) | (0.16) | (0.14) | (0.19) | (0.16) | (0.19) | (0.15) | (0.16) | (0.18) | (0.19) |
| Age (above 45) | 0.27 | 0.28 | 0.08 | -0.35 | -0.19 | 0.15 | 0.14 | 0.09 | -0.11 |
| Age (above 45) (SE) | (0.18) | (0.16) | (0.21) | (0.18) | (0.21) | (0.17) | (0.19) | (0.20) | (0.21) |
| Race (Black or African American) | 0.33 | -0.04 | -0.14 | -0.07 | -0.36 | -0.04 | -0.32 | 0.08 | -0.51 |
| Race (Black or African American) (SE) | (0.22) | (0.20) | (0.27) | (0.22) | (0.26) | (0.20) | (0.23) | (0.24) | (0.26) |
| Race (Hispanic or Latino) | 0.10 | 0.03 | -0.43 | -0.46 | -0.62 | -0.17 | 0.27 | -0.04 | -0.17 |
| Race (Hispanic or Latino) (SE) | (0.26) | (0.24) | (0.31) | (0.27) | (0.31) | (0.24) | (0.27) | (0.29) | (0.31) |
| Race (Others) | 0.23 | -0.85*** | -0.78* | -0.87** | -1.13*** | -0.85** | -0.82** | -1.01*** | -1.17*** |
| Race (Others) (SE) | (0.26) | (0.24) | (0.31) | (0.27) | (0.31) | (0.24) | (0.27) | (0.29) | (0.31) |
| Education (Some college) | 0.08 | 0.28 | 0.04 | 0.38 | -0.11 | 0.28 | 0.35 | 0.15 | 0.16 |
| Education (Some college) (SE) | (0.20) | (0.18) | (0.24) | (0.20) | (0.24) | (0.19) | (0.21) | (0.22) | (0.24) |
| Education (Bachelor degree) | 0.17 | 0.07 | -0.17 | 0.19 | -0.30 | 0.23 | 0.27 | -0.02 | 0.28 |
| Education (Bachelor degree) (SE) | (0.17) | (0.16) | (0.21) | (0.18) | (0.21) | (0.16) | (0.18) | (0.19) | (0.21) |
| Education (Graduate school or higher) | 0.18 | -0.02 | -0.02 | 0.05 | -0.13 | 0.26 | 0.50* | 0.11 | 0.50 |
| Education (Graduate school or higher) (SE) | (0.23) | (0.22) | (0.28) | (0.24) | (0.28) | (0.22) | (0.25) | (0.26) | (0.28) |
| Payment | 0.04 | 0.01 | -0.04 | 0.02 | -0.05 | -0.03 | 0.11 | -0.08 | 0.03 |
| Payment (SE) | (0.10) | (0.09) | (0.12) | (0.06) | (0.12) | (0.09) | (0.10) | (0.11) | (0.12) |
| Writing confidence in argumentative essay | -0.03 | 0.10 | 0.16* | 0.21*** | 0.09 | 0.08 | 0.10 | 0.06 | 0.10 |
| Writing confidence in argumentative essay (SE) | (0.05 | (0.05) | (0.07) | (0.06) | (0.07) | (0.05) | (0.06) | (0.06) | (0.07) |
| Familiarity with ChatGPT | -0.14* | 0.17** | 0.15 | 0.27*** | 0.16* | 0.14* | -0.01 | 0.14* | 0.12 |
| Familiarity with ChatGPT (SE) | (0.06) | (0.06) | (0.08) | (0.06) | (0.08) | (0.06) | (0.07) | (0.07) | (0.08) |
| Constant | 3.09*** | 2.88*** | 3.11*** | 1.98*** | 3.84*** | 3.09*** | 3.48*** | 3.62*** | 2.90*** |
| Constant (SE) | (0.51) | (0.47) | (0.61) | (0.52) | (0.61) | (0.48) | (0.53) | (0.57) | (0.61) |

### Table A3 (p. 23) — Regression models predicting experiences and perceptions of writers who completed argumentative essay writing tasks, considering the writing mode they are in, their demographic information, the payment they could earn in their writing modes, their own writing confidence, and their familiarity with and usage frequency of ChatGPT. Coefficients and standard errors (in parentheses) are reported. ∗,∗∗, and ∗ ∗ ∗ represent significance levels of 0.05, 0.01, and 0.001, respectively ( 𝑝-values are unadjusted).

Cells found on the page: 60/60 (table_cells).

|  | DV10 | DV11 | DV12 | DV13 | DV14 | DV15 | DV16 | DV17 | DV18 | DV19 |
|---|---|---|---|---|---|---|---|---|---|---|
| Human-Primary | 0.47** | 0.40** | 0.40** | -0.18 | -0.04 | -0.32 | -0.26 | 0.92 | -2.86** | -0.018 |
| Human-Primary (SE) | (0.16) | (0.15) | (0.12) | (0.20) | (0.24) | (0.23) | (0.22) | (1.44) | (0.95) | (0.016) |
| AI-Primary | 0.24 | 0.39** | 0.34** | -0.53** | -0.33 | -0.73*** | -0.60** | -3.79** | -2.56** | 0.01 |
| AI-Primary (SE) | (0.14) | (0.13) | (0.10) | (0.17) | (0.22) | (0.20) | (0.19) | (1.29) | (0.85) | (0.01) |
| ChatGPT usage frequency (high) | 0.35* | -0.08 | 0.07 | 0.18 | 0.16 | 0.30 | 0.33 | 0.52 | -1.71* | -0.01 |
| ChatGPT usage frequency (high) (SE) | (0.14) | (0.13) | (0.10) | (0.17) | (0.21) | (0.20) | (0.19) | (1.27) | (0.84) | (0.01) |
| Gender (Female) | 0.20 | -0.19 | -0.11 | -0.10 | -0.24 | -0.33 | -0.14 | -0.04 | -0.50 | 0.02 |
| Gender (Female) (SE) | (0.12) | (0.12) | (0.09) | (0.16) | (0.19) | (0.18) | (0.17) | (1.13) | (0.75) | (0.02) |
| Gender (Other) | -0.01 | -0.32 | -0.04 | -0.45 | -0.10 | -0.05 | -0.16 | 2.11 | 2.62 | 0.03* |
| Gender (Other) (SE) | (0.37) | (0.35) | (0.28) | (0.45) | (0.55) | (0.52) | (0.50) | (3.26) | (2.16) | (0.02) |
| Age (35-44) | -0.07 | 0.08 | -0.05 | 0.08 | 0.11 | 0.41 | 0.28 | 2.21 | 1.61 | 0.02 |
| Age (35-44) (SE) | (0.15) | (0.14) | (0.11) | (0.18) | (0.22) | (0.21) | (0.20) | (1.33) | (0.88) | (0.01) |
| Age (above 45) | 0.12 | 0.31 | 0.06 | 0.12 | 0.15 | 0.48* | 0.45 | 3.70 | 0.22 | 0.01 |
| Age (above 45) (SE) | (0.17) | (0.16) | (0.12) | (0.20) | (0.25) | (0.24) | (0.23) | (1.50) | (1.00) | (0.02) |
| Race (Black or African American) | 0.37 | 0.11 | 0.11 | 0.03 | -0.04 | -0.02 | 0.13 | -2.53 | -0.36 | -0.01 |
| Race (Black or African American) (SE) | (0.20) | (0.19) | (0.15) | (0.25) | (0.31) | (0.29) | (0.28) | (1.83) | (1.22) | (0.03) |
| Race (Hispanic or Latino) | -0.08 | -0.01 | 0.06 | 0.22 | -0.02 | -0.06 | 0.20 | -0.24 | -1.12 | 0.02 |
| Race (Hispanic or Latino) (SE) | (0.24) | (0.23) | (0.16) | (0.30) | (0.37) | (0.35) | (0.33) | (2.19) | (1.45) | (0.03) |
| Race (Others) | -0.31 | -0.24 | -0.38* | 0.34 | 0.22 | 0.55 | 0.63 | 2.22 | -0.95 | 0.01 |
| Race (Others) (SE) | (0.24) | (0.23) | (0.18) | (0.30) | (0.37) | (0.35) | (0.35) | (2.27) | (1.45) | (0.02) |
| Education (Some college) | -0.08 | 0.11 | 0.11 | 0.21 | 0.20 | -0.25 | 0.21 | -0.04 | -1.86 | -0.01 |
| Education (Some college) (SE) | (0.16) | (0.18) | (0.14) | (0.23) | (0.28) | (0.26) | (0.25) | (1.67) | (1.11) | (0.02) |
| Education (Bachelor degree) | -0.14 | -0.31 | -0.04 | 0.04 | 0.03 | 0.13 | 0.19 | -0.20 | -1.34 | -0.03 |
| Education (Bachelor degree) (SE) | (0.22) | (0.15) | (0.12) | (0.20) | (0.25) | (0.23) | (0.22) | (1.46) | (0.97) | (0.02) |
| Education (Graduate school or higher) | 0.17 | -0.26 | -0.06 | 0.30 | 0.16 | -0.23 | 0.35 | -0.70 | -2.69* | 0.01 |
| Education (Graduate school or higher) (SE) | (0.19) | (0.21) | (0.17) | (0.27) | (0.33) | (0.31) | (0.30) | (1.97) | (1.31) | (0.01) |
| Payment | 0.02 | -0.16 | 0.01 | 0.20 | 0.16 | 0.20 | 0.34* | 0.94 | -0.01 | 0.01 |
| Payment (SE) | (0.09) | (0.09) | (0.07) | (0.12) | (0.14) | (0.13) | (0.13) | (0.86) | (0.57) | (0.01) |
| Writing confidence in argumentative essay | -0.40*** | -0.08 | 0.06 | 0.05 | 0.03 | -0.02 | 0.21 | 0.11 | 0.01 |  |
| Writing confidence in argumentative essay (SE) | (0.05) | (0.05) | (0.06) | (0.08) | (0.07) | (0.07) | (0.48) | (0.32) | (0.02) |  |
| Average confidence in others | -0.12** |  |  |  |  |  |  |  |  |  |
| Average confidence in others (SE) | (0.04) |  |  |  |  |  |  |  |  |  |
| familiarity with ChatGPT | 0.12* | 0.07 | 0.07 | 0.09 | 0.04 | 0.10 | 0.08 | -0.53 | -0.32 | 0.02 |
| familiarity with ChatGPT (SE) | (0.06) | (0.05) | (0.04) | (0.07) | (0.09) | (0.08) | (0.08) | (0.48) | (0.36) | (0.05) |
| Constant | 0.70 | 0.83 | 0.32 | 3.23*** | 3.02*** | 2.81*** | 2.23*** | 10.14* | 6.84* | 0.26*** |
| Constant (SE) | (0.48) | (0.45) | (0.37) | (0.59) | (0.72) | (0.67) | (0.65) | (4.22) | (2.80) | (0.05) |

### Table A4 (p. 24) — Regression models predicting experiences and perceptions of writers who completed creative story writing tasks, considering the writing mode they are in, their demographic information, the payment they could earn in their writing modes, their own writing confidence, and their familiarity with and usage frequency of ChatGPT. Coefficients and standard errors (in parentheses) are reported. ∗,∗∗, and ∗ ∗ ∗ represent significance levels of 0.05, 0.01, and 0.001, respectively ( 𝑝-values are unadjusted).

Cells found on the page: 60/60 (table_cells).

|  | DV1 | DV2 | DV3 | DV4 | DV5 | DV6 | DV7 | DV8 | DV9 |
|---|---|---|---|---|---|---|---|---|---|
| Human-Primary | 0.31 | 0.16 | 0.09 | 0.06 | 0.01 | 0.12 | -0.20 | 0.30 | -0.15 |
| Human-Primary (SE) | (0.18) | (0.15) | (0.18) | (0.19) | (0.17) | (0.16) | (0.19) | (0.18) | (0.19) |
| AI-Primary | -0.10 | 0.04 | -0.10 | 0.25 | -0.24 | 0.01 | -0.75*** | -0.06 | -0.35* |
| AI-Primary (SE) | (0.16) | (0.13) | (0.16) | (0.16) | (0.15) | (0.14) | (0.17) | (0.16) | (0.17) |
| ChatGPT usage frequency (High) | -0.10 | 0.02 | -0.03 | -0.01 | 0.05 | 0.01 | -0.17 | 0.04 | 0.16 |
| ChatGPT usage frequency (High) (SE) | (0.15) | (0.13) | (0.15) | (0.16) | (0.15) | (0.13) | (0.16) | (0.15) | (0.16) |
| Gender (Female) | -0.23 | 0.21 | 0.13 | 0.03 | 0.03 | 0.07 | -0.01 | 0.10 | 0.13 |
| Gender (Female) (SE) | (0.14) | (0.12) | (0.14) | (0.14) | (0.13) | (0.12) | (0.15) | (0.14) | (0.15) |
| Gender (Others) | -0.41 | -0.73 | -0.22 | 0.37 | -0.29 | -0.92 | -1.24 | -0.91 | -0.87 |
| Gender (Others) (SE) | (0.67) | (0.56) | (0.68) | (0.68) | (0.64) | (0.59) | (0.71) | (0.68) | (0.72) |
| Age (35-44) | -0.04 | 0.04 | -0.06 | 0 | -0.20 | -0.03 | -0.30 | -0.22 | -0.07 |
| Age (35-44) (SE) | (0.17) | (0.14) | (0.17) | (0.17) | (0.17) | (0.15) | (0.18) | (0.17) | (0.18) |
| Age (above 45) | 0.14 | 0.01 | 0.17 | 0.01 | 0.08 | -0.01 | 0.14 | 0.04 | 0.14 |
| Age (above 45) (SE) | (0.17) | (0.14) | (0.17) | (0.17) | (0.16) | (0.15) | (0.18) | (0.17) | (0.18) |
| Race (Black or African American) | 0.71** | -0.24 | -0.18 | -0.18 | -0.42 | -0.16 | -0.39 | -0.27 | -0.26 |
| Race (Black or African American) (SE) | (0.24) | (0.20) | (0.24) | (0.25) | (0.23) | (0.21) | (0.25) | (0.24) | (0.26) |
| Race (Hispanic or Latino) | -0.35 | -0.36 | -0.21 | -0.19 | -0.48 | -0.31 | -0.08 | -0.42 | -0.13 |
| Race (Hispanic or Latino) (SE) | (0.28) | (0.23) | (0.28) | (0.28) | (0.27) | (0.24) | (0.29) | (0.28) | (0.30) |
| Race (Others) | -0.10 | -0.05 | 0.07 | 0.08 | -0.01 | -0.19 | 0.17 | -0.13 | 0.29 |
| Race (Others) (SE) | (0.26) | (0.22) | (0.27) | (0.27) | (0.25) | (0.23) | (0.28) | (0.27) | (0.28) |
| Education (Some college) | 0.30 | -0.12 | -0.15 | -0.02 | 0.01 | -0.06 | 0.04 | -0.13 | -0.15 |
| Education (Some college) (SE) | (0.21) | (0.18) | (0.21) | (0.22) | (0.20) | (0.18) | (0.22) | (0.21) | (0.23) |
| Education (Bachelor degree) | 0.36 | -0.32 | -0.33 | -0.31 | -0.16 | -0.06 | 0.09 | -0.09 | -0.22 |
| Education (Bachelor degree) (SE) | (0.21) | (0.17) | (0.21) | (0.21) | (0.20) | (0.18) | (0.22) | (0.21) | (0.22) |
| Education (Graduate school or higher) | 0.36 | -0.35 | -0.26 | -0.02 | -0.25 | -0.14 | 0.04 | -0.39 | -0.34 |
| Education (Graduate school or higher) (SE) | (0.23) | (0.19) | (0.23) | (0.23) | (0.22) | (0.20) | (0.24) | (0.23) | (0.24) |
| Payment | -0.09 | 0.01 | 0.04 | 0.06 | 0.08 | 0.08 | -0.04 | -0.01 | 0.25* |
| Payment (SE) | (0.10) | (0.08) | (0.10) | (0.10) | (0.10) | (0.09) | (0.24) | (0.10) | (0.11) |
| Writing confidence in creative story | 0.03 | 0.25*** | 0.26*** | 0.35*** | 0.31*** | 0.16** | 0.19** | 0.20** | 0.25*** |
| Writing confidence in creative story (SE) | (0.06) | (0.05) | (0.06) | (0.06) | (0.06) | (0.05) | (0.06) | (0.06) | (0.07) |
| Average confidence in others |  |  |  |  |  |  |  |  |  |
| familiarity with ChatGPT | -0.03 | 0.13* | 0.16* | 0.10 | 0.26*** | 0.16* | 0.01 | 0.15 | 0.23** |
| familiarity with ChatGPT (SE) | (0.07) | (0.06) | (0.07) | (0.07) | (0.07) | (0.06) | (0.08) | (0.07) | (0.08) |
| Constant | 2.71*** | 2.81*** | 2.50*** | 2.13*** | 1.87*** | 2.73*** | 4.00*** | 2.90*** | 1.60** |
| Constant (SE) | (0.558) | (0.46) | (0.56) | (0.572) | (0.53) | (0.49) | (0.59) | (0.56) | (0.60) |

### Table A5 (p. 25) — Regression models predicting experiences and perceptions of writers who completed creative story writing tasks, considering the writing mode they are in, their demographic information, the payment they could earn in their writing modes, their own writing confidence, and their familiarity with and usage frequency of ChatGPT. Coefficients and standard errors (in parentheses) are reported. ∗,∗∗, and ∗ ∗ ∗ represent significance levels of 0.05, 0.01, and 0.001, respectively ( 𝑝-values are unadjusted).

Cells found on the page: 60/60 (table_cells).

|  | DV10 | DV11 | DV12 | DV13 | DV14 | DV15 | DV16 | DV17 | DV18 | DV19 |
|---|---|---|---|---|---|---|---|---|---|---|
| Human-Primary | 0.06 | -0.05 | 0.08 | -0.39* | -0.38 | -0.51* | -0.35 | -0.80 | -2.17*** | -0.01 |
| Human-Primary (SE) | (0.15) | (0.15) | (0.11) | (0.18) | (0.22) | (0.22) | (0.22) | (1.59) | (0.63) | (0.02) |
| AI-Primary | 0.50*** | 0.12 | 0.47*** | -0.45** | -0.32 | -0.33 | -0.17 | -1.54 | -1.60** | -0.01 |
| AI-Primary (SE) | (0.13) | (0.13) | (0.10) | (0.16) | (0.20) | (0.20) | (0.19) | (1.42) | (0.56) | (0.02) |
| ChatGPT usage frequency (High) | 0.12 | 0.24 | 0.14 | 0.05 | -0.23 | -0.13 | 0.01 | 1.35 | -1.14* | 0.01 |
| ChatGPT usage frequency (High) (SE) | (0.13) | (0.12) | (0.09) | (0.15) | (0.18) | (0.19) | (0.18) | (1.34) | (0.53) | (0.01) |
| Gender (Female) | 0.15 | 0.02 | -0.02 | -0.05 | -0.01 | -0.02 | -0.10 | -1.45 | -0.92 | 0.01 |
| Gender (Female) (SE) | (0.11) | (0.11) | (0.08) | (0.14) | (0.17) | (0.17) | (0.16) | (1.22) | (0.48) | (0.01) |
| Gender (Others) | 0.21 | -0.06 | 0.09 | -1.22 | -1.06 | -1.10 | -1.21 | -2.95 | -1.06 | -0.02 |
| Gender (Others) (SE) | (0.56) | (0.54) | (0.42) | (0.68) | (0.81) | (0.82) | (0.79) | (5.76) | (2.29) | (0.01) |
| Age (35-44) | 0.01 | -0.07 | -0.12 | 0.21 | 0.30 | 0.26 | 0.19 | 2.69 | -0.83 | 0.02 |
| Age (35-44) (SE) | (0.14) | (0.14) | (0.11) | (0.17) | (0.21) | (0.21) | (0.20) | (1.50) | (0.60) | (0.01) |
| Age (above 45) | -0.06 | 0.04 | -0.05 | 0.32 | 0.33 | 0.46* | 0.44* | 4.83** | -0.36 | -0.05 |
| Age (above 45) (SE) | (0.14) | (0.14) | (0.11) | (0.17) | (0.21) | (0.21) | (0.20) | (1.49) | (0.59) | (0.02) |
| Race (Black or African American) | -0.10 | -0.06 | -0.04 | -0.40 | 0.07 | -0.27 | -0.47 | 1.08 | 1.73* | -0.01 |
| Race (Black or African American) (SE) | (0.20) | (0.19) | (0.15) | (0.24) | (0.29) | (0.29) | (0.29) | (2.10) | (0.83) | (0.02) |
| Race (Hispanic or Latino) | -0.03 | 0.02 | -0.03 | -0.10 | 0.18 | -0.01 | -0.18 | 1.73 | -1.06 | 0.02 |
| Race (Hispanic or Latino) (SE) | (0.23) | (0.22) | (0.17) | (0.28) | (0.34) | (0.34) | (0.33) | (2.41) | (0.96) | (0.01) |
| Race (Others) | -0.18 | 0.12 | 0.12 | 0.13 | 0.34 | 0.10 | 0.19 | 2.52 | -0.75 | -0.01 |
| Race (Others) (SE) | (0.22) | (0.21) | (0.17) | (0.27) | (0.32) | (0.32) | (0.31) | (2.30) | (0.91) | (0.03) |
| Education (Some college) | 0.05 | -0.15 | -0.09 | 0.37 | 0.52 | 0.57* | 0.45 | 2.23 | -1.01 | 0.04 |
| Education (Some college) (SE) | (0.17) | (0.17) | (0.13) | (0.21) | (0.26) | (0.26) | (0.25) | (1.84) | (0.73) | (0.02) |
| Education (Bachelor degree) | 0,17 | -0.15 | 0.01 | 0.09 | 0.26 | 0.25 | -0.04 | 1.33 | -1.25 | -0.05 |
| Education (Bachelor degree) (SE) | (0.19) | (0.17) | (0.13) | (0.21) | (0.25) | (0.25) | (0.25) | (1.82) | (0.72) | (0.02) |
| Education (Graduate school or higher) | -0.22 | -0.21 | -0.27 | 0.10 | 0.20 | 0.12 | -0.32 | 0.51 | -1.33 | -0.03 |
| Education (Graduate school or higher) (SE) | (0.19) | (0.18) | (0.15) | (0.23) | (0.28) | (0.28) | (0.27) | (1.98) | (0.79) | (0.03) |
| Payment | 0.24** | 0.03 | 0.10 | 0.14 | 0.04 | 0.19 | 0.17 | 1.52 | -0.07 | 0.04 |
| Payment (SE) | (0.08) | (0.08) | (0.06) | (0.10) | (0.12) | (0.12) | (0.12) | (0.89) | (0.35) | (0.01) |
| Writing confidence in creative story | -0.11* | -0.29*** | 0.14* | 0.10 | 0.13 | 0.16* | 0.32 | 0.61** | 0.02 |  |
| Writing confidence in creative story (SE) | (0.05) | (0.05) | (0.06) | (0.07) | (0.08) | (0.12) | (0.56) | (0.22) | (0.01) |  |
| Average writing confidence in others | -0.18** |  |  |  |  |  |  |  |  |  |
| Average writing confidence in others (SE) | (0.06) |  |  |  |  |  |  |  |  |  |
| familiarity with ChatGPT | 0.08 | 0.10 | 0.07 | 0.09 | 0.06 | 0.08 | 0.10 | 0.001 | -0.35 | 0.01 |
| familiarity with ChatGPT (SE) | (0.06) | (0.06) | (0.05) | (0.07) | (0.09) | (0.09) | (0.09) | (0.66) | (0.26) | (0.01) |
| Constant | -0.82 | 0.86 | 0.09 | 2.87*** | 3.04*** | 2.47*** | 2.60*** | 3.77 | 5.88** | 0.29*** |
| Constant (SE) | (0.46) | (0.45) | (0.35) | (0.56) | (0.67) | (0.68) | (0.66) | (4.79) | (1.90) | (0.05) |

### Figure 1 (p. 6) — Comparing participants’ probability of preferring an AI-assisted writing mode over the independent writing mode, (a) when writing either argumentative essays or creative stories, (b) when writing argumentative essays (arguments) only, or (c) when writing creative stories only. The wage premium is defined as the difference in the writing job payment participants would receive from selecting the AI-assisted writing mode, relative to the fixed payment of $3 from the independent writing mode. Triangles (or squares) represent the actual fraction of participants who chose the AI-primary (or human-primary) writing mode over the independent writing mode in our dataset. The blue solid line (or the orange dotted line) depicts the predicted probability, derived from the fitted probit model, of participants opting for the AI-primary (or human-primary) writing mode over the independent writing mode. The AI assistance’s value is the negative of the wage premium for the AI-assisted job that makes participants indifferent between the AI-assisted mode and the independent writing mode (i.e., choosing the AI-assisted writing mode with a probability of 0.5), which is marked by pentagrams.

A chart comparing participants' probability of preferring an AI-assisted writing mode over the independent writing mode.

### Figure 2 (p. 7) — Comparing the estimated value of AI assistance between participants with varying levels of writing confidence for different types of writing tasks.

A chart comparing the estimated value of AI assistance for varying writing confidence levels.

### Figure 3 (p. 8) — Comparing the estimated value of AI assistance between participants with varying levels of familiarity with ChatGPT for different types of writing tasks.

A chart comparing the estimated value of AI assistance for varying levels of familiarity with ChatGPT.

### Figure 4 (p. 8) — Comparing the predicted cognitive load that the average participant experienced for completing the two types of writing tasks (argumentative essay writing and creative story writing), across the independent, human-primary, and AI-primary writing modes. Error bars represent the 95% confidence intervals of the predicted cognitive load level.* denotes statistical significance levels of 0.05.

A chart comparing the predicted cognitive load across writing modes.

### Figure 5 (p. 9) — Comparing the predicted perceptions of the average participant regarding the overall writing process for completing the two types of writing tasks (argumentative essay writing and creative story writing), across the independent, human-primary, and AI-primary writing modes. Error bars represent the 95% confidence intervals. * and ** denote statistical significance levels of 0.05 and 0.01, respectively.

A set of charts comparing perceptions of the writing process (Satisfaction, Enjoyment, Ease, Ability of self-expression) across writing modes.

### Figure 6 (p. 9) — Comparing participants’ predicted perceptions of the final writing outcome for two types of writing tasks (argumentative essay writing and creative story writing), across the independent, human-primary, and AI-primary writing modes. Error bars represent the 95% confidence intervals. ** and *** denote statistical significance levels of 0.01 and 0.001 respectively.

A set of charts comparing perceptions of the final writing outcome (Quality, Ownership, Pride, Uniqueness) across writing modes.

### Figure 7 (p. 10) — Comparing the predicted change in the confidence of an average participant in writing (a) argumentative essays, (b) creative novel or stories, and (c) other types of articles (e.g., emails/letters, product/book reviews, business reports/proposals, blogs), should they have future opportunities to complete these writing tasks in the same writing mode as they experienced in our study, after they completed argumentative essay or creative story writing in our study. Error bars represent the 95% confidence intervals. *, **, and *** denote statistical significance levels of 0.05, 0.01, and 0.001 respectively.

A set of charts comparing the predicted change in confidence in writing across writing modes.

### Figure 8 (p. 10) — Comparing the predicted willingness of an average participant to take responsibility for potential issues in their articles across the independent, human-primary, and AI-primary modes after completing argumentative essay or creative story writing tasks. Error bars represent the 95% confidence intervals. * and ** denote statistical significance levels of 0.05 and 0.01 respectively.

A set of charts comparing willingness to take responsibility (Deceptive content, Plagiarism, Privacy invasion, Discrimination) across writing modes.

### Figure 9 (p. 11) — Comparing the predicted time taken by participants to complete the two types of writing tasks (argumentative essay and creative story writing), across the independent, human-primary, and AI-primary writing modes. Error bars represent the 95% confidence intervals. ** denote statistical significance levels of 0.01, respectively.

A chart comparing predicted completion time across writing modes.

### Figure 10 (p. 11) — Comparing the predicted number of grammar and spelling mistakes in the final article and the coherence of the article in two types of writing tasks (argumentative essay and creative story writing) for an average participant, across the independent, human-primary, and AI-primary writing modes. Error bars represent the 95% confidence intervals. ** and *** denote statistical significance levels of 0.01 and 0.001, respectively.

A set of charts comparing predicted grammar and spelling mistakes, and coherence across writing modes.

### Figure 11 (p. 12) — Comparing the diversity of final articles on the same topic for two types of writing tasks (argumentative essay and creative story writing), across the independent, human-primary, and AI-primary writing modes. Error bars represent standard errors of the mean. * and *** denote statistical significance levels of 0.05 and 0.001, respectively.

A set of charts comparing diversity (Remote clique score, Chamfer distance score) across writing modes.

### Figure A1 (p. 19) — An example of the writing interface for participants in the Human-Primary writing mode. Working Zone (Part A): This is where participants can compose the article and integrate any ChatGPT-polished text into their own writing. Once they are satisfied with the version of the article in this zone, they can proceed to submit the current version by clicking the “submit” button. Text Polishing Zone (Part B): This is where participants can enter the texts that they want ChatGPT to polish, with the option to directly copy from any part of the texts in the working zone. After entering the desired text for editing assistance, participants can click the “send” button to forward it to ChatGPT. History Zone (Part C): This zone shows the entire interaction history between the participant and ChatGPT, which includes the original text the participant send to ChatGPT for polish and the polished version of the text produced by ChatGPT. Participants can compare both versions of the text and decide whether and how to integrate the ChatGPT-polished text into their articles in the working zone.

An example of the writing interface for participants in the Human-Primary writing mode.

### Figure A2 (p. 20) — An example of the writing interface for participants in the AI-Primary mode. Interaction History Zone (Part A): This is where participants will first see the initial draft of the article that ChatGPT generates for them. Given the initial draft, participants can use the Instruction Zone below to offer feedback. ChatGPT will then adjust and re-generate the article accordingly. All interactions between the participant and ChatGPT will be logged within this zone, allowing the participant to review their interaction history whenever needed. Instruction Zone (Part B): This is where the participant can send instructions or feedback to ChatGPT for it to improve the draft. There are no restrictions on what kinds of instructions participants can provide to ChatGPT. Working Zone (Part C): This is where participants can compose and submit their final article. If participants want to use any section of the text generated by ChatGPT, they can directly copy it from the Interaction History Zone and paste it into here. Participants can also directly write a part of the article on their own or manually edit the ChatGPT-generated text. Once they are satisfied with the version of the article in this zone, they can proceed to submit the current version by clicking the “submit” button.

An example of the writing interface for participants in the AI-Primary mode.

### Numbers stated in the text

- p. 2 ✓ “To answer these questions, in this paper, we present a random- ized human-subject experiment ( 𝑁 = 379) assessing how much people value generative AI-powered writing assistance financially and how such assistance influences people’s writing experience and performance.” — Total number of participants in the study.
- p. 2 ✓ “During our experiment, participants were asked to write a 200-250 word article—either an argumentative essay or a creative story—within 45 minutes.” — Article length and time limit for the writing task.
- p. 2 ✓ “For example, in the “AI-primary” writing mode wherein ChatGPT can provide content generation assistance, we found that participants in our study were willing to forgo $0.85 to receive its assistance.” — Amount participants were willing to forgo for AI content generation assistance.
- p. 2 ✓ “To put it into context, this value amounts to 28.3% of the $3 payment that participants would have received should they choose to write independently.” — Percentage of the independent writing payment that the value of AI assistance represents.
- p. 2 ✓ “When translating this value to participants’ hourly wage, we found that an average participant was willing to give up an hourly wage of $1.71 in order to receive ChatGPT’s content generation assistance.” — The equivalent hourly wage value participants were willing to give up for AI content generation assistance.
- p. 3 ✓ “Participants of our experiment were asked to write a 200–250 word article within 45 minutes.” — Task instructions for article length and time limit.
- p. 4 ✓ “The first offer paid the participant $3 to complete the writing job in the independent writing mode, while the second offer paid the participant $𝑥 to complete the writing job in the human-primary mode, where 𝑥 was randomly sampled from the set {1.5, 2, 2.25, 2.5, 2.75, 3, 3.25, 3.5, 3.75, 4, 4.5}.” — Job offer compensation amounts for the independent vs. human-primary treatment.
- p. 4 ✓ “The first offer compensated the participant with $3 for completing the writing job in the independent writing mode, while the second offer compensated the participant with $𝑥 for completing the writing job in the AI-primary mode, where 𝑥 was again randomly sampled from the set of values as that in the previous treatment.” — Job offer compensation amounts for the independent vs. AI-primary treatment.
- p. 5 ✓ “Participants were told that their final payment from the study would consist of three parts: (1) a base payment of $2; (2) the writing job payment as specified in the job offer that they would choose; and (3) an (optional) performance-based payment of $2.” — The compensation structure for the study.
- p. 5 ✓ “If the average rating of their article would rank within the top 10% of the articles written for the same topic, they would receive the performance-based payment.” — Threshold for receiving the optional performance-based payment.
- p. 5 ✓ “They were asked to complete this writing task using the writing mode specified in their chosen offer, and they had a maximum duration of 45 minutes for finishing the writing task.” — The maximum duration given to complete the writing task.
- p. 6 ✓ “In total, 379 workers from Prolific took our study and passed the attention check.” — Final sample size of valid participants.
- p. 6 ✓ “Among them, 183 were allocated to the “independent vs. human-primary” treatment, while the remaining 196 were placed in the “independent vs. AI-Primary ” treatment.” — Participant allocation counts across experimental treatments.
- p. 6 ✓ “The average hourly payment workers received in our study was $13.64.” — The average hourly payment of the workers.
- p. 7 ✓ “Indeed, our data suggests that participants in our study were willing to forgo $0.85 to receive ChatGPT’s content generation assistance in the “AI-primary” writing mode.” — The financial value participants placed on AI content generation assistance.
- p. 7 ✓ “This was 28.3% of the writing job payment that they would receive should they select the independent writing mode, and was much higher than the $0.10 that they were willing to forgo to receive ChatGPT’s editing assistance in the “human-primary” mode.” — Comparison of willingness to pay between AI-primary and human-primary assistance.
- p. 7 ✓ “Given this prediction model, we found that an average participant is predicted to spend 13.7 minutes in completing a writing job in the “independent” mode to get the $3 fixed writing job payment, resulting in an hourly wage of $13.12.” — Predicted time spent and hourly wage for independent writing.
- p. 7 ✓ “Meanwhile, when an average participant was willing to forgo $0.85 to adopt ChatGPT’s content generation assistance in the “AI-primary” mode, they are predicted to spend 11.3 minutes in completing a writing job to get the writing job payment of$2.15 (i.e., $3 − $0.85 = $2.15), leading to an hourly payment of $11.41.” — Predicted time spent, job payment, and hourly payment for AI-primary mode.
- p. 7 ✓ “In other words, the value of $0.85 that participants in our study attached to ChatGPT’s content generation assistance can be translated to an hourly wage of $1.71 (i.e., $13.12-$11.41=$1.71).” — Value of AI assistance translated into an hourly wage difference.
- p. 7 ✓ “As participants’ average hourly wage in completing our entire study (including the writing job and surveys) was $13.64, the $1.71 hourly wage that they were willing to give up to receive ChatGPT’s content generation assistance represents 12.5% of their hourly payment, which is non-trivial.” — Hourly wage difference as a percentage of overall average hourly wage.
- p. 7 ✓ “Following a similar computation, we also found that the $0.10 participants were willing to forgo to receive ChatGPT’s editing assistance in the “human-primary” mode is effectively equivalent to giving up an hourly wage of $0.42.” — Hourly wage equivalent for the value of AI editing assistance.
- p. 7 ✓ “Here, we observed that in the human-primary writing mode, where ChatGPT was configured to exclusively polish the text generated by participants, the value participants attached to the AI assistance remained relatively stable as the type of writing jobs changed (i.e., the AI’s editing assistance worth $0.17 in the context of argumentative essay writing jobs and $0.06 in the context of creative story writing jobs).” — Estimated value of editing assistance across the two writing tasks.
- p. 7 ✓ “In contrast, in the AI-primary writing mode, participants placed a much higher value on ChatGPT’s content generation assistance when they were asked to write creative stories instead of argumentative essays ($1.24 for creative stories and $0.45 for argumentative essays).” — Estimated value of content generation assistance across the two writing tasks.
- p. 7 ✓ “For example, participants who were more confident in their own argument-writing ability attached substantially less value to ChatGPT’s content generation assistance ($0.17 for high-confident people vs. $0.68 for low-confident people) and editing assistance ($0.08 for high-confident people vs. $0.26 for low-confident people) for writing argumentative essays.” — Value attached to AI assistance by writing confidence levels for argumentative essays.
- p. 7 ✓ “Similarly, participants who have high confidence in their own creative-writing ability also valued ChatGPT’s content generation assistance and editing assistance less in writing creative stories (content generation assistance: $1.01 for high-confident people vs. $1.36 for low-confident people; editing assistance: −$0.36 for high-confident people vs. $0.43 for low-confident people); in fact, they even attached a negative value to ChatGPT’s editing assistance in writing creative stories.” — Value attached to AI assistance by writing confidence levels for creative stories.
- p. 8 ✓ “For the argumentative essay writing task, regardless of whether ChatGPT provides content generation assistance or only provides editing assistance, those who were more familiar with ChatGPT always considered the value of ChatGPT’s assistance to be lower than those who were less familiar with ChatGPT ($0.12 for high-familiarity people vs. $0.27 for low-familiarity people in AI editing assistance, and $0.29 for high-familiarity people vs. $0.80 for low-familiarity people in AI content generation assistance).” — Value of AI assistance based on participant familiarity with ChatGPT for argumentative essays.
- p. 8 ✓ “On the other hand, for the creative story writing task, the value of ChatGPT’s content generation assistance was similar across participants with different familiarity levels with ChatGPT ($1.22 for high-familiarity people vs. $1.31 for low-familiarity people in AI editing assistance).” — Value of AI content generation assistance across familiarity levels for creative stories.
- p. 8 ✓ “However, participants with higher familiarity with ChatGPT were found to attach a greater value to ChatGPT’s editing assistance in creative writing ($0.24 for high-familiarity people vs. −$0.27 for low-familiarity people).” — Value of AI editing assistance based on familiarity with ChatGPT for creative stories.
- p. 8 ✓ “As illustrated in Figure 4, for the argumentative essay writing task, participants who worked independently generally exhibited higher cognitive loads compared to those in the “human-primary” writing mode (𝑝 = 0.032) and those in the “AI-primary” writing mode (𝑝 = 0.042).” — Significant differences in cognitive load across writing modes for argumentative essays.
- p. 8 ✓ “In fact, those in the “ human-primary” mode who received editing assistance from ChatGPT actually reported the highest level of cognitive load, which was significantly higher than that reported by those in the “AI-primary” writing mode (𝑝 = 0.022).” — Significant differences in cognitive load between human-primary and AI-primary modes.
- p. 9 ✓ “For example, we found that when writing argumentative essays, participants who received ChatGPT’s content generation assistance in the AI-primary mode reported a significantly lower level of enjoyment during the writing processes compared to those who wrote independently (adjusted-𝑝 = 0.037) or those who only received editing assistance from ChatGPT in the human-primary mode (adjusted-𝑝 = 0.044).” — Lower enjoyment levels reported by participants in the AI-primary mode.
- p. 9 ✓ “Similarly, participants who wrote their argumentative essays in the AI-primary mode also reported a significantly lower level of ability to express their creative goals compared to those in the independent (adjusted-𝑝 = 0.007) or human-primary writing modes (adjusted-𝑝 = 0.006).” — Lower perceived ability to express creative goals reported by participants in the AI-primary mode.
- p. 9 ✓ “An additional significant difference that we detected was that participants in the AI-primary writing mode expressed significantly lower satisfaction with the writing processes than participants in the human-primary writing mode (adjusted-𝑝 = 0.042).” — Significant difference in satisfaction with writing processes between AI-primary and human-primary modes.
- p. 9 ✓ “Specifically, consistent with previous findings [5], we find that the provision of content generation assistance by AI significantly decreases people’s perceived ownership of the final writing outcome (see Figure 6b; adjusted-𝑝 < 0.001 for the comparisons between independent and AI-primary).” — Decreased perceived ownership of the writing outcome with AI content generation assistance.
- p. 9 ✓ “Moreover, when participants worked on argumentative essay writing tasks, we also find that the provision of content generation assistance by AI significantly decreases how much they take pride in the final writing outcome and how much they consider it as unique (see Figure 6c and 6d; adjusted-𝑝 < 0.01 for the comparisons between independent and AI-primary).” — Decreased sense of pride and uniqueness reported with AI content generation in essay tasks.
- p. 10 ✓ “For example, compared to those who wrote the argumentative essay independently, participants in the human-primary mode reported a significantly larger increase in their confidence in completing future argumentative essay writing (adjusted-𝑝 = 0.014), creative writing (adjusted-𝑝 = 0.030), and other writing tasks (adjusted-𝑝 = 0.005).” — Increases in writing confidence across tasks after human-primary assistance in argumentative essay writing.
- p. 10 ✓ “Similarly, participants in the AI-primary mode also had a significantly larger confidence boost in completing future creative writing ( adjusted-𝑝 = 0.016) and other writing tasks (adjusted-𝑝 = 0.007).” — Increases in writing confidence across tasks after AI-primary assistance.
- p. 10 ✓ “On the other hand, the content generation assistance of ChatGPT did make participants who wrote creative stories in the AI-primary mode report significantly larger increases in their writing confidence than independent writers, but only for tasks other than creative writing (for future argumentative essay writing: adjusted-𝑝 = 0.001; for other writing tasks: adjusted-𝑝 < 0.001).” — Changes in writing confidence for other tasks after using AI-primary mode for creative stories.
- p. 11 ✓ “For example, we found that after participants completed argumentative essay writing in theAI-primary mode, they were less likely to take responsibility for criticisms on potential deceptive content (adjusted-𝑝 = 0.015), privacy invasion (adjusted-𝑝 = 0.002), or bias/discrimination issues (adjusted-𝑝 = 0.014) in their final articles, compared to participants who wrote independently without AI assistance.” — Decrease in willingness to take responsibility for content issues when using AI-primary mode for argumentative essays.
- p. 11 ✓ “In addition, after writing creative stories in the AI-primary mode, participants also became less willing to take the responsibility for any criticism of deceptive content in their final articles than the participants in the independent writing mode (adjusted-𝑝 = 0.028).” — Decrease in willingness to take responsibility for deceptive content when using AI-primary mode for creative stories.
- p. 11 ✓ “Specifically, we found that when writing argumentative essays, participants in the AI-primary writing mode took significantly less time to complete the writing compared to those working independently (𝑝 = 0.004), and those in the human-primary writing mode (𝑝 = 0.004).” — Significant reduction in completion time for argumentative essays with AI-primary assistance.
- p. 11 ✓ “Not surprisingly, we find that both AI’s editing assistance and content generation assistance leads to significantly decreased number of grammar and spelling mistakes in people’s writing (𝑝 < 0.01 for all comparisons between independent and an AI-assisted writing mode).” — Decrease in grammar and spelling mistakes associated with AI assistance.
- p. 12 ✓ “Specifically, when writing argumentative essays, the diversity of articles generated from theAI-primary writing mode was significantly lower compared to those generated from the independent or human-primary modes, which was evident in both the remote clique score and Chamfer distance score metrics (𝑝 < 0.001 for all comparisons).” — Decreased diversity in argumentative essays produced in the AI-primary mode.
- p. 12 ✓ “Similarly, when writing creative stories, the diversity of stories produced from the AI-primary writing mode was also significantly lower compared to those produced from the independent writing mode (remote clique score: 𝑝 = 0.021; Chamfer distance score: 𝑝 = 0.043) and the human-primary mode (remote clique score: 𝑝 = 0.042).” — Decreased diversity in creative stories produced in the AI-primary mode.

## c. The estimates mapped to the estimands

### e_wtp_pooled_hp — In Pooled writing tasks, Human-Primary versus Independent on Value of AI assistance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_pooled_hp | main | text | Probit model estimating the wage premium that makes participants indifferent between the human-primary and independent modes |  |  |  |  |  |  |  | $0.10 | 0.1 | other | $ |  |  |  |  |  |  | p. 7 ✓ “Following a similar computation, we also found that the $0.10 participants were willing to forgo to receive ChatGPT’s editing assistance in the “human-primary” mode...” |  |

*Why est_wtp_pooled_hp is the main estimate:* Main finding reported in the text for the overall value of editing assistance across pooled tasks.

### e_wtp_pooled_ai — In Pooled writing tasks, AI-Primary versus Independent on Value of AI assistance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_pooled_ai | main | text | Probit model estimating the wage premium that makes participants indifferent between the AI-primary and independent modes |  |  |  |  |  |  |  | $0.85 | 0.85 | other | $ |  |  |  |  |  |  | p. 2 ✓ “For example, in the “AI-primary” writing mode wherein ChatGPT can provide content generation assistance, we found that participants in our study were willing to forgo $0.85 to receive its assistance.” |  |

*Why est_wtp_pooled_ai is the main estimate:* Main finding reported in the text for the overall value of content generation assistance across pooled tasks.

### e_wtp_t1_hp_full — In Argumentative essay writing, Human-Primary versus Independent on Value of AI assistance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t1_hp_full | main | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row All population | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.17 | 0.17 | other | $ |  |  |  |  |  |  | p. 13 ✓ “All population \| $0.17 \| $0.45 \| $0.06 \| $1.24” | p. 7 ✓ “the AI’s editing assistance worth $0.17 in the context of argumentative essay writing jobs” |

*Why est_wtp_t1_hp_full is the main estimate:* Table 1 summarizes the key findings of the study.

### e_wtp_t1_ai_full — In Argumentative essay writing, AI-Primary versus Independent on Value of AI assistance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t1_ai_full | main | Table 1, panel Value of AI assistance, col Argumentative essay - AI-Primary, row All population | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.45 | 0.45 | other | $ |  |  |  |  |  |  | p. 13 ✓ “All population \| $0.17 \| $0.45 \| $0.06 \| $1.24” | p. 7 ✓ “$0.45 for argumentative essays” |

*Why est_wtp_t1_ai_full is the main estimate:* Table 1 summarizes the key findings of the study.

### e_wtp_t1_hp_lc — In Argumentative essay writing, Human-Primary versus Independent on Value of AI assistance, for Low writing confidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t1_hp_lc | main | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row Low writing confidence | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.26 | 0.26 | other | $ |  |  |  |  |  |  | p. 13 ✓ “Low writing confidence \| $0.26 \| $0.68 \| $0.43 \| $1.36” | p. 7 ✓ “$0.26 for low-confident people” |

*Why est_wtp_t1_hp_lc is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t1_ai_lc — In Argumentative essay writing, AI-Primary versus Independent on Value of AI assistance, for Low writing confidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t1_ai_lc | main | Table 1, panel Value of AI assistance, col Argumentative essay - AI-Primary, row Low writing confidence | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.68 | 0.68 | other | $ |  |  |  |  |  |  | p. 13 ✓ “Low writing confidence \| $0.26 \| $0.68 \| $0.43 \| $1.36” | p. 7 ✓ “$0.68 for low-confident people” |

*Why est_wtp_t1_ai_lc is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t1_hp_hc — In Argumentative essay writing, Human-Primary versus Independent on Value of AI assistance, for High writing confidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t1_hp_hc | main | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row High writing confidence | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.08 | 0.08 | other | $ |  |  |  |  |  |  | p. 13 ✓ “High writing confidence \| $0.08 \| $0.17 \| -$0.36 \| $1.01” | p. 7 ✓ “$0.08 for high-confident people” |

*Why est_wtp_t1_hp_hc is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t1_ai_hc — In Argumentative essay writing, AI-Primary versus Independent on Value of AI assistance, for High writing confidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t1_ai_hc | main | Table 1, panel Value of AI assistance, col Argumentative essay - AI-Primary, row High writing confidence | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.17 | 0.17 | other | $ |  |  |  |  |  |  | p. 13 ✓ “High writing confidence \| $0.08 \| $0.17 \| -$0.36 \| $1.01” | p. 7 ✓ “$0.17 for high-confident people” |

*Why est_wtp_t1_ai_hc is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t1_hp_lf — In Argumentative essay writing, Human-Primary versus Independent on Value of AI assistance, for Low familiarity with ChatGPT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t1_hp_lf | main | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row Low familiarity with ChatGPT | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.27 | 0.27 | other | $ |  |  |  |  |  |  | p. 13 ✓ “Low familiarity with ChatGPT \| $0.27 \| $0.80 \| -$0.27 \| $1.31” | p. 8 ✓ “$0.27 for low-familiarity people in AI editing assistance” |

*Why est_wtp_t1_hp_lf is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t1_ai_lf — In Argumentative essay writing, AI-Primary versus Independent on Value of AI assistance, for Low familiarity with ChatGPT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t1_ai_lf | main | Table 1, panel Value of AI assistance, col Argumentative essay - AI-Primary, row Low familiarity with ChatGPT | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.80 | 0.8 | other | $ |  |  |  |  |  |  | p. 13 ✓ “Low familiarity with ChatGPT \| $0.27 \| $0.80 \| -$0.27 \| $1.31” | p. 8 ✓ “$0.80 for low-familiarity people in AI content generation assistance” |

*Why est_wtp_t1_ai_lf is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t1_hp_hf — In Argumentative essay writing, Human-Primary versus Independent on Value of AI assistance, for High familiarity with ChatGPT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t1_hp_hf | main | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row High familiarity with ChatGPT | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.12 | 0.12 | other | $ |  |  |  |  |  |  | p. 13 ✓ “High familiarity with ChatGPT \| $0.12 \| $0.29 \| $0.24 \| $1.22” | p. 8 ✓ “$0.12 for high-familiarity people” |

*Why est_wtp_t1_hp_hf is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t1_ai_hf — In Argumentative essay writing, AI-Primary versus Independent on Value of AI assistance, for High familiarity with ChatGPT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t1_ai_hf | main | Table 1, panel Value of AI assistance, col Argumentative essay - AI-Primary, row High familiarity with ChatGPT | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.29 | 0.29 | other | $ |  |  |  |  |  |  | p. 13 ✓ “High familiarity with ChatGPT \| $0.12 \| $0.29 \| $0.24 \| $1.22” | p. 8 ✓ “$0.29 for high-familiarity people” |

*Why est_wtp_t1_ai_hf is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t2_hp_full — In Creative story writing, Human-Primary versus Independent on Value of AI assistance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t2_hp_full | main | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row All population | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.06 | 0.06 | other | $ |  |  |  |  |  |  | p. 13 ✓ “All population \| $0.17 \| $0.45 \| $0.06 \| $1.24” | p. 7 ✓ “$0.06 in the context of creative story writing jobs” |

*Why est_wtp_t2_hp_full is the main estimate:* Table 1 summarizes the key findings of the study.

### e_wtp_t2_ai_full — In Creative story writing, AI-Primary versus Independent on Value of AI assistance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t2_ai_full | main | Table 1, panel Value of AI assistance, col Creative story - AI-Primary, row All population | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $1.24 | 1.24 | other | $ |  |  |  |  |  |  | p. 13 ✓ “All population \| $0.17 \| $0.45 \| $0.06 \| $1.24” | p. 7 ✓ “$1.24 for creative stories” |

*Why est_wtp_t2_ai_full is the main estimate:* Table 1 summarizes the key findings of the study.

### e_wtp_t2_hp_lc — In Creative story writing, Human-Primary versus Independent on Value of AI assistance, for Low writing confidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t2_hp_lc | main | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row Low writing confidence | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.43 | 0.43 | other | $ |  |  |  |  |  |  | p. 13 ✓ “Low writing confidence \| $0.26 \| $0.68 \| $0.43 \| $1.36” | p. 7 ✓ “$0.43 for low-confident people” |

*Why est_wtp_t2_hp_lc is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t2_ai_lc — In Creative story writing, AI-Primary versus Independent on Value of AI assistance, for Low writing confidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t2_ai_lc | main | Table 1, panel Value of AI assistance, col Creative story - AI-Primary, row Low writing confidence | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $1.36 | 1.36 | other | $ |  |  |  |  |  |  | p. 13 ✓ “Low writing confidence \| $0.26 \| $0.68 \| $0.43 \| $1.36” | p. 7 ✓ “$1.36 for low-confident people” |

*Why est_wtp_t2_ai_lc is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t2_hp_hc — In Creative story writing, Human-Primary versus Independent on Value of AI assistance, for High writing confidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t2_hp_hc | main | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row High writing confidence | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | -$0.36 | -0.36 | other | $ |  |  |  |  |  |  | p. 13 ✓ “High writing confidence \| $0.08 \| $0.17 \| -$0.36 \| $1.01” | p. 7 ✓ “−$0.36 for high-confident people” |

*Why est_wtp_t2_hp_hc is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t2_ai_hc — In Creative story writing, AI-Primary versus Independent on Value of AI assistance, for High writing confidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t2_ai_hc | main | Table 1, panel Value of AI assistance, col Creative story - AI-Primary, row High writing confidence | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $1.01 | 1.01 | other | $ |  |  |  |  |  |  | p. 13 ✓ “High writing confidence \| $0.08 \| $0.17 \| -$0.36 \| $1.01” | p. 7 ✓ “$1.01 for high-confident people” |

*Why est_wtp_t2_ai_hc is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t2_hp_lf — In Creative story writing, Human-Primary versus Independent on Value of AI assistance, for Low familiarity with ChatGPT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t2_hp_lf | main | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row Low familiarity with ChatGPT | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | -$0.27 | -0.27 | other | $ |  |  |  |  |  |  | p. 13 ✓ “Low familiarity with ChatGPT \| $0.27 \| $0.80 \| -$0.27 \| $1.31” | p. 8 ✓ “−$0.27 for low-familiarity people” |

*Why est_wtp_t2_hp_lf is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t2_ai_lf — In Creative story writing, AI-Primary versus Independent on Value of AI assistance, for Low familiarity with ChatGPT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t2_ai_lf | main | Table 1, panel Value of AI assistance, col Creative story - AI-Primary, row Low familiarity with ChatGPT | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $1.31 | 1.31 | other | $ |  |  |  |  |  |  | p. 13 ✓ “Low familiarity with ChatGPT \| $0.27 \| $0.80 \| -$0.27 \| $1.31” | p. 8 ✓ “$1.31 for low-familiarity people” |

*Why est_wtp_t2_ai_lf is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t2_hp_hf — In Creative story writing, Human-Primary versus Independent on Value of AI assistance, for High familiarity with ChatGPT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t2_hp_hf | main | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row High familiarity with ChatGPT | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $0.24 | 0.24 | other | $ |  |  |  |  |  |  | p. 13 ✓ “High familiarity with ChatGPT \| $0.12 \| $0.29 \| $0.24 \| $1.22” | p. 8 ✓ “$0.24 for high-familiarity people” |

*Why est_wtp_t2_hp_hf is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_wtp_t2_ai_hf — In Creative story writing, AI-Primary versus Independent on Value of AI assistance, for High familiarity with ChatGPT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wtp_t2_ai_hf | main | Table 1, panel Value of AI assistance, col Creative story - AI-Primary, row High familiarity with ChatGPT | Probit model estimating the wage premium for indifference |  |  |  |  |  |  |  | $1.22 | 1.22 | other | $ |  |  |  |  |  |  | p. 13 ✓ “High familiarity with ChatGPT \| $0.12 \| $0.29 \| $0.24 \| $1.22” | p. 8 ✓ “$1.22 for high-familiarity people” |

*Why est_wtp_t2_ai_hf is the main estimate:* Table 1 summarizes the key findings of the study across subgroups.

### e_t1_hp_cog — In Argumentative essay writing, Human-Primary versus Independent on Cognitive load

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_hp_cog | main | Table A2, col DV1, row Human-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | -0.38 | -0.38 | regression_coefficient | points | 0.19 |  | 0.032 |  |  |  | p. 22 ✓ “Human-Primary \| -0.38 \| 0.35* \| 0.17 \| 0.33 \| 0.21 \| 0.37* \| -0.08 \| 0.16 \| 0.12” | p. 8 ✓ “participants who worked independently generally exhibited higher cognitive loads compared to those in the “human-primary” writing mode (𝑝 = 0.032)” |

*Why est_t1_hp_cog is the main estimate:* Regression provides the coefficient for the effect on cognitive load, supporting the main text claims.

### e_t1_ai_cog — In Argumentative essay writing, AI-Primary versus Independent on Cognitive load

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ai_cog | main | Table A2, col DV1, row AI-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | -0.31* | -0.31 | regression_coefficient | points | 0.15 |  | 0.042 | * |  |  | p. 22 ✓ “AI-Primary \| -0.31* \| -0.17 \| -0.48** \| -0.15 \| -0.59** \| 0.05 \| -1.32*** \| -0.60*** \| -0.79***” | p. 8 ✓ “and those in the “AI-primary” writing mode (𝑝 = 0.042).” |

*Why est_t1_ai_cog is the main estimate:* Regression provides the coefficient for the effect on cognitive load, supporting the main text claims.

### e_t2_hp_cog — In Creative story writing, Human-Primary versus Independent on Cognitive load

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_hp_cog | main | Table A4, col DV1, row Human-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | 0.31 | 0.31 | regression_coefficient | points | 0.18 |  |  |  |  |  | p. 24 ✓ “Human-Primary \| 0.31 \| 0.16 \| 0.09 \| 0.06 \| 0.01 \| 0.12 \| -0.20 \| 0.30 \| -0.15” |  |

*Why est_t2_hp_cog is the main estimate:* Regression provides the coefficient for the effect on cognitive load for the creative story task.

### e_t2_ai_cog — In Creative story writing, AI-Primary versus Independent on Cognitive load

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ai_cog | main | Table A4, col DV1, row AI-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | -0.10 | -0.1 | regression_coefficient | points | 0.16 |  |  |  |  |  | p. 24 ✓ “AI-Primary \| -0.10 \| 0.04 \| -0.10 \| 0.25 \| -0.24 \| 0.01 \| -0.75*** \| -0.06 \| -0.35*” |  |

*Why est_t2_ai_cog is the main estimate:* Regression provides the coefficient for the effect on cognitive load for the creative story task.

### e_t1_hp_sat — In Argumentative essay writing, Human-Primary versus Independent on Satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_hp_sat | main | Table A2, col DV2, row Human-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | 0.35* | 0.35 | regression_coefficient | points | 0.16 |  |  | * |  |  | p. 22 ✓ “Human-Primary \| -0.38 \| 0.35* \| 0.17 \| 0.33 \| 0.21 \| 0.37* \| -0.08 \| 0.16 \| 0.12” |  |

*Why est_t1_hp_sat is the main estimate:* Regression provides the coefficient for the effect on satisfaction.

### e_t1_ai_sat — In Argumentative essay writing, AI-Primary versus Independent on Satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ai_sat | main | Table A2, col DV2, row AI-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | -0.17 | -0.17 | regression_coefficient | points | 0.14 |  |  |  |  |  | p. 22 ✓ “AI-Primary \| -0.31* \| -0.17 \| -0.48** \| -0.15 \| -0.59** \| 0.05 \| -1.32*** \| -0.60*** \| -0.79***” |  |

*Why est_t1_ai_sat is the main estimate:* Regression provides the coefficient for the effect on satisfaction.

### e_t2_hp_sat — In Creative story writing, Human-Primary versus Independent on Satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_hp_sat | main | Table A4, col DV2, row Human-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | 0.16 | 0.16 | regression_coefficient | points | 0.15 |  |  |  |  |  | p. 24 ✓ “Human-Primary \| 0.31 \| 0.16 \| 0.09 \| 0.06 \| 0.01 \| 0.12 \| -0.20 \| 0.30 \| -0.15” |  |

*Why est_t2_hp_sat is the main estimate:* Regression provides the coefficient for the effect on satisfaction.

### e_t2_ai_sat — In Creative story writing, AI-Primary versus Independent on Satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ai_sat | main | Table A4, col DV2, row AI-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | 0.04 | 0.04 | regression_coefficient | points | 0.13 |  |  |  |  |  | p. 24 ✓ “AI-Primary \| -0.10 \| 0.04 \| -0.10 \| 0.25 \| -0.24 \| 0.01 \| -0.75*** \| -0.06 \| -0.35*” |  |

*Why est_t2_ai_sat is the main estimate:* Regression provides the coefficient for the effect on satisfaction.

### e_t1_hp_enj — In Argumentative essay writing, Human-Primary versus Independent on Enjoyment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_hp_enj | main | Table A2, col DV3, row Human-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | 0.17 | 0.17 | regression_coefficient | points | 0.2 |  |  |  |  |  | p. 22 ✓ “Human-Primary \| -0.38 \| 0.35* \| 0.17 \| 0.33 \| 0.21 \| 0.37* \| -0.08 \| 0.16 \| 0.12” |  |

*Why est_t1_hp_enj is the main estimate:* Regression provides the coefficient for the effect on enjoyment.

### e_t1_ai_enj — In Argumentative essay writing, AI-Primary versus Independent on Enjoyment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ai_enj | main | Table A2, col DV3, row AI-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | -0.48** | -0.48 | regression_coefficient | points | 0.18 |  | 0.037 | ** |  |  | p. 22 ✓ “AI-Primary \| -0.31* \| -0.17 \| -0.48** \| -0.15 \| -0.59** \| 0.05 \| -1.32*** \| -0.60*** \| -0.79***” | p. 9 ✓ “participants who received ChatGPT’s content generation assistance in the AI-primary mode reported a significantly lower level of enjoyment during the writing processes compared to those who wrote independently (adjusted-𝑝 = 0.037)” |

*Why est_t1_ai_enj is the main estimate:* Regression provides the coefficient for the effect on enjoyment, supporting text claims.

### e_t2_hp_enj — In Creative story writing, Human-Primary versus Independent on Enjoyment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_hp_enj | main | Table A4, col DV3, row Human-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | 0.09 | 0.09 | regression_coefficient | points | 0.18 |  |  |  |  |  | p. 24 ✓ “Human-Primary \| 0.31 \| 0.16 \| 0.09 \| 0.06 \| 0.01 \| 0.12 \| -0.20 \| 0.30 \| -0.15” |  |

*Why est_t2_hp_enj is the main estimate:* Regression provides the coefficient for the effect on enjoyment.

### e_t2_ai_enj — In Creative story writing, AI-Primary versus Independent on Enjoyment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ai_enj | main | Table A4, col DV3, row AI-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | -0.10 | -0.1 | regression_coefficient | points | 0.16 |  |  |  |  |  | p. 24 ✓ “AI-Primary \| -0.10 \| 0.04 \| -0.10 \| 0.25 \| -0.24 \| 0.01 \| -0.75*** \| -0.06 \| -0.35*” |  |

*Why est_t2_ai_enj is the main estimate:* Regression provides the coefficient for the effect on enjoyment.

### e_t1_hp_ease — In Argumentative essay writing, Human-Primary versus Independent on Ease

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_hp_ease | main | Table A2, col DV4, row Human-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | 0.33 | 0.33 | regression_coefficient | points | 0.17 |  |  |  |  |  | p. 22 ✓ “Human-Primary \| -0.38 \| 0.35* \| 0.17 \| 0.33 \| 0.21 \| 0.37* \| -0.08 \| 0.16 \| 0.12” |  |

*Why est_t1_hp_ease is the main estimate:* Regression provides the coefficient for the effect on ease.

### e_t1_ai_ease — In Argumentative essay writing, AI-Primary versus Independent on Ease

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ai_ease | main | Table A2, col DV4, row AI-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | -0.15 | -0.15 | regression_coefficient | points | 0.15 |  |  |  |  |  | p. 22 ✓ “AI-Primary \| -0.31* \| -0.17 \| -0.48** \| -0.15 \| -0.59** \| 0.05 \| -1.32*** \| -0.60*** \| -0.79***” |  |

*Why est_t1_ai_ease is the main estimate:* Regression provides the coefficient for the effect on ease.

### e_t2_hp_ease — In Creative story writing, Human-Primary versus Independent on Ease

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_hp_ease | main | Table A4, col DV4, row Human-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | 0.06 | 0.06 | regression_coefficient | points | 0.19 |  |  |  |  |  | p. 24 ✓ “Human-Primary \| 0.31 \| 0.16 \| 0.09 \| 0.06 \| 0.01 \| 0.12 \| -0.20 \| 0.30 \| -0.15” |  |

*Why est_t2_hp_ease is the main estimate:* Regression provides the coefficient for the effect on ease.

### e_t2_ai_ease — In Creative story writing, AI-Primary versus Independent on Ease

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ai_ease | main | Table A4, col DV4, row AI-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | 0.25 | 0.25 | regression_coefficient | points | 0.16 |  |  |  |  |  | p. 24 ✓ “AI-Primary \| -0.10 \| 0.04 \| -0.10 \| 0.25 \| -0.24 \| 0.01 \| -0.75*** \| -0.06 \| -0.35*” |  |

*Why est_t2_ai_ease is the main estimate:* Regression provides the coefficient for the effect on ease.

### e_t1_hp_exp — In Argumentative essay writing, Human-Primary versus Independent on Ability of self-expression

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_hp_exp | main | Table A2, col DV5, row Human-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | 0.21 | 0.21 | regression_coefficient | points | 0.2 |  |  |  |  |  | p. 22 ✓ “Human-Primary \| -0.38 \| 0.35* \| 0.17 \| 0.33 \| 0.21 \| 0.37* \| -0.08 \| 0.16 \| 0.12” |  |

*Why est_t1_hp_exp is the main estimate:* Regression provides the coefficient for the effect on ability of self-expression.

### e_t1_ai_exp — In Argumentative essay writing, AI-Primary versus Independent on Ability of self-expression

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ai_exp | main | Table A2, col DV5, row AI-Primary | Regression predicting experiences with writing mode and covariates |  |  |  |  |  |  |  | -0.59** | -0.59 | regression_coefficient | points | 0.18 |  | 0.007 | ** |  |  | p. 22 ✓ “AI-Primary \| -0.31* \| -0.17 \| -0.48** \| -0.15 \| -0.59** \| 0.05 \| -1.32*** \| -0.60*** \| -0.79***” | p. 9 ✓ “participants who wrote their argumentative essays in the AI-primary mode also reported a significantly lower level of ability to express their creative goals compared to those in the independent (adjusted-𝑝 = 0.007)” |

*Why est_t1_ai_exp is the main estimate:* Regression provides the coefficient for the effect on ability of self-expression, supporting text claims.

### e_t2_hp_exp — In Creative story writing, Human-Primary versus Independent on Ability of self-expression

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_hp_exp | main | Table A4, col DV5, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.01 | 0.01 | regression_coefficient | outcome_units | 0.17 |  |  |  |  |  | p. 24 ✓ “Human-Primary \| 0.31 \| 0.16 \| 0.09 \| 0.06 \| 0.01 \| 0.12 \| -0.20 \| 0.30 \| -0.15 \|” |  |

*Why est_e_t2_hp_exp is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_ai_exp — In Creative story writing, AI-Primary versus Independent on Ability of self-expression

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_ai_exp | main | Table A4, col DV5, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.24 | -0.24 | regression_coefficient | outcome_units | 0.15 |  |  |  |  |  | p. 24 ✓ “AI-Primary \| -0.10 \| 0.04 \| -0.10 \| 0.25 \| -0.24 \| 0.01 \| -0.75*** \| -0.06 \| -0.35* \|” |  |

*Why est_e_t2_ai_exp is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_hp_qual — In Argumentative essay writing, Human-Primary versus Independent on Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_hp_qual | main | Table A2, col DV6, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.37* | 0.37 | regression_coefficient | outcome_units | 0.16 |  |  | <0.05 |  |  | p. 22 ✓ “Human-Primary \| -0.38 \| 0.35* \| 0.17 \| 0.33 \| 0.21 \| 0.37* \| -0.08 \| 0.16 \| 0.12 \|” |  |

*Why est_e_t1_hp_qual is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_ai_qual — In Argumentative essay writing, AI-Primary versus Independent on Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_ai_qual | main | Table A2, col DV6, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.05 | 0.05 | regression_coefficient | outcome_units | 0.14 |  |  |  |  |  | p. 22 ✓ “AI-Primary \| -0.31* \| -0.17 \| -0.48** \| -0.15 \| -0.59** \| 0.05 \| -1.32*** \| -0.60*** \| -0.79*** \|” |  |

*Why est_e_t1_ai_qual is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_hp_qual — In Creative story writing, Human-Primary versus Independent on Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_hp_qual | main | Table A4, col DV6, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.12 | 0.12 | regression_coefficient | outcome_units | 0.16 |  |  |  |  |  | p. 24 ✓ “Human-Primary \| 0.31 \| 0.16 \| 0.09 \| 0.06 \| 0.01 \| 0.12 \| -0.20 \| 0.30 \| -0.15 \|” |  |

*Why est_e_t2_hp_qual is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_ai_qual — In Creative story writing, AI-Primary versus Independent on Quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_ai_qual | main | Table A4, col DV6, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.01 | 0.01 | regression_coefficient | outcome_units | 0.14 |  |  |  |  |  | p. 24 ✓ “AI-Primary \| -0.10 \| 0.04 \| -0.10 \| 0.25 \| -0.24 \| 0.01 \| -0.75*** \| -0.06 \| -0.35* \|” |  |

*Why est_e_t2_ai_qual is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_hp_own — In Argumentative essay writing, Human-Primary versus Independent on Ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_hp_own | main | Table A2, col DV7, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.08 | -0.08 | regression_coefficient | outcome_units | 0.18 |  |  |  |  |  | p. 22 ✓ “Human-Primary \| -0.38 \| 0.35* \| 0.17 \| 0.33 \| 0.21 \| 0.37* \| -0.08 \| 0.16 \| 0.12 \|” |  |

*Why est_e_t1_hp_own is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_ai_own — In Argumentative essay writing, AI-Primary versus Independent on Ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_ai_own | main | Table A2, col DV7, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -1.32*** | -1.32 | regression_coefficient | outcome_units | 0.16 |  |  | <0.001 |  |  | p. 22 ✓ “AI-Primary \| -0.31* \| -0.17 \| -0.48** \| -0.15 \| -0.59** \| 0.05 \| -1.32*** \| -0.60*** \| -0.79*** \|” |  |

*Why est_e_t1_ai_own is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_hp_own — In Creative story writing, Human-Primary versus Independent on Ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_hp_own | main | Table A4, col DV7, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.20 | -0.2 | regression_coefficient | outcome_units | 0.19 |  |  |  |  |  | p. 24 ✓ “Human-Primary \| 0.31 \| 0.16 \| 0.09 \| 0.06 \| 0.01 \| 0.12 \| -0.20 \| 0.30 \| -0.15 \|” |  |

*Why est_e_t2_hp_own is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_ai_own — In Creative story writing, AI-Primary versus Independent on Ownership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_ai_own | main | Table A4, col DV7, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.75*** | -0.75 | regression_coefficient | outcome_units | 0.17 |  |  | <0.001 |  |  | p. 24 ✓ “AI-Primary \| -0.10 \| 0.04 \| -0.10 \| 0.25 \| -0.24 \| 0.01 \| -0.75*** \| -0.06 \| -0.35* \|” |  |

*Why est_e_t2_ai_own is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_hp_pride — In Argumentative essay writing, Human-Primary versus Independent on Pride

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_hp_pride | main | Table A2, col DV8, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.16 | 0.16 | regression_coefficient | outcome_units | 0.19 |  |  |  |  |  | p. 22 ✓ “Human-Primary \| -0.38 \| 0.35* \| 0.17 \| 0.33 \| 0.21 \| 0.37* \| -0.08 \| 0.16 \| 0.12 \|” |  |

*Why est_e_t1_hp_pride is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_ai_pride — In Argumentative essay writing, AI-Primary versus Independent on Pride

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_ai_pride | main | Table A2, col DV8, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.60*** | -0.6 | regression_coefficient | outcome_units | 0.17 |  |  | <0.001 |  |  | p. 22 ✓ “AI-Primary \| -0.31* \| -0.17 \| -0.48** \| -0.15 \| -0.59** \| 0.05 \| -1.32*** \| -0.60*** \| -0.79*** \|” |  |

*Why est_e_t1_ai_pride is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_hp_pride — In Creative story writing, Human-Primary versus Independent on Pride

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_hp_pride | main | Table A4, col DV8, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.30 | 0.3 | regression_coefficient | outcome_units | 0.18 |  |  |  |  |  | p. 24 ✓ “Human-Primary \| 0.31 \| 0.16 \| 0.09 \| 0.06 \| 0.01 \| 0.12 \| -0.20 \| 0.30 \| -0.15 \|” |  |

*Why est_e_t2_hp_pride is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_ai_pride — In Creative story writing, AI-Primary versus Independent on Pride

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_ai_pride | main | Table A4, col DV8, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.06 | -0.06 | regression_coefficient | outcome_units | 0.16 |  |  |  |  |  | p. 24 ✓ “AI-Primary \| -0.10 \| 0.04 \| -0.10 \| 0.25 \| -0.24 \| 0.01 \| -0.75*** \| -0.06 \| -0.35* \|” |  |

*Why est_e_t2_ai_pride is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_hp_uniq — In Argumentative essay writing, Human-Primary versus Independent on Uniqueness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_hp_uniq | main | Table A2, col DV9, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.12 | 0.12 | regression_coefficient | outcome_units | 0.21 |  |  |  |  |  | p. 22 ✓ “Human-Primary \| -0.38 \| 0.35* \| 0.17 \| 0.33 \| 0.21 \| 0.37* \| -0.08 \| 0.16 \| 0.12 \|” |  |

*Why est_e_t1_hp_uniq is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_ai_uniq — In Argumentative essay writing, AI-Primary versus Independent on Uniqueness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_ai_uniq | main | Table A2, col DV9, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.79*** | -0.79 | regression_coefficient | outcome_units | 0.18 |  |  | <0.001 |  |  | p. 22 ✓ “AI-Primary \| -0.31* \| -0.17 \| -0.48** \| -0.15 \| -0.59** \| 0.05 \| -1.32*** \| -0.60*** \| -0.79*** \|” |  |

*Why est_e_t1_ai_uniq is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_hp_uniq — In Creative story writing, Human-Primary versus Independent on Uniqueness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_hp_uniq | main | Table A4, col DV9, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.15 | -0.15 | regression_coefficient | outcome_units | 0.19 |  |  |  |  |  | p. 24 ✓ “Human-Primary \| 0.31 \| 0.16 \| 0.09 \| 0.06 \| 0.01 \| 0.12 \| -0.20 \| 0.30 \| -0.15 \|” |  |

*Why est_e_t2_hp_uniq is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_ai_uniq — In Creative story writing, AI-Primary versus Independent on Uniqueness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_ai_uniq | main | Table A4, col DV9, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.35* | -0.35 | regression_coefficient | outcome_units | 0.17 |  |  | <0.05 |  |  | p. 24 ✓ “AI-Primary \| -0.10 \| 0.04 \| -0.10 \| 0.25 \| -0.24 \| 0.01 \| -0.75*** \| -0.06 \| -0.35* \|” |  |

*Why est_e_t2_ai_uniq is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_hp_conf_arg — In Argumentative essay writing, Human-Primary versus Independent on Change of confidence in argument writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_hp_conf_arg | main | Table A3, col DV10, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.47** | 0.47 | regression_coefficient | outcome_units | 0.16 |  |  | <0.01 |  |  | p. 23 ✓ “Human-Primary \| 0.47** \| 0.40** \| 0.40** \| -0.18 \| -0.04 \| -0.32 \| -0.26 \| 0.92 \| -2.86** \| -0.018 \|” |  |

*Why est_e_t1_hp_conf_arg is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_ai_conf_arg — In Argumentative essay writing, AI-Primary versus Independent on Change of confidence in argument writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_ai_conf_arg | main | Table A3, col DV10, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.24 | 0.24 | regression_coefficient | outcome_units | 0.14 |  |  |  |  |  | p. 23 ✓ “AI-Primary \| 0.24 \| 0.39** \| 0.34** \| -0.53** \| -0.33 \| -0.73*** \| -0.60** \| -3.79** \| -2.56** \| 0.01 \|” |  |

*Why est_e_t1_ai_conf_arg is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_hp_conf_arg — In Creative story writing, Human-Primary versus Independent on Change of confidence in argument writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_hp_conf_arg | main | Table A5, col DV10, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.06 | 0.06 | regression_coefficient | outcome_units | 0.15 |  |  |  |  |  | p. 25 ✓ “Human-Primary \| 0.06 \| -0.05 \| 0.08 \| -0.39* \| -0.38 \| -0.51* \| -0.35 \| -0.80 \| -2.17*** \| -0.01 \|” |  |

*Why est_e_t2_hp_conf_arg is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_ai_conf_arg — In Creative story writing, AI-Primary versus Independent on Change of confidence in argument writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_ai_conf_arg | main | Table A5, col DV10, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.50*** | 0.5 | regression_coefficient | outcome_units | 0.13 |  |  | <0.001 |  |  | p. 25 ✓ “AI-Primary \| 0.50*** \| 0.12 \| 0.47*** \| -0.45** \| -0.32 \| -0.33 \| -0.17 \| -1.54 \| -1.60** \| -0.01 \|” |  |

*Why est_e_t2_ai_conf_arg is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_hp_conf_cre — In Argumentative essay writing, Human-Primary versus Independent on Change of confidence in creative writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_hp_conf_cre | main | Table A3, col DV11, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.40** | 0.4 | regression_coefficient | outcome_units | 0.15 |  |  | <0.01 |  |  | p. 23 ✓ “Human-Primary \| 0.47** \| 0.40** \| 0.40** \| -0.18 \| -0.04 \| -0.32 \| -0.26 \| 0.92 \| -2.86** \| -0.018 \|” |  |

*Why est_e_t1_hp_conf_cre is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_ai_conf_cre — In Argumentative essay writing, AI-Primary versus Independent on Change of confidence in creative writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_ai_conf_cre | main | Table A3, col DV11, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.39** | 0.39 | regression_coefficient | outcome_units | 0.13 |  |  | <0.01 |  |  | p. 23 ✓ “AI-Primary \| 0.24 \| 0.39** \| 0.34** \| -0.53** \| -0.33 \| -0.73*** \| -0.60** \| -3.79** \| -2.56** \| 0.01 \|” |  |

*Why est_e_t1_ai_conf_cre is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_hp_conf_cre — In Creative story writing, Human-Primary versus Independent on Change of confidence in creative writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_hp_conf_cre | main | Table A5, col DV11, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.05 | -0.05 | regression_coefficient | outcome_units | 0.15 |  |  |  |  |  | p. 25 ✓ “Human-Primary \| 0.06 \| -0.05 \| 0.08 \| -0.39* \| -0.38 \| -0.51* \| -0.35 \| -0.80 \| -2.17*** \| -0.01 \|” |  |

*Why est_e_t2_hp_conf_cre is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_ai_conf_cre — In Creative story writing, AI-Primary versus Independent on Change of confidence in creative writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_ai_conf_cre | main | Table A5, col DV11, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.12 | 0.12 | regression_coefficient | outcome_units | 0.13 |  |  |  |  |  | p. 25 ✓ “AI-Primary \| 0.50*** \| 0.12 \| 0.47*** \| -0.45** \| -0.32 \| -0.33 \| -0.17 \| -1.54 \| -1.60** \| -0.01 \|” |  |

*Why est_e_t2_ai_conf_cre is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_hp_conf_oth — In Argumentative essay writing, Human-Primary versus Independent on Change of confidence in other writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_hp_conf_oth | main | Table A3, col DV12, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.40** | 0.4 | regression_coefficient | outcome_units | 0.12 |  |  | <0.01 |  |  | p. 23 ✓ “Human-Primary \| 0.47** \| 0.40** \| 0.40** \| -0.18 \| -0.04 \| -0.32 \| -0.26 \| 0.92 \| -2.86** \| -0.018 \|” |  |

*Why est_e_t1_hp_conf_oth is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_ai_conf_oth — In Argumentative essay writing, AI-Primary versus Independent on Change of confidence in other writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_ai_conf_oth | main | Table A3, col DV12, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.34** | 0.34 | regression_coefficient | outcome_units | 0.1 |  |  | <0.01 |  |  | p. 23 ✓ “AI-Primary \| 0.24 \| 0.39** \| 0.34** \| -0.53** \| -0.33 \| -0.73*** \| -0.60** \| -3.79** \| -2.56** \| 0.01 \|” |  |

*Why est_e_t1_ai_conf_oth is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_hp_conf_oth — In Creative story writing, Human-Primary versus Independent on Change of confidence in other writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_hp_conf_oth | main | Table A5, col DV12, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.08 | 0.08 | regression_coefficient | outcome_units | 0.11 |  |  |  |  |  | p. 25 ✓ “Human-Primary \| 0.06 \| -0.05 \| 0.08 \| -0.39* \| -0.38 \| -0.51* \| -0.35 \| -0.80 \| -2.17*** \| -0.01 \|” |  |

*Why est_e_t2_hp_conf_oth is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_ai_conf_oth — In Creative story writing, AI-Primary versus Independent on Change of confidence in other writing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_ai_conf_oth | main | Table A5, col DV12, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | 0.47*** | 0.47 | regression_coefficient | outcome_units | 0.1 |  |  | <0.001 |  |  | p. 25 ✓ “AI-Primary \| 0.50*** \| 0.12 \| 0.47*** \| -0.45** \| -0.32 \| -0.33 \| -0.17 \| -1.54 \| -1.60** \| -0.01 \|” |  |

*Why est_e_t2_ai_conf_oth is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_hp_acc_dec — In Argumentative essay writing, Human-Primary versus Independent on Accountability: Deceptive content

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_hp_acc_dec | main | Table A3, col DV13, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.18 | -0.18 | regression_coefficient | outcome_units | 0.2 |  |  |  |  |  | p. 23 ✓ “Human-Primary \| 0.47** \| 0.40** \| 0.40** \| -0.18 \| -0.04 \| -0.32 \| -0.26 \| 0.92 \| -2.86** \| -0.018 \|” |  |

*Why est_e_t1_hp_acc_dec is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_ai_acc_dec — In Argumentative essay writing, AI-Primary versus Independent on Accountability: Deceptive content

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_ai_acc_dec | main | Table A3, col DV13, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.53** | -0.53 | regression_coefficient | outcome_units | 0.17 |  |  | <0.01 |  |  | p. 23 ✓ “AI-Primary \| 0.24 \| 0.39** \| 0.34** \| -0.53** \| -0.33 \| -0.73*** \| -0.60** \| -3.79** \| -2.56** \| 0.01 \|” |  |

*Why est_e_t1_ai_acc_dec is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_hp_acc_dec — In Creative story writing, Human-Primary versus Independent on Accountability: Deceptive content

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_hp_acc_dec | main | Table A5, col DV13, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.39* | -0.39 | regression_coefficient | outcome_units | 0.18 |  |  | <0.05 |  |  | p. 25 ✓ “Human-Primary \| 0.06 \| -0.05 \| 0.08 \| -0.39* \| -0.38 \| -0.51* \| -0.35 \| -0.80 \| -2.17*** \| -0.01 \|” |  |

*Why est_e_t2_hp_acc_dec is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_ai_acc_dec — In Creative story writing, AI-Primary versus Independent on Accountability: Deceptive content

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_ai_acc_dec | main | Table A5, col DV13, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.45** | -0.45 | regression_coefficient | outcome_units | 0.16 |  |  | <0.01 |  |  | p. 25 ✓ “AI-Primary \| 0.50*** \| 0.12 \| 0.47*** \| -0.45** \| -0.32 \| -0.33 \| -0.17 \| -1.54 \| -1.60** \| -0.01 \|” |  |

*Why est_e_t2_ai_acc_dec is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_hp_acc_pla — In Argumentative essay writing, Human-Primary versus Independent on Accountability: Plagiarism

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_hp_acc_pla | main | Table A3, col DV14, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.04 | -0.04 | regression_coefficient | outcome_units | 0.24 |  |  |  |  |  | p. 23 ✓ “Human-Primary \| 0.47** \| 0.40** \| 0.40** \| -0.18 \| -0.04 \| -0.32 \| -0.26 \| 0.92 \| -2.86** \| -0.018 \|” |  |

*Why est_e_t1_hp_acc_pla is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_ai_acc_pla — In Argumentative essay writing, AI-Primary versus Independent on Accountability: Plagiarism

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_ai_acc_pla | main | Table A3, col DV14, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.33 | -0.33 | regression_coefficient | outcome_units | 0.22 |  |  |  |  |  | p. 23 ✓ “AI-Primary \| 0.24 \| 0.39** \| 0.34** \| -0.53** \| -0.33 \| -0.73*** \| -0.60** \| -3.79** \| -2.56** \| 0.01 \|” |  |

*Why est_e_t1_ai_acc_pla is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_hp_acc_pla — In Creative story writing, Human-Primary versus Independent on Accountability: Plagiarism

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_hp_acc_pla | main | Table A5, col DV14, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.38 | -0.38 | regression_coefficient | outcome_units | 0.22 |  |  |  |  |  | p. 25 ✓ “Human-Primary \| 0.06 \| -0.05 \| 0.08 \| -0.39* \| -0.38 \| -0.51* \| -0.35 \| -0.80 \| -2.17*** \| -0.01 \|” |  |

*Why est_e_t2_hp_acc_pla is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_ai_acc_pla — In Creative story writing, AI-Primary versus Independent on Accountability: Plagiarism

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t2_ai_acc_pla | main | Table A5, col DV14, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.32 | -0.32 | regression_coefficient | outcome_units | 0.2 |  |  |  |  |  | p. 25 ✓ “AI-Primary \| 0.50*** \| 0.12 \| 0.47*** \| -0.45** \| -0.32 \| -0.33 \| -0.17 \| -1.54 \| -1.60** \| -0.01 \|” |  |

*Why est_e_t2_ai_acc_pla is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_hp_acc_pri — In Argumentative essay writing, Human-Primary versus Independent on Accountability: Privacy invasion

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_hp_acc_pri | main | Table A3, col DV15, row Human-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.32 | -0.32 | regression_coefficient | outcome_units | 0.23 |  |  |  |  |  | p. 23 ✓ “Human-Primary \| 0.47** \| 0.40** \| 0.40** \| -0.18 \| -0.04 \| -0.32 \| -0.26 \| 0.92 \| -2.86** \| -0.018 \|” |  |

*Why est_e_t1_hp_acc_pri is the main estimate:* Only estimate of the estimand in the paper.

### e_t1_ai_acc_pri — In Argumentative essay writing, AI-Primary versus Independent on Accountability: Privacy invasion

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_t1_ai_acc_pri | main | Table A3, col DV15, row AI-Primary | Linear regression with demographic and behavioral controls |  |  |  |  |  |  |  | -0.73*** | -0.73 | regression_coefficient | outcome_units | 0.2 |  |  | <0.001 |  |  | p. 23 ✓ “AI-Primary \| 0.24 \| 0.39** \| 0.34** \| -0.53** \| -0.33 \| -0.73*** \| -0.60** \| -3.79** \| -2.56** \| 0.01 \|” |  |

*Why est_e_t1_ai_acc_pri is the main estimate:* Only estimate of the estimand in the paper.

### e_t2_hp_acc_pri — In Creative story writing, Human-Primary versus Independent on Accountability: Privacy invasion

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table A5, col DV15, row Human-Primary | OLS with demographic and survey controls |  | 2.47 |  |  |  |  |  | -0.51* | -0.51 | regression_coefficient | points | 0.22 |  |  | * |  |  | p. 25 ✗ “Row Human-Primary, column DV15” |  |

*Why est_1 is the main estimate:* The only estimate of this estimand.

### e_t2_ai_acc_pri — In Creative story writing, AI-Primary versus Independent on Accountability: Privacy invasion

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table A5, col DV15, row AI-Primary | OLS with demographic and survey controls |  | 2.47 |  |  |  |  |  | -0.33 | -0.33 | regression_coefficient | points | 0.2 |  |  |  |  |  | p. 25 ✗ “Row AI-Primary, column DV15” |  |

*Why est_2 is the main estimate:* The only estimate of this estimand.

### e_t1_hp_acc_dis — In Argumentative essay writing, Human-Primary versus Independent on Accountability: Discrimination

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table A3, col DV16, row Human-Primary | OLS with demographic and survey controls |  | 2.23 |  |  |  |  |  | -0.26 | -0.26 | regression_coefficient | points | 0.22 |  |  |  |  |  | p. 13 ✓ “Row Human-Primary, column DV16” |  |

*Why est_3 is the main estimate:* The only estimate of this estimand.

### e_t1_ai_acc_dis — In Argumentative essay writing, AI-Primary versus Independent on Accountability: Discrimination

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table A3, col DV16, row AI-Primary | OLS with demographic and survey controls |  | 2.23 |  |  |  |  |  | -0.60** | -0.6 | regression_coefficient | points | 0.19 |  | 0.014 | ** |  |  | p. 13 ✓ “Row AI-Primary, column DV16” | p. 11 ✓ “For example, we found that after participants completed argumentative essay writing in theAI-primary mode, they were less likely to take responsibility for criticisms on potential deceptive content (adjusted-𝑝 = 0.015), privacy invasion (adjusted-𝑝 = 0.002), or bias/discrimination issues (adjusted-𝑝 = 0.014) in their final articles, compared to participants who wrote independently without AI assistance.” |

*Why est_4 is the main estimate:* The only estimate of this estimand.

### e_t2_hp_acc_dis — In Creative story writing, Human-Primary versus Independent on Accountability: Discrimination

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table A5, col DV16, row Human-Primary | OLS with demographic and survey controls |  | 2.6 |  |  |  |  |  | -0.35 | -0.35 | regression_coefficient | points | 0.22 |  |  |  |  |  | p. 13 ✓ “Row Human-Primary, column DV16” |  |

*Why est_5 is the main estimate:* The only estimate of this estimand.

### e_t2_ai_acc_dis — In Creative story writing, AI-Primary versus Independent on Accountability: Discrimination

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table A5, col DV16, row AI-Primary | OLS with demographic and survey controls |  | 2.6 |  |  |  |  |  | -0.17 | -0.17 | regression_coefficient | points | 0.19 |  |  |  |  |  | p. 13 ✓ “Row AI-Primary, column DV16” |  |

*Why est_6 is the main estimate:* The only estimate of this estimand.

### e_t1_hp_time — In Argumentative essay writing, Human-Primary versus Independent on Completion time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table A3, col DV17, row Human-Primary | OLS with demographic and survey controls |  | 10.14 |  |  |  |  |  | 0.92 | 0.92 | regression_coefficient | minutes | 1.44 |  |  |  |  |  | p. 13 ✓ “Row Human-Primary, column DV17” |  |

*Why est_7 is the main estimate:* The only estimate of this estimand.

### e_t1_ai_time — In Argumentative essay writing, AI-Primary versus Independent on Completion time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table A3, col DV17, row AI-Primary | OLS with demographic and survey controls |  | 10.14 |  |  |  |  |  | -3.79** | -3.79 | regression_coefficient | minutes | 1.29 |  | 0.004 | ** |  |  | p. 13 ✓ “Row AI-Primary, column DV17” | p. 11 ✓ “Specifically, we found that when writing argumentative essays, participants in the AI-primary writing mode took significantly less time to complete the writing compared to those working independently (𝑝 = 0.004), and those in the human-primary writing mode (𝑝 = 0.004).” |

*Why est_8 is the main estimate:* The only estimate of this estimand.

### e_t2_hp_time — In Creative story writing, Human-Primary versus Independent on Completion time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table A5, col DV17, row Human-Primary | OLS with demographic and survey controls |  | 3.77 |  |  |  |  |  | -0.80 | -0.8 | regression_coefficient | minutes | 1.59 |  |  |  |  |  | p. 13 ✓ “Row Human-Primary, column DV17” |  |

*Why est_9 is the main estimate:* The only estimate of this estimand.

### e_t2_ai_time — In Creative story writing, AI-Primary versus Independent on Completion time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table A5, col DV17, row AI-Primary | OLS with demographic and survey controls |  | 3.77 |  |  |  |  |  | -1.54 | -1.54 | regression_coefficient | minutes | 1.42 |  |  |  |  |  | p. 13 ✓ “Row AI-Primary, column DV17” |  |

*Why est_10 is the main estimate:* The only estimate of this estimand.

### e_t1_hp_gram — In Argumentative essay writing, Human-Primary versus Independent on Grammar and spelling

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table A3, col DV18, row Human-Primary | OLS with demographic and survey controls |  | 6.84 |  |  |  |  |  | -2.86** | -2.86 | regression_coefficient | count | 0.95 |  |  | < 0.01 |  |  | p. 23 ✗ “Row Human-Primary, column DV18” | p. 11 ✓ “Not surprisingly, we find that both AI’s editing assistance and content generation assistance leads to significantly decreased number of grammar and spelling mistakes in people’s writing (𝑝 < 0.01 for all comparisons between independent and an AI-assisted writing mode).” |

*Why est_11 is the main estimate:* The only estimate of this estimand.

### e_t1_ai_gram — In Argumentative essay writing, AI-Primary versus Independent on Grammar and spelling

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table A3, col DV18, row AI-Primary | OLS with demographic and survey controls |  | 6.84 |  |  |  |  |  | -2.56** | -2.56 | regression_coefficient | count | 0.85 |  |  | < 0.01 |  |  | p. 23 ✗ “Row AI-Primary, column DV18” | p. 11 ✓ “Not surprisingly, we find that both AI’s editing assistance and content generation assistance leads to significantly decreased number of grammar and spelling mistakes in people’s writing (𝑝 < 0.01 for all comparisons between independent and an AI-assisted writing mode).” |

*Why est_12 is the main estimate:* The only estimate of this estimand.

### e_t2_hp_gram — In Creative story writing, Human-Primary versus Independent on Grammar and spelling

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table A5, col DV18, row Human-Primary | OLS with demographic and survey controls |  | 5.88 |  |  |  |  |  | -2.17*** | -2.17 | regression_coefficient | count | 0.63 |  |  | < 0.01 |  |  | p. 25 ✗ “Row Human-Primary, column DV18” | p. 11 ✓ “Not surprisingly, we find that both AI’s editing assistance and content generation assistance leads to significantly decreased number of grammar and spelling mistakes in people’s writing (𝑝 < 0.01 for all comparisons between independent and an AI-assisted writing mode).” |

*Why est_13 is the main estimate:* The only estimate of this estimand.

### e_t2_ai_gram — In Creative story writing, AI-Primary versus Independent on Grammar and spelling

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table A5, col DV18, row AI-Primary | OLS with demographic and survey controls |  | 5.88 |  |  |  |  |  | -1.60** | -1.6 | regression_coefficient | count | 0.56 |  |  | < 0.01 |  |  | p. 25 ✗ “Row AI-Primary, column DV18” | p. 11 ✓ “Not surprisingly, we find that both AI’s editing assistance and content generation assistance leads to significantly decreased number of grammar and spelling mistakes in people’s writing (𝑝 < 0.01 for all comparisons between independent and an AI-assisted writing mode).” |

*Why est_14 is the main estimate:* The only estimate of this estimand.

### e_t1_hp_coh — In Argumentative essay writing, Human-Primary versus Independent on Content coherence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table A3, col DV19, row Human-Primary | OLS with demographic and survey controls |  | 0.26 |  |  |  |  |  | -0.018 | -0.018 | regression_coefficient | score | 0.016 |  |  |  |  |  | p. 23 ✗ “Row Human-Primary, column DV19” |  |

*Why est_15 is the main estimate:* The only estimate of this estimand.

### e_t1_ai_coh — In Argumentative essay writing, AI-Primary versus Independent on Content coherence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table A3, col DV19, row AI-Primary | OLS with demographic and survey controls |  | 0.26 |  |  |  |  |  | 0.01 | 0.01 | regression_coefficient | score | 0.01 |  |  |  |  |  | p. 23 ✗ “Row AI-Primary, column DV19” |  |

*Why est_16 is the main estimate:* The only estimate of this estimand.

### e_t2_hp_coh — In Creative story writing, Human-Primary versus Independent on Content coherence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table A5, col DV19, row Human-Primary | OLS with demographic and survey controls |  | 0.29 |  |  |  |  |  | -0.01 | -0.01 | regression_coefficient | score | 0.02 |  |  |  |  |  | p. 25 ✗ “Row Human-Primary, column DV19” |  |

*Why est_17 is the main estimate:* The only estimate of this estimand.

### e_t2_ai_coh — In Creative story writing, AI-Primary versus Independent on Content coherence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table A5, col DV19, row AI-Primary | OLS with demographic and survey controls |  | 0.29 |  |  |  |  |  | -0.01 | -0.01 | regression_coefficient | score | 0.02 |  |  |  |  |  | p. 25 ✗ “Row AI-Primary, column DV19” |  |

*Why est_18 is the main estimate:* The only estimate of this estimand.

### e_t1_hp_div_rc — In Argumentative essay writing, Human-Primary versus Independent on Diversity: Remote clique score

*No estimate mapped.*

### e_t1_ai_div_rc — In Argumentative essay writing, AI-Primary versus Independent on Diversity: Remote clique score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.001 |  |  | p. 12 ✓ “Specifically, when writing argumentative essays, the diversity of articles generated from theAI-primary writing mode was significantly lower compared to those generated from the independent or human-primary modes, which was evident in both the remote clique score and Chamfer distance score metrics (𝑝 < 0.001 for all comparisons).” |  |

*Why est_19 is the main estimate:* The only estimate of this estimand.

### e_t2_hp_div_rc — In Creative story writing, Human-Primary versus Independent on Diversity: Remote clique score

*No estimate mapped.*

### e_t2_ai_div_rc — In Creative story writing, AI-Primary versus Independent on Diversity: Remote clique score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.021 |  |  |  | p. 12 ✓ “Similarly, when writing creative stories, the diversity of stories produced from the AI-primary writing mode was also significantly lower compared to those produced from the independent writing mode (remote clique score: 𝑝 = 0.021; Chamfer distance score: 𝑝 = 0.043) and the human-primary mode (remote clique score: 𝑝 = 0.042).” |  |

*Why est_21 is the main estimate:* The only estimate of this estimand.

### e_t1_hp_div_cd — In Argumentative essay writing, Human-Primary versus Independent on Diversity: Chamfer distance score

*No estimate mapped.*

### e_t1_ai_div_cd — In Argumentative essay writing, AI-Primary versus Independent on Diversity: Chamfer distance score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.001 |  |  | p. 12 ✓ “Specifically, when writing argumentative essays, the diversity of articles generated from theAI-primary writing mode was significantly lower compared to those generated from the independent or human-primary modes, which was evident in both the remote clique score and Chamfer distance score metrics (𝑝 < 0.001 for all comparisons).” |  |

*Why est_20 is the main estimate:* The only estimate of this estimand.

### e_t2_hp_div_cd — In Creative story writing, Human-Primary versus Independent on Diversity: Chamfer distance score

*No estimate mapped.*

### e_t2_ai_div_cd — In Creative story writing, AI-Primary versus Independent on Diversity: Chamfer distance score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.043 |  |  |  | p. 12 ✓ “Similarly, when writing creative stories, the diversity of stories produced from the AI-primary writing mode was also significantly lower compared to those produced from the independent writing mode (remote clique score: 𝑝 = 0.021; Chamfer distance score: 𝑝 = 0.043) and the human-primary mode (remote clique score: 𝑝 = 0.042).” |  |

*Why est_22 is the main estimate:* The only estimate of this estimand.

### e_t2_hp_ai_cog — In Creative story writing, Human-Primary versus AI-Primary on Cognitive load

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.022 |  |  |  | p. 8 ✓ “In fact, those in the “ human-primary” mode who received editing assistance from ChatGPT actually reported the highest level of cognitive load, which was significantly higher than that reported by those in the “AI-primary” writing mode (𝑝 = 0.022).” |  |

*Why est_23 is the main estimate:* The only estimate of this estimand.

### e_t1_ai_hp_enj — In Argumentative essay writing, AI-Primary versus Human-Primary on Enjoyment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.044 |  |  |  | p. 9 ✓ “For example, we found that when writing argumentative essays, participants who received ChatGPT’s content generation assistance in the AI-primary mode reported a significantly lower level of enjoyment during the writing processes compared to those who wrote independently (adjusted-𝑝 = 0.037) or those who only received editing assistance from ChatGPT in the human-primary mode (adjusted-𝑝 = 0.044).” |  |

*Why est_24 is the main estimate:* The only estimate of this estimand.

### e_t1_ai_hp_exp — In Argumentative essay writing, AI-Primary versus Human-Primary on Ability of self-expression

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.006 |  |  |  | p. 9 ✓ “Similarly, participants who wrote their argumentative essays in the AI-primary mode also reported a significantly lower level of ability to express their creative goals compared to those in the independent (adjusted-𝑝 = 0.007) or human-primary writing modes (adjusted-𝑝 = 0.006).” |  |

*Why est_25 is the main estimate:* The only estimate of this estimand.

### e_t1_ai_hp_sat — In Argumentative essay writing, AI-Primary versus Human-Primary on Satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.042 |  |  |  | p. 9 ✓ “An additional significant difference that we detected was that participants in the AI-primary writing mode expressed significantly lower satisfaction with the writing processes than participants in the human-primary writing mode (adjusted-𝑝 = 0.042).” |  |

*Why est_26 is the main estimate:* The only estimate of this estimand.

### e_t1_ai_hp_time — In Argumentative essay writing, AI-Primary versus Human-Primary on Completion time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.004 |  |  |  | p. 11 ✓ “Specifically, we found that when writing argumentative essays, participants in the AI-primary writing mode took significantly less time to complete the writing compared to those working independently (𝑝 = 0.004), and those in the human-primary writing mode (𝑝 = 0.004).” |  |

*Why est_27 is the main estimate:* The only estimate of this estimand.

### e_t1_ai_hp_div_rc — In Argumentative essay writing, AI-Primary versus Human-Primary on Diversity: Remote clique score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.001 |  |  | p. 12 ✓ “Specifically, when writing argumentative essays, the diversity of articles generated from theAI-primary writing mode was significantly lower compared to those generated from the independent or human-primary modes, which was evident in both the remote clique score and Chamfer distance score metrics (𝑝 < 0.001 for all comparisons).” |  |

*Why est_28 is the main estimate:* The only estimate of this estimand.

### e_t1_ai_hp_div_cd — In Argumentative essay writing, AI-Primary versus Human-Primary on Diversity: Chamfer distance score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.001 |  |  | p. 12 ✓ “Specifically, when writing argumentative essays, the diversity of articles generated from theAI-primary writing mode was significantly lower compared to those generated from the independent or human-primary modes, which was evident in both the remote clique score and Chamfer distance score metrics (𝑝 < 0.001 for all comparisons).” |  |

*Why est_29 is the main estimate:* The only estimate of this estimand.

### e_t2_ai_hp_div_rc — In Creative story writing, AI-Primary versus Human-Primary on Diversity: Remote clique score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | text | Comparison of means |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.042 |  |  |  | p. 12 ✓ “Similarly, when writing creative stories, the diversity of stories produced from the AI-primary writing mode was also significantly lower compared to those produced from the independent writing mode (remote clique score: 𝑝 = 0.021; Chamfer distance score: 𝑝 = 0.043) and the human-primary mode (remote clique score: 𝑝 = 0.042).” |  |

*Why est_30 is the main estimate:* The only estimate of this estimand.

### e_t1_ai_hp_pride — In Argumentative essay writing, AI-Primary versus Human-Primary on Pride

*No estimate mapped.*

### e_t1_ai_hp_uniq — In Argumentative essay writing, AI-Primary versus Human-Primary on Uniqueness

*No estimate mapped.*

### Estimands without a number

- e_t1_hp_div_rc: Figure 11 compares the arms but prints no numbers. The text does not report the p-value for the HP vs Ind comparison.
- e_t1_hp_div_cd: Figure 11 compares the arms but prints no numbers. The text does not report the p-value for the HP vs Ind comparison.
- e_t2_hp_div_rc: Figure 11 compares the arms but prints no numbers. The text does not report the p-value for the HP vs Ind comparison.
- e_t2_hp_div_cd: Figure 11 compares the arms but prints no numbers. The text does not report the p-value for the HP vs Ind comparison.
- e_t1_ai_hp_pride: The text describes a decrease in pride for AI vs independent, but does not report the comparison between AI and HP.
- e_t1_ai_hp_uniq: The text describes a decrease in uniqueness for AI vs independent, but does not report the comparison between AI and HP.

*Pass c was asked in 3 request(s) of 40, 40, 36 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 379 (p. 6 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 5 ✓) |
| focus_topic | "other" [proposed: valuation of AI assistance] (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study randomizes participants into one of two choice sets (Independent vs. Human-Primary, or Independent vs. AI-Primary) with a randomized wage premium, requiring participants to choose an arm." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Argumentative essay writing" |
| task_label | "writing_editing" (p. 3 ✓) |
| soc_major_group | "27" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants drafted an argumentative essay." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Independent" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "U.S. workers whose primary language is English on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Complete the writing job independently without any assistance from ChatGPT." (p. 3 ✓) |
| arm_notes | "Because participants selected into arms after random assignment of the choice set, the n for this specific arm is not reported as a single constant." |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human-Primary" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "U.S. workers whose primary language is English on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 183 (p. 6 ✓) |
| arm_description | "Participants take the primary responsibility for writing the article, while ChatGPT is provided to assist in editing and polishing written content." (p. 3 ✓) |
| arm_notes | "183 participants were assigned to the choice set that included this arm, but not all of them chose it." |
| ai_model | "ChatGPT" (p. 3 ✓) |
| ai_role | "ai_review" (p. 3 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-Primary" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S. workers whose primary language is English on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 196 (p. 6 ✓) |
| arm_description | "ChatGPT takes the primary responsibility for writing the initial version of the article, and participants provide feedback to steer refinement." (p. 4 ✓) |
| arm_notes | "196 participants were assigned to the choice set that included this arm, but not all of them chose it." |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "human_review" (p. 2 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Creative story writing" |
| task_label | "thinking_creatively" (p. 3 ✓) |
| soc_major_group | "27" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants drafted a creative story." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Independent" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "U.S. workers whose primary language is English on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Complete the writing job independently without any assistance from ChatGPT." (p. 3 ✓) |
| arm_notes | "Because participants selected into arms after random assignment of the choice set, the n for this specific arm is not reported as a single constant." |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human-Primary" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "U.S. workers whose primary language is English on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 183 (p. 6 ✓) |
| arm_description | "Participants take the primary responsibility for writing the article, while ChatGPT is provided to assist in editing and polishing written content." (p. 3 ✓) |
| arm_notes | "183 participants were assigned to the choice set that included this arm, but not all of them chose it." |
| ai_model | "ChatGPT" (p. 3 ✓) |
| ai_role | "ai_review" (p. 3 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-Primary" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S. workers whose primary language is English on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 196 (p. 6 ✓) |
| arm_description | "ChatGPT takes the primary responsibility for writing the initial version of the article, and participants provide feedback to steer refinement." (p. 4 ✓) |
| arm_notes | "196 participants were assigned to the choice set that included this arm, but not all of them chose it." |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "human_review" (p. 2 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Pooled writing tasks" |
| task_label | null |
| soc_major_group | "27" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Pooled analysis aggregating outcomes across the argumentative essay and creative story writing tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Independent" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "U.S. workers whose primary language is English on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Complete the writing job independently without any assistance from ChatGPT." (p. 3 ✓) |
| arm_notes | "Because participants selected into arms after random assignment of the choice set, the n for this specific arm is not reported as a single constant." |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human-Primary" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "U.S. workers whose primary language is English on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 183 (p. 6 ✓) |
| arm_description | "Participants take the primary responsibility for writing the article, while ChatGPT is provided to assist in editing and polishing written content." (p. 3 ✓) |
| arm_notes | "183 participants were assigned to the choice set that included this arm, but not all of them chose it." |
| ai_model | "ChatGPT" (p. 3 ✓) |
| ai_role | "ai_review" (p. 3 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-Primary" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S. workers whose primary language is English on Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 196 (p. 6 ✓) |
| arm_description | "ChatGPT takes the primary responsibility for writing the initial version of the article, and participants provide feedback to steer refinement." (p. 4 ✓) |
| arm_notes | "196 participants were assigned to the choice set that included this arm, but not all of them chose it." |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "human_review" (p. 2 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

3 task(s), 9 arm(s), 171 result row(s) (61 reference-arm rows, 171 marked main). Quotes found: 405/420.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Value of AI assistance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row All population |
| T1 | T1 | C | Value of AI assistance | full sample |  | main | ✓ |  |  |  | $0.17 |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row All population |
| T1 | T2 | C | Value of AI assistance | full sample |  | main | ✓ |  |  |  | $0.45 |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - AI-Primary, row All population |
| T1 | C |  | Value of AI assistance | Low writing confidence |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row Low writing confidence |
| T1 | T1 | C | Value of AI assistance | Low writing confidence |  | main | ✓ |  |  |  | $0.26 |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row Low writing confidence |
| T1 | T2 | C | Value of AI assistance | Low writing confidence |  | main | ✓ |  |  |  | $0.68 |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - AI-Primary, row Low writing confidence |
| T1 | C |  | Value of AI assistance | High writing confidence |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row High writing confidence |
| T1 | T1 | C | Value of AI assistance | High writing confidence |  | main | ✓ |  |  |  | $0.08 |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row High writing confidence |
| T1 | T2 | C | Value of AI assistance | High writing confidence |  | main | ✓ |  |  |  | $0.17 |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - AI-Primary, row High writing confidence |
| T1 | C |  | Value of AI assistance | Low familiarity with ChatGPT |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row Low familiarity with ChatGPT |
| T1 | T1 | C | Value of AI assistance | Low familiarity with ChatGPT |  | main | ✓ |  |  |  | $0.27 |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row Low familiarity with ChatGPT |
| T1 | T2 | C | Value of AI assistance | Low familiarity with ChatGPT |  | main | ✓ |  |  |  | $0.80 |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - AI-Primary, row Low familiarity with ChatGPT |
| T1 | C |  | Value of AI assistance | High familiarity with ChatGPT |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row High familiarity with ChatGPT |
| T1 | T1 | C | Value of AI assistance | High familiarity with ChatGPT |  | main | ✓ |  |  |  | $0.12 |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - Human-Primary, row High familiarity with ChatGPT |
| T1 | T2 | C | Value of AI assistance | High familiarity with ChatGPT |  | main | ✓ |  |  |  | $0.29 |  |  | Table 1, panel Value of AI assistance, col Argumentative essay - AI-Primary, row High familiarity with ChatGPT |
| T1 | C |  | Cognitive load | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A2, col DV1, row Human-Primary |
| T1 | T1 | C | Cognitive load | full sample |  | main | ✓ |  |  |  | -0.38 | 0.19 | 0.032 | Table A2, col DV1, row Human-Primary |
| T1 | T2 | C | Cognitive load | full sample |  | main | ✓ |  |  |  | -0.31* | 0.15 | * | Table A2, col DV1, row AI-Primary |
| T1 | C |  | Satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A2, col DV2, row Human-Primary |
| T1 | T1 | C | Satisfaction | full sample |  | main | ✓ |  |  |  | 0.35* | 0.16 | * | Table A2, col DV2, row Human-Primary |
| T1 | T2 | C | Satisfaction | full sample |  | main | ✓ |  |  |  | -0.17 | 0.14 |  | Table A2, col DV2, row AI-Primary |
| T1 | C |  | Enjoyment | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A2, col DV3, row Human-Primary |
| T1 | T1 | C | Enjoyment | full sample |  | main | ✓ |  |  |  | 0.17 | 0.2 |  | Table A2, col DV3, row Human-Primary |
| T1 | T2 | C | Enjoyment | full sample |  | main | ✓ |  |  |  | -0.48** | 0.18 | ** | Table A2, col DV3, row AI-Primary |
| T1 | C |  | Ease | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A2, col DV4, row Human-Primary |
| T1 | T1 | C | Ease | full sample |  | main | ✓ |  |  |  | 0.33 | 0.17 |  | Table A2, col DV4, row Human-Primary |
| T1 | T2 | C | Ease | full sample |  | main | ✓ |  |  |  | -0.15 | 0.15 |  | Table A2, col DV4, row AI-Primary |
| T1 | C |  | Ability of self-expression | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A2, col DV5, row Human-Primary |
| T1 | T1 | C | Ability of self-expression | full sample |  | main | ✓ |  |  |  | 0.21 | 0.2 |  | Table A2, col DV5, row Human-Primary |
| T1 | T2 | C | Ability of self-expression | full sample |  | main | ✓ |  |  |  | -0.59** | 0.18 | ** | Table A2, col DV5, row AI-Primary |
| T1 | C |  | Quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A2, col DV6, row Human-Primary |
| T1 | T1 | C | Quality | full sample |  | main | ✓ |  |  |  | 0.37* | 0.16 | <0.05 | Table A2, col DV6, row Human-Primary |
| T1 | T2 | C | Quality | full sample |  | main | ✓ |  |  |  | 0.05 | 0.14 |  | Table A2, col DV6, row AI-Primary |
| T1 | C |  | Ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A2, col DV7, row Human-Primary |
| T1 | T1 | C | Ownership | full sample |  | main | ✓ |  |  |  | -0.08 | 0.18 |  | Table A2, col DV7, row Human-Primary |
| T1 | T2 | C | Ownership | full sample |  | main | ✓ |  |  |  | -1.32*** | 0.16 | <0.001 | Table A2, col DV7, row AI-Primary |
| T1 | C |  | Pride | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A2, col DV8, row Human-Primary |
| T1 | T1 | C | Pride | full sample |  | main | ✓ |  |  |  | 0.16 | 0.19 |  | Table A2, col DV8, row Human-Primary |
| T1 | T2 | C | Pride | full sample |  | main | ✓ |  |  |  | -0.60*** | 0.17 | <0.001 | Table A2, col DV8, row AI-Primary |
| T1 | C |  | Uniqueness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A2, col DV9, row Human-Primary |
| T1 | T1 | C | Uniqueness | full sample |  | main | ✓ |  |  |  | 0.12 | 0.21 |  | Table A2, col DV9, row Human-Primary |
| T1 | T2 | C | Uniqueness | full sample |  | main | ✓ |  |  |  | -0.79*** | 0.18 | <0.001 | Table A2, col DV9, row AI-Primary |
| T1 | C |  | Change of confidence in argument writing | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A3, col DV10, row Human-Primary |
| T1 | T1 | C | Change of confidence in argument writing | full sample |  | main | ✓ |  |  |  | 0.47** | 0.16 | <0.01 | Table A3, col DV10, row Human-Primary |
| T1 | T2 | C | Change of confidence in argument writing | full sample |  | main | ✓ |  |  |  | 0.24 | 0.14 |  | Table A3, col DV10, row AI-Primary |
| T1 | C |  | Change of confidence in creative writing | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A3, col DV11, row Human-Primary |
| T1 | T1 | C | Change of confidence in creative writing | full sample |  | main | ✓ |  |  |  | 0.40** | 0.15 | <0.01 | Table A3, col DV11, row Human-Primary |
| T1 | T2 | C | Change of confidence in creative writing | full sample |  | main | ✓ |  |  |  | 0.39** | 0.13 | <0.01 | Table A3, col DV11, row AI-Primary |
| T1 | C |  | Change of confidence in other writing | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A3, col DV12, row Human-Primary |
| T1 | T1 | C | Change of confidence in other writing | full sample |  | main | ✓ |  |  |  | 0.40** | 0.12 | <0.01 | Table A3, col DV12, row Human-Primary |
| T1 | T2 | C | Change of confidence in other writing | full sample |  | main | ✓ |  |  |  | 0.34** | 0.1 | <0.01 | Table A3, col DV12, row AI-Primary |
| T1 | C |  | Accountability: Deceptive content | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A3, col DV13, row Human-Primary |
| T1 | T1 | C | Accountability: Deceptive content | full sample |  | main | ✓ |  |  |  | -0.18 | 0.2 |  | Table A3, col DV13, row Human-Primary |
| T1 | T2 | C | Accountability: Deceptive content | full sample |  | main | ✓ |  |  |  | -0.53** | 0.17 | <0.01 | Table A3, col DV13, row AI-Primary |
| T1 | C |  | Accountability: Plagiarism | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A3, col DV14, row Human-Primary |
| T1 | T1 | C | Accountability: Plagiarism | full sample |  | main | ✓ |  |  |  | -0.04 | 0.24 |  | Table A3, col DV14, row Human-Primary |
| T1 | T2 | C | Accountability: Plagiarism | full sample |  | main | ✓ |  |  |  | -0.33 | 0.22 |  | Table A3, col DV14, row AI-Primary |
| T1 | C |  | Accountability: Privacy invasion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A3, col DV15, row Human-Primary |
| T1 | T1 | C | Accountability: Privacy invasion | full sample |  | main | ✓ |  |  |  | -0.32 | 0.23 |  | Table A3, col DV15, row Human-Primary |
| T1 | T2 | C | Accountability: Privacy invasion | full sample |  | main | ✓ |  |  |  | -0.73*** | 0.2 | <0.001 | Table A3, col DV15, row AI-Primary |
| T1 | C |  | Accountability: Discrimination | full sample |  | reference | ✓ |  | 2.23 |  |  |  |  | Table A3, col DV16, row Human-Primary |
| T1 | T1 | C | Accountability: Discrimination | full sample |  | main | ✓ |  |  |  | -0.26 | 0.22 |  | Table A3, col DV16, row Human-Primary |
| T1 | T2 | C | Accountability: Discrimination | full sample |  | main | ✓ |  |  |  | -0.60** | 0.19 | ** | Table A3, col DV16, row AI-Primary |
| T1 | C |  | Completion time | full sample |  | reference | ✓ |  | 10.14 |  |  |  |  | Table A3, col DV17, row Human-Primary |
| T1 | T1 | C | Completion time | full sample |  | main | ✓ |  |  |  | 0.92 | 1.44 |  | Table A3, col DV17, row Human-Primary |
| T1 | T2 | C | Completion time | full sample |  | main | ✓ |  |  |  | -3.79** | 1.29 | ** | Table A3, col DV17, row AI-Primary |
| T1 | C |  | Grammar and spelling | full sample |  | reference | ✓ |  | 6.84 |  |  |  |  | Table A3, col DV18, row Human-Primary |
| T1 | T1 | C | Grammar and spelling | full sample |  | main | ✓ |  |  |  | -2.86** | 0.95 | < 0.01 | Table A3, col DV18, row Human-Primary |
| T1 | T2 | C | Grammar and spelling | full sample |  | main | ✓ |  |  |  | -2.56** | 0.85 | < 0.01 | Table A3, col DV18, row AI-Primary |
| T1 | C |  | Content coherence | full sample |  | reference | ✓ |  | 0.26 |  |  |  |  | Table A3, col DV19, row Human-Primary |
| T1 | T1 | C | Content coherence | full sample |  | main | ✓ |  |  |  | -0.018 | 0.016 |  | Table A3, col DV19, row Human-Primary |
| T1 | T2 | C | Content coherence | full sample |  | main | ✓ |  |  |  | 0.01 | 0.01 |  | Table A3, col DV19, row AI-Primary |
| T1 | C |  | Diversity: Remote clique score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | Diversity: Remote clique score | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T1 | C |  | Diversity: Chamfer distance score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | Diversity: Chamfer distance score | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T1 | T1 |  | Enjoyment | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Enjoyment | full sample |  | main | ✓ |  |  |  |  |  | 0.044 | text |
| T1 | T1 |  | Ability of self-expression | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Ability of self-expression | full sample |  | main | ✓ |  |  |  |  |  | 0.006 | text |
| T1 | T1 |  | Satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Satisfaction | full sample |  | main | ✓ |  |  |  |  |  | 0.042 | text |
| T1 | T1 |  | Completion time | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Completion time | full sample |  | main | ✓ |  |  |  |  |  | 0.004 | text |
| T1 | T1 |  | Diversity: Remote clique score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Diversity: Remote clique score | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T1 | T1 |  | Diversity: Chamfer distance score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Diversity: Chamfer distance score | full sample |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T2 | C |  | Value of AI assistance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row All population |
| T2 | T1 | C | Value of AI assistance | full sample |  | main | ✓ |  |  |  | $0.06 |  |  | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row All population |
| T2 | T2 | C | Value of AI assistance | full sample |  | main | ✓ |  |  |  | $1.24 |  |  | Table 1, panel Value of AI assistance, col Creative story - AI-Primary, row All population |
| T2 | C |  | Value of AI assistance | Low writing confidence |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row Low writing confidence |
| T2 | T1 | C | Value of AI assistance | Low writing confidence |  | main | ✓ |  |  |  | $0.43 |  |  | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row Low writing confidence |
| T2 | T2 | C | Value of AI assistance | Low writing confidence |  | main | ✓ |  |  |  | $1.36 |  |  | Table 1, panel Value of AI assistance, col Creative story - AI-Primary, row Low writing confidence |
| T2 | C |  | Value of AI assistance | High writing confidence |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row High writing confidence |
| T2 | T1 | C | Value of AI assistance | High writing confidence |  | main | ✓ |  |  |  | -$0.36 |  |  | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row High writing confidence |
| T2 | T2 | C | Value of AI assistance | High writing confidence |  | main | ✓ |  |  |  | $1.01 |  |  | Table 1, panel Value of AI assistance, col Creative story - AI-Primary, row High writing confidence |
| T2 | C |  | Value of AI assistance | Low familiarity with ChatGPT |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row Low familiarity with ChatGPT |
| T2 | T1 | C | Value of AI assistance | Low familiarity with ChatGPT |  | main | ✓ |  |  |  | -$0.27 |  |  | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row Low familiarity with ChatGPT |
| T2 | T2 | C | Value of AI assistance | Low familiarity with ChatGPT |  | main | ✓ |  |  |  | $1.31 |  |  | Table 1, panel Value of AI assistance, col Creative story - AI-Primary, row Low familiarity with ChatGPT |
| T2 | C |  | Value of AI assistance | High familiarity with ChatGPT |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row High familiarity with ChatGPT |
| T2 | T1 | C | Value of AI assistance | High familiarity with ChatGPT |  | main | ✓ |  |  |  | $0.24 |  |  | Table 1, panel Value of AI assistance, col Creative story - Human-Primary, row High familiarity with ChatGPT |
| T2 | T2 | C | Value of AI assistance | High familiarity with ChatGPT |  | main | ✓ |  |  |  | $1.22 |  |  | Table 1, panel Value of AI assistance, col Creative story - AI-Primary, row High familiarity with ChatGPT |
| T2 | C |  | Cognitive load | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A4, col DV1, row Human-Primary |
| T2 | T1 | C | Cognitive load | full sample |  | main | ✓ |  |  |  | 0.31 | 0.18 |  | Table A4, col DV1, row Human-Primary |
| T2 | T2 | C | Cognitive load | full sample |  | main | ✓ |  |  |  | -0.10 | 0.16 |  | Table A4, col DV1, row AI-Primary |
| T2 | C |  | Satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A4, col DV2, row Human-Primary |
| T2 | T1 | C | Satisfaction | full sample |  | main | ✓ |  |  |  | 0.16 | 0.15 |  | Table A4, col DV2, row Human-Primary |
| T2 | T2 | C | Satisfaction | full sample |  | main | ✓ |  |  |  | 0.04 | 0.13 |  | Table A4, col DV2, row AI-Primary |
| T2 | C |  | Enjoyment | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A4, col DV3, row Human-Primary |
| T2 | T1 | C | Enjoyment | full sample |  | main | ✓ |  |  |  | 0.09 | 0.18 |  | Table A4, col DV3, row Human-Primary |
| T2 | T2 | C | Enjoyment | full sample |  | main | ✓ |  |  |  | -0.10 | 0.16 |  | Table A4, col DV3, row AI-Primary |
| T2 | C |  | Ease | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A4, col DV4, row Human-Primary |
| T2 | T1 | C | Ease | full sample |  | main | ✓ |  |  |  | 0.06 | 0.19 |  | Table A4, col DV4, row Human-Primary |
| T2 | T2 | C | Ease | full sample |  | main | ✓ |  |  |  | 0.25 | 0.16 |  | Table A4, col DV4, row AI-Primary |
| T2 | C |  | Ability of self-expression | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A4, col DV5, row Human-Primary |
| T2 | T1 | C | Ability of self-expression | full sample |  | main | ✓ |  |  |  | 0.01 | 0.17 |  | Table A4, col DV5, row Human-Primary |
| T2 | T2 | C | Ability of self-expression | full sample |  | main | ✓ |  |  |  | -0.24 | 0.15 |  | Table A4, col DV5, row AI-Primary |
| T2 | C |  | Quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A4, col DV6, row Human-Primary |
| T2 | T1 | C | Quality | full sample |  | main | ✓ |  |  |  | 0.12 | 0.16 |  | Table A4, col DV6, row Human-Primary |
| T2 | T2 | C | Quality | full sample |  | main | ✓ |  |  |  | 0.01 | 0.14 |  | Table A4, col DV6, row AI-Primary |
| T2 | C |  | Ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A4, col DV7, row Human-Primary |
| T2 | T1 | C | Ownership | full sample |  | main | ✓ |  |  |  | -0.20 | 0.19 |  | Table A4, col DV7, row Human-Primary |
| T2 | T2 | C | Ownership | full sample |  | main | ✓ |  |  |  | -0.75*** | 0.17 | <0.001 | Table A4, col DV7, row AI-Primary |
| T2 | C |  | Pride | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A4, col DV8, row Human-Primary |
| T2 | T1 | C | Pride | full sample |  | main | ✓ |  |  |  | 0.30 | 0.18 |  | Table A4, col DV8, row Human-Primary |
| T2 | T2 | C | Pride | full sample |  | main | ✓ |  |  |  | -0.06 | 0.16 |  | Table A4, col DV8, row AI-Primary |
| T2 | C |  | Uniqueness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A4, col DV9, row Human-Primary |
| T2 | T1 | C | Uniqueness | full sample |  | main | ✓ |  |  |  | -0.15 | 0.19 |  | Table A4, col DV9, row Human-Primary |
| T2 | T2 | C | Uniqueness | full sample |  | main | ✓ |  |  |  | -0.35* | 0.17 | <0.05 | Table A4, col DV9, row AI-Primary |
| T2 | C |  | Change of confidence in argument writing | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col DV10, row Human-Primary |
| T2 | T1 | C | Change of confidence in argument writing | full sample |  | main | ✓ |  |  |  | 0.06 | 0.15 |  | Table A5, col DV10, row Human-Primary |
| T2 | T2 | C | Change of confidence in argument writing | full sample |  | main | ✓ |  |  |  | 0.50*** | 0.13 | <0.001 | Table A5, col DV10, row AI-Primary |
| T2 | C |  | Change of confidence in creative writing | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col DV11, row Human-Primary |
| T2 | T1 | C | Change of confidence in creative writing | full sample |  | main | ✓ |  |  |  | -0.05 | 0.15 |  | Table A5, col DV11, row Human-Primary |
| T2 | T2 | C | Change of confidence in creative writing | full sample |  | main | ✓ |  |  |  | 0.12 | 0.13 |  | Table A5, col DV11, row AI-Primary |
| T2 | C |  | Change of confidence in other writing | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col DV12, row Human-Primary |
| T2 | T1 | C | Change of confidence in other writing | full sample |  | main | ✓ |  |  |  | 0.08 | 0.11 |  | Table A5, col DV12, row Human-Primary |
| T2 | T2 | C | Change of confidence in other writing | full sample |  | main | ✓ |  |  |  | 0.47*** | 0.1 | <0.001 | Table A5, col DV12, row AI-Primary |
| T2 | C |  | Accountability: Deceptive content | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col DV13, row Human-Primary |
| T2 | T1 | C | Accountability: Deceptive content | full sample |  | main | ✓ |  |  |  | -0.39* | 0.18 | <0.05 | Table A5, col DV13, row Human-Primary |
| T2 | T2 | C | Accountability: Deceptive content | full sample |  | main | ✓ |  |  |  | -0.45** | 0.16 | <0.01 | Table A5, col DV13, row AI-Primary |
| T2 | C |  | Accountability: Plagiarism | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col DV14, row Human-Primary |
| T2 | T1 | C | Accountability: Plagiarism | full sample |  | main | ✓ |  |  |  | -0.38 | 0.22 |  | Table A5, col DV14, row Human-Primary |
| T2 | T2 | C | Accountability: Plagiarism | full sample |  | main | ✓ |  |  |  | -0.32 | 0.2 |  | Table A5, col DV14, row AI-Primary |
| T2 | C |  | Accountability: Privacy invasion | full sample |  | reference | ✓ |  | 2.47 |  |  |  |  | Table A5, col DV15, row Human-Primary |
| T2 | T1 | C | Accountability: Privacy invasion | full sample |  | main | ✓ |  |  |  | -0.51* | 0.22 | * | Table A5, col DV15, row Human-Primary |
| T2 | T2 | C | Accountability: Privacy invasion | full sample |  | main | ✓ |  |  |  | -0.33 | 0.2 |  | Table A5, col DV15, row AI-Primary |
| T2 | C |  | Accountability: Discrimination | full sample |  | reference | ✓ |  | 2.6 |  |  |  |  | Table A5, col DV16, row Human-Primary |
| T2 | T1 | C | Accountability: Discrimination | full sample |  | main | ✓ |  |  |  | -0.35 | 0.22 |  | Table A5, col DV16, row Human-Primary |
| T2 | T2 | C | Accountability: Discrimination | full sample |  | main | ✓ |  |  |  | -0.17 | 0.19 |  | Table A5, col DV16, row AI-Primary |
| T2 | C |  | Completion time | full sample |  | reference | ✓ |  | 3.77 |  |  |  |  | Table A5, col DV17, row Human-Primary |
| T2 | T1 | C | Completion time | full sample |  | main | ✓ |  |  |  | -0.80 | 1.59 |  | Table A5, col DV17, row Human-Primary |
| T2 | T2 | C | Completion time | full sample |  | main | ✓ |  |  |  | -1.54 | 1.42 |  | Table A5, col DV17, row AI-Primary |
| T2 | C |  | Grammar and spelling | full sample |  | reference | ✓ |  | 5.88 |  |  |  |  | Table A5, col DV18, row Human-Primary |
| T2 | T1 | C | Grammar and spelling | full sample |  | main | ✓ |  |  |  | -2.17*** | 0.63 | < 0.01 | Table A5, col DV18, row Human-Primary |
| T2 | T2 | C | Grammar and spelling | full sample |  | main | ✓ |  |  |  | -1.60** | 0.56 | < 0.01 | Table A5, col DV18, row AI-Primary |
| T2 | C |  | Content coherence | full sample |  | reference | ✓ |  | 0.29 |  |  |  |  | Table A5, col DV19, row Human-Primary |
| T2 | T1 | C | Content coherence | full sample |  | main | ✓ |  |  |  | -0.01 | 0.02 |  | Table A5, col DV19, row Human-Primary |
| T2 | T2 | C | Content coherence | full sample |  | main | ✓ |  |  |  | -0.01 | 0.02 |  | Table A5, col DV19, row AI-Primary |
| T2 | C |  | Diversity: Remote clique score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C | Diversity: Remote clique score | full sample |  | main | ✓ |  |  |  |  |  | 0.021 | text |
| T2 | C |  | Diversity: Chamfer distance score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C | Diversity: Chamfer distance score | full sample |  | main | ✓ |  |  |  |  |  | 0.043 | text |
| T2 | T2 |  | Cognitive load | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | T2 | Cognitive load | full sample |  | main | ✓ |  |  |  |  |  | 0.022 | text |
| T2 | T1 |  | Diversity: Remote clique score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | T1 | Diversity: Remote clique score | full sample |  | main | ✓ |  |  |  |  |  | 0.042 | text |
| T3 | C |  | Value of AI assistance | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C | Value of AI assistance | full sample |  | main | ✓ |  |  |  | $0.10 |  |  | text |
| T3 | T2 | C | Value of AI assistance | full sample |  | main | ✓ |  |  |  | $0.85 |  |  | text |

### Checks: 50 failing, 222 warnings

- **fail** `tasks[0].results[69].stats` quote_not_found: quote not found in the PDF text (p. 23): "Row Human-Primary, column DV19"
- **fail** `tasks[0].results[70].stats` quote_not_found: quote not found in the PDF text (p. 23): "Row Human-Primary, column DV19"
- **fail** `tasks[0].results[70].effect` quote_not_found: quote not found in the PDF text (p. 23): "Row Human-Primary, column DV19"
- **fail** `tasks[0].results[71].stats` quote_not_found: quote not found in the PDF text (p. 23): "Row AI-Primary, column DV19"
- **fail** `tasks[0].results[71].effect` quote_not_found: quote not found in the PDF text (p. 23): "Row AI-Primary, column DV19"
- **fail** `tasks[1].results[57].stats` quote_not_found: quote not found in the PDF text (p. 25): "Row Human-Primary, column DV15"
- **fail** `tasks[1].results[58].stats` quote_not_found: quote not found in the PDF text (p. 25): "Row Human-Primary, column DV15"
- **fail** `tasks[1].results[58].effect` quote_not_found: quote not found in the PDF text (p. 25): "Row Human-Primary, column DV15"
- **fail** `tasks[1].results[59].stats` quote_not_found: quote not found in the PDF text (p. 25): "Row AI-Primary, column DV15"
- **fail** `tasks[1].results[59].effect` quote_not_found: quote not found in the PDF text (p. 25): "Row AI-Primary, column DV15"
- **fail** `tasks[1].results[69].stats` quote_not_found: quote not found in the PDF text (p. 25): "Row Human-Primary, column DV19"
- **fail** `tasks[1].results[70].stats` quote_not_found: quote not found in the PDF text (p. 25): "Row Human-Primary, column DV19"
- **fail** `tasks[1].results[70].effect` quote_not_found: quote not found in the PDF text (p. 25): "Row Human-Primary, column DV19"
- **fail** `tasks[1].results[71].stats` quote_not_found: quote not found in the PDF text (p. 25): "Row AI-Primary, column DV19"
- **fail** `tasks[1].results[71].effect` quote_not_found: quote not found in the PDF text (p. 25): "Row AI-Primary, column DV19"
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 2.23 does not appear in its quote
- **fail** `tasks[0].results[61].effect:effect_value` number_not_in_quote: effect_value = -0.26 does not appear in its quote
- **fail** `tasks[0].results[61].effect:se` number_not_in_quote: se = 0.22 does not appear in its quote
- **fail** `tasks[0].results[62].effect:effect_value` number_not_in_quote: effect_value = -0.6 does not appear in its quote
- **fail** `tasks[0].results[62].effect:se` number_not_in_quote: se = 0.19 does not appear in its quote
- **fail** `tasks[0].results[63].stats:mean` number_not_in_quote: mean = 10.14 does not appear in its quote
- **fail** `tasks[0].results[64].effect:effect_value` number_not_in_quote: effect_value = 0.92 does not appear in its quote
- **fail** `tasks[0].results[64].effect:se` number_not_in_quote: se = 1.44 does not appear in its quote
- **fail** `tasks[0].results[65].effect:effect_value` number_not_in_quote: effect_value = -3.79 does not appear in its quote
- **fail** `tasks[0].results[65].effect:se` number_not_in_quote: se = 1.29 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 6.84 does not appear in its quote
- **fail** `tasks[0].results[67].effect:effect_value` number_not_in_quote: effect_value = -2.86 does not appear in its quote
- **fail** `tasks[0].results[68].effect:effect_value` number_not_in_quote: effect_value = -2.56 does not appear in its quote
- **fail** `tasks[0].results[69].stats:mean` number_not_in_quote: mean = 0.26 does not appear in its quote
- **fail** `tasks[0].results[70].effect:effect_value` number_not_in_quote: effect_value = -0.018 does not appear in its quote
- **fail** `tasks[0].results[71].effect:effect_value` number_not_in_quote: effect_value = 0.01 does not appear in its quote
- **fail** `tasks[1].results[57].stats:mean` number_not_in_quote: mean = 2.47 does not appear in its quote
- **fail** `tasks[1].results[58].effect:effect_value` number_not_in_quote: effect_value = -0.51 does not appear in its quote
- **fail** `tasks[1].results[59].effect:effect_value` number_not_in_quote: effect_value = -0.33 does not appear in its quote
- **fail** `tasks[1].results[60].stats:mean` number_not_in_quote: mean = 2.6 does not appear in its quote
- **fail** `tasks[1].results[61].effect:effect_value` number_not_in_quote: effect_value = -0.35 does not appear in its quote
- **fail** `tasks[1].results[61].effect:se` number_not_in_quote: se = 0.22 does not appear in its quote
- **fail** `tasks[1].results[62].effect:effect_value` number_not_in_quote: effect_value = -0.17 does not appear in its quote
- **fail** `tasks[1].results[62].effect:se` number_not_in_quote: se = 0.19 does not appear in its quote
- **fail** `tasks[1].results[63].stats:mean` number_not_in_quote: mean = 3.77 does not appear in its quote
- **fail** `tasks[1].results[64].effect:effect_value` number_not_in_quote: effect_value = -0.8 does not appear in its quote
- **fail** `tasks[1].results[64].effect:se` number_not_in_quote: se = 1.59 does not appear in its quote
- **fail** `tasks[1].results[65].effect:effect_value` number_not_in_quote: effect_value = -1.54 does not appear in its quote
- **fail** `tasks[1].results[65].effect:se` number_not_in_quote: se = 1.42 does not appear in its quote
- **fail** `tasks[1].results[66].stats:mean` number_not_in_quote: mean = 5.88 does not appear in its quote
- **fail** `tasks[1].results[67].effect:effect_value` number_not_in_quote: effect_value = -2.17 does not appear in its quote
- **fail** `tasks[1].results[68].effect:effect_value` number_not_in_quote: effect_value = -1.6 does not appear in its quote
- **fail** `tasks[1].results[69].stats:mean` number_not_in_quote: mean = 0.29 does not appear in its quote
- **fail** `tasks[1].results[70].effect:effect_value` number_not_in_quote: effect_value = -0.01 does not appear in its quote
- **fail** `tasks[1].results[71].effect:effect_value` number_not_in_quote: effect_value = -0.01 does not appear in its quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.12 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:se` number_on_page_not_in_quote: se = 0.22 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 0.23 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:se` number_on_page_not_in_quote: se = 0.95 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:se` number_on_page_not_in_quote: se = 0.85 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].effect:se` number_on_page_not_in_quote: se = 0.016 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[1].results[25].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[1].results[28].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[1].results[29].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[1].results[32].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[1].results[34].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[1].results[35].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[1].results[37].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[1].results[38].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[1].results[40].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[1].results[41].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[1].results[43].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[1].results[44].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[1].results[46].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[1].results[47].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[1].results[49].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[1].results[50].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[1].results[52].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[1].results[53].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[1].results[55].effect:se` number_on_page_not_in_quote: se = 0.22 is on the cited page but not in the quote
- **warn** `tasks[1].results[56].effect:se` number_on_page_not_in_quote: se = 0.2 is on the cited page but not in the quote
- **warn** `tasks[1].results[58].effect:se` number_on_page_not_in_quote: se = 0.22 is on the cited page but not in the quote
- **warn** `tasks[1].results[59].effect:se` number_on_page_not_in_quote: se = 0.2 is on the cited page but not in the quote
- **warn** `tasks[1].results[67].effect:se` number_on_page_not_in_quote: se = 0.63 is on the cited page but not in the quote
- **warn** `tasks[1].results[68].effect:se` number_on_page_not_in_quote: se = 0.56 is on the cited page but not in the quote
- **warn** `tasks[1].results[70].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[1].results[71].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `estimates[est_t1_hp_cog]` number_not_in_source_row: p_value = 0.032 is not in the cited row “Human-Primary” nor its SE row
- …
