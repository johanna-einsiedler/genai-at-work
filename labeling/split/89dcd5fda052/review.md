# Split extraction, a trial — The efficiency-gain illusion: People underestimate the rate of AI use and overestimate its benefits on simple tasks (89dcd5fda052)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 115,587 input and 86,093 output tokens, about $1.26. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Predicting time and effort for independent and assisted completions | Participants state their preference for independent vs AI completion, and predict time and mental effort for completing simple tasks independently and with assistance (from AI or another participant). | Prediction sample (N=600) | p. 13 ✓ “In the prediction sample (N= 600), participants were randomly assigned to one of two hypothetical conditions, making predictions for their own independent completions and for assisted” |
| T2 | Completing tasks with the option to use AI | Participants complete four tasks chosen from a set of 24 simple tasks, with the option to use an embedded AI chatbot for each task. | Study 1 sample (N=498) | p. 12 ✓ “each participant completed a total of four tasks, with the option to prompt an AI chatbot (GPT-4o) for assistance on each task” |
| T3 | Completing tasks with assigned independent or AI condition | Participants are randomly assigned to complete a mix of easy and difficult tasks either independently (without AI) or using an AI chatbot. | Study 2 Completion sample (N=1001) | p. 13 ✓ “participants were randomly assigned to complete tasks either independently or with AI assistance. For the AI assistance condition, we provided an embedded chat interface” |
| T4 | Exposure to completion modes and subsequent test trials | Participants complete two tasks in assigned conditions (AI or independent, easy or difficult, or a control survey) and then complete two test tasks where they choose whether to use AI. | Study 3 sample (N=592) | p. 4 ✓ “participants first either completed two tasks independently or using AI in an “exposure” phase, then we recorded whether participants chose to use AI for each of the two easy task variants” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | other | Prediction Sample (Stated Preference) | Hypothetical decision of whether to use AI | Prediction sample | 600 | p. 13 ✓ “In the prediction sample (N= 600)” | p. 5 ✓ “obtained from participants stating whether they would personally prefer to complete tasks independently versus with AI assistance” |
| C2 | T1, T3 | yes | other | Predicted Independent | Predicting time and effort for independent completion | Prediction sample | 600 | p. 13 ✓ “In the prediction sample (N= 600)” | p. 13 ✓ “making predictions for their own independent completions” |
| T1 | T1, T3 |  |  | Predicted AI | Predicting time and effort for completion with AI assistance | Prediction sample subset |  |  | p. 13 ✓ “and for assisted (AI or another participant) completions.” |
| T2 | T1 |  |  | Predicted Another Participant | Predicting time and effort for completion with assistance from another participant | Prediction sample subset |  |  | p. 13 ✓ “we used “another participant” (participants are told that this other participant is highly intelligent) as a baseline” |
| T3 | T2 |  |  | Study 1 Optional AI use | Option to use AI chatbot | Study 1 sample | 498 | p. 12 ✓ “Our sample size is N=498 in total.” | p. 12 ✓ “each participant completed a total of four tasks, with the option to prompt an AI chatbot” |
| C3 | T2 | yes | other | Study 1 Independent completions (observational) | Chose to complete the task independently | Study 1 participants who did not use AI on a task |  |  | p. 6 ✓ “for effort, people who completed tasks independently actually reported lower mental effort” |
| T4 | T2 |  |  | Study 1 AI assisted completions (observational) | Chose to use AI on the task | Study 1 participants who used AI on a task |  |  | p. 6 ✓ “than those who used AI” |
| C4 | T3 | yes | no_ai_concurrent | Study 2 Actual Independent | Assigned to complete tasks independently | Study 2 completion sample |  |  | p. 13 ✓ “In the independent completion condition, participants were not allowed to use any form of AI” |
| T5 | T3 |  |  | Study 2 Actual AI | Assigned to complete tasks with AI assistance | Study 2 completion sample |  |  | p. 13 ✓ “For the AI assistance condition, we provided an embedded chat interface with GPT-4o on the task page” |
| C5 | T4 | yes | no_ai_concurrent | Condition 5 (Control) | No tasks in the exposure phase | Study 3 sample |  |  | p. 14 ✓ “condition 5 — not completing any tasks and instead just answering the full version of the Big Five (control condition).” |
| T6 | T4 |  |  | Condition 1 (Difficult AI) | Completing two difficult tasks with AI in exposure phase | Study 3 sample |  |  | p. 14 ✓ “condition 1 — completing two difficult task variants using AI” |
| T7 | T4 |  |  | Condition 2 (Easy AI) | Completing two easy tasks with AI in exposure phase | Study 3 sample |  |  | p. 14 ✓ “condition 2 — completing two easy task variants using AI” |
| C6 | T4 | yes | no_ai_concurrent | Condition 3 (Difficult Independent) | Completing two difficult tasks independently in exposure phase | Study 3 sample |  |  | p. 14 ✓ “condition 3 — completing two difficult task variants independently” |
| C7 | T4 | yes | no_ai_concurrent | Condition 4 (Easy Independent) | Completing two easy tasks independently in exposure phase | Study 3 sample |  |  | p. 14 ✓ “condition 4 — completing two easy task variants independently” |
| T8 | T4 |  |  | Any AI Exposure | pooled over condition 1 and condition 2 (completed tasks with AI in exposure phase) | Study 3 sample |  |  | p. 10 ✓ “Participants who completed tasks with AI during the exposure phase chose AI assistance on 44.5% of subsequent tasks” |
| C8 | T4 | yes | no_ai_concurrent | Any Independent Exposure | pooled over condition 3 and condition 4 (completed tasks independently in exposure phase) | Study 3 sample |  |  | p. 10 ✓ “compared to 27.7% among participants who completed the exposure tasks independently” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Rate_AI | Rate of AI use | proportion | neutral | behaviour |  | adoption_usage | worker | whether participant chose to prompt the AI chatbot (actual) or stated preference | p. 12 ✓ “We consider a participant to use AI on a task if they enter at least one prompt.” |
| O_Time | Completion time | seconds | down | performance | duration | productivity_time | worker | hidden timer (actual) or self-reported prediction | p. 12 ✓ “We recorded the completion time with a hidden timer and asked participants to report the subjective mental effort using the NASA-TLX index” |
| O_Effort | Subjective mental effort (NASA-TLX average) | scale 1 to 7 | down | subjective |  | secondary_outcome | worker | self-report survey post-task or self-reported prediction pre-task | p. 19 ✓ “We report the average score across all 5 items, with item 3 reverse coded. Each item was on a 7-point scale” |
| O_ND_Mental | NASA-TLX item: mental demand | scale 1 to 7 | down | subjective |  | secondary_outcome | worker | self-report survey post-task or self-reported prediction pre-task | p. 19 ✓ “How mentally demanding was completing the task for you?” |
| O_ND_Hurried | NASA-TLX item: hurried | scale 1 to 7 | down | subjective |  | secondary_outcome | worker | self-report survey post-task or self-reported prediction pre-task | p. 19 ✓ “How hurried or rushed was the pace of the task for you?” |
| O_ND_Success | NASA-TLX item: successful | scale 1 to 7 | up | subjective |  | secondary_outcome | worker | self-report survey post-task or self-reported prediction pre-task | p. 19 ✓ “How successful were you in accomplishing what you were asked to do?” |
| O_ND_Hard | NASA-TLX item: hard work | scale 1 to 7 | down | subjective |  | secondary_outcome | worker | self-report survey post-task or self-reported prediction pre-task | p. 19 ✓ “How hard did you have to work to achieve your level of performance?” |
| O_ND_Insecure | NASA-TLX item: insecure | scale 1 to 7 | down | subjective |  | secondary_outcome | worker | self-report survey post-task or self-reported prediction pre-task | p. 19 ✓ “How insecure, discouraged, irritated, stressed, and annoyed were you?” |
| O_Belief_Faster | Belief in faster independent completion | scale 1 to 7 | down | subjective |  | secondary_outcome | worker | self-report survey | p. 14 ✓ “their time calibration (i.e. by answering how much they agree with the statement “It is faster to complete the task independently than using AI”)” |
| O_Belief_Effort | Belief that independent requires more effort | scale 1 to 7 | down | subjective |  | secondary_outcome | worker | self-report survey | p. 14 ✓ “their effort calibration (i.e. by answering how much they agree with the statement “It would require more mental effort to complete the task independently than using AI”)” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T2 | T3 vs C | O_Rate_AI | Overall |  | other |  | Fig. 2 | In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI | p. 5 ✓ “On average, participants reported that they would use AI in 33% of tasks, but the population-level rate of AI use is 47%” |
| E2 | T2 | T3 vs C | O_Rate_AI | Easy variants |  | other |  | Fig. 2 | In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Easy variants | p. 5 ✓ “This gap is larger for easy task variants (β= 0.69, p <0.001): participants predicted a 20% AI use but the actual rate of AI use was 38%” |
| E3 | T2 | T3 vs C | O_Rate_AI | Difficult variants |  | other |  | Fig. 2 | In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Difficult variants | p. 6 ✓ “On difficult task variants, the gap is smaller (46% predicted vs. 57% actual; β= 0.73, p <0.001)” |
| E4 | T2 | T3 vs C | O_Rate_AI | Information Seeking (C1) |  | other |  |  | In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Information Seeking (C1) | p. 20 ✓ “For all four categories, the actual rate of AI use is significantly greater than the stated rate of AI use: C1” |
| E5 | T2 | T3 vs C | O_Rate_AI | Information Processing (C2) |  | other |  |  | In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Information Processing (C2) | p. 20 ✓ “C2 (Information Processing; β= 0.51, p <0.05)” |
| E6 | T2 | T3 vs C | O_Rate_AI | Procedural Guidance and Execution (C3) |  | other |  |  | In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Procedural Guidance and Execution (C3) | p. 20 ✓ “C3 (Procedural Guidance and Execution; β= 1.53, p <0.01)” |
| E7 | T2 | T3 vs C | O_Rate_AI | Content Creation (C4) |  | other |  |  | In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Content Creation (C4) | p. 20 ✓ “and C4 (Content Creation; β= 0.63, p <0.01).” |
| E8 | T2 | T3 vs C | O_Rate_AI | Task C1Q1G1 |  | other |  | Table B4, Fig. B2 | In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Task C1Q1G1 | p. 21 ✓ “The predicted vs. actual rates of AI use on each of the 12 tasks within each difficulty level.” |
| E9 | T2 | T3 vs C | O_Rate_AI | Task C1Q2G1 |  | other |  | Table B4, Fig. B2 | In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Task C1Q2G1 | p. 21 ✓ “The predicted vs. actual rates of AI use on each of the 12 tasks within each difficulty level.” |
| E10 | T2 | T4 vs C3 | O_Time | Overall |  | association |  |  | In Task2, T_S1_AI versus C_S1_Ind on O_Time | p. 6 ✓ “for time, there is no significant difference (β=−5.6, p= 0.10); for effort, people who completed tasks independently actually reported lower mental effort” |
| E11 | T2 | T4 vs C3 | O_Effort | Overall |  | association |  |  | In Task2, T_S1_AI versus C_S1_Ind on O_Effort | p. 6 ✓ “people who completed tasks independently actually reported lower mental effort (1.99 for independent vs. 2.11 for AI-assisted on a 7-point scale) than those who used AI” |
| E12 | T1 | T1 vs C2 | O_Time | Overall |  | other |  | Fig. 3 | In Task1, T_Pred_AI versus C_Pred_Ind on O_Time | p. 6 ✓ “participants predicted AI assistance to reduce completion time by 58%, from 97.1 seconds to 41.4 seconds” |
| E13 | T1 | T1 vs C2 | O_Effort | Overall |  | other |  | Fig. 3 | In Task1, T_Pred_AI versus C_Pred_Ind on O_Effort | p. 6 ✓ “Similarly, they predicted AI assistance to reduce mental effort by 35%, from 2.61 to 1.71 on the 7-point NASA-TLX scale” |
| E14 | T1 | T1 vs C2 | O_Time | Lower Need for Cognition |  | interaction |  |  | In Task1, T_Pred_AI versus C_Pred_Ind on O_Time, for Lower Need for Cognition | p. 8 ✓ “we found that NFC positively predicts ˆtH(τ) − ˆtA(τ), the difference between the predicted time for independent vs. AI-assisted completions” |
| E15 | T1 | T2 vs C2 | O_Time | Overall |  | other |  |  | In Task1, T_Pred_Human versus C_Pred_Ind on O_Time | p. 6 ✓ “even though participants predicted assistance from another participant to reduce time (from 94 seconds to 83.2 seconds; p <0.001)” |
| E16 | T1 | T2 vs C2 | O_Effort | Overall |  | other |  |  | In Task1, T_Pred_Human versus C_Pred_Ind on O_Effort | p. 6 ✓ “Similarly, participants predicted an effort reduction of 0.12 points when assistance comes from” |
| E17 | T1 | T1 vs T2 | O_Time | Overall |  | other |  |  | In Task1, T_Pred_AI versus T_Pred_Human on O_Time | p. 6 ✓ “the difference is significantly smaller in magnitude than the predicted difference when the assistance source is AI (β=−44.9, p <0.001)” |
| E18 | T1 | T1 vs T2 | O_Effort | Overall |  | other |  |  | In Task1, T_Pred_AI versus T_Pred_Human on O_Effort | p. 7 ✓ “the magnitude is significantly smaller than what people predicted for AI assistance (β=−0.78, p <0.001)” |
| E19 | T3 | T5 vs T1 | O_Time | Overall |  | other |  | Fig. 3 | In Task3, T_S2_AI versus T_Pred_AI on O_Time | p. 7 ✓ “For the AI condition, we identify a speedup illusion where the actual time (86.2 seconds) is significantly greater than the predicted one (43.3 seconds)” |
| E20 | T3 | T5 vs T1 | O_Effort | Overall |  | other |  | Fig. 3 | In Task3, T_S2_AI versus T_Pred_AI on O_Effort | p. 8 ✓ “while participants accurately estimated the amount of effort EA required to complete a task with AI assistance (predicted: 1.76 vs. actual: 1.74; β=−0.02, p= 0.63)” |
| E21 | T3 | C4 vs C2 | O_Time | Overall |  | other |  | Fig. 3 | In Task3, C_S2_Ind versus C_Pred_Ind on O_Time | p. 7 ✓ “with no significant difference between the predicted vs. actual time (99 seconds vs. 93.7 seconds)” |
| E22 | T3 | C4 vs C2 | O_Effort | Overall |  | other |  | Fig. 3 | In Task3, C_S2_Ind versus C_Pred_Ind on O_Effort | p. 7 ✓ “while participants overestimated the effort required (2.66 predicted vs. 2.36 actual)” |
| E23 | T3 | T5 vs C4 | O_Time | Overall |  | ai_vs_no_ai |  |  | In Task3, T_S2_AI versus C_S2_Ind on O_Time | p. 9 ✓ “Across all tasks, AI assistance did not significantly reduce completion time overall (β= 6.17, p= 0.07).” |
| E24 | T3 | T5 vs C4 | O_Effort | Overall |  | ai_vs_no_ai |  |  | In Task3, T_S2_AI versus C_S2_Ind on O_Effort | p. 24 ✓ “the NASA-TLX average (higher means more effortful) lowers from 2.35 to 1.76, by 0.59 points (p <0.001) across all tasks” |
| E25 | T3 | T5 vs T1 | O_Time | Information Seeking (C1) |  | other |  | Table C5 | In Task3, T_S2_AI versus T_Pred_AI on O_Time, for Information Seeking (C1) | p. 25 ✓ “Difference between the actual vs. predicted time for the AI-assisted condition across task categories and difficulty levels.” |
| E26 | T3 | T5 vs T1 | O_Time | Easy variants |  | other |  | Table C5 | In Task3, T_S2_AI versus T_Pred_AI on O_Time, for Easy variants | p. 25 ✓ “Difference between the actual vs. predicted time for the AI-assisted condition across task categories and difficulty levels.” |
| E27 | T4 | T8 vs C8 | O_Rate_AI | Overall |  | ai_vs_no_ai |  | Fig. 4 | In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Rate_AI | p. 10 ✓ “Participants who completed tasks with AI during the exposure phase chose AI assistance on 44.5% of subsequent tasks, compared to 27.7% among participants who completed the exposure tasks independently” |
| E28 | T4 | T8 vs C8 | O_Belief_Faster | Overall |  | ai_vs_no_ai |  | Fig. 4 | In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Belief_Faster | p. 10 ✓ “those who had previously completed tasks with AI reported lower agreement with the statement “It was faster to complete the tasks independently than using AI”.” |
| E29 | T4 | T8 vs C8 | O_Rate_AI | Overall | First test trial | ai_vs_no_ai |  | Fig. D6 | In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Rate_AI, at First test trial | p. 33 ✓ “whether only looking at AI use on the first task in the test phase (β= 0.42, p <0.001)” |
| E30 | T4 | T8 vs C8 | O_Rate_AI | Overall | Second test trial | ai_vs_no_ai |  | Fig. D6 | In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Rate_AI, at Second test trial | p. 33 ✓ “or the second task (β= 0.38, p <0.001), the likelihood of AI use is greater” |
| E31 | T4 | T6 vs C5 | O_Rate_AI | Overall |  | ai_vs_no_ai |  | Table D9, Fig. D5 | In Task4, T_S3_Diff_AI versus C_S3_Ctrl on O_Rate_AI | p. 31 ✓ “Pairwise contrasts between conditions for the mixed-effects logistic regression model.” |
| E32 | T4 | T7 vs C5 | O_Rate_AI | Overall |  | ai_vs_no_ai |  | Table D9, Fig. D5 | In Task4, T_S3_Easy_AI versus C_S3_Ctrl on O_Rate_AI | p. 31 ✓ “condition5−condition2; -1.33; 0.30; 4.37; 0.0001” |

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

