# Split extraction, a trial — Cognitive offloading and the speedup illusion in human-AI interaction (ad557585ae81)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 69,452 input and 85,991 output tokens, about $1.17. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Prediction of completion times | Participants read task descriptions and predicted completion times for themselves and for using external assistance, without actually completing the tasks. | 401 US adults from Prolific | p. 2 ✓ “In the prediction sample, participants were randomly assigned to one of two hypothetical conditions. Without having to complete the task... predict how long it would take” |
| T2 | Completion of cognitive tasks | Participants completed a randomized mix of easy and difficult cognitive tasks either independently or with AI assistance. | 836 US adults from Prolific | p. 2 ✓ “In the completion sample, participants were randomly assigned to complete tasks either independently or with AI assistance.” |
| T3 | Comparison of predicted and actual times | Pooled over task_1 and task_2 to compare participants' predicted completion times with actual completion times. | 1237 US adults from Prolific | p. 3 ✓ “To investigate whether people’s predictions of completion times with AI assistance is aligned with reality, we fit the following linear mixed-effect model: time ∼ condition ∗ type + difficulty” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Predict independent completion | Predict how long it would take to complete the task independently | Prediction sample participants | 401 | p. 2 ✓ “401 in the prediction sample” | p. 2 ✓ “a participant was asked to predict how long it would take to complete the task independently” |
| C2 | T1 | yes | placebo_tool | Predict human assistance | Predict how long it would take to complete the task with assistance from another human participant | Subset of prediction sample |  |  | p. 2 ✓ “or with assistance from another human participant.” |
| T1 | T1 |  |  | Predict AI assistance | Predict how long it would take to complete the task with AI assistance | Subset of prediction sample |  |  | p. 2 ✓ “and with AI assistance” |
| C3 | T2 | yes | no_ai_concurrent | Independent completion | Complete tasks independently without assistance | Completion sample participants |  |  | p. 2 ✓ “participants were randomly assigned to complete tasks either independently” |
| T2 | T2 |  |  | AI assistance | Complete tasks with an embedded chat interface with GPT-4o | Completion sample participants |  |  | p. 2 ✓ “or with AI assistance. For the AI assistance condition, we provided an embedded chat interface with GPT-4o” |
| C4 | T2 | yes | other | Prompts not copied | Prompts to the AI that were not directly copied from the instructions | Completion sample participants in the AI condition |  |  | p. 6 ✓ “prompts to AI for the “name an Olympic medalist” task that were not directly copied.” |
| T3 | T2 |  |  | Prompts copied | Prompts directly copied and pasted from the instructions | Completion sample participants in the AI condition |  |  | p. 4 ✓ “Out of all the prompts, 18.5% were directly copied and pasted from the instructions.” |
| C5 | T3 | yes | no_ai_concurrent | Predicted independent time | Prediction of independent completion time | Prediction sample participants |  |  | p. 3 ✓ “predicted and actual completion times for the independent completion condition” |
| C6 | T3 | yes | other | Predicted AI time | Prediction of AI-assisted completion time | Prediction sample participants |  |  | p. 3 ✓ “predicted time for the AI condition” |
| T4 | T3 |  |  | Actual independent time | Actual completion times in the independent completion condition | Completion sample participants |  |  | p. 3 ✓ “we found no significant difference between the actual and predicted completion times in the independent completion condition” |
| T5 | T3 |  |  | Actual AI time | Actual completion time in the AI assistance condition | Completion sample participants |  |  | p. 3 ✓ “In stark contrast to the AI assistance condition, we found no significant difference between the actual and predicted completion times” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_t1_time | Predicted completion time | seconds | down | subjective |  | productivity_time | worker | Self-reported prediction of how long tasks would take | p. 1 ✓ “participants predicted how long tasks would take (independently or with assistance)” |
| out_t1_pref | Assistance preference | choice share | neutral | behaviour |  | adoption_usage | worker | Self-reported choice of assistance type | p. 2 ✓ “participants also stated whether they would choose to complete the task independently or with the external assistance” |
| out_t2_time | Actual completion time | seconds | down | performance | duration | productivity_time | worker | Hidden timer recording completion time | p. 2 ✓ “We used a hidden timer to record the completion time for each task.” |
| out_t2_effort | Subjective mental effort (NASA-TLX) | 7-point scale | down | subjective |  | secondary_outcome | worker | 5-question version of the NASA-TLX scale answered after task completion | p. 2 ✓ “participants answered the 5-question version of the NASA-TLX, a measure of subjective effort” |
| out_t3_time | Completion time (predicted or actual) | seconds | down | performance | duration | productivity_time | worker | Self-reported predictions or hidden timer measurements pooled together | p. 3 ✓ “where time is the prediction or completion times in seconds” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ai_time | T1 | T1 vs C | out_t1_time | full sample |  | ai_vs_no_ai |  |  | In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time | p. 2 ✓ “people expect AI assistance to reduce task completion times by 68.5 seconds” |
| est_t1_human_time | T1 | C2 vs C | out_t1_time | full sample |  | ai_vs_no_ai |  |  | In task_1, arm_t1_human versus arm_t1_indep on Predicted completion time | p. 3 ✓ “(8 of the 24 tasks). dependent completion to take significantly longer than completion with the help of another participant” |
| est_t1_ai_human_time | T1 | T1 vs C2 | out_t1_time | full sample |  | ai_vs_no_ai |  |  | In task_1, arm_t1_ai versus arm_t1_human on Predicted completion time | p. 3 ✓ “the difference is significantly greater for AI assistance than for another participant” |
| est_t1_ai_human_pref | T1 | T1 vs C2 | out_t1_pref | full sample |  | ai_vs_no_ai |  |  | In task_1, arm_t1_ai versus arm_t1_human on Assistance preference | p. 3 ✓ “people preferred AI assistance more than assistance from another participant” |
| est_t1_nfc3 | T1 | T1 vs C | out_t1_time | low NFC item 3 vs high NFC item 3 |  | interaction |  |  | In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time, for low NFC item 3 vs high NFC item 3 | p. 4 ✓ “difference between the predicted independent versus assisted completion times for item 3” |
| est_t1_nfc4 | T1 | T1 vs C | out_t1_time | low NFC item 4 vs high NFC item 4 |  | interaction |  |  | In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time, for low NFC item 4 vs high NFC item 4 | p. 4 ✓ “and item 4 (“I would rather do something that requires little thought” |
| est_t1_logic | T1 | T1 vs C | out_t1_time | Logic problem |  | ai_vs_no_ai |  |  | In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time, for Logic problem | p. 4 ✓ “which contradicted with people's prediction that AI assistance should speed up the task by more than 2 minutes” |
| est_t2_ai_diff | T2 | T2 vs C3 | out_t2_time | Difficult |  | ai_vs_no_ai |  |  | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for Difficult | p. 3 ✓ “task completion with AI assistance was faster by 26.14 seconds... on difficult tasks” |
| est_t2_ai_easy | T2 | T2 vs C3 | out_t2_time | Easy |  | ai_vs_no_ai |  |  | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for Easy | p. 3 ✓ “but no difference between independent completion time and AI-assisted completion time was found for easy tasks” |
| est_t2_logic | T2 | T2 vs C3 | out_t2_time | Logic problem |  | ai_vs_no_ai |  |  | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for Logic problem | p. 4 ✓ “For the same question, AI-assisted completion times were significantly longer” |
| est_t2_effort | T2 | T2 vs C3 | out_t2_effort | full sample |  | ai_vs_no_ai |  |  | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX) | p. 4 ✓ “NASA-TLX average (higher means more effortful) lowered by 0.61 points” |
| est_t2_copy_time | T2 | T3 vs C4 | out_t2_time | full sample |  | association |  |  | In task_2, arm_t2_ai_copy versus arm_t2_ai_nocopy on Actual completion time | p. 4 ✓ “Copying and pasting did not significantly reduce completion time” |
| est_t2_copy_effort | T2 | T3 vs C4 | out_t2_effort | full sample |  | association |  |  | In task_2, arm_t2_ai_copy versus arm_t2_ai_nocopy on Subjective mental effort (NASA-TLX) | p. 4 ✓ “but it reduced NASA-TLX (average) by 0.14 points” |
| est_t2_time_C1Q1G1 | T2 | T2 vs C3 | out_t2_time | C1Q1G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q1G1 | p. 5 ✓ “The completion time difference is only significant for 3 tasks.” |
| est_t2_time_C1Q1G2 | T2 | T2 vs C3 | out_t2_time | C1Q1G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q1G2 | p. 5 ✓ “The difference between the two conditions per task in terms of time (left)” |
| est_t2_time_C1Q2G1 | T2 | T2 vs C3 | out_t2_time | C1Q2G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q2G1 | p. 5 ✓ “C denotes category, Q denotes question, and G denotes difficulty level” |
| est_t2_time_C1Q2G2 | T2 | T2 vs C3 | out_t2_time | C1Q2G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q2G2 | p. 5 ✓ “ordered by effect size.” |
| est_t2_time_C1Q3G1 | T2 | T2 vs C3 | out_t2_time | C1Q3G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q3G1 | p. 5 ✗ “Dot plots showing completion time differences” |
| est_t2_time_C1Q3G2 | T2 | T2 vs C3 | out_t2_time | C1Q3G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q3G2 | p. 5 ✗ “between independent and AI conditions for individual tasks.” |
| est_t2_time_C2Q1G1 | T2 | T2 vs C3 | out_t2_time | C2Q1G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q1G1 | p. 5 ✓ “where 1 is easy” |
| est_t2_time_C2Q1G2 | T2 | T2 vs C3 | out_t2_time | C2Q1G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q1G2 | p. 5 ✓ “per task in terms of time” |
| est_t2_time_C2Q2G1 | T2 | T2 vs C3 | out_t2_time | C2Q2G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q2G1 | p. 5 ✓ “The completion time difference is only significant” |
| est_t2_time_C2Q2G2 | T2 | T2 vs C3 | out_t2_time | C2Q2G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q2G2 | p. 5 ✓ “for 3 tasks.” |
| est_t2_time_C2Q3G1 | T2 | T2 vs C3 | out_t2_time | C2Q3G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q3G1 | p. 5 ✓ “The difference between the two conditions” |
| est_t2_time_C2Q3G2 | T2 | T2 vs C3 | out_t2_time | C2Q3G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q3G2 | p. 5 ✓ “per task in terms of time (left) and NASA-TLX (right)” |
| est_t2_time_C3Q1G1 | T2 | T2 vs C3 | out_t2_time | C3Q1G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q1G1 | p. 5 ✓ “AI assistance leads to offloading” |
| est_t2_time_C3Q1G2 | T2 | T2 vs C3 | out_t2_time | C3Q1G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q1G2 | p. 5 ✓ “measured by NASA-TLX” |
| est_t2_time_C3Q2G1 | T2 | T2 vs C3 | out_t2_time | C3Q2G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q2G1 | p. 5 ✓ “for 15 of the tasks” |
| est_t2_time_C3Q2G2 | T2 | T2 vs C3 | out_t2_time | C3Q2G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q2G2 | p. 5 ✓ “C denotes category, Q denotes question” |
| est_t2_time_C3Q3G1 | T2 | T2 vs C3 | out_t2_time | C3Q3G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q3G1 | p. 5 ✓ “and G denotes difficulty level” |
| est_t2_time_C3Q3G2 | T2 | T2 vs C3 | out_t2_time | C3Q3G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q3G2 | p. 5 ✓ “where 1 is easy.” |
| est_t2_time_C4Q1G1 | T2 | T2 vs C3 | out_t2_time | C4Q1G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q1G1 | p. 5 ✗ “Dot plots showing completion time differences and NASA-TLX differences” |
| est_t2_time_C4Q1G2 | T2 | T2 vs C3 | out_t2_time | C4Q1G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q1G2 | p. 4 ✓ “effort in the independent and AI conditions” |
| est_t2_time_C4Q2G1 | T2 | T2 vs C3 | out_t2_time | C4Q2G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q2G1 | p. 5 ✗ “for individual tasks.” |
| est_t2_time_C4Q2G2 | T2 | T2 vs C3 | out_t2_time | C4Q2G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q2G2 | p. 5 ✓ “The completion time difference is only significant for 3 tasks.” |
| est_t2_time_C4Q3G1 | T2 | T2 vs C3 | out_t2_time | C4Q3G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q3G1 | p. 5 ✓ “AI assistance leads to offloading (measured by NASA-TLX) for 15 of the tasks” |
| est_t2_time_C4Q3G2 | T2 | T2 vs C3 | out_t2_time | C4Q3G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q3G2 | p. 5 ✓ “C denotes category, Q denotes question, and G denotes difficulty level, where 1 is easy” |
| est_t2_effort_C1Q1G1 | T2 | T2 vs C3 | out_t2_effort | C1Q1G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q1G1 | p. 5 ✓ “The difference between the two conditions per task in terms of time (left) and NASA-TLX (right)” |
| est_t2_effort_C1Q1G2 | T2 | T2 vs C3 | out_t2_effort | C1Q1G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q1G2 | p. 5 ✓ “ordered by effect size. The completion time difference is only significant for 3 tasks.” |
| est_t2_effort_C1Q2G1 | T2 | T2 vs C3 | out_t2_effort | C1Q2G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q2G1 | p. 5 ✓ “AI assistance leads to offloading (measured by NASA-TLX) for 15 of the tasks” |
| est_t2_effort_C1Q2G2 | T2 | T2 vs C3 | out_t2_effort | C1Q2G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q2G2 | p. 5 ✓ “(C denotes category, Q denotes question, and G denotes difficulty level, where 1 is easy).” |
| est_t2_effort_C1Q3G1 | T2 | T2 vs C3 | out_t2_effort | C1Q3G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q3G1 | p. 5 ✗ “Dot plots showing completion time differences and NASA-TLX differences between independent and AI conditions” |
| est_t2_effort_C1Q3G2 | T2 | T2 vs C3 | out_t2_effort | C1Q3G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q3G2 | p. 5 ✗ “for individual tasks.” |
| est_t2_effort_C2Q1G1 | T2 | T2 vs C3 | out_t2_effort | C2Q1G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q1G1 | p. 5 ✓ “The difference between the two conditions per task in terms of time” |
| est_t2_effort_C2Q1G2 | T2 | T2 vs C3 | out_t2_effort | C2Q1G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q1G2 | p. 5 ✓ “(left) and NASA-TLX (right), ordered by effect size.” |
| est_t2_effort_C2Q2G1 | T2 | T2 vs C3 | out_t2_effort | C2Q2G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q2G1 | p. 5 ✓ “The completion time difference is only significant for 3 tasks. AI assistance leads to offloading” |
| est_t2_effort_C2Q2G2 | T2 | T2 vs C3 | out_t2_effort | C2Q2G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q2G2 | p. 5 ✓ “(measured by NASA-TLX) for 15 of the tasks (C denotes category, Q denotes question, and G denotes difficulty level, where 1 is easy).” |
| est_t2_effort_C2Q3G1 | T2 | T2 vs C3 | out_t2_effort | C2Q3G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q3G1 | p. 5 ✗ “Dot plots showing completion time differences and NASA-TLX differences between independent and AI conditions for individual tasks.” |
| est_t2_effort_C2Q3G2 | T2 | T2 vs C3 | out_t2_effort | C2Q3G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q3G2 | p. 5 ✓ “The difference between the two conditions per task in terms of time (left) and NASA-TLX (right), ordered by effect size.” |
| est_t2_effort_C3Q1G1 | T2 | T2 vs C3 | out_t2_effort | C3Q1G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q1G1 | p. 5 ✓ “The completion time difference is only significant for 3 tasks.” |
| est_t2_effort_C3Q1G2 | T2 | T2 vs C3 | out_t2_effort | C3Q1G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q1G2 | p. 5 ✓ “AI assistance leads to offloading (measured by NASA-TLX) for 15 of the tasks (C denotes category, Q denotes question,” |
| est_t2_effort_C3Q2G1 | T2 | T2 vs C3 | out_t2_effort | C3Q2G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q2G1 | p. 5 ✓ “and G denotes difficulty level, where 1 is easy).” |
| est_t2_effort_C3Q2G2 | T2 | T2 vs C3 | out_t2_effort | C3Q2G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q2G2 | p. 5 ✗ “Dot plots showing completion time differences and NASA-TLX differences between independent and AI conditions for individual tasks.” |
| est_t2_effort_C3Q3G1 | T2 | T2 vs C3 | out_t2_effort | C3Q3G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q3G1 | p. 5 ✓ “The difference between the two conditions per task in terms of time (left) and NASA-TLX (right), ordered by effect size. The completion time difference is only significant for 3 tasks.” |
| est_t2_effort_C3Q3G2 | T2 | T2 vs C3 | out_t2_effort | C3Q3G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q3G2 | p. 5 ✓ “AI assistance leads to offloading (measured by NASA-TLX) for 15 of the tasks” |
| est_t2_effort_C4Q1G1 | T2 | T2 vs C3 | out_t2_effort | C4Q1G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q1G1 | p. 5 ✓ “(C denotes category, Q denotes question, and G denotes difficulty level, where 1 is easy).” |
| est_t2_effort_C4Q1G2 | T2 | T2 vs C3 | out_t2_effort | C4Q1G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q1G2 | p. 5 ✗ “Dot plots showing completion time differences and NASA-TLX differences between independent and AI conditions for individual tasks.” |
| est_t2_effort_C4Q2G1 | T2 | T2 vs C3 | out_t2_effort | C4Q2G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q2G1 | p. 5 ✓ “The difference between the two conditions per task in terms of time (left) and NASA-TLX (right), ordered by effect size.” |
| est_t2_effort_C4Q2G2 | T2 | T2 vs C3 | out_t2_effort | C4Q2G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q2G2 | p. 5 ✓ “The completion time difference is only significant for 3 tasks.” |
| est_t2_effort_C4Q3G1 | T2 | T2 vs C3 | out_t2_effort | C4Q3G1 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q3G1 | p. 5 ✓ “AI assistance leads to offloading (measured by NASA-TLX) for 15 of the tasks (C denotes category, Q denotes question, and G denotes difficulty level, where 1 is easy).” |
| est_t2_effort_C4Q3G2 | T2 | T2 vs C3 | out_t2_effort | C4Q3G2 |  | ai_vs_no_ai |  | Figure 3 | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q3G2 | p. 5 ✗ “Dot plots showing completion time differences and NASA-TLX differences between independent and AI conditions for individual tasks.” |
| est_t3_ai_actual_pred | T3 | T5 vs C6 | out_t3_time | full sample |  | other |  | Figure 2 | In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual) | p. 3 ✓ “actual completion time was almost one minute greater than the predicted time” |
| est_t3_indep_actual_pred | T3 | T4 vs C5 | out_t3_time | full sample |  | ai_vs_no_ai |  | Figure 2 | In task_3, arm_t3_comp_indep versus arm_t3_pred_indep on Completion time (predicted or actual) | p. 3 ✓ “no significant difference between the actual and predicted completion times in the independent completion condition” |
| est_t3_ai_actual_pred_easy | T3 | T5 vs C6 | out_t3_time | Easy |  | other |  |  | In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for Easy | p. 3 ✓ “The speedup illusion holds across all four task categories and both difficulty levels.” |
| est_t3_ai_actual_pred_diff | T3 | T5 vs C6 | out_t3_time | Difficult |  | other |  |  | In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for Difficult | p. 3 ✓ “holds across all four task categories and both difficulty levels.” |
| est_t3_ai_actual_pred_C1 | T3 | T5 vs C6 | out_t3_time | C1 |  | other |  |  | In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for C1 | p. 3 ✓ “The speedup illusion holds across all four task categories” |
| est_t3_ai_actual_pred_C2 | T3 | T5 vs C6 | out_t3_time | C2 |  | other |  |  | In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for C2 | p. 3 ✓ “across all four task categories” |
| est_t3_ai_actual_pred_C3 | T3 | T5 vs C6 | out_t3_time | C3 |  | other |  |  | In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for C3 | p. 3 ✓ “The speedup illusion holds across all four task categories and both difficulty” |
| est_t3_ai_actual_pred_C4 | T3 | T5 vs C6 | out_t3_time | C4 |  | other |  |  | In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for C4 | p. 3 ✓ “holds across all four task categories and both” |
| est_t3_indep_actual_pred_C2 | T3 | T4 vs C5 | out_t3_time | C2 |  | ai_vs_no_ai |  |  | In task_3, arm_t3_comp_indep versus arm_t3_pred_indep on Completion time (predicted or actual), for C2 | p. 3 ✓ “participants underestimated their completion time for C2” |
| est_t3_indep_actual_pred_C4 | T3 | T4 vs C5 | out_t3_time | C4 |  | ai_vs_no_ai |  |  | In task_3, arm_t3_comp_indep versus arm_t3_pred_indep on Completion time (predicted or actual), for C4 | p. 3 ✓ “but overestimated for C4” |

