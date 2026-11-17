# Split extraction, a trial — Bringing Everyone to the Table: An Experimental Study of LLM-Facilitated Group Decision Making (0281d68636ec)

Four passes run 2026-11-17 04:56 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 141,794 input and 88,099 output tokens, about $1.34. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Hidden profile task (city selection) | Groups of 5 decision makers discussed and selected one of three cities to host a sporting event based on asymmetrically distributed information. | 281 groups of 5 decision makers recruited from Prolific | p. 5 ✓ “In this pre-registered experiment (AsPredicted #192061), 1,475 participants were recruited from Prolific and randomly assigned into groups of five decision makers” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | None | No facilitation | Groups of 5 decision makers | 70 | p. 5 ✓ “No facilitation (“None”, N=70 groups)” | p. 5 ✓ “No facilitation (“None”, N=70 groups), in which a group completed the task without any facilitative support.” |
| C2 | T1 | yes | no_ai_concurrent | Message | A one-time message encouraging information sharing | Groups of 5 decision makers | 71 | p. 5 ✓ “A one-time message (“Message”, N=71 groups)” | p. 5 ✓ “A one-time message (“Message”, N=71 groups), in which the group was shown a message saying “People may have different information” |
| C3 | T1 | yes | no_ai_concurrent | Human | Human facilitation by a sixth participant | Groups of 5 decision makers plus 1 human facilitator | 70 | p. 5 ✓ “Human facilitation (“Human”, N=70 groups)” | p. 5 ✓ “Human facilitation (“Human”, N=70 groups), in which a sixth human participant was added to the group to act as a facilitator.” |
| T1 | T1 |  |  | LLM | LLM facilitation (GPT-4o) | Groups of 5 decision makers interacting with an LLM facilitator | 70 | p. 5 ✓ “LLM facilitation (“LLM”, N=70 groups)” | p. 5 ✓ “LLM facilitation (“LLM”, N=70 groups), in which an LLM (GPT-4o) acted as a facilitator.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total number of distinct facts surfaced by a group | count | up | performance | output_count | productivity_time | output | Messages annotated by an LLM to identify all directly or indirectly mentioned facts | p. 7 ✓ “volume of information covered within each group, operationalized as the total number of distinct facts mentioned during the group’s discussion” |
| O2 | Number of overall messages sent by group members | count | neutral | behaviour |  | other | worker | Count of messages logged by the experimental platform | p. 11 ✓ “average number of overall messages sent by the group members (excluding the facilitators)” |
| O3 | Discussion fact density | ratio | up | performance | throughput | productivity_time | output | Number of facts surfaced divided by the number of non-facilitator messages | p. 8 ✓ “discussion density, defined as the ratio of facts surfaced to the number of messages sent in the discussion” |
| O4 | Gini coefficient of coverage across options | index | down | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Calculated based on the distribution of distinct facts shared across the three city options | p. 8 ✓ “Gini coefficient of each group’s covered information across each of the three options.” |
| O5 | Minimum number of distinct facts surfaced by an individual member | count | up | performance | dispersion | performance_dispersion | worker | Minimum count of unique facts contributed by a single group member | p. 8 ✓ “minimum and maximum number of distinct facts surfaced by any individual group member” |
| O6 | Maximum number of distinct facts surfaced by an individual member | count | neutral | performance | dispersion | performance_dispersion | worker | Maximum count of unique facts contributed by a single group member | p. 8 ✓ “minimum and maximum number of distinct facts surfaced by any individual group member” |
| O7 | Groups achieving full participation | percentage | up | behaviour |  | other | output | Indicator for groups where all members contributed at least one new fact | p. 9 ✓ “whether a group achieves full participation, which we define as whether every member has surfaced at least one new fact” |
| O8 | Number of messages sent by the facilitator | count | neutral | behaviour |  | other | worker | Count of messages logged by the experimental platform from the facilitator | p. 11 ✓ “Human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages” |
| O9 | Average length of facilitator messages | words | neutral | behaviour |  | other | worker | Word count of messages sent by the facilitator | p. 11 ✓ “average human facilitator message was much shorter with a length of 9 words, compared to the average LLM facilitator message containing 79 words.” |
| O10 | Proportion of facilitator messages directly addressing a group member | percentage | neutral | behaviour |  | other | worker | Percentage of facilitator messages containing a direct member tag | p. 12 ✓ “25% of a human facilitator’s messages in a discussion directly addressed a group member, while LLM facilitators did so in 68%” |
| O11 | Proportion of groups selecting the optimal choice (Eldoron) | percentage | up | performance | pass_rate | productivity_quality | output | Self-reported group decision in the exit survey | p. 9 ✓ “actual decision made by the group, defined as the option reported to be the group’s decision by a majority of its members” |
| O12 | Proportion of groups whose decision would be Eldoron under a UWLM | percentage | up | performance | pass_rate | productivity_quality | output | Calculated based on the facts surfaced during the discussion using a unit-weight linear model | p. 9 ✓ “find the decision the group would make under a unit-weight linear model of decision making.” |
| O13 | Proportion of groups deviating from UWLM decision for Eldoron | percentage | down | performance | error_count | productivity_quality | output | Discrepancy between the UWLM-prescribed decision based on surfaced facts and the actual decision | p. 13 ✓ “proportion of groups who would have chosen Eldoron under UWLM but did not actually do so” |
| O14 | Perceived mental demand | scale (1-7) | down | subjective |  | secondary_outcome | worker | NASA Task Load Index item evaluated individually post-task and averaged within group | p. 14 ✓ “The TLX measures perceptions of a workload along six dimensions: mental demand (A)” |
| O15 | Perceived physical demand | scale (1-7) | down | subjective |  | secondary_outcome | worker | NASA Task Load Index item evaluated individually post-task and averaged within group | p. 14 ✓ “physical demand (B)” |
| O16 | Perceived temporal demand | scale (1-7) | down | subjective |  | secondary_outcome | worker | NASA Task Load Index item evaluated individually post-task and averaged within group | p. 14 ✓ “temporal demand (C)” |
| O17 | Perceived performance success | scale (1-7) | up | subjective |  | secondary_outcome | worker | NASA Task Load Index item evaluated individually post-task and averaged within group | p. 14 ✓ “performance (D)” |
| O18 | Perceived effort | scale (1-7) | down | subjective |  | secondary_outcome | worker | NASA Task Load Index item evaluated individually post-task and averaged within group | p. 14 ✗ “effort (E)” |
| O19 | Perceived frustration | scale (1-7) | down | subjective |  | secondary_outcome | worker | NASA Task Load Index item evaluated individually post-task and averaged within group | p. 14 ✓ “and frustration (F)” |
| O20 | Perceived ability to contribute to the discussion | scale (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement in post-task survey averaged within group | p. 9 ✓ “four 5-point Likert scale questions intended to capture commonly-studied facets of group decision-making and discussion quality, namely participation and inclusion” |
| O21 | Perceived ability to influence the group's decision | scale (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement in post-task survey averaged within group | p. 10 ✓ “agency (“I feel that I was able to influence the group’s decision”)” |
| O22 | Perceived group discussion productivity | scale (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement in post-task survey averaged within group | p. 10 ✓ “productivity (“The group’s discussion felt productive”)” |
| O23 | Perceived structured way of collecting information | scale (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement in post-task survey averaged within group | p. 10 ✓ “and structure (“The group had a structured way of collecting and summarizing information to reach a decision”)” |
| O24 | Proportion preferring to repeat task with the same group | percentage | up | subjective |  | secondary_outcome | worker | Binary choice in post-task survey averaged within group | p. 14 ✓ “Group cohesion—the mean proportion of group members who said they would want to repeat the task with the same group, as opposed to a random group” |
| O25 | Rating of facilitator encouraging information sharing | scale (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement in post-task survey averaged within group | p. 10 ✓ “four 5-point Likert scale questions to evaluate the performance of the facilitator, along dimensions of information elicitation” |
| O26 | Rating of facilitator helping summarize information | scale (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement in post-task survey averaged within group | p. 10 ✓ “information synthesis (“The facilitator helped the group summarize the information shared to reach a decision”)” |
| O27 | Rating of facilitator keeping group focused on task | scale (1-5) | up | subjective |  | secondary_outcome | worker | Self-reported agreement in post-task survey averaged within group | p. 10 ✓ “task focus (“The facilitator was able to keep the group focused on the task”)” |
| O28 | Rating of facilitator being distracting | scale (1-5) | down | subjective |  | secondary_outcome | worker | Self-reported agreement in post-task survey averaged within group | p. 10 ✓ “and distraction and process interruption (“The facilitator was distracting”)” |
| O29 | Preference for future facilitation style | percentage | neutral | subjective |  | secondary_outcome | worker | Self-reported categorical choice in post-task survey | p. 15 ✓ “Participants individually reported their preferred facilitation type if they were to hypothetically repeat the task” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Hidden profile task (city selection), Message versus None on Total number of distinct facts surfaced by a group | p. 11 ✓ “neither the one-time message treatment ... significantly increased the average number of facts shared relative to no facilitation.” |
| E2 | T1 | C3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Hidden profile task (city selection), Human versus None on Total number of distinct facts surfaced by a group | p. 11 ✓ “neither the one-time message treatment ... nor human facilitation ... significantly increased the average number of facts shared relative to no facilitation.” |
| E3 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Hidden profile task (city selection), LLM versus None on Total number of distinct facts surfaced by a group | p. 11 ✓ “we find that LLM facilitation increased information sharing relative to all other conditions” |
| E4 | T1 | T1 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Hidden profile task (city selection), LLM versus Message on Total number of distinct facts surfaced by a group | p. 11 ✓ “we find that LLM facilitation increased information sharing relative to all other conditions: ... for “Message”” |
| E5 | T1 | T1 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Hidden profile task (city selection), LLM versus Human on Total number of distinct facts surfaced by a group | p. 11 ✓ “we find that LLM facilitation increased information sharing relative to all other conditions: ... and ... for “Human”.” |
| E6 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus None on Number of overall messages sent by group members | p. 11 ✓ “we detect no significant difference in the average number of overall messages sent by the group members (excluding the facilitators) between treatments” |
| E7 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Hidden profile task (city selection), LLM versus None on Discussion fact density | p. 11 ✓ “LLM-facilitated discussions were more information dense than unfacilitated discussions on average” |
| E8 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Hidden profile task (city selection), LLM versus None on Gini coefficient of coverage across options | p. 11 ✓ “decrease in the average Gini coefficient of covered facts for each city ... hinting that LLM facilitation may encourage groups to more holistically evaluate the decision at hand.” |
| E9 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Hidden profile task (city selection), LLM versus None on Minimum number of distinct facts surfaced by an individual member | p. 12 ✓ “LLM facilitation increased the minimum number of new facts ... shared by any member of the group in comparison to no facilitation” |
| E10 | T1 | T1 vs C | O5 | groups in which all members contribute at least one fact |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus None on Minimum number of distinct facts surfaced by an individual member, for groups in which all members contribute at least one fact | p. 12 ✓ “When restricting to groups in which all members contribute at least one fact, we do not observe differences between treatments in the minimum number of facts shared” |
| E11 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Hidden profile task (city selection), LLM versus None on Maximum number of distinct facts surfaced by an individual member | p. 12 ✓ “but not the maximum number of new facts shared by an individual (as illustrated in Figures 4A and 4B, respectively).” |
| E12 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus None on Groups achieving full participation | p. 13 ✓ “while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute” |
| E13 | T1 | T1 vs C2 | O7 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus Message on Groups achieving full participation | p. 13 ✓ “while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute” |
| E14 | T1 | T1 vs C3 | O7 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus Human on Groups achieving full participation | p. 13 ✓ “while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute” |
| E15 | T1 | T1 vs C3 | O8 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus Human on Number of messages sent by the facilitator | p. 11 ✓ “Human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages” |
| E16 | T1 | T1 vs C3 | O9 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus Human on Average length of facilitator messages | p. 11 ✓ “average human facilitator message was much shorter with a length of 9 words, compared to the average LLM facilitator message containing 79 words.” |
| E17 | T1 | T1 vs C3 | O10 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus Human on Proportion of facilitator messages directly addressing a group member | p. 12 ✓ “25% of a human facilitator’s messages in a discussion directly addressed a group member, while LLM facilitators did so in 68% of the messages they shared” |
| E18 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus None on Proportion of groups selecting the optimal choice (Eldoron) | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |
| E19 | T1 | C2 vs C | O11 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), Message versus None on Proportion of groups selecting the optimal choice (Eldoron) | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |
| E20 | T1 | C3 vs C | O11 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), Human versus None on Proportion of groups selecting the optimal choice (Eldoron) | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |
| E21 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus None on Proportion of groups whose decision would be Eldoron under a UWLM | p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups ... and 63% of groups facilitated by an LLM” |
| E22 | T1 | C2 vs C | O12 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), Message versus None on Proportion of groups whose decision would be Eldoron under a UWLM | p. 13 ✓ “48% of groups presented with the one-time message” |
| E23 | T1 | C3 vs C | O12 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), Human versus None on Proportion of groups whose decision would be Eldoron under a UWLM | p. 13 ✓ “47% of groups facilitated by a human” |
| E24 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus None on Proportion of groups deviating from UWLM decision for Eldoron | p. 13 ✓ “proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments” |
| E25 | T1 | C2 vs C | O13 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), Message versus None on Proportion of groups deviating from UWLM decision for Eldoron | p. 13 ✓ “proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments” |
| E26 | T1 | C3 vs C | O13 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), Human versus None on Proportion of groups deviating from UWLM decision for Eldoron | p. 13 ✓ “proportion of groups who would have chosen Eldoron under UWLM but did not actually do so does not vary significantly across treatments” |
| E27 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), LLM versus None on Perceived mental demand | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand” |
| E28 | T1 | C2 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Message versus None on Perceived mental demand | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand” |
| E29 | T1 | C3 vs C | O14 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Human versus None on Perceived mental demand | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand” |
| E30 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), LLM versus None on Perceived physical demand | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand” |
| E31 | T1 | C2 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Message versus None on Perceived physical demand | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand” |
| E32 | T1 | C3 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Human versus None on Perceived physical demand | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand” |
| E33 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), LLM versus None on Perceived temporal demand | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand” |
| E34 | T1 | C2 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Message versus None on Perceived temporal demand | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand” |
| E35 | T1 | C3 vs C | O16 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Human versus None on Perceived temporal demand | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions, with participants reporting generally low levels of mental, physical, and temporal demand” |
| E36 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), LLM versus None on Perceived performance success | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E37 | T1 | C2 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Message versus None on Perceived performance success | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E38 | T1 | C3 vs C | O17 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Human versus None on Perceived performance success | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E39 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), LLM versus None on Perceived effort | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E40 | T1 | C2 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Message versus None on Perceived effort | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E41 | T1 | C3 vs C | O18 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Human versus None on Perceived effort | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E42 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), LLM versus None on Perceived frustration | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E43 | T1 | C2 vs C | O19 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Message versus None on Perceived frustration | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E44 | T1 | C3 vs C | O19 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Hidden profile task (city selection), Human versus None on Perceived frustration | p. 14 ✓ “sentiment towards the task within groups was generally positive and indistinguishable across experimental conditions” |
| E45 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), LLM versus None on Perceived ability to contribute to the discussion | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E46 | T1 | C2 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), Message versus None on Perceived ability to contribute to the discussion | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E47 | T1 | C3 vs C | O20 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), Human versus None on Perceived ability to contribute to the discussion | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E48 | T1 | T1 vs C | O21 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), LLM versus None on Perceived ability to influence the group's decision | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E49 | T1 | C2 vs C | O21 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), Message versus None on Perceived ability to influence the group's decision | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E50 | T1 | C3 vs C | O21 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), Human versus None on Perceived ability to influence the group's decision | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E51 | T1 | T1 vs C | O22 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), LLM versus None on Perceived group discussion productivity | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E52 | T1 | C2 vs C | O22 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), Message versus None on Perceived group discussion productivity | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E53 | T1 | C3 vs C | O22 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), Human versus None on Perceived group discussion productivity | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E54 | T1 | T1 vs C | O23 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), LLM versus None on Perceived structured way of collecting information | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E55 | T1 | C2 vs C | O23 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), Message versus None on Perceived structured way of collecting information | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E56 | T1 | C3 vs C | O23 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), Human versus None on Perceived structured way of collecting information | p. 14 ✓ “groups reported high levels of perceived personal contribution, individual influence over the decision, productivity, and structure ... with no statistically meaningful differences between conditions.” |
| E57 | T1 | T1 vs C | O24 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), LLM versus None on Proportion preferring to repeat task with the same group | p. 14 ✓ “Group cohesion ... ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions” |
| E58 | T1 | C2 vs C | O24 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), Message versus None on Proportion preferring to repeat task with the same group | p. 14 ✓ “Group cohesion ... ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions” |
| E59 | T1 | C3 vs C | O24 | full sample |  | ai_vs_no_ai |  |  | In Hidden profile task (city selection), Human versus None on Proportion preferring to repeat task with the same group | p. 14 ✓ “Group cohesion ... ranged from 77% in the “Message” condition to 80% in the “Human” condition, with insignificant differences between conditions” |
| E60 | T1 | T1 vs C3 | O25 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), LLM versus Human on Rating of facilitator encouraging information sharing | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation” |
| E61 | T1 | T1 vs C3 | O26 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), LLM versus Human on Rating of facilitator helping summarize information | p. 16 ✓ “and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001)” |
| E62 | T1 | T1 vs C3 | O27 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), LLM versus Human on Rating of facilitator keeping group focused on task | p. 14 ✓ “In both the “Human” and “LLM” conditions, facilitators were rated positively for their ability to elicit information, summarize the discussion, and keep the group on task” |
| E63 | T1 | T1 vs C3 | O28 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Hidden profile task (city selection), LLM versus Human on Rating of facilitator being distracting | p. 16 ✓ “Both facilitators were rated as generally non-distracting (Figure 6H), but the LLM was rated as more distracting” |
| E64 | T1 | T1 vs C | O29 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Hidden profile task (city selection), LLM versus None on Preference for future facilitation style | p. 16 ✓ “participants tended to prefer the facilitation style (or lack thereof) they experienced (Figure 7)” |
| E65 | T1 | C2 vs C | O29 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Hidden profile task (city selection), Message versus None on Preference for future facilitation style | p. 16 ✓ “participants tended to prefer the facilitation style (or lack thereof) they experienced (Figure 7)” |
| E66 | T1 | C3 vs C | O29 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Hidden profile task (city selection), Human versus None on Preference for future facilitation style | p. 16 ✓ “participants tended to prefer the facilitation style (or lack thereof) they experienced (Figure 7)” |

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