### E1 — In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | Raw difference between actual and predicted rates |  | 33.0 |  |  | 47.0 |  |  | 14 percentage points | 14.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 5 ✓ “Specifically, the overall rate of actual AI use is 47%, which is 14 percentage points greater than the predicted rate (33%).” |  |
| E1_2 | supporting | text | Mixed-effects logistic regression |  | 33.0 |  |  | 47.0 |  |  | 1.07 | 1.07 | regression_coefficient | logit_or_probit |  |  |  | <0.001 |  |  | p. 5 ✓ “On average, participants reported that they would use AI in 33% of tasks, but the population-level rate of AI use is 47% (β= 1.07, p <0.001).” |  |

*Why E1_1 is the main estimate:* Authors state this raw difference explicitly as the lead result.

### E2 — In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Easy variants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | Raw difference between rates, authors print as percent |  | 20.0 |  |  | 38.0 |  |  | 18% | 18.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 5 ✓ “The difference is larger on easy task variants, where there is an 18% difference between the 20% predicted rate and the 38% actual rate of AI use.” |  |
| E2_2 | supporting | text | Mixed-effects logistic regression |  | 20.0 |  |  | 38.0 |  |  | 1.42 | 1.42 | regression_coefficient | logit_or_probit |  |  |  | <0.001 |  |  | p. 5 ✓ “participants predicted a 20% AI use but the actual rate of AI use was 38% (β= 1.42, p <0.001)” |  |

