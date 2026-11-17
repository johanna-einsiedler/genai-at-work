# Split extraction, a trial — Cognitive offloading and the speedup illusion in human-AI interaction (ad557585ae81)

Four passes run 2026-11-18 00:46 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 67,127 input and 51,167 output tokens, about $0.75. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Completion of cognitive tasks | Participants completed 24 cognitive tasks spanning four categories (Information Seeking, Information Processing & Synthesis, Procedural Guidance & Execution, Content Creation & Transformation) and two difficulty levels. (A separate prediction sample of 401 participants predicted completion times to establish a 'speedup illusion'; as they did not use AI, their predictions are not listed as outcomes). | 836 US adults from Prolific | p. 2 ✓ “In the completion sample, participants were randomly assigned to complete tasks either independently or with AI assistance.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Independent completion | Completed tasks independently without AI assistance. | US adults from Prolific |  |  | p. 2 ✓ “In the completion sample, participants were randomly assigned to complete tasks either independently or with AI assistance.” |
| T1 | T1 |  |  | AI assistance | Completed tasks with an embedded chat interface with GPT-4o. | US adults from Prolific |  |  | p. 2 ✓ “For the AI assistance condition, we provided an embedded chat interface with GPT-4o on the task page that participants could interact with.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Actual completion time | seconds | down | performance | duration | productivity_time | worker | Hidden timer recording the completion time for each task. | p. 2 ✓ “We used a hidden timer to record the completion time for each task.” |
| O2 | Subjective mental effort | points on a 7-point scale | down | subjective |  | secondary_outcome | worker | 5-question version of the NASA-TLX | p. 2 ✓ “After the completion of each task, participants answered the 5-question version of the NASA-TLX, a measure of subjective effort” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Completion of cognitive tasks, AI assistance versus Independent completion on Actual completion time, for full sample. | p. 1 ✓ “Furthermore, while AI assistance did not reduce actual completion times, it reduced people’s experienced subjective effort.” |
| E2 | T1 | T1 vs C | O1 | difficult tasks |  | ai_vs_no_ai |  |  | In Completion of cognitive tasks, AI assistance versus Independent completion on Actual completion time, for difficult tasks. | p. 3 ✓ “task completion with AI assistance was faster by 26.14 seconds (SE=11.9, z=2.19, p<0.05) on difficult tasks” |
| E3 | T1 | T1 vs C | O1 | easy tasks |  | ai_vs_no_ai |  |  | In Completion of cognitive tasks, AI assistance versus Independent completion on Actual completion time, for easy tasks. | p. 3 ✓ “no difference between independent completion time and AI-assisted completion time was found for easy tasks.” |
| E4 | T1 | T1 vs C | O1 | each of the 24 individual tasks |  | ai_vs_no_ai |  | Figure 3 | In Completion of cognitive tasks, AI assistance versus Independent completion on Actual completion time, for each of the 24 individual tasks. | p. 5 ✓ “The difference between the two conditions per task in terms of time (left) and NASA-TLX (right), ordered by effect size.” |
| E5 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In Completion of cognitive tasks, AI assistance versus Independent completion on Subjective mental effort, for full sample. | p. 4 ✓ “while AI assistance sped up completion of only a few tasks, it reduced mental effort for all tasks — on average, the NASA-TLX average” |
| E6 | T1 | T1 vs C | O2 | each of the 24 individual tasks |  | ai_vs_no_ai |  | Figure 3 | In Completion of cognitive tasks, AI assistance versus Independent completion on Subjective mental effort, for each of the 24 individual tasks. | p. 5 ✓ “The difference between the two conditions per task in terms of time (left) and NASA-TLX (right), ordered by effect size.” |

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

### E1 — In Completion of cognitive tasks, AI assistance versus Independent completion on Actual completion time, for full sample.

*No estimate mapped.*

### E2 — In Completion of cognitive tasks, AI assistance versus Independent completion on Actual completion time, for difficult tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | text | Linear mixed-effect model for difficult tasks |  |  |  |  |  |  |  | 26.14 | 26.14 | mean_difference | seconds | 11.9 |  |  | <0.05 | z=2.19 |  | p. 3 ✓ “We found that while the speedup illusion existed across all tasks, AI assistance only made difficult tasks faster, and not easy ones: task completion with AI assistance was faster by 26.14 seconds (SE=11.9,z=2.19,p<0.05) on difficult tasks” |  |