### E1 — In Hidden profile task (city selection), Message versus None on Total number of distinct facts surfaced by a group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | difference in means |  |  |  |  |  |  |  | Δ = 1.32 | 1.32 | mean_difference |  |  |  | 0.066 |  | t(139) = 1.52 |  | p. 11 ✓ “neither the one-time message treatment (Δ = 1.32, t(139) = 1.52, p = 0.066, Benjamini-Hochberg adjusted p = 0.082)... significantly increased the average number of facts shared relative to no facilitation.” |  |

*Why E1_1 is the main estimate:* Main text reports the primary contrast for the one-time message vs no facilitation.

### E2 — In Hidden profile task (city selection), Human versus None on Total number of distinct facts surfaced by a group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | difference in means |  |  |  |  |  |  |  | Δ = 0.43 | 0.43 | mean_difference |  |  |  | 0.31 |  | t(138) = 0.51 |  | p. 11 ✓ “nor human facilitation (Δ = 0.43, t(138) = 0.51, unadjusted and B-H adjusted p = 0.31) significantly increased the average number of facts shared relative to no facilitation.” |  |

*Why E2_1 is the main estimate:* Main text reports the primary contrast for human facilitation vs no facilitation.

### E3 — In Hidden profile task (city selection), LLM versus None on Total number of distinct facts surfaced by a group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | difference in means |  |  |  |  |  |  |  | Δ = 2.9 | 2.9 | mean_difference |  |  |  |  | < 0.001 | t(138) = 3.58 |  | p. 11 ✓ “However, we find that LLM facilitation increased information sharing relative to all other conditions: Δ = 2.9, t(138) = 3.58, p < 0.001 , B-H adjusted p = 0.001 for “None”;” |  |
| E3_2 | supporting | text | Cohen's d |  |  |  |  |  |  |  | 0.61 | 0.61 | standardized_difference |  |  |  |  |  |  |  | p. 11 ✓ “To contextualize the observed increase in information coverage with LLM facilitation relative to no facilitation (“LLM” vs. “None”), the effect size (Cohen’s 𝑑) is 0.61, indicating a moderate-to-large practical effect of LLM facilitation on information coverage.” |  |