*Why E2_1 is the main estimate:* Authors state this raw difference explicitly as the lead result for the subgroup.

### E3 — In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Difficult variants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | Mixed-effects logistic regression |  | 46.0 |  |  | 57.0 |  |  | 0.73 | 0.73 | regression_coefficient | logit_or_probit |  |  |  | <0.001 |  |  | p. 6 ✓ “On difficult task variants, the gap is smaller (46% predicted vs. 57% actual; β= 0.73, p <0.001)” |  |

*Why E3_1 is the main estimate:* Main effect reported in text.

### E4 — In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Information Seeking (C1)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | Mixed-effects logistic regression |  |  |  |  |  |  |  | 2.01 | 2.01 | regression_coefficient | logit_or_probit |  |  |  | <0.001 |  |  | p. 20 ✓ “C1 (Information Seeking; β= 2.01, p <0.001)” |  |

*Why E4_1 is the main estimate:* Only estimate

### E5 — In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Information Processing (C2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | text | Mixed-effects logistic regression |  |  |  |  |  |  |  | 0.51 | 0.51 | regression_coefficient | logit_or_probit |  |  |  | <0.05 |  |  | p. 20 ✓ “C2 (Information Processing; β= 0.51, p <0.05)” |  |

*Why E5_1 is the main estimate:* Only estimate

