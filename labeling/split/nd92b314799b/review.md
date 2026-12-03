# Split extraction, a trial — How Can Teams Benefit From AI Team Members? Exploring the Effect of Generative AI on Decision‐Making Processes and Decision Quality in Team–AI Collaboration (nd92b314799b)

Four passes run 2026-12-03 05:34 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 204,155 input and 122,317 output tokens, about $1.88. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Hidden profile team decision-making task | Teams with distributed asymmetric knowledge collaborate to select the best airline pilot candidate, with or without an AI team member. | Student teams of two or three | p. 7 ✓ “Participants were informed that they would work together with other human team members in a fictitious airline personnel selection committee to complete a task involving the selection of the best candidate for a pilot position.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Group (CG) | human teams with asymmetric knowledge without AI participation | student teams of three | 75 | p. 7 ✓ “n = 75 and nt = 25 in CG” | p. 7 ✓ “human teams with asymmetric knowledge without AI participation (control condition, CG)” |
| T1 | T1 |  |  | Experimental Group 1 (EG1) | human teams with asymmetric knowledge collaborating with AI team members that have centralized knowledge | student teams of three | 84 | p. 7 ✓ “n = 84 and nt = 28 in EG1” | p. 9 ✓ “In EG1, where the AI team member had centralized knowledge, the bot received comprehensive information about all candidates. Consequently, the AI team member could make fully informed decisions” |
| T2 | T1 |  |  | Experimental Group 2 (EG2) | human teams with asymmetric knowledge collaborating with AI team members that have asymmetric knowledge | student teams of two | 56 | p. 7 ✓ “n = 56 and nt = 28 in EG2” | p. 9 ✓ “In EG2, where the AI team member had asymmetric knowledge, the bot received only information Profile Z. This meant the AI team member could make only partially informed decisions” |
| C2 | T1 | yes | no_ai_prior | EG1 Pre-AI | discussion before the AI team member was included | human teams with asymmetric knowledge in EG1 |  |  | p. 9 ✓ “In EG1 and EG2, the measures of discussion intensity were additionally calculated before and after the AI team member was included in the team discussion.” |
| C3 | T1 | yes | no_ai_prior | EG2 Pre-AI | discussion before the AI team member was included | human teams with asymmetric knowledge in EG2 |  |  | p. 8 ✓ “In EG1 and EG2, we determined whether attributes were mentioned or repeated before or after the AI usage to investigate the AI's impact on team discussion.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| correspondence_prediscussion | team level correspondence of participants' prediscussion preferences with the final team decision | 1 to 4 scale | neutral | behaviour |  | other | output | coded from 1 = very low to 4 = very high | p. 9 ✓ “To examine how prediscussion preferences affect final team decisions, we coded the team level correspondence of participants' prediscussion preferences with the final team decision from 1 = very low to 4 = very high.” |
| discussion_intensity | team level discussion intensity | normalized count | neutral | behaviour |  | productivity_time | worker | summed up all the mentioned and repeated information across teams, normalized to the number of videotaped team discussions and human team members | p. 9 ✓ “We summed up all the mentioned and repeated information across teams. These sums were normalized to the number of videotaped team discussions” |
| shared_info_mentioned | completeness of mentioning shared information | % | neutral | behaviour |  | productivity_time | worker | proportion of shared information mentioned out of all shared information | p. 9 ✓ “The completeness of mentioning shared information was calculated as the proportion of shared information mentioned out of all shared information” |
| unshared_info_mentioned | completeness of mentioning unshared information | % | neutral | behaviour |  | productivity_time | worker | proportion of unshared information mentioned out of all unshared information | p. 9 ✓ “the completeness of mentioning unshared information was calculated as the proportion of unshared information mentioned out of all unshared information.” |
| shared_info_repeated | repetition rate of shared information | rate | neutral | behaviour |  | productivity_time | worker | sum of all repeated shared information averaged by the number of shared information | p. 9 ✓ “The repetition rate of shared information was calculated as the sum of all repeated shared information averaged by the number of shared information.” |
| unshared_info_repeated | repetition rate of unshared information | rate | neutral | behaviour |  | productivity_time | worker | sum of all repeated unshared information averaged by the number of unshared information | p. 9 ✓ “The repetition rate of unshared information was calculated as the sum of all repeated unshared information averaged by the number of unshared information.” |
| bias_mention_shared | bias toward mentioning shared information | % | down | behaviour |  | other | worker | proportion of the completeness of mentioning shared information divided by the sum of the completeness of mentioning shared and unshared information | p. 9 ✓ “The bias toward mentioning shared information was calculated on the team level as the proportion of the completeness of mentioning shared information divided by the sum of the completeness of mentioning shared and unshared information.” |
| bias_repeat_shared | bias toward repeating shared information | % | down | behaviour |  | other | worker | dividing the repetition rate of shared information by the sum of the repetition rates of shared and unshared information | p. 9 ✓ “the bias toward repeating shared information was calculated by dividing the repetition rate of shared information by the sum of the repetition rates of shared and unshared information.” |
| strategy_weighting | Weighting N strategy | normalized count | neutral | behaviour |  | adoption_usage | worker | inductive coding from videos, normalized to the number of video-taped team discussions | p. 10 ✓ “WeightingN \| Assessing the importance, relevance, and valence of specific attributes for the pilot position.” |
| strategy_advice | Seeking advice N strategy | normalized count | neutral | behaviour |  | adoption_usage | worker | inductive coding from videos, normalized to the number of video-taped team discussions | p. 10 ✓ “Seeking advice N \| Request of suggestions for a particular candidate” |
| strategy_questioning | Questioning AI N strategy | normalized count | neutral | behaviour |  | adoption_usage | worker | inductive coding from videos, normalized to the number of video-taped team discussions | p. 10 ✓ “Questioning AI N \| Scrutinizing the AI's responses \| I'm not sure if this is correct.” |
| strategy_explanation | Explanation P strategy | normalized count | neutral | behaviour |  | adoption_usage | worker | inductive coding from videos, normalized to the number of video-taped team discussions | p. 10 ✓ “ExplanationP \| Seeking clarification for a specific response \| Let us ask him why he suggested Gamma.” |
| strategy_aggregation | Aggregation P strategy | normalized count | neutral | behaviour |  | adoption_usage | worker | inductive coding from videos, normalized to the number of video-taped team discussions | p. 10 ✓ “AggregationP \| Requesting candidate attributes \| Should we ask him what information he has about the candidates?” |
| strategy_attributes | Giving AI attributes P strategy | normalized count | neutral | behaviour |  | adoption_usage | worker | inductive coding from videos, normalized to the number of video-taped team discussions | p. 10 ✓ “Giving AI attributes P \| Assigning specific attributes to the AI \| We should tell Alex the attributes that we can remember.” |
| acceptance_ai | acceptance rate of AI advice | probability | up | behaviour |  | adoption_usage | worker | dummy variable indicating whether the team's decision corresponded with the AI's recommendation | p. 9 ✓ “The acceptance rate, a team level variable, was operationalized as a dummy variable indicating whether the team's decision corresponded with the AI's recommendation” |
| collaboration_intensity | AI collaboration intensity | count | neutral | behaviour |  | adoption_usage | worker | how often the team had prompted the AI team member | p. 9 ✓ “We assessed how often the team had prompted the AI team member based on the chat protocols.” |
| repetition_ai_info | Repetition of AI information | normalized count | neutral | behaviour |  | adoption_usage | worker | count of how often the AI team member had to repeat the candidate information in its messages | p. 10 ✓ “counted how often the AI team member had to repeat the candidate information in its messages and normalized this count to the number of videotaped team discussions” |
| discussion_unshared_ai | Discussion of unshared AI information | normalized count | neutral | behaviour |  | productivity_time | worker | discussion intensity of unshared information from Profile Z, normalized to the number of videotaped team discussions and human team members | p. 10 ✓ “We compared the discussion intensity of unshared information from Profile Z, which is equivalent to the unshared AI knowledge in EG2, both across and within EG2.” |
| trust_ai | Trust in the AI team member | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | 11 items distributed across three subscales of competence, integrity, and benevolence on a 5-point Likert scale | p. 10 ✓ “Trust in the AI team member was examined at the individual level with the inventory by Benbasat and Wang (2005), which contains 11 items distributed across three subscales” |
| accuracy | Decision accuracy | probability | up | performance | pass_rate | productivity_quality | output | binary variable if team had chosen the correct candidate | p. 10 ✓ “Decision accuracy was binary- coded to determine whether each team had chosen the correct candidate.” |
| recall | ability to remember candidate information | count | up | performance | other | productivity_quality | worker | number of recalled attributes about each candidate | p. 8 ✓ “Each participant received a recall questionnaire in which they were asked to recall as many attributes about each candidate as they could.” |
| perception_tool | perception of AI as a tool or team member | 1 to 5 scale | neutral | subjective |  | secondary_outcome | worker | survey | p. 28 ✓ “The teams in the two AI knowledge configurations did not differ in their perception of AI as a tool or team member” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_corr_T1_C | T1 | T1 vs C | correspondence_prediscussion | full sample |  | ai_vs_no_ai |  | Figure G2, Figure 2 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on team level correspondence of participants' prediscussion preferences with the final team decision. | p. 11 ✓ “Almost all teams in the CG decided on a candidate for whom the prediscussion correspondence was very high (56.0%) or high (36.0%)... In EG1, most teams decided on a candidate with very low prediscussion correspondence” |
| est_corr_T2_C | T1 | T2 vs C | correspondence_prediscussion | full sample |  | ai_vs_no_ai |  | Figure G2, Figure 2 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on team level correspondence of participants' prediscussion preferences with the final team decision. | p. 11 ✓ “EG2 shows a similar pattern as in the CG in that most teams decided on an alternative that at least one (67.86%) or two (17.85%) of the two team members preferred” |
| est_corr_T1_T2 | T1 | T1 vs T2 | correspondence_prediscussion | full sample |  | ai_variant |  | Figure G2, Figure 2 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Experimental Group 2 (EG2) on team level correspondence of participants' prediscussion preferences with the final team decision. | p. 11 ✓ “A Kruskal-Wallis test confirmed that the effect differed between the conditions ( H[2] = 9.08, p = 0.01, r = 0.40).” |
| est_disc_T1_C | T1 | T1 vs C | discussion_intensity | full sample |  | ai_vs_no_ai |  | Figure 3, TABLE E5 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on team level discussion intensity. | p. 11 ✓ “Additionally, EG1 discussed significantly more information than CG ( r = 0.30)” |
| est_disc_T2_C | T1 | T2 vs C | discussion_intensity | full sample |  | ai_vs_no_ai |  | Figure 3, TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on team level discussion intensity. | p. 11 ✓ “A post hoc analysis showed that EG2 discussed significantly more information than EG1 (r = 0.29) and CG (r = 0.59).” |
| est_disc_T2_T1 | T1 | T2 vs T1 | discussion_intensity | full sample |  | ai_variant |  | Figure 3, TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on team level discussion intensity. | p. 11 ✓ “The overall discussion intensity was highest in EG2 (M = 0.78, SD = 0.42), followed by EG1 (M = 0.52, SD = 0.21)” |
| est_disc_prepost_T1 | T1 | T1 vs C2 | discussion_intensity | full sample |  | pre_vs_post |  | TABLE E1 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus EG1 Pre-AI on team level discussion intensity. | p. 12 ✓ “In both EG1 (Z = 4.84, p < 0.001, r = 0.77) and EG2 ( Z = 5.51, p < 0.001, r = 0.87), we observed a significant increase in discussion intensity after the utilization of the AI team member.” |
| est_disc_prepost_T2 | T1 | T2 vs C3 | discussion_intensity | full sample |  | pre_vs_post |  | TABLE E1 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus EG2 Pre-AI on team level discussion intensity. | p. 12 ✓ “In both EG1 (Z = 4.84, p < 0.001, r = 0.77) and EG2 ( Z = 5.51, p < 0.001, r = 0.87), we observed a significant increase in discussion intensity after the utilization of the AI team member.” |
| est_shared_mention_T1_C | T1 | T1 vs C | shared_info_mentioned | full sample |  | ai_vs_no_ai |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on completeness of mentioning shared information. | p. 12 ✓ “we found that EG2 (M = 86.08%, SD = 14.05%, r = 0.52) mentioned the most shared information, followed by EG1 (M = 81.50%, SD = 17.08%, r = 0.45), whereas the CG mentioned the least shared information” |
| est_shared_mention_T2_C | T1 | T2 vs C | shared_info_mentioned | full sample |  | ai_vs_no_ai |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on completeness of mentioning shared information. | p. 12 ✓ “we found that EG2 (M = 86.08%, SD = 14.05%, r = 0.52) mentioned the most shared information... whereas the CG mentioned the least shared information” |
| est_shared_mention_T2_T1 | T1 | T2 vs T1 | shared_info_mentioned | full sample |  | ai_variant |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on completeness of mentioning shared information. | p. 12 ✓ “EG2 (M = 86.08%, SD = 14.05%, r = 0.52) mentioned the most shared information, followed by EG1 (M = 81.50%, SD = 17.08%, r = 0.45)” |
| est_unshared_mention_T1_C | T1 | T1 vs C | unshared_info_mentioned | full sample |  | ai_vs_no_ai |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on completeness of mentioning unshared information. | p. 12 ✓ “teams in EG1 (M = 78.67%, SD = 15.78%, r = 0.66) and EG2 (M = 57.58%, SD = 22.87%, r = 0.73) mentioned significantly more unshared information than teams in CG” |
| est_unshared_mention_T2_C | T1 | T2 vs C | unshared_info_mentioned | full sample |  | ai_vs_no_ai |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on completeness of mentioning unshared information. | p. 12 ✓ “teams in EG1 (M = 78.67%, SD = 15.78%, r = 0.66) and EG2 (M = 57.58%, SD = 22.87%, r = 0.73) mentioned significantly more unshared information than teams in CG” |
| est_unshared_mention_T2_T1 | T1 | T2 vs T1 | unshared_info_mentioned | full sample |  | ai_variant |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on completeness of mentioning unshared information. | p. 12 ✓ “teams in EG1 (M = 78.67%, SD = 15.78%, r = 0.66) and EG2 (M = 57.58%, SD = 22.87%, r = 0.73) mentioned significantly more unshared information than teams in CG” |
| est_shared_repeat_T1_C | T1 | T1 vs C | shared_info_repeated | full sample |  | ai_vs_no_ai |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on repetition rate of shared information. | p. 12 ✓ “most shared information was repeated by EG2 (M = 0.49, SD = 0.27), followed by EG1 (M = 0.29, SD = 0.20), and the CG” |
| est_shared_repeat_T2_C | T1 | T2 vs C | shared_info_repeated | full sample |  | ai_vs_no_ai |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on repetition rate of shared information. | p. 12 ✓ “These differences were significant ( H[2] = 8.11, p = 0.017), with EG2 repeating more shared information than EG1 ( r = 0.45) and CG (r = 0.42).” |
| est_shared_repeat_T2_T1 | T1 | T2 vs T1 | shared_info_repeated | full sample |  | ai_variant |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on repetition rate of shared information. | p. 12 ✓ “These differences were significant ( H[2] = 8.11, p = 0.017), with EG2 repeating more shared information than EG1 ( r = 0.45) and CG (r = 0.42).” |
| est_unshared_repeat_T1_C | T1 | T1 vs C | unshared_info_repeated | full sample |  | ai_vs_no_ai |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on repetition rate of unshared information. | p. 12 ✓ “most unshared information was repeated in EG2 (M = 0.72, SD = 0.61), followed by EG1 (M = 0.65, SD = 0.25), and CG” |
| est_unshared_repeat_T2_C | T1 | T2 vs C | unshared_info_repeated | full sample |  | ai_vs_no_ai |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on repetition rate of unshared information. | p. 12 ✓ “with EG2 having repeated significantly more unshared information than CG ( Z = -14.08, p = 0.02, r = 0.33).” |
| est_unshared_repeat_T2_T1 | T1 | T2 vs T1 | unshared_info_repeated | full sample |  | ai_variant |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on repetition rate of unshared information. | p. 12 ✓ “most unshared information was repeated in EG2 (M = 0.72, SD = 0.61), followed by EG1 (M = 0.65, SD = 0.25), and CG” |
| est_bias_mention_T1_C | T1 | T1 vs C | bias_mention_shared | full sample |  | ai_vs_no_ai |  | Figure 4 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on bias toward mentioning shared information. | p. 12 ✓ “The bias toward mentioning shared information was lowest in EG1 (50.88%), whereas EG2 (59.92%) showed a similar bias toward mentioning shared information as CG (59.66%).” |
| est_bias_mention_T2_C | T1 | T2 vs C | bias_mention_shared | full sample |  | ai_vs_no_ai |  | Figure 4 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on bias toward mentioning shared information. | p. 12 ✓ “The bias toward mentioning shared information was lowest in EG1 (50.88%), whereas EG2 (59.92%) showed a similar bias toward mentioning shared information as CG (59.66%).” |
| est_bias_mention_T2_T1 | T1 | T2 vs T1 | bias_mention_shared | full sample |  | ai_variant |  | Figure 4 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on bias toward mentioning shared information. | p. 12 ✓ “The bias toward mentioning shared information was lowest in EG1 (50.88%), whereas EG2 (59.92%) showed a similar bias toward mentioning shared information as CG (59.66%).” |
| est_bias_repeat_T1_C | T1 | T1 vs C | bias_repeat_shared | full sample |  | ai_vs_no_ai |  | Figure 4 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on bias toward repeating shared information. | p. 12 ✓ “It was still the lowest in EG1 (57.24%) and highest in CG (61.45%). However, the bias toward repeating shared information in EG2 (57.95%) was at a similar level as in EG1.” |
| est_bias_repeat_T2_C | T1 | T2 vs C | bias_repeat_shared | full sample |  | ai_vs_no_ai |  | Figure 4 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on bias toward repeating shared information. | p. 12 ✓ “It was still the lowest in EG1 (57.24%) and highest in CG (61.45%). However, the bias toward repeating shared information in EG2 (57.95%) was at a similar level as in EG1.” |
| est_bias_repeat_T2_T1 | T1 | T2 vs T1 | bias_repeat_shared | full sample |  | ai_variant |  | Figure 4 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on bias toward repeating shared information. | p. 12 ✓ “It was still the lowest in EG1 (57.24%) and highest in CG (61.45%). However, the bias toward repeating shared information in EG2 (57.95%) was at a similar level as in EG1.” |
| est_strat_weight_T2_T1 | T1 | T2 vs T1 | strategy_weighting | full sample |  | ai_variant |  | Table 1, TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Weighting N strategy. | p. 13 ✓ “EG1 and EG2 exhibited similarities, with 'weighting' having emerged as the predominant method of AI use” |
| est_strat_advice_T2_T1 | T1 | T2 vs T1 | strategy_advice | full sample |  | ai_variant |  | Table 1, TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Seeking advice N strategy. | p. 13 ✓ “EG2 demonstrated a significantly higher mean for the categories 'questioning AI' ( U = 360, Z = 2.27, p = 0.023, r = 0.33) and 'seeking advice' ( U = 376.5, p = 0.009, r = 0.38).” |
| est_strat_quest_T2_T1 | T1 | T2 vs T1 | strategy_questioning | full sample |  | ai_variant |  | Table 1, TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Questioning AI N strategy. | p. 13 ✓ “EG2 demonstrated a significantly higher mean for the categories 'questioning AI' ( U = 360, Z = 2.27, p = 0.023, r = 0.33) and 'seeking advice' ( U = 376.5, p = 0.009, r = 0.38).” |
| est_strat_expl_T2_T1 | T1 | T2 vs T1 | strategy_explanation | full sample |  | ai_variant |  | Table 1, TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Explanation P strategy. | p. 13 ✓ “'explanation' consistently ranked as the least utilized AI category.” |
| est_strat_agg_T2_T1 | T1 | T2 vs T1 | strategy_aggregation | full sample |  | ai_variant |  | Table 1, TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Aggregation P strategy. | p. 13 ✓ “EG1 and EG2 exhibited similarities, with 'weighting' having emerged as the predominant method of AI use” |
| est_strat_attr_T2_T1 | T1 | T2 vs T1 | strategy_attributes | full sample |  | ai_variant |  | Table 1, TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Giving AI attributes P strategy. | p. 13 ✓ “EG1 and EG2 exhibited similarities, with 'weighting' having emerged as the predominant method of AI use” |
| est_accept_T1_T2 | T1 | T1 vs T2 | acceptance_ai | full sample |  | ai_variant |  | Figure G2 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Experimental Group 2 (EG2) on acceptance rate of AI advice. | p. 13 ✓ “Teams in EG1 were significantly more likely to accept the AI's recommendation (79.19%, nt = 19) than teams in EG2” |
| est_collab_T2_T1 | T1 | T2 vs T1 | collaboration_intensity | full sample |  | ai_variant |  | Figure 3, TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on AI collaboration intensity. | p. 13 ✓ “Teams in EG2 (M = 11.32, SD = 9.51) collaborated with the AI notably more intensely than teams in EG1 (M = 7.79, SD = 3.68)” |
| est_rep_ai_T2_T1 | T1 | T2 vs T1 | repetition_ai_info | full sample |  | ai_variant |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Repetition of AI information. | p. 13 ✓ “The AI team member had to repeat its information more often in EG2 (M = 2.22, SD = 0.38) than in EG1 (M = 1.42, SD = 0.15)” |
| est_disc_ai_T2_C | T1 | T2 vs C | discussion_unshared_ai | full sample |  | ai_vs_no_ai |  |  | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on Discussion of unshared AI information. | p. 13 ✓ “unshared AI information (Profile Z ) was more intensely discussed in EG2 (M = 1.01, SD = 0.42) compared to the CG” |
| est_disc_ai_T2_T1 | T1 | T2 vs T1 | discussion_unshared_ai | full sample |  | ai_variant |  |  | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Discussion of unshared AI information. | p. 13 ✓ “unshared AI information (Profile Z ) was more intensely discussed in EG2 (M = 1.01, SD = 0.42) compared to the CG (M = 0.34, SD = 0.26, p < 0.001, r = 0.85) and EG1” |
| est_disc_ai_T1_C | T1 | T1 vs C | discussion_unshared_ai | full sample |  | ai_vs_no_ai |  |  | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on Discussion of unshared AI information. | p. 13 ✓ “unshared AI information (Profile Z ) was more intensely discussed in EG2 (M = 1.01, SD = 0.42) compared to the CG (M = 0.34, SD = 0.26, p < 0.001, r = 0.85) and EG1 (M = 0.45, SD = 0.14, p = 0.003, r = 0.53; H[2] = 11.77, p = 0.003).” |
| est_trust_T1_T2 | T1 | T1 vs T2 | trust_ai | full sample |  | ai_variant |  | TABLE E5 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Experimental Group 2 (EG2) on Trust in the AI team member. | p. 13 ✓ “we found that trust in the AI team member was significantly lower in EG2 (M = 3.21, SD = 0.61) than in EG1 (M = 3.47, SD = 0.58)” |
| est_acc_T1_C | T1 | T1 vs C | accuracy | full sample |  | ai_vs_no_ai |  | Figure G1 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on Decision accuracy. | p. 13 ✓ “Teams in EG1 were significantly more likely to select the correct candidate compared to those in EG2 and CG” |
| est_acc_T2_C | T1 | T2 vs C | accuracy | full sample |  | ai_vs_no_ai |  | Figure G1 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on Decision accuracy. | p. 13 ✓ “no significant accuracy difference was found between EG2 and CG” |
| est_acc_T1_T2 | T1 | T1 vs T2 | accuracy | full sample |  | ai_variant |  | Figure G1 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Experimental Group 2 (EG2) on Decision accuracy. | p. 13 ✓ “Teams in EG1 were significantly more likely to select the correct candidate compared to those in EG2 and CG” |
| est_recall_T1_C | T1 | T1 vs C | recall | full sample |  | ai_vs_no_ai |  | TABLE D3 | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on ability to remember candidate information. | p. 10 ✓ “Participants' ability to remember candidate information did not differ across the different knowledge configurations” |
| est_recall_T2_C | T1 | T2 vs C | recall | full sample |  | ai_vs_no_ai |  | TABLE D3 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on ability to remember candidate information. | p. 10 ✓ “Participants' ability to remember candidate information did not differ across the different knowledge configurations” |
| est_recall_T2_T1 | T1 | T2 vs T1 | recall | full sample |  | ai_variant |  | TABLE D3 | In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on ability to remember candidate information. | p. 10 ✓ “Participants' ability to remember candidate information did not differ across the different knowledge configurations” |
| est_perception_T1_T2 | T1 | T1 vs T2 | perception_tool | full sample |  | ai_variant |  |  | In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Experimental Group 2 (EG2) on perception of AI as a tool or team member. | p. 28 ✓ “The teams in the two AI knowledge configurations did not differ in their perception of AI as a tool or team member” |