*Why E3_1 is the main estimate:* Main text highlights the significant impact of the LLM vs no facilitation.

### E4 — In Hidden profile task (city selection), LLM versus Message on Total number of distinct facts surfaced by a group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | difference in means |  |  |  |  |  |  |  | Δ = 1.58 | 1.58 | mean_difference |  |  |  | 0.021 |  | t(139) = 2.1 |  | p. 11 ✓ “Δ= 1.58, t(139) = 2.1, p = 0.021, B-H adjusted p = 0.035 for “Message”;” |  |

*Why E4_1 is the main estimate:* Main text reporting the primary contrast of LLM vs Message.

### E5 — In Hidden profile task (city selection), LLM versus Human on Total number of distinct facts surfaced by a group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | text | difference in means |  |  |  |  |  |  |  | Δ = 2.47 | 2.47 | mean_difference |  |  |  |  | < 0.001 | t(138) = 3.38 |  | p. 11 ✓ “and Δ= 2.47, t(138) = 3.38, p < 0.001 , B-H adjusted p = 0.001 for “Human”.” |  |

*Why E5_1 is the main estimate:* Main text reporting the primary contrast of LLM vs Human.

### E6 — In Hidden profile task (city selection), LLM versus None on Number of overall messages sent by group members

*No estimate mapped.*

