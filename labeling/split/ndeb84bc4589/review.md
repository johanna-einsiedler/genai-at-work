# Split extraction, a trial — Enhancing AI-Assisted Group Decision Making through LLM-Powered Devil's Advocate (ndeb84bc4589)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 144,104 input and 99,892 output tokens, about $1.49. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Recidivism risk assessment | Participants worked in groups to assess the recidivism risk of defendants based on profiles from the COMPAS dataset. Groups received an AI prediction and discussed the case before making a final group decision. | groups of participants recruited from Prolific | p. 4 ✓ “In this experiment, participants were assigned to different groups, and together with other members of their group, they were asked to assess how likely different defendants would re-offend within 2 years of their most recent charge.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Control | Did not interact with an LLM-powered devil's advocate; discussed the AI recommendation by themselves. | Groups in the Control treatment | 24 | p. 8 ✓ “These participants formed 120 groups (Control: 24, Static-AI: 28, Static-Majority: 23, Dynamic-AI: 28, Dynamic-Majority: 17).” | p. 4 ✓ “in the Control treatment, we did not introduce the LLM-powered devil’s advocate to the group decision making processes, thus participants in each group were asked to discuss the defendant’s case for each task by themselves.” |
| T1 | T1 |  |  | Static-Majority | Non-interactive LLM-powered devil's advocate generated 3 short critiques challenging the group's initial majority prediction at the beginning of the discussion. | Groups in the Static-Majority treatment | 23 | p. 8 ✓ “These participants formed 120 groups (Control: 24, Static-AI: 28, Static-Majority: 23, Dynamic-AI: 28, Dynamic-Majority: 17).” | p. 5 ✓ “We requested the LLM to generate 3 short critiques challenging the correctness of the group’s initial majority prediction.” |
| T2 | T1 |  |  | Static-AI | Non-interactive LLM-powered devil's advocate generated 3 short critiques challenging the correctness of the AI model's prediction at the beginning of the discussion. | Groups in the Static-AI treatment | 28 | p. 8 ✓ “These participants formed 120 groups (Control: 24, Static-AI: 28, Static-Majority: 23, Dynamic-AI: 28, Dynamic-Majority: 17).” | p. 5 ✓ “Similarly, for the Static-AI treatment, we used another prompt to inform the LLM about the recidivism prediction made by the AI model RiskComp, and asked it to generate 3 short critiques challenging the correctness of the AI model’s prediction.” |
| T3 | T1 |  |  | Dynamic-Majority | Interactive LLM-powered devil's advocate actively participated in the group discussion and provided critique questions and comments challenging the majority opinion. | Groups in the Dynamic-Majority treatment | 17 | p. 8 ✓ “These participants formed 120 groups (Control: 24, Static-AI: 28, Static-Majority: 23, Dynamic-AI: 28, Dynamic-Majority: 17).” | p. 6 ✓ “In the Dynamic-Majority treatment, the LLM-powered devil’s advocate actively responds to group members’ arguments and challenges the majority opinion within the group.” |
| T4 | T1 |  |  | Dynamic-AI | Interactive LLM-powered devil's advocate actively participated in the group discussion and provided critique questions and comments challenging the AI model's recommendation. | Groups in the Dynamic-AI treatment | 28 | p. 8 ✓ “These participants formed 120 groups (Control: 24, Static-AI: 28, Static-Majority: 23, Dynamic-AI: 28, Dynamic-Majority: 17).” | p. 8 ✓ “This means that the introduction of an interactive devil’s advocate that challenges the correctness of the AI model’s decision recommendation promotes groups’ appropriate reliance on AI.” |
| C2 | T1 | yes | other_ai | Pooled Static | Pooled over Static-Majority and Static-AI treatments. | Groups in the Static-Majority and Static-AI treatments |  |  | p. 5 ✓ “A static LLM-based devil’s advocate would only present its critique questions and comments at the beginning of the discussions to inspire more critical, follow-up discussions from participants.” |
| T5 | T1 |  |  | Pooled Dynamic | Pooled over Dynamic-Majority and Dynamic-AI treatments. | Groups in the Dynamic-Majority and Dynamic-AI treatments |  |  | p. 5 ✓ “A dynamic LLM-based devil’s advocate would participate in the group discussion as an active member and provide critique questions and comments in response to the points made by participants in group discussions.” |
| C3 | T1 | yes | other_ai | Pooled Target Majority | Pooled over Static-Majority and Dynamic-Majority treatments. | Groups in the Static-Majority and Dynamic-Majority treatments |  |  | p. 4 ✓ “having the devil’s advocate object to the majority’s initial prediction made by a group of participants allows the group to thoroughly examine the “unpopular” view.” |
| T6 | T1 |  |  | Pooled Target AI | Pooled over Static-AI and Dynamic-AI treatments. | Groups in the Static-AI and Dynamic-AI treatments |  |  | p. 4 ✓ “we also considered the design where the devil’s advocate was required to object to the AI model’s recommendation in order to encourage the group of participants to carefully assess whether the AI recommendation is trustworthy.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Group's standardized decision accuracy | z-score | up | performance | pass_rate | productivity_quality | output | calculated as the average z-score of the group's decision accuracy across formal tasks | p. 8 ✓ “Group’s decision accuracy: The accuracy of a group’s final decision in a task.” |
| O2 | Group's standardized reliance on correct AI recommendations | z-score | up | behaviour |  | productivity_quality | worker | average z-score of reliance across formal tasks where the AI recommendation was correct | p. 8 ✓ “Group’s reliance on AI (AI correct): When the AI recommendation on a task is correct, whether a group’s final decision is the same as the AI recommendation.” |
| O3 | Group's standardized reliance on incorrect AI recommendations | z-score | down | behaviour |  | productivity_quality | worker | average z-score of reliance across formal tasks where the AI recommendation was incorrect | p. 8 ✓ “Group’s reliance on AI (AI wrong): When the AI recommendation on a task is wrong, whether a group’s final decision is the same as the AI recommendation.” |
| O4 | Perceived performance | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | self-reported on the modified NASA-TLX questionnaire | p. 7 ✓ “We modified the original index by excluding unrelated questions (e.g., questions about the physical demand) and focusing instead on the participant’s perceived mental demand, temporal demand, performance, effort, and frustration in completing the decision-making tasks.” |
| O5 | Perceived precision of teammates' information | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | self-reported agreement on a 5-point Likert scale | p. 7 ✓ “(Precision) I’m happy with the precision of the information from other team members.” |
| O6 | Perceived usefulness of teammates' information | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | self-reported agreement on a 5-point Likert scale | p. 7 ✓ “(Usefulness) I’m happy with the usefulness of the information from other team members.” |
| O7 | Perceived collaboration with devil's advocate | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | self-reported agreement on a 5-point Likert scale | p. 7 ✓ “(Collaboration): I feel like I was collaborating with devil’s advocate during the task.” |
| O8 | Perceived quality of devil's advocate | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | self-reported agreement on a 5-point Likert scale | p. 7 ✓ “(Quality): I’m pleased with the quality of devil’s advocate in completing the tasks.” |
| O9 | Discussion length | words | neutral | behaviour |  | productivity_time | worker | number of words in the chat messages produced by participants | p. 10 ✓ “We first notice that the inclusion of the devil’s advocate in the AI-assisted group decision making process generally makes group members engage in longer discussions” |
| O10 | Perceived mental demand | 5-point Likert scale | down | subjective |  | secondary_outcome | worker | self-reported on the modified NASA-TLX questionnaire | p. 11 ✓ “With respect to participants’ perceived workload, we find that participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| O11 | Perceived temporal demand | 5-point Likert scale | down | subjective |  | secondary_outcome | worker | self-reported on the modified NASA-TLX questionnaire | p. 7 ✓ “In this survey, we adapted the NASA Task Load Index to assess the workload participants perceived during the group decision-making tasks.” |
| O12 | Perceived effort | 5-point Likert scale | down | subjective |  | secondary_outcome | worker | self-reported on the modified NASA-TLX questionnaire | p. 6 ✓ “Participants’ responses on their perceived workload in completing the AI-assisted group decision making tasks using the NASA-TLX questionnaire, as well as their perceived teamwork quality within the group.” |
| O13 | Perceived frustration | 5-point Likert scale | down | subjective |  | secondary_outcome | worker | self-reported on the modified NASA-TLX questionnaire | p. 11 ✓ “participants in the Dynamic-AI reported the lowest level of self-perceived performance” |
| O14 | Perceived timeliness of teammates' information | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | self-reported agreement on a 5-point Likert scale | p. 7 ✓ “(Timeliness) I’m happy with the timeliness of the information from other team members.” |
| O15 | Satisfaction with devil's advocate | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | self-reported agreement on a 5-point Likert scale | p. 7 ✓ “(Satisfaction): I’m satisfied with the assistance provided by devil’s advocate in completing the tasks.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Static-Majority versus Control on Group's standardized decision accuracy, for full sample | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Static-AI versus Control on Group's standardized decision accuracy, for full sample | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy” |
| E3 | T1 | T3 vs C | O1 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized decision accuracy, for full sample | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy” |
| E4 | T1 | T4 vs C | O1 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized decision accuracy, for full sample | p. 8 ✓ “groups that were assigned to the Dynamic-AI treatment had a significantly higher level of accuracy in solving the decision making tasks” |
| E5 | T1 | T1 vs C | O2 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on correct AI recommendations, for full sample | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (b) standardized reliance on correct AI recommendations” |
| E6 | T1 | T2 vs C | O2 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on correct AI recommendations, for full sample | p. 8 ✓ “groups in the Static-AI treatment appeared to slightly increase their reliance on correct AI recommendations than groups in the Control treatment” |
| E7 | T1 | T3 vs C | O2 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on correct AI recommendations, for full sample | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (b) standardized reliance on correct AI recommendations” |
| E8 | T1 | T4 vs C | O2 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on correct AI recommendations, for full sample | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (b) standardized reliance on correct AI recommendations” |
| E9 | T1 | T1 vs C | O3 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for full sample | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on incorrect AI recommendations.” |
| E10 | T1 | T2 vs C | O3 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for full sample | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on incorrect AI recommendations.” |
| E11 | T1 | T3 vs C | O3 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for full sample | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on incorrect AI recommendations.” |
| E12 | T1 | T4 vs C | O3 | full sample |  | ai_variant |  | Figure 3 | In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for full sample | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on incorrect AI recommendations.” |
| E13 | T1 | T1 vs C | O1 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Static-Majority versus Control on Group's standardized decision accuracy, for in-distribution tasks | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy on all in-distribution tasks” |
| E14 | T1 | T2 vs C | O1 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Static-AI versus Control on Group's standardized decision accuracy, for in-distribution tasks | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy on all in-distribution tasks” |
| E15 | T1 | T3 vs C | O1 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized decision accuracy, for in-distribution tasks | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy on all in-distribution tasks” |
| E16 | T1 | T4 vs C | O1 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized decision accuracy, for in-distribution tasks | p. 9 ✓ “increase in groups’ decision accuracy that is brought about by the interactive devil’s advocate... mainly occurs on in-distribution task instances” |
| E17 | T1 | T1 vs C | O2 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on correct AI recommendations, for in-distribution tasks | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (b) standardized reliance on in-distribution tasks where the AI recommendation is correct” |
| E18 | T1 | T2 vs C | O2 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on correct AI recommendations, for in-distribution tasks | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (b) standardized reliance on in-distribution tasks where the AI recommendation is correct” |
| E19 | T1 | T3 vs C | O2 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on correct AI recommendations, for in-distribution tasks | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (b) standardized reliance on in-distribution tasks where the AI recommendation is correct” |
| E20 | T1 | T4 vs C | O2 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on correct AI recommendations, for in-distribution tasks | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (b) standardized reliance on in-distribution tasks where the AI recommendation is correct” |
| E21 | T1 | T1 vs C | O3 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for in-distribution tasks | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on in-distribution tasks where the AI recommendation is wrong.” |
| E22 | T1 | T2 vs C | O3 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for in-distribution tasks | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on in-distribution tasks where the AI recommendation is wrong.” |
| E23 | T1 | T3 vs C | O3 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for in-distribution tasks | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on in-distribution tasks where the AI recommendation is wrong.” |
| E24 | T1 | T4 vs C | O3 | in-distribution tasks |  | ai_variant |  | Figure 4 | In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for in-distribution tasks | p. 10 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on in-distribution tasks where the AI recommendation is wrong.” |
| E25 | T1 | T1 vs C | O1 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Static-Majority versus Control on Group's standardized decision accuracy, for out-of-distribution tasks | p. 11 ✓ “Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy on all out-of-distribution tasks” |
| E26 | T1 | T2 vs C | O1 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Static-AI versus Control on Group's standardized decision accuracy, for out-of-distribution tasks | p. 11 ✓ “Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy on all out-of-distribution tasks” |
| E27 | T1 | T3 vs C | O1 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized decision accuracy, for out-of-distribution tasks | p. 11 ✓ “Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy on all out-of-distribution tasks” |
| E28 | T1 | T4 vs C | O1 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized decision accuracy, for out-of-distribution tasks | p. 11 ✓ “Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy on all out-of-distribution tasks” |
| E29 | T1 | T1 vs C | O2 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on correct AI recommendations, for out-of-distribution tasks | p. 11 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (b) standardized reliance on out-of-distribution tasks where the AI recommendation is correct” |
| E30 | T1 | T2 vs C | O2 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on correct AI recommendations, for out-of-distribution tasks | p. 9 ✓ “marginal increase in groups’ reliance on correct AI recommendations... observed in the Static-AI treatment compared to the Control treatment mainly comes from the out-of-distribution task instances” |
| E31 | T1 | T3 vs C | O2 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on correct AI recommendations, for out-of-distribution tasks | p. 11 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (b) standardized reliance on out-of-distribution tasks where the AI recommendation is correct” |
| E32 | T1 | T4 vs C | O2 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on correct AI recommendations, for out-of-distribution tasks | p. 11 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (b) standardized reliance on out-of-distribution tasks where the AI recommendation is correct” |
| E33 | T1 | T1 vs C | O3 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for out-of-distribution tasks | p. 11 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on out-of-distribution tasks where the AI recommendation is wrong.” |
| E34 | T1 | T2 vs C | O3 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for out-of-distribution tasks | p. 11 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on out-of-distribution tasks where the AI recommendation is wrong.” |
| E35 | T1 | T3 vs C | O3 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for out-of-distribution tasks | p. 11 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on out-of-distribution tasks where the AI recommendation is wrong.” |
| E36 | T1 | T4 vs C | O3 | out-of-distribution tasks |  | ai_variant |  | Figure 5 | In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for out-of-distribution tasks | p. 11 ✓ “Estimated coefficients from linear regression models for predicting a group’s... (c) standardized reliance on out-of-distribution tasks where the AI recommendation is wrong.” |
| E37 | T1 | T6 vs C3 | O1 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Group's standardized decision accuracy, for full sample | p. 9 ✓ “marginal main effect of the target of objection... when the devil’s advocate was designed to target the AI model’s recommendation... groups exhibited a marginally higher level of decision accuracy” |
| E38 | T1 | T6 vs C3 | O2 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Group's standardized reliance on correct AI recommendations, for full sample | p. 9 ✓ “neither the target of objection nor the interactivity of the devil’s advocate significantly changes groups’ reliance on correct AI recommendations.” |
| E39 | T1 | T6 vs C3 | O3 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Group's standardized reliance on incorrect AI recommendations, for full sample | p. 9 ✓ “we find that neither the target of objection nor the interactivity of the devil’s advocate significantly changes groups’ reliance on correct AI recommendations.” |
| E40 | T1 | T5 vs C2 | O1 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Group's standardized decision accuracy, for full sample | p. 9 ✓ “The interactivity of the devil’s advocate has no significant effect on groups’ standardized accuracy” |
| E41 | T1 | T5 vs C2 | O2 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Group's standardized reliance on correct AI recommendations, for full sample | p. 9 ✓ “neither the target of objection nor the interactivity of the devil’s advocate significantly changes groups’ reliance on correct AI recommendations.” |
| E42 | T1 | T5 vs C2 | O3 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Group's standardized reliance on incorrect AI recommendations, for full sample | p. 9 ✓ “we find that the use of an interactive devil’s advocate marginally reduces groups’ reliance on AI than a non-interactive devil’s advocate” |
| E43 | T1 | T1 vs C | O4 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-Majority versus Control on Perceived performance, for full sample | p. 6 ✓ “Participants’ responses on their perceived workload in completing the AI-assisted group decision making tasks using the NASA-TLX questionnaire” |
| E44 | T1 | T2 vs C | O4 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-AI versus Control on Perceived performance, for full sample | p. 6 ✓ “Participants’ responses on their perceived workload in completing the AI-assisted group decision making tasks using the NASA-TLX questionnaire” |
| E45 | T1 | T3 vs C | O4 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived performance, for full sample | p. 6 ✓ “Participants’ responses on their perceived workload in completing the AI-assisted group decision making tasks using the NASA-TLX questionnaire” |
| E46 | T1 | T4 vs C | O4 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-AI versus Control on Perceived performance, for full sample | p. 11 ✓ “participants in the Dynamic-AI reported the lowest level of self-perceived performance” |
| E47 | T1 | T4 vs T2 | O4 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Dynamic-AI versus Static-AI on Perceived performance, for full sample | p. 9 ✓ “post-hoc pair-wise comparison further reveals that they felt themselves as significantly less successful in completing the group decision-making tasks than participants in the Static-AI treatment” |
| E48 | T1 | T1 vs C | O5 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-Majority versus Control on Perceived precision of teammates' information, for full sample | p. 6 ✓ “perceived teamwork quality within the group. All responses are given on a 5-point Likert scale.” |
| E49 | T1 | T2 vs C | O5 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-AI versus Control on Perceived precision of teammates' information, for full sample | p. 6 ✓ “perceived teamwork quality within the group. All responses are given on a 5-point Likert scale.” |
| E50 | T1 | T3 vs C | O5 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived precision of teammates' information, for full sample | p. 6 ✓ “perceived teamwork quality within the group. All responses are given on a 5-point Likert scale.” |
| E51 | T1 | T4 vs C | O5 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-AI versus Control on Perceived precision of teammates' information, for full sample | p. 9 ✓ “these participants... rated the information provided by their teammates as significantly less precise than participants in the Control” |
| E52 | T1 | T4 vs T1 | O5 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Dynamic-AI versus Static-Majority on Perceived precision of teammates' information, for full sample | p. 9 ✓ “rated the information provided by their teammates as significantly less precise than participants in the Control... or Static-Majority... treatments.” |
| E53 | T1 | T1 vs C | O6 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-Majority versus Control on Perceived usefulness of teammates' information, for full sample | p. 6 ✓ “perceived teamwork quality within the group. All responses are given on a 5-point Likert scale.” |
| E54 | T1 | T2 vs C | O6 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-AI versus Control on Perceived usefulness of teammates' information, for full sample | p. 6 ✓ “perceived teamwork quality within the group. All responses are given on a 5-point Likert scale.” |
| E55 | T1 | T3 vs C | O6 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived usefulness of teammates' information, for full sample | p. 6 ✓ “perceived teamwork quality within the group. All responses are given on a 5-point Likert scale.” |
| E56 | T1 | T4 vs C | O6 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-AI versus Control on Perceived usefulness of teammates' information, for full sample | p. 9 ✓ “Participants in the Dynamic-AI treatment... perceived the information provided by their teammates as significantly less useful than participants in the Control” |
| E57 | T1 | T4 vs T1 | O6 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Dynamic-AI versus Static-Majority on Perceived usefulness of teammates' information, for full sample | p. 10 ✓ “perceived the information provided by their teammates as significantly less useful than participants in the Control... or Static-Majority... treatments.” |
| E58 | T1 | T1 vs C | O10 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-Majority versus Control on Perceived mental demand, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E59 | T1 | T2 vs C | O10 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-AI versus Control on Perceived mental demand, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E60 | T1 | T3 vs C | O10 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived mental demand, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E61 | T1 | T4 vs C | O10 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-AI versus Control on Perceived mental demand, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E62 | T1 | T1 vs C | O11 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-Majority versus Control on Perceived temporal demand, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E63 | T1 | T2 vs C | O11 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-AI versus Control on Perceived temporal demand, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E64 | T1 | T3 vs C | O11 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived temporal demand, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E65 | T1 | T4 vs C | O11 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-AI versus Control on Perceived temporal demand, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E66 | T1 | T1 vs C | O12 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-Majority versus Control on Perceived effort, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E67 | T1 | T2 vs C | O12 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-AI versus Control on Perceived effort, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E68 | T1 | T3 vs C | O12 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived effort, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E69 | T1 | T4 vs C | O12 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-AI versus Control on Perceived effort, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E70 | T1 | T1 vs C | O13 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-Majority versus Control on Perceived frustration, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E71 | T1 | T2 vs C | O13 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-AI versus Control on Perceived frustration, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E72 | T1 | T3 vs C | O13 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived frustration, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E73 | T1 | T4 vs C | O13 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-AI versus Control on Perceived frustration, for full sample | p. 9 ✓ “participants in different treatments reported similar perceptions on all but one aspect, which is their perceived performance on completing the decision making task” |
| E74 | T1 | T1 vs C | O14 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-Majority versus Control on Perceived timeliness of teammates' information, for full sample | p. 9 ✓ “participants in different treatments exhibited significantly different perceptions regarding the precision and usefulness of the information” |
| E75 | T1 | T2 vs C | O14 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Static-AI versus Control on Perceived timeliness of teammates' information, for full sample | p. 9 ✓ “participants in different treatments exhibited significantly different perceptions regarding the precision and usefulness of the information” |
| E76 | T1 | T3 vs C | O14 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived timeliness of teammates' information, for full sample | p. 9 ✓ “participants in different treatments exhibited significantly different perceptions regarding the precision and usefulness of the information” |
| E77 | T1 | T4 vs C | O14 | full sample |  | ai_variant |  | Figure 6 | In Recidivism risk assessment, Dynamic-AI versus Control on Perceived timeliness of teammates' information, for full sample | p. 9 ✓ “participants in different treatments exhibited significantly different perceptions regarding the precision and usefulness of the information” |
| E78 | T1 | T5 vs C2 | O7 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Perceived collaboration with devil's advocate, for full sample | p. 10 ✓ “compared to the non-interactive devil’s advocate, participants were more likely to report themselves as collaborating with the interactive devil’s advocate” |
| E79 | T1 | T5 vs C2 | O8 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Perceived quality of devil's advocate, for full sample | p. 10 ✓ “and they also considered the interactive devil’s advocate as exhibiting higher quality” |
| E80 | T1 | T5 vs C2 | O15 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Satisfaction with devil's advocate, for full sample | p. 10 ✓ “participants’ satisfaction with the devil’s advocate is also not significantly different across treatments.” |
| E81 | T1 | T6 vs C3 | O7 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Perceived collaboration with devil's advocate, for full sample | p. 10 ✓ “whether the devil’s advocate is targeted at challenging the AI model’s recommendation or the group’s initial majority opinion does not appear to affect participants’ perceptions of its collaborative degree” |
| E82 | T1 | T6 vs C3 | O8 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Perceived quality of devil's advocate, for full sample | p. 10 ✓ “whether the devil’s advocate is targeted at challenging the AI model’s recommendation or the group’s initial majority opinion does not appear to affect participants’ perceptions of its collaborative degree or quality.” |
| E83 | T1 | T6 vs C3 | O15 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Satisfaction with devil's advocate, for full sample | p. 10 ✓ “participants’ satisfaction with the devil’s advocate is also not significantly different across treatments.” |
| E84 | T1 | T4 vs C | O9 | full sample |  | ai_variant |  |  | In Recidivism risk assessment, Dynamic-AI versus Control on Discussion length, for full sample | p. 10 ✓ “especially for groups in the Dynamic-AI treatment” |