## b. The exhibits as printed

### Table 1 (p. 6) — Examples of participants’ prompts to AI for the “name an Olympic medalist” task that were not directly copied.

Cells found on the page: 2/2 (table_cells).

| Prompt |
|---|
| I would like to know who won gold in the 400m men’s freestyle in the 2016 Olympics. |
| Tell me who won the women’s snowboarding gold medal in the last Winter Olympics. |
| Can you name the Olympic medalist with the highest number of medals? |
| NAME AN OLYMPIC MEDALIST IN SKIING. |
| Please provide a list of men and women 10 gold medalists in the 100m freestyle in the last 10 Olympics. |

### Figure 1 (p. 3) — Experiment setup: a) we include a prediction sample and a completion sample. In the prediction sample, participants predict the completion times for themselves and for using external assistance. In the completion sample, participants complete the task independently or with AI assistance. Example tasks: b), we show one example per category × difficulty level (8 of the 24 tasks).

Flow diagram describing the study design and list of text boxes showing example tasks.

### Figure 2 (p. 3) — There is no significant difference between the predicted and actual completion times for the independent completion condition (left), but actual time is significantly greater than predicted time for the AI condition (right).

Bar plot displaying predicted vs actual completion times across independent and AI conditions.

| label | value |
|---|---|
| Time | 0 |
| Time | 50 |
| Time | 100 |