### E7 — In Hidden profile task (city selection), LLM versus None on Discussion fact density

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | difference in means |  |  |  |  |  |  |  | Δ = 0.067 | 0.067 | mean_difference |  |  | [0.025, 0.109] | 0.002 |  | t(138) = 3.17 |  | p. 11 ✓ “find that LLM-facilitated discussions were more information dense than unfacilitated discussions on average, where density is defined as the ratio of covered facts to the number of non-facilitator messages in the discussion ( Δ = 0.067, 95% CI [0.025, 0.109], t(138) = 3.17, p = 0.002; see Figure 3B)” |  |

*Why E7_1 is the main estimate:* Main text reporting the effect on discussion fact density.

### E8 — In Hidden profile task (city selection), LLM versus None on Gini coefficient of coverage across options

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | difference in means |  |  |  |  |  |  |  | Δ = -0.05 | -0.05 | mean_difference |  |  | [-0.091, -0.009] | 0.017 |  | t(138) = -2.42 |  | p. 11 ✓ “as suggested by the decrease in the average Gini coefficient of covered facts for each city (Δ = -0.05, 95% CI [-0.091, -0.009], t(138) = -2.42, p = 0.017; Figure 3C)” |  |

*Why E8_1 is the main estimate:* Main text reporting the effect on the Gini coefficient across options.