*Why est_E2_1 is the main estimate:* The only reported estimate for the effect of AI assistance on completion time for difficult tasks.

### E3 — In Completion of cognitive tasks, AI assistance versus Independent completion on Actual completion time, for easy tasks.

*No estimate mapped.*

### E4 — In Completion of cognitive tasks, AI assistance versus Independent completion on Actual completion time, for each of the 24 individual tasks.

*No estimate mapped.*

### E5 — In Completion of cognitive tasks, AI assistance versus Independent completion on Subjective mental effort, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | text | Comparison of NASA-TLX scores |  |  |  |  |  |  |  | 0.61 | 0.61 | mean_difference | points | 0.059 |  |  | <0.001 | t=−10.38 |  | p. 4 ✓ “while AI assistance sped up completion of only a few tasks, it reduced mental effort for all tasks — on average, the NASA-TLX average (higher means more effortful) lowered by 0.61 points on a 7-point scale (SE=0.059,t=−10.38,p<0.001).” |  |

*Why est_E5_1 is the main estimate:* The only reported estimate for the effect of AI assistance on subjective mental effort across all tasks.

### E6 — In Completion of cognitive tasks, AI assistance versus Independent completion on Subjective mental effort, for each of the 24 individual tasks.

*No estimate mapped.*

### Estimands without a number

- E1: Figure 2 presents actual completion times graphically, but no numbers are printed for the difference or levels.
- E3: The text states 'no difference between independent completion time and AI-assisted completion time was found for easy tasks' without providing a numerical estimate.
- E4: Figure 3 plots the completion time differences for individual tasks but does not print the numerical values.
- E6: Figure 3 plots the NASA-TLX effect for individual tasks but does not print the numerical values.

### Effect estimates in the exhibits that belong to no estimand

- text, Our model reveals that people expect AI assistance to reduce task completion times by 68.5 seconds (β=68.5,SE=3.37,z=20.34,p<0.001).: Difference between predicted completion times for independent and AI-assisted conditions
- text, the actual completion time was almost one minute greater than the predicted time (β=57.8,SE=8.79,z=6.57,p<0.001).: Difference between actual and predicted completion times in the AI assistance condition
- text, we found no significant difference between the actual and predicted completion times in the independent completion condition (β=−2.52,SE=8.83,z=−0.29 ,p=0.775): Difference between actual and predicted completion times in the independent completion condition
- text, For the same question, AI-assisted completion times were significantly longer (β=−110.66,SE=35.1,z=−3.16,p<0.01): Difference in completion time between AI-assisted and independent conditions for the logic problem
- text, Copying and pasting did not significantly reduce completion time, but it reduced NASA-TLX (average) by 0.14 points (SE=0.058,z=2.38, p<0.05).: Effect of copying and pasting prompts on subjective mental effort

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
| sample_size | 836 (p. 2 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| incentivized | "not_stated" (p. 6 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper includes a prediction sample (N=401) and a completion sample (N=836). The sample size is coded as 836 because the prediction sample did not use AI and only predicted times, while the completion sample is where the actual effect of AI on task completion was assessed." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Completion of cognitive tasks" |
| task_label | "other" [proposed: mixed cognitive tasks] (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "A set of 24 cognitive tasks grouped into 4 categories, split into easy and hard." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Independent completion" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "representative sample of the US adult population" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Completed tasks independently without AI assistance." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI assistance" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "representative sample of the US adult population" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Completed tasks with an embedded chat interface with GPT-4o." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 4 result row(s) (2 reference-arm rows, 4 marked main). Quotes found: 46/46.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Actual completion time | difficult tasks |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Actual completion time | difficult tasks |  | main | ✓ |  |  |  | 26.14 | 11.9 | <0.05 | text |
| T1 | C |  | Subjective mental effort | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Subjective mental effort | full sample |  | main | ✓ |  |  |  | 0.61 | 0.059 | <0.001 | text |

### Checks: 0 failing, 0 warnings

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 2 of 2
- estimands: 6 in both runs, 0 only here, 0 only in r2
- estimates: 2 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 33 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