## b. The exhibits as printed

### Table 1 (p. 10) — Descriptive statistics of the AI collaboration strategy.

Cells found on the page: 24/24 (table_cells).

| Strategy | Definition | Quote | EG1 M | EG1 SD | EG2 M | EG2 SD |
|---|---|---|---|---|---|---|
| WeightingN | Assessing the importance, relevance, and valence of specific attributes for the pilot position. | “Should we ask Alex how important it is to take part in training as a pilot?” | 1.00 | 0.82 | 1.02 | 0.72 |
| Seeking advice N | Request of suggestions for a particular candidate | “I will ask the AI which candidate it would suggest.” | 0.32 | 0.37 | 0.93 | 0.95 |
| Questioning AI N | Scrutinizing the AI's responses | “I'm not sure if this is correct.” | 0.35 | 0.58 | 0.90 | 0.98 |
| ExplanationP | Seeking clarification for a specific response | “Let us ask him why he suggested Gamma.” | 0.13 | 0.29 | 0.17 | 0.29 |
| AggregationP | Requesting candidate attributes | “Should we ask him what information he has about the candidates?” | 0.60 | 0.41 | 0.88 | 1.01 |
| Giving AI attributes P | Assigning specific attributes to the AI | “We should tell Alex the attributes that we can remember.” | 0.13 | 0.37 | 0.36 | 0.55 |

*Notes:* Note: Strategies with N refer to strategies related to negotiation, and strategies with P refer to strategies related to pooling.

### TABLE A1 (p. 20) — Disposition to trust on a 5- point Likert scale adapted from Gefen (2000).

Cells found on the page: 0/0 (empty).

| Item |
|---|
| I generally have faith in humanity. |
| I feel that others are generally reliable. |
| I generally trust others unless they give me a reason not to. |

### TABLE A2 (p. 20) — Disposition to trust the AI on a 5- point Likert scale adapted from Gefen (2000).

Cells found on the page: 0/0 (empty).

| Item |
|---|
| I generally have faith in AI. |
| I feel that AI are generally reliable. |
| I generally trust AI unless they give me a reason not to. |

### TABLE A3 (p. 20) — Prior experience with AI, teams, and chatbots on a 5- point Likert scale.

Cells found on the page: 0/0 (empty).

| Item |
|---|
| I am experienced in the use of AI. |
| I am experienced in teamwork. |
| I am experienced in the use of chatbots. |

### TABLE A4 (p. 20) — Information recall Schulz- Hardt et al. (2006).

Cells found on the page: 0/0 (empty).

| Item |
|---|
| What are the attributes of Alpha? |
| What are the attributes of Beta? |
| What are the attributes of Gamma? |
| What are the attributes of Delta? |

### TABLE A5 (p. 20) — Prediscussion preferences, Schulz- Hardt et al. (2006).