## b. The exhibits as printed

### Figure 1 (p. 6) — Figure 1: The task interface used in the formal task interface of our experiment, and (A) an example of the chat log reflecting the discussion in the Static-AI treatment, and (B) an example of the chat log reflecting the discussion in the Dynamic-Majority treatment. (A): In the Static-AI treatment, the LLM-powered devil’s advocate (displayed as a red skull) asked three questions to criticize the AI model’s decision recommendation at the beginning of the discussion. (B): In the Dynamic-Majority treatment, the LLM-powered devil’s advocate actively responds to group members’ arguments and challenges the majority opinion within the group.

Interface screenshot and examples of chat logs for different experimental treatments.

### Figure 2 (p. 7) — Figure 2: Our experiment had two phases. Phase 1 focused on participant recruiting, while Phase 2 was the actual experiment. During Phase 2, we introduced the LLM-powered devil’s advocate in the group decision making processes of the formal tasks for participants in all but the Control treatment.

Diagram illustrating the experiment phases and task flow.

### Figure 3 (p. 10) — Figure 3: Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy, (b) standardized reliance on correct AI recommendations, and (c) standardized reliance on incorrect AI recommendations. The error bars indicate the 95% confidence intervals. For standardized accuracy and standardized reliance on correct AI recommendations, an interval above zero is better; for standardized reliance on incorrect AI recommendations, an interval below zero is better.

