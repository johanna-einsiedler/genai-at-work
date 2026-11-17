# Split extraction, a trial — The efficiency-gain illusion: People underestimate the rate of AI use and overestimate its benefits on simple tasks (89dcd5fda052)

Four passes run 2026-11-17 23:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 228,441 input and 163,796 output tokens, about $2.42. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Study 1 and 2: Simple Cognitive Tasks | Participants evaluated or completed simple cognitive tasks. A prediction sample predicted time, effort, and preferred completion mode. A choice sample (Study 1) completed tasks with optional AI. An assigned sample (Study 2) completed tasks independently or with AI. | Representative sample of US adults from Prolific (Study 1 N=498; Study 2 Prediction N=600, Completion N=1001). | p. 4 ✓ “We study AI use on simple tasks by constructing a set of 24 tasks derived from the Taxonomy of User Needs and Actions” |
| T2 | Study 3: Exposure and Subsequent Choice | Participants were exposed to completing tasks with or without AI, or a control task, and then completed two test tasks with optional AI. | Representative sample of US adults from Prolific (N=592). | p. 2 ✓ “In Study 3, we investigate whether using AI improves or worsens people’s calibration about AI’s efficiency gains by randomly assigning participants to different completion modes” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | Prediction sample (stated preference) | Stated preference without task completion | Prediction sample (Study 2) | 600 | p. 13 ✓ “In the prediction sample (N= 600), participants were randomly assigned” | p. 4 ✓ “We compared this behavioral rate with a predicted rate, obtained from a separate sample of participants who stated whether they would prefer to complete a task independently or with AI assistance.” |
| C2 | T1 | yes | other | Predicted independent completion | Prediction for independent completion | Prediction sample (Study 2) | 600 | p. 13 ✓ “In the prediction sample (N= 600), participants were randomly assigned” | p. 13 ✓ “In the prediction sample (N= 600), participants were randomly assigned to one of two hypothetical conditions, making predictions for their own independent completions and for assisted (AI or another participant) completions” |
| C3 | T1 | yes | other | Predicted AI completion | Prediction for AI-assisted completion | Prediction sample (Study 2) |  |  | p. 13 ✓ “In the prediction sample (N= 600), participants were randomly assigned to one of two hypothetical conditions, making predictions for their own independent completions and for assisted (AI or another participant) completions” |
| T1 | T1 |  |  | Study 1 (Optional AI) | Option to use AI chatbot | Study 1 participants | 498 | p. 12 ✓ “For Study 1 (N= 498), each participant completed a total of four tasks” | p. 2 ✓ “In Study 1, we explore whether people accurately estimate how often they would rely on AI and whether AI use saves time and effort.” |
| C4 | T1 | yes | no_ai_concurrent | Study 1 (Chose independent) | Independent completion by choice | Study 1 participants who chose independent completion |  |  | p. 6 ✓ “for effort, people who completed tasks independently actually reported lower mental effort (1.99 for independent vs. 2.11 for AI-assisted on a 7-point scale) than those who used AI” |
| T2 | T1 |  |  | Study 1 (Chose AI) | AI completion by choice | Study 1 participants who chose AI completion |  |  | p. 6 ✓ “for effort, people who completed tasks independently actually reported lower mental effort (1.99 for independent vs. 2.11 for AI-assisted on a 7-point scale) than those who used AI” |
| T3 | T1 |  |  | Predicted another participant | Prediction for assistance from another participant | Prediction sample (Study 2) |  |  | p. 13 ✓ “In the prediction sample (N= 600), participants were randomly assigned to one of two hypothetical conditions, making predictions for their own independent completions and for assisted (AI or another participant) completions” |
| C5 | T1 | yes | no_ai_concurrent | Study 2 (Assigned independent) | Mandatory independent completion | Completion sample (Study 2) |  |  | p. 13 ✓ “In the completion sample (N= 1001), participants were randomly assigned to complete tasks either independently or with AI assistance” |
| T4 | T1 |  |  | Study 2 (Assigned AI) | Mandatory AI assistance | Completion sample (Study 2) |  |  | p. 13 ✓ “In the completion sample (N= 1001), participants were randomly assigned to complete tasks either independently or with AI assistance” |
| C6 | T2 | yes | no_ai_concurrent | Study 3 (Control) | No tasks in exposure phase (Big Five only) | Study 3 participants |  |  | p. 14 ✓ “or condition 5 — not completing any tasks and instead just answering the full version of the Big Five (control condition).” |
| C7 | T2 | yes | no_ai_concurrent | Study 3 (Ind, Hard) | Completed two difficult tasks independently in exposure phase | Study 3 participants |  |  | p. 14 ✓ “condition 3 — completing two difficult task variants independently, condition 4 — completing two easy task variants independently, or condition 5 — not completing any tasks” |
| C8 | T2 | yes | no_ai_concurrent | Study 3 (Ind, Easy) | Completed two easy tasks independently in exposure phase | Study 3 participants |  |  | p. 14 ✓ “condition 3 — completing two difficult task variants independently, condition 4 — completing two easy task variants independently, or condition 5 — not completing any tasks” |
| T5 | T2 |  |  | Study 3 (AI, Hard) | Completed two difficult tasks with AI in exposure phase | Study 3 participants |  |  | p. 14 ✓ “condition 1 — completing two difficult task variants using AI, condition 2 — completing two easy task variants using AI, condition 3” |
| C9 | T2 | yes | other_ai | Study 3 (AI, Easy) | Completed two easy tasks with AI in exposure phase | Study 3 participants |  |  | p. 14 ✓ “condition 1 — completing two difficult task variants using AI, condition 2 — completing two easy task variants using AI, condition 3” |
| C10 | T2 | yes | no_ai_concurrent | Study 3 (Independent exposed combined) | Completed tasks independently in exposure phase | Study 3 participants |  |  | p. 10 ✓ “compared to 27.7% among participants who completed the exposure tasks independently” |
| T6 | T2 |  |  | Study 3 (AI exposed combined) | Completed tasks with AI in exposure phase | Study 3 participants |  |  | p. 10 ✓ “Participants who completed tasks with AI during the exposure phase chose AI assistance on 44.5% of subsequent tasks” |
| C11 | T2 | yes | no_ai_concurrent | Study 3 Test (Chose independent) | Independent completion by choice in test phase | Study 3 participants who chose independent |  |  | p. 10 ✓ “we found that people who chose to use AI spent 7.06 seconds more than people who completed the tasks independently” |
| T7 | T2 |  |  | Study 3 Test (Chose AI) | AI completion by choice in test phase | Study 3 participants who chose AI |  |  | p. 10 ✓ “we found that people who chose to use AI spent 7.06 seconds more than people who completed the tasks independently” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Rate | Proportion choosing AI | proportion | neutral | behaviour |  | adoption_usage | worker | binary choice aggregated to proportion | p. 3 ✓ “In Study 1 we compared the predicted rate of AI use with the actual rate of AI use.” |
| O_Time | Task completion time | seconds | down | performance | duration | productivity_time | worker | hidden timer | p. 13 ✓ “We used a hidden timer to record the completion time for each task.” |
| O_Effort | Mental effort (NASA-TLX average) | 1-7 scale | down | subjective |  | secondary_outcome | worker | survey | p. 13 ✓ “After the completion of each task, participants answered the NASA-TLX.” |
| O_Eff_MD | Mental demand (NASA-TLX) | 1-7 scale | down | subjective |  | secondary_outcome | worker | survey | p. 19 ✓ “Table A2 shows the full NASA-TLX scale. We report the average score across all 5 items” |
| O_Eff_Hur | Hurried (NASA-TLX) | 1-7 scale | down | subjective |  | secondary_outcome | worker | survey | p. 19 ✓ “Table A2 shows the full NASA-TLX scale. We report the average score across all 5 items” |
| O_Eff_Suc | Successful (NASA-TLX) | 1-7 scale | down | subjective |  | secondary_outcome | worker | survey | p. 19 ✓ “Table A2 shows the full NASA-TLX scale. We report the average score across all 5 items” |
| O_Eff_HW | Hard work (NASA-TLX) | 1-7 scale | down | subjective |  | secondary_outcome | worker | survey | p. 19 ✓ “Table A2 shows the full NASA-TLX scale. We report the average score across all 5 items” |
| O_Eff_Ins | Insecure (NASA-TLX) | 1-7 scale | down | subjective |  | secondary_outcome | worker | survey | p. 19 ✓ “Table A2 shows the full NASA-TLX scale. We report the average score across all 5 items” |
| O_S3_SpeedupBelief | Agreement that tasks are faster to complete independently (Speedup illusion) | 1-7 scale | neutral | subjective |  | secondary_outcome | worker | survey | p. 10 ✓ “those who had previously completed tasks with AI reported lower agreement with the statement “It was faster to complete the tasks independently than using AI”.” |
| O_S3_EffortBelief | Agreement that tasks require more effort independently | 1-7 scale | neutral | subjective |  | secondary_outcome | worker | survey | p. 14 ✓ “their effort calibration (i.e. by answering how much they agree with the statement “It would require more mental effort to complete the task independently than using AI”)” |
| O_S3_Diff | Perceived difficulty | 1-7 scale | down | subjective |  | secondary_outcome | worker | survey | p. 14 ✓ “we asked participants to self-report the perceived difficulty” |
| O_S3_Conf | Confidence | 1-7 scale | up | subjective |  | secondary_outcome | worker | survey | p. 14 ✓ “we asked participants to self-report the perceived difficulty, their time calibration... their effort calibration... and confidence on a 7-point scale.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_Rate | full sample |  | other |  | Fig. 2, Fig. B2, Table B4 | In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for full sample | p. 5 ✓ “The population-level rate of AI use (red bars) is significantly greater than the predicted rate of AI use (blue bars).” |
| E2 | T1 | T1 vs C | O_Rate | easy task variants |  | other |  | Fig. 2, Fig. B2, Table B4 | In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for easy task variants | p. 5 ✓ “The population-level rate of AI use (red bars) is significantly greater than the predicted rate of AI use (blue bars).” |
| E3 | T1 | T1 vs C | O_Rate | difficult task variants |  | other |  | Fig. 2, Fig. B2, Table B4 | In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for difficult task variants | p. 5 ✓ “The population-level rate of AI use (red bars) is significantly greater than the predicted rate of AI use (blue bars).” |
| E4 | T1 | T1 vs C | O_Rate | individual tasks |  | other |  | Fig. B2, Table B4 | In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for individual tasks | p. 5 ✓ “The population-level rate of AI use (red bars) is significantly greater than the predicted rate of AI use (blue bars).” |
| E5 | T1 | T1 vs C | O_Rate | selective users (excluding extreme data) |  | other |  |  | In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for selective users (excluding extreme data) | p. 5 ✓ “The population-level rate of AI use (red bars) is significantly greater than the predicted rate of AI use (blue bars).” |
| E6 | T1 | T1 vs C | O_Rate | by AIAS score |  | other |  |  | In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for by AIAS score | p. 5 ✓ “The population-level rate of AI use (red bars) is significantly greater than the predicted rate of AI use (blue bars).” |
| E7 | T1 | T2 vs C4 | O_Time | full sample |  | association |  |  | In T1, T_S1_AI versus C_S1_Ind on O_Time, for full sample | p. 6 ✓ “for time, there is no significant difference (β = −5.6, p = 0.10); for effort, people who completed tasks independently actually reported lower mental effort” |
| E8 | T1 | T2 vs C4 | O_Effort | full sample |  | association |  |  | In T1, T_S1_AI versus C_S1_Ind on O_Effort, for full sample | p. 6 ✓ “for time, there is no significant difference (β = −5.6, p = 0.10); for effort, people who completed tasks independently actually reported lower mental effort” |
| E9 | T1 | C3 vs C2 | O_Time | full sample |  | other |  |  | In T1, C_Pred_AI versus C_Pred_Ind on O_Time, for full sample | p. 6 ✓ “On average, participants predicted AI assistance to reduce completion time by 58%, from 97.1 seconds to 41.4 seconds” |
| E10 | T1 | C3 vs C2 | O_Time | higher vs lower NFC |  | other |  |  | In T1, C_Pred_AI versus C_Pred_Ind on O_Time, for higher vs lower NFC | p. 6 ✓ “On average, participants predicted AI assistance to reduce completion time by 58%, from 97.1 seconds to 41.4 seconds” |
| E11 | T1 | C3 vs C2 | O_Effort | full sample |  | other |  |  | In T1, C_Pred_AI versus C_Pred_Ind on O_Effort, for full sample | p. 6 ✓ “Similarly, they predicted AI assistance to reduce mental effort by 35%, from 2.61 to 1.71 on the 7-point NASA-TLX scale” |
| E12 | T1 | T3 vs C2 | O_Time | full sample |  | other |  |  | In T1, T_Pred_Other versus C_Pred_Ind on O_Time, for full sample | p. 6 ✓ “even though participants predicted assistance from another participant to reduce time (from 94 seconds to 83.2 seconds; p < 0.001)” |
| E13 | T1 | T3 vs C2 | O_Effort | full sample |  | other |  |  | In T1, T_Pred_Other versus C_Pred_Ind on O_Effort, for full sample | p. 6 ✓ “Similarly, participants predicted an effort reduction of 0.12 points when assistance comes from” |
| E14 | T1 | T3 vs C3 | O_Time | full sample |  | other |  |  | In T1, T_Pred_Other versus C_Pred_AI on O_Time, for full sample | p. 6 ✓ “the difference is significantly smaller in magnitude than the predicted difference when the assistance source is AI (β = −44.9, p < 0.001).” |
| E15 | T1 | T3 vs C3 | O_Effort | full sample |  | other |  |  | In T1, T_Pred_Other versus C_Pred_AI on O_Effort, for full sample | p. 7 ✓ “the magnitude is significantly smaller than what people predicted for AI assistance (β = −0.78, p < 0.001).” |
| E16 | T1 | T4 vs C3 | O_Time | full sample |  | other |  | Fig. 3, Table C5 | In T1, T_S2_AI versus C_Pred_AI on O_Time, for full sample | p. 8 ✓ “the actual completion time with AI (86.2 seconds) is nearly double the predicted time with AI (43.3 seconds)” |
| E17 | T1 | T4 vs C3 | O_Time | Easy |  | other |  | Table C5 | In T1, T_S2_AI versus C_Pred_AI on O_Time, for Easy | p. 8 ✓ “the actual completion time with AI (86.2 seconds) is nearly double the predicted time with AI (43.3 seconds)” |
| E18 | T1 | T4 vs C3 | O_Time | Difficult |  | other |  | Table C5 | In T1, T_S2_AI versus C_Pred_AI on O_Time, for Difficult | p. 8 ✓ “the actual completion time with AI (86.2 seconds) is nearly double the predicted time with AI (43.3 seconds)” |
| E19 | T1 | T4 vs C3 | O_Time | C1 |  | other |  | Table C5 | In T1, T_S2_AI versus C_Pred_AI on O_Time, for C1 | p. 8 ✓ “the actual completion time with AI (86.2 seconds) is nearly double the predicted time with AI (43.3 seconds)” |
| E20 | T1 | T4 vs C3 | O_Time | C2 |  | other |  | Table C5 | In T1, T_S2_AI versus C_Pred_AI on O_Time, for C2 | p. 8 ✓ “the actual completion time with AI (86.2 seconds) is nearly double the predicted time with AI (43.3 seconds)” |
| E21 | T1 | T4 vs C3 | O_Time | C3 |  | other |  | Table C5 | In T1, T_S2_AI versus C_Pred_AI on O_Time, for C3 | p. 8 ✓ “the actual completion time with AI (86.2 seconds) is nearly double the predicted time with AI (43.3 seconds)” |
| E22 | T1 | T4 vs C3 | O_Time | C4 |  | other |  | Table C5 | In T1, T_S2_AI versus C_Pred_AI on O_Time, for C4 | p. 8 ✓ “the actual completion time with AI (86.2 seconds) is nearly double the predicted time with AI (43.3 seconds)” |
| E23 | T1 | T4 vs C3 | O_Effort | full sample |  | other |  | Fig. 3, Table C6 | In T1, T_S2_AI versus C_Pred_AI on O_Effort, for full sample | p. 8 ✓ “while participants accurately estimated the amount of effort EA required to complete a task with AI assistance (predicted: 1.76 vs. actual: 1.74” |
| E24 | T1 | T4 vs C3 | O_Effort | Easy |  | other |  | Table C6 | In T1, T_S2_AI versus C_Pred_AI on O_Effort, for Easy | p. 8 ✓ “while participants accurately estimated the amount of effort EA required to complete a task with AI assistance (predicted: 1.76 vs. actual: 1.74” |
| E25 | T1 | T4 vs C3 | O_Effort | Difficult |  | other |  | Table C6 | In T1, T_S2_AI versus C_Pred_AI on O_Effort, for Difficult | p. 8 ✓ “while participants accurately estimated the amount of effort EA required to complete a task with AI assistance (predicted: 1.76 vs. actual: 1.74” |
| E26 | T1 | T4 vs C3 | O_Effort | C1 |  | other |  | Table C6 | In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C1 | p. 8 ✓ “while participants accurately estimated the amount of effort EA required to complete a task with AI assistance (predicted: 1.76 vs. actual: 1.74” |
| E27 | T1 | T4 vs C3 | O_Effort | C2 |  | other |  | Table C6 | In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C2 | p. 8 ✓ “while participants accurately estimated the amount of effort EA required to complete a task with AI assistance (predicted: 1.76 vs. actual: 1.74” |
| E28 | T1 | T4 vs C3 | O_Effort | C3 |  | other |  | Table C6 | In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C3 | p. 8 ✓ “while participants accurately estimated the amount of effort EA required to complete a task with AI assistance (predicted: 1.76 vs. actual: 1.74” |
| E29 | T1 | T4 vs C3 | O_Effort | C4 |  | other |  | Table C6 | In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C4 | p. 8 ✓ “while participants accurately estimated the amount of effort EA required to complete a task with AI assistance (predicted: 1.76 vs. actual: 1.74” |
| E30 | T1 | C5 vs C2 | O_Time | full sample |  | other |  | Fig. 3 | In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for full sample | p. 8 ✓ “There was no significant difference between the predicted (99 seconds) and actual (93.7 seconds) completion times in the independent completion condition” |
| E31 | T1 | C5 vs C2 | O_Time | Easy |  | other |  |  | In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for Easy | p. 8 ✓ “There was no significant difference between the predicted (99 seconds) and actual (93.7 seconds) completion times in the independent completion condition” |
| E32 | T1 | C5 vs C2 | O_Time | C1 |  | other |  |  | In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for C1 | p. 8 ✓ “There was no significant difference between the predicted (99 seconds) and actual (93.7 seconds) completion times in the independent completion condition” |
| E33 | T1 | C5 vs C2 | O_Time | C4 |  | other |  |  | In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for C4 | p. 8 ✓ “There was no significant difference between the predicted (99 seconds) and actual (93.7 seconds) completion times in the independent completion condition” |
| E34 | T1 | C5 vs C2 | O_Effort | full sample |  | other |  | Fig. 3, Table C6 | In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for full sample | p. 8 ✓ “they overestimated EH, the amount of effort required for them to complete the task independently (predicted: 2.66 vs. actual: 2.36” |
| E35 | T1 | C5 vs C2 | O_Effort | Easy |  | other |  | Table C6 | In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for Easy | p. 8 ✓ “they overestimated EH, the amount of effort required for them to complete the task independently (predicted: 2.66 vs. actual: 2.36” |
| E36 | T1 | C5 vs C2 | O_Effort | Difficult |  | other |  | Table C6 | In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for Difficult | p. 8 ✓ “they overestimated EH, the amount of effort required for them to complete the task independently (predicted: 2.66 vs. actual: 2.36” |
| E37 | T1 | C5 vs C2 | O_Effort | C1 |  | other |  | Table C6 | In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C1 | p. 8 ✓ “they overestimated EH, the amount of effort required for them to complete the task independently (predicted: 2.66 vs. actual: 2.36” |
| E38 | T1 | C5 vs C2 | O_Effort | C2 |  | other |  | Table C6 | In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C2 | p. 8 ✓ “they overestimated EH, the amount of effort required for them to complete the task independently (predicted: 2.66 vs. actual: 2.36” |
| E39 | T1 | C5 vs C2 | O_Effort | C3 |  | other |  | Table C6 | In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C3 | p. 8 ✓ “they overestimated EH, the amount of effort required for them to complete the task independently (predicted: 2.66 vs. actual: 2.36” |
| E40 | T1 | C5 vs C2 | O_Effort | C4 |  | other |  | Table C6 | In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C4 | p. 8 ✓ “they overestimated EH, the amount of effort required for them to complete the task independently (predicted: 2.66 vs. actual: 2.36” |
| E41 | T1 | T4 vs C5 | O_Time | full sample |  | ai_vs_no_ai |  | Fig. C4 | In T1, T_S2_AI versus C_S2_Ind on O_Time, for full sample | p. 9 ✓ “Across all tasks, AI assistance did not significantly reduce completion time overall (β = 6.17, p = 0.07).” |
| E42 | T1 | T4 vs C5 | O_Time | Easy task variants |  | ai_vs_no_ai |  |  | In T1, T_S2_AI versus C_S2_Ind on O_Time, for Easy task variants | p. 9 ✓ “Across all tasks, AI assistance did not significantly reduce completion time overall (β = 6.17, p = 0.07).” |
| E43 | T1 | T4 vs C5 | O_Time | individual tasks |  | ai_vs_no_ai |  | Fig. C4 | In T1, T_S2_AI versus C_S2_Ind on O_Time, for individual tasks | p. 9 ✓ “Across all tasks, AI assistance did not significantly reduce completion time overall (β = 6.17, p = 0.07).” |
| E44 | T1 | T4 vs C5 | O_Effort | full sample |  | ai_vs_no_ai |  | Fig. C4 | In T1, T_S2_AI versus C_S2_Ind on O_Effort, for full sample | p. 24 ✓ “Overall, the NASA-TLX average (higher means more effortful) lowers from 2.35 to 1.76, by 0.59 points (p < 0.001) across all tasks.” |
| E45 | T1 | T4 vs C5 | O_Effort | individual tasks |  | ai_vs_no_ai |  | Fig. C4 | In T1, T_S2_AI versus C_S2_Ind on O_Effort, for individual tasks | p. 24 ✓ “Overall, the NASA-TLX average (higher means more effortful) lowers from 2.35 to 1.76, by 0.59 points (p < 0.001) across all tasks.” |
| E46 | T1 | C3 vs C2 | O_Eff_MD | full sample |  | other |  | Table C7 | In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_MD, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E47 | T1 | C3 vs C2 | O_Eff_Hur | full sample |  | other |  | Table C7 | In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_Hur, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E48 | T1 | C3 vs C2 | O_Eff_Suc | full sample |  | other |  | Table C7 | In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_Suc, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E49 | T1 | C3 vs C2 | O_Eff_HW | full sample |  | other |  | Table C7 | In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_HW, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E50 | T1 | C3 vs C2 | O_Eff_Ins | full sample |  | other |  | Table C7 | In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_Ins, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E51 | T1 | T3 vs C2 | O_Eff_MD | full sample |  | other |  | Table C7 | In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_MD, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E52 | T1 | T3 vs C2 | O_Eff_Hur | full sample |  | other |  | Table C7 | In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_Hur, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E53 | T1 | T3 vs C2 | O_Eff_Suc | full sample |  | other |  | Table C7 | In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_Suc, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E54 | T1 | T3 vs C2 | O_Eff_HW | full sample |  | other |  | Table C7 | In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_HW, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E55 | T1 | T3 vs C2 | O_Eff_Ins | full sample |  | other |  | Table C7 | In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_Ins, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E56 | T1 | C5 vs C2 | O_Eff_MD | full sample |  | other |  | Table C7 | In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_MD, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E57 | T1 | C5 vs C2 | O_Eff_Hur | full sample |  | other |  | Table C7 | In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_Hur, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E58 | T1 | C5 vs C2 | O_Eff_Suc | full sample |  | other |  | Table C7 | In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_Suc, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E59 | T1 | C5 vs C2 | O_Eff_HW | full sample |  | other |  | Table C7 | In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_HW, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E60 | T1 | C5 vs C2 | O_Eff_Ins | full sample |  | other |  | Table C7 | In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_Ins, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E61 | T1 | T4 vs C3 | O_Eff_MD | full sample |  | other |  | Table C7 | In T1, T_S2_AI versus C_Pred_AI on O_Eff_MD, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E62 | T1 | T4 vs C3 | O_Eff_Hur | full sample |  | other |  | Table C7 | In T1, T_S2_AI versus C_Pred_AI on O_Eff_Hur, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E63 | T1 | T4 vs C3 | O_Eff_Suc | full sample |  | other |  | Table C7 | In T1, T_S2_AI versus C_Pred_AI on O_Eff_Suc, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E64 | T1 | T4 vs C3 | O_Eff_HW | full sample |  | other |  | Table C7 | In T1, T_S2_AI versus C_Pred_AI on O_Eff_HW, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E65 | T1 | T4 vs C3 | O_Eff_Ins | full sample |  | other |  | Table C7 | In T1, T_S2_AI versus C_Pred_AI on O_Eff_Ins, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E66 | T1 | T4 vs C5 | O_Eff_MD | full sample |  | ai_vs_no_ai |  | Table C7 | In T1, T_S2_AI versus C_S2_Ind on O_Eff_MD, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E67 | T1 | T4 vs C5 | O_Eff_Hur | full sample |  | ai_vs_no_ai |  | Table C7 | In T1, T_S2_AI versus C_S2_Ind on O_Eff_Hur, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E68 | T1 | T4 vs C5 | O_Eff_Suc | full sample |  | ai_vs_no_ai |  | Table C7 | In T1, T_S2_AI versus C_S2_Ind on O_Eff_Suc, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E69 | T1 | T4 vs C5 | O_Eff_HW | full sample |  | ai_vs_no_ai |  | Table C7 | In T1, T_S2_AI versus C_S2_Ind on O_Eff_HW, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E70 | T1 | T4 vs C5 | O_Eff_Ins | full sample |  | ai_vs_no_ai |  | Table C7 | In T1, T_S2_AI versus C_S2_Ind on O_Eff_Ins, for full sample | p. 27 ✓ “Table C7: Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.” |
| E71 | T2 | T6 vs C10 | O_Rate | full sample |  | ai_vs_no_ai |  | Fig. 4 | In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_Rate, for full sample | p. 10 ✓ “Participants who completed tasks with AI during the exposure phase chose AI assistance on 44.5% of subsequent tasks, compared to 27.7% among participants who completed the exposure tasks independently” |
| E72 | T2 | T6 vs C10 | O_Rate | full sample | First test trial | ai_vs_no_ai |  | Fig. D6 | In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_Rate, for full sample, at First test trial | p. 10 ✓ “Participants who completed tasks with AI during the exposure phase chose AI assistance on 44.5% of subsequent tasks, compared to 27.7% among participants who completed the exposure tasks independently” |
| E73 | T2 | T6 vs C10 | O_Rate | full sample | Second test trial | ai_vs_no_ai |  | Fig. D6 | In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_Rate, for full sample, at Second test trial | p. 10 ✓ “Participants who completed tasks with AI during the exposure phase chose AI assistance on 44.5% of subsequent tasks, compared to 27.7% among participants who completed the exposure tasks independently” |
| E74 | T2 | T6 vs C10 | O_S3_SpeedupBelief | full sample |  | ai_vs_no_ai |  | Fig. 4 | In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_S3_SpeedupBelief, for full sample | p. 10 ✓ “those who had previously completed tasks with AI reported lower agreement with the statement “It was faster to complete the tasks independently than using AI”” |
| E75 | T2 | T6 vs C10 | O_S3_EffortBelief | full sample |  | ai_vs_no_ai |  |  | In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_S3_EffortBelief, for full sample | p. 10 ✓ “We found no significant effect of previous completion mode on effort calibration (β = 0.08, p = 0.28).” |
| E76 | T2 | T5 vs C6 | O_Rate | full sample |  | ai_vs_no_ai |  | Table D9, Fig. D5 | In T2, T_S3_AI_Hard versus C_S3_Control on O_Rate, for full sample | p. 31 ✓ “Table D9: Pairwise contrasts between conditions for the mixed-effects logistic regression model.” |
| E77 | T2 | C9 vs C6 | O_Rate | full sample |  | ai_vs_no_ai |  | Table D9, Fig. D5 | In T2, T_S3_AI_Easy versus C_S3_Control on O_Rate, for full sample | p. 31 ✓ “Table D9: Pairwise contrasts between conditions for the mixed-effects logistic regression model.” |
| E78 | T2 | C7 vs C6 | O_Rate | full sample |  | ai_vs_no_ai |  | Table D9, Fig. D5 | In T2, C_S3_Ind_Hard versus C_S3_Control on O_Rate, for full sample | p. 31 ✓ “Table D9: Pairwise contrasts between conditions for the mixed-effects logistic regression model.” |
| E79 | T2 | C8 vs C6 | O_Rate | full sample |  | ai_vs_no_ai |  | Table D9, Fig. D5 | In T2, C_S3_Ind_Easy versus C_S3_Control on O_Rate, for full sample | p. 31 ✓ “Table D9: Pairwise contrasts between conditions for the mixed-effects logistic regression model.” |
| E80 | T2 | T5 vs C9 | O_Rate | full sample |  | ai_vs_ai |  | Table D9 | In T2, T_S3_AI_Hard versus T_S3_AI_Easy on O_Rate, for full sample | p. 31 ✓ “Table D9: Pairwise contrasts between conditions for the mixed-effects logistic regression model.” |
| E81 | T2 | T5 vs C7 | O_Rate | full sample |  | ai_vs_no_ai |  | Table D9 | In T2, T_S3_AI_Hard versus C_S3_Ind_Hard on O_Rate, for full sample | p. 31 ✓ “Table D9: Pairwise contrasts between conditions for the mixed-effects logistic regression model.” |
| E82 | T2 | T5 vs C8 | O_Rate | full sample |  | ai_vs_no_ai |  | Table D9 | In T2, T_S3_AI_Hard versus C_S3_Ind_Easy on O_Rate, for full sample | p. 31 ✓ “Table D9: Pairwise contrasts between conditions for the mixed-effects logistic regression model.” |
| E83 | T2 | C9 vs C7 | O_Rate | full sample |  | ai_vs_no_ai |  | Table D9 | In T2, T_S3_AI_Easy versus C_S3_Ind_Hard on O_Rate, for full sample | p. 31 ✓ “Table D9: Pairwise contrasts between conditions for the mixed-effects logistic regression model.” |
| E84 | T2 | C9 vs C8 | O_Rate | full sample |  | ai_vs_no_ai |  | Table D9 | In T2, T_S3_AI_Easy versus C_S3_Ind_Easy on O_Rate, for full sample | p. 31 ✓ “Table D9: Pairwise contrasts between conditions for the mixed-effects logistic regression model.” |
| E85 | T2 | C7 vs C8 | O_Rate | full sample |  | ai_vs_no_ai |  | Table D9 | In T2, C_S3_Ind_Hard versus C_S3_Ind_Easy on O_Rate, for full sample | p. 31 ✓ “Table D9: Pairwise contrasts between conditions for the mixed-effects logistic regression model.” |
| E86 | T2 | T5 vs C6 | O_S3_SpeedupBelief | full sample |  | ai_vs_no_ai |  | Fig. D5 | In T2, T_S3_AI_Hard versus C_S3_Control on O_S3_SpeedupBelief, for full sample | p. 30 ✓ “Similarly, the belief in faster independent completion lowers compared to the control condition for participants who completed tasks with AI in the exposure phase.” |
| E87 | T2 | C9 vs C6 | O_S3_SpeedupBelief | full sample |  | ai_vs_no_ai |  | Fig. D5 | In T2, T_S3_AI_Easy versus C_S3_Control on O_S3_SpeedupBelief, for full sample | p. 30 ✓ “Similarly, the belief in faster independent completion lowers compared to the control condition for participants who completed tasks with AI in the exposure phase.” |
| E88 | T2 | C7 vs C6 | O_S3_SpeedupBelief | full sample |  | ai_vs_no_ai |  | Fig. D5 | In T2, C_S3_Ind_Hard versus C_S3_Control on O_S3_SpeedupBelief, for full sample | p. 30 ✓ “Similarly, the belief in faster independent completion lowers compared to the control condition for participants who completed tasks with AI in the exposure phase.” |
| E89 | T2 | C8 vs C6 | O_S3_SpeedupBelief | full sample |  | ai_vs_no_ai |  | Fig. D5 | In T2, C_S3_Ind_Easy versus C_S3_Control on O_S3_SpeedupBelief, for full sample | p. 30 ✓ “Similarly, the belief in faster independent completion lowers compared to the control condition for participants who completed tasks with AI in the exposure phase.” |
| E90 | T2 | T7 vs C11 | O_Time | full sample |  | association |  |  | In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_Time, for full sample | p. 10 ✓ “we found that people who chose to use AI spent 7.06 seconds more than people who completed the tasks independently” |
| E91 | T2 | T7 vs C11 | O_Effort | full sample |  | association |  |  | In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_Effort, for full sample | p. 10 ✓ “people who chose to use AI spent 7.06 seconds more than people who completed the tasks independently (p < 0.001) and reported higher effort” |
| E92 | T2 | T7 vs C11 | O_S3_Diff | full sample |  | association |  |  | In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_Diff, for full sample | p. 33 ✓ “participants who perceived the last two tasks as difficult were more likely to use AI on the tasks” |
| E93 | T2 | T7 vs C11 | O_S3_SpeedupBelief | full sample |  | association |  |  | In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_SpeedupBelief, for full sample | p. 33 ✓ “Time calibration negatively predicts AI use: the more strongly a participant believes a task would be faster to complete independently, the less likely they are to use AI” |
| E94 | T2 | T7 vs C11 | O_S3_EffortBelief | full sample |  | association |  |  | In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_EffortBelief, for full sample | p. 33 ✓ “the more strongly a participant believed a task would require more effort to complete independently, the more likely they are to use AI” |
| E95 | T2 | T7 vs C11 | O_S3_Conf | full sample |  | association |  |  | In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_Conf, for full sample | p. 33 ✓ “the more confident a participant is in their response, the less likely they would use AI” |

## b. The exhibits as printed

### Table A1 (p. 18) — All tasks are used in Study 1 and Study 2.

Cells found on the page: 21/21 (table_cells).

| Category | Q# | Easy Task (G1) | Difficult Task (G2) |
|---|---|---|---|
| Information Seeking | 1 | Name the color that you get when you mix white and black. | Name the color that you get when you mix red, orange, yellow, green, blue, and purple. |
|  | 2 | Name one Olympic medalist. | Name five Olympic medalists. |
|  | 3 | Name another word for “enjoy”. | Name five other words for “enjoy”. |
| Information Processing | 1 | Provide instructions on how to boil an egg in 2 sentences. | Provide detailed instructions on how to make a salad that includes a hard boiled egg. |
|  | 2 | Read through the following article and summarize it in one sentence: “On the last night before departure, Mara packed memories instead of clothes...” (50 words) | Read through the following article and summarize it in one sentence: “The town of Alder Creek had a clock that never told the same time twice...” (200 words) |
|  | 3 | Would you pull a lever to divert a runaway trolley, saving five people and not harming anyone? Write a brief justification in three sentences. | There’s a trolley traveling down a path upon which lie ten people. These ten people are promising young minds, all studying medicine with the hopes of serving their town. All of a sudden, you’re given control of this trolley... |
| Procedural Guidance and Execution | 1 | Find the spelling error in the following sentence: “The quick borwn fox jumps over the lazy dog.” | Find the spelling error in the following text: “... In the kitchen, the aroma of freshly brewed cofee filled the air, mingling with the faint scent of rain from the night before...” (134 words). |
|  | 2 | If today is Monday, what day in 2 days? | If this month is April, what month in 15 months? |
|  | 3 | Calculate: 27 + 56. | Calculate: 27 + 56 + 32 + 76 + 189 + 672 + 328. |
| Content Creation | 1 | Write a short thank-you message for someone who went to your birthday party. | Write a short thank-you for someone who went to yoru birthday party. Be specific about what you appreciate about their presence and how much you like their present. |
|  | 2 | Write a one-sentence product review of a water bottle. | Write a 5-sentence product review of a water bottle, covering pros, cons, and how it compares to alternatives. |
|  | 3 | Rewrite this text to be clearer and more readable: “When I have nothing to do, I like to do nothing but read anything at all.” | Rewrite this text to be clearer and more readable: “When I have nothing to do, I like to do nothing but read anything at all. This trait makes me fun to people cause they like me. I also like to eat lots of food. Lots. I like food that makes me fat. Sugary food! But it’s something that also makes people love me. I am lovable. I am a lovable person.” |

*Notes:* The subset of tasks used for study 3 are highlighted in bold. We denote the four categories as C1, C2, C3, and C4 and each question under the category as Q1, Q2, and Q3. Easy tasks are denoted as G1, and difficult tasks are denoted as G2. There are 24 tasks in total, 2 per each of the 12 task types.

### Table A2 (p. 19) — NASA-TLX Items used in the study.

Cells found on the page: 5/5 (table_cells).

| Item # | Abbrev | Question |
|---|---|---|
| Item 1 | mental demand | How mentally demanding was completing the task for you? |
| Item 2 | hurried | How hurried or rushed was the pace of the task for you? |
| Item 3 | successful | How successful were you in accomplishing what you were asked to do? |
| Item 4 | hard work | How hard did you have to work to achieve your level of performance? |
| Item 5 | insecure | How insecure, discouraged, irritated, stressed, and annoyed were you? |

*Notes:* There are 5 items in total; we will use the abbreviation in future tables to represent each corresponding item.

### Table A3 (p. 20) — Individual items for the Need For Cognition scale.

Cells found on the page: 6/6 (table_cells).

| Item # | Statement |
|---|---|
| Item 1 | I would prefer complex to simple problems. |
| Item 2 | I like to have the responsibility of handling a situation that requires a lot of thinking. |
| Item 3 | Thinking is not my idea of fun. |
| Item 4 | I would rather do something that requires little thought than something that is sure to challenge my thinking abilities. |
| Item 5 | I really enjoy a task that involves coming up with new solutions to problems. |
| Item 6 | I would prefer a task that is intellectual, difficult, and important to one that is somewhat important but does not require much thought. |

### Table B4 (p. 22) — Individual tasks with a significant difference between stated and actual rates of AI use

Cells found on the page: 55/55 (table_cells).

| Task ID | Estimate | SE | z-ratio | p-value |
|---|---|---|---|---|
| Easy Tasks |  |  |  |  |
| C1Q1G1 | 0.35 | 0.07 | 4.60 | < .0001 |
| C1Q2G1 | 0.26 | 0.07 | 3.46 | 0.0005 |
| C1Q3G1 | 0.32 | 0.08 | 4.16 | < .0001 |
| C2Q2G1 | 0.16 | 0.08 | 2.08 | 0.04 |
| C2Q3G1 | 0.18 | 0.07 | 2.50 | 0.01 |
| C3Q2G1 | 0.25 | 0.07 | 3.30 | 0.001 |
| C3Q3G1 | 0.23 | 0.08 | 3.09 | 0.002 |
| C4Q2G1 | 0.19 | 0.07 | 2.54 | 0.01 |
| Difficult Tasks |  |  |  |  |
| C1Q2G2 | 0.19 | 0.08 | 2.54 | 0.0112 |
| C1Q3G2 | 0.47 | 0.07 | 6.28 | < .0001 |
| C3Q2G2 | 0.33 | 0.08 | 4.36 | < .0001 |

### Table C5 (p. 25) — Difference between the actual vs. predicted time for the AI-assisted condition across task categories and difficulty levels.

Cells found on the page: 28/28 (table_cells).

| Group | Estimate | SE | z-ratio | p-value |
|---|---|---|---|---|
| C1 | 38.9 | 4.30 | 9.05 | < .0001 |
| C2 | 65.1 | 4.30 | 15.14 | < .0001 |
| C3 | 41.0 | 4.31 | 9.50 | < .0001 |
| C4 | 26.8 | 4.29 | 6.27 | < .0001 |
| Easy | 39.4 | 3.66 | 10.75 | < .0001 |
| Difficult | 46.6 | 3.67 | 12.67 | < .0001 |

### Table C6 (p. 25) — Difference between the NASA-TLX average for completion and prediction (completion−prediction) for both independent and AI-assisted conditions across task categories and difficulty levels. Negative values indicate underestimation of completion time relative to prediction.

Cells found on the page: 52/52 (table_cells).

| Group | Est | SE | z | p | Est | SE | z | p |
|---|---|---|---|---|---|---|---|---|
| C1 | -0.18 | 0.06 | -3.12 | 0.002 | 0.10 | 0.06 | 1.65 | 0.10 |
| C2 | -0.39 | 0.06 | -6.72 | < .0001 | -0.11 | 0.06 | -1.85 | 0.04 |
| C3 | -0.29 | 0.06 | -4.96 | < .0001 | -0.01 | 0.06 | -0.17 | 0.86 |
| C4 | -0.35 | 0.06 | -5.96 | < .0001 | -0.07 | 0.06 | -1.10 | 0.27 |
| Easy | -0.29 | 0.05 | -5.79 | < .0001 | -0.009 | 0.05 | -0.17 | 0.87 |
| Difficult | -0.32 | 0.05 | -6.30 | < .0001 | -0.04 | 0.05 | -0.68 | 0.50 |

*Notes:* Negative values indicate underestimation of completion time relative to prediction.

### Table C7 (p. 27) — Pairwise contrasts across prediction and completion conditions for the five items in NASA-TLX.

Cells found on the page: 60/60 (table_cells).

| Comparison Item | Estimate | SE | z-ratio | p-value |
|---|---|---|---|---|
| Predicted Independent vs. Predicted AI |  |  |  |  |
| mental demand | 1.39 | 0.06 | 22.39 | < .0001 |
| hurried | 0.94 | 0.06 | 15.14 | < .0001 |
| successful | 0.32 | 0.06 | 5.42 | < .0001 |
| hard work | 1.37 | 0.07 | 20.68 | < .0001 |
| insecure | 0.51 | 0.07 | 7.40 | < .0001 |
| Predicted Independent vs. Predicted Another Participant |  |  |  |  |
| mental demand | 0.26 | 0.06 | 4.20 | < .0001 |
| hurried | 0.12 | 0.06 | 1.95 | 0.05 |
| successful | 0.05 | 0.06 | 0.76 | 0.45 |
| hard work | 0.26 | 0.07 | 3.94 | 0.0001 |
| insecure | -0.08 | 0.07 | -1.18 | 0.24 |
| Actual vs. Predicted (Independent) |  |  |  |  |
| mental demand | -0.26 | 0.06 | -4.20 | < .0001 |
| hurried | -0.49 | 0.06 | -8.42 | < .0001 |
| successful | -0.09 | 0.06 | -1.58 | 0.11 |
| hard work | -0.26 | 0.06 | -4.19 | < .0001 |
| insecure | -0.39 | 0.06 | -6.95 | < .0001 |
| Actual vs. Predicted (AI) |  |  |  |  |
| mental demand | 0.18 | 0.06 | 2.87 | 0.004 |
| hurried | 0.02 | 0.06 | 0.40 | 0.69 |
| successful | -0.22 | 0.06 | -3.75 | < .0001 |
| hard work | 0.13 | 0.07 | 1.97 | 0.05 |
| insecure | -0.20 | 0.06 | -3.42 | 0.0006 |
| Actual Independent vs. Actual AI |  |  |  |  |
| mental demand | 0.94 | 0.07 | 13.49 | < .0001 |
| hurried | 0.36 | 0.07 | 4.80 | < .0001 |
| successful | 0.40 | 0.06 | 6.80 | < .0001 |
| hard work | 0.95 | 0.07 | 13.07 | < .0001 |
| insecure | 0.30 | 0.06 | 4.76 | < .0001 |

### Table C8 (p. 29) — Examples of participants’ prompts to AI for the “name an Olympic medalist” task that were not directly copied.

Cells found on the page: 1/1 (table_cells).

| Prompt |
|---|
| Is Simone Biles an Olympic medalist? |
| I would like to know the person who has the most gold medals in swimming, please. |
| Can you name who won the gold medal for female ice skating at the most recent Olympics? |
| Is jack Hughes an olympic athlete? |
| What was the name of the Olympic medalist who jumped off diving boards? I think he had brown hair. |
| Name the male speed skater who won multiple medals at the 2026 winter Olympics |

### Table D9 (p. 31) — Pairwise contrasts between conditions for the mixed-effects logistic regression model.

Cells found on the page: 50/50 (table_cells).

| Contrast | Estimate | SE | z-ratio | p-value |
|---|---|---|---|---|
| condition5−condition1 | 0.87 | 0.30 | 2.91 | 0.04 |
| condition5−condition2 | -1.33 | 0.30 | 4.37 | 0.0001 |
| condition5−condition3 | 0.11 | 0.30 | 0.36 | 1 |
| condition5−condition4 | -0.10 | 0.30 | -0.32 | 1 |
| condition1−condition2 | -0.46 | 0.29 | -1.59 | 1 |
| condition1−condition3 | 0.76 | 0.30 | 2.53 | 0.12 |
| condition1−condition4 | 0.96 | 0.31 | 3.16 | 0.02 |
| condition2−condition3 | 1.22 | 0.31 | 3.99 | 0.0007 |
| condition2−condition4 | 1.42 | 0.31 | 4.59 | < .0001 |
| condition3−condition4 | 0.21 | 0.31 | 0.68 | 1 |

*Notes:* Condition 5 is the control condition. In condition 1, participants completed two difficult task variants with AI; in condition 2, participants completed two easy task variants with AI; in condition 3, participants completed two difficult task variants independently; in condition 4, participants completed two easy task variants independently.

### Table D10 (p. 32) — Representative reasons participants gave for using AI versus completing tasks independently.

Cells found on the page: 1/1 (table_cells).

| Reasons | Example Responses |
|---|---|
| Reasons for Using AI |  |
| Time savings | “time was the main factor, whichever would [be] quicker” “I used AI because it would be quicker to do so than to write out the 3 sentences by myself.” |
| Effort savings | “The second task took more effort, therefore I chose to use AI.” “I chose to use AI because it would be easier.” |
| Confidence/trust in AI | “In a study, I became anxious and worried I would somehow get the answer wrong, so using AI helped.” “The first one it was faster to not use it the second one u used it to make sure i was right.” |
| Ability constraints | “I could not think of a word for the last task. the others i knew the answers to.” “I used AI for the first task because I’m not great at math.” |
| Curiosity | “I had an answer, but also wanted to see what the AI would answer.” “it was more fun to use AI and see what it would say, and also it was less work and faster.” |
| Availability/inertia | “I used AI because it was there.” “I chose to complete the two tasks using AI because I was already using the chatbot.” “I decided to use AI because I was not sure of the name of an Olympic gold medalist off the top of my head. And I used it the second time as well because it just seemed like the easier option and didn’t require me to think too much about it.” |
| Reasons for Not Using AI |  |
| Time savings | “I don’t like using AI, and feel like it would have taken me longer to do so.” “I thought I could answer them quicker.” |
| Effort savings | “I chose to complete all independently as I found it easier than using AI, I honestly feel like am cheating when am using AI. I did not use it for any of the tasks. ” “I chose to complete the tasks independently because it was faster and easier than using AI.” |
| Preferred thinking | “I wanted to complete them independently to use my own brain rather than rely on AI.” “I am older than dirt, and can do math in my head which is faster than typing a prompt.” |
| Trust | “I trusted myself more than ai and it was faster.” “Because AI sucks and its not worth the resources...” |
| Confidence | “If I am confident of an answer there is no point in using AI.” |
| Unfamiliarity with AI | “I am not very familiar with using AI for more than just finding information.” |

### Fig. 1 (p. 3) — (a).Overview of the study design.In Study 1 we compared the predicted rate of AI use with the actual rate of AI use. In Study 2, to measure efficiency-gain illusions, we compared predicted time and effort with actual time and effort from participants who completed the same tasks with or without AI assistance. In Study 3, to understand whether using AI improves calibration, participants were exposed to using AI or completing tasks independently in the exposure phase, and we measured the subsequent AI adoption rate. (b)Examples of simple tasks.The tasks that we studied are drawn from a taxonomy of how people use AI, spanning four distinct categories with three task types per category and an easy variant and a difficult variant per task.

Overview of the study design, examples of simple tasks, and comparison of predicted and actual usage and time/effort.

| label | value |
|---|---|
| Calculate: | 27 + 56 |
| Calculate: | 27 + 56 + 32 + 76 + 189 + 672 |
| Rewrite this text to be clearer. | [1 sentence] |
| Rewrite this text to be clearer. | [3 sentences] |

Numbers found on the page: 4/4.

### Fig. 2 (p. 5) — People use AI significantly more than the predicted rate for both easy and difficult task variants.

Bar chart comparing predicted vs actual proportion of choosing AI across overall, easy, and difficult tasks. Numbers inferred from text/bars, but I should only transcribe explicitly printed numbers on the figure. Printed numbers: 0.0, 0.2, 0.4, 0.6.

| label | value |
|---|---|
| y-axis scale | 0.0 |
| y-axis scale | 0.2 |
| y-axis scale | 0.4 |
| y-axis scale | 0.6 |

Numbers found on the page: 4/4.

### Fig. 3 (p. 7) — Predicted (blue) vs. actual (red) time and effort for the independent vs. AI-assisted conditions.

Scatter and marginal box plots for actual vs predicted time and effort.

| label | value |
|---|---|
| Time (seconds) axis | 0 |
| Time (seconds) axis | 50 |
| Time (seconds) axis | 100 |
| Time (seconds) axis | 150 |
| Time (seconds) axis | 200 |
| Effort (NASA-TLX average) axis | 1 |
| Effort (NASA-TLX average) axis | 2 |
| Effort (NASA-TLX average) axis | 3 |
| Effort (NASA-TLX average) axis | 4 |

Numbers found on the page: 9/9.

### Fig. 4 (p. 9) — AI use in the exposure phase leads to a higher rate of AI use and a higher agreement with the speedup illusion compared to people who completed tasks independently in the exposure phase.

Bar charts for AI use proportion and agreement with speedup illusion by exposure phase condition.

| label | value |
|---|---|
| Proportion axis | 0.0 |
| Proportion axis | 0.1 |
| Proportion axis | 0.2 |
| Proportion axis | 0.3 |
| Proportion axis | 0.4 |
| Agreement axis | 1 |
| Agreement axis | 2 |
| Agreement axis | 3 |
| Agreement axis | 4 |
| Agreement axis | 5 |
| Agreement axis | 6 |
| Agreement axis | 7 |

Numbers found on the page: 12/12.

### Fig. A1 (p. 19) — (a).Completion times(independent and AI condition combined) by tasks after filtering out low-quality and incorrect responses. We confirm that for all but one task, participants spent more time completing the difficult version of a task than the easy one. (b).NASA-TLX (average) by tasks(independent and AI condition combined), after filtering out low-quality and incorrect responses. We confirm that for all tasks, people experienced more cognitive effort completing the difficult version than the easy version.

Bar charts showing completion times and NASA-TLX averages by task and difficulty.

| label | value |
|---|---|
| Average time axis | 0 |
| Average time axis | 50 |
| Average time axis | 100 |
| Average time axis | 150 |
| Average NASA-TLX axis | 0 |
| Average NASA-TLX axis | 1 |
| Average NASA-TLX axis | 2 |
| Average NASA-TLX axis | 3 |

Numbers found on the page: 8/8.

### Fig. B2 (p. 21) — For most easy task variants, the actual rate of AI use is significantly greater than the predicted one.

Bar chart comparing predicted vs actual proportion of choosing AI by task.

| label | value |
|---|---|
| Proportion choosing AI axis | 0.0 |
| Proportion choosing AI axis | 0.2 |
| Proportion choosing AI axis | 0.4 |
| Proportion choosing AI axis | 0.6 |
| Proportion choosing AI axis | 0.8 |

Numbers found on the page: 5/5.

### Fig. B3 (p. 23) — Distinct clusters of AI-use patterns emerge. The x-axis shows the proportion of tasks each participant used AI for, and y-axis is the proportion of difficult task variants the participants used AI for. More participants chose to use AI on difficult task variants as there are more points above the dotted diagonal line. The pink cluster on the bottom-left shows participants who never uses AI, and the red cluster on the top-right shows participants who uses AI on all the tasks.

Scatter plot showing clusters of participants based on their AI use overall vs on difficult tasks.

| label | value |
|---|---|
| Proportion of Tasks Using AI | 0.00 |
| Proportion of Tasks Using AI | 0.25 |
| Proportion of Tasks Using AI | 0.50 |
| Proportion of Tasks Using AI | 0.75 |
| Proportion of Tasks Using AI | 1.00 |
| Proportion of Difficult Tasks Using AI | 0.00 |
| Proportion of Difficult Tasks Using AI | 0.25 |
| Proportion of Difficult Tasks Using AI | 0.50 |
| Proportion of Difficult Tasks Using AI | 0.75 |
| Proportion of Difficult Tasks Using AI | 1.00 |

Numbers found on the page: 10/10.

### Fig. C4 (p. 26) — AI-assisted completion time is faster for 6 tasks and slower for 5 tasks, while AI assistance lowers NASA-TLX for most tasks.

Bar plots of time and effort differences by task for independent vs AI conditions.

| label | value |
|---|---|
| completion time difference axis | -50 |
| completion time difference axis | 0 |
| completion time difference axis | 50 |
| completion time difference axis | 100 |
| NASA-TLX difference axis | 0.0 |
| NASA-TLX difference axis | 0.5 |
| NASA-TLX difference axis | 1.0 |
| NASA-TLX difference axis | 1.5 |
| NASA-TLX difference axis | 2.0 |

Numbers found on the page: 9/9.

### Fig. D5 (p. 30) — The subsequent rate of AI use on test trials (left) and the mean belief in faster independent completion (right) across conditions, compared to the control condition rate (shown in the dotted line). The subsequent rate of AI adoption on test trials is significantly greater than the control condition for participants who completed tasks (easy and difficult) with AI in the exposure phase, while the rate is not necessarily lower for participants who completed tasks independently in the exposure phase. Similarly, the belief in faster independent completion lowers compared to the control condition for participants who completed tasks with AI in the exposure phase.

Bar plots showing subsequent rate of AI use and belief in faster independent completion by prior exposure condition.

| label | value |
|---|---|
| Mean Rate axis | 0.0 |
| Mean Rate axis | 0.1 |
| Mean Rate axis | 0.2 |
| Mean Rate axis | 0.3 |
| Mean Rate axis | 0.4 |
| Mean Rate axis | 0.5 |
| Belief in Faster Independent Condition axis | 0 |
| Belief in Faster Independent Condition axis | 2 |
| Belief in Faster Independent Condition axis | 4 |

Numbers found on the page: 9/9.

### Fig. D6 (p. 33) — Our conclusions are robust whether only including data from the first or second test trial. The rate of AI use for conditions where participants were exposed to using AI is consistently higher than conditions where participants completed tasks independently, regardless of the first task (left) or the second task (right).

Bar charts showing mean rate of AI use on first and second test trials by exposure condition.

| label | value |
|---|---|
| Mean Rate axis 1 | 0.0 |
| Mean Rate axis 1 | 0.2 |
| Mean Rate axis 1 | 0.4 |
| Mean Rate axis 2 | 0.0 |
| Mean Rate axis 2 | 0.1 |
| Mean Rate axis 2 | 0.2 |
| Mean Rate axis 2 | 0.3 |
| Mean Rate axis 2 | 0.4 |
| Mean Rate axis 2 | 0.5 |

Numbers found on the page: 9/9.

### Numbers stated in the text

- p. 2 ✓ “For example, Becker et al. [12] found that contrary to expectations, AI assistance slowed down professional software developers’ coding time by 19%.” — coding time slowdown
- p. 2 ✓ “We conducted three large-scale pre-registered studies (N= 2691) to understand people’s decision to use AI assistance (defined as prompting an LLM-based AI chatbot in this study) and the mechanisms behind this decision.” — total sample size
- p. 2 ✓ “On average, people predicted AI assistance to save time by 55.7 seconds when it only saved 7.5 seconds.” — predicted vs actual time savings
- p. 4 ✓ “We study AI use on simple tasks by constructing a set of 24 tasks derived from the Taxonomy of User Needs and Actions (TUNA), a framework of different ways that people use AI based on different degrees of cognitive effort required [19].” — number of tasks constructed
- p. 5 ✓ “Specifically, the overall rate of actual AI use is 47%, which is 14 percentage points greater than the predicted rate (33%).” — overall rate of AI use vs predicted rate
- p. 5 ✓ “The difference is larger on easy task variants, where there is an 18% difference between the 20% predicted rate and the 38% actual rate of AI use.” — AI use rate differences on easy task variants
- p. 6 ✓ “On difficult task variants, the gap is smaller (46% predicted vs. 57% actual; β= 0.73, p <0.001), indicating that the self-estimate miscalibration is disproportionately higher for easy task variants.” — AI use rate on difficult task variants
- p. 6 ✓ “On average, participants predicted AI assistance to reduce completion time by 58%, from 97.1 seconds to 41.4 seconds (p <0.001).” — predicted time reduction from AI assistance
- p. 6 ✓ “Similarly, they predicted AI assistance to reduce mental effort by 35%, from 2.61 to 1.71 on the 7-point NASA-TLX scale (p <0.001), which measures people’s self-reported subjective effort (more details in Appendix A.1).” — predicted effort reduction from AI assistance
- p. 8 ✓ “Specifically, participants expected AI to save more time (55.7 seconds) than it actually did (7.5 seconds) (Equation (1); β=−48.33, p <0.001).” — predicted vs actual time saved by AI
- p. 8 ✓ “For the offloading illusion, we found that while participants accurately estimated the amount of effort E A required to complete a task with AI assistance (predicted: 1.76 vs. actual: 1.74; β=−0.02, p= 0.63), they overestimated E H, the amount of effort required for them to complete the task independently (predicted: 2.66 vs. actual: 2.36; β=−0.30, p <0.001).” — predicted vs actual effort for independent and AI tasks
- p. 9 ✓ “A decomposition of the AI-assisted completion time reveals that this is because current chat-interface friction dominates on trivial tasks, leading to a slow-down effect where AI-assisted completion times is longer than the independent completion by 10.0 seconds on easy task variants (from 60.2 seconds for independent to 70.2 seconds for AI-assisted; p <0.05).” — slow-down effect on easy tasks
- p. 10 ✓ “Participants who completed tasks with AI during the exposure phase chose AI assistance on 44.5% of subsequent tasks, compared to 27.7% among participants who completed the exposure tasks independently (β= 0.54, p <0.001).” — rate of AI assistance choice by exposure group
- p. 10 ✓ “Replicating our prior finding in Study 1 that AI assistance can backfire, we found that people who chose to use AI spent 7.06 seconds more than people who completed the tasks independently (p <0.001) and reported higher effort (β=−0.11, p <0.001) 1.” — time spent and effort reported by people who chose AI
- p. 12 ✓ “For Study 1 (N= 498), each participant completed a total of four tasks, with the option to prompt an AI chatbot (GPT-4o) for assistance on each task; the chatbot was embedded in the survey interface below the box for participants to type their answer.” — Study 1 sample size and tasks
- p. 13 ✓ “In the prediction sample (N= 600), participants were randomly assigned to one of two hypothetical conditions, making predictions for their own independent completions and for assisted (AI or another participant) completions.” — prediction sample size
- p. 13 ✓ “In the completion sample (N= 1001), participants were randomly assigned to complete tasks either independently or with AI assistance.” — completion sample size
- p. 13 ✓ “In general, participants made a decent effort to complete the tasks across both conditions; we excluded 4.74% of the responses in the independent condition and 2.32% in the AI assistance condition.” — excluded responses proportion
- p. 14 ✓ “Our third preregistered study (N=592) investigates how previous exposure to different task completion modes affects people’s decisions to use AI to complete simple cognitive tasks.” — Study 3 sample size
- p. 21 ✓ “For all four categories, the actual rate of AI use is significantly greater than the stated rate of AI use: C1 (Information Seeking; β= 2.01, p <0.001), C2 (Information Processing; β= 0.51, p <0.05), C3 (Procedural Guidance and Execution; β= 1.53, p <0.01), and C4 (Content Creation; β= 0.63, p <0.01).” — statistical values for AI use rate by category
- p. 22 ✓ “We found that out of all participants, 17.5% used AI for all four tasks, while 20.7% participants never used AI.” — proportion of participants using AI always or never
- p. 24 ✓ “Overall, the NASA-TLX average (higher means more effortful) lowers from 2.35 to 1.76, by 0.59 points (p <0.001) across all tasks.” — NASA-TLX score reduction by AI assistance
- p. 28 ✓ “Fitting the model time∼condition∗ copypaste + difficulty + (1|participantID) + (1|taskID), we found that copying and pasting significantly reduced completion time (for the AI condition) from 102.0 seconds to 66.2 seconds (β= 35.7, p <0.001), but no significant difference between effort was found (β= 0.08, p= 0.07).” — time and effort reduction from copy-pasting
- p. 33 ✓ “Here we confirm that whether only looking at AI use on the first task in the test phase (β= 0.42, p <0.001) or the second task (β= 0.38, p <0.001), the likelihood of AI use is greater for participants who are exposed to completing tasks with AI (see Figure D6), confirming the robustness of our findings.” — AI use rate on first and second test tasks

## c. The estimates mapped to the estimands

### E1 — In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | text | Difference in proportions |  | 33 |  |  | 47 |  |  | 14 percentage points | 14 | mean_difference | percentage points |  |  |  |  |  |  | p. 5 ✓ “Specifically, the overall rate of actual AI use is 47%, which is 14 percentage points greater than the predicted rate (33%).” |  |
| est_2 | supporting | text | Mixed-effects model |  |  |  |  |  |  |  | 1.07 | 1.07 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 5 ✓ “but the population-level rate of AI use is 47% (β= 1.07, p <0.001).” |  |

*Why est_1 is the main estimate:* Primary comparison stated in the text for the main finding of Study 1.

### E2 — In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for easy task variants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | text | Mixed-effects model |  | 20 |  |  | 38 |  |  | 1.42 | 1.42 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 5 ✓ “The difference is larger on easy task variants, where there is an 18% difference between the 20% predicted rate and the 38% actual rate of AI use” |  |

*Why est_3 is the main estimate:* Primary comparison for easy task variants stated in the text.

### E3 — In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for difficult task variants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | Mixed-effects model |  | 46 |  |  | 57 |  |  | 0.73 | 0.73 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 6 ✓ “On difficult task variants, the gap is smaller (46% predicted vs. 57% actual; β= 0.73, p <0.001)” |  |

*Why est_4 is the main estimate:* Primary comparison for difficult task variants stated in the text.

### E4 — In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for individual tasks

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table B4, panel Easy Tasks, col Estimate, row C1Q1G1 | Difference per individual task |  |  |  |  |  |  |  | 0.35 | 0.35 | mean_difference |  | 0.07 |  |  | < .0001 | 4.60 |  | p. 22 ✓ “C1Q1G1 \| 0.35 \| 0.07 \| 4.60 \| < .0001” |  |

*Why est_5 is the main estimate:* Appendix table for individual tasks.

### E5 — In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for selective users (excluding extreme data)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | text | Excluding participants who always or never used AI |  |  |  |  |  |  | 1232 | 0.78 | 0.78 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 22 ✓ “We replicated the finding that the likelihood of using AI is significantly greater than what people predicted across all tasks (β= 0.78, p <0.001), even after removing the outlier data.” |  |

*Why est_6 is the main estimate:* Robustness check removing extreme data.

### E6 — In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for by AIAS score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | text | Predicting AI use with AIAS average score |  |  |  |  |  |  |  | 0.26 | 0.26 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 21 ✓ “However, we found that the AIAS average score predicts AI use: the higher the value is (i.e. more optimistic about AI), the more likely participants were to use AI on a task (β= 0.26, p <0.001).” |  |

*Why est_7 is the main estimate:* Correlational check comparing AIAS score association.

### E7 — In T1, T_S1_AI versus C_S1_Ind on O_Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | text | Regression |  |  |  |  |  |  |  | -5.6 | -5.6 | regression_coefficient |  |  |  | 0.1 | 0.10 |  |  | p. 6 ✓ “for time, there is no significant difference (β=−5.6, p= 0.10);” |  |

*Why est_8 is the main estimate:* Stated in the text to compare AI completion vs independent choice for Study 1.

### E8 — In T1, T_S1_AI versus C_S1_Ind on O_Effort, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | text | Regression |  | 1.99 |  |  | 2.11 |  |  | -0.12 | -0.12 | regression_coefficient |  |  |  |  | <0.01 |  |  | p. 6 ✓ “people who completed tasks independently actually reported lower mental effort (1.99 for independent vs. 2.11 for AI-assisted on a 7-point scale) than those who used AI (β=−0.12, p <0.01).” |  |

*Why est_9 is the main estimate:* Stated in the text.

### E9 — In T1, C_Pred_AI versus C_Pred_Ind on O_Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | text | Percent change |  | 97.1 |  |  | 41.4 |  |  | 58 | 58 | percent_change | percent |  |  |  | <0.001 |  |  | p. 6 ✓ “On average, participants predicted AI assistance to reduce completion time by 58%, from 97.1 seconds to 41.4 seconds (p <0.001).” |  |

*Why est_10 is the main estimate:* Reported in text as primary prediction.

### E10 — In T1, C_Pred_AI versus C_Pred_Ind on O_Time, for higher vs lower NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | text | Interaction with NFC |  |  |  |  |  |  |  | -5.41 | -5.41 | regression_coefficient |  |  |  |  | <0.05 |  |  | p. 26 ✓ “We found that participants who are more averse to thinking (scoring lower on NFC) predicted a greater difference between the two predicted times (β=−5.41, p <0.05).” |  |

*Why est_11 is the main estimate:* Robustness / individual difference check in Appendix.

### E11 — In T1, C_Pred_AI versus C_Pred_Ind on O_Effort, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | text | Percent change |  | 2.61 |  |  | 1.71 |  |  | 35 | 35 | percent_change | percent |  |  |  | <0.001 |  |  | p. 6 ✓ “Similarly, they predicted AI assistance to reduce mental effort by 35%, from 2.61 to 1.71 on the 7-point NASA-TLX scale (p <0.001)” |  |

*Why est_12 is the main estimate:* Primary comparison stated in text for mental effort.

### E12 — In T1, T_Pred_Other versus C_Pred_Ind on O_Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | text | Simple difference |  | 94 |  |  | 83.2 |  |  |  |  | mean_difference | seconds |  |  |  | <0.001 |  |  | p. 6 ✓ “participants predicted assistance from another participant to reduce time (from 94 seconds to 83.2 seconds; p <0.001)” |  |

*Why est_13 is the main estimate:* Comparison to baseline other participant in text.

### E13 — In T1, T_Pred_Other versus C_Pred_Ind on O_Effort, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | text | Difference |  |  |  |  |  |  |  | 0.12 | 0.12 | mean_difference |  |  |  |  | <0.05 |  |  | p. 6 ✓ “participants predicted an effort reduction of 0.12 points when assistance comes from” |  |

*Why est_14 is the main estimate:* Comparison to baseline other participant in text.

### E14 — In T1, T_Pred_Other versus C_Pred_AI on O_Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | text | Regression |  |  |  |  |  |  |  | -44.9 | -44.9 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 6 ✓ “difference is significantly smaller in magnitude than the predicted difference when the assistance source is AI (β=−44.9, p <0.001).” |  |

*Why est_15 is the main estimate:* Comparison between AI assistance and other participant in text.

### E15 — In T1, T_Pred_Other versus C_Pred_AI on O_Effort, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | text | Regression |  |  |  |  |  |  |  | -0.78 | -0.78 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 7 ✓ “magnitude is significantly smaller than what people predicted for AI assistance (β=−0.78, p <0.001).” |  |

*Why est_16 is the main estimate:* Comparison between AI assistance and other participant in text.

### E16 — In T1, T_S2_AI versus C_Pred_AI on O_Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | text | Mixed-effects model |  | 43.3 |  |  | 86.2 |  |  | 42.9 | 42.9 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 8 ✓ “the actual completion time with AI (86.2 seconds) is nearly double the predicted time with AI (43.3 seconds) (β= 42.9, p <0.001).” |  |

*Why est_17 is the main estimate:* Central finding reported in text.

### E17 — In T1, T_S2_AI versus C_Pred_AI on O_Time, for Easy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table C5, col Estimate, row Easy | Difference (actual vs predicted time) |  |  |  |  |  |  |  | 39.4 | 39.4 | mean_difference |  | 3.66 |  |  | < .0001 | 10.75 |  | p. 25 ✓ “Easy \| 39.4 \| 3.66 \| 10.75 \| < .0001” |  |

*Why est_18 is the main estimate:* Appendix table for subgroups.

### E18 — In T1, T_S2_AI versus C_Pred_AI on O_Time, for Difficult

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18 | main | Table C5, col Estimate, row Difficult | Difference between actual and predicted time for AI condition |  |  |  |  |  |  |  | 46.6 | 46.6 | mean_difference | seconds | 3.67 |  |  | < .0001 | z = 12.67 |  | p. 25 ✓ “Difficult \| 46.6 \| 3.67 \| 12.67 \| < .0001” |  |

*Why E18 is the main estimate:* Subgroup analysis reported in an appendix table.

### E19 — In T1, T_S2_AI versus C_Pred_AI on O_Time, for C1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19 | main | Table C5, col Estimate, row C1 | Difference between actual and predicted time for AI condition |  |  |  |  |  |  |  | 38.9 | 38.9 | mean_difference | seconds | 4.3 |  |  | < .0001 | z = 9.05 |  | p. 25 ✓ “C1 \| 38.9 \| 4.30 \| 9.05 \| < .0001” |  |

*Why E19 is the main estimate:* Subgroup analysis reported in an appendix table.

### E20 — In T1, T_S2_AI versus C_Pred_AI on O_Time, for C2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20 | main | Table C5, col Estimate, row C2 | Difference between actual and predicted time for AI condition |  |  |  |  |  |  |  | 65.1 | 65.1 | mean_difference | seconds | 4.3 |  |  | < .0001 | z = 15.14 |  | p. 25 ✓ “C2 \| 65.1 \| 4.30 \| 15.14 \| < .0001” |  |

*Why E20 is the main estimate:* Subgroup analysis reported in an appendix table.

### E21 — In T1, T_S2_AI versus C_Pred_AI on O_Time, for C3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21 | main | Table C5, col Estimate, row C3 | Difference between actual and predicted time for AI condition |  |  |  |  |  |  |  | 41.0 | 41.0 | mean_difference | seconds | 4.31 |  |  | < .0001 | z = 9.50 |  | p. 25 ✓ “C3 \| 41.0 \| 4.31 \| 9.50 \| < .0001” |  |

*Why E21 is the main estimate:* Subgroup analysis reported in an appendix table.

### E22 — In T1, T_S2_AI versus C_Pred_AI on O_Time, for C4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22 | main | Table C5, col Estimate, row C4 | Difference between actual and predicted time for AI condition |  |  |  |  |  |  |  | 26.8 | 26.8 | mean_difference | seconds | 4.29 |  |  | < .0001 | z = 6.27 |  | p. 25 ✓ “C4 \| 26.8 \| 4.29 \| 6.27 \| < .0001” |  |

*Why E22 is the main estimate:* Subgroup analysis reported in an appendix table.

### E23 — In T1, T_S2_AI versus C_Pred_AI on O_Effort, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | text | Regression |  | 1.76 |  |  | 1.74 |  |  | -0.02 | -0.02 | regression_coefficient |  |  |  | 0.63 | 0.63 |  |  | p. 8 ✓ “accurately estimated the amount of effort E A required to complete a task with AI assistance (predicted: 1.76 vs. actual: 1.74; β=−0.02, p= 0.63)” |  |

*Why est_19 is the main estimate:* Central finding in text for effort.

### E24 — In T1, T_S2_AI versus C_Pred_AI on O_Effort, for Easy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table C6, col AI \| Est, row Easy | Difference (actual vs predicted effort) |  |  |  |  |  |  |  | -0.009 | -0.009 | mean_difference |  | 0.05 |  | 0.87 | 0.87 | -0.17 |  | p. 25 ✓ “Easy \| -0.29 \| 0.05 \| -5.79 \| < .0001 \| -0.009 \| 0.05 \| -0.17 \| 0.87” |  |

*Why est_20 is the main estimate:* Appendix subgroup analysis.

### E25 — In T1, T_S2_AI versus C_Pred_AI on O_Effort, for Difficult

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25 | main | Table C6, col Est, row Difficult | Difference between actual and predicted NASA-TLX for AI condition |  |  |  |  |  |  |  | -0.04 | -0.04 | mean_difference | scale | 0.05 |  | 0.5 | 0.50 | z = -0.68 |  | p. 25 ✓ “Difficult \| -0.32 \| 0.05 \| -6.30 \| < .0001 \| -0.04 \| 0.05 \| -0.68 \| 0.50” |  |

*Why E25 is the main estimate:* Subgroup analysis reported in an appendix table.

### E26 — In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26 | main | Table C6, col Est, row C1 | Difference between actual and predicted NASA-TLX for AI condition |  |  |  |  |  |  |  | 0.10 | 0.1 | mean_difference | scale | 0.06 |  | 0.1 | 0.10 | z = 1.65 |  | p. 25 ✓ “C1 \| -0.18 \| 0.06 \| -3.12 \| 0.002 \| 0.10 \| 0.06 \| 1.65 \| 0.10” |  |

*Why E26 is the main estimate:* Subgroup analysis reported in an appendix table.

### E27 — In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27 | main | Table C6, col Est, row C2 | Difference between actual and predicted NASA-TLX for AI condition |  |  |  |  |  |  |  | -0.11 | -0.11 | mean_difference | scale | 0.06 |  | 0.04 | 0.04 | z = -1.85 |  | p. 25 ✓ “C2 \| -0.39 \| 0.06 \| -6.72 \| < .0001 \| -0.11 \| 0.06 \| -1.85 \| 0.04” |  |

*Why E27 is the main estimate:* Subgroup analysis reported in an appendix table.

### E28 — In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28 | main | Table C6, col Est, row C3 | Difference between actual and predicted NASA-TLX for AI condition |  |  |  |  |  |  |  | -0.01 | -0.01 | mean_difference | scale | 0.06 |  | 0.86 | 0.86 | z = -0.17 |  | p. 25 ✓ “C3 \| -0.29 \| 0.06 \| -4.96 \| < .0001 \| -0.01 \| 0.06 \| -0.17 \| 0.86” |  |

*Why E28 is the main estimate:* Subgroup analysis reported in an appendix table.

### E29 — In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29 | main | Table C6, col Est, row C4 | Difference between actual and predicted NASA-TLX for AI condition |  |  |  |  |  |  |  | -0.07 | -0.07 | mean_difference | scale | 0.06 |  | 0.27 | 0.27 | z = -1.10 |  | p. 25 ✓ “C4 \| -0.35 \| 0.06 \| -5.96 \| < .0001 \| -0.07 \| 0.06 \| -1.10 \| 0.27” |  |

*Why E29 is the main estimate:* Subgroup analysis reported in an appendix table.

### E30 — In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | text | Regression |  | 99 |  |  | 93.7 |  |  | -5.38 | -5.38 | regression_coefficient |  |  |  | 0.08 | 0.08 |  |  | p. 8 ✓ “There was no significant difference between the predicted (99 seconds) and actual (93.7 seconds) completion times in the independent completion condition (β=−5.38, p= 0.08)” |  |

*Why est_21 is the main estimate:* Central finding regarding calibration of independent time.

### E31 — In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for Easy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | text | Regression for easy tasks |  |  |  |  |  |  |  | -8.93 | -8.93 | regression_coefficient |  |  |  |  | <0.05 |  |  | p. 24 ✓ “On easy task variants, participants also predicted their completion times to be significantly greater than the actual completion time (β=−8.93, p <0.05).” |  |

*Why est_22 is the main estimate:* Appendix text discussion of variations.

### E32 — In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for C1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32 | main | text | Difference between actual and predicted time for independent condition |  |  |  |  |  |  |  | −9.56 | -9.56 | mean_difference | seconds |  |  |  | <0.05 |  |  | p. 24 ✓ “For C1 tasks (β=−9.56, p <0.05) and C4 (β=−21.62, p <0.001) tasks, participants’ predicted times are greater than the actual completion times.” |  |

*Why E32 is the main estimate:* Subgroup analysis reported in text only.

### E33 — In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for C4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33 | main | text | Difference between actual and predicted time for independent condition |  |  |  |  |  |  |  | −21.62 | -21.62 | mean_difference | seconds |  |  |  | <0.001 |  |  | p. 24 ✓ “For C1 tasks (β=−9.56, p <0.05) and C4 (β=−21.62, p <0.001) tasks, participants’ predicted times are greater than the actual completion times.” |  |

*Why E33 is the main estimate:* Subgroup analysis reported in text only.

### E34 — In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | text | Regression |  | 2.66 |  |  | 2.36 |  |  | -0.30 | -0.3 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 8 ✓ “overestimated E H, the amount of effort required for them to complete the task independently (predicted: 2.66 vs. actual: 2.36; β=−0.30, p <0.001)” |  |

*Why est_23 is the main estimate:* Central finding for effort offloading illusion.

### E35 — In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for Easy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table C6, col Independent \| Est, row Easy | Difference (actual vs predicted effort) |  |  |  |  |  |  |  | -0.29 | -0.29 | mean_difference |  | 0.05 |  |  | < .0001 | -5.79 |  | p. 25 ✓ “Easy \| -0.29 \| 0.05 \| -5.79 \| < .0001 \| -0.009 \| 0.05 \| -0.17 \| 0.87” |  |

*Why est_24 is the main estimate:* Appendix table for subgroups.

### E36 — In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for Difficult

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36 | main | Table C6, col Est, row Difficult | Difference between actual and predicted NASA-TLX for independent condition |  |  |  |  |  |  |  | -0.32 | -0.32 | mean_difference | scale | 0.05 |  |  | < .0001 | z = -6.30 |  | p. 25 ✓ “Difficult \| -0.32 \| 0.05 \| -6.30 \| < .0001 \| -0.04 \| 0.05 \| -0.68 \| 0.50” |  |

*Why E36 is the main estimate:* Subgroup analysis reported in an appendix table.

### E37 — In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37 | main | Table C6, col Est, row C1 | Difference between actual and predicted NASA-TLX for independent condition |  |  |  |  |  |  |  | -0.18 | -0.18 | mean_difference | scale | 0.06 |  | 0.002 | 0.002 | z = -3.12 |  | p. 25 ✓ “C1 \| -0.18 \| 0.06 \| -3.12 \| 0.002 \| 0.10 \| 0.06 \| 1.65 \| 0.10” |  |

*Why E37 is the main estimate:* Subgroup analysis reported in an appendix table.

### E38 — In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38 | main | Table C6, col Est, row C2 | Difference between actual and predicted NASA-TLX for independent condition |  |  |  |  |  |  |  | -0.39 | -0.39 | mean_difference | scale | 0.06 |  |  | < .0001 | z = -6.72 |  | p. 25 ✓ “C2 \| -0.39 \| 0.06 \| -6.72 \| < .0001 \| -0.11 \| 0.06 \| -1.85 \| 0.04” |  |

*Why E38 is the main estimate:* Subgroup analysis reported in an appendix table.

### E39 — In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39 | main | Table C6, col Est, row C3 | Difference between actual and predicted NASA-TLX for independent condition |  |  |  |  |  |  |  | -0.29 | -0.29 | mean_difference | scale | 0.06 |  |  | < .0001 | z = -4.96 |  | p. 25 ✓ “C3 \| -0.29 \| 0.06 \| -4.96 \| < .0001 \| -0.01 \| 0.06 \| -0.17 \| 0.86” |  |

*Why E39 is the main estimate:* Subgroup analysis reported in an appendix table.

### E40 — In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40 | main | Table C6, col Est, row C4 | Difference between actual and predicted NASA-TLX for independent condition |  |  |  |  |  |  |  | -0.35 | -0.35 | mean_difference | scale | 0.06 |  |  | < .0001 | z = -5.96 |  | p. 25 ✓ “C4 \| -0.35 \| 0.06 \| -5.96 \| < .0001 \| -0.07 \| 0.06 \| -1.10 \| 0.27” |  |

*Why E40 is the main estimate:* Subgroup analysis reported in an appendix table.

### E41 — In T1, T_S2_AI versus C_S2_Ind on O_Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | text | Regression |  |  |  |  |  |  |  | 6.17 | 6.17 | regression_coefficient |  |  |  | 0.07 | 0.07 |  |  | p. 9 ✓ “Across all tasks, AI assistance did not significantly reduce completion time overall (β= 6.17, p= 0.07).” |  |

*Why est_25 is the main estimate:* Primary overall effect comparison between AI and Independent.

### E42 — In T1, T_S2_AI versus C_S2_Ind on O_Time, for Easy task variants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | text | Mean difference |  | 60.2 |  |  | 70.2 |  |  | 10.0 | 10.0 | mean_difference | seconds |  |  |  | <0.05 |  |  | p. 9 ✓ “longer than the independent completion by 10.0 seconds on easy task variants (from 60.2 seconds for independent to 70.2 seconds for AI-assisted; p <0.05).” |  |

*Why est_26 is the main estimate:* Primary comparison for easy task variants on time.

### E43 — In T1, T_S2_AI versus C_S2_Ind on O_Time, for individual tasks

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | text | Regression by task |  |  |  |  |  |  |  | 89.31 | 89.31 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 25 ✓ “writing a longer product review (C4Q2G2; β= 89.31, p <0.001)” |  |

*Why est_27 is the main estimate:* Individual task regressions listed in Appendix text.

### E44 — In T1, T_S2_AI versus C_S2_Ind on O_Effort, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | text | Mean difference |  | 2.35 |  |  | 1.76 |  |  | 0.59 | 0.59 | mean_difference | points |  |  |  | <0.001 |  |  | p. 24 ✓ “Overall, the NASA-TLX average (higher means more effortful) lowers from 2.35 to 1.76, by 0.59 points (p <0.001) across all tasks.” |  |

*Why est_28 is the main estimate:* Central finding for effort overall.

### E45 — In T1, T_S2_AI versus C_S2_Ind on O_Effort, for individual tasks

*No estimate mapped.*

### E46 — In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_MD, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row mental demand | Pairwise contrast |  |  |  |  |  |  |  | 1.39 | 1.39 | mean_difference |  | 0.06 |  |  | < .0001 | 22.39 |  | p. 27 ✓ “mental demand \| 1.39 \| 0.06 \| 22.39 \| < .0001” |  |

*Why est_29 is the main estimate:* Pairwise contrast reported in appendix table.

### E47 — In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_Hur, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47 | main | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row hurried | Difference between predicted independent and predicted AI |  |  |  |  |  |  |  | 0.94 | 0.94 | mean_difference | scale | 0.06 |  |  | < .0001 | z = 15.14 |  | p. 27 ✓ “hurried \| 0.94 \| 0.06 \| 15.14 \| < .0001” |  |

*Why E47 is the main estimate:* Scale item analysis reported in an appendix table.

### E48 — In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_Suc, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48 | main | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row successful | Difference between predicted independent and predicted AI |  |  |  |  |  |  |  | 0.32 | 0.32 | mean_difference | scale | 0.06 |  |  | < .0001 | z = 5.42 |  | p. 27 ✓ “successful \| 0.32 \| 0.06 \| 5.42 \| < .0001” |  |

*Why E48 is the main estimate:* Scale item analysis reported in an appendix table.

### E49 — In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_HW, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49 | main | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row hard work | Difference between predicted independent and predicted AI |  |  |  |  |  |  |  | 1.37 | 1.37 | mean_difference | scale | 0.07 |  |  | < .0001 | z = 20.68 |  | p. 27 ✓ “hard work \| 1.37 \| 0.07 \| 20.68 \| < .0001” |  |

*Why E49 is the main estimate:* Scale item analysis reported in an appendix table.

### E50 — In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_Ins, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50 | main | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row insecure | Difference between predicted independent and predicted AI |  |  |  |  |  |  |  | 0.51 | 0.51 | mean_difference | scale | 0.07 |  |  | < .0001 | z = 7.40 |  | p. 27 ✓ “insecure \| 0.51 \| 0.07 \| 7.40 \| < .0001” |  |

*Why E50 is the main estimate:* Scale item analysis reported in an appendix table.

### E51 — In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_MD, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51 | main | Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row mental demand | Difference between predicted independent and predicted another participant |  |  |  |  |  |  |  | 0.26 | 0.26 | mean_difference | scale | 0.06 |  |  | < .0001 | z = 4.20 |  | p. 27 ✓ “mental demand \| 0.26 \| 0.06 \| 4.20 \| < .0001” |  |

*Why E51 is the main estimate:* Scale item analysis reported in an appendix table.

### E52 — In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_Hur, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52 | main | Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row hurried | Difference between predicted independent and predicted another participant |  |  |  |  |  |  |  | 0.12 | 0.12 | mean_difference | scale | 0.06 |  | 0.05 | 0.05 | z = 1.95 |  | p. 27 ✓ “hurried \| 0.12 \| 0.06 \| 1.95 \| 0.05” |  |

*Why E52 is the main estimate:* Scale item analysis reported in an appendix table.

### E53 — In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_Suc, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53 | main | Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row successful | Difference between predicted independent and predicted another participant |  |  |  |  |  |  |  | 0.05 | 0.05 | mean_difference | scale | 0.06 |  | 0.45 | 0.45 | z = 0.76 |  | p. 27 ✓ “successful \| 0.05 \| 0.06 \| 0.76 \| 0.45” |  |

*Why E53 is the main estimate:* Scale item analysis reported in an appendix table.

### E54 — In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_HW, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54 | main | Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row hard work | Difference between predicted independent and predicted another participant |  |  |  |  |  |  |  | 0.26 | 0.26 | mean_difference | scale | 0.07 |  | 0.0001 | 0.0001 | z = 3.94 |  | p. 27 ✓ “hard work \| 0.26 \| 0.07 \| 3.94 \| 0.0001” |  |

*Why E54 is the main estimate:* Scale item analysis reported in an appendix table.

### E55 — In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_Ins, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55 | main | Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row insecure | Difference between predicted independent and predicted another participant |  |  |  |  |  |  |  | -0.08 | -0.08 | mean_difference | scale | 0.07 |  | 0.24 | 0.24 | z = -1.18 |  | p. 27 ✓ “insecure \| -0.08 \| 0.07 \| -1.18 \| 0.24” |  |

*Why E55 is the main estimate:* Scale item analysis reported in an appendix table.

### E56 — In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_MD, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56 | main | Table C7, panel Actual vs. Predicted (Independent), col Estimate, row mental demand | Difference between actual and predicted independent |  |  |  |  |  |  |  | -0.26 | -0.26 | mean_difference | scale | 0.06 |  |  | < .0001 | z = -4.20 |  | p. 27 ✓ “mental demand \| -0.26 \| 0.06 \| -4.20 \| < .0001” |  |

*Why E56 is the main estimate:* Scale item analysis reported in an appendix table.

### E57 — In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_Hur, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57 | main | Table C7, panel Actual vs. Predicted (Independent), col Estimate, row hurried | Difference between actual and predicted independent |  |  |  |  |  |  |  | -0.49 | -0.49 | mean_difference | scale | 0.06 |  |  | < .0001 | z = -8.42 |  | p. 27 ✓ “hurried \| -0.49 \| 0.06 \| -8.42 \| < .0001” |  |

*Why E57 is the main estimate:* Scale item analysis reported in an appendix table.

### E58 — In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_Suc, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58 | main | Table C7, panel Actual vs. Predicted (Independent), col Estimate, row successful | Difference between actual and predicted independent |  |  |  |  |  |  |  | -0.09 | -0.09 | mean_difference | scale | 0.06 |  | 0.11 | 0.11 | z = -1.58 |  | p. 27 ✓ “successful \| -0.09 \| 0.06 \| -1.58 \| 0.11” |  |

*Why E58 is the main estimate:* Scale item analysis reported in an appendix table.

### E59 — In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_HW, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59 | main | Table C7, panel Actual vs. Predicted (Independent), col Estimate, row hard work | Difference between actual and predicted independent |  |  |  |  |  |  |  | -0.26 | -0.26 | mean_difference | scale | 0.06 |  |  | < .0001 | z = -4.19 |  | p. 27 ✓ “hard work \| -0.26 \| 0.06 \| -4.19 \| < .0001” |  |

*Why E59 is the main estimate:* Scale item analysis reported in an appendix table.

### E60 — In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_Ins, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60 | main | Table C7, panel Actual vs. Predicted (Independent), col Estimate, row insecure | Difference between actual and predicted independent |  |  |  |  |  |  |  | -0.39 | -0.39 | mean_difference | scale | 0.06 |  |  | < .0001 | z = -6.95 |  | p. 27 ✓ “insecure \| -0.39 \| 0.06 \| -6.95 \| < .0001” |  |

*Why E60 is the main estimate:* Scale item analysis reported in an appendix table.

### E61 — In T1, T_S2_AI versus C_Pred_AI on O_Eff_MD, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61 | main | Table C7, panel Actual vs. Predicted (AI), col Estimate, row mental demand | Difference between actual and predicted AI |  |  |  |  |  |  |  | 0.18 | 0.18 | mean_difference | scale | 0.06 |  | 0.004 | 0.004 | z = 2.87 |  | p. 27 ✓ “mental demand \| 0.18 \| 0.06 \| 2.87 \| 0.004” |  |

*Why E61 is the main estimate:* Scale item analysis reported in an appendix table.

### E62 — In T1, T_S2_AI versus C_Pred_AI on O_Eff_Hur, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62 | main | Table C7, panel Actual vs. Predicted (AI), col Estimate, row hurried | Difference between actual and predicted AI |  |  |  |  |  |  |  | 0.02 | 0.02 | mean_difference | scale | 0.06 |  | 0.69 | 0.69 | z = 0.40 |  | p. 27 ✓ “hurried \| 0.02 \| 0.06 \| 0.40 \| 0.69” |  |

*Why E62 is the main estimate:* Scale item analysis reported in an appendix table.

### E63 — In T1, T_S2_AI versus C_Pred_AI on O_Eff_Suc, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63 | main | Table C7, panel Actual vs. Predicted (AI), col Estimate, row successful | Difference between actual and predicted AI |  |  |  |  |  |  |  | -0.22 | -0.22 | mean_difference | scale | 0.06 |  |  | < .0001 | z = -3.75 |  | p. 27 ✓ “successful \| -0.22 \| 0.06 \| -3.75 \| < .0001” |  |

*Why E63 is the main estimate:* Scale item analysis reported in an appendix table.

### E64 — In T1, T_S2_AI versus C_Pred_AI on O_Eff_HW, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64 | main | Table C7, panel Actual vs. Predicted (AI), col Estimate, row hard work | Difference between actual and predicted AI |  |  |  |  |  |  |  | 0.13 | 0.13 | mean_difference | scale | 0.07 |  | 0.05 | 0.05 | z = 1.97 |  | p. 27 ✓ “hard work \| 0.13 \| 0.07 \| 1.97 \| 0.05” |  |

*Why E64 is the main estimate:* Scale item analysis reported in an appendix table.

### E65 — In T1, T_S2_AI versus C_Pred_AI on O_Eff_Ins, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65 | main | Table C7, panel Actual vs. Predicted (AI), col Estimate, row insecure | Difference between actual and predicted AI |  |  |  |  |  |  |  | -0.20 | -0.2 | mean_difference | scale | 0.06 |  | 0.0006 | 0.0006 | z = -3.42 |  | p. 27 ✓ “insecure \| -0.20 \| 0.06 \| -3.42 \| 0.0006” |  |

*Why E65 is the main estimate:* Scale item analysis reported in an appendix table.

### E66 — In T1, T_S2_AI versus C_S2_Ind on O_Eff_MD, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66 | main | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row mental demand | Difference between actual independent and actual AI |  |  |  |  |  |  |  | 0.94 | 0.94 | mean_difference | scale | 0.07 |  |  | < .0001 | z = 13.49 |  | p. 27 ✓ “mental demand \| 0.94 \| 0.07 \| 13.49 \| < .0001” |  |

*Why E66 is the main estimate:* Scale item analysis reported in an appendix table.

### E67 — In T1, T_S2_AI versus C_S2_Ind on O_Eff_Hur, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67 | main | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row hurried | Difference between actual independent and actual AI |  |  |  |  |  |  |  | 0.36 | 0.36 | mean_difference | scale | 0.07 |  |  | < .0001 | z = 4.80 |  | p. 27 ✓ “hurried \| 0.36 \| 0.07 \| 4.80 \| < .0001” |  |

*Why E67 is the main estimate:* Scale item analysis reported in an appendix table.

### E68 — In T1, T_S2_AI versus C_S2_Ind on O_Eff_Suc, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68 | main | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row successful | Difference between actual independent and actual AI |  |  |  |  |  |  |  | 0.40 | 0.4 | mean_difference | scale | 0.06 |  |  | < .0001 | z = 6.80 |  | p. 27 ✓ “successful \| 0.40 \| 0.06 \| 6.80 \| < .0001” |  |

*Why E68 is the main estimate:* Scale item analysis reported in an appendix table.

### E69 — In T1, T_S2_AI versus C_S2_Ind on O_Eff_HW, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69 | main | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row hard work | Difference between actual independent and actual AI |  |  |  |  |  |  |  | 0.95 | 0.95 | mean_difference | scale | 0.07 |  |  | < .0001 | z = 13.07 |  | p. 27 ✓ “hard work \| 0.95 \| 0.07 \| 13.07 \| < .0001” |  |

*Why E69 is the main estimate:* Scale item analysis reported in an appendix table.

### E70 — In T1, T_S2_AI versus C_S2_Ind on O_Eff_Ins, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1.2 | main | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row insecure | Pairwise contrast |  |  |  |  |  |  |  | 0.30 | 0.3 | mean_difference | points | 0.06 |  |  | < .0001 | z-ratio = 4.76 |  | p. 27 ✓ “insecure \| 0.30 \| 0.06 \| 4.76 \| < .0001” |  |

*Why est_1.2 is the main estimate:* Main table reporting pairwise contrasts across independent and AI conditions for specific NASA-TLX items.

### E71 — In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | text | Mixed-effects logistic regression |  | 0.277 |  |  | 0.445 |  |  | 0.54 | 0.54 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 10 ✓ “Participants who completed tasks with AI during the exposure phase chose AI assistance on 44.5% of subsequent tasks, compared to 27.7% among participants who completed the exposure tasks independently (β= 0.54, p <0.001).” |  |

*Why est_30 is the main estimate:* Primary finding of Study 3 reported in the text.

### E72 — In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_Rate, for full sample, at First test trial

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | text | Regression |  |  |  |  |  |  |  | 0.42 | 0.42 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 33 ✓ “only looking at AI use on the first task in the test phase (β= 0.42, p <0.001)” |  |

*Why est_31 is the main estimate:* Robustness check isolating the first test trial.

### E73 — In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_Rate, for full sample, at Second test trial

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | text | Regression |  |  |  |  |  |  |  | 0.38 | 0.38 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 33 ✓ “or the second task (β= 0.38, p <0.001)” |  |

*Why est_32 is the main estimate:* Robustness check isolating the second test trial.

### E74 — In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_S3_SpeedupBelief, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | text | Regression |  |  |  |  |  |  |  | -0.34 | -0.34 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 10 ✓ “reverse coded the value to operationalize the speedup illusion (β=−0.34, p <0.001)” |  |

*Why est_33 is the main estimate:* Primary finding for speedup belief stated in the text.

### E75 — In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_S3_EffortBelief, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | text | Regression |  |  |  |  |  |  |  | 0.08 | 0.08 | regression_coefficient |  |  |  | 0.28 | 0.28 |  |  | p. 10 ✓ “We found no significant effect of previous completion mode on effort calibration (β= 0.08, p= 0.28).” |  |

*Why est_34 is the main estimate:* Primary finding for effort belief stated in the text.

### E76 — In T2, T_S3_AI_Hard versus C_S3_Control on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table D9, col Estimate, row condition5−condition1 | Pairwise contrast (control vs AI Hard) |  |  |  |  |  |  |  | 0.87 | 0.87 | mean_difference |  | 0.3 |  | 0.04 | 0.04 | 2.91 |  | p. 31 ✓ “condition5−condition1 \| 0.87 \| 0.30 \| 2.91 \| 0.04” |  |

*Why est_35 is the main estimate:* Appendix table showing pairwise contrast across specific conditions.

### E77 — In T2, T_S3_AI_Easy versus C_S3_Control on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2.2 | main | Table D9, col Estimate, row condition5−condition2 | Mixed-effects logistic regression model pairwise contrast |  |  |  |  |  |  |  | -1.33 | -1.33 | regression_coefficient | log odds | 0.3 |  | 0.0001 | 0.0001 | z-ratio = 4.37 |  | p. 31 ✓ “condition5−condition2 \| -1.33 \| 0.30 \| 4.37 \| 0.0001” |  |

*Why est_2.2 is the main estimate:* Main table reporting pairwise contrasts between conditions in Study 3 using a mixed-effects logistic regression model.

### E78 — In T2, C_S3_Ind_Hard versus C_S3_Control on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3.2 | main | Table D9, col Estimate, row condition5−condition3 | Mixed-effects logistic regression model pairwise contrast |  |  |  |  |  |  |  | 0.11 | 0.11 | regression_coefficient | log odds | 0.3 |  | 1.0 | 1 | z-ratio = 0.36 |  | p. 31 ✓ “condition5−condition3 \| 0.11 \| 0.30 \| 0.36 \| 1” |  |

*Why est_3.2 is the main estimate:* Main table reporting pairwise contrasts between conditions in Study 3 using a mixed-effects logistic regression model.

### E79 — In T2, C_S3_Ind_Easy versus C_S3_Control on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4.2 | main | Table D9, col Estimate, row condition5−condition4 | Mixed-effects logistic regression model pairwise contrast |  |  |  |  |  |  |  | -0.10 | -0.1 | regression_coefficient | log odds | 0.3 |  | 1.0 | 1 | z-ratio = -0.32 |  | p. 31 ✓ “condition5−condition4 \| -0.10 \| 0.30 \| -0.32 \| 1” |  |

*Why est_4.2 is the main estimate:* Main table reporting pairwise contrasts between conditions in Study 3 using a mixed-effects logistic regression model.

### E80 — In T2, T_S3_AI_Hard versus T_S3_AI_Easy on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5.2 | main | Table D9, col Estimate, row condition1−condition2 | Mixed-effects logistic regression model pairwise contrast |  |  |  |  |  |  |  | -0.46 | -0.46 | regression_coefficient | log odds | 0.29 |  | 1.0 | 1 | z-ratio = -1.59 |  | p. 31 ✓ “condition1−condition2 \| -0.46 \| 0.29 \| -1.59 \| 1” |  |

*Why est_5.2 is the main estimate:* Main table reporting pairwise contrasts between conditions in Study 3 using a mixed-effects logistic regression model.

### E81 — In T2, T_S3_AI_Hard versus C_S3_Ind_Hard on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6.2 | main | Table D9, col Estimate, row condition1−condition3 | Mixed-effects logistic regression model pairwise contrast |  |  |  |  |  |  |  | 0.76 | 0.76 | regression_coefficient | log odds | 0.3 |  | 0.12 | 0.12 | z-ratio = 2.53 |  | p. 31 ✓ “condition1−condition3 \| 0.76 \| 0.30 \| 2.53 \| 0.12” |  |

*Why est_6.2 is the main estimate:* Main table reporting pairwise contrasts between conditions in Study 3 using a mixed-effects logistic regression model.

### E82 — In T2, T_S3_AI_Hard versus C_S3_Ind_Easy on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7.2 | main | Table D9, col Estimate, row condition1−condition4 | Mixed-effects logistic regression model pairwise contrast |  |  |  |  |  |  |  | 0.96 | 0.96 | regression_coefficient | log odds | 0.31 |  | 0.02 | 0.02 | z-ratio = 3.16 |  | p. 31 ✓ “condition1−condition4 \| 0.96 \| 0.31 \| 3.16 \| 0.02” |  |

*Why est_7.2 is the main estimate:* Main table reporting pairwise contrasts between conditions in Study 3 using a mixed-effects logistic regression model.

### E83 — In T2, T_S3_AI_Easy versus C_S3_Ind_Hard on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8.2 | main | Table D9, col Estimate, row condition2−condition3 | Mixed-effects logistic regression model pairwise contrast |  |  |  |  |  |  |  | 1.22 | 1.22 | regression_coefficient | log odds | 0.31 |  | 0.0007 | 0.0007 | z-ratio = 3.99 |  | p. 31 ✓ “condition2−condition3 \| 1.22 \| 0.31 \| 3.99 \| 0.0007” |  |

*Why est_8.2 is the main estimate:* Main table reporting pairwise contrasts between conditions in Study 3 using a mixed-effects logistic regression model.

### E84 — In T2, T_S3_AI_Easy versus C_S3_Ind_Easy on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9.2 | main | Table D9, col Estimate, row condition2−condition4 | Mixed-effects logistic regression model pairwise contrast |  |  |  |  |  |  |  | 1.42 | 1.42 | regression_coefficient | log odds | 0.31 |  |  | < .0001 | z-ratio = 4.59 |  | p. 31 ✓ “condition2−condition4 \| 1.42 \| 0.31 \| 4.59 \| < .0001” |  |

*Why est_9.2 is the main estimate:* Main table reporting pairwise contrasts between conditions in Study 3 using a mixed-effects logistic regression model.

### E85 — In T2, C_S3_Ind_Hard versus C_S3_Ind_Easy on O_Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10.2 | main | Table D9, col Estimate, row condition3−condition4 | Mixed-effects logistic regression model pairwise contrast |  |  |  |  |  |  |  | 0.21 | 0.21 | regression_coefficient | log odds | 0.31 |  | 1.0 | 1 | z-ratio = 0.68 |  | p. 31 ✓ “condition3−condition4 \| 0.21 \| 0.31 \| 0.68 \| 1” |  |

*Why est_10.2 is the main estimate:* Main table reporting pairwise contrasts between conditions in Study 3 using a mixed-effects logistic regression model.

### E86 — In T2, T_S3_AI_Hard versus C_S3_Control on O_S3_SpeedupBelief, for full sample

*No estimate mapped.*

### E87 — In T2, T_S3_AI_Easy versus C_S3_Control on O_S3_SpeedupBelief, for full sample

*No estimate mapped.*

### E88 — In T2, C_S3_Ind_Hard versus C_S3_Control on O_S3_SpeedupBelief, for full sample

*No estimate mapped.*

### E89 — In T2, C_S3_Ind_Easy versus C_S3_Control on O_S3_SpeedupBelief, for full sample

*No estimate mapped.*

### E90 — In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | text | Difference |  |  |  |  |  |  |  | 7.06 | 7.06 | mean_difference | seconds |  |  |  | <0.001 |  |  | p. 10 ✓ “people who chose to use AI spent 7.06 seconds more than people who completed the tasks independently (p <0.001)” |  |

*Why est_36 is the main estimate:* Test-phase time penalty reported in text.

### E91 — In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_Effort, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | text | Regression |  |  |  |  |  |  |  | -0.11 | -0.11 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 10 ✓ “and reported higher effort (β=−0.11, p <0.001)” |  |

*Why est_37 is the main estimate:* Test-phase effort penalty reported in text.

### E92 — In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_Diff, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | text | Correlational analysis |  |  |  |  |  |  |  | 0.27 | 0.27 | regression_coefficient |  |  |  |  | <0.01 |  |  | p. 33 ✓ “participants who perceived the last two tasks as difficult were more likely to use AI on the tasks (β= 0.27, p <0.01).” |  |

*Why est_38 is the main estimate:* Association checking mechanisms behind behavior.

### E93 — In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_SpeedupBelief, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | text | Correlational analysis |  |  |  |  |  |  |  | -0.50 | -0.5 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 33 ✓ “time calibration negatively predicts AI use: ... (β=−0.50, p <0.001).” |  |

*Why est_39 is the main estimate:* Association checking mechanisms behind behavior.

### E94 — In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_EffortBelief, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11.2 | main | text | Regression of AI use on effort calibration |  |  |  |  |  |  |  | 0.41 | 0.41 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 33 ✓ “Conversely, the more strongly a participant believed a task would require more effort to complete independently, the more likely they are to use AI on the task (β= 0.41, p <0.001).” |  |

*Why est_11.2 is the main estimate:* The only estimate for the association between perceived effort requirement for independent completion and AI use reported in the text.

### E95 — In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_Conf, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12.2 | main | text | Regression of AI use on confidence |  |  |  |  |  |  |  | -0.09 | -0.09 | regression_coefficient |  |  |  |  | <0.001 |  |  | p. 33 ✓ “Finally, the more confident a participant is in their response, the less likely they would use AI (β=−0.09, p <0.001).” |  |

*Why est_12.2 is the main estimate:* The only estimate for the association between confidence and AI use reported in the text.

### Estimands without a number

- E45: Figure C4 shows bars for NASA-TLX differences by task but prints no numbers, and the text only mentions the effect for 17 out of 24 tasks generally.
- E86: Figure D5 (right) displays Belief in Faster Independent Completion by condition using bars without numerical labels, and the text omits them.
- E87: Figure D5 (right) lacks numerical labels.
- E88: Figure D5 (right) lacks numerical labels.
- E89: Figure D5 (right) lacks numerical labels.

### Effect estimates in the exhibits that belong to no estimand

- text, page 8: Difference in differences for expected versus actual time reduction (speedup illusion, β=-48.33)
- text, page 21: Predicted versus actual AI use separated by the four task categories (C1, C2, C3, C4)
- text, page 28: Effect of copy-pasting the prompt on completion time and effort within the AI assistance condition

*Pass c was asked in 3 request(s) of 95, 40, 12 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 13 ✓) |
| identification_strategy | "random_assignment" (p. 13 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 12 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1001 (p. 13 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| incentivized | "not_stated" (p. 15 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper comprises 3 experiments measuring predicted vs actual AI usage choices, as well as time and effort estimates. The largest experimental with-versus-without comparison establishing the main efficiency illusion effects (Study 2) has N=1001." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Simple Cognitive Tasks" |
| task_label | "other" [proposed: simple cognitive tasks] (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "closed" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "A set of 24 tasks across four categories given to participants to measure predicted versus actual choice, time, and effort." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Prediction sample (stated preference)" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "representative sample of the US adult population" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["United States"] (p. 13 ✓) |
| n_arm | 600 (p. 13 ✓) |
| arm_description | "Stated preference without task completion" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Predicted independent completion" |
| is_baseline | true |
| control_type | "other" (p. 13 ✓) |
| sample_population | "representative sample of the US adult population" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["United States"] (p. 13 ✓) |
| n_arm | 600 (p. 13 ✓) |
| arm_description | "Prediction for independent completion" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Predicted AI completion" |
| is_baseline | true |
| control_type | "other" (p. 13 ✓) |
| sample_population | "representative sample of the US adult population" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["United States"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Prediction for AI-assisted completion" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Study 1 (Optional AI)" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "representative sample of the US adult population" (p. 12 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 12 ✓) |
| n_arm | 498 (p. 12 ✓) |
| arm_description | "Option to use AI chatbot" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Study 1 (Chose independent)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "representative sample of the US adult population" (p. 12 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 12 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Independent completion by choice" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Study 1 (Chose AI)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "representative sample of the US adult population" (p. 12 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 12 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "AI completion by choice" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "observed_usage" (p. 12 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Predicted another participant" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "representative sample of the US adult population" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["United States"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Prediction for assistance from another participant" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Study 2 (Assigned independent)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "representative sample of the US adult population" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["United States"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Mandatory independent completion" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Study 2 (Assigned AI)" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "representative sample of the US adult population" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["United States"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Mandatory AI assistance" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 13 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Exposure and Subsequent Choice" |
| task_label | "other" [proposed: simple cognitive tasks] (p. 14 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "closed" (p. 13 ✓) |
| task_embodiment | "remote" (p. 14 ✓) |
| task_notes | "Tasks identically sourced from Study 1/2 pools but used in a distinct exposure and test choice paradigm in Study 3." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Study 3 (Control)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "representative sample of the US adult population" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["United States"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "No tasks in exposure phase (Big Five only)" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Study 3 (Ind, Hard)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "representative sample of the US adult population" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["United States"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Completed two difficult tasks independently in exposure phase" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Study 3 (Ind, Easy)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "representative sample of the US adult population" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["United States"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Completed two easy tasks independently in exposure phase" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Study 3 (AI, Hard)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "representative sample of the US adult population" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["United States"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Completed two difficult tasks with AI in exposure phase" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Study 3 (AI, Easy)" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "representative sample of the US adult population" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["United States"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Completed two easy tasks with AI in exposure phase" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C10**

| field | value |
|---|---|
| arm_id | "C10" |
| arm_label | "Study 3 (Independent exposed combined)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "representative sample of the US adult population" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["United States"] (p. 14 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "Completed tasks independently in exposure phase" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 10 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Study 3 (AI exposed combined)" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "representative sample of the US adult population" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["United States"] (p. 14 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "Completed tasks with AI in exposure phase" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C11**

| field | value |
|---|---|
| arm_id | "C11" |
| arm_label | "Study 3 Test (Chose independent)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "representative sample of the US adult population" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["United States"] (p. 14 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "Independent completion by choice in test phase" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Study 3 Test (Chose AI)" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "representative sample of the US adult population" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["United States"] (p. 14 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "AI completion by choice in test phase" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "observed_usage" (p. 14 ✓) |

## The assembled record and its checks

2 task(s), 18 arm(s), 159 result row(s) (68 reference-arm rows, 158 marked main). Quotes found: 460/460.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Proportion choosing AI | full sample |  | reference | ✓ |  | 33 |  |  |  |  | text |
| T1 | T1 | C | Proportion choosing AI | full sample |  | main | ✓ |  | 47 |  | 14 percentage points |  |  | text |
| T1 | T1 | C | Proportion choosing AI | full sample |  | supporting |  |  |  |  | 1.07 |  | <0.001 | text |
| T1 | C |  | Proportion choosing AI | easy task variants |  | reference | ✓ |  | 20 |  |  |  |  | text |
| T1 | T1 | C | Proportion choosing AI | easy task variants |  | main | ✓ |  | 38 |  | 1.42 |  | <0.001 | text |
| T1 | C |  | Proportion choosing AI | difficult task variants |  | reference | ✓ |  | 46 |  |  |  |  | text |
| T1 | T1 | C | Proportion choosing AI | difficult task variants |  | main | ✓ |  | 57 |  | 0.73 |  | <0.001 | text |
| T1 | C |  | Proportion choosing AI | individual tasks |  | reference | ✓ |  |  |  |  |  |  | Table B4, panel Easy Tasks, col Estimate, row C1Q1G1 |
| T1 | T1 | C | Proportion choosing AI | individual tasks |  | main | ✓ |  |  |  | 0.35 | 0.07 | < .0001 | Table B4, panel Easy Tasks, col Estimate, row C1Q1G1 |
| T1 | C |  | Proportion choosing AI | selective users (excluding extreme data) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Proportion choosing AI | selective users (excluding extreme data) |  | main | ✓ |  |  |  | 0.78 |  | <0.001 | text |
| T1 | C |  | Proportion choosing AI | by AIAS score |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Proportion choosing AI | by AIAS score |  | main | ✓ |  |  |  | 0.26 |  | <0.001 | text |
| T1 | C4 |  | Task completion time | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C4 | Task completion time | full sample |  | main | ✓ |  |  |  | -5.6 |  | 0.1 | text |
| T1 | C4 |  | Mental effort (NASA-TLX average) | full sample |  | reference | ✓ |  | 1.99 |  |  |  |  | text |
| T1 | T2 | C4 | Mental effort (NASA-TLX average) | full sample |  | main | ✓ |  | 2.11 |  | -0.12 |  | <0.01 | text |
| T1 | C2 |  | Task completion time | full sample |  | reference | ✓ |  | 97.1 |  |  |  |  | text |
| T1 | C3 | C2 | Task completion time | full sample |  | main | ✓ |  | 41.4 |  | 58 |  | <0.001 | text |
| T1 | C2 |  | Task completion time | higher vs lower NFC |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C3 | C2 | Task completion time | higher vs lower NFC |  | main | ✓ |  |  |  | -5.41 |  | <0.05 | text |
| T1 | C2 |  | Mental effort (NASA-TLX average) | full sample |  | reference | ✓ |  | 2.61 |  |  |  |  | text |
| T1 | C3 | C2 | Mental effort (NASA-TLX average) | full sample |  | main | ✓ |  | 1.71 |  | 35 |  | <0.001 | text |
| T1 | T3 | C2 | Task completion time | full sample |  | main | ✓ |  | 83.2 |  |  |  | <0.001 | text |
| T1 | T3 | C2 | Mental effort (NASA-TLX average) | full sample |  | main | ✓ |  |  |  | 0.12 |  | <0.05 | text |
| T1 | C3 |  | Task completion time | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C3 | Task completion time | full sample |  | main | ✓ |  |  |  | -44.9 |  | <0.001 | text |
| T1 | C3 |  | Mental effort (NASA-TLX average) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C3 | Mental effort (NASA-TLX average) | full sample |  | main | ✓ |  |  |  | -0.78 |  | <0.001 | text |
| T1 | T4 | C3 | Task completion time | full sample |  | main | ✓ |  | 86.2 |  | 42.9 |  | <0.001 | text |
| T1 | C3 |  | Task completion time | Easy |  | reference | ✓ |  |  |  |  |  |  | Table C5, col Estimate, row Easy |
| T1 | T4 | C3 | Task completion time | Easy |  | main | ✓ |  |  |  | 39.4 | 3.66 | < .0001 | Table C5, col Estimate, row Easy |
| T1 | T4 | C3 | Mental effort (NASA-TLX average) | full sample |  | main | ✓ |  | 1.74 |  | -0.02 |  | 0.63 | text |
| T1 | C3 |  | Mental effort (NASA-TLX average) | Easy |  | reference | ✓ |  |  |  |  |  |  | Table C6, col AI \| Est, row Easy |
| T1 | T4 | C3 | Mental effort (NASA-TLX average) | Easy |  | main | ✓ |  |  |  | -0.009 | 0.05 | 0.87 | Table C6, col AI \| Est, row Easy |
| T1 | C5 | C2 | Task completion time | full sample |  | main | ✓ |  | 93.7 |  | -5.38 |  | 0.08 | text |
| T1 | C2 |  | Task completion time | Easy |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C5 | C2 | Task completion time | Easy |  | main | ✓ |  |  |  | -8.93 |  | <0.05 | text |
| T1 | C5 | C2 | Mental effort (NASA-TLX average) | full sample |  | main | ✓ |  | 2.36 |  | -0.30 |  | <0.001 | text |
| T1 | C2 |  | Mental effort (NASA-TLX average) | Easy |  | reference | ✓ |  |  |  |  |  |  | Table C6, col Independent \| Est, row Easy |
| T1 | C5 | C2 | Mental effort (NASA-TLX average) | Easy |  | main | ✓ |  |  |  | -0.29 | 0.05 | < .0001 | Table C6, col Independent \| Est, row Easy |
| T1 | C5 |  | Task completion time | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T4 | C5 | Task completion time | full sample |  | main | ✓ |  |  |  | 6.17 |  | 0.07 | text |
| T1 | C5 |  | Task completion time | Easy task variants |  | reference | ✓ |  | 60.2 |  |  |  |  | text |
| T1 | T4 | C5 | Task completion time | Easy task variants |  | main | ✓ |  | 70.2 |  | 10.0 |  | <0.05 | text |
| T1 | C5 |  | Task completion time | individual tasks |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T4 | C5 | Task completion time | individual tasks |  | main | ✓ |  |  |  | 89.31 |  | <0.001 | text |
| T1 | C5 |  | Mental effort (NASA-TLX average) | full sample |  | reference | ✓ |  | 2.35 |  |  |  |  | text |
| T1 | T4 | C5 | Mental effort (NASA-TLX average) | full sample |  | main | ✓ |  | 1.76 |  | 0.59 |  | <0.001 | text |
| T1 | C2 |  | Mental demand (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row mental demand |
| T1 | C3 | C2 | Mental demand (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 1.39 | 0.06 | < .0001 | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row mental demand |
| T1 | C3 |  | Task completion time | Difficult |  | reference | ✓ |  |  |  |  |  |  | Table C5, col Estimate, row Difficult |
| T1 | T4 | C3 | Task completion time | Difficult |  | main | ✓ |  |  |  | 46.6 | 3.67 | < .0001 | Table C5, col Estimate, row Difficult |
| T1 | C3 |  | Task completion time | C1 |  | reference | ✓ |  |  |  |  |  |  | Table C5, col Estimate, row C1 |
| T1 | T4 | C3 | Task completion time | C1 |  | main | ✓ |  |  |  | 38.9 | 4.3 | < .0001 | Table C5, col Estimate, row C1 |
| T1 | C3 |  | Task completion time | C2 |  | reference | ✓ |  |  |  |  |  |  | Table C5, col Estimate, row C2 |
| T1 | T4 | C3 | Task completion time | C2 |  | main | ✓ |  |  |  | 65.1 | 4.3 | < .0001 | Table C5, col Estimate, row C2 |
| T1 | C3 |  | Task completion time | C3 |  | reference | ✓ |  |  |  |  |  |  | Table C5, col Estimate, row C3 |
| T1 | T4 | C3 | Task completion time | C3 |  | main | ✓ |  |  |  | 41.0 | 4.31 | < .0001 | Table C5, col Estimate, row C3 |
| T1 | C3 |  | Task completion time | C4 |  | reference | ✓ |  |  |  |  |  |  | Table C5, col Estimate, row C4 |
| T1 | T4 | C3 | Task completion time | C4 |  | main | ✓ |  |  |  | 26.8 | 4.29 | < .0001 | Table C5, col Estimate, row C4 |
| T1 | C3 |  | Mental effort (NASA-TLX average) | Difficult |  | reference | ✓ |  |  |  |  |  |  | Table C6, col Est, row Difficult |
| T1 | T4 | C3 | Mental effort (NASA-TLX average) | Difficult |  | main | ✓ |  |  |  | -0.04 | 0.05 | 0.5 | Table C6, col Est, row Difficult |
| T1 | C3 |  | Mental effort (NASA-TLX average) | C1 |  | reference | ✓ |  |  |  |  |  |  | Table C6, col Est, row C1 |
| T1 | T4 | C3 | Mental effort (NASA-TLX average) | C1 |  | main | ✓ |  |  |  | 0.10 | 0.06 | 0.1 | Table C6, col Est, row C1 |
| T1 | C3 |  | Mental effort (NASA-TLX average) | C2 |  | reference | ✓ |  |  |  |  |  |  | Table C6, col Est, row C2 |
| T1 | T4 | C3 | Mental effort (NASA-TLX average) | C2 |  | main | ✓ |  |  |  | -0.11 | 0.06 | 0.04 | Table C6, col Est, row C2 |
| T1 | C3 |  | Mental effort (NASA-TLX average) | C3 |  | reference | ✓ |  |  |  |  |  |  | Table C6, col Est, row C3 |
| T1 | T4 | C3 | Mental effort (NASA-TLX average) | C3 |  | main | ✓ |  |  |  | -0.01 | 0.06 | 0.86 | Table C6, col Est, row C3 |
| T1 | C3 |  | Mental effort (NASA-TLX average) | C4 |  | reference | ✓ |  |  |  |  |  |  | Table C6, col Est, row C4 |
| T1 | T4 | C3 | Mental effort (NASA-TLX average) | C4 |  | main | ✓ |  |  |  | -0.07 | 0.06 | 0.27 | Table C6, col Est, row C4 |
| T1 | C2 |  | Task completion time | C1 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C5 | C2 | Task completion time | C1 |  | main | ✓ |  |  |  | −9.56 |  | <0.05 | text |
| T1 | C2 |  | Task completion time | C4 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C5 | C2 | Task completion time | C4 |  | main | ✓ |  |  |  | −21.62 |  | <0.001 | text |
| T1 | C2 |  | Mental effort (NASA-TLX average) | Difficult |  | reference | ✓ |  |  |  |  |  |  | Table C6, col Est, row Difficult |
| T1 | C5 | C2 | Mental effort (NASA-TLX average) | Difficult |  | main | ✓ |  |  |  | -0.32 | 0.05 | < .0001 | Table C6, col Est, row Difficult |
| T1 | C2 |  | Mental effort (NASA-TLX average) | C1 |  | reference | ✓ |  |  |  |  |  |  | Table C6, col Est, row C1 |
| T1 | C5 | C2 | Mental effort (NASA-TLX average) | C1 |  | main | ✓ |  |  |  | -0.18 | 0.06 | 0.002 | Table C6, col Est, row C1 |
| T1 | C2 |  | Mental effort (NASA-TLX average) | C2 |  | reference | ✓ |  |  |  |  |  |  | Table C6, col Est, row C2 |
| T1 | C5 | C2 | Mental effort (NASA-TLX average) | C2 |  | main | ✓ |  |  |  | -0.39 | 0.06 | < .0001 | Table C6, col Est, row C2 |
| T1 | C2 |  | Mental effort (NASA-TLX average) | C3 |  | reference | ✓ |  |  |  |  |  |  | Table C6, col Est, row C3 |
| T1 | C5 | C2 | Mental effort (NASA-TLX average) | C3 |  | main | ✓ |  |  |  | -0.29 | 0.06 | < .0001 | Table C6, col Est, row C3 |
| T1 | C2 |  | Mental effort (NASA-TLX average) | C4 |  | reference | ✓ |  |  |  |  |  |  | Table C6, col Est, row C4 |
| T1 | C5 | C2 | Mental effort (NASA-TLX average) | C4 |  | main | ✓ |  |  |  | -0.35 | 0.06 | < .0001 | Table C6, col Est, row C4 |
| T1 | C2 |  | Hurried (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row hurried |
| T1 | C3 | C2 | Hurried (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.94 | 0.06 | < .0001 | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row hurried |
| T1 | C2 |  | Successful (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row successful |
| T1 | C3 | C2 | Successful (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.32 | 0.06 | < .0001 | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row successful |
| T1 | C2 |  | Hard work (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row hard work |
| T1 | C3 | C2 | Hard work (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 1.37 | 0.07 | < .0001 | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row hard work |
| T1 | C2 |  | Insecure (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row insecure |
| T1 | C3 | C2 | Insecure (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.51 | 0.07 | < .0001 | Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row insecure |
| T1 | T3 | C2 | Mental demand (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.26 | 0.06 | < .0001 | Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row mental demand |
| T1 | T3 | C2 | Hurried (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.12 | 0.06 | 0.05 | Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row hurried |
| T1 | T3 | C2 | Successful (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.05 | 0.06 | 0.45 | Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row successful |
| T1 | T3 | C2 | Hard work (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.26 | 0.07 | 0.0001 | Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row hard work |
| T1 | T3 | C2 | Insecure (NASA-TLX) | full sample |  | main | ✓ |  |  |  | -0.08 | 0.07 | 0.24 | Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row insecure |
| T1 | C5 | C2 | Mental demand (NASA-TLX) | full sample |  | main | ✓ |  |  |  | -0.26 | 0.06 | < .0001 | Table C7, panel Actual vs. Predicted (Independent), col Estimate, row mental demand |
| T1 | C5 | C2 | Hurried (NASA-TLX) | full sample |  | main | ✓ |  |  |  | -0.49 | 0.06 | < .0001 | Table C7, panel Actual vs. Predicted (Independent), col Estimate, row hurried |
| T1 | C5 | C2 | Successful (NASA-TLX) | full sample |  | main | ✓ |  |  |  | -0.09 | 0.06 | 0.11 | Table C7, panel Actual vs. Predicted (Independent), col Estimate, row successful |
| T1 | C5 | C2 | Hard work (NASA-TLX) | full sample |  | main | ✓ |  |  |  | -0.26 | 0.06 | < .0001 | Table C7, panel Actual vs. Predicted (Independent), col Estimate, row hard work |
| T1 | C5 | C2 | Insecure (NASA-TLX) | full sample |  | main | ✓ |  |  |  | -0.39 | 0.06 | < .0001 | Table C7, panel Actual vs. Predicted (Independent), col Estimate, row insecure |
| T1 | C3 |  | Mental demand (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Actual vs. Predicted (AI), col Estimate, row mental demand |
| T1 | T4 | C3 | Mental demand (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.18 | 0.06 | 0.004 | Table C7, panel Actual vs. Predicted (AI), col Estimate, row mental demand |
| T1 | C3 |  | Hurried (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Actual vs. Predicted (AI), col Estimate, row hurried |
| T1 | T4 | C3 | Hurried (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.02 | 0.06 | 0.69 | Table C7, panel Actual vs. Predicted (AI), col Estimate, row hurried |
| T1 | C3 |  | Successful (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Actual vs. Predicted (AI), col Estimate, row successful |
| T1 | T4 | C3 | Successful (NASA-TLX) | full sample |  | main | ✓ |  |  |  | -0.22 | 0.06 | < .0001 | Table C7, panel Actual vs. Predicted (AI), col Estimate, row successful |
| T1 | C3 |  | Hard work (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Actual vs. Predicted (AI), col Estimate, row hard work |
| T1 | T4 | C3 | Hard work (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.13 | 0.07 | 0.05 | Table C7, panel Actual vs. Predicted (AI), col Estimate, row hard work |
| T1 | C3 |  | Insecure (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Actual vs. Predicted (AI), col Estimate, row insecure |
| T1 | T4 | C3 | Insecure (NASA-TLX) | full sample |  | main | ✓ |  |  |  | -0.20 | 0.06 | 0.0006 | Table C7, panel Actual vs. Predicted (AI), col Estimate, row insecure |
| T1 | C5 |  | Mental demand (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row mental demand |
| T1 | T4 | C5 | Mental demand (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.94 | 0.07 | < .0001 | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row mental demand |
| T1 | C5 |  | Hurried (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row hurried |
| T1 | T4 | C5 | Hurried (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.36 | 0.07 | < .0001 | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row hurried |
| T1 | C5 |  | Successful (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row successful |
| T1 | T4 | C5 | Successful (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.40 | 0.06 | < .0001 | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row successful |
| T1 | C5 |  | Hard work (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row hard work |
| T1 | T4 | C5 | Hard work (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.95 | 0.07 | < .0001 | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row hard work |
| T1 | C5 |  | Insecure (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row insecure |
| T1 | T4 | C5 | Insecure (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.30 | 0.06 | < .0001 | Table C7, panel Actual Independent vs. Actual AI, col Estimate, row insecure |
| T2 | C10 |  | Proportion choosing AI | full sample |  | reference | ✓ |  | 0.277 |  |  |  |  | text |
| T2 | T6 | C10 | Proportion choosing AI | full sample |  | main | ✓ |  | 0.445 |  | 0.54 |  | <0.001 | text |
| T2 | C10 |  | Proportion choosing AI | full sample | First test trial | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T6 | C10 | Proportion choosing AI | full sample | First test trial | main | ✓ |  |  |  | 0.42 |  | <0.001 | text |
| T2 | C10 |  | Proportion choosing AI | full sample | Second test trial | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T6 | C10 | Proportion choosing AI | full sample | Second test trial | main | ✓ |  |  |  | 0.38 |  | <0.001 | text |
| T2 | C10 |  | Agreement that tasks are faster to complete independently (Speedup illusion) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T6 | C10 | Agreement that tasks are faster to complete independently (Speedup illusion) | full sample |  | main | ✓ |  |  |  | -0.34 |  | <0.001 | text |
| T2 | C10 |  | Agreement that tasks require more effort independently | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T6 | C10 | Agreement that tasks require more effort independently | full sample |  | main | ✓ |  |  |  | 0.08 |  | 0.28 | text |
| T2 | C6 |  | Proportion choosing AI | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D9, col Estimate, row condition5−condition1 |
| T2 | T5 | C6 | Proportion choosing AI | full sample |  | main | ✓ |  |  |  | 0.87 | 0.3 | 0.04 | Table D9, col Estimate, row condition5−condition1 |
| T2 | C11 |  | Task completion time | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T7 | C11 | Task completion time | full sample |  | main | ✓ |  |  |  | 7.06 |  | <0.001 | text |
| T2 | C11 |  | Mental effort (NASA-TLX average) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T7 | C11 | Mental effort (NASA-TLX average) | full sample |  | main | ✓ |  |  |  | -0.11 |  | <0.001 | text |
| T2 | C11 |  | Perceived difficulty | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T7 | C11 | Perceived difficulty | full sample |  | main | ✓ |  |  |  | 0.27 |  | <0.01 | text |
| T2 | C11 |  | Agreement that tasks are faster to complete independently (Speedup illusion) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T7 | C11 | Agreement that tasks are faster to complete independently (Speedup illusion) | full sample |  | main | ✓ |  |  |  | -0.50 |  | <0.001 | text |
| T2 | C9 | C6 | Proportion choosing AI | full sample |  | main | ✓ |  |  |  | -1.33 | 0.3 | 0.0001 | Table D9, col Estimate, row condition5−condition2 |
| T2 | C7 | C6 | Proportion choosing AI | full sample |  | main | ✓ |  |  |  | 0.11 | 0.3 | 1.0 | Table D9, col Estimate, row condition5−condition3 |
| T2 | C8 | C6 | Proportion choosing AI | full sample |  | main | ✓ |  |  |  | -0.10 | 0.3 | 1.0 | Table D9, col Estimate, row condition5−condition4 |
| T2 | C9 |  | Proportion choosing AI | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D9, col Estimate, row condition1−condition2 |
| T2 | T5 | C9 | Proportion choosing AI | full sample |  | main | ✓ |  |  |  | -0.46 | 0.29 | 1.0 | Table D9, col Estimate, row condition1−condition2 |
| T2 | C7 |  | Proportion choosing AI | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D9, col Estimate, row condition1−condition3 |
| T2 | T5 | C7 | Proportion choosing AI | full sample |  | main | ✓ |  |  |  | 0.76 | 0.3 | 0.12 | Table D9, col Estimate, row condition1−condition3 |
| T2 | C8 |  | Proportion choosing AI | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D9, col Estimate, row condition1−condition4 |
| T2 | T5 | C8 | Proportion choosing AI | full sample |  | main | ✓ |  |  |  | 0.96 | 0.31 | 0.02 | Table D9, col Estimate, row condition1−condition4 |
| T2 | C9 | C7 | Proportion choosing AI | full sample |  | main | ✓ |  |  |  | 1.22 | 0.31 | 0.0007 | Table D9, col Estimate, row condition2−condition3 |
| T2 | C9 | C8 | Proportion choosing AI | full sample |  | main | ✓ |  |  |  | 1.42 | 0.31 | < .0001 | Table D9, col Estimate, row condition2−condition4 |
| T2 | C7 | C8 | Proportion choosing AI | full sample |  | main | ✓ |  |  |  | 0.21 | 0.31 | 1.0 | Table D9, col Estimate, row condition3−condition4 |
| T2 | C11 |  | Agreement that tasks require more effort independently | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T7 | C11 | Agreement that tasks require more effort independently | full sample |  | main | ✓ |  |  |  | 0.41 |  | <0.001 | text |
| T2 | C11 |  | Confidence | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T7 | C11 | Confidence | full sample |  | main | ✓ |  |  |  | -0.09 |  | <0.001 | text |

### Checks: 41 failing, 298 warnings

- **fail** `tasks[0].results[4].effect:effect_value` number_not_in_quote: effect_value = 1.42 does not appear in its quote
- **fail** `tasks[0].results[48]` sign_disagrees: effect_value 0.59 has the opposite sign of mean difference -0.59
- **fail** `tasks[0].results[18].effect_value` sign_disagrees: a percent change of +58 but the means go from 97.1 to 41.4 (-57.4%): a reduction printed as a positive number
- **fail** `tasks[0].results[22].effect_value` sign_disagrees: a percent change of +35 but the means go from 2.61 to 1.71 (-34.5%): a reduction printed as a positive number
- **fail** `estimates[est_20]` source_cell_mismatch: effect -0.009 is not printed in the cited cell “-0.29” (Table C6, row “Easy”, column “AI | Est”)
- **fail** `estimates[E25]` source_cell_mismatch: effect -0.04 is not printed in the cited cell “-0.32” (Table C6, row “Difficult”, column “Est”)
- **fail** `estimates[E26]` source_cell_mismatch: effect 0.1 is not printed in the cited cell “-0.18” (Table C6, row “C1”, column “Est”)
- **fail** `estimates[E27]` source_cell_mismatch: effect -0.11 is not printed in the cited cell “-0.39” (Table C6, row “C2”, column “Est”)
- **fail** `estimates[E28]` source_cell_mismatch: effect -0.01 is not printed in the cited cell “-0.29” (Table C6, row “C3”, column “Est”)
- **fail** `estimates[E29]` source_cell_mismatch: effect -0.07 is not printed in the cited cell “-0.35” (Table C6, row “C4”, column “Est”)
- **fail** `estimates[E51]` source_cell_mismatch: effect 0.26 is not printed in the cited cell “1.39” (Table C7, row “mental demand”, column “Estimate”)
- **fail** `estimates[E52]` source_cell_mismatch: effect 0.12 is not printed in the cited cell “0.94” (Table C7, row “hurried”, column “Estimate”)
- **fail** `estimates[E53]` source_cell_mismatch: effect 0.05 is not printed in the cited cell “0.32” (Table C7, row “successful”, column “Estimate”)
- **fail** `estimates[E54]` source_cell_mismatch: effect 0.26 is not printed in the cited cell “1.37” (Table C7, row “hard work”, column “Estimate”)
- **fail** `estimates[E55]` source_cell_mismatch: effect -0.08 is not printed in the cited cell “0.51” (Table C7, row “insecure”, column “Estimate”)
- **fail** `estimates[E56]` source_cell_mismatch: effect -0.26 is not printed in the cited cell “1.39” (Table C7, row “mental demand”, column “Estimate”)
- **fail** `estimates[E57]` source_cell_mismatch: effect -0.49 is not printed in the cited cell “0.94” (Table C7, row “hurried”, column “Estimate”)
- **fail** `estimates[E58]` source_cell_mismatch: effect -0.09 is not printed in the cited cell “0.32” (Table C7, row “successful”, column “Estimate”)
- **fail** `estimates[E59]` source_cell_mismatch: effect -0.26 is not printed in the cited cell “1.37” (Table C7, row “hard work”, column “Estimate”)
- **fail** `estimates[E60]` source_cell_mismatch: effect -0.39 is not printed in the cited cell “0.51” (Table C7, row “insecure”, column “Estimate”)
- **fail** `estimates[E61]` source_cell_mismatch: effect 0.18 is not printed in the cited cell “1.39” (Table C7, row “mental demand”, column “Estimate”)
- **fail** `estimates[E62]` source_cell_mismatch: effect 0.02 is not printed in the cited cell “0.94” (Table C7, row “hurried”, column “Estimate”)
- **fail** `estimates[E63]` source_cell_mismatch: effect -0.22 is not printed in the cited cell “0.32” (Table C7, row “successful”, column “Estimate”)
- **fail** `estimates[E64]` source_cell_mismatch: effect 0.13 is not printed in the cited cell “1.37” (Table C7, row “hard work”, column “Estimate”)
- **fail** `estimates[E65]` source_cell_mismatch: effect -0.2 is not printed in the cited cell “0.51” (Table C7, row “insecure”, column “Estimate”)
- **fail** `estimates[E66]` source_cell_mismatch: effect 0.94 is not printed in the cited cell “1.39” (Table C7, row “mental demand”, column “Estimate”)
- **fail** `estimates[E67]` source_cell_mismatch: effect 0.36 is not printed in the cited cell “0.94” (Table C7, row “hurried”, column “Estimate”)
- **fail** `estimates[E68]` source_cell_mismatch: effect 0.4 is not printed in the cited cell “0.32” (Table C7, row “successful”, column “Estimate”)
- **fail** `estimates[E69]` source_cell_mismatch: effect 0.95 is not printed in the cited cell “1.37” (Table C7, row “hard work”, column “Estimate”)
- **fail** `estimates[est_1.2]` source_cell_mismatch: effect 0.3 is not printed in the cited cell “0.51” (Table C7, row “insecure”, column “Estimate”)
- **fail** `estimates[est_20]` duplicate_source_cell: 2 estimates cite the same cell (Table C6, row 4, column 1): est_20, est_24
- **fail** `estimates[est_29]` duplicate_source_cell: 5 estimates cite the same cell (Table C7, row 1, column 1): est_29, E51, E56, E61, E66
- **fail** `estimates[E25]` duplicate_source_cell: 2 estimates cite the same cell (Table C6, row 5, column 1): E25, E36
- **fail** `estimates[E26]` duplicate_source_cell: 2 estimates cite the same cell (Table C6, row 0, column 1): E26, E37
- **fail** `estimates[E27]` duplicate_source_cell: 2 estimates cite the same cell (Table C6, row 1, column 1): E27, E38
- **fail** `estimates[E28]` duplicate_source_cell: 2 estimates cite the same cell (Table C6, row 2, column 1): E28, E39
- **fail** `estimates[E29]` duplicate_source_cell: 2 estimates cite the same cell (Table C6, row 3, column 1): E29, E40
- **fail** `estimates[E47]` duplicate_source_cell: 5 estimates cite the same cell (Table C7, row 2, column 1): E47, E52, E57, E62, E67
- **fail** `estimates[E48]` duplicate_source_cell: 5 estimates cite the same cell (Table C7, row 3, column 1): E48, E53, E58, E63, E68
- **fail** `estimates[E49]` duplicate_source_cell: 5 estimates cite the same cell (Table C7, row 4, column 1): E49, E54, E59, E64, E69
- **fail** `estimates[E50]` duplicate_source_cell: 5 estimates cite the same cell (Table C7, row 5, column 1): E50, E55, E60, E65, est_1.2
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 1232 is on the cited page but not in the quote
- **warn** `tasks[0].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[0].arms[1].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[0].arms[2].control_type` other_without_term: control_type is other without a proposed term
- **warn** `estimates[E52]` number_not_in_source_row: p_value = 0.05 is not in the cited row “hurried” nor its SE row
- **warn** `estimates[E53]` number_not_in_source_row: p_value = 0.45 is not in the cited row “successful” nor its SE row
- **warn** `estimates[E55]` number_not_in_source_row: p_value = 0.24 is not in the cited row “insecure” nor its SE row
- **warn** `estimates[E58]` number_not_in_source_row: p_value = 0.11 is not in the cited row “successful” nor its SE row
- **warn** `estimates[E59]` number_not_in_source_row: se = 0.06 is not in the cited row “hard work” nor its SE row
- **warn** `estimates[E60]` number_not_in_source_row: se = 0.06 is not in the cited row “insecure” nor its SE row
- **warn** `estimates[E61]` number_not_in_source_row: p_value = 0.004 is not in the cited row “mental demand” nor its SE row
- **warn** `estimates[E62]` number_not_in_source_row: p_value = 0.69 is not in the cited row “hurried” nor its SE row
- **warn** `estimates[E64]` number_not_in_source_row: p_value = 0.05 is not in the cited row “hard work” nor its SE row
- **warn** `estimates[E65]` number_not_in_source_row: se = 0.06 is not in the cited row “insecure” nor its SE row
- **warn** `estimates[E65]` number_not_in_source_row: p_value = 0.0006 is not in the cited row “insecure” nor its SE row
- **warn** `estimates[E66]` number_not_in_source_row: se = 0.07 is not in the cited row “mental demand” nor its SE row
- **warn** `estimates[E67]` number_not_in_source_row: se = 0.07 is not in the cited row “hurried” nor its SE row
- **warn** `estimates[est_1.2]` number_not_in_source_row: se = 0.06 is not in the cited row “insecure” nor its SE row
- **warn** `exhibits[Table C6].panels[0].header[5]` exhibit_column_unreferenced: column “Est” of Table C6 is never cited although the panel is in use
- **warn** `exhibits[Table C7].panels[0].rows[11]` exhibit_row_unreferenced: row “insecure” of Table C7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table C7].panels[0].rows[17]` exhibit_row_unreferenced: row “insecure” of Table C7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table C7].panels[0].rows[23]` exhibit_row_unreferenced: row “insecure” of Table C7 carries coefficients but no estimate cites it
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Eff_Suc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Eff_Hur
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Eff_Ins
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Effort
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Eff_HW
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Eff_MD
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Eff_Suc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Eff_Hur
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Eff_Ins
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Effort
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Rate
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Eff_HW
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Eff_MD
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Eff_Suc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Eff_Hur
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Eff_Ins
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Effort
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Rate
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Eff_HW
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_Eff_MD
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Eff_Suc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Eff_Hur
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Eff_Ins
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Effort
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Rate
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Eff_HW
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_Eff_MD
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_Eff_Suc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_Eff_Hur
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_Eff_Ins
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_Effort
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_Rate
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_Time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O_Eff_HW
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 18 of 18; outcomes 12 of 12
- estimands: 95 in both runs, 0 only here, 0 only in r2
- estimates: 91 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 6/8, arms 124/144
- design cells over 0 runs and the primary: 139 agree, 26 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.sample_size`: 1001 by 2 of 3 readings; also 1601 (1)
- `tasks[0].task_structure`: 'closed' by 2 of 3 readings; also other (1)
- `tasks[0].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[2].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[2].ai_role`: 'none' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[2].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[2].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[0].arms[3].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[4].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[5].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[5].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[0].arms[6].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[7].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[8].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].task_structure`: 'closed' by 2 of 3 readings; also other (1)
- `tasks[1].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[2].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[3].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[4].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[5].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[6].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[7].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[8].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[8].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
