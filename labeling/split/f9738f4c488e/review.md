# Split extraction, a trial — The Role of Generative AI in Human Creative Processes: Experimental Evidence (f9738f4c488e)

Four passes run 2026-11-18 00:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 168,809 input and 123,045 output tokens, about $1.81. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Creative picture generation tasks | Participants generated an idea for a creative picture in less than 100 Chinese characters within 12 minutes on a given theme. | 246 university students | p. 4 ✓ “In each task, participants were asked to generate and describe their ideas in less than 100 Chinese characters within 12 minutes for creative picture generation” |
| T2 | Willingness-to-pay elicitation | Participants stated their willingness to pay (via BDM mechanism) for completing a fourth task with AI, in a team, or individually. | 246 university students | p. 5 ✓ “The fourth task was introduced to elicit the participants’ willingness-to-pay (WTP) for the manner in which they preferred to complete a creative task.” |
| T3 | Survey on subjective experiences and attitudes | Questionnaires completed to capture task satisfaction, skills, and opinions on AI systems. | 246 university students | p. 28 ✓ “we also collected participants’ perceived levels of satisfaction and self-efficacy when conducting the task (11), and the perceived meaningfulness of the task” |
| T4 | Divergent Association Task | Participants generated 10 nouns as different from each other as possible, used to objectively measure divergent thinking. | 246 university students | p. 26 ✓ “In the task, participants were asked to generate 10 nouns that were as different from each other as possible in all meanings and 2 Electronic” |
| T5 | Modified Divergent Association Task | Participants generated a word as dissimilar from a given target word as possible. | 246 university students | p. 27 ✓ “we included a modified version of the DAT, in which participants were asked to generate a word that was as dissimilar from a given word as possible.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5 | yes | no_ai_concurrent | Control | Completed the second and third creative tasks individually without access to generative AI. | students | 63 | p. 7 ✓ “No. subjects 61 63 122” | p. 5 ✓ “A quarter of the participants were then randomly assigned to the control group, and continued to complete the second and third tasks individually.” |
| T1 | T1, T2, T3, T4, T5 |  |  | Treatment (ChatGPT) | Completed the second and third creative tasks individually while having access to ChatGPT 3.5. | students | 61 | p. 7 ✓ “No. subjects 61 63 122” | p. 5 ✓ “Another quarter of the participants were assigned to the treatment group, and completed the second and third tasks individually while having access to ChatGPT.” |
| T2 | T1, T2, T3, T4, T5 |  |  | Team | Completed the second and third creative tasks randomly matched into anonymous pairs to work as teams. | students | 122 | p. 7 ✓ “No. subjects 61 63 122” | p. 5 ✓ “The remaining half of the participants were assigned to the team group, and were randomly matched into anonymous pairs to work as teams” |
| C2 | T1 | yes | no_ai_prior | First task (pre-treatment baseline) | Completed the first creative task individually before receiving access to any treatment condition. | students | 246 | p. 4 ✓ “we recruited a total of 246 students” | p. 5 ✓ “across groups, they all completed the first task individually, without access to ChatGPT or other generative AI technologies.” |
| C3 | T1 | yes | none | No comparison (descriptive) | Used as a dummy reference arm for descriptive single-arm statistics of ChatGPT usage. | students |  |  | p. 6 ✓ “On average, participants in the treatment group prompted a total of 15 times (1.92 SDs) with ChatGPT when completing the second and third tasks.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| Grade | Grade on creative performance | 1-10 scale | up | performance | rating | productivity_quality | output | average of grades given by three evaluators | p. 7 ✓ “We begin by analyzing the average treatment effect of ChatGPT access and teamwork on creative performance, as measured by the average of the grades given by three evaluators.” |
| Grade_2eval | Grade calculated based on two evaluators | 1-10 scale | up | performance | rating | productivity_quality | output | average grades of the two evaluators | p. 79 ✓ “Table S6: Average and Heterogeneous Treatment Effects on Creative Performance: Grade calculated based on two evaluators” |
| Grade_diff | Grade difference from the first task | points | up | performance | rating | productivity_quality | output | difference from grades in the first task | p. 79 ✓ “Table S7: Average and Heterogeneous Treatment Effects on Creative Performance: difference from grades in the first task as the outcome variable” |
| Time_spent | Time spent on the task | minutes | down | performance | duration | productivity_time | worker | recorded by the system | p. 7 ✓ “The time spent on the task rose from an average of 10.33 minutes in the first task to 11.23 minutes in the second task when ChatGPT became available” |
| WTP | Willingness-to-pay (WTP) for ChatGPT access | Yuan | up | behaviour |  | other | worker | Becker–DeGroot–Marschak (BDM) method | p. 10 ✓ “we examine the treatment effect of experiencing the human-AI collaboration and human-human collaboration during the second and third tasks in the treatment group” |
| Satisfaction | Self-reported levels of satisfaction | 1-10 scale | up | subjective |  | secondary_outcome | worker | survey question | p. 13 ✓ “reported levels of satisfaction (scale of 1 to 10) increased from 6.73 points in the control group by 0.39 points (0.18 SDs” |
| Self_efficacy | Self-reported levels of self-efficacy | 1-10 scale | up | subjective |  | secondary_outcome | worker | survey question | p. 13 ✓ “Self-reported levels of self-efficacy (scale of 1 to 10) increased from 6.89 points in the control group by 0.32 points” |
| Meaningfulness | Perceived meaningfulness of the task | 1-10 scale | up | subjective |  | secondary_outcome | worker | survey question | p. 13 ✓ “Teamwork increased the participants’ perceived levels regarding how meaningful the task is (scale of 1 to 10) by 0.46 points” |
| Opinion_AI_creative | Opinion: AI is creative | 1-10 scale | neutral | subjective |  | secondary_outcome | worker | survey question | p. 13 ✓ “the experience of interacting with ChatGPT in creative tasks made people less likely to believe that AI systems are creative” |
| Opinion_AI_replaces | Opinion: AI replaces human in creativity | 1-10 scale | neutral | subjective |  | secondary_outcome | worker | survey question | p. 13 ✓ “less likely to believe that AI might replace human in creative sectors (a decrease from 5.22 points out of the 1-10 scale” |
| Opinion_AI_enhance | Opinion: optimistic about AI in creativity enhancement | 1-10 scale | neutral | subjective |  | secondary_outcome | worker | survey question | p. 13 ✓ “no significant treatment effect is found on the extent of optimism for AI to enhance human creativity” |
| Opinion_AI_general | Opinion: optimistic about AI in general | 1-10 scale | neutral | subjective |  | secondary_outcome | worker | survey question | p. 13 ✓ “or the extent of optimism regarding that AI systems can have an overall positive influence on human society” |
| Skill_creative | Skill: creative | percentile | up | subjective |  | secondary_outcome | worker | survey question | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively” |
| Skill_problem | Skill: problem-solving | percentile | up | subjective |  | secondary_outcome | worker | survey question | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively” |
| Skill_collab | Skill: collaboration | percentile | up | subjective |  | secondary_outcome | worker | survey question | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively” |
| Skill_comm | Skill: communication | percentile | up | subjective |  | secondary_outcome | worker | survey question | p. 14 ✓ “After interacting with ChatGPT in creative tasks, the self-rated creativity increased by 0.13 SDs, the self-rated communication skill decreased” |
| DAT_score | Creativity: DAT score | points | up | performance | other | productivity_quality | worker | semantic distance between the words calculated via GloVe algorithm | p. 14 ✓ “experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score; their effect on the DAT score are statistically insignificant.” |
| modDAT_score | Creativity: modified-DAT score | points | up | performance | other | productivity_quality | worker | semantic distance between the word pairs calculated via GloVe algorithm | p. 14 ✓ “experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score” |
| Prompt_count | Prompt count | count | neutral | behaviour |  | adoption_usage | worker | extracted from conversation history | p. 6 ✓ “On average, participants in the treatment group prompted a total of 15 times (1.92 SDs) with ChatGPT when completing the second and third tasks.” |
| Prompt_chars | Character count in prompts | characters | neutral | behaviour |  | adoption_usage | worker | extracted from conversation history | p. 6 ✓ “The average total character count of all prompts during the two tasks equaled 397 characters (1.99 SDs)” |
| Response_chars | Character count in ChatGPT responses | characters | neutral | behaviour |  | adoption_usage | worker | extracted from conversation history | p. 7 ✓ “of 200.∗∗p<0.05;∗∗∗p<0.01 ChatGPT’s responses with an average total character count of 4939 characters (1.96 SDs” |
| Overlap_pct | Overlapping percentage of words | percentage | neutral | behaviour |  | adoption_usage | worker | text segmentation and ratio calculation | p. 7 ✓ “The percentage of words in the submitted output found in ChatGPT’s responses equaled to 59.27%” |
| Assessed_contrib | Assessed ChatGPT contribution | percentage | neutral | subjective |  | adoption_usage | worker | survey question | p. 7 ✓ “In the treatment group, participants assessed ChatGPT’s contribution to be 39.10% (2.16 SDs).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_Full | T1 | T1 vs C | Grade | Full Sample | Tasks 2 and 3 | ai_vs_no_ai |  | Table 2, Figure 1, Table S4, Table S5 | In T_creative, T_ChatGPT versus C on Grade, for Full Sample, at Tasks 2 and 3 | p. 7 ✓ “We begin by analyzing the average treatment effect of ChatGPT access and teamwork on creative performance” |
| E_Grade_Team_Full | T1 | T2 vs C | Grade | Full Sample | Tasks 2 and 3 | ai_vs_no_ai |  | Figure 1 | In T_creative, T_Team versus C on Grade, for Full Sample, at Tasks 2 and 3 | p. 7 ✓ “We begin by analyzing the average treatment effect of ChatGPT access and teamwork on creative performance” |
| E_Grade_ChatGPT_BelowDAT | T1 | T1 vs C | Grade | Below Median DAT | Tasks 2 and 3 | ai_vs_no_ai |  | Table 2, Table S4 | In T_creative, T_ChatGPT versus C on Grade, for Below Median DAT, at Tasks 2 and 3 | p. 8 ✓ “having access to ChatGPT has a positive but statistically insignificant effect on the performance of the bottom half (column 2)” |
| E_Grade_ChatGPT_AboveDAT | T1 | T1 vs C | Grade | Above Median DAT | Tasks 2 and 3 | ai_vs_no_ai |  | Table 2, Table S4 | In T_creative, T_ChatGPT versus C on Grade, for Above Median DAT, at Tasks 2 and 3 | p. 8 ✓ “the performance of the top half significantly dropped by about 0.25 points (0.16 SDs,p < 0.01) relative to the 8 Electronic copy available” |
| E_Grade_ChatGPT_BelowFirst | T1 | T1 vs C | Grade | Below Median First Task Grade | Tasks 2 and 3 | ai_vs_no_ai |  | Table S5 | In T_creative, T_ChatGPT versus C on Grade, for Below Median First Task Grade, at Tasks 2 and 3 | p. 78 ✓ “Table S5: Average and Heterogeneous Treatment Effects on Creative Performance: below and above the median of grades in the first task” |
| E_Grade_ChatGPT_AboveFirst | T1 | T1 vs C | Grade | Above Median First Task Grade | Tasks 2 and 3 | ai_vs_no_ai |  | Table S5 | In T_creative, T_ChatGPT versus C on Grade, for Above Median First Task Grade, at Tasks 2 and 3 | p. 78 ✓ “Table S5: Average and Heterogeneous Treatment Effects on Creative Performance: below and above the median of grades in the first task” |
| E_Grade_ChatGPT_InteractionDAT | T1 | T1 vs C | Grade | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | interaction |  | Table S8 | In T_creative, T_ChatGPT versus C on Grade, for Interaction (Above vs Below median DAT), at Tasks 2 and 3 | p. 80 ✓ “Table S8: Heterogeneous Treatment Effects on Creative Performance: Pooling the Sample while Adding Interaction Term” |
| E_Grade_ChatGPT_ThemeA_Full | T1 | T1 vs C | Grade | Theme A | Tasks 2 and 3 | ai_vs_no_ai |  | Table S9 | In T_creative, T_ChatGPT versus C on Grade, for Theme A, at Tasks 2 and 3 | p. 81 ✓ “Table S9: Average and Heterogeneous Treatment Effects on Creative Performance: Theme A” |
| E_Grade_ChatGPT_ThemeA_BelowDAT | T1 | T1 vs C | Grade | Theme A, Below Median DAT | Tasks 2 and 3 | ai_vs_no_ai |  | Table S9 | In T_creative, T_ChatGPT versus C on Grade, for Theme A, Below Median DAT, at Tasks 2 and 3 | p. 81 ✓ “Table S9: Average and Heterogeneous Treatment Effects on Creative Performance: Theme A” |
| E_Grade_ChatGPT_ThemeA_AboveDAT | T1 | T1 vs C | Grade | Theme A, Above Median DAT | Tasks 2 and 3 | ai_vs_no_ai |  | Table S9 | In T_creative, T_ChatGPT versus C on Grade, for Theme A, Above Median DAT, at Tasks 2 and 3 | p. 81 ✓ “Table S9: Average and Heterogeneous Treatment Effects on Creative Performance: Theme A” |
| E_Grade_ChatGPT_ThemeB_Full | T1 | T1 vs C | Grade | Theme B | Tasks 2 and 3 | ai_vs_no_ai |  | Table S10 | In T_creative, T_ChatGPT versus C on Grade, for Theme B, at Tasks 2 and 3 | p. 81 ✓ “Table S10: Average and Heterogeneous Treatment Effects on Creative Performance: Theme B” |
| E_Grade_ChatGPT_ThemeB_BelowDAT | T1 | T1 vs C | Grade | Theme B, Below Median DAT | Tasks 2 and 3 | ai_vs_no_ai |  | Table S10 | In T_creative, T_ChatGPT versus C on Grade, for Theme B, Below Median DAT, at Tasks 2 and 3 | p. 81 ✓ “Table S10: Average and Heterogeneous Treatment Effects on Creative Performance: Theme B” |
| E_Grade_ChatGPT_ThemeB_AboveDAT | T1 | T1 vs C | Grade | Theme B, Above Median DAT | Tasks 2 and 3 | ai_vs_no_ai |  | Table S10 | In T_creative, T_ChatGPT versus C on Grade, for Theme B, Above Median DAT, at Tasks 2 and 3 | p. 81 ✓ “Table S10: Average and Heterogeneous Treatment Effects on Creative Performance: Theme B” |
| E_Grade2eval_ChatGPT_Full | T1 | T1 vs C | Grade_2eval | Full Sample | Tasks 2 and 3 | ai_vs_no_ai |  | Table S6 | In T_creative, T_ChatGPT versus C on Grade_2eval, for Full Sample, at Tasks 2 and 3 | p. 79 ✓ “Table S6: Average and Heterogeneous Treatment Effects on Creative Performance: Grade calculated based on two evaluators” |
| E_Grade2eval_ChatGPT_BelowDAT | T1 | T1 vs C | Grade_2eval | Below Median DAT | Tasks 2 and 3 | ai_vs_no_ai |  | Table S6 | In T_creative, T_ChatGPT versus C on Grade_2eval, for Below Median DAT, at Tasks 2 and 3 | p. 79 ✓ “Table S6: Average and Heterogeneous Treatment Effects on Creative Performance: Grade calculated based on two evaluators” |
| E_Grade2eval_ChatGPT_AboveDAT | T1 | T1 vs C | Grade_2eval | Above Median DAT | Tasks 2 and 3 | ai_vs_no_ai |  | Table S6 | In T_creative, T_ChatGPT versus C on Grade_2eval, for Above Median DAT, at Tasks 2 and 3 | p. 79 ✓ “Table S6: Average and Heterogeneous Treatment Effects on Creative Performance: Grade calculated based on two evaluators” |
| E_Gradediff_ChatGPT_Full | T1 | T1 vs C | Grade_diff | Full Sample | Tasks 2 and 3 | ai_vs_no_ai |  | Table S7 | In T_creative, T_ChatGPT versus C on Grade_diff, for Full Sample, at Tasks 2 and 3 | p. 79 ✓ “Table S7: Average and Heterogeneous Treatment Effects on Creative Performance: difference from grades in the first task as the outcome variable” |
| E_Gradediff_ChatGPT_BelowDAT | T1 | T1 vs C | Grade_diff | Below Median DAT | Tasks 2 and 3 | ai_vs_no_ai |  | Table S7 | In T_creative, T_ChatGPT versus C on Grade_diff, for Below Median DAT, at Tasks 2 and 3 | p. 79 ✓ “Table S7: Average and Heterogeneous Treatment Effects on Creative Performance: difference from grades in the first task as the outcome variable” |
| E_Gradediff_ChatGPT_AboveDAT | T1 | T1 vs C | Grade_diff | Above Median DAT | Tasks 2 and 3 | ai_vs_no_ai |  | Table S7 | In T_creative, T_ChatGPT versus C on Grade_diff, for Above Median DAT, at Tasks 2 and 3 | p. 79 ✓ “Table S7: Average and Heterogeneous Treatment Effects on Creative Performance: difference from grades in the first task as the outcome variable” |
| E_Timespent_ChatGPT_Second | T1 | T1 vs C2 | Time_spent | Full Sample | Second Task | pre_vs_post |  |  | In T_creative, T_ChatGPT versus C_prior on Time_spent, for Full Sample, at Second Task | p. 7 ✓ “The time spent on the task rose from an average of 10.33 minutes in the first task to 11.23 minutes in the second task when ChatGPT became available” |
| E_Timespent_ChatGPT_Third | T1 | T1 vs C2 | Time_spent | Full Sample | Third Task | pre_vs_post |  |  | In T_creative, T_ChatGPT versus C_prior on Time_spent, for Full Sample, at Third Task | p. 7 ✓ “Then, time spent fell back to 9.79 minutes in the third task (the decrease equaled to 0.65 SDs, p < 0.001)” |
| E_WTP_ChatGPT_Full | T2 | T1 vs C | WTP | Full Sample |  | ai_vs_no_ai |  | Table 3 | In T_WTP, T_ChatGPT versus C on WTP, for Full Sample | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_WTP_Team_Full | T2 | T2 vs C | WTP | Full Sample |  | ai_vs_no_ai |  | Table 3 | In T_WTP, T_Team versus C on WTP, for Full Sample | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_WTP_ChatGPT_AboveDAT | T2 | T1 vs C | WTP | Above Median DAT |  | ai_vs_no_ai |  | Table 3 | In T_WTP, T_ChatGPT versus C on WTP, for Above Median DAT | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_WTP_Team_AboveDAT | T2 | T2 vs C | WTP | Above Median DAT |  | ai_vs_no_ai |  | Table 3 | In T_WTP, T_Team versus C on WTP, for Above Median DAT | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_WTP_ChatGPT_BelowDAT | T2 | T1 vs C | WTP | Below Median DAT |  | ai_vs_no_ai |  | Table 3 | In T_WTP, T_ChatGPT versus C on WTP, for Below Median DAT | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_WTP_Team_BelowDAT | T2 | T2 vs C | WTP | Below Median DAT |  | ai_vs_no_ai |  | Table 3 | In T_WTP, T_Team versus C on WTP, for Below Median DAT | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_Satisfaction_ChatGPT | T3 | T1 vs C | Satisfaction | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_ChatGPT versus C on Satisfaction, for Full Sample | p. 13 ✓ “reported levels of satisfaction (scale of 1 to 10) increased from 6.73 points in the control group by 0.39 points (0.18 SDs” |
| E_Satisfaction_Team | T3 | T2 vs C | Satisfaction | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_Team versus C on Satisfaction, for Full Sample | p. 13 ✓ “and 0.48 points (0.22 SDs) in the treatment group and team group, respectively.” |
| E_SelfEfficacy_ChatGPT | T3 | T1 vs C | Self_efficacy | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_ChatGPT versus C on Self_efficacy, for Full Sample | p. 13 ✓ “Self-reported levels of self-efficacy (scale of 1 to 10) increased from 6.89 points in the control group by 0.32 points” |
| E_SelfEfficacy_Team | T3 | T2 vs C | Self_efficacy | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_Team versus C on Self_efficacy, for Full Sample | p. 13 ✓ “by 0.32 points (0.15 SDs) and 0.53 points (0.25 SDs) in the treatment group and team group, respectively.” |
| E_Meaningfulness_ChatGPT | T3 | T1 vs C | Meaningfulness | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_ChatGPT versus C on Meaningfulness, for Full Sample | p. 13 ✓ “Having access to ChatGPT also increases the perceived levels of meaningfulness, though the difference is not statistically significant.” |
| E_Meaningfulness_Team | T3 | T2 vs C | Meaningfulness | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_Team versus C on Meaningfulness, for Full Sample | p. 13 ✓ “Teamwork increased the participants’ perceived levels regarding how meaningful the task is (scale of 1 to 10) by 0.46 points” |
| E_OpAICreative_ChatGPT | T3 | T1 vs C | Opinion_AI_creative | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_ChatGPT versus C on Opinion_AI_creative, for Full Sample | p. 13 ✓ “the experience of interacting with ChatGPT in creative tasks made people less likely to believe that AI systems are creative” |
| E_OpAICreative_Team | T3 | T2 vs C | Opinion_AI_creative | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_Team versus C on Opinion_AI_creative, for Full Sample | p. 13 ✓ “While the team experience showed no significant effects on these opinions, the experience of interacting with ChatGPT” |
| E_OpAIReplaces_ChatGPT | T3 | T1 vs C | Opinion_AI_replaces | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_ChatGPT versus C on Opinion_AI_replaces, for Full Sample | p. 13 ✓ “less likely to believe that AI might replace human in creative sectors (a decrease from 5.22 points out of the 1-10 scale” |
| E_OpAIReplaces_Team | T3 | T2 vs C | Opinion_AI_replaces | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_Team versus C on Opinion_AI_replaces, for Full Sample | p. 13 ✓ “While the team experience showed no significant effects on these opinions, the experience of interacting with ChatGPT” |
| E_OpAIEnhance_ChatGPT | T3 | T1 vs C | Opinion_AI_enhance | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_ChatGPT versus C on Opinion_AI_enhance, for Full Sample | p. 13 ✓ “no significant treatment effect is found on the extent of optimism for AI to enhance human creativity” |
| E_OpAIEnhance_Team | T3 | T2 vs C | Opinion_AI_enhance | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_Team versus C on Opinion_AI_enhance, for Full Sample | p. 13 ✓ “While the team experience showed no significant effects on these opinions, the experience of interacting with ChatGPT” |
| E_OpAIGeneral_ChatGPT | T3 | T1 vs C | Opinion_AI_general | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_ChatGPT versus C on Opinion_AI_general, for Full Sample | p. 13 ✓ “or the extent of optimism regarding that AI systems can have an overall positive influence on human society” |
| E_OpAIGeneral_Team | T3 | T2 vs C | Opinion_AI_general | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_Team versus C on Opinion_AI_general, for Full Sample | p. 13 ✓ “While the team experience showed no significant effects on these opinions, the experience of interacting with ChatGPT” |
| E_SkillCreative_ChatGPT | T3 | T1 vs C | Skill_creative | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_ChatGPT versus C on Skill_creative, for Full Sample | p. 14 ✓ “After interacting with ChatGPT in creative tasks, the self-rated creativity increased by 0.13 SDs” |
| E_SkillCreative_Team | T3 | T2 vs C | Skill_creative | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_Team versus C on Skill_creative, for Full Sample | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively” |
| E_SkillProblem_ChatGPT | T3 | T1 vs C | Skill_problem | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_ChatGPT versus C on Skill_problem, for Full Sample | p. 14 ✓ “After interacting with ChatGPT in creative tasks... there were no significant changes in the self-rated levels of the two other skills.” |
| E_SkillProblem_Team | T3 | T2 vs C | Skill_problem | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_Team versus C on Skill_problem, for Full Sample | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively” |
| E_SkillCollab_ChatGPT | T3 | T1 vs C | Skill_collab | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_ChatGPT versus C on Skill_collab, for Full Sample | p. 14 ✓ “After interacting with ChatGPT in creative tasks... there were no significant changes in the self-rated levels of the two other skills.” |
| E_SkillCollab_Team | T3 | T2 vs C | Skill_collab | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_Team versus C on Skill_collab, for Full Sample | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively” |
| E_SkillComm_ChatGPT | T3 | T1 vs C | Skill_comm | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_ChatGPT versus C on Skill_comm, for Full Sample | p. 14 ✓ “After interacting with ChatGPT in creative tasks, the self-rated creativity increased by 0.13 SDs, the self-rated communication skill decreased by 0.10 SDs” |
| E_SkillComm_Team | T3 | T2 vs C | Skill_comm | Full Sample |  | ai_vs_no_ai |  | Figure 3 | In T_survey, T_Team versus C on Skill_comm, for Full Sample | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration... while having no significant impact on communication skill.” |
| E_DAT_ChatGPT | T4 | T1 vs C | DAT_score | Full Sample | Post-treatment | ai_vs_no_ai |  | Figure 3 | In T_DAT, T_ChatGPT versus C on DAT_score, for Full Sample, at Post-treatment | p. 14 ✓ “experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score; their effect on the DAT score are statistically insignificant.” |
| E_DAT_Team | T4 | T2 vs C | DAT_score | Full Sample | Post-treatment | ai_vs_no_ai |  | Figure 3 | In T_DAT, T_Team versus C on DAT_score, for Full Sample, at Post-treatment | p. 14 ✓ “experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score; their effect on the DAT score are statistically insignificant.” |
| E_modDAT_ChatGPT | T5 | T1 vs C | modDAT_score | Full Sample | Post-treatment | ai_vs_no_ai |  | Figure 3 | In T_modDAT, T_ChatGPT versus C on modDAT_score, for Full Sample, at Post-treatment | p. 14 ✓ “experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score” |
| E_modDAT_Team | T5 | T2 vs C | modDAT_score | Full Sample | Post-treatment | ai_vs_no_ai |  | Figure 3 | In T_modDAT, T_Team versus C on modDAT_score, for Full Sample, at Post-treatment | p. 14 ✓ “experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score” |
| E_PromptCount_Desc | T1 | T1 vs C3 | Prompt_count | Full Sample | Tasks 2 and 3 | other |  |  | In T_creative, T_ChatGPT versus C_none on Prompt_count, for Full Sample, at Tasks 2 and 3 | p. 6 ✓ “On average, participants in the treatment group prompted a total of 15 times (1.92 SDs) with ChatGPT when completing the second and third tasks.” |
| E_PromptChars_Desc | T1 | T1 vs C3 | Prompt_chars | Full Sample | Tasks 2 and 3 | other |  |  | In T_creative, T_ChatGPT versus C_none on Prompt_chars, for Full Sample, at Tasks 2 and 3 | p. 6 ✓ “The average total character count of all prompts during the two tasks equaled 397 characters (1.99 SDs)” |
| E_ResponseChars_Desc | T1 | T1 vs C3 | Response_chars | Full Sample | Tasks 2 and 3 | other |  |  | In T_creative, T_ChatGPT versus C_none on Response_chars, for Full Sample, at Tasks 2 and 3 | p. 7 ✓ “of 200.∗∗p<0.05;∗∗∗p<0.01 ChatGPT’s responses with an average total character count of 4939 characters (1.96 SDs” |
| E_OverlapPct_Desc | T1 | T1 vs C3 | Overlap_pct | Full Sample | Tasks 2 and 3 | other |  |  | In T_creative, T_ChatGPT versus C_none on Overlap_pct, for Full Sample, at Tasks 2 and 3 | p. 7 ✓ “The percentage of words in the submitted output found in ChatGPT’s responses equaled to 59.27% (2.06 SDs).” |
| E_AssessedContrib_Desc | T1 | T1 vs C3 | Assessed_contrib | Full Sample | Tasks 2 and 3 | other |  |  | In T_creative, T_ChatGPT versus C_none on Assessed_contrib, for Full Sample, at Tasks 2 and 3 | p. 7 ✓ “In the treatment group, participants assessed ChatGPT’s contribution to be 39.10% (2.16 SDs).” |
| E_PromptCount_Assoc | T1 | T1 vs C3 | Prompt_count | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | association |  |  | In T_creative, T_ChatGPT versus C_none on Prompt_count, for Interaction (Above vs Below median DAT), at Tasks 2 and 3 | p. 73 ✓ “Participants among the top half and the bottom half depending on the creative potential prompted 14 and 16 times, respectively” |
| E_PromptChars_Assoc | T1 | T1 vs C3 | Prompt_chars | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | association |  |  | In T_creative, T_ChatGPT versus C_none on Prompt_chars, for Interaction (Above vs Below median DAT), at Tasks 2 and 3 | p. 97 ✓ “contained 380 and 401 characters in total, with overlapping percentages of the output equal to 55.8% and 61.0” |
| E_OverlapPct_Assoc | T1 | T1 vs C3 | Overlap_pct | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | association |  |  | In T_creative, T_ChatGPT versus C_none on Overlap_pct, for Interaction (Above vs Below median DAT), at Tasks 2 and 3 | p. 97 ✓ “contained 380 and 401 characters in total, with overlapping percentages of the output equal to 55.8% and 61.0” |
| E_AssessedContrib_Assoc | T1 | T1 vs C3 | Assessed_contrib | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | association |  |  | In T_creative, T_ChatGPT versus C_none on Assessed_contrib, for Interaction (Above vs Below median DAT), at Tasks 2 and 3 | p. 73 ✓ “and the subjective estimation of ChatGPT’s contribution equal to 37.4% and 40.9%—none of these differences are statistically significant.” |

## b. The exhibits as printed

### Table 1 (p. 7) — Table 1: Descpritive Statistics

Cells found on the page: 60/60 (table_cells).

| Variable | Mean Treatment | Mean Control | Mean Team | Difference Treat.-Control | Difference Team-Control | Difference Treat.-Team |
|---|---|---|---|---|---|---|
| Age | 21.3 | 21.5 | 21.4 | -0.13 | -0.10 | -0.03 |
| Female (%) | 75 | 68 | 69 | 7.2 | 0.6 | 6.6 |
| AI past experience (scale of 1 to 3) | 1.89 | 1.86 | 1.84 | 0.03 | -0.01 | 0.04 |
| Opinion: AI is creative (scale of 1 to 10) | 5.92 | 6.25 | 5.98 | -0.34 | -0.28 | -0.06 |
| Opinion: AI replaces human in creativity (scale of 1 to 10) | 4.64 | 5.10 | 4.46 | -0.46 | -0.64** | 0.18 |
| Opinion: Optimistic about AI in creativity enhancement (scale of 1 to 10) | 6.34 | 6.65 | 6.32 | -0.31 | -0.33 | 0.02 |
| Opinion: Optimistic about AI in general (scale of 1 to 10) | 7.49 | 7.30 | 7.07 | 0.19 | -0.23 | 0.42 |
| Skill: Creativity (better than %) | 55.8 | 55.2 | 54.3 | 0.52 | -0.95 | 1.47 |
| Skill: Problem-solving (better than %) | 57.5 | 58.9 | 58.7 | -1.40 | -0.21 | -1.19 |
| Skill: Communication (better than %) | 56.7 | 60.2 | 57.0 | -3.49 | -3.20 | -0.29 |
| Skill: Collaboration (better than %) | 57.2 | 59.0 | 59.4 | -1.75 | 0.43 | -2.18 |
| Major: STEM (%) | 29.5 | 41.3 | 24.6 | -11.8 | -16.7** | 4.9 |
| Major: Social Sciences (%) | 39.3 | 44.4 | 63.1 | -5.1 | 18.7** | -23.8*** |
| Major: Arts (%) | 14.8 | 1.6 | 3.3 | 13.2*** | 1.7 | 11.5** |
| Major: Other (%) | 16.4 | 12.7 | 9.0 | 3.7 | -3.7 | 7.4 |
| Average grade (First Task) | 7.2 | 7.1 | 7.0 | 0.15 | -0.02 | 0.17 |
| Creativity: DAT score | 83.0 | 82.9 | 82.6 | 0.10 | -0.33 | 0.43 |
| Creativity: modified-DAT score | 82.3 | 81.6 | 83.1 | 0.67 | 1.44 | -0.77 |
| No. subjects | 61 | 63 | 122 |  |  |  |
| No. sessions | 2 | 2 | 5 |  |  |  |

*Notes:* “AI past experience” takes three values: 1 (never use before), 2 (recently use less than once a week), and 3 (recently use more than once a week). The value of the fouropinion variables indicates the extent to which the participant agrees with the corresponding statements. The value of the four skill variables indicates better than whatpercentage of all students at the university the participant considers herself to be, in terms of the corresponding skill. The DAT score and the modified-DAT score both havea theoretical minimum value of zero and a theoretical maximum value of 200.∗∗p<0.05;∗∗∗p<0.01

### Table 2 (p. 9) — Table 2: Average and Heterogeneous Treatment Effects on Creative Performance

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.131 | 0.011 | -0.245*** | -0.225 | -0.112 | -0.004 | -0.123 |
| Treated (SE) | (0.176) | (0.264) | (0.092) | (0.379) | (0.244) | (0.132) | (0.411) |
| Overlapping Percentage |  |  |  | -0.034 |  |  | 0.474 |
| Overlapping Percentage (SE) |  |  |  | (0.823) |  |  | (0.889) |
| Prompt Count |  |  |  |  | -0.018 |  | -0.002 |
| Prompt Count (SE) |  |  |  |  | (0.044) |  | (0.023) |
| Character Count in Prompts |  |  |  |  |  | -0.001 | -0.002** |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.001) | (0.001) |
| Theme A | -1.236*** | -1.351*** | -1.151*** | -1.151*** | -1.134*** | -1.135*** | -1.132*** |
| Theme A (SE) | (0.093) | (0.164) | (0.258) | (0.271) | (0.288) | (0.260) | (0.270) |
| Second Task | -0.031 | -0.204 | 0.124 | 0.124 | 0.131 | 0.143 | 0.148 |
| Second Task (SE) | (0.093) | (0.164) | (0.258) | (0.260) | (0.257) | (0.250) | (0.249) |
| Constant | 7.484*** | 7.423*** | 7.637*** | 7.635*** | 7.632*** | 7.635*** | 7.656*** |
| Constant (SE) | (0.228) | (0.508) | (0.213) | (0.203) | (0.212) | (0.204) | (0.184) |
| N | 248 | 124 | 124 | 124 | 124 | 124 | 124 |

*Notes:* Observations are at the output level, pooling the second and third tasks. Standard errors clustered at the session level are reported in parentheses. “Theme A” indicatesone of the two themes used in the second and third tasks. Control variables include the unbalanced variables of major and one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table 3 (p. 12) — Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access

Cells found on the page: 29/29 (table_cells).

| WTP for access to ChatGPT | (1) Full Sample | (2) Above Median | (3) Below Median |
|---|---|---|---|
| Treated | −0.6058 ∗ | −0.5274 | −0.7544 |
| Treated (SE) | (0.3307) | (0.6570) | (0.6657) |
| Team | −0.9243 ∗∗ | −1.3176 ∗∗ | −0.6095 |
| Team (SE) | (0.4118) | (0.5584) | (0.4197) |
| Constant | 1.8812 ∗∗∗ | 2.3781 ∗∗∗ | 1.5194 ∗∗ |
| Constant (SE) | (0.5016) | (0.8839) | (0.6613) |
| Observations | 246 | 123 | 123 |
| R 2 | 0.0253 | 0.0760 | 0.0343 |
| Adjusted R 2 | 0.0008 | 0.0282 | −0.0157 |

*Notes:* Observations are at the participant level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of major and one of the opinion scales. ∗p<0.1; ∗∗ p<0.05; ∗∗∗ p<0.01

### Table S1 (p. 27) — Table S1: Overall structure of the experiment

Cells found on the page: 2/2 (table_cells).

|  | Control | Team | Treatment |
|---|---|---|---|
| • Task 1 | Alone | Alone | Alone |
| • Tasks 2-3 | Alone | Paired | ChatGPT |

### Table S2 (p. 31) — Table S2: Themes of the creative tasks

Cells found on the page: 3/3 (table_cells).

| Task No. | Theme |
|---|---|
| 1 | How come he/she/it looks like this? |
| 2-3 | How come he/she/it is here? |
| (in randomized order) | How come he/she/it is learning this new skill? |
| 4 | He/She/It had such a dream. |

### Table S3 (p. 75) — Table S3: Mean Grades of Outputs generated by ChatGPT and human subjects

Cells found on the page: 16/16 (table_cells).

| Theme | OpenAI Version 3.5 | OpenAI×2 Version 3.5 | Poe.com Version 3.5 | Poe.com Version 4.0 | Without ChatGPT Access Above Median | Without ChatGPT Access Below Median | With ChatGPT Access Above Median | With ChatGPT Access Below Median |
|---|---|---|---|---|---|---|---|---|
| Theme “here” | 5.62 | 6.08 | 2.85 | 4.22 | 5.90 | 5.67 | 5.71 | 5.55 |
| Theme “skill” | 7.58 | 7.57 | 7.24 | 7.16 | 6.97 | 6.82 | 6.90 | 7.10 |

*Notes:* We generated 10 ideas for each theme using ChatGPT 3.5 on the corresponding website. OpenAI×2indicates that these ideas were generated by ChatGPT conversing with itself in a brainstorming process. For ChatGPT 4, we asked the AI to generate 30 idea for the theme all at once in a single prompt. Human outputs are reported in divided samples based on participants’ performance in the Divergent Association Task (DAT) score.

### Table S4 (p. 78) — Table S4: Average and Heterogeneous Treatment Effects on Creative Performance: without control variables

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.023 | 0.076 | -0.129*** | -0.027 | -0.008 | 0.004 | 0.025 |
| Treated (SE) | (0.092) | (0.181) | (0.016) | (0.474) | (0.302) | (0.128) | (0.461) |
| Overlapping Percentage |  |  |  | -0.183 |  |  | 0.005 |
| Overlapping Percentage (SE) |  |  |  | (0.873) |  |  | (1.020) |
| Prompt Count |  |  |  |  | -0.017 |  | -0.008 |
| Prompt Count (SE) |  |  |  |  | (0.042) |  | (0.029) |
| Character Count in Prompts |  |  |  |  |  | -0.001 | -0.001 |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.001) | (0.002) |
| Theme A | -1.236*** | -1.351*** | -1.151*** | -1.148*** | -1.135*** | -1.142*** | -1.137*** |
| Theme A (SE) | (0.092) | (0.162) | (0.254) | (0.266) | (0.284) | (0.256) | (0.274) |
| Second Task | -0.031 | -0.204 | 0.124 | 0.126 | 0.131 | 0.134 | 0.135 |
| Second Task (SE) | (0.092) | (0.162) | (0.254) | (0.254) | (0.253) | (0.252) | (0.254) |
| Constant | 6.970*** | 7.026*** | 6.948*** | 6.945*** | 6.937*** | 6.939*** | 6.936*** |
| Constant (SE) | (0.085) | (0.028) | (0.187) | (0.193) | (0.198) | (0.187) | (0.191) |
| N | 248 | 124 | 124 | 124 | 124 | 124 | 124 |

*Notes:* Observations are at the output level, pooling the second and third tasks. Standard errors clustered at the session level are reported in parentheses. “Theme A” indicates oneof the two themes used in the second and third tasks. No other control variables are included.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S5 (p. 78) — Table S5: Average and Heterogeneous Treatment Effects on Creative Performance: below and above the median of grades in the first task

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.131 | 0.194 | -0.436** | -0.204 | -0.193 | -0.015 | -0.058 |
| Treated (SE) | (0.176) | (0.192) | (0.197) | (0.135) | (0.138) | (0.171) | (0.189) |
| Overlapping Percentage |  |  |  | -0.390 |  |  | -0.005 |
| Overlapping Percentage (SE) |  |  |  | (0.439) |  |  | (0.576) |
| Prompt Count |  |  |  |  | -0.031 |  | 0.012 |
| Prompt Count (SE) |  |  |  |  | (0.027) |  | (0.026) |
| Character Count in Prompts |  |  |  |  |  | -0.002*** | -0.002* |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.000) | (0.001) |
| Theme A | -1.236*** | -1.248*** | -1.206*** | -1.205*** | -1.184*** | -1.181*** | -1.186*** |
| Theme A (SE) | (0.093) | (0.073) | (0.143) | (0.143) | (0.136) | (0.129) | (0.136) |
| Second Task | -0.031 | 0.032 | -0.101 | -0.093 | -0.090 | -0.056 | -0.054 |
| Second Task (SE) | (0.093) | (0.073) | (0.143) | (0.149) | (0.137) | (0.130) | (0.131) |
| Constant | 7.484*** | 7.320*** | 7.670*** | 7.642*** | 7.650*** | 7.631*** | 7.634*** |
| Constant (SE) | (0.228) | (0.347) | (0.349) | (0.354) | (0.350) | (0.341) | (0.331) |
| N | 248 | 124 | 124 | 124 | 124 | 124 | 124 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of majorand one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S6 (p. 79) — Table S6: Average and Heterogeneous Treatment Effects on Creative Performance: Grade calculated based on two evaluators

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.032 | 0.106 | -0.088*** | -0.275 | -0.269 | 0.001 | -0.266 |
| Treated (SE) | (0.136) | (0.250) | (0.021) | (0.629) | (0.430) | (0.297) | (0.656) |
| Overlapping Percentage |  |  |  | 0.327 |  |  | 0.551 |
| Overlapping Percentage (SE) |  |  |  | (1.115) |  |  | (1.170) |
| Prompt Count |  |  |  |  | 0.025 |  | 0.045 |
| Prompt Count (SE) |  |  |  |  | (0.063) |  | (0.029) |
| Character Count in Prompts |  |  |  |  |  | -0.000 | -0.003*** |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.002) | (0.001) |
| Theme A | -1.281*** | -1.317*** | -1.284*** | -1.290*** | -1.308*** | -1.278*** | -1.306*** |
| Theme A (SE) | (0.091) | (0.220) | (0.296) | (0.314) | (0.346) | (0.310) | (0.319) |
| Second Task | -0.055 | -0.257 | 0.146 | 0.141 | 0.135 | 0.153 | 0.156 |
| Second Task (SE) | (0.091) | (0.220) | (0.296) | (0.297) | (0.298) | (0.292) | (0.290) |
| Constant | 7.756*** | 7.682*** | 7.806*** | 7.821*** | 7.813*** | 7.805*** | 7.841*** |
| Constant (SE) | (0.296) | (0.584) | (0.216) | (0.193) | (0.202) | (0.213) | (0.168) |
| N | 248 | 124 | 124 | 124 | 124 | 124 | 124 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of majorand one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S7 (p. 79) — Table S7: Average and Heterogeneous Treatment Effects on Creative Performance: difference from grades in the first task as the outcome variable

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.293** | -0.041 | -0.448*** | -0.295 | -0.203 | 0.022 | -0.123 |
| Treated (SE) | (0.132) | (0.336) | (0.076) | (0.484) | (0.347) | (0.291) | (0.411) |
| Overlapping Percentage |  |  |  | -0.268 |  |  | 0.474 |
| Overlapping Percentage (SE) |  |  |  | (0.722) |  |  | (0.889) |
| Prompt Count |  |  |  |  | -0.034 |  | -0.002 |
| Prompt Count (SE) |  |  |  |  | (0.034) |  | (0.023) |
| Character Count in Prompts |  |  |  |  |  | -0.003** | -0.002** |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.001) | (0.001) |
| Theme A | -1.236*** | -1.351*** | -1.151*** | -1.146*** | -1.119*** | -1.119*** | -1.132*** |
| Theme A (SE) | (0.093) | (0.164) | (0.258) | (0.268) | (0.277) | (0.250) | (0.270) |
| Second Task | -0.031 | -0.204 | 0.124 | 0.128 | 0.138 | 0.161 | 0.148 |
| Second Task (SE) | (0.093) | (0.164) | (0.258) | (0.257) | (0.254) | (0.239) | (0.249) |
| Constant | 0.316 | 0.469 | -0.001 | -0.014 | -0.010 | -0.004 | 7.656*** |
| Constant (SE) | (0.388) | (0.467) | (0.540) | (0.541) | (0.542) | (0.523) | (0.184) |
| N | 248 | 124 | 124 | 124 | 124 | 124 | 124 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of majorand one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S8 (p. 80) — Table S8: Heterogeneous Treatment Effects on Creative Performance: Pooling the Sample while Adding Interaction Term

Cells found on the page: 54/54 (table_cells).

| Grade | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Treated | -0.131 | -0.042 | 0.253 | 0.363 |
| Treated (SE) | (0.176) | (0.278) | (0.286) | (0.499) |
| Above Median |  | 0.206* | 0.197* | 0.194* |
| Above Median (SE) |  | (0.118) | (0.116) | (0.113) |
| Treated×Above Median |  | -0.181 | -0.189 | -0.415 |
| Treated×Above Median (SE) |  | (0.201) | (0.191) | (0.625) |
| Character Count in Prompts |  |  | -0.002*** | -0.002* |
| Character Count in Prompts (SE) |  |  | (0.000) | (0.001) |
| Character Count in Prompts×Above Median |  |  |  | 0.001 |
| Character Count in Prompts×Above Median (SE) |  |  |  | (0.002) |
| Theme A | -1.236*** | -1.236*** | -1.214*** | -1.214*** |
| Theme A (SE) | (0.093) | (0.093) | (0.079) | (0.081) |
| Second Task | -0.031 | -0.031 | -0.017 | -0.022 |
| Second Task (SE) | (0.093) | (0.093) | (0.078) | (0.085) |
| Constant | 7.484*** | 7.404*** | 7.390*** | 7.389*** |
| Constant (SE) | (0.228) | (0.227) | (0.214) | (0.216) |
| N | 248 | 248 | 248 | 248 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of major and one of the opinion scales. ∗p<0.1; ∗∗p<0.05; ∗∗∗p<0.01

### Table S9 (p. 81) — Table S9: Average and Heterogeneous Treatment Effects on Creative Performance: Theme A

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.175* | -0.109 | -0.259 | -0.103 | 0.033 | -0.075 | -0.020 |
| Treated (SE) | (0.058) | (0.365) | (0.234) | (0.282) | (0.464) | (0.223) | (0.361) |
| Overlapping Percentage |  |  |  | -0.260* |  |  | 0.380 |
| Overlapping Percentage (SE) |  |  |  | (0.103) |  |  | (0.256) |
| Prompt Count |  |  |  |  | -0.034 |  | -0.043 |
| Prompt Count (SE) |  |  |  |  | (0.029) |  | (0.062) |
| Character Count in Prompts |  |  |  |  |  | -0.001** | -0.000 |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.000) | (0.002) |
| Second Task | 0.088 | -0.049 | 0.160 | 0.159 | 0.132 | 0.160 | 0.126 |
| Second Task (SE) | (0.047) | (0.293) | (0.260) | (0.262) | (0.275) | (0.262) | (0.286) |
| Constant | 5.832*** | 5.482*** | 6.389*** | 6.379*** | 6.390*** | 6.382*** | 6.401*** |
| Constant (SE) | (0.120) | (0.360) | (0.276) | (0.263) | (0.285) | (0.277) | (0.326) |
| N | 124 | 62 | 62 | 62 | 62 | 62 | 62 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of majorand one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S10 (p. 81) — Table S10: Average and Heterogeneous Treatment Effects on Creative Performance: Theme B

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.114 | 0.087 | -0.239 | -0.362 | -0.381 | 0.333 | -0.211 |
| Treated (SE) | (0.153) | (0.046) | (0.337) | (0.476) | (0.564) | (0.550) | (0.795) |
| Overlapping Percentage |  |  |  | 0.228 |  |  | 0.919 |
| Overlapping Percentage (SE) |  |  |  | (1.212) |  |  | (0.882) |
| Prompt Count |  |  |  |  | 0.023 |  | 0.117* |
| Prompt Count (SE) |  |  |  |  | (0.123) |  | (0.047) |
| Character Count in Prompts |  |  |  |  |  | -0.004 | -0.008** |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.004) | (0.002) |
| Second Task | -0.380* | -0.638* | -0.115 | -0.119 | -0.140 | -0.075 | -0.176 |
| Second Task (SE) | (0.150) | (0.205) | (0.327) | (0.329) | (0.361) | (0.299) | (0.383) |
| Constant | 8.152*** | 8.406*** | 7.865*** | 7.872*** | 7.854*** | 7.956*** | 8.041*** |
| Constant (SE) | (0.493) | (0.908) | (0.231) | (0.213) | (0.281) | (0.310) | (0.299) |
| N | 124 | 62 | 62 | 62 | 62 | 62 | 62 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of majorand one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S11 (p. 82) — Table S11: Treatment Effect on Creative Performance: adding character count in responses as a mediating variable