Numbers found on the page: 3/3.

### Figure 3 (p. 5) — The difference between the two conditions per task in terms of time (left) and NASA-TLX (right), ordered by effect size. The completion time difference is only significant for 3 tasks. AI assistance leads to offloading (measured by NASA-TLX) for 15 of the tasks (C denotes category, Q denotes question, and G denotes difficulty level, where 1 is easy).

Dot plots showing completion time differences and NASA-TLX differences between independent and AI conditions for individual tasks.

| label | value |
|---|---|
| Completion Time Difference (independent − AI), in seconds | −100 |
| Completion Time Difference (independent − AI), in seconds | 0 |
| Completion Time Difference (independent − AI), in seconds | 100 |
| Completion Time Difference (independent − AI), in seconds | 200 |
| Per−task NASA−TLX effect (independent − AI) | 0 |
| Per−task NASA−TLX effect (independent − AI) | 1 |
| Per−task NASA−TLX effect (independent − AI) | 2 |

Numbers found on the page: 7/7.

### Numbers stated in the text

- p. 1 ✓ “Becker, Rush, Barnes, and Rein (2025) found that AI assistance slowed down coding by 19% despite an expectation for speedup.” — Prior study effect size on AI assistance.
- p. 1 ✓ “We conducted a pre-registered, large-scale behavioral study (N=1,237) 1 to test the prediction.” — Overall sample size of the study.
- p. 2 ✓ “We constructed a total of 24 tasks (see Figure 1) based on a taxonomy of LLM use, capturing four broad categories of cognitive skills required by different tasks: C1 – Information Seeking, C2 – Information Processing & Synthesis, C3 – Procedural Guidance & Execution, and C4 – Content Creation & Transformation (Shelby, Diaz, & Prabhakaran, 2025).” — Number of tasks and task categories.
- p. 2 ✓ “We included a total of six tasks for each category, reflecting distinct task types in their taxonomy.” — Number of tasks per category.
- p. 2 ✓ “Each task was completed by around 68 participants for each condition.” — Sample size per task and condition.
- p. 2 ✓ “In general, participants made a decent effort to complete the tasks across both of the conditions; we excluded 6.3% of the responses in the independent condition and 4.0% in the AI assistance condition.” — Exclusion rates of responses.
- p. 2 ✓ “Our sample size was N=1237 in total: 401 in the prediction sample and 836 in the completion sample.” — Sample size broken down by study sample.
- p. 2 ✓ “The participants were 48% female, 47% male, and 5% other; 58% white, 11% Black, 10% mixed, and 6% Asian.” — Demographic breakdown of the sample.
- p. 2 ✓ “Our model reveals that people expect AI assistance to reduce task completion times by 68.5 seconds (β=68.5,SE=3.37,z=20.34,p<0.001).” — Expected time reduction with AI assistance.
- p. 3 ✓ “At a task level, participants predicted AI assistance to speed up completion times for 18 tasks, and predicted assistance from another participant to speed up 5 of the tasks.” — Number of tasks predicted to be faster with AI or human assistance.
- p. 3 ✓ “The finding is consistent with participants’ stated preferences: when asked how they would complete the task, people preferred AI assistance more than assistance from another participant (β=1.37,SE=0.26,z=5.34,p<0.001).” — Effect size of preference for AI vs human assistance.
- p. 3 ✓ “We found that people failed to reliably calibrate how much time AI assistance saves (Figure 2): the actual completion time was almost one minute greater than the predicted time (β=57.8,SE=8.79,z=6.57,p<0.001).” — Effect size of calibration error for AI assisted completion time.
- p. 3 ✓ “In stark contrast to the AI assistance condition, we found no significant difference between the actual and predicted completion times in the independent completion condition (β=−2.52,SE=8.83,z=−0.29 ,p=0.775), which suggests that people’s predictions are generally accurate.” — Effect size of calibration error for independent completion time.
- p. 3 ✓ “However, two category-wide differences emerge: participants underestimated their completion time for C2 (β=29.2,SE=11.7,z=2.49,p<0.05) but overestimated for C4 (β=−24.25,SE=11.7,z=−2.07,p<0.05 ).” — Effect sizes for completion time estimation errors by task category.
- p. 3 ✓ “We found that while the speedup illusion existed across all tasks, AI assistance only made difficult tasks faster, and not easy ones: task completion with AI assistance was faster by 26.14 seconds (SE=11.9,z=2.19,p<0.05) on difficult tasks, but no difference between independent completion time and AI-assisted completion time was found for easy tasks.” — Effect size of AI assistance on actual completion time for difficult tasks.
- p. 3 ✓ “Across individual tasks, the completion times only became significantly faster with AI assistance for three tasks (coming up with 10 other words for “enjoy”, summarizing a long article, and editing a long text; see Figure 3).” — Number of individual tasks showing significant actual speedup from AI.
- p. 4 ✓ “Specifically, we focus on the prediction sample and identify negative coefficients for the difference between the predicted independent versus assisted completion times for item 3 (“thinking is not my idea of fun”; β=−6.55,SE=3.14,t=−2.11, p<0.05) and item 4 (“I would rather do something that requires little thought than something that is sure to challenge my thinking abilities”; β=−6.66,SE=3.19,z=−2.049, p<0.05) of the NFC scale.” — Effect sizes relating need for cognition to calibration errors.
- p. 4 ✓ “Overall, there was a positive and weak correlation between completion time and the NASA-TLX average (r=0.26).” — Correlation coefficient between completion time and subjective effort.
- p. 4 ✓ “However, the two measurements differ fundamentally: while AI assistance sped up completion of only a few tasks, it reduced mental effort for all tasks — on average, the NASA-TLX average (higher means more effortful) lowered by 0.61 points on a 7-point scale (SE=0.059,t=−10.38,p<0.001).” — Effect size of AI assistance on reducing reported mental effort.
- p. 4 ✓ “The significant reduction in perceived subjective effort holds for 15 out of 24 tasks.” — Number of tasks showing significant reduction in subjective effort.
- p. 4 ✓ “More than 70% of the interactions were single-turn, and the maximum number of turns was 5 for all tasks.” — Characteristics of interactions with the AI.
- p. 4 ✓ “Out of all the prompts, 18.5% were directly copied and pasted from the instructions.” — Percentage of prompts directly copied and pasted.
- p. 4 ✓ “Copying and pasting did not significantly reduce completion time, but it reduced NASA-TLX (average) by 0.14 points (SE=0.058,z=2.38, p<0.05).” — Effect size of copying prompts on subjective mental effort.
- p. 4 ✓ “Overall, the time it took for the model to generate a response was minimal (2.89 seconds), so we compare prompting with post-response processing.” — Average model response generation time.
- p. 4 ✓ “But we found evidence that prompting could take significantly longer for some tasks, while taking less time for others: prompting took 33.4 seconds longer (SE=12.1,z=2.76,p<0.01) than post-response processing for C2 tasks.” — Effect size of the difference between prompting time and processing time for C2 tasks.
- p. 4 ✓ “On the other hand, we found that post-response processing took 113.9 seconds longer than prompting (SE=29.3, z=−3.89,p<0.001) on the logic problem.” — Effect size of the difference between post-response processing time and prompting time for the logic problem.
- p. 4 ✓ “For the same question, AI-assisted completion times were significantly longer (β=−110.66,SE=35.1,z=−3.16,p<0.01), which contradicted with people’s prediction that AI assistance should speed up the task by more than 2 minutes (β=136.31, SE=14.2,z=9.59,p<0.001).” — Effect sizes for actual vs predicted completion times on the logic problem.
- p. 6 ✓ “First, we focus on tasks that can be completed under 5 minutes; an interesting direction of future work is to identify the specific complexity level at which AI assistance genuinely saves time and effort.” — Duration of tasks included in the study.