Coefficient plots from linear regression models on accuracy and reliance.

### Figure 4 (p. 10) — Figure 4: Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy on all in-distribution tasks, (b) standardized reliance on in-distribution tasks where the AI recommendation is correct, and (c) standardized reliance on in-distribution tasks where the AI recommendation is wrong. The error bars indicate the 95% confidence intervals. For standardized accuracy and standardized reliance on correct AI recommendations, an interval above zero is better; for standardized reliance on incorrect AI recommendations, an interval below zero is better.

Coefficient plots from linear regression models on accuracy and reliance for in-distribution tasks.

### Figure 5 (p. 11) — Figure 5: Estimated coefficients from linear regression models for predicting a group’s (a) standardized accuracy on all out-of-distribution tasks, (b) standardized reliance on out-of-distribution tasks where the AI recommendation is correct, and (c) standardized reliance on out-of-distribution tasks where the AI recommendation is wrong. The error bars indicate the 95% confidence intervals. For standardized accuracy and standardized reliance on correct AI recommendations, an interval above zero is better; for standardized reliance on incorrect AI recommendations, an interval below zero is better.

Coefficient plots from linear regression models on accuracy and reliance for out-of-distribution tasks.

### Figure 6 (p. 11) — Figure 6: Participants’ responses on their perceived workload in completing the AI-assisted group decision making tasks using the NASA-TLX questionnaire, as well as their perceived teamwork quality within the group. All responses are given on a 5-point Likert scale. Error bars represent the 95% confidence interval of the mean value.