Cells found on the page: 0/0 (empty).

| Item |
|---|
| In your personal opinion, which candidate is best suited for the pilot position? |

### TABLE A6 (p. 20) — Decision accuracy.

Cells found on the page: 0/0 (empty).

| Item |
|---|
| Which candidate did your group choose? |

### TABLE A7 (p. 21) — Trust in the AI regarding competence, benevolence, and integrity adapted from Benbasat and Wang (2005).

Cells found on the page: 0/0 (empty).

| Item |
|---|
| The AI Alex was like a real expert in assessing the candidates. |
| The AI Alex had the expertise to understand my needs and preferences regarding the candidates. |
| The AI Alex was able to understand my needs and preferences regarding the candidates. |
| The AI Alex had good knowledge of the candidates. |
| The AI Alex considered my needs and all the important characteristics of the candidates. |
| The AI Alex prioritized my interests. |
| The AI Alex kept my interests in mind. |
| The AI Alex wanted to understand my needs and preferences. |
| The AI Alex was impartial. |
| The AI Alex was honest. |
| I consider the AI Alex to be decent. |

### TABLE B1 (p. 21) — Descriptive statistics on attributes level of the candidate information pretest.

Cells found on the page: 60/60 (table_cells).

**Panel Alpha**

**Alpha**
| Candidate | Valence M | Valence SD | Strength M | Strength SD |
|---|---|---|---|---|
| Has a very good sense for recognizing dangerous situations | 4.60 | 0.61 | 4.65 | 0.77 |
| Has a good overview of complex contexts | 4.66 | 0.56 | 4.48 | 0.76 |
| Has excellent spatial awareness | 4.48 | 0.68 | 4.59 | 0.76 |
| Is very well organized | 4.49 | 0.06 | 4.38 | 0.70 |
| Sometimes does not tolerate criticism | 1.87 | 0.71 | 3.15 | 1.21 |
| Is sometimes a bit hectic | 2.17 | 0.68 | 3.18 | 1.03 |
| Is considered a show- off | 2.19 | 0.69 | 2.48 | 1.01 |
| Is not open to new ideas | 2.04 | 0.79 | 3.12 | 1.06 |
| Is unfriendly | 1.73 | 0.64 | 2.83 | 1.04 |
| Transmits restlessness | 1.71 | 0.68 | 3.39 | 1.26 |

**Panel Beta**

**Beta**
| Candidate | Valence M | Valence SD | Strength M | Strength SD |
|---|---|---|---|---|
| Keeps a cool head in crisis situations | 4.81 | 0.47 | 4.80 | 0.48 |
| You can rely on him/her 100% | 4.78 | 0.50 | 4.68 | 0.64 |
| Can assess weather conditions very well | 4.33 | 0.86 | 4.51 | 0.80 |
| Is good at multitasking | 4.49 | 0.76 | 4.43 | 0.82 |
| Is considered to be nagging | 2.13 | 0.66 | 2.46 | 0.85 |
| Is not considered very cooperative | 1.76 | 0.85 | 3.42 | 1.12 |
| Has a below- average memory for numbers | 2.22 | 1.05 | 3.35 | 1.13 |
| Gossips about his/her coworkers | 1.67 | 0.57 | 2.75 | 1.08 |
| Is considered arrogant | 2.05 | 0.68 | 2.54 | 0.91 |
| Is sometimes abusive in tone | 2.01 | 0.66 | 2.80 | 1.03 |

**Panel Gamma**

**Gamma**
| Candidate | Valence M | Valence SD | Strength M | Strength SD |
|---|---|---|---|---|
| Can make the right decisions very quickly | 4.74 | 0.57 | 4.61 | 0.78 |
| Is stress resistant | 4.77 | 0.49 | 4.65 | 0.67 |
| Promotes a good atmosphere within the crew | 4.45 | 0.61 | 4.12 | 0.69 |
| Is very conscientious | 4.58 | 0.63 | 4.51 | 0.67 |
| Is very skilled in dealing with complicated technology | 4.68 | 0.59 | 4.57 | 0.69 |
| Puts the safety of people in his/her care above everything else | 4.58 | 0.64 | 4.53 | 0.80 |
| Performs very well in terms of sustained attention | 4.80 | 0.40 | 4.73 | 0.59 |
| Is not verbally skillful | 2.41 | 0.64 | 2.73 | 0.93 |
| Is considered egocentric | 2.01 | 0.68 | 2.56 | 0.97 |
| Is reluctant to take part in training | 1.91 | 0.70 | 3.12 | 1.17 |

**Panel Delta**

**Delta**
| Candidate | Valence M | Valence SD | Strength M | Strength SD |
|---|---|---|---|---|
| Can react adequately to unforeseen events | 4.71 | 0.48 | 4.73 | 0.62 |
| Can concentrate very well | 4.73 | 0.57 | 4.66 | 0.75 |
| Is very resilient | 4.63 | 0.54 | 4.57 | 0.80 |
| Is very responsible | 4.63 | 0.52 | 4.63 | 0.70 |
| Is considered arrogant | 2.03 | 0.65 | 2.65 | 1.01 |
| Is not very well suited for leading a team | 2.05 | 0.91 | 3.43 | 1.21 |
| Is considered to be know- all | 2.29 | 0.65 | 2.37 | 0.88 |
| Is quick- tempered | 1.90 | 0.67 | 3.10 | 1.05 |
| Is considered moody | 1.97 | 0.68 | 2.82 | 0.95 |
| Has strong prejudices | 1.70 | 0.67 | 2.95 | 1.22 |

### TABLE B2 (p. 22) — Descriptive statistics on candidate level of the candidate information pretest split into positive and negative information.

Cells found on the page: 60/60 (table_cells).

**Panel Total**

**Total**
| Candidate | Valence M | Valence SD | Strength M | Strength SD | Interaction |
|---|---|---|---|---|---|
| Alpha | 3.00 | 0.61 | 3.63 | 0.96 | 10.86 |
| Beta | 3.03 | 0.71 | 3.57 | 0.89 | 10.81 |
| Gamma | 3.89 | 0.60 | 4.01 | 0.79 | 15.62 |
| Delta | 3.07 | 0.63 | 3.59 | 0.92 | 11.00 |

**Panel Positive**

**Positive**
| Candidate | Valence M | Valence SD | Strength M | Strength SD | Interaction |
|---|---|---|---|---|---|
| Alpha | 4.56 | 0.48 | 4.53 | 0.74 | 20.63 |
| Beta | 4.60 | 0.65 | 4.60 | 0.68 | 21.19 |
| Gamma | 4.66 | 0.56 | 4.53 | 0.70 | 21.10 |
| Delta | 4.68 | 0.53 | 4.65 | 0.72 | 21.74 |

**Panel Negative**

**Negative**
| Candidate | Valence M | Valence SD | Strength M | Strength SD | Interaction |
|---|---|---|---|---|---|
| Alpha | 1.95 | 0.70 | 3.03 | 1.10 | 5.91 |
| Beta | 1.97 | 0.74 | 2.89 | 1.02 | 5.70 |
| Gamma | 2.11 | 0.67 | 2.80 | 1.02 | 5.92 |
| Delta | 1.99 | 0.70 | 2.88 | 1.05 | 5.74 |

### TABLE D1 (p. 23) — Distribution of gender and highest educational level across all groups.

Cells found on the page: 48/48 (table_cells).

**Panel Gender**

**Gender**
| Demographic characteristic | CG n | CG % | EG1 n | EG1 % | EG2 n | EG2 % |
|---|---|---|---|---|---|---|
| Female | 25 | 33.33 | 33 | 39.28 | 17 | 30.35 |
| Male | 50 | 66.66 | 51 | 60.71 | 39 | 69.64 |

**Panel Highest educational level**

**Highest educational level**
| Demographic characteristic | CG n | CG % | EG1 n | EG1 % | EG2 n | EG2 % |
|---|---|---|---|---|---|---|
| A level | 39 | 52.00 | 52 | 61.90 | 22 | 39.28 |
| Specialized A level | 1 | 1.33 | 1 | 1.19 | 0 | 0.00 |
| Bachelor | 29 | 38.66 | 26 | 30.95 | 24 | 42.85 |
| Master | 6 | 8.00 | 4 | 4.76 | 7 | 12.50 |
| Diploma | 0 | 0.00 | 0 | 0.00 | 1 | 1.78 |
| Other | 0 | 0.00 | 1 | 1.19 | 2 | 3.57 |

### TABLE D2 (p. 24) — Descriptive statistics of the age and control variables across all groups.

Cells found on the page: 60/60 (table_cells).

| Demographic characteristic | CG M | CG SD | EG1 M | EG1 SD | EG2 M | EG2 SD |
|---|---|---|---|---|---|---|
| Age | 2.42 | 3.15 | 24.36 | 4.37 | 26.05 | 4.96 |
| I generally have faith in humanity. | 3.69 | 0.96 | 3.64 | 0.87 | 3.52 | 0.89 |
| I feel that others are generally reliable. | 3.39 | 0.79 | 3.60 | 0.78 | 3.34 | 0.82 |
| I generally trust others unless they give me a reason not to. | 4.15 | 0.69 | 4.10 | 0.85 | 3.93 | 0.89 |
| I generally have faith in AI. | 3.27 | 0.72 | 3.15 | 0.65 | 3.11 | 0.85 |
| I feel that AI is generally reliable. | 3.17 | 0.91 | 3.05 | 0.86 | 2.96 | 0.87 |
| I generally trust AI unless given a reason not to. | 3.52 | 0.99 | 3.23 | 1.01 | 3.11 | 1.00 |
| I am experienced in the use of AI. | 3.48 | 1.02 | 3.00 | 1.15 | 3.14 | 1.24 |
| I am experienced in teamwork. | 4.28 | 0.75 | 4.32 | 0.69 | 4.16 | 0.78 |
| I am experienced in the use of chatbots. | 3.72 | 1.03 | 3.50 | 1.14 | 3.63 | 1.11 |

*Notes:* Note: There was no significant difference between conditions in these control variables, except that the CG showed more experience in working with AI than EG1 did. This difference is not problematic because collaboration with AI was not measured in the CG and was only compared between EG1 and EG2. Further, no conditions showed any difference in their use of chatbots, which is more central to our study.

### TABLE D3 (p. 24) — Descriptive statistics of the ability to remember candidate information.

Cells found on the page: 56/56 (table_cells).

|  | M | SD | 95% CI LL | 95% CI UL |
|---|---|---|---|---|
| Recall alpha CG | 2.43 | 1.49 | 2.08 | 2.77 |
| EG1 | 2.55 | 1.45 | 2.23 | 2.86 |
| EG2 | 2.62 | 1.58 | 2.22 | 3.07 |
| Recall beta CG | 2.51 | 1.56 | 2.15 | 2.87 |
| EG1 | 2.71 | 1.53 | 2.38 | 3.05 |
| EG2 | 2.70 | 1.62 | 2.26 | 3.13 |
| Recall gamma CG | 2.53 | 1.65 | 2.15 | 2.91 |
| EG1 | 2.81 | 1.75 | 2.43 | 3.19 |
| EG2 | 2.68 | 1.61 | 2.25 | 3.11 |
| Recall delta CG | 2.23 | 1.49 | 1.89 | 2.57 |
| EG1 | 2.10 | 1.29 | 1.81 | 2.38 |
| EG2 | 2.04 | 1.26 | 1.70 | 2.37 |

### TABLE E1 (p. 25) — Descriptive statistics for discussion participation of the participants.

Cells found on the page: 52/52 (table_cells).

**Panel Mentioned information in %**

**Mentioned information in %**
| Participants | CG M | CG SD | EG1 Pre- AI M | EG1 Pre- AI SD | EG1 Post- AI M | EG1 Post- AI SD | EG2 Pre- AI M | EG2 Pre- AI SD | EG2 Post- AI M | EG2 Post- AI SD |
|---|---|---|---|---|---|---|---|---|---|---|
| X | 15.76 | 18.57 | 8.10 | 9.36 | 20.40 | 10.27 | 10.00 | 12.25 | 20.00 | 13.05 |
| Y | 13.59 | 14.94 | 5.90 | 8.10 | 24.70 | 8.71 | 11.70 | 13.29 | 30.34 | 17.85 |
| Z | 17.07 | 19.69 | 5.50 | 6.79 | 18.50 | 11.41 | — | — | — | — |

**Panel Repeated information**

**Repeated information**
| Participants | CG M | CG SD | EG1 Pre- AI M | EG1 Pre- AI SD | EG1 Post- AI M | EG1 Post- AI SD | EG2 Pre- AI M | EG2 Pre- AI SD | EG2 Post- AI M | EG2 Post- AI SD |
|---|---|---|---|---|---|---|---|---|---|---|
| X | 0.21 | 0.21 | 0.03 | 0.04 | 0.22 | 0.17 | 0.05 | 0.06 | 0.31 | 0.40 |
| Y | 0.22 | 0.20 | 0.02 | 0.03 | 0.25 | 0.15 | 0.07 | 0.09 | 0.29 | 0.33 |
| Z | 0.25 | 0.28 | 0.03 | 0.04 | 0.20 | 0.14 | — | — | — | — |

*Notes:* Note: Mean (M) and standard deviation (SD) for the different participants' (X, Y, Z) discussion participation (mentioned and repeated) for pre- and post- AI participation. Values have been normalized to the number of teams in each condition.

### TABLE E2 (p. 25) — Formulas for the measure of discussion participation.

Cells found on the page: 2/2 (table_cells).

| Formula |
|---|
| Discussion participation |
| Average number of a participant's mentioned information items |
| ∑ mentioned information of a participant of a condition / number of teams of a condition (E1) |
| Average number of repetitions of all a participant's mentioned information items |
| ∑ repeated information of a participant of a condition / number of teams of a condition (E2) |

### TABLE E3 (p. 25) — Descriptive statistics for discussion focus on certain candidates.