## c. The estimates mapped to the estimands

### est_t1_ai_time — In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ai_time_main | main | text | linear mixed-effects model |  |  |  |  |  |  |  | 68.5 | 68.5 | regression_coefficient | seconds | 3.37 |  |  | <0.001 | z=20.34 |  | p. 2 ✓ “Our model reveals that people expect AI assistance to reduce task completion times by 68.5 seconds (β=68.5, SE=3.37, z=20.34, p<0.001).” |  |

*Why est_t1_ai_time_main is the main estimate:* Main text result for the predicted completion time with AI versus independent.

### est_t1_human_time — In task_1, arm_t1_human versus arm_t1_indep on Predicted completion time

*No estimate mapped.*

### est_t1_ai_human_time — In task_1, arm_t1_ai versus arm_t1_human on Predicted completion time

*No estimate mapped.*

### est_t1_ai_human_pref — In task_1, arm_t1_ai versus arm_t1_human on Assistance preference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_ai_human_pref_main | main | text | linear mixed-effects model |  |  |  |  |  |  |  | 1.37 | 1.37 | regression_coefficient | coefficient | 0.26 |  |  | <0.001 | z=5.34 |  | p. 3 ✓ “The finding is consistent with participants’ stated preferences: when asked how they would complete the task, people preferred AI assistance more than assistance from another participant (β=1.37, SE=0.26, z=5.34, p<0.001).” |  |