### E9 — In Hidden profile task (city selection), LLM versus None on Minimum number of distinct facts surfaced by an individual member

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | text | difference in means |  |  |  |  |  |  |  | Δ = 0.41 | 0.41 | mean_difference |  |  | [0.145, 0.684] | 0.003 |  | t(138) = 3.04 |  | p. 12 ✓ “LLM facilitation increased the minimum number of new facts (i.e., not previously covered in the group’s discussion) shared by any member of the group in comparison to no facilitation (Δ = 0.41, 95% CI [0.145, 0.684], t(138) = 3.04, p = 0.003)” |  |

*Why E9_1 is the main estimate:* Main text reports the impact of LLM facilitation on the minimum individual contribution.

### E10 — In Hidden profile task (city selection), LLM versus None on Minimum number of distinct facts surfaced by an individual member, for groups in which all members contribute at least one fact

*No estimate mapped.*

### E11 — In Hidden profile task (city selection), LLM versus None on Maximum number of distinct facts surfaced by an individual member

*No estimate mapped.*

### E12 — In Hidden profile task (city selection), LLM versus None on Groups achieving full participation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | text | per-arm means |  | 39 |  |  | 61 |  |  |  |  |  | percentage |  |  |  |  |  |  | p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact” |  |

*Why E12_1 is the main estimate:* Text states the means for groups achieving full participation.

### E13 — In Hidden profile task (city selection), LLM versus Message on Groups achieving full participation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | text | per-arm means |  | 44 |  |  | 61 |  |  |  |  |  | percentage |  |  |  |  |  |  | p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact” |  |

*Why E13_1 is the main estimate:* Text states the means for groups achieving full participation.

### E14 — In Hidden profile task (city selection), LLM versus Human on Groups achieving full participation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | text | per-arm means |  | 47 |  |  | 61 |  |  |  |  |  | percentage |  |  |  |  |  |  | p. 13 ✓ “However, while only 39%, 44%, and 47% of groups achieved contribution from all members in the “None”, “Message”, and “Human” conditions respectively, 61% of LLM-facilitated groups had all members contribute at least one new fact” |  |

*Why E14_1 is the main estimate:* Text states the means for groups achieving full participation.

### E15 — In Hidden profile task (city selection), LLM versus Human on Number of messages sent by the facilitator

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | text | per-arm means and test |  | 9 |  |  | 7 |  |  |  |  |  |  |  |  | 0.007 |  | t(138) = 2.74 |  | p. 11 ✓ “Human facilitators communicated more frequently, sending 9 messages to their group on average, while the LLM facilitator sent an average of 7 messages (by design, as detailed in Appendix D; t(138) = 2.74, p = 0.007)” |  |

*Why E15_1 is the main estimate:* Main text comparing the behaviors of Human and LLM facilitators.

### E16 — In Hidden profile task (city selection), LLM versus Human on Average length of facilitator messages

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | text | per-arm means |  | 9 |  |  | 79 |  |  |  |  |  | words |  |  |  |  |  |  | p. 11 ✓ “yet the average human facilitator message was much shorter with a length of 9 words, compared to the average LLM ... message containing 79 words.” |  |

*Why E16_1 is the main estimate:* Main text comparing the message length of Human and LLM facilitators.

### E17 — In Hidden profile task (city selection), LLM versus Human on Proportion of facilitator messages directly addressing a group member

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | text | per-arm means |  | 25 |  |  | 68 |  |  |  |  |  | percentage |  |  |  |  |  |  | p. 12 ✓ “On average, 25% of a human facilitator’s messages in a discussion directly addressed a group member, while LLM facilitators did so in 68% of the messages they shared within a single discussion” |  |

*Why E17_1 is the main estimate:* Main text comparing direct addressing between facilitators.

### E18 — In Hidden profile task (city selection), LLM versus None on Proportion of groups selecting the optimal choice (Eldoron)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | text | per-arm means |  | 31 |  |  | 23 |  |  |  |  |  | percentage |  |  |  |  |  |  | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |  |

*Why E18_1 is the main estimate:* Text states the means for optimal choice selection.

### E19 — In Hidden profile task (city selection), Message versus None on Proportion of groups selecting the optimal choice (Eldoron)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | text | per-arm means |  | 31 |  |  | 21 |  |  |  |  |  | percentage |  |  |  |  |  |  | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |  |

*Why E19_1 is the main estimate:* Text states the means for optimal choice selection.

### E20 — In Hidden profile task (city selection), Human versus None on Proportion of groups selecting the optimal choice (Eldoron)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | text | per-arm means |  | 31 |  |  | 30 |  |  |  |  |  | percentage |  |  |  |  |  |  | p. 13 ✓ “Eldoron (the optimal choice) was chosen by 31% of unfacilitated groups, 21% of groups presented with the one-time message, 30% of groups facilitated by a human, and 23% of groups facilitated by an LLM” |  |

*Why E20_1 is the main estimate:* Text states the means for optimal choice selection.