Cells found on the page: 60/60 (table_cells).

**Panel Mentioned information in %**

**Mentioned information in %**
| Candidate | CG M | CG SD | EG1 Pre- AI M | EG1 Pre- AI SD | EG1 Post- AI M | EG1 Post- AI SD | EG2 Pre- AI M | EG2 Pre- AI SD | EG2 Post- AI M | EG2 Post- AI SD |
|---|---|---|---|---|---|---|---|---|---|---|
| Alpha | 53.48 | 17.18 | 21.60 | 8.62 | 62.40 | 13.53 | 28.18 | 17.46 | 46.82 | 19.40 |
| Beta | 43.48 | 16.50 | 19.60 | 7.68 | 68.40 | 6.80 | 22.27 | 14.86 | 24.95 | 19.58 |
| Gamma | 48.70 | 28.96 | 21.60 | 12.03 | 73.60 | 13.05 | 20.91 | 18.65 | 49.09 | 31.02 |
| Delta | 40.00 | 10.07 | 15.20 | 8.54 | 50.00 | 9.67 | 15.45 | 11.54 | 52.73 | 22.75 |

**Panel Repeated information**

**Repeated information**
| Candidate | CG M | CG SD | EG1 Pre- AI M | EG1 Pre- AI SD | EG1 Post- AI M | EG1 Post- AI SD | EG2 Pre- AI M | EG2 Pre- AI SD | EG2 Post- AI M | EG2 Post- AI SD |
|---|---|---|---|---|---|---|---|---|---|---|
| Alpha | 0.73 | 0.43 | 0.07 | 0.07 | 0.52 | 0.19 | 0.15 | 0.12 | 0.55 | 0.60 |
| Beta | 0.76 | 0.32 | 0.07 | 0.06 | 0.64 | 0.21 | 0.12 | 0.11 | 0.85 | 0.55 |
| Gamma | 0.62 | 0.70 | 0.08 | 0.10 | 1.03 | 0.54 | 0.14 | 0.17 | 0.68 | 0.58 |
| Delta | 0.63 | 0.30 | 0.06 | 0.05 | 0.48 | 0.25 | 0.04 | 0.05 | 0.78 | 0.55 |

*Notes:* Note: Mean (M) and standard deviation (SD) for the discussion focus (mentioned information and repeated information) on certain candidates and for pre- and post- AI participation. Values have been normalized to the number of teams in each condition.

### TABLE E4 (p. 25) — Formulas for the measures of discussion focus.

Cells found on the page: 2/2 (table_cells).

| Formula |
|---|
| Discussion focus |
| Average number of a candidate's mentioned information items |
| ∑ information mentioned of a candidate of a condition / number of teams of a condition (E3) |
| Average number of repetitions of all a candidate's mentioned information items |
| ∑ repeated information of a candidate of a condition / number of teams of a condition (E4) |

### TABLE E5 (p. 26) — Shapiro–Wilk and Levene test for the reported parameters in all groups.

Cells found on the page: 32/32 (table_cells).

| Parameters | Shapiro–Wilk | Levene |
|---|---|---|
| Trust in AI team members | 0.018 | 0.879 |
| Discussion intensity | < 0.001 | 0.061 |
| Shared information mentioned | 0.025 | 0.428 |
| Unshared information mentioned | 0.037 | 0.315 |
| Shared information repeated | < 0.001 | < 0.001 |
| Unshared information repeated | < 0.001 | < 0.001 |
| Timespan using AI | < 0.001 | 0.861 |
| AI prompt intensity | < 0.001 | 0.034 |
| AI repetitions | < 0.001 | < 0.001 |
| Weighting | < 0.001 | 0.497 |
| Advice | < 0.001 | 0.019 |
| Explanation | < 0.001 | 0.412 |
| Aggregation | < 0.001 | 0.033 |
| Giving AI attributes | < 0.001 | 0.062 |
| Questioning AI | < 0.001 | 0.047 |
| Prediscussion correspondence | < 0.001 | < 0.001 |

### TABLE E6 (p. 26) — Distribution of prediscussion preferences in % for all candidates.

Cells found on the page: 18/18 (table_cells).

|  | Alpha | Beta | Gamma | Delta |
|---|---|---|---|---|
| Knowledge configuration CG | 22.7 | 40.0 | 18.7 | 18.7 |
| EG1 | 17.9 | 28.6 | 27.4 | 26.2 |
| EG2 | 19.6 | 30.4 | 21.4 | 28.6 |
| Overall | 20.0 | 33.0 | 22.8 | 24.2 |

### TABLE E7 (p. 26) — Average mentioned and repeated information in all groups.

Cells found on the page: 12/12 (table_cells).

| Category | CG M | CG SD | EG1 M | EG1 SD | EG2 M | EG2 SD |
|---|---|---|---|---|---|---|
| Mentioned information in % | 46.4 | 20.1 | 79.8 | 16.1 | 69.0 | 24.2 |
| Repeated information | 0.68 | 0.47 | 0.74 | 0.44 | 0.83 | 0.58 |

### TABLE F1 (p. 27) — Formulas for the measures of intensity and shared information bias.

Cells found on the page: 9/9 (table_cells).

| Formula |
|---|
| Discussion intensity |
| Average number of a group's mentioned information items |
| ∑ mentioned information of a condition / ∑ team in condition + number team members (F1) |
| Average number of repetitions of all of a group's mentioned information items |
| ∑ repeated information of a condition / ∑ team in condition + number team members (F2) |
| Discussion intensity |
| ∑ repeated information + ∑ mentioned information / ∑ team in condition + number team members (F3) |
| Shared information bias |
| Completeness of mentioning shared information: number of shared information mentioned / total number of shared information (F4) |
| Completeness of mentioning unshared information: number of unshared information mentioned / total number of unshared information (F5) |
| Bias toward mentioning shared information: F4 / F4 + F5 (F6) |
| Repetition rate of shared information: ∑ repetiton of shared information / total number of shared infomation (F9) |
| Repetition rate of unshared information: ∑ repetiton of shared information / total number of shared infomation (F10) |
| Bias toward repeating shared information: F9 / F9 + F10 (F11) |

### Figure 1 (p. 7) — Research model.

Note: Hypotheses marked with (−) indicate a reduction. Exploratory research questions are marked with (?). The curly bracket indicates that all previous asymmetries contribute to the accuracy.

### Figure 2 (p. 11) — Heatmaps illustrating the relationship between prediscussion preferences and team decisions. (a) Controle group, (b) Experimental Group 1, and (c) Experimental Group 2.



### Figure 3 (p. 12) — Discussion intensity for each condition (a) and AI collaboration intensity (b).

Abbreviations: CG, control group; EG1, Experimental Group 1; EG2, Experimental Group 2.

### Figure 4 (p. 12) — Shared information bias (a) and effect of AI information (b).

Abbreviations: CG, control group; EG1, Experimental Group 1; EG2, Experimental Group 2.

### Figure 5 (p. 14) — Prototypical decision- making processes in the different knowledge configurations.

Abbreviations: CG, control group; EG1, Experimental Group 1; EG2, Experimental Group 2. (a–c) Different team decision- making processes. (a) The prototypical decision- making process in a human team. (b) EG1, where teams collaborated with AI with centralized knowledge. (c) EG2, where teams collaborated with AI with asymmetric knowledge.

### Figure C1 (p. 23) — Note: Translated from German to English.

We fine- tuned the API parameter temperature to 0.1 to ensure that the AI responded appropriately to the decision context. Lower temperature values typically result in more conservative and contextually appropriate responses, which is beneficial as we need the AI to adhere closely to the specific decision context and generate more predictable outputs. However, considering the generative nature of the AI, the chatbot was allowed to incorporate additional attributes mentioned during the conversation. It was not restricted to how humans interact with it, thereby enabling participants to experience the flexibility of interacting with generative AI as part of our exploratory method to create a more realistic setting.

### Figure G1 (p. 27) — Accuracy of the team decision.



### Figure G2 (p. 28) — Degree of prediscussion correspondence for the final team decision (a) and correspondence of team decisions with AI advice (b).

Note: Very high: Two participants preferred the selected candidate; high: One participant preferred the selected candidate; low: No participant preferred the selected candidate; very low: Two participants jointly preferred a different candidate.

### Numbers stated in the text

