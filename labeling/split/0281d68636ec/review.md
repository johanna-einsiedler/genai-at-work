# Split extraction, a trial — Bringing Everyone to the Table: An Experimental Study of LLM-Facilitated Group Decision Making (0281d68636ec)

Four passes run 2026-11-02 06:58 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 140,852 input and 75,827 output tokens, about $1.19. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Hidden profile task (city selection) | Groups of 5 decision makers completed a hidden profile task where they had to choose one of three fictional cities (Eldoron, Myloria, and Cragnio) to host a sporting event based on distributed information. | 281 groups (1,475 participants) recruited from Prolific | p. 5 ✓ “In this pre-registered experiment (AsPredicted #192061), 1,475 participants were recruited from Prolific and randomly assigned into groups of five decision makers” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | None | No facilitative support. | Groups of 5 decision makers | 70 | p. 5 ✓ “No facilitation (“None”, N=70 groups), in which a group completed the task without any facilitative support.” | p. 5 ✓ “No facilitation (“None”, N=70 groups), in which a group completed the task without any facilitative support.” |
| T1 | T1 |  |  | Message | A one-time message shown at the beginning of deliberation. | Groups of 5 decision makers | 71 | p. 5 ✓ “A one-time message (“Message”, N=71 groups), in which the group was shown a message saying “People may have different information about what is being discussed in this meeting, so encourage everyone to share all of the relevant information they have.”” | p. 5 ✓ “A one-time message (“Message”, N=71 groups), in which the group was shown a message saying “People may have different information about what is being discussed in this meeting, so encourage everyone to share all of the relevant information they have.”” |
| T2 | T1 |  |  | Human | A sixth human participant was added to the group to act as a facilitator. | Groups of 5 decision makers plus 1 human facilitator | 70 | p. 5 ✓ “Human facilitation (“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” | p. 5 ✓ “Human facilitation (“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” |
| T3 | T1 |  |  | LLM | An LLM (GPT-4o) acted as a facilitator. | Groups of 5 decision makers | 70 | p. 5 ✓ “LLM facilitation (“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” | p. 5 ✓ “LLM facilitation (“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total number of facts surfaced by a group | Count | up | performance | output_count | productivity_time | output | Messages annotated by GPT-4o to identify distinct facts mentioned | p. 7 ✓ “our pre-registered primary outcome is the volume of information covered within each group, operationalized as the total number of distinct facts mentioned during the group’s discussion” |
| O2 | Discussion fact density | Ratio | up | performance | other | other | output | Ratio of facts surfaced to the number of non-facilitator messages | p. 8 ✓ “Discussion density, defined as the ratio of facts surfaced to the number of messages sent in the discussion (excluding facilitator messages)” |
| O3 | Gini coefficient of covered facts across options | Gini coefficient | down | performance | dispersion | performance_dispersion | output | Gini coefficient of the facts surfaced for each of the three options | p. 8 ✓ “To understand the impact of facilitation on option exploration, we measure the Gini coefficient of the facts surfaced for each of the three options within a group” |
| O4 | Minimum number of new facts shared by any member | Count | up | behaviour |  | other | worker | The minimum number of new facts added to the discussion by an individual group member | p. 8 ✗ “Within each group, we measure the upper and lower bounds of individual engagement by measuring the minimum and maximum number of new facts added to the discussion by an individual group member.” |
| O5 | Maximum number of new facts shared by any member | Count | up | behaviour |  | other | worker | The maximum number of new facts added to the discussion by an individual group member | p. 8 ✗ “Within each group, we measure the upper and lower bounds of individual engagement by measuring the minimum and maximum number of new facts added to the discussion by an individual group member.” |
| O6 | Full participation rate | Share of groups | up | behaviour |  | other | worker | Whether every member has surfaced at least one new fact not previously mentioned | p. 9 ✓ “A distinct but related measure is whether a group achieves full participation, which we define as whether every member has surfaced at least one new fact not previously mentioned in the discussion.” |
| O7 | Selection of the optimal option (Eldoron) | Share of groups | up | performance | pass_rate | productivity_quality | output | The option reported to be the group’s decision by a majority of its members | p. 9 ✓ “We contrast this normative decision to the actual decision made by the group, defined as the option reported to be the group’s decision by a majority of its members, excluding human facilitators.” |
| O8 | Deviation from UWLM-optimal decision | Share of groups | down | performance | pass_rate | productivity_quality | output | Proportion of groups who would have chosen Eldoron under UWLM but did not actually do so | p. 13 ✓ “the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments” |
| O9 | NASA TLX: Mental demand | Score (1-7) | down | subjective |  | secondary_outcome | worker | Self-reported on a 7-point scale, averaged across group members | p. 9 ✓ “subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| O10 | NASA TLX: Physical demand | Score (1-7) | down | subjective |  | secondary_outcome | worker | Self-reported on a 7-point scale, averaged across group members | p. 9 ✓ “subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| O11 | NASA TLX: Temporal demand | Score (1-7) | down | subjective |  | secondary_outcome | worker | Self-reported on a 7-point scale, averaged across group members | p. 9 ✓ “subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| O12 | NASA TLX: Performance | Score (1-7) | up | subjective |  | secondary_outcome | worker | Self-reported on a 7-point scale, averaged across group members | p. 9 ✓ “subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| O13 | NASA TLX: Effort | Score (1-7) | down | subjective |  | secondary_outcome | worker | Self-reported on a 7-point scale, averaged across group members | p. 9 ✓ “subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| O14 | NASA TLX: Frustration | Score (1-7) | down | subjective |  | secondary_outcome | worker | Self-reported on a 7-point scale, averaged across group members | p. 9 ✓ “subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| O15 | Perceived contribution to the group discussion | Score (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale, averaged within group | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively)” |
| O16 | Perceived influence over the decision | Score (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale, averaged within group | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively)” |
| O17 | Perceived productivity of the discussion | Score (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale, averaged within group | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively)” |
| O18 | Perceived structure in collecting and summarizing information | Score (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale, averaged within group | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively)” |
| O19 | Group cohesion (desire to repeat task with same group) | Share of members | up | subjective |  | secondary_outcome | worker | Binary question of whether the participant would prefer to repeat the task with the same group, averaged | p. 10 ✓ “The final item of the group evaluation intended to measure group cohesion, by asking a binary question of whether the participant would hypothetically prefer to repeat the task with the same group or a new, random group.” |
| O20 | Facilitator encouraged sharing information | Score (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale, averaged within group | p. 10 ✓ “four 5-point Likert scale questions to evaluate the performance of the facilitator, along dimensions of information elicitation (“The facilitator encouraged the group to share information”), information synthesis (“The facilitator helped the group summarize the information shared to reach a decision”), task focus (“The facilitator was able to keep the group focused on the task”), and distraction and process interruption (“The facilitator was distracting”).” |
| O21 | Facilitator helped summarize the information | Score (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale, averaged within group | p. 10 ✓ “four 5-point Likert scale questions to evaluate the performance of the facilitator, along dimensions of information elicitation (“The facilitator encouraged the group to share information”), information synthesis (“The facilitator helped the group summarize the information shared to reach a decision”), task focus (“The facilitator was able to keep the group focused on the task”), and distraction and process interruption (“The facilitator was distracting”).” |
| O22 | Facilitator kept the group focused on the task | Score (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale, averaged within group | p. 10 ✓ “four 5-point Likert scale questions to evaluate the performance of the facilitator, along dimensions of information elicitation (“The facilitator encouraged the group to share information”), information synthesis (“The facilitator helped the group summarize the information shared to reach a decision”), task focus (“The facilitator was able to keep the group focused on the task”), and distraction and process interruption (“The facilitator was distracting”).” |
| O23 | Facilitator was distracting | Score (1-5) | down | subjective |  | secondary_outcome | worker | Self-reported agreement on a 5-point Likert scale, averaged within group | p. 10 ✓ “four 5-point Likert scale questions to evaluate the performance of the facilitator, along dimensions of information elicitation (“The facilitator encouraged the group to share information”), information synthesis (“The facilitator helped the group summarize the information shared to reach a decision”), task focus (“The facilitator was able to keep the group focused on the task”), and distraction and process interruption (“The facilitator was distracting”).” |
| O24 | Overall messages sent by group members | Count | neutral | behaviour |  | other | worker | Average number of overall messages sent by the group members (excluding the facilitators) | p. 11 ✓ “we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Figure 3 | In the hidden profile task, LLM facilitation versus no facilitation on total facts shared. | p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”” |
| E2 | T1 | T1 vs C | O1 | full sample |  | other | itt | Figure 3 | In the hidden profile task, Message versus no facilitation on total facts shared. | p. 11 ✓ “As illustrated in Figure 3A, we find that neither the one-time message treatment (Δ = 1.32, t(139) = 1.52, p = 0.066, Benjamini-Hochberg adjusted p = 0.082) nor human facilitation (Δ = 0.43, t(138) = 0.51, unadjusted and B-H adjusted p = 0.31) significantly increased the average number of facts shared relative to no facilitation.” |
| E3 | T1 | T2 vs C | O1 | full sample |  | other | itt | Figure 3 | In the hidden profile task, Human versus no facilitation on total facts shared. | p. 11 ✓ “As illustrated in Figure 3A, we find that neither the one-time message treatment (Δ = 1.32, t(139) = 1.52, p = 0.066, Benjamini-Hochberg adjusted p = 0.082) nor human facilitation (Δ = 0.43, t(138) = 0.51, unadjusted and B-H adjusted p = 0.31) significantly increased the average number of facts shared relative to no facilitation.” |
| E4 | T1 | T3 vs T1 | O1 | full sample |  | ai_vs_no_ai | itt | Figure 3 | In the hidden profile task, LLM facilitation versus Message on total facts shared. | p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”; Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”; and Δ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”.” |
| E5 | T1 | T3 vs T2 | O1 | full sample |  | ai_vs_no_ai | itt | Figure 3 | In the hidden profile task, LLM facilitation versus Human on total facts shared. | p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”; Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”; and Δ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”.” |
| E6 | T1 | T3 vs C | O24 | full sample |  | ai_vs_no_ai | itt |  | In the hidden profile task, LLM facilitation versus no facilitation on overall messages sent. | p. 11 ✓ “Despite LLM facilitators eliciting more facts from groups, we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments (F(3,277) = 0.46, p = 0.71)” |
| E7 | T1 | T3 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Figure 3 | In the hidden profile task, LLM facilitation versus no facilitation on discussion fact density. | p. 11 ✓ “and find that LLM-facilitated discussions were more information dense than unfacilitated discussions on average, where density is defined as the ratio of covered facts to the number of non-facilitator messages in the discussion (Δ = 0.067, 95% CI [0.025, 0.109], t(138) = 3.17, p = 0.002; see Figure 3B)” |
| E8 | T1 | T3 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Figure 3 | In the hidden profile task, LLM facilitation versus no facilitation on Gini coefficient of covered facts. | p. 11 ✓ “Moreover, the information covered in LLM-facilitated groups may be more evenly distributed among the three candidate cities than in groups with no facilitation, as suggested by the decrease in the average Gini coefficient of covered facts for each city” |
| E9 | T1 | T3 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Figure 4 | In the hidden profile task, LLM facilitation versus no facilitation on minimum individual contribution. | p. 12 ✓ “Consistent with these differences in facilitator behavior, LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation (Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003), but not the maximum number of new facts shared by an individual (as illustrated in Figures 4A and 4B, respectively).” |
| E10 | T1 | T3 vs C | O4 | groups where all members contribute |  | ai_vs_no_ai | itt |  | In the hidden profile task, LLM facilitation versus no facilitation on minimum individual contribution for groups with full participation. | p. 12 ✓ “When restricting to groups in which all members contribute at least one fact, we do not observe differences between treatments in the minimum number of facts shared (F(3,277) = 1.37, p = 0.25)” |
| E11 | T1 | T3 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Figure 4 | In the hidden profile task, LLM facilitation versus no facilitation on maximum individual contribution. | p. 12 ✓ “Consistent with these differences in facilitator behavior, LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation (Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003), but not the maximum number of new facts shared by an individual (as illustrated in Figures 4A and 4B, respectively).” |
| E12 | T1 | T3 vs C | O6 | full sample |  | ai_vs_no_ai | itt |  | In the hidden profile task, LLM facilitation versus no facilitation on full participation rate. | p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact (χ2(3, N= 281) = 8.10, p = 0.044)” |
| E13 | T1 | T3 vs C | O7 | full sample |  | ai_vs_no_ai | itt |  | In the hidden profile task, LLM facilitation versus no facilitation on optimal decision rate. | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM; however, these proportions are not statistically distinguishable from one another (χ2(3, N= 281) = 2.85, p = 0.42).” |
| E14 | T1 | T3 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 5 | In the hidden profile task, LLM facilitation versus no facilitation on mental demand. | p. 14 ✓ “As measured by the NASA TLX, group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E15 | T1 | T3 vs C | O10 | full sample |  | ai_vs_no_ai | itt | Figure 5 | In the hidden profile task, LLM facilitation versus no facilitation on physical demand. | p. 14 ✓ “As measured by the NASA TLX, group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E16 | T1 | T3 vs C | O11 | full sample |  | ai_vs_no_ai | itt | Figure 5 | In the hidden profile task, LLM facilitation versus no facilitation on temporal demand. | p. 14 ✓ “As measured by the NASA TLX, group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E17 | T1 | T3 vs C | O12 | full sample |  | ai_vs_no_ai | itt | Figure 5 | In the hidden profile task, LLM facilitation versus no facilitation on perceived performance. | p. 14 ✓ “As measured by the NASA TLX, group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E18 | T1 | T3 vs C | O13 | full sample |  | ai_vs_no_ai | itt | Figure 5 | In the hidden profile task, LLM facilitation versus no facilitation on effort. | p. 14 ✓ “As measured by the NASA TLX, group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E19 | T1 | T3 vs C | O14 | full sample |  | ai_vs_no_ai | itt | Figure 5 | In the hidden profile task, LLM facilitation versus no facilitation on frustration. | p. 14 ✓ “As measured by the NASA TLX, group-level mean responses (averaging across members within each group) indicate that sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E20 | T1 | T3 vs C | O15 | full sample |  | ai_vs_no_ai | itt | Figure 6 | In the hidden profile task, LLM facilitation versus no facilitation on perceived personal contribution. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E21 | T1 | T3 vs C | O16 | full sample |  | ai_vs_no_ai | itt | Figure 6 | In the hidden profile task, LLM facilitation versus no facilitation on individual influence over the decision. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E22 | T1 | T3 vs C | O17 | full sample |  | ai_vs_no_ai | itt | Figure 6 | In the hidden profile task, LLM facilitation versus no facilitation on perceived productivity. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E23 | T1 | T3 vs C | O18 | full sample |  | ai_vs_no_ai | itt | Figure 6 | In the hidden profile task, LLM facilitation versus no facilitation on perceived structure. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E24 | T1 | T3 vs C | O19 | full sample |  | ai_vs_no_ai | itt |  | In the hidden profile task, LLM facilitation versus no facilitation on group cohesion. | p. 14 ✓ “Group cohesion—the mean proportion of group members who said they would want to repeat the task with the same group, as opposed to a random group—ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions (F(3,277) = 0.21, p = 0.89).” |
| E25 | T1 | T3 vs T2 | O20 | full sample |  | ai_vs_no_ai | itt | Figure 6 | In the hidden profile task, LLM facilitation versus Human facilitation on elicitation rating. | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001) and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001)” |
| E26 | T1 | T3 vs T2 | O21 | full sample |  | ai_vs_no_ai | itt | Figure 6 | In the hidden profile task, LLM facilitation versus Human facilitation on summarization rating. | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001) and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001)” |
| E27 | T1 | T3 vs T2 | O23 | full sample |  | ai_vs_no_ai | itt | Figure 6 | In the hidden profile task, LLM facilitation versus Human facilitation on distracting rating. | p. 16 ✓ “Both facilitators were rated as generally non-distracting (Figure 6H), but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001)” |
| E28 | T1 | T3 vs T2 | O22 | full sample |  | ai_vs_no_ai | itt | Figure 6 | In the hidden profile task, LLM facilitation versus Human facilitation on ability to keep the group on task. | p. 14 ✓ “In both the “Human” and “LLM” conditions, facilitators were rated positively for their ability to elicit information, summarize the discussion, and keep the group on task (Figure 6E-G, respectively).” |
| E29 | T1 | T3 vs C | O8 | full sample |  | ai_vs_no_ai | itt |  | In the hidden profile task, LLM facilitation versus no facilitation on deviation from UWLM-optimal decision. | p. 13 ✓ “Similarly, the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments (χ2(3, N=281)= 7.52, p = 0.057).” |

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

*Notes:* Under full information, Eldoron has the highest utility, whereas individual participant information sets (Blue, Green, Orange, Pink, Red) were manipulated to create a hidden profile favoring Myloria as the most attractive city. Utility scores reflect the sum of valence values assigned to positive (+1), neutral (0), and negative (-1) facts based on a unit-weight linear model (UWLM).

### Figure 1 (p. 8) — Experimental design.

Flowchart showing experimental design stages.

### Figure 2 (p. 9) — Experiment interface.

Screenshot of the participant interface showing personal briefs and chat window.

### Figure 3 (p. 12) — LLM facilitation increased fact sharing volume, density, and breadth during discussion.

Scatter plots of total facts surfaced, discussion fact density, and Gini coefficient of coverage across options.

### Figure 4 (p. 13) — LLM facilitation increased the minimum individual contribution to fact aggregation.

Scatter plots of minimum and maximum number of distinct facts surfaced by any individual group member.

### Figure 5 (p. 14) — NASA Task Load Index (TLX).

Scatter plots showing perceived workload dimensions across different facilitation types.

### Figure 6 (p. 15) — Subjective evaluations of group dynamics and facilitator effectiveness.

Scatter plots of subjective ratings evaluating the group and the facilitator.

### Figure 7 (p. 15) — Participant preferences for future facilitation.

Bar chart of participants' preferred facilitation type for a hypothetical repeat task.

### Figure 8 (p. 24) — Prolific recruitment text

Screenshot of study details on the Prolific platform.

### Figure 9 (p. 25) — Initial information sharing message

Screenshot of the initial reminder prompt in the chat window.

### Figure 10 (p. 26) — Information sharing message moving to the top of the conversation

Screenshot showing the prompt transitioning as participants chat.

### Figure 11 (p. 26) — The human facilitator’s interface

Screenshot of the specific layout the human facilitator sees.

### Figure 12 (p. 29) — Hidden profile task information distribution:

Grid detailing the list of facts for the 3 cities and their distribution among participants.

### Figure 13 (p. 30) — Fact rating survey instructions

Screenshot of instructions given to the validation survey participants.

### Figure 14 (p. 31) — Fact polarity evaluation survey:

Scatter plot showing the average polarity ratings for individual facts across the three cities.

### Numbers stated in the text

- p. 2 ✓ “To investigate these questions, we conducted a pre-registered randomized experiment (AsPredicted #192061) in which 281 groups of five decision makers completed a hidden profile task and were randomly assigned to complete the task either unassisted or with the help of a human facilitator or an LLM facilitator.” — Sample size and random assignment into arms
- p. 5 ✓ “In this pre-registered experiment (AsPredicted #192061), 1,475 participants were recruited from Prolific and randomly assigned into groups of five decision makers (with a sixth participant added as facilitator in one treatment condition).” — Sample size
- p. 5 ✓ “All participants resided in the United States and the mean age was 39 years (SD = 12.5), with 54% identifying as male and 45% as female (the remainder declined to answer).” — Sample demographics
- p. 5 ✓ “Participants were compensated a flat amount of $3.75 for full completion of the study, and the median hourly compensation rate was $14.40/hr.” — Study compensation
- p. 5 ✓ “(1) No facilitation(“None”, N=70 groups), in which a group completed the task without any facilitative support.” — Control arm sample size
- p. 5 ✓ “(2) A one-time message(“Message”, N=71 groups), in which the group was shown a message saying “People may have different information about what is being discussed in this meeting, so encourage everyone to share all of the relevant information they have. ”” — One-time message arm sample size
- p. 5 ✓ “(3) Human facilitation(“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” — Human facilitation arm sample size
- p. 5 ✓ “(4)LLM facilitation(“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” — LLM facilitation arm sample size
- p. 6 ✓ “If the group was assigned to have an LLM facilitator, the LLM sent a message to the group every 90 seconds, in addition to responding every time it was directly addressed by the group; each request sent to the LLM includes the full timestamped transcript preceding the request, as well as general information about meeting objectives, attendees, and time elapsed/remaining.” — LLM intervention interval
- p. 6 ✓ “In this experiment’s hidden profile task, groups were tasked with selecting one of three fictional cities—Eldoron, Myloria, and Cragnio—to host an international sporting event akin to the Olympics.” — Task description
- p. 6 ✓ “Each city was described by 10 different facts, and facts had five categories: weather, tourism, transportation, community, and a miscellaneous category for neutral information that did not plausibly influence the decision to host a sporting event.” — Number of facts per option
- p. 6 ✓ “Under full information and a unit-weight linear model (UWLM) of utility [22] which assigns a score of 1 to positive facts, 0 to neutral facts, and -1 to negative facts, Eldoron is the most favorable option with a total score of 6, followed by Myloria with a score of 2, and Cragnio with a score of 0.” — Option utility scores
- p. 6 ✓ “Groups begin by spending 1 minute introducing themselves to each other, using the same chat interface they will use for the main decision making task.” — Icebreaker duration
- p. 7 ✓ “After the icebreaker stage, each participant is shown their personal information set, and the group is given 10 minutes to discuss the task.” — Decision-making task duration
- p. 7 ✓ “To answer RQ1, our pre-registered primary outcome is the volume of information covered within each group, operationalized as the total number of distinct facts mentioned during the group’s discussion, ranging from 0 to a maximum of 30 total facts.” — Outcome range definition
- p. 9 ✓ “All 281 groups yielded a clear majority, with 19 groups having a 4-1 split of votes, 8 groups having a 3-2 split, and the remaining groups making unanimous decisions.” — Vote splits across groups
- p. 10 ✓ “Subjective survey completion rates exceeded 98% for all TLX items, 95% for all group and facilitator Likert and multiple-choice items, and 68% for optional free-text responses.” — Survey completion rates
- p. 10 ✓ “As pre-registered (AsPredicted #192061), we investigate RQ1 through confirmatory, pairwise, one-sided, independent-samples t-tests of the difference in mean fact coverage between experimental treatments, with sample size chosen based on pilot study data to achieve 70% power in detecting a difference of 2 facts shared at a significance level of 5%.” — Power analysis sample size planning
- p. 11 ✓ “Given the sensitivity of the decision-making task to private information that may be lost to a group if a participant leaves the study, our pre-registered inclusion criteria are that each participant sends at least one message, the group collectively sends at least 10 messages, and that all participants submit the task completion code (displayed at the end of the study) on Prolific.” — Inclusion criteria
- p. 11 ✓ “Groups were sampled from Prolific until the pre-registered count of 70 valid groups per experimental condition was met.” — Sampling target per condition
- p. 11 ✓ “During data collection, 7 groups in each of the “None”, “Message”, and “LLM” conditions and 15 groups in the “Human” condition failed to satisfy the inclusion criteria; one additional group was sampled in the Message condition as a consequence of ensuring equal-probability assignment across treatments.” — Exclusion rates by arm
- p. 11 ✓ “While the difference in exclusion rates is not statistically significant (𝜒 2(3, 𝑁= 317) = 4.56, p = 0.21), the higher exclusion rate in the “Human” condition may reflect its larger group size (6 vs. 5), which mechanically increases the probability that at least one participant causes a group’s exclusion.” — Analysis of exclusion rate differences
- p. 11 ✓ “As illustrated in Figure 3A, we find that neither the one-time message treatment (Δ = 1.32, t(139) = 1.52, p = 0.066, Benjamini-Hochberg adjusted p = 0.082) nor human facilitation (Δ = 0.43, t(138) = 0.51, unadjusted and B-H adjusted p = 0.31) significantly increased the average number of facts shared relative to no facilitation.” — Effect of one-time message and human facilitation on fact sharing
- p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”;Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”; andΔ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”.” — Effect of LLM facilitation on information sharing
- p. 11 ✓ “To contextualize the observed increase in information coverage with LLM facilitation relative to no facilitation (“LLM” vs. “None”), the effect size (Cohen’s𝑑) is 0.61, indicating a moderate-to-large practical effect of LLM facilitation on information coverage.” — Effect size of LLM facilitation on information coverage
- p. 11 ✓ “Despite LLM facilitators eliciting more facts from groups, we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments (F(3,277) = 0.46, p = 0.71)” — Message count difference
- p. 11 ✓ “...and find that LLM-facilitated discussions were more information dense than unfacilitated discussions on average, where density is defined as the ratio of covered facts to the number of non-facilitator messages in the discussion ( Δ = 0.067, 95% CI [0.025, 0.109], t(138) = 3.17, p = 0.002; see Figure 3B)...” — Information density difference
- p. 11 ✓ “Moreover, the information covered in LLM-facilitated groups may be more evenly distributed among the three candidate cities than in groups with no facilitation, as suggested by the decrease in the average Gini coefficient of covered facts for each city (Δ = -0.05, 95% CI [-0.091, -0.009], t(138) = -2.42, p = 0.017; Figure 3C), hinting that LLM facilitation may encourage groups to more holistically evaluate the decision at hand.” — Effect on Gini coefficient of covered facts
- p. 11 ✓ “Human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages (by design, as detailed in Appendix D; t(138) = 2.74, p = 0.007), yet the average human facilitator message was much shorter with a length of 9 words, compared to the average LLM Proc. ACM Hum.-Comput. Interact., Vol. 10, No. 6, Article CSCW059” — Frequency and length of facilitator messages
- p. 12 ✓ “On average, 25% of a human facilitator’s messages in a discussion directly addressed a group member, while LLM facilitators did so in 68% of the messages they shared within a single discussion; the LLM facilitator directly addressed a group member at least once in every group it interacted with, yet only 77% of human facilitators ever did so.” — Facilitator direct engagement rates
- p. 12 ✓ “Consistent with these differences in facilitator behavior, LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation (Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003), but not the maximum number of new facts shared by an individual (as illustrated in Figures 4A and 4B, respectively).” — Effect on minimum new facts shared
- p. 12 ✓ “When restricting to groups in which all members contribute at least one fact, we do not observe differences between treatments in the minimum number of facts shared (F(3,277) = 1.37, p = 0.25), suggesting limited differences in minimum engagement among already-contributing members.” — Minimum number of facts shared in all-contributing groups
- p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact (𝜒 2(3, 𝑁= 281) = 8.10, p = 0.044), providing suggestive evidence that gains in information sharing may arise from the extensive margin.” — Proportion of groups achieving full contribution
- p. 13 ✓ “Defining a group’s collective choice as the option chosen by a majority, Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM; however, these proportions are not statistically distinguishable from one another (𝜒 2(3, 𝑁= 281) = 2.85, p = 0.42).” — Proportion of groups choosing optimal choice
- p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM, yet these differences between treatments are also indistinguishable (𝜒 2(3, 𝑁= 281) = 5.6, p = 0.13).” — Expected choices under UWLM model
- p. 13 ✓ “Similarly, the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments (𝜒 2(3, 𝑁=281)= 7.52, p = 0.057).” — Deviations from UWLM expectation across treatments
- p. 13 ✓ “As estimated by a multinomial logit model with Myloria (the “bait”) as the baseline option, the odds of choosing Eldoron (the optimal option) increased as its score increased (𝛽= 0.395, 95% CI [0.245, 0.545], p < 0.001) and decreased with increasing Myloria score (𝛽=− 0.734, 95% CI [-0.919, -0.548], p < 0.001), while the score of Cragnio did not influence this contrast (𝛽= 0.054, 95% CI [-0.170, 0.279], p = 0.64).” — Multinomial logit model of odds of choosing Eldoron
- p. 13 ✓ “Similarly, the odds of choosing Cragnio increased as its score increased (𝛽= 0.417, 95% CI [0.136, 0.698], p = 0.004) and decreased with increasing Myloria score (𝛽=− 0.649, 95% CI [-0.843, -0.455], p < 0.001), while the score of Eldoron did not influence this contrast (𝛽=− 0.043, 95% CI [-0.236, 0.150], p = 0.66).” — Multinomial logit model of odds of choosing Cragnio
- p. 14 ✓ “CSCW059:14 Alsobay et al. of the alternative city by 86% (vs. Eldoron) and 56% (vs. Cragnio), suggesting that group decisions are more strongly associated with information about Myloria than with information about the other options” — Relative influence of Myloria score on decisions
- p. 14 ✓ “Group cohesion—the mean proportion of group members who said they would want to repeat the task with the same group, as opposed to a random group— ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions (F(3,277) = 0.21, p = 0.89).” — Group cohesion proportions across conditions
- p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001) and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001), which was echoed in free-text feedback: 102 participants (across 57 of 70 LLM-facilitated groups) commented positively on elicitation and/or summarization.” — Group ratings of LLM vs Human facilitator
- p. 16 ✓ “Both facilitators were rated as generally non-distracting (Figure 6H), but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001), with participants describing recurring issues such as repetitive interventions, disrupted flow, and a sense of being rushed.” — Group ratings of facilitator distraction
- p. 19 ✓ “To this end, we release our dataset capturing 14,343 messages shared by 1,475 participants across 281 groups, providing a rich resource for researchers studying facilitative technologies and group decision-making.” — Published dataset size
- p. 24 ✓ “A total of 1,475 participants were recruited from Prolific through the platform’s standard sample, filtered to those from the United States with self-declared fluency in English, more than 50 previous submissions to Prolific, and a submission acceptance rate greater than 95%; the exact recruitment text is shown in Figure 8.” — Participant recruitment criteria
- p. 24 ✓ “Participants who completed all steps of the study, including the exit survey, were paid a flat rate of $3.75 USD.” — Study compensation amount
- p. 25 ✓ “To implement the LLM facilitation condition, we configured the experimental platform to automatically query GPT-4o (gpt-4o-2024-08-06) every 90 seconds during the 10-minute decision-making task (i.e., at the 1.5, 3, 4.5, 6, 7.5, and 9 minute marks, for a total of 6 queries over the duration of the task).” — LLM query frequency
- p. 25 ✗ “Across 70 groups in the “LLM” condition, with an expected total of 420 scheduled queries, only 26 LLM queries were skipped or failed, with 48 groups experiencing 6 LLM interventions (as intended), 18 groups experiencing 5 interventions, and 4 groups experiencing 4 interventions.” — Number of actual LLM queries vs scheduled
- p. 27 ✓ “Of the 26 scheduled LLM interventions that did not occur, 15 were skipped because the last message in the discussion had been sent by the LLM, 6 were skipped because the group had not begun discussing yet, and 5 were due to actual API failure.” — Reasons for skipped LLM interventions
- p. 27 ✓ “Out of 114 direct queries made by groups to the LLM, only 1 request had an API failure.” — Failure rate for direct LLM queries
- p. 28 ✓ “As in “Grogan Air”, there is a total of 30 facts, with 10 facts describing each of the three options (Eldoron, Myloria, and Cragnio) with each individual group member’s information set including a subset of 14-15 facts.” — Number of facts in task
- p. 28 ✓ “To validate whether these facts were perceived as intended, 119 Prolific participants (who did not participate in the main experiment) were randomly assigned to one of the five information sets, presented with the same instructions provided in the main experiment, and asked to rate each fact on a Likert scale of 1 (“very negative”) to 7 (“very positive”), with 4 labeled as “Neutral”” — Fact validation sample and scale
- p. 28 ✓ “Out of 30 facts, 25 were rated as “dealbreakers” by less than 5% of respondents, with the most “dealbreaking” fact being “In the past, residents have complained about noise from large events”, as rated by 17% of respondents; in aggregate, these results suggest the absence of overwhelmingly influential facts.” — Dealbreaker ratings for facts
- p. 28 ✓ “The LLM’s fact detection performance was validated against a set of 5 randomly selected group transcripts manually labeled with mentioned facts by the authors; this validation set included a total of 272 messages, 177 of which included no facts, 70 of which included 1 fact, and 25 of which included more than 1 fact.” — Validation set for LLM fact detection
- p. 28 ✓ “The lists of facts detected by the humans and LLM annotator match exactly in 95% of the 272 test cases; all 14 cases in which the annotators differed involved a single fact that the human annotator detected as an implicit mention, while the LLM annotator did not.” — LLM fact detection accuracy against human annotators
- p. 30 ✓ “Out of 1,133 messages sent by facilitators, only 2 fail this checksum.” — Facilitator message fact detection validation

## c. The estimates mapped to the estimands

### E1 — In the hidden profile task, LLM facilitation versus no facilitation on total facts shared.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 2.9 | 2.9 | mean_difference | facts |  |  |  | < 0.001 | t(138) = 3.58 |  | p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”” |  |
| E1_2 | supporting | text | Cohen's d |  |  |  |  |  |  |  | 0.61 | 0.61 | standardized_difference | SDs |  |  |  |  |  |  | p. 11 ✓ “To contextualize the observed increase in information coverage with LLM facilitation relative to no facilitation (“LLM” vs. “None”), the effect size (Cohen’s𝑑) is 0.61” |  |

*Why E1_1 is the main estimate:* Primary estimate of the main effect reported in the text

### E2 — In the hidden profile task, Message versus no facilitation on total facts shared.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 1.32 | 1.32 | mean_difference | facts |  |  | 0.066 |  | t(139) = 1.52 |  | p. 11 ✓ “As illustrated in Figure 3A, we find that neither the one-time message treatment (Δ = 1.32, t(139) = 1.52, p = 0.066, Benjamini-Hochberg adjusted p = 0.082)” |  |

*Why E2_1 is the main estimate:* Primary estimate of the effect in the text

### E3 — In the hidden profile task, Human versus no facilitation on total facts shared.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 0.43 | 0.43 | mean_difference | facts |  |  | 0.31 |  | t(138) = 0.51 |  | p. 11 ✓ “nor human facilitation (Δ = 0.43, t(138) = 0.51, unadjusted and B-H adjusted p = 0.31) significantly increased the average number of facts shared relative to no facilitation.” |  |

*Why E3_1 is the main estimate:* Primary estimate of the effect in the text

### E4 — In the hidden profile task, LLM facilitation versus Message on total facts shared.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ= 1.58 | 1.58 | mean_difference | facts |  |  | 0.021 |  | t(139) = 2.1 |  | p. 11 ✓ “Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”” |  |

*Why E4_1 is the main estimate:* Primary estimate of the effect in the text

### E5 — In the hidden profile task, LLM facilitation versus Human on total facts shared.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ= 2.47 | 2.47 | mean_difference | facts |  |  |  | < 0.001 | t(138) = 3.38 |  | p. 11 ✓ “andΔ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”” |  |

*Why E5_1 is the main estimate:* Primary estimate of the effect in the text

### E6 — In the hidden profile task, LLM facilitation versus no facilitation on overall messages sent.

*No estimate mapped.*

### E7 — In the hidden profile task, LLM facilitation versus no facilitation on discussion fact density.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 0.067 | 0.067 | mean_difference | ratio |  | [0.025, 0.109] | 0.002 |  | t(138) = 3.17 |  | p. 11 ✓ “ratio of covered facts to the number of non-facilitator messages in the discussion ( Δ = 0.067, 95% CI [0.025, 0.109], t(138) = 3.17, p = 0.002; see Figure 3B)” |  |

*Why E7_1 is the main estimate:* Primary estimate of the effect in the text

### E8 — In the hidden profile task, LLM facilitation versus no facilitation on Gini coefficient of covered facts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = -0.05 | -0.05 | mean_difference | Gini coefficient |  | [-0.091, -0.009] | 0.017 |  | t(138) = -2.42 |  | p. 11 ✓ “decrease in the average Gini coefficient of covered facts for each city (Δ = -0.05, 95% CI [-0.091, -0.009], t(138) = -2.42, p = 0.017; Figure 3C)” |  |

*Why E8_1 is the main estimate:* Primary estimate of the effect in the text

### E9 — In the hidden profile task, LLM facilitation versus no facilitation on minimum individual contribution.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 0.41 | 0.41 | mean_difference | facts |  | [0.145, 0.684] | 0.003 |  | t(138) = 3.04 |  | p. 12 ✓ “LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation (Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003)” |  |

*Why E9_1 is the main estimate:* Primary estimate of the effect in the text

### E10 — In the hidden profile task, LLM facilitation versus no facilitation on minimum individual contribution for groups with full participation.

*No estimate mapped.*

### E11 — In the hidden profile task, LLM facilitation versus no facilitation on maximum individual contribution.

*No estimate mapped.*

### E12 — In the hidden profile task, LLM facilitation versus no facilitation on full participation rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | text | Difference in proportions |  | 39 |  |  | 61 |  |  |  |  |  | percent |  |  | 0.044 |  | 𝜒 2(3, 𝑁= 281) = 8.10 |  | p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact (𝜒 2(3, 𝑁= 281) = 8.10, p = 0.044)” |  |

*Why E12_1 is the main estimate:* Only estimate of full participation rate effect provided in the text

### E13 — In the hidden profile task, LLM facilitation versus no facilitation on optimal decision rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | text | Difference in proportions |  | 31 |  |  | 23 |  |  |  |  |  | percent |  |  | 0.42 |  | 𝜒 2(3, 𝑁= 281) = 2.85 |  | p. 13 ✓ “Defining a group’s collective choice as the option chosen by a majority, Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM; however, these proportions are not statistically distinguishable from one another (𝜒 2(3, 𝑁= 281) = 2.85, p = 0.42).” |  |

*Why E13_1 is the main estimate:* Only estimate of optimal decision rate effect provided in the text

### E14 — In the hidden profile task, LLM facilitation versus no facilitation on mental demand.

*No estimate mapped.*

### E15 — In the hidden profile task, LLM facilitation versus no facilitation on physical demand.

*No estimate mapped.*

### E16 — In the hidden profile task, LLM facilitation versus no facilitation on temporal demand.

*No estimate mapped.*

### E17 — In the hidden profile task, LLM facilitation versus no facilitation on perceived performance.

*No estimate mapped.*

### E18 — In the hidden profile task, LLM facilitation versus no facilitation on effort.

*No estimate mapped.*

### E19 — In the hidden profile task, LLM facilitation versus no facilitation on frustration.

*No estimate mapped.*

### E20 — In the hidden profile task, LLM facilitation versus no facilitation on perceived personal contribution.

*No estimate mapped.*

### E21 — In the hidden profile task, LLM facilitation versus no facilitation on individual influence over the decision.

*No estimate mapped.*

### E22 — In the hidden profile task, LLM facilitation versus no facilitation on perceived productivity.

*No estimate mapped.*

### E23 — In the hidden profile task, LLM facilitation versus no facilitation on perceived structure.

*No estimate mapped.*

### E24 — In the hidden profile task, LLM facilitation versus no facilitation on group cohesion.

*No estimate mapped.*

### E25 — In the hidden profile task, LLM facilitation versus Human facilitation on elicitation rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 0.41 | 0.41 | mean_difference | score |  | [0.22, 0.6] |  | < 0.001 | t(138) = 4.18 |  | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001)” |  |

*Why E25_1 is the main estimate:* Only estimate of elicitation rating difference provided in the text

### E26 — In the hidden profile task, LLM facilitation versus Human facilitation on summarization rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 0.59 | 0.59 | mean_difference | score |  | [0.39, 0.79] |  | < 0.001 | t(138) = 5.87 |  | p. 16 ✓ “and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001)” |  |

*Why E26_1 is the main estimate:* Only estimate of summarization rating difference provided in the text

### E27 — In the hidden profile task, LLM facilitation versus Human facilitation on distracting rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 0.38 | 0.38 | mean_difference | score |  | [0.21, 0.56] |  | < 0.001 | t(138) = 4.29 |  | p. 16 ✓ “but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001)” |  |

*Why E27_1 is the main estimate:* Only estimate of distracting rating difference provided in the text

### E28 — In the hidden profile task, LLM facilitation versus Human facilitation on ability to keep the group on task.

*No estimate mapped.*

### E29 — In the hidden profile task, LLM facilitation versus no facilitation on deviation from UWLM-optimal decision.

*No estimate mapped.*

### Estimands without a number

- E6: Text only reports an omnibus F-test for differences in overall messages sent across all treatments, not a specific pairwise estimate or group means for LLM vs None.
- E10: Text only reports an omnibus F-test for the restricted sample without pairwise estimates or group means for LLM vs None.
- E11: Text states there is no significant difference but reports no numerical estimate or means.
- E14: No numerical estimates or group means reported in text or exhibits (only visualized in scatter plot).
- E15: No numerical estimates or group means reported in text or exhibits (only visualized in scatter plot).
- E16: No numerical estimates or group means reported in text or exhibits.
- E17: No numerical estimates or group means reported in text or exhibits.
- E18: No numerical estimates or group means reported in text or exhibits.
- E19: No numerical estimates or group means reported in text or exhibits.
- E20: No numerical estimates or group means reported in text or exhibits.
- E21: No numerical estimates or group means reported in text or exhibits.
- E22: No numerical estimates or group means reported in text or exhibits.
- E23: No numerical estimates or group means reported in text or exhibits.
- E24: Text provides a range across treatments and an omnibus test without reporting specific group means for LLM or None.
- E28: No numerical estimates or group means reported in text or exhibits for this specific outcome.
- E29: Text only reports omnibus chi-square test across all treatments without pairwise estimates or group means for LLM vs None.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 11: Difference in exclusion rates by arm
- text, p. 11-12: Difference in frequency and length of facilitator messages between Human and LLM
- text, p. 12: Difference in rate of directly addressing group members between Human and LLM facilitators
- text, p. 13: Expected optimal choice under UWLM model for unfacilitated and LLM groups
- text, p. 13: Multinomial logit model: effect of Eldoron score on odds of choosing Eldoron
- text, p. 13: Multinomial logit model: effect of Myloria score on odds of choosing Eldoron
- text, p. 13: Multinomial logit model: effect of Cragnio score on odds of choosing Cragnio
- text, p. 13: Multinomial logit model: effect of Myloria score on odds of choosing Cragnio
- text, p. 28: Validation of fact dealbreaker ratings

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "team" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null (p. 0 ✗) |
| period_start_month | null |
| period_end_year | null (p. 0 ✗) |
| period_end_month | null |
| sample_size | 1475 (p. 5 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "no" (p. 5 ✓) |
| focus_topic | ["other"] [proposed: group decision-making] (p. 2 ✓) |
| focus_dimension | [] (p. 2 ✓) |
| study_notes | "The focus of the study is on whether LLM facilitators can increase information sharing and decision quality in an asymmetric-information group decision task." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Hidden profile task (city selection)" |
| task_label | "evaluation_selection" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 27 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Hidden profile paradigm where the group as a whole has full information, but individuals only have access to a biased subset, meant to test information sharing efficacy." |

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
| arm_description | "No facilitative support." (p. 5 ✓) |
| arm_notes | "70 groups of 5 decision makers each." |
| ai_model | null (p. 0 ✗) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 0 ✗) |
| ai_measure | null (p. 0 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Message" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "participants were recruited from Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 71 (p. 5 ✓) |
| arm_description | "A one-time message shown at the beginning of deliberation." (p. 5 ✓) |
| arm_notes | "71 groups of 5 decision makers each." |
| ai_model | null (p. 0 ✗) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 0 ✗) |
| ai_measure | null (p. 0 ✗) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Human" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "participants were recruited from Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 70 (p. 5 ✓) |
| arm_description | "A sixth human participant was added to the group to act as a facilitator." (p. 5 ✓) |
| arm_notes | "70 groups, 6 participants in each (5 decision makers + 1 human facilitator)." |
| ai_model | null (p. 0 ✗) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 0 ✗) |
| ai_measure | null (p. 0 ✗) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "LLM" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "participants were recruited from Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 70 (p. 5 ✓) |
| arm_description | "An LLM (GPT-4o) acted as a facilitator." (p. 5 ✓) |
| arm_notes | "70 groups of 5 decision makers each." |
| ai_model | "GPT-4o" (p. 5 ✓) |
| ai_role | "other" [proposed: facilitator] (p. 5 ✓) |
| is_agentic | false (p. 25 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 25 result row(s) (11 reference-arm rows, 24 marked main). Quotes found: 96/107.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total number of facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Total number of facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ = 2.9 |  | < 0.001 | text |
| T1 | T3 | C | Total number of facts surfaced by a group | full sample |  | supporting |  |  |  |  | 0.61 |  |  | text |
| T1 | T1 | C | Total number of facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ = 1.32 |  | 0.066 | text |
| T1 | T2 | C | Total number of facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ = 0.43 |  | 0.31 | text |
| T1 | T1 |  | Total number of facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | T1 | Total number of facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ= 1.58 |  | 0.021 | text |
| T1 | T2 |  | Total number of facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | T2 | Total number of facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ= 2.47 |  | < 0.001 | text |
| T1 | C |  | Discussion fact density | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Discussion fact density | full sample |  | main | ✓ |  |  |  | Δ = 0.067 |  | 0.002 | text |
| T1 | C |  | Gini coefficient of covered facts across options | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Gini coefficient of covered facts across options | full sample |  | main | ✓ |  |  |  | Δ = -0.05 |  | 0.017 | text |
| T1 | C |  | Minimum number of new facts shared by any member | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Minimum number of new facts shared by any member | full sample |  | main | ✓ |  |  |  | Δ = 0.41 |  | 0.003 | text |
| T1 | C |  | Full participation rate | full sample |  | reference | ✓ |  | 39 |  |  |  |  | text |
| T1 | T3 | C | Full participation rate | full sample |  | main | ✓ |  | 61 |  |  |  | 0.044 | text |
| T1 | C |  | Selection of the optimal option (Eldoron) | full sample |  | reference | ✓ |  | 31 |  |  |  |  | text |
| T1 | T3 | C | Selection of the optimal option (Eldoron) | full sample |  | main | ✓ |  | 23 |  |  |  | 0.42 | text |
| T1 | T2 |  | Facilitator encouraged sharing information | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | T2 | Facilitator encouraged sharing information | full sample |  | main | ✓ |  |  |  | Δ = 0.41 |  | < 0.001 | text |
| T1 | T2 |  | Facilitator helped summarize the information | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | T2 | Facilitator helped summarize the information | full sample |  | main | ✓ |  |  |  | Δ = 0.59 |  | < 0.001 | text |
| T1 | T2 |  | Facilitator was distracting | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | T2 | Facilitator was distracting | full sample |  | main | ✓ |  |  |  | Δ = 0.38 |  | < 0.001 | text |

### Checks: 11 failing, 60 warnings

- **fail** `study.period_start_year` quote_not_found: quote not found in the PDF text (p. 0): "null"
- **fail** `study.period_end_year` quote_not_found: quote not found in the PDF text (p. 0): "null"
- **fail** `tasks[0].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 0): "null"
- **fail** `tasks[0].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 0): "null"
- **fail** `tasks[0].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 0): "null"
- **fail** `tasks[0].arms[1].ai_model` quote_not_found: quote not found in the PDF text (p. 0): "null"
- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 0): "null"
- **fail** `tasks[0].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 0): "null"
- **fail** `tasks[0].arms[2].ai_model` quote_not_found: quote not found in the PDF text (p. 0): "null"
- **fail** `tasks[0].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 0): "null"
- **fail** `tasks[0].arms[2].ai_measure` quote_not_found: quote not found in the PDF text (p. 0): "null"
- **warn** `tasks[0].results[3].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[4].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[9].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[9].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[10].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[10].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[13].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[14].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[15].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[16].finding_type` other_without_term: finding_type is other without a proposed term
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O20
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O20
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O20
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O22

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 23 of 24
- estimands: 26 in both runs, 3 only here, 2 only in r2
- estimates: 5 stable, 7 with a differing field, 2 without a counterpart in r2, 4 extra in r2
- design cells equal: study 10/12, tasks 3/4, arms 30/32

Disagreements:

- `study.focus_topic`: the runs give ('other',) and ('productivity',)
- `study.focus_dimension`: the runs give () and ('supply',)
- `tasks[0].soc_major_group`: the runs give 'not_applicable' and '11'
- `tasks[0].arms[1].control_type`: the runs give None and 'placebo_tool'
- `tasks[0].arms[2].control_type`: the runs give None and 'other'
- `tasks[0].results[1]`: estimate E1_1: run r2 gives p_value=0.001
- `tasks[0].results[8]`: estimate E5_1: run r2 gives p_value=0.001
- `tasks[0].results[16]`: estimate E12_1: run r2 gives mean_ref=39.0, mean_treat=61.0
- `tasks[0].results[18]`: estimate E13_1: run r2 gives mean_ref=31.0, mean_treat=23.0
- `tasks[0].results[20]`: estimate E25_1: run r2 gives p_value=0.001
- `tasks[0].results[22]`: estimate E26_1: run r2 gives p_value=0.001
- `tasks[0].results[24]`: estimate E27_1: run r2 gives p_value=0.001