### E6 — In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Procedural Guidance and Execution (C3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | text | Mixed-effects logistic regression |  |  |  |  |  |  |  | 1.53 | 1.53 | regression_coefficient | logit_or_probit |  |  |  | <0.01 |  |  | p. 20 ✓ “C3 (Procedural Guidance and Execution; β= 1.53, p <0.01)” |  |

*Why E6_1 is the main estimate:* Only estimate

### E7 — In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Content Creation (C4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | Mixed-effects logistic regression |  |  |  |  |  |  |  | 0.63 | 0.63 | regression_coefficient | logit_or_probit |  |  |  | <0.01 |  |  | p. 20 ✓ “C4 (Content Creation; β= 0.63, p <0.01)” |  |

*Why E7_1 is the main estimate:* Only estimate

### E8 — In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Task C1Q1G1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table B4, panel Easy Tasks, col Estimate, row C1Q1G1 | Mixed-effects logistic regression |  |  |  |  |  |  |  | 0.35 | 0.35 | regression_coefficient | logit_or_probit | 0.07 |  |  | < .0001 | 4.60 |  | p. 22 ✓ “C1Q1G1 \| 0.35 \| 0.07 \| 4.60 \| < .0001” |  |

*Why E8_1 is the main estimate:* Table B4 provides the main estimate

### E9 — In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Task C1Q2G1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table B4, panel Easy Tasks, col Estimate, row C1Q2G1 | Mixed-effects logistic regression |  |  |  |  |  |  |  | 0.26 | 0.26 | regression_coefficient | logit_or_probit | 0.07 |  | 0.0005 |  | 3.46 |  | p. 22 ✓ “C1Q2G1 \| 0.26 \| 0.07 \| 3.46 \| 0.0005” |  |

*Why E9_1 is the main estimate:* Table B4 provides the main estimate

### E10 — In Task2, T_S1_AI versus C_S1_Ind on O_Time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | text | Mixed-effects linear regression |  |  |  |  |  |  |  | -5.6 | -5.6 | regression_coefficient | outcome_units |  |  | 0.1 |  |  |  | p. 6 ✓ “for time, there is no significant difference (β=−5.6, p= 0.10)” |  |

*Why E10_1 is the main estimate:* Only estimate

### E11 — In Task2, T_S1_AI versus C_S1_Ind on O_Effort

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | text | Mixed-effects linear regression with effect coding |  | 1.99 |  |  | 2.11 |  |  | -0.12 | -0.12 | regression_coefficient | outcome_units |  |  |  | <0.01 |  |  | p. 6 ✓ “for effort, people who completed tasks independently actually reported lower mental effort (1.99 for independent vs. 2.11 for AI-assisted on a 7-point scale) than those who used AI (β=−0.12, p <0.01).” |  |

*Why E11_1 is the main estimate:* Only estimate

### E12 — In Task1, T_Pred_AI versus C_Pred_Ind on O_Time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | text | Percent change |  | 97.1 |  |  | 41.4 |  |  | 58% | -58.0 | percent_change | percent |  |  |  | <0.001 |  |  | p. 6 ✓ “On average, participants predicted AI assistance to reduce completion time by 58%, from 97.1 seconds to 41.4 seconds (p <0.001).” |  |
| E12_2 | supporting | text | Mean difference |  | 99.0 |  |  | 43.3 |  |  | 55.7 seconds | -55.7 | mean_difference | outcome_units |  |  |  |  |  |  | p. 8 ✓ “Specifically, participants expected AI to save more time (55.7 seconds) ... predicted time with AI (43.3 seconds) ... predicted (99 seconds)” |  |

*Why E12_1 is the main estimate:* Authors lead with the percent reduction in text.

### E13 — In Task1, T_Pred_AI versus C_Pred_Ind on O_Effort

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | text | Percent change |  | 2.61 |  |  | 1.71 |  |  | 35% | -35.0 | percent_change | percent |  |  |  | <0.001 |  |  | p. 6 ✓ “Similarly, they predicted AI assistance to reduce mental effort by 35%, from 2.61 to 1.71 on the 7-point NASA-TLX scale (p <0.001)” |  |
| E13_2 | supporting | text | Mean difference |  | 2.66 |  |  | 1.76 |  |  | 0.90 | -0.9 | mean_difference | outcome_units |  |  |  |  |  |  | p. 8 ✓ “average predicted reduction of 0.90” |  |

*Why E13_1 is the main estimate:* Authors lead with percent reduction.

### E14 — In Task1, T_Pred_AI versus C_Pred_Ind on O_Time, for Lower Need for Cognition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | text | Interaction coefficient |  |  |  |  |  |  |  | -5.41 | -5.41 | interaction | outcome_units |  |  |  | <0.05 |  |  | p. 26 ✓ “participants who are more averse to thinking (scoring lower on NFC) predicted a greater difference between the two predicted times (β=−5.41, p <0.05).” |  |

*Why E14_1 is the main estimate:* Only estimate

### E15 — In Task1, T_Pred_Human versus C_Pred_Ind on O_Time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | text | Mean difference |  | 94.0 |  |  | 83.2 |  |  |  |  | mean_difference | outcome_units |  |  |  | <0.001 |  |  | p. 6 ✓ “predicted assistance from another participant to reduce time (from 94 seconds to 83.2 seconds; p <0.001)” |  |

*Why E15_1 is the main estimate:* Only estimate

### E16 — In Task1, T_Pred_Human versus C_Pred_Ind on O_Effort

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | text | Mean difference |  |  |  |  |  |  |  | 0.12 | -0.12 | mean_difference | outcome_units |  |  |  | <0.05 |  |  | p. 6 ✓ “predicted an effort reduction of 0.12 points when assistance comes from” |  |

*Why E16_1 is the main estimate:* Only estimate