### E21 — In Hidden profile task (city selection), LLM versus None on Proportion of groups whose decision would be Eldoron under a UWLM

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | text | per-arm means |  | 60 |  |  | 63 |  |  |  |  |  | percentage |  |  |  |  |  |  | p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |  |

*Why E21_1 is the main estimate:* Text states the means for UWLM-derived optimal selection.

### E22 — In Hidden profile task (city selection), Message versus None on Proportion of groups whose decision would be Eldoron under a UWLM

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | text | per-arm means |  | 60 |  |  | 48 |  |  |  |  |  | percentage |  |  |  |  |  |  | p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |  |

*Why E22_1 is the main estimate:* Text states the means for UWLM-derived optimal selection.

### E23 — In Hidden profile task (city selection), Human versus None on Proportion of groups whose decision would be Eldoron under a UWLM

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | text | per-arm means |  | 60 |  |  | 47 |  |  |  |  |  | percentage |  |  |  |  |  |  | p. 13 ✓ “If groups strictly followed UWLM to make their decision, Eldoron would have been chosen by 60% of unfacilitated groups, 48% of groups presented with the one-time message, 47% of groups facilitated by a human, and 63% of groups facilitated by an LLM” |  |

*Why E23_1 is the main estimate:* Text states the means for UWLM-derived optimal selection.

### E24 — In Hidden profile task (city selection), LLM versus None on Proportion of groups deviating from UWLM decision for Eldoron

*No estimate mapped.*

### E25 — In Hidden profile task (city selection), Message versus None on Proportion of groups deviating from UWLM decision for Eldoron

*No estimate mapped.*

### E26 — In Hidden profile task (city selection), Human versus None on Proportion of groups deviating from UWLM decision for Eldoron

*No estimate mapped.*

### E27 — In Hidden profile task (city selection), LLM versus None on Perceived mental demand

*No estimate mapped.*

### E28 — In Hidden profile task (city selection), Message versus None on Perceived mental demand

*No estimate mapped.*

### E29 — In Hidden profile task (city selection), Human versus None on Perceived mental demand

*No estimate mapped.*

### E30 — In Hidden profile task (city selection), LLM versus None on Perceived physical demand

*No estimate mapped.*

### E31 — In Hidden profile task (city selection), Message versus None on Perceived physical demand

*No estimate mapped.*

### E32 — In Hidden profile task (city selection), Human versus None on Perceived physical demand

*No estimate mapped.*

### E33 — In Hidden profile task (city selection), LLM versus None on Perceived temporal demand

*No estimate mapped.*

### E34 — In Hidden profile task (city selection), Message versus None on Perceived temporal demand

*No estimate mapped.*

### E35 — In Hidden profile task (city selection), Human versus None on Perceived temporal demand

*No estimate mapped.*

### E36 — In Hidden profile task (city selection), LLM versus None on Perceived performance success

*No estimate mapped.*

### E37 — In Hidden profile task (city selection), Message versus None on Perceived performance success

*No estimate mapped.*

### E38 — In Hidden profile task (city selection), Human versus None on Perceived performance success

*No estimate mapped.*

### E39 — In Hidden profile task (city selection), LLM versus None on Perceived effort

*No estimate mapped.*

### E40 — In Hidden profile task (city selection), Message versus None on Perceived effort

*No estimate mapped.*

### E41 — In Hidden profile task (city selection), Human versus None on Perceived effort

*No estimate mapped.*

### E42 — In Hidden profile task (city selection), LLM versus None on Perceived frustration

*No estimate mapped.*

### E43 — In Hidden profile task (city selection), Message versus None on Perceived frustration

*No estimate mapped.*

### E44 — In Hidden profile task (city selection), Human versus None on Perceived frustration

*No estimate mapped.*

### E45 — In Hidden profile task (city selection), LLM versus None on Perceived ability to contribute to the discussion

*No estimate mapped.*

### E46 — In Hidden profile task (city selection), Message versus None on Perceived ability to contribute to the discussion

*No estimate mapped.*

### E47 — In Hidden profile task (city selection), Human versus None on Perceived ability to contribute to the discussion

*No estimate mapped.*

### E48 — In Hidden profile task (city selection), LLM versus None on Perceived ability to influence the group's decision

*No estimate mapped.*

### E49 — In Hidden profile task (city selection), Message versus None on Perceived ability to influence the group's decision

*No estimate mapped.*

### E50 — In Hidden profile task (city selection), Human versus None on Perceived ability to influence the group's decision

*No estimate mapped.*

### E51 — In Hidden profile task (city selection), LLM versus None on Perceived group discussion productivity

*No estimate mapped.*

### E52 — In Hidden profile task (city selection), Message versus None on Perceived group discussion productivity

*No estimate mapped.*

### E53 — In Hidden profile task (city selection), Human versus None on Perceived group discussion productivity

*No estimate mapped.*

### E54 — In Hidden profile task (city selection), LLM versus None on Perceived structured way of collecting information

*No estimate mapped.*

### E55 — In Hidden profile task (city selection), Message versus None on Perceived structured way of collecting information

*No estimate mapped.*

### E56 — In Hidden profile task (city selection), Human versus None on Perceived structured way of collecting information

*No estimate mapped.*

### E57 — In Hidden profile task (city selection), LLM versus None on Proportion preferring to repeat task with the same group

*No estimate mapped.*

### E58 — In Hidden profile task (city selection), Message versus None on Proportion preferring to repeat task with the same group

*No estimate mapped.*

### E59 — In Hidden profile task (city selection), Human versus None on Proportion preferring to repeat task with the same group

*No estimate mapped.*

