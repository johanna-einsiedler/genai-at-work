# Split extraction, a trial — Bringing Everyone to the Table: An Experimental Study of LLM-Facilitated Group Decision Making (0281d68636ec)

Four passes run 2026-11-04 01:06 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 47,621 input and 11,975 output tokens, about $0.24. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Hidden Profile Task | Groups of five decision makers are tasked with selecting one of three fictional cities to host a sporting event, with information asymmetrically distributed. | Groups of five decision makers recruited from Prolific. | p. 6 ✓ “In this experiment’s hidden profile task, groups were tasked with selecting one of three fictional cities—Eldoron, Myloria, and Cragnio—to host an international sporting event akin to the Olympics.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No facilitation | Groups completed the task without any facilitative support. | Groups of five decision makers. | 70 | p. 5 ✓ “No facilitation (“None”, N=70 groups), in which a group completed the task without any facilitative support.” | p. 5 ✓ “No facilitation (“None”, N=70 groups), in which a group completed the task without any facilitative support.” |
| T1 | T1 | yes | placebo_tool | One-time message | Groups were shown a one-time message encouraging information sharing at the beginning. | Groups of five decision makers. | 71 | p. 5 ✓ “A one-time message (“Message”, N=71 groups), in which the group was shown a message saying...” | p. 5 ✓ “A one-time message (“Message”, N=71 groups), in which the group was shown a message saying “People may have different information about what is being discussed in this meeting, so encourage everyone to share all of the relevant information they have.”” |
| T2 | T1 | yes | placebo_tool | Human facilitation | A sixth human participant was added to the group to act as a neutral facilitator. | Groups of five decision makers and one human facilitator. | 70 | p. 5 ✓ “Human facilitation (“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” | p. 5 ✓ “Human facilitation (“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” |
| T3 | T1 |  |  | LLM facilitation | An LLM (GPT-4o) acted as a facilitator. | Groups of five decision makers. | 70 | p. 5 ✓ “LLM facilitation (“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” | p. 5 ✓ “LLM facilitation (“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| facts_surfaced | Total number of distinct facts surfaced by a group | facts | up | performance | output_count | productivity_time | output | each message sent by participants is annotated by GPT-4o to identify all directly or indirectly mentioned facts | p. 7 ✓ “our pre-registered primary outcome is the volume of information covered within each group, operationalized as the total number of distinct facts mentioned during the group’s discussion” |
| fact_density | Discussion fact density | facts per message | up | performance | throughput | productivity_time | output | ratio of facts surfaced to the number of messages sent in the discussion (excluding facilitator messages) | p. 8 ✓ “Discussion density, defined as the ratio of facts surfaced to the number of messages sent in the discussion (excluding facilitator messages)” |
| gini_coverage | Inequality in city coverage | Gini coefficient | down | performance | dispersion | performance_dispersion | output | Gini coefficient of the facts surfaced for each of the three options within a group | p. 8 ✓ “the Gini coefficient of the facts surfaced for each of the three options within a group, where a lower Gini coefficient implies more even fact coverage of the options.” |
| min_new_facts | Minimum individual contribution to fact aggregation | facts | up | performance | output_count | productivity_time | worker | minimum number of new facts added to the discussion by an individual group member | p. 9 ✓ “individual engagement by measuring the minimum and maximum number of new facts added to the discussion by an individual group member.” |
| max_new_facts | Maximum individual contribution to fact aggregation | facts | up | performance | output_count | productivity_time | worker | maximum number of new facts added to the discussion by an individual group member | p. 9 ✓ “individual engagement by measuring the minimum and maximum number of new facts added to the discussion by an individual group member.” |
| full_participation | Full participation | share of groups | up | performance | pass_rate | productivity_quality | output | whether every member has surfaced at least one new fact not previously mentioned in the discussion | p. 9 ✓ “whether a group achieves full participation, which we define as whether every member has surfaced at least one new fact not previously mentioned in the discussion.” |
| optimal_decision | Actual decision made by the group (Eldoron) | share of groups | up | performance | pass_rate | productivity_quality | output | option reported to be the group's decision by a majority of its members | p. 9 ✓ “the actual decision made by the group, defined as the option reported to be the group’s decision by a majority of its members, excluding human facilitators.” |
| uwlm_decision | Decision the group would make under UWLM | share of groups | up | performance | pass_rate | productivity_quality | output | the decision the group would make under a unit-weight linear model of decision making based on the facts surfaced | p. 9 ✓ “use these scores to find the decision the group would make under a unit-weight linear model of decision making.” |
| uwlm_deviation | Proportion of groups who deviated from UWLM-optimal option | share of groups | down | performance | pass_rate | productivity_quality | output | proportion of groups who would have chosen Eldoron under UWLM but did not actually do so | p. 13 ✓ “the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so” |
| overall_messages | Average number of overall messages sent by group members | messages | neutral | behaviour |  | other | worker | system records total messages excluding the facilitators | p. 11 ✓ “we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments” |
| tlx_mental | NASA Task Load Index (Mental demand) | 1-7 scale | down | subjective |  | secondary_outcome | worker | self-report on a 1-7 scale | p. 9 ✓ “Subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| tlx_physical | NASA Task Load Index (Physical demand) | 1-7 scale | down | subjective |  | secondary_outcome | worker | self-report on a 1-7 scale | p. 9 ✓ “Subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| tlx_temporal | NASA Task Load Index (Temporal demand) | 1-7 scale | down | subjective |  | secondary_outcome | worker | self-report on a 1-7 scale | p. 9 ✓ “Subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| tlx_performance | NASA Task Load Index (Performance) | 1-7 scale | up | subjective |  | secondary_outcome | worker | self-report on a 1-7 scale | p. 9 ✓ “Subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| tlx_effort | NASA Task Load Index (Effort) | 1-7 scale | down | subjective |  | secondary_outcome | worker | self-report on a 1-7 scale | p. 9 ✓ “Subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| tlx_frustration | NASA Task Load Index (Frustration) | 1-7 scale | down | subjective |  | secondary_outcome | worker | self-report on a 1-7 scale | p. 9 ✓ “Subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| group_contribution | Perceived ability to contribute to discussion | 1-5 scale | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 10 ✓ “agency (“I feel that I was able to influence the group’s decision”), productivity (“The group’s discussion felt productive”), and structure (“The group had a structured way of collecting and summarizing information to reach a decision”).” |
| group_agency | Perceived ability to influence decision | 1-5 scale | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 10 ✓ “agency (“I feel that I was able to influence the group’s decision”), productivity (“The group’s discussion felt productive”), and structure (“The group had a structured way of collecting and summarizing information to reach a decision”).” |
| group_productivity | Perceived productivity of discussion | 1-5 scale | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 10 ✓ “agency (“I feel that I was able to influence the group’s decision”), productivity (“The group’s discussion felt productive”), and structure (“The group had a structured way of collecting and summarizing information to reach a decision”).” |
| group_structure | Perceived structure of decision-making | 1-5 scale | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 10 ✓ “agency (“I feel that I was able to influence the group’s decision”), productivity (“The group’s discussion felt productive”), and structure (“The group had a structured way of collecting and summarizing information to reach a decision”).” |
| group_cohesion | Preference to repeat task with same group | share of group members | up | subjective |  | secondary_outcome | worker | binary question of whether the participant would hypothetically prefer to repeat the task with the same group | p. 10 ✓ “The final item of the group evaluation intended to measure group cohesion, by asking a binary question of whether the participant would hypothetically prefer to repeat the task with the same group” |
| fac_elicitation | Facilitator encouraged sharing information | 1-5 scale | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 10 ✓ “four 5-point Likert scale questions to evaluate the performance of the facilitator, along dimensions of information elicitation (“The facilitator encouraged the group to share information”), information synthesis (“The facilitator helped the group summarize the information shared to reach a decision”), task focus (“The facilitator was able to keep the group focused on the task”), and distraction and process interruption (“The facilitator was distracting”).” |
| fac_summarization | Facilitator helped summarize information | 1-5 scale | up | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 10 ✓ “four 5-point Likert scale questions to evaluate the performance of the facilitator, along dimensions of information elicitation (“The facilitator encouraged the group to share information”), information synthesis (“The facilitator helped the group summarize the information shared to reach a decision”), task focus (“The facilitator was able to keep the group focused on the task”), and distraction and process interruption (“The facilitator was distracting”).” |
| fac_distracting | Facilitator was distracting | 1-5 scale | down | subjective |  | secondary_outcome | worker | 5-point Likert scale | p. 10 ✓ “four 5-point Likert scale questions to evaluate the performance of the facilitator, along dimensions of information elicitation (“The facilitator encouraged the group to share information”), information synthesis (“The facilitator helped the group summarize the information shared to reach a decision”), task focus (“The facilitator was able to keep the group focused on the task”), and distraction and process interruption (“The facilitator was distracting”).” |
| fac_message_count | Messages sent by facilitator | messages | neutral | behaviour |  | other | worker | system records messages sent by facilitator | p. 11 ✓ “human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_facts_llm_vs_none | T1 | T3 vs C | facts_surfaced | full sample |  | ai_vs_no_ai | itt | Figure 3 | In Hidden Profile Task, LLM facilitation versus No facilitation on Total number of distinct facts surfaced by a group, for full sample | p. 11 ✓ “LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”” |
| est_facts_llm_vs_message | T1 | T3 vs T1 | facts_surfaced | full sample |  | ai_vs_no_ai | itt | Figure 3 | In Hidden Profile Task, LLM facilitation versus One-time message on Total number of distinct facts surfaced by a group, for full sample | p. 11 ✓ “Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”” |
| est_facts_llm_vs_human | T1 | T3 vs T2 | facts_surfaced | full sample |  | ai_vs_no_ai | itt | Figure 3 | In Hidden Profile Task, LLM facilitation versus Human facilitation on Total number of distinct facts surfaced by a group, for full sample | p. 11 ✓ “and Δ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”.” |
| est_overall_messages | T1 | T3 vs C | overall_messages | full sample |  | ai_vs_no_ai | itt |  | In Hidden Profile Task, LLM facilitation versus No facilitation on Average number of overall messages sent by group members, for full sample | p. 11 ✓ “we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments (F(3,277) = 0.46, p = 0.71)” |
| est_fact_density | T1 | T3 vs C | fact_density | full sample |  | ai_vs_no_ai | itt | Figure 3 | In Hidden Profile Task, LLM facilitation versus No facilitation on Discussion fact density, for full sample | p. 11 ✓ “LLM-facilitated discussions were more information dense than unfacilitated discussions on average, where density is defined as the ratio of covered facts to the number of non-facilitator messages in the discussion ( Δ = 0.067, 95% CI [0.025, 0.109], t(138) = 3.17, p = 0.002; see Figure 3B)” |
| est_gini | T1 | T3 vs C | gini_coverage | full sample |  | ai_vs_no_ai | itt | Figure 3 | In Hidden Profile Task, LLM facilitation versus No facilitation on Inequality in city coverage, for full sample | p. 11 ✓ “decrease in the average Gini coefficient of covered facts for each city (Δ = -0.05, 95% CI [-0.091, -0.009], t(138) = -2.42, p = 0.017; Figure 3C)” |
| est_min_new_facts | T1 | T3 vs C | min_new_facts | full sample |  | ai_vs_no_ai | itt | Figure 4 | In Hidden Profile Task, LLM facilitation versus No facilitation on Minimum individual contribution to fact aggregation, for full sample | p. 12 ✓ “LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation (Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003)” |
| est_min_new_facts_sub | T1 | T3 vs C | min_new_facts | groups in which all members contribute at least one fact |  | ai_vs_no_ai | itt |  | In Hidden Profile Task, LLM facilitation versus No facilitation on Minimum individual contribution to fact aggregation, for groups in which all members contribute at least one fact | p. 12 ✓ “When restricting to groups in which all members contribute at least one fact, we do not observe differences between treatments in the minimum number of facts shared (F(3,277) = 1.37, p = 0.25)” |
| est_max_new_facts | T1 | T3 vs C | max_new_facts | full sample |  | ai_vs_no_ai | itt | Figure 4 | In Hidden Profile Task, LLM facilitation versus No facilitation on Maximum individual contribution to fact aggregation, for full sample | p. 12 ✓ “but not the maximum number of new facts shared by an individual (as illustrated in Figures 4A and 4B, respectively).” |
| est_full_part | T1 | T3 vs C | full_participation | full sample |  | ai_vs_no_ai | itt |  | In Hidden Profile Task, LLM facilitation versus No facilitation on Full participation, for full sample | p. 13 ✓ “While only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact (χ2(3, N= 281) = 8.10, p = 0.044)” |
| est_optimal_decision | T1 | T3 vs C | optimal_decision | full sample |  | ai_vs_no_ai | itt |  | In Hidden Profile Task, LLM facilitation versus No facilitation on Actual decision made by the group (Eldoron), for full sample | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM; however, these proportions are not statistically distinguishable from one another (χ2(3, N= 281) = 2.85, p = 0.42).” |
| est_uwlm_decision | T1 | T3 vs C | uwlm_decision | full sample |  | ai_vs_no_ai | itt |  | In Hidden Profile Task, LLM facilitation versus No facilitation on Decision the group would make under UWLM, for full sample | p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM, yet these differences between treatments are also indistinguishable (χ2(3, N= 281) = 5.6, p = 0.13).” |
| est_uwlm_deviation | T1 | T3 vs C | uwlm_deviation | full sample |  | ai_vs_no_ai | itt |  | In Hidden Profile Task, LLM facilitation versus No facilitation on Proportion of groups who deviated from UWLM-optimal option, for full sample | p. 13 ✓ “Similarly, the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments (χ2(3, N=281)= 7.52, p = 0.057).” |
| est_tlx_mental | T1 | T3 vs C | tlx_mental | full sample |  | ai_vs_no_ai | itt | Figure 5 | In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Mental demand), for full sample | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success in the task assigned to them (Figure 5D).” |
| est_tlx_physical | T1 | T3 vs C | tlx_physical | full sample |  | ai_vs_no_ai | itt | Figure 5 | In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Physical demand), for full sample | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success in the task assigned to them (Figure 5D).” |
| est_tlx_temporal | T1 | T3 vs C | tlx_temporal | full sample |  | ai_vs_no_ai | itt | Figure 5 | In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Temporal demand), for full sample | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success in the task assigned to them (Figure 5D).” |
| est_tlx_performance | T1 | T3 vs C | tlx_performance | full sample |  | ai_vs_no_ai | itt | Figure 5 | In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Performance), for full sample | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success in the task assigned to them (Figure 5D).” |
| est_tlx_effort | T1 | T3 vs C | tlx_effort | full sample |  | ai_vs_no_ai | itt | Figure 5 | In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Effort), for full sample | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success in the task assigned to them (Figure 5D).” |
| est_tlx_frustration | T1 | T3 vs C | tlx_frustration | full sample |  | ai_vs_no_ai | itt | Figure 5 | In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Frustration), for full sample | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success in the task assigned to them (Figure 5D).” |
| est_group_contribution | T1 | T3 vs C | group_contribution | full sample |  | ai_vs_no_ai | itt | Figure 6 | In Hidden Profile Task, LLM facilitation versus No facilitation on Perceived ability to contribute to discussion, for full sample | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| est_group_agency | T1 | T3 vs C | group_agency | full sample |  | ai_vs_no_ai | itt | Figure 6 | In Hidden Profile Task, LLM facilitation versus No facilitation on Perceived ability to influence decision, for full sample | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| est_group_productivity | T1 | T3 vs C | group_productivity | full sample |  | ai_vs_no_ai | itt | Figure 6 | In Hidden Profile Task, LLM facilitation versus No facilitation on Perceived productivity of discussion, for full sample | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| est_group_structure | T1 | T3 vs C | group_structure | full sample |  | ai_vs_no_ai | itt | Figure 6 | In Hidden Profile Task, LLM facilitation versus No facilitation on Perceived structure of decision-making, for full sample | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| est_group_cohesion | T1 | T3 vs C | group_cohesion | full sample |  | ai_vs_no_ai | itt |  | In Hidden Profile Task, LLM facilitation versus No facilitation on Preference to repeat task with same group, for full sample | p. 14 ✓ “Group cohesion—the mean proportion of group members who said they would want to repeat the task with the same group, as opposed to a random group—ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions (F(3,277) = 0.21, p = 0.89).” |
| est_fac_elicitation | T1 | T3 vs T2 | fac_elicitation | full sample |  | ai_vs_no_ai | itt | Figure 6 | In Hidden Profile Task, LLM facilitation versus Human facilitation on Facilitator encouraged sharing information, for full sample | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001) and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001)” |
| est_fac_summarization | T1 | T3 vs T2 | fac_summarization | full sample |  | ai_vs_no_ai | itt | Figure 6 | In Hidden Profile Task, LLM facilitation versus Human facilitation on Facilitator helped summarize information, for full sample | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001) and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001)” |
| est_fac_distracting | T1 | T3 vs T2 | fac_distracting | full sample |  | ai_vs_no_ai | itt | Figure 6 | In Hidden Profile Task, LLM facilitation versus Human facilitation on Facilitator was distracting, for full sample | p. 16 ✓ “Both facilitators were rated as generally non-distracting (Figure 6H), but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001)” |
| est_fac_message_count | T1 | T3 vs T2 | fac_message_count | full sample |  | ai_vs_no_ai | itt |  | In Hidden Profile Task, LLM facilitation versus Human facilitation on Messages sent by facilitator, for full sample | p. 11 ✓ “human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages (by design, as detailed in Appendix D; t(138) = 2.74, p = 0.007)” |