### E17 — In Task1, T_Pred_AI versus T_Pred_Human on O_Time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | text | Difference-in-differences |  |  |  |  |  |  |  | -44.9 | -44.9 | difference_in_differences | outcome_units |  |  |  | <0.001 |  |  | p. 6 ✓ “difference is significantly smaller in magnitude than the predicted difference when the assistance source is AI (β=−44.9, p <0.001)” |  |

*Why E17_1 is the main estimate:* Only estimate

### E18 — In Task1, T_Pred_AI versus T_Pred_Human on O_Effort

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | text | Difference-in-differences |  |  |  |  |  |  |  | -0.78 | -0.78 | difference_in_differences | outcome_units |  |  |  | <0.001 |  |  | p. 7 ✓ “magnitude is significantly smaller than what people predicted for AI assistance (β=−0.78, p <0.001)” |  |

*Why E18_1 is the main estimate:* Only estimate

### E19 — In Task3, T_S2_AI versus T_Pred_AI on O_Time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | text | Mixed-effects linear regression |  | 43.3 |  |  | 86.2 |  |  | 42.9 | 42.9 | regression_coefficient | outcome_units |  |  |  | <0.001 |  |  | p. 8 ✓ “actual completion time with AI (86.2 seconds) is nearly double the predicted time with AI (43.3 seconds) (β= 42.9, p <0.001)” |  |

*Why E19_1 is the main estimate:* Only estimate

### E20 — In Task3, T_S2_AI versus T_Pred_AI on O_Effort

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | text | Mixed-effects linear regression |  | 1.76 |  |  | 1.74 |  |  | -0.02 | -0.02 | regression_coefficient | outcome_units |  |  | 0.63 |  |  |  | p. 8 ✓ “accurately estimated the amount of effort EA required to complete a task with AI assistance (predicted: 1.76 vs. actual: 1.74; β=−0.02, p= 0.63)” |  |

*Why E20_1 is the main estimate:* Only estimate

### E21 — In Task3, C_S2_Ind versus C_Pred_Ind on O_Time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | text | Mixed-effects linear regression |  | 99.0 |  |  | 93.7 |  |  | -5.38 | -5.38 | regression_coefficient | outcome_units |  |  | 0.08 |  |  |  | p. 8 ✓ “no significant difference between the predicted (99 seconds) and actual (93.7 seconds) completion times in the independent completion condition (β=−5.38, p= 0.08)” |  |

*Why E21_1 is the main estimate:* Only estimate

### E22 — In Task3, C_S2_Ind versus C_Pred_Ind on O_Effort

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | text | Mixed-effects linear regression |  | 2.66 |  |  | 2.36 |  |  | -0.30 | -0.3 | regression_coefficient | outcome_units |  |  |  | <0.001 |  |  | p. 8 ✓ “overestimated EH, the amount of effort required for them to complete the task independently (predicted: 2.66 vs. actual: 2.36; β=−0.30, p <0.001)” |  |

*Why E22_1 is the main estimate:* Only estimate

### E23 — In Task3, T_S2_AI versus C_S2_Ind on O_Time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | text | Mixed-effects linear regression |  |  |  |  |  |  |  | 6.17 | 6.17 | regression_coefficient | outcome_units |  |  | 0.07 |  |  |  | p. 9 ✓ “Across all tasks, AI assistance did not significantly reduce completion time overall (β= 6.17, p= 0.07).” |  |

*Why E23_1 is the main estimate:* Only estimate

### E24 — In Task3, T_S2_AI versus C_S2_Ind on O_Effort

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | text | Mean difference |  | 2.35 |  |  | 1.76 |  |  | 0.59 | -0.59 | mean_difference | outcome_units |  |  |  | <0.001 |  |  | p. 24 ✓ “Overall, the NASA-TLX average (higher means more effortful) lowers from 2.35 to 1.76, by 0.59 points (p <0.001) across all tasks.” |  |

*Why E24_1 is the main estimate:* Only estimate

### E25 — In Task3, T_S2_AI versus T_Pred_AI on O_Time, for Information Seeking (C1)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table C5, col Estimate, row C1 | Mean difference between actual and predicted time |  |  |  |  |  |  |  | 38.9 | 38.9 | mean_difference | outcome_units | 4.3 |  |  | < .0001 | 9.05 |  | p. 25 ✓ “C1 \| 38.9 \| 4.30 \| 9.05 \| < .0001” |  |

*Why E25_1 is the main estimate:* Table C5 contains main estimates

### E26 — In Task3, T_S2_AI versus T_Pred_AI on O_Time, for Easy variants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table C5, col Estimate, row Easy | Mean difference between actual and predicted time |  |  |  |  |  |  |  | 39.4 | 39.4 | mean_difference | outcome_units | 3.66 |  |  | < .0001 | 10.75 |  | p. 25 ✓ “Easy \| 39.4 \| 3.66 \| 10.75 \| < .0001” |  |

*Why E26_1 is the main estimate:* Table C5 contains main estimates

### E27 — In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Rate_AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | text | Mixed-effects logistic regression |  | 27.7 |  |  | 44.5 |  |  | 0.54 | 0.54 | regression_coefficient | logit_or_probit |  |  |  | <0.001 |  |  | p. 10 ✓ “Participants who completed tasks with AI during the exposure phase chose AI assistance on 44.5% of subsequent tasks, compared to 27.7% among participants who completed the exposure tasks independently (β= 0.54, p <0.001).” |  |

*Why E27_1 is the main estimate:* Lead effect in text.

### E28 — In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Belief_Faster

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | text | Mixed-effects linear regression |  |  |  |  |  |  |  | -0.34 | -0.34 | regression_coefficient | outcome_units |  |  |  | <0.001 |  |  | p. 10 ✓ “We reverse coded the value to operationalize the speedup illusion (β=−0.34, p <0.001; Fig. 4).” |  |

*Why E28_1 is the main estimate:* Lead effect in text.

### E29 — In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Rate_AI, at First test trial

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | text | Mixed-effects logistic regression |  |  |  |  |  |  |  | 0.42 | 0.42 | regression_coefficient | logit_or_probit |  |  |  | <0.001 |  |  | p. 33 ✓ “whether only looking at AI use on the first task in the test phase (β= 0.42, p <0.001)” |  |

*Why E29_1 is the main estimate:* Only estimate

### E30 — In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Rate_AI, at Second test trial

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | text | Mixed-effects logistic regression |  |  |  |  |  |  |  | 0.38 | 0.38 | regression_coefficient | logit_or_probit |  |  |  | <0.001 |  |  | p. 33 ✓ “or the second task (β= 0.38, p <0.001)” |  |

*Why E30_1 is the main estimate:* Only estimate