### E60 — In Hidden profile task (city selection), LLM versus Human on Rating of facilitator encouraging information sharing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_1 | main | text | difference in means |  |  |  |  |  |  |  | Δ = 0.41 | 0.41 | mean_difference |  |  | [0.22, 0.6] |  | < 0.001 | t(138) = 4.18 |  | p. 16 ✓ “The mean group rating of LLM facilitators was higher for both elicitation (Δ = 0.41, 95% CI [0.22, 0.60], t(138) = 4.18, p < 0.001)” |  |

*Why E60_1 is the main estimate:* Main text reporting the specific LLM vs Human elicitation contrast.

### E61 — In Hidden profile task (city selection), LLM versus Human on Rating of facilitator helping summarize information

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_1 | main | text | difference in means |  |  |  |  |  |  |  | Δ = 0.59 | 0.59 | mean_difference |  |  | [0.39, 0.79] |  | < 0.001 | t(138) = 5.87 |  | p. 16 ✓ “and summarization (Δ = 0.59, 95% CI [0.39, 0.79], t(138) = 5.87, p < 0.001)” |  |

*Why E61_1 is the main estimate:* Main text reporting the specific LLM vs Human summarization contrast.

### E62 — In Hidden profile task (city selection), LLM versus Human on Rating of facilitator keeping group focused on task

*No estimate mapped.*

### E63 — In Hidden profile task (city selection), LLM versus Human on Rating of facilitator being distracting

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_1 | main | text | difference in means |  |  |  |  |  |  |  | Δ = 0.38 | 0.38 | mean_difference |  |  | [0.21, 0.56] |  | < 0.001 | t(138) = 4.29 |  | p. 16 ✓ “but the LLM was rated as more distracting (Δ = 0.38, 95% CI [0.21, 0.56], t(138) = 4.29, p < 0.001)” |  |

*Why E63_1 is the main estimate:* Main text reporting the specific LLM vs Human distracting rating contrast.

### E64 — In Hidden profile task (city selection), LLM versus None on Preference for future facilitation style

*No estimate mapped.*

### E65 — In Hidden profile task (city selection), Message versus None on Preference for future facilitation style

*No estimate mapped.*

### E66 — In Hidden profile task (city selection), Human versus None on Preference for future facilitation style

*No estimate mapped.*

### Estimands without a number