Cells found on the page: 37/37 (table_cells).

| Grade | (1) | (2) | (3) |
|---|---|---|---|
| Treated | -0.245*** | -0.386*** | -0.253 |
| Treated (SE) | (0.092) | (0.045) | (0.288) |
| Character Count in Responses |  | 0.000 | 0.000 |
| Character Count in Responses (SE) |  | (0.000) | (0.000) |
| Overlapping Percentage |  |  | 0.387 |
| Overlapping Percentage (SE) |  |  | (0.804) |
| Prompt Count |  |  | -0.055 |
| Prompt Count (SE) |  |  | (0.062) |
| Character Count in Prompts |  |  | -0.002*** |
| Character Count in Prompts (SE) |  |  | (0.001) |
| Theme A | -1.151*** | -1.170*** | -1.157*** |
| Theme A (SE) | (0.258) | (0.273) | (0.237) |
| Second Task | 0.124 | 0.127 | 0.185 |
| Second Task (SE) | (0.258) | (0.257) | (0.235) |
| Constant | 7.637*** | 7.624*** | 7.583*** |
| Constant (SE) | (0.213) | (0.220) | (0.205) |
| N | 124 | 124 | 124 |

*Notes:* Observations are at the output level, pooling the second and third tasks. Standard errors clustered at the session level are reported in parentheses. “Theme A” indicates one of the two themes used in the second and third tasks. Control variables include the unbalanced variables of major and one of the opinion scales. ∗ p < 0.1; ∗∗ p < 0.05; ∗∗∗ p < 0.01