*Why est_t1_ai_human_pref_main is the main estimate:* Main text result for assistance preference.

### est_t1_nfc3 — In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time, for low NFC item 3 vs high NFC item 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_nfc3_main | main | text | regression interaction coefficient |  |  |  |  |  |  |  | −6.55 | -6.55 | interaction | seconds | 3.14 |  |  | <0.05 | t=−2.11 |  | p. 4 ✓ “Specifically, we focus on the prediction sample and identify negative coefficients for the difference between the predicted independent versus assisted completion times for item 3 (“thinking is not my idea of fun”; β=−6.55, SE=3.14, t=−2.11, p<0.05) and item 4 (“I would rather do something that requires little thought than something that is sure to challenge my thinking abilities”; β=−6.66, SE=3.19, z=−2.049, p<0.05) of the NFC scale.” |  |

*Why est_t1_nfc3_main is the main estimate:* Main text result for interaction with NFC item 3.

### est_t1_nfc4 — In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time, for low NFC item 4 vs high NFC item 4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_nfc4_main | main | text | regression interaction coefficient |  |  |  |  |  |  |  | −6.66 | -6.66 | interaction | seconds | 3.19 |  |  | <0.05 | z=−2.049 |  | p. 4 ✓ “Specifically, we focus on the prediction sample and identify negative coefficients for the difference between the predicted independent versus assisted completion times for item 3 (“thinking is not my idea of fun”; β=−6.55, SE=3.14, t=−2.11, p<0.05) and item 4 (“I would rather do something that requires little thought than something that is sure to challenge my thinking abilities”; β=−6.66, SE=3.19, z=−2.049, p<0.05) of the NFC scale.” |  |

*Why est_t1_nfc4_main is the main estimate:* Main text result for interaction with NFC item 4.