### E31 — In Task4, T_S3_Diff_AI versus C_S3_Ctrl on O_Rate_AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table D9, col Estimate, row condition5−condition1 | Mixed-effects logistic regression contrast |  |  |  |  |  |  |  | 0.87 | 0.87 | regression_coefficient | logit_or_probit | 0.3 |  | 0.04 |  | 2.91 |  | p. 31 ✓ “condition5−condition1 \| 0.87 \| 0.30 \| 2.91 \| 0.04” |  |

*Why E31_1 is the main estimate:* Table D9 provides main estimates

### E32 — In Task4, T_S3_Easy_AI versus C_S3_Ctrl on O_Rate_AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table D9, col Estimate, row condition5−condition2 | Mixed-effects logistic regression contrast |  |  |  |  |  |  |  | -1.33 | -1.33 | regression_coefficient | logit_or_probit | 0.3 |  | 0.0001 |  | 4.37 |  | p. 31 ✓ “condition5−condition2 \| -1.33 \| 0.30 \| 4.37 \| 0.0001” |  |

*Why E32_1 is the main estimate:* Table D9 provides main estimates

### Effect estimates in the exhibits that belong to no estimand

- Table B4, row C1Q3G1: T_S1_Sample vs C_Pred_Sample on O_Rate_AI for subgroup Task C1Q3G1
- Table C5, row C2: Difference between actual vs predicted time for AI-assisted for subgroup C2
- Table C6, row C1, column AI: NASA-TLX diff Actual vs Predicted AI for C1
- Table C7, row mental demand, panel Predicted Independent vs. Predicted AI: T_Pred_AI vs C_Pred_Ind for mental demand
- Table D9, row condition1-condition2: T_S3_Diff_AI vs T_S3_Easy_AI for O_Rate_AI

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 13 ✓) |
| identification_strategy | "random_assignment" (p. 13 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["experimental_data"] (p. 13 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1001 (p. 13 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 13 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper includes three studies. Study 2's completion sample is used as the main randomized sample size (N=1001) for the core experimental contrast of AI vs independent." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Predicting time and effort for independent and assisted completions" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | null |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants did not complete the actual tasks, they only provided predictions." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Prediction Sample (Stated Preference)" |
| is_baseline | true |
| control_type | "other" (p. 5 ✓) |
| sample_population | "Prediction sample" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["US"] (p. 13 ✓) |
| n_arm | 600 (p. 13 ✓) |
| arm_description | "Hypothetical decision of whether to use AI" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Predicted Independent" |
| is_baseline | true |
| control_type | "other" (p. 13 ✓) |
| sample_population | "Prediction sample" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["US"] (p. 13 ✓) |
| n_arm | 600 (p. 13 ✓) |
| arm_description | "Predicting time and effort for independent completion" (p. 13 ✓) |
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
| arm_label | "Predicted AI" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Prediction sample subset" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["US"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Predicting time and effort for completion with AI assistance" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 13 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Predicted Another Participant" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Prediction sample subset" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["US"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Predicting time and effort for completion with assistance from another participant" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Completing tasks with the option to use AI" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Participants chose whether or not to use the available AI chatbot on each task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Prediction Sample (Stated Preference)" |
| is_baseline | true |
| control_type | "other" (p. 5 ✓) |
| sample_population | "Prediction sample" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["US"] (p. 13 ✓) |
| n_arm | 600 (p. 13 ✓) |
| arm_description | "Hypothetical decision of whether to use AI" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Study 1 Optional AI use" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "Study 1 sample" (p. 12 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["US"] (p. 12 ✓) |
| n_arm | 498 (p. 12 ✓) |
| arm_description | "Option to use AI chatbot" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Study 1 Independent completions (observational)" |
| is_baseline | true |
| control_type | "other" (p. 6 ✓) |
| sample_population | "Study 1 participants who did not use AI on a task" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["US"] (p. 12 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Chose to complete the task independently" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Study 1 AI assisted completions (observational)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Study 1 participants who used AI on a task" (p. 20 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["US"] (p. 12 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Chose to use AI on the task" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "observed_usage" (p. 20 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Completing tasks with assigned independent or AI condition" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 13 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 13 ✓) |
| task_notes | "Study 2 tasks assigned randomly to AI or independent modes." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Predicted Independent" |
| is_baseline | true |
| control_type | "other" (p. 13 ✓) |
| sample_population | "Prediction sample" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["US"] (p. 13 ✓) |
| n_arm | 600 (p. 13 ✓) |
| arm_description | "Predicting time and effort for independent completion" (p. 13 ✓) |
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
| arm_label | "Predicted AI" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Prediction sample subset" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["US"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Predicting time and effort for completion with AI assistance" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 13 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Study 2 Actual Independent" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "Study 2 completion sample" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["US"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Assigned to complete tasks independently" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Study 2 Actual AI" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Study 2 completion sample" (p. 13 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["US"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Assigned to complete tasks with AI assistance" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 13 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| ai_use_required | "required" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Exposure to completion modes and subsequent test trials" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 14 ✓) |
| task_structure | "open_ended" (p. 14 ✓) |
| task_embodiment | "remote" (p. 14 ✓) |
| task_notes | "Measures AI adoption in test trials after different assigned exposure modes." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Condition 5 (Control)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "Study 3 sample" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["US"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "No tasks in the exposure phase" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Condition 1 (Difficult AI)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "Study 3 sample" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["US"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Completing two difficult tasks with AI in exposure phase" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Condition 2 (Easy AI)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "Study 3 sample" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["US"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Completing two easy tasks with AI in exposure phase" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Condition 3 (Difficult Independent)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "Study 3 sample" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["US"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Completing two difficult tasks independently in exposure phase" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Condition 4 (Easy Independent)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "Study 3 sample" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["US"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Completing two easy tasks independently in exposure phase" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Any AI Exposure" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "Study 3 sample" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["US"] (p. 14 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "pooled over condition 1 and condition 2 (completed tasks with AI in exposure phase)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Any Independent Exposure" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "Study 3 sample" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["US"] (p. 14 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "pooled over condition 3 and condition 4 (completed tasks independently in exposure phase)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

4 task(s), 19 arm(s), 65 result row(s) (29 reference-arm rows, 61 marked main). Quotes found: 331/331.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | Completion time | Overall |  | reference | ✓ |  | 97.1 |  |  |  |  | text |
| T1 | T1 | C2 | Completion time | Overall |  | main | ✓ |  | 41.4 |  | 58% |  | <0.001 | text |
| T1 | T1 | C2 | Completion time | Overall |  | supporting |  |  | 43.3 |  | 55.7 seconds |  |  | text |
| T1 | C2 |  | Subjective mental effort (NASA-TLX average) | Overall |  | reference | ✓ |  | 2.61 |  |  |  |  | text |
| T1 | T1 | C2 | Subjective mental effort (NASA-TLX average) | Overall |  | main | ✓ |  | 1.71 |  | 35% |  | <0.001 | text |
| T1 | T1 | C2 | Subjective mental effort (NASA-TLX average) | Overall |  | supporting |  |  | 1.76 |  | 0.90 |  |  | text |
| T1 | C2 |  | Completion time | Lower Need for Cognition |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Completion time | Lower Need for Cognition |  | main | ✓ |  |  |  | -5.41 |  | <0.05 | text |
| T1 | T2 | C2 | Completion time | Overall |  | main | ✓ |  | 83.2 |  |  |  | <0.001 | text |
| T1 | T2 | C2 | Subjective mental effort (NASA-TLX average) | Overall |  | main | ✓ |  |  |  | 0.12 |  | <0.05 | text |
| T1 | T2 |  | Completion time | Overall |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | T2 | Completion time | Overall |  | main | ✓ |  |  |  | -44.9 |  | <0.001 | text |
| T1 | T2 |  | Subjective mental effort (NASA-TLX average) | Overall |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | T2 | Subjective mental effort (NASA-TLX average) | Overall |  | main | ✓ |  |  |  | -0.78 |  | <0.001 | text |
| T2 | C |  | Rate of AI use | Overall |  | reference | ✓ |  | 33.0 |  |  |  |  | text |
| T2 | T3 | C | Rate of AI use | Overall |  | main | ✓ |  | 47.0 |  | 14 percentage points |  |  | text |
| T2 | T3 | C | Rate of AI use | Overall |  | supporting |  |  | 47.0 |  | 1.07 |  | <0.001 | text |
| T2 | C |  | Rate of AI use | Easy variants |  | reference | ✓ |  | 20.0 |  |  |  |  | text |
| T2 | T3 | C | Rate of AI use | Easy variants |  | main | ✓ |  | 38.0 |  | 18% |  |  | text |
| T2 | T3 | C | Rate of AI use | Easy variants |  | supporting |  |  | 38.0 |  | 1.42 |  | <0.001 | text |
| T2 | C |  | Rate of AI use | Difficult variants |  | reference | ✓ |  | 46.0 |  |  |  |  | text |
| T2 | T3 | C | Rate of AI use | Difficult variants |  | main | ✓ |  | 57.0 |  | 0.73 |  | <0.001 | text |
| T2 | C |  | Rate of AI use | Information Seeking (C1) |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C | Rate of AI use | Information Seeking (C1) |  | main | ✓ |  |  |  | 2.01 |  | <0.001 | text |
| T2 | C |  | Rate of AI use | Information Processing (C2) |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C | Rate of AI use | Information Processing (C2) |  | main | ✓ |  |  |  | 0.51 |  | <0.05 | text |
| T2 | C |  | Rate of AI use | Procedural Guidance and Execution (C3) |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C | Rate of AI use | Procedural Guidance and Execution (C3) |  | main | ✓ |  |  |  | 1.53 |  | <0.01 | text |
| T2 | C |  | Rate of AI use | Content Creation (C4) |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C | Rate of AI use | Content Creation (C4) |  | main | ✓ |  |  |  | 0.63 |  | <0.01 | text |
| T2 | C |  | Rate of AI use | Task C1Q1G1 |  | reference | ✓ |  |  |  |  |  |  | Table B4, panel Easy Tasks, col Estimate, row C1Q1G1 |
| T2 | T3 | C | Rate of AI use | Task C1Q1G1 |  | main | ✓ |  |  |  | 0.35 | 0.07 | < .0001 | Table B4, panel Easy Tasks, col Estimate, row C1Q1G1 |
| T2 | C |  | Rate of AI use | Task C1Q2G1 |  | reference | ✓ |  |  |  |  |  |  | Table B4, panel Easy Tasks, col Estimate, row C1Q2G1 |
| T2 | T3 | C | Rate of AI use | Task C1Q2G1 |  | main | ✓ |  |  |  | 0.26 | 0.07 | 0.0005 | Table B4, panel Easy Tasks, col Estimate, row C1Q2G1 |
| T2 | C3 |  | Completion time | Overall |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T4 | C3 | Completion time | Overall |  | main | ✓ |  |  |  | -5.6 |  | 0.1 | text |
| T2 | C3 |  | Subjective mental effort (NASA-TLX average) | Overall |  | reference | ✓ |  | 1.99 |  |  |  |  | text |
| T2 | T4 | C3 | Subjective mental effort (NASA-TLX average) | Overall |  | main | ✓ |  | 2.11 |  | -0.12 |  | <0.01 | text |
| T3 | T1 |  | Completion time | Overall |  | reference | ✓ |  | 43.3 |  |  |  |  | text |
| T3 | T5 | T1 | Completion time | Overall |  | main | ✓ |  | 86.2 |  | 42.9 |  | <0.001 | text |
| T3 | T1 |  | Subjective mental effort (NASA-TLX average) | Overall |  | reference | ✓ |  | 1.76 |  |  |  |  | text |
| T3 | T5 | T1 | Subjective mental effort (NASA-TLX average) | Overall |  | main | ✓ |  | 1.74 |  | -0.02 |  | 0.63 | text |
| T3 | C2 |  | Completion time | Overall |  | reference | ✓ |  | 99.0 |  |  |  |  | text |
| T3 | C4 | C2 | Completion time | Overall |  | main | ✓ |  | 93.7 |  | -5.38 |  | 0.08 | text |
| T3 | C2 |  | Subjective mental effort (NASA-TLX average) | Overall |  | reference | ✓ |  | 2.66 |  |  |  |  | text |
| T3 | C4 | C2 | Subjective mental effort (NASA-TLX average) | Overall |  | main | ✓ |  | 2.36 |  | -0.30 |  | <0.001 | text |
| T3 | C4 |  | Completion time | Overall |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T5 | C4 | Completion time | Overall |  | main | ✓ |  |  |  | 6.17 |  | 0.07 | text |
| T3 | C4 |  | Subjective mental effort (NASA-TLX average) | Overall |  | reference | ✓ |  | 2.35 |  |  |  |  | text |
| T3 | T5 | C4 | Subjective mental effort (NASA-TLX average) | Overall |  | main | ✓ |  | 1.76 |  | 0.59 |  | <0.001 | text |
| T3 | T1 |  | Completion time | Information Seeking (C1) |  | reference | ✓ |  |  |  |  |  |  | Table C5, col Estimate, row C1 |
| T3 | T5 | T1 | Completion time | Information Seeking (C1) |  | main | ✓ |  |  |  | 38.9 | 4.3 | < .0001 | Table C5, col Estimate, row C1 |
| T3 | T1 |  | Completion time | Easy variants |  | reference | ✓ |  |  |  |  |  |  | Table C5, col Estimate, row Easy |
| T3 | T5 | T1 | Completion time | Easy variants |  | main | ✓ |  |  |  | 39.4 | 3.66 | < .0001 | Table C5, col Estimate, row Easy |
| T4 | C8 |  | Rate of AI use | Overall |  | reference | ✓ |  | 27.7 |  |  |  |  | text |
| T4 | T8 | C8 | Rate of AI use | Overall |  | main | ✓ |  | 44.5 |  | 0.54 |  | <0.001 | text |
| T4 | C8 |  | Belief in faster independent completion | Overall |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T8 | C8 | Belief in faster independent completion | Overall |  | main | ✓ |  |  |  | -0.34 |  | <0.001 | text |
| T4 | C8 |  | Rate of AI use | Overall | First test trial | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T8 | C8 | Rate of AI use | Overall | First test trial | main | ✓ |  |  |  | 0.42 |  | <0.001 | text |
| T4 | C8 |  | Rate of AI use | Overall | Second test trial | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T8 | C8 | Rate of AI use | Overall | Second test trial | main | ✓ |  |  |  | 0.38 |  | <0.001 | text |
| T4 | C5 |  | Rate of AI use | Overall |  | reference | ✓ |  |  |  |  |  |  | Table D9, col Estimate, row condition5−condition1 |
| T4 | T6 | C5 | Rate of AI use | Overall |  | main | ✓ |  |  |  | 0.87 | 0.3 | 0.04 | Table D9, col Estimate, row condition5−condition1 |
| T4 | T7 | C5 | Rate of AI use | Overall |  | main | ✓ |  |  |  | -1.33 | 0.3 | 0.0001 | Table D9, col Estimate, row condition5−condition2 |

### Checks: 1 failing, 68 warnings

- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 1.76 does not appear in its quote
- **warn** `tasks[0].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T2']
- **warn** `tasks[2].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T1']
- **warn** `tasks[0].results[5].effect_value` effect_vs_means: a raw difference of -0.9 but the means 1.76 vs 2.61 differ by -0.85
- **warn** `tasks[0].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[0].arms[1].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[1].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[1].arms[2].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[2].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **info** `exhibits[Table C5].panels[0].rows[1]` exhibit_row_unreferenced: row “C2” of Table C5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table C5].panels[0].rows[2]` exhibit_row_unreferenced: row “C3” of Table C5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table C5].panels[0].rows[3]` exhibit_row_unreferenced: row “C4” of Table C5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table C5].panels[0].rows[5]` exhibit_row_unreferenced: row “Difficult” of Table C5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table D9].panels[0].rows[2]` exhibit_row_unreferenced: row “condition5−condition3” of Table D9 carries coefficients but no estimate cites it
- **warn** `exhibits[Table D9].panels[0].rows[3]` exhibit_row_unreferenced: row “condition5−condition4” of Table D9 carries coefficients but no estimate cites it
- **info** `exhibits[Table D9].panels[0].rows[4]` exhibit_row_unreferenced: row “condition1−condition2” of Table D9 carries coefficients but no estimate cites it
- **warn** `exhibits[Table D9].panels[0].rows[5]` exhibit_row_unreferenced: row “condition1−condition3” of Table D9 carries coefficients but no estimate cites it
- **warn** `exhibits[Table D9].panels[0].rows[6]` exhibit_row_unreferenced: row “condition1−condition4” of Table D9 carries coefficients but no estimate cites it
- **warn** `exhibits[Table D9].panels[0].rows[7]` exhibit_row_unreferenced: row “condition2−condition3” of Table D9 carries coefficients but no estimate cites it
- **warn** `exhibits[Table D9].panels[0].rows[8]` exhibit_row_unreferenced: row “condition2−condition4” of Table D9 carries coefficients but no estimate cites it
- **warn** `exhibits[Table D9].panels[0].rows[9]` exhibit_row_unreferenced: row “condition3−condition4” of Table D9 carries coefficients but no estimate cites it
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Effort
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_Effort
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_Time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_Effort
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C on O_Time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O_Effort
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O_Time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O_Rate_AI
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C on O_Effort
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C on O_Time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C on O_Rate_AI
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C3 on O_Rate_AI
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C2 on O_Effort
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C2 on O_Time
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C4 on O_Effort
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C4 on O_Time
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T5 vs C2 on O_Effort
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T5 vs C2 on O_Time
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T6 vs C5 on O_Belief_Faster
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T6 vs C6 on O_Rate_AI
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T6 vs C6 on O_Belief_Faster
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T6 vs C7 on O_Rate_AI
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T6 vs C7 on O_Belief_Faster
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T6 vs C8 on O_Rate_AI
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T6 vs C8 on O_Belief_Faster
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T7 vs C5 on O_Belief_Faster
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T7 vs C6 on O_Rate_AI
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T7 vs C6 on O_Belief_Faster
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T7 vs C7 on O_Rate_AI
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T7 vs C7 on O_Belief_Faster
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T7 vs C8 on O_Rate_AI
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T7 vs C8 on O_Belief_Faster
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T8 vs C5 on O_Rate_AI
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T8 vs C5 on O_Belief_Faster
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T8 vs C6 on O_Rate_AI
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T8 vs C6 on O_Belief_Faster
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T8 vs C7 on O_Rate_AI
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T8 vs C7 on O_Belief_Faster
- **warn** `estimates[E31_1]` p_se_inconsistent: p = 0.04 but effect/se implies p between 0.00302 and 0.00457
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 16 of 16; outcomes 10 of 10
- estimands: 32 in both runs, 0 only here, 0 only in r2
- estimates: 36 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 13/16, arms 126/152
- design cells over 0 runs and the primary: 148 agree, 26 settled by a majority (uncertainty marker), 3 unsettled (for a coder)

Disagreements:

- `tasks[0].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[0].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[0].ai_role`: 'none' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].ai_role`: 'none' by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[2].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
- `tasks[0].arms[3].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].task_structure`: 3 readings, no majority: open_ended (1), None (1), closed (1)
- `tasks[1].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[0].ai_role`: 'none' by 2 of 3 readings; also None (1)
- `tasks[1].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[2].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[3].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[2].task_structure`: 3 readings, no majority: open_ended (1), None (1), closed (1)
- `tasks[2].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[2].arms[0].ai_role`: 'none' by 2 of 3 readings; also None (1)
- `tasks[2].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[2].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
- `tasks[2].arms[2].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[2].arms[3].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[3].task_structure`: 3 readings, no majority: open_ended (1), None (1), closed (1)
- `tasks[3].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[3].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[3].arms[2].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[3].arms[3].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[3].arms[4].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[3].arms[5].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[3].arms[6].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
