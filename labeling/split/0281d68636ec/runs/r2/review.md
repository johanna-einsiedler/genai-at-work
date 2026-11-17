# Split extraction, a trial — Bringing Everyone to the Table: An Experimental Study of LLM-Facilitated Group Decision Making (0281d68636ec)

Four passes run 2026-11-17 04:49 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 138,417 input and 85,111 output tokens, about $1.30. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Hidden profile task | Groups of 5 decision makers discussed in a chat interface for 10 minutes to select one of three fictional cities to host a sporting event, with information asymmetrically distributed. | 281 groups of 5 decision makers recruited from Prolific | p. 6 ✓ “In this experiment’s hidden profile task, groups were tasked with selecting one of three fictional cities—Eldoron, Myloria, and Cragnio—to host an international sporting event” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | None | No facilitation | Groups of 5 decision makers | 70 | p. 5 ✓ “No facilitation (“None”, N=70 groups), in which a group completed the task without any facilitative support.” | p. 5 ✓ “No facilitation (“None”, N=70 groups), in which a group completed the task without any facilitative support.” |
| C2 | T1 | yes | placebo_tool | Message | A one-time message presented at the beginning of the discussion | Groups of 5 decision makers | 71 | p. 5 ✓ “A one-time message (“Message”, N=71 groups), in which the group was shown a message saying” | p. 5 ✓ “A one-time message (“Message”, N=71 groups), in which the group was shown a message saying “People may have different information” |
| C3 | T1 | yes | no_ai_concurrent | Human | Human facilitation | Groups of 5 decision makers plus 1 human facilitator | 70 | p. 5 ✓ “Human facilitation (“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” | p. 5 ✓ “Human facilitation (“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” |
| T1 | T1 |  |  | LLM | LLM facilitation (GPT-4o) | Groups of 5 decision makers | 70 | p. 5 ✓ “LLM facilitation (“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” | p. 5 ✓ “LLM facilitation (“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total number of facts surfaced by a group | count | up | performance | output_count | productivity_time | worker | GPT-4o annotation of messages | p. 7 ✓ “our pre-registered primary outcome is the volume of information covered within each group, operationalized as the total number of distinct facts mentioned” |
| O2 | Discussion fact density | ratio | up | performance | other | productivity_quality | output | facts surfaced divided by number of messages | p. 8 ✓ “Discussion density, defined as the ratio of facts surfaced to the number of messages sent in the discussion” |
| O3 | Gini coefficient of covered information across options | index | down | performance | dispersion | performance_dispersion | output | calculated from facts surfaced for each option | p. 8 ✓ “we measure the Gini coefficient of the facts surfaced for each of the three options within a group” |
| O4 | Number of overall messages sent by group members | count | neutral | behaviour |  | other | worker | system log | p. 11 ✓ “we detect no significant difference in the average number of overall messages sent by the group members” |
| O5 | Minimum number of new facts added by an individual group member | count | up | performance | output_count | productivity_time | worker | GPT-4o annotation of messages | p. 8 ✓ “measuring the minimum and maximum number of new facts added to the discussion by an individual group member.” |
| O6 | Maximum number of new facts added by an individual group member | count | up | performance | output_count | productivity_time | worker | GPT-4o annotation of messages | p. 8 ✓ “measuring the minimum and maximum number of new facts added to the discussion by an individual group member.” |
| O7 | Group achieved full participation | binary | up | behaviour |  | other | worker | whether every member surfaced at least one new fact | p. 9 ✓ “whether a group achieves full participation, which we define as whether every member has surfaced at least one new fact” |
| O8 | Actual decision made by the group | proportion selecting Eldoron | up | performance | pass_rate | productivity_quality | worker | option reported to be the group's decision by a majority of members | p. 9 ✓ “contrast this normative decision to the actual decision made by the group, defined as the option reported to be the group’s decision” |
| O9 | Decision the group would make under UWLM | proportion selecting Eldoron | up | performance | pass_rate | productivity_quality | output | calculated normative score based on facts surfaced | p. 9 ✓ “define an option’s “normative score” ... and use these scores to find the decision the group would make under a unit-weight linear model” |
| O10 | Mental demand | 1-7 scale | down | subjective |  | secondary_outcome | worker | NASA TLX survey | p. 9 ✓ “The TLX measures perceptions of a workload along six dimensions: mental demand (A), physical demand (B), temporal demand (C)” |
| O11 | Physical demand | 1-7 scale | down | subjective |  | secondary_outcome | worker | NASA TLX survey | p. 9 ✓ “The TLX measures perceptions of a workload along six dimensions: mental demand (A), physical demand (B), temporal demand (C)” |
| O12 | Temporal demand | 1-7 scale | down | subjective |  | secondary_outcome | worker | NASA TLX survey | p. 9 ✓ “The TLX measures perceptions of a workload along six dimensions: mental demand (A), physical demand (B), temporal demand (C)” |
| O13 | Performance | 1-7 scale | up | subjective |  | secondary_outcome | worker | NASA TLX survey | p. 9 ✓ “The TLX measures perceptions of a workload along six dimensions... performance (D), effort (E), and frustration (F).” |
| O14 | Effort | 1-7 scale | down | subjective |  | secondary_outcome | worker | NASA TLX survey | p. 9 ✓ “The TLX measures perceptions of a workload along six dimensions... performance (D), effort (E), and frustration (F).” |
| O15 | Frustration | 1-7 scale | down | subjective |  | secondary_outcome | worker | NASA TLX survey | p. 9 ✓ “The TLX measures perceptions of a workload along six dimensions... performance (D), effort (E), and frustration (F).” |
| O16 | Perceived personal contribution | 1-5 scale | up | subjective |  | secondary_outcome | worker | post-task survey | p. 9 ✓ “four 5-point Likert scale questions intended to capture... participation and inclusion (“I feel that I was able to contribute to the group discussion”)” |
| O17 | Perceived individual influence | 1-5 scale | up | subjective |  | secondary_outcome | worker | post-task survey | p. 10 ✓ “agency (“I feel that I was able to influence the group’s decision”)” |
| O18 | Perceived productivity | 1-5 scale | up | subjective |  | secondary_outcome | worker | post-task survey | p. 10 ✓ “productivity (“The group’s discussion felt productive”)” |
| O19 | Perceived structure | 1-5 scale | up | subjective |  | secondary_outcome | worker | post-task survey | p. 10 ✓ “structure (“The group had a structured way of collecting and summarizing information to reach a decision”).” |
| O20 | Group cohesion | binary | up | subjective |  | secondary_outcome | worker | post-task survey | p. 10 ✓ “measure group cohesion, by asking a binary question of whether the participant would hypothetically prefer to repeat the task with the same group” |
| O21 | Facilitator encouraged sharing | 1-5 scale | up | subjective |  | secondary_outcome | worker | post-task survey | p. 10 ✓ “evaluate the performance of the facilitator, along dimensions of information elicitation (“The facilitator encouraged the group to share information”)” |
| O22 | Facilitator helped summarize | 1-5 scale | up | subjective |  | secondary_outcome | worker | post-task survey | p. 10 ✓ “information synthesis (“The facilitator helped the group summarize the information shared to reach a decision”)” |
| O23 | Facilitator kept group focused | 1-5 scale | up | subjective |  | secondary_outcome | worker | post-task survey | p. 10 ✓ “task focus (“The facilitator was able to keep the group focused on the task”)” |
| O24 | Facilitator was distracting | 1-5 scale | down | subjective |  | secondary_outcome | worker | post-task survey | p. 10 ✓ “distraction and process interruption (“The facilitator was distracting”).” |
| O25 | Preference for future facilitation | categorical | neutral | subjective |  | secondary_outcome | worker | post-task survey | p. 10 ✓ “The facilitator evaluation concludes by asking... “If you were to repeat the task, which type of facilitation would you prefer?”” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C1 on O1, for full sample | p. 11 ✓ “we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”” |
| E2 | T1 | T1 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C2 on O1, for full sample | p. 11 ✓ “Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”; and Δ= 2.47, t(138) = 3.38, p < 0.001” |
| E3 | T1 | T1 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C3 on O1, for full sample | p. 11 ✓ “and Δ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”.” |
| E4 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C1 on O2, for full sample | p. 11 ✓ “LLM-facilitated discussions were more information dense than unfacilitated discussions on average, where density is defined as the ratio of covered facts to the number of non-facilitator messages” |
| E5 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Figure 3 | In T1, T1 versus C1 on O3, for full sample | p. 11 ✓ “decrease in the average Gini coefficient of covered facts for each city (Δ = -0.05, 95% CI [-0.091, -0.009], t(138) = -2.42, p = 0.017; Figure 3C)” |
| E6 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C1 on O4, for full sample | p. 11 ✓ “we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments (F(3,277) = 0.46, p = 0.71)” |
| E7 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C1 on O5, for full sample | p. 12 ✓ “LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation” |
| E8 | T1 | T1 vs C | O5 | groups in which all members contribute at least one fact |  | ai_vs_no_ai |  |  | In T1, T1 versus C1 on O5, for groups in which all members contribute at least one fact | p. 12 ✓ “When restricting to groups in which all members contribute at least one fact, we do not observe differences between treatments in the minimum number of facts shared” |
| E9 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C1 on O6, for full sample | p. 12 ✓ “LLM facilitation increased the minimum number of new facts ... but not the maximum number of new facts shared by an individual” |
| E10 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C1 on O7, for full sample | p. 13 ✓ “while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute” |
| E11 | T1 | T1 vs C2 | O7 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C2 on O7, for full sample | p. 13 ✓ “while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute” |
| E12 | T1 | T1 vs C3 | O7 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C3 on O7, for full sample | p. 13 ✓ “while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute” |
| E13 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C1 on O8, for full sample | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |
| E14 | T1 | T1 vs C2 | O8 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C2 on O8, for full sample | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |
| E15 | T1 | T1 vs C3 | O8 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C3 on O8, for full sample | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |
| E16 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C1 on O9, for full sample | p. 13 ✓ “Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |
| E17 | T1 | T1 vs C2 | O9 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C2 on O9, for full sample | p. 13 ✓ “Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |
| E18 | T1 | T1 vs C3 | O9 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C3 on O9, for full sample | p. 13 ✓ “Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |
| E19 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C1 on O10, for full sample | p. 14 ✓ “group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E20 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C1 on O11, for full sample | p. 14 ✓ “group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E21 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C1 on O12, for full sample | p. 14 ✓ “group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E22 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C1 on O13, for full sample | p. 14 ✓ “group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E23 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C1 on O14, for full sample | p. 14 ✓ “group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E24 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure 5 | In T1, T1 versus C1 on O15, for full sample | p. 14 ✓ “group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E25 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C1 on O16, for full sample | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E26 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C1 on O17, for full sample | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E27 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C1 on O18, for full sample | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E28 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C1 on O19, for full sample | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E29 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C1 on O20, for full sample | p. 14 ✓ “Group cohesion—the mean proportion of group members who said they would want to repeat the task with the same group... ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions” |
| E30 | T1 | T1 vs C3 | O21 | full sample |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C3 on O21, for full sample | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001)” |
| E31 | T1 | T1 vs C3 | O22 | full sample |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C3 on O22, for full sample | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001) and summarization” |
| E32 | T1 | T1 vs C3 | O23 | full sample |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C3 on O23, for full sample | p. 14 ✓ “In both the “Human” and “LLM” conditions, facilitators were rated positively for their ability to elicit information, summarize the discussion, and keep the group on task” |
| E33 | T1 | T1 vs C3 | O24 | full sample |  | ai_vs_no_ai |  | Figure 6 | In T1, T1 versus C3 on O24, for full sample | p. 16 ✓ “Both facilitators were rated as generally non-distracting (Figure 6H), but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001)” |
| E34 | T1 | T1 vs C | O25 | full sample |  | ai_vs_no_ai |  | Figure 7 | In T1, T1 versus C1 on O25, for full sample | p. 16 ✓ “Overall, participants tended to prefer the facilitation style (or lack thereof) they experienced (Figure 7), suggesting that preferences may be shaped by direct experience.” |

## b. The exhibits as printed

### Table 1 (p. 7) — Utility scores for each city (Eldoron, Myloria, Cragnio) by information set.

Cells found on the page: 18/18 (table_cells).

| Information Set | Eldoron | Myloria | Cragnio |
|---|---|---|---|
| Full | 6 | 2 | 0 |
| Blue | 2 | 3 | 1 |
| Green | 1 | 3 | 2 |
| Orange | 2 | 3 | 2 |
| Pink | 1 | 3 | 2 |
| Red | 1 | 3 | 2 |

*Notes:* Table 1. Utility scores for each city (Eldoron, Myloria, Cragnio) by information set. Under full information, Eldoron has the highest utility, whereas individual participant information sets (Blue, Green, Orange, Pink, Red) were manipulated to create a hidden profile favoring Myloria as the most attractive city. Utility scores reflect the sum of valence values assigned to positive (+1), neutral (0), and negative (-1) facts based on a unit-weight linear model (UWLM).

### Figure 1 (p. 8) — Fig. 1. Experimental design. After reading an overview of the task and completing a brief comprehension check, participants were divided into groups of 5 decision makers (and a 6th participant member acting as facilitator, if assigned one) to proceed through the 3 stages of the experiment. (A) First, participants completed a 1-minute icebreaker exercise in which they met their group using the same discussion interface they would use for the main task. (B) After the icebreaker, groups had 10 minutes to complete the hidden profile task, and were randomized to either a control condition with no facilitative support, or one of the three facilitative treatments: “Message”, “Human”, or “LLM”. (C) After the main discussion, each participant completed an exit survey individually, in which they reported the group’s decision and their subjective attitudes towards the task, their group, and the facilitator, if they were assigned one.

Diagram illustrating the workflow of the experiment.

### Figure 2 (p. 9) — Fig. 2. Experiment interface. On the left half of the screen, participants could review the general instructions and the unique set of information available to them about each of the 3 cities. On the right half, the group communicated through a shared chat window; participants could use “@” tags to directly address others, including the facilitator.

Screenshot of the experimental chat interface.

### Figure 3 (p. 12) — Fig. 3. LLM facilitation increased fact sharing volume, density, and breadth during discussion. (A) shows the total number of facts surfaced by a group. (B) shows the density of facts in a conversation (# facts surfaced / # messages, excluding facilitator messages). (C) shows the Gini coefficient of each group’s covered information across each of the three options. Error bars indicate 95% confidence intervals, and may be smaller than the marker. Scatter markers each represent a single group. For readability, border markers in panel (A) indicate points out of the y-axis bounds.

Plots fact volume, density, and breadth by arm.

| label | value |
|---|---|
| A y-axis | 0 |
| A y-axis | 5 |
| A y-axis | 10 |
| A y-axis | 15 |
| A y-axis | 20 |
| A y-axis | 25 |
| A y-axis | 30 |
| B y-axis | 0.0 |
| B y-axis | 0.2 |
| B y-axis | 0.4 |
| B y-axis | 0.6 |
| B y-axis | 0.8 |
| C y-axis | 0.0 |
| C y-axis | 0.2 |
| C y-axis | 0.4 |
| C y-axis | 0.6 |

Numbers found on the page: 16/16.

### Figure 4 (p. 13) — Fig. 4. LLM facilitation increased the minimum individual contribution to fact aggregation. (A) and (B) show the minimum and maximum number of distinct facts surfaced by any individual group member, respectively. Error bars indicate 95% confidence intervals, and may be smaller than the marker. Scatter markers each represent a single group. Fact counts are discrete, but vertical jitter is added for visibility.

Plots min and max fact sharing per individual across experimental conditions.

| label | value |
|---|---|
| A y-axis | 0 |
| A y-axis | 1 |
| A y-axis | 2 |
| A y-axis | 3 |
| A y-axis | 4 |
| B y-axis | 2 |
| B y-axis | 4 |
| B y-axis | 6 |
| B y-axis | 8 |
| B y-axis | 10 |
| B y-axis | 12 |
| B y-axis | 14 |

Numbers found on the page: 12/12.

### Figure 5 (p. 14) — Fig. 5. NASA Task Load Index (TLX). The TLX measures perceptions of a workload along six dimensions: mental demand (A), physical demand (B), temporal demand (C), performance (D), effort (E), and frustration (F). Participants individually answered each question on a discrete scale of 1 (“very little”) to 7 (“very much”). Responses were averaged within each group, and each scatter marker represents a single group. Error bars indicate 95% confidence intervals, and may be smaller than the marker.

Shows group-level subjective workload ratings by condition.

| label | value |
|---|---|
| Average rating within group (x-axis) | 1 |
| Average rating within group (x-axis) | 2 |
| Average rating within group (x-axis) | 3 |
| Average rating within group (x-axis) | 4 |
| Average rating within group (x-axis) | 5 |
| Average rating within group (x-axis) | 6 |
| Average rating within group (x-axis) | 7 |

Numbers found on the page: 7/7.

### Figure 6 (p. 15) — Fig. 6. Subjective evaluations of group dynamics and facilitator effectiveness. Participants were individually asked to evaluate their group (A-D) and facilitator (E-H) by rating their agreement with each statement on a discrete scale of 1 (“strongly disagree”) to 5 (“strongly agree”). Responses were averaged within each group, and each scatter marker represents a single group. Error bars indicate 95% confidence intervals, and may be smaller than the marker.

Depicts survey scores regarding group processes and facilitators.

| label | value |
|---|---|
| Average rating within group (x-axis) | 1 |
| Average rating within group (x-axis) | 2 |
| Average rating within group (x-axis) | 3 |
| Average rating within group (x-axis) | 4 |
| Average rating within group (x-axis) | 5 |

Numbers found on the page: 5/5.

### Figure 7 (p. 15) — Fig. 7. Participant preferences for future facilitation. Participants individually reported their preferred facilitation type if they were to hypothetically repeat the task, grouped in the figure according to their initial facilitation experience (None, Message, Human, or LLM).

Displays counts of future facilitation preferences broken down by initially assigned arm.

| label | value |
|---|---|
| Count (y-axis) | 0 |
| Count (y-axis) | 50 |
| Count (y-axis) | 100 |
| Count (y-axis) | 150 |
| Count (y-axis) | 200 |
| Count (y-axis) | 250 |

Numbers found on the page: 6/6.

### Figure 14 (p. 31) — Fig. 14. Fact polarity evaluation survey: Each survey respondent was individually shown one of the five information sets (Pink, Red, Orange, Blue, Green) and rated the facts it contained from 1 (very negative) to 7 (very positive), with 4 being described as “neutral”. Error bars indicate 95% CIs of the given ratings, and the grey vertical line in each cluster of positive/neutral/negative facts indicates the within-cluster average of average fact ratings across information sets.

Illustrates polarity ratings for facts under varying sets.

| label | value |
|---|---|
| Rated polarity (x-axis) | 1 |
| Rated polarity (x-axis) | 2 |
| Rated polarity (x-axis) | 3 |
| Rated polarity (x-axis) | 4 |
| Rated polarity (x-axis) | 5 |
| Rated polarity (x-axis) | 6 |
| Rated polarity (x-axis) | 7 |

Numbers found on the page: 7/7.

### Numbers stated in the text

- p. 2 ✓ “To investigate these questions, we conducted a pre-registered randomized experiment (AsPredicted #192061) in which 281 groups of five decision makers completed a hidden profile task and were randomly assigned to complete the task either unassisted or with the help of a human facilitator or an LLM facilitator.” — sample size
- p. 5 ✓ “In this pre-registered experiment (AsPredicted #192061), 1,475 participants were recruited from Prolific and randomly assigned into groups of five decision makers (with a sixth participant added as facilitator in one treatment condition).” — sample size and structure
- p. 5 ✓ “All participants resided in the United States and the mean age was 39 years (SD = 12.5), with 54% identifying as male and 45% as female (the remainder declined to answer).” — sample demographics
- p. 5 ✓ “Participants were compensated a flat amount of $3.75 for full completion of the study, and the median hourly compensation rate was $14.40/hr.” — sample compensation
- p. 5 ✓ “Each group was randomly assigned to receive one of four facilitation treatments: (1) No facilitation(“None”, N=70 groups), in which a group completed the task without any facilitative support.” — arm sample size
- p. 5 ✓ “(2) A one-time message(“Message”, N=71 groups), in which the group was shown a message saying “People may have different information about what is being discussed in this meeting, so encourage everyone to share all of the relevant information they have. ”” — arm sample size
- p. 5 ✓ “(3) Human facilitation(“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” — arm sample size
- p. 5 ✓ “(4)LLM facilitation(“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” — arm sample size
- p. 6 ✓ “If the group was assigned to have an LLM facilitator, the LLM sent a message to the group every 90 seconds, in addition to responding every time it was directly addressed by the group; each request sent to the LLM includes the full timestamped transcript preceding the request, as well as general information about meeting objectives, attendees, and time elapsed/remaining.” — arm intervention details
- p. 6 ✓ “Each city was described by 10 different facts, and facts had five categories: weather, tourism, transportation, community, and a miscellaneous category for neutral information that did not plausibly influence the decision to host a sporting event.” — task details
- p. 6 ✓ “Groups begin by spending 1 minute introducing themselves to each other, using the same chat interface they will use for the main decision making task.” — task details
- p. 7 ✓ “After the icebreaker stage, each participant is shown their personal information set, and the group is given 10 minutes to discuss the task.” — task time limit
- p. 7 ✓ “To answer RQ1, our pre-registered primary outcome is the volume of information covered within each group, operationalized as the total number of distinct facts mentioned during the group’s discussion, ranging from 0 to a maximum of 30 total facts.” — outcome metric
- p. 9 ✓ “All 281 groups yielded a clear majority, with 19 groups having a 4-1 split of votes, 8 groups having a 3-2 split, and the remaining groups making unanimous decisions.” — decision outcomes
- p. 10 ✓ “Subjective survey completion rates exceeded 98% for all TLX items, 95% for all group and facilitator Likert and multiple-choice items, and 68% for optional free-text responses.” — survey response rates
- p. 10 ✓ “As pre-registered (AsPredicted #192061), we investigate RQ1 through confirmatory, pairwise, one-sided, independent-samples t-tests of the difference in mean fact coverage between experimental treatments, with sample size chosen based on pilot study data to achieve 70% power in detecting a difference of 2 facts shared at a significance level of 5%.” — statistical power
- p. 11 ✓ “During data collection, 7 groups in each of the “None”, “Message”, and “LLM” conditions and 15 groups in the “Human” condition failed to satisfy the inclusion criteria; one additional group was sampled in the Message condition as a consequence of ensuring equal-probability assignment across treatments.” — sample exclusions
- p. 11 ✓ “While the difference in exclusion rates is not statistically significant (𝜒 2(3, 𝑁= 317) = 4.56, p = 0.21), the higher exclusion rate in the “Human” condition may reflect its larger group size (6 vs. 5), which mechanically increases the probability that at least one participant causes a group’s exclusion.” — exclusion stats
- p. 11 ✓ “As illustrated in Figure 3A, we find that neither the one-time message treatment (Δ = 1.32, t(139) = 1.52, p = 0.066, Benjamini-Hochberg adjusted p = 0.082) nor human facilitation (Δ = 0.43, t(138) = 0.51, unadjusted and B-H adjusted p = 0.31) significantly increased the average number of facts shared relative to no facilitation.” — information sharing effect
- p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”;Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”; andΔ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”.” — information sharing effect
- p. 11 ✓ “To contextualize the observed increase in information coverage with LLM facilitation relative to no facilitation (“LLM” vs. “None”), the effect size (Cohen’s𝑑) is 0.61, indicating a moderate-to-large practical effect of LLM facilitation on information coverage.” — effect size
- p. 11 ✓ “Moreover, the information covered in LLM-facilitated groups may be more evenly distributed among the three candidate cities than in groups with no facilitation, as suggested by the decrease in the average Gini coefficient of covered facts for each city (Δ = -0.05, 95% CI [-0.091, -0.009], t(138) = -2.42, p = 0.017; Figure 3C), hinting that LLM facilitation may encourage groups to more holistically evaluate the decision at hand.” — information breadth effect
- p. 12 ✓ “On average, 25% of a human facilitator’s messages in a discussion directly addressed a group member, while LLM facilitators did so in 68% of the messages they shared within a single discussion; the LLM facilitator directly addressed a group member at least once in every group it interacted with, yet only 77% of human facilitators ever did so.” — facilitator behavior
- p. 12 ✓ “Consistent with these differences in facilitator behavior, LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation (Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003), but not the maximum number of new facts shared by an individual (as illustrated in Figures 4A and 4B, respectively).” — individual contribution effect
- p. 12 ✓ “When restricting to groups in which all members contribute at least one fact, we do not observe differences between treatments in the minimum number of facts shared (F(3,277) = 1.37, p = 0.25), suggesting limited differences in minimum engagement among already-contributing members.” — minimum fact sharing
- p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact (𝜒 2(3, 𝑁= 281) = 8.10, p = 0.044), providing suggestive evidence that gains in information sharing may arise from the extensive margin.” — group contribution rates
- p. 13 ✓ “Defining a group’s collective choice as the option chosen by a majority, Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM; however, these proportions are not statistically distinguishable from one another (𝜒 2(3, 𝑁= 281) = 2.85, p = 0.42).” — optimal choice outcomes
- p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM, yet these differences between treatments are also indistinguishable (𝜒 2(3, 𝑁= 281) = 5.6, p = 0.13).” — theoretical UWLM outcomes
- p. 13 ✓ “Similarly, the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments (𝜒 2(3, 𝑁=281)= 7.52, p = 0.057).” — deviation from UWLM
- p. 13 ✓ “As estimated by a multinomial logit model with Myloria (the “bait”) as the baseline option, the odds of choosing Eldoron (the optimal option) increased as its score increased (𝛽= 0.395, 95% CI [0.245, 0.545], p < 0.001) and decreased with increasing Myloria score (𝛽=− 0.734, 95% CI [-0.919, -0.548], p < 0.001), while the score of Cragnio did not influence this contrast (𝛽= 0.054, 95% CI [-0.170, 0.279], p = 0.64).” — option choice odds
- p. 13 ✓ “Similarly, the odds of choosing Cragnio increased as its score increased (𝛽= 0.417, 95% CI [0.136, 0.698], p = 0.004) and decreased with increasing Myloria score (𝛽=− 0.649, 95% CI [-0.843, -0.455], p < 0.001), while the score of Eldoron did not influence this contrast (𝛽=− 0.043, 95% CI [-0.236, 0.150], p = 0.66).” — alternative choice odds
- p. 14 ✓ “Group cohesion—the mean proportion of group members who said they would want to repeat the task with the same group, as opposed to a random group—ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions (F(3,277) = 0.21, p = 0.89).” — group cohesion effect
- p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001) and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001), which was echoed in free-text feedback: 102 participants (across 57 of 70 LLM-facilitated groups) commented positively on elicitation and/or summarization.” — facilitator evaluation
- p. 16 ✓ “Both facilitators were rated as generally non-distracting (Figure 6H), but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001), with participants describing recurring issues such as repetitive interventions, disrupted flow, and a sense of being rushed.” — distraction evaluation
- p. 19 ✓ “To this end, we release our dataset capturing 14,343 messages shared by 1,475 participants across 281 groups, providing a rich resource for researchers studying facilitative technologies and group decision-making.” — published dataset size
- p. 24 ✓ “Participants who completed all steps of the study, including the exit survey, were paid a flat rate of $3.75 USD.” — participant compensation
- p. 24 ✓ “As pre-registered, data was collected until the pre-registered count of 70 valid groups per experimental condition was met, with the exception of the “Message” treatment, for which 71 valid groups were collected as a consequence of ensuring that groups could be assigned to any treatment with equal probability.” — sampling strategy
- p. 26 ✓ “Of the 26 scheduled LLM interventions that did not occur, 15 were skipped because the last message in the discussion had been sent by the LLM, 6 were skipped because the group had not begun discussing yet, and 5 were due to actual API failure.” — skipped interventions
- p. 26 ✓ “Out of 114 direct queries made by groups to the LLM, only 1 request had an API failure.” — API failure rate
- p. 28 ✓ “As in “Grogan Air”, there is a total of 30 facts, with 10 facts describing each of the three options (Eldoron, Myloria, and Cragnio) with each individual group member’s information set including a subset of 14-15 facts.” — task information structure
- p. 28 ✓ “Out of 30 facts, 25 were rated as “dealbreakers” by less than 5% of respondents, with the most “dealbreaking” fact being “In the past, residents have complained about noise from large events”, as rated by 17% of respondents; in aggregate, these results suggest the absence of overwhelmingly influential facts.” — fact rating results
- p. 28 ✓ “The LLM’s fact detection performance was validated against a set of 5 randomly selected group transcripts manually labeled with mentioned facts by the authors; this validation set included a total of 272 messages, 177 of which included no facts, 70 of which included 1 fact, and 25 of which included more than 1 fact.” — validation sample size
- p. 28 ✓ “The lists of facts detected by the humans and LLM annotator match exactly in 95% of the 272 test cases; all 14 cases in which the annotators differed involved a single fact that the human annotator detected as an implicit mention, while the LLM annotator did not.” — validation accuracy
- p. 30 ✓ “Out of 1,133 messages sent by facilitators, only 2 fail this checksum.” — annotation verification

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C1 on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | text | Raw difference in means |  |  |  |  |  |  |  | 2.9 | 2.9 | mean_difference |  |  |  |  | < 0.001 | t(138) = 3.58 |  | p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”” |  |
| est_E1_d | supporting | text | Cohen's d |  |  |  |  |  |  |  | 0.61 | 0.61 | standardized_difference |  |  |  |  |  |  |  | p. 11 ✓ “To contextualize the observed increase in information coverage with LLM facilitation relative to no facilitation (“LLM” vs. “None”), the effect size (Cohen’s𝑑) is 0.61” |  |

*Why est_E1_main is the main estimate:* Primary estimate of the effect of LLM facilitation on information sharing reported in the text.

### E2 — In T1, T1 versus C2 on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | text | Raw difference in means |  |  |  |  |  |  |  | 1.58 | 1.58 | mean_difference |  |  |  | 0.021 |  | t(139) = 2.1 |  | p. 11 ✓ “Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”” |  |

*Why est_E2_main is the main estimate:* Main estimate reported in text for T1 versus C2.

### E3 — In T1, T1 versus C3 on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | text | Raw difference in means |  |  |  |  |  |  |  | 2.47 | 2.47 | mean_difference |  |  |  |  | < 0.001 | t(138) = 3.38 |  | p. 11 ✓ “Δ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”” |  |

*Why est_E3_main is the main estimate:* Main estimate reported in text for T1 versus C3.

### E4 — In T1, T1 versus C1 on O2, for full sample

*No estimate mapped.*

### E5 — In T1, T1 versus C1 on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_main | main | text | Raw difference in means |  |  |  |  |  |  |  | -0.05 | -0.05 | mean_difference |  |  | [-0.091, -0.009] | 0.017 |  | t(138) = -2.42 |  | p. 11 ✓ “Moreover, the information covered in LLM-facilitated groups may be more evenly distributed among the three candidate cities than in groups with no facilitation, as suggested by the decrease in the average Gini coefficient of covered facts for each city (Δ = -0.05, 95% CI [-0.091, -0.009], t(138) = -2.42, p = 0.017; Figure 3C)” |  |

*Why est_E5_main is the main estimate:* Main effect of AI on breadth of information across options, reported in the text.

### E6 — In T1, T1 versus C1 on O4, for full sample

*No estimate mapped.*

### E7 — In T1, T1 versus C1 on O5, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_main | main | text | Raw difference in means |  |  |  |  |  |  |  | 0.41 | 0.41 | mean_difference |  |  | [0.145, 0.684] | 0.003 |  | t(138) = 3.04 |  | p. 12 ✓ “Consistent with these differences in facilitator behavior, LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation (Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003)” |  |

*Why est_E7_main is the main estimate:* Main estimate in text for the effect on individual contribution (minimum facts added).

### E8 — In T1, T1 versus C1 on O5, for groups in which all members contribute at least one fact

*No estimate mapped.*

### E9 — In T1, T1 versus C1 on O6, for full sample

*No estimate mapped.*

### E10 — In T1, T1 versus C1 on O7, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_main | main | text | Levels per arm |  | 39 |  |  | 61 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact (𝜒 2(3, 𝑁= 281) = 8.10, p = 0.044)” |  |

*Why est_E10_main is the main estimate:* Main estimate of group full participation in the text.

### E11 — In T1, T1 versus C2 on O7, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_main | main | text | Levels per arm |  | 44 |  |  | 61 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact (𝜒 2(3, 𝑁= 281) = 8.10, p = 0.044)” |  |

*Why est_E11_main is the main estimate:* Main estimate of group full participation in the text.

### E12 — In T1, T1 versus C3 on O7, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_main | main | text | Levels per arm |  | 47 |  |  | 61 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact (𝜒 2(3, 𝑁= 281) = 8.10, p = 0.044)” |  |

*Why est_E12_main is the main estimate:* Main estimate of group full participation in the text.

### E13 — In T1, T1 versus C1 on O8, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_main | main | text | Levels per arm |  | 31 |  |  | 23 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 13 ✓ “Defining a group’s collective choice as the option chosen by a majority, Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |  |

*Why est_E13_main is the main estimate:* Main estimate of actual choice outcomes reported in the text.

### E14 — In T1, T1 versus C2 on O8, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_main | main | text | Levels per arm |  | 21 |  |  | 23 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 13 ✓ “Defining a group’s collective choice as the option chosen by a majority, Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |  |

*Why est_E14_main is the main estimate:* Main estimate of actual choice outcomes reported in the text.

### E15 — In T1, T1 versus C3 on O8, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_main | main | text | Levels per arm |  | 30 |  |  | 23 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 13 ✓ “Defining a group’s collective choice as the option chosen by a majority, Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |  |

*Why est_E15_main is the main estimate:* Main estimate of actual choice outcomes reported in the text.

### E16 — In T1, T1 versus C1 on O9, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_main | main | text | Levels per arm |  | 60 |  |  | 63 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |  |

*Why est_E16_main is the main estimate:* Main estimate of theoretical choices under UWLM reported in the text.

### E17 — In T1, T1 versus C2 on O9, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_main | main | text | Levels per arm |  | 48 |  |  | 63 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |  |

*Why est_E17_main is the main estimate:* Main estimate of theoretical choices under UWLM reported in the text.

### E18 — In T1, T1 versus C3 on O9, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_main | main | text | Levels per arm |  | 47 |  |  | 63 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |  |

*Why est_E18_main is the main estimate:* Main estimate of theoretical choices under UWLM reported in the text.

### E19 — In T1, T1 versus C1 on O10, for full sample

*No estimate mapped.*

### E20 — In T1, T1 versus C1 on O11, for full sample

*No estimate mapped.*

### E21 — In T1, T1 versus C1 on O12, for full sample

*No estimate mapped.*

### E22 — In T1, T1 versus C1 on O13, for full sample

*No estimate mapped.*

### E23 — In T1, T1 versus C1 on O14, for full sample

*No estimate mapped.*

### E24 — In T1, T1 versus C1 on O15, for full sample

*No estimate mapped.*

### E25 — In T1, T1 versus C1 on O16, for full sample

*No estimate mapped.*

### E26 — In T1, T1 versus C1 on O17, for full sample

*No estimate mapped.*

### E27 — In T1, T1 versus C1 on O18, for full sample

*No estimate mapped.*

### E28 — In T1, T1 versus C1 on O19, for full sample

*No estimate mapped.*

### E29 — In T1, T1 versus C1 on O20, for full sample

*No estimate mapped.*

### E30 — In T1, T1 versus C3 on O21, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_main | main | text | Raw difference in means |  |  |  |  |  |  |  | 0.41 | 0.41 | mean_difference |  |  | [0.22, 0.6] |  | < 0.001 | t(138) = 4.18 |  | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001) and summarization” |  |

*Why est_E30_main is the main estimate:* Main evaluation comparing facilitator types, as reported in the text.

### E31 — In T1, T1 versus C3 on O22, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_main | main | text | Raw difference in means |  |  |  |  |  |  |  | 0.59 | 0.59 | mean_difference |  |  | [0.39, 0.79] |  | < 0.001 | t(138) = 5.87 |  | p. 16 ✓ “and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001)” |  |

*Why est_E31_main is the main estimate:* Main evaluation comparing facilitator types, as reported in the text.

### E32 — In T1, T1 versus C3 on O23, for full sample

*No estimate mapped.*

### E33 — In T1, T1 versus C3 on O24, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_main | main | text | Raw difference in means |  |  |  |  |  |  |  | 0.38 | 0.38 | mean_difference |  |  | [0.21, 0.56] |  | < 0.001 | t(138) = 4.29 |  | p. 16 ✓ “Both facilitators were rated as generally non-distracting (Figure 6H), but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001)” |  |

*Why est_E33_main is the main estimate:* Main evaluation comparing facilitator types, as reported in the text.

### E34 — In T1, T1 versus C1 on O25, for full sample

*No estimate mapped.*

### Estimands without a number

- E4: The quote mentioning effect size for density is present in the main text but was missing from the list of printed text sentences in pass b, leaving it unmatched here.
- E6: The quote for the overall number of messages is similarly present in the main text but omitted from the list of text sentences in pass b.
- E8: The text describes an F-statistic for the subgroup analysis but states no estimated effect size or means.
- E9: Figure 4B illustrates max fact counts but lacks printed numerical values, and no text quote states the effect.
- E19: Figure 5 visualizes TLX ratings but does not print any numerical value.
- E20: Figure 5 visualizes TLX ratings but does not print any numerical value.
- E21: Figure 5 visualizes TLX ratings but does not print any numerical value.
- E22: Figure 5 visualizes TLX ratings but does not print any numerical value.
- E23: Figure 5 visualizes TLX ratings but does not print any numerical value.
- E24: Figure 5 visualizes TLX ratings but does not print any numerical value.
- E25: Figure 6 visualizes survey responses but lacks printed values.
- E26: Figure 6 visualizes survey responses but lacks printed values.
- E27: Figure 6 visualizes survey responses but lacks printed values.
- E28: Figure 6 visualizes survey responses but lacks printed values.
- E29: The text lists proportions for the Message and Human groups, but fails to provide a value or pairwise contrast for the LLM group compared to None.
- E32: Figure 6 visualizes evaluations but does not print any precise number for task focus, and no text quote states it.
- E34: Figure 7 plots preferences but prints no numerical value for the contrast between arms.

### Effect estimates in the exhibits that belong to no estimand

- text, (p. 13): The proportion of groups who would have chosen Eldoron under UWLM but did not actually do so across treatments.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "team" (p. 10 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1475 (p. 5 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| incentivized | "no" (p. 5 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The unit of analysis is the group of five decision makers, but sample size is measured in total human participants (1475)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Hidden profile task" |
| task_label | "evaluation_selection" (p. 6 ✓) |
| soc_major_group | "11" (p. 30 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "A hidden profile task where groups of 5 participants deliberate to choose a city based on distributed information. One arm uses a sixth human participant as facilitator." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "None" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "participants were recruited from Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 70 (p. 5 ✓) |
| arm_description | "No facilitation" (p. 5 ✓) |
| arm_notes | "70 groups of 5 decision makers equals 350 participants." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Message" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 5 ✓) |
| sample_population | "participants were recruited from Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 71 (p. 5 ✓) |
| arm_description | "A one-time message presented at the beginning of the discussion" (p. 5 ✓) |
| arm_notes | "71 groups of 5 decision makers equals 355 participants." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "participants were recruited from Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 70 (p. 5 ✓) |
| arm_description | "Human facilitation" (p. 5 ✓) |
| arm_notes | "70 groups of 5 decision makers plus 1 human facilitator per group equals 420 participants." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "LLM" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "participants were recruited from Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 70 (p. 5 ✓) |
| arm_description | "LLM facilitation (GPT-4o)" (p. 5 ✓) |
| arm_notes | "70 groups of 5 decision makers equals 350 participants." |
| ai_model | "GPT-4o (gpt-4o-2024-08-06)" (p. 25 ✓) |
| ai_role | "other" [proposed: active chat facilitator] (p. 5 ✓) |
| is_agentic | false (p. 25 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 35 result row(s) (17 reference-arm rows, 34 marked main). Quotes found: 108/108.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total number of facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total number of facts surfaced by a group | full sample |  | main | ✓ |  |  |  | 2.9 |  | < 0.001 | text |
| T1 | T1 | C | Total number of facts surfaced by a group | full sample |  | supporting |  |  |  |  | 0.61 |  |  | text |
| T1 | C2 |  | Total number of facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Total number of facts surfaced by a group | full sample |  | main | ✓ |  |  |  | 1.58 |  | 0.021 | text |
| T1 | C3 |  | Total number of facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Total number of facts surfaced by a group | full sample |  | main | ✓ |  |  |  | 2.47 |  | < 0.001 | text |
| T1 | C |  | Gini coefficient of covered information across options | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Gini coefficient of covered information across options | full sample |  | main | ✓ |  |  |  | -0.05 |  | 0.017 | text |
| T1 | C |  | Minimum number of new facts added by an individual group member | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Minimum number of new facts added by an individual group member | full sample |  | main | ✓ |  |  |  | 0.41 |  | 0.003 | text |
| T1 | C |  | Group achieved full participation | full sample |  | reference | ✓ |  | 39 |  |  |  |  | text |
| T1 | T1 | C | Group achieved full participation | full sample |  | main | ✓ |  | 61 |  |  |  |  | text |
| T1 | C2 |  | Group achieved full participation | full sample |  | reference | ✓ |  | 44 |  |  |  |  | text |
| T1 | T1 | C2 | Group achieved full participation | full sample |  | main | ✓ |  | 61 |  |  |  |  | text |
| T1 | C3 |  | Group achieved full participation | full sample |  | reference | ✓ |  | 47 |  |  |  |  | text |
| T1 | T1 | C3 | Group achieved full participation | full sample |  | main | ✓ |  | 61 |  |  |  |  | text |
| T1 | C |  | Actual decision made by the group | full sample |  | reference | ✓ |  | 31 |  |  |  |  | text |
| T1 | T1 | C | Actual decision made by the group | full sample |  | main | ✓ |  | 23 |  |  |  |  | text |
| T1 | C2 |  | Actual decision made by the group | full sample |  | reference | ✓ |  | 21 |  |  |  |  | text |
| T1 | T1 | C2 | Actual decision made by the group | full sample |  | main | ✓ |  | 23 |  |  |  |  | text |
| T1 | C3 |  | Actual decision made by the group | full sample |  | reference | ✓ |  | 30 |  |  |  |  | text |
| T1 | T1 | C3 | Actual decision made by the group | full sample |  | main | ✓ |  | 23 |  |  |  |  | text |
| T1 | C |  | Decision the group would make under UWLM | full sample |  | reference | ✓ |  | 60 |  |  |  |  | text |
| T1 | T1 | C | Decision the group would make under UWLM | full sample |  | main | ✓ |  | 63 |  |  |  |  | text |
| T1 | C2 |  | Decision the group would make under UWLM | full sample |  | reference | ✓ |  | 48 |  |  |  |  | text |
| T1 | T1 | C2 | Decision the group would make under UWLM | full sample |  | main | ✓ |  | 63 |  |  |  |  | text |
| T1 | C3 |  | Decision the group would make under UWLM | full sample |  | reference | ✓ |  | 47 |  |  |  |  | text |
| T1 | T1 | C3 | Decision the group would make under UWLM | full sample |  | main | ✓ |  | 63 |  |  |  |  | text |
| T1 | C3 |  | Facilitator encouraged sharing | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Facilitator encouraged sharing | full sample |  | main | ✓ |  |  |  | 0.41 |  | < 0.001 | text |
| T1 | C3 |  | Facilitator helped summarize | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Facilitator helped summarize | full sample |  | main | ✓ |  |  |  | 0.59 |  | < 0.001 | text |
| T1 | C3 |  | Facilitator was distracting | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Facilitator was distracting | full sample |  | main | ✓ |  |  |  | 0.38 |  | < 0.001 | text |

### Checks: 0 failing, 42 warnings

- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O25
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O20
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O25
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O20
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O12