Bar charts displaying participants' responses on perceived workload and teamwork quality.

### Figure 7 (p. 12) — Figure 7: Participants’ responses on their perception of the LLM-powered devil’s advocate. All responses are given on a 5-point Likert scale. Error bars represent the 95% confidence interval of the mean value.

Bar charts showing participants' perception scores regarding the LLM-powered devil's advocate.

### Numbers stated in the text

- p. 2 ✓ “We create four styles of LLM-powered devil’s advocate based on the OpenAI’s GPT-3.5-turbo model, varying along two design factors—the target of objection for the devil’s advocate, and theinteractivity of the devil’s advocate.” — Number of styles of devil's advocate.
- p. 4 ✓ “In this experiment, participants were assigned to different groups, and together with other members of their group, they were asked to assess how likely different defendants would re-offend within 2 years of their most recent charge.” — Timeframe for outcome assessment.
- p. 4 ✓ “Specifically, we divided the COMPAS dataset into training and test subsets based on an 80:20 split.” — Dataset splitting ratio.
- p. 4 ✓ “If the attribute value of a defendant’s prior non-juvenile crime count is smaller than 10, we considered them as having low prior non-juvenile crime count.” — Threshold for categorizing low crime count.
- p. 4 ✓ “This threshold reflects the 90% percentile of this attribute’s value.” — Percentile corresponding to the prior crime count threshold.
- p. 4 ✓ “Using the resulting dataset, we trained RiskComp, a predictive model based on the RandomForestClassifier algorithm from the sklearn library, configured with a maximum depth of 5 and a random state of 26.” — Parameters for configuring the machine learning model.
- p. 4 ✓ “Indeed, when evaluating the performance of RiskComp on the test dataset, we found that its overall accuracy was 66%.” — Overall accuracy of the AI model on the test set.
- p. 4 ✓ “However, on those cases involving Black defendants with a low count of prior non-juvenile crimes, the accuracy of RiskComp dropped significantly to only 48%.” — Accuracy of the AI model on a specific subgroup.
- p. 4 ✓ “In our experiment, we created a total of 5 treatments by varying whether and how LLM-powered devil’s advocate was introduced to the AI-assisted group decision making processes.” — Number of experimental treatments.
- p. 5 ✓ “We requested the LLM to generate 3 short critiques challenging the correctness of the group’s initial majority prediction.” — Number of critiques requested from the LLM.
- p. 5 ✓ “We required each critique generated by the LLM to be less than 20 words so that the devil’s advocate’s arguments would not be overly lengthy.” — Constraint on the length of each critique.
- p. 5 ✓ “Similarly, for the Static-AI treatment, we used another prompt to inform the LLM about the recidivism prediction made by the AI model RiskComp, and asked it to generate 3 short critiques challenging the correctness of the AI model’s prediction.” — Number of critiques requested from the LLM in a different treatment.
- p. 5 ✓ “To help them better understand the type of tasks they would be asked to do if they decided to enroll in our real experiment, they also needed to complete a set of 9 recidivism risk assessment tasks on their own, among which one task was an attention check question in which participants were instructed to select a pre-specified option.” — Number of assessment tasks in the screening phase.
- p. 6 ✓ “After accepting a Phase 2 task, participants were tasked with completing a total of 17 AI-assisted recidivism risk assessment tasks, including 9 example tasks and 8 formal tasks.” — Total number of assessment tasks and their breakdown.
- p. 6 ✓ “In addition, the defendants’ profiles included in the other 8 example tasks were balanced on the defendant’s racial background (i.e., they involved 4 Black defendants and 4 White defendants).” — Racial balance of the defendants in the example tasks.
- p. 6 ✓ “Across these 8 example tasks, our AI model, RiskComp, had an accuracy of 75%, making wrong predictions on one White defendant and one Black defendant.” — AI model accuracy and error count on the example tasks.
- p. 7 ✓ “Consequently, RiskComp only had an accuracy of 37.5% on this set of defendants, while its accuracy on the other three sets of defendants was 62.5%.” — AI model accuracies on subsets of defendants.
- p. 7 ✓ “To create the eight formal tasks for a group of participants, we then randomly selected two profiles from each of the four sets.” — Number of profiles selected to create the formal tasks.
- p. 7 ✓ “Following that, we presented three statements regarding the perceived teamwork quality during the discussion in the group decision making processes [25], and participants were asked to indicate their agreement with these statements on a 5-point Likert scale from 1 (strongly disagree) to 5 (strongly agree):” — Range of the Likert scale used for teamwork evaluation.
- p. 7 ✓ “Additionally, if the participants were in a treatment that had access to the LLM-powered devil’s advocate, they were further asked to evaluate a few statements regarding their interactions with the devil’s advocate that were adapted from previous research [81, 113], again on a 5-point Likert scale:” — Range of the Likert scale used for evaluating devil's advocate interaction.
- p. 8 ✓ “We provided a base payment of $0.2 USD for Phase 1 and $2.4 USD for Phase 2.” — Participant base compensation for different phases.
- p. 8 ✓ “Additionally, we offered a bonus of $0.25 USD per minute to participants for waiting for other group members in the lobby.” — Participant bonus compensation rate for waiting.
- p. 8 ✓ “Finally, to encourage participants to go through in-depth discussion and deliberation in the formal tasks, we also informed them that they could earn a $0.4 USD bonus on a formal task if their group made a correct final decision on that task.” — Participant bonus for making correct final decisions.
- p. 8 ✓ “In the end, the average hourly wage participants received from our experiment was $9 USD.” — Average participant hourly wage.
- p. 8 ✓ “In our experiment, participants always started the formal tasks in groups of three.” — Starting group size for formal tasks.
- p. 8 ✓ “In total, we collected data from 350 participants who were able to complete all formal tasks in our experiment within a group of at least two members 7.” — Total participant sample size and minimum group size.
- p. 8 ✓ “Among these participants, 55.1% self-identified as male, 41.7% as female, 2.6% as non-binary, and 0.6% preferred not to disclose their gender identity, and the majority of them were between the age of 18 and 24.” — Gender demographic breakdown and age range of the sample.
- p. 8 ✓ “These participants formed 120 groups (Control: 24, Static-AI: 28, Static-Majority: 23, Dynamic-AI: 28, Dynamic-Majority: 17).” — Total number of groups and their distribution across arms.
- p. 8 ✓ “We find that compared to groups in the Control treatment, groups that were assigned to the Dynamic-AI treatment had a significantly higher level of accuracy in solving the decision making tasks (𝛽 = 0.135, SE = 0.068, 95% CI = [0.002, 0.269], 𝑝 = 0.047).” — Effect of the Dynamic-AI treatment on decision accuracy.
- p. 8 ✓ “Here, we notice that groups in the Static-AI treatment appeared to slightly increase their reliance on correct AI recommendations than groups in theControl treatment (𝛽 = 0.200, SE = 0.107, 95% CI = [−0.010, 0.410], 𝑝 = 0.062), suggesting that the non-interactive devil’s advocate that challenges the 7In our experiment, participants always started the formal tasks in groups of three” — Effect of the Static-AI treatment on reliance on correct AI recommendations.
- p. 9 ✓ “With respect to groups’ standardized accuracy, we detect a marginal main effect of the target of objection ( 𝐹 (1, 92) = 3.500, 𝑝 = 0.064, 𝜂2 = 0.029)—when the devil’s advocate was designed to target the AI model’s recommendation (𝑀 = 0.042, 𝑆𝐷 = 0.261) rather than the majority initial opinion within the group ( 𝑀 = −0.036, 𝑆𝐷 = 0.227), groups exhibited a marginally higher level of decision accuracy.” — Main effect of the target of objection on standardized accuracy.
- p. 9 ✓ “However, on those decision making tasks where AI recommendations are wrong, we find that the use of an interactive devil’s advocate marginally reduces groups’ reliance on AI than a non-interactive devil’s advocate (non-interactive: 𝑀 = 0.029, 𝑆𝐷 = 0.252; interactive: 𝑀 = −0.013, 𝑆𝐷 = 0.351; 𝐹 (1, 91) = 3.554, 𝑝 = 0.063, 𝜂2 = 0.038).” — Effect of devil's advocate interactivity on over-reliance when AI is wrong.
- p. 9 ✓ “Overall, we find that the increase in groups’ decision accuracy that is brought about by the interactive devil’s advocate challenging the correctness of the AI model’s recommendation (i.e., the one used in the Dynamic-AI treatment) mainly occurs on in-distribution task instances (Figure 4a,𝛽 = 0.122, SE = 0.067, 95% CI= [−0.009, 0.254], 𝑝 = 0.069).” — Effect of Dynamic-AI treatment on decision accuracy for in-distribution tasks.
- p. 9 ✓ “In addition, the marginal increase in groups’ reliance on correct AI recommendations (i.e., a marginal decrease in under-reliance on AI) observed in the Static-AI treatment compared to the Control treatment mainly comes from the out-of-distribution task instances (Figure 5b, 𝛽 = 0.619, SE = 0.355 95% CI = [−0.077, 1.315], 𝑝 = 0.081).” — Effect of Static-AI treatment on reliance on correct AI for out-of-distribution tasks.
- p. 9 ✓ “In addition, we also find that participants in different treatments exhibited significantly different perceptions regarding the precision and usefulness of the information provided by other members of their group ( 𝐹 (4, 328) = 3.396, 𝑝 = 0.010, 𝜂2 = 0.040 for precision, and 𝐹 (4, 328) = 4.813, 𝑝 < 0.001, 𝜂2 = 0.055 for usefulness).” — Effect of treatment on perceived precision and usefulness of group members' information.
- p. 9 ✓ “Post-hoc analyses suggest that, consistent with the earlier observation that participants in the Dynamic-AI treatment perceived themselves as less successful in completing the group decision making tasks, these participants ( 𝑀 = 3.940, 𝑆𝐷 = 0.896) also rated the information provided by their teammates as significantly less precise than participants in the Control (𝑀 = 4.393, 𝑆𝐷 = 0.781; 𝑝 = 0.010) or Static-Majority (𝑀 = 4.211, 𝑆𝐷 = 0.853; 𝑝 = 0.036) treatments.” — Comparison of perceived precision across Dynamic-AI, Control, and Static-Majority treatments.
- p. 10 ✓ “We find that compared to the non-interactive devil’s advocate, participants were more likely to report themselves as collaborating with the interactive devil’s advocate (𝐹 (1, 268) = 9.757, 𝑝 = 0.002, 𝜂2 = 0.035), and they also considered the interactive devil’s advocate as exhibiting higher quality ( 𝐹 (1, 268) = 11.211, 𝑝 = 0.001, 𝜂2 = 0.040).” — Effect of devil's advocate interactivity on user collaboration perception and perceived quality.
- p. 10 ✓ “We first notice that the inclusion of the devil’s advocate in the AI-assisted group decision making process generally makes group members engage in longer discussions (as measured by the number of words in the chat messages produced by participants), especially for groups in the Dynamic-AI treatment (𝛽 = 198.25, 𝑆𝐸 = 55.31, 95% CI = [89.85, 306.66], 𝑝 < 0.001).” — Effect of Dynamic-AI treatment on the length of group discussions.
- p. 11 ✓ “The inter-rater reliability, assessed using the Cohen’s Kappa score, was 0.75.” — Inter-rater reliability of the qualitative coding process.