- E6: Text reports an F-test across treatments but no specific pairwise estimates for LLM vs None on number of overall messages.
- E10: Text reports an F-test across treatments but no specific pairwise estimates for groups with full participation.
- E11: Figure 4B shows maximum facts visually but prints no numbers.
- E24: Text reports an omnibus test for deviations from UWLM but no specific pairwise estimate.
- E25: Text reports an omnibus test for deviations from UWLM but no specific pairwise estimate.
- E26: Text reports an omnibus test for deviations from UWLM but no specific pairwise estimate.
- E27: Figure 5 shows responses as dot plots without printed numbers.
- E28: Figure 5 shows responses as dot plots without printed numbers.
- E29: Figure 5 shows responses as dot plots without printed numbers.
- E30: Figure 5 shows responses as dot plots without printed numbers.
- E31: Figure 5 shows responses as dot plots without printed numbers.
- E32: Figure 5 shows responses as dot plots without printed numbers.
- E33: Figure 5 shows responses as dot plots without printed numbers.
- E34: Figure 5 shows responses as dot plots without printed numbers.
- E35: Figure 5 shows responses as dot plots without printed numbers.
- E36: Figure 5 shows responses as dot plots without printed numbers.
- E37: Figure 5 shows responses as dot plots without printed numbers.
- E38: Figure 5 shows responses as dot plots without printed numbers.
- E39: Figure 5 shows responses as dot plots without printed numbers.
- E40: Figure 5 shows responses as dot plots without printed numbers.
- E41: Figure 5 shows responses as dot plots without printed numbers.
- E42: Figure 5 shows responses as dot plots without printed numbers.
- E43: Figure 5 shows responses as dot plots without printed numbers.
- E44: Figure 5 shows responses as dot plots without printed numbers.
- E45: Figure 6 shows responses as dot plots without printed numbers.
- E46: Figure 6 shows responses as dot plots without printed numbers.
- E47: Figure 6 shows responses as dot plots without printed numbers.
- E48: Figure 6 shows responses as dot plots without printed numbers.
- E49: Figure 6 shows responses as dot plots without printed numbers.
- E50: Figure 6 shows responses as dot plots without printed numbers.
- E51: Figure 6 shows responses as dot plots without printed numbers.
- E52: Figure 6 shows responses as dot plots without printed numbers.
- E53: Figure 6 shows responses as dot plots without printed numbers.
- E54: Figure 6 shows responses as dot plots without printed numbers.
- E55: Figure 6 shows responses as dot plots without printed numbers.
- E56: Figure 6 shows responses as dot plots without printed numbers.
- E57: Text reports cohesion range but no specific LLM vs None contrast is printed.
- E58: Text reports cohesion range but no specific Message vs None contrast test is printed.
- E59: Text reports cohesion range but no specific Human vs None contrast test is printed.
- E62: Figure 6G shows responses for keeping the group focused as dot plots without printed numbers.
- E64: Figure 7 displays participant preferences for future facilitation but without specific numbers printed.
- E65: Figure 7 displays participant preferences for future facilitation but without specific numbers printed.
- E66: Figure 7 displays participant preferences for future facilitation but without specific numbers printed.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "team" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 1475 (p. 5 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| incentivized | "no" (p. 5 ✓) |
| focus_topic | "other" [proposed: group decision making] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates LLM facilitation in hidden profile tasks." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Hidden profile task" |
| task_label | "evaluation_selection" (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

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
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Message" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "participants were recruited from Prolific" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 71 (p. 5 ✓) |
| arm_description | "A one-time message encouraging information sharing" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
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
| arm_description | "Human facilitation by a sixth participant" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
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
| arm_notes | null |
| ai_model | "GPT-4o" (p. 5 ✓) |
| ai_role | "other" [proposed: facilitator] (p. 5 ✓) |
| is_agentic | false (p. 25 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 41 result row(s) (17 reference-arm rows, 40 marked main). Quotes found: 123/123.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total number of distinct facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | Total number of distinct facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ = 1.32 |  | 0.066 | text |
| T1 | C3 | C | Total number of distinct facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ = 0.43 |  | 0.31 | text |
| T1 | T1 | C | Total number of distinct facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ = 2.9 |  | < 0.001 | text |
| T1 | T1 | C | Total number of distinct facts surfaced by a group | full sample |  | supporting |  |  |  |  | 0.61 |  |  | text |
| T1 | C2 |  | Total number of distinct facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Total number of distinct facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ = 1.58 |  | 0.021 | text |
| T1 | C3 |  | Total number of distinct facts surfaced by a group | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Total number of distinct facts surfaced by a group | full sample |  | main | ✓ |  |  |  | Δ = 2.47 |  | < 0.001 | text |
| T1 | C |  | Discussion fact density | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Discussion fact density | full sample |  | main | ✓ |  |  |  | Δ = 0.067 |  | 0.002 | text |
| T1 | C |  | Gini coefficient of coverage across options | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Gini coefficient of coverage across options | full sample |  | main | ✓ |  |  |  | Δ = -0.05 |  | 0.017 | text |
| T1 | C |  | Minimum number of distinct facts surfaced by an individual member | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Minimum number of distinct facts surfaced by an individual member | full sample |  | main | ✓ |  |  |  | Δ = 0.41 |  | 0.003 | text |
| T1 | C |  | Groups achieving full participation | full sample |  | reference | ✓ |  | 39 |  |  |  |  | text |
| T1 | T1 | C | Groups achieving full participation | full sample |  | main | ✓ |  | 61 |  |  |  |  | text |
| T1 | C2 |  | Groups achieving full participation | full sample |  | reference | ✓ |  | 44 |  |  |  |  | text |
| T1 | T1 | C2 | Groups achieving full participation | full sample |  | main | ✓ |  | 61 |  |  |  |  | text |
| T1 | C3 |  | Groups achieving full participation | full sample |  | reference | ✓ |  | 47 |  |  |  |  | text |
| T1 | T1 | C3 | Groups achieving full participation | full sample |  | main | ✓ |  | 61 |  |  |  |  | text |
| T1 | C3 |  | Number of messages sent by the facilitator | full sample |  | reference | ✓ |  | 9 |  |  |  |  | text |
| T1 | T1 | C3 | Number of messages sent by the facilitator | full sample |  | main | ✓ |  | 7 |  |  |  | 0.007 | text |
| T1 | C3 |  | Average length of facilitator messages | full sample |  | reference | ✓ |  | 9 |  |  |  |  | text |
| T1 | T1 | C3 | Average length of facilitator messages | full sample |  | main | ✓ |  | 79 |  |  |  |  | text |
| T1 | C3 |  | Proportion of facilitator messages directly addressing a group member | full sample |  | reference | ✓ |  | 25 |  |  |  |  | text |
| T1 | T1 | C3 | Proportion of facilitator messages directly addressing a group member | full sample |  | main | ✓ |  | 68 |  |  |  |  | text |
| T1 | C |  | Proportion of groups selecting the optimal choice (Eldoron) | full sample |  | reference | ✓ |  | 31 |  |  |  |  | text |
| T1 | T1 | C | Proportion of groups selecting the optimal choice (Eldoron) | full sample |  | main | ✓ |  | 23 |  |  |  |  | text |
| T1 | C2 | C | Proportion of groups selecting the optimal choice (Eldoron) | full sample |  | main | ✓ |  | 21 |  |  |  |  | text |
| T1 | C3 | C | Proportion of groups selecting the optimal choice (Eldoron) | full sample |  | main | ✓ |  | 30 |  |  |  |  | text |
| T1 | C |  | Proportion of groups whose decision would be Eldoron under a UWLM | full sample |  | reference | ✓ |  | 60 |  |  |  |  | text |
| T1 | T1 | C | Proportion of groups whose decision would be Eldoron under a UWLM | full sample |  | main | ✓ |  | 63 |  |  |  |  | text |
| T1 | C2 | C | Proportion of groups whose decision would be Eldoron under a UWLM | full sample |  | main | ✓ |  | 48 |  |  |  |  | text |
| T1 | C3 | C | Proportion of groups whose decision would be Eldoron under a UWLM | full sample |  | main | ✓ |  | 47 |  |  |  |  | text |
| T1 | C3 |  | Rating of facilitator encouraging information sharing | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Rating of facilitator encouraging information sharing | full sample |  | main | ✓ |  |  |  | Δ = 0.41 |  | < 0.001 | text |
| T1 | C3 |  | Rating of facilitator helping summarize information | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Rating of facilitator helping summarize information | full sample |  | main | ✓ |  |  |  | Δ = 0.59 |  | < 0.001 | text |
| T1 | C3 |  | Rating of facilitator being distracting | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C3 | Rating of facilitator being distracting | full sample |  | main | ✓ |  |  |  | Δ = 0.38 |  | < 0.001 | text |

### Checks: 0 failing, 54 warnings

- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O25
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O26
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O27
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O29
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O20
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O25
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O26
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O27
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O29
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O20
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O18

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 24 of 29
- estimands: 29 in both runs, 37 only here, 5 only in r2
- estimates: 13 stable, 0 with a differing field, 11 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 3/4, arms 30/32
- design cells over 0 runs and the primary: 47 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `tasks[0].soc_major_group`: '11' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].control_type`: 'no_ai_concurrent' by 2 of 3 readings; also placebo_tool (1)