### Figure 1 (p. 8) — Figure 1: Treatment effects on creative performances

Treatment effects on creative performances (Grade and Grade Distribution)

| label | value |
|---|---|
| Team: Mean | 6.67 |
| Control: Mean | 6.32 |
| Treated: Mean | 6.31 |

Numbers found on the page: 3/3.

### Figure 2 (p. 10) — Figure 2: Willingness to pay

Willingness to pay (WTP Distribution and Transitivity)

| label | value |
|---|---|
| WTP ChatGPT minus Individual: Mean | 1.44 |
| WTP ChatGPT minus Team: Mean | 1.09 |
| WTP Team minus Individual: Mean | 0.26 |
| WTP ChatGPT minus Team (direct): Mean | 1.09 |
| WTP ChatGPT minus Team (indirect): Mean | 1.18 |

Numbers found on the page: 5/5.

### Figure 3 (p. 14) — Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI

Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI

### Numbers stated in the text

- p. 6 ✓ “On average, participants in the treatment group prompted a total of 15 times (1.92 SDs) with ChatGPT when completing the second and third tasks.” — ChatGPT prompt count
- p. 7 ✓ “The time spent on the task rose from an average of 10.33 minutes in the first task to 11.23 minutes in the second task when ChatGPT became available (p < 0.05).” — Time spent on tasks
- p. 7 ✓ “Then, time spent fell back to 9.79 minutes in the third task (the decrease equaled to 0.65 SDs, p < 0.001), possibly reflecting a learning effect.” — Time spent on the third task
- p. 7 ✓ “The percentage of words in the submitted output found in ChatGPT’s responses equaled to 59.27% (2.06 SDs).” — Output overlap with ChatGPT responses
- p. 7 ✓ “In the treatment group, participants assessed ChatGPT’s contribution to be 39.10% (2.16 SDs).” — Participant assessment of ChatGPT contribution
- p. 8 ✓ “contrast, the mean grade in the team group increases by 0.31 points (0.22 SDs, p < 0.05) relative to the control group, whose mean grade is 6.34 points” — Mean grade difference
- p. 8 ✓ “As shown in Table 2, having access to ChatGPT has a positive but statistically insignificant effect on the performance of the bottom half (column 2), whose mean grade in the control group equaled to 6.25 points.” — Effect of ChatGPT on the bottom half performance
- p. 10 ✓ “They were willing to offer a mean payment of 0.26 Yuan (0.08 SDs) for working in two-person teams relative to working individually.” — WTP for teamwork relative to working individually
- p. 10 ✓ “Their average WTP equaled to 1.09 Yuan (0.36 SDs) for working individually but with access to ChatGPT relative to working in two-person teams.” — WTP for ChatGPT access relative to teamwork
- p. 13 ✓ “reported levels of satisfaction (scale of 1 to 10) increased from 6.73 points in the control group by 0.39 points (0.18 SDs) and 0.48 points (0.22 SDs) in the treatment group and team group, respectively” — Self-reported satisfaction levels
- p. 13 ✓ “Similarly, self-reported levels of self-efficacy (scale of 1 to 10) increased from 6.89 points in the control group by 0.32 points (0.15 SDs) and 0.53 points (0.25 SDs) in the treatment group and team group, respectively.” — Self-reported self-efficacy levels
- p. 13 ✓ “Teamwork increased the participants’ perceived levels regarding how meaningful the task is (scale of 1 to 10) by 0.46 points (0.22 SDs) compared to the control group, whose average level equals to 6.60 points.” — Perceived meaningfulness of the task
- p. 13 ✓ “Yet, no significant treatment effect is found on the extent of optimism for AI to enhance human creativity (the average values for the control and treatment groups equals 6.79 points and 6.44 points out of the 1-10 scale, respectively), or the extent of optimism regarding that AI systems can have an overall positive influence on human society (the mean value for the control and treatment groups equals 7.24 points and 7.38 points out of the 1-10 scale, respectively).” — Optimism towards AI enhancement
- p. 14 ✓ “As reported in Figure 3b, human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively, while having no significant impact on communication skill.” — Self-rated skills after human-human collaboration
- p. 14 ✓ “After interacting with ChatGPT in creative tasks, the self-rated creativity increased by 0.13 SDs, the self-rated communication skill decreased by 0.10 SDs, and there were no significant changes in the self-rated levels of the two other skills.” — Self-rated skills after interacting with ChatGPT
- p. 14 ✓ “Last, as shown in Figure 3b, experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score; their effect on the DAT score are statistically insignificant.” — Modified-DAT score treatment effects
- p. 15 ✓ “WTP for access to ChatGPT relative to working alone in a future creative task on average equaled to 1.44 Yuan out of their 10-Yuan budget.” — WTP for access to ChatGPT
- p. 28 ✓ “Across the four tasks, 19.8% of the submission times exceeded 12 minutes.” — Submission times exceeding the limit
- p. 30 ✓ “We calculated the pairwise Cronbach’s alpha among the evaluations of the three evaluators for the two main tasks, which equaled to 0.67, 0.66 and 0.68 for one task, and 0.58, 0.7 and 0.52 for the other task.” — Evaluator Cronbach's alpha
- p. 31 ✓ “On average, each evaluator ended up earning 185.61 Yuan (26.20 USD).” — Evaluator earnings
- p. 32 ✓ “On average, participants received a total payment of 64.40 Chinese Yuan including a 5-Yuan show-up fee, which equaled to about 9.09 USD based on the exchange rate at the time of the experiment.” — Average participant payment
- p. 32 ✓ “The maximum and minimum values of the payment equaled to 17.5 Yuan (2.47 USD) and 323.3 Yuan (45.64 USD), respectively.” — Maximum and minimum participant payments
- p. 33 ✓ “At the time, 33.7% of the participants in our sample reported never having interacted with ChatGPT before, 47.6% of them reported recently interacting with ChatGPT less than once in a week, and the remaining 17.9% reported recently interacting with ChatGPT more than once in a week.” — Participant ChatGPT usage history
- p. 73 ✓ “Participants in the team group on average sent text chats to the other team member 24 times (2.60 SDs), and the average total character count of all texts exchanged by the two team members during the two tasks equaled to 502 characters (2.49 SDs).” — Team communication intensity
- p. 73 ✓ “The percentage of words in the submitted output found in the conversation between the team members equaled to 61.44% (1.79 SDs).” — Output overlap with team conversation
- p. 73 ✓ “in the team group, participants assessed that the other team member’s contribution was about 51.52% (2.85 SDs).” — Participant assessment of team member contribution
- p. 73 ✓ “Participants on average submitted their answers in 10.1 minutes; the median submission time equaled to 10.8 minutes; 20.5% of the submission time reached the 12-minute limit.” — Submission time statistics
- p. 77 ✓ “The coefficient of variation (CV) of the grades equals to 0.213 (0.217) and 0.218 (0.218) in the control and treatment groups, respectively, in one (the other one) of the two tasks.” — Coefficient of variation of the grades
- p. 77 ✓ “The Gini coefficient of potential payments equals to 0.66 (0.64) and 0.67 (0.66) in the control and treatment group, respectively, in one (the other one) of the two tasks.” — Gini coefficient of potential payments