## b. The exhibits as printed

### Table 1 (p. 7) — Table 1.Utility scores for each city (Eldoron, Myloria, Cragnio) by information set.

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

### Figure 1 (p. 8) — Fig. 1.Experimental design.

Flow diagram illustrating the 3 stages of the experimental design: Icebreaker, Decision Making Discussion, and Post-task Survey.

### Figure 2 (p. 9) — Fig. 2.Experiment interface.

Screenshot of the experimental chat interface and personal instructions layout.

### Figure 3 (p. 12) — Fig. 3.LLM facilitation increased fact sharing volume, density, and breadth during discussion.

Scatter plots showing the total number of facts surfaced, discussion fact density, and inequality in city coverage across four facilitation types.

### Figure 4 (p. 13) — Fig. 4.LLM facilitation increased the minimum individual contribution to fact aggregation.

Scatter plots showing the minimum and maximum number of distinct facts surfaced by any individual group member across the four treatments.

### Figure 5 (p. 14) — Fig. 5.NASA Task Load Index (TLX).

Scatter plots showing average group ratings for task load along six dimensions.

### Figure 6 (p. 15) — Fig. 6.Subjective evaluations of group dynamics and facilitator effectiveness.

Scatter plots showing average group ratings for individual influence, productivity, structure, and facilitator evaluations.