### est_t1_logic — In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time, for Logic problem

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_logic_main | main | text | linear mixed-effects model |  |  |  |  |  |  |  | 136.31 | 136.31 | regression_coefficient | seconds | 14.2 |  |  | <0.001 | z=9.59 |  | p. 4 ✓ “For the same question, AI-assisted completion times were significantly longer (β=−110.66, SE=35.1, z=−3.16, p<0.01), which contradicted with people’s prediction that AI assistance should speed up the task by more than 2 minutes (β=136.31, SE=14.2, z=9.59, p<0.001).” |  |

*Why est_t1_logic_main is the main estimate:* Main text result for the logic problem prediction.

### est_t2_ai_diff — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for Difficult

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_ai_diff_main | main | text | mean difference |  |  |  |  |  |  |  | 26.14 | 26.14 | mean_difference | seconds | 11.9 |  |  | <0.05 | z=2.19 |  | p. 3 ✓ “We found that while the speedup illusion existed across all tasks, AI assistance only made difficult tasks faster, and not easy ones: task completion with AI assistance was faster by 26.14 seconds (SE=11.9, z=2.19, p<0.05) on difficult tasks, but no difference between independent completion time and AI-assisted completion time was found for easy tasks.” |  |

*Why est_t2_ai_diff_main is the main estimate:* Main text result for actual completion time difference on difficult tasks.

### est_t2_ai_easy — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for Easy

*No estimate mapped.*

### est_t2_logic — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for Logic problem

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_logic_main | main | text | linear mixed-effects model |  |  |  |  |  |  |  | −110.66 | -110.66 | regression_coefficient | seconds | 35.1 |  |  | <0.01 | z=−3.16 |  | p. 4 ✓ “For the same question, AI-assisted completion times were significantly longer (β=−110.66, SE=35.1, z=−3.16, p<0.01), which contradicted with people’s prediction that AI assistance should speed up the task by more than 2 minutes (β=136.31, SE=14.2, z=9.59, p<0.001).” |  |

*Why est_t2_logic_main is the main estimate:* Main text result for actual completion time on the logic problem.

### est_t2_effort — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_effort_main | main | text | mean difference |  |  |  |  |  |  |  | 0.61 | 0.61 | mean_difference | points | 0.059 |  |  | <0.001 | t=−10.38 |  | p. 4 ✓ “However, the two measurements differ fundamentally: while AI assistance sped up completion of only a few tasks, it reduced mental effort for all tasks — on average, the NASA-TLX average (higher means more effortful) lowered by 0.61 points on a 7-point scale (SE=0.059, t=−10.38, p<0.001).” |  |

*Why est_t2_effort_main is the main estimate:* Main text result for the overall subjective mental effort reduction.

### est_t2_copy_time — In task_2, arm_t2_ai_copy versus arm_t2_ai_nocopy on Actual completion time

*No estimate mapped.*

### est_t2_copy_effort — In task_2, arm_t2_ai_copy versus arm_t2_ai_nocopy on Subjective mental effort (NASA-TLX)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_copy_effort_main | main | text | mean difference |  |  |  |  |  |  |  | 0.14 | 0.14 | mean_difference | points | 0.058 |  |  | <0.05 | z=2.38 |  | p. 4 ✓ “Copying and pasting did not significantly reduce completion time, but it reduced NASA-TLX (average) by 0.14 points (SE=0.058, z=2.38, p<0.05).” |  |

*Why est_t2_copy_effort_main is the main estimate:* Main text result for observational comparison of effort by prompt copying.

### est_t2_time_C1Q1G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q1G1

*No estimate mapped.*

### est_t2_time_C1Q1G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q1G2

*No estimate mapped.*

### est_t2_time_C1Q2G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q2G1

*No estimate mapped.*

### est_t2_time_C1Q2G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q2G2

*No estimate mapped.*

### est_t2_time_C1Q3G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q3G1

*No estimate mapped.*

### est_t2_time_C1Q3G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C1Q3G2

*No estimate mapped.*

### est_t2_time_C2Q1G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q1G1

*No estimate mapped.*

### est_t2_time_C2Q1G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q1G2

*No estimate mapped.*

### est_t2_time_C2Q2G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q2G1

*No estimate mapped.*

### est_t2_time_C2Q2G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q2G2

*No estimate mapped.*

### est_t2_time_C2Q3G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q3G1

*No estimate mapped.*

### est_t2_time_C2Q3G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C2Q3G2

*No estimate mapped.*

### est_t2_time_C3Q1G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q1G1

*No estimate mapped.*

### est_t2_time_C3Q1G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q1G2

*No estimate mapped.*

### est_t2_time_C3Q2G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q2G1

*No estimate mapped.*

### est_t2_time_C3Q2G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q2G2

*No estimate mapped.*

### est_t2_time_C3Q3G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q3G1

*No estimate mapped.*

### est_t2_time_C3Q3G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C3Q3G2

*No estimate mapped.*

### est_t2_time_C4Q1G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q1G1

*No estimate mapped.*

### est_t2_time_C4Q1G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q1G2

*No estimate mapped.*

### est_t2_time_C4Q2G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q2G1

*No estimate mapped.*

### est_t2_time_C4Q2G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q2G2

*No estimate mapped.*

### est_t2_time_C4Q3G1 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q3G1

*No estimate mapped.*

### est_t2_time_C4Q3G2 — In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for C4Q3G2

*No estimate mapped.*

### est_t2_effort_C1Q1G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q1G1

*No estimate mapped.*

### est_t2_effort_C1Q1G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q1G2

*No estimate mapped.*

### est_t2_effort_C1Q2G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q2G1

*No estimate mapped.*

### est_t2_effort_C1Q2G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q2G2

*No estimate mapped.*

### est_t2_effort_C1Q3G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q3G1

*No estimate mapped.*

### est_t2_effort_C1Q3G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C1Q3G2

*No estimate mapped.*

### est_t2_effort_C2Q1G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q1G1

*No estimate mapped.*

### est_t2_effort_C2Q1G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q1G2

*No estimate mapped.*

### est_t2_effort_C2Q2G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q2G1

*No estimate mapped.*

### est_t2_effort_C2Q2G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q2G2

*No estimate mapped.*

### est_t2_effort_C2Q3G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q3G1

*No estimate mapped.*

### est_t2_effort_C2Q3G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C2Q3G2

*No estimate mapped.*

### est_t2_effort_C3Q1G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q1G1

*No estimate mapped.*

### est_t2_effort_C3Q1G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q1G2

*No estimate mapped.*

### est_t2_effort_C3Q2G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q2G1

*No estimate mapped.*

### est_t2_effort_C3Q2G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q2G2

*No estimate mapped.*