## c. The estimates mapped to the estimands

### E_Grade_ChatGPT_Full — In T_creative, T_ChatGPT versus C on Grade, for Full Sample, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_Full_1 | main | Table 2, col (1) Treated and Control, row Treated | Main specification with basic controls |  |  |  |  |  |  | 248 | -0.131 | -0.131 | mean_difference | points | 0.176 |  |  |  |  | session | p. 9 ✗ “-0.131” | p. 7 ✓ “pooling the second and third tasks, there is no difference in the mean grade between the treatment and control groups (also see column 1 of Table 2).” |
| E_Grade_ChatGPT_Full_2 | robustness | Figure 1, panel (b), row Control / Treated | Descriptive per-arm means |  | 6.32 |  |  | 6.31 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Control: Mean 6.32 Treated: Mean 6.31” |  |
| E_Grade_ChatGPT_Full_3 | robustness | Table S4, col (1) Treated and Control, row Treated | Without control variables |  |  |  |  |  |  | 248 | -0.023 | -0.023 | mean_difference | points | 0.092 |  |  |  |  | session | p. 78 ✗ “-0.023” |  |

*Why E_Grade_ChatGPT_Full_1 is the main estimate:* Featured in the text as the primary result for the full sample on creative performance.

### E_Grade_Team_Full — In T_creative, T_Team versus C on Grade, for Full Sample, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_Team_Full_1 | main | text | Stated in text |  | 6.34 |  |  |  |  |  | 0.31 | 0.31 | mean_difference | points |  |  |  | < 0.05 |  |  | p. 8 ✓ “contrast, the mean grade in the team group increases by 0.31 points (0.22 SDs, p < 0.05) relative to the control group, whose mean grade is 6.34 points” |  |
| E_Grade_Team_Full_2 | robustness | Figure 1, panel (b), row Team | Descriptive per-arm means |  | 6.32 |  |  | 6.67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Team: Mean 6.67 Control: Mean 6.32” |  |

