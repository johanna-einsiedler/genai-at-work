# Split extraction, a trial — The Cost of Generative AI Collaboration Strategies to the Psychological Experience of Work (973b1a36d094)

Four passes run 2026-11-17 23:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 184,813 input and 117,194 output tokens, about $1.78. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Podcast Pitch Generation | Participants were asked to write a 200-250 word pitch for a new podcast covering various topics, which was evaluated by third-party judges. | 601 participants from Prolific | p. 6 ✓ “For this survey, please generate a short pitch (200-250 words) for a new” |
| T2 | Lesson Plan Creation | Teachers were asked to create a lesson plan for a class they would likely teach, evaluated by third-party judges on clear objectives, content quality, feasibility, and student appeal. | 698 teachers from Prolific | p. 15 ✓ “They read about the task, creating a short lesson plan for a 45-50 minute class.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | GenAI Editor | Participants drafted their own pitch, which was then sent to GenAI for editing. | Participants from Prolific randomly assigned to this strategy |  |  | p. 7 ✓ “Participants who were assigned to use GenAI to edit were asked to draft their podcast pitch.” |
| T1 | T1 |  |  | GenAI Drafter | GenAI drafted the pitch, and participants could make edits to it. | Participants from Prolific randomly assigned to this strategy |  |  | p. 7 ✓ “Participants who were assigned to use GenAI to draft read GenAI’s draft. They could make as many or as few edits as they wanted” |
| C2 | T2 | yes | no_ai_concurrent | Control | Participants wrote their lesson plan without any GenAI assistance. | Teachers assigned to the control condition | 231 | p. 15 ✓ “Participants were randomly assigned to either the control condition (n = 231; 33.1%)” | p. 16 ✓ “Participants in the control condition were instructed to write their lesson plan. They did not read any information about GenAI assistance.” |
| C3 | T2 | yes | other_ai | GenAI Editor | Participants chose to draft their own lesson plan and have GenAI edit it. | Teachers who chose the editor strategy |  |  | p. 16 ✓ “Participants who chose to use GenAI as an editor were asked to draft their own lesson plan.” |
| T2 | T2 |  |  | GenAI Drafter | Participants chose to have GenAI draft the lesson plan and they edited it. | Teachers who chose the drafter strategy |  |  | p. 16 ✓ “Participants who chose to have GenAI draft read GenAI’s draft and made as many or as few edits as they wanted” |
| T3 | T2 |  |  | Retrospective GenAI Editor | Lesson plans from the control condition were input into GenAI for editing without user knowledge or involvement. | Control group lesson plans |  |  | p. 27 ✓ “We input lesson plans from our control condition to GenAI for editing. Thus, we created a new GenAI collaboration strategy” |
| C4 | T2 | yes | ai_alone | GenAI Only | Draft produced by GenAI without any human editing. | GenAI drafts |  |  | p. 28 ✓ “we revisited the GenAI drafter condition and analyzed the draft produced by GenAI. The GenAI only strategy produced higher quality plans” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_prod | Productivity | ratio (log-transformed) | up | performance | completion_share | productivity_time | worker | Calculated by dividing the average judge score on the final deliverable by the total time taken. | p. 8 ✓ “We calculated the productivity score by dividing the average judge score on the final pitch and dividing it by the total time” |
| out_score | Average Judge Score | 0 to 8 scale | up | performance | rating | productivity_quality | output | Averaged scores across three judges evaluating specific criteria, rescaled to 0 to 8. | p. 8 ✓ “For each pitch, we created the average judge score by averaging the scores across the three judges and rescaling them to a scale from 0 to 8.” |
| out_time | Total Time / Time On Task | minutes (log-transformed) | down | performance | duration | productivity_time | worker | Time it took to complete the survey or the task. | p. 8 ✓ “Total time was calculated using the time it took to complete the survey.” |
| out_control | Feelings of Control | 0 to 100 scale | up | subjective |  | secondary_outcome | worker | Self-reported perceived control. | p. 7 ✓ “Participants answered the following: “How much control do you feel you had over the pitch?” on a scale from 0% (No Control) to 100% (Complete Control)” |
| out_resp | Feelings of Responsibility | 0 to 100 scale | up | subjective |  | secondary_outcome | worker | Self-reported perceived responsibility for the output score. | p. 7 ✓ ““How much responsibility do you feel for your score by the judges on this pitch (versus feeling like ChatGPT is responsible)?” on a scale from 0” |
| out_creat | Feelings of Creativity | 0 to 100 scale | up | subjective |  | secondary_outcome | worker | Self-reported amount of creativity used. | p. 7 ✓ ““How much creativity do you feel you used for this pitch?” on a scale from 0 (No Creativity) to 100 (All of My Creativity).” |
| out_words | Number of Words | count | neutral | performance | other | other | output | Calculated the number of words in the final text. | p. 8 ✓ “Finally, we calculated the number of words in each podcast pitch and the similarity between the initial and final versions using text similarity measures.” |
| out_delta_words | Change in Words (Delta Words) | count | neutral | performance | other | other | output | Calculated the difference in length between the initial and final deliverables. | p. 12 ✓ “we calculated the difference in length between the initial and final deliverables, GenAI added an average of 99 words” |
| out_cosine | Cosine Difference | 0 to 1 scale | neutral | performance | other | other | output | Text similarity measures comparing initial and final versions. | p. 12 ✓ “the initial and final versions were more dissimilar when GenAI edited... A cosine difference equal to 1 means completely different texts, 0 means the same text.” |
| out_delta_score | Delta Average Judge Score | 0 to 8 scale | up | performance | rating | productivity_quality | output | Improvement in the average judge score from the initial to the final deliverable. | p. 12 ✓ “when we measured the improvement in the average judge score from the initial to the final deliverable, people’s edits did not improve the proposal’s average judge score” |
| out_motivate | Motivation to Use Strategy | 0 to 100% scale | up | subjective |  | adoption_usage | worker | Self-reported likelihood of using the employed strategy again. | p. 16 ✓ “Specifically, we asked “How motivated are you to generate lesson plans using the strategy you employed during your session?”” |
| out_likely_use | Likelihood of Using Lesson Plan | 0 to 100% scale | up | subjective |  | adoption_usage | worker | Self-reported likelihood of using the generated lesson plan in class. | p. 16 ✓ “and, “How likely are you to use the final lesson plan you generated in this session in your class?”” |
| out_frustration | Frustration | 0 to 100 scale | down | subjective |  | secondary_outcome | worker | Self-reported level of frustration with the process. | p. 16 ✓ “We also asked “How frustrated were you with this process?” on a 0 (not at all) to 100 (extremely) scale.” |
| out_objectives | Number of Objectives | count | up | performance | other | productivity_quality | output | Amount of learning objectives identified in the final plan. | p. 24 ✓ “∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001 to draft (versus to edit), the final lesson plan included 0.6 more learning objectives” |
| out_write_time | Write Time | minutes | down | performance | duration | productivity_time | worker | Time parsing into components, analyzing the writing component. | p. 23 ✓ “We deconstructed time into three components: writing, reviewing GenAI output, and editing GenAI output” |
| out_pred_score | Predicted vs Actual Score Change | 0 to 8 scale difference | neutral | subjective |  | secondary_outcome | worker | Difference between user's predicted score change and the actual score change. | p. 25 ✓ “Interestingly, people were accurate in predicting the value added from GenAI when they used GenAI to edit” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T1 | T1 vs C | out_prod | full sample |  | ai_variant |  | Table 2, Table 11, Table 18, Figure 1 | In t1, e1_t versus e1_c on out_prod, for full sample | p. 9 ✗ “It did not matter whether GenAI was used as a drafter or whether the topic expertise was high” |
| est_2 | T1 | T1 vs C | out_score | full sample |  | ai_variant |  | Table 2, Table 4, Table 12, Table 18, Figure 1 | In t1, e1_t versus e1_c on out_score, for full sample | p. 9 ✓ “the average judge score was similar between the GenAI collaboration strategies” |
| est_3 | T1 | T1 vs C | out_time | full sample |  | ai_variant |  | Table 2, Table 13, Table 18, Figure 1 | In t1, e1_t versus e1_c on out_time, for full sample | p. 9 ✓ “using GenAI as a drafter decreased total time” |
| est_4 | T1 | T1 vs C | out_control | full sample |  | ai_variant |  | Table 3, Table 14, Table 19, Figure 2 | In t1, e1_t versus e1_c on out_control, for full sample | p. 9 ✓ “Using GenAI as a drafter rather than as an editor resulted in lower feelings of control” |
| est_5 | T1 | T1 vs C | out_resp | full sample |  | ai_variant |  | Table 3, Table 15, Table 19, Figure 2 | In t1, e1_t versus e1_c on out_resp, for full sample | p. 9 ✓ “Using GenAI as a drafter rather than as an editor resulted in lower feelings of control (see Table” |
| est_6 | T1 | T1 vs C | out_creat | full sample |  | ai_variant |  | Table 3, Table 16, Table 19, Figure 2 | In t1, e1_t versus e1_c on out_creat, for full sample | p. 9 ✓ “Using GenAI as a drafter rather than as an editor resulted in lower feelings of control (see Table” |
| est_7 | T1 | T1 vs C | out_words | full sample |  | ai_variant |  | Table 4 | In t1, e1_t versus e1_c on out_words, for full sample | p. 12 ✓ “Using GenAI as a drafter produced shorter final versions compared to using GenAI as an editor” |
| est_8 | T1 | T1 vs C | out_delta_words | full sample |  | ai_variant |  | Table 4 | In t1, e1_t versus e1_c on out_delta_words, for full sample | p. 12 ✓ “GenAI added more words when editing than people did” |
| est_9 | T1 | T1 vs C | out_cosine | full sample |  | ai_variant |  | Table 4 | In t1, e1_t versus e1_c on out_cosine, for full sample | p. 12 ✓ “the initial and final versions were more dissimilar2 when GenAI edited” |
| est_10 | T1 | T1 vs C | out_delta_score | full sample |  | ai_variant |  | Table 4 | In t1, e1_t versus e1_c on out_delta_score, for full sample | p. 12 ✓ “people’s edits did not improve the proposal’s average judge score as much as GenAI’s edits did” |
| est_11 | T2 | C3 vs C2 | out_prod | full sample |  | ai_vs_no_ai |  | Table 6, Table 20, Table 37, Figure 3 | In t2, e2_editor versus e2_c on out_prod, for full sample | p. 18 ✓ “As predicted, people who used GenAI were more productive than those who did not use GenAI” |
| est_12 | T2 | C3 vs C2 | out_score | full sample |  | ai_vs_no_ai |  | Table 6, Table 22, Table 37, Figure 3 | In t2, e2_editor versus e2_c on out_score, for full sample | p. 18 ✓ “The productivity gain we found due to the presence of GenAI was driven by the increase in average judge score” |
| est_13 | T2 | C3 vs C2 | out_time | full sample |  | ai_vs_no_ai |  | Table 6, Table 24, Table 37, Figure 3 | In t2, e2_editor versus e2_c on out_time, for full sample | p. 18 ✓ “Counter to our prediction, teachers did not save time by using GenAI relative to not using it” |
| est_14 | T2 | C3 vs C2 | out_control | full sample |  | ai_vs_no_ai |  | Table 7, Table 25, Table 38, Figure 4 | In t2, e2_editor versus e2_c on out_control, for full sample | p. 20 ✓ “They experienced less control and responsibility when using GenAI” |
| est_15 | T2 | C3 vs C2 | out_resp | full sample |  | ai_vs_no_ai |  | Table 7, Table 26, Table 38, Figure 4 | In t2, e2_editor versus e2_c on out_resp, for full sample | p. 20 ✓ “They experienced less control and responsibility when using GenAI” |
| est_16 | T2 | C3 vs C2 | out_creat | full sample |  | ai_vs_no_ai |  | Table 7, Table 27, Table 38, Figure 4 | In t2, e2_editor versus e2_c on out_creat, for full sample | p. 20 ✓ “GenAI Collaboration did not impact people’s feelings of creativity” |
| est_17 | T2 | C3 vs C2 | out_motivate | full sample |  | ai_vs_no_ai |  | Table 8 | In t2, e2_editor versus e2_c on out_motivate, for full sample | p. 21 ✓ “People were similarly motivated to continue using their assigned or chosen strategy in creating the plan, regardless of whether they used GenAI or how they used it” |
| est_18 | T2 | C3 vs C2 | out_likely_use | full sample |  | ai_vs_no_ai |  | Table 8 | In t2, e2_editor versus e2_c on out_likely_use, for full sample | p. 21 ✓ “Importantly, teachers reported that they were less likely to use their lesson plan in the classroom when they used GenAI, compared to when they did not” |
| est_19 | T2 | C3 vs C2 | out_frustration | full sample |  | ai_vs_no_ai |  | Table 30 | In t2, e2_editor versus e2_c on out_frustration, for full sample | p. 22 ✓ “Using GenAI to edit resulted in feeling less frustrated compared to the control” |
| est_20 | T2 | C3 vs C2 | out_words | full sample |  | ai_vs_no_ai |  | Table 10 | In t2, e2_editor versus e2_c on out_words, for full sample | p. 23 ✓ “those using GenAI (regardless of strategy) produced lesson plans with 206 more words” |
| est_21 | T2 | C3 vs C2 | out_objectives | full sample |  | ai_vs_no_ai |  | Table 10 | In t2, e2_editor versus e2_c on out_objectives, for full sample | p. 23 ✓ “those using GenAI (regardless of strategy) produced lesson plans with 206 more words” |
| est_22 | T2 | C3 vs C2 | out_write_time | full sample |  | ai_vs_no_ai |  | Table 29 | In t2, e2_editor versus e2_c on out_write_time, for full sample | p. 23 ✓ “their work, spent 5.62 minutes writing (less than those without GenAI” |
| est_23 | T2 | T2 vs C2 | out_prod | full sample |  | ai_vs_no_ai |  | Table 6, Table 20, Table 37, Figure 3 | In t2, e2_drafter versus e2_c on out_prod, for full sample | p. 18 ✓ “As predicted, people who used GenAI were more productive than those who did not use GenAI” |
| est_24 | T2 | T2 vs C2 | out_score | full sample |  | ai_vs_no_ai |  | Table 6, Table 22, Table 37, Figure 3 | In t2, e2_drafter versus e2_c on out_score, for full sample | p. 18 ✓ “The productivity gain we found due to the presence of GenAI was driven by the increase in average judge score” |
| est_25 | T2 | T2 vs C2 | out_time | full sample |  | ai_vs_no_ai |  | Table 6, Table 24, Table 37, Figure 3 | In t2, e2_drafter versus e2_c on out_time, for full sample | p. 18 ✓ “Counter to our prediction, teachers did not save time by using GenAI relative to not using it” |
| est_26 | T2 | T2 vs C2 | out_control | full sample |  | ai_vs_no_ai |  | Table 7, Table 25, Table 38, Figure 4 | In t2, e2_drafter versus e2_c on out_control, for full sample | p. 20 ✓ “They experienced less control and responsibility when using GenAI” |
| est_27 | T2 | T2 vs C2 | out_resp | full sample |  | ai_vs_no_ai |  | Table 7, Table 26, Table 38, Figure 4 | In t2, e2_drafter versus e2_c on out_resp, for full sample | p. 20 ✓ “They experienced less control and responsibility when using GenAI” |
| est_28 | T2 | T2 vs C2 | out_creat | full sample |  | ai_vs_no_ai |  | Table 7, Table 27, Table 38, Figure 4 | In t2, e2_drafter versus e2_c on out_creat, for full sample | p. 20 ✓ “GenAI Collaboration did not impact people’s feelings of creativity” |
| est_29 | T2 | T2 vs C2 | out_motivate | full sample |  | ai_vs_no_ai |  | Table 8 | In t2, e2_drafter versus e2_c on out_motivate, for full sample | p. 21 ✓ “People were similarly motivated to continue using their assigned or chosen strategy in creating the plan, regardless of whether they used GenAI or how they used it” |
| est_30 | T2 | T2 vs C2 | out_likely_use | full sample |  | ai_vs_no_ai |  | Table 8 | In t2, e2_drafter versus e2_c on out_likely_use, for full sample | p. 21 ✓ “Importantly, teachers reported that they were less likely to use their lesson plan in the classroom when they used GenAI, compared to when they did not” |
| est_31 | T2 | T2 vs C2 | out_frustration | full sample |  | ai_vs_no_ai |  | Table 30 | In t2, e2_drafter versus e2_c on out_frustration, for full sample | p. 22 ✓ “Using GenAI to edit resulted in feeling less frustrated compared to the control” |
| est_32 | T2 | T2 vs C2 | out_words | full sample |  | ai_vs_no_ai |  | Table 10 | In t2, e2_drafter versus e2_c on out_words, for full sample | p. 23 ✓ “those using GenAI (regardless of strategy) produced lesson plans with 206 more words” |
| est_33 | T2 | T2 vs C2 | out_objectives | full sample |  | ai_vs_no_ai |  | Table 10 | In t2, e2_drafter versus e2_c on out_objectives, for full sample | p. 23 ✓ “those using GenAI (regardless of strategy) produced lesson plans with 206 more words” |
| est_34 | T2 | T2 vs C3 | out_prod | full sample |  | ai_variant |  | Table 6, Table 20, Table 37, Figure 3 | In t2, e2_drafter versus e2_editor on out_prod, for full sample | p. 18 ✓ “teachers were similarly productive regardless of whether GenAI drafted or edited lesson plans” |
| est_35 | T2 | T2 vs C3 | out_score | full sample |  | ai_variant |  | Table 6, Table 22, Table 23, Table 37, Figure 3 | In t2, e2_drafter versus e2_editor on out_score, for full sample | p. 18 ✓ “the two collaboration strategies produced similar average judge scores” |
| est_36 | T2 | T2 vs C3 | out_time | full sample |  | ai_variant |  | Table 6, Table 24, Table 37, Figure 3 | In t2, e2_drafter versus e2_editor on out_time, for full sample | p. 18 ✓ “the two collaboration strategies produced similar average judge scores... and similar amount of time on task” |
| est_37 | T2 | T2 vs C3 | out_control | full sample |  | ai_variant |  | Table 7, Table 25, Table 38, Figure 4 | In t2, e2_drafter versus e2_editor on out_control, for full sample | p. 20 ✓ “People experienced similar feelings of control between the two GenAI collaboration strategies” |
| est_38 | T2 | T2 vs C3 | out_resp | full sample |  | ai_variant |  | Table 7, Table 26, Table 38, Figure 4 | In t2, e2_drafter versus e2_editor on out_resp, for full sample | p. 20 ✓ “They felt less responsible and creative when using GenAI to draft than edit” |
| est_39 | T2 | T2 vs C3 | out_creat | full sample |  | ai_variant |  | Table 7, Table 27, Table 38, Figure 4 | In t2, e2_drafter versus e2_editor on out_creat, for full sample | p. 20 ✓ “They felt less responsible and creative when using GenAI to draft than edit” |
| est_40 | T2 | T2 vs C3 | out_motivate | full sample |  | ai_variant |  | Table 8 | In t2, e2_drafter versus e2_editor on out_motivate, for full sample | p. 21 ✓ “People were similarly motivated to continue using their assigned or chosen strategy in creating the plan, regardless of whether they used GenAI or how they used it” |
| est_41 | T2 | T2 vs C3 | out_likely_use | full sample |  | ai_variant |  | Table 8 | In t2, e2_drafter versus e2_editor on out_likely_use, for full sample | p. 21 ✓ “Importantly, teachers reported that they were less likely to use their lesson plan in the classroom when they used GenAI, compared to when they did not” |
| est_42 | T2 | T2 vs C3 | out_frustration | full sample |  | ai_variant |  | Table 30 | In t2, e2_drafter versus e2_editor on out_frustration, for full sample | p. 22 ✓ “People felt similarly frustrated with using GenAI to edit versus to draft” |
| est_43 | T2 | T2 vs C3 | out_words | full sample |  | ai_variant |  | Table 10 | In t2, e2_drafter versus e2_editor on out_words, for full sample | p. 24 ✓ “the two strategies produced final lesson plans that were similar in length, controlling for all covariates” |
| est_44 | T2 | T2 vs C3 | out_objectives | full sample |  | ai_variant |  | Table 10 | In t2, e2_drafter versus e2_editor on out_objectives, for full sample | p. 24 ✓ “∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001 to draft (versus to edit), the final lesson plan included 0.6 more learning objectives” |
| est_45 | T2 | T2 vs C3 | out_delta_words | full sample |  | ai_variant |  | Table 10 | In t2, e2_drafter versus e2_editor on out_delta_words, for full sample | p. 25 ✓ “when GenAI edited the person’s draft, it added 185 more words, whereas when people edited the GenAI draft, they reduced the number of words by 80” |
| est_46 | T2 | T2 vs C3 | out_cosine | full sample |  | ai_variant |  | Table 10 | In t2, e2_drafter versus e2_editor on out_cosine, for full sample | p. 25 ✓ “people edited GenAI drafts less than GenAI edited people’s drafts” |
| est_47 | T2 | T2 vs C3 | out_delta_score | full sample |  | ai_variant |  | Table 10 | In t2, e2_drafter versus e2_editor on out_delta_score, for full sample | p. 25 ✓ “This led to less improvement in the average judge score from the initial plan to the final plan when GenAI was used to draft versus edit” |
| est_48 | T2 | T2 vs C3 | out_pred_score | full sample |  | ai_variant |  | Table 36 | In t2, e2_drafter versus e2_editor on out_pred_score, for full sample | p. 25 ✓ “Thus, people overestimated the value that they added within the workflow when GenAI drafted” |
| est_49 | T2 | T3 vs C3 | out_score | full sample |  | ai_variant |  | Table 34 | In t2, e2_retro versus e2_editor on out_score, for full sample | p. 28 ✓ “Judges scored teaching plans from the retrospective GenAI editor strategy similarly to those generated by using GenAI as an editor” |
| est_50 | T2 | T3 vs C3 | out_words | full sample |  | ai_variant |  | Table 31 | In t2, e2_retro versus e2_editor on out_words, for full sample | p. 28 ✓ “there were no differences in average text length between GenAI editor and retrospective GenAI drafts” |
| est_51 | T2 | T3 vs T2 | out_score | full sample |  | ai_variant |  | Table 34, Table 35 | In t2, e2_retro versus e2_drafter on out_score, for full sample | p. 28 ✓ “Judges scored teaching plans from the retrospective GenAI editor strategy similarly to those generated by using GenAI as an editor” |
| est_52 | T2 | T2 vs C4 | out_score | full sample |  | human_ai_vs_ai |  |  | In t2, e2_drafter versus e2_ai_only on out_score, for full sample | p. 28 ✓ “The GenAI only strategy produced higher quality plans compared to using GenAI as a drafter” |

## b. The exhibits as printed

### Table 1 (p. 7) — Evaluation criteria in Experiment 1

Cells found on the page: 4/4 (table_cells).

| Criteria | Explanation |
|---|---|
| 1 | Persuasiveness of pitch |
| 2 | Creativity of pitch |
| 3 | Feasibility of pitch |
| 4 | Amount of interest your podcast would receive from listeners |

### Table 2 (p. 10) — Exp. 1: OLS Regression Predicting Productivity

Cells found on the page: 55/55 (table_cells).

| Dependent variable: | Log(Productivity) (1) | Average Judge Score (2) | Log(Total Time) (3) |
|---|---|---|---|
| Intercept | −4.54∗∗∗ | 5.86∗∗∗ | 6.30∗∗∗ |
| Intercept (SE) | (.14) | (.18) | (.13) |
| Expertise - High | −.07 | .01 | .08 |
| Expertise - High (SE) | (.05) | (.07) | (.05) |
| GenAI Role - Drafter | .08 | −.10 | −.11∗ |
| GenAI Role - Drafter (SE) | (.05) | (.07) | (.05) |
| Comfort w/ Writing | −.003∗ | −.001 | .003∗ |
| Comfort w/ Writing (SE) | (.001) | (.002) | (.001) |
| Task Difficulty | −.004∗∗∗ | −.003∗ | .003∗∗ |
| Task Difficulty (SE) | (.001) | (.001) | (.001) |
| Experience w/ GenAI | .01 | −.01 | −.01 |
| Experience w/ GenAI (SE) | (.03) | (.03) | (.02) |
| Observations | 601 | 601 | 601 |
| R2 | .03 | .01 | .03 |
| Adjusted R2 | .02 | .001 | .03 |
| Residual Std. Error (df = 595) | .64 | .81 | .60 |
| F Statistic (df = 5; 595) | 4.01∗∗ | 1.10 | 4.31∗∗∗ |

*Notes:* Notes. Reference categories: Low Expertise, GenAI Role - Editor (participant drafts, GenAI edits). Both productivity and total time were log-transformed to address right skew. ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001

### Table 3 (p. 11) — Exp. 1: OLS Regression Predicting Psychological Experience of Work

Cells found on the page: 55/55 (table_cells).

| Dependent variable: | Control (1) | Responsibility (2) | Creativity (3) |
|---|---|---|---|
| Intercept | 27.89∗∗∗ | 7.24 | 15.98∗∗ |
| Intercept (SE) | (5.54) | (5.48) | (5.37) |
| Expertise - High | 5.44∗∗ | .31 | .55 |
| Expertise - High (SE) | (2.03) | (2.01) | (1.97) |
| GenAI Role - Drafter | −7.49∗∗∗ | −7.74∗∗∗ | −17.11∗∗∗ |
| GenAI Role - Drafter (SE) | (2.06) | (2.04) | (1.99) |
| Comfort w/ Writing | .39∗∗∗ | .45∗∗∗ | .50∗∗∗ |
| Comfort w/ Writing (SE) | (.05) | (.05) | (.05) |
| Task Difficulty | .09∗ | .26∗∗∗ | .23∗∗∗ |
| Task Difficulty (SE) | (.04) | (.04) | (.04) |
| Experience w/ GenAI | 1.97 | 3.32∗∗∗ | 2.02∗ |
| Experience w/ GenAI (SE) | (1.01) | (1.00) | (.98) |
| Observations | 601 | 601 | 601 |
| R2 | .15 | .20 | .28 |
| Adjusted R2 | .14 | .19 | .28 |
| Residual Std. Error (df = 595) | 24.90 | 24.64 | 24.13 |
| F Statistic (df = 5; 595) | 20.67∗∗∗ | 29.49∗∗∗ | 46.52∗∗∗ |

*Notes:* Notes. Reference categories: Low Expertise, GenAI Editor (participant drafts, GenAI edits),∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table 4 (p. 13) — Exp. 1: OLS Regression of Text Length, Similarity, and Average Judge Score Differences

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | # Words (1) | Δ Words (2) | Cosine Diff. (3) | Δ Score (4) | Avg. Judge Score (5) |
|---|---|---|---|---|---|
| Intercept | 258.20∗∗∗ | 155.29∗∗∗ | .35∗∗∗ | 1.45∗∗∗ | 4.38∗∗∗ |
| Intercept (SE) | (10.60) | (15.46) | (.03) | (.26) | (.25) |
| Expertise - High | 3.03 | 3.12 | .001 | .04 | −.01 |
| Expertise - High (SE) | (3.89) | (5.67) | (.01) | (.09) | (.06) |
| GenAI Role - Drafter | −17.42∗∗∗ | −125.75∗∗∗ | −.22∗∗∗ | −.94∗∗∗ | .01 |
| GenAI Role - Drafter (SE) | (3.94) | (5.74) | (.01) | (.10) | (.06) |
| Comfort w/ Writing | −.03 | −.27 | .0004 | −.005 | −.001 |
| Comfort w/ Writing (SE) | (.10) | (.14) | (.0003) | (.002) | (.002) |
| Task Difficulty | −.18∗ | −.45∗∗∗ | .0000 | −.01∗∗ | −.001 |
| Task Difficulty (SE) | (.08) | (.11) | (.0002) | (.002) | (.001) |
| Experience w/ GenAI | −.61 | −5.68∗ | −.02∗ | −.05 | −.01 |
| Experience w/ GenAI (SE) | (1.93) | (2.82) | (.01) | (.05) | (.03) |
| Total Duration | −.0001 |  |  |  |  |
| Total Duration (SE) | (.0001) |  |  |  |  |
| # Words |  |  |  |  | .01∗∗∗ |
| # Words (SE) |  |  |  |  | (.001) |
| Self Rating |  |  |  |  | .03 |
| Self Rating (SE) |  |  |  |  | (.02) |
| Observations | 601 | 601 | 601 | 601 | 601 |
| R2 | .04 | .45 | .35 | .15 | .13 |
| Adjusted R2 | .03 | .45 | .35 | .14 | .12 |
| Residual Std. Error | 47.62 | 69.45 | .15 | 1.15 | .76 |
| F Statistic | 4.90∗∗∗ | 97.64∗∗∗ | 64.90∗∗∗ | 20.41∗∗∗ | 10.89∗∗∗ |

*Notes:* Notes. Reference categories: Low Expertise, GenAI Editor (participant drafts, GenAI edits),∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table 5 (p. 16) — Evaluation criteria in Experiment 2

Cells found on the page: 0/0 (empty).

| Criteria | Explanation |
|---|---|
| Objectives | Does the lesson have clear objectives and activities that match those objectives? |
| Content Quality | Does the lesson include key concepts and is appropriate for the grade level? |
| Feasibility | How realistic would the lesson be to teach in an actual classroom? |
| Student Appeal | How engaging and inclusive the lesson would be for students. |

### Table 6 (p. 19) — Exp. 2: OLS Regression Predicting Productivity

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | log(Productivity) (1) | Average Judge Score (2) | log(Time On Task) (3) |
|---|---|---|---|
| Intercept | −4.06∗∗∗ | 5.24∗∗∗ | 5.69∗∗∗ |
| Intercept (SE) | (.23) | (.29) | (.22) |
| GenAI Used | .22∗ | .62∗∗∗ | −.09 |
| GenAI Used (SE) | (.09) | (.11) | (.08) |
| GenAI Drafter | −.04 | −.20 | −.03 |
| GenAI Drafter (SE) | (.08) | (.10) | (.08) |
| Tenure | −.01 | −.02∗∗ | .004 |
| Tenure (SE) | (.004) | (.01) | (.004) |
| Task Comfort | −.002 | .004 | .003 |
| Task Comfort (SE) | (.002) | (.003) | (.002) |
| Task Difficulty | −.002 | −.003 | .001 |
| Task Difficulty (SE) | (.001) | (.002) | (.001) |
| Experience w/ GenAI | .07∗ | .03 | −.07∗ |
| Experience w/ GenAI (SE) | (.03) | (.04) | (.03) |
| STEM | −.07 | −.02 | .07 |
| STEM (SE) | (.07) | (.08) | (.06) |
| Observations | 689 | 689 | 694 |
| R2 | .03 | .07 | .02 |
| Adjusted R2 | .02 | .07 | .01 |
| Residual Std. Error | .86 (df = 681) | 1.08 (df = 681) | .82 (df = 686) |
| F Statistic | 3.01∗∗ (df = 7; 681) | 7.88∗∗∗ (df = 7; 681) | 1.70 (df = 7; 686) |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001 The regression models presented are ordinal linear models. The “AI used” coefficient represents the effect of using GenAI, regardless of GenAI collaboration strategy. The “GenAI drafter” coefficient represents the additional effect of using GenAI to draft (beyond the baseline effect of using GenAI to edit). In the “Productivity” column, we compared productivity based on the average judge score for the final plans between conditions.

### Table 7 (p. 21) — Exp. 2: OLS Regression Predicting Psychological Variables

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | Control (1) | Responsibility (2) | Creativity (3) |
|---|---|---|---|
| Intercept | 50.23∗∗∗ | 50.90∗∗∗ | 30.86∗∗∗ |
| Intercept (SE) | (4.47) | (5.04) | (5.48) |
| GenAI Used | −10.73∗∗∗ | −10.13∗∗∗ | −3.21 |
| GenAI Used (SE) | (1.68) | (1.89) | (2.05) |
| GenAI Drafter | −.73 | −7.22∗∗∗ | −16.38∗∗∗ |
| GenAI Drafter (SE) | (1.59) | (1.79) | (1.95) |
| Tenure | .06 | .08 | .12 |
| Tenure (SE) | (.09) | (.10) | (.10) |
| Task Comfort | .37∗∗∗ | .37∗∗∗ | .42∗∗∗ |
| Task Comfort (SE) | (.05) | (.05) | (.06) |
| Task Difficulty | −.01 | .04 | .16∗∗∗ |
| Task Difficulty (SE) | (.03) | (.03) | (.03) |
| Experience w/ GenAI | 1.56∗ | 1.37∗ | 2.05∗∗ |
| Experience w/ GenAI (SE) | (.62) | (.70) | (.76) |
| STEM | .44 | 2.36 | 1.25 |
| STEM (SE) | (1.30) | (1.46) | (1.59) |
| Observations | 694 | 694 | 694 |
| R2 | .20 | .21 | .24 |
| Adjusted R2 | .19 | .20 | .23 |
| Residual Std. Error (df = 686) | 16.52 | 18.60 | 20.25 |
| F Statistic (df = 7; 686) | 24.06∗∗∗ | 26.08∗∗∗ | 31.34∗∗∗ |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001

### Table 8 (p. 22) — Exp. 2: OLS Regression Predicting Motivation to Use GenAI Collaboration Strategy and Likelihood of Using Lesson Plan

Cells found on the page: 44/44 (table_cells).

| Dependent variable: | Motivation to Use Strategy | Likelihood of Using Lesson Plan |
|---|---|---|
| Intercept | 34.62∗∗∗ | 48.56∗∗∗ |
| Intercept (SE) | (4.73) | (4.94) |
| GenAI Used | −.57 | −3.92∗ |
| GenAI Used (SE) | (1.77) | (1.85) |
| GenAI Drafter | −2.09 | −3.25 |
| GenAI Drafter (SE) | (1.68) | (1.75) |
| Tenure | .17 | .25∗∗ |
| Tenure (SE) | (.09) | (.09) |
| Task Comfort | .45∗∗∗ | .36∗∗∗ |
| Task Comfort (SE) | (.05) | (.05) |
| Task Difficulty | .02 | −.01 |
| Task Difficulty (SE) | (.03) | (.03) |
| Experience w/ GenAI | 1.93∗∗ | .87 |
| Experience w/ GenAI (SE) | (.65) | (.68) |
| STEM | 2.00 | 2.14 |
| STEM (SE) | (1.37) | (1.43) |
| Observations | 694 | 694 |
| R2 | .17 | .14 |
| Adjusted R2 | .16 | .13 |
| Residual Std. Error | 17.49 (df = 686) | 18.24 (df = 686) |
| F Statistic | 19.69∗∗∗ (df = 7; 686) | 16.21∗∗∗ (df = 7; 686) |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001

### Table 9 (p. 23) — Descriptive Statistics for Time on Task in Minutes: Mean (SD)

Cells found on the page: 8/8 (table_cells).

| Condition | Writing M(SD) | Reviewing GenAI Output M(SD) | Editing GenAI Output M(SD) | Total M(SD) |
|---|---|---|---|---|
| Control | 7.35(5.31) |  |  | 7.35(5.31) |
| GenAI Drafter |  | 1.43(2.04) | 5.16(5.50) | 6.59(6.45) |
| GenAI Editor | 5.62(5.09) | 1.02(1.01) |  | 6.64(5.36) |

*Notes:* Note: Participants who had GenAI Edit reviewed the GenAI output in order to forecast the average judge score.

### Table 10 (p. 24) — Exp. 2: OLS Regression of Text Characteristics, Similarity, and Average Judge Score Differences

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | # Words (1) | Objectives (2) | Δ Word (3) | Cosine Diff (4) | Δ Avg. Judge Score (5) | Avg. Judge Score (6) |
|---|---|---|---|---|---|---|
| Intercept | 205.40∗∗∗ | 2.05∗∗∗ | 184.88∗∗ | .42∗∗∗ | 1.22∗ | 4.74∗∗∗ |
| Intercept (SE) | (42.10) | (.31) | (59.22) | (.07) | (.48) | (.30) |
| GenAI Used | 206.55∗∗∗ | .20 |  |  |  | .06 |
| GenAI Used (SE) | (15.77) | (.12) |  |  |  | (.11) |
| GenAI Drafter | −26.11 | .59∗∗∗ | −262.74∗∗∗ | −.18∗∗∗ | −1.02∗∗∗ | −.14 |
| GenAI Drafter (SE) | (14.95) | (.11) | (17.72) | (.02) | (.14) | (.10) |
| Tenure | −2.10∗∗ | −.02∗∗∗ | −3.09∗∗ | .002 | −.02∗ | −.01 |
| Tenure (SE) | (.80) | (.01) | (1.19) | (.001) | (.01) | (.01) |
| Task Comfort | .51 | .01∗ | .49 | −.001 | −.001 | .004 |
| Task Comfort (SE) | (.44) | (.003) | (.63) | (.001) | (.01) | (.003) |
| Task Difficulty | −.33 | .01∗∗ | −.76∗ | .001 | −.01∗∗ | −.002 |
| Task Difficulty (SE) | (.26) | (.002) | (.37) | (.0004) | (.003) | (.002) |
| Experience w/ GenAI | 8.09 | .11∗∗ | 8.04 | .01 | .02 | .01 |
| Experience w/ GenAI (SE) | (5.82) | (.04) | (8.61) | (.01) | (.07) | (.04) |
| STEM | −17.82 | −.06 | −6.51 | .04 | −.18 | .03 |
| STEM (SE) | (12.20) | (.09) | (17.62) | (.02) | (.14) | (.08) |
| Time on Task | −.0001 |  |  |  |  |  |
| Time on Task (SE) | (.0001) |  |  |  |  |  |
| Words |  |  |  |  |  | .003∗∗∗ |
| Words (SE) |  |  |  |  |  | (.0002) |
| Objectives |  |  |  |  |  | .001 |
| Objectives (SE) |  |  |  |  |  | (.03) |
| Self Score |  |  |  |  |  | −.03 |
| Self Score (SE) |  |  |  |  |  | (.03) |
| Observations | 694 | 683 | 463 | 463 | 459 | 678 |
| R2 | .27 | .13 | .35 | .14 | .13 | .23 |
| Adjusted R2 | .27 | .12 | .34 | .13 | .12 | .22 |
| Residual Std. Error | 155.52 | 1.13 | 183.79 | .22 | 1.49 | .99 |
| F Statistic | 37.05∗∗∗ | 14.33∗∗∗ | 41.06∗∗∗ | 12.70∗∗∗ | 11.27∗∗∗ | 17.86∗∗∗ |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001

### Table 11 (p. 38) — Independent Samples t-test Comparing the Productivity Between Conditions

Cells found on the page: 18/18 (table_cells).

| Comparison | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| GPT Role Drafter-Editor | 0.11 | -4.81 | -4.91 | 2.09 | 0.04 | 598.12 | [.01; .21] | .17 | .35 |
| Expertise Low-High | 0.07 | -4.83 | -4.89 | 1.25 | .21 | 598.93 | [−.04; .17] | .10 | 5.12 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 12 (p. 38) — Independent Samples t-test Comparing the Judge’s Score Between Conditions

Cells found on the page: 18/18 (table_cells).

| Comparison | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| GPT Role Drafter-Editor | -0.08 | 5.57 | 5.65 | -1.24 | .22 | 584.23 | [−.21; .05] | -.10 | 5.25 |
| Expertise Low-High | -0.01 | 5.61 | 5.61 | -.14 | .89 | 591.46 | [−.14; .12] | -.01 | 10.90 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 13 (p. 38) — Independent Samples t-test Comparing the Time Between Conditions

Cells found on the page: 18/18 (table_cells).

| Comparison | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| GPT Role Drafter-Editor | -.13 | 6.51 | 6.64 | -2.69 | 0.01 | 598.81 | [−.23; −.04] | -.22 | .33 |
| Expertise Low-High | -.07 | 6.53 | 6.61 | -1.46 | .14 | 598.98 | [−.17; .02] | -.12 | 3.87 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 14 (p. 39) — Independent Samples t-test Comparing the Control Between Conditions

Cells found on the page: 18/18 (table_cells).

| Comparison | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| GPT Role Drafter-Editor | -9.88 | 59.53 | 69.41 | -4.62 | <.01 | 579.26 | [−14.08; −5.68] | -.38 | .00046 |
| Expertise Low-High | -5.37 | 61.61 | 66.98 | -2.46 | .01 | 591.18 | [−9.65; −1.08] | -.20 | .58 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 15 (p. 39) — Independent Samples t-test Comparing the Responsibility Between Conditions

Cells found on the page: 18/18 (table_cells).

| Comparison | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| GPT Role Drafter-Editor | -11.04 | 51.59 | 62.63 | -5.07 | < .01 | 584.93 | [−15.32; −6.77] | -.42 | 5.81𝑒−5 |
| Expertise Low-High | -.07 | 56.88 | 56.95 | -.03 | .97 | 598.81 | [−4.47; 4.32] | 2.66𝑒−3 | 11 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 16 (p. 39) — Independent Samples t-test Comparing the Productivity Between Conditions

Cells found on the page: 18/18 (table_cells).

| Comparison | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| GPT Role Drafter-Editor | -20.48 | 49.16 | 69.64 | -9.60 | <.01 | 558.64 | [−24.67; −16.29] | -.81 | 1.38𝑒−17 |
| Expertise Low-High | -.39 | 58.84 | 59.24 | -0.17 | .87 | 595.21 | [−4.94; 4.15] | -.01 | 10.82 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 17 (p. 40) — Independent Samples t-test Comparing the Productivity Between Conditions

Cells found on the page: 18/18 (table_cells).

| Comparison | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| GPT Role Drafter-Editor | .14 | .53 | .38 | .91 | .36 | 593.60 | [−.17; .45] | .08 | 7.31 |
| Expertise Low-High | -.06 | .43 | .49 | -.36 | .72 | 598.64 | [−.37; .25] | -.03 | 10.31 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 18 (p. 40) — OLS Regression of Participant Score and Productivity Measures

Cells found on the page: 57/57 (table_cells).

| Dependent variable: | Log(Productivity) (1) | Avg. Judge’s Score (2) | Log(Time) (3) |
|---|---|---|---|
| Intercept | −4.50∗∗∗ | 5.93∗∗∗ | 6.28∗∗∗ |
| Intercept (SE) | (.14) | (.16) | (.14) |
| Expertise - High | −.07 | −.02 | .07 |
| Expertise - High (SE) | (.05) | (.06) | (.05) |
| GenAI Role - Drafter | .07 | −.05 | −.09 |
| GenAI Role - Drafter (SE) | (.05) | (.06) | (.05) |
| Comfort w/ Writing | −.003∗ | −.001 | .003∗ |
| Comfort w/ Writing (SE) | (.001) | (.001) | (.001) |
| Task Difficulty | −.004∗∗∗ | −.002∗ | .004∗∗∗ |
| Task Difficulty (SE) | (.001) | (.001) | (.001) |
| Exprnce 1 5Extensiv | .01 | −.01 | −.01 |
| Exprnce 1 5Extensiv (SE) | (.03) | (.03) | (.02) |
| Observations | 574 | 574 | 574 |
| R2 | .04 | .01 | .04 |
| Adjusted R2 | .03 | −.001 | .03 |
| Residual Std. Error (df = 568) | .63 | .72 | .60 |
| F Statistic (df = 5; 568) | 4.53∗∗∗ | .92 | 4.39∗∗∗ |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001

### Table 19 (p. 41) — OLS Regression of Participant Score and Productivity Measures

Cells found on the page: 55/55 (table_cells).

| Dependent variable: | Control (1) | Responsibility (2) | Creativity (3) |
|---|---|---|---|
| Intercept | 28.38∗∗∗ | 8.85 | 16.17∗∗ |
| Intercept (SE) | (5.67) | (5.67) | (5.49) |
| Expertise - High | 4.88∗ | −.09 | −.18 |
| Expertise - High (SE) | (2.07) | (2.07) | (2.01) |
| GenAI Role - Drafter | −7.07∗∗∗ | −7.47∗∗∗ | −16.59∗∗∗ |
| GenAI Role - Drafter (SE) | (2.10) | (2.11) | (2.04) |
| Comfort w/ Writing | .39∗∗∗ | .43∗∗∗ | .51∗∗∗ |
| Comfort w/ Writing (SE) | (.05) | (.05) | (.05) |
| Task Difficulty | .09∗ | .25∗∗∗ | .24∗∗∗ |
| Task Difficulty (SE) | (.04) | (.04) | (.04) |
| Experience w/ AI | 1.77 | 3.32∗∗ | 1.78 |
| Experience w/ AI (SE) | (1.03) | (1.03) | (1.00) |
| Observations | 574 | 574 | 574 |
| R2 | .14 | .19 | .28 |
| Adjusted R2 | .14 | .18 | .28 |
| Residual Std. Error (df = 568) | 24.82 | 24.85 | 24.03 |
| F Statistic (df = 5; 568) | 19.05∗∗∗ | 26.14∗∗∗ | 44.52∗∗∗ |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001

### Table 20 (p. 42) — Independent Samples t-test Comparing the Productivity Between Conditions

Cells found on the page: 27/27 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Drafter-Editor | -0.05 | -3.92 | -3.87 | -0.65 | 0.52 | 377.50 | [−.21; .11] | -.23 | 7.71 |
| Control-Editor | -0.27 | -4.14 | -3.87 | -3.13 | <.01 | 385.43 | [−.44; −.10] | -.32 | .09 |
| Control-Drafter | -0.22 | -4.14 | -3.92 | -2.82 | <.01 | 485.98 | [−0.37; −0.07] | -.26 | .21 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 21 (p. 42) — Paired Samples t-test Comparing the Judge’s Score in the Initial and Final Drafts

Cells found on the page: 14/14 (table_cells).

|  | Avg. Δ | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|
| GenAI Editor | .78 | 6.99 | <.01 | 177 | [.56; 1.00] | .53 | 8.27𝑒−38 |
| GenAI Drafter | -.32 | -3.57 | <.01 | 284 | [−.50; −.14] | -.21 | 1.16𝑒−05 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 22 (p. 42) — Independent Samples t-test Comparing the Judge’s Score Between Conditions

Cells found on the page: 27/27 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Drafter-Editor | -.23 | 5.86 | 6.09 | -2.46 | .01 | 458.09 | [−.42; −.05] | -.23 | .809 |
| Control-Editor | -.67 | 5.42 | 6.09 | -7.10 | <.01 | 405.43 | [−.86; −.49] | -.70 | 3.90𝑒−9 |
| Control-Drafter | -.44 | 5.42 | 5.86 | -4.33 | <.01 | 505.86 | [−.64; −.24] | -.39 | 1.52𝑒−3 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 23 (p. 42) — Independent Samples t-test Comparing the Judge’s Score Directly After AI Intervention

Cells found on the page: 9/9 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Drafter-Editor | 0.09 | 6.18 | 6.09 | 1.08 | 0.28 | 404.35 | [−0.07; 0.25] | .11 | 5.53 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 24 (p. 42) — Independent Samples t-test Comparing the Time Between Conditions

Cells found on the page: 27/27 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Drafter-Editor | -.02 | 5.65 | 5.67 | -.21 | .83 | 366.85 | [−.17; .14] | -.02 | 9.26 |
| Control-Editor | .13 | 5.80 | 5.67 | 1.55 | .12 | 378.54 | [−.03; .29] | -.70 | 2.83 |
| Control-Drafter | 0.15 | 5.80 | 5.65 | 2.02 | .04 | 489.76 | [.00; .29] | .18 | 1.41 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 25 (p. 43) — Independent Samples t-test Comparing the Feelings of Control Between Conditions

Cells found on the page: 27/27 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Drafter-Editor | -1.23 | 74.67 | 75.89 | -.70 | .48 | 429.65 | [−4.67; 2.21] | -.07 | 7.61 |
| Control-Editor | 10.11 | 86.00 | 75.89 | 6.51 | <.01 | 337.87 | [7.06; 13.17] | .71 | 9.96𝑒−9 |
| Control-Drafter | 11.34 | 86.00 | 74.67 | 7.51 | <.01 | 501.65 | [8.37; 14.30] | .67 | 3.13𝑒−10 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 26 (p. 43) — Independent Samples t-test Comparing the Feelings of Responsibility Between Conditions

Cells found on the page: 27/27 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Drafter-Editor | -7.56 | 70.91 | 78.47 | -3.91 | <.01 | 443.13 | [−11.36; −3.76] | -.37 | .01 |
| Control-Editor | 9.72 | 88.20 | 78.47 | 5.91 | <.01 | 329.37 | [6.49; 12.96] | .65 | 2.81𝑒−7 |
| Control-Drafter | 17.29 | 88.20 | 70.91 | 10.37 | <.01 | 483.20 | [14.01; 20.56] | .94 | 1.06−18 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 27 (p. 43) — Independent Samples t-test Comparing the Feelings of Creativity Between Conditions

Cells found on the page: 27/27 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Drafter-Editor | -16.65 | 58.39 | 75.04 | -7.89 | <.01 | 436.50 | [−20.80; −12.50] | -.75 | 5.54𝑒−11 |
| Control-Editor | 2.97 | 78.01 | 75.04 | 1.61 | 0.11 | 337.83 | [−0.66; 6.61] | .18 | 2.43 |
| Control-Drafter | 119.63 | 78.01 | 58.39 | 10.72 | 0.00 | 496.54 | [16.03; 23.22] | .96 | 4.06−20 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 28 (p. 44) — Exp. 2: Mediating Effect of # Words on AI Used for Avg. Judge’s Score

Cells found on the page: 12/12 (table_cells).

|  | Estimate | 95% Confidence | p value |
|---|---|---|---|
| Average Causal Mediation Effect (ACME) | .57 | [.45;.68] | < .001 ∗ ∗∗ |
| Average Direct Effect (ADE) - AI Used (Post-Mediated) | -0.07 | [-.21;.14] | .726 |
| Total Effect of AI Used (Pre-Mediation) | 0.53 | [.37;.70] | < .001 ∗ ∗∗ |
| Proportion Mediated | 1.06 | [.78;1.54] | < .001 ∗ ∗∗ |

### Table 29 (p. 45) — Independent Samples t-test Comparing the Write Time Between Conditions

Cells found on the page: 9/9 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Control-Editor | 0.41 | 5.80 | 5.39 | 4.38 | <.01 | 335.39 | [.23; .59] | .48 | 6.23𝑒−4 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative. Write time is log transformed.

### Table 30 (p. 46) — Independent Samples t-test Comparing the Feelings of Frustration with the Process Between Conditions

Cells found on the page: 27/27 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Drafter-Editor | 1.01 | 20.37 | 19.36 | 0.44 | 0.66 | 344.35 | [−3.49; 5.51] | .05 | 8.28 |
| Control-Editor | 5.24 | 24.60 | 19.36 | 2.15 | .03 | 363.42 | [.45; 10.02] | .23 | 1.03 |
| Control-Drafter | 4.23 | 24.60 | 20.37 | 1.94 | .05 | 475.03 | [−.05; 8.50] | .18 | 1.58 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 31 (p. 47) — Independent Samples t-test Comparing the Number of Words Between Retrospective GenAI and GenAI Editor

Cells found on the page: 9/9 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Retro Control-Editor | 2.48 | 451.18 | 448.69 | .29 | 0.77 | 343.26 | [−14.44; 19.41] | .03 | 8.70 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 32 (p. 48) — Paired Samples t-test Comparing the Decomposed Judge’s Score in the Final versus Initial drafts

Cells found on the page: 35/35 (table_cells).

|  | Avg. Δ | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|
| Avg. Judge Score | .78 | 6.99 | <.001 | 177 | [.56; 1.00] | .53 | 7.08𝑒−9 |
| Clear Objectives | 10.74 | 6.81 | <.001 | 177 | [7.63; 13.85] | .51 | 1.81𝑒−8 |
| Content Quality | 12.65 | 7.54 | <.001 | 177 | [9.34; 15.95] | .57 | 3.25𝑒−10 |
| Feasibility | 5.89 | 3.93 | <.001 | 177 | [2.93; 8.85] | .30 | 8.27𝑒−3 |
| Student Appeal | 9.53 | 5.79 | <.001 | 177 | [9.53; 12.78] | .44 | 3.19𝑒−6 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 33 (p. 48) — Paired Samples t-test Comparing the Decomposed Judge’s Score in the Final versus Initial drafts

Cells found on the page: 35/35 (table_cells).

|  | Avg. Δ | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|
| Avg. Judge Score | .68 | 8.13 | <.001 | 229 | [.51; .84] | .54 | 4.48𝑒−12 |
| Clear Objectives | 10.19 | 8.63 | <.001 | 229 | [7.86; 12.51] | .57 | 1.90𝑒−13 |
| Content Quality | 10.60 | 8.11 | <.001 | 229 | [8.02; 13.17] | .54 | 5.20𝑒−10 |
| Feasibility | 4.67 | 3.64 | <.001 | 229 | [2.14; 7.20] | .24 | 2.36𝑒−2 |
| Student Appeal | 8.47 | 6.21 | <.001 | 229 | [5.78; 11.16] | .41 | 3.02𝑒−7 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 34 (p. 48) — Retrospective GenAI: Independent Samples t-test Comparing Avg. Judge’s Score Between Conditions

Cells found on the page: 18/18 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Ret.Control-Editor | 0.01 | 6.10 | 6.09 | 0.08 | 0.94 | 365.34 | [−0.15; 0.16] | 7.88𝑒−03 | 9.02 |
| Ret.Control-Drafter | 0.24 | 6.10 | 5.86 | 2.73 | 0.01 | 484.92 | [.07; .41] | .25 | .38 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 35 (p. 49) — OLS Regression Predicting Different Avg. Judge Score - Retrospective GenAI

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | Avg. Judge’s Score (1) | (2) | (3) |
|---|---|---|---|
| Intercept | 6.18∗∗∗ | 5.97∗∗∗ | 5.81∗∗∗ |
| Intercept (SE) | (.08) | (.27) | (.28) |
| Known AI Use | −.02 | −.05 | .12 |
| Known AI Use (SE) | (.10) | (.10) | (.15) |
| AI Drafter | −.22∗ | −.21∗ | −.13 |
| AI Drafter (SE) | (.09) | (.09) | (.15) |
| Tenure | −.01 | −.01∗ | .003 |
| Tenure (SE) | (.005) | (.01) | (.01) |
| Task Comfort |  | .003 | .003 |
| Task Comfort (SE) |  | (.003) | (.003) |
| Task Difficulty |  | −.003 | −.003 |
| Task Difficulty (SE) |  | (.002) | (.002) |
| Experience w/ AI |  | .03 | .03 |
| Experience w/ AI (SE) |  | (.04) | (.04) |
| STEM |  | −.01 | −.02 |
| STEM (SE) |  | (.08) | (.08) |
| AI Used*Tenure | −.02 |  |  |
| AI Used*Tenure (SE) | (.01) |  |  |
| AI Drafter*Tenure | −.01 |  |  |
| AI Drafter*Tenure (SE) | (.01) |  |  |
| Observations | 689 | 689 | 689 |
| R2 | .02 | .03 | .04 |
| Adjusted R2 | .01 | .02 | .03 |
| Residual Std. Error | .98 (df = 685) | .98 (df = 681) | .98 (df = 679) |
| F Statistic | 4.36∗∗ (df = 3; 685) | 3.00∗∗ (df = 7; 681) | 2.98∗∗ (df = 9; 679) |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001

### Table 36 (p. 50) — Independent Samples t-test Comparing the Predicted Score Change Versus Actual Score Change

Cells found on the page: 9/9 (table_cells).

|  | Difference | Est. 1 | Est. 2 | t | p value | df | 95% Confidence | Cohen’s D | 𝐵𝐹01 |
|---|---|---|---|---|---|---|---|---|---|
| Drafter-Editor | 1.01 | 20.37 | 19.36 | 0.44 | 0.66 | 344.35 | [.49; 1.14] | .50 | 1.22𝑒−4 |

*Notes:* Note: 𝐵𝐹01 represents likelihood for the null hypothesis over the alternative.

### Table 37 (p. 51) — OLS Regression Predicting Productivity - Robustness Check 1

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | Log(Productivity) (1) | Avg. Judge’s Score (2) | Log(Time On Task) (3) |
|---|---|---|---|
| Intercept | −4.07∗∗∗ | 5.16∗∗∗ | 5.72∗∗∗ |
| Intercept (SE) | (.24) | (.27) | (.23) |
| AI Used | .21∗ | .69∗∗∗ | −.07 |
| AI Used (SE) | (.09) | (.10) | (.08) |
| GenAI Drafter | .02 | −.09 | −.05 |
| GenAI Drafter (SE) | (.08) | (.10) | (.08) |
| Tenure | −.01 | −.02∗∗ | .005 |
| Tenure (SE) | (.005) | (.01) | (.004) |
| Task Comfort | −.002 | .01 | .002 |
| Task Comfort (SE) | (.002) | (.003) | (.002) |
| Task Difficulty | −.002 | −.001 | .001 |
| Task Difficulty (SE) | (.001) | (.002) | (.001) |
| Experience w/ AI | .06 | −.01 | −.07∗ |
| Experience w/ AI (SE) | (.03) | (.04) | (.03) |
| STEM | −.06 | .02 | .07 |
| STEM (SE) | (.07) | (.08) | (.07) |
| Observations | 653 | 653 | 658 |
| R2 | .03 | .11 | .02 |
| Adjusted R2 | .02 | .10 | .01 |
| Residual Std. Error | .86 (df = 645) | .98 (df = 645) | .82 (df = 650) |
| F Statistic | 3.18∗∗ (df = 7; 645) | 10.93∗∗∗ (df = 7; 645) | 1.72 (df = 7; 650) |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001

### Table 38 (p. 52) — OLS Regression Predicting Experience - Robustness 1

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | Control (1) | Responsibility (2) | Creativity (3) |
|---|---|---|---|
| Intercept | 50.30∗∗∗ | 49.16∗∗∗ | 30.97∗∗∗ |
| Intercept (SE) | (4.69) | (5.21) | (5.73) |
| AI Used | −10.56∗∗∗ | −9.75∗∗∗ | −3.19 |
| AI Used (SE) | (1.72) | (1.92) | (2.11) |
| GenAI Drafter | −1.18 | −6.97∗∗∗ | −16.83∗∗∗ |
| GenAI Drafter (SE) | (1.66) | (1.84) | (2.03) |
| Tenure | .05 | .08 | .14 |
| Tenure (SE) | (.09) | (.10) | (.11) |
| Task Comfort | .38∗∗∗ | .40∗∗∗ | .42∗∗∗ |
| Task Comfort (SE) | (.05) | (.05) | (.06) |
| Task Difficulty | −.01 | .05 | .15∗∗∗ |
| Task Difficulty (SE) | (.03) | (.03) | (.04) |
| Experience w/ AI | 1.38∗ | .89 | 1.93∗ |
| Experience w/ AI (SE) | (.65) | (.72) | (.80) |
| STEM | .66 | 2.29 | 1.05 |
| STEM (SE) | (1.35) | (1.50) | (1.66) |
| Observations | 658 | 658 | 658 |
| R2 | .20 | .21 | .24 |
| Adjusted R2 | .19 | .20 | .23 |
| Residual Std. Error (df = 650) | 16.79 | 18.66 | 20.53 |
| F Statistic (df = 7; 650) | 22.57∗∗∗ | 24.72∗∗∗ | 29.75∗∗∗ |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001

### Figure 1 (p. 9) — Exp. 1: Productivity, Average Judge Score, and Total Time.

Figure without printed numbers

### Figure 2 (p. 11) — Exp. 1: Psychological Experience of Work

Figure without printed numbers

### Figure 3 (p. 18) — Exp. 2: Productivity, Average Judge Score, and Time on Task

Figure without printed numbers

### Figure 4 (p. 20) — Exp. 2: Psychological Experience of Work

Figure without printed numbers

### Figure 5 (p. 44) — Plot of Mediated Effect of # Words on AI used for Avg. Judge’s Score

Figure without printed numbers

### Numbers stated in the text

- p. 6 ✓ “The final sample included 601 participants (352 women; 237 men; 12 other; median age = 37) from Prolific.” — Final sample size and demographics for Experiment 1
- p. 6 ✓ “Participants were compensated with $1.60 for the 8-minute survey.” — Compensation and survey duration for Experiment 1
- p. 6 ✓ “Each deliverable (both the initial and final draft) was scored by three judges ( 𝑁 = 1202; who each scored three deliverables).” — Number of judges and deliverables scored
- p. 8 ✓ “Participants in the high-expertise condition rated themselves as more knowledgeable on the topic they were assigned than those in the low-expertise condition (Mean Difference = -33.6, 𝑡 (543.27) = −16.09, 𝑝 < .001; Cohen’s 𝑑 = −1.38).” — Expertise manipulation check differences
- p. 9 ✓ “It did not matter whether GenAI was used as a drafter (see Table 2), 𝑏 = .08, 𝑡 (595) = −1.34, 𝑝 = .180; 𝛽 = −.11, 𝐵𝐹01 = 1.35) or whether the topic expertise was high (𝑏 = −.07, 𝑡 (595) = 1.57, 𝑝 = .116; 𝛽 = 0.06, 𝐵𝐹01 = 5.12).” — Effect of GenAI role and expertise on productivity
- p. 9 ✓ “Table 2 shows that using GenAI as a drafter decreased total time ( 𝑏 = −.11, 𝑡 (595) = −2.19, 𝑝 = .029; 𝛽 = −0.09) but that the average judge score was similar between the GenAI collaboration strategies (𝑏 = −.10, 𝑡 (595) = −1.43, 𝑝 = 0.154; 𝛽 = −0.06, 𝐵𝐹01 = 5.25).” — Effect of GenAI drafter role on total time and judge score
- p. 10 ✓ “Additionally, participants with higher topic expertise reported greater feelings of control overall (see Table 3, 𝑏 = 5.44, 𝑡 (595) = −3.64, 𝑝 < . 01; 𝛽 = −0.14).” — Effect of topic expertise on feelings of control
- p. 12 ✓ “Using GenAI as a drafter produced shorter final versions compared to using GenAI as an editor, controlling for comfort with writing, task difficulty and experience with GenAI (Table 4(1), 𝑏 = −17.42, 𝑡 (595) = −4.43, 𝑝 < . 001; 𝛽 = −0.18).” — Effect of GenAI drafter role on final version length
- p. 12 ✓ “Furthermore, GenAI added more words when editing than people did (Table 4(2),𝑏 = −125.75, 𝑡 (595) = −21.91, 𝑝 < .001; 𝛽 = −0.67) and the initial and final versions were more dissimilar2 when GenAI edited (Table 4(3),𝑏 = −.22, 𝑡 (595) = −17.53, 𝑝 < .001; 𝛽 = −0.59).” — Words added and similarity differences when GenAI edited
- p. 12 ✓ “When we calculated the difference in length between the initial and final deliverables, GenAI added an average of 99 words to the drafts produced by people.” — Average words added by GenAI
- p. 12 ✓ “In contrast, people deleted an average of 23 words from the draft produced by GenAI.” — Average words deleted by people from GenAI draft
- p. 15 ✓ “The final sample included 698 participants who submitted a lesson plan (51.6% women, 46.7% men, and 1.7% other; median age = 36).” — Final sample size and demographics for Experiment 2
- p. 15 ✓ “Participants were randomly assigned to either the control condition ( 𝑛 = 231; 33.1%) or the GenAI collaboration condition ( 𝑛 = 467; 66.9%).” — Participant assignment across conditions in Experiment 2
- p. 17 ✓ “While 61.7% of participants chose to have GenAI draft their plan, only 38.3% chose to have GenAI edit ( 𝑋2 = 49.95, 𝑑𝑓 = 1, 𝑝 < . 001), suggesting a strong preference to use GenAI to draft.” — Participant preferences for GenAI collaboration strategy
- p. 18 ✓ “As predicted, people who used GenAI were more productive than those who did not use GenAI (Table 6(1), 𝑏 = .22, 𝑡 (681) = 2.49, 𝑝 = 0.013, 𝛽 = .12), consistent with prior work (Noy and Zhang 2023, Brynjolfsson et al. 2025).” — Productivity difference between using GenAI and not using GenAI
- p. 18 ✓ “The productivity gain we found due to the presence of GenAI was driven by the increase in average judge score (Table 6(2), 𝑏 = .62, 𝑡 (680) = 5.70, 𝑝 < . 001; 𝛽 = .26).” — Impact of GenAI presence on average judge score
- p. 20 ✓ “They experienced less control and responsibility when using GenAI (see Table 7, 𝑏 = −10.73, 𝑡 (686) = −6.40, 𝑝 < . 001; 𝛽 = −0.28 and 𝑏 = −10.13, 𝑡 (686) = −5.37, 𝑝 < . 001; 𝛽 = −0.23, respectively).” — Effect of GenAI use on feelings of control and responsibility
- p. 23 ✓ “Compared to people who worked without GenAI assistance, those using GenAI (regardless of strategy) produced lesson plans with 206 more words (see Table 10(1), 𝑏 = 206.55, 𝑡 (686) = 13.10, 𝑝 < .001; 𝛽 = 0.54).” — Increase in words produced when using GenAI assistance

## c. The estimates mapped to the estimands

### est_1 — In t1, e1_t versus e1_c on out_prod, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_main | main | Table 2, col Log(Productivity) (1), row GenAI Role - Drafter | OLS regression with controls |  |  |  |  |  |  | 601 | .08 | 0.08 | regression_coefficient | log points | 0.05 |  |  |  |  |  | p. 10 ✓ “\| GenAI Role - Drafter \| .08 \|” | p. 9 ✓ “It did not matter whether GenAI was used as a drafter (see Table 2), 𝑏 = .08, 𝑡 (595) = −1.34” |

*Why est_1_main is the main estimate:* Main table cited in text

### est_2 — In t1, e1_t versus e1_c on out_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_main | main | Table 2, col Average Judge Score (2), row GenAI Role - Drafter | OLS regression with controls |  |  |  |  |  |  | 601 | −.10 | -0.1 | regression_coefficient | scale points | 0.07 |  |  |  |  |  | p. 10 ✓ “\| GenAI Role - Drafter \| −.10 \|” | p. 9 ✓ “the average judge score was similar between the GenAI collaboration strategies (𝑏 = −.10, 𝑡 (595) = −1.43” |

*Why est_2_main is the main estimate:* Main table cited in text

### est_3 — In t1, e1_t versus e1_c on out_time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_main | main | Table 2, col Log(Total Time) (3), row GenAI Role - Drafter | OLS regression with controls |  |  |  |  |  |  | 601 | −.11∗ | -0.11 | regression_coefficient | log points | 0.05 |  |  | ∗ |  |  | p. 10 ✓ “\| GenAI Role - Drafter \| −.11∗ \|” | p. 9 ✓ “using GenAI as a drafter decreased total time ( 𝑏 = −.11, 𝑡 (595) = −2.19” |

*Why est_3_main is the main estimate:* Main table cited in text

### est_4 — In t1, e1_t versus e1_c on out_control, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_main | main | Table 3, col Control (1), row GenAI Role - Drafter | OLS regression with controls |  |  |  |  |  |  | 601 | −7.49∗∗∗ | -7.49 | regression_coefficient | scale points | 2.06 |  |  | ∗∗∗ |  |  | p. 11 ✓ “\| GenAI Role - Drafter \| −7.49∗∗∗ \|” | p. 9 ✓ “Using GenAI as a drafter rather than as an editor resulted in lower feelings of control (see Table 3,𝑏 = −7.49” |

*Why est_4_main is the main estimate:* Main table cited in text

### est_5 — In t1, e1_t versus e1_c on out_resp, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_main | main | Table 3, col Responsibility (2), row GenAI Role - Drafter | OLS regression with controls |  |  |  |  |  |  | 601 | −7.74∗∗∗ | -7.74 | regression_coefficient | scale points | 2.04 |  |  | ∗∗∗ |  |  | p. 11 ✓ “\| GenAI Role - Drafter \| −7.74∗∗∗ \|” | p. 10 ✓ “responsibility (𝑏 = −7.74, 𝑡 (595) = −3.80” |

*Why est_5_main is the main estimate:* Main table cited in text

### est_6 — In t1, e1_t versus e1_c on out_creat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_main | main | Table 3, col Creativity (3), row GenAI Role - Drafter | OLS regression with controls |  |  |  |  |  |  | 601 | −17.11∗∗∗ | -17.11 | regression_coefficient | scale points | 1.99 |  |  | ∗∗∗ |  |  | p. 11 ✓ “GenAI Role - Drafter −7.49∗∗∗ −7.74∗∗∗ −17.11” | p. 10 ✓ “creativity ( 𝑏 = −17.11, 𝑡 (595) = −8.58” |

*Why est_6_main is the main estimate:* Main table cited in text

### est_7 — In t1, e1_t versus e1_c on out_words, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_main | main | Table 4, col # Words (1), row GenAI Role - Drafter | OLS regression with controls |  |  |  |  |  |  | 601 | −17.42∗∗∗ | -17.42 | regression_coefficient | count | 3.94 |  |  | ∗∗∗ |  |  | p. 13 ✓ “\| GenAI Role - Drafter \| −17.42∗∗∗ \|” | p. 12 ✓ “Using GenAI as a drafter produced shorter final versions... (Table 4(1), 𝑏 = −17.42, 𝑡 (595) = −4.43” |

*Why est_7_main is the main estimate:* Main table cited in text

### est_8 — In t1, e1_t versus e1_c on out_delta_words, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_main | main | Table 4, col Δ Words (2), row GenAI Role - Drafter | OLS regression with controls |  |  |  |  |  |  | 601 | −125.75∗∗∗ | -125.75 | regression_coefficient | count | 5.74 |  |  | ∗∗∗ |  |  | p. 13 ✓ “GenAI Role - Drafter −17.42∗∗∗ −125.75” | p. 12 ✓ “Furthermore, GenAI added more words when editing than people did (Table 4(2),𝑏 = −125.75, 𝑡 (595) = −21.91” |

*Why est_8_main is the main estimate:* Main table cited in text

### est_9 — In t1, e1_t versus e1_c on out_cosine, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_main | main | Table 4, col Cosine Diff. (3), row GenAI Role - Drafter | OLS regression with controls |  |  |  |  |  |  | 601 | −.22∗∗∗ | -0.22 | regression_coefficient | scale points | 0.01 |  |  | ∗∗∗ |  |  | p. 13 ✓ “\| GenAI Role - Drafter \| −.22∗∗∗ \|” | p. 12 ✓ “initial and final versions were more dissimilar2 when GenAI edited (Table 4(3),𝑏 = −.22, 𝑡 (595) = −17.53” |

*Why est_9_main is the main estimate:* Main table cited in text

### est_10 — In t1, e1_t versus e1_c on out_delta_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_main | main | Table 4, col Δ Score (4), row GenAI Role - Drafter | OLS regression with controls |  |  |  |  |  |  | 601 | −.94∗∗∗ | -0.94 | regression_coefficient | scale points | 0.1 |  |  | ∗∗∗ |  |  | p. 13 ✓ “\| GenAI Role - Drafter \| −.94∗∗∗ \|” | p. 12 ✓ “people’s edits did not improve the proposal’s average judge score as much as GenAI’s edits did (Table 4(4),𝑏 = −.94” |

*Why est_10_main is the main estimate:* Main table cited in text

### est_11 — In t2, e2_editor versus e2_c on out_prod, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_main | main | Table 6, col log(Productivity) (1), row GenAI Used | OLS regression with controls |  |  |  |  |  |  | 689 | .22∗ | 0.22 | regression_coefficient | log points | 0.09 |  |  | ∗ |  |  | p. 19 ✓ “\| GenAI Used \| .22∗ \|” | p. 18 ✓ “As predicted, people who used GenAI were more productive than those who did not use GenAI (Table 6(1), 𝑏 = .22” |

*Why est_11_main is the main estimate:* Main table cited in text

### est_12 — In t2, e2_editor versus e2_c on out_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_main | main | Table 6, col Average Judge Score (2), row GenAI Used | OLS regression with controls |  |  |  |  |  |  | 689 | .62∗∗∗ | 0.62 | regression_coefficient | scale points | 0.11 |  |  | ∗∗∗ |  |  | p. 19 ✓ “\| GenAI Used \| .62∗∗∗ \|” | p. 18 ✓ “driven by the increase in average judge score (Table 6(2), 𝑏 = .62, 𝑡 (680) = 5.70” |

*Why est_12_main is the main estimate:* Main table cited in text

### est_13 — In t2, e2_editor versus e2_c on out_time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_main | main | Table 6, col log(Time On Task) (3), row GenAI Used | OLS regression with controls |  |  |  |  |  |  | 694 | −.09 | -0.09 | regression_coefficient | log points | 0.08 |  |  |  |  |  | p. 19 ✓ “\| GenAI Used \| −.09 \|” | p. 18 ✓ “teachers did not save time by using GenAI relative to not using it (Table 6(3), 𝑏 = −.09” |

*Why est_13_main is the main estimate:* Main table cited in text

### est_14 — In t2, e2_editor versus e2_c on out_control, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_main | main | Table 7, col Control (1), row GenAI Used | OLS regression with controls |  |  |  |  |  |  | 694 | −10.73∗∗∗ | -10.73 | regression_coefficient | scale points | 1.68 |  |  | ∗∗∗ |  |  | p. 21 ✓ “\| GenAI Used \| −10.73∗∗∗ \|” | p. 20 ✓ “They experienced less control and responsibility when using GenAI (see Table 7, 𝑏 = −10.73” |

*Why est_14_main is the main estimate:* Main table cited in text

### est_15 — In t2, e2_editor versus e2_c on out_resp, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_main | main | Table 7, col Responsibility (2), row GenAI Used | OLS regression with controls |  |  |  |  |  |  | 694 | −10.13∗∗∗ | -10.13 | regression_coefficient | scale points | 1.89 |  |  | ∗∗∗ |  |  | p. 21 ✓ “\| GenAI Used \| −10.13∗∗∗ \|” | p. 20 ✓ “and 𝑏 = −10.13, 𝑡 (686) = −5.37, 𝑝 < . 001; 𝛽 = −0.23, respectively” |

*Why est_15_main is the main estimate:* Main table cited in text

### est_16 — In t2, e2_editor versus e2_c on out_creat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_main | main | Table 7, col Creativity (3), row GenAI Used | OLS regression with controls |  |  |  |  |  |  | 694 | −3.21 | -3.21 | regression_coefficient | scale points | 2.05 |  |  |  |  |  | p. 21 ✓ “\| GenAI Used \| −3.21 \|” | p. 20 ✓ “GenAI Collaboration did not impact people’s feelings of creativity (𝑏 = −3.21” |

*Why est_16_main is the main estimate:* Main table cited in text

### est_17 — In t2, e2_editor versus e2_c on out_motivate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_main | main | Table 8, col Motivation to Use Strategy, row GenAI Used | OLS regression with controls |  |  |  |  |  |  | 694 | −.57 | -0.57 | regression_coefficient | scale points | 1.77 |  |  |  |  |  | p. 22 ✓ “\| GenAI Used \| −.57 \|” | p. 21 ✓ “regardless of whether they used GenAI or how they used it (see Table 8,𝑏 = −.57” |

*Why est_17_main is the main estimate:* Main table cited in text

### est_18 — In t2, e2_editor versus e2_c on out_likely_use, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_main | main | Table 8, col Likelihood of Using Lesson Plan, row GenAI Used | OLS regression with controls |  |  |  |  |  |  | 694 | −3.92∗ | -3.92 | regression_coefficient | scale points | 1.85 |  |  | ∗ |  |  | p. 22 ✓ “\| GenAI Used \| −3.92∗ \|” | p. 21 ✓ “less likely to use their lesson plan in the classroom when they used GenAI” |

*Why est_18_main is the main estimate:* Main table cited in text

### est_19 — In t2, e2_editor versus e2_c on out_frustration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19_main | main | Table 30, col Difference, row Control-Editor | Independent samples t-test |  |  |  |  |  |  |  | 5.24 | 5.24 | mean_difference | scale points |  | [0.45, 10.02] | 0.03 | .03 | 2.15 |  | p. 46 ✓ “\| Control-Editor \| 5.24 \| 24.60 \| 19.36 \| 2.15 \| .03 \|” | p. 22 ✓ “Using GenAI to edit resulted in feeling less frustrated compared to the control (difference = 5.24” |

*Why est_19_main is the main estimate:* Exhibits matched with text

### est_20 — In t2, e2_editor versus e2_c on out_words, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20_main | main | Table 10, col # Words (1), row GenAI Used | OLS regression with controls |  |  |  |  |  |  | 694 | 206.55∗∗∗ | 206.55 | regression_coefficient | count | 15.77 |  |  | ∗∗∗ |  |  | p. 24 ✓ “\| GenAI Used \| 206.55∗∗∗ \|” | p. 23 ✓ “those using GenAI (regardless of strategy) produced lesson plans with 206 more words (see Table 10(1), 𝑏 = 206.55” |

*Why est_20_main is the main estimate:* Main table cited in text

### est_21 — In t2, e2_editor versus e2_c on out_objectives, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21_main | main | Table 10, col Objectives (2), row GenAI Used | OLS regression with controls |  |  |  |  |  |  | 683 | .20 | 0.2 | regression_coefficient | count | 0.12 |  |  |  |  |  | p. 24 ✓ “\| GenAI Used \| .20 \|” |  |

*Why est_21_main is the main estimate:* First column of preferred table for this outcome

### est_22 — In t2, e2_editor versus e2_c on out_write_time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22_main | main | Table 29, col Difference, row Control-Editor | Independent samples t-test |  |  |  |  |  |  |  | 0.41 | 0.41 | mean_difference | minutes |  | [0.23, 0.59] |  | <.01 | 4.38 |  | p. 45 ✓ “\| Control-Editor \| 0.41 \|” |  |

*Why est_22_main is the main estimate:* Only table for this outcome

### est_23 — In t2, e2_drafter versus e2_c on out_prod, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23_main | main | Table 20, col Difference, row Control-Drafter | Independent samples t-test |  |  |  |  |  |  |  | -0.22 | -0.22 | mean_difference | ratio |  | [-0.37, -0.07] |  | <.01 | -2.82 |  | p. 42 ✓ “\| Control-Drafter \| -0.22 \|” |  |

*Why est_23_main is the main estimate:* Table showing contrast for this outcome

### est_24 — In t2, e2_drafter versus e2_c on out_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24_main | main | Table 22, col Difference, row Control-Drafter | Independent samples t-test |  |  |  |  |  |  |  | -.44 | -0.44 | mean_difference | scale points |  | [-0.64, -0.24] |  | <.01 | -4.33 |  | p. 42 ✓ “\| Control-Drafter \| -.44 \|” |  |

*Why est_24_main is the main estimate:* Table showing contrast for this outcome

### est_25 — In t2, e2_drafter versus e2_c on out_time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25_main | main | Table 24, col Difference, row Control-Drafter | Independent samples t-test |  |  |  |  |  |  |  | 0.15 | 0.15 | mean_difference | minutes |  | [0.0, 0.29] | 0.04 | .04 | 2.02 |  | p. 42 ✓ “\| Control-Drafter \| 0.15 \|” |  |

*Why est_25_main is the main estimate:* Table showing contrast for this outcome

### est_26 — In t2, e2_drafter versus e2_c on out_control, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26_main | main | Table 25, col Difference, row Control-Drafter | Independent samples t-test |  |  |  |  |  |  |  | 11.34 | 11.34 | mean_difference | scale points |  | [8.37, 14.3] |  | <.01 | 7.51 |  | p. 43 ✓ “\| Control-Drafter \| 11.34 \|” |  |

*Why est_26_main is the main estimate:* Table showing contrast for this outcome

### est_27 — In t2, e2_drafter versus e2_c on out_resp, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27_main | main | Table 26, col Difference, row Control-Drafter | Independent samples t-test |  |  |  |  |  |  |  | 17.29 | 17.29 | mean_difference | scale points |  | [14.01, 20.56] |  | <.01 | 10.37 |  | p. 43 ✓ “\| Control-Drafter \| 17.29 \|” |  |

*Why est_27_main is the main estimate:* Table showing contrast for this outcome

### est_28 — In t2, e2_drafter versus e2_c on out_creat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28_main | main | Table 27, col Difference, row Control-Drafter | Independent samples t-test |  |  |  |  |  |  |  | 119.63 | 119.63 | mean_difference | scale points |  | [16.03, 23.22] | 0.0 | 0.00 | 10.72 |  | p. 43 ✓ “\| Control-Drafter \| 119.63 \|” |  |

*Why est_28_main is the main estimate:* Table showing contrast for this outcome

### est_29 — In t2, e2_drafter versus e2_c on out_motivate, for full sample

*No estimate mapped.*

### est_30 — In t2, e2_drafter versus e2_c on out_likely_use, for full sample

*No estimate mapped.*

### est_31 — In t2, e2_drafter versus e2_c on out_frustration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31_main | main | Table 30, col Difference, row Control-Drafter | Independent samples t-test |  |  |  |  |  |  |  | 4.23 | 4.23 | mean_difference | scale points |  | [-0.05, 8.5] | 0.05 | .05 | 1.94 |  | p. 46 ✓ “\| Control-Drafter \| 4.23 \|” |  |

*Why est_31_main is the main estimate:* Table showing contrast for this outcome

### est_32 — In t2, e2_drafter versus e2_c on out_words, for full sample

*No estimate mapped.*

### est_33 — In t2, e2_drafter versus e2_c on out_objectives, for full sample

*No estimate mapped.*

### est_34 — In t2, e2_drafter versus e2_editor on out_prod, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34_main | main | Table 6, col log(Productivity) (1), row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 689 | −.04 | -0.04 | regression_coefficient | log points | 0.08 |  |  |  |  |  | p. 19 ✓ “\| GenAI Drafter \| −.04 \|” |  |

*Why est_34_main is the main estimate:* Main table for this contrast

### est_35 — In t2, e2_drafter versus e2_editor on out_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35_main | main | Table 6, col Average Judge Score (2), row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 689 | −.20 | -0.2 | regression_coefficient | scale points | 0.1 |  |  |  |  |  | p. 19 ✓ “\| GenAI Drafter \| −.20 \|” |  |

*Why est_35_main is the main estimate:* Main table for this contrast

### est_36 — In t2, e2_drafter versus e2_editor on out_time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36_main | main | Table 6, col log(Time On Task) (3), row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 694 | −.03 | -0.03 | regression_coefficient | log points | 0.08 |  |  |  |  |  | p. 19 ✓ “\| GenAI Drafter \| −.03 \|” |  |

*Why est_36_main is the main estimate:* Main table for this contrast

### est_37 — In t2, e2_drafter versus e2_editor on out_control, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37_main | main | Table 7, col Control (1), row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 694 | −.73 | -0.73 | regression_coefficient | scale points | 1.59 |  |  |  |  |  | p. 21 ✓ “\| GenAI Drafter \| −.73 \|” |  |

*Why est_37_main is the main estimate:* Main table for this contrast

### est_38 — In t2, e2_drafter versus e2_editor on out_resp, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38_main | main | Table 7, col Responsibility (2), row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 694 | −7.22∗∗∗ | -7.22 | regression_coefficient | scale points | 1.79 |  |  | ∗∗∗ |  |  | p. 21 ✓ “\| GenAI Drafter \| −7.22∗∗∗ \|” | p. 20 ✓ “less responsible and creative when using GenAI to draft than edit ( 𝑏 = −7.22, 𝑡 (686) = −4.04” |

*Why est_38_main is the main estimate:* Main table for this contrast

### est_39 — In t2, e2_drafter versus e2_editor on out_creat, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39_main | main | Table 7, col Creativity (3), row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 694 | −16.38∗∗∗ | -16.38 | regression_coefficient | scale points | 1.95 |  |  | ∗∗∗ |  |  | p. 21 ✓ “\| GenAI Drafter \| −16.38∗∗∗ \|” | p. 20 ✓ “and 𝑏 = −16.38, 𝑡 (686) = −8.42, 𝑝 < 0.001” |

*Why est_39_main is the main estimate:* Main table for this contrast

### est_40 — In t2, e2_drafter versus e2_editor on out_motivate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40_main | main | Table 8, col Motivation to Use Strategy, row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 694 | −2.09 | -2.09 | regression_coefficient | scale points | 1.68 |  |  |  |  |  | p. 22 ✓ “\| GenAI Drafter \| −2.09 \|” |  |

*Why est_40_main is the main estimate:* Main table for this contrast

### est_41 — In t2, e2_drafter versus e2_editor on out_likely_use, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41_main | main | Table 8, col Likelihood of Using Lesson Plan, row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 694 | −3.25 | -3.25 | regression_coefficient | scale points | 1.75 |  |  |  |  |  | p. 22 ✓ “\| GenAI Drafter \| −3.25 \|” |  |

*Why est_41_main is the main estimate:* Main table for this contrast

### est_42 — In t2, e2_drafter versus e2_editor on out_frustration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42_main | main | Table 30, col Difference, row Drafter-Editor | Independent samples t-test |  |  |  |  |  |  |  | 1.01 | 1.01 | mean_difference | scale points |  | [-3.49, 5.51] | 0.66 | 0.66 | 0.44 |  | p. 46 ✓ “\| Drafter-Editor \| 1.01 \|” |  |

*Why est_42_main is the main estimate:* Table showing contrast for this outcome

### est_43 — In t2, e2_drafter versus e2_editor on out_words, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43_main | main | Table 10, col # Words (1), row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 694 | −26.11 | -26.11 | regression_coefficient | count | 14.95 |  |  |  |  |  | p. 24 ✓ “\| GenAI Drafter \| −26.11 \|” |  |

*Why est_43_main is the main estimate:* Main table for this contrast

### est_44 — In t2, e2_drafter versus e2_editor on out_objectives, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44_main | main | Table 10, col Objectives (2), row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 683 | .59∗∗∗ | 0.59 | regression_coefficient | count | 0.11 |  |  | ∗∗∗ |  |  | p. 24 ✓ “\| GenAI Drafter \| .59∗∗∗ \|” |  |

*Why est_44_main is the main estimate:* Main table for this contrast

### est_45 — In t2, e2_drafter versus e2_editor on out_delta_words, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45_main | main | Table 10, col Δ Word (3), row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 463 | −262.74∗∗∗ | -262.74 | regression_coefficient | count | 17.72 |  |  | ∗∗∗ |  |  | p. 24 ✓ “\| GenAI Drafter \| −262.74∗∗∗ \|” |  |

*Why est_45_main is the main estimate:* Main table for this contrast

### est_46 — In t2, e2_drafter versus e2_editor on out_cosine, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46_main | main | Table 10, col Cosine Diff (4), row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 463 | −.18∗∗∗ | -0.18 | regression_coefficient | scale points | 0.02 |  |  | ∗∗∗ |  |  | p. 24 ✓ “\| GenAI Drafter \| −.18∗∗∗ \|” |  |

*Why est_46_main is the main estimate:* Main table for this contrast

### est_47 — In t2, e2_drafter versus e2_editor on out_delta_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47_main | main | Table 10, col Δ Avg. Judge Score (5), row GenAI Drafter | OLS regression with controls |  |  |  |  |  |  | 459 | −1.02∗∗∗ | -1.02 | regression_coefficient | scale points | 0.14 |  |  | ∗∗∗ |  |  | p. 24 ✓ “\| GenAI Drafter \| −1.02∗∗∗ \|” |  |

*Why est_47_main is the main estimate:* Main table for this contrast

### est_48 — In t2, e2_drafter versus e2_editor on out_pred_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48_main | main | Table 36, col Difference, row Drafter-Editor | Independent samples t-test |  |  |  |  |  |  |  | 1.01 | 1.01 | mean_difference | scale points |  | [0.49, 1.14] | 0.66 | 0.66 | 0.44 |  | p. 50 ✓ “\| Drafter-Editor \| 1.01 \|” |  |

*Why est_48_main is the main estimate:* Table matching this contrast

### est_49 — In t2, e2_retro versus e2_editor on out_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49_main | main | Table 34, col Difference, row Ret.Control-Editor | Independent samples t-test |  |  |  |  |  |  |  | 0.01 | 0.01 | mean_difference | scale points |  | [-0.15, 0.16] | 0.94 | 0.94 | 0.08 |  | p. 48 ✓ “\| Ret.Control-Editor \| 0.01 \|” |  |

*Why est_49_main is the main estimate:* Table matching this contrast

### est_50 — In t2, e2_retro versus e2_editor on out_words, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50_main | main | Table 31, col Difference, row Retro Control-Editor | Independent samples t-test |  |  |  |  |  |  |  | 2.48 | 2.48 | mean_difference | count |  | [-14.44, 19.41] | 0.77 | 0.77 | .29 |  | p. 47 ✓ “\| Retro Control-Editor \| 2.48 \|” |  |

*Why est_50_main is the main estimate:* Table matching this contrast

### est_51 — In t2, e2_retro versus e2_drafter on out_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51_main | main | Table 34, col Difference, row Ret.Control-Drafter | Independent samples t-test |  |  |  |  |  |  |  | 0.24 | 0.24 | mean_difference | scale points |  | [0.07, 0.41] | 0.01 | 0.01 | 2.73 |  | p. 48 ✓ “\| Ret.Control-Drafter \| 0.24 \|” |  |

*Why est_51_main is the main estimate:* Table matching this contrast

### est_52 — In t2, e2_drafter versus e2_ai_only on out_score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52_main | main | text | t-test |  |  |  |  |  |  |  | −.32 | -0.32 | mean_difference | scale points |  |  |  | < .01 | -3.57 |  | p. 28 ✓ “difference = −.32, 𝑡 (284) = −3.57, 𝑝 =< .01” |  |

*Why est_52_main is the main estimate:* Only reported in text

### Estimands without a number

- est_29: No table or text presents a Control-Drafter contrast for motivation.
- est_30: No table or text presents a Control-Drafter contrast for likelihood of using lesson plan.
- est_32: No table or text presents a Control-Drafter contrast for number of words.
- est_33: No table or text presents a Control-Drafter contrast for objectives.

### Effect estimates in the exhibits that belong to no estimand

- Table 11, All rows and columns: T-tests for Productivity (alternative metrics for Exp 1)
- Table 12, All rows and columns: T-tests for Average Judge Score (alternative metrics for Exp 1)
- Table 13, All rows and columns: T-tests for Time (alternative metrics for Exp 1)
- Table 14, All rows and columns: T-tests for Control (alternative metrics for Exp 1)
- Table 15, All rows and columns: T-tests for Responsibility (alternative metrics for Exp 1)
- Table 16, All rows and columns: T-tests for Productivity (Alternative metrics for Exp 1 Creativity)
- Table 17, All rows and columns: T-tests for Miscalibration of change
- Table 18, All rows and columns: Robustness check regressions for Exp 1 Productivity
- Table 19, All rows and columns: Robustness check regressions for Exp 1 Psychology
- Table 21, All rows and columns: Within-subject comparisons (initial vs final drafts)
- Table 23, All rows and columns: Scores directly after AI intervention
- Table 28, All rows and columns: Mediation effect analysis
- Table 32, All rows and columns: Within-subject criteria change
- Table 33, All rows and columns: Within-subject criteria change for retrospective
- Table 35, All rows and columns: Regressions predicting different average judge score for retrospective
- Table 37, All rows and columns: Robustness check regressions for Exp 2 Productivity
- Table 38, All rows and columns: Robustness check regressions for Exp 2 Psychology

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 4 ✗) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 698 (p. 15 ✓) |
| preregistered | "yes" (p. 6 ✓) |
| incentivized | "yes" (p. 6 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | ["other"] [proposed: psychological experience of work] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The paper contains two experiments. In Experiment 1, participants were randomly assigned to GenAI collaboration strategies. In Experiment 2, participants assigned to the GenAI condition chose their strategy." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Podcast Pitch Generation" |
| task_label | "writing" (p. 6 ✓) |
| soc_major_group | "27" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Participants were recruited via Prolific and completed the task via an online survey." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "GenAI Editor" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "participants... from Prolific" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Participants drafted their own pitch, which was then sent to GenAI for editing." (p. 7 ✓) |
| arm_notes | "The paper states 'submitted that as their final lesson plan' presumably a typo for 'podcast pitch' in Study 1." |
| ai_model | "ChatGPT Model 4.5" (p. 6 ✓) |
| ai_role | "other" [proposed: AI edits human draft] (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GenAI Drafter" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants... from Prolific" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "GenAI drafted the pitch, and participants could make edits to it." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT Model 4.5" (p. 6 ✓) |
| ai_role | "human_review" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Lesson Plan Creation" |
| task_label | "writing" (p. 16 ✓) |
| soc_major_group | "25" (p. 15 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | "Participants in the GenAI condition chose their collaboration strategy (drafter or editor)." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 16 ✓) |
| sample_population | "teachers, who taught grades 4 to 12" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | 231 (p. 15 ✓) |
| arm_description | "Participants wrote their lesson plan without any GenAI assistance." (p. 16 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 16 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "GenAI Editor" |
| is_baseline | true |
| control_type | "other_ai" (p. 16 ✓) |
| sample_population | "teachers, who taught grades 4 to 12" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Participants chose to draft their own lesson plan and have GenAI edit it." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT Model 4.5" (p. 6 ✓) |
| ai_role | "other" [proposed: AI edits human draft] (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "GenAI Drafter" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "teachers, who taught grades 4 to 12" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Participants chose to have GenAI draft the lesson plan and they edited it." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT Model 4.5" (p. 6 ✓) |
| ai_role | "human_review" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Retrospective GenAI Editor" |
| is_baseline | false |
| control_type | null (p. 27 ✓) |
| sample_population | "teachers, who taught grades 4 to 12" (p. 15 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 27 ✓) |
| arm_description | "Lesson plans from the control condition were input into GenAI for editing without user knowledge or involvement." (p. 27 ✓) |
| arm_notes | "This arm involved running the control condition's drafts through GenAI editing post-hoc." |
| ai_model | "ChatGPT Model 4.5" (p. 6 ✓) |
| ai_role | "other" [proposed: AI edits human draft without human review] (p. 27 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 27 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "GenAI Only" |
| is_baseline | true |
| control_type | "ai_alone" (p. 28 ✓) |
| sample_population | "teachers, who taught grades 4 to 12" (p. 28 ✓) |
| sample_population_type | "professionals_in_domain" (p. 28 ✓) |
| sample_expertise | "expert" (p. 28 ✓) |
| sample_representativeness | "non_representative_sample" (p. 28 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | null (p. 28 ✓) |
| arm_description | "Draft produced by GenAI without any human editing." (p. 28 ✓) |
| arm_notes | "This arm is just the initial AI drafts produced for the GenAI Drafter condition." |
| ai_model | "ChatGPT Model 4.5" (p. 6 ✓) |
| ai_role | "ai_only" (p. 28 ✓) |
| is_agentic | false (p. 28 ✓) |
| ai_measure | "experimental_access" (p. 28 ✓) |

## The assembled record and its checks

2 task(s), 7 arm(s), 87 result row(s) (39 reference-arm rows, 87 marked main). Quotes found: 243/244.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Productivity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Log(Productivity) (1), row GenAI Role - Drafter |
| T1 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | .08 | 0.05 |  | Table 2, col Log(Productivity) (1), row GenAI Role - Drafter |
| T1 | C |  | Average Judge Score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Average Judge Score (2), row GenAI Role - Drafter |
| T1 | T1 | C | Average Judge Score | full sample |  | main | ✓ |  |  |  | −.10 | 0.07 |  | Table 2, col Average Judge Score (2), row GenAI Role - Drafter |
| T1 | C |  | Total Time / Time On Task | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Log(Total Time) (3), row GenAI Role - Drafter |
| T1 | T1 | C | Total Time / Time On Task | full sample |  | main | ✓ |  |  |  | −.11∗ | 0.05 | ∗ | Table 2, col Log(Total Time) (3), row GenAI Role - Drafter |
| T1 | C |  | Feelings of Control | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Control (1), row GenAI Role - Drafter |
| T1 | T1 | C | Feelings of Control | full sample |  | main | ✓ |  |  |  | −7.49∗∗∗ | 2.06 | ∗∗∗ | Table 3, col Control (1), row GenAI Role - Drafter |
| T1 | C |  | Feelings of Responsibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Responsibility (2), row GenAI Role - Drafter |
| T1 | T1 | C | Feelings of Responsibility | full sample |  | main | ✓ |  |  |  | −7.74∗∗∗ | 2.04 | ∗∗∗ | Table 3, col Responsibility (2), row GenAI Role - Drafter |
| T1 | C |  | Feelings of Creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Creativity (3), row GenAI Role - Drafter |
| T1 | T1 | C | Feelings of Creativity | full sample |  | main | ✓ |  |  |  | −17.11∗∗∗ | 1.99 | ∗∗∗ | Table 3, col Creativity (3), row GenAI Role - Drafter |
| T1 | C |  | Number of Words | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col # Words (1), row GenAI Role - Drafter |
| T1 | T1 | C | Number of Words | full sample |  | main | ✓ |  |  |  | −17.42∗∗∗ | 3.94 | ∗∗∗ | Table 4, col # Words (1), row GenAI Role - Drafter |
| T1 | C |  | Change in Words (Delta Words) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Δ Words (2), row GenAI Role - Drafter |
| T1 | T1 | C | Change in Words (Delta Words) | full sample |  | main | ✓ |  |  |  | −125.75∗∗∗ | 5.74 | ∗∗∗ | Table 4, col Δ Words (2), row GenAI Role - Drafter |
| T1 | C |  | Cosine Difference | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Cosine Diff. (3), row GenAI Role - Drafter |
| T1 | T1 | C | Cosine Difference | full sample |  | main | ✓ |  |  |  | −.22∗∗∗ | 0.01 | ∗∗∗ | Table 4, col Cosine Diff. (3), row GenAI Role - Drafter |
| T1 | C |  | Delta Average Judge Score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Δ Score (4), row GenAI Role - Drafter |
| T1 | T1 | C | Delta Average Judge Score | full sample |  | main | ✓ |  |  |  | −.94∗∗∗ | 0.1 | ∗∗∗ | Table 4, col Δ Score (4), row GenAI Role - Drafter |
| T2 | C2 |  | Productivity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col log(Productivity) (1), row GenAI Used |
| T2 | C3 | C2 | Productivity | full sample |  | main | ✓ |  |  |  | .22∗ | 0.09 | ∗ | Table 6, col log(Productivity) (1), row GenAI Used |
| T2 | C2 |  | Average Judge Score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Average Judge Score (2), row GenAI Used |
| T2 | C3 | C2 | Average Judge Score | full sample |  | main | ✓ |  |  |  | .62∗∗∗ | 0.11 | ∗∗∗ | Table 6, col Average Judge Score (2), row GenAI Used |
| T2 | C2 |  | Total Time / Time On Task | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col log(Time On Task) (3), row GenAI Used |
| T2 | C3 | C2 | Total Time / Time On Task | full sample |  | main | ✓ |  |  |  | −.09 | 0.08 |  | Table 6, col log(Time On Task) (3), row GenAI Used |
| T2 | C2 |  | Feelings of Control | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Control (1), row GenAI Used |
| T2 | C3 | C2 | Feelings of Control | full sample |  | main | ✓ |  |  |  | −10.73∗∗∗ | 1.68 | ∗∗∗ | Table 7, col Control (1), row GenAI Used |
| T2 | C2 |  | Feelings of Responsibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Responsibility (2), row GenAI Used |
| T2 | C3 | C2 | Feelings of Responsibility | full sample |  | main | ✓ |  |  |  | −10.13∗∗∗ | 1.89 | ∗∗∗ | Table 7, col Responsibility (2), row GenAI Used |
| T2 | C2 |  | Feelings of Creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Creativity (3), row GenAI Used |
| T2 | C3 | C2 | Feelings of Creativity | full sample |  | main | ✓ |  |  |  | −3.21 | 2.05 |  | Table 7, col Creativity (3), row GenAI Used |
| T2 | C2 |  | Motivation to Use Strategy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Motivation to Use Strategy, row GenAI Used |
| T2 | C3 | C2 | Motivation to Use Strategy | full sample |  | main | ✓ |  |  |  | −.57 | 1.77 |  | Table 8, col Motivation to Use Strategy, row GenAI Used |
| T2 | C2 |  | Likelihood of Using Lesson Plan | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Likelihood of Using Lesson Plan, row GenAI Used |
| T2 | C3 | C2 | Likelihood of Using Lesson Plan | full sample |  | main | ✓ |  |  |  | −3.92∗ | 1.85 | ∗ | Table 8, col Likelihood of Using Lesson Plan, row GenAI Used |
| T2 | C2 |  | Frustration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 30, col Difference, row Control-Editor |
| T2 | C3 | C2 | Frustration | full sample |  | main | ✓ |  |  |  | 5.24 |  | 0.03 | Table 30, col Difference, row Control-Editor |
| T2 | C2 |  | Number of Words | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col # Words (1), row GenAI Used |
| T2 | C3 | C2 | Number of Words | full sample |  | main | ✓ |  |  |  | 206.55∗∗∗ | 15.77 | ∗∗∗ | Table 10, col # Words (1), row GenAI Used |
| T2 | C2 |  | Number of Objectives | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Objectives (2), row GenAI Used |
| T2 | C3 | C2 | Number of Objectives | full sample |  | main | ✓ |  |  |  | .20 | 0.12 |  | Table 10, col Objectives (2), row GenAI Used |
| T2 | C2 |  | Write Time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 29, col Difference, row Control-Editor |
| T2 | C3 | C2 | Write Time | full sample |  | main | ✓ |  |  |  | 0.41 |  | <.01 | Table 29, col Difference, row Control-Editor |
| T2 | T2 | C2 | Productivity | full sample |  | main | ✓ |  |  |  | -0.22 |  | <.01 | Table 20, col Difference, row Control-Drafter |
| T2 | T2 | C2 | Average Judge Score | full sample |  | main | ✓ |  |  |  | -.44 |  | <.01 | Table 22, col Difference, row Control-Drafter |
| T2 | T2 | C2 | Total Time / Time On Task | full sample |  | main | ✓ |  |  |  | 0.15 |  | 0.04 | Table 24, col Difference, row Control-Drafter |
| T2 | T2 | C2 | Feelings of Control | full sample |  | main | ✓ |  |  |  | 11.34 |  | <.01 | Table 25, col Difference, row Control-Drafter |
| T2 | T2 | C2 | Feelings of Responsibility | full sample |  | main | ✓ |  |  |  | 17.29 |  | <.01 | Table 26, col Difference, row Control-Drafter |
| T2 | T2 | C2 | Feelings of Creativity | full sample |  | main | ✓ |  |  |  | 119.63 |  | 0.0 | Table 27, col Difference, row Control-Drafter |
| T2 | T2 | C2 | Frustration | full sample |  | main | ✓ |  |  |  | 4.23 |  | 0.05 | Table 30, col Difference, row Control-Drafter |
| T2 | C3 |  | Productivity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col log(Productivity) (1), row GenAI Drafter |
| T2 | T2 | C3 | Productivity | full sample |  | main | ✓ |  |  |  | −.04 | 0.08 |  | Table 6, col log(Productivity) (1), row GenAI Drafter |
| T2 | C3 |  | Average Judge Score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Average Judge Score (2), row GenAI Drafter |
| T2 | T2 | C3 | Average Judge Score | full sample |  | main | ✓ |  |  |  | −.20 | 0.1 |  | Table 6, col Average Judge Score (2), row GenAI Drafter |
| T2 | C3 |  | Total Time / Time On Task | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col log(Time On Task) (3), row GenAI Drafter |
| T2 | T2 | C3 | Total Time / Time On Task | full sample |  | main | ✓ |  |  |  | −.03 | 0.08 |  | Table 6, col log(Time On Task) (3), row GenAI Drafter |
| T2 | C3 |  | Feelings of Control | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Control (1), row GenAI Drafter |
| T2 | T2 | C3 | Feelings of Control | full sample |  | main | ✓ |  |  |  | −.73 | 1.59 |  | Table 7, col Control (1), row GenAI Drafter |
| T2 | C3 |  | Feelings of Responsibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Responsibility (2), row GenAI Drafter |
| T2 | T2 | C3 | Feelings of Responsibility | full sample |  | main | ✓ |  |  |  | −7.22∗∗∗ | 1.79 | ∗∗∗ | Table 7, col Responsibility (2), row GenAI Drafter |
| T2 | C3 |  | Feelings of Creativity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Creativity (3), row GenAI Drafter |
| T2 | T2 | C3 | Feelings of Creativity | full sample |  | main | ✓ |  |  |  | −16.38∗∗∗ | 1.95 | ∗∗∗ | Table 7, col Creativity (3), row GenAI Drafter |
| T2 | C3 |  | Motivation to Use Strategy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Motivation to Use Strategy, row GenAI Drafter |
| T2 | T2 | C3 | Motivation to Use Strategy | full sample |  | main | ✓ |  |  |  | −2.09 | 1.68 |  | Table 8, col Motivation to Use Strategy, row GenAI Drafter |
| T2 | C3 |  | Likelihood of Using Lesson Plan | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Likelihood of Using Lesson Plan, row GenAI Drafter |
| T2 | T2 | C3 | Likelihood of Using Lesson Plan | full sample |  | main | ✓ |  |  |  | −3.25 | 1.75 |  | Table 8, col Likelihood of Using Lesson Plan, row GenAI Drafter |
| T2 | C3 |  | Frustration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 30, col Difference, row Drafter-Editor |
| T2 | T2 | C3 | Frustration | full sample |  | main | ✓ |  |  |  | 1.01 |  | 0.66 | Table 30, col Difference, row Drafter-Editor |
| T2 | C3 |  | Number of Words | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col # Words (1), row GenAI Drafter |
| T2 | T2 | C3 | Number of Words | full sample |  | main | ✓ |  |  |  | −26.11 | 14.95 |  | Table 10, col # Words (1), row GenAI Drafter |
| T2 | C3 |  | Number of Objectives | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Objectives (2), row GenAI Drafter |
| T2 | T2 | C3 | Number of Objectives | full sample |  | main | ✓ |  |  |  | .59∗∗∗ | 0.11 | ∗∗∗ | Table 10, col Objectives (2), row GenAI Drafter |
| T2 | C3 |  | Change in Words (Delta Words) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Δ Word (3), row GenAI Drafter |
| T2 | T2 | C3 | Change in Words (Delta Words) | full sample |  | main | ✓ |  |  |  | −262.74∗∗∗ | 17.72 | ∗∗∗ | Table 10, col Δ Word (3), row GenAI Drafter |
| T2 | C3 |  | Cosine Difference | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Cosine Diff (4), row GenAI Drafter |
| T2 | T2 | C3 | Cosine Difference | full sample |  | main | ✓ |  |  |  | −.18∗∗∗ | 0.02 | ∗∗∗ | Table 10, col Cosine Diff (4), row GenAI Drafter |
| T2 | C3 |  | Delta Average Judge Score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Δ Avg. Judge Score (5), row GenAI Drafter |
| T2 | T2 | C3 | Delta Average Judge Score | full sample |  | main | ✓ |  |  |  | −1.02∗∗∗ | 0.14 | ∗∗∗ | Table 10, col Δ Avg. Judge Score (5), row GenAI Drafter |
| T2 | C3 |  | Predicted vs Actual Score Change | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 36, col Difference, row Drafter-Editor |
| T2 | T2 | C3 | Predicted vs Actual Score Change | full sample |  | main | ✓ |  |  |  | 1.01 |  | 0.66 | Table 36, col Difference, row Drafter-Editor |
| T2 | T3 | C3 | Average Judge Score | full sample |  | main | ✓ |  |  |  | 0.01 |  | 0.94 | Table 34, col Difference, row Ret.Control-Editor |
| T2 | T3 | C3 | Number of Words | full sample |  | main | ✓ |  |  |  | 2.48 |  | 0.77 | Table 31, col Difference, row Retro Control-Editor |
| T2 | T2 |  | Average Judge Score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 34, col Difference, row Ret.Control-Drafter |
| T2 | T3 | T2 | Average Judge Score | full sample |  | main | ✓ |  |  |  | 0.24 |  | 0.01 | Table 34, col Difference, row Ret.Control-Drafter |
| T2 | C4 |  | Average Judge Score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C4 | Average Judge Score | full sample |  | main | ✓ |  |  |  | −.32 |  | < .01 | text |

### Checks: 2 failing, 234 warnings

- **fail** `study.unit_of_analysis` quote_not_found: quote not found in the PDF text (p. 4): "we examined how GenAI collaboration strategies... influenced people’s productivity as well as their psychological experi"
- **fail** `tasks[1].results[29]` effect_outside_ci: effect_value lies outside its interval
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 601 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 601 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 601 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 601 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 2.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 601 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 2.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 601 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 1.99 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 601 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 3.94 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 601 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 5.74 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 601 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 601 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 689 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.09 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 689 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 694 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 694 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 1.68 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 694 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = 1.89 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 694 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:se` number_on_page_not_in_quote: se = 2.05 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 694 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:se` number_on_page_not_in_quote: se = 1.77 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 694 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:se` number_on_page_not_in_quote: se = 1.85 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.45 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:ci_high` number_on_page_not_in_quote: ci_high = 10.02 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 694 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:se` number_on_page_not_in_quote: se = 15.77 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 683 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:se` number_on_page_not_in_quote: se = 0.12 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.23 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.59 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.37 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.07 is on the cited page but not in the quote
- **warn** `tasks[1].results[25].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.64 is on the cited page but not in the quote
- **warn** `tasks[1].results[25].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.24 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.29 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].effect:p_value` number_on_page_not_in_quote: p_value = 0.04 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:ci_low` number_on_page_not_in_quote: ci_low = 8.37 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:ci_high` number_on_page_not_in_quote: ci_high = 14.3 is on the cited page but not in the quote
- **warn** `tasks[1].results[28].effect:ci_low` number_on_page_not_in_quote: ci_low = 14.01 is on the cited page but not in the quote
- **warn** `tasks[1].results[28].effect:ci_high` number_on_page_not_in_quote: ci_high = 20.56 is on the cited page but not in the quote
- **warn** `tasks[1].results[29].effect:ci_low` number_on_page_not_in_quote: ci_low = 16.03 is on the cited page but not in the quote
- **warn** `tasks[1].results[29].effect:ci_high` number_on_page_not_in_quote: ci_high = 23.22 is on the cited page but not in the quote
- **warn** `tasks[1].results[29].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.05 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:ci_high` number_on_page_not_in_quote: ci_high = 8.5 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:p_value` number_on_page_not_in_quote: p_value = 0.05 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 7 of 7; outcomes 16 of 16
- estimands: 52 in both runs, 0 only here, 0 only in r2
- estimates: 48 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 7/8, arms 51/56
- design cells over 0 runs and the primary: 71 agree, 7 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].task_label`: 'writing' by 2 of 3 readings; also persuasion_negotiation (1)
- `tasks[0].arms[0].ai_role`: 'other' by 2 of 3 readings; also ai_review (1)
- `tasks[1].task_label`: 'planning_scheduling' by 2 of 3 readings; also writing (1)
- `tasks[1].arms[1].ai_role`: 'other' by 2 of 3 readings; also ai_review (1)
- `tasks[1].arms[3].ai_role`: 'other' by 2 of 3 readings; also ai_review (1)
- `tasks[1].arms[4].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[1].arms[4].sample_expertise`: 'expert' by 2 of 3 readings; also not_applicable (1)