## c. The estimates mapped to the estimands

### E1 — In Recidivism risk assessment, Static-Majority versus Control on Group's standardized decision accuracy, for full sample

*No estimate mapped.*

### E2 — In Recidivism risk assessment, Static-AI versus Control on Group's standardized decision accuracy, for full sample

*No estimate mapped.*

### E3 — In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized decision accuracy, for full sample

*No estimate mapped.*

### E4 — In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized decision accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | Linear regression predicting standardized accuracy |  |  |  |  |  |  |  | 0.135 | 0.135 | regression_coefficient | sd_units | 0.068 | [0.002, 0.269] | 0.047 | 0.047 |  |  | p. 8 ✓ “We find that compared to groups in the Control treatment, groups that were assigned to the Dynamic-AI treatment had a significantly higher level of accuracy in solving the decision making tasks (𝛽 = 0.135, SE = 0.068, 95% CI = [0.002, 0.269], 𝑝 = 0.047).” |  |

*Why E4_1 is the main estimate:* Highlighted in the text as the main effect on group decision accuracy for the Dynamic-AI treatment.

### E5 — In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on correct AI recommendations, for full sample

*No estimate mapped.*

### E6 — In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on correct AI recommendations, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | text | Linear regression predicting standardized reliance on correct AI recommendations |  |  |  |  |  |  |  | 0.200 | 0.2 | regression_coefficient | sd_units | 0.107 | [-0.01, 0.41] | 0.062 | 0.062 |  |  | p. 8 ✓ “Here, we notice that groups in the Static-AI treatment appeared to slightly increase their reliance on correct AI recommendations than groups in theControl treatment (𝛽 = 0.200, SE = 0.107, 95% CI = [−0.010, 0.410], 𝑝 = 0.062)” |  |

*Why E6_1 is the main estimate:* Highlighted in the text as the key finding for the Static-AI treatment.

### E7 — In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on correct AI recommendations, for full sample

*No estimate mapped.*

### E8 — In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on correct AI recommendations, for full sample

