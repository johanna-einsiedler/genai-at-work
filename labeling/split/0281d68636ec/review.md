# Split extraction, a trial — Bringing Everyone to the Table: An Experimental Study of LLM-Facilitated Group Decision Making (0281d68636ec)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 121,752 input and 86,483 output tokens, about $1.28. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Hidden Profile Task | Groups of 5 decision makers complete a hidden profile task to select a fictional city to host a sporting event, with asymmetric information distribution, communicating via a chat interface for 10 minutes. | 1,475 participants recruited from Prolific into 281 groups | p. 6 ✓ “In this experiment’s hidden profile task, groups were tasked with selecting one of three fictional cities—Eldoron, Myloria, and Cragnio—to host an international sporting event akin to the Olympics.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | None | No facilitation ('None'), in which a group completed the task without any facilitative support. | Groups of five decision makers | 70 | p. 5 ✓ “No facilitation (“None”, N=70 groups), in which a group completed the task without any facilitative support.” | p. 5 ✓ “No facilitation (“None”, N=70 groups), in which a group completed the task without any facilitative support.” |
| C2 | T1 | yes | placebo_tool | Message | A one-time message ('Message'), in which the group was shown a message encouraging everyone to share relevant information at the beginning of deliberation. | Groups of five decision makers | 71 | p. 5 ✓ “A one-time message (“Message”, N=71 groups), in which the group was shown a message” | p. 5 ✓ “A one-time message (“Message”, N=71 groups), in which the group was shown a message saying “People may have different information about what is being discussed in this meeting” |
| C3 | T1 | yes | no_ai_concurrent | Human | Human facilitation ('Human'), in which a sixth human participant was added to the group to act as a facilitator without access to private task information. | Groups of five decision makers (and a sixth participant acting as facilitator) | 70 | p. 5 ✓ “Human facilitation (“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” | p. 5 ✓ “Human facilitation (“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” |
| T1 | T1 |  |  | LLM | LLM facilitation ('LLM'), in which an LLM (GPT-4o) acted as a facilitator, sending a message to the group every 90 seconds and responding when addressed. | Groups of five decision makers | 70 | p. 5 ✓ “LLM facilitation (“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” | p. 5 ✓ “LLM facilitation (“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total number of distinct facts mentioned | facts | up | performance | output_count | productivity_time | worker | each message sent by participants is annotated by GPT-4o to identify all directly or indirectly mentioned facts | p. 7 ✓ “To answer RQ1, our pre-registered primary outcome is the volume of information covered within each group, operationalized as the total number of distinct facts mentioned during the group’s discussion” |
| O2 | Discussion density (facts surfaced per message) | facts per message | up | performance | throughput | productivity_time | worker | the ratio of facts surfaced to the number of messages sent in the discussion (excluding facilitator messages) | p. 8 ✓ “Discussion density, defined as the ratio of facts surfaced to the number of messages sent in the discussion (excluding facilitator messages), allows us to differentiate between an increase in fact sharing driven by longer conversations” |
| O3 | Gini coefficient of covered facts across options | Gini coefficient | down | performance | dispersion | performance_dispersion | output | the Gini coefficient of the facts surfaced for each of the three options within a group | p. 8 ✓ “To understand the impact of facilitation on option exploration, we measure the Gini coefficient of the facts surfaced for each of the three options within a group” |
| O4 | Overall messages sent by the group members | messages | neutral | performance | output_count | productivity_time | worker | the average number of overall messages sent by the group members (excluding the facilitators) | p. 11 ✓ “we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments” |
| O5 | Minimum number of new facts shared by any group member | facts | up | performance | output_count | productivity_time | worker | measuring the minimum number of new facts added to the discussion by an individual group member | p. 12 ✓ “LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation” |
| O6 | Maximum number of new facts shared by an individual group member | facts | up | performance | output_count | productivity_time | worker | measuring the maximum number of new facts added to the discussion by an individual group member | p. 12 ✓ “but not the maximum number of new facts shared by an individual (as illustrated in Figures 4A and 4B, respectively).” |
| O7 | Group achieved full participation | probability | up | behaviour |  | other | worker | whether every member has surfaced at least one new fact not previously mentioned in the discussion | p. 9 ✓ “A distinct but related measure is whether a group achieves full participation, which we define as whether every member has surfaced at least one new fact not previously mentioned in the discussion.” |
| O8 | Eldoron (the optimal choice) was chosen by the group | probability | up | performance | pass_rate | productivity_quality | output | the option reported to be the group's decision by a majority of its members | p. 9 ✓ “We contrast this normative decision to the actual decision made by the group, defined as the option reported to be the group’s decision by a majority of its members, excluding human facilitators.” |
| O9 | Eldoron would have been chosen under UWLM | probability | up | performance | pass_rate | productivity_quality | output | the decision the group would make under a unit-weight linear model of decision making based on surfaced facts | p. 9 ✓ “and use these scores to find the decision the group would make under a unit-weight linear model of decision making.” |
| O10 | Proportion of groups who would have chosen Eldoron under UWLM but did not | probability | down | performance | error_count | productivity_quality | output | the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so | p. 13 ✓ “Similarly, the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments” |
| O11 | Mental demand (NASA TLX) | rating | down | subjective |  | secondary_outcome | worker | discrete scale of 1 (“very little”) to 7 (“very much”) | p. 9 ✓ “Subjective task experience is measured through the NASA Task Load Index [24], a 6-item instrument capturing perceived workload across mental, physical, and temporal demand, as well as performance, effort, and frustration.” |
| O12 | Physical demand (NASA TLX) | rating | down | subjective |  | secondary_outcome | worker | discrete scale of 1 (“very little”) to 7 (“very much”) | p. 14 ✓ “The TLX measures perceptions of a workload along six dimensions: mental demand (A), physical demand (B), temporal demand (C), performance (D), effort (E), and frustration (F).” |
| O13 | Temporal demand (NASA TLX) | rating | down | subjective |  | secondary_outcome | worker | discrete scale of 1 (“very little”) to 7 (“very much”) | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation” |
| O14 | Performance (NASA TLX) | rating | up | subjective |  | secondary_outcome | worker | discrete scale of 1 (“very little”) to 7 (“very much”) | p. 14 ✓ “and high levels of perceived success in the task assigned to them (Figure 5D).” |
| O15 | Effort (NASA TLX) | rating | down | subjective |  | secondary_outcome | worker | discrete scale of 1 (“very little”) to 7 (“very much”) | p. 14 ✓ “Participants individually answered each question on a discrete scale of 1 (“very little”) to 7 (“very much”).” |
| O16 | Frustration (NASA TLX) | rating | down | subjective |  | secondary_outcome | worker | discrete scale of 1 (“very little”) to 7 (“very much”) | p. 14 ✓ “Responses were averaged within each group, and each scatter marker represents a single group.” |
| O17 | Perceived ability to contribute to the group discussion | rating | up | subjective |  | secondary_outcome | worker | rating their agreement with each statement on a discrete scale of 1 (“strongly disagree”) to 5 (“strongly agree”) | p. 10 ✓ “participation and inclusion (“I feel that I was able to contribute to the group discussion”), agency (“I feel that I was able to influence the group’s decision”)” |
| O18 | Perceived ability to influence the group's decision | rating | up | subjective |  | secondary_outcome | worker | rating their agreement with each statement on a discrete scale of 1 (“strongly disagree”) to 5 (“strongly agree”) | p. 10 ✓ “productivity (“The group’s discussion felt productive”), and structure (“The group had a structured way of collecting and summarizing information to reach a decision”).” |
| O19 | Perceived productivity of the group's discussion | rating | up | subjective |  | secondary_outcome | worker | rating their agreement with each statement on a discrete scale of 1 (“strongly disagree”) to 5 (“strongly agree”) | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| O20 | Perceived structure of the group | rating | up | subjective |  | secondary_outcome | worker | rating their agreement with each statement on a discrete scale of 1 (“strongly disagree”) to 5 (“strongly agree”) | p. 15 ✓ “Participants were individually asked to evaluate their group (A-D) and facilitator (E-H) by rating their agreement with each statement on a discrete scale of 1 (“strongly disagree”) to 5 (“strongly agree”).” |
| O21 | Group cohesion | probability | up | subjective |  | secondary_outcome | worker | the mean proportion of group members who said they would want to repeat the task with the same group, as opposed to a random group | p. 10 ✓ “The final item of the group evaluation intended to measure group cohesion, by asking a binary question of whether the participant would hypothetically prefer to repeat the task with the same group or a new, random group.” |
| O22 | Facilitator encouraged the group to share information | rating | up | subjective |  | secondary_outcome | worker | rating their agreement with each statement on a discrete scale of 1 (“strongly disagree”) to 5 (“strongly agree”) | p. 10 ✓ “information elicitation (“The facilitator encouraged the group to share information”), information synthesis (“The facilitator helped the group summarize the information shared to reach a decision”)” |
| O23 | Facilitator helped the group summarize the information shared | rating | up | subjective |  | secondary_outcome | worker | rating their agreement with each statement on a discrete scale of 1 (“strongly disagree”) to 5 (“strongly agree”) | p. 10 ✓ “task focus (“The facilitator was able to keep the group focused on the task”), and distraction and process interruption (“The facilitator was distracting”).” |
| O24 | Facilitator was able to keep the group focused on the task | rating | up | subjective |  | secondary_outcome | worker | rating their agreement with each statement on a discrete scale of 1 (“strongly disagree”) to 5 (“strongly agree”) | p. 14 ✓ “In both the “Human” and “LLM” conditions, facilitators were rated positively for their ability to elicit information, summarize the discussion, and keep the group on task (Figure 6E-G, respectively).” |
| O25 | Facilitator was distracting | rating | down | subjective |  | secondary_outcome | worker | rating their agreement with each statement on a discrete scale of 1 (“strongly disagree”) to 5 (“strongly agree”) | p. 16 ✓ “Both facilitators were rated as generally non-distracting (Figure 6H), but the LLM was rated as more distracting” |
| O26 | Preferred facilitation type if task were to be repeated | count | neutral | subjective |  | adoption_usage | worker | Participants individually reported their preferred facilitation type if they were to hypothetically repeat the task | p. 10 ✓ “The facilitator evaluation concludes by asking “You completed the task with [no, a human, an AI] facilitator. If you were to repeat the task, which type of facilitation would you prefer?”” |
| O27 | Number of messages sent by the facilitator | messages | neutral | behaviour |  | productivity_time | worker | human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages | p. 11 ✓ “Human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages” |
| O28 | Length of the facilitator's messages | words | neutral | behaviour |  | other | worker | average human facilitator message was much shorter with a length of 9 words, compared to the average LLM facilitator message containing 79 words | p. 11 ✓ “yet the average human facilitator message was much shorter with a length of 9 words, compared to the average LLM facilitator message containing 79 words.” |
| O29 | Proportion of facilitator messages that directly addressed a group member | probability | neutral | behaviour |  | other | worker | On average, 25% of a human facilitator’s messages in a discussion directly addressed a group member, while LLM facilitators did so in 68% of the messages | p. 12 ✓ “On average, 25% of a human facilitator’s messages in a discussion directly addressed a group member, while LLM facilitators did so in 68% of the messages they shared” |
| O30 | Facilitator directly addressed a group member at least once | probability | neutral | behaviour |  | other | worker | the LLM facilitator directly addressed a group member at least once in every group it interacted with, yet only 77% of human facilitators ever did so. | p. 12 ✓ “the LLM facilitator directly addressed a group member at least once in every group it interacted with, yet only 77% of human facilitators ever did so.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_C1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 3A | In Hidden Profile Task, LLM vs None on Total number of distinct facts mentioned, for full sample. | p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions” |
| E_O1_C2 | T1 | T1 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 3A | In Hidden Profile Task, LLM vs Message on Total number of distinct facts mentioned, for full sample. | p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: ... for "Message"” |
| E_O1_C3 | T1 | T1 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Figure 3A | In Hidden Profile Task, LLM vs Human on Total number of distinct facts mentioned, for full sample. | p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: ... for "Human".” |
| E_O2_C1 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 3B | In Hidden Profile Task, LLM vs None on Discussion density (facts surfaced per message), for full sample. | p. 11 ✓ “LLM-facilitated discussions were more information dense than unfacilitated discussions on average ... (t(138) = 3.17)” |
| E_O2_C2 | T1 | T1 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Figure 3B | In Hidden Profile Task, LLM vs Message on Discussion density (facts surfaced per message), for full sample. | p. 12 ✓ “(B) shows the density of facts in a conversation (# facts surfaced / # messages, excluding facilitator messages). ... Scatter markers each represent a single group.” |
| E_O2_C3 | T1 | T1 vs C3 | O2 | full sample |  | ai_vs_no_ai |  | Figure 3B | In Hidden Profile Task, LLM vs Human on Discussion density (facts surfaced per message), for full sample. | p. 12 ✓ “(B) shows the density of facts in a conversation (# facts surfaced / # messages, excluding facilitator messages). ... Scatter markers each represent a single group.” |
| E_O3_C1 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Figure 3C | In Hidden Profile Task, LLM vs None on Gini coefficient of covered facts across options, for full sample. | p. 11 ✓ “decrease in the average Gini coefficient of covered facts for each city ... in groups with no facilitation (t(138) = -2.42)” |
| E_O3_C2 | T1 | T1 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Figure 3C | In Hidden Profile Task, LLM vs Message on Gini coefficient of covered facts across options, for full sample. | p. 12 ✓ “(C) shows the Gini coefficient of each group’s covered information across each of the three options. Error bars indicate 95% confidence intervals” |
| E_O3_C3 | T1 | T1 vs C3 | O3 | full sample |  | ai_vs_no_ai |  | Figure 3C | In Hidden Profile Task, LLM vs Human on Gini coefficient of covered facts across options, for full sample. | p. 12 ✓ “(C) shows the Gini coefficient of each group’s covered information across each of the three options. Error bars indicate 95% confidence intervals” |
| E_O4_C1 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs None on Overall messages sent by the group members, for full sample. | p. 11 ✓ “we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments (F(3,277) = 0.46, p = 0.71)” |
| E_O4_C2 | T1 | T1 vs C2 | O4 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Message on Overall messages sent by the group members, for full sample. | p. 11 ✓ “we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments (F(3,277) = 0.46, p = 0.71)” |
| E_O4_C3 | T1 | T1 vs C3 | O4 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Human on Overall messages sent by the group members, for full sample. | p. 11 ✓ “we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments (F(3,277) = 0.46, p = 0.71)” |
| E_O5_C1 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Figure 4A | In Hidden Profile Task, LLM vs None on Minimum number of new facts shared by any group member, for full sample. | p. 12 ✓ “LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation” |
| E_O5_C2 | T1 | T1 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Figure 4A | In Hidden Profile Task, LLM vs Message on Minimum number of new facts shared by any group member, for full sample. | p. 13 ✓ “(A) and (B) show the minimum and maximum number of distinct facts surfaced by any individual group member, respectively. Error bars indicate 95% confidence intervals” |
| E_O5_C3 | T1 | T1 vs C3 | O5 | full sample |  | ai_vs_no_ai |  | Figure 4A | In Hidden Profile Task, LLM vs Human on Minimum number of new facts shared by any group member, for full sample. | p. 13 ✓ “(A) and (B) show the minimum and maximum number of distinct facts surfaced by any individual group member, respectively. Error bars indicate 95% confidence intervals” |
| E_O5_C1_sub | T1 | T1 vs C | O5 | groups in which all members contribute at least one fact |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs None on Minimum number of new facts shared by any group member, for groups in which all members contribute at least one fact. | p. 12 ✓ “When restricting to groups in which all members contribute at least one fact, we do not observe differences between treatments in the minimum number of facts shared” |
| E_O5_C2_sub | T1 | T1 vs C2 | O5 | groups in which all members contribute at least one fact |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Message on Minimum number of new facts shared by any group member, for groups in which all members contribute at least one fact. | p. 12 ✓ “When restricting to groups in which all members contribute at least one fact, we do not observe differences between treatments in the minimum number of facts shared” |
| E_O5_C3_sub | T1 | T1 vs C3 | O5 | groups in which all members contribute at least one fact |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Human on Minimum number of new facts shared by any group member, for groups in which all members contribute at least one fact. | p. 12 ✓ “When restricting to groups in which all members contribute at least one fact, we do not observe differences between treatments in the minimum number of facts shared” |
| E_O6_C1 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 4B | In Hidden Profile Task, LLM vs None on Maximum number of new facts shared by an individual group member, for full sample. | p. 12 ✓ “but not the maximum number of new facts shared by an individual (as illustrated in Figures 4A and 4B, respectively).” |
| E_O6_C2 | T1 | T1 vs C2 | O6 | full sample |  | ai_vs_no_ai |  | Figure 4B | In Hidden Profile Task, LLM vs Message on Maximum number of new facts shared by an individual group member, for full sample. | p. 13 ✓ “(A) and (B) show the minimum and maximum number of distinct facts surfaced by any individual group member, respectively. Error bars indicate 95% confidence intervals” |
| E_O6_C3 | T1 | T1 vs C3 | O6 | full sample |  | ai_vs_no_ai |  | Figure 4B | In Hidden Profile Task, LLM vs Human on Maximum number of new facts shared by an individual group member, for full sample. | p. 13 ✓ “(A) and (B) show the minimum and maximum number of distinct facts surfaced by any individual group member, respectively. Error bars indicate 95% confidence intervals” |
| E_O7_C1 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs None on Group achieved full participation, for full sample. | p. 13 ✓ “While only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups” |
| E_O7_C2 | T1 | T1 vs C2 | O7 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Message on Group achieved full participation, for full sample. | p. 13 ✓ “While only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups” |
| E_O7_C3 | T1 | T1 vs C3 | O7 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Human on Group achieved full participation, for full sample. | p. 13 ✓ “While only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups” |
| E_O8_C1 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs None on Eldoron (the optimal choice) was chosen by the group, for full sample. | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |
| E_O8_C2 | T1 | T1 vs C2 | O8 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Message on Eldoron (the optimal choice) was chosen by the group, for full sample. | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |
| E_O8_C3 | T1 | T1 vs C3 | O8 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Human on Eldoron (the optimal choice) was chosen by the group, for full sample. | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |
| E_O9_C1 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs None on Eldoron would have been chosen under UWLM, for full sample. | p. 13 ✓ “Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |
| E_O9_C2 | T1 | T1 vs C2 | O9 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Message on Eldoron would have been chosen under UWLM, for full sample. | p. 13 ✓ “Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |
| E_O9_C3 | T1 | T1 vs C3 | O9 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Human on Eldoron would have been chosen under UWLM, for full sample. | p. 13 ✓ “Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |
| E_O10_C1 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs None on Proportion of groups who would have chosen Eldoron under UWLM but did not, for full sample. | p. 13 ✓ “Similarly, the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments (chi2(3, N=281) = 7.52, p = 0.057).” |
| E_O10_C2 | T1 | T1 vs C2 | O10 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Message on Proportion of groups who would have chosen Eldoron under UWLM but did not, for full sample. | p. 13 ✓ “Similarly, the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments (chi2(3, N=281) = 7.52, p = 0.057).” |
| E_O10_C3 | T1 | T1 vs C3 | O10 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Human on Proportion of groups who would have chosen Eldoron under UWLM but did not, for full sample. | p. 13 ✓ “Similarly, the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments (chi2(3, N=281) = 7.52, p = 0.057).” |
| E_O11_C1 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 5A | In Hidden Profile Task, LLM vs None on Mental demand (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O11_C2 | T1 | T1 vs C2 | O11 | full sample |  | ai_vs_no_ai |  | Figure 5A | In Hidden Profile Task, LLM vs Message on Mental demand (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O11_C3 | T1 | T1 vs C3 | O11 | full sample |  | ai_vs_no_ai |  | Figure 5A | In Hidden Profile Task, LLM vs Human on Mental demand (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O12_C1 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Figure 5B | In Hidden Profile Task, LLM vs None on Physical demand (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O12_C2 | T1 | T1 vs C2 | O12 | full sample |  | ai_vs_no_ai |  | Figure 5B | In Hidden Profile Task, LLM vs Message on Physical demand (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O12_C3 | T1 | T1 vs C3 | O12 | full sample |  | ai_vs_no_ai |  | Figure 5B | In Hidden Profile Task, LLM vs Human on Physical demand (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O13_C1 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Figure 5C | In Hidden Profile Task, LLM vs None on Temporal demand (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O13_C2 | T1 | T1 vs C2 | O13 | full sample |  | ai_vs_no_ai |  | Figure 5C | In Hidden Profile Task, LLM vs Message on Temporal demand (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O13_C3 | T1 | T1 vs C3 | O13 | full sample |  | ai_vs_no_ai |  | Figure 5C | In Hidden Profile Task, LLM vs Human on Temporal demand (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O14_C1 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure 5D | In Hidden Profile Task, LLM vs None on Performance (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O14_C2 | T1 | T1 vs C2 | O14 | full sample |  | ai_vs_no_ai |  | Figure 5D | In Hidden Profile Task, LLM vs Message on Performance (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O14_C3 | T1 | T1 vs C3 | O14 | full sample |  | ai_vs_no_ai |  | Figure 5D | In Hidden Profile Task, LLM vs Human on Performance (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O15_C1 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure 5E | In Hidden Profile Task, LLM vs None on Effort (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O15_C2 | T1 | T1 vs C2 | O15 | full sample |  | ai_vs_no_ai |  | Figure 5E | In Hidden Profile Task, LLM vs Message on Effort (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O15_C3 | T1 | T1 vs C3 | O15 | full sample |  | ai_vs_no_ai |  | Figure 5E | In Hidden Profile Task, LLM vs Human on Effort (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O16_C1 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure 5F | In Hidden Profile Task, LLM vs None on Frustration (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O16_C2 | T1 | T1 vs C2 | O16 | full sample |  | ai_vs_no_ai |  | Figure 5F | In Hidden Profile Task, LLM vs Message on Frustration (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O16_C3 | T1 | T1 vs C3 | O16 | full sample |  | ai_vs_no_ai |  | Figure 5F | In Hidden Profile Task, LLM vs Human on Frustration (NASA TLX), for full sample. | p. 14 ✓ “participants reported generally low levels of mental, physical, and temporal demand, as well as effort and irritation (Figure 5A-C, E-F respectively), and high levels of perceived success” |
| E_O17_C1 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure 6A | In Hidden Profile Task, LLM vs None on Perceived ability to contribute to the group discussion, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O17_C2 | T1 | T1 vs C2 | O17 | full sample |  | ai_vs_no_ai |  | Figure 6A | In Hidden Profile Task, LLM vs Message on Perceived ability to contribute to the group discussion, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O17_C3 | T1 | T1 vs C3 | O17 | full sample |  | ai_vs_no_ai |  | Figure 6A | In Hidden Profile Task, LLM vs Human on Perceived ability to contribute to the group discussion, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O18_C1 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure 6B | In Hidden Profile Task, LLM vs None on Perceived ability to influence the group's decision, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O18_C2 | T1 | T1 vs C2 | O18 | full sample |  | ai_vs_no_ai |  | Figure 6B | In Hidden Profile Task, LLM vs Message on Perceived ability to influence the group's decision, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O18_C3 | T1 | T1 vs C3 | O18 | full sample |  | ai_vs_no_ai |  | Figure 6B | In Hidden Profile Task, LLM vs Human on Perceived ability to influence the group's decision, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O19_C1 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  | Figure 6C | In Hidden Profile Task, LLM vs None on Perceived productivity of the group's discussion, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O19_C2 | T1 | T1 vs C2 | O19 | full sample |  | ai_vs_no_ai |  | Figure 6C | In Hidden Profile Task, LLM vs Message on Perceived productivity of the group's discussion, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O19_C3 | T1 | T1 vs C3 | O19 | full sample |  | ai_vs_no_ai |  | Figure 6C | In Hidden Profile Task, LLM vs Human on Perceived productivity of the group's discussion, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O20_C1 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure 6D | In Hidden Profile Task, LLM vs None on Perceived structure of the group, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O20_C2 | T1 | T1 vs C2 | O20 | full sample |  | ai_vs_no_ai |  | Figure 6D | In Hidden Profile Task, LLM vs Message on Perceived structure of the group, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O20_C3 | T1 | T1 vs C3 | O20 | full sample |  | ai_vs_no_ai |  | Figure 6D | In Hidden Profile Task, LLM vs Human on Perceived structure of the group, for full sample. | p. 14 ✓ “Similarly, groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure (Figure 6A-D, respectively), with no statistically meaningful differences between conditions.” |
| E_O21_C1 | T1 | T1 vs C | O21 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs None on Group cohesion, for full sample. | p. 14 ✓ “Group cohesion—the mean proportion of group members who said they would want to repeat the task with the same group, as opposed to a random group—ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions (F(3,277) = 0.21, p = 0.89).” |
| E_O21_C2 | T1 | T1 vs C2 | O21 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Message on Group cohesion, for full sample. | p. 14 ✓ “Group cohesion—the mean proportion of group members who said they would want to repeat the task with the same group, as opposed to a random group—ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions (F(3,277) = 0.21, p = 0.89).” |
| E_O21_C3 | T1 | T1 vs C3 | O21 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Human on Group cohesion, for full sample. | p. 14 ✓ “Group cohesion—the mean proportion of group members who said they would want to repeat the task with the same group, as opposed to a random group—ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions (F(3,277) = 0.21, p = 0.89).” |
| E_O22_C3 | T1 | T1 vs C3 | O22 | full sample |  | ai_vs_no_ai |  | Figure 6E | In Hidden Profile Task, LLM vs Human on Facilitator encouraged the group to share information, for full sample. | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001)” |
| E_O23_C3 | T1 | T1 vs C3 | O23 | full sample |  | ai_vs_no_ai |  | Figure 6F | In Hidden Profile Task, LLM vs Human on Facilitator helped the group summarize the information shared, for full sample. | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation ... and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001)” |
| E_O24_C3 | T1 | T1 vs C3 | O24 | full sample |  | ai_vs_no_ai |  | Figure 6G | In Hidden Profile Task, LLM vs Human on Facilitator was able to keep the group focused on the task, for full sample. | p. 14 ✓ “In both the “Human” and “LLM” conditions, facilitators were rated positively for their ability to elicit information, summarize the discussion, and keep the group on task (Figure 6E-G, respectively).” |
| E_O25_C3 | T1 | T1 vs C3 | O25 | full sample |  | ai_vs_no_ai |  | Figure 6H | In Hidden Profile Task, LLM vs Human on Facilitator was distracting, for full sample. | p. 16 ✓ “Both facilitators were rated as generally non-distracting (Figure 6H), but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001)” |
| E_O26_C1 | T1 | T1 vs C | O26 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Hidden Profile Task, LLM vs None on Preferred facilitation type if task were to be repeated, for full sample. | p. 16 ✓ “Overall, participants tended to prefer the facilitation style (or lack thereof) they experienced (Figure 7), suggesting that preferences may be shaped by direct experience.” |
| E_O26_C2 | T1 | T1 vs C2 | O26 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Hidden Profile Task, LLM vs Message on Preferred facilitation type if task were to be repeated, for full sample. | p. 16 ✓ “Overall, participants tended to prefer the facilitation style (or lack thereof) they experienced (Figure 7), suggesting that preferences may be shaped by direct experience.” |
| E_O26_C3 | T1 | T1 vs C3 | O26 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Hidden Profile Task, LLM vs Human on Preferred facilitation type if task were to be repeated, for full sample. | p. 16 ✓ “Overall, participants tended to prefer the facilitation style (or lack thereof) they experienced (Figure 7), suggesting that preferences may be shaped by direct experience.” |
| E_O27_C3 | T1 | T1 vs C3 | O27 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Human on Number of messages sent by the facilitator, for full sample. | p. 11 ✓ “human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages (by design, as detailed in Appendix D; t(138) = 2.74, p = 0.007)” |
| E_O28_C3 | T1 | T1 vs C3 | O28 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Human on Length of the facilitator's messages, for full sample. | p. 12 ✓ “yet the average human facilitator message was much shorter with a length of 9 words, compared to the average LLM facilitator message containing 79 words.” |
| E_O29_C3 | T1 | T1 vs C3 | O29 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Human on Proportion of facilitator messages that directly addressed a group member, for full sample. | p. 12 ✓ “On average, 25% of a human facilitator’s messages in a discussion directly addressed a group member, while LLM facilitators did so in 68% of the messages they shared” |
| E_O30_C3 | T1 | T1 vs C3 | O30 | full sample |  | ai_vs_no_ai |  |  | In Hidden Profile Task, LLM vs Human on Facilitator directly addressed a group member at least once, for full sample. | p. 12 ✓ “the LLM facilitator directly addressed a group member at least once in every group it interacted with, yet only 77% of human facilitators ever did so.” |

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

### Figure 1 (p. 8) — Experimental design. After reading an overview of the task and completing a brief comprehension check, participants were divided into groups of 5 decision makers (and a 6th participant member acting as facilitator, if assigned one) to proceed through the 3 stages of the experiment. (A) First, participants completed a 1-minute icebreaker exercise in which they met their group using the same discussion interface they would use for the main task. (B) After the icebreaker, groups had 10 minutes to complete the hidden profile task, and were randomized to either a control condition with no facilitative support, or one of the three facilitative treatments: “Message”, “Human”, or “LLM”. (C) After the main discussion, each participant completed an exit survey individually, in which they reported the group’s decision and their subjective attitudes towards the task, their group, and the facilitator, if they were assigned one.

Diagram showing the stages of the experimental design.

### Figure 2 (p. 9) — Experiment interface. On the left half of the screen, participants could review the general instructions and the unique set of information available to them about each of the 3 cities. On the right half, the group communicated through a shared chat window; participants could use “@” tags to directly address others, including the facilitator.

Screenshot of the task interface showing personal instructions and a shared chat window.

### Figure 3 (p. 12) — LLM facilitation increased fact sharing volume, density, and breadth during discussion. (A) shows the total number of facts surfaced by a group. (B) shows the density of facts in a conversation (# facts surfaced / # messages, excluding facilitator messages). (C) shows the Gini coefficient of each group’s covered information across each of the three options. Error bars indicate 95% confidence intervals, and may be smaller than the marker. Scatter markers each represent a single group. For readability, border markers in panel (A) indicate points out of the y-axis bounds.

Three dot-plot charts showing the total facts surfaced, discussion fact density, and Gini coefficient of coverage by experimental condition.

### Figure 4 (p. 13) — LLM facilitation increased the minimum individual contribution to fact aggregation. (A) and (B) show the minimum and maximum number of distinct facts surfaced by any individual group member, respectively. Error bars indicate 95% confidence intervals, and may be smaller than the marker. Scatter markers each represent a single group. Fact counts are discrete, but vertical jitter is added for visibility.

Two dot-plot charts showing minimum and maximum number of facts shared by a single group member across conditions.

### Figure 5 (p. 14) — NASA Task Load Index (TLX). The TLX measures perceptions of a workload along six dimensions: mental demand (A), physical demand (B), temporal demand (C), performance (D), effort (E), and frustration (F). Participants individually answered each question on a discrete scale of 1 (“very little”) to 7 (“very much”). Responses were averaged within each group, and each scatter marker represents a single group. Error bars indicate 95% confidence intervals, and may be smaller than the marker.

Dot-plot charts showing the responses for each TLX dimension across experimental conditions.

### Figure 6 (p. 15) — Subjective evaluations of group dynamics and facilitator effectiveness. Participants were individually asked to evaluate their group (A-D) and facilitator (E-H) by rating their agreement with each statement on a discrete scale of 1 (“strongly disagree”) to 5 (“strongly agree”). Responses were averaged within each group, and each scatter marker represents a single group. Error bars indicate 95% confidence intervals, and may be smaller than the marker.

Dot-plot charts visualizing the survey responses for perceived contribution, influence, productivity, structure, and facilitator evaluations.

### Figure 7 (p. 15) — Participant preferences for future facilitation. Participants individually reported their preferred facilitation type if they were to hypothetically repeat the task, grouped in the figure according to their initial facilitation experience (None, Message, Human, or LLM).

Stacked bar chart showing participant preferences for future facilitation conditional on their assigned condition.

### Figure 8 (p. 24) — Prolific recruitment text

Screenshot of the text used to recruit participants on the Prolific platform.

### Figure 9 (p. 25) — Initial information sharing message

Screenshot illustrating the initial message shown before chat starts.

### Figure 10 (p. 26) — Information sharing message moving to the top of the conversation

Screenshot illustrating the information message shifting upwards as new chat messages are sent.

### Figure 11 (p. 26) — The human facilitator’s interface

Screenshot showing the interface presented specifically to participants assigned as human facilitators.

### Figure 12 (p. 29) — Hidden profile task information distribution: Each of the 3 candidate cities is described by 10 facts. In turn, each fact is defined by its polarity (red for negative, grey for neutral, and green for positive) and visibility, indicated by the check marks showing which group members (Pink, Red, Orange, Blue, Green) it is visible to.

Chart displaying the fact distribution scheme indicating visibility across members.

### Figure 13 (p. 30) — Fact rating survey instructions

Screenshot showing the instructions provided to respondents in the fact rating validation survey.

### Figure 14 (p. 31) — Fact polarity evaluation survey: Each survey respondent was individually shown one of the five information sets (Pink, Red, Orange, Blue, Green) and rated the facts it contained from 1 (very negative) to 7 (very positive), with 4 being described as “neutral”. Error bars indicate 95% CIs of the given ratings, and the grey vertical line in each cluster of positive/neutral/negative facts indicates the within-cluster average of average fact ratings across information sets.

Horizontal bar charts showing rated polarity of the facts used in the decision-making task.

### Numbers stated in the text

- p. 2 ✓ “To investigate these questions, we conducted a pre-registered randomized experiment (AsPredicted #192061) in which 281 groups of five decision makers completed a hidden profile task and were randomly assigned to complete the task either unassisted or with the help of a human facilitator or an LLM facilitator.” — Total number of groups and group size in the experiment.
- p. 5 ✓ “In this pre-registered experiment (AsPredicted #192061), 1,475 participants were recruited from Prolific and randomly assigned into groups of five decision makers (with a sixth participant added as facilitator in one treatment condition).” — Total number of participants recruited and their group assignments.
- p. 5 ✓ “All participants resided in the United States and the mean age was 39 years (SD = 12.5), with 54% identifying as male and 45% as female (the remainder declined to answer).” — Demographic statistics of the study participants.
- p. 5 ✓ “Participants were compensated a flat amount of $3.75 for full completion of the study, and the median hourly compensation rate was $14.40/hr.” — Compensation given to study participants.
- p. 5 ✓ “(1) No facilitation(“None”, N=70 groups), in which a group completed the task without any facilitative support.” — Number of groups assigned to the None condition.
- p. 5 ✓ “(2) A one-time message(“Message”, N=71 groups), in which the group was shown a message saying “People may have different information about what is being discussed in this meeting, so encourage everyone to share all of the relevant information they have. ”” — Number of groups assigned to the Message condition.
- p. 5 ✓ “(3) Human facilitation(“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” — Number of groups assigned to the Human facilitation condition.
- p. 5 ✓ “(4)LLM facilitation(“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” — Number of groups assigned to the LLM facilitation condition.
- p. 6 ✓ “If the group was assigned to have an LLM facilitator, the LLM sent a message to the group every 90 seconds, in addition to responding every time it was directly addressed by the group; each request sent to the LLM includes the full timestamped transcript preceding the request, as well as general information about meeting objectives, attendees, and time elapsed/remaining.” — Frequency of automated LLM facilitator interventions.
- p. 6 ✓ “Each city was described by 10 different facts, and facts had five categories: weather, tourism, transportation, community, and a miscellaneous category for neutral information that did not plausibly influence the decision to host a sporting event.” — Number of facts describing each option and the amount of categories.
- p. 6 ✓ “Under full information and a unit-weight linear model (UWLM) of utility [22] which assigns a score of 1 to positive facts, 0 to neutral facts, and -1 to negative facts, Eldoron is the most favorable option with a total score of 6, followed by Myloria with a score of 2, and Cragnio with a score of 0.” — Scoring system and full-information utility scores for each option.
- p. 7 ✓ “To answer RQ1, our pre-registered primary outcome is the volume of information covered within each group, operationalized as the total number of distinct facts mentioned during the group’s discussion, ranging from 0 to a maximum of 30 total facts.” — Theoretical range of total distinct facts that could be mentioned.
- p. 9 ✓ “All 281 groups yielded a clear majority, with 19 groups having a 4-1 split of votes, 8 groups having a 3-2 split, and the remaining groups making unanimous decisions.” — Distribution of voting outcomes across the groups.
- p. 10 ✓ “Subjective survey completion rates exceeded 98% for all TLX items, 95% for all group and facilitator Likert and multiple-choice items, and 68% for optional free-text responses.” — Completion rates for the post-task subjective survey sections.
- p. 11 ✓ “During data collection, 7 groups in each of the “None”, “Message”, and “LLM” conditions and 15 groups in the “Human” condition failed to satisfy the inclusion criteria; one additional group was sampled in the Message condition as a consequence of ensuring equal-probability assignment across treatments.” — Number of excluded groups per experimental condition.
- p. 11 ✓ “While the difference in exclusion rates is not statistically significant (𝜒 2(3, 𝑁= 317) = 4.56, p = 0.21), the higher exclusion rate in the “Human” condition may reflect its larger group size (6 vs. 5), which mechanically increases the probability that at least one participant causes a group’s exclusion.” — Statistical test for the difference in exclusion rates across arms.
- p. 11 ✓ “As illustrated in Figure 3A, we find that neither the one-time message treatment (Δ = 1.32, t(139) = 1.52, p = 0.066, Benjamini-Hochberg adjusted p = 0.082) nor human facilitation (Δ = 0.43, t(138) = 0.51, unadjusted and B-H adjusted p = 0.31) significantly increased the average number of facts shared relative to no facilitation.” — Effects of the message and human facilitation arms on average facts shared.
- p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”;Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”; andΔ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”.” — Effect of the LLM facilitation arm on average facts shared relative to other arms.
- p. 11 ✓ “To contextualize the observed increase in information coverage with LLM facilitation relative to no facilitation (“LLM” vs. “None”), the effect size (Cohen’s𝑑) is 0.61, indicating a moderate-to-large practical effect of LLM facilitation on information coverage.” — Standardized effect size of LLM facilitation on information sharing compared to no facilitation.
- p. 11 ✓ “Despite LLM facilitators eliciting more facts from groups, we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments (F(3,277) = 0.46, p = 0.71), and find that LLM-facilitated discussions were more information dense than unfacilitated discussions on average, where density is defined as the ratio of covered facts to the number of non-facilitator messages in the discussion ( Δ = 0.067, 95% CI [0.025, 0.109], t(138) = 3.17, p = 0.002; see Figure 3B); together, these findings indicate that the increase in fact coverage is not solely a mechanical consequence of longer discussions.” — Effects on message quantity and fact density across treatments.
- p. 11 ✓ “Moreover, the information covered in LLM-facilitated groups may be more evenly distributed among the three candidate cities than in groups with no facilitation, as suggested by the decrease in the average Gini coefficient of covered facts for each city (Δ = -0.05, 95% CI [-0.091, -0.009], t(138) = -2.42, p = 0.017; Figure 3C), hinting that LLM facilitation may encourage groups to more holistically evaluate the decision at hand.” — Difference in Gini coefficient of covered facts between LLM-facilitated and unfacilitated groups.
- p. 11 ✓ “Human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages (by design, as detailed in Appendix D; t(138) = 2.74, p = 0.007), yet the average human facilitator message was much shorter with a length of 9 words, compared to the average LLM Proc. ACM Hum.-Comput. Interact., Vol. 10, No. 6, Article CSCW059” — Comparison of average message count and message length between human and LLM facilitators.
- p. 12 ✓ “On average, 25% of a human facilitator’s messages in a discussion directly addressed a group member, while LLM facilitators did so in 68% of the messages they shared within a single discussion; the LLM facilitator directly addressed a group member at least once in every group it interacted with, yet only 77% of human facilitators ever did so.” — Comparison of direct addressing behaviors between human and LLM facilitators.
- p. 12 ✓ “Consistent with these differences in facilitator behavior, LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation (Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003), but not the maximum number of new facts shared by an individual (as illustrated in Figures 4A and 4B, respectively).” — Effect of LLM facilitation on the minimum number of distinct new facts shared by an individual.
- p. 12 ✓ “When restricting to groups in which all members contribute at least one fact, we do not observe differences between treatments in the minimum number of facts shared (F(3,277) = 1.37, p = 0.25), suggesting limited differences in minimum engagement among already-contributing members.” — Lack of significant difference in minimum facts shared for groups having full participation.
- p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact (𝜒 2(3, 𝑁= 281) = 8.10, p = 0.044), providing suggestive evidence that gains in information sharing may arise from the extensive margin.” — Percentage of groups achieving full contribution per condition.
- p. 13 ✓ “Defining a group’s collective choice as the option chosen by a majority, Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM; however, these proportions are not statistically distinguishable from one another (𝜒 2(3, 𝑁= 281) = 2.85, p = 0.42).” — Proportion of groups selecting the optimal option by condition.
- p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM, yet these differences between treatments are also indistinguishable (𝜒 2(3, 𝑁= 281) = 5.6, p = 0.13).” — Counterfactual selection rates for the optimal option across arms under strict UWLM.
- p. 13 ✓ “Similarly, the proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments (𝜒 2(3, 𝑁=281)= 7.52, p = 0.057).” — Statistical test for cross-treatment deviations between UWLM-optimal decisions and actual decisions.
- p. 13 ✓ “As estimated by a multinomial logit model with Myloria (the “bait”) as the baseline option, the odds of choosing Eldoron (the optimal option) increased as its score increased (𝛽= 0.395, 95% CI [0.245, 0.545], p < 0.001) and decreased with increasing Myloria score (𝛽=− 0.734, 95% CI [-0.919, -0.548], p < 0.001), while the score of Cragnio did not influence this contrast (𝛽= 0.054, 95% CI [-0.170, 0.279], p = 0.64).” — Multinomial logit estimates of the association between option scores and choosing Eldoron over Myloria.
- p. 13 ✓ “Similarly, the odds of choosing Cragnio increased as its score increased (𝛽= 0.417, 95% CI [0.136, 0.698], p = 0.004) and decreased with increasing Myloria score (𝛽=− 0.649, 95% CI [-0.843, -0.455], p < 0.001), while the score of Eldoron did not influence this contrast (𝛽=− 0.043, 95% CI [-0.236, 0.150], p = 0.66).” — Multinomial logit estimates of the association between option scores and choosing Cragnio over Myloria.
- p. 14 ✓ “CSCW059:14 Alsobay et al. of the alternative city by 86% (vs. Eldoron) and 56% (vs. Cragnio), suggesting that group decisions are more strongly associated with information about Myloria than with information about the other options” — Relative magnitude differences of the effect of Myloria's score on odds of selection.
- p. 14 ✓ “Group cohesion—the mean proportion of group members who said they would want to repeat the task with the same group, as opposed to a random group— ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions (F(3,277) = 0.21, p = 0.89).” — Group cohesion levels and statistical test across treatment conditions.
- p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001) and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001), which was echoed in free-text feedback: 102 participants (across 57 of 70 LLM-facilitated groups) commented positively on elicitation and/or summarization.” — Participant ratings comparing LLM to human facilitators for elicitation and summarization.
- p. 16 ✓ “Both facilitators were rated as generally non-distracting (Figure 6H), but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001), with participants describing recurring issues such as repetitive interventions, disrupted flow, and a sense of being rushed.” — Comparison of distraction ratings between human and LLM facilitators.
- p. 19 ✓ “To this end, we release our dataset capturing 14,343 messages shared by 1,475 participants across 281 groups, providing a rich resource for researchers studying facilitative technologies and group decision-making.” — Overall dataset size in terms of total messages, participants, and groups.
- p. 25 ✗ “Across 70 groups in the “LLM” condition, with an expected total of 420 scheduled queries, only 26 LLM queries were skipped or failed, with 48 groups experiencing 6 LLM interventions (as intended), 18 groups experiencing 5 interventions, and 4 groups experiencing 4 interventions.” — Performance and intervention counts generated for the LLM facilitation arm.
- p. 25 ✓ “Of the 26 scheduled LLM interventions that did not occur, 15 were skipped because the last message in the discussion had been sent by the LLM, 6 were skipped because the group had not begun discussing yet, and 5 were due to actual API failure.” — Breakdown of reasons for skipped or failed LLM interventions.
- p. 25 ✓ “Out of 114 direct queries made by groups to the LLM, only 1 request had an API failure.” — Failure rate when groups manually queried the LLM facilitator.
- p. 28 ✓ “As in “Grogan Air”, there is a total of 30 facts, with 10 facts describing each of the three options (Eldoron, Myloria, and Cragnio) with each individual group member’s information set including a subset of 14-15 facts.” — Quantity of facts distributed per option and individual member.
- p. 28 ✓ “To validate whether these facts were perceived as intended, 119 Prolific participants (who did not participate in the main experiment) were randomly assigned to one of the five information sets, presented with the same instructions provided in the main experiment, and asked to rate each fact on a Likert scale of 1 (“very negative”) to 7 (“very positive”), with 4 labeled as “Neutral” (see Figure 13 below for the exact instructions); the facts were presented by information set so that survey respondents would view them in the same conditions (e.g., adjacent facts) as participants from the main experiment.” — Sample size and procedure for the fact perception validation survey.
- p. 28 ✓ “Out of 30 facts, 25 were rated as “dealbreakers” by less than 5% of respondents, with the most “dealbreaking” fact being “In the past, residents have complained about noise from large events”, as rated by 17% of respondents; in aggregate, these results suggest the absence of overwhelmingly influential facts.” — Proportion of facts deemed dealbreakers in the validation survey.
- p. 28 ✓ “The LLM’s fact detection performance was validated against a set of 5 randomly selected group transcripts manually labeled with mentioned facts by the authors; this validation set included a total of 272 messages, 177 of which included no facts, 70 of which included 1 fact, and 25 of which included more than 1 fact.” — Size and composition of the validation set used for LLM fact detection.
- p. 28 ✓ “The lists of facts detected by the humans and LLM annotator match exactly in 95% of the 272 test cases; all 14 cases in which the annotators differed involved a single fact that the human annotator detected as an implicit mention, while the LLM annotator did not.” — Rate of agreement between human annotations and automated LLM fact detection.
- p. 29 ✓ “Out of 1,133 messages sent by facilitators, only 2 fail this checksum.” — Number of facilitator messages failing the secondary LLM fact-checking checksum.

## c. The estimates mapped to the estimands

### E_O1_C1 — In Hidden Profile Task, LLM vs None on Total number of distinct facts mentioned, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_C1_1 | main | text | Raw difference between arms |  |  |  |  |  |  |  | 2.9 | 2.9 | mean_difference | facts |  |  |  | < 0.001 | t(138) = 3.58 |  | p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”” |  |
| E_O1_C1_2 | supporting | text | Cohen's d standardized difference |  |  |  |  |  |  |  | 0.61 | 0.61 | standardized_difference | SDs |  |  |  |  |  |  | p. 11 ✓ “To contextualize the observed increase in information coverage with LLM facilitation relative to no facilitation (“LLM” vs. “None”), the effect size (Cohen’s d) is 0.61, indicating a moderate-to-large practical effect of LLM facilitation on information coverage.” |  |

*Why E_O1_C1_1 is the main estimate:* Main estimate of raw mean difference reported in the text.

### E_O1_C2 — In Hidden Profile Task, LLM vs Message on Total number of distinct facts mentioned, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_C2_1 | main | text | Raw difference between arms |  |  |  |  |  |  |  | 1.58 | 1.58 | mean_difference | facts |  |  | 0.021 |  | t(139) = 2.1 |  | p. 11 ✓ “Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”” |  |

*Why E_O1_C2_1 is the main estimate:* Only estimate of this contrast reported in the text.

### E_O1_C3 — In Hidden Profile Task, LLM vs Human on Total number of distinct facts mentioned, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_C3_1 | main | text | Raw difference between arms |  |  |  |  |  |  |  | 2.47 | 2.47 | mean_difference | facts |  |  |  | < 0.001 | t(138) = 3.38 |  | p. 11 ✓ “Δ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”” |  |

*Why E_O1_C3_1 is the main estimate:* Only estimate of this contrast reported in the text.

### E_O2_C1 — In Hidden Profile Task, LLM vs None on Discussion density (facts surfaced per message), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O2_C1_1 | main | text | Raw difference between arms |  |  |  |  |  |  |  | 0.067 | 0.067 | mean_difference | facts per message |  | [0.025, 0.109] | 0.002 |  | t(138) = 3.17 |  | p. 11 ✓ “Δ = 0.067, 95% CI [0.025, 0.109], t(138) = 3.17, p = 0.002; see Figure 3B” |  |

*Why E_O2_C1_1 is the main estimate:* Only estimate of this contrast reported in the text.

### E_O2_C2 — In Hidden Profile Task, LLM vs Message on Discussion density (facts surfaced per message), for full sample.

*No estimate mapped.*

### E_O2_C3 — In Hidden Profile Task, LLM vs Human on Discussion density (facts surfaced per message), for full sample.

*No estimate mapped.*

### E_O3_C1 — In Hidden Profile Task, LLM vs None on Gini coefficient of covered facts across options, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O3_C1_1 | main | text | Raw difference between arms |  |  |  |  |  |  |  | -0.05 | -0.05 | mean_difference | Gini coefficient |  | [-0.091, -0.009] | 0.017 |  | t(138) = -2.42 |  | p. 11 ✓ “Δ = -0.05, 95% CI [-0.091, -0.009], t(138) = -2.42, p = 0.017; Figure 3C” |  |

*Why E_O3_C1_1 is the main estimate:* Only estimate of this contrast reported in the text.

### E_O3_C2 — In Hidden Profile Task, LLM vs Message on Gini coefficient of covered facts across options, for full sample.

*No estimate mapped.*

### E_O3_C3 — In Hidden Profile Task, LLM vs Human on Gini coefficient of covered facts across options, for full sample.

*No estimate mapped.*

### E_O4_C1 — In Hidden Profile Task, LLM vs None on Overall messages sent by the group members, for full sample.

*No estimate mapped.*

### E_O4_C2 — In Hidden Profile Task, LLM vs Message on Overall messages sent by the group members, for full sample.

*No estimate mapped.*

### E_O4_C3 — In Hidden Profile Task, LLM vs Human on Overall messages sent by the group members, for full sample.

*No estimate mapped.*

### E_O5_C1 — In Hidden Profile Task, LLM vs None on Minimum number of new facts shared by any group member, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O5_C1_1 | main | text | Raw difference between arms |  |  |  |  |  |  |  | 0.41 | 0.41 | mean_difference | facts |  | [0.145, 0.684] | 0.003 |  | t(138) = 3.04 |  | p. 12 ✓ “Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003” |  |

*Why E_O5_C1_1 is the main estimate:* Only estimate of this contrast reported in the text.

### E_O5_C2 — In Hidden Profile Task, LLM vs Message on Minimum number of new facts shared by any group member, for full sample.

*No estimate mapped.*

### E_O5_C3 — In Hidden Profile Task, LLM vs Human on Minimum number of new facts shared by any group member, for full sample.

*No estimate mapped.*

### E_O5_C1_sub — In Hidden Profile Task, LLM vs None on Minimum number of new facts shared by any group member, for groups in which all members contribute at least one fact.

*No estimate mapped.*

### E_O5_C2_sub — In Hidden Profile Task, LLM vs Message on Minimum number of new facts shared by any group member, for groups in which all members contribute at least one fact.

*No estimate mapped.*

### E_O5_C3_sub — In Hidden Profile Task, LLM vs Human on Minimum number of new facts shared by any group member, for groups in which all members contribute at least one fact.

*No estimate mapped.*

### E_O6_C1 — In Hidden Profile Task, LLM vs None on Maximum number of new facts shared by an individual group member, for full sample.

*No estimate mapped.*

### E_O6_C2 — In Hidden Profile Task, LLM vs Message on Maximum number of new facts shared by an individual group member, for full sample.

*No estimate mapped.*

### E_O6_C3 — In Hidden Profile Task, LLM vs Human on Maximum number of new facts shared by an individual group member, for full sample.

*No estimate mapped.*

### E_O7_C1 — In Hidden Profile Task, LLM vs None on Group achieved full participation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O7_C1_1 | main | text | Percentages of groups achieving full participation by arm |  | 39 |  |  | 61 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact” |  |

*Why E_O7_C1_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O7_C2 — In Hidden Profile Task, LLM vs Message on Group achieved full participation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O7_C2_1 | main | text | Percentages of groups achieving full participation by arm |  | 44 |  |  | 61 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact” |  |

*Why E_O7_C2_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O7_C3 — In Hidden Profile Task, LLM vs Human on Group achieved full participation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O7_C3_1 | main | text | Percentages of groups achieving full participation by arm |  | 47 |  |  | 61 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact” |  |

*Why E_O7_C3_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O8_C1 — In Hidden Profile Task, LLM vs None on Eldoron (the optimal choice) was chosen by the group, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O8_C1_1 | main | text | Percentages of groups choosing Eldoron by arm |  | 31 |  |  | 23 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Defining a group’s collective choice as the option chosen by a majority, Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |  |

*Why E_O8_C1_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O8_C2 — In Hidden Profile Task, LLM vs Message on Eldoron (the optimal choice) was chosen by the group, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O8_C2_1 | main | text | Percentages of groups choosing Eldoron by arm |  | 21 |  |  | 23 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Defining a group’s collective choice as the option chosen by a majority, Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |  |

*Why E_O8_C2_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O8_C3 — In Hidden Profile Task, LLM vs Human on Eldoron (the optimal choice) was chosen by the group, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O8_C3_1 | main | text | Percentages of groups choosing Eldoron by arm |  | 30 |  |  | 23 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Defining a group’s collective choice as the option chosen by a majority, Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |  |

*Why E_O8_C3_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O9_C1 — In Hidden Profile Task, LLM vs None on Eldoron would have been chosen under UWLM, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O9_C1_1 | main | text | Counterfactual UWLM optimal choices by arm |  | 60 |  |  | 63 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |  |

*Why E_O9_C1_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O9_C2 — In Hidden Profile Task, LLM vs Message on Eldoron would have been chosen under UWLM, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O9_C2_1 | main | text | Counterfactual UWLM optimal choices by arm |  | 48 |  |  | 63 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |  |

*Why E_O9_C2_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O9_C3 — In Hidden Profile Task, LLM vs Human on Eldoron would have been chosen under UWLM, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O9_C3_1 | main | text | Counterfactual UWLM optimal choices by arm |  | 47 |  |  | 63 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |  |

*Why E_O9_C3_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O10_C1 — In Hidden Profile Task, LLM vs None on Proportion of groups who would have chosen Eldoron under UWLM but did not, for full sample.

*No estimate mapped.*

### E_O10_C2 — In Hidden Profile Task, LLM vs Message on Proportion of groups who would have chosen Eldoron under UWLM but did not, for full sample.

*No estimate mapped.*

### E_O10_C3 — In Hidden Profile Task, LLM vs Human on Proportion of groups who would have chosen Eldoron under UWLM but did not, for full sample.

*No estimate mapped.*

### E_O11_C1 — In Hidden Profile Task, LLM vs None on Mental demand (NASA TLX), for full sample.

*No estimate mapped.*

### E_O11_C2 — In Hidden Profile Task, LLM vs Message on Mental demand (NASA TLX), for full sample.

*No estimate mapped.*

### E_O11_C3 — In Hidden Profile Task, LLM vs Human on Mental demand (NASA TLX), for full sample.

*No estimate mapped.*

### E_O12_C1 — In Hidden Profile Task, LLM vs None on Physical demand (NASA TLX), for full sample.

*No estimate mapped.*

### E_O12_C2 — In Hidden Profile Task, LLM vs Message on Physical demand (NASA TLX), for full sample.

*No estimate mapped.*

### E_O12_C3 — In Hidden Profile Task, LLM vs Human on Physical demand (NASA TLX), for full sample.

*No estimate mapped.*

### E_O13_C1 — In Hidden Profile Task, LLM vs None on Temporal demand (NASA TLX), for full sample.

*No estimate mapped.*

### E_O13_C2 — In Hidden Profile Task, LLM vs Message on Temporal demand (NASA TLX), for full sample.

*No estimate mapped.*

### E_O13_C3 — In Hidden Profile Task, LLM vs Human on Temporal demand (NASA TLX), for full sample.

*No estimate mapped.*

### E_O14_C1 — In Hidden Profile Task, LLM vs None on Performance (NASA TLX), for full sample.

*No estimate mapped.*

### E_O14_C2 — In Hidden Profile Task, LLM vs Message on Performance (NASA TLX), for full sample.

*No estimate mapped.*

### E_O14_C3 — In Hidden Profile Task, LLM vs Human on Performance (NASA TLX), for full sample.

*No estimate mapped.*

### E_O15_C1 — In Hidden Profile Task, LLM vs None on Effort (NASA TLX), for full sample.

*No estimate mapped.*

### E_O15_C2 — In Hidden Profile Task, LLM vs Message on Effort (NASA TLX), for full sample.

*No estimate mapped.*

### E_O15_C3 — In Hidden Profile Task, LLM vs Human on Effort (NASA TLX), for full sample.

*No estimate mapped.*

### E_O16_C1 — In Hidden Profile Task, LLM vs None on Frustration (NASA TLX), for full sample.

*No estimate mapped.*

### E_O16_C2 — In Hidden Profile Task, LLM vs Message on Frustration (NASA TLX), for full sample.

*No estimate mapped.*

### E_O16_C3 — In Hidden Profile Task, LLM vs Human on Frustration (NASA TLX), for full sample.

*No estimate mapped.*

### E_O17_C1 — In Hidden Profile Task, LLM vs None on Perceived ability to contribute to the group discussion, for full sample.

*No estimate mapped.*

### E_O17_C2 — In Hidden Profile Task, LLM vs Message on Perceived ability to contribute to the group discussion, for full sample.

*No estimate mapped.*

### E_O17_C3 — In Hidden Profile Task, LLM vs Human on Perceived ability to contribute to the group discussion, for full sample.

*No estimate mapped.*

### E_O18_C1 — In Hidden Profile Task, LLM vs None on Perceived ability to influence the group's decision, for full sample.

*No estimate mapped.*

### E_O18_C2 — In Hidden Profile Task, LLM vs Message on Perceived ability to influence the group's decision, for full sample.

*No estimate mapped.*

### E_O18_C3 — In Hidden Profile Task, LLM vs Human on Perceived ability to influence the group's decision, for full sample.

*No estimate mapped.*

### E_O19_C1 — In Hidden Profile Task, LLM vs None on Perceived productivity of the group's discussion, for full sample.

*No estimate mapped.*

### E_O19_C2 — In Hidden Profile Task, LLM vs Message on Perceived productivity of the group's discussion, for full sample.

*No estimate mapped.*

### E_O19_C3 — In Hidden Profile Task, LLM vs Human on Perceived productivity of the group's discussion, for full sample.

*No estimate mapped.*

### E_O20_C1 — In Hidden Profile Task, LLM vs None on Perceived structure of the group, for full sample.

*No estimate mapped.*

### E_O20_C2 — In Hidden Profile Task, LLM vs Message on Perceived structure of the group, for full sample.

*No estimate mapped.*

### E_O20_C3 — In Hidden Profile Task, LLM vs Human on Perceived structure of the group, for full sample.

*No estimate mapped.*

### E_O21_C1 — In Hidden Profile Task, LLM vs None on Group cohesion, for full sample.

*No estimate mapped.*

### E_O21_C2 — In Hidden Profile Task, LLM vs Message on Group cohesion, for full sample.

*No estimate mapped.*

### E_O21_C3 — In Hidden Profile Task, LLM vs Human on Group cohesion, for full sample.

*No estimate mapped.*

### E_O22_C3 — In Hidden Profile Task, LLM vs Human on Facilitator encouraged the group to share information, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O22_C3_1 | main | text | Raw difference between arms |  |  |  |  |  |  |  | 0.41 | 0.41 | mean_difference | points |  | [0.22, 0.6] |  | < 0.001 | t(138) = 4.18 |  | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001)” |  |

*Why E_O22_C3_1 is the main estimate:* Only estimate of this contrast reported in the text.

### E_O23_C3 — In Hidden Profile Task, LLM vs Human on Facilitator helped the group summarize the information shared, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O23_C3_1 | main | text | Raw difference between arms |  |  |  |  |  |  |  | 0.59 | 0.59 | mean_difference | points |  | [0.39, 0.79] |  | < 0.001 | t(138) = 5.87 |  | p. 16 ✓ “and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001)” |  |

*Why E_O23_C3_1 is the main estimate:* Only estimate of this contrast reported in the text.

### E_O24_C3 — In Hidden Profile Task, LLM vs Human on Facilitator was able to keep the group focused on the task, for full sample.

*No estimate mapped.*

### E_O25_C3 — In Hidden Profile Task, LLM vs Human on Facilitator was distracting, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O25_C3_1 | main | text | Raw difference between arms |  |  |  |  |  |  |  | 0.38 | 0.38 | mean_difference | points |  | [0.21, 0.56] |  | < 0.001 | t(138) = 4.29 |  | p. 16 ✓ “but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001)” |  |

*Why E_O25_C3_1 is the main estimate:* Only estimate of this contrast reported in the text.

### E_O26_C1 — In Hidden Profile Task, LLM vs None on Preferred facilitation type if task were to be repeated, for full sample.

*No estimate mapped.*

### E_O26_C2 — In Hidden Profile Task, LLM vs Message on Preferred facilitation type if task were to be repeated, for full sample.

*No estimate mapped.*

### E_O26_C3 — In Hidden Profile Task, LLM vs Human on Preferred facilitation type if task were to be repeated, for full sample.

*No estimate mapped.*

### E_O27_C3 — In Hidden Profile Task, LLM vs Human on Number of messages sent by the facilitator, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O27_C3_1 | main | text | Average number of messages sent by facilitator |  | 9 |  |  | 7 |  |  |  |  |  |  |  |  | 0.007 |  | t(138) = 2.74 |  | p. 11 ✓ “Human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages (by design, as detailed in Appendix D; t(138) = 2.74, p = 0.007)” |  |

*Why E_O27_C3_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O28_C3 — In Hidden Profile Task, LLM vs Human on Length of the facilitator's messages, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O28_C3_1 | main | text | Average message length of facilitator |  | 9 |  |  | 79 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “yet the average human facilitator message was much shorter with a length of 9 words, compared to the average LLM facilitator message containing 79 words” |  |

*Why E_O28_C3_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O29_C3 — In Hidden Profile Task, LLM vs Human on Proportion of facilitator messages that directly addressed a group member, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O29_C3_1 | main | text | Proportion of facilitator messages addressing a group member |  | 25 |  |  | 68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “On average, 25% of a human facilitator’s messages in a discussion directly addressed a group member, while LLM facilitators did so in 68% of the messages” |  |

*Why E_O29_C3_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### E_O30_C3 — In Hidden Profile Task, LLM vs Human on Facilitator directly addressed a group member at least once, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O30_C3_1 | main | text | Proportion of facilitators directly addressing a group member at least once |  | 77 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “the LLM facilitator directly addressed a group member at least once in every group it interacted with, yet only 77% of human facilitators ever did so.” |  |

*Why E_O30_C3_1 is the main estimate:* Only estimate of this contrast reported in the text, derived from stated per-arm levels.

### Estimands without a number

- E_O2_C2: Figure 3B plots outcomes as dots but prints no numbers.
- E_O2_C3: Figure 3B plots outcomes as dots but prints no numbers.
- E_O3_C2: Figure 3C plots outcomes as dots but prints no numbers.
- E_O3_C3: Figure 3C plots outcomes as dots but prints no numbers.
- E_O4_C1: The text only reports an omnibus F test for differences across all treatments but provides no pairwise estimates.
- E_O4_C2: The text only reports an omnibus F test for differences across all treatments but provides no pairwise estimates.
- E_O4_C3: The text only reports an omnibus F test for differences across all treatments but provides no pairwise estimates.
- E_O5_C2: Figure 4A plots outcomes as dots but prints no numbers.
- E_O5_C3: Figure 4A plots outcomes as dots but prints no numbers.
- E_O5_C1_sub: The text only reports an omnibus F test for differences across all treatments but provides no pairwise estimates.
- E_O5_C2_sub: The text only reports an omnibus F test for differences across all treatments but provides no pairwise estimates.
- E_O5_C3_sub: The text only reports an omnibus F test for differences across all treatments but provides no pairwise estimates.
- E_O6_C1: Figure 4B plots outcomes as dots but prints no numbers.
- E_O6_C2: Figure 4B plots outcomes as dots but prints no numbers.
- E_O6_C3: Figure 4B plots outcomes as dots but prints no numbers.
- E_O10_C1: The text only reports an omnibus chi-square test across all treatments but provides no pairwise estimates.
- E_O10_C2: The text only reports an omnibus chi-square test across all treatments but provides no pairwise estimates.
- E_O10_C3: The text only reports an omnibus chi-square test across all treatments but provides no pairwise estimates.
- E_O11_C1: Figure 5A plots outcomes as dots but prints no numbers.
- E_O11_C2: Figure 5A plots outcomes as dots but prints no numbers.
- E_O11_C3: Figure 5A plots outcomes as dots but prints no numbers.
- E_O12_C1: Figure 5B plots outcomes as dots but prints no numbers.
- E_O12_C2: Figure 5B plots outcomes as dots but prints no numbers.
- E_O12_C3: Figure 5B plots outcomes as dots but prints no numbers.
- E_O13_C1: Figure 5C plots outcomes as dots but prints no numbers.
- E_O13_C2: Figure 5C plots outcomes as dots but prints no numbers.
- E_O13_C3: Figure 5C plots outcomes as dots but prints no numbers.
- E_O14_C1: Figure 5D plots outcomes as dots but prints no numbers.
- E_O14_C2: Figure 5D plots outcomes as dots but prints no numbers.
- E_O14_C3: Figure 5D plots outcomes as dots but prints no numbers.
- E_O15_C1: Figure 5E plots outcomes as dots but prints no numbers.
- E_O15_C2: Figure 5E plots outcomes as dots but prints no numbers.
- E_O15_C3: Figure 5E plots outcomes as dots but prints no numbers.
- E_O16_C1: Figure 5F plots outcomes as dots but prints no numbers.
- E_O16_C2: Figure 5F plots outcomes as dots but prints no numbers.
- E_O16_C3: Figure 5F plots outcomes as dots but prints no numbers.
- E_O17_C1: Figure 6A plots outcomes as dots but prints no numbers.
- E_O17_C2: Figure 6A plots outcomes as dots but prints no numbers.
- E_O17_C3: Figure 6A plots outcomes as dots but prints no numbers.
- E_O18_C1: Figure 6B plots outcomes as dots but prints no numbers.
- E_O18_C2: Figure 6B plots outcomes as dots but prints no numbers.
- E_O18_C3: Figure 6B plots outcomes as dots but prints no numbers.
- E_O19_C1: Figure 6C plots outcomes as dots but prints no numbers.
- E_O19_C2: Figure 6C plots outcomes as dots but prints no numbers.
- E_O19_C3: Figure 6C plots outcomes as dots but prints no numbers.
- E_O20_C1: Figure 6D plots outcomes as dots but prints no numbers.
- E_O20_C2: Figure 6D plots outcomes as dots but prints no numbers.
- E_O20_C3: Figure 6D plots outcomes as dots but prints no numbers.
- E_O21_C1: The text reports only min and max values across all conditions and an omnibus F test, with no pairwise estimates.
- E_O21_C2: The text reports only min and max values across all conditions and an omnibus F test, with no pairwise estimates.
- E_O21_C3: The text reports only min and max values across all conditions and an omnibus F test, with no pairwise estimates.
- E_O24_C3: Figure 6G plots outcomes as dots but prints no numbers.
- E_O26_C1: Figure 7 plots outcomes as a stacked bar chart but prints no numbers.
- E_O26_C2: Figure 7 plots outcomes as a stacked bar chart but prints no numbers.
- E_O26_C3: Figure 7 plots outcomes as a stacked bar chart but prints no numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "team" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1475 (p. 5 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| preregistration_id | "AsPredicted #192061" (p. 5 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 5 ✓) |
| focus_topic | "other" [proposed: group decision making] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The task groups consist of 5 decision makers, but the Human facilitation condition introduces a 6th participant." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Hidden profile task for selecting a host city" |
| task_label | "analytical_problem_solving" (p. 6 ✓) |
| soc_major_group | "11" (p. 30 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "The task is an instantiation of the Grogan Air hidden profile task adapted to an Olympic host city setting." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "None" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "decision makers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 70 (p. 5 ✓) |
| arm_description | "No facilitation ('None'), in which a group completed the task without any facilitative support." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Message" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 5 ✓) |
| sample_population | "decision makers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 71 (p. 5 ✓) |
| arm_description | "A one-time message ('Message'), in which the group was shown a message encouraging everyone to share relevant information at the beginning of deliberation." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "decision makers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 70 (p. 5 ✓) |
| arm_description | "Human facilitation ('Human'), in which a sixth human participant was added to the group to act as a facilitator without access to private task information." (p. 5 ✓) |
| arm_notes | "Sample consists of 5 group members plus 1 human facilitator per group, totaling 420 people." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "LLM" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "decision makers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 70 (p. 5 ✓) |
| arm_description | "LLM facilitation ('LLM'), in which an LLM (GPT-4o) acted as a facilitator, sending a message to the group every 90 seconds and responding when addressed." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o (gpt-4o-2024-08-06)" (p. 28 ✓) |
| ai_role | "other" [proposed: facilitator] (p. 6 ✗) |
| ai_use_required | "required" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 45 result row(s) (22 reference-arm rows, 44 marked main). Quotes found: 127/128.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total number of distinct facts mentioned | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total number of distinct facts mentioned | full sample |  | main | ✓ |  |  |  | 2.9 |  | < 0.001 | text |
| T1 | T1 | C | Total number of distinct facts mentioned | full sample |  | supporting |  |  |  |  | 0.61 |  |  | text |
| T1 | C2 |  | Total number of distinct facts mentioned | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Total number of distinct facts mentioned | full sample |  | main | ✓ |  |  |  | 1.58 |  | 0.021 | text |
| T1 | C3 |  | Total number of distinct facts mentioned | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Total number of distinct facts mentioned | full sample |  | main | ✓ |  |  |  | 2.47 |  | < 0.001 | text |
| T1 | C |  | Discussion density (facts surfaced per message) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Discussion density (facts surfaced per message) | full sample |  | main | ✓ |  |  |  | 0.067 |  | 0.002 | text |
| T1 | C |  | Gini coefficient of covered facts across options | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Gini coefficient of covered facts across options | full sample |  | main | ✓ |  |  |  | -0.05 |  | 0.017 | text |
| T1 | C |  | Minimum number of new facts shared by any group member | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Minimum number of new facts shared by any group member | full sample |  | main | ✓ |  |  |  | 0.41 |  | 0.003 | text |
| T1 | C |  | Group achieved full participation | full sample |  | reference | ✓ |  | 39 |  |  |  |  | text |
| T1 | T1 | C | Group achieved full participation | full sample |  | main | ✓ |  | 61 |  |  |  |  | text |
| T1 | C2 |  | Group achieved full participation | full sample |  | reference | ✓ |  | 44 |  |  |  |  | text |
| T1 | T1 | C2 | Group achieved full participation | full sample |  | main | ✓ |  | 61 |  |  |  |  | text |
| T1 | C3 |  | Group achieved full participation | full sample |  | reference | ✓ |  | 47 |  |  |  |  | text |
| T1 | T1 | C3 | Group achieved full participation | full sample |  | main | ✓ |  | 61 |  |  |  |  | text |
| T1 | C |  | Eldoron (the optimal choice) was chosen by the group | full sample |  | reference | ✓ |  | 31 |  |  |  |  | text |
| T1 | T1 | C | Eldoron (the optimal choice) was chosen by the group | full sample |  | main | ✓ |  | 23 |  |  |  |  | text |
| T1 | C2 |  | Eldoron (the optimal choice) was chosen by the group | full sample |  | reference | ✓ |  | 21 |  |  |  |  | text |
| T1 | T1 | C2 | Eldoron (the optimal choice) was chosen by the group | full sample |  | main | ✓ |  | 23 |  |  |  |  | text |
| T1 | C3 |  | Eldoron (the optimal choice) was chosen by the group | full sample |  | reference | ✓ |  | 30 |  |  |  |  | text |
| T1 | T1 | C3 | Eldoron (the optimal choice) was chosen by the group | full sample |  | main | ✓ |  | 23 |  |  |  |  | text |
| T1 | C |  | Eldoron would have been chosen under UWLM | full sample |  | reference | ✓ |  | 60 |  |  |  |  | text |
| T1 | T1 | C | Eldoron would have been chosen under UWLM | full sample |  | main | ✓ |  | 63 |  |  |  |  | text |
| T1 | C2 |  | Eldoron would have been chosen under UWLM | full sample |  | reference | ✓ |  | 48 |  |  |  |  | text |
| T1 | T1 | C2 | Eldoron would have been chosen under UWLM | full sample |  | main | ✓ |  | 63 |  |  |  |  | text |
| T1 | C3 |  | Eldoron would have been chosen under UWLM | full sample |  | reference | ✓ |  | 47 |  |  |  |  | text |
| T1 | T1 | C3 | Eldoron would have been chosen under UWLM | full sample |  | main | ✓ |  | 63 |  |  |  |  | text |
| T1 | C3 |  | Facilitator encouraged the group to share information | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Facilitator encouraged the group to share information | full sample |  | main | ✓ |  |  |  | 0.41 |  | < 0.001 | text |
| T1 | C3 |  | Facilitator helped the group summarize the information shared | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Facilitator helped the group summarize the information shared | full sample |  | main | ✓ |  |  |  | 0.59 |  | < 0.001 | text |
| T1 | C3 |  | Facilitator was distracting | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Facilitator was distracting | full sample |  | main | ✓ |  |  |  | 0.38 |  | < 0.001 | text |
| T1 | C3 |  | Number of messages sent by the facilitator | full sample |  | reference | ✓ |  | 9 |  |  |  |  | text |
| T1 | T1 | C3 | Number of messages sent by the facilitator | full sample |  | main | ✓ |  | 7 |  |  |  | 0.007 | text |
| T1 | C3 |  | Length of the facilitator's messages | full sample |  | reference | ✓ |  | 9 |  |  |  |  | text |
| T1 | T1 | C3 | Length of the facilitator's messages | full sample |  | main | ✓ |  | 79 |  |  |  |  | text |
| T1 | C3 |  | Proportion of facilitator messages that directly addressed a group member | full sample |  | reference | ✓ |  | 25 |  |  |  |  | text |
| T1 | T1 | C3 | Proportion of facilitator messages that directly addressed a group member | full sample |  | main | ✓ |  | 68 |  |  |  |  | text |
| T1 | C3 |  | Facilitator directly addressed a group member at least once | full sample |  | reference | ✓ |  | 77 |  |  |  |  | text |
| T1 | T1 | C3 | Facilitator directly addressed a group member at least once | full sample |  | main | ✓ |  |  |  |  |  |  | text |

### Checks: 1 failing, 25 warnings

- **fail** `tasks[0].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "an LLM (GPT-4o) acted as a facilitator, sending a message to the group every 90 seconds and responding when addressed"
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O30
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O25
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O27
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O29
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O30
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O25
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O27
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O29
- **info** `estimates[E_O1_C1_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E_O1_C2_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E_O1_C3_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E_O2_C1_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E_O3_C1_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E_O5_C1_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E_O22_C3_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E_O23_C3_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E_O25_C3_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 30 of 30
- estimands: 77 in both runs, 0 only here, 0 only in r2
- estimates: 23 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 3/4, arms 30/32
- design cells over 0 runs and the primary: 48 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].soc_major_group`: '11' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[3].ai_role`: 'ai_as_counterpart' by 2 of 3 readings; also other (1)