*Why E_Grade_Team_Full_1 is the main estimate:* Primary estimate reported in text

### E_Grade_ChatGPT_BelowDAT — In T_creative, T_ChatGPT versus C on Grade, for Below Median DAT, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_BelowDAT_1 | main | Table 2, col (2) Below Median, row Treated | Main specification for Below Median DAT |  |  |  |  |  |  | 124 | 0.011 | 0.011 | mean_difference | points | 0.264 |  |  |  |  | session | p. 9 ✗ “0.011” | p. 8 ✓ “having access to ChatGPT has a positive but statistically insignificant effect on the performance of the bottom half (column 2), whose mean grade in the control group equaled to 6.25 points.” |
| E_Grade_ChatGPT_BelowDAT_2 | robustness | Table S4, col (2) Below Median, row Treated | Without control variables |  |  |  |  |  |  | 124 | 0.076 | 0.076 | mean_difference | points | 0.181 |  |  |  |  | session | p. 78 ✗ “0.076” |  |

*Why E_Grade_ChatGPT_BelowDAT_1 is the main estimate:* Highlighted in the text for the below-median subgroup.

### E_Grade_ChatGPT_AboveDAT — In T_creative, T_ChatGPT versus C on Grade, for Above Median DAT, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_AboveDAT_1 | main | Table 2, col (3) Above Median, row Treated | Main specification for Above Median DAT |  |  |  |  |  |  | 124 | -0.245*** | -0.245 | mean_difference | points | 0.092 |  |  |  |  | session | p. 9 ✗ “-0.245***” | p. 8 ✓ “the performance of the top half significantly dropped by about 0.25 points (0.16 SDs,p < 0.01) relative to the 8 Electronic copy available” |
| E_Grade_ChatGPT_AboveDAT_2 | robustness | Table 2, col (4) Above Median, row Treated | Adding overlapping percentage |  |  |  |  |  |  | 124 | -0.225 | -0.225 | mean_difference | points | 0.379 |  |  |  |  | session | p. 9 ✗ “-0.225” |  |
| E_Grade_ChatGPT_AboveDAT_3 | robustness | Table S4, col (3) Above Median, row Treated | Without control variables |  |  |  |  |  |  | 124 | -0.129*** | -0.129 | mean_difference | points | 0.016 |  |  |  |  | session | p. 78 ✗ “-0.129***” |  |

*Why E_Grade_ChatGPT_AboveDAT_1 is the main estimate:* Highlighted in the text for the above-median subgroup.

### E_Grade_ChatGPT_BelowFirst — In T_creative, T_ChatGPT versus C on Grade, for Below Median First Task Grade, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_BelowFirst_1 | main | Table S5, col (2) Below Median, row Treated | Below Median of grades in first task |  |  |  |  |  |  | 124 | 0.194 | 0.194 | mean_difference | points | 0.192 |  |  |  |  | session | p. 78 ✗ “0.194” |  |

*Why E_Grade_ChatGPT_BelowFirst_1 is the main estimate:* Only estimate for this subgroup

### E_Grade_ChatGPT_AboveFirst — In T_creative, T_ChatGPT versus C on Grade, for Above Median First Task Grade, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_AboveFirst_1 | main | Table S5, col (3) Above Median, row Treated | Above Median of grades in first task |  |  |  |  |  |  | 124 | -0.436** | -0.436 | mean_difference | points | 0.197 |  |  |  |  | session | p. 78 ✗ “-0.436**” |  |

*Why E_Grade_ChatGPT_AboveFirst_1 is the main estimate:* Primary estimate for this subgroup

### E_Grade_ChatGPT_InteractionDAT — In T_creative, T_ChatGPT versus C on Grade, for Interaction (Above vs Below median DAT), at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_InteractionDAT_1 | main | Table S8, col (2), row TreatedAbove Median | Interaction term added to pooled regression |  |  |  |  |  |  | 248 | -0.181 | -0.181 | interaction | points | 0.201 |  |  |  |  | session | p. 80 ✗ “-0.181” |  |

*Why E_Grade_ChatGPT_InteractionDAT_1 is the main estimate:* First column introducing the interaction term

### E_Grade_ChatGPT_ThemeA_Full — In T_creative, T_ChatGPT versus C on Grade, for Theme A, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_ThemeA_Full_1 | main | Table S9, col (1) Treated and Control, row Treated | Theme A subset |  |  |  |  |  |  | 124 | -0.175* | -0.175 | mean_difference | points | 0.058 |  |  |  |  | session | p. 81 ✗ “-0.175*” |  |

*Why E_Grade_ChatGPT_ThemeA_Full_1 is the main estimate:* Primary estimate for Theme A sample

### E_Grade_ChatGPT_ThemeA_BelowDAT — In T_creative, T_ChatGPT versus C on Grade, for Theme A, Below Median DAT, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_ThemeA_BelowDAT_1 | main | Table S9, col (2) Below Median, row Treated | Theme A Below Median DAT |  |  |  |  |  |  | 62 | -0.109 | -0.109 | mean_difference | points | 0.365 |  |  |  |  | session | p. 81 ✗ “-0.109” |  |

*Why E_Grade_ChatGPT_ThemeA_BelowDAT_1 is the main estimate:* Primary estimate for Theme A Below Median sample

### E_Grade_ChatGPT_ThemeA_AboveDAT — In T_creative, T_ChatGPT versus C on Grade, for Theme A, Above Median DAT, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_ThemeA_AboveDAT_1 | main | Table S9, col (3) Above Median, row Treated | Theme A Above Median DAT |  |  |  |  |  |  | 62 | -0.259 | -0.259 | mean_difference | points | 0.234 |  |  |  |  | session | p. 81 ✗ “-0.259” |  |

*Why E_Grade_ChatGPT_ThemeA_AboveDAT_1 is the main estimate:* Primary estimate for Theme A Above Median sample

### E_Grade_ChatGPT_ThemeB_Full — In T_creative, T_ChatGPT versus C on Grade, for Theme B, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_ThemeB_Full_1 | main | Table S10, col (1) Treated and Control, row Treated | Theme B subset |  |  |  |  |  |  | 124 | -0.114 | -0.114 | mean_difference | points | 0.153 |  |  |  |  | session | p. 81 ✗ “-0.114” |  |

*Why E_Grade_ChatGPT_ThemeB_Full_1 is the main estimate:* Primary estimate for Theme B sample

### E_Grade_ChatGPT_ThemeB_BelowDAT — In T_creative, T_ChatGPT versus C on Grade, for Theme B, Below Median DAT, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_ThemeB_BelowDAT_1 | main | Table S10, col (2) Below Median, row Treated | Theme B Below Median DAT |  |  |  |  |  |  | 62 | 0.087 | 0.087 | mean_difference | points | 0.046 |  |  |  |  | session | p. 81 ✗ “0.087” |  |

*Why E_Grade_ChatGPT_ThemeB_BelowDAT_1 is the main estimate:* Primary estimate for Theme B Below Median sample

### E_Grade_ChatGPT_ThemeB_AboveDAT — In T_creative, T_ChatGPT versus C on Grade, for Theme B, Above Median DAT, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade_ChatGPT_ThemeB_AboveDAT_1 | main | Table S10, col (3) Above Median, row Treated | Theme B Above Median DAT |  |  |  |  |  |  | 62 | -0.239 | -0.239 | mean_difference | points | 0.337 |  |  |  |  | session | p. 81 ✗ “-0.239” |  |

*Why E_Grade_ChatGPT_ThemeB_AboveDAT_1 is the main estimate:* Primary estimate for Theme B Above Median sample

### E_Grade2eval_ChatGPT_Full — In T_creative, T_ChatGPT versus C on Grade_2eval, for Full Sample, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade2eval_ChatGPT_Full_1 | main | Table S6, col (1) Treated and Control, row Treated | Grade based on two evaluators |  |  |  |  |  |  | 248 | -0.032 | -0.032 | mean_difference | points | 0.136 |  |  |  |  | session | p. 79 ✗ “-0.032” |  |

*Why E_Grade2eval_ChatGPT_Full_1 is the main estimate:* Primary estimate using two evaluators

### E_Grade2eval_ChatGPT_BelowDAT — In T_creative, T_ChatGPT versus C on Grade_2eval, for Below Median DAT, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade2eval_ChatGPT_BelowDAT_1 | main | Table S6, col (2) Below Median, row Treated | Grade based on two evaluators, Below Median |  |  |  |  |  |  | 124 | 0.106 | 0.106 | mean_difference | points | 0.25 |  |  |  |  | session | p. 79 ✗ “0.106” |  |