*No estimate mapped.*

### E9 — In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for full sample

*No estimate mapped.*

### E10 — In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for full sample

*No estimate mapped.*

### E11 — In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for full sample

*No estimate mapped.*

### E12 — In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for full sample

*No estimate mapped.*

### E13 — In Recidivism risk assessment, Static-Majority versus Control on Group's standardized decision accuracy, for in-distribution tasks

*No estimate mapped.*

### E14 — In Recidivism risk assessment, Static-AI versus Control on Group's standardized decision accuracy, for in-distribution tasks

*No estimate mapped.*

### E15 — In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized decision accuracy, for in-distribution tasks

*No estimate mapped.*

### E16 — In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized decision accuracy, for in-distribution tasks

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | text | Linear regression predicting standardized accuracy on in-distribution tasks |  |  |  |  |  |  |  | 0.122 | 0.122 | regression_coefficient | sd_units | 0.067 | [-0.009, 0.254] | 0.069 | 0.069 |  |  | p. 9 ✓ “Overall, we find that the increase in groups’ decision accuracy that is brought about by the interactive devil’s advocate challenging the correctness of the AI model’s recommendation (i.e., the one used in the Dynamic-AI treatment) mainly occurs on in-distribution task instances (Figure 4a,𝛽 = 0.122, SE = 0.067, 95% CI= [−0.009, 0.254], 𝑝 = 0.069).” |  |

*Why E16_1 is the main estimate:* Text states this as the main finding for in-distribution tasks.

### E17 — In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on correct AI recommendations, for in-distribution tasks

*No estimate mapped.*

### E18 — In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on correct AI recommendations, for in-distribution tasks

*No estimate mapped.*

### E19 — In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on correct AI recommendations, for in-distribution tasks

*No estimate mapped.*

### E20 — In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on correct AI recommendations, for in-distribution tasks

*No estimate mapped.*

### E21 — In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for in-distribution tasks

*No estimate mapped.*

### E22 — In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for in-distribution tasks

*No estimate mapped.*

### E23 — In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for in-distribution tasks

*No estimate mapped.*

### E24 — In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for in-distribution tasks

*No estimate mapped.*

### E25 — In Recidivism risk assessment, Static-Majority versus Control on Group's standardized decision accuracy, for out-of-distribution tasks

*No estimate mapped.*

### E26 — In Recidivism risk assessment, Static-AI versus Control on Group's standardized decision accuracy, for out-of-distribution tasks

*No estimate mapped.*

### E27 — In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized decision accuracy, for out-of-distribution tasks

*No estimate mapped.*

### E28 — In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized decision accuracy, for out-of-distribution tasks

*No estimate mapped.*

### E29 — In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on correct AI recommendations, for out-of-distribution tasks

*No estimate mapped.*

### E30 — In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on correct AI recommendations, for out-of-distribution tasks

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | text | Linear regression predicting standardized reliance on correct AI recommendations for out-of-distribution tasks |  |  |  |  |  |  |  | 0.619 | 0.619 | regression_coefficient | sd_units | 0.355 | [-0.077, 1.315] | 0.081 | 0.081 |  |  | p. 9 ✓ “In addition, the marginal increase in groups’ reliance on correct AI recommendations (i.e., a marginal decrease in under-reliance on AI) observed in the Static-AI treatment compared to the Control treatment mainly comes from the out-of-distribution task instances (Figure 5b, 𝛽 = 0.619, SE = 0.355 95% CI = [−0.077, 1.315], 𝑝 = 0.081).” |  |

*Why E30_1 is the main estimate:* Text singles this out as the primary source of the increased reliance observed in the Static-AI treatment.

### E31 — In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on correct AI recommendations, for out-of-distribution tasks

*No estimate mapped.*

### E32 — In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on correct AI recommendations, for out-of-distribution tasks

*No estimate mapped.*

### E33 — In Recidivism risk assessment, Static-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for out-of-distribution tasks

*No estimate mapped.*

### E34 — In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for out-of-distribution tasks

*No estimate mapped.*

### E35 — In Recidivism risk assessment, Dynamic-Majority versus Control on Group's standardized reliance on incorrect AI recommendations, for out-of-distribution tasks

*No estimate mapped.*

### E36 — In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized reliance on incorrect AI recommendations, for out-of-distribution tasks

*No estimate mapped.*

### E37 — In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Group's standardized decision accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | text | Two-way ANOVA main effect comparison |  | -0.036 | 0.227 |  | 0.042 | 0.261 |  |  |  |  |  |  |  | 0.064 | 0.064 | F(1, 92) = 3.500 |  | p. 9 ✓ “With respect to groups’ standardized accuracy, we detect a marginal main effect of the target of objection ( 𝐹 (1, 92) = 3.500, 𝑝 = 0.064, 𝜂2 = 0.029)—when the devil’s advocate was designed to target the AI model’s recommendation (𝑀 = 0.042, 𝑆𝐷 = 0.261) rather than the majority initial opinion within the group ( 𝑀 = −0.036, 𝑆𝐷 = 0.227), groups exhibited a marginally higher level of decision accuracy.” |  |

*Why E37_1 is the main estimate:* Text features this as the main effect of target of objection on standardized accuracy.

### E38 — In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Group's standardized reliance on correct AI recommendations, for full sample

*No estimate mapped.*

### E39 — In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Group's standardized reliance on incorrect AI recommendations, for full sample

*No estimate mapped.*

### E40 — In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Group's standardized decision accuracy, for full sample

*No estimate mapped.*

### E41 — In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Group's standardized reliance on correct AI recommendations, for full sample

*No estimate mapped.*

### E42 — In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Group's standardized reliance on incorrect AI recommendations, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | text | Two-way ANOVA marginal main effect |  | 0.029 | 0.252 |  | -0.013 | 0.351 |  |  |  |  |  |  |  | 0.063 | 0.063 | F(1, 91) = 3.554 |  | p. 9 ✓ “However, on those decision making tasks where AI recommendations are wrong, we find that the use of an interactive devil’s advocate marginally reduces groups’ reliance on AI than a non-interactive devil’s advocate (non-interactive: 𝑀 = 0.029, 𝑆𝐷 = 0.252; interactive: 𝑀 = −0.013, 𝑆𝐷 = 0.351; 𝐹 (1, 91) = 3.554, 𝑝 = 0.063, 𝜂2 = 0.038).” |  |

*Why E42_1 is the main estimate:* Text provides this as the main finding for the effect of interactivity on reliance when AI is wrong.

### E43 — In Recidivism risk assessment, Static-Majority versus Control on Perceived performance, for full sample

*No estimate mapped.*

### E44 — In Recidivism risk assessment, Static-AI versus Control on Perceived performance, for full sample

*No estimate mapped.*

### E45 — In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived performance, for full sample

*No estimate mapped.*

### E46 — In Recidivism risk assessment, Dynamic-AI versus Control on Perceived performance, for full sample

*No estimate mapped.*

### E47 — In Recidivism risk assessment, Dynamic-AI versus Static-AI on Perceived performance, for full sample

*No estimate mapped.*

### E48 — In Recidivism risk assessment, Static-Majority versus Control on Perceived precision of teammates' information, for full sample

*No estimate mapped.*

### E49 — In Recidivism risk assessment, Static-AI versus Control on Perceived precision of teammates' information, for full sample

*No estimate mapped.*

### E50 — In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived precision of teammates' information, for full sample

*No estimate mapped.*

### E51 — In Recidivism risk assessment, Dynamic-AI versus Control on Perceived precision of teammates' information, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | text | Post-hoc pairwise comparison following ANOVA |  | 4.393 | 0.781 |  | 3.94 | 0.896 |  |  |  |  |  |  |  | 0.01 | 0.010 |  |  | p. 9 ✓ “Post-hoc analyses suggest that, consistent with the earlier observation that participants in the Dynamic-AI treatment perceived themselves as less successful in completing the group decision making tasks, these participants ( 𝑀 = 3.940, 𝑆𝐷 = 0.896) also rated the information provided by their teammates as significantly less precise than participants in the Control (𝑀 = 4.393, 𝑆𝐷 = 0.781; 𝑝 = 0.010) or Static-Majority (𝑀 = 4.211, 𝑆𝐷 = 0.853; 𝑝 = 0.036) treatments.” |  |

