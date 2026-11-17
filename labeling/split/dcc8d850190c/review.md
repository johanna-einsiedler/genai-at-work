# Split extraction, a trial — How Generative AI Impacts Content Engagement: Evidence from an Online Learning Platform (dcc8d850190c)

Four passes run 2026-11-18 00:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 194,981 input and 159,195 output tokens, about $2.30. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Study 1: Field experiment on Yellowdig | Learners in an online course were randomly assigned to write weekly discussion posts using AI-only, AI-assisted, or Human conditions. | 452 learners enrolled in an 8-week online course on digital marketing | p. 11 ✓ “The field experiment was conducted in an eight-week online course on digital marketing offered between May and July 2023.” |
| T2 | Study 2: Post Generation | Participants drafted a discussion post using either AI-only, AI-assisted, or Human conditions on a custom platform. | 178 participants recruited on Prolific | p. 19 ✓ “we recruit 180 participants in the U.S. using the Prolific platform... Once the participants finished writing their posts, we collected demographic information.” |
| T3 | Study 2: Post Evaluation | A separate set of participants evaluated a subset of posts generated in Study 2, assessing engagement, informativeness, and complexity. | 599 respondents recruited on Prolific | p. 20 ✓ “Our sample comprised 599 respondents, after excluding 51 who did not complete the survey and two who failed an embedded attention check. Each participant evaluated four posts” |
| T4 | Study 3: Post Generation | Participants drafted a discussion post under AI-only, AI-assisted, Choice, or Human conditions. | 250 participants recruited on Prolific | p. 27 ✓ “we recruited 311 participants to generate posts. Of these, 250 provided a valid post after our automated pasting checks” |
| T5 | Study 3: Post Evaluation | A separate set of participants evaluated posts generated in Study 3, assessing engagement, informativeness, and complexity. | 790 evaluators recruited on Prolific | p. 28 ✓ “for the post evaluation step, we recruited 826 participants on Prolific... The final sample comprised N = 790 evaluators” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human | Write posts with human inputs only | learners in online course |  |  | p. 12 ✓ “In the Human condition, participants were encouraged to write posts with human inputs only.” |
| T1 | T1 |  |  | AI-only | Use GenAI tools to craft posts without specific guidance on AI use | learners in online course |  |  | p. 11 ✓ “In the AI-only condition, participants were encouraged to use GenAI to generate their posts.” |
| T2 | T1 |  |  | AI-assisted | Interact actively with AI by refining prompts and editing outputs before posting | learners in online course |  |  | p. 11 ✓ “In theAI-assisted condition, participants were encouraged to refine AI-generated outputs through prompt en6The research” |
| C2 | T2 | yes | no_ai_concurrent | Human | Write post with human inputs only without AI interface | participants on Prolific |  |  | p. 19 ✓ “In the Human condition, participants access the same text box but no interface to use AI” |
| T3 | T2 |  |  | AI-only | Use AI to generate post with exactly one additional prompt allowed | participants on Prolific |  |  | p. 19 ✓ “In the AI-only condition, they could revise the post once by sending an additional prompt.” |
| T4 | T2 |  |  | AI-assisted | Use AI to generate post with up to ten prompts allowed | participants on Prolific |  |  | p. 19 ✓ “In the AI-assisted condition, they could send additional prompts up to ten times.” |
| C3 | T3 | yes | no_ai_concurrent | Evaluate Human | Evaluate human-written posts | evaluators on Prolific |  |  | p. 20 ✓ “we carry forward only one AI condition (i.e., the AI-assisted condition) into the post evaluation step of Study 2... 103 posts for evaluation (52 Human and 51 AI-assisted).” |
| T5 | T3 |  |  | Evaluate AI-assisted | Evaluate AI-assisted posts | evaluators on Prolific |  |  | p. 20 ✓ “we carry forward only one AI condition (i.e., the AI-assisted condition) into the post evaluation step of Study 2... 103 posts for evaluation (52 Human and 51 AI-assisted).” |
| C4 | T4 | yes | no_ai_concurrent | Human | Write post with human inputs only without AI option | participants on Prolific | 64 | p. 28 ✓ “distributed across the four groups:AI-only(n= 65),AI-assisted(n= 63),Human(n= 64), andChoice(n= 58” | p. 27 ✓ “In the Human condition, participants were shown the same text box but no option to use or prompt AI.” |
| T6 | T4 |  |  | AI-only | Use AI to generate post with exactly one prompt enforced | participants on Prolific | 65 | p. 28 ✓ “distributed across the four groups:AI-only(n= 65),AI-assisted(n= 63),Human(n= 64), andChoice(n= 58” | p. 27 ✓ “we enforced that they must use all prompts available to them (i.e., one prompt in AI-only and three prompts in the AI-assisted condition).” |
| T7 | T4 |  |  | AI-assisted | Use AI to generate post with exactly three prompts enforced | participants on Prolific | 63 | p. 28 ✓ “distributed across the four groups:AI-only(n= 65),AI-assisted(n= 63),Human(n= 64), andChoice(n= 58” | p. 27 ✓ “we enforced that they must use all prompts available to them (i.e., one prompt in AI-only and three prompts in the AI-assisted condition).” |
| T8 | T4 |  |  | Choice | Choose whether to use AI or write manually | participants on Prolific | 58 | p. 28 ✓ “distributed across the four groups:AI-only(n= 65),AI-assisted(n= 63),Human(n= 64), andChoice(n= 58” | p. 27 ✓ “We introduced a Choice condition in which participants were asked to choose between writing the post on their own and using the AI assistant.” |
| C5 | T4 | yes | no_ai_concurrent | Choice-Human | Chose to write manually in the Choice condition | participants who chose to write manually | 23 | p. 28 ✓ “In the Choice condition, 35 participants (60.3%) chose AI and 23 (39.7%) chose to write manually.” | p. 28 ✓ “In the Choice condition, 35 participants (60.3%) chose AI and 23 (39.7%) chose to write manually.” |
| T9 | T4 |  |  | Choice-AI | Chose to use AI in the Choice condition | participants who chose to use AI | 35 | p. 28 ✓ “In the Choice condition, 35 participants (60.3%) chose AI and 23 (39.7%) chose to write manually.” | p. 28 ✓ “In the Choice condition, 35 participants (60.3%) chose AI and 23 (39.7%) chose to write manually.” |
| C6 | T5 | yes | no_ai_concurrent | Evaluate Human | Evaluate human-written posts | evaluators on Prolific |  |  | p. 28 ✓ “Each evaluator rated one post from each condition (AI-only, AI-assisted, Choice, Human) in randomized order.” |
| T10 | T5 |  |  | Evaluate AI-only | Evaluate AI-only posts | evaluators on Prolific |  |  | p. 28 ✓ “Each evaluator rated one post from each condition (AI-only, AI-assisted, Choice, Human) in randomized order.” |
| T11 | T5 |  |  | Evaluate AI-assisted | Evaluate AI-assisted posts | evaluators on Prolific |  |  | p. 28 ✓ “Each evaluator rated one post from each condition (AI-only, AI-assisted, Choice, Human) in randomized order.” |
| T12 | T5 |  |  | Evaluate Choice | Evaluate posts from the Choice condition | evaluators on Prolific |  |  | p. 28 ✓ “Each evaluator rated one post from each condition (AI-only, AI-assisted, Choice, Human) in randomized order.” |
| C7 | T5 | yes | no_ai_concurrent | Evaluate Choice-Human | Evaluate posts written by participants who chose to write manually | evaluators on Prolific |  |  | p. 28 ✗ “Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision.” |
| T13 | T5 |  |  | Evaluate Choice-AI | Evaluate posts written by participants who chose to use AI | evaluators on Prolific |  |  | p. 28 ✗ “Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_active_eng | Active Engagement (Commenting) | probability | up | performance | pass_rate | productivity_quality | output | observed comments on platform/simulation | p. 13 ✓ “Columns (a) and (b) report the effects on active engagement (i.e., commenting) and passive engagement (i.e., reacting)” |
| out_passive_eng | Passive Engagement (Reacting) | probability | up | performance | pass_rate | productivity_quality | output | observed reactions on platform/simulation | p. 13 ✓ “Columns (a) and (b) report the effects on active engagement (i.e., commenting) and passive engagement (i.e., reacting)” |
| out_num_comments | Number of Comments | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | observed on platform | p. 15 ✓ “the additional outcomes in Web Appendix Table W4 are count variables (i.e., number of comments and number of reactions).” |
| out_num_reactions | Number of Reactions | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | observed on platform | p. 15 ✓ “the additional outcomes in Web Appendix Table W4 are count variables (i.e., number of comments and number of reactions).” |
| out_shannon | Informativeness (Shannon entropy) | score | neutral | performance | rating | productivity_quality | output | computed text metric | p. 16 ✓ “measured using Shannon entropy (Lin 1991), which captures the diversity and distribution of words within a document” |
| out_readability | Complexity (Readability score) | score | down | performance | rating | productivity_quality | output | computed Flesch Reading Ease score | p. 16 ✓ “Complexity is measured using the Flesch Reading Ease score (Farr, Jenkins, and Paterson 1951)” |
| out_perceived_eng | Perceived Engagement | 1-9 scale | up | performance | rating | productivity_quality | output | survey items (creative, interesting, thought-provoking) | p. 21 ✓ “we directly assess participants’ perceived engagement with the content through survey questions asking them to rate how engaging the post is” |
| out_info_scale | Informativeness | 1-9 scale | up | performance | rating | productivity_quality | output | survey items (well-written, educational, informative) | p. 21 ✓ “informativeness (well-written, educational, informative; Sundar 1999, α = .947)” |
| out_comp_scale | Complexity | 1-9 scale | up | performance | rating | productivity_quality | output | survey items (long, wordy, complex; or reverse-coded processing ease) | p. 21 ✓ “complexity (long, wordy, complex; Wasdahl 2024; α = .908).” |
| out_diagnosticity | Diagnosticity | 1-9 scale | up | performance | rating | productivity_quality | output | survey items on understanding and evaluating options | p. 33 ✓ “an alternative operationalization of informativeness based on the diagnosticity or usefulness of content” |
| out_ai_detection | Perceived AI Detection Score | 1-9 scale | neutral | subjective |  | secondary_outcome | recipient | survey question on extent content was written by AI | p. 35 ✓ “We measure AI detection in Study 3 by asking them, “Please indicate to what extent you believe the content was written by a human, an AI, or a combination of both”” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_s1_act_ai_only | T1 | T1 vs C | out_active_eng | full sample |  | ai_vs_no_ai |  | Table 3, Table W5 | In Study 1, AI-only versus Human on Active Engagement (Commenting), for full sample | p. 13 ✓ “Columns (a) and (b) report the effects on active engagement (i.e., commenting) and passive engagement (i.e., reacting)” |
| e_s1_act_ai_assist | T1 | T2 vs C | out_active_eng | full sample |  | ai_vs_no_ai |  | Table 3, Table W5 | In Study 1, AI-assisted versus Human on Active Engagement (Commenting), for full sample | p. 13 ✓ “Columns (a) and (b) report the effects on active engagement (i.e., commenting) and passive engagement (i.e., reacting)” |
| e_s1_pass_ai_only | T1 | T1 vs C | out_passive_eng | full sample |  | ai_vs_no_ai |  | Table 3, Table W5 | In Study 1, AI-only versus Human on Passive Engagement (Reacting), for full sample | p. 13 ✓ “Columns (a) and (b) report the effects on active engagement (i.e., commenting) and passive engagement (i.e., reacting)” |
| e_s1_pass_ai_assist | T1 | T2 vs C | out_passive_eng | full sample |  | ai_vs_no_ai |  | Table 3, Table W5 | In Study 1, AI-assisted versus Human on Passive Engagement (Reacting), for full sample | p. 13 ✓ “Columns (a) and (b) report the effects on active engagement (i.e., commenting) and passive engagement (i.e., reacting)” |
| e_s1_act_ai_only_sub | T1 | T1 vs C | out_active_eng | Excluding Learners in the Human Condition that Mentioned AI |  | ai_vs_no_ai |  | Table W3 | In Study 1, AI-only versus Human on Active Engagement (Commenting), for Excluding Learners in the Human Condition that Mentioned AI | p. 15 ✓ “we dropped them from our analysis and re-estimated the models. Web Appendix Table W3 reports the results” |
| e_s1_act_ai_assist_sub | T1 | T2 vs C | out_active_eng | Excluding Learners in the Human Condition that Mentioned AI |  | ai_vs_no_ai |  | Table W3 | In Study 1, AI-assisted versus Human on Active Engagement (Commenting), for Excluding Learners in the Human Condition that Mentioned AI | p. 15 ✓ “we dropped them from our analysis and re-estimated the models. Web Appendix Table W3 reports the results” |
| e_s1_pass_ai_only_sub | T1 | T1 vs C | out_passive_eng | Excluding Learners in the Human Condition that Mentioned AI |  | ai_vs_no_ai |  | Table W3 | In Study 1, AI-only versus Human on Passive Engagement (Reacting), for Excluding Learners in the Human Condition that Mentioned AI | p. 15 ✓ “we dropped them from our analysis and re-estimated the models. Web Appendix Table W3 reports the results” |
| e_s1_pass_ai_assist_sub | T1 | T2 vs C | out_passive_eng | Excluding Learners in the Human Condition that Mentioned AI |  | ai_vs_no_ai |  | Table W3 | In Study 1, AI-assisted versus Human on Passive Engagement (Reacting), for Excluding Learners in the Human Condition that Mentioned AI | p. 15 ✓ “we dropped them from our analysis and re-estimated the models. Web Appendix Table W3 reports the results” |
| e_s1_ncom_ai_only | T1 | T1 vs C | out_num_comments | full sample |  | ai_vs_no_ai |  | Table W4, Table W5 | In Study 1, AI-only versus Human on Number of Comments, for full sample | p. 15 ✓ “the additional outcomes in Web Appendix Table W4 are count variables (i.e., number of comments and number of reactions).” |
| e_s1_ncom_ai_assist | T1 | T2 vs C | out_num_comments | full sample |  | ai_vs_no_ai |  | Table W4, Table W5 | In Study 1, AI-assisted versus Human on Number of Comments, for full sample | p. 15 ✓ “the additional outcomes in Web Appendix Table W4 are count variables (i.e., number of comments and number of reactions).” |
| e_s1_nreac_ai_only | T1 | T1 vs C | out_num_reactions | full sample |  | ai_vs_no_ai |  | Table W4, Table W5 | In Study 1, AI-only versus Human on Number of Reactions, for full sample | p. 15 ✓ “the additional outcomes in Web Appendix Table W4 are count variables (i.e., number of comments and number of reactions).” |
| e_s1_nreac_ai_assist | T1 | T2 vs C | out_num_reactions | full sample |  | ai_vs_no_ai |  | Table W4, Table W5 | In Study 1, AI-assisted versus Human on Number of Reactions, for full sample | p. 15 ✓ “the additional outcomes in Web Appendix Table W4 are count variables (i.e., number of comments and number of reactions).” |
| e_s1_ncom_ai_only_sub | T1 | T1 vs C | out_num_comments | Excluding Learners in the Human Condition that Mentioned AI |  | ai_vs_no_ai |  | Table W3 | In Study 1, AI-only versus Human on Number of Comments, for Excluding Learners in the Human Condition that Mentioned AI | p. 15 ✓ “we dropped them from our analysis and re-estimated the models. Web Appendix Table W3 reports the results” |
| e_s1_ncom_ai_assist_sub | T1 | T2 vs C | out_num_comments | Excluding Learners in the Human Condition that Mentioned AI |  | ai_vs_no_ai |  | Table W3 | In Study 1, AI-assisted versus Human on Number of Comments, for Excluding Learners in the Human Condition that Mentioned AI | p. 15 ✓ “we dropped them from our analysis and re-estimated the models. Web Appendix Table W3 reports the results” |
| e_s1_nreac_ai_only_sub | T1 | T1 vs C | out_num_reactions | Excluding Learners in the Human Condition that Mentioned AI |  | ai_vs_no_ai |  | Table W3 | In Study 1, AI-only versus Human on Number of Reactions, for Excluding Learners in the Human Condition that Mentioned AI | p. 15 ✓ “we dropped them from our analysis and re-estimated the models. Web Appendix Table W3 reports the results” |
| e_s1_nreac_ai_assist_sub | T1 | T2 vs C | out_num_reactions | Excluding Learners in the Human Condition that Mentioned AI |  | ai_vs_no_ai |  | Table W3 | In Study 1, AI-assisted versus Human on Number of Reactions, for Excluding Learners in the Human Condition that Mentioned AI | p. 15 ✓ “we dropped them from our analysis and re-estimated the models. Web Appendix Table W3 reports the results” |
| e_s1_shan_ai_only | T1 | T1 vs C | out_shannon | full sample |  | ai_vs_no_ai |  | Table 4 | In Study 1, AI-only versus Human on Informativeness (Shannon entropy), for full sample | p. 16 ✓ “Table 4: Study 1: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s1_shan_ai_assist | T1 | T2 vs C | out_shannon | full sample |  | ai_vs_no_ai |  | Table 4 | In Study 1, AI-assisted versus Human on Informativeness (Shannon entropy), for full sample | p. 16 ✓ “Table 4: Study 1: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s1_shan_ai_ai | T1 | T1 vs T2 | out_shannon | full sample |  | ai_vs_ai |  | Table 4 | In Study 1, AI-only versus AI-assisted on Informativeness (Shannon entropy), for full sample | p. 16 ✓ “Table 4: Study 1: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s1_read_ai_only | T1 | T1 vs C | out_readability | full sample |  | ai_vs_no_ai |  | Table 4 | In Study 1, AI-only versus Human on Complexity (Readability score), for full sample | p. 16 ✓ “Table 4: Study 1: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s1_read_ai_assist | T1 | T2 vs C | out_readability | full sample |  | ai_vs_no_ai |  | Table 4 | In Study 1, AI-assisted versus Human on Complexity (Readability score), for full sample | p. 16 ✓ “Table 4: Study 1: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s1_read_ai_ai | T1 | T1 vs T2 | out_readability | full sample |  | ai_vs_ai |  | Table 4 | In Study 1, AI-only versus AI-assisted on Complexity (Readability score), for full sample | p. 16 ✓ “Table 4: Study 1: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s2g_shan_only | T2 | T3 vs C2 | out_shannon | full sample |  | ai_vs_no_ai |  | Table 5 | In Study 2 Post Generation, AI-only versus Human on Informativeness (Shannon entropy), for full sample | p. 20 ✓ “Table 5: Study 2: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s2g_shan_assist | T2 | T4 vs C2 | out_shannon | full sample |  | ai_vs_no_ai |  | Table 5 | In Study 2 Post Generation, AI-assisted versus Human on Informativeness (Shannon entropy), for full sample | p. 20 ✓ “Table 5: Study 2: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s2g_shan_ai_ai | T2 | T3 vs T4 | out_shannon | full sample |  | ai_vs_ai |  | Table 5 | In Study 2 Post Generation, AI-only versus AI-assisted on Informativeness (Shannon entropy), for full sample | p. 20 ✓ “Table 5: Study 2: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s2g_read_only | T2 | T3 vs C2 | out_readability | full sample |  | ai_vs_no_ai |  | Table 5 | In Study 2 Post Generation, AI-only versus Human on Complexity (Readability score), for full sample | p. 20 ✓ “Table 5: Study 2: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s2g_read_assist | T2 | T4 vs C2 | out_readability | full sample |  | ai_vs_no_ai |  | Table 5 | In Study 2 Post Generation, AI-assisted versus Human on Complexity (Readability score), for full sample | p. 20 ✓ “Table 5: Study 2: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s2g_read_ai_ai | T2 | T3 vs T4 | out_readability | full sample |  | ai_vs_ai |  | Table 5 | In Study 2 Post Generation, AI-only versus AI-assisted on Complexity (Readability score), for full sample | p. 20 ✓ “Table 5: Study 2: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions” |
| e_s2e_perc_main | T3 | T5 vs C3 | out_perceived_eng | full sample |  | ai_vs_no_ai |  | Table 6, Table 7, Table W8 | In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Perceived Engagement, for full sample | p. 24 ✓ “Table 6: Study 2: Effect of AI on Perceived, Active, and Passive Engagement” |
| e_s2e_act_main | T3 | T5 vs C3 | out_active_eng | full sample |  | ai_vs_no_ai |  | Table 6, Table 7, Table W8 | In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Active Engagement (Commenting), for full sample | p. 24 ✓ “Table 6: Study 2: Effect of AI on Perceived, Active, and Passive Engagement” |
| e_s2e_pass_main | T3 | T5 vs C3 | out_passive_eng | full sample |  | ai_vs_no_ai |  | Table 6, Table 7, Table W8 | In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Passive Engagement (Reacting), for full sample | p. 24 ✓ “Table 6: Study 2: Effect of AI on Perceived, Active, and Passive Engagement” |
| e_s2e_perc_int | T3 | T5 vs C3 | out_perceived_eng | Disclosure vs No Disclosure |  | interaction |  | Table 6 | In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Perceived Engagement, for Disclosure vs No Disclosure | p. 24 ✓ “Table 6: Study 2: Effect of AI on Perceived, Active, and Passive Engagement” |
| e_s2e_act_int | T3 | T5 vs C3 | out_active_eng | Disclosure vs No Disclosure |  | interaction |  | Table 6 | In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Active Engagement (Commenting), for Disclosure vs No Disclosure | p. 24 ✓ “Table 6: Study 2: Effect of AI on Perceived, Active, and Passive Engagement” |
| e_s2e_pass_int | T3 | T5 vs C3 | out_passive_eng | Disclosure vs No Disclosure |  | interaction |  | Table 6 | In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Passive Engagement (Reacting), for Disclosure vs No Disclosure | p. 24 ✓ “Table 6: Study 2: Effect of AI on Perceived, Active, and Passive Engagement” |
| e_s2e_info | T3 | T5 vs C3 | out_info_scale | full sample |  | ai_vs_no_ai |  | Table 7 | In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Informativeness, for full sample | p. 25 ✓ “Table 7: Study 2: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content” |
| e_s2e_comp | T3 | T5 vs C3 | out_comp_scale | full sample |  | ai_vs_no_ai |  | Table 7 | In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Complexity, for full sample | p. 25 ✓ “Table 7: Study 2: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content” |
| e_s3g_shan_only | T4 | T6 vs C4 | out_shannon | full sample |  | ai_vs_no_ai |  | Table 8 | In Study 3 Post Generation, AI-only versus Human on Informativeness (Shannon entropy), for full sample | p. 29 ✓ “Table 8: Study 3: Descriptive Characteristics of the Textual Posts” |
| e_s3g_shan_assist | T4 | T7 vs C4 | out_shannon | full sample |  | ai_vs_no_ai |  | Table 8 | In Study 3 Post Generation, AI-assisted versus Human on Informativeness (Shannon entropy), for full sample | p. 29 ✓ “Table 8: Study 3: Descriptive Characteristics of the Textual Posts” |
| e_s3g_shan_ai_ai | T4 | T6 vs T7 | out_shannon | full sample |  | ai_vs_ai |  | Table 8 | In Study 3 Post Generation, AI-only versus AI-assisted on Informativeness (Shannon entropy), for full sample | p. 29 ✓ “Table 8: Study 3: Descriptive Characteristics of the Textual Posts” |
| e_s3g_read_only | T4 | T6 vs C4 | out_readability | full sample |  | ai_vs_no_ai |  | Table 8 | In Study 3 Post Generation, AI-only versus Human on Complexity (Readability score), for full sample | p. 29 ✓ “Table 8: Study 3: Descriptive Characteristics of the Textual Posts” |
| e_s3g_read_assist | T4 | T7 vs C4 | out_readability | full sample |  | ai_vs_no_ai |  | Table 8 | In Study 3 Post Generation, AI-assisted versus Human on Complexity (Readability score), for full sample | p. 29 ✓ “Table 8: Study 3: Descriptive Characteristics of the Textual Posts” |
| e_s3g_read_ai_ai | T4 | T6 vs T7 | out_readability | full sample |  | ai_vs_ai |  | Table 8 | In Study 3 Post Generation, AI-only versus AI-assisted on Complexity (Readability score), for full sample | p. 29 ✓ “Table 8: Study 3: Descriptive Characteristics of the Textual Posts” |
| e_s3g_shan_choice | T4 | T9 vs C5 | out_shannon | full sample |  | ai_vs_no_ai |  | Table 8 | In Study 3 Post Generation, Choice-AI versus Choice-Human on Informativeness (Shannon entropy), for full sample | p. 29 ✓ “Table 8: Study 3: Descriptive Characteristics of the Textual Posts” |
| e_s3g_read_choice | T4 | T9 vs C5 | out_readability | full sample |  | ai_vs_no_ai |  | Table 8 | In Study 3 Post Generation, Choice-AI versus Choice-Human on Complexity (Readability score), for full sample | p. 29 ✓ “Table 8: Study 3: Descriptive Characteristics of the Textual Posts” |
| e_s3e_perc_only | T5 | T10 vs C6 | out_perceived_eng | full sample |  | ai_vs_no_ai |  | Table 9, Table 10, Table W9, Table W11 | In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Perceived Engagement, for full sample | p. 31 ✓ “Table 9: Study 3: Effect of Generative AI on Perceived and Passive Engagement” |
| e_s3e_perc_assist | T5 | T11 vs C6 | out_perceived_eng | full sample |  | ai_vs_no_ai |  | Table 9, Table 10, Table W9, Table W11 | In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Perceived Engagement, for full sample | p. 31 ✓ “Table 9: Study 3: Effect of Generative AI on Perceived and Passive Engagement” |
| e_s3e_perc_choice | T5 | T12 vs C6 | out_perceived_eng | full sample |  | ai_vs_no_ai |  | Table 9, Table W11 | In Study 3 Post Evaluation, Evaluate Choice versus Evaluate Human on Perceived Engagement, for full sample | p. 31 ✓ “Table 9: Study 3: Effect of Generative AI on Perceived and Passive Engagement” |
| e_s3e_pass_only | T5 | T10 vs C6 | out_passive_eng | full sample |  | ai_vs_no_ai |  | Table 9, Table 10, Table W9, Table W11 | In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Passive Engagement (Reacting), for full sample | p. 31 ✓ “Table 9: Study 3: Effect of Generative AI on Perceived and Passive Engagement” |
| e_s3e_pass_assist | T5 | T11 vs C6 | out_passive_eng | full sample |  | ai_vs_no_ai |  | Table 9, Table 10, Table W9, Table W11 | In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Passive Engagement (Reacting), for full sample | p. 31 ✓ “Table 9: Study 3: Effect of Generative AI on Perceived and Passive Engagement” |
| e_s3e_pass_choice | T5 | T12 vs C6 | out_passive_eng | full sample |  | ai_vs_no_ai |  | Table 9, Table W11 | In Study 3 Post Evaluation, Evaluate Choice versus Evaluate Human on Passive Engagement (Reacting), for full sample | p. 31 ✓ “Table 9: Study 3: Effect of Generative AI on Perceived and Passive Engagement” |
| e_s3e_perc_chai | T5 | T13 vs C7 | out_perceived_eng | full sample |  | ai_vs_no_ai |  | Table 9, Table 10, Table W9, Table W11 | In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Choice-Human on Perceived Engagement, for full sample | p. 31 ✓ “Table 9: Study 3: Effect of Generative AI on Perceived and Passive Engagement” |
| e_s3e_pass_chai | T5 | T13 vs C7 | out_passive_eng | full sample |  | ai_vs_no_ai |  | Table 9, Table 10, Table W9, Table W11 | In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Choice-Human on Passive Engagement (Reacting), for full sample | p. 31 ✓ “Table 9: Study 3: Effect of Generative AI on Perceived and Passive Engagement” |
| e_s3e_info_only | T5 | T10 vs C6 | out_info_scale | full sample |  | ai_vs_no_ai |  | Table 10 | In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Informativeness, for full sample | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content” |
| e_s3e_info_assist | T5 | T11 vs C6 | out_info_scale | full sample |  | ai_vs_no_ai |  | Table 10 | In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Informativeness, for full sample | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content” |
| e_s3e_info_chai | T5 | T13 vs C6 | out_info_scale | full sample |  | ai_vs_no_ai |  | Table 10 | In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Human on Informativeness, for full sample | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content” |
| e_s3e_info_chum | T5 | C7 vs C6 | out_info_scale | full sample |  | ai_vs_no_ai |  | Table 10 | In Study 3 Post Evaluation, Evaluate Choice-Human versus Evaluate Human on Informativeness, for full sample | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content” |
| e_s3e_comp_only | T5 | T10 vs C6 | out_comp_scale | full sample |  | ai_vs_no_ai |  | Table 10 | In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Complexity, for full sample | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content” |
| e_s3e_comp_assist | T5 | T11 vs C6 | out_comp_scale | full sample |  | ai_vs_no_ai |  | Table 10 | In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Complexity, for full sample | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content” |
| e_s3e_comp_chai | T5 | T13 vs C6 | out_comp_scale | full sample |  | ai_vs_no_ai |  | Table 10 | In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Human on Complexity, for full sample | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content” |
| e_s3e_comp_chum | T5 | C7 vs C6 | out_comp_scale | full sample |  | ai_vs_no_ai |  | Table 10 | In Study 3 Post Evaluation, Evaluate Choice-Human versus Evaluate Human on Complexity, for full sample | p. 32 ✓ “Table 10: Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content” |
| e_s3e_diag_only | T5 | T10 vs C6 | out_diagnosticity | full sample |  | ai_vs_no_ai |  | Table W9 | In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Diagnosticity, for full sample | p. 64 ✓ “Table W9: Appendix: Mediation of AI Effects on Engagement via Diagnosticity and Complexity” |
| e_s3e_diag_assist | T5 | T11 vs C6 | out_diagnosticity | full sample |  | ai_vs_no_ai |  | Table W9 | In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Diagnosticity, for full sample | p. 64 ✓ “Table W9: Appendix: Mediation of AI Effects on Engagement via Diagnosticity and Complexity” |
| e_s3e_diag_chai | T5 | T13 vs C6 | out_diagnosticity | full sample |  | ai_vs_no_ai |  | Table W9 | In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Human on Diagnosticity, for full sample | p. 64 ✓ “Table W9: Appendix: Mediation of AI Effects on Engagement via Diagnosticity and Complexity” |
| e_s3e_diag_chum | T5 | C7 vs C6 | out_diagnosticity | full sample |  | ai_vs_no_ai |  | Table W9 | In Study 3 Post Evaluation, Evaluate Choice-Human versus Evaluate Human on Diagnosticity, for full sample | p. 64 ✓ “Table W9: Appendix: Mediation of AI Effects on Engagement via Diagnosticity and Complexity” |
| e_s3e_perc_only_int | T5 | T10 vs C6 | out_perceived_eng | by Perceived AI Detection Score |  | interaction |  | Table W11 | In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Perceived Engagement, for by Perceived AI Detection Score | p. 66 ✓ “Table W11: Study 3: Moderation of AI Effects on Engagement” |
| e_s3e_perc_assist_int | T5 | T11 vs C6 | out_perceived_eng | by Perceived AI Detection Score |  | interaction |  | Table W11 | In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Perceived Engagement, for by Perceived AI Detection Score | p. 66 ✓ “Table W11: Study 3: Moderation of AI Effects on Engagement” |
| e_s3e_perc_choice_int | T5 | T12 vs C6 | out_perceived_eng | by Perceived AI Detection Score |  | interaction |  | Table W11 | In Study 3 Post Evaluation, Evaluate Choice versus Evaluate Human on Perceived Engagement, for by Perceived AI Detection Score | p. 66 ✓ “Table W11: Study 3: Moderation of AI Effects on Engagement” |
| e_s3e_pass_only_int | T5 | T10 vs C6 | out_passive_eng | by Perceived AI Detection Score |  | interaction |  | Table W11 | In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Passive Engagement (Reacting), for by Perceived AI Detection Score | p. 66 ✓ “Table W11: Study 3: Moderation of AI Effects on Engagement” |
| e_s3e_pass_assist_int | T5 | T11 vs C6 | out_passive_eng | by Perceived AI Detection Score |  | interaction |  | Table W11 | In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Passive Engagement (Reacting), for by Perceived AI Detection Score | p. 66 ✓ “Table W11: Study 3: Moderation of AI Effects on Engagement” |
| e_s3e_pass_choice_int | T5 | T12 vs C6 | out_passive_eng | by Perceived AI Detection Score |  | interaction |  | Table W11 | In Study 3 Post Evaluation, Evaluate Choice versus Evaluate Human on Passive Engagement (Reacting), for by Perceived AI Detection Score | p. 66 ✓ “Table W11: Study 3: Moderation of AI Effects on Engagement” |
| e_s3e_perc_chai_int | T5 | T13 vs C7 | out_perceived_eng | by Perceived AI Detection Score |  | interaction |  | Table W11 | In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Choice-Human on Perceived Engagement, for by Perceived AI Detection Score | p. 66 ✓ “Table W11: Study 3: Moderation of AI Effects on Engagement” |
| e_s3e_pass_chai_int | T5 | T13 vs C7 | out_passive_eng | by Perceived AI Detection Score |  | interaction |  | Table W11 | In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Choice-Human on Passive Engagement (Reacting), for by Perceived AI Detection Score | p. 66 ✓ “Table W11: Study 3: Moderation of AI Effects on Engagement” |
| e_s3e_aid_only | T5 | T10 vs C6 | out_ai_detection | full sample |  | ai_vs_no_ai |  |  | In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Perceived AI Detection Score, for full sample | p. 35 ✓ “Posts in AI-only condition (7.38) and those in the AI-assisted condition (7.17) are rated significantly higher on perceived AI involvement” |
| e_s3e_aid_assist | T5 | T11 vs C6 | out_ai_detection | full sample |  | ai_vs_no_ai |  |  | In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Perceived AI Detection Score, for full sample | p. 35 ✓ “Posts in AI-only condition (7.38) and those in the AI-assisted condition (7.17) are rated significantly higher on perceived AI involvement” |
| e_s3e_aid_chum | T5 | C7 vs C6 | out_ai_detection | full sample |  | ai_vs_no_ai |  |  | In Study 3 Post Evaluation, Evaluate Choice-Human versus Evaluate Human on Perceived AI Detection Score, for full sample | p. 35 ✓ “Posts in the Choice-Human condition (4.02) are indistinguishable from the Human baseline” |
| e_s3e_aid_chai | T5 | T13 vs C6 | out_ai_detection | full sample |  | ai_vs_no_ai |  |  | In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Human on Perceived AI Detection Score, for full sample | p. 35 ✓ “while those in the Choice-AI condition (6.71) are rated as more AI-generated than Human posts” |
| e_s3e_aid_chai_vs_only | T5 | T10 vs T13 | out_ai_detection | full sample |  | ai_vs_ai |  |  | In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Choice-AI on Perceived AI Detection Score, for full sample | p. 35 ✓ “though somewhat less so than assigned AI posts (AI-only 35 Electronic copy available” |

## b. The exhibits as printed

### Table 1 (p. 9) — Overview of Studies: Goals, Design, and Results that Motivate Subsequent Study

Cells found on the page: 6/6 (table_cells).

| Study Goal | Study Design | Operationalization of Treatment | Key Findings |
|---|---|---|---|
| Study 1: How does encouraging AI use affect active and passive engagement in online learning platforms? | Field experiment on Yellowdig, randomly assigning learners to three conditions (i.e., AI-only, AI-assisted, Human) for creating weekly discussion forum posts using AI, using AI with modifications, or using human inputs. | • AI-only: Learners instructed to simply use AI without further guidance • AI-assisted: Learners instructed to use AI with additional improvements and iterations | Encouraging AI use increases passive engagement but does not increase active engagement. Informativeness and complexity of content are potential mechanisms. |
| Study 2: How does AI use affect active and passive engagement? What are the mechanisms for the effects? Does AI use disclosure explain the results? | Controlled experiment mirroring Study 1, assigning users in an online experiment to three conditions (i.e., AI-only, AI-assisted, Human) to create posts; separate set of users evaluate these posts with and without source disclosure labels. | • AI-only: Participants allowed only one additional prompt • AI-assisted: Participants allowed upto 10 prompts | Posts in the AI-assisted condition receive higher passive engagement, driven by informativeness and complexity of content. No significant effect on active engagement. No evidence of AI disclosure effects. Users don’t use all available prompts in the AI-assisted condition; we enforce prompt use in Study 3. |
| Study 3: How does AI use affect passive engagement? What are the mechanisms for the effects? Does the choice to use AI explain the results? | Controlled experiment with forced prompt usage plus a choice condition (i.e., AI-only, AI-assisted, Choice, Human). | • AI-only: Participants have to use one additional prompt • AI-assisted: Participants have to use three prompts • Choice: Participants asked to choose between AI (i.e., use three prompts) and no AI use | The effects of AI on engagement (i.e., higher passive engagement through informativeness and complexity mechanisms) replicate above and beyond self-selection effects. |

*Notes:* Notes: In Studies 1 and 2, we measure active and passive engagement as the likelihood of a post receiving a comment or a reaction respectively. In Studies 2 and 3, we also measure perceived engagement through scale items. All three studies included a baseline control (i.e., Human condition) that asks learners to craft the posts themselves.

### Table 2 (p. 13) — Study 1: Descriptive Characteristics of Participants in the AI-only, AI-assisted, and Human Conditions

Cells found on the page: 48/48 (table_cells).

|  | Mean (AI-only) | Mean (AI-assisted) | Mean (Human) | p (1-3) | p (2-3) | p (1-2) |
|---|---|---|---|---|---|---|
| Age | 37.90 | 37.78 | 36.65 | .12 | .17 | .88 |
| Gender (Male) | .61 | .61 | .61 | .99 | .91 | .90 |
| International student | .23 | .18 | .26 | .52 | .07 | .25 |
| Past course experience | .24 | .26 | .20 | .41 | .17 | .59 |
| Current degree program (MBA) | .96 | .98 | .98 | .45 | .99 | .45 |
| Pre-period Activity on “Introduction” Posts |  |  |  |  |  |  |
| Posted or not | .71 | .71 | .72 | .98 | .80 | .79 |
| Reaction or not | .18 | .18 | .10 | .10 | .09 | .99 |
| Comment or not | .88 | .89 | .81 | .15 | .11 | .90 |

*Notes:* Notes: AI = Artificial Intelligence. Prior course experience refers to completing an introductory analytics course before joining the focal course. Current degree program refers to enrollment in the online Master of Business Administration (MBA) program; other online programs are Master of Science in Management or in Accountancy. N = 452 learners. Pre-period activity is activity before the intervention started and is computed at the user level for whether a user made a post and at the user-post level for whether the user’s post received a reaction or comment. “Introduction posts” refer to posts by learners introducing themselves in the first week.

### Table 3 (p. 14) — Study 1: Effect of Encouraging Generative AI Use on Active and Passive Engagement

Cells found on the page: 19/19 (table_cells).

|  | (a) Active (i.e., Commenting) | (b) Passive (i.e., Reacting) |
|---|---|---|
| AI-only | -.063 | -.018 |
| AI-only (SE) | (.037) | (.028) |
| AI-only (p) | p = .085 | p = .525 |
| AI-assisted | -.055 | 0.074 |
| AI-assisted (SE) | (.036) | (.032) |
| AI-assisted (p) | p = .125 | p = .023 |
| Intercept | .742 | .223 |
| Intercept (SE) | (.026) | (.021) |
| Intercept (p) | p < .001 | p < .001 |
| AI-only % effect | - | - |
| AI-assisted % effect | - | 33% |

*Notes:* Notes: Robust standard errors clustered at the user level are in parentheses. N = 1,441 posts. Reference group = Human. Reaction refers to likes on posts.

### Table 4 (p. 16) — Study 1: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions

Cells found on the page: 12/12 (table_cells).

|  | Mean (AI-only) | Mean (AI-assisted) | Mean (Human) | p (1-3) | p (2-3) | p (1-2) |
|---|---|---|---|---|---|---|
| Informativeness |  |  |  |  |  |  |
| Shannon entropy | 4.25 | 4.33 | 4.06 | .000 | .000 | .010 |
| Complexity |  |  |  |  |  |  |
| Readability score | 32.86 | 35.46 | 43.08 | .000 | .000 | .050 |

*Notes:* Notes: Shannon entropy measures informativeness (higher = more diverse vocabulary). Readability is measured using Flesch Reading Ease (higher = easier to read). N = 1,441 posts.

### Table 5 (p. 20) — Study 2: Descriptive Characteristics of the Textual Posts in the AI-only, AI-assisted, and Human Conditions

Cells found on the page: 12/12 (table_cells).

|  | Mean (AI-only) | Mean (AI-assisted) | Mean (Human) | p (1−3) | p (2−3) | p (1−2) |
|---|---|---|---|---|---|---|
| Informativeness |  |  |  |  |  |  |
| Shannon entropy | 4.41 | 4.39 | 4.25 | <0.001 | <0.001 | 0.65 |
| Complexity |  |  |  |  |  |  |
| Readability score | 24.59 | 24.92 | 43.34 | <0.001 | <0.001 | 0.86 |

*Notes:* Notes: Values represent group means. Shannon entropy measures informativeness (higher = more diverse vocabulary). Readability is measured using Flesch Reading Ease (higher = easier to read). N = 178 posts.

### Table 6 (p. 24) — Study 2: Effect of AI on Perceived, Active, and Passive Engagement

Cells found on the page: 43/43 (table_cells).

| Parameter | Perceived Est. | Perceived SE | Perceived p | Active Est. | Active ∆P | Active SE | Active p | Passive Est. | Passive ∆P | Passive SE | Passive p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Intercept (Human) | 5.783 | .102 | <.001 | -.504 | -.201 | .113 | <.001 | .126 | — | .088 | .153 |
| AI-assisted (vs. Human) | .319 | .123 | .010 | -.153 | -.061 | .104 | .142 | .152 | .061 | .089 | .089 |
| Disclosure | -.037 | .090 | .684 | -.092 | -.037 | .104 | .377 | -.024 | -.010 | .089 | .786 |
| AI×Disclosure | -.097 | .128 | .448 | .072 | .029 | .147 | .628 | -.004 | -.002 | .126 | .974 |

*Notes:* Notes: Perceived Engagement analyzed via linear mixed model; binary DVs analyzed via mixed-effects probit. ∆P is a first-order approximation of the change in predicted probability, evaluated at the mean linear predictor; values can be interpreted as percentage-point changes. Model-implied baseline probabilities in the reference (Human, no disclosure) condition are P(Active = 1) ≈ .414 and P(Passive = 1) ≈ .528 on the marginal (population-averaged) scale. Variance components: σ2 participant: Engagement = 1.674, Commented = 4.306, React = 2.199; σ2 post: Engagement = .170, Commented < .001, React < .001.

### Table 7 (p. 25) — Study 2: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content

Cells found on the page: 60/60 (table_cells).

| Effect | Perceived Est. | Perceived SD | Perceived p | Active Est. | Active ∆P | Active SD | Active p | Passive Est. | Passive ∆P | Passive SD | Passive p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Indirect Effects |  |  |  |  |  |  |  |  |  |  |  |
| Informativeness | .457 | .072 | <.001 | .110 | .038 | .031 | <.001 | .133 | .035 | .032 | <.001 |
| Complexity | -.043 | .014 | <.001 | -.034 | -.012 | .020 | .028 | -.010 | -.003 | .014 | .400 |
| Total Indirect | .412 | .074 | <.001 | .075 | .026 | .037 | .034 | .123 | .032 | .035 | <.001 |
| c′ (Source→DV) | -.147 | .082 | .074 | -.210 | -.072 | .098 | .028 | .005 | .001 | .075 | .954 |
| Path Estimates |  |  |  |  |  |  |  |  |  |  |  |
| a1 (Source→Info) | .591 | .092 | <.001 | .601 | — | .120 | <.001 | .599 | — | .118 | <.001 |
| b1 (Info→DV) | .773 | .019 | <.001 | .186 | .064 | .034 | <.001 | .226 | .059 | .029 | <.001 |
| a2 (Source→Complexity) | .526 | .129 | <.001 | .525 | — | .131 | <.001 | .525 | — | .131 | <.001 |
| b2 (Complexity→DV) | -.085 | .018 | <.001 | -.069 | -.024 | .032 | .028 | -.020 | -.005 | .024 | .400 |

*Notes:* Notes: Unstandardized estimates with posterior SD. p-values are two-sided posterior predictive p-values computed from the MCMC posterior distribution. These are analogous to frequentist p-values but derived entirely from the posterior and do not assume repeated sampling. ∆P is a first-order approximation of the change in predicted probability, obtained by evaluating the probit marginal effect at the model-implied base rate; values can be interpreted as percentage-point changes in the probability of the outcome per unit change in the predictor.

### Table 8 (p. 29) — Study 3: Descriptive Characteristics of the Textual Posts

Cells found on the page: 18/18 (table_cells).

**Panel Panel A: AI-only , AI-assisted, and Human Conditions**

**Panel A: AI-only , AI-assisted, and Human Conditions**
| Metric | (1) AI-only | (2) AI-assisted | (3) Human | p-value (1) vs. (3) | p-value (2) vs. (3) | p-value (1) vs. (2) |
|---|---|---|---|---|---|---|
| Informativeness |  |  |  |  |  |  |
| Shannon entropy | 4.40 | 4.41 | 4.16 | <.001 | <.001 | .786 |
| Complexity |  |  |  |  |  |  |
| Readability score | 17.55 | 20.18 | 50.02 | <.001 | <.001 | .155 |

**Panel Panel B: Choice Conditions**

**Panel B: Choice Conditions**
| Metric | (1) Choice-AI | (2) Choice-Human | p-value (1) vs. (2) |
|---|---|---|---|
| Informativeness |  |  |  |
| Shannon entropy | 4.33 | 4.27 | .450 |
| Complexity |  |  |  |
| Readability score | 23.71 | 46.47 | <.001 |

*Notes:* Notes: This table reports descriptive text characteristics for posts generated in Study 3 across conditions. Panel A compares posts from the AI-only, AI-assisted, and Human conditions. Panel B compares posts from participants who chose to use AI (Choice-AI) vs. those who chose to write manually (Choice-Human) in the Choice condition. Shannon entropy measures informativeness (higher = more diverse vocabulary). Readability is measured using Flesch Reading Ease (higher = easier to read). All p-values are from two-sample Welch’s t-tests.

### Table 9 (p. 31) — Study 3: Effect of Generative AI on Perceived and Passive Engagement

Cells found on the page: 40/40 (table_cells).

**Panel Panel A: AI-only, AI-assisted, & Choice vs. Human**

**Panel A: AI-only, AI-assisted, & Choice vs. Human**
| Parameter | Perceived Est. | Perceived SE | Perceived p | Passive Est. | Passive ∆P | Passive SE | Passive p |
|---|---|---|---|---|---|---|---|
| Intercept (Human) | 4.820 | 0.101 | <.001 | -0.565 | — | 0.075 | <.001 |
| AI-only (vs. Human) | 1.428 | 0.127 | <.001 | 0.562 | 0.213 | 0.078 | <.001 |
| AI-assisted (vs. Human) | 1.074 | 0.128 | <.001 | 0.468 | 0.175 | 0.078 | <.001 |
| Choice (vs. Human) | 0.867 | 0.130 | <.001 | 0.386 | 0.143 | 0.078 | <.001 |

**Panel Panel B: Choice-AI vs. Choice-Human**

**Panel B: Choice-AI vs. Choice-Human**
| Parameter | Perceived Est. | Perceived SE | Perceived p | Passive Est. | Passive ∆P | Passive SE | Passive p |
|---|---|---|---|---|---|---|---|
| Intercept (Choice-Human) | 4.978 | 0.165 | <.001 | -0.358 | — | 0.078 | <.001 |
| Choice-AI (vs. Choice-Human) | 1.176 | 0.213 | <.001 | 0.398 | 0.156 | 0.100 | <.001 |

*Notes:* Notes: Perceived Engagement analyzed via linear mixed model; Passive Engagement analyzed via mixed-effects probit. ∆P is a first-order approximation of the change in predicted probability, evaluated at the mean linear predictor; values can be interpreted as percentage-point changes. Model-implied cluster-specific baseline probabilities of reacting in the reference condition are P(React = 1) ≈ .286 for Panel A (Human) and P(React = 1) ≈ .360 for Panel B (Choice-Human). Panel A uses a 4-level condition factor with Human as baseline; the Choice level collapses Choice-AI and Choice-Human. Panel B includes a random intercept for post only; the respondent intercept was dropped because each evaluator rated exactly one Choice-condition post. The probit residual variance is fixed at 1 for identification. Variance components: Panel A: σ2 respondent = 1.685 (Engagement), 1.967 (React); σ2 post = 0.335 (Engagement), 0.002 (React); σ2 residual = 2.304 (Engagement). Panel B: σ2 post = 0.344 (Engagement), 0.019 (React); σ2 residual = 3.861 (Engagement).

### Table 10 (p. 32) — Study 3: Effect of Generative AI on Engagement Mediated by the Informativeness and Complexity of Content

Cells found on the page: 60/60 (table_cells).

|  | Perceived Est. | Perceived SD | Perceived p | Passive Est. | Passive ∆P | Passive SD | Passive p |
|---|---|---|---|---|---|---|---|
| Specific Indirect Effects (vs. Human) |  |  |  |  |  |  |  |
| via Inform. (AI-only) | 1.306 | 0.081 | <.001 | 1.054 | 0.417 | 0.105 | <.001 |
| via Inform. (AI-assisted) | 0.956 | 0.079 | <.001 | 0.769 | 0.304 | 0.092 | <.001 |
| via Inform. (Ch-AI) | 1.223 | 0.093 | <.001 | 0.995 | 0.393 | 0.113 | <.001 |
| via Inform. (Ch-Hum) | 0.167 | 0.104 | 0.055 | 0.118 | 0.047 | 0.106 | 0.126 |
| via Complexity (AI-only) | -0.020 | 0.025 | 0.208 | -0.021 | -0.008 | 0.028 | 0.213 |
| via Complexity (AI-assisted) | -0.079 | 0.025 | <.001 | -0.086 | -0.034 | 0.032 | 0.001 |
| via Complexity (Ch-AI) | -0.004 | 0.029 | 0.439 | -0.003 | -0.001 | 0.033 | 0.461 |
| via Complexity (Ch-Hum) | -0.003 | 0.034 | 0.461 | -0.003 | -0.001 | 0.039 | 0.463 |
| Total Indirect Effects (vs. Human) |  |  |  |  |  |  |  |
| Total (AI-only) | 1.285 | 0.085 | <.001 | 1.032 | 0.408 | 0.109 | <.001 |
| Total (AI-assisted) | 0.876 | 0.084 | <.001 | 0.682 | 0.270 | 0.099 | <.001 |
| Total (Ch-AI) | 1.219 | 0.097 | <.001 | 0.993 | 0.393 | 0.118 | <.001 |
| Total (Ch-Hum) | 0.164 | 0.109 | 0.066 | 0.116 | 0.046 | 0.112 | 0.147 |
| Ch-AI vs. Ch-Hum Contrast |  |  |  |  |  |  |  |
| ∆ (Ch-AI−Ch-Hum) | 1.054 | 0.123 | <.001 | 0.875 | 0.346 | 0.141 | <.001 |
| Path Estimates |  |  |  |  |  |  |  |
| a11: AI-only→Inform. | 1.815 | 0.106 | <.001 | 1.813 | — | 0.131 | <.001 |
| a12: AI-assisted→Inform. | 1.328 | 0.107 | <.001 | 1.323 | — | 0.131 | <.001 |
| a13: Ch-AI→Inform. | 1.699 | 0.124 | <.001 | 1.712 | — | 0.155 | <.001 |
| a14: Ch-Hum→Inform. | 0.231 | 0.144 | 0.055 | 0.204 | — | 0.181 | 0.126 |
| b1: Inform.→DV | 0.720 | 0.014 | <.001 | 0.583 | 0.231 | 0.040 | <.001 |
| a21: AI-only→Complexity | 0.104 | 0.127 | 0.208 | 0.101 | — | 0.127 | 0.213 |
| a22: AI-assisted→Complexity | 0.408 | 0.124 | <.001 | 0.404 | — | 0.129 | 0.001 |
| a23: Ch-AI→Complexity | 0.023 | 0.150 | 0.439 | 0.014 | — | 0.151 | 0.461 |
| a24: Ch-Hum→Complexity | 0.017 | 0.173 | 0.461 | 0.016 | — | 0.175 | 0.463 |
| b2: Complexity→DV | -0.195 | 0.016 | <.001 | -0.218 | -0.086 | 0.036 | <.001 |

*Notes:* Notes: Estimates are posterior means from Bayesian cross-classified mediation models. SD = posterior standard deviation. p-values are two-tailed Bayesian pseudo-p-values. ∆P is a first-order approximation of the change in predicted probability, obtained by evaluating the probit marginal effect at the model-implied base rate; values can be interpreted as percentage-point changes in the probability of the outcome per unit change in the predictor. AI-only = Limited AI (single prompt); AI-assisted = Iterative AI (triple prompt); Ch-AI = Choice condition, chose AI; Ch-Hum = Choice condition, chose human; Inform. = Informativeness.

### Table W1 (p. 50) — Study 1: Text of Weekly Discussion Questions

Cells found on the page: 9/9 (table_cells).

| Prompt | Module Title | Discussion Question |
|---|---|---|
| 1 | Consumer-brand Relationship | How do the ways consumers interact with brands differ across various digital platforms (e.g., Google Search versus TikTok, Pinterest versus Facebook)? |
| 2 | Science of Analytics (Part 1) | What are some ways marketers can measure digital marketing effectiveness? |
| 3 | Science of Analytics (Part 2) | Why is data visualization important for managers and stakeholders in marketing? |
| 4 | Art of Analytics | Why is the art element of analytics important and how can it introduce bias? |
| 5 | Storytelling with Data | What are some examples of storytelling with data in the real world? |
| 6 | Case study | What are some of the most significant marketing challenges faced by a high-tech company that produces health-focused smart devices for women? |
| 7 | The Future of Analytics | What are some of the biggest challenges for the future of digital marketing analytics? |

*Notes:* Notes: The same discussion questions were shown to learners in the AI-only, AI-assisted, and Human conditions. The only difference was that the AI-only group was told: “To help come up with a response to this prompt, we encourage you to use ChatGPT or other AI tools”; the AI-assisted group was told “To help come up with a response to these questions, we encourage you to use ChatGPT or other AI tools and prompt engineer the content by writing the prompt in your own words or modifying the AI’s output”; the Human group was told “To help come up with a response to these questions, we encourage you to reflect on your own or discuss with friends, family, and colleagues.”

### Table W2 (p. 52) — Study 1: Survey Questions about Responding to Discussions

Cells found on the page: 4/4 (table_cells).

| Questions |
|---|
| 1. How easy or difficult was it to come up with an answer to the discussion question? · Extremely difficult · Somewhat difficult · Neither easy nor difficult · Somewhat easy · Extremely easy |
| 2. How satisfied were you with the quality of responses shared by your classmates in terms of their richness and insights? · Extremely dissatisfied · Somewhat dissatisfied · Neither satisfied nor dissatisfied · Somewhat satisfied · Extremely satisfied |
| 3. What is your perceived level of effort put in by your classmates to write responses to this week’s discussion question? · Far too little · Slightly too little · Neither too much nor too little · Slightly too much · Far too much |
| 4. What resource, material, or tool did you mainly use to come up with your response? |

### Table W3 (p. 55) — Study 1: Effect of AI-only and AI-assisted Prompts (vs. Human) Prompts on Engagement Excluding Learners in the Human Condition that Mentioned AI

Cells found on the page: 36/36 (table_cells).

|  | (a) Comment | (b) No. of Comments | (c) Reaction | (d) No. of Reactions |
|---|---|---|---|---|
| AI-only | -.06 | -3.34 | -.01 | .05 |
| AI-only (SE) | (.03) | (1.02) | (.03) | (.06) |
| AI-only (p) | p=.04 | p=.00 | p=.69 | p=.35 |
| AI-assisted | -.06 | -3.42 | .08 | .17 |
| AI-assisted (SE) | (.03) | (1.02) | (.03) | (.06) |
| AI-assisted (p) | p=.07 | p=.00 | p=.01 | p=.00 |
| Intercept | .74 | 10.77 | .22 | .31 |
| Intercept (SE) | (.02) | (.78) | (.02) | (.04) |
| Intercept (p) | p < .001 | p < .001 | p < .001 | p < .001 |

*Notes:* Notes: Robust standard errors are in parentheses. Significance levels: ∗∗∗ p < 0.01, ∗∗ p < 0.05, ∗ p < 0.1. AI = Artificial Intelligence. N = 1,434, excluding posts by two learners in the Human condition that mentioned ChatGPT. The posts mentioned ChatGPT in the context of search platforms’ discussion, e.g., “another search engine, is gaining popularity with recent addition of Bing Chat based on ChatGPT, which offers an improved search experience by responding to prompts in a conversational way and organizes results.”

### Table W4 (p. 56) — Study 1: Effect of Encouraging AI-only and AI-assisted on the Number of Comments and Number of Reactions

Cells found on the page: 18/18 (table_cells).

|  | (b) No. of Comments | (d) No. of Reactions |
|---|---|---|
| AI-only | -3.39 | .04 |
| AI-only (SE) | (1.02) | (.06) |
| AI-only (p) | p=.00 | p=.45 |
| AI-assisted | -3.47 | .16 |
| AI-assisted (SE) | (1.02) | (.06) |
| AI-assisted (p) | p=.00 | p=.01 |
| Intercept | 10.82 | .32 |
| Intercept (SE) | (.77) | (.04) |
| Intercept (p) | p < .001 | p < .001 |

*Notes:* Notes: ∗∗∗ p < 0.01; ∗∗ p < 0.05. Robust standard errors clustered at the user level are in parentheses. N = 1,441 posts. Reference group = Human.

### Table W5 (p. 56) — Study 1: Alternative Models for the Effect of Encouraging AI-only and AI-assisted Prompts on Binary and Count Outcomes

Cells found on the page: 36/36 (table_cells).

|  | (a) Comment | (b) No. of Comments | (c) Reaction | (d) No. of Reactions |
|---|---|---|---|---|
| AI-only | -.31 | -.39 | -.11 | .13 |
| AI-only (SE) | (.18) | (.15) | (.17) | (.16) |
| AI-only (p) | p=.09 | p=.01 | p=.52 | p=.42 |
| AI-assisted | -.27 | -.39 | .38 | .41 |
| AI-assisted (SE) | (.18) | (.15) | (.17) | (.16) |
| AI-assisted (p) | p=.13 | p=.01 | p=.02 | p=.01 |
| Intercept | 1.05 | 2.38 | -1.25 | -1.15 |
| Intercept (SE) | (.13) | (.11) | (.12) | (.11) |
| Intercept (p) | p < .001 | p < .001 | p < .001 | p < .001 |

*Notes:* Notes: Robust standard errors in parentheses. Significance levels: ∗∗∗ p < 0.01, ∗∗ p < 0.05, ∗ p < 0.1. AI = Artificial Intelligence. N = 1,441.

### Table W6 (p. 60) — Study 2: Example of Prompting Sequences from Participants in the AI-assisted Condition

Cells found on the page: 6/6 (table_cells).

| Prompt 1 | Response 1 | Additional Sample Prompts | Final Response | Total Prompts |
|---|---|---|---|---|
| Write me a paragraph about how we can use data to tell a story and show emotions through the data to our audience | Data storytelling is a powerful method that combines data analysis with narrative techniques to convey insights in a relatable manner. By transforming raw numbers into compelling visualizations, we can illustrate. . . | • [P2] Be more specific and show me how we can use different ways of showing data to connect emotionally with the audience and tell a story using the data | To connect emotionally with an audience through data storytelling, we can employ various visualization techniques tailored to the narrative. For instance, using a line chart to display a historical decline in bee populations can evoke concern about environmental impact. Adding annotations with personal stories from beekeepers or farmers can humanize the data, illustrating realworld consequences. . . | 2 |
| How can you establish an emotional connection with your audience through data storytelling? | To establish an emotional connection with your audience through data storytelling, start by humanizing the data. Use narratives that include real-life examples. . . | • [P2] How can I strengthen an emotional connection with my audience through data storytelling • [P3] Refine the above response into paragraph form rather than bullet points • [P4] Refine the above response to a maximum of 150 words | To strengthen an emotional connection with your audience through data storytelling, personalize the data by sharing stories of individuals affected by the statistics, using case studies or testimonials to highlight the human side. Employ relatable analogies to bridge the gap between complex data points and everyday experiences. . . | 4 |
| I’m composing a message on our school forum. Our course is about data visualization. The subject for this week is connecting with audience via data storytelling. | Connecting with your audience through data storytelling is essential for effective data visualization. Start by understanding your audience’s interests and knowledge level. . . | • [P2] Remember this connection should be more emotional and, as mentioned before, via data storytelling. • [P3] Now I want you to help me write that essay in an innovative way. It should be at an academic level but not too official and can be in casual language. • [P4] Remove the data storytelling overview and replace it with a story that has the same context I described above. | It was a typical afternoon in my college classroom, filled with both anticipation and concern as graduation approached. Our dean had shared troubling statistics about declining graduation rates, which weighed heavily on us. However, I felt a glimmer of hope thanks to our dedicated professor, Dr. Reynolds, who had a unique ability to connect with her students. One day, Dr. Reynolds invited us to participate in a data visualization project to understand the challenges behind these numbers. “Your stories matter,” she emphasized, urging us to articulate our individual experiences. . . | 8 |

### Table W7 (p. 61) — Summary of Main Scale Items Used for the Online Studies

Cells found on the page: 0/0 (empty).

| Construct | Study 2 Item Measures | Study 3 Item Measures |
|---|---|---|
| Informativeness | This post is well-written. This post is educational. This post is informative. This post supplies relevant information. This post tells me what I need to know. Overall, this post is informative. |  |
| Complexity | This post is long. This post is wordy. This post is complex. | The post is easy to process. The post is easy to understand. The post is quick to read. |
| Engagement | This post is creative. This post is interesting. This post is thought-provoking. | This post is creative. This post is interesting. This post is thought-provoking. Overall, the quality of content is high. |

*Notes:* Notes: Processing ease/fluency is a well established driver of judgments across marketing and psychology (Alter and Oppenheimer 2008; Reber, Schwarz, and Winkielman 2004). In Study 3, items measuring processing ease were reverse-coded to represent complexity. All scale items in Study 3 were measured on a 1–9 scale. Perceived engagement uses quality indicators as proxy.

### Table W8 (p. 61) — Study 2: Effect of AI (vs. Human) on Engagement

Cells found on the page: 22/22 (table_cells).

| Parameter | Perceived Est. | Perceived SE | Perceived p | Active Est. | Active ∆P | Active SE | Active p | Passive Est. | Passive ∆P | Passive SE | Passive p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Intercept (Human) | 5.765 | .091 | <.001 | -.550 | -.219 | .101 | <.001 | .114 | .045 | .076 | .134 |
| AI post (vs. Human) | .271 | .105 | .012 | -.117 | -.047 | .074 | .112 | .150 | .060 | .063 | .018 |

*Notes:* Notes: Perceived Engagement analyzed via linear mixed model; binary DVs analyzed via mixed-effects probit. ∆P is a first-order approximation of the change in predicted probability, evaluated at the mean linear predictor; values can be interpreted as percentage-point changes. Models include only Source (AI vs. Human) as a fixed predictor (Disclosure omitted). Variance components: σ2 respondent: Engagement = 1.674, Commented = 4.300, React = 2.199; σ2 post: Engagement = .170, Commented < .001, React < .001.

### Table W9 (p. 64) — Appendix: Mediation of AI Effects on Engagement via Diagnosticity and Complexity

Cells found on the page: 60/60 (table_cells).

|  | Perceived Est. | Perceived SD | Perceived p | Passive Est. | Passive ∆P | Passive SD | Passive p |
|---|---|---|---|---|---|---|---|
| Specific Indirect Effects (vs. Human) |  |  |  |  |  |  |  |
| via Diagnost. (AI-only) | 1.193 | 0.082 | <.001 | 0.920 | 0.364 | 0.098 | <.001 |
| via Diagnost. (AI-assisted) | 0.847 | 0.080 | <.001 | 0.652 | 0.258 | 0.086 | <.001 |
| via Diagnost. (Ch-AI) | 1.168 | 0.094 | <.001 | 0.914 | 0.361 | 0.108 | <.001 |
| via Diagnost. (Ch-Hum) | 0.103 | 0.106 | 0.164 | 0.060 | 0.024 | 0.102 | 0.276 |
| via Complexity (AI-only) | -0.014 | 0.018 | 0.216 | -0.017 | -0.007 | 0.023 | 0.215 |
| via Complexity (AI-assisted) | -0.054 | 0.018 | 0.001 | -0.068 | -0.027 | 0.027 | 0.001 |
| via Complexity (Ch-AI) | -0.003 | 0.021 | 0.441 | -0.002 | <.001 | 0.027 | 0.460 |
| via Complexity (Ch-Hum) | -0.002 | 0.024 | 0.461 | -0.003 | -0.001 | 0.031 | 0.464 |
| Total Indirect Effects (vs. Human) |  |  |  |  |  |  |  |
| Total (AI-only) | 1.179 | 0.084 | <.001 | 0.903 | 0.357 | 0.101 | <.001 |
| Total (AI-assisted) | 0.793 | 0.083 | <.001 | 0.583 | 0.231 | 0.093 | <.001 |
| Total (Ch-AI) | 1.165 | 0.097 | <.001 | 0.911 | 0.360 | 0.111 | <.001 |
| Total (Ch-Hum) | 0.101 | 0.108 | 0.176 | 0.057 | 0.023 | 0.106 | 0.293 |
| Ch-AI vs. Ch-Hum Contrast |  |  |  |  |  |  |  |
| ∆ (Ch-AI−Ch-Hum) | 1.063 | 0.122 | <.001 | 0.851 | 0.336 | 0.134 | <.001 |
| Path Estimates |  |  |  |  |  |  |  |
| a11: AI-only→Diagnost. | 1.700 | 0.112 | <.001 | 1.699 | — | 0.135 | <.001 |
| a12: AI-assisted→Diagnost. | 1.207 | 0.112 | <.001 | 1.202 | — | 0.136 | <.001 |
| a13: Ch-AI→Diagnost. | 1.665 | 0.130 | <.001 | 1.684 | — | 0.160 | <.001 |
| a14: Ch-Hum→Diagnost. | 0.147 | 0.151 | 0.164 | 0.110 | — | 0.187 | 0.276 |
| b1: Diagnost.→DV | 0.702 | 0.014 | <.001 | 0.544 | 0.215 | 0.038 | <.001 |
| a21: AI-only→Complexity | 0.103 | 0.131 | 0.216 | 0.101 | — | 0.128 | 0.215 |
| a22: AI-assisted→Complexity | 0.408 | 0.128 | 0.001 | 0.404 | — | 0.129 | 0.001 |
| a23: Ch-AI→Complexity | 0.023 | 0.155 | 0.441 | 0.015 | — | 0.152 | 0.460 |
| a24: Ch-Hum→Complexity | 0.017 | 0.179 | 0.461 | 0.016 | — | 0.177 | 0.464 |
| b2: Complexity→DV | -0.133 | 0.017 | <.001 | -0.173 | -0.068 | 0.037 | <.001 |

*Notes:* Estimates are posterior means from Bayesian cross-classified mediation models. SD = posterior standard deviation. p-values are two-tailed Bayesian pseudo-p-values. For binary DVs, ∆P is the approximated average marginal effect. AI-only condition allows a single prompt; AI-assisted condition allows three prompts; Ch-AI = Choice condition, chose AI; Ch-Hum = Choice condition, chose human; Diagnost. = Diagnosticity. ∗∗∗ p < .01; ∗∗ p < .05; ∗ p < .10.

### Table W10 (p. 65) — Study 3: Example of Prompting Sequences from Participants in the AI-assisted Condition

Cells found on the page: 7/7 (table_cells).

| Prompt 1 | Response 1 | Additional Sample Prompts | Final Response | Total Prompts |
|---|---|---|---|---|
| “Write a first draft of a forum post (80– 150 words) on the topic: How do the ways consumers interact with brands differ across various digital platforms (e.g., Google Search vs. Ti. . . ” | Consumers engage with brands very differently depending on the platform. Google Search is intent-driven: people look for answers or purchases (“best running shoes near me”), so brands optimize for clarity and immediate utility. TikTok is entertainment-first, w. . . | • [P2] Take the draft from Prompt 1 and improve it. Make the post clearer, more engaging, and easy to read. Add transitions between ideas, make the examples more specific, and ensure it f. . . • [P3] Using the refined draft from Prompt 2, polish the post for grammar, style, and readability. Make sure it sounds like a real student writing a thoughtful reflection, keeps within 80. . . | Consumers interact with brands very differently across digital platforms, so brands need to match content to user intent and expectations. On Google Search interactions are intent-driven—people type “best running shoes near me” expecting quick answers, compari. . . | 3 |
| People like to personally review products on tiktok. | TikTok thrives on personal, shortform product reviews that prioritize authenticity, personality, and virality. Consumers expect demonstrations, pros/cons, and a creator’s lived experience; the platform’s algorithm amplifies relatable content and encourages sp. . . | • [P2] Make it shorter and more to the point. • [P3] Include amazon reviews and sites like that if you could? | Different digital platforms shape how consumers interact with brands through format, intent, and trust signals. TikTok favors short, personal demos and authentic storytelling that drive discovery and impulses. In contrast, Amazon and similar review sites prior. . . | 3 |
| Create a post about how consumers interact differently with products across various online platforms. | Consumers interact with products differently because each platform shapes attention, intent, and social cues. Search platforms prioritize information and purchase intent; social platforms emphasize discovery, identity, and peer influence. On Google Search, use. . . | • [P2] Can you go more into specific differences of consumer interaction between google, tiktok, instagram, etc • [P3] Reduce this into 80 words or less | Consumers engage with brands differently across platforms due to format, intent, and social context. Google Search is intent-driven and transactional; users research, compare, and convert. TikTok fuels discovery through short, entertaining demos and creator-dr. . . | 3 |

### Table W11 (p. 66) — Study 3: Moderation of AI Effects on Engagement

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human**

**Panel A: Lim-AI, Iter-AI, & Choice vs. Human**
| Parameter | Perceived Eng. b | Perceived Eng. SE | Perceived Eng. p | Passive Eng. (React) b | Passive Eng. (React) ∆P | Passive Eng. (React) SE | Passive Eng. (React) p |
|---|---|---|---|---|---|---|---|
| Intercept (Human) | 5.122 | 0.108 | <.001 | -0.349 | — | 0.090 | <.001 |
| Lim-AI | 1.214 | 0.135 | <.001 | 0.369 | 0.146 | 0.099 | <.001 |
| Iter-AI | 0.878 | 0.133 | <.001 | 0.328 | 0.130 | 0.097 | <.001 |
| Choice | 0.589 | 0.132 | <.001 | 0.205 | 0.081 | 0.092 | 0.026 |
| Moderator | 0.144 | 0.022 | <.001 | 0.103 | 0.041 | 0.022 | <.001 |
| Lim-AI×Moderator | -0.208 | 0.037 | <.001 | -0.123 | -0.049 | 0.036 | <.001 |
| Iter-AI×Moderator | -0.236 | 0.035 | <.001 | -0.169 | -0.067 | 0.035 | <.001 |
| Choice×Moderator | -0.082 | 0.031 | 0.008 | -0.015 | -0.006 | 0.030 | 0.604 |
| Interaction (joint) | χ2 3 = 57.131 |  | p < .001 | χ2 3 = 31.233 |  |  | p < .001 |

**Panel Panel B: Choice-AI vs. Choice-Human**

**Panel B: Choice-AI vs. Choice-Human**
| Parameter | Perceived Eng. b | Perceived Eng. SE | Perceived Eng. p | Passive Eng. (React) b | Passive Eng. (React) ∆P | Passive Eng. (React) SE | Passive Eng. (React) p |
|---|---|---|---|---|---|---|---|
| Intercept (Choice-Human) | 5.136 | 0.183 | <.001 | -0.308 | — | 0.092 | <.001 |
| Choice-AI | 1.083 | 0.228 | <.001 | 0.335 | 0.132 | 0.112 | 0.003 |
| Moderator | 0.080 | 0.042 | 0.054 | 0.025 | 0.010 | 0.026 | 0.333 |
| Choice-AI×Moderator | -0.178 | 0.056 | 0.002 | -0.006 | -0.002 | 0.035 | 0.872 |
| Interaction (joint) | χ2 1 = 10.061 |  | p = .002 | χ2 1 = 0.026 |  |  | p = .872 |

*Notes:* Perceived Engagement analyzed via linear mixed model; Passive Engagement (React) analyzed via mixed-effects probit. All results correspond to the Perceived AI Score moderator (evaluator-level, grand-mean centered). Interaction (joint) reports the Type III Wald χ2 test. Panel A includes crossed random intercepts for respondent and post. Panel B includes a random intercept for post only; the respondent intercept was dropped because each evaluator rated exactly one Choice-condition post. The probit residual variance is fixed at 1 for identification. For binary DVs, ∆P = ϕ(Φ−1(¯p)) · ˆβ, evaluating the probit marginal effect at the empirical base rate ¯p; this approximation applies identically to main-effect coefficients, moderator main effects, and interaction terms (all on the same probit-latent scale). Variance components. Panel A: σ2 respondent = 1.703 (Engagement), 2.138 (React); σ2 post = 0.288 (Engagement), 0.000 (React); σ2 residual = 2.263 (Engagement). Panel B: σ2 respondent not applicable (Engagement), 0.000 (React); σ2 post = 0.336 (Engagement), 0.016 (React); σ2 residual = 3.822 (Engagement).

### Figure 1 (p. 10) — Screenshots of the Yellowdig Discussion Forum Interface for a Demo Course

Two screenshots showing sample posts and UI in Yellowdig.

### Figure 2 (p. 12) — Number of Posts and Prompt Deadlines

Line plot showing number of posts over weeks with vertical dotted lines for prompt deadlines.

### Figure W1 (p. 46) — De-identified Screenshot 1 from AEA’s RCT Registry

Screenshot of a registry page.

### Figure W2 (p. 47) — De-identified Screenshot 2 from AEA’s RCT Registry

Screenshot of a registry page.

### Figure W3 (p. 48) — De-identified Screenshot 3 from AEA’s RCT Registry

Screenshot of a registry page.

### Figure W4 (p. 49) — De-identified Screenshot 4 from AEA’s RCT Registry

Screenshot of a registry page.

### Figure W5 (p. 53) — Study 1 Validity Check: Top Differentiating Words in AI-only and AI-assisted (vs. Human) Content

Bar charts displaying the keyness score for words differentiating AI and human conditions.

### Figure W6 (p. 54) — Study 1 Text Analysis: Top Words in AI-only, AI-assisted, and Human Conditions

Word clouds showing frequent terms across conditions.

### Figure W7 (p. 58) — Study 2: Screenshots of Post Generation Step in Our Custom AI Platform in Each Condition

Screenshots for AI-only, AI-assisted, and Human interfaces.

### Figure W8 (p. 59) — Comparison of Different Conditions Post Evaluators are Exposed To

Screenshots showing forum layouts for no disclosure, GenAI disclosure, and Human disclosure.

### Figure W9 (p. 62) — Study 3: Screenshots of Post Generation Step in Our Custom AI Platform in Each Condition

Screenshots for Choice, AI, and Human interfaces.

### Numbers stated in the text

- p. 2 ✓ “Online communities reach over 76% Internet users worldwide (Beer 2020) and depend heavily on user participation, particularly behaviors such as posting, commenting, and reacting to content (Huang, Kaul, and Narayanan 2026; Manchanda, Packard, and Pattabhiramaiah 2015; Zhao and Berman 2024).” — Share of Internet users worldwide reached by online communities.
- p. 4 ✓ “Posts in the AI-assisted condition are 7.4 percentage points or 33% more likely to receive reactions relative to posts in the Human condition.” — Percentage point and relative increase in the likelihood of receiving reactions for AI-assisted posts compared to Human posts.
- p. 11 ✓ “The grading policy assigns 84% weight to the grade for assessments (e.g., project reports) and 16% weight to the participation grade for posting or commenting in Yellowdig.” — Weight assigned to assessments and participation for the course grade.
- p. 11 ✓ “On average, 69% posts receive a comment and 24% receive a reaction from other users.” — Average proportion of posts receiving a comment or a reaction from other users.
- p. 12 ✓ “Overall, our analysis utilizes data from 452 learners and their 1,441 posts, 11,935 comments (i.e., replies), and 564 reactions (i.e., likes) over the eight-week period.” — Total count of learners, posts, comments, and reactions analyzed in Study 1.
- p. 14 ✓ “Relative to the Human condition, posts in the AI-only condition are less likely to receive comments (β=−.063, p=.085), though the effect is not statistically significant at conventional levels.” — Effect of the AI-only condition on the likelihood of posts receiving comments.
- p. 14 ✓ “Similarly, posts in the AI-assisted condition show a negative but statistically insignificant effect on commenting (β=−.055, p=.125).” — Effect of the AI-assisted condition on the likelihood of posts receiving comments.
- p. 14 ✓ “Posts in the AI-assisted condition are significantly more likely to receive reactions (β=.074, p=.023).” — Effect of the AI-assisted condition on the likelihood of posts receiving reactions.
- p. 14 ✓ “Relative to a baseline of .223, it represents a 33% increase (i.e., .074/.223).” — Relative increase in the likelihood of receiving reactions for AI-assisted posts compared to the baseline.
- p. 14 ✓ “The AI-only condition shows no significant effect on reactions (β=−.018, p=.525).” — Effect of the AI-only condition on the likelihood of posts receiving reactions.
- p. 16 ✓ “Informativeness is captured using Shannon entropy, where higher values (e.g., 4.25 vs. 4.06) indicate greater lexical diversity and information content.” — Shannon entropy values capturing informativeness of posts.
- p. 16 ✓ “Posts in the AI conditions are also longer, averaging 162 and 174 words in the AI-only and AI-assisted condition compared to about 102 words in the Human condition.” — Average word count of posts in the AI-only, AI-assisted, and Human conditions.
- p. 19 ✓ “We recruit 180 participants in the U.S. using the Prolific platform.” — Number of participants recruited for Study 2.
- p. 19 ✓ “Two participants did not finish the study, which gave us 178 units of analysis.” — Number of participants excluded and final sample size for analysis.
- p. 19 ✓ “The average participant was 36 years old, 57% were female, 42% male, and 1% identified with another gender.” — Demographic statistics of participants in Study 2.
- p. 19 ✓ “There were no differences across the conditions with regards to age (F2,175 = 2.33, p=.100) or gender (χ2 2 = 4.30, p=.366).” — Statistical test results indicating balance in age and gender across experimental conditions.
- p. 19 ✓ “Participants correctly identified this in roughly 88% of the cases across all three conditions (i.e., ‘yes’ in the AI-only and AI-assisted conditions and ‘no’ in the Human condition), with no differences across conditions in the proportion of correctly identified manipulations (χ2 2 =.04, p=.981).” — Percentage of manipulation check questions correctly identified across conditions.
- p. 20 ✓ “We screened all posts from the post generation step of this study and removed seven that failed to stay on topic, resulting in 103 posts for evaluation (52 Human and 51 AI-assisted).” — Number of posts removed and total evaluated in Study 2 across Human and AI-assisted conditions.
- p. 20 ✓ “Following our preregistration (https://aspredicted.org/dkgg-5w3z.pdf), our sample comprised 599 respondents, after excluding 51 who did not complete the survey and two who failed an embedded attention check.” — Final sample size of respondents evaluating posts and count of exclusions.
- p. 21 ✓ “Each participant evaluated four posts (one from each condition in random order, i.e., AI-assisted/Human × Disclosure/No disclosure), yielding 2,396 within-subject observations.” — Number of posts evaluated per participant and total within-subject observations.
- p. 21 ✓ “Participants averaged 40 years of age, with 41% identifying as women, 57% as men, and 1% as other.” — Demographic characteristics of the post evaluation participants in Study 2.
- p. 24 ✓ “We find a significant positive main effect of AI-generated posts on perceived engagement (b=.319, p=.01; see Table 6).” — Effect of AI-generated posts on perceived engagement in Study 2.
- p. 24 ✓ “We also detect a marginally significant effect on passive engagement (b=.152, p=.09).” — Effect of AI-generated posts on passive engagement in Study 2.
- p. 24 ✓ “In contrast, active engagement does not change significantly (p=.14) although it is directionally negative similar to the field study.” — Statistical significance for the effect on active engagement in Study 2.
- p. 24 ✓ “In terms of effect size, the results translate to a 6.1 percentage point higher likelihood for AI posts to receive a reaction (∆P=.061).” — Percentage point increase in the likelihood of AI posts receiving a reaction.
- p. 25 ✓ “Specifically, the indirect effects through informativeness are positive for each engagement measure (perceived: .46 points on a 9-point scale; active: .11; passive: .13).” — Indirect effect estimates for engagement measures mediated through informativeness.
- p. 25 ✓ “In contrast, the indirect effects through increased perceived complexity are negative for perceived and active engagement (perceived: -.04; active: -.03) and small and statistically insignificant for passive engagement (-.01).” — Indirect effect estimates for engagement measures mediated through perceived complexity.
- p. 26 ✓ “On average, participants used 2.5 prompts of the ten available to them.” — Average number of prompts utilized by participants in the AI-assisted condition out of total allowed.
- p. 27 ✓ “In line with our pre-registration (https://aspredicted.org/gs7842.pdf), we recruited 311 participants to generate posts.” — Number of participants recruited to generate posts for Study 3.
- p. 27 ✓ “Of these, 250 provided a valid post after our automated pasting checks and technical issues were accounted for after following the pre-registered exclusion criteria (i.e., non-missing post sequence).” — Final number of valid post generators in Study 3 after exclusions.
- p. 28 ✓ “distributed across the four groups:AI-only(n= 65),AI-assisted(n= 63),Human(n= 64), andChoice(n= 58” — Distribution of participants across the four experimental conditions in Study 3.
- p. 28 ✓ “The mean age was 45.49 years (SD= 13.49; range: 22–77; 4 missing); the sample was 61.4% female, 37.8% male, and 0.8% other.” — Demographic profile of the post generators in Study 3.
- p. 28 ✓ “Neither age (F3,242 = 0.39, p=.763) nor gender (χ2 6 = 3.39, p=.759) differed across conditions, confirming successful randomization.” — Statistical verification of demographic balance across assigned conditions.
- p. 28 ✓ “As a manipulation check, generators in the AI conditions reported high AI usage (M= 7.20, SD= 2.44 on a 1–10 scale), with directionally higher scores in the AI-assisted condition (M= 7.75, SD= 1.90) than in the AI-only condition (M= 6.68, SD= 2.78).” — Reported AI usage scores across AI conditions for the manipulation check.
- p. 28 ✓ “In the Choice condition, 35 participants (60.3%) chose AI and 23 (39.7%) chose to write manually.” — Number and percentage of participants selecting AI versus manual writing in the Choice condition.
- p. 28 ✓ “The final sample comprised N = 790 evaluators (an exclusion rate of 4.4%).” — Total number of evaluators remaining after applying exclusion criteria.
- p. 28 ✓ “The mean age was 42.35 years (SD = 14.40; range: 18–87); the sample was 52.8% male, 45.8% female, and 1.4% other.” — Demographic statistics for the evaluator sample in Study 3.
- p. 28 ✓ “Because each evaluator rated four posts (one per condition), this yielded 3,160 observations at the post-rater level.” — Total number of observations generated by evaluators rating posts.
- p. 30 ✓ “Against a human baseline of 4.82, AI-only posts score 1.43 points higher (b= 1.428, p < .001), AI-assisted posts score 1.07 points higher (b= 1.074, p < .001), and Choice posts (collapsing Choice-AI and Choice-Human) score 0.87 points higher (b= 0.867, p < .001).” — Estimates and significance of increases in perceived engagement scores compared to the human baseline.
- p. 30 ✓ “Relative to the Human baseline, AI-only posts increase the likelihood of receiving a reaction by 21.3 percentage points (b= 0.562, p < .001), AI-assisted posts by 17.5 percentage points (b= 0.468, p < .001), and Choice posts by 14.3 percentage points (b= 0.386, p < .001).” — Estimated percentage point increases in likelihood of reacting relative to the human baseline.
- p. 30 ✓ “Choice-Humanposts have an estimated mean of 4.98, comparable to the 18In Study 3, theX” — Estimated mean of perceived engagement for posts written manually in the Choice condition.
- p. 31 ✓ “Choice-AI posts are rated 1.18 points higher than Choice-Human posts (b= 1.176, p < .001) on perceived engagement.” — Difference in perceived engagement ratings between AI-chosen and human-chosen posts.
- p. 31 ✓ “In terms of passive engagement, within the Choice condition, Choice-AI posts are 15.6 percentage points more likely to receive a reaction than Choice-Human posts (b= 0.398, p < .001).” — Difference in probability of receiving a reaction between AI-chosen and human-chosen posts.
- p. 33 ✓ “The indirect effect of AI-only (vs. Human) through informativeness is positive and significant for both perceived engagement (b= 1.306, p < .001) and passive engagement (b= 1.054, ∆P= 0.417, p < .001).” — Indirect effect estimates for AI-only posts on engagement mediated by informativeness.
- p. 33 ✓ “Similar patterns emerge for AI-assisted (perceived engagement: b= 0.956, p < .001; passive engagement: b= 0.769, ∆P= 0.304, p < .001) and Choice-AI (perceived engagement: b= 1.223, p < .001; passive engagement: b= 0.995, ∆P= 0.393, p < .001).” — Indirect effect estimates for AI-assisted and Choice-AI posts on engagement mediated by informativeness.
- p. 33 ✓ “In contrast, the indirect effect for Choice-Human through informativeness is not significant (perceived engagement: b= 0.167, p=.055; passive engagement: b= 0.118, ∆P= 0.047, p=.126), confirming that the informativeness advantage is attributable to AI assistance above and beyond self-selection.” — Indirect effect estimates for Choice-Human posts mediated by informativeness.
- p. 33 ✓ “Iterative prompting increases complexity (a= 0.408, p < .001), producing a negative indirect effect on perceived engagement (b=−0.079, p < .001) and passive engagement (b=−0.086, ∆P=−0.034, p= 0.001).” — Indirect effect of iterative prompting on engagement mediated by complexity.
- p. 33 ✓ “The total indirect effect contrast betweenChoice-AIandChoice-Humanis large and significant for both perceived engagement (b= 1.054,p < .001) and passive engagement (b= 0.875, ∆P= 0.346,p < .001), 19In Web Appendix Table W9, we report the results for an” — Comparison of total indirect effects between the choice-AI and choice-Human conditions.
- p. 35 ✓ “Posts in AI-only condition (7.38) and those in the AI-assisted condition (7.17) are rated significantly higher on perceived AI involvement than those in the Human condition (3.92; both p < .001).” — Mean ratings of perceived AI involvement for the different post conditions.
- p. 35 ✓ “Posts in theChoice-Humancondition (4.02) are indistinguishable from theHumanbaseline (p=.69), while those in theChoice-AIcondition (6.71) are rated as more AI-generated thanHumanposts (p < .0001), though somewhat less so than assigned AI posts (AI-only 35 Electronic copy available” — Mean ratings and comparisons of perceived AI involvement within the Choice conditions.
- p. 50 ✓ “Nearly half the learners in the AI-only (40 out of 86) and the AI-assisted (36 out of 78) conditions reported using AI tools, whereas only one learner in the Human condition mentioned such tools...” — Survey results on self-reported compliance with AI use instructions across experimental conditions.
- p. 51 ✓ “The similarity between ChatGPT responses and posts in the AI-only condition (MAI = .51, MHuman = .42, p= 0.00) and AI-assisted condition (MAI−assisted = .49, MHuman = .42, p= 0.00) is higher than the similarity between ChatGPT responses and posts in the Human condition.” — Cosine similarity results validating that AI was likely used to generate text in the assigned conditions.
- p. 51 ✓ “Indeed, 45 learners in the AI-only condition and 36 learners in the AI-assisted condition mentioned ChatGPT in at least one post relative to only two learners in the Human condition.” — Number of learners mentioning ChatGPT in their posts showing compliance with the assigned conditions.

## c. The estimates mapped to the estimands

### e_s1_act_ai_only — In Study 1, AI-only versus Human on Active Engagement (Commenting), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_act_ai_only_ols | main | Table 3, col (a) Active (i.e., Commenting), row AI-only | Linear regression |  | 0.742 |  |  |  |  | 1441 | -.063 | -0.063 | regression_coefficient |  | 0.037 |  | 0.085 | p = .085 |  | user level | p. 14 ✓ “AI-only \| -.063” | p. 14 ✓ “Relative to the Human condition, posts in the AI-only condition are less likely to receive comments (β=−.063, p=.085), though the effect is not statistically significant at conventional levels.” |
| est_s1_act_ai_only_logit | robustness | Table W5, col (a) Comment, row AI-only | Logistic regression |  | 1.05 |  |  |  |  | 1441 | -.31 | -0.31 | regression_coefficient |  | 0.18 |  | 0.09 | p=.09 |  |  | p. 56 ✓ “AI-only \| -.31” |  |

*Why est_s1_act_ai_only_ols is the main estimate:* Main specification reported in the text

### e_s1_act_ai_assist — In Study 1, AI-assisted versus Human on Active Engagement (Commenting), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_act_ai_assist_ols | main | Table 3, col (a) Active (i.e., Commenting), row AI-assisted | Linear regression |  | 0.742 |  |  |  |  | 1441 | -.055 | -0.055 | regression_coefficient |  | 0.036 |  | 0.125 | p = .125 |  | user level | p. 14 ✓ “AI-assisted \| -.055” | p. 14 ✓ “Similarly, posts in the AI-assisted condition show a negative but statistically insignificant effect on commenting (β=−.055, p=.125).” |
| est_s1_act_ai_assist_logit | robustness | Table W5, col (a) Comment, row AI-assisted | Logistic regression |  | 1.05 |  |  |  |  | 1441 | -.27 | -0.27 | regression_coefficient |  | 0.18 |  | 0.13 | p=.13 |  |  | p. 56 ✓ “AI-assisted \| -.27” |  |

*Why est_s1_act_ai_assist_ols is the main estimate:* Main specification reported in the text

### e_s1_pass_ai_only — In Study 1, AI-only versus Human on Passive Engagement (Reacting), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_pass_ai_only_ols | main | Table 3, col (b) Passive (i.e., Reacting), row AI-only | Linear regression |  | 0.223 |  |  |  |  | 1441 | -.018 | -0.018 | regression_coefficient |  | 0.028 |  | 0.525 | p = .525 |  | user level | p. 14 ✓ “AI-only \| -.018” | p. 14 ✓ “The AI-only condition shows no significant effect on reactions (β=−.018, p=.525).” |
| est_s1_pass_ai_only_logit | robustness | Table W5, col (c) Reaction, row AI-only | Logistic regression |  | -1.25 |  |  |  |  | 1441 | -.11 | -0.11 | regression_coefficient |  | 0.17 |  | 0.52 | p=.52 |  |  | p. 56 ✓ “AI-only \| -.11” |  |

*Why est_s1_pass_ai_only_ols is the main estimate:* Main specification reported in the text

### e_s1_pass_ai_assist — In Study 1, AI-assisted versus Human on Passive Engagement (Reacting), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_pass_ai_assist_ols | main | Table 3, col (b) Passive (i.e., Reacting), row AI-assisted | Linear regression |  | 0.223 |  |  |  |  | 1441 | 0.074 | 0.074 | regression_coefficient |  | 0.032 |  | 0.023 | p = .023 |  | user level | p. 14 ✓ “AI-assisted \| 0.074” | p. 14 ✓ “Posts in the AI-assisted condition are significantly more likely to receive reactions (β=.074, p=.023).” |
| est_s1_pass_ai_assist_logit | robustness | Table W5, col (c) Reaction, row AI-assisted | Logistic regression |  | -1.25 |  |  |  |  | 1441 | .38 | 0.38 | regression_coefficient |  | 0.17 |  | 0.02 | p=.02 |  |  | p. 56 ✓ “AI-assisted \| .38” |  |

*Why est_s1_pass_ai_assist_ols is the main estimate:* Main specification reported in the text

### e_s1_act_ai_only_sub — In Study 1, AI-only versus Human on Active Engagement (Commenting), for Excluding Learners in the Human Condition that Mentioned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_act_ai_only_sub | main | Table W3, col (a) Comment, row AI-only | Linear regression on sample excluding Human condition AI mentions |  | 0.74 |  |  |  |  | 1434 | -.06 | -0.06 | regression_coefficient |  | 0.03 |  | 0.04 | p=.04 |  |  | p. 55 ✓ “AI-only \| -.06” |  |

*Why est_s1_act_ai_only_sub is the main estimate:* Appendix table showing results for a restricted sample

### e_s1_act_ai_assist_sub — In Study 1, AI-assisted versus Human on Active Engagement (Commenting), for Excluding Learners in the Human Condition that Mentioned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_act_ai_assist_sub | main | Table W3, col (a) Comment, row AI-assisted | Linear regression on sample excluding Human condition AI mentions |  | 0.74 |  |  |  |  | 1434 | -.06 | -0.06 | regression_coefficient |  | 0.03 |  | 0.07 | p=.07 |  |  | p. 55 ✓ “AI-assisted \| -.06” |  |

*Why est_s1_act_ai_assist_sub is the main estimate:* Appendix table showing results for a restricted sample

### e_s1_pass_ai_only_sub — In Study 1, AI-only versus Human on Passive Engagement (Reacting), for Excluding Learners in the Human Condition that Mentioned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_pass_ai_only_sub | main | Table W3, col (c) Reaction, row AI-only | Linear regression on sample excluding Human condition AI mentions |  | 0.22 |  |  |  |  | 1434 | -.01 | -0.01 | regression_coefficient |  | 0.03 |  | 0.69 | p=.69 |  |  | p. 55 ✓ “AI-only \| -.01” |  |

*Why est_s1_pass_ai_only_sub is the main estimate:* Appendix table showing results for a restricted sample

### e_s1_pass_ai_assist_sub — In Study 1, AI-assisted versus Human on Passive Engagement (Reacting), for Excluding Learners in the Human Condition that Mentioned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_pass_ai_assist_sub | main | Table W3, col (c) Reaction, row AI-assisted | Linear regression on sample excluding Human condition AI mentions |  | 0.22 |  |  |  |  | 1434 | .08 | 0.08 | regression_coefficient |  | 0.03 |  | 0.01 | p=.01 |  |  | p. 55 ✓ “AI-assisted \| .08” |  |

*Why est_s1_pass_ai_assist_sub is the main estimate:* Appendix table showing results for a restricted sample

### e_s1_ncom_ai_only — In Study 1, AI-only versus Human on Number of Comments, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_ncom_ai_only_ols | main | Table W4, col (b) No. of Comments, row AI-only | Linear regression |  | 10.82 |  |  |  |  | 1441 | -3.39 | -3.39 | regression_coefficient |  | 1.02 |  | 0.0 | p=.00 |  | user level | p. 56 ✓ “AI-only \| -3.39” |  |
| est_s1_ncom_ai_only_poisson | robustness | Table W5, col (b) No. of Comments, row AI-only | Poisson regression |  | 2.38 |  |  |  |  | 1441 | -.39 | -0.39 | regression_coefficient |  | 0.15 |  | 0.01 | p=.01 |  |  | p. 56 ✓ “AI-only \| -.39” |  |

*Why est_s1_ncom_ai_only_ols is the main estimate:* Linear regression baseline in appendix for count outcome

### e_s1_ncom_ai_assist — In Study 1, AI-assisted versus Human on Number of Comments, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_ncom_ai_assist_ols | main | Table W4, col (b) No. of Comments, row AI-assisted | Linear regression |  | 10.82 |  |  |  |  | 1441 | -3.47 | -3.47 | regression_coefficient |  | 1.02 |  | 0.0 | p=.00 |  | user level | p. 56 ✓ “AI-assisted \| -3.47” |  |
| est_s1_ncom_ai_assist_poisson | robustness | Table W5, col (b) No. of Comments, row AI-assisted | Poisson regression |  | 2.38 |  |  |  |  | 1441 | -.39 | -0.39 | regression_coefficient |  | 0.15 |  | 0.01 | p=.01 |  |  | p. 56 ✓ “AI-assisted \| -.39” |  |

*Why est_s1_ncom_ai_assist_ols is the main estimate:* Linear regression baseline in appendix for count outcome

### e_s1_nreac_ai_only — In Study 1, AI-only versus Human on Number of Reactions, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_nreac_ai_only_ols | main | Table W4, col (d) No. of Reactions, row AI-only | Linear regression |  | 0.32 |  |  |  |  | 1441 | .04 | 0.04 | regression_coefficient |  | 0.06 |  | 0.45 | p=.45 |  | user level | p. 56 ✓ “AI-only \| .04” |  |
| est_s1_nreac_ai_only_poisson | robustness | Table W5, col (d) No. of Reactions, row AI-only | Poisson regression |  | -1.15 |  |  |  |  | 1441 | .13 | 0.13 | regression_coefficient |  | 0.16 |  | 0.42 | p=.42 |  |  | p. 56 ✓ “AI-only \| .13” |  |

*Why est_s1_nreac_ai_only_ols is the main estimate:* Linear regression baseline in appendix for count outcome

### e_s1_nreac_ai_assist — In Study 1, AI-assisted versus Human on Number of Reactions, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_nreac_ai_assist_ols | main | Table W4, col (d) No. of Reactions, row AI-assisted | Linear regression |  | 0.32 |  |  |  |  | 1441 | .16 | 0.16 | regression_coefficient |  | 0.06 |  | 0.01 | p=.01 |  | user level | p. 56 ✓ “AI-assisted \| .16” |  |
| est_s1_nreac_ai_assist_poisson | robustness | Table W5, col (d) No. of Reactions, row AI-assisted | Poisson regression |  | -1.15 |  |  |  |  | 1441 | .41 | 0.41 | regression_coefficient |  | 0.16 |  | 0.01 | p=.01 |  |  | p. 56 ✓ “AI-assisted \| .41” |  |

*Why est_s1_nreac_ai_assist_ols is the main estimate:* Linear regression baseline in appendix for count outcome

### e_s1_ncom_ai_only_sub — In Study 1, AI-only versus Human on Number of Comments, for Excluding Learners in the Human Condition that Mentioned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_ncom_ai_only_sub | main | Table W3, col (b) No. of Comments, row AI-only | Linear regression on sample excluding Human condition AI mentions |  | 10.77 |  |  |  |  | 1434 | -3.34 | -3.34 | regression_coefficient |  | 1.02 |  | 0.0 | p=.00 |  |  | p. 55 ✓ “AI-only \| -3.34” |  |

*Why est_s1_ncom_ai_only_sub is the main estimate:* Appendix table showing results for a restricted sample

### e_s1_ncom_ai_assist_sub — In Study 1, AI-assisted versus Human on Number of Comments, for Excluding Learners in the Human Condition that Mentioned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_ncom_ai_assist_sub | main | Table W3, col (b) No. of Comments, row AI-assisted | Linear regression on sample excluding Human condition AI mentions |  | 10.77 |  |  |  |  | 1434 | -3.42 | -3.42 | regression_coefficient |  | 1.02 |  | 0.0 | p=.00 |  |  | p. 55 ✓ “AI-assisted \| -3.42” |  |

*Why est_s1_ncom_ai_assist_sub is the main estimate:* Appendix table showing results for a restricted sample

### e_s1_nreac_ai_only_sub — In Study 1, AI-only versus Human on Number of Reactions, for Excluding Learners in the Human Condition that Mentioned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_nreac_ai_only_sub | main | Table W3, col (d) No. of Reactions, row AI-only | Linear regression on sample excluding Human condition AI mentions |  | 0.31 |  |  |  |  | 1434 | .05 | 0.05 | regression_coefficient |  | 0.06 |  | 0.35 | p=.35 |  |  | p. 55 ✓ “AI-only \| .05” |  |

*Why est_s1_nreac_ai_only_sub is the main estimate:* Appendix table showing results for a restricted sample

### e_s1_nreac_ai_assist_sub — In Study 1, AI-assisted versus Human on Number of Reactions, for Excluding Learners in the Human Condition that Mentioned AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_nreac_ai_assist_sub | main | Table W3, col (d) No. of Reactions, row AI-assisted | Linear regression on sample excluding Human condition AI mentions |  | 0.31 |  |  |  |  | 1434 | .17 | 0.17 | regression_coefficient |  | 0.06 |  | 0.0 | p=.00 |  |  | p. 55 ✓ “AI-assisted \| .17” |  |

*Why est_s1_nreac_ai_assist_sub is the main estimate:* Appendix table showing results for a restricted sample

### e_s1_shan_ai_only — In Study 1, AI-only versus Human on Informativeness (Shannon entropy), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_shan_ai_only | main | Table 4, row Shannon entropy | Difference in means |  | 4.06 |  |  | 4.25 |  | 1441 |  |  | mean_difference |  |  |  | 0.0 | .000 |  |  | p. 16 ✓ “Shannon entropy \| 4.25 \| 4.33 \| 4.06 \| .000” | p. 16 ✓ “Informativeness is captured using Shannon entropy, where higher values (e.g., 4.25 vs. 4.06) indicate greater lexical diversity and information content.” |

*Why est_s1_shan_ai_only is the main estimate:* Main table comparing means

### e_s1_shan_ai_assist — In Study 1, AI-assisted versus Human on Informativeness (Shannon entropy), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_shan_ai_assist | main | Table 4, row Shannon entropy | Difference in means |  | 4.06 |  |  | 4.33 |  | 1441 |  |  | mean_difference |  |  |  | 0.0 | .000 |  |  | p. 16 ✓ “Shannon entropy \| 4.25 \| 4.33 \| 4.06 \| .000 \| .000” |  |

*Why est_s1_shan_ai_assist is the main estimate:* Main table comparing means

### e_s1_shan_ai_ai — In Study 1, AI-only versus AI-assisted on Informativeness (Shannon entropy), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_shan_ai_ai | main | Table 4, row Shannon entropy | Difference in means |  | 4.33 |  |  | 4.25 |  | 1441 |  |  | mean_difference |  |  |  | 0.01 | .010 |  |  | p. 16 ✓ “Shannon entropy \| 4.25 \| 4.33 \| 4.06 \| .000 \| .000 \| .010” |  |

*Why est_s1_shan_ai_ai is the main estimate:* Main table comparing means

### e_s1_read_ai_only — In Study 1, AI-only versus Human on Complexity (Readability score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_read_ai_only | main | Table 4, row Readability score | Difference in means |  | 43.08 |  |  | 32.86 |  | 1441 |  |  | mean_difference |  |  |  | 0.0 | .000 |  |  | p. 16 ✓ “Readability score \| 32.86 \| 35.46 \| 43.08 \| .000” |  |

*Why est_s1_read_ai_only is the main estimate:* Main table comparing means

### e_s1_read_ai_assist — In Study 1, AI-assisted versus Human on Complexity (Readability score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_read_ai_assist | main | Table 4, row Readability score | Difference in means |  | 43.08 |  |  | 35.46 |  | 1441 |  |  | mean_difference |  |  |  | 0.0 | .000 |  |  | p. 16 ✓ “Readability score \| 32.86 \| 35.46 \| 43.08 \| .000 \| .000” |  |

*Why est_s1_read_ai_assist is the main estimate:* Main table comparing means

### e_s1_read_ai_ai — In Study 1, AI-only versus AI-assisted on Complexity (Readability score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s1_read_ai_ai | main | Table 4, row Readability score | Difference in means |  | 35.46 |  |  | 32.86 |  | 1441 |  |  | mean_difference |  |  |  | 0.05 | .050 |  |  | p. 16 ✓ “Readability score \| 32.86 \| 35.46 \| 43.08 \| .000 \| .000 \| .050” |  |

*Why est_s1_read_ai_ai is the main estimate:* Main table comparing means

### e_s2g_shan_only — In Study 2 Post Generation, AI-only versus Human on Informativeness (Shannon entropy), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2g_shan_only | main | Table 5, row Shannon entropy | Difference in means |  | 4.25 |  |  | 4.41 |  | 178 |  |  | mean_difference |  |  |  | 0.001 | <0.001 |  |  | p. 20 ✓ “Shannon entropy \| 4.41 \| 4.39 \| 4.25 \| <0.001” |  |

*Why est_s2g_shan_only is the main estimate:* Main table comparing means

### e_s2g_shan_assist — In Study 2 Post Generation, AI-assisted versus Human on Informativeness (Shannon entropy), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2g_shan_assist | main | Table 5, row Shannon entropy | Difference in means |  | 4.25 |  |  | 4.39 |  | 178 |  |  | mean_difference |  |  |  | 0.001 | <0.001 |  |  | p. 20 ✓ “Shannon entropy \| 4.41 \| 4.39 \| 4.25 \| <0.001 \| <0.001” |  |

*Why est_s2g_shan_assist is the main estimate:* Main table comparing means

### e_s2g_shan_ai_ai — In Study 2 Post Generation, AI-only versus AI-assisted on Informativeness (Shannon entropy), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2g_shan_ai_ai | main | Table 5, row Shannon entropy | Difference in means |  | 4.39 |  |  | 4.41 |  | 178 |  |  | mean_difference |  |  |  | 0.65 | 0.65 |  |  | p. 20 ✓ “Shannon entropy \| 4.41 \| 4.39 \| 4.25 \| <0.001 \| <0.001 \| 0.65” |  |

*Why est_s2g_shan_ai_ai is the main estimate:* Main table comparing means

### e_s2g_read_only — In Study 2 Post Generation, AI-only versus Human on Complexity (Readability score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2g_read_only | main | Table 5, row Readability score | Difference in means |  | 43.34 |  |  | 24.59 |  | 178 |  |  | mean_difference |  |  |  | 0.001 | <0.001 |  |  | p. 20 ✓ “Readability score \| 24.59 \| 24.92 \| 43.34 \| <0.001” |  |

*Why est_s2g_read_only is the main estimate:* Main table comparing means

### e_s2g_read_assist — In Study 2 Post Generation, AI-assisted versus Human on Complexity (Readability score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2g_read_assist | main | Table 5, row Readability score | Difference in means |  | 43.34 |  |  | 24.92 |  | 178 |  |  | mean_difference |  |  |  | 0.001 | <0.001 |  |  | p. 20 ✓ “Readability score \| 24.59 \| 24.92 \| 43.34 \| <0.001 \| <0.001” |  |

*Why est_s2g_read_assist is the main estimate:* Main table comparing means

### e_s2g_read_ai_ai — In Study 2 Post Generation, AI-only versus AI-assisted on Complexity (Readability score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2g_read_ai_ai | main | Table 5, row Readability score | Difference in means |  | 24.92 |  |  | 24.59 |  | 178 |  |  | mean_difference |  |  |  | 0.86 | 0.86 |  |  | p. 20 ✓ “Readability score \| 24.59 \| 24.92 \| 43.34 \| <0.001 \| <0.001 \| 0.86” |  |

*Why est_s2g_read_ai_ai is the main estimate:* Main table comparing means

### e_s2e_perc_main — In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Perceived Engagement, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2e_perc_main_full | main | Table 6, col Perceived Est., row AI-assisted (vs. Human) | Cross-classified linear mixed model |  | 5.783 |  |  |  |  | 2396 | .319 | 0.319 | regression_coefficient |  | 0.123 |  | 0.01 | .010 |  | participant and post | p. 24 ✓ “AI-assisted (vs. Human) \| .319 \| .123 \| .010” | p. 24 ✓ “We find a significant positive main effect of AI-generated posts on perceived engagement (b=.319, p=.01; see Table 6).” |
| est_s2e_perc_main_nodisc | robustness | Table W8, col Perceived Est., row AI post (vs. Human) | Cross-classified linear mixed model omitting Disclosure |  | 5.765 |  |  |  |  | 2396 | .271 | 0.271 | regression_coefficient |  | 0.105 |  | 0.012 | .012 |  | participant and post | p. 61 ✓ “AI post (vs. Human) \| .271 \| .105 \| .012” |  |

*Why est_s2e_perc_main_full is the main estimate:* Main specification reported in the text

### e_s2e_act_main — In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Active Engagement (Commenting), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2e_act_main_full | main | Table 6, col Active Est., row AI-assisted (vs. Human) | Cross-classified mixed-effects probit model |  | -0.504 |  |  |  |  | 2396 | -.153 | -0.153 | regression_coefficient |  | 0.104 |  | 0.142 | .142 |  | participant and post | p. 24 ✓ “AI-assisted (vs. Human) \| .319 \| .123 \| .010 \| -.153” |  |
| est_s2e_act_main_nodisc | robustness | Table W8, col Active Est., row AI post (vs. Human) | Cross-classified mixed-effects probit model omitting Disclosure |  | -0.55 |  |  |  |  | 2396 | -.117 | -0.117 | regression_coefficient |  | 0.074 |  | 0.112 | .112 |  | participant and post | p. 61 ✓ “AI post (vs. Human) \| .271 \| .105 \| .012 \| -.117” |  |

*Why est_s2e_act_main_full is the main estimate:* Main specification reported in the text

### e_s2e_pass_main — In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Passive Engagement (Reacting), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2e_pass_main_full | main | Table 6, col Passive Est., row AI-assisted (vs. Human) | Cross-classified mixed-effects probit model |  | 0.126 |  |  |  |  | 2396 | .152 | 0.152 | regression_coefficient |  | 0.089 |  | 0.089 | .089 |  | participant and post | p. 24 ✓ “AI-assisted (vs. Human) \| .319 \| .123 \| .010 \| -.153 \| -.061 \| .104 \| .142 \| .152” | p. 24 ✓ “We also detect a marginally significant effect on passive engagement (b=.152, p=.09).” |
| est_s2e_pass_main_nodisc | robustness | Table W8, col Passive Est., row AI post (vs. Human) | Cross-classified mixed-effects probit model omitting Disclosure |  | 0.114 |  |  |  |  | 2396 | .150 | 0.15 | regression_coefficient |  | 0.063 |  | 0.018 | .018 |  | participant and post | p. 61 ✓ “AI post (vs. Human) \| .271 \| .105 \| .012 \| -.117 \| -.047 \| .074 \| .112 \| .150” |  |

*Why est_s2e_pass_main_full is the main estimate:* Main specification reported in the text

### e_s2e_perc_int — In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Perceived Engagement, for Disclosure vs No Disclosure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2e_perc_int | main | Table 6, col Perceived Est., row AI×Disclosure | Cross-classified linear mixed model |  |  |  |  |  |  | 2396 | -.097 | -0.097 | interaction |  | 0.128 |  | 0.448 | .448 |  | participant and post | p. 24 ✓ “AI×Disclosure \| -.097” |  |

*Why est_s2e_perc_int is the main estimate:* Only estimate of interaction

### e_s2e_act_int — In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Active Engagement (Commenting), for Disclosure vs No Disclosure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2e_act_int | main | Table 6, col Active Est., row AI×Disclosure | Cross-classified mixed-effects probit model |  |  |  |  |  |  | 2396 | .072 | 0.072 | interaction |  | 0.147 |  | 0.628 | .628 |  | participant and post | p. 24 ✓ “AI×Disclosure \| -.097 \| .128 \| .448 \| .072” |  |

*Why est_s2e_act_int is the main estimate:* Only estimate of interaction

### e_s2e_pass_int — In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Passive Engagement (Reacting), for Disclosure vs No Disclosure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2e_pass_int | main | Table 6, col Passive Est., row AI×Disclosure | Cross-classified mixed-effects probit model |  |  |  |  |  |  | 2396 | -.004 | -0.004 | interaction |  | 0.126 |  | 0.974 | .974 |  | participant and post | p. 24 ✓ “AI×Disclosure \| -.097 \| .128 \| .448 \| .072 \| .029 \| .147 \| .628 \| -.004” |  |

*Why est_s2e_pass_int is the main estimate:* Only estimate of interaction

### e_s2e_info — In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Informativeness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2e_info | main | Table 7, col Perceived Est., row a1 (Source→Info) | Cross-classified mediation model |  |  |  |  |  |  | 2396 | .591 | 0.591 | regression_coefficient |  | 0.092 |  | 0.001 | <.001 |  |  | p. 25 ✓ “a1 (Source→Info) \| .591” |  |

*Why est_s2e_info is the main estimate:* Path estimate corresponding to AI effect on informativeness

### e_s2e_comp — In Study 2 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Complexity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s2e_comp | main | Table 7, col Perceived Est., row a2 (Source→Complexity) | Cross-classified mediation model |  |  |  |  |  |  | 2396 | .526 | 0.526 | regression_coefficient |  | 0.129 |  | 0.001 | <.001 |  |  | p. 25 ✓ “a2 (Source→Complexity) \| .526” |  |

*Why est_s2e_comp is the main estimate:* Path estimate corresponding to AI effect on complexity

### e_s3g_shan_only — In Study 3 Post Generation, AI-only versus Human on Informativeness (Shannon entropy), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3g_shan_only | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Shannon entropy | Difference in means |  | 4.16 |  |  | 4.4 |  | 250 |  |  | mean_difference |  |  |  | 0.001 | <.001 |  |  | p. 29 ✓ “Shannon entropy \| 4.40 \| 4.41 \| 4.16 \| <.001” |  |

*Why est_s3g_shan_only is the main estimate:* Main table comparing means

### e_s3g_shan_assist — In Study 3 Post Generation, AI-assisted versus Human on Informativeness (Shannon entropy), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3g_shan_assist | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (2) AI-assisted, row Shannon entropy | Difference in means |  | 4.16 |  |  | 4.41 |  | 250 |  |  | mean_difference |  |  |  | 0.001 | <.001 |  |  | p. 29 ✓ “Shannon entropy \| 4.40 \| 4.41 \| 4.16 \| <.001 \| <.001” |  |

*Why est_s3g_shan_assist is the main estimate:* Main table comparing means

### e_s3g_shan_ai_ai — In Study 3 Post Generation, AI-only versus AI-assisted on Informativeness (Shannon entropy), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3g_shan_ai_ai | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col p-value (1) vs. (2), row Shannon entropy | Difference in means |  | 4.41 |  |  | 4.4 |  | 250 |  |  | mean_difference |  |  |  | 0.786 | .786 |  |  | p. 29 ✓ “Shannon entropy \| 4.40 \| 4.41 \| 4.16 \| <.001 \| <.001 \| .786” |  |

*Why est_s3g_shan_ai_ai is the main estimate:* Main table comparing means

### e_s3g_read_only — In Study 3 Post Generation, AI-only versus Human on Complexity (Readability score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3g_read_only | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Readability score | Difference in means |  | 50.02 |  |  | 17.55 |  | 250 |  |  | mean_difference |  |  |  | 0.001 | <.001 |  |  | p. 29 ✓ “Readability score \| 17.55 \| 20.18 \| 50.02 \| <.001” |  |

*Why est_s3g_read_only is the main estimate:* Main table comparing means

### e_s3g_read_assist — In Study 3 Post Generation, AI-assisted versus Human on Complexity (Readability score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3g_read_assist | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (2) AI-assisted, row Readability score | Difference in means |  | 50.02 |  |  | 20.18 |  | 250 |  |  | mean_difference |  |  |  | 0.001 | <.001 |  |  | p. 29 ✓ “Readability score \| 17.55 \| 20.18 \| 50.02 \| <.001 \| <.001” |  |

*Why est_s3g_read_assist is the main estimate:* Main table comparing means

### e_s3g_read_ai_ai — In Study 3 Post Generation, AI-only versus AI-assisted on Complexity (Readability score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3g_read_ai_ai | main | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col p-value (1) vs. (2), row Readability score | Difference in means |  | 20.18 |  |  | 17.55 |  | 250 |  |  | mean_difference |  |  |  | 0.155 | .155 |  |  | p. 29 ✓ “Readability score \| 17.55 \| 20.18 \| 50.02 \| <.001 \| <.001 \| .155” |  |

*Why est_s3g_read_ai_ai is the main estimate:* Main table comparing means

### e_s3g_shan_choice — In Study 3 Post Generation, Choice-AI versus Choice-Human on Informativeness (Shannon entropy), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3g_shan_choice | main | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI, row Shannon entropy | Difference in means |  | 4.27 |  |  | 4.33 |  | 250 |  |  | mean_difference |  |  |  | 0.45 | .450 |  |  | p. 29 ✓ “Shannon entropy \| 4.33 \| 4.27 \| .450” |  |

*Why est_s3g_shan_choice is the main estimate:* Main table comparing means

### e_s3g_read_choice — In Study 3 Post Generation, Choice-AI versus Choice-Human on Complexity (Readability score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3g_read_choice | main | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI, row Readability score | Difference in means |  | 46.47 |  |  | 23.71 |  | 250 |  |  | mean_difference |  |  |  | 0.001 | <.001 |  |  | p. 29 ✓ “Readability score \| 23.71 \| 46.47 \| <.001” |  |

*Why est_s3g_read_choice is the main estimate:* Main table comparing means

### e_s3e_perc_only — In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Perceived Engagement, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_perc_only | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row AI-only (vs. Human) | Cross-classified linear mixed model |  | 4.82 |  |  |  |  | 3160 | 1.428 | 1.428 | regression_coefficient |  | 0.127 |  | 0.001 | <.001 |  | respondent and post | p. 31 ✓ “AI-only (vs. Human) \| 1.428 \| 0.127 \| <.001” | p. 30 ✓ “Against a human baseline of 4.82, AI-only posts score 1.43 points higher (b= 1.428, p < .001)” |

*Why est_s3e_perc_only is the main estimate:* Main specification reported in the text

### e_s3e_perc_assist — In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Perceived Engagement, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_perc_assist | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row AI-assisted (vs. Human) | Cross-classified linear mixed model |  | 4.82 |  |  |  |  | 3160 | 1.074 | 1.074 | regression_coefficient |  | 0.128 |  | 0.001 | <.001 |  | respondent and post | p. 31 ✓ “AI-assisted (vs. Human) \| 1.074 \| 0.128 \| <.001” | p. 30 ✓ “AI-assisted posts score 1.07 points higher (b= 1.074, p < .001)” |

*Why est_s3e_perc_assist is the main estimate:* Main specification reported in the text

### e_s3e_perc_choice — In Study 3 Post Evaluation, Evaluate Choice versus Evaluate Human on Perceived Engagement, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_perc_choice | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row Choice (vs. Human) | Cross-classified linear mixed model |  | 4.82 |  |  |  |  | 3160 | 0.867 | 0.867 | regression_coefficient |  | 0.13 |  | 0.001 | <.001 |  | respondent and post | p. 31 ✓ “Choice (vs. Human) \| 0.867 \| 0.130 \| <.001” | p. 30 ✓ “Choice posts (collapsing Choice-AI and Choice-Human) score 0.87 points higher (b= 0.867, p < .001).” |

*Why est_s3e_perc_choice is the main estimate:* Main specification reported in the text

### e_s3e_pass_only — In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Passive Engagement (Reacting), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_pass_only | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row AI-only (vs. Human) | Cross-classified mixed-effects probit model |  | -0.565 |  |  |  |  | 3160 | 0.562 | 0.562 | regression_coefficient |  | 0.078 |  | 0.001 | <.001 |  | respondent and post | p. 31 ✓ “AI-only (vs. Human) \| 1.428 \| 0.127 \| <.001 \| 0.562” | p. 30 ✓ “Relative to the Human baseline, AI-only posts increase the likelihood of receiving a reaction by 21.3 percentage points (b= 0.562, p < .001)” |

*Why est_s3e_pass_only is the main estimate:* Main specification reported in the text

### e_s3e_pass_assist — In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Passive Engagement (Reacting), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_pass_assist | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row AI-assisted (vs. Human) | Cross-classified mixed-effects probit model |  | -0.565 |  |  |  |  | 3160 | 0.468 | 0.468 | regression_coefficient |  | 0.078 |  | 0.001 | <.001 |  | respondent and post | p. 31 ✓ “AI-assisted (vs. Human) \| 1.074 \| 0.128 \| <.001 \| 0.468” | p. 30 ✓ “AI-assisted posts by 17.5 percentage points (b= 0.468, p < .001)” |

*Why est_s3e_pass_assist is the main estimate:* Main specification reported in the text

### e_s3e_pass_choice — In Study 3 Post Evaluation, Evaluate Choice versus Evaluate Human on Passive Engagement (Reacting), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_pass_choice | main | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row Choice (vs. Human) | Cross-classified mixed-effects probit model |  | -0.565 |  |  |  |  | 3160 | 0.386 | 0.386 | regression_coefficient |  | 0.078 |  | 0.001 | <.001 |  | respondent and post | p. 31 ✓ “Choice (vs. Human) \| 0.867 \| 0.130 \| <.001 \| 0.386” | p. 30 ✓ “Choice posts by 14.3 percentage points (b= 0.386, p < .001).” |

*Why est_s3e_pass_choice is the main estimate:* Main specification reported in the text

### e_s3e_perc_chai — In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Choice-Human on Perceived Engagement, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_perc_chai | main | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Est., row Choice-AI (vs. Choice-Human) | Cross-classified linear mixed model |  | 4.978 |  |  |  |  | 3160 | 1.176 | 1.176 | regression_coefficient |  | 0.213 |  | 0.001 | <.001 |  | respondent and post | p. 31 ✓ “Choice-AI (vs. Choice-Human) \| 1.176 \| 0.213 \| <.001” | p. 31 ✓ “Choice-AI posts are rated 1.18 points higher than Choice-Human posts (b= 1.176, p < .001) on perceived engagement.” |

*Why est_s3e_perc_chai is the main estimate:* Main specification reported in the text

### e_s3e_pass_chai — In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Choice-Human on Passive Engagement (Reacting), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_pass_chai | main | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Passive Est., row Choice-AI (vs. Choice-Human) | Cross-classified mixed-effects probit model |  | -0.358 |  |  |  |  | 3160 | 0.398 | 0.398 | regression_coefficient |  | 0.1 |  | 0.001 | <.001 |  | respondent and post | p. 31 ✓ “Choice-AI (vs. Choice-Human) \| 1.176 \| 0.213 \| <.001 \| 0.398” | p. 31 ✓ “In terms of passive engagement, within the Choice condition, Choice-AI posts are 15.6 percentage points more likely to receive a reaction than Choice-Human posts (b= 0.398, p < .001).” |

*Why est_s3e_pass_chai is the main estimate:* Main specification reported in the text

### e_s3e_info_only — In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Informativeness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_info_only | main | Table 10, col Perceived Est., row a11: AI-only→Inform. | Cross-classified mediation model |  |  |  |  |  |  | 3160 | 1.815 | 1.815 | regression_coefficient |  | 0.106 |  | 0.001 | <.001 |  |  | p. 32 ✓ “a11: AI-only→Inform. \| 1.815” |  |

*Why est_s3e_info_only is the main estimate:* Path estimate corresponding to AI effect on informativeness

### e_s3e_info_assist — In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Informativeness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_info_assist | main | Table 10, col Perceived Est., row a12: AI-assisted→Inform. | Cross-classified mediation model |  |  |  |  |  |  | 3160 | 1.328 | 1.328 | regression_coefficient |  | 0.107 |  | 0.001 | <.001 |  |  | p. 32 ✓ “a12: AI-assisted→Inform. \| 1.328” |  |

*Why est_s3e_info_assist is the main estimate:* Path estimate corresponding to AI effect on informativeness

### e_s3e_info_chai — In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Human on Informativeness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_info_chai | main | Table 10, col Perceived Est., row a13: Ch-AI→Inform. | Cross-classified mediation model |  |  |  |  |  |  | 3160 | 1.699 | 1.699 | regression_coefficient |  | 0.124 |  | 0.001 | <.001 |  |  | p. 32 ✓ “a13: Ch-AI→Inform. \| 1.699” |  |

*Why est_s3e_info_chai is the main estimate:* Path estimate corresponding to AI effect on informativeness

### e_s3e_info_chum — In Study 3 Post Evaluation, Evaluate Choice-Human versus Evaluate Human on Informativeness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_info_chum | main | Table 10, col Perceived Est., row a14: Ch-Hum→Inform. | Cross-classified mediation model |  |  |  |  |  |  | 3160 | 0.231 | 0.231 | regression_coefficient |  | 0.144 |  | 0.055 | 0.055 |  |  | p. 32 ✓ “a14: Ch-Hum→Inform. \| 0.231” |  |

*Why est_s3e_info_chum is the main estimate:* Path estimate corresponding to self-selection effect on informativeness

### e_s3e_comp_only — In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Complexity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_comp_only | main | Table 10, col Perceived Est., row a21: AI-only→Complexity | Cross-classified mediation model |  |  |  |  |  |  | 3160 | 0.104 | 0.104 | regression_coefficient |  | 0.127 |  | 0.208 | 0.208 |  |  | p. 32 ✓ “a21: AI-only→Complexity \| 0.104” |  |

*Why est_s3e_comp_only is the main estimate:* Path estimate corresponding to AI effect on complexity

### e_s3e_comp_assist — In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Complexity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_comp_assist | main | Table 10, col Perceived Est., row a22: AI-assisted→Complexity | Cross-classified mediation model |  |  |  |  |  |  | 3160 | 0.408 | 0.408 | regression_coefficient |  | 0.124 |  | 0.001 | <.001 |  |  | p. 32 ✓ “a22: AI-assisted→Complexity \| 0.408” |  |

*Why est_s3e_comp_assist is the main estimate:* Path estimate corresponding to AI effect on complexity

### e_s3e_comp_chai — In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Human on Complexity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_comp_chai | main | Table 10, col Perceived Est., row a23: Ch-AI→Complexity | Cross-classified mediation model |  |  |  |  |  |  | 3160 | 0.023 | 0.023 | regression_coefficient |  | 0.15 |  | 0.439 | 0.439 |  |  | p. 32 ✓ “a23: Ch-AI→Complexity \| 0.023” |  |

*Why est_s3e_comp_chai is the main estimate:* Path estimate corresponding to AI effect on complexity

### e_s3e_comp_chum — In Study 3 Post Evaluation, Evaluate Choice-Human versus Evaluate Human on Complexity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_comp_chum | main | Table 10, col Perceived Est., row a24: Ch-Hum→Complexity | Cross-classified mediation model |  |  |  |  |  |  | 3160 | 0.017 | 0.017 | regression_coefficient |  | 0.173 |  | 0.461 | 0.461 |  |  | p. 32 ✓ “a24: Ch-Hum→Complexity \| 0.017” |  |

*Why est_s3e_comp_chum is the main estimate:* Path estimate corresponding to self-selection effect on complexity

### e_s3e_diag_only — In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Diagnosticity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_diag_only | main | Table W9, col Perceived Est., row a11: AI-only→Diagnost. | Cross-classified mediation model with alternative mediator |  |  |  |  |  |  | 3160 | 1.700 | 1.7 | regression_coefficient |  | 0.112 |  | 0.001 | <.001 |  |  | p. 64 ✓ “a11: AI-only→Diagnost. \| 1.700” |  |

*Why est_s3e_diag_only is the main estimate:* Path estimate corresponding to AI effect on diagnosticity

### e_s3e_diag_assist — In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Diagnosticity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_diag_assist | main | Table W9, col Perceived Est., row a12: AI-assisted→Diagnost. | Cross-classified mediation model with alternative mediator |  |  |  |  |  |  | 3160 | 1.207 | 1.207 | regression_coefficient |  | 0.112 |  | 0.001 | <.001 |  |  | p. 64 ✓ “a12: AI-assisted→Diagnost. \| 1.207” |  |

*Why est_s3e_diag_assist is the main estimate:* Path estimate corresponding to AI effect on diagnosticity

### e_s3e_diag_chai — In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Human on Diagnosticity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_diag_chai | main | Table W9, col Perceived Est., row a13: Ch-AI→Diagnost. | Cross-classified mediation model with alternative mediator |  |  |  |  |  |  | 3160 | 1.665 | 1.665 | regression_coefficient |  | 0.13 |  | 0.001 | <.001 |  |  | p. 64 ✓ “a13: Ch-AI→Diagnost. \| 1.665” |  |

*Why est_s3e_diag_chai is the main estimate:* Path estimate corresponding to AI effect on diagnosticity

### e_s3e_diag_chum — In Study 3 Post Evaluation, Evaluate Choice-Human versus Evaluate Human on Diagnosticity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_diag_chum | main | Table W9, col Perceived Est., row a14: Ch-Hum→Diagnost. | Cross-classified mediation model with alternative mediator |  |  |  |  |  |  | 3160 | 0.147 | 0.147 | regression_coefficient |  | 0.151 |  | 0.164 | 0.164 |  |  | p. 64 ✓ “a14: Ch-Hum→Diagnost. \| 0.147” |  |

*Why est_s3e_diag_chum is the main estimate:* Path estimate corresponding to self-selection effect on diagnosticity

### e_s3e_perc_only_int — In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Perceived Engagement, for by Perceived AI Detection Score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_perc_only_int | main | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Lim-AI×Moderator | Cross-classified linear mixed model with moderator |  |  |  |  |  |  | 3160 | -0.208 | -0.208 | interaction |  | 0.037 |  | 0.001 | <.001 |  | respondent and post | p. 66 ✓ “Lim-AI×Moderator \| -0.208” |  |

*Why est_s3e_perc_only_int is the main estimate:* Only estimate of interaction

### e_s3e_perc_assist_int — In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Perceived Engagement, for by Perceived AI Detection Score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_perc_assist_int | main | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Iter-AI×Moderator | Cross-classified linear mixed model with moderator |  |  |  |  |  |  | 3160 | -0.236 | -0.236 | interaction |  | 0.035 |  | 0.001 | <.001 |  | respondent and post | p. 66 ✓ “Iter-AI×Moderator \| -0.236” |  |

*Why est_s3e_perc_assist_int is the main estimate:* Only estimate of interaction

### e_s3e_perc_choice_int — In Study 3 Post Evaluation, Evaluate Choice versus Evaluate Human on Perceived Engagement, for by Perceived AI Detection Score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_perc_choice_int | main | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Choice×Moderator | Cross-classified linear mixed model with moderator |  |  |  |  |  |  | 3160 | -0.082 | -0.082 | interaction |  | 0.031 |  | 0.008 | 0.008 |  | respondent and post | p. 66 ✓ “Choice×Moderator \| -0.082” |  |

*Why est_s3e_perc_choice_int is the main estimate:* Only estimate of interaction

### e_s3e_pass_only_int — In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Passive Engagement (Reacting), for by Perceived AI Detection Score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_pass_only_int | main | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Lim-AI×Moderator | Cross-classified mixed-effects probit model with moderator |  |  |  |  |  |  | 3160 | -0.123 | -0.123 | interaction |  | 0.036 |  | 0.001 | <.001 |  | respondent and post | p. 66 ✓ “Lim-AI×Moderator \| -0.208 \| 0.037 \| <.001 \| -0.123” |  |

*Why est_s3e_pass_only_int is the main estimate:* Only estimate of interaction

### e_s3e_pass_assist_int — In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Passive Engagement (Reacting), for by Perceived AI Detection Score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_pass_assist_int | main | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Iter-AI×Moderator | Cross-classified mixed-effects probit model with moderator |  |  |  |  |  |  | 3160 | -0.169 | -0.169 | interaction |  | 0.035 |  | 0.001 | <.001 |  | respondent and post | p. 66 ✓ “Iter-AI×Moderator \| -0.236 \| 0.035 \| <.001 \| -0.169” |  |

*Why est_s3e_pass_assist_int is the main estimate:* Only estimate of interaction

### e_s3e_pass_choice_int — In Study 3 Post Evaluation, Evaluate Choice versus Evaluate Human on Passive Engagement (Reacting), for by Perceived AI Detection Score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_pass_choice_int | main | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Choice×Moderator | Cross-classified mixed-effects probit model with moderator |  |  |  |  |  |  | 3160 | -0.015 | -0.015 | interaction |  | 0.03 |  | 0.604 | 0.604 |  | respondent and post | p. 66 ✓ “Choice×Moderator \| -0.082 \| 0.031 \| 0.008 \| -0.015” |  |

*Why est_s3e_pass_choice_int is the main estimate:* Only estimate of interaction

### e_s3e_perc_chai_int — In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Choice-Human on Perceived Engagement, for by Perceived AI Detection Score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_perc_chai_int | main | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Eng. b, row Choice-AI×Moderator | Cross-classified linear mixed model with moderator |  |  |  |  |  |  | 3160 | -0.178 | -0.178 | interaction |  | 0.056 |  | 0.002 | 0.002 |  | respondent and post | p. 66 ✓ “Choice-AI×Moderator \| -0.178” |  |

*Why est_s3e_perc_chai_int is the main estimate:* Only estimate of interaction

### e_s3e_pass_chai_int — In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Choice-Human on Passive Engagement (Reacting), for by Perceived AI Detection Score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_pass_chai_int | main | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Passive Eng. (React) b, row Choice-AI×Moderator | Cross-classified mixed-effects probit model with moderator |  |  |  |  |  |  | 3160 | -0.006 | -0.006 | interaction |  | 0.035 |  | 0.872 | 0.872 |  | respondent and post | p. 66 ✓ “Choice-AI×Moderator \| -0.178 \| 0.056 \| 0.002 \| -0.006” |  |

*Why est_s3e_pass_chai_int is the main estimate:* Only estimate of interaction

### e_s3e_aid_only — In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Human on Perceived AI Detection Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_aid_only | main | text | Mean comparison in text |  | 3.92 |  |  | 7.38 |  | 3160 |  |  | mean_difference |  |  |  | 0.001 | < .001 |  |  | p. 35 ✓ “Posts in AI-only condition (7.38) and those in the AI-assisted condition (7.17) are rated significantly higher on perceived AI involvement than those in the Human condition (3.92; both p < .001).” |  |

*Why est_s3e_aid_only is the main estimate:* Only estimate of this estimand

### e_s3e_aid_assist — In Study 3 Post Evaluation, Evaluate AI-assisted versus Evaluate Human on Perceived AI Detection Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_aid_assist | main | text | Mean comparison in text |  | 3.92 |  |  | 7.17 |  | 3160 |  |  | mean_difference |  |  |  | 0.001 | < .001 |  |  | p. 35 ✓ “Posts in AI-only condition (7.38) and those in the AI-assisted condition (7.17) are rated significantly higher on perceived AI involvement than those in the Human condition (3.92; both p < .001).” |  |

*Why est_s3e_aid_assist is the main estimate:* Only estimate of this estimand

### e_s3e_aid_chum — In Study 3 Post Evaluation, Evaluate Choice-Human versus Evaluate Human on Perceived AI Detection Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_aid_chum | main | text | Mean comparison in text |  | 3.92 |  |  | 4.02 |  | 3160 |  |  | mean_difference |  |  |  | 0.69 | p=.69 |  |  | p. 35 ✓ “Posts in the Choice-Human condition (4.02) are indistinguishable from the Human baseline (p=.69)” |  |

*Why est_s3e_aid_chum is the main estimate:* Only estimate of this estimand

### e_s3e_aid_chai — In Study 3 Post Evaluation, Evaluate Choice-AI versus Evaluate Human on Perceived AI Detection Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_aid_chai | main | text | Mean comparison in text |  | 3.92 |  |  | 6.71 |  | 3160 |  |  | mean_difference |  |  |  | 0.0001 | < .0001 |  |  | p. 35 ✓ “while those in the Choice-AI condition (6.71) are rated as more AI-generated than Human posts (p < .0001)” |  |

*Why est_s3e_aid_chai is the main estimate:* Only estimate of this estimand

### e_s3e_aid_chai_vs_only — In Study 3 Post Evaluation, Evaluate AI-only versus Evaluate Choice-AI on Perceived AI Detection Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_s3e_aid_chai_vs_only | main | text | Mean comparison in text |  | 7.38 |  |  | 6.71 |  | 3160 |  |  | mean_difference |  |  |  | 0.001 | p=.001 |  |  | p. 35 ✓ “though somewhat less so than assigned AI posts (AI-only 35 Electronic copy available” |  |

*Why est_s3e_aid_chai_vs_only is the main estimate:* Only estimate of this estimand

### Effect estimates in the exhibits that belong to no estimand

- Table 7, Row: Indirect Effects (Informativeness), Col: Perceived Est., Active Est., Passive Est.: Specific indirect effect of AI on engagement via informativeness
- Table 7, Row: Indirect Effects (Complexity), Col: Perceived Est., Active Est., Passive Est.: Specific indirect effect of AI on engagement via complexity
- Table 7, Row: Total Indirect, Col: Perceived Est., Active Est., Passive Est.: Total indirect effect of AI on engagement
- Table 7, Row: c' (Source→DV), Col: Perceived Est., Active Est., Passive Est.: Direct effect of AI on engagement
- Table 7, Row: b1 (Info→DV), Col: Perceived Est., Active Est., Passive Est.: Association between informativeness and engagement
- Table 7, Row: b2 (Complexity→DV), Col: Perceived Est., Active Est., Passive Est.: Association between complexity and engagement
- Table 10, Row: Specific Indirect Effects (vs. Human), Col: Perceived Est., Passive Est.: Specific indirect effect of AI vs Human on engagement via mediators
- Table 10, Row: Total Indirect Effects (vs. Human), Col: Perceived Est., Passive Est.: Total indirect effect of AI vs Human on engagement
- Table 10, Row: ∆ (Ch-AI−Ch-Hum), Col: Perceived Est., Passive Est.: Difference in total indirect effects between Choice-AI and Choice-Human
- Table 10, Row: b1: Inform.→DV, Col: Perceived Est., Passive Est.: Association between informativeness and engagement
- Table 10, Row: b2: Complexity→DV, Col: Perceived Est., Passive Est.: Association between complexity and engagement
- Table W9, Row: Specific Indirect Effects, Total Indirect Effects, Ch-AI vs. Ch-Hum Contrast, b1, b2: Indirect effects and path coefficients via diagnosticity

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| identification_strategy | "random_assignment" (p. 11 ✓) |
| experimental_design | "across_person" (p. 11 ✓) |
| unit_of_analysis | "individual" (p. 11 ✓) |
| data_source | ["experimental_data"] (p. 1 ✓) |
| period_start_year | 2023 (p. 11 ✓) |
| period_start_month | 5 |
| period_end_year | 2023 (p. 11 ✓) |
| period_end_month | 7 |
| sample_size | 452 (p. 12 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| incentivized | "no" (p. 11 ✓) |
| focus_topic | "other" [proposed: user engagement] (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper conducts one field experiment (Study 1) and two online experiments (Studies 2 and 3). Study 2 and 3 involve a post-generation phase and a separate post-evaluation phase by different participants." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "writing weekly discussion posts" |
| task_label | "writing" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | "Writing forum posts in an authentic MBA online course on Yellowdig." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "learners enrolled in the online degree programs offered by a large public university" (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["US"] (p. 11 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Write posts with human inputs only" (p. 12 ✓) |
| arm_notes | "Sample size for specific arm not provided for the overall sample, only for survey respondents." |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-only" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "learners enrolled in the online degree programs offered by a large public university" (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["US"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Use GenAI tools to craft posts without specific guidance on AI use" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GenAI tools" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-assisted" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "learners enrolled in the online degree programs offered by a large public university" (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["US"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Interact actively with AI by refining prompts and editing outputs before posting" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GenAI tools" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "drafting a discussion post on data storytelling" |
| task_label | "writing" (p. 18 ✓) |
| soc_major_group | "not_applicable" (p. 19 ✓) |
| task_structure | "open_ended" (p. 18 ✓) |
| task_embodiment | "remote" (p. 19 ✓) |
| task_notes | "Generating posts in an online experiment." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 19 ✓) |
| sample_population | "participants in the U.S. using the Prolific platform" (p. 19 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 19 ✓) |
| sample_expertise | "novice" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 19 ✓) |
| countries | ["US"] (p. 19 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Write post with human inputs only without AI interface" (p. 19 ✓) |
| arm_notes | "Total N is 178 but per arm N is not specified explicitly." |
| ai_model | null |
| ai_role | "none" (p. 19 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI-only" |
| is_baseline | false |
| control_type | null (p. 19 ✓) |
| sample_population | "participants in the U.S. using the Prolific platform" (p. 19 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 19 ✓) |
| sample_expertise | "novice" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 19 ✓) |
| countries | ["US"] (p. 19 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Use AI to generate post with exactly one additional prompt allowed" (p. 19 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini-2024-07-18" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 19 ✓) |
| is_agentic | false (p. 19 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "AI-assisted" |
| is_baseline | false |
| control_type | null (p. 19 ✓) |
| sample_population | "participants in the U.S. using the Prolific platform" (p. 19 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 19 ✓) |
| sample_expertise | "novice" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 19 ✓) |
| countries | ["US"] (p. 19 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Use AI to generate post with up to ten prompts allowed" (p. 19 ✓) |
| arm_notes | null |
| ai_model | "gpt-4o-mini-2024-07-18" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 19 ✓) |
| is_agentic | false (p. 19 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "evaluating forum posts" |
| task_label | "evaluation_selection" (p. 17 ✓) |
| soc_major_group | "not_applicable" (p. 17 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 20 ✓) |
| task_notes | "Evaluating the posts generated in the previous task." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Evaluate Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 20 ✓) |
| sample_population | "respondents" (p. 20 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 20 ✓) |
| sample_expertise | "novice" (p. 20 ✓) |
| sample_representativeness | "non_representative_sample" (p. 20 ✓) |
| countries | ["online, unspecified"] (p. 20 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Evaluate human-written posts" (p. 20 ✓) |
| arm_notes | "All evaluators rated posts from all conditions (within-person design for the evaluation)." |
| ai_model | null |
| ai_role | "none" (p. 22 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Evaluate AI-assisted" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "respondents" (p. 20 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 20 ✓) |
| sample_expertise | "novice" (p. 20 ✓) |
| sample_representativeness | "non_representative_sample" (p. 20 ✓) |
| countries | ["online, unspecified"] (p. 20 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Evaluate AI-assisted posts" (p. 20 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 17 ✓) |
| is_agentic | null |
| ai_measure | null |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "drafting a discussion post on digital marketing" |
| task_label | "writing" (p. 27 ✓) |
| soc_major_group | "not_applicable" (p. 27 ✓) |
| task_structure | "open_ended" (p. 27 ✓) |
| task_embodiment | "remote" (p. 27 ✓) |
| task_notes | "Drafting posts, now with enforced prompt usages and a Choice condition." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 27 ✓) |
| sample_population | "participants" (p. 27 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 64 (p. 28 ✓) |
| arm_description | "Write post with human inputs only without AI option" (p. 27 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 27 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "AI-only" |
| is_baseline | false |
| control_type | null (p. 27 ✓) |
| sample_population | "participants" (p. 27 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 65 (p. 28 ✓) |
| arm_description | "Use AI to generate post with exactly one prompt enforced" (p. 27 ✓) |
| arm_notes | null |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 27 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 27 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "AI-assisted" |
| is_baseline | false |
| control_type | null (p. 27 ✓) |
| sample_population | "participants" (p. 27 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 63 (p. 28 ✓) |
| arm_description | "Use AI to generate post with exactly three prompts enforced" (p. 27 ✓) |
| arm_notes | null |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 27 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 27 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Choice" |
| is_baseline | false |
| control_type | null (p. 27 ✓) |
| sample_population | "participants" (p. 27 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 58 (p. 28 ✓) |
| arm_description | "Choose whether to use AI or write manually" (p. 27 ✓) |
| arm_notes | "Total N for choice condition. Includes both AI and Human choices." |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 27 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "adoption" (p. 27 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Choice-Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 28 ✓) |
| sample_population | "participants" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 23 (p. 28 ✓) |
| arm_description | "Chose to write manually in the Choice condition" (p. 28 ✓) |
| arm_notes | "Subset of choice condition." |
| ai_model | null |
| ai_role | "none" (p. 28 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Choice-AI" |
| is_baseline | false |
| control_type | null (p. 28 ✓) |
| sample_population | "participants" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✓) |
| sample_expertise | "novice" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["online, unspecified"] (p. 28 ✓) |
| n_arm | 35 (p. 28 ✓) |
| arm_description | "Chose to use AI in the Choice condition" (p. 28 ✓) |
| arm_notes | "Subset of choice condition." |
| ai_model | "gpt-5-mini-2025-08-07" (p. 57 ✓) |
| ai_role | "open_ended_assistance" (p. 28 ✗) |
| is_agentic | false (p. 28 ✗) |
| ai_measure | "adoption" (p. 28 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "evaluating forum posts on digital marketing" |
| task_label | "evaluation_selection" (p. 28 ✗) |
| soc_major_group | "not_applicable" (p. 28 ✗) |
| task_structure | "open_ended" (p. 28 ✗) |
| task_embodiment | "remote" (p. 28 ✗) |
| task_notes | "Evaluating the posts generated in the previous task." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Evaluate Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 28 ✓) |
| sample_population | "evaluators" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✗) |
| sample_expertise | "novice" (p. 28 ✗) |
| sample_representativeness | "non_representative_sample" (p. 28 ✗) |
| countries | ["online, unspecified"] (p. 28 ✗) |
| n_arm | null (p. 28 ✓) |
| arm_description | "Evaluate human-written posts" (p. 28 ✓) |
| arm_notes | "All evaluators rated posts from all conditions (within-person design)." |
| ai_model | null |
| ai_role | "none" (p. 28 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "Evaluate AI-only" |
| is_baseline | false |
| control_type | null (p. 28 ✓) |
| sample_population | "evaluators" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✗) |
| sample_expertise | "novice" (p. 28 ✗) |
| sample_representativeness | "non_representative_sample" (p. 28 ✗) |
| countries | ["online, unspecified"] (p. 28 ✗) |
| n_arm | null (p. 28 ✓) |
| arm_description | "Evaluate AI-only posts" (p. 28 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 28 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "Evaluate AI-assisted" |
| is_baseline | false |
| control_type | null (p. 28 ✓) |
| sample_population | "evaluators" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✗) |
| sample_expertise | "novice" (p. 28 ✗) |
| sample_representativeness | "non_representative_sample" (p. 28 ✗) |
| countries | ["online, unspecified"] (p. 28 ✗) |
| n_arm | null (p. 28 ✓) |
| arm_description | "Evaluate AI-assisted posts" (p. 28 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 28 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "Evaluate Choice" |
| is_baseline | false |
| control_type | null (p. 28 ✓) |
| sample_population | "evaluators" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✗) |
| sample_expertise | "novice" (p. 28 ✗) |
| sample_representativeness | "non_representative_sample" (p. 28 ✗) |
| countries | ["online, unspecified"] (p. 28 ✗) |
| n_arm | null (p. 28 ✓) |
| arm_description | "Evaluate posts from the Choice condition" (p. 28 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 28 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Evaluate Choice-Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 28 ✗) |
| sample_population | "evaluators" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✗) |
| sample_expertise | "novice" (p. 28 ✗) |
| sample_representativeness | "non_representative_sample" (p. 28 ✗) |
| countries | ["online, unspecified"] (p. 28 ✗) |
| n_arm | null (p. 28 ✗) |
| arm_description | "Evaluate posts written by participants who chose to write manually" (p. 28 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 30 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "Evaluate Choice-AI" |
| is_baseline | false |
| control_type | null (p. 28 ✗) |
| sample_population | "evaluators" (p. 28 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 28 ✗) |
| sample_expertise | "novice" (p. 28 ✗) |
| sample_representativeness | "non_representative_sample" (p. 28 ✗) |
| countries | ["online, unspecified"] (p. 28 ✗) |
| n_arm | null (p. 28 ✗) |
| arm_description | "Evaluate posts written by participants who chose to use AI" (p. 28 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 30 ✓) |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

5 task(s), 20 arm(s), 131 result row(s) (43 reference-arm rows, 120 marked main). Quotes found: 437/476.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Active Engagement (Commenting) | full sample |  | reference | ✓ |  | 0.742 |  |  |  |  | Table 3, col (a) Active (i.e., Commenting), row AI-only |
| T1 | T1 | C | Active Engagement (Commenting) | full sample |  | main | ✓ |  |  |  | -.063 | 0.037 | 0.085 | Table 3, col (a) Active (i.e., Commenting), row AI-only |
| T1 | T1 | C | Active Engagement (Commenting) | full sample |  | robustness |  |  |  |  | -.31 | 0.18 | 0.09 | Table W5, col (a) Comment, row AI-only |
| T1 | T2 | C | Active Engagement (Commenting) | full sample |  | main | ✓ |  |  |  | -.055 | 0.036 | 0.125 | Table 3, col (a) Active (i.e., Commenting), row AI-assisted |
| T1 | T2 | C | Active Engagement (Commenting) | full sample |  | robustness |  |  |  |  | -.27 | 0.18 | 0.13 | Table W5, col (a) Comment, row AI-assisted |
| T1 | C |  | Passive Engagement (Reacting) | full sample |  | reference | ✓ |  | 0.223 |  |  |  |  | Table 3, col (b) Passive (i.e., Reacting), row AI-only |
| T1 | T1 | C | Passive Engagement (Reacting) | full sample |  | main | ✓ |  |  |  | -.018 | 0.028 | 0.525 | Table 3, col (b) Passive (i.e., Reacting), row AI-only |
| T1 | T1 | C | Passive Engagement (Reacting) | full sample |  | robustness |  |  |  |  | -.11 | 0.17 | 0.52 | Table W5, col (c) Reaction, row AI-only |
| T1 | T2 | C | Passive Engagement (Reacting) | full sample |  | main | ✓ |  |  |  | 0.074 | 0.032 | 0.023 | Table 3, col (b) Passive (i.e., Reacting), row AI-assisted |
| T1 | T2 | C | Passive Engagement (Reacting) | full sample |  | robustness |  |  |  |  | .38 | 0.17 | 0.02 | Table W5, col (c) Reaction, row AI-assisted |
| T1 | C |  | Active Engagement (Commenting) | Excluding Learners in the Human Condition that Mentioned AI |  | reference | ✓ |  | 0.74 |  |  |  |  | Table W3, col (a) Comment, row AI-only |
| T1 | T1 | C | Active Engagement (Commenting) | Excluding Learners in the Human Condition that Mentioned AI |  | main | ✓ |  |  |  | -.06 | 0.03 | 0.04 | Table W3, col (a) Comment, row AI-only |
| T1 | T2 | C | Active Engagement (Commenting) | Excluding Learners in the Human Condition that Mentioned AI |  | main | ✓ |  |  |  | -.06 | 0.03 | 0.07 | Table W3, col (a) Comment, row AI-assisted |
| T1 | C |  | Passive Engagement (Reacting) | Excluding Learners in the Human Condition that Mentioned AI |  | reference | ✓ |  | 0.22 |  |  |  |  | Table W3, col (c) Reaction, row AI-only |
| T1 | T1 | C | Passive Engagement (Reacting) | Excluding Learners in the Human Condition that Mentioned AI |  | main | ✓ |  |  |  | -.01 | 0.03 | 0.69 | Table W3, col (c) Reaction, row AI-only |
| T1 | T2 | C | Passive Engagement (Reacting) | Excluding Learners in the Human Condition that Mentioned AI |  | main | ✓ |  |  |  | .08 | 0.03 | 0.01 | Table W3, col (c) Reaction, row AI-assisted |
| T1 | C |  | Number of Comments | full sample |  | reference | ✓ |  | 10.82 |  |  |  |  | Table W4, col (b) No. of Comments, row AI-only |
| T1 | T1 | C | Number of Comments | full sample |  | main | ✓ |  |  |  | -3.39 | 1.02 | 0.0 | Table W4, col (b) No. of Comments, row AI-only |
| T1 | T1 | C | Number of Comments | full sample |  | robustness |  |  |  |  | -.39 | 0.15 | 0.01 | Table W5, col (b) No. of Comments, row AI-only |
| T1 | T2 | C | Number of Comments | full sample |  | main | ✓ |  |  |  | -3.47 | 1.02 | 0.0 | Table W4, col (b) No. of Comments, row AI-assisted |
| T1 | T2 | C | Number of Comments | full sample |  | robustness |  |  |  |  | -.39 | 0.15 | 0.01 | Table W5, col (b) No. of Comments, row AI-assisted |
| T1 | C |  | Number of Reactions | full sample |  | reference | ✓ |  | 0.32 |  |  |  |  | Table W4, col (d) No. of Reactions, row AI-only |
| T1 | T1 | C | Number of Reactions | full sample |  | main | ✓ |  |  |  | .04 | 0.06 | 0.45 | Table W4, col (d) No. of Reactions, row AI-only |
| T1 | T1 | C | Number of Reactions | full sample |  | robustness |  |  |  |  | .13 | 0.16 | 0.42 | Table W5, col (d) No. of Reactions, row AI-only |
| T1 | T2 | C | Number of Reactions | full sample |  | main | ✓ |  |  |  | .16 | 0.06 | 0.01 | Table W4, col (d) No. of Reactions, row AI-assisted |
| T1 | T2 | C | Number of Reactions | full sample |  | robustness |  |  |  |  | .41 | 0.16 | 0.01 | Table W5, col (d) No. of Reactions, row AI-assisted |
| T1 | C |  | Number of Comments | Excluding Learners in the Human Condition that Mentioned AI |  | reference | ✓ |  | 10.77 |  |  |  |  | Table W3, col (b) No. of Comments, row AI-only |
| T1 | T1 | C | Number of Comments | Excluding Learners in the Human Condition that Mentioned AI |  | main | ✓ |  |  |  | -3.34 | 1.02 | 0.0 | Table W3, col (b) No. of Comments, row AI-only |
| T1 | T2 | C | Number of Comments | Excluding Learners in the Human Condition that Mentioned AI |  | main | ✓ |  |  |  | -3.42 | 1.02 | 0.0 | Table W3, col (b) No. of Comments, row AI-assisted |
| T1 | C |  | Number of Reactions | Excluding Learners in the Human Condition that Mentioned AI |  | reference | ✓ |  | 0.31 |  |  |  |  | Table W3, col (d) No. of Reactions, row AI-only |
| T1 | T1 | C | Number of Reactions | Excluding Learners in the Human Condition that Mentioned AI |  | main | ✓ |  |  |  | .05 | 0.06 | 0.35 | Table W3, col (d) No. of Reactions, row AI-only |
| T1 | T2 | C | Number of Reactions | Excluding Learners in the Human Condition that Mentioned AI |  | main | ✓ |  |  |  | .17 | 0.06 | 0.0 | Table W3, col (d) No. of Reactions, row AI-assisted |
| T1 | C |  | Informativeness (Shannon entropy) | full sample |  | reference | ✓ |  | 4.06 |  |  |  |  | Table 4, row Shannon entropy |
| T1 | T1 | C | Informativeness (Shannon entropy) | full sample |  | main | ✓ |  | 4.25 |  |  |  | 0.0 | Table 4, row Shannon entropy |
| T1 | T2 | C | Informativeness (Shannon entropy) | full sample |  | main | ✓ |  | 4.33 |  |  |  | 0.0 | Table 4, row Shannon entropy |
| T1 | T2 |  | Informativeness (Shannon entropy) | full sample |  | reference | ✓ |  | 4.33 |  |  |  |  | Table 4, row Shannon entropy |
| T1 | T1 | T2 | Informativeness (Shannon entropy) | full sample |  | main | ✓ |  | 4.25 |  |  |  | 0.01 | Table 4, row Shannon entropy |
| T1 | C |  | Complexity (Readability score) | full sample |  | reference | ✓ |  | 43.08 |  |  |  |  | Table 4, row Readability score |
| T1 | T1 | C | Complexity (Readability score) | full sample |  | main | ✓ |  | 32.86 |  |  |  | 0.0 | Table 4, row Readability score |
| T1 | T2 | C | Complexity (Readability score) | full sample |  | main | ✓ |  | 35.46 |  |  |  | 0.0 | Table 4, row Readability score |
| T1 | T2 |  | Complexity (Readability score) | full sample |  | reference | ✓ |  | 35.46 |  |  |  |  | Table 4, row Readability score |
| T1 | T1 | T2 | Complexity (Readability score) | full sample |  | main | ✓ |  | 32.86 |  |  |  | 0.05 | Table 4, row Readability score |
| T2 | C2 |  | Informativeness (Shannon entropy) | full sample |  | reference | ✓ |  | 4.25 |  |  |  |  | Table 5, row Shannon entropy |
| T2 | T3 | C2 | Informativeness (Shannon entropy) | full sample |  | main | ✓ |  | 4.41 |  |  |  | <0.001 | Table 5, row Shannon entropy |
| T2 | T4 | C2 | Informativeness (Shannon entropy) | full sample |  | main | ✓ |  | 4.39 |  |  |  | <0.001 | Table 5, row Shannon entropy |
| T2 | T4 |  | Informativeness (Shannon entropy) | full sample |  | reference | ✓ |  | 4.39 |  |  |  |  | Table 5, row Shannon entropy |
| T2 | T3 | T4 | Informativeness (Shannon entropy) | full sample |  | main | ✓ |  | 4.41 |  |  |  | 0.65 | Table 5, row Shannon entropy |
| T2 | C2 |  | Complexity (Readability score) | full sample |  | reference | ✓ |  | 43.34 |  |  |  |  | Table 5, row Readability score |
| T2 | T3 | C2 | Complexity (Readability score) | full sample |  | main | ✓ |  | 24.59 |  |  |  | <0.001 | Table 5, row Readability score |
| T2 | T4 | C2 | Complexity (Readability score) | full sample |  | main | ✓ |  | 24.92 |  |  |  | <0.001 | Table 5, row Readability score |
| T2 | T4 |  | Complexity (Readability score) | full sample |  | reference | ✓ |  | 24.92 |  |  |  |  | Table 5, row Readability score |
| T2 | T3 | T4 | Complexity (Readability score) | full sample |  | main | ✓ |  | 24.59 |  |  |  | 0.86 | Table 5, row Readability score |
| T3 | C3 |  | Perceived Engagement | full sample |  | reference | ✓ |  | 5.783 |  |  |  |  | Table 6, col Perceived Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Perceived Engagement | full sample |  | main | ✓ |  |  |  | .319 | 0.123 | 0.01 | Table 6, col Perceived Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Perceived Engagement | full sample |  | robustness |  |  |  |  | .271 | 0.105 | 0.012 | Table W8, col Perceived Est., row AI post (vs. Human) |
| T3 | C3 |  | Active Engagement (Commenting) | full sample |  | reference | ✓ |  | -0.504 |  |  |  |  | Table 6, col Active Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Active Engagement (Commenting) | full sample |  | main | ✓ |  |  |  | -.153 | 0.104 | 0.142 | Table 6, col Active Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Active Engagement (Commenting) | full sample |  | robustness |  |  |  |  | -.117 | 0.074 | 0.112 | Table W8, col Active Est., row AI post (vs. Human) |
| T3 | C3 |  | Passive Engagement (Reacting) | full sample |  | reference | ✓ |  | 0.126 |  |  |  |  | Table 6, col Passive Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Passive Engagement (Reacting) | full sample |  | main | ✓ |  |  |  | .152 | 0.089 | 0.089 | Table 6, col Passive Est., row AI-assisted (vs. Human) |
| T3 | T5 | C3 | Passive Engagement (Reacting) | full sample |  | robustness |  |  |  |  | .150 | 0.063 | 0.018 | Table W8, col Passive Est., row AI post (vs. Human) |
| T3 | C3 |  | Perceived Engagement | Disclosure vs No Disclosure |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Perceived Est., row AI×Disclosure |
| T3 | T5 | C3 | Perceived Engagement | Disclosure vs No Disclosure |  | main | ✓ |  |  |  | -.097 | 0.128 | 0.448 | Table 6, col Perceived Est., row AI×Disclosure |
| T3 | C3 |  | Active Engagement (Commenting) | Disclosure vs No Disclosure |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Active Est., row AI×Disclosure |
| T3 | T5 | C3 | Active Engagement (Commenting) | Disclosure vs No Disclosure |  | main | ✓ |  |  |  | .072 | 0.147 | 0.628 | Table 6, col Active Est., row AI×Disclosure |
| T3 | C3 |  | Passive Engagement (Reacting) | Disclosure vs No Disclosure |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Passive Est., row AI×Disclosure |
| T3 | T5 | C3 | Passive Engagement (Reacting) | Disclosure vs No Disclosure |  | main | ✓ |  |  |  | -.004 | 0.126 | 0.974 | Table 6, col Passive Est., row AI×Disclosure |
| T3 | C3 |  | Informativeness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Perceived Est., row a1 (Source→Info) |
| T3 | T5 | C3 | Informativeness | full sample |  | main | ✓ |  |  |  | .591 | 0.092 | <.001 | Table 7, col Perceived Est., row a1 (Source→Info) |
| T3 | C3 |  | Complexity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Perceived Est., row a2 (Source→Complexity) |
| T3 | T5 | C3 | Complexity | full sample |  | main | ✓ |  |  |  | .526 | 0.129 | <.001 | Table 7, col Perceived Est., row a2 (Source→Complexity) |
| T4 | C4 |  | Informativeness (Shannon entropy) | full sample |  | reference | ✓ |  | 4.16 |  |  |  |  | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Shannon entropy |
| T4 | T6 | C4 | Informativeness (Shannon entropy) | full sample |  | main | ✓ |  | 4.4 |  |  |  | <.001 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Shannon entropy |
| T4 | T7 | C4 | Informativeness (Shannon entropy) | full sample |  | main | ✓ |  | 4.41 |  |  |  | <.001 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (2) AI-assisted, row Shannon entropy |
| T4 | T7 |  | Informativeness (Shannon entropy) | full sample |  | reference | ✓ |  | 4.41 |  |  |  |  | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col p-value (1) vs. (2), row Shannon entropy |
| T4 | T6 | T7 | Informativeness (Shannon entropy) | full sample |  | main | ✓ |  | 4.4 |  |  |  | 0.786 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col p-value (1) vs. (2), row Shannon entropy |
| T4 | C4 |  | Complexity (Readability score) | full sample |  | reference | ✓ |  | 50.02 |  |  |  |  | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Readability score |
| T4 | T6 | C4 | Complexity (Readability score) | full sample |  | main | ✓ |  | 17.55 |  |  |  | <.001 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (1) AI-only, row Readability score |
| T4 | T7 | C4 | Complexity (Readability score) | full sample |  | main | ✓ |  | 20.18 |  |  |  | <.001 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col (2) AI-assisted, row Readability score |
| T4 | T7 |  | Complexity (Readability score) | full sample |  | reference | ✓ |  | 20.18 |  |  |  |  | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col p-value (1) vs. (2), row Readability score |
| T4 | T6 | T7 | Complexity (Readability score) | full sample |  | main | ✓ |  | 17.55 |  |  |  | 0.155 | Table 8, panel Panel A: AI-only , AI-assisted, and Human Conditions, col p-value (1) vs. (2), row Readability score |
| T4 | C5 |  | Informativeness (Shannon entropy) | full sample |  | reference | ✓ |  | 4.27 |  |  |  |  | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI, row Shannon entropy |
| T4 | T9 | C5 | Informativeness (Shannon entropy) | full sample |  | main | ✓ |  | 4.33 |  |  |  | 0.45 | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI, row Shannon entropy |
| T4 | C5 |  | Complexity (Readability score) | full sample |  | reference | ✓ |  | 46.47 |  |  |  |  | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI, row Readability score |
| T4 | T9 | C5 | Complexity (Readability score) | full sample |  | main | ✓ |  | 23.71 |  |  |  | <.001 | Table 8, panel Panel B: Choice Conditions, col (1) Choice-AI, row Readability score |
| T5 | C6 |  | Perceived Engagement | full sample |  | reference | ✓ |  | 4.82 |  |  |  |  | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row AI-only (vs. Human) |
| T5 | T10 | C6 | Perceived Engagement | full sample |  | main | ✓ |  |  |  | 1.428 | 0.127 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row AI-only (vs. Human) |
| T5 | T11 | C6 | Perceived Engagement | full sample |  | main | ✓ |  |  |  | 1.074 | 0.128 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row AI-assisted (vs. Human) |
| T5 | T12 | C6 | Perceived Engagement | full sample |  | main | ✓ |  |  |  | 0.867 | 0.13 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Perceived Est., row Choice (vs. Human) |
| T5 | C6 |  | Passive Engagement (Reacting) | full sample |  | reference | ✓ |  | -0.565 |  |  |  |  | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row AI-only (vs. Human) |
| T5 | T10 | C6 | Passive Engagement (Reacting) | full sample |  | main | ✓ |  |  |  | 0.562 | 0.078 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row AI-only (vs. Human) |
| T5 | T11 | C6 | Passive Engagement (Reacting) | full sample |  | main | ✓ |  |  |  | 0.468 | 0.078 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row AI-assisted (vs. Human) |
| T5 | T12 | C6 | Passive Engagement (Reacting) | full sample |  | main | ✓ |  |  |  | 0.386 | 0.078 | <.001 | Table 9, panel Panel A: AI-only, AI-assisted, & Choice vs. Human, col Passive Est., row Choice (vs. Human) |
| T5 | C7 |  | Perceived Engagement | full sample |  | reference | ✓ |  | 4.978 |  |  |  |  | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Est., row Choice-AI (vs. Choice-Human) |
| T5 | T13 | C7 | Perceived Engagement | full sample |  | main | ✓ |  |  |  | 1.176 | 0.213 | <.001 | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Est., row Choice-AI (vs. Choice-Human) |
| T5 | C7 |  | Passive Engagement (Reacting) | full sample |  | reference | ✓ |  | -0.358 |  |  |  |  | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Passive Est., row Choice-AI (vs. Choice-Human) |
| T5 | T13 | C7 | Passive Engagement (Reacting) | full sample |  | main | ✓ |  |  |  | 0.398 | 0.1 | <.001 | Table 9, panel Panel B: Choice-AI vs. Choice-Human, col Passive Est., row Choice-AI (vs. Choice-Human) |
| T5 | C6 |  | Informativeness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Perceived Est., row a11: AI-only→Inform. |
| T5 | T10 | C6 | Informativeness | full sample |  | main | ✓ |  |  |  | 1.815 | 0.106 | <.001 | Table 10, col Perceived Est., row a11: AI-only→Inform. |
| T5 | T11 | C6 | Informativeness | full sample |  | main | ✓ |  |  |  | 1.328 | 0.107 | <.001 | Table 10, col Perceived Est., row a12: AI-assisted→Inform. |
| T5 | T13 | C6 | Informativeness | full sample |  | main | ✓ |  |  |  | 1.699 | 0.124 | <.001 | Table 10, col Perceived Est., row a13: Ch-AI→Inform. |
| T5 | C7 | C6 | Informativeness | full sample |  | main | ✓ |  |  |  | 0.231 | 0.144 | 0.055 | Table 10, col Perceived Est., row a14: Ch-Hum→Inform. |
| T5 | C6 |  | Complexity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 10, col Perceived Est., row a21: AI-only→Complexity |
| T5 | T10 | C6 | Complexity | full sample |  | main | ✓ |  |  |  | 0.104 | 0.127 | 0.208 | Table 10, col Perceived Est., row a21: AI-only→Complexity |
| T5 | T11 | C6 | Complexity | full sample |  | main | ✓ |  |  |  | 0.408 | 0.124 | <.001 | Table 10, col Perceived Est., row a22: AI-assisted→Complexity |
| T5 | T13 | C6 | Complexity | full sample |  | main | ✓ |  |  |  | 0.023 | 0.15 | 0.439 | Table 10, col Perceived Est., row a23: Ch-AI→Complexity |
| T5 | C7 | C6 | Complexity | full sample |  | main | ✓ |  |  |  | 0.017 | 0.173 | 0.461 | Table 10, col Perceived Est., row a24: Ch-Hum→Complexity |
| T5 | C6 |  | Diagnosticity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table W9, col Perceived Est., row a11: AI-only→Diagnost. |
| T5 | T10 | C6 | Diagnosticity | full sample |  | main | ✓ |  |  |  | 1.700 | 0.112 | <.001 | Table W9, col Perceived Est., row a11: AI-only→Diagnost. |
| T5 | T11 | C6 | Diagnosticity | full sample |  | main | ✓ |  |  |  | 1.207 | 0.112 | <.001 | Table W9, col Perceived Est., row a12: AI-assisted→Diagnost. |
| T5 | T13 | C6 | Diagnosticity | full sample |  | main | ✓ |  |  |  | 1.665 | 0.13 | <.001 | Table W9, col Perceived Est., row a13: Ch-AI→Diagnost. |
| T5 | C7 | C6 | Diagnosticity | full sample |  | main | ✓ |  |  |  | 0.147 | 0.151 | 0.164 | Table W9, col Perceived Est., row a14: Ch-Hum→Diagnost. |
| T5 | C6 |  | Perceived Engagement | by Perceived AI Detection Score |  | reference | ✓ |  |  |  |  |  |  | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Lim-AI×Moderator |
| T5 | T10 | C6 | Perceived Engagement | by Perceived AI Detection Score |  | main | ✓ |  |  |  | -0.208 | 0.037 | <.001 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Lim-AI×Moderator |
| T5 | T11 | C6 | Perceived Engagement | by Perceived AI Detection Score |  | main | ✓ |  |  |  | -0.236 | 0.035 | <.001 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Iter-AI×Moderator |
| T5 | T12 | C6 | Perceived Engagement | by Perceived AI Detection Score |  | main | ✓ |  |  |  | -0.082 | 0.031 | 0.008 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Perceived Eng. b, row Choice×Moderator |
| T5 | C6 |  | Passive Engagement (Reacting) | by Perceived AI Detection Score |  | reference | ✓ |  |  |  |  |  |  | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Lim-AI×Moderator |
| T5 | T10 | C6 | Passive Engagement (Reacting) | by Perceived AI Detection Score |  | main | ✓ |  |  |  | -0.123 | 0.036 | <.001 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Lim-AI×Moderator |
| T5 | T11 | C6 | Passive Engagement (Reacting) | by Perceived AI Detection Score |  | main | ✓ |  |  |  | -0.169 | 0.035 | <.001 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Iter-AI×Moderator |
| T5 | T12 | C6 | Passive Engagement (Reacting) | by Perceived AI Detection Score |  | main | ✓ |  |  |  | -0.015 | 0.03 | 0.604 | Table W11, panel Panel A: Lim-AI, Iter-AI, & Choice vs. Human, col Passive Eng. (React) b, row Choice×Moderator |
| T5 | C7 |  | Perceived Engagement | by Perceived AI Detection Score |  | reference | ✓ |  |  |  |  |  |  | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Eng. b, row Choice-AI×Moderator |
| T5 | T13 | C7 | Perceived Engagement | by Perceived AI Detection Score |  | main | ✓ |  |  |  | -0.178 | 0.056 | 0.002 | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Perceived Eng. b, row Choice-AI×Moderator |
| T5 | C7 |  | Passive Engagement (Reacting) | by Perceived AI Detection Score |  | reference | ✓ |  |  |  |  |  |  | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Passive Eng. (React) b, row Choice-AI×Moderator |
| T5 | T13 | C7 | Passive Engagement (Reacting) | by Perceived AI Detection Score |  | main | ✓ |  |  |  | -0.006 | 0.035 | 0.872 | Table W11, panel Panel B: Choice-AI vs. Choice-Human, col Passive Eng. (React) b, row Choice-AI×Moderator |
| T5 | C6 |  | Perceived AI Detection Score | full sample |  | reference | ✓ |  | 3.92 |  |  |  |  | text |
| T5 | T10 | C6 | Perceived AI Detection Score | full sample |  | main | ✓ |  | 7.38 |  |  |  | < .001 | text |
| T5 | T11 | C6 | Perceived AI Detection Score | full sample |  | main | ✓ |  | 7.17 |  |  |  | < .001 | text |
| T5 | C7 | C6 | Perceived AI Detection Score | full sample |  | main | ✓ |  | 4.02 |  |  |  | 0.69 | text |
| T5 | T13 | C6 | Perceived AI Detection Score | full sample |  | main | ✓ |  | 6.71 |  |  |  | < .0001 | text |
| T5 | T13 |  | Perceived AI Detection Score | full sample |  | reference | ✓ |  | 7.38 |  |  |  |  | text |
| T5 | T10 | T13 | Perceived AI Detection Score | full sample |  | main | ✓ |  | 6.71 |  |  |  | 0.001 | text |

### Checks: 55 failing, 335 warnings

- **fail** `tasks[3].arms[5].ai_role` quote_not_found: quote not found in the PDF text (p. 28): "chose AI"
- **fail** `tasks[3].arms[5].is_agentic` quote_not_found: quote not found in the PDF text (p. 28): "chose AI"
- **fail** `tasks[4].task_label` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].soc_major_group` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].task_structure` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].task_embodiment` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].knowledge_education` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[2].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[3].sample_population_type` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[3].sample_expertise` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[3].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[3].countries` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[4].control_type` quote_not_found: quote not found in the PDF text (p. 28): "Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision."
- **fail** `tasks[4].arms[4].sample_population_type` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[4].sample_expertise` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[4].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[4].countries` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[4].n_arm` quote_not_found: quote not found in the PDF text (p. 28): "Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision."
- **fail** `tasks[4].arms[4].arm_description` quote_not_found: quote not found in the PDF text (p. 28): "Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision."
- **fail** `tasks[4].arms[5].control_type` quote_not_found: quote not found in the PDF text (p. 28): "Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision."
- **fail** `tasks[4].arms[5].sample_population_type` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[5].sample_expertise` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[5].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[5].countries` quote_not_found: quote not found in the PDF text (p. 28): "evaluators recruited on Prolific"
- **fail** `tasks[4].arms[5].n_arm` quote_not_found: quote not found in the PDF text (p. 28): "Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision."
- **fail** `tasks[4].arms[5].arm_description` quote_not_found: quote not found in the PDF text (p. 28): "Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision."
- **fail** `tasks[4].results[35].stats` quote_not_found: quote not found in the PDF text (p. 28): "Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision."
- **fail** `tasks[4].results[37].stats` quote_not_found: quote not found in the PDF text (p. 28): "Within the Choice condition, posts were further classified as Choice-AI or Choice-Human based on the creator’s decision."
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.742 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 0.223 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 0.74 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 0.22 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 10.82 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 0.32 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 10.77 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 0.31 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 5.783 does not appear in its quote
- **fail** `tasks[2].results[3].stats:mean` number_not_in_quote: mean = -0.504 does not appear in its quote
- **fail** `tasks[2].results[6].stats:mean` number_not_in_quote: mean = 0.126 does not appear in its quote
- **fail** `tasks[4].results[4].stats:mean` number_not_in_quote: mean = -0.565 does not appear in its quote
- **fail** `tasks[4].results[8].stats:mean` number_not_in_quote: mean = 4.978 does not appear in its quote
- **fail** `tasks[4].results[10].stats:mean` number_not_in_quote: mean = -0.358 does not appear in its quote
- **fail** `tasks[4].results[44].stats:mean` number_not_in_quote: mean = 7.38 does not appear in its quote
- **fail** `tasks[4].results[45].stats:mean` number_not_in_quote: mean = 6.71 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.037 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:p_value` number_on_page_not_in_quote: p_value = 0.09 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:p_value` number_on_page_not_in_quote: p_value = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:p_value` number_on_page_not_in_quote: p_value = 0.52 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:p_value` number_on_page_not_in_quote: p_value = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1434 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:p_value` number_on_page_not_in_quote: p_value = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 1434 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:p_value` number_on_page_not_in_quote: p_value = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 1434 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:p_value` number_on_page_not_in_quote: p_value = 0.69 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1434 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 1.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 1.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:p_value` number_on_page_not_in_quote: p_value = 0.45 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:p_value` number_on_page_not_in_quote: p_value = 0.42 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1441 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1434 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 1.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 1434 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 20 of 20; outcomes 11 of 11
- estimands: 77 in both runs, 0 only here, 0 only in r2
- estimates: 88 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 20/20, arms 156/160
- design cells over 0 runs and the primary: 170 agree, 17 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[2].arms[1].ai_role`: 'none' by 2 of 3 readings; also human_review (1)
- `tasks[2].arms[1].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[2].arms[1].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[3].arms[3].ai_measure`: 'experimental_access' by 2 of 3 readings; also adoption (1)
- `tasks[3].arms[5].ai_measure`: 'experimental_access' by 2 of 3 readings; also adoption (1)
- `tasks[4].arms[1].ai_role`: 'none' by 2 of 3 readings; also human_review (1)
- `tasks[4].arms[1].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[4].arms[1].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[4].arms[2].ai_role`: 'none' by 2 of 3 readings; also human_review (1)
- `tasks[4].arms[2].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[4].arms[2].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[4].arms[3].ai_role`: 'none' by 2 of 3 readings; also human_review (1)
- `tasks[4].arms[3].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[4].arms[3].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[4].arms[5].ai_role`: 'none' by 2 of 3 readings; also human_review (1)
- `tasks[4].arms[5].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[4].arms[5].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