### est_t2_effort_C3Q3G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q3G1

*No estimate mapped.*

### est_t2_effort_C3Q3G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C3Q3G2

*No estimate mapped.*

### est_t2_effort_C4Q1G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q1G1

*No estimate mapped.*

### est_t2_effort_C4Q1G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q1G2

*No estimate mapped.*

### est_t2_effort_C4Q2G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q2G1

*No estimate mapped.*

### est_t2_effort_C4Q2G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q2G2

*No estimate mapped.*

### est_t2_effort_C4Q3G1 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q3G1

*No estimate mapped.*

### est_t2_effort_C4Q3G2 — In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX), for C4Q3G2

*No estimate mapped.*

### est_t3_ai_actual_pred — In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_ai_actual_pred_main | main | text | linear mixed-effects model |  |  |  |  |  |  |  | 57.8 | 57.8 | regression_coefficient | seconds | 8.79 |  |  | <0.001 | z=6.57 |  | p. 3 ✓ “We found that people failed to reliably calibrate how much time AI assistance saves (Figure 2): the actual completion time was almost one minute greater than the predicted time (β=57.8, SE=8.79, z=6.57, p<0.001).” |  |

*Why est_t3_ai_actual_pred_main is the main estimate:* Main text result comparing actual to predicted AI time.

### est_t3_indep_actual_pred — In task_3, arm_t3_comp_indep versus arm_t3_pred_indep on Completion time (predicted or actual)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_indep_actual_pred_main | main | text | linear mixed-effects model |  |  |  |  |  |  |  | −2.52 | -2.52 | regression_coefficient | seconds | 8.83 |  | 0.775 |  | z=−0.29 |  | p. 3 ✓ “In stark contrast to the AI assistance condition, we found no significant difference between the actual and predicted completion times in the independent completion condition (β=−2.52, SE=8.83, z=−0.29 ,p=0.775), which suggests that people’s predictions are generally accurate.” |  |

*Why est_t3_indep_actual_pred_main is the main estimate:* Main text result comparing actual to predicted independent time.

### est_t3_ai_actual_pred_easy — In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for Easy

*No estimate mapped.*

### est_t3_ai_actual_pred_diff — In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for Difficult

*No estimate mapped.*

### est_t3_ai_actual_pred_C1 — In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for C1

*No estimate mapped.*

### est_t3_ai_actual_pred_C2 — In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for C2

*No estimate mapped.*

### est_t3_ai_actual_pred_C3 — In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for C3

*No estimate mapped.*

### est_t3_ai_actual_pred_C4 — In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual), for C4

*No estimate mapped.*

### est_t3_indep_actual_pred_C2 — In task_3, arm_t3_comp_indep versus arm_t3_pred_indep on Completion time (predicted or actual), for C2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_indep_actual_pred_C2_main | main | text | linear mixed-effects model |  |  |  |  |  |  |  | 29.2 | 29.2 | regression_coefficient | seconds | 11.7 |  |  | <0.05 | z=2.49 |  | p. 3 ✓ “However, two category-wide differences emerge: participants underestimated their completion time for C2 (β=29.2, SE=11.7, z=2.49, p<0.05) but overestimated for C4 (β=−24.25, SE=11.7, z=−2.07, p<0.05 ).” |  |

*Why est_t3_indep_actual_pred_C2_main is the main estimate:* Main text result for actual vs predicted independent time on C2 tasks.

### est_t3_indep_actual_pred_C4 — In task_3, arm_t3_comp_indep versus arm_t3_pred_indep on Completion time (predicted or actual), for C4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_indep_actual_pred_C4_main | main | text | linear mixed-effects model |  |  |  |  |  |  |  | −24.25 | -24.25 | regression_coefficient | seconds | 11.7 |  |  | <0.05 | z=−2.07 |  | p. 3 ✓ “However, two category-wide differences emerge: participants underestimated their completion time for C2 (β=29.2, SE=11.7, z=2.49, p<0.05) but overestimated for C4 (β=−24.25, SE=11.7, z=−2.07, p<0.05 ).” |  |

*Why est_t3_indep_actual_pred_C4_main is the main estimate:* Main text result for actual vs predicted independent time on C4 tasks.

### Estimands without a number