### Figure 7 (p. 15) — Fig. 7.Participant preferences for future facilitation.

Bar chart comparing the preferred type of future facilitator broken down by the participant's original facilitation experience.

### Figure 8 (p. 24) — Fig. 8.Prolific recruitment text

Screenshot showing the exact text used on Prolific to recruit participants.

### Figure 9 (p. 25) — Fig. 9.Initial information sharing message

Screenshot showing the information sharing message at the start of the chat.

### Figure 10 (p. 26) — Fig. 10.Information sharing message moving to the top of the conversation

Screenshot showing the chat UI once the conversation has started and the initial prompt scrolls upwards.

### Figure 11 (p. 26) — Fig. 11.The human facilitator’s interface

Screenshot showing what the human facilitator saw, including specialized instructions.

### Figure 12 (p. 29) — Fig. 12.Hidden profile task information distribution:Each of the 3 candidate cities is described by 10 facts.

Table diagram detailing exactly which facts were visible to which group members (Pink, Red, Orange, Blue, Green).

### Figure 13 (p. 30) — Fig. 13.Fact rating survey instructions

Screenshot of the instructions given to participants assessing the facts' polarity.

### Figure 14 (p. 31) — Fig. 14.Fact polarity evaluation survey:Each survey respondent was individually shown one of the five information sets...