*Why E_Grade2eval_ChatGPT_BelowDAT_1 is the main estimate:* Primary estimate using two evaluators for below median

### E_Grade2eval_ChatGPT_AboveDAT — In T_creative, T_ChatGPT versus C on Grade_2eval, for Above Median DAT, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Grade2eval_ChatGPT_AboveDAT_1 | main | Table S6, col (3) Above Median, row Treated | Grade based on two evaluators, Above Median |  |  |  |  |  |  | 124 | -0.088*** | -0.088 | mean_difference | points | 0.021 |  |  |  |  | session | p. 79 ✗ “-0.088***” |  |

*Why E_Grade2eval_ChatGPT_AboveDAT_1 is the main estimate:* Primary estimate using two evaluators for above median

### E_Gradediff_ChatGPT_Full — In T_creative, T_ChatGPT versus C on Grade_diff, for Full Sample, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Gradediff_ChatGPT_Full_1 | main | Table S7, col (1) Treated and Control, row Treated | Grade difference from first task |  |  |  |  |  |  | 248 | -0.293** | -0.293 | mean_difference | points | 0.132 |  |  |  |  | session | p. 79 ✗ “-0.293**” |  |

*Why E_Gradediff_ChatGPT_Full_1 is the main estimate:* Primary estimate for Grade difference

### E_Gradediff_ChatGPT_BelowDAT — In T_creative, T_ChatGPT versus C on Grade_diff, for Below Median DAT, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Gradediff_ChatGPT_BelowDAT_1 | main | Table S7, col (2) Below Median, row Treated | Grade diff from first task, Below Median |  |  |  |  |  |  | 124 | -0.041 | -0.041 | mean_difference | points | 0.336 |  |  |  |  | session | p. 79 ✗ “-0.041” |  |

*Why E_Gradediff_ChatGPT_BelowDAT_1 is the main estimate:* Primary estimate for Grade diff below median

### E_Gradediff_ChatGPT_AboveDAT — In T_creative, T_ChatGPT versus C on Grade_diff, for Above Median DAT, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Gradediff_ChatGPT_AboveDAT_1 | main | Table S7, col (3) Above Median, row Treated | Grade diff from first task, Above Median |  |  |  |  |  |  | 124 | -0.448*** | -0.448 | mean_difference | points | 0.076 |  |  |  |  | session | p. 79 ✗ “-0.448***” |  |

*Why E_Gradediff_ChatGPT_AboveDAT_1 is the main estimate:* Primary estimate for Grade diff above median

### E_Timespent_ChatGPT_Second — In T_creative, T_ChatGPT versus C_prior on Time_spent, for Full Sample, at Second Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Timespent_ChatGPT_Second_1 | main | text | Descriptive pre-post comparison |  | 10.33 |  |  | 11.23 |  |  |  |  |  |  |  |  |  | < 0.05 |  |  | p. 7 ✓ “The time spent on the task rose from an average of 10.33 minutes in the first task to 11.23 minutes in the second task when ChatGPT became available (p < 0.05).” |  |

*Why E_Timespent_ChatGPT_Second_1 is the main estimate:* Only estimate for this outcome stated in text

### E_Timespent_ChatGPT_Third — In T_creative, T_ChatGPT versus C_prior on Time_spent, for Full Sample, at Third Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Timespent_ChatGPT_Third_1 | main | text | Descriptive pre-post comparison |  | 10.33 |  |  | 9.79 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Then, time spent fell back to 9.79 minutes in the third task” |  |

*Why E_Timespent_ChatGPT_Third_1 is the main estimate:* Only estimate for this outcome stated in text

### E_WTP_ChatGPT_Full — In T_WTP, T_ChatGPT versus C on WTP, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_WTP_ChatGPT_Full_1 | main | Table 3, col (1) Full Sample, row Treated | Main regression on WTP |  |  |  |  |  |  | 246 | −0.6058 ∗ | -0.6058 | mean_difference | Yuan | 0.3307 |  |  |  |  | session | p. 12 ✗ “−0.6058 ∗” | p. 9 ✓ “the WTP of those in the treatment group reduces by 0.22 SDs (p < 0.1)” |

*Why E_WTP_ChatGPT_Full_1 is the main estimate:* Featured in the text as the primary WTP result.

### E_WTP_Team_Full — In T_WTP, T_Team versus C on WTP, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_WTP_Team_Full_1 | main | Table 3, col (1) Full Sample, row Team | Main regression on WTP |  |  |  |  |  |  | 246 | −0.9243 ∗∗ | -0.9243 | mean_difference | Yuan | 0.4118 |  |  |  |  | session | p. 12 ✗ “−0.9243 ∗∗” | p. 11 ✓ “that in the team group reduces by 0.34 SDs (p < 0.05).” |

*Why E_WTP_Team_Full_1 is the main estimate:* Primary estimate of Team effect on WTP

### E_WTP_ChatGPT_AboveDAT — In T_WTP, T_ChatGPT versus C on WTP, for Above Median DAT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_WTP_ChatGPT_AboveDAT_1 | main | Table 3, col (2) Above Median, row Treated | WTP Above Median DAT |  |  |  |  |  |  | 123 | −0.5274 | -0.5274 | mean_difference | Yuan | 0.657 |  |  |  |  | session | p. 12 ✗ “−0.5274” |  |

*Why E_WTP_ChatGPT_AboveDAT_1 is the main estimate:* Heterogeneous effect reported in main table

### E_WTP_Team_AboveDAT — In T_WTP, T_Team versus C on WTP, for Above Median DAT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_WTP_Team_AboveDAT_1 | main | Table 3, col (2) Above Median, row Team | WTP Team Above Median DAT |  |  |  |  |  |  | 123 | −1.3176 ∗∗ | -1.3176 | mean_difference | Yuan | 0.5584 |  |  |  |  | session | p. 12 ✗ “−1.3176 ∗∗” |  |

*Why E_WTP_Team_AboveDAT_1 is the main estimate:* Heterogeneous effect reported in main table

### E_WTP_ChatGPT_BelowDAT — In T_WTP, T_ChatGPT versus C on WTP, for Below Median DAT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_WTP_ChatGPT_BelowDAT_1 | main | Table 3, col (3) Below Median, row Treated | WTP Below Median DAT |  |  |  |  |  |  | 123 | −0.7544 | -0.7544 | mean_difference | Yuan | 0.6657 |  |  |  |  | session | p. 12 ✗ “−0.7544” |  |

*Why E_WTP_ChatGPT_BelowDAT_1 is the main estimate:* Heterogeneous effect reported in main table

### E_WTP_Team_BelowDAT — In T_WTP, T_Team versus C on WTP, for Below Median DAT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_WTP_Team_BelowDAT_1 | main | Table 3, col (3) Below Median, row Team | WTP Team Below Median DAT |  |  |  |  |  |  | 123 | −0.6095 | -0.6095 | mean_difference | Yuan | 0.4197 |  |  |  |  | session | p. 12 ✗ “−0.6095” |  |

*Why E_WTP_Team_BelowDAT_1 is the main estimate:* Heterogeneous effect reported in main table

### E_Satisfaction_ChatGPT — In T_survey, T_ChatGPT versus C on Satisfaction, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Satisfaction_ChatGPT_1 | main | text | Survey question |  | 6.73 |  |  |  |  |  | 0.39 | 0.39 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “reported levels of satisfaction (scale of 1 to 10) increased from 6.73 points in the control group by 0.39 points (0.18 SDs)” |  |

*Why E_Satisfaction_ChatGPT_1 is the main estimate:* Explicitly stated with numbers in text

### E_Satisfaction_Team — In T_survey, T_Team versus C on Satisfaction, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Satisfaction_Team_1 | main | text | Survey question |  | 6.73 |  |  |  |  |  | 0.48 | 0.48 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “and 0.48 points (0.22 SDs) in the team group, respectively” |  |

*Why E_Satisfaction_Team_1 is the main estimate:* Explicitly stated with numbers in text

### E_SelfEfficacy_ChatGPT — In T_survey, T_ChatGPT versus C on Self_efficacy, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_SelfEfficacy_ChatGPT_1 | main | text | Survey question |  | 6.89 |  |  |  |  |  | 0.32 | 0.32 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “self-reported levels of self-efficacy (scale of 1 to 10) increased from 6.89 points in the control group by 0.32 points (0.15 SDs)” |  |

*Why E_SelfEfficacy_ChatGPT_1 is the main estimate:* Explicitly stated with numbers in text

### E_SelfEfficacy_Team — In T_survey, T_Team versus C on Self_efficacy, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_SelfEfficacy_Team_1 | main | text | Survey question |  | 6.89 |  |  |  |  |  | 0.53 | 0.53 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “and 0.53 points (0.25 SDs) in the team group, respectively.” |  |

*Why E_SelfEfficacy_Team_1 is the main estimate:* Explicitly stated with numbers in text

### E_Meaningfulness_ChatGPT — In T_survey, T_ChatGPT versus C on Meaningfulness, for Full Sample

*No estimate mapped.*

### E_Meaningfulness_Team — In T_survey, T_Team versus C on Meaningfulness, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Meaningfulness_Team_1 | main | text | Survey question |  | 6.6 |  |  |  |  |  | 0.46 | 0.46 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Teamwork increased the participants’ perceived levels regarding how meaningful the task is (scale of 1 to 10) by 0.46 points (0.22 SDs) compared to the control group, whose average level equals to 6.60 points.” |  |

*Why E_Meaningfulness_Team_1 is the main estimate:* Explicitly stated with numbers in text

### E_OpAICreative_ChatGPT — In T_survey, T_ChatGPT versus C on Opinion_AI_creative, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_OpAICreative_ChatGPT_1 | main | text | Survey question |  | 6.03 |  |  |  |  |  | -0.64 | -0.64 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “made people less likely to believe that AI systems are creative (a decrease from 6.03 points out of the 1-10 scale in the control group by 0.64 points, 0.31 SDs)” |  |

*Why E_OpAICreative_ChatGPT_1 is the main estimate:* Explicitly stated with numbers in text

### E_OpAICreative_Team — In T_survey, T_Team versus C on Opinion_AI_creative, for Full Sample

*No estimate mapped.*

### E_OpAIReplaces_ChatGPT — In T_survey, T_ChatGPT versus C on Opinion_AI_replaces, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_OpAIReplaces_ChatGPT_1 | main | text | Survey question |  | 5.22 |  |  |  |  |  | -0.53 | -0.53 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “less likely to believe that AI might replace human in creative sectors (a decrease from 5.22 points out of the 1-10 scale in the control group by 0.53 points, 0.28 SDs)” |  |

*Why E_OpAIReplaces_ChatGPT_1 is the main estimate:* Explicitly stated with numbers in text

### E_OpAIReplaces_Team — In T_survey, T_Team versus C on Opinion_AI_replaces, for Full Sample

*No estimate mapped.*

### E_OpAIEnhance_ChatGPT — In T_survey, T_ChatGPT versus C on Opinion_AI_enhance, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_OpAIEnhance_ChatGPT_1 | main | text | Survey question descriptive means |  | 6.79 |  |  | 6.44 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “no significant treatment effect is found on the extent of optimism for AI to enhance human creativity (the average values for the control and treatment groups equals 6.79 points and 6.44 points out of the 1-10 scale, respectively)” |  |

*Why E_OpAIEnhance_ChatGPT_1 is the main estimate:* Means listed without test

### E_OpAIEnhance_Team — In T_survey, T_Team versus C on Opinion_AI_enhance, for Full Sample

*No estimate mapped.*

### E_OpAIGeneral_ChatGPT — In T_survey, T_ChatGPT versus C on Opinion_AI_general, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_OpAIGeneral_ChatGPT_1 | main | text | Survey question descriptive means |  | 7.24 |  |  | 7.38 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “optimism regarding that AI systems can have an overall positive influence on human society (the mean value for the control and treatment groups equals 7.24 points and 7.38 points out of the 1-10 scale, respectively).” |  |

*Why E_OpAIGeneral_ChatGPT_1 is the main estimate:* Means listed without test

### E_OpAIGeneral_Team — In T_survey, T_Team versus C on Opinion_AI_general, for Full Sample

*No estimate mapped.*

### E_SkillCreative_ChatGPT — In T_survey, T_ChatGPT versus C on Skill_creative, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_SkillCreative_ChatGPT_1 | main | text | Survey question |  |  |  |  |  |  |  | 0.13 | 0.13 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “After interacting with ChatGPT in creative tasks, the self-rated creativity increased by 0.13 SDs” |  |

*Why E_SkillCreative_ChatGPT_1 is the main estimate:* Explicitly stated with numbers in text

### E_SkillCreative_Team — In T_survey, T_Team versus C on Skill_creative, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_SkillCreative_Team_1 | main | text | Survey question |  |  |  |  |  |  |  | 0.23 | 0.23 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs” |  |

*Why E_SkillCreative_Team_1 is the main estimate:* Explicitly stated with numbers in text

### E_SkillProblem_ChatGPT — In T_survey, T_ChatGPT versus C on Skill_problem, for Full Sample

*No estimate mapped.*

### E_SkillProblem_Team — In T_survey, T_Team versus C on Skill_problem, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_SkillProblem_Team_1 | main | text | Survey question |  |  |  |  |  |  |  | 0.15 | 0.15 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively” |  |

*Why E_SkillProblem_Team_1 is the main estimate:* Explicitly stated with numbers in text

### E_SkillCollab_ChatGPT — In T_survey, T_ChatGPT versus C on Skill_collab, for Full Sample

*No estimate mapped.*