- est_t1_human_time: Missing beta coefficient (β=17.10) from the transcribed text.
- est_t1_ai_human_time: Missing beta coefficient (β=−51.4) from the transcribed text.
- est_t2_ai_easy: The text states 'no difference ... was found for easy tasks' without printing a number.
- est_t2_copy_time: The text states 'did not significantly reduce completion time' without printing a number.
- est_t3_ai_actual_pred_easy: The text states the speedup illusion holds across difficulty levels without reporting specific numbers.
- est_t3_ai_actual_pred_diff: The text states the speedup illusion holds across difficulty levels without reporting specific numbers.
- est_t3_ai_actual_pred_C1: The text states the speedup illusion holds across all four task categories without reporting specific numbers.
- est_t3_ai_actual_pred_C2: The text states the speedup illusion holds across all four task categories without reporting specific numbers.
- est_t3_ai_actual_pred_C3: The text states the speedup illusion holds across all four task categories without reporting specific numbers.
- est_t3_ai_actual_pred_C4: The text states the speedup illusion holds across all four task categories without reporting specific numbers.
- est_t2_time_C1Q1G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C1Q1G2: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C1Q2G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C1Q2G2: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C1Q3G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C1Q3G2: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C2Q1G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C2Q1G2: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C2Q2G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C2Q2G2: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C2Q3G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C2Q3G2: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C3Q1G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C3Q1G2: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C3Q2G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C3Q2G2: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C3Q3G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C3Q3G2: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C4Q1G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C4Q1G2: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C4Q2G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C4Q2G2: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C4Q3G1: Figure 3 plots the values without printing numerical labels.
- est_t2_time_C4Q3G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C1Q1G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C1Q1G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C1Q2G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C1Q2G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C1Q3G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C1Q3G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C2Q1G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C2Q1G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C2Q2G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C2Q2G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C2Q3G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C2Q3G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C3Q1G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C3Q1G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C3Q2G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C3Q2G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C3Q3G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C3Q3G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C4Q1G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C4Q1G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C4Q2G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C4Q2G2: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C4Q3G1: Figure 3 plots the values without printing numerical labels.
- est_t2_effort_C4Q3G2: Figure 3 plots the values without printing numerical labels.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 4: Difference between prompting time and post-response processing time for C2 tasks.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 1 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1237 (p. 2 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 6 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper investigates the 'speedup illusion' regarding AI assistance across a variety of cognitive tasks." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Prediction of completion times" |
| task_label | "evaluating_classifying" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Participants estimated times without doing the tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Predict independent completion" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "prediction sample" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["US"] (p. 2 ✓) |
| n_arm | 401 (p. 2 ✓) |
| arm_description | "Predict how long it would take to complete the task independently" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Predict human assistance" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "prediction sample" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["US"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Predict how long it would take to complete the task with assistance from another human participant" (p. 2 ✓) |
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
| arm_label | "Predict AI assistance" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "prediction sample" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["US"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Predict how long it would take to complete the task with AI assistance" (p. 2 ✓) |
| arm_notes | "Predictions for an AI-assisted environment." |
| ai_model | null |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Completion of cognitive tasks" |
| task_label | null (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "A bundle of 24 tasks including Information Seeking, Information Processing & Synthesis, Procedural Guidance & Execution, and Content Creation & Transformation." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Independent completion" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "completion sample" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["US"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Complete tasks independently without assistance" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI assistance" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "completion sample" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["US"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Complete tasks with an embedded chat interface with GPT-4o" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Prompts not copied" |
| is_baseline | true |
| control_type | "other" (p. 6 ✓) |
| sample_population | "completion sample" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["US"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Prompts to the AI that were not directly copied from the instructions" (p. 6 ✓) |
| arm_notes | "Subgroup behavioral analysis within the AI arm." |
| ai_model | "GPT-4o" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Prompts copied" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "completion sample" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["US"] (p. 2 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Prompts directly copied and pasted from the instructions" (p. 4 ✓) |
| arm_notes | "Subgroup behavioral analysis within the AI arm." |
| ai_model | "GPT-4o" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Comparison of predicted and actual times" |
| task_label | null (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Pooled analysis comparing predicted versus actual completion times across the entire sample." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Predicted independent time" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "prediction sample" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["US"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Prediction of independent completion time" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Predicted AI time" |
| is_baseline | true |
| control_type | "other" (p. 3 ✓) |
| sample_population | "prediction sample" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["US"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Prediction of AI-assisted completion time" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Actual independent time" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "completion sample" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["US"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Actual completion times in the independent completion condition" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Actual AI time" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "completion sample" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["US"] (p. 2 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Actual completion time in the AI assistance condition" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

3 task(s), 11 arm(s), 26 result row(s) (13 reference-arm rows, 26 marked main). Quotes found: 192/192.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Predicted completion time | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Predicted completion time | full sample |  | main | ✓ |  |  |  | 68.5 | 3.37 | <0.001 | text |
| T1 | C2 |  | Assistance preference | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Assistance preference | full sample |  | main | ✓ |  |  |  | 1.37 | 0.26 | <0.001 | text |
| T1 | C |  | Predicted completion time | low NFC item 3 vs high NFC item 3 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Predicted completion time | low NFC item 3 vs high NFC item 3 |  | main | ✓ |  |  |  | −6.55 | 3.14 | <0.05 | text |
| T1 | C |  | Predicted completion time | low NFC item 4 vs high NFC item 4 |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Predicted completion time | low NFC item 4 vs high NFC item 4 |  | main | ✓ |  |  |  | −6.66 | 3.19 | <0.05 | text |
| T1 | C |  | Predicted completion time | Logic problem |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Predicted completion time | Logic problem |  | main | ✓ |  |  |  | 136.31 | 14.2 | <0.001 | text |
| T2 | C3 |  | Actual completion time | Difficult |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C3 | Actual completion time | Difficult |  | main | ✓ |  |  |  | 26.14 | 11.9 | <0.05 | text |
| T2 | C3 |  | Actual completion time | Logic problem |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C3 | Actual completion time | Logic problem |  | main | ✓ |  |  |  | −110.66 | 35.1 | <0.01 | text |
| T2 | C3 |  | Subjective mental effort (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C3 | Subjective mental effort (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.61 | 0.059 | <0.001 | text |
| T2 | C4 |  | Subjective mental effort (NASA-TLX) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C4 | Subjective mental effort (NASA-TLX) | full sample |  | main | ✓ |  |  |  | 0.14 | 0.058 | <0.05 | text |
| T3 | C6 |  | Completion time (predicted or actual) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T5 | C6 | Completion time (predicted or actual) | full sample |  | main | ✓ |  |  |  | 57.8 | 8.79 | <0.001 | text |
| T3 | C5 |  | Completion time (predicted or actual) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T4 | C5 | Completion time (predicted or actual) | full sample |  | main | ✓ |  |  |  | −2.52 | 8.83 | 0.775 | text |
| T3 | C5 |  | Completion time (predicted or actual) | C2 |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T4 | C5 | Completion time (predicted or actual) | C2 |  | main | ✓ |  |  |  | 29.2 | 11.7 | <0.05 | text |
| T3 | C5 |  | Completion time (predicted or actual) | C4 |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T4 | C5 | Completion time (predicted or actual) | C4 |  | main | ✓ |  |  |  | −24.25 | 11.7 | <0.05 | text |

### Checks: 1 failing, 27 warnings

- **fail** `tasks[2].confidence.complexity` low_confidence: It pools data across multiple different tasks and prediction modes.
- **warn** `tasks[1].arms[2].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[2].arms[1].control_type` other_without_term: control_type is other without a proposed term
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out_t1_pref
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C4 on out_t2_time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C4 on out_t2_effort
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on out_t2_time
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on out_t2_effort
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T4 vs C6 on out_t3_time
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T5 vs C5 on out_t3_time
- **info** `estimates[est_t1_ai_time_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_t1_ai_human_pref_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_t1_nfc3_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_t1_nfc4_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_t1_logic_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_t1_logic_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_t2_ai_diff_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_t2_ai_diff_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_t2_logic_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_t2_logic_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_t2_effort_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_t2_copy_effort_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_t3_ai_actual_pred_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_t3_indep_actual_pred_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_t3_indep_actual_pred_C2_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_t3_indep_actual_pred_C2_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_t3_indep_actual_pred_C4_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_t3_indep_actual_pred_C4_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 11 of 11; outcomes 5 of 5
- estimands: 71 in both runs, 0 only here, 0 only in r2
- estimates: 13 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 8/12, arms 73/88
- design cells over 0 runs and the primary: 92 agree, 21 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.sample_size`: 1237 by 2 of 3 readings; also 836 (1)
- `tasks[0].task_label`: None by 2 of 3 readings; also evaluating_classifying (1)
- `tasks[0].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[0].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[2].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[2].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
- `tasks[0].arms[2].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also other (1)
- `tasks[1].task_structure`: 3 readings, no majority: open_ended (1), closed (1), None (1)
- `tasks[1].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[2].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[1].arms[3].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[1].arms[3].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[2].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[2].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[2].arms[1].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[2].arms[1].ai_role`: 'none' by 2 of 3 readings; also other (1)
- `tasks[2].arms[2].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[2].arms[3].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