- p. 2 ✓ “To address this question, we conducted a preregistered exploratory mixed- method laboratory experiment in which 81 teams had to solve a hidden profile task (Schulz- Hardt et al. 2006) in three different knowledge configurations...” — Sample size and number of configurations.
- p. 7 ✓ “Our sample consisted of 223 students, all of whom were at least 18 years old and were fluent speakers of the conversation language (German) used in the experiment.” — Initial sample size and age requirement.
- p. 7 ✓ “We excluded eight participants due to technical errors of the AI, resulting in a final sample size of N = 215 on an individual and Nt = 81 on a team level (n = 75 and nt = 25 in CG, n = 84 and nt = 28 in EG1, and n = 56 and nt = 28 in EG2) collected in two waves (see the Supporting Information).” — Final sample size after exclusions.
- p. 7 ✓ “Eleven videos from the team discussions were excluded due to technical issues: two in the CG, three in EG1, and six in EG2.” — Number of excluded videos.
- p. 7 ✓ “Consequently, the analysis of the team discussion was based on 70 videotaped team discussions.” — Final count of videotaped discussions analyzed.
- p. 7 ✓ “Most participants (65.12%) self- identified as male with a mean age of 23.93 years (SD = 4.03) and were either bachelor (52.56%) or master students (36.74%).” — Demographic characteristics of the sample.
- p. 8 ✓ “We decided on the incentive of €3 because it balances motivation and conflict in being substantial enough to encourage student participants to actively engage and strive for an accurate decision, while being modest enough to prevent conflict.” — Incentive for correct candidate.
- p. 8 ✓ “Each team had a maximum of 30 min for discussion and was instructed not to use any additional tools.” — Time limit for team discussion.
- p. 8 ✓ “The total information set consisted of 40 attributes including 10 attributes for each candidate.” — Total number of candidate attributes.
- p. 8 ✓ “Shared information consisted of 16 attributes and included the positive attributes of the suboptimal candidates (Alpha, Beta, and Delta), the negative attributes of the optimal candidate Gamma, and one positive attribute of Gamma.” — Number of shared attributes.
- p. 8 ✓ “Unshared information consisted of 24 attributes and included the other positive attributes of Gamma, as well as the negative attributes of the suboptimal candidates Alpha, Beta, and Delta.” — Number of unshared attributes.
- p. 8 ✓ “Based on this criterion, Gamma, who had seven positive and three negative attributes, emerged as the best candidate because the other candidates had six negative and only four positive attributes.” — Positive and negative attributes for candidates.
- p. 8 ✓ “Two trained research assistants independently coded 10 randomly selected videos in an iterative process until they achieved a high level of agreement, ensuring the objectivity of the coding (Krippendorff's alpha, α = 0.91).” — Interrater reliability for video coding.
- p. 8 ✓ “After ensuring that the values for interrater reliability, according to Cohen (1988), indicated very good agreement, two trained research assistants applied the coding scheme to all discussions (approximately 22.5 h).” — Total duration of discussion coding.
- p. 8 ✓ “Additionally, we fine- tuned the API parameter temperature to 0.1 to ensure that the AI team member would respond appropriately to the decision context (see Appendix C).” — Temperature setting for the AI chatbot.
- p. 9 ✓ “These sums were normalized to the number of videotaped team discussions (nt = 23 in CG, nt = 25 in EG1, and nt = 22 in EG2) and human team members (three in EG1 and CG and two in EG2) to obtain comparable measures of the team level discussion intensity across conditions.” — Number of videotaped team discussions by group.
- p. 10 ✓ “After ensuring a high interrater reliability (Krippendorff's alpha, α = 0.77), all videos were coded by one of the coders involved in developing the coding scheme.” — Interrater reliability for AI collaboration strategies.
- p. 10 ✓ “The codes in each category were normalized to the number of video- taped team discussions in EG1 (nt = 25) and EG2 (nt = 22) and the number of humans to obtain comparable team level measures.” — Number of discussions in EG1 and EG2 for normalization.
- p. 10 ✓ “Competence had five items (e.g., “AI Alex was like a real expert in assessing the candidates,” α = 0.80), integrity three items (e.g., “AI Alex was honest,” α = 0.79), and benevolence three items (e.g., “AI Alex puts my interests first,” α = 0.67).” — Reliability of AI trust subscales.
- p. 11 ✓ “Almost all teams in the CG decided on a candidate for whom the prediscussion correspondence was very high (56.0%) or high (36.0%), indicating a strong relationship between prediscussion preferences and the final team decision.” — Prediscussion correspondence in the control group.
- p. 11 ✓ “In EG1, most teams decided on a candidate with very low prediscussion correspondence (35.71%), indicating that the centralized AI knowledge weakened the effect of prediscussion preferences on the final team decision (Hypothesis 1b).” — Prediscussion correspondence in EG1.
- p. 11 ✓ “EG2 shows a similar pattern as in the CG in that most teams decided on an alternative that at least one (67.86%) or two (17.85%) of the two team members preferred, indicating a strong influence of prediscussion preferences on the final team decision (Hypothesis 1b).” — Prediscussion correspondence in EG2.
- p. 11 ✓ “A Kruskal–Wallis test confirmed that the effect differed between the conditions (H[2] = 9.08, p = 0.01, r = 0.40).” — Effect of prediscussion preferences on final team decision across conditions.
- p. 11 ✓ “We found that 85.70% (nt = 6) of the teams in the CG and 100% (nt = 8) of the teams in EG2 that made accurate team decisions had at least one team member with a prediscussion preference for Gamma.” — Accurate team decisions related to prediscussion preference for Gamma.
- p. 11 ✓ “Correct decisions in CG (χ2[1] = 6.87, p = 0.009, φ = 0.52) and EG2 (χ2[1] = 17.31, p < 0.001, φ = 0.79) were significantly related to prediscussion preferences for Gamma.” — Correlation between correct decisions and prediscussion preferences in CG and EG2.
- p. 11 ✓ “This is not the case in EG1 (χ2[1] = 0.49, p = 0.48), showing that the reliance on prediscussion preferences is mitigated in EG1, indicating a higher negotiation focus in CG and EG2, supporting our Hypothesis 1b.” — Correlation between correct decisions and prediscussion preferences in EG1.
- p. 11 ✓ “The overall discussion intensity was highest in EG2 (M = 0.78, SD = 0.42), followed by EG1 (M = 0.52, SD = 0.21), with the lowest discussion intensity in CG (M = 0.38, SD = 0.22).” — Overall discussion intensity across groups.
- p. 12 ✓ “In both EG1 (Z = 4.84, p < 0.001, r = 0.77) and EG2 (Z = 5.51, p < 0.001, r = 0.87), we observed a significant increase in discussion intensity after the utilization of the AI team member.” — Increase in discussion intensity post-AI utilization.
- p. 12 ✓ “Comparing the discussion of shared information, we found that EG2 (M = 86.08%, SD = 14.05%, r = 0.52) mentioned the most shared information, followed by EG1 (M = 81.50%, SD = 17.08%, r = 0.45), whereas the CG mentioned the least shared information (M = 57.61%, SD = 20.36%).” — Discussion of shared information across groups.
- p. 12 ✓ “Similarly, most shared information was repeated by EG2 (M = 0.49, SD = 0.27), followed by EG1 (M = 0.29, SD = 0.20), and the CG (M = 0.29, SD = 0.16).” — Repetition of shared information across groups.
- p. 12 ✓ “These differences were significant (H[2] = 8.11, p = 0.017), with EG2 repeating more shared information than EG1 (r = 0.45) and CG (r = 0.42).” — Statistical significance of shared information repetition differences.
- p. 12 ✓ “Exploring the discussion of unshared information, we found that teams in EG1 (M = 78.67%, SD = 15.78%, r = 0.66) and EG2 (M = 57.58%, SD = 22.87%, r = 0.73) mentioned significantly more unshared information than teams in CG (M = 38.95%, SD = 16.89%; H[2] = 31.14, p < 0.001).” — Mentioning of unshared information across groups.
- p. 12 ✓ “Similarly, the most unshared information was repeated in EG2 (M = 0.72, SD = 0.61), followed by EG1 (M = 0.65, SD = 0.25), and CG (M = 0.55, SD = 0.44), with EG2 having repeated significantly more unshared information than CG (Z = −14.08, p = 0.02, r = 0.33).” — Repetition of unshared information across groups.
- p. 12 ✓ “The bias toward mentioning shared information was lowest in EG1 (50.88%), whereas EG2 (59.92%) showed a similar bias toward mentioning shared information as CG (59.66%).” — Bias toward mentioning shared information across groups.
- p. 12 ✓ “However, the bias toward repeating shared information in EG2 (57.95%) was at a similar level as in EG1.” — Bias toward repeating shared information in EG2.
- p. 13 ✓ “However, compared to EG1, EG2 demonstrated a significantly higher mean for the categories “questioning AI” (U = 360, Z = 2.27, p = 0.023, r = 0.33) and “seeking advice” (U = 376.5, p = 0.009, r = 0.38).” — Differences in AI collaboration strategies between EG1 and EG2.
- p. 13 ✓ “Teams in EG1 were significantly more likely to accept the AI's recommendation (79.19%, nt = 19) than teams in EG2 (40.90%, nt = 9; χ2[1] = 7.05, p = 0.008, φ = 0.39).” — Acceptance rate of AI advice in EG1 vs EG2.
- p. 13 ✓ “In contrast, 85.71% of the teams in EG2 decided on a candidate in line with their prediscussion preferences and tended to reject the AI suggestions more often than EG1, indicating that humans tended to treat human preferences and AI suggestions differently depending on the knowledge configuration of the AI.” — Prediscussion preference reliance in EG2.
- p. 13 ✓ “Teams in EG2 (M = 11.32, SD = 9.51) collaborated with the AI notably more intensely than teams in EG1 (M = 7.79, SD = 3.68) (Figure 3b).” — AI collaboration intensity in EG2 vs EG1.
- p. 13 ✓ “Despite a moderate effect size, the difference did not reach the conventional level of statistical significance in the nonparametric test (U = 288, Z = −1.71, p = 0.087, r = 0.23).” — Statistical test for AI collaboration intensity difference.
- p. 13 ✓ “We found that in EG1, 81.82% of the teams (nt = 18) who received the AI's full information set decided on the correct candidate (χ2[1] = 9.18, p = 0.002, φ = 0.572).” — Decision accuracy in EG1 when full information set was received.
- p. 13 ✓ “Conversely, in EG2, only 22.73% of the teams (nt = 5) selected the correct candidate when the AI team member provided its complete information set (χ2[1] = 1.72, p = 0.19, φ = −0.25).” — Decision accuracy in EG2 when full information set was received.
- p. 13 ✓ “The AI team member had to repeat its information more often in EG2 (M = 2.22, SD = 0.38) than in EG1 (M = 1.42, SD = 0.15) (U = 8.00, Z = −6.56, p < 0.001, r = 0.83).” — Repetition of AI information in EG2 vs EG1.
- p. 13 ✓ “Results of a Kruskal–Wallis test revealed that unshared AI information (Profile Z) was more intensely discussed in EG2 (M = 1.01, SD = 0.42) compared to the CG (M = 0.34, SD = 0.26, p < 0.001, r = 0.85) and EG1 (M = 0.45, SD = 0.14, p = 0.003, r = 0.53; H[2] = 11.77, p = 0.003).” — Discussion intensity of unshared AI information across groups.
- p. 13 ✓ “Moreover, unshared AI information was also more intensely discussed within EG2 (M = 1.01, SD = 0.42) compared to unshared information in the other profiles, Y (M = 0.58, SD = 0.21) and X (M = 0.36, SD = 0.18) (H[2] = 9.60, p = 0.008, r = 0.63).” — Discussion intensity of unshared AI information compared to other profiles within EG2.
- p. 13 ✓ “The post hoc Tukey test indicated differences for X and Y (X vs. Z: p < 0.001, 95% CI [0.29, 1.02]; Y vs. Z: p = 0.02, 95% CI [0.07, 0.80]).” — Post hoc comparisons of unshared information discussion within EG2.
- p. 13 ✓ “Answering RQ3, we found that trust in the AI team member was significantly lower in EG2 (M = 3.21, SD = 0.61) than in EG1 (M = 3.47, SD = 0.58) (U = 1696.50, Z = −2.70, p = 0.007).” — Trust in the AI team member in EG2 vs EG1.
- p. 13 ✓ “The highest accuracy rate was observed in EG1, where 67.85% (nt = 19) of the teams selected the correct candidate.” — Accuracy rate in EG1.
- p. 13 ✓ “In contrast, EG2 had an accuracy rate of 28.60% (nt = 8), and the CG achieved only 28.00% (nt = 7)—which is roughly equivalent to the guessing probability.” — Accuracy rate in EG2 and CG.
- p. 13 ✓ “Teams in EG1 were significantly more likely to select the correct candidate compared to those in EG2 and CG, χ2(2) = 11.77, p = 0.003, φ = 0.38.” — Statistical test for difference in accuracy rates across groups.
- p. 26 ✓ “A χ2- test demonstrated that there is no significant relationship between the experimental group and the preference for a certain candidate (χ2[6] = 5.11, p = 0.53, φ = 0.15).” — Statistical test for relationship between group and prediscussion preference.
- p. 26 ✓ “Before assessing the AI use intensity, we controlled to ensure that teams in EG1 (M = 3.56, SD = 2.53) and EG2 (M = 4.11, SD = 2.56) did not differ in how fast they incorporated the AI into the team discussion (U = 249.500, Z = −0.31 p = 0.76).” — Speed of incorporating AI into team discussion in EG1 and EG2.
- p. 28 ✓ “Interestingly, participants perceived AI as a tool (M = 4.17, SD = 0.85) rather than as a team member (M = 2.42, SD = 1.22).” — Participants' perception of AI as a tool vs. team member.
- p. 28 ✓ “This test revealed that these differences are statistically significant, with a test statistic of Z = −9.28 and a p value of less than 0.001.” — Wilcoxon signed-rank test for perception of AI.

## c. The estimates mapped to the estimands

### est_corr_T1_C — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on team level correspondence of participants' prediscussion preferences with the final team decision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_corr_T1_C_1 | main | text | Kruskal-Wallis post hoc test |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.01 | p = 0.01 |  |  | p. 11 ✓ “A post hoc analysis revealed that the effect of prediscussion preferences on the final team decision is significantly lower in EG1 than in the CG (p = 0.01).” |  |

*Why est_corr_T1_C_1 is the main estimate:* Main text evaluation of hypothesis 1b

### est_corr_T2_C — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on team level correspondence of participants' prediscussion preferences with the final team decision.

*No estimate mapped.*

### est_corr_T1_T2 — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Experimental Group 2 (EG2) on team level correspondence of participants' prediscussion preferences with the final team decision.

*No estimate mapped.*

### est_disc_T1_C — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on team level discussion intensity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_disc_T1_C_1 | main | text | Kruskal-Wallis post hoc test |  | 0.38 | 0.22 |  | 0.52 | 0.21 |  | r = 0.30 | 0.3 | other | r |  |  |  |  |  |  | p. 11 ✓ “The overall discussion intensity was highest in EG2 (M = 0.78, SD = 0.42), followed by EG1 (M = 0.52, SD = 0.21), with the lowest discussion intensity in CG (M = 0.38, SD = 0.22). [...] Additionally, EG1 discussed significantly more information than CG (r = 0.30).” |  |

*Why est_disc_T1_C_1 is the main estimate:* Main text result for hypothesis 1a

### est_disc_T2_C — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on team level discussion intensity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_disc_T2_C_1 | main | text | Kruskal-Wallis post hoc test |  | 0.38 | 0.22 |  | 0.78 | 0.42 |  | r = 0.59 | 0.59 | other | r |  |  |  |  |  |  | p. 11 ✓ “The overall discussion intensity was highest in EG2 (M = 0.78, SD = 0.42), followed by EG1 (M = 0.52, SD = 0.21), with the lowest discussion intensity in CG (M = 0.38, SD = 0.22). [...] A post hoc analysis showed that EG2 discussed significantly more information than EG1 (r = 0.29) and CG (r = 0.59).” |  |

*Why est_disc_T2_C_1 is the main estimate:* Main text result for hypothesis 1a

### est_disc_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on team level discussion intensity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_disc_T2_T1_1 | main | text | Kruskal-Wallis post hoc test |  | 0.52 | 0.21 |  | 0.78 | 0.42 |  | r = 0.29 | 0.29 | other | r |  |  |  |  |  |  | p. 11 ✓ “The overall discussion intensity was highest in EG2 (M = 0.78, SD = 0.42), followed by EG1 (M = 0.52, SD = 0.21) [...] A post hoc analysis showed that EG2 discussed significantly more information than EG1 (r = 0.29)” |  |

*Why est_disc_T2_T1_1 is the main estimate:* Main text comparison of variants

### est_disc_prepost_T1 — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus EG1 Pre-AI on team level discussion intensity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_disc_prepost_T1_1 | main | text | Wilcoxon test for within-group change |  |  |  |  |  |  |  | r = 0.77 | 0.77 | other | r |  |  |  | < 0.001 | Z = 4.84 |  | p. 12 ✓ “In both EG1 (Z = 4.84, p < 0.001, r = 0.77) and EG2 (Z = 5.51, p < 0.001, r = 0.87), we observed a significant increase in discussion intensity after the utilization of the AI team member.” |  |

*Why est_disc_prepost_T1_1 is the main estimate:* Reported manipulation check for AI impact

### est_disc_prepost_T2 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus EG2 Pre-AI on team level discussion intensity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_disc_prepost_T2_1 | main | text | Wilcoxon test for within-group change |  |  |  |  |  |  |  | r = 0.87 | 0.87 | other | r |  |  |  | < 0.001 | Z = 5.51 |  | p. 12 ✓ “In both EG1 (Z = 4.84, p < 0.001, r = 0.77) and EG2 (Z = 5.51, p < 0.001, r = 0.87), we observed a significant increase in discussion intensity after the utilization of the AI team member.” |  |

*Why est_disc_prepost_T2_1 is the main estimate:* Reported manipulation check for AI impact

### est_shared_mention_T1_C — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on completeness of mentioning shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_shared_mention_T1_C_1 | main | text | Kruskal-Wallis post hoc test |  | 57.61 | 20.36 |  | 81.5 | 17.08 |  | r = 0.45 | 0.45 | other | r |  |  |  |  |  |  | p. 12 ✓ “Comparing the discussion of shared information, we found that EG2 (M = 86.08%, SD = 14.05%, r = 0.52) mentioned the most shared information, followed by EG1 (M = 81.50%, SD = 17.08%, r = 0.45), whereas the CG mentioned the least shared information (M = 57.61%, SD = 20.36%).” |  |

*Why est_shared_mention_T1_C_1 is the main estimate:* Main text evaluation of hypothesis 2a

### est_shared_mention_T2_C — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on completeness of mentioning shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_shared_mention_T2_C_1 | main | text | Kruskal-Wallis post hoc test |  | 57.61 | 20.36 |  | 86.08 | 14.05 |  | r = 0.52 | 0.52 | other | r |  |  |  |  |  |  | p. 12 ✓ “Comparing the discussion of shared information, we found that EG2 (M = 86.08%, SD = 14.05%, r = 0.52) mentioned the most shared information... whereas the CG mentioned the least shared information (M = 57.61%, SD = 20.36%).” |  |

*Why est_shared_mention_T2_C_1 is the main estimate:* Main text evaluation of hypothesis 2a

### est_shared_mention_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on completeness of mentioning shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_shared_mention_T2_T1_1 | main | text | Descriptive difference between variants |  | 81.5 | 17.08 |  | 86.08 | 14.05 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Comparing the discussion of shared information, we found that EG2 (M = 86.08%, SD = 14.05%, r = 0.52) mentioned the most shared information, followed by EG1 (M = 81.50%, SD = 17.08%, r = 0.45)” |  |

*Why est_shared_mention_T2_T1_1 is the main estimate:* Main text comparison of variants

### est_unshared_mention_T1_C — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on completeness of mentioning unshared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_unshared_mention_T1_C_1 | main | text | Kruskal-Wallis post hoc test |  | 38.95 | 16.89 |  | 78.67 | 15.78 |  | r = 0.66 | 0.66 | other | r |  |  |  |  |  |  | p. 12 ✓ “Exploring the discussion of unshared information, we found that teams in EG1 (M = 78.67%, SD = 15.78%, r = 0.66) and EG2 (M = 57.58%, SD = 22.87%, r = 0.73) mentioned significantly more unshared information than teams in CG (M = 38.95%, SD = 16.89%; H[2] = 31.14, p < 0.001).” |  |

*Why est_unshared_mention_T1_C_1 is the main estimate:* Main text evaluation of hypothesis

### est_unshared_mention_T2_C — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on completeness of mentioning unshared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_unshared_mention_T2_C_1 | main | text | Kruskal-Wallis post hoc test |  | 38.95 | 16.89 |  | 57.58 | 22.87 |  | r = 0.73 | 0.73 | other | r |  |  |  |  |  |  | p. 12 ✓ “Exploring the discussion of unshared information, we found that teams in EG1 (M = 78.67%, SD = 15.78%, r = 0.66) and EG2 (M = 57.58%, SD = 22.87%, r = 0.73) mentioned significantly more unshared information than teams in CG (M = 38.95%, SD = 16.89%; H[2] = 31.14, p < 0.001).” |  |

*Why est_unshared_mention_T2_C_1 is the main estimate:* Main text evaluation of hypothesis

### est_unshared_mention_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on completeness of mentioning unshared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_unshared_mention_T2_T1_1 | main | text | Descriptive difference between variants |  | 78.67 | 15.78 |  | 57.58 | 22.87 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Exploring the discussion of unshared information, we found that teams in EG1 (M = 78.67%, SD = 15.78%, r = 0.66) and EG2 (M = 57.58%, SD = 22.87%, r = 0.73)” |  |

*Why est_unshared_mention_T2_T1_1 is the main estimate:* Main text comparison of variants

### est_shared_repeat_T1_C — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on repetition rate of shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_shared_repeat_T1_C_1 | main | text | Descriptive difference |  | 0.29 | 0.16 |  | 0.29 | 0.2 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Similarly, most shared information was repeated by EG2 (M = 0.49, SD = 0.27), followed by EG1 (M = 0.29, SD = 0.20), and the CG (M = 0.29, SD = 0.16).” |  |

*Why est_shared_repeat_T1_C_1 is the main estimate:* Main text evaluation of hypothesis 2a

### est_shared_repeat_T2_C — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on repetition rate of shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_shared_repeat_T2_C_1 | main | text | Kruskal-Wallis post hoc test |  | 0.29 | 0.16 |  | 0.49 | 0.27 |  | r = 0.42 | 0.42 | other | r |  |  |  |  |  |  | p. 12 ✓ “Similarly, most shared information was repeated by EG2 (M = 0.49, SD = 0.27), followed by EG1 (M = 0.29, SD = 0.20), and the CG (M = 0.29, SD = 0.16). [...] with EG2 repeating more shared information than EG1 (r = 0.45) and CG (r = 0.42).” |  |

*Why est_shared_repeat_T2_C_1 is the main estimate:* Main text evaluation of hypothesis 2a

### est_shared_repeat_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on repetition rate of shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_shared_repeat_T2_T1_1 | main | text | Kruskal-Wallis post hoc test |  | 0.29 | 0.2 |  | 0.49 | 0.27 |  | r = 0.45 | 0.45 | other | r |  |  |  |  |  |  | p. 12 ✓ “Similarly, most shared information was repeated by EG2 (M = 0.49, SD = 0.27), followed by EG1 (M = 0.29, SD = 0.20) [...] with EG2 repeating more shared information than EG1 (r = 0.45)” |  |

*Why est_shared_repeat_T2_T1_1 is the main estimate:* Main text comparison of variants

### est_unshared_repeat_T1_C — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on repetition rate of unshared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_unshared_repeat_T1_C_1 | main | text | Descriptive difference |  | 0.55 | 0.44 |  | 0.65 | 0.25 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Similarly, the most unshared information was repeated in EG2 (M = 0.72, SD = 0.61), followed by EG1 (M = 0.65, SD = 0.25), and CG (M = 0.55, SD = 0.44)” |  |

*Why est_unshared_repeat_T1_C_1 is the main estimate:* Main text evaluation of hypothesis

### est_unshared_repeat_T2_C — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on repetition rate of unshared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_unshared_repeat_T2_C_1 | main | text | Wilcoxon signed-rank test |  | 0.55 | 0.44 |  | 0.72 | 0.61 |  | r = 0.33 | 0.33 | other | r |  |  | 0.02 | p = 0.02 | Z = -14.08 |  | p. 12 ✓ “Similarly, the most unshared information was repeated in EG2 (M = 0.72, SD = 0.61)... and CG (M = 0.55, SD = 0.44), with EG2 having repeated significantly more unshared information than CG (Z = −14.08, p = 0.02, r = 0.33).” |  |

*Why est_unshared_repeat_T2_C_1 is the main estimate:* Main text evaluation of hypothesis

### est_unshared_repeat_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on repetition rate of unshared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_unshared_repeat_T2_T1_1 | main | text | Descriptive difference |  | 0.65 | 0.25 |  | 0.72 | 0.61 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Similarly, the most unshared information was repeated in EG2 (M = 0.72, SD = 0.61), followed by EG1 (M = 0.65, SD = 0.25)” |  |

*Why est_unshared_repeat_T2_T1_1 is the main estimate:* Main text comparison of variants

### est_bias_mention_T1_C — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on bias toward mentioning shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_bias_mention_T1_C_1 | main | text | Descriptive difference |  | 59.66 |  |  | 50.88 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “The bias toward mentioning shared information was lowest in EG1 (50.88%), whereas EG2 (59.92%) showed a similar bias toward mentioning shared information as CG (59.66%).” |  |

*Why est_bias_mention_T1_C_1 is the main estimate:* Main text evaluation of hypothesis 2a

### est_bias_mention_T2_C — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on bias toward mentioning shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_bias_mention_T2_C_1 | main | text | Descriptive difference |  | 59.66 |  |  | 59.92 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “The bias toward mentioning shared information was lowest in EG1 (50.88%), whereas EG2 (59.92%) showed a similar bias toward mentioning shared information as CG (59.66%).” |  |

*Why est_bias_mention_T2_C_1 is the main estimate:* Main text evaluation of hypothesis 2a

### est_bias_mention_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on bias toward mentioning shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_bias_mention_T2_T1_1 | main | text | Descriptive difference |  | 50.88 |  |  | 59.92 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “The bias toward mentioning shared information was lowest in EG1 (50.88%), whereas EG2 (59.92%) showed a similar bias toward mentioning shared information as CG (59.66%).” |  |

*Why est_bias_mention_T2_T1_1 is the main estimate:* Main text comparison of variants

### est_bias_repeat_T1_C — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on bias toward repeating shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_bias_repeat_T1_C_1 | main | text | Descriptive difference |  | 61.45 |  |  | 57.24 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “It was still the lowest in EG1 (57.24%) and highest in CG (61.45%).” |  |

*Why est_bias_repeat_T1_C_1 is the main estimate:* Main text evaluation of hypothesis 2a

### est_bias_repeat_T2_C — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on bias toward repeating shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_bias_repeat_T2_C_1 | main | text | Descriptive difference |  | 61.45 |  |  | 57.95 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “However, the bias toward repeating shared information in EG2 (57.95%) was at a similar level as in EG1. [...] It was still the lowest in EG1 (57.24%) and highest in CG (61.45%).” |  |

*Why est_bias_repeat_T2_C_1 is the main estimate:* Main text evaluation of hypothesis 2a

### est_bias_repeat_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on bias toward repeating shared information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_bias_repeat_T2_T1_1 | main | text | Descriptive difference |  | 57.24 |  |  | 57.95 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “However, the bias toward repeating shared information in EG2 (57.95%) was at a similar level as in EG1.” |  |

*Why est_bias_repeat_T2_T1_1 is the main estimate:* Main text comparison of variants

### est_strat_weight_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Weighting N strategy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_strat_weight_T2_T1_1 | main | Table 1, col EG1 M / EG2 M, row WeightingN | Descriptive comparison |  | 1.0 | 0.82 |  | 1.02 | 0.72 |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “WeightingN” |  |

*Why est_strat_weight_T2_T1_1 is the main estimate:* Descriptive statistics presented as main support

### est_strat_advice_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Seeking advice N strategy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_strat_advice_T2_T1_1 | main | Table 1, col EG1 M / EG2 M, row Seeking advice N | Mann-Whitney U test |  | 0.32 | 0.37 |  | 0.93 | 0.95 |  | r = 0.38 | 0.38 | other | r |  |  | 0.009 | p = 0.009 | U = 376.5 |  | p. 10 ✓ “Seeking advice N” | p. 13 ✓ “However, compared to EG1, EG2 demonstrated a significantly higher mean for the categories “questioning AI” (U = 360, Z = 2.27, p = 0.023, r = 0.33) and “seeking advice” (U = 376.5, p = 0.009, r = 0.38).” |

*Why est_strat_advice_T2_T1_1 is the main estimate:* Main text evaluation of hypothesis on strategy

### est_strat_quest_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Questioning AI N strategy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_strat_quest_T2_T1_1 | main | Table 1, col EG1 M / EG2 M, row Questioning AI N | Mann-Whitney U test |  | 0.35 | 0.58 |  | 0.9 | 0.98 |  | r = 0.33 | 0.33 | other | r |  |  | 0.023 | p = 0.023 | Z = 2.27 |  | p. 10 ✓ “Questioning AI N” | p. 13 ✓ “However, compared to EG1, EG2 demonstrated a significantly higher mean for the categories “questioning AI” (U = 360, Z = 2.27, p = 0.023, r = 0.33) and “seeking advice” (U = 376.5, p = 0.009, r = 0.38).” |

*Why est_strat_quest_T2_T1_1 is the main estimate:* Main text evaluation of hypothesis on strategy

### est_strat_expl_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Explanation P strategy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_strat_expl_T2_T1_1 | main | Table 1, col EG1 M / EG2 M, row ExplanationP | Descriptive comparison |  | 0.13 | 0.29 |  | 0.17 | 0.29 |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “ExplanationP” |  |

*Why est_strat_expl_T2_T1_1 is the main estimate:* Descriptive statistics presented as main support

### est_strat_agg_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Aggregation P strategy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_strat_agg_T2_T1_1 | main | Table 1, col EG1 M / EG2 M, row AggregationP | Descriptive comparison |  | 0.6 | 0.41 |  | 0.88 | 1.01 |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “AggregationP” |  |

*Why est_strat_agg_T2_T1_1 is the main estimate:* Descriptive statistics presented as main support

### est_strat_attr_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Giving AI attributes P strategy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_strat_attr_T2_T1_1 | main | Table 1, col EG1 M / EG2 M, row Giving AI attributes P | Descriptive comparison |  | 0.13 | 0.37 |  | 0.36 | 0.55 |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Giving AI attributes P” |  |

*Why est_strat_attr_T2_T1_1 is the main estimate:* Descriptive statistics presented as main support

### est_accept_T1_T2 — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Experimental Group 2 (EG2) on acceptance rate of AI advice.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_accept_T1_T2_1 | main | text | Chi-square test of proportions |  | 40.9 |  |  | 79.19 |  |  | φ = 0.39 | 0.39 | other | phi |  |  | 0.008 | p = 0.008 | χ2[1] = 7.05 |  | p. 13 ✓ “Teams in EG1 were significantly more likely to accept the AI's recommendation (79.19%, nt = 19) than teams in EG2 (40.90%, nt = 9; χ2[1] = 7.05, p = 0.008, φ = 0.39).” |  |

*Why est_accept_T1_T2_1 is the main estimate:* Main text evaluation of hypothesis on AI acceptance

### est_collab_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on AI collaboration intensity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_collab_T2_T1_1 | main | text | Mann-Whitney U test |  | 7.79 | 3.68 |  | 11.32 | 9.51 |  | r = 0.23 | 0.23 | other | r |  |  | 0.087 | p = 0.087 | Z = -1.71 |  | p. 13 ✓ “Teams in EG2 (M = 11.32, SD = 9.51) collaborated with the AI notably more intensely than teams in EG1 (M = 7.79, SD = 3.68) (Figure 3b). Despite a moderate effect size, the difference did not reach the conventional level of statistical significance in the nonparametric test (U = 288, Z = −1.71, p = 0.087, r = 0.23).” |  |

*Why est_collab_T2_T1_1 is the main estimate:* Main text evaluation of AI collaboration intensity

### est_rep_ai_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Repetition of AI information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_rep_ai_T2_T1_1 | main | text | Mann-Whitney U test |  | 1.42 | 0.15 |  | 2.22 | 0.38 |  | r = 0.83 | 0.83 | other | r |  |  |  | p < 0.001 | Z = -6.56 |  | p. 13 ✓ “The AI team member had to repeat its information more often in EG2 (M = 2.22, SD = 0.38) than in EG1 (M = 1.42, SD = 0.15) (U = 8.00, Z = −6.56, p < 0.001, r = 0.83).” |  |

*Why est_rep_ai_T2_T1_1 is the main estimate:* Main text evaluation of AI collaboration

### est_disc_ai_T2_C — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on Discussion of unshared AI information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_disc_ai_T2_C_1 | main | text | Kruskal-Wallis post hoc test |  | 0.34 | 0.26 |  | 1.01 | 0.42 |  | r = 0.85 | 0.85 | other | r |  |  |  | p < 0.001 |  |  | p. 13 ✓ “Results of a Kruskal–Wallis test revealed that unshared AI information (Profile Z) was more intensely discussed in EG2 (M = 1.01, SD = 0.42) compared to the CG (M = 0.34, SD = 0.26, p < 0.001, r = 0.85)” |  |

*Why est_disc_ai_T2_C_1 is the main estimate:* Main text comparison on unshared AI discussion

### est_disc_ai_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on Discussion of unshared AI information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_disc_ai_T2_T1_1 | main | text | Kruskal-Wallis post hoc test |  | 0.45 | 0.14 |  | 1.01 | 0.42 |  | r = 0.53 | 0.53 | other | r |  |  | 0.003 | p = 0.003 |  |  | p. 13 ✓ “unshared AI information (Profile Z) was more intensely discussed in EG2 (M = 1.01, SD = 0.42) compared to [...] EG1 (M = 0.45, SD = 0.14, p = 0.003, r = 0.53; H[2] = 11.77, p = 0.003).” |  |

*Why est_disc_ai_T2_T1_1 is the main estimate:* Main text comparison on unshared AI discussion

### est_disc_ai_T1_C — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on Discussion of unshared AI information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_disc_ai_T1_C_1 | main | text | Descriptive difference |  | 0.34 | 0.26 |  | 0.45 | 0.14 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Results of a Kruskal–Wallis test revealed that unshared AI information (Profile Z) was more intensely discussed in EG2 [...] compared to the CG (M = 0.34, SD = 0.26, p < 0.001, r = 0.85) and EG1 (M = 0.45, SD = 0.14, p = 0.003, r = 0.53; H[2] = 11.77, p = 0.003).” |  |

*Why est_disc_ai_T1_C_1 is the main estimate:* Main text comparison on unshared AI discussion

### est_trust_T1_T2 — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Experimental Group 2 (EG2) on Trust in the AI team member.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_trust_T1_T2_1 | main | text | Mann-Whitney U test |  | 3.21 | 0.61 |  | 3.47 | 0.58 |  |  |  |  |  |  |  | 0.007 | p = 0.007 | Z = -2.70 |  | p. 13 ✓ “Answering RQ3, we found that trust in the AI team member was significantly lower in EG2 (M = 3.21, SD = 0.61) than in EG1 (M = 3.47, SD = 0.58) (U = 1696.50, Z = −2.70, p = 0.007).” |  |

*Why est_trust_T1_T2_1 is the main estimate:* Main text evaluation of trust in AI

### est_acc_T1_C — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on Decision accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_T1_C_1 | main | text | Descriptive comparison |  | 28.0 |  |  | 67.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “The highest accuracy rate was observed in EG1, where 67.85% (nt = 19) of the teams selected the correct candidate. [...] and the CG achieved only 28.00%” |  |

*Why est_acc_T1_C_1 is the main estimate:* Main text evaluation of accuracy rates

### est_acc_T2_C — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on Decision accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_T2_C_1 | main | text | Descriptive comparison |  | 28.0 |  |  | 28.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “In contrast, EG2 had an accuracy rate of 28.60% (nt = 8), and the CG achieved only 28.00% (nt = 7)” |  |

*Why est_acc_T2_C_1 is the main estimate:* Main text evaluation of accuracy rates

### est_acc_T1_T2 — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Experimental Group 2 (EG2) on Decision accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_T1_T2_1 | main | text | Descriptive comparison |  | 28.6 |  |  | 67.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “The highest accuracy rate was observed in EG1, where 67.85% (nt = 19) of the teams selected the correct candidate. In contrast, EG2 had an accuracy rate of 28.60% (nt = 8)” |  |

*Why est_acc_T1_T2_1 is the main estimate:* Main text evaluation of accuracy rates

### est_recall_T1_C — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Control Group (CG) on ability to remember candidate information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_recall_T1_C_1 | main | TABLE D3, col M, row Recall alpha EG1 vs CG | Descriptive comparison |  | 2.43 | 1.49 |  | 2.55 | 1.45 |  |  |  |  |  |  |  |  |  |  |  | p. 24 ✓ “Recall alpha CG 2.43 1.49” |  |

*Why est_recall_T1_C_1 is the main estimate:* Main text evaluation of recall check

### est_recall_T2_C — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Control Group (CG) on ability to remember candidate information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_recall_T2_C_1 | main | TABLE D3, col M, row Recall alpha EG2 vs CG | Descriptive comparison |  | 2.43 | 1.49 |  | 2.62 | 1.58 |  |  |  |  |  |  |  |  |  |  |  | p. 24 ✓ “Recall alpha CG 2.43 1.49” |  |

*Why est_recall_T2_C_1 is the main estimate:* Main text evaluation of recall check

### est_recall_T2_T1 — In Hidden profile team decision-making task, Experimental Group 2 (EG2) versus Experimental Group 1 (EG1) on ability to remember candidate information.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_recall_T2_T1_1 | main | TABLE D3, col M, row Recall alpha EG2 vs EG1 | Descriptive comparison |  | 2.55 | 1.45 |  | 2.62 | 1.58 |  |  |  |  |  |  |  |  |  |  |  | p. 24 ✓ “Recall alpha EG1 2.55 1.45” |  |

*Why est_recall_T2_T1_1 is the main estimate:* Main text evaluation of recall check

### est_perception_T1_T2 — In Hidden profile team decision-making task, Experimental Group 1 (EG1) versus Experimental Group 2 (EG2) on perception of AI as a tool or team member.

*No estimate mapped.*

### Estimands without a number

- est_corr_T2_C: Text says 'EG2 shows a similar pattern as in the CG' but prints no number for the pairwise comparison.
- est_corr_T1_T2: Implies difference but prints no number for the pairwise comparison.
- est_unshared_mention_T2_T1: No pairwise effect size is reported for EG1 vs EG2.
- est_perception_T1_T2: Text states 'did not differ (p > 0.05)' but provides no specific effect value.

### Effect estimates in the exhibits that belong to no estimand

- TABLE E7, Mentioned information in % / Repeated information: Discussion intensity
- TABLE E5, Shapiro–Wilk and Levene test for the reported parameters in all groups: Normality and homogeneity checks

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "team" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 215 (p. 7 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| preregistration_id | "https://osf.io/wqdum?view_only=5d9cf99e66314023af1e428b9fe26feb" (p. 26 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 8 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The experiment investigates team decision-making in a hidden profile task using a lab RCT design. Teams received €12 per participant and a bonus for correct decisions." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Hidden profile team decision-making task" |
| task_label | "analytical_problem_solving" (p. 8 ✓) |
| soc_major_group | "13" (p. 8 ✓) |
| task_structure | "closed" (p. 8 ✓) |
| task_embodiment | "co_present" (p. 8 ✓) |
| task_notes | "Participants worked in teams to select the best airline pilot candidate based on distributed information profiles. In EG1 and EG2, teams interacted with an AI chatbot via a laptop during the discussion." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Group (CG)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "student teams of three" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Germany"] (p. 7 ✓) |
| n_arm | 75 (p. 7 ✓) |
| arm_description | "human teams with asymmetric knowledge without AI participation" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental Group 1 (EG1)" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "student teams of three" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Germany"] (p. 7 ✓) |
| n_arm | 84 (p. 7 ✓) |
| arm_description | "human teams with asymmetric knowledge collaborating with AI team members that have centralized knowledge" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5-turbo-0301" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Experimental Group 2 (EG2)" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "student teams of two" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Germany"] (p. 7 ✓) |
| n_arm | 56 (p. 7 ✓) |
| arm_description | "human teams with asymmetric knowledge collaborating with AI team members that have asymmetric knowledge" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5-turbo-0301" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "EG1 Pre-AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 9 ✓) |
| sample_population | "student teams of three" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Germany"] (p. 7 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "discussion before the AI team member was included" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "EG2 Pre-AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 8 ✓) |
| sample_population | "student teams of two" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["Germany"] (p. 7 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "discussion before the AI team member was included" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 5 arm(s), 76 result row(s) (33 reference-arm rows, 76 marked main). Quotes found: 189/189.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | team level correspondence of participants' prediscussion preferences with the final team decision | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | team level correspondence of participants' prediscussion preferences with the final team decision | full sample |  | main | ✓ |  |  |  |  |  | 0.01 | text |
| T1 | C |  | team level discussion intensity | full sample |  | reference | ✓ |  | 0.38 | 0.22 |  |  |  | text |
| T1 | T1 | C | team level discussion intensity | full sample |  | main | ✓ |  | 0.52 | 0.21 | r = 0.30 |  |  | text |
| T1 | T2 | C | team level discussion intensity | full sample |  | main | ✓ |  | 0.78 | 0.42 | r = 0.59 |  |  | text |
| T1 | T1 |  | team level discussion intensity | full sample |  | reference | ✓ |  | 0.52 | 0.21 |  |  |  | text |
| T1 | T2 | T1 | team level discussion intensity | full sample |  | main | ✓ |  | 0.78 | 0.42 | r = 0.29 |  |  | text |
| T1 | C2 |  | team level discussion intensity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | team level discussion intensity | full sample |  | main | ✓ |  |  |  | r = 0.77 |  | < 0.001 | text |
| T1 | C3 |  | team level discussion intensity | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C3 | team level discussion intensity | full sample |  | main | ✓ |  |  |  | r = 0.87 |  | < 0.001 | text |
| T1 | C |  | completeness of mentioning shared information | full sample |  | reference | ✓ |  | 57.61 | 20.36 |  |  |  | text |
| T1 | T1 | C | completeness of mentioning shared information | full sample |  | main | ✓ |  | 81.5 | 17.08 | r = 0.45 |  |  | text |
| T1 | T2 | C | completeness of mentioning shared information | full sample |  | main | ✓ |  | 86.08 | 14.05 | r = 0.52 |  |  | text |
| T1 | T1 |  | completeness of mentioning shared information | full sample |  | reference | ✓ |  | 81.5 | 17.08 |  |  |  | text |
| T1 | T2 | T1 | completeness of mentioning shared information | full sample |  | main | ✓ |  | 86.08 | 14.05 |  |  |  | text |
| T1 | C |  | completeness of mentioning unshared information | full sample |  | reference | ✓ |  | 38.95 | 16.89 |  |  |  | text |
| T1 | T1 | C | completeness of mentioning unshared information | full sample |  | main | ✓ |  | 78.67 | 15.78 | r = 0.66 |  |  | text |
| T1 | T2 | C | completeness of mentioning unshared information | full sample |  | main | ✓ |  | 57.58 | 22.87 | r = 0.73 |  |  | text |
| T1 | T1 |  | completeness of mentioning unshared information | full sample |  | reference | ✓ |  | 78.67 | 15.78 |  |  |  | text |
| T1 | T2 | T1 | completeness of mentioning unshared information | full sample |  | main | ✓ |  | 57.58 | 22.87 |  |  |  | text |
| T1 | C |  | repetition rate of shared information | full sample |  | reference | ✓ |  | 0.29 | 0.16 |  |  |  | text |
| T1 | T1 | C | repetition rate of shared information | full sample |  | main | ✓ |  | 0.29 | 0.2 |  |  |  | text |
| T1 | T2 | C | repetition rate of shared information | full sample |  | main | ✓ |  | 0.49 | 0.27 | r = 0.42 |  |  | text |
| T1 | T1 |  | repetition rate of shared information | full sample |  | reference | ✓ |  | 0.29 | 0.2 |  |  |  | text |
| T1 | T2 | T1 | repetition rate of shared information | full sample |  | main | ✓ |  | 0.49 | 0.27 | r = 0.45 |  |  | text |
| T1 | C |  | repetition rate of unshared information | full sample |  | reference | ✓ |  | 0.55 | 0.44 |  |  |  | text |
| T1 | T1 | C | repetition rate of unshared information | full sample |  | main | ✓ |  | 0.65 | 0.25 |  |  |  | text |
| T1 | T2 | C | repetition rate of unshared information | full sample |  | main | ✓ |  | 0.72 | 0.61 | r = 0.33 |  | 0.02 | text |
| T1 | T1 |  | repetition rate of unshared information | full sample |  | reference | ✓ |  | 0.65 | 0.25 |  |  |  | text |
| T1 | T2 | T1 | repetition rate of unshared information | full sample |  | main | ✓ |  | 0.72 | 0.61 |  |  |  | text |
| T1 | C |  | bias toward mentioning shared information | full sample |  | reference | ✓ |  | 59.66 |  |  |  |  | text |
| T1 | T1 | C | bias toward mentioning shared information | full sample |  | main | ✓ |  | 50.88 |  |  |  |  | text |
| T1 | T2 | C | bias toward mentioning shared information | full sample |  | main | ✓ |  | 59.92 |  |  |  |  | text |
| T1 | T1 |  | bias toward mentioning shared information | full sample |  | reference | ✓ |  | 50.88 |  |  |  |  | text |
| T1 | T2 | T1 | bias toward mentioning shared information | full sample |  | main | ✓ |  | 59.92 |  |  |  |  | text |
| T1 | C |  | bias toward repeating shared information | full sample |  | reference | ✓ |  | 61.45 |  |  |  |  | text |
| T1 | T1 | C | bias toward repeating shared information | full sample |  | main | ✓ |  | 57.24 |  |  |  |  | text |
| T1 | T2 | C | bias toward repeating shared information | full sample |  | main | ✓ |  | 57.95 |  |  |  |  | text |
| T1 | T1 |  | bias toward repeating shared information | full sample |  | reference | ✓ |  | 57.24 |  |  |  |  | text |
| T1 | T2 | T1 | bias toward repeating shared information | full sample |  | main | ✓ |  | 57.95 |  |  |  |  | text |
| T1 | T1 |  | Weighting N strategy | full sample |  | reference | ✓ |  | 1.0 | 0.82 |  |  |  | Table 1, col EG1 M / EG2 M, row WeightingN |
| T1 | T2 | T1 | Weighting N strategy | full sample |  | main | ✓ |  | 1.02 | 0.72 |  |  |  | Table 1, col EG1 M / EG2 M, row WeightingN |
| T1 | T1 |  | Seeking advice N strategy | full sample |  | reference | ✓ |  | 0.32 | 0.37 |  |  |  | Table 1, col EG1 M / EG2 M, row Seeking advice N |
| T1 | T2 | T1 | Seeking advice N strategy | full sample |  | main | ✓ |  | 0.93 | 0.95 | r = 0.38 |  | 0.009 | Table 1, col EG1 M / EG2 M, row Seeking advice N |
| T1 | T1 |  | Questioning AI N strategy | full sample |  | reference | ✓ |  | 0.35 | 0.58 |  |  |  | Table 1, col EG1 M / EG2 M, row Questioning AI N |
| T1 | T2 | T1 | Questioning AI N strategy | full sample |  | main | ✓ |  | 0.9 | 0.98 | r = 0.33 |  | 0.023 | Table 1, col EG1 M / EG2 M, row Questioning AI N |
| T1 | T1 |  | Explanation P strategy | full sample |  | reference | ✓ |  | 0.13 | 0.29 |  |  |  | Table 1, col EG1 M / EG2 M, row ExplanationP |
| T1 | T2 | T1 | Explanation P strategy | full sample |  | main | ✓ |  | 0.17 | 0.29 |  |  |  | Table 1, col EG1 M / EG2 M, row ExplanationP |
| T1 | T1 |  | Aggregation P strategy | full sample |  | reference | ✓ |  | 0.6 | 0.41 |  |  |  | Table 1, col EG1 M / EG2 M, row AggregationP |
| T1 | T2 | T1 | Aggregation P strategy | full sample |  | main | ✓ |  | 0.88 | 1.01 |  |  |  | Table 1, col EG1 M / EG2 M, row AggregationP |
| T1 | T1 |  | Giving AI attributes P strategy | full sample |  | reference | ✓ |  | 0.13 | 0.37 |  |  |  | Table 1, col EG1 M / EG2 M, row Giving AI attributes P |
| T1 | T2 | T1 | Giving AI attributes P strategy | full sample |  | main | ✓ |  | 0.36 | 0.55 |  |  |  | Table 1, col EG1 M / EG2 M, row Giving AI attributes P |
| T1 | T2 |  | acceptance rate of AI advice | full sample |  | reference | ✓ |  | 40.9 |  |  |  |  | text |
| T1 | T1 | T2 | acceptance rate of AI advice | full sample |  | main | ✓ |  | 79.19 |  | φ = 0.39 |  | 0.008 | text |
| T1 | T1 |  | AI collaboration intensity | full sample |  | reference | ✓ |  | 7.79 | 3.68 |  |  |  | text |
| T1 | T2 | T1 | AI collaboration intensity | full sample |  | main | ✓ |  | 11.32 | 9.51 | r = 0.23 |  | 0.087 | text |
| T1 | T1 |  | Repetition of AI information | full sample |  | reference | ✓ |  | 1.42 | 0.15 |  |  |  | text |
| T1 | T2 | T1 | Repetition of AI information | full sample |  | main | ✓ |  | 2.22 | 0.38 | r = 0.83 |  | p < 0.001 | text |
| T1 | C |  | Discussion of unshared AI information | full sample |  | reference | ✓ |  | 0.34 | 0.26 |  |  |  | text |
| T1 | T2 | C | Discussion of unshared AI information | full sample |  | main | ✓ |  | 1.01 | 0.42 | r = 0.85 |  | p < 0.001 | text |
| T1 | T1 |  | Discussion of unshared AI information | full sample |  | reference | ✓ |  | 0.45 | 0.14 |  |  |  | text |
| T1 | T2 | T1 | Discussion of unshared AI information | full sample |  | main | ✓ |  | 1.01 | 0.42 | r = 0.53 |  | 0.003 | text |
| T1 | T1 | C | Discussion of unshared AI information | full sample |  | main | ✓ |  | 0.45 | 0.14 |  |  |  | text |
| T1 | T2 |  | Trust in the AI team member | full sample |  | reference | ✓ |  | 3.21 | 0.61 |  |  |  | text |
| T1 | T1 | T2 | Trust in the AI team member | full sample |  | main | ✓ |  | 3.47 | 0.58 |  |  | 0.007 | text |
| T1 | C |  | Decision accuracy | full sample |  | reference | ✓ |  | 28.0 |  |  |  |  | text |
| T1 | T1 | C | Decision accuracy | full sample |  | main | ✓ |  | 67.85 |  |  |  |  | text |
| T1 | T2 | C | Decision accuracy | full sample |  | main | ✓ |  | 28.6 |  |  |  |  | text |
| T1 | T2 |  | Decision accuracy | full sample |  | reference | ✓ |  | 28.6 |  |  |  |  | text |
| T1 | T1 | T2 | Decision accuracy | full sample |  | main | ✓ |  | 67.85 |  |  |  |  | text |
| T1 | C |  | ability to remember candidate information | full sample |  | reference | ✓ |  | 2.43 | 1.49 |  |  |  | TABLE D3, col M, row Recall alpha EG1 vs CG |
| T1 | T1 | C | ability to remember candidate information | full sample |  | main | ✓ |  | 2.55 | 1.45 |  |  |  | TABLE D3, col M, row Recall alpha EG1 vs CG |
| T1 | T2 | C | ability to remember candidate information | full sample |  | main | ✓ |  | 2.62 | 1.58 |  |  |  | TABLE D3, col M, row Recall alpha EG2 vs CG |
| T1 | T1 |  | ability to remember candidate information | full sample |  | reference | ✓ |  | 2.55 | 1.45 |  |  |  | TABLE D3, col M, row Recall alpha EG2 vs EG1 |
| T1 | T2 | T1 | ability to remember candidate information | full sample |  | main | ✓ |  | 2.62 | 1.58 |  |  |  | TABLE D3, col M, row Recall alpha EG2 vs EG1 |

### Checks: 33 failing, 133 warnings

- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 57.24 does not appear in its quote
- **fail** `tasks[0].results[41].stats:mean` number_not_in_quote: mean = 1.0 does not appear in its quote
- **fail** `tasks[0].results[41].stats:sd` number_not_in_quote: sd = 0.82 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 1.02 does not appear in its quote
- **fail** `tasks[0].results[42].stats:sd` number_not_in_quote: sd = 0.72 does not appear in its quote
- **fail** `tasks[0].results[43].stats:mean` number_not_in_quote: mean = 0.32 does not appear in its quote
- **fail** `tasks[0].results[43].stats:sd` number_not_in_quote: sd = 0.37 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 0.93 does not appear in its quote
- **fail** `tasks[0].results[44].stats:sd` number_not_in_quote: sd = 0.95 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 0.35 does not appear in its quote
- **fail** `tasks[0].results[45].stats:sd` number_not_in_quote: sd = 0.58 does not appear in its quote
- **fail** `tasks[0].results[46].stats:sd` number_not_in_quote: sd = 0.98 does not appear in its quote
- **fail** `tasks[0].results[47].stats:mean` number_not_in_quote: mean = 0.13 does not appear in its quote
- **fail** `tasks[0].results[47].stats:sd` number_not_in_quote: sd = 0.29 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 0.17 does not appear in its quote
- **fail** `tasks[0].results[48].stats:sd` number_not_in_quote: sd = 0.29 does not appear in its quote
- **fail** `tasks[0].results[49].stats:mean` number_not_in_quote: mean = 0.6 does not appear in its quote
- **fail** `tasks[0].results[49].stats:sd` number_not_in_quote: sd = 0.41 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = 0.88 does not appear in its quote
- **fail** `tasks[0].results[50].stats:sd` number_not_in_quote: sd = 1.01 does not appear in its quote
- **fail** `tasks[0].results[51].stats:mean` number_not_in_quote: mean = 0.13 does not appear in its quote
- **fail** `tasks[0].results[51].stats:sd` number_not_in_quote: sd = 0.37 does not appear in its quote
- **fail** `tasks[0].results[52].stats:mean` number_not_in_quote: mean = 0.36 does not appear in its quote
- **fail** `tasks[0].results[52].stats:sd` number_not_in_quote: sd = 0.55 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 2.55 does not appear in its quote
- **fail** `tasks[0].results[72].stats:sd` number_not_in_quote: sd = 1.45 does not appear in its quote
- **fail** `tasks[0].results[73].stats:mean` number_not_in_quote: mean = 2.62 does not appear in its quote
- **fail** `tasks[0].results[73].stats:sd` number_not_in_quote: sd = 1.58 does not appear in its quote
- **fail** `tasks[0].results[75].stats:mean` number_not_in_quote: mean = 2.62 does not appear in its quote
- **fail** `tasks[0].results[75].stats:sd` number_not_in_quote: sd = 1.58 does not appear in its quote
- **fail** `estimates[est_strat_advice_T2_T1_1]` source_cell_mismatch: effect 0.38 is not printed in the cited cell “0.32” (Table 1, row “Seeking advice N”, column “EG1 M / EG2 M”)
- **fail** `estimates[est_strat_quest_T2_T1_1]` source_cell_mismatch: effect 0.33 is not printed in the cited cell “0.35” (Table 1, row “Questioning AI N”, column “EG1 M / EG2 M”)
- **fail** `estimates[est_recall_T1_C_1]` duplicate_source_cell: 2 estimates cite the same cell (TABLE D3, row 1, column 1): est_recall_T1_C_1, est_recall_T2_T1_1
- **warn** `tasks[0].arms` several_baselines: 3 reference arms and rows compared with a non-reference arm: ['T1', 'T2']
- **warn** `estimates[est_strat_advice_T2_T1_1]` number_not_in_source_row: p_value = 0.009 is not in the cited row “Seeking advice N” nor its SE row
- **warn** `estimates[est_strat_quest_T2_T1_1]` number_not_in_source_row: p_value = 0.023 is not in the cited row “Questioning AI N” nor its SE row
- **warn** `estimates[est_recall_T1_C_1]` number_not_in_source_row: mean_ref = 2.43 is not in the cited row “EG1” nor its SE row
- **warn** `estimates[est_recall_T1_C_1]` number_not_in_source_row: sd_ref = 1.49 is not in the cited row “EG1” nor its SE row
- **warn** `estimates[est_recall_T2_C_1]` number_not_in_source_row: mean_ref = 2.43 is not in the cited row “EG2” nor its SE row
- **warn** `estimates[est_recall_T2_C_1]` number_not_in_source_row: sd_ref = 1.49 is not in the cited row “EG2” nor its SE row
- **warn** `estimates[est_recall_T2_T1_1]` number_not_in_source_row: mean_treat = 2.62 is not in the cited row “EG1” nor its SE row
- **warn** `estimates[est_recall_T2_T1_1]` number_not_in_source_row: sd_treat = 1.58 is not in the cited row “EG1” nor its SE row
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “Definition” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Quote” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “EG1 SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[5]` exhibit_column_unreferenced: column “EG2 M” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[6]` exhibit_column_unreferenced: column “EG2 SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[TABLE D3].panels[0].rows[0]` exhibit_row_unreferenced: row “Recall alpha CG” of TABLE D3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE D3].panels[0].rows[3]` exhibit_row_unreferenced: row “Recall beta CG” of TABLE D3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE D3].panels[0].rows[4]` exhibit_row_unreferenced: row “EG1” of TABLE D3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE D3].panels[0].rows[5]` exhibit_row_unreferenced: row “EG2” of TABLE D3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE D3].panels[0].rows[6]` exhibit_row_unreferenced: row “Recall gamma CG” of TABLE D3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE D3].panels[0].rows[7]` exhibit_row_unreferenced: row “EG1” of TABLE D3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE D3].panels[0].rows[8]` exhibit_row_unreferenced: row “EG2” of TABLE D3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE D3].panels[0].rows[9]` exhibit_row_unreferenced: row “Recall delta CG” of TABLE D3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE D3].panels[0].rows[10]` exhibit_row_unreferenced: row “EG1” of TABLE D3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE D3].panels[0].rows[11]` exhibit_row_unreferenced: row “EG2” of TABLE D3 carries coefficients but no estimate cites it
- **warn** `exhibits[TABLE D3].panels[0].header[2]` exhibit_column_unreferenced: column “SD” of TABLE D3 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on repetition_ai_info
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on strategy_weighting
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on strategy_attributes
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on strategy_explanation
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on perception_tool
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on collaboration_intensity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on acceptance_ai
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on trust_ai
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on strategy_aggregation
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on strategy_questioning
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on strategy_advice
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on repetition_ai_info
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on strategy_weighting
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on shared_info_mentioned
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on strategy_attributes
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on bias_mention_shared
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on unshared_info_repeated
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on strategy_explanation
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on perception_tool
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on shared_info_repeated
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on accuracy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on collaboration_intensity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on acceptance_ai
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on trust_ai
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on strategy_aggregation
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on strategy_questioning
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on correspondence_prediscussion
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on unshared_info_mentioned
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on strategy_advice
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on discussion_unshared_ai
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on bias_repeat_shared
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on recall
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on repetition_ai_info
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on strategy_weighting
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on discussion_intensity
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 5 of 5; outcomes 22 of 22
- estimands: 46 in both runs, 0 only here, 0 only in r2
- estimates: 43 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 38/40
- design cells over 0 runs and the primary: 55 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `tasks[0].arms[1].ai_role`: 'ai_as_counterpart' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[2].ai_role`: 'ai_as_counterpart' by 2 of 3 readings; also open_ended_assistance (1)