### E_SkillCollab_Team — In T_survey, T_Team versus C on Skill_collab, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_SkillCollab_Team_1 | main | text | Survey question |  |  |  |  |  |  |  | 0.10 | 0.1 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively” |  |

*Why E_SkillCollab_Team_1 is the main estimate:* Explicitly stated with numbers in text

### E_SkillComm_ChatGPT — In T_survey, T_ChatGPT versus C on Skill_comm, for Full Sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_SkillComm_ChatGPT_1 | main | text | Survey question |  |  |  |  |  |  |  | -0.10 | -0.1 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “the self-rated communication skill decreased by 0.10 SDs” |  |

*Why E_SkillComm_ChatGPT_1 is the main estimate:* Explicitly stated with numbers in text

### E_SkillComm_Team — In T_survey, T_Team versus C on Skill_comm, for Full Sample

*No estimate mapped.*

### E_DAT_ChatGPT — In T_DAT, T_ChatGPT versus C on DAT_score, for Full Sample, at Post-treatment

*No estimate mapped.*

### E_DAT_Team — In T_DAT, T_Team versus C on DAT_score, for Full Sample, at Post-treatment

*No estimate mapped.*

### E_modDAT_ChatGPT — In T_modDAT, T_ChatGPT versus C on modDAT_score, for Full Sample, at Post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_modDAT_ChatGPT_1 | main | text | Creativity score regression stated in text |  |  |  |  |  |  |  | 0.15 | 0.15 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score” |  |

*Why E_modDAT_ChatGPT_1 is the main estimate:* Explicitly stated with numbers in text

### E_modDAT_Team — In T_modDAT, T_Team versus C on modDAT_score, for Full Sample, at Post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_modDAT_Team_1 | main | text | Creativity score regression stated in text |  |  |  |  |  |  |  | 0.19 | 0.19 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score” |  |

*Why E_modDAT_Team_1 is the main estimate:* Explicitly stated with numbers in text

### E_PromptCount_Desc — In T_creative, T_ChatGPT versus C_none on Prompt_count, for Full Sample, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_PromptCount_Desc_1 | main | text | Descriptive statistics |  |  |  |  | 15 | 1.92 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “On average, participants in the treatment group prompted a total of 15 times (1.92 SDs) with ChatGPT when completing the second and third tasks.” |  |

*Why E_PromptCount_Desc_1 is the main estimate:* Only estimate for this descriptive estimand

### E_PromptChars_Desc — In T_creative, T_ChatGPT versus C_none on Prompt_chars, for Full Sample, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_PromptChars_Desc_1 | main | text | Descriptive statistics |  |  |  |  | 397 | 1.99 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “The average total character count of all prompts during the two tasks equaled 397 characters (1.99 SDs)” |  |

*Why E_PromptChars_Desc_1 is the main estimate:* Only estimate for this descriptive estimand

### E_ResponseChars_Desc — In T_creative, T_ChatGPT versus C_none on Response_chars, for Full Sample, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_ResponseChars_Desc_1 | main | text | Descriptive statistics |  |  |  |  | 4939 | 1.96 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “ChatGPT’s responses with an average total character count of 4939 characters (1.96 SDs).” |  |

*Why E_ResponseChars_Desc_1 is the main estimate:* Only estimate for this descriptive estimand

### E_OverlapPct_Desc — In T_creative, T_ChatGPT versus C_none on Overlap_pct, for Full Sample, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_OverlapPct_Desc_1 | main | text | Descriptive statistics |  |  |  |  | 59.27 | 2.06 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The percentage of words in the submitted output found in ChatGPT’s responses equaled to 59.27% (2.06 SDs).” |  |

*Why E_OverlapPct_Desc_1 is the main estimate:* Only estimate for this descriptive estimand

### E_AssessedContrib_Desc — In T_creative, T_ChatGPT versus C_none on Assessed_contrib, for Full Sample, at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_AssessedContrib_Desc_1 | main | text | Descriptive statistics |  |  |  |  | 39.1 | 2.16 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “In the treatment group, participants assessed ChatGPT’s contribution to be 39.10% (2.16 SDs).” |  |

*Why E_AssessedContrib_Desc_1 is the main estimate:* Only estimate for this descriptive estimand

### E_PromptCount_Assoc — In T_creative, T_ChatGPT versus C_none on Prompt_count, for Interaction (Above vs Below median DAT), at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_PromptCount_Assoc_1 | main | text | Subgroup means |  | 16 |  |  | 14 |  |  |  |  |  |  |  |  |  |  |  |  | p. 73 ✓ “Participants among the top half and the bottom half depending on the creative potential prompted 14 and 16 times, respectively” |  |

*Why E_PromptCount_Assoc_1 is the main estimate:* Descriptive subgroup means

### E_PromptChars_Assoc — In T_creative, T_ChatGPT versus C_none on Prompt_chars, for Interaction (Above vs Below median DAT), at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_PromptChars_Assoc_1 | main | text | Subgroup means |  | 401 |  |  | 380 |  |  |  |  |  |  |  |  |  |  |  |  | p. 73 ✓ “which contained 380 and 401 characters in total” |  |

*Why E_PromptChars_Assoc_1 is the main estimate:* Descriptive subgroup means

### E_OverlapPct_Assoc — In T_creative, T_ChatGPT versus C_none on Overlap_pct, for Interaction (Above vs Below median DAT), at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_OverlapPct_Assoc_1 | main | text | Subgroup means |  | 61.0 |  |  | 55.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 73 ✓ “with overlapping percentages of the output equal to 55.8% and 61.0%” |  |

*Why E_OverlapPct_Assoc_1 is the main estimate:* Descriptive subgroup means

### E_AssessedContrib_Assoc — In T_creative, T_ChatGPT versus C_none on Assessed_contrib, for Interaction (Above vs Below median DAT), at Tasks 2 and 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_AssessedContrib_Assoc_1 | main | text | Subgroup means |  | 40.9 |  |  | 37.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 73 ✓ “and the subjective estimation of ChatGPT’s contribution equal to 37.4% and 40.9%” |  |

*Why E_AssessedContrib_Assoc_1 is the main estimate:* Descriptive subgroup means

### Estimands without a number

- E_Meaningfulness_ChatGPT: The text states the difference is not statistically significant but provides no numbers.
- E_OpAICreative_Team: The text mentions no significant treatment effect but does not provide numbers.
- E_OpAIReplaces_Team: The text mentions no significant treatment effect but does not provide numbers.
- E_OpAIEnhance_Team: The text mentions no significant treatment effect but does not provide numbers.
- E_OpAIGeneral_Team: The text mentions no significant treatment effect but does not provide numbers.
- E_SkillProblem_ChatGPT: The text states no significant changes but provides no numbers.
- E_SkillCollab_ChatGPT: The text states no significant changes but provides no numbers.
- E_SkillComm_Team: The text states no significant impact but provides no numbers.
- E_DAT_ChatGPT: The text states the effect is statistically insignificant but provides no numbers.
- E_DAT_Team: The text states the effect is statistically insignificant but provides no numbers.

### Effect estimates in the exhibits that belong to no estimand