Chart listing average polarity ratings obtained from the secondary survey for every task fact.

### Numbers stated in the text

- p. 2 ✓ “To investigate these questions, we conducted a pre-registered randomized experiment (AsPredicted #192061) in which 281 groups of five decision makers completed a hidden profile task and were randomly assigned to complete the task either unassisted or with the help of a human facilitator or an LLM facilitator.” — Sample size and arm assignment.
- p. 5 ✓ “In this pre-registered experiment (AsPredicted #192061), 1,475 participants were recruited from Prolific and randomly assigned into groups of five decision makers (with a sixth participant added as facilitator in one treatment condition).” — Total participants and group size.
- p. 5 ✓ “All participants resided in the United States and the mean age was 39 years (SD = 12.5), with 54% identifying as male and 45% as female (the remainder declined to answer).” — Participant demographics.
- p. 5 ✓ “Participants were compensated a flat amount of $3.75 for full completion of the study, and the median hourly compensation rate was $14.40/hr.” — Participant compensation.
- p. 5 ✓ “(1) No facilitation(“None”, N=70 groups), in which a group completed the task without any facilitative support.” — Control group size.
- p. 5 ✓ “(2) A one-time message(“Message”, N=71 groups), in which the group was shown a message saying “People may have different information about what is being discussed in this meeting, so encourage everyone to share all of the relevant information they have. ”” — One-time message group size.
- p. 5 ✓ “(3) Human facilitation(“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” — Human facilitation group size.
- p. 5 ✓ “(4)LLM facilitation(“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” — LLM facilitation group size.
- p. 6 ✓ “If the group was assigned to have an LLM facilitator, the LLM sent a message to the group every 90 seconds, in addition to responding every time it was directly addressed by the group; each request sent to the LLM includes the full timestamped transcript preceding the request, as well as general information about meeting objectives, attendees, and time elapsed/remaining.” — LLM intervention timing.
- p. 7 ✓ “Under full information and a unit-weight linear model (UWLM) of utility [22] which assigns a score of 1 to positive facts, 0 to neutral facts, and -1 to negative facts, Eldoron is the most favorable option with a total score of 6, followed by Myloria with a score of 2, and Cragnio with a score of 0.” — Arm outcome scoring.
- p. 9 ✓ “All 281 groups yielded a clear majority, with 19 groups having a 4-1 split of votes, 8 groups having a 3-2 split, and the remaining groups making unanimous decisions.” — Group vote distribution.
- p. 10 ✓ “Subjective survey completion rates exceeded 98% for all TLX items, 95% for all group and facilitator Likert and multiple-choice items, and 68% for optional free-text responses.” — Survey completion rates.
- p. 10 ✓ “As pre-registered (AsPredicted #192061), we investigate RQ1 through confirmatory, pairwise, one-sided, independent-samples t-tests of the difference in mean fact coverage between experimental treatments, with sample size chosen based on pilot study data to achieve 70% power in detecting a difference of 2 facts shared at a significance level of 5%.” — Power analysis and effect size targets.
- p. 11 ✓ “During data collection, 7 groups in each of the “None”, “Message”, and “LLM” conditions and 15 groups in the “Human” condition failed to satisfy the inclusion criteria; one additional group was sampled in the Message condition as a consequence of ensuring equal-probability assignment across treatments.” — Exclusion counts per condition.
- p. 11 ✓ “While the difference in exclusion rates is not statistically significant (𝜒 2(3, 𝑁= 317) = 4.56, p = 0.21), the higher exclusion rate in the “Human” condition may reflect its larger group size (6 vs. 5), which mechanically increases the probability that at least one participant causes a group’s exclusion.” — Exclusion rate significance.
- p. 11 ✓ “As illustrated in Figure 3A, we find that neither the one-time message treatment (Δ = 1.32, t(139) = 1.52, p = 0.066, Benjamini-Hochberg adjusted p = 0.082) nor human facilitation (Δ = 0.43, t(138) = 0.51, unadjusted and B-H adjusted p = 0.31) significantly increased the average number of facts shared relative to no facilitation.” — Effect of control and human facilitation on fact sharing.
- p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”;Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”; andΔ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”.” — Effect of LLM facilitation on fact sharing.
- p. 11 ✓ “To contextualize the observed increase in information coverage with LLM facilitation relative to no facilitation (“LLM” vs. “None”), the effect size (Cohen’s𝑑) is 0.61, indicating a moderate-to-large practical effect of LLM facilitation on information coverage.” — LLM facilitation effect size.
- p. 11 ✓ “Moreover, the information covered in LLM-facilitated groups may be more evenly distributed among the three candidate cities than in groups with no facilitation, as suggested by the decrease in the average Gini coefficient of covered facts for each city (Δ = -0.05, 95% CI [-0.091, -0.009], t(138) = -2.42, p = 0.017; Figure 3C), hinting that LLM facilitation may encourage groups to more holistically evaluate the decision at hand.” — Effect of LLM on Gini coefficient of coverage.
- p. 11 ✓ “Human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages (by design, as detailed in Appendix D; t(138) = 2.74, p = 0.007), yet the average human facilitator message was much shorter with a length of 9 words, compared to the average LLM Proc. ACM Hum.-Comput. Interact., Vol. 10, No. 6, Article CSCW059” — Facilitator message length and frequency.
- p. 12 ✓ “On average, 25% of a human facilitator’s messages in a discussion directly addressed a group member, while LLM facilitators did so in 68% of the messages they shared within a single discussion; the LLM facilitator directly addressed a group member at least once in every group it interacted with, yet only 77% of human facilitators ever did so.” — Rate of direct group member addresses.
- p. 12 ✓ “Consistent with these differences in facilitator behavior, LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation (Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003), but not the maximum number of new facts shared by an individual (as illustrated in Figures 4A and 4B, respectively).” — Effect on individual minimum fact contribution.
- p. 12 ✓ “When restricting to groups in which all members contribute at least one fact, we do not observe differences between treatments in the minimum number of facts shared (F(3,277) = 1.37, p = 0.25), suggesting limited differences in minimum engagement among already-contributing members.” — Minimum engagement conditional effect.
- p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact (𝜒 2(3, 𝑁= 281) = 8.10, p = 0.044), providing suggestive evidence that gains in information sharing may arise from the extensive margin.” — Full group participation rates.
- p. 13 ✓ “Defining a group’s collective choice as the option chosen by a majority, Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM; however, these proportions are not statistically distinguishable from one another (𝜒 2(3, 𝑁= 281) = 2.85, p = 0.42).” — Option selection rates across arms.
- p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM, yet these differences between treatments are also indistinguishable (𝜒 2(3, 𝑁= 281) = 5.6, p = 0.13).” — Theoretical selection rates under UWLM.
- p. 13 ✓ “Similarly, the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments (𝜒 2(3, 𝑁=281)= 7.52, p = 0.057).” — Deviation from UWLM.
- p. 13 ✓ “As estimated by a multinomial logit model with Myloria (the “bait”) as the baseline option, the odds of choosing Eldoron (the optimal option) increased as its score increased (𝛽= 0.395, 95% CI [0.245, 0.545], p < 0.001) and decreased with increasing Myloria score (𝛽=− 0.734, 95% CI [-0.919, -0.548], p < 0.001), while the score of Cragnio did not influence this contrast (𝛽= 0.054, 95% CI [-0.170, 0.279], p = 0.64).” — Odds ratios for optimal option choice.
- p. 13 ✓ “Similarly, the odds of choosing Cragnio increased as its score increased (𝛽= 0.417, 95% CI [0.136, 0.698], p = 0.004) and decreased with increasing Myloria score (𝛽=− 0.649, 95% CI [-0.843, -0.455], p < 0.001), while the score of Eldoron did not influence this contrast (𝛽=− 0.043, 95% CI [-0.236, 0.150], p = 0.66).” — Odds ratios for sub-optimal option choice.
- p. 14 ✓ “Group cohesion—the mean proportion of group members who said they would want to repeat the task with the same group, as opposed to a random group— ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions (F(3,277) = 0.21, p = 0.89).” — Group cohesion rates.
- p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001) and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001), which was echoed in free-text feedback: 102 participants (across 57 of 70 LLM-facilitated groups) commented positively on elicitation and/or summarization.” — Rating of LLM facilitators.
- p. 16 ✓ “Both facilitators were rated as generally non-distracting (Figure 6H), but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001), with participants describing recurring issues such as repetitive interventions, disrupted flow, and a sense of being rushed.” — Distraction rating for LLM.
- p. 19 ✓ “To this end, we release our dataset capturing 14,343 messages shared by 1,475 participants across 281 groups, providing a rich resource for researchers studying facilitative technologies and group decision-making.” — Dataset volume.
- p. 24 ✓ “A total of 1,475 participants were recruited from Prolific through the platform’s standard sample, filtered to those from the United States with self-declared fluency in English, more than 50 previous submissions to Prolific, and a submission acceptance rate greater than 95%; the exact recruitment text is shown in Figure 8.” — Recruitment criteria and total participants.
- p. 25 ✗ “Across 70 groups in the “LLM” condition, with an expected total of 420 scheduled queries, only 26 LLM queries were skipped or failed, with 48 groups experiencing 6 LLM interventions (as intended), 18 groups experiencing 5 interventions, and 4 groups experiencing 4 interventions.” — Reliability of automated queries to LLM.
- p. 27 ✓ “Of the 26 scheduled LLM interventions that did not occur, 15 were skipped because the last message in the discussion had been sent by the LLM, 6 were skipped because the group had not begun discussing yet, and 5 were due to actual API failure.” — Reasons for missed queries.
- p. 27 ✓ “Out of 114 direct queries made by groups to the LLM, only 1 request had an API failure.” — Success rate of manual queries.
- p. 28 ✓ “Out of 30 facts, 25 were rated as “dealbreakers” by less than 5% of respondents, with the most “dealbreaking” fact being “In the past, residents have complained about noise from large events”, as rated by 17% of respondents; in aggregate, these results suggest the absence of overwhelmingly influential facts.” — Validation of fact neutrality.
- p. 28 ✓ “The LLM’s fact detection performance was validated against a set of 5 randomly selected group transcripts manually labeled with mentioned facts by the authors; this validation set included a total of 272 messages, 177 of which included no facts, 70 of which included 1 fact, and 25 of which included more than 1 fact.” — Fact extraction validation sample.
- p. 28 ✓ “The lists of facts detected by the humans and LLM annotator match exactly in 95% of the 272 test cases; all 14 cases in which the annotators differed involved a single fact that the human annotator detected as an implicit mention, while the LLM annotator did not.” — Fact extraction agreement.
- p. 28 ✓ “Out of 1,133 messages sent by facilitators, only 2 fail this checksum.” — Fact extraction consistency on negative controls.

## c. The estimates mapped to the estimands

### est_facts_llm_vs_none — In Hidden Profile Task, LLM facilitation versus No facilitation on Total number of distinct facts surfaced by a group, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_facts_llm_vs_none_main | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 2.9 | 2.9 | mean_difference | facts |  |  | 0.001 | p < 0.001 | t(138) = 3.58 |  | p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”” |  |
| est_facts_llm_vs_none_cohens_d | supporting | text | Cohen's d effect size |  |  |  |  |  |  |  | 0.61 | 0.61 | standardized_difference | SDs |  |  |  |  |  |  | p. 11 ✓ “To contextualize the observed increase in information coverage with LLM facilitation relative to no facilitation (“LLM” vs. “None”), the effect size (Cohen’s𝑑) is 0.61” |  |

*Why est_facts_llm_vs_none_main is the main estimate:* Primary finding testing the effect of LLM vs no facilitation.

### est_facts_llm_vs_message — In Hidden Profile Task, LLM facilitation versus One-time message on Total number of distinct facts surfaced by a group, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_facts_llm_vs_message_main | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ= 1.58 | 1.58 | mean_difference | facts |  |  | 0.021 | p = 0.021 | t(139) = 2.1 |  | p. 11 ✓ “None”;Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message” |  |

*Why est_facts_llm_vs_message_main is the main estimate:* Primary finding testing the effect of LLM vs the one-time message.

### est_facts_llm_vs_human — In Hidden Profile Task, LLM facilitation versus Human facilitation on Total number of distinct facts surfaced by a group, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_facts_llm_vs_human_main | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ= 2.47 | 2.47 | mean_difference | facts |  |  | 0.001 | p < 0.001 | t(138) = 3.38 |  | p. 11 ✓ “andΔ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”” |  |

*Why est_facts_llm_vs_human_main is the main estimate:* Primary finding testing the effect of LLM vs human facilitation.

### est_overall_messages — In Hidden Profile Task, LLM facilitation versus No facilitation on Average number of overall messages sent by group members, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_overall_messages_main | main | text | ANOVA F-test across treatments |  |  |  |  |  |  |  |  |  | other (omnibus F-test) |  |  |  | 0.71 | p = 0.71 | F(3,277) = 0.46 |  | p. 11 ✓ “we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments (F(3,277) = 0.46, p = 0.71)” |  |

*Why est_overall_messages_main is the main estimate:* Omnibus ANOVA test showing no significant effect across all treatments.

### est_fact_density — In Hidden Profile Task, LLM facilitation versus No facilitation on Discussion fact density, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fact_density_main | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 0.067 | 0.067 | mean_difference | facts per message |  | [0.025, 0.109] | 0.002 | p = 0.002 | t(138) = 3.17 |  | p. 11 ✓ “Δ = 0.067, 95% CI [0.025, 0.109], t(138) = 3.17, p = 0.002” |  |

*Why est_fact_density_main is the main estimate:* Primary test of discussion density between LLM and no facilitation.

### est_gini — In Hidden Profile Task, LLM facilitation versus No facilitation on Inequality in city coverage, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_gini_main | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = -0.05 | -0.05 | mean_difference | Gini coefficient |  | [-0.091, -0.009] | 0.017 | p = 0.017 | t(138) = -2.42 |  | p. 11 ✓ “decrease in the average Gini coefficient of covered facts for each city (Δ = -0.05, 95% CI [-0.091, -0.009], t(138) = -2.42, p = 0.017; Figure 3C)” |  |

*Why est_gini_main is the main estimate:* Primary test of Gini coefficient differences for option exploration.

### est_min_new_facts — In Hidden Profile Task, LLM facilitation versus No facilitation on Minimum individual contribution to fact aggregation, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_min_new_facts_main | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 0.41 | 0.41 | mean_difference | facts |  | [0.145, 0.684] | 0.003 | p = 0.003 | t(138) = 3.04 |  | p. 12 ✓ “(Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003)” |  |

*Why est_min_new_facts_main is the main estimate:* Main estimate of individual minimal contribution to fact aggregation.

### est_min_new_facts_sub — In Hidden Profile Task, LLM facilitation versus No facilitation on Minimum individual contribution to fact aggregation, for groups in which all members contribute at least one fact

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_min_new_facts_sub_main | main | text | ANOVA F-test for restricted sample |  |  |  |  |  |  |  |  |  | other (omnibus F-test) |  |  |  | 0.25 | p = 0.25 | F(3,277) = 1.37 |  | p. 12 ✓ “we do not observe differences between treatments in the minimum number of facts shared (F(3,277) = 1.37, p = 0.25)” |  |

*Why est_min_new_facts_sub_main is the main estimate:* Omnibus test demonstrating no effect on the intensive margin for contributing members.

### est_max_new_facts — In Hidden Profile Task, LLM facilitation versus No facilitation on Maximum individual contribution to fact aggregation, for full sample

*No estimate mapped.*

### est_full_part — In Hidden Profile Task, LLM facilitation versus No facilitation on Full participation, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_full_part_main | main | text | Chi-square test of proportions |  | 39.0 |  |  | 61.0 |  |  |  |  | other (omnibus chi-square) | percent |  |  | 0.044 | p = 0.044 | 𝜒 2(3, 𝑁= 281) = 8.10 |  | p. 13 ✓ “while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact (𝜒 2(3, 𝑁= 281) = 8.10, p = 0.044)” |  |

*Why est_full_part_main is the main estimate:* Rates and omnibus chi-square statistic testing the effect on the extensive margin of participation.

### est_optimal_decision — In Hidden Profile Task, LLM facilitation versus No facilitation on Actual decision made by the group (Eldoron), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_optimal_decision_main | main | text | Chi-square test of proportions |  | 31.0 |  |  | 23.0 |  |  |  |  | other (omnibus chi-square) | percent |  |  | 0.42 | p = 0.42 | 𝜒 2(3, 𝑁= 281) = 2.85 |  | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups... and 23% of groups facilitated by an LLM; however, these proportions are not statistically distinguishable from one another (𝜒 2(3, 𝑁= 281) = 2.85, p = 0.42).” |  |

*Why est_optimal_decision_main is the main estimate:* Rates and omnibus test of optimal option selection.

### est_uwlm_decision — In Hidden Profile Task, LLM facilitation versus No facilitation on Decision the group would make under UWLM, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_uwlm_decision_main | main | text | Chi-square test of proportions |  | 60.0 |  |  | 63.0 |  |  |  |  | other (omnibus chi-square) | percent |  |  | 0.13 | p = 0.13 | 𝜒 2(3, 𝑁= 281) = 5.6 |  | p. 13 ✓ “Eldoron would have been chosen by 60% of unfacilitated groups... and 63% of groups facilitated by an LLM, yet these differences between treatments are also indistinguishable (𝜒 2(3, 𝑁= 281) = 5.6, p = 0.13).” |  |

*Why est_uwlm_decision_main is the main estimate:* Rates and omnibus test of decisions under theoretically strict UWLM evaluation.

### est_uwlm_deviation — In Hidden Profile Task, LLM facilitation versus No facilitation on Proportion of groups who deviated from UWLM-optimal option, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_uwlm_deviation_main | main | text | Chi-square test of proportions |  |  |  |  |  |  |  |  |  | other (omnibus chi-square) |  |  |  | 0.057 | p = 0.057 | 𝜒 2(3, 𝑁=281)= 7.52 |  | p. 13 ✓ “Similarly, the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments (𝜒 2(3, 𝑁=281)= 7.52, p = 0.057).” |  |

*Why est_uwlm_deviation_main is the main estimate:* Omnibus test of deviation from the theoretically optimal UWLM outcome.

### est_tlx_mental — In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Mental demand), for full sample

*No estimate mapped.*

### est_tlx_physical — In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Physical demand), for full sample

*No estimate mapped.*

### est_tlx_temporal — In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Temporal demand), for full sample

*No estimate mapped.*

### est_tlx_performance — In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Performance), for full sample

*No estimate mapped.*

### est_tlx_effort — In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Effort), for full sample

*No estimate mapped.*

### est_tlx_frustration — In Hidden Profile Task, LLM facilitation versus No facilitation on NASA Task Load Index (Frustration), for full sample

*No estimate mapped.*

### est_group_contribution — In Hidden Profile Task, LLM facilitation versus No facilitation on Perceived ability to contribute to discussion, for full sample

*No estimate mapped.*

### est_group_agency — In Hidden Profile Task, LLM facilitation versus No facilitation on Perceived ability to influence decision, for full sample

*No estimate mapped.*

### est_group_productivity — In Hidden Profile Task, LLM facilitation versus No facilitation on Perceived productivity of discussion, for full sample

*No estimate mapped.*

### est_group_structure — In Hidden Profile Task, LLM facilitation versus No facilitation on Perceived structure of decision-making, for full sample

*No estimate mapped.*

### est_group_cohesion — In Hidden Profile Task, LLM facilitation versus No facilitation on Preference to repeat task with same group, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_group_cohesion_main | main | text | ANOVA F-test across treatments |  |  |  |  |  |  |  |  |  | other (omnibus F-test) |  |  |  | 0.89 | p = 0.89 | F(3,277) = 0.21 |  | p. 14 ✓ “Group cohesion... ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions (F(3,277) = 0.21, p = 0.89).” |  |

*Why est_group_cohesion_main is the main estimate:* Omnibus test demonstrating no significant differences in group cohesion.

### est_fac_elicitation — In Hidden Profile Task, LLM facilitation versus Human facilitation on Facilitator encouraged sharing information, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fac_elicitation_main | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 0.41 | 0.41 | mean_difference | scale points |  | [0.22, 0.6] | 0.001 | p < 0.001 | t(138) = 4.18 |  | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001)” |  |

*Why est_fac_elicitation_main is the main estimate:* Primary estimate of the relative effect of LLM vs Human on perceived elicitation.

### est_fac_summarization — In Hidden Profile Task, LLM facilitation versus Human facilitation on Facilitator helped summarize information, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fac_summarization_main | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 0.59 | 0.59 | mean_difference | scale points |  | [0.39, 0.79] | 0.001 | p < 0.001 | t(138) = 5.87 |  | p. 16 ✓ “and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001)” |  |

*Why est_fac_summarization_main is the main estimate:* Primary estimate of the relative effect of LLM vs Human on perceived summarization.

### est_fac_distracting — In Hidden Profile Task, LLM facilitation versus Human facilitation on Facilitator was distracting, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fac_distracting_main | main | text | Independent-samples t-test |  |  |  |  |  |  |  | Δ = 0.38 | 0.38 | mean_difference | scale points |  | [0.21, 0.56] | 0.001 | p < 0.001 | t(138) = 4.29 |  | p. 16 ✓ “but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001)” |  |

*Why est_fac_distracting_main is the main estimate:* Primary estimate of the relative effect of LLM vs Human on perceived distraction.

### est_fac_message_count — In Hidden Profile Task, LLM facilitation versus Human facilitation on Messages sent by facilitator, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fac_message_count_main | main | text | Independent-samples t-test |  | 9.0 |  |  | 7.0 |  |  |  |  | mean_difference | messages |  |  | 0.007 | p = 0.007 | t(138) = 2.74 |  | p. 11 ✓ “Human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages... t(138) = 2.74, p = 0.007” |  |

*Why est_fac_message_count_main is the main estimate:* Comparison of activity levels across facilitator conditions.

### Estimands without a number

- est_max_new_facts: No numerical estimates are provided in the text or exhibits; Figure 4 contains unlabelled scatter plots.
- est_tlx_mental: No numerical estimates are provided in the text or exhibits; Figure 5 contains unlabelled scatter plots.
- est_tlx_physical: No numerical estimates are provided in the text or exhibits; Figure 5 contains unlabelled scatter plots.
- est_tlx_temporal: No numerical estimates are provided in the text or exhibits; Figure 5 contains unlabelled scatter plots.
- est_tlx_performance: No numerical estimates are provided in the text or exhibits; Figure 5 contains unlabelled scatter plots.
- est_tlx_effort: No numerical estimates are provided in the text or exhibits; Figure 5 contains unlabelled scatter plots.
- est_tlx_frustration: No numerical estimates are provided in the text or exhibits; Figure 5 contains unlabelled scatter plots.
- est_group_contribution: No numerical estimates are provided in the text or exhibits; Figure 6 contains unlabelled scatter plots.
- est_group_agency: No numerical estimates are provided in the text or exhibits; Figure 6 contains unlabelled scatter plots.
- est_group_productivity: No numerical estimates are provided in the text or exhibits; Figure 6 contains unlabelled scatter plots.
- est_group_structure: No numerical estimates are provided in the text or exhibits; Figure 6 contains unlabelled scatter plots.

### Effect estimates in the exhibits that belong to no estimand

- text, (p. 11): Difference in average number of facts shared between the one-time message treatment and no facilitation
- text, (p. 11): Difference in average number of facts shared between human facilitation and no facilitation
- text, (p. 13): Multinomial logit coefficients predicting the odds of choosing Eldoron over Myloria based on normative option scores
- text, (p. 13): Multinomial logit coefficients predicting the odds of choosing Cragnio over Myloria based on normative option scores

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "team" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null (p. 5 ✓) |
| period_start_month | null |
| period_end_year | null (p. 5 ✓) |
| period_end_month | null |
| sample_size | 1475 (p. 5 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "no" (p. 5 ✓) |
| focus_topic | ["other"] [proposed: group decision making] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Hidden Profile Task" |
| task_label | "evaluation_selection" (p. 6 ✗) |
| soc_major_group | "not_applicable" (p. 6 ✗) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No facilitation" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "Groups of five decision makers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 70 (p. 5 ✓) |
| arm_description | "Groups completed the task without any facilitative support." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "One-time message" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 5 ✓) |
| sample_population | "Groups of five decision makers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 71 (p. 5 ✓) |
| arm_description | "Groups were shown a one-time message encouraging information sharing at the beginning." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Human facilitation" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 5 ✓) |
| sample_population | "Groups of five decision makers and one human facilitator" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 70 (p. 5 ✓) |
| arm_description | "A sixth human participant was added to the group to act as a neutral facilitator." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "LLM facilitation" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Groups of five decision makers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✗) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 70 (p. 5 ✓) |
| arm_description | "An LLM (GPT-4o) acted as a facilitator." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 5 ✓) |
| ai_role | "other" [proposed: facilitator] (p. 5 ✓) |
| is_agentic | false (p. 25 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 35 result row(s) (17 reference-arm rows, 34 marked main). Quotes found: 116/122.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total number of distinct facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Total number of distinct facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ = 2.9 |  | p < 0.001 | text |
| T1 | T3 | C | Total number of distinct facts surfaced by a group | full sample |  | supporting |  |  |  |  | 0.61 |  |  | text |
| T1 | T1 |  | Total number of distinct facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | T1 | Total number of distinct facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ= 1.58 |  | 0.021 | text |
| T1 | T2 |  | Total number of distinct facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | T2 | Total number of distinct facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ= 2.47 |  | p < 0.001 | text |
| T1 | C |  | Average number of overall messages sent by group members | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Average number of overall messages sent by group members | full sample |  | main | ✓ |  |  |  |  |  | 0.71 | text |
| T1 | C |  | Discussion fact density | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Discussion fact density | full sample |  | main | ✓ |  |  |  | Δ = 0.067 |  | 0.002 | text |
| T1 | C |  | Inequality in city coverage | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Inequality in city coverage | full sample |  | main | ✓ |  |  |  | Δ = -0.05 |  | 0.017 | text |
| T1 | C |  | Minimum individual contribution to fact aggregation | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Minimum individual contribution to fact aggregation | full sample |  | main | ✓ |  |  |  | Δ = 0.41 |  | 0.003 | text |
| T1 | C |  | Minimum individual contribution to fact aggregation | groups in which all members contribute at least one fact |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Minimum individual contribution to fact aggregation | groups in which all members contribute at least one fact |  | main | ✓ |  |  |  |  |  | 0.25 | text |
| T1 | C |  | Full participation | full sample |  | reference | ✓ |  | 39.0 |  |  |  |  | text |
| T1 | T3 | C | Full participation | full sample |  | main | ✓ |  | 61.0 |  |  |  | 0.044 | text |
| T1 | C |  | Actual decision made by the group (Eldoron) | full sample |  | reference | ✓ |  | 31.0 |  |  |  |  | text |
| T1 | T3 | C | Actual decision made by the group (Eldoron) | full sample |  | main | ✓ |  | 23.0 |  |  |  | 0.42 | text |
| T1 | C |  | Decision the group would make under UWLM | full sample |  | reference | ✓ |  | 60.0 |  |  |  |  | text |
| T1 | T3 | C | Decision the group would make under UWLM | full sample |  | main | ✓ |  | 63.0 |  |  |  | 0.13 | text |
| T1 | C |  | Proportion of groups who deviated from UWLM-optimal option | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Proportion of groups who deviated from UWLM-optimal option | full sample |  | main | ✓ |  |  |  |  |  | 0.057 | text |
| T1 | C |  | Preference to repeat task with same group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C | Preference to repeat task with same group | full sample |  | main | ✓ |  |  |  |  |  | 0.89 | text |
| T1 | T2 |  | Facilitator encouraged sharing information | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | T2 | Facilitator encouraged sharing information | full sample |  | main | ✓ |  |  |  | Δ = 0.41 |  | p < 0.001 | text |
| T1 | T2 |  | Facilitator helped summarize information | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | T2 | Facilitator helped summarize information | full sample |  | main | ✓ |  |  |  | Δ = 0.59 |  | p < 0.001 | text |
| T1 | T2 |  | Facilitator was distracting | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | T2 | Facilitator was distracting | full sample |  | main | ✓ |  |  |  | Δ = 0.38 |  | p < 0.001 | text |
| T1 | T2 |  | Messages sent by facilitator | full sample |  | reference | ✓ |  | 9.0 |  |  |  |  | text |
| T1 | T3 | T2 | Messages sent by facilitator | full sample |  | main | ✓ |  | 7.0 |  |  |  | 0.007 | text |

### Checks: 14 failing, 52 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 6): "tasked with selecting one of three fictional cities to host an international sporting event"
- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 6): "tasked with selecting one of three fictional cities to host an international sporting event"
- **fail** `tasks[0].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 6): "selecting one of three fictional cities to host an international sporting event"
- **fail** `tasks[0].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 6): "selecting one of three fictional cities to host an international sporting event"
- **fail** `tasks[0].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 6): "selecting one of three fictional cities to host an international sporting event"
- **fail** `tasks[0].arms[3].sample_expertise` quote_not_found: quote not found in the PDF text (p. 6): "selecting one of three fictional cities to host an international sporting event"
- **fail** `tasks[0].arms` several_baselines: more than one baseline arm
- **fail** `tasks[0].results[8].effect_type` not_in_options: 'other (omnibus F-test)' is not a category of effect_type
- **fail** `tasks[0].results[16].effect_type` not_in_options: 'other (omnibus F-test)' is not a category of effect_type
- **fail** `tasks[0].results[18].effect_type` not_in_options: 'other (omnibus chi-square)' is not a category of effect_type
- **fail** `tasks[0].results[20].effect_type` not_in_options: 'other (omnibus chi-square)' is not a category of effect_type
- **fail** `tasks[0].results[22].effect_type` not_in_options: 'other (omnibus chi-square)' is not a category of effect_type
- **fail** `tasks[0].results[24].effect_type` not_in_options: 'other (omnibus chi-square)' is not a category of effect_type
- **fail** `tasks[0].results[26].effect_type` not_in_options: 'other (omnibus F-test)' is not a category of effect_type
- **warn** `tasks[0].results[7].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[8].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[33].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[34].finding_type` other_without_term: finding_type is other without a proposed term
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on fac_distracting
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on fac_message_count
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on fac_elicitation
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on fac_summarization
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on group_agency
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on uwlm_decision
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on fac_distracting
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on tlx_performance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on min_new_facts
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on fac_message_count
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on fact_density
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on optimal_decision
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on group_structure
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on uwlm_deviation
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on tlx_temporal
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on tlx_mental
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on group_contribution
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on max_new_facts
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on gini_coverage
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on full_participation
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on overall_messages
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on tlx_frustration
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on group_cohesion
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on group_productivity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on fac_elicitation
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on fac_summarization
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on tlx_physical
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on tlx_effort
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on group_agency
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on uwlm_decision
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on tlx_performance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on min_new_facts
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on fact_density
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on optimal_decision
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on group_structure
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on uwlm_deviation
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on tlx_temporal
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on tlx_mental
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on group_contribution
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on max_new_facts
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on gini_coverage
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on full_participation
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on overall_messages
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on tlx_frustration
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on group_cohesion
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on group_productivity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on tlx_physical
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T2 on tlx_effort