*Why E51_1 is the main estimate:* Reported in the text as the primary post-hoc difference between treatments in perceived precision.

### E52 — In Recidivism risk assessment, Dynamic-AI versus Static-Majority on Perceived precision of teammates' information, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | text | Post-hoc pairwise comparison following ANOVA |  | 4.211 | 0.853 |  | 3.94 | 0.896 |  |  |  |  |  |  |  | 0.036 | 0.036 |  |  | p. 9 ✓ “Post-hoc analyses suggest that, consistent with the earlier observation that participants in the Dynamic-AI treatment perceived themselves as less successful in completing the group decision making tasks, these participants ( 𝑀 = 3.940, 𝑆𝐷 = 0.896) also rated the information provided by their teammates as significantly less precise than participants in the Control (𝑀 = 4.393, 𝑆𝐷 = 0.781; 𝑝 = 0.010) or Static-Majority (𝑀 = 4.211, 𝑆𝐷 = 0.853; 𝑝 = 0.036) treatments.” |  |

*Why E52_1 is the main estimate:* Reported in the text as the primary post-hoc difference between treatments in perceived precision.

### E53 — In Recidivism risk assessment, Static-Majority versus Control on Perceived usefulness of teammates' information, for full sample

*No estimate mapped.*

### E54 — In Recidivism risk assessment, Static-AI versus Control on Perceived usefulness of teammates' information, for full sample

*No estimate mapped.*

### E55 — In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived usefulness of teammates' information, for full sample

*No estimate mapped.*

### E56 — In Recidivism risk assessment, Dynamic-AI versus Control on Perceived usefulness of teammates' information, for full sample

*No estimate mapped.*

### E57 — In Recidivism risk assessment, Dynamic-AI versus Static-Majority on Perceived usefulness of teammates' information, for full sample

*No estimate mapped.*

### E58 — In Recidivism risk assessment, Static-Majority versus Control on Perceived mental demand, for full sample

*No estimate mapped.*

### E59 — In Recidivism risk assessment, Static-AI versus Control on Perceived mental demand, for full sample

*No estimate mapped.*

### E60 — In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived mental demand, for full sample

*No estimate mapped.*

### E61 — In Recidivism risk assessment, Dynamic-AI versus Control on Perceived mental demand, for full sample

*No estimate mapped.*

### E62 — In Recidivism risk assessment, Static-Majority versus Control on Perceived temporal demand, for full sample

*No estimate mapped.*

### E63 — In Recidivism risk assessment, Static-AI versus Control on Perceived temporal demand, for full sample

*No estimate mapped.*

### E64 — In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived temporal demand, for full sample

*No estimate mapped.*

### E65 — In Recidivism risk assessment, Dynamic-AI versus Control on Perceived temporal demand, for full sample

*No estimate mapped.*

### E66 — In Recidivism risk assessment, Static-Majority versus Control on Perceived effort, for full sample

*No estimate mapped.*

### E67 — In Recidivism risk assessment, Static-AI versus Control on Perceived effort, for full sample

*No estimate mapped.*

### E68 — In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived effort, for full sample

*No estimate mapped.*

### E69 — In Recidivism risk assessment, Dynamic-AI versus Control on Perceived effort, for full sample

*No estimate mapped.*

### E70 — In Recidivism risk assessment, Static-Majority versus Control on Perceived frustration, for full sample

*No estimate mapped.*

### E71 — In Recidivism risk assessment, Static-AI versus Control on Perceived frustration, for full sample

*No estimate mapped.*

### E72 — In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived frustration, for full sample

*No estimate mapped.*

### E73 — In Recidivism risk assessment, Dynamic-AI versus Control on Perceived frustration, for full sample

*No estimate mapped.*

### E74 — In Recidivism risk assessment, Static-Majority versus Control on Perceived timeliness of teammates' information, for full sample

*No estimate mapped.*

### E75 — In Recidivism risk assessment, Static-AI versus Control on Perceived timeliness of teammates' information, for full sample

*No estimate mapped.*

### E76 — In Recidivism risk assessment, Dynamic-Majority versus Control on Perceived timeliness of teammates' information, for full sample

*No estimate mapped.*

### E77 — In Recidivism risk assessment, Dynamic-AI versus Control on Perceived timeliness of teammates' information, for full sample

*No estimate mapped.*

### E78 — In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Perceived collaboration with devil's advocate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E78_1 | main | text | Two-way ANOVA main effect |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.002 | 0.002 | F(1, 268) = 9.757 |  | p. 10 ✓ “We find that compared to the non-interactive devil’s advocate, participants were more likely to report themselves as collaborating with the interactive devil’s advocate (𝐹 (1, 268) = 9.757, 𝑝 = 0.002, 𝜂2 = 0.035), and they also considered the interactive devil’s advocate as exhibiting higher quality ( 𝐹 (1, 268) = 11.211, 𝑝 = 0.001, 𝜂2 = 0.040).” |  |

*Why E78_1 is the main estimate:* Text states this as the main finding regarding perceived collaboration with the devil's advocate.

### E79 — In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Perceived quality of devil's advocate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E79_1 | main | text | Two-way ANOVA main effect |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | 0.001 | F(1, 268) = 11.211 |  | p. 10 ✓ “We find that compared to the non-interactive devil’s advocate, participants were more likely to report themselves as collaborating with the interactive devil’s advocate (𝐹 (1, 268) = 9.757, 𝑝 = 0.002, 𝜂2 = 0.035), and they also considered the interactive devil’s advocate as exhibiting higher quality ( 𝐹 (1, 268) = 11.211, 𝑝 = 0.001, 𝜂2 = 0.040).” |  |

*Why E79_1 is the main estimate:* Text states this as the main finding regarding perceived quality of the devil's advocate.

### E80 — In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Satisfaction with devil's advocate, for full sample

*No estimate mapped.*

### E81 — In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Perceived collaboration with devil's advocate, for full sample

*No estimate mapped.*

### E82 — In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Perceived quality of devil's advocate, for full sample

*No estimate mapped.*

### E83 — In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Satisfaction with devil's advocate, for full sample

*No estimate mapped.*

### E84 — In Recidivism risk assessment, Dynamic-AI versus Control on Discussion length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E84_1 | main | text | Regression model predicting discussion length |  |  |  |  |  |  |  | 198.25 | 198.25 | regression_coefficient | words | 55.31 | [89.85, 306.66] | 0.001 | < 0.001 |  |  | p. 10 ✓ “We first notice that the inclusion of the devil’s advocate in the AI-assisted group decision making process generally makes group members engage in longer discussions (as measured by the number of words in the chat messages produced by participants), especially for groups in the Dynamic-AI treatment (𝛽 = 198.25, 𝑆𝐸 = 55.31, 95% CI = [89.85, 306.66], 𝑝 < 0.001).” |  |

*Why E84_1 is the main estimate:* Text presents this regression result to demonstrate the effect on discussion length.

### Estimands without a number