- Figure 2, Distribution of Willingness to Pay: Directly elicited WTP for completing the task individually with ChatGPT vs individually without AI, vs Team, and their transitivity
- Table S3, Table rows reporting OpenAI Version 3.5, OpenAIx2 Version 3.5, Poe.com Version 3.5, Poe.com Version 4.0: Descriptive statistics on the creativity scores of outputs directly generated by ChatGPT models without human intervention
- text, Page 77 text quote: Coefficient of variation of the grades and Gini coefficient of potential payments

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2023 (p. 5 ✓) |
| period_start_month | 5 |
| period_end_year | 2023 (p. 5 ✓) |
| period_end_month | 6 |
| sample_size | 246 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study assigned participants to work on creative ideation tasks either alone, with ChatGPT, or in teams. They also completed several other secondary cognitive/survey tasks." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Creative picture generation tasks" |
| task_label | "ideation" (p. 4 ✓) |
| soc_major_group | "27" (p. 3 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants generate a description of an idea for a creative picture to be drawn by AI." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 63 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks individually without access to generative AI." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (ChatGPT)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks individually while having access to ChatGPT 3.5." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 26 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 122 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks randomly matched into anonymous pairs to work as teams." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "First task (pre-treatment baseline)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 246 (p. 4 ✓) |
| arm_description | "Completed the first creative task individually before receiving access to any treatment condition." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No comparison (descriptive)" |
| is_baseline | true |
| control_type | "none" (p. 6 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Used as a dummy reference arm for descriptive single-arm statistics of ChatGPT usage." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Willingness-to-pay elicitation" |
| task_label | "other" [proposed: willingness_to_pay] (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 29 ✓) |
| task_embodiment | "remote" (p. 29 ✓) |
| task_notes | "WTP elicited via BDM mechanism." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 63 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks individually without access to generative AI." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (ChatGPT)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks individually while having access to ChatGPT 3.5." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 122 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks randomly matched into anonymous pairs to work as teams." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Survey on subjective experiences and attitudes" |
| task_label | "other" [proposed: survey] (p. 26 ✗) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Survey regarding attitudes on AI." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 63 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks individually without access to generative AI." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (ChatGPT)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks individually while having access to ChatGPT 3.5." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 122 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks randomly matched into anonymous pairs to work as teams." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Divergent Association Task" |
| task_label | "ideation" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 46 ✓) |
| task_notes | "Measures divergent thinking." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 63 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks individually without access to generative AI." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (ChatGPT)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks individually while having access to ChatGPT 3.5." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 122 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks randomly matched into anonymous pairs to work as teams." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Modified Divergent Association Task" |
| task_label | "ideation" (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 48 ✓) |
| task_notes | "Modified version of the DAT." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 63 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks individually without access to generative AI." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (ChatGPT)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks individually while having access to ChatGPT 3.5." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 122 (p. 7 ✓) |
| arm_description | "Completed the second and third creative tasks randomly matched into anonymous pairs to work as teams." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

5 task(s), 17 arm(s), 102 result row(s) (44 reference-arm rows, 96 marked main). Quotes found: 364/370.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Grade on creative performance | Full Sample | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table 2, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade on creative performance | Full Sample | Tasks 2 and 3 | main | ✓ |  |  |  | -0.131 | 0.176 |  | Table 2, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade on creative performance | Full Sample | Tasks 2 and 3 | robustness |  |  | 6.31 |  |  |  |  | Figure 1, panel (b), row Control / Treated |
| T1 | T1 | C | Grade on creative performance | Full Sample | Tasks 2 and 3 | robustness |  |  |  |  | -0.023 | 0.092 |  | Table S4, col (1) Treated and Control, row Treated |
| T1 | T2 | C | Grade on creative performance | Full Sample | Tasks 2 and 3 | main | ✓ |  |  |  | 0.31 |  | < 0.05 | text |
| T1 | T2 | C | Grade on creative performance | Full Sample | Tasks 2 and 3 | robustness |  |  | 6.67 |  |  |  |  | Figure 1, panel (b), row Team |
| T1 | C |  | Grade on creative performance | Below Median DAT | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table 2, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade on creative performance | Below Median DAT | Tasks 2 and 3 | main | ✓ |  |  |  | 0.011 | 0.264 |  | Table 2, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade on creative performance | Below Median DAT | Tasks 2 and 3 | robustness |  |  |  |  | 0.076 | 0.181 |  | Table S4, col (2) Below Median, row Treated |
| T1 | C |  | Grade on creative performance | Above Median DAT | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table 2, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade on creative performance | Above Median DAT | Tasks 2 and 3 | main | ✓ |  |  |  | -0.245*** | 0.092 |  | Table 2, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade on creative performance | Above Median DAT | Tasks 2 and 3 | robustness |  |  |  |  | -0.225 | 0.379 |  | Table 2, col (4) Above Median, row Treated |
| T1 | T1 | C | Grade on creative performance | Above Median DAT | Tasks 2 and 3 | robustness |  |  |  |  | -0.129*** | 0.016 |  | Table S4, col (3) Above Median, row Treated |
| T1 | C |  | Grade on creative performance | Below Median First Task Grade | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S5, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade on creative performance | Below Median First Task Grade | Tasks 2 and 3 | main | ✓ |  |  |  | 0.194 | 0.192 |  | Table S5, col (2) Below Median, row Treated |
| T1 | C |  | Grade on creative performance | Above Median First Task Grade | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S5, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade on creative performance | Above Median First Task Grade | Tasks 2 and 3 | main | ✓ |  |  |  | -0.436** | 0.197 |  | Table S5, col (3) Above Median, row Treated |
| T1 | C |  | Grade on creative performance | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S8, col (2), row TreatedAbove Median |
| T1 | T1 | C | Grade on creative performance | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | main | ✓ |  |  |  | -0.181 | 0.201 |  | Table S8, col (2), row TreatedAbove Median |
| T1 | C |  | Grade on creative performance | Theme A | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S9, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade on creative performance | Theme A | Tasks 2 and 3 | main | ✓ |  |  |  | -0.175* | 0.058 |  | Table S9, col (1) Treated and Control, row Treated |
| T1 | C |  | Grade on creative performance | Theme A, Below Median DAT | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S9, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade on creative performance | Theme A, Below Median DAT | Tasks 2 and 3 | main | ✓ |  |  |  | -0.109 | 0.365 |  | Table S9, col (2) Below Median, row Treated |
| T1 | C |  | Grade on creative performance | Theme A, Above Median DAT | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S9, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade on creative performance | Theme A, Above Median DAT | Tasks 2 and 3 | main | ✓ |  |  |  | -0.259 | 0.234 |  | Table S9, col (3) Above Median, row Treated |
| T1 | C |  | Grade on creative performance | Theme B | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S10, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade on creative performance | Theme B | Tasks 2 and 3 | main | ✓ |  |  |  | -0.114 | 0.153 |  | Table S10, col (1) Treated and Control, row Treated |
| T1 | C |  | Grade on creative performance | Theme B, Below Median DAT | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S10, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade on creative performance | Theme B, Below Median DAT | Tasks 2 and 3 | main | ✓ |  |  |  | 0.087 | 0.046 |  | Table S10, col (2) Below Median, row Treated |
| T1 | C |  | Grade on creative performance | Theme B, Above Median DAT | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S10, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade on creative performance | Theme B, Above Median DAT | Tasks 2 and 3 | main | ✓ |  |  |  | -0.239 | 0.337 |  | Table S10, col (3) Above Median, row Treated |
| T1 | C |  | Grade calculated based on two evaluators | Full Sample | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S6, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade calculated based on two evaluators | Full Sample | Tasks 2 and 3 | main | ✓ |  |  |  | -0.032 | 0.136 |  | Table S6, col (1) Treated and Control, row Treated |
| T1 | C |  | Grade calculated based on two evaluators | Below Median DAT | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S6, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade calculated based on two evaluators | Below Median DAT | Tasks 2 and 3 | main | ✓ |  |  |  | 0.106 | 0.25 |  | Table S6, col (2) Below Median, row Treated |
| T1 | C |  | Grade calculated based on two evaluators | Above Median DAT | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S6, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade calculated based on two evaluators | Above Median DAT | Tasks 2 and 3 | main | ✓ |  |  |  | -0.088*** | 0.021 |  | Table S6, col (3) Above Median, row Treated |
| T1 | C |  | Grade difference from the first task | Full Sample | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S7, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade difference from the first task | Full Sample | Tasks 2 and 3 | main | ✓ |  |  |  | -0.293** | 0.132 |  | Table S7, col (1) Treated and Control, row Treated |
| T1 | C |  | Grade difference from the first task | Below Median DAT | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S7, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade difference from the first task | Below Median DAT | Tasks 2 and 3 | main | ✓ |  |  |  | -0.041 | 0.336 |  | Table S7, col (2) Below Median, row Treated |
| T1 | C |  | Grade difference from the first task | Above Median DAT | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | Table S7, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade difference from the first task | Above Median DAT | Tasks 2 and 3 | main | ✓ |  |  |  | -0.448*** | 0.076 |  | Table S7, col (3) Above Median, row Treated |
| T1 | C2 |  | Time spent on the task | Full Sample | Second Task | reference | ✓ |  | 10.33 |  |  |  |  | text |
| T1 | T1 | C2 | Time spent on the task | Full Sample | Second Task | main | ✓ |  | 11.23 |  |  |  | < 0.05 | text |
| T1 | C2 |  | Time spent on the task | Full Sample | Third Task | reference | ✓ |  | 10.33 |  |  |  |  | text |
| T1 | T1 | C2 | Time spent on the task | Full Sample | Third Task | main | ✓ |  | 9.79 |  |  |  |  | text |
| T1 | C3 |  | Prompt count | Full Sample | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Prompt count | Full Sample | Tasks 2 and 3 | main | ✓ |  | 15 | 1.92 |  |  |  | text |
| T1 | C3 |  | Character count in prompts | Full Sample | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Character count in prompts | Full Sample | Tasks 2 and 3 | main | ✓ |  | 397 | 1.99 |  |  |  | text |
| T1 | C3 |  | Character count in ChatGPT responses | Full Sample | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Character count in ChatGPT responses | Full Sample | Tasks 2 and 3 | main | ✓ |  | 4939 | 1.96 |  |  |  | text |
| T1 | C3 |  | Overlapping percentage of words | Full Sample | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Overlapping percentage of words | Full Sample | Tasks 2 and 3 | main | ✓ |  | 59.27 | 2.06 |  |  |  | text |
| T1 | C3 |  | Assessed ChatGPT contribution | Full Sample | Tasks 2 and 3 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Assessed ChatGPT contribution | Full Sample | Tasks 2 and 3 | main | ✓ |  | 39.1 | 2.16 |  |  |  | text |
| T1 | C3 |  | Prompt count | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | reference | ✓ |  | 16 |  |  |  |  | text |
| T1 | T1 | C3 | Prompt count | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | main | ✓ |  | 14 |  |  |  |  | text |
| T1 | C3 |  | Character count in prompts | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | reference | ✓ |  | 401 |  |  |  |  | text |
| T1 | T1 | C3 | Character count in prompts | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | main | ✓ |  | 380 |  |  |  |  | text |
| T1 | C3 |  | Overlapping percentage of words | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | reference | ✓ |  | 61.0 |  |  |  |  | text |
| T1 | T1 | C3 | Overlapping percentage of words | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | main | ✓ |  | 55.8 |  |  |  |  | text |
| T1 | C3 |  | Assessed ChatGPT contribution | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | reference | ✓ |  | 40.9 |  |  |  |  | text |
| T1 | T1 | C3 | Assessed ChatGPT contribution | Interaction (Above vs Below median DAT) | Tasks 2 and 3 | main | ✓ |  | 37.4 |  |  |  |  | text |
| T2 | C |  | Willingness-to-pay (WTP) for ChatGPT access | Full Sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1) Full Sample, row Treated |
| T2 | T1 | C | Willingness-to-pay (WTP) for ChatGPT access | Full Sample |  | main | ✓ |  |  |  | −0.6058 ∗ | 0.3307 |  | Table 3, col (1) Full Sample, row Treated |
| T2 | T2 | C | Willingness-to-pay (WTP) for ChatGPT access | Full Sample |  | main | ✓ |  |  |  | −0.9243 ∗∗ | 0.4118 |  | Table 3, col (1) Full Sample, row Team |
| T2 | C |  | Willingness-to-pay (WTP) for ChatGPT access | Above Median DAT |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (2) Above Median, row Treated |
| T2 | T1 | C | Willingness-to-pay (WTP) for ChatGPT access | Above Median DAT |  | main | ✓ |  |  |  | −0.5274 | 0.657 |  | Table 3, col (2) Above Median, row Treated |
| T2 | T2 | C | Willingness-to-pay (WTP) for ChatGPT access | Above Median DAT |  | main | ✓ |  |  |  | −1.3176 ∗∗ | 0.5584 |  | Table 3, col (2) Above Median, row Team |
| T2 | C |  | Willingness-to-pay (WTP) for ChatGPT access | Below Median DAT |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (3) Below Median, row Treated |
| T2 | T1 | C | Willingness-to-pay (WTP) for ChatGPT access | Below Median DAT |  | main | ✓ |  |  |  | −0.7544 | 0.6657 |  | Table 3, col (3) Below Median, row Treated |
| T2 | T2 | C | Willingness-to-pay (WTP) for ChatGPT access | Below Median DAT |  | main | ✓ |  |  |  | −0.6095 | 0.4197 |  | Table 3, col (3) Below Median, row Team |
| T3 | C |  | Self-reported levels of satisfaction | Full Sample |  | reference | ✓ |  | 6.73 |  |  |  |  | text |
| T3 | T1 | C | Self-reported levels of satisfaction | Full Sample |  | main | ✓ |  |  |  | 0.39 |  |  | text |
| T3 | T2 | C | Self-reported levels of satisfaction | Full Sample |  | main | ✓ |  |  |  | 0.48 |  |  | text |
| T3 | C |  | Self-reported levels of self-efficacy | Full Sample |  | reference | ✓ |  | 6.89 |  |  |  |  | text |
| T3 | T1 | C | Self-reported levels of self-efficacy | Full Sample |  | main | ✓ |  |  |  | 0.32 |  |  | text |
| T3 | T2 | C | Self-reported levels of self-efficacy | Full Sample |  | main | ✓ |  |  |  | 0.53 |  |  | text |
| T3 | C |  | Perceived meaningfulness of the task | Full Sample |  | reference | ✓ |  | 6.6 |  |  |  |  | text |
| T3 | T2 | C | Perceived meaningfulness of the task | Full Sample |  | main | ✓ |  |  |  | 0.46 |  |  | text |
| T3 | C |  | Opinion: AI is creative | Full Sample |  | reference | ✓ |  | 6.03 |  |  |  |  | text |
| T3 | T1 | C | Opinion: AI is creative | Full Sample |  | main | ✓ |  |  |  | -0.64 |  |  | text |
| T3 | C |  | Opinion: AI replaces human in creativity | Full Sample |  | reference | ✓ |  | 5.22 |  |  |  |  | text |
| T3 | T1 | C | Opinion: AI replaces human in creativity | Full Sample |  | main | ✓ |  |  |  | -0.53 |  |  | text |
| T3 | C |  | Opinion: optimistic about AI in creativity enhancement | Full Sample |  | reference | ✓ |  | 6.79 |  |  |  |  | text |
| T3 | T1 | C | Opinion: optimistic about AI in creativity enhancement | Full Sample |  | main | ✓ |  | 6.44 |  |  |  |  | text |
| T3 | C |  | Opinion: optimistic about AI in general | Full Sample |  | reference | ✓ |  | 7.24 |  |  |  |  | text |
| T3 | T1 | C | Opinion: optimistic about AI in general | Full Sample |  | main | ✓ |  | 7.38 |  |  |  |  | text |
| T3 | C |  | Skill: creative | Full Sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C | Skill: creative | Full Sample |  | main | ✓ |  |  |  | 0.13 |  |  | text |
| T3 | T2 | C | Skill: creative | Full Sample |  | main | ✓ |  |  |  | 0.23 |  |  | text |
| T3 | C |  | Skill: problem-solving | Full Sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T2 | C | Skill: problem-solving | Full Sample |  | main | ✓ |  |  |  | 0.15 |  |  | text |
| T3 | C |  | Skill: collaboration | Full Sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T2 | C | Skill: collaboration | Full Sample |  | main | ✓ |  |  |  | 0.10 |  |  | text |
| T3 | C |  | Skill: communication | Full Sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C | Skill: communication | Full Sample |  | main | ✓ |  |  |  | -0.10 |  |  | text |
| T5 | C |  | Creativity: modified-DAT score | Full Sample | Post-treatment | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T1 | C | Creativity: modified-DAT score | Full Sample | Post-treatment | main | ✓ |  |  |  | 0.15 |  |  | text |
| T5 | T2 | C | Creativity: modified-DAT score | Full Sample | Post-treatment | main | ✓ |  |  |  | 0.19 |  |  | text |

### Checks: 9 failing, 181 warnings

- **fail** `tasks[2].task_label` quote_not_found: quote not found in the PDF text (p. 26): "Questionnaires completed to capture task satisfaction"
- **fail** `tasks[0].results[7].effect` quote_not_found: quote not found in the PDF text (p. 9): "0.011 | having access to ChatGPT has a positive but statistically insignificant effect on the performance of the bottom "
- **fail** `tasks[0].results[10].effect` quote_not_found: quote not found in the PDF text (p. 9): "-0.245*** | the performance of the top half significantly dropped by about 0.25 points (0.16 SDs,p < 0.01) relative to t"
- **fail** `tasks[1].results[1].stats` quote_not_found: quote not found in the PDF text (p. 12): "−0.6058 ∗ | the WTP of those in the treatment group reduces by 0.22 SDs (p < 0.1)"
- **fail** `tasks[1].results[1].effect` quote_not_found: quote not found in the PDF text (p. 12): "−0.6058 ∗ | the WTP of those in the treatment group reduces by 0.22 SDs (p < 0.1)"
- **fail** `tasks[1].results[2].effect` quote_not_found: quote not found in the PDF text (p. 12): "−0.9243 ∗∗ | that in the team group reduces by 0.34 SDs (p < 0.05)."
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 10.33 does not appear in its quote
- **fail** `estimates[E_Grade_ChatGPT_InteractionDAT_1]` source_cell_mismatch: effect -0.181 is not printed in the cited cell “-0.042” (Table S8, row “Treated”, column “(2)”)
- **fail** `estimates[E_Grade_ChatGPT_InteractionDAT_1]` se_differs_from_table: se 0.201 but the table prints “(0.278)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 248 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.176 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 248 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.092 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.264 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` n_not_in_quote: n_obs = 124 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.181 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.092 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.379 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.016 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` n_not_in_quote: n_obs = 124 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.192 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.197 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 248 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.201 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` n_not_in_quote: n_obs = 124 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 62 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.365 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 62 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.234 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.153 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 62 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 62 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.337 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` n_not_in_quote: n_obs = 248 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.136 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 248 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.132 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.336 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.076 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.3307 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 0.4118 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 123 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:se` number_on_page_not_in_quote: se = 0.657 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 123 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.5584 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 123 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.6657 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 123 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = 0.4197 is on the cited page but not in the quote
- **warn** `estimates[E_Grade_ChatGPT_InteractionDAT_1]` number_not_in_source_row: se = 0.201 is not in the cited row “Treated” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Overlapping Percentage” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[4]` exhibit_row_unreferenced: row “Prompt Count” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[6]` exhibit_row_unreferenced: row “Character Count in Prompts” of Table 2 carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 5 of 5; outcomes 23 of 23
- estimands: 62 in both runs, 0 only here, 0 only in r2
- estimates: 58 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 16/20, arms 120/136
- design cells over 0 runs and the primary: 148 agree, 18 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `tasks[1].task_label`: 'other' by 2 of 3 readings; also evaluation_selection (1)
- `tasks[1].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[1].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[1].arms[1].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[1].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[2].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[2].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[2].arms[1].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[2].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[3].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[3].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[3].arms[1].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[3].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[4].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[4].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[4].arms[1].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[4].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