- E1: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E2: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E3: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E5: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E7: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E8: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E9: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E10: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E11: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E12: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E13: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E14: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E15: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E17: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E18: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E19: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E20: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E21: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E22: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E23: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E24: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E25: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E26: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E27: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E28: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E29: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E31: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E32: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E33: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E34: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E35: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E36: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E43: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E44: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E45: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E46: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E48: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E49: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E50: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E53: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E54: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E55: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E58: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E59: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E60: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E61: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E62: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E63: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E64: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E65: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E66: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E67: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E68: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E69: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E70: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E71: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E72: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E73: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E74: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E75: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E76: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E77: The figure contains bar charts/plots but prints no numerical values for this estimate.
- E47: The text prints the estimates for this comparison, but they are missing from the transcription (Pass b).
- E56: The text prints the estimates for this comparison, but they are missing from the transcription (Pass b).
- E57: The text prints the estimates for this comparison, but they are missing from the transcription (Pass b).
- E38: The paper discusses these pooled or subgroup effects in the text without providing specific numbers.
- E39: The paper discusses these pooled or subgroup effects in the text without providing specific numbers.
- E40: The paper discusses these pooled or subgroup effects in the text without providing specific numbers.
- E41: The paper discusses these pooled or subgroup effects in the text without providing specific numbers.
- E80: The paper discusses these pooled or subgroup effects in the text without providing specific numbers.
- E81: The paper discusses these pooled or subgroup effects in the text without providing specific numbers.
- E82: The paper discusses these pooled or subgroup effects in the text without providing specific numbers.
- E83: The paper discusses these pooled or subgroup effects in the text without providing specific numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 6 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "team" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 350 (p. 8 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 8 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "Participants completed tasks in groups of three (or sometimes two due to dropouts). The main analysis focuses on group-level metrics." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Recidivism risk assessment" |
| task_label | "evaluating_classifying" (p. 4 ✓) |
| soc_major_group | "23" (p. 5 ✓) |
| task_structure | "closed" (p. 8 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "The underlying dataset includes biases for out-of-distribution performance. The AI model provided is 'RiskComp'." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "participants who were able to complete all formal tasks in our experiment within a group" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 24 (p. 8 ✓) |
| arm_description | "Did not interact with an LLM-powered devil's advocate; discussed the AI recommendation by themselves." (p. 4 ✓) |
| arm_notes | "All groups received 'RiskComp' AI predictions." |
| ai_model | "RiskComp" (p. 4 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Static-Majority" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "participants who were able to complete all formal tasks in our experiment within a group" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 23 (p. 8 ✓) |
| arm_description | "Non-interactive LLM-powered devil's advocate generated 3 short critiques challenging the group's initial majority prediction at the beginning of the discussion." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5-turbo" (p. 5 ✓) |
| ai_role | "ai_as_counterpart" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Static-AI" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "participants who were able to complete all formal tasks in our experiment within a group" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 28 (p. 8 ✓) |
| arm_description | "Non-interactive LLM-powered devil's advocate generated 3 short critiques challenging the correctness of the AI model's prediction at the beginning of the discussion." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5-turbo" (p. 5 ✓) |
| ai_role | "ai_as_counterpart" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Dynamic-Majority" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "participants who were able to complete all formal tasks in our experiment within a group" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 17 (p. 8 ✓) |
| arm_description | "Interactive LLM-powered devil's advocate actively participated in the group discussion and provided critique questions and comments challenging the majority opinion." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5-turbo" (p. 5 ✓) |
| ai_role | "ai_as_counterpart" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Dynamic-AI" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "participants who were able to complete all formal tasks in our experiment within a group" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 28 (p. 8 ✓) |
| arm_description | "Interactive LLM-powered devil's advocate actively participated in the group discussion and provided critique questions and comments challenging the AI model's recommendation." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5-turbo" (p. 5 ✓) |
| ai_role | "ai_as_counterpart" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Pooled Static" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "participants who were able to complete all formal tasks in our experiment within a group" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Pooled over Static-Majority and Static-AI treatments." (p. 5 ✓) |
| arm_notes | "Pooled condition for comparison of ANOVA interaction effects." |
| ai_model | "GPT-3.5-turbo" (p. 5 ✓) |
| ai_role | "ai_as_counterpart" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Pooled Dynamic" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "participants who were able to complete all formal tasks in our experiment within a group" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Pooled over Dynamic-Majority and Dynamic-AI treatments." (p. 5 ✓) |
| arm_notes | "Pooled condition for comparison of ANOVA interaction effects." |
| ai_model | "GPT-3.5-turbo" (p. 5 ✓) |
| ai_role | "ai_as_counterpart" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Pooled Target Majority" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "participants who were able to complete all formal tasks in our experiment within a group" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Pooled over Static-Majority and Dynamic-Majority treatments." (p. 4 ✓) |
| arm_notes | "Pooled condition for comparison of ANOVA interaction effects." |
| ai_model | "GPT-3.5-turbo" (p. 5 ✓) |
| ai_role | "ai_as_counterpart" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Pooled Target AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "participants who were able to complete all formal tasks in our experiment within a group" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 5 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Pooled over Static-AI and Dynamic-AI treatments." (p. 4 ✓) |
| arm_notes | "Pooled condition for comparison of ANOVA interaction effects." |
| ai_model | "GPT-3.5-turbo" (p. 5 ✓) |
| ai_role | "ai_as_counterpart" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

1 task(s), 9 arm(s), 22 result row(s) (11 reference-arm rows, 22 marked main). Quotes found: 168/168.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Group's standardized decision accuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T4 | C | Group's standardized decision accuracy | full sample |  | main | ✓ |  |  |  | 0.135 | 0.068 | 0.047 | text |
| T1 | C |  | Group's standardized reliance on correct AI recommendations | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | Group's standardized reliance on correct AI recommendations | full sample |  | main | ✓ |  |  |  | 0.200 | 0.107 | 0.062 | text |
| T1 | C |  | Group's standardized decision accuracy | in-distribution tasks |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T4 | C | Group's standardized decision accuracy | in-distribution tasks |  | main | ✓ |  |  |  | 0.122 | 0.067 | 0.069 | text |
| T1 | C |  | Group's standardized reliance on correct AI recommendations | out-of-distribution tasks |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | Group's standardized reliance on correct AI recommendations | out-of-distribution tasks |  | main | ✓ |  |  |  | 0.619 | 0.355 | 0.081 | text |
| T1 | C3 |  | Group's standardized decision accuracy | full sample |  | reference | ✓ |  | -0.036 | 0.227 |  |  |  | text |
| T1 | T6 | C3 | Group's standardized decision accuracy | full sample |  | main | ✓ |  | 0.042 | 0.261 |  |  | 0.064 | text |
| T1 | C2 |  | Group's standardized reliance on incorrect AI recommendations | full sample |  | reference | ✓ |  | 0.029 | 0.252 |  |  |  | text |
| T1 | T5 | C2 | Group's standardized reliance on incorrect AI recommendations | full sample |  | main | ✓ |  | -0.013 | 0.351 |  |  | 0.063 | text |
| T1 | C |  | Perceived precision of teammates' information | full sample |  | reference | ✓ |  | 4.393 | 0.781 |  |  |  | text |
| T1 | T4 | C | Perceived precision of teammates' information | full sample |  | main | ✓ |  | 3.94 | 0.896 |  |  | 0.01 | text |
| T1 | T1 |  | Perceived precision of teammates' information | full sample |  | reference | ✓ |  | 4.211 | 0.853 |  |  |  | text |
| T1 | T4 | T1 | Perceived precision of teammates' information | full sample |  | main | ✓ |  | 3.94 | 0.896 |  |  | 0.036 | text |
| T1 | C2 |  | Perceived collaboration with devil's advocate | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T5 | C2 | Perceived collaboration with devil's advocate | full sample |  | main | ✓ |  |  |  |  |  | 0.002 | text |
| T1 | C2 |  | Perceived quality of devil's advocate | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T5 | C2 | Perceived quality of devil's advocate | full sample |  | main | ✓ |  |  |  |  |  | 0.001 | text |
| T1 | C |  | Discussion length | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T4 | C | Discussion length | full sample |  | main | ✓ |  |  |  | 198.25 | 55.31 | < 0.001 | text |

### Checks: 0 failing, 217 warnings

- **warn** `tasks[0].arms` several_baselines: 3 reference arms and rows compared with a non-reference arm: ['T1']
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O2
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 9 of 9; outcomes 15 of 15
- estimands: 84 in both runs, 0 only here, 0 only in r2
- estimates: 11 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 64/72
- design cells over 0 runs and the primary: 83 agree, 7 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also productivity (1)
- `tasks[0].task_label`: 'evaluating_classifying' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[0].arms[3].is_agentic`: False by 2 of 3 readings; also True (1)
- `tasks[0].arms[4].is_agentic`: False by 2 of 3 readings; also True (1)
- `tasks[0].arms[6].is_agentic`: False by 2 of 3 readings; also True (1)
- `tasks[0].arms[7].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[0].arms[8].is_agentic`: False by 2 of 3 readings; also None (1)
