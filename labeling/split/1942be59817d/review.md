# Split extraction, a trial — Generative AI Enhances Team Performance and Reduces Need for Traditional Teams (1942be59817d)

Four passes run 2026-11-02 06:59 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 193,747 input and 138,897 output tokens, about $2.05. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Two professional tasks | Participants completed a content generating task (in-depth articles on career development) and a strategy development task (digital transformation strategy for a retail chain). | 122 teams of 3-5 members (435 participants) and 139 individual participants | p. 9 ✓ “The experiment encompassed two tasks: a content generating tasks that required participants to create a series of in-depth articles on college students’ job hunting and career development, and a strategy development task that had participants develop of a digital transformation strategy for a traditional retail chain.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-Only Team | Operated without AI assistance to collaboratively complete the tasks. | Teams of 3 to 5 members | 142 | p. 26 ✓ “the human-only team condition (142 participants)” | p. 9 ✓ “the human-only team condition, where teams operated without AI assistance” |
| T1 | T1 |  |  | Single-AI Team | Provided with only a single ChatGPT 4.0 touchpoint for the entire team. | Teams of 3 to 5 members | 150 | p. 26 ✓ “the single-AI team condition (150 participants, with only a single ChatGPT 4.0 touchpoint)” | p. 9 ✓ “the single-AI team condition, where the team was provided with only a single ChatGPT4.0 touchpoint” |
| T2 | T1 |  |  | Multiple-AI Team | Provided with as many ChatGPT 4.0 touchpoints as there were team members. | Teams of 3 to 5 members | 143 | p. 26 ✓ “the multiple-AI team condition (143 participants, with as many ChatGPT 4.0 touchpoints as team members)” | p. 9 ✓ “the multiple-AI team condition, where the team was provided with as many ChatGPT4.0 touchpoints as there were team members” |
| T3 | T1 |  |  | AI Team (Single & Multiple) | Provided with at least one ChatGPT 4.0 touchpoint (pooled condition). | Teams of 3 to 5 members | 293 | p. 11 ✓ “AI team (Single & Multiple) conditions” | p. 12 ✓ “Teams equipped with AI assistance, either as a single AI or multiple AIs, consistently outperformed teams without AI assistance.” |
| T4 | T1 |  |  | Individual-AI Pair | Individual participants working with a single ChatGPT 4.0 touchpoint. | Individual participants | 139 | p. 11 ✓ “We enlisted a diverse cohort of 139 participants to our behavior lab. ... Each participant then individually worked with ChatGPT4.0 to complete the two tasks.” | p. 11 ✓ “In this phase, individuals paired with AI undertook the same tasks as those performed by teams, adhering to identical evaluation standards.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_overall | Overall quality | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by six independent human judges blind to conditions. | p. 10 ✓ “Each task output was evaluated based on three dimensions: overall quality, novelty, and usefulness (Amabile, 1983), rated on a scale from one to ten” |
| o_novelty | Novelty | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by six independent human judges blind to conditions. | p. 10 ✓ “Each task output was evaluated based on three dimensions: overall quality, novelty, and usefulness (Amabile, 1983), rated on a scale from one to ten” |
| o_usefulness | Usefulness | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by six independent human judges blind to conditions. | p. 10 ✓ “Each task output was evaluated based on three dimensions: overall quality, novelty, and usefulness (Amabile, 1983), rated on a scale from one to ten” |
| o_time | Task completion time | time units | down | performance | duration | productivity_time | worker | Time taken by the team or individual to complete the task. | p. 17 ✓ “In addition to task performance, we also examined task efficiency across different conditions, with task completion time serving as the dependent variable.” |
| o_coord | Team Coordination | scale | up | subjective |  | secondary_outcome | worker | Post-experiment questionnaire to capture participants' perceptions. | p. 10 ✓ “After completing the initial tasks, participants filled out a post-experiment questionnaire to capture their perceptions towards team processes, including team coordination” |
| o_potency | Team Potency | scale | up | subjective |  | secondary_outcome | worker | Post-experiment questionnaire to capture participants' perceptions. | p. 10 ✓ “After completing the initial tasks, participants filled out a post-experiment questionnaire to capture their perceptions towards team processes, including team coordination, potency” |
| o_elab | Team Information Elaboration | scale | up | subjective |  | secondary_outcome | worker | Post-experiment questionnaire to capture participants' perceptions. | p. 10 ✓ “capture their perceptions towards team processes, including team coordination, potency, information elaboration and satisfaction” |
| o_sat | Team Satisfaction | scale | up | subjective |  | secondary_outcome | worker | Post-experiment questionnaire to capture participants' perceptions. | p. 10 ✓ “capture their perceptions towards team processes, including team coordination, potency, information elaboration and satisfaction” |
| o_overall_disp | Relative distribution of Overall quality | relative density | neutral | performance | dispersion | performance_dispersion | output | Relative probability density functions calculated for task performance scores across quantiles. | p. 14 ✓ “Figure 5 displays the relative probability density functions for the task performance of single-AI teams versus multiple-AI teams.” |
| o_novelty_disp | Relative distribution of Novelty | relative density | neutral | performance | dispersion | performance_dispersion | output | Relative probability density functions calculated for task performance scores across quantiles. | p. 14 ✓ “Figure 5 displays the relative probability density functions for the task performance of single-AI teams versus multiple-AI teams.” |
| o_usefulness_disp | Relative distribution of Usefulness | relative density | neutral | performance | dispersion | performance_dispersion | output | Relative probability density functions calculated for task performance scores across quantiles. | p. 14 ✓ “Figure 5 displays the relative probability density functions for the task performance of single-AI teams versus multiple-AI teams.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T3 vs C | o_overall | full sample |  | ai_vs_no_ai | itt | Table 1 (p. 37), Figure 3 (p. 28) | In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Overall quality, for full sample. | p. 12 ✓ “Model 2 indicates a significant enhancement in overall quality when AI is utilized (β = 0.417, p < .01), explaining additional 3.7% variance in performance.” |
| e2 | T1 | T3 vs C | o_novelty | full sample |  | ai_vs_no_ai | itt | Table 1 (p. 37), Figure 3 (p. 28) | In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Novelty, for full sample. | p. 12 ✓ “Models 3 and 5 reveal that AI positively influences both the novelty (β = 0.344, p < .05) and usefulness (β = 0.250, p < .10)” |
| e3 | T1 | T3 vs C | o_usefulness | full sample |  | ai_vs_no_ai | itt | Table 1 (p. 37), Figure 3 (p. 28) | In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Usefulness, for full sample. | p. 12 ✓ “Models 3 and 5 reveal that AI positively influences both the novelty (β = 0.344, p < .05) and usefulness (β = 0.250, p < .10)” |
| e4 | T1 | T1 vs C | o_overall | full sample |  | ai_vs_no_ai | itt | Table 2 (p. 38) | In Two professional tasks, Single-AI Team versus Human-Only Team on Overall quality, for full sample. | p. 12 ✓ “Specifically, single-AI team and multiple-AI team conditions demonstrated superior performance in overall quality... compared to 5.591 for the human-only team condition.” |
| e5 | T1 | T1 vs C | o_novelty | full sample |  | ai_vs_no_ai | itt | Table 2 (p. 38) | In Two professional tasks, Single-AI Team versus Human-Only Team on Novelty, for full sample. | p. 12 ✓ “Similarly, in terms of novelty and usefulness, AI-assisted teams exhibited higher mean scores, indicating that the integration of AI into teams enhances their ability to generate innovative and practical solutions.” |
| e6 | T1 | T1 vs C | o_usefulness | full sample |  | ai_vs_no_ai | itt | Table 2 (p. 38) | In Two professional tasks, Single-AI Team versus Human-Only Team on Usefulness, for full sample. | p. 12 ✓ “Similarly, in terms of novelty and usefulness, AI-assisted teams exhibited higher mean scores, indicating that the integration of AI into teams enhances their ability to generate innovative and practical solutions.” |
| e7 | T1 | T2 vs C | o_overall | full sample |  | ai_vs_no_ai | itt | Table 2 (p. 38) | In Two professional tasks, Multiple-AI Team versus Human-Only Team on Overall quality, for full sample. | p. 12 ✓ “Specifically, single-AI team and multiple-AI team conditions demonstrated superior performance in overall quality... compared to 5.591 for the human-only team condition.” |
| e8 | T1 | T2 vs C | o_novelty | full sample |  | ai_vs_no_ai | itt | Table 2 (p. 38) | In Two professional tasks, Multiple-AI Team versus Human-Only Team on Novelty, for full sample. | p. 12 ✓ “Similarly, in terms of novelty and usefulness, AI-assisted teams exhibited higher mean scores, indicating that the integration of AI into teams enhances their ability to generate innovative and practical solutions.” |
| e9 | T1 | T2 vs C | o_usefulness | full sample |  | ai_vs_no_ai | itt | Table 2 (p. 38) | In Two professional tasks, Multiple-AI Team versus Human-Only Team on Usefulness, for full sample. | p. 12 ✓ “Similarly, in terms of novelty and usefulness, AI-assisted teams exhibited higher mean scores, indicating that the integration of AI into teams enhances their ability to generate innovative and practical solutions.” |
| e10 | T1 | T2 vs T1 | o_overall | full sample |  | ai_variant | itt | Table 3 (p. 39), Table 4 (p. 40), Figure 4 (p. 29) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Overall quality, for full sample. | p. 13 ✓ “Specifically, as shown in Table 3 in Appendix B, our analysis reveals that the presence of multiple AIs did not substantially change the overall quality of outcomes (β = -0.020, p > .10)” |
| e11 | T1 | T2 vs T1 | o_novelty | full sample |  | ai_variant | itt | Table 3 (p. 39), Table 4 (p. 40), Figure 4 (p. 29) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Novelty, for full sample. | p. 13 ✓ “and while there was a slight increase in novelty (β = 0.052, p > .10) and a more noticeable improvement in usefulness (β = 0.092, p > .10), these effects did not achieve statistical significance at conventional levels.” |
| e12 | T1 | T2 vs T1 | o_usefulness | full sample |  | ai_variant | itt | Table 3 (p. 39), Table 4 (p. 40), Figure 4 (p. 29) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Usefulness, for full sample. | p. 13 ✓ “and while there was a slight increase in novelty (β = 0.052, p > .10) and a more noticeable improvement in usefulness (β = 0.092, p > .10), these effects did not achieve statistical significance at conventional levels.” |
| e13 | T1 | T2 vs T1 | o_overall | Team IQ |  | interaction | itt | Table 5 (p. 41), Figure 6 (p. 31) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Overall quality, for Team IQ. | p. 15 ✓ “Specifically, as detailed in Table 5 in Appendix B, the interaction between multiple AI units and team IQ had a notable positive impact on Overall (β = 0.279, p < .10) and Usefulness (β = 0.243, p < .10)” |
| e14 | T1 | T2 vs T1 | o_novelty | Team IQ |  | interaction | itt | Table 5 (p. 41), Figure 6 (p. 31) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Novelty, for Team IQ. | p. 15 ✓ “Specifically, as detailed in Table 5 in Appendix B, the interaction between multiple AI units and team IQ had a notable positive impact on Overall (β = 0.279, p < .10) and Usefulness (β = 0.243, p < .10)” |
| e15 | T1 | T2 vs T1 | o_usefulness | Team IQ |  | interaction | itt | Table 5 (p. 41), Figure 6 (p. 31) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Usefulness, for Team IQ. | p. 15 ✓ “Specifically, as detailed in Table 5 in Appendix B, the interaction between multiple AI units and team IQ had a notable positive impact on Overall (β = 0.279, p < .10) and Usefulness (β = 0.243, p < .10)” |
| e16 | T1 | T2 vs T1 | o_overall | Team size |  | interaction | itt | Table 5 (p. 41), Figure 6 (p. 31) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Overall quality, for Team size. | p. 15 ✓ “Likewise, the interaction with team size was significant, enhancing Overall (β = 0.288, p < .05), Novelty (β = 0.235, p < .10), and Usefulness (β = 0.252, p < .10)” |
| e17 | T1 | T2 vs T1 | o_novelty | Team size |  | interaction | itt | Table 5 (p. 41), Figure 6 (p. 31) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Novelty, for Team size. | p. 15 ✓ “Likewise, the interaction with team size was significant, enhancing Overall (β = 0.288, p < .05), Novelty (β = 0.235, p < .10), and Usefulness (β = 0.252, p < .10)” |
| e18 | T1 | T2 vs T1 | o_usefulness | Team size |  | interaction | itt | Table 5 (p. 41), Figure 6 (p. 31) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Usefulness, for Team size. | p. 15 ✓ “Likewise, the interaction with team size was significant, enhancing Overall (β = 0.288, p < .05), Novelty (β = 0.235, p < .10), and Usefulness (β = 0.252, p < .10)” |
| e19 | T1 | T2 vs T1 | o_overall | Team familiarity |  | interaction | itt | Table 5 (p. 41), Figure 6 (p. 31) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Overall quality, for Team familiarity. | p. 15 ✗ “Furthermore, the interaction with team familiarity also yielded positive effects on Overall (β = 0.248, p < .10), Novelty (β = 0.275, p < .10), and Usefulness (β = 0.278, p < .05)” |
| e20 | T1 | T2 vs T1 | o_novelty | Team familiarity |  | interaction | itt | Table 5 (p. 41), Figure 6 (p. 31) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Novelty, for Team familiarity. | p. 15 ✗ “Furthermore, the interaction with team familiarity also yielded positive effects on Overall (β = 0.248, p < .10), Novelty (β = 0.275, p < .10), and Usefulness (β = 0.278, p < .05)” |
| e21 | T1 | T2 vs T1 | o_usefulness | Team familiarity |  | interaction | itt | Table 5 (p. 41), Figure 6 (p. 31) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Usefulness, for Team familiarity. | p. 15 ✗ “Furthermore, the interaction with team familiarity also yielded positive effects on Overall (β = 0.248, p < .10), Novelty (β = 0.275, p < .10), and Usefulness (β = 0.278, p < .05)” |
| e22 | T1 | T4 vs C | o_overall | full sample |  | ai_vs_no_ai | itt | Table 6 (p. 42), Figure 8 (p. 33) | In Two professional tasks, Individual-AI Pair versus Human-Only Team on Overall quality, for full sample. | p. 16 ✓ “Specifically, as detailed in Table 6 in Appendix B, individual-AI pairs showed a notable underperformance across all metrics, with negative impacts on Overall (β = -0.378, p < .05), Novelty (β = -0.410, p < .01), and Usefulness (β = -0.438, p < .01).” |
| e23 | T1 | T4 vs C | o_novelty | full sample |  | ai_vs_no_ai | itt | Table 6 (p. 42), Figure 8 (p. 33) | In Two professional tasks, Individual-AI Pair versus Human-Only Team on Novelty, for full sample. | p. 16 ✓ “Specifically, as detailed in Table 6 in Appendix B, individual-AI pairs showed a notable underperformance across all metrics, with negative impacts on Overall (β = -0.378, p < .05), Novelty (β = -0.410, p < .01), and Usefulness (β = -0.438, p < .01).” |
| e24 | T1 | T4 vs C | o_usefulness | full sample |  | ai_vs_no_ai | itt | Table 6 (p. 42), Figure 8 (p. 33) | In Two professional tasks, Individual-AI Pair versus Human-Only Team on Usefulness, for full sample. | p. 16 ✓ “Specifically, as detailed in Table 6 in Appendix B, individual-AI pairs showed a notable underperformance across all metrics, with negative impacts on Overall (β = -0.378, p < .05), Novelty (β = -0.410, p < .01), and Usefulness (β = -0.438, p < .01).” |
| e25 | T1 | T4 vs T3 | o_overall | full sample |  | other | itt | Table 12 (p. 48) | In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Overall quality, for full sample. | p. 18 ✓ “Employing Coarsened Exact Matching (CEM) with task completion time as a covariate... The results above are similar robust (details shown in Table 11 and Table 12 in Appendix B).” |
| e26 | T1 | T4 vs T3 | o_novelty | full sample |  | other | itt | Table 12 (p. 48) | In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Novelty, for full sample. | p. 18 ✓ “Employing Coarsened Exact Matching (CEM) with task completion time as a covariate... The results above are similar robust (details shown in Table 11 and Table 12 in Appendix B).” |
| e27 | T1 | T4 vs T3 | o_usefulness | full sample |  | other | itt | Table 12 (p. 48) | In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Usefulness, for full sample. | p. 18 ✓ “Employing Coarsened Exact Matching (CEM) with task completion time as a covariate... The results above are similar robust (details shown in Table 11 and Table 12 in Appendix B).” |
| e28 | T1 | T3 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 7 (p. 43), Table 8 (p. 44) | In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Task completion time, for full sample. | p. 17 ✓ “The results indicate no significant difference in task completion time between AI teams and human-only teams (β = 0.037, p > .10).” |
| e29 | T1 | T2 vs T1 | o_time | full sample |  | ai_variant | itt | Table 7 (p. 43) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Task completion time, for full sample. | p. 17 ✓ “Next, we compared the completion time differences between multiple-AI teams and single-AI teams. The results suggest that multiple-AI teams take more time to complete tasks” |
| e30 | T1 | T4 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 7 (p. 43) | In Two professional tasks, Individual-AI Pair versus Human-Only Team on Task completion time, for full sample. | p. 18 ✓ “individual-AI pair condition demonstrated significantly higher efficiency, completing tasks in less time (Model 3, β = -0.659, p < .01” |
| e31 | T1 | T4 vs C | o_overall | Control task completion time |  | ai_vs_no_ai | itt | Table 9 (p. 45), Table 10 (p. 46), Table 11 (p. 47), Figure 8 (p. 33) | In Two professional tasks, Individual-AI Pair versus Human-Only Team on Overall quality, for Control task completion time. | p. 18 ✓ “As shown in Table 9 in Appendix B, individual-AI pairs show no significant impacts on Overall (β = -0.153, p > .10), Novelty (β = -0.173, p > .10), and Usefulness (β = -0.188, p > .10).” |
| e32 | T1 | T4 vs C | o_novelty | Control task completion time |  | ai_vs_no_ai | itt | Table 9 (p. 45), Table 10 (p. 46), Table 11 (p. 47), Figure 8 (p. 33) | In Two professional tasks, Individual-AI Pair versus Human-Only Team on Novelty, for Control task completion time. | p. 18 ✓ “As shown in Table 9 in Appendix B, individual-AI pairs show no significant impacts on Overall (β = -0.153, p > .10), Novelty (β = -0.173, p > .10), and Usefulness (β = -0.188, p > .10).” |
| e33 | T1 | T4 vs C | o_usefulness | Control task completion time |  | ai_vs_no_ai | itt | Table 9 (p. 45), Table 10 (p. 46), Table 11 (p. 47), Figure 8 (p. 33) | In Two professional tasks, Individual-AI Pair versus Human-Only Team on Usefulness, for Control task completion time. | p. 18 ✓ “As shown in Table 9 in Appendix B, individual-AI pairs show no significant impacts on Overall (β = -0.153, p > .10), Novelty (β = -0.173, p > .10), and Usefulness (β = -0.188, p > .10).” |
| e34 | T1 | T3 vs C | o_overall | Control task completion time |  | ai_vs_no_ai | itt | Table 9 (p. 45), Table 10 (p. 46), Figure 8 (p. 33) | In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Overall quality, for Control task completion time. | p. 18 ✓ “While AI teams (single- and multiple-AI conditions) still shows significant positive impacts on Overall (β = 0.422, p < .01), Novelty (β = 0.372, p > .05), and Usefulness (β = 0.251, p < .10).” |
| e35 | T1 | T3 vs C | o_novelty | Control task completion time |  | ai_vs_no_ai | itt | Table 9 (p. 45), Table 10 (p. 46), Figure 8 (p. 33) | In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Novelty, for Control task completion time. | p. 18 ✓ “While AI teams (single- and multiple-AI conditions) still shows significant positive impacts on Overall (β = 0.422, p < .01), Novelty (β = 0.372, p > .05), and Usefulness (β = 0.251, p < .10).” |
| e36 | T1 | T3 vs C | o_usefulness | Control task completion time |  | ai_vs_no_ai | itt | Table 9 (p. 45), Table 10 (p. 46), Figure 8 (p. 33) | In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Usefulness, for Control task completion time. | p. 18 ✓ “While AI teams (single- and multiple-AI conditions) still shows significant positive impacts on Overall (β = 0.422, p < .01), Novelty (β = 0.372, p > .05), and Usefulness (β = 0.251, p < .10).” |
| e37 | T1 | T3 vs C | o_coord | full sample |  | ai_vs_no_ai | itt | Table 16 (p. 52) | In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Team Coordination, for full sample. | p. 20 ✓ “Specifically, AI teams significantly enhanced team potency (β = 0.313, p < .05) and team satisfaction (β = 0.266, p < .10), while their effects on team coordination (β = 0.010, p > .10) and team information elaboration (β = 0.105, p > .10) were not significant.” |
| e38 | T1 | T3 vs C | o_potency | full sample |  | ai_vs_no_ai | itt | Table 16 (p. 52) | In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Team Potency, for full sample. | p. 20 ✓ “Specifically, AI teams significantly enhanced team potency (β = 0.313, p < .05) and team satisfaction (β = 0.266, p < .10), while their effects on team coordination (β = 0.010, p > .10) and team information elaboration (β = 0.105, p > .10) were not significant.” |
| e39 | T1 | T3 vs C | o_elab | full sample |  | ai_vs_no_ai | itt | Table 16 (p. 52) | In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Team Information Elaboration, for full sample. | p. 20 ✓ “Specifically, AI teams significantly enhanced team potency (β = 0.313, p < .05) and team satisfaction (β = 0.266, p < .10), while their effects on team coordination (β = 0.010, p > .10) and team information elaboration (β = 0.105, p > .10) were not significant.” |
| e40 | T1 | T3 vs C | o_sat | full sample |  | ai_vs_no_ai | itt | Table 16 (p. 52) | In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Team Satisfaction, for full sample. | p. 20 ✓ “Specifically, AI teams significantly enhanced team potency (β = 0.313, p < .05) and team satisfaction (β = 0.266, p < .10), while their effects on team coordination (β = 0.010, p > .10) and team information elaboration (β = 0.105, p > .10) were not significant.” |
| e41 | T1 | T2 vs T1 | o_coord | full sample |  | ai_variant | itt | Table 17 (p. 53) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Team Coordination, for full sample. | p. 20 ✓ “We further examined the differences between single and multiple AI teams. According to the results in Table 17 in Appendix B, no significant differences were found in team dynamics.” |
| e42 | T1 | T2 vs T1 | o_potency | full sample |  | ai_variant | itt | Table 17 (p. 53) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Team Potency, for full sample. | p. 20 ✓ “We further examined the differences between single and multiple AI teams. According to the results in Table 17 in Appendix B, no significant differences were found in team dynamics.” |
| e43 | T1 | T2 vs T1 | o_elab | full sample |  | ai_variant | itt | Table 17 (p. 53) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Team Information Elaboration, for full sample. | p. 20 ✓ “We further examined the differences between single and multiple AI teams. According to the results in Table 17 in Appendix B, no significant differences were found in team dynamics.” |
| e44 | T1 | T2 vs T1 | o_sat | full sample |  | ai_variant | itt | Table 17 (p. 53) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Team Satisfaction, for full sample. | p. 20 ✓ “We further examined the differences between single and multiple AI teams. According to the results in Table 17 in Appendix B, no significant differences were found in team dynamics.” |
| e45 | T1 | T2 vs T1 | o_overall_disp | full sample |  | ai_variant | itt | Figure 5 (p. 30) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Relative distribution of Overall quality, for full sample. | p. 14 ✓ “The analysis revealed notable distinctions in the performance distributions between single-AI and multiple-AI teams. Specifically, multiple-AI teams demonstrated more extreme outcomes, suggesting a greater likelihood of either exceptionally high or exceptionally low performance” |
| e46 | T1 | T2 vs T1 | o_novelty_disp | full sample |  | ai_variant | itt | Figure 5 (p. 30) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Relative distribution of Novelty, for full sample. | p. 14 ✓ “The analysis revealed notable distinctions in the performance distributions between single-AI and multiple-AI teams. Specifically, multiple-AI teams demonstrated more extreme outcomes, suggesting a greater likelihood of either exceptionally high or exceptionally low performance” |
| e47 | T1 | T2 vs T1 | o_usefulness_disp | full sample |  | ai_variant | itt | Figure 5 (p. 30) | In Two professional tasks, Multiple-AI Team versus Single-AI Team on Relative distribution of Usefulness, for full sample. | p. 14 ✓ “The analysis revealed notable distinctions in the performance distributions between single-AI and multiple-AI teams. Specifically, multiple-AI teams demonstrated more extreme outcomes, suggesting a greater likelihood of either exceptionally high or exceptionally low performance” |
| e48 | T1 | T4 vs C | o_overall_disp | full sample |  | ai_vs_no_ai | itt | Figure 1 (p. 54) | In Two professional tasks, Individual-AI Pair versus Human-Only Team on Relative distribution of Overall quality, for full sample. | p. 17 ✓ “Figure 1 in Appendix B revealed that individual-AI pairs demonstrated more extreme outcomes than human-only teams, indicating a higher variance in performance.” |
| e49 | T1 | T4 vs C | o_novelty_disp | full sample |  | ai_vs_no_ai | itt | Figure 1 (p. 54) | In Two professional tasks, Individual-AI Pair versus Human-Only Team on Relative distribution of Novelty, for full sample. | p. 17 ✓ “Figure 1 in Appendix B revealed that individual-AI pairs demonstrated more extreme outcomes than human-only teams, indicating a higher variance in performance.” |
| e50 | T1 | T4 vs C | o_usefulness_disp | full sample |  | ai_vs_no_ai | itt | Figure 1 (p. 54) | In Two professional tasks, Individual-AI Pair versus Human-Only Team on Relative distribution of Usefulness, for full sample. | p. 17 ✓ “Figure 1 in Appendix B revealed that individual-AI pairs demonstrated more extreme outcomes than human-only teams, indicating a higher variance in performance.” |
| e51 | T1 | T4 vs T3 | o_overall_disp | full sample |  | other | itt | Figure 2 (p. 55) | In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Relative distribution of Overall quality, for full sample. | p. 17 ✓ “Figure 2 in Appendix B further illustrated that individual-AI pairs exhibited a significantly greater likelihood of exceptionally low performance when compared to AI teams, for both single- and multiple-AI configurations.” |
| e52 | T1 | T4 vs T3 | o_novelty_disp | full sample |  | other | itt | Figure 2 (p. 55) | In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Relative distribution of Novelty, for full sample. | p. 17 ✓ “Figure 2 in Appendix B further illustrated that individual-AI pairs exhibited a significantly greater likelihood of exceptionally low performance when compared to AI teams, for both single- and multiple-AI configurations.” |
| e53 | T1 | T4 vs T3 | o_usefulness_disp | full sample |  | other | itt | Figure 2 (p. 55) | In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Relative distribution of Usefulness, for full sample. | p. 17 ✓ “Figure 2 in Appendix B further illustrated that individual-AI pairs exhibited a significantly greater likelihood of exceptionally low performance when compared to AI teams, for both single- and multiple-AI configurations.” |

## b. The exhibits as printed

### Table 1 (p. 34) — Descriptive Statistics (Experiment I)

Cells found on the page: 50/50 (table_cells).

**Panel Team Characteristics**

**Team Characteristics**
| Variable | Human-Only Team (N=42) Mean (SD) | Single-AI Team (N=41) Mean (SD) | Multiple-AI Team (N=39) Mean (SD) |
|---|---|---|---|
| Team age | 24.646 (3.155) | 25.653 (3.446) | 27.116 (3.764) |
| Team gender | 0.382 (0.303) | 0.306 (0.248) | 0.339 (0.232) |
| Team education | 3.633 (0.689) | 3.728 (0.525) | 3.714 (0.389) |
| Team IQ | 15.808 (1.519) | 15.265 (1.552) | 15.428 (1.549) |
| Team AI use | 0.826 (0.237) | 0.831 (0.207) | 0.779 (0.214) |
| Team size | 3.381 (0.582) | 3.659 (0.728) | 3.667 (0.577) |
| Team familiarity | 0.179 (0.304) | 0.112 (0.200) | 0.103 (0.190) |

**Panel Task Outcomes**

**Task Outcomes**
| Variable | Human-Only Team (N=84) Mean (SD) | Single-AI Team (N=82) Mean (SD) | Multiple-AI Team (N=78) Mean (SD) |
|---|---|---|---|
| Total Overall | 5.591 (1.139) | 5.994 (0.778) | 5.968 (0.910) |
| Novelty | 5.456 (1.146) | 5.770 (0.729) | 5.801 (0.913) |
| Usefulness | 5.661 (1.126) | 5.856 (0.771) | 5.919 (0.910) |
| Task1 Overall | 5.833 (0.978) | 6.008 (0.574) | 6.030 (0.796) |
| Novelty | 5.679 (1.160) | 5.724 (0.667) | 5.932 (0.966) |
| Usefulness | 5.881 (1.095) | 5.850 (0.569) | 5.910 (0.864) |
| Task2 Overall | 5.349 (1.244) | 5.980 (0.947) | 5.906 (1.017) |
| Novelty | 5.234 (1.101) | 5.817 (0.792) | 5.671 (0.849) |
| Usefulness | 5.440 (1.126) | 5.862 (0.939) | 5.927 (0.965) |

*Notes:* Note: Team age represents the average age of team members. Team gender measures the proportion of male members in the team. Team education represents the average education levels of team members. And team members’ education levels are rated on a scale from 1 to 5, representing high school or below, associate degree, bachelor’s degree, master’s degree, and doctoral degree, respectively. Team IQ represents the average IQ level of the team: The IQ levels of team members are derived from 18 IQ test items (Sefcek et al., 2016), scaled from 0 to 18. Team AI use measures the average AI use of the team. AI use is represented by a binary variable, where a value of 1 indicates that generative AI has been used at least once, and a value of 0 signifies that generative AI has never been used. Team size reflects the total number of members in the team. Team familiarity is evaluated by each member rating their familiarity of other members on a scale of 0 (do not know) to 1 (know). Following the measurement approach for valued relations set forth by Sparrowe and colleagues (2001), the familiarity level of the team is calculated by summing all the familiarity ratings among team members and then dividing by the total number of relationships among team members.

### Table 2 (p. 35) — ANOVA Analysis for Experiment I

Cells found on the page: 21/21 (table_cells).

**Panel Team Characteristics**

**Team Characteristics**
| Variable | ANOVA | Human-Only Team VS Single-AI Team | Single-AI Team VS Multiple-AI Team | Human-Only Team VS Multiple-AI Team |
|---|---|---|---|---|
| Team age | 1.007 | -1.463 | 2.469*** |  |
| Team gender | -0.076 | -0.033 | -0.043 |  |
| Team education | 0.095 | 0.014 | 0.081 |  |
| Team IQ | -0.543 | -0.163 | -0.38 |  |
| Team AI use | 0.005 | 0.052 | -0.047 |  |
| Team size | 0.278 | -0.008 | 0.286 |  |
| Team familiarity | -0.0668 | 0.009 | -0.076 |  |

### Table 3 (p. 36) — Descriptive Statistics (Experiment Ⅱ)

Cells found on the page: 44/44 (table_cells).

**Panel Team Characteristics**

**Team Characteristics**
| Variable | Individual-AI Pair (N=139) Mean (SD) | Min | Max |
|---|---|---|---|
| Age | 23.41 (4.541) | 18 | 44 |
| Gender | 0.295 (0.458) | 0 | 1 |
| Education | 3.468 (0.764) | 1 | 5 |
| IQ | 15.91 (1.715) | 12 | 18 |
| AI use | 0.763 (0.427) | 0 | 1 |

**Panel Task Outcomes**

**Task Outcomes**
| Variable | Individual-AI Pair (N=278) Mean (SD) | Min | Max |
|---|---|---|---|
| Total Overall | 5.219 (1.421) | 1.333 | 9 |
| Novelty | 5.056 (1.435) | 1.333 | 9.333 |
| Usefulness | 5.228 (1.466) | 1.333 | 9.167 |
| Task1 Overall | 5.194 (1.397) | 1.333 | 8.5 |
| Novelty | 5.019 (1.429) | 1.333 | 9.333 |
| Usefulness | 5.195 (1.467) | 1.333 | 9.167 |
| Task2 Overall | 5.243 (1.449) | 1.667 | 9 |
| Novelty | 5.092 (1.444) | 1.5 | 8.667 |
| Usefulness | 5.26 (1.469) | 1.667 | 8.667 |

*Notes:* Note: Variables consist with those at team level. Age is recorded in years. Gender is categorized with a binary variable, with males assigned a value of 1. Education is ranged on a scale from 1 to 5, representing high school or below, associate degree, bachelor’s degree, master’s degree, and doctoral degree, respectively. IQ, derived from 18 IQ test items (Sefcek, et al., 2016), were scaled from 0 to 18. AI use is represented by a binary variable, where a value of 1 indicates that generative AI has been used at least once, and a value of 0 signifies that generative AI has never been used.

### Table 1 (p. 37) — Generative AI Integration and Team Performance (Experiment I, including AI team and human-only team conditions)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| AI Team (Single & Multiple) |  | 0.417*** |  | 0.344** |  | 0.250* |
| AI Team (Single & Multiple) (SE) |  | (0.148) |  | (0.150) |  | (0.150) |
| Team age | -0.011 | -0.052 | -0.047 | -0.080 | -0.055 | -0.079 |
| Team age (SE) | (0.073) | (0.073) | (0.069) | (0.070) | (0.069) | (0.071) |
| Team gender | -0.068 | -0.040 | -0.061 | -0.038 | -0.018 | -0.001 |
| Team gender (SE) | (0.069) | (0.067) | (0.068) | (0.067) | (0.069) | (0.068) |
| Team education | -0.043 | -0.040 | -0.004 | -0.002 | -0.040 | -0.038 |
| Team education (SE) | (0.056) | (0.057) | (0.058) | (0.058) | (0.054) | (0.055) |
| Team IQ | 0.092 | 0.111 | 0.098 | 0.114 | 0.054 | 0.065 |
| Team IQ (SE) | (0.074) | (0.073) | (0.074) | (0.075) | (0.079) | (0.079) |
| Team AI use | 0.112 | 0.114 | 0.076 | 0.077 | 0.094 | 0.094 |
| Team AI use (SE) | (0.074) | (0.072) | (0.075) | (0.074) | (0.074) | (0.074) |
| Team size | 0.126** | 0.092 | 0.137** | 0.108* | 0.097 | 0.076 |
| Team size (SE) | (0.063) | (0.061) | (0.063) | (0.061) | (0.060) | (0.059) |
| Team familiarity | -0.024 | 0.003 | -0.055 | -0.032 | -0.065 | -0.049 |
| Team familiarity (SE) | (0.062) | (0.061) | (0.062) | (0.062) | (0.061) | (0.062) |
| Intercept | 5.955*** | 5.682*** | 5.775*** | 5.549*** | 5.880*** | 5.716*** |
| Intercept (SE) | (0.074) | (0.133) | (0.087) | (0.144) | (0.079) | (0.140) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 244 | 244 | 244 | 244 | 244 | 244 |
| BIC | 713.629 | 709.610 | 706.422 | 705.303 | 708.077 | 710.113 |
| Log Pseudolikelihood | -332.077 | -327.319 | -328.474 | -325.166 | -329.301 | -327.571 |
| R2 | 0.050 | 0.087 | 0.051 | 0.076 | 0.035 | 0.049 |

*Notes:* Note: BIC (Bayesian Information Criterion) is a criterion for model selection among a finite set of models; the model with the lowest BIC is preferred. Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 2 (p. 38) — Generative AI Integration and Team Performance (Experiment I, including single-AI team, multiple-AI team and human-only team conditions)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| Single-AI team |  | 0.410** |  | 0.308* |  | 0.198 |
| Single-AI team (SE) |  | (0.161) |  | (0.159) |  | (0.162) |
| Multiple-AI team |  | 0.425** |  | 0.385** |  | 0.311* |
| Multiple-AI team (SE) |  | (0.168) |  | (0.172) |  | (0.172) |
| Team age | -0.011 | -0.053 | -0.047 | -0.087 | -0.055 | -0.090 |
| Team age (SE) | (0.073) | (0.075) | (0.069) | (0.074) | (0.069) | (0.073) |
| Team gender | -0.068 | -0.041 | -0.061 | -0.040 | -0.018 | -0.004 |
| Team gender (SE) | (0.069) | (0.068) | (0.068) | (0.067) | (0.069) | (0.068) |
| Team education | -0.043 | -0.040 | -0.004 | 0.002 | -0.040 | -0.034 |
| Team education (SE) | (0.056) | (0.058) | (0.058) | (0.059) | (0.054) | (0.055) |
| Team IQ | 0.092 | 0.111 | 0.098 | 0.112 | 0.054 | 0.062 |
| Team IQ (SE) | (0.074) | (0.074) | (0.074) | (0.075) | (0.079) | (0.080) |
| Team AI use | 0.112 | 0.114 | 0.076 | 0.080 | 0.094 | 0.099 |
| Team AI use (SE) | (0.074) | (0.074) | (0.075) | (0.075) | (0.074) | (0.075) |
| Team size | 0.126** | 0.092 | 0.137** | 0.110* | 0.097 | 0.078 |
| Team size (SE) | (0.063) | (0.061) | (0.063) | (0.061) | (0.060) | (0.060) |
| Team familiarity | -0.024 | 0.003 | -0.055 | -0.031 | -0.065 | -0.047 |
| Team familiarity (SE) | (0.062) | (0.062) | (0.062) | (0.062) | (0.061) | (0.062) |
| Intercept | 5.955*** | 5.681*** | 5.775*** | 5.548*** | 5.880*** | 5.714*** |
| Intercept (SE) | (0.074) | (0.133) | (0.087) | (0.145) | (0.079) | (0.140) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 244 | 244 | 244 | 244 | 244 | 244 |
| BIC | 713.629 | 715.098 | 706.422 | 710.537 | 708.077 | 715.041 |
| Log Pseudolikelihood | -332.077 | -327.314 | -328.474 | -325.034 | -329.301 | -327.286 |
| R2 | 0.050 | 0.087 | 0.051 | 0.077 | 0.035 | 0.051 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 3 (p. 39) — Generative AI Integration and Team Performance (Experiment I, only AI team)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| Multiple-AI team |  | -0.020 |  | 0.052 |  | 0.092 |
| Multiple-AI team (SE) |  | (0.138) |  | (0.139) |  | (0.144) |
| Team age | -0.036 | -0.033 | -0.083 | -0.089 | -0.093 | -0.104 |
| Team age (SE) | (0.076) | (0.076) | (0.067) | (0.071) | (0.065) | (0.068) |
| Team gender | -0.042 | -0.041 | -0.036 | -0.037 | -0.006 | -0.010 |
| Team gender (SE) | (0.069) | (0.069) | (0.066) | (0.067) | (0.072) | (0.073) |
| Team education | 0.009 | 0.009 | 0.007 | 0.009 | 0.009 | 0.012 |
| Team education (SE) | (0.078) | (0.078) | (0.078) | (0.079) | (0.081) | (0.080) |
| Team IQ | 0.129* | 0.130* | 0.138* | 0.135* | 0.036 | 0.031 |
| Team IQ (SE) | (0.077) | (0.078) | (0.073) | (0.073) | (0.071) | (0.073) |
| Team AI use | 0.009 | 0.007 | -0.022 | -0.018 | -0.043 | -0.036 |
| Team AI use (SE) | (0.069) | (0.071) | (0.069) | (0.070) | (0.071) | (0.073) |
| Team size | 0.083 | 0.082 | 0.121* | 0.123* | 0.056 | 0.060 |
| Team size (SE) | (0.067) | (0.068) | (0.063) | (0.064) | (0.066) | (0.068) |
| Team familiarity | -0.005 | -0.006 | -0.011 | -0.010 | -0.095 | -0.093 |
| Team familiarity (SE) | (0.078) | (0.079) | (0.077) | (0.076) | (0.076) | (0.075) |
| Intercept | 6.021*** | 6.031*** | 5.830*** | 5.805*** | 5.878*** | 5.834*** |
| Intercept (SE) | (0.080) | (0.101) | (0.093) | (0.105) | (0.084) | (0.101) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 160 | 160 | 160 | 160 | 160 | 160 |
| BIC | 437.732 | 442.785 | 425.010 | 429.927 | 437.808 | 442.430 |
| Log Pseudolikelihood | -196.028 | -196.017 | -189.667 | -189.588 | -196.065 | -195.839 |
| R2 | 0.037 | 0.037 | 0.065 | 0.066 | 0.031 | 0.034 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 4 (p. 40) — Generative AI Integration and Team Performance (Experiment I, only AI team, Bayesian linear regression)

Cells found on the page: 60/60 (table_cells).

| Model | Overall Mean | Overall Std. Dev. | Overall [95% Cred. Interval] | Novelty Mean | Novelty Std. Dev. | Novelty [95% Cred. Interval] | Usefulness Mean | Usefulness Std. Dev. | Usefulness [95% Cred. Interval] |
|---|---|---|---|---|---|---|---|---|---|
| Team age | -0.034 | 0.072 | [-0.174, 0.107] | -0.073 | 0.074 | [-0.214, 0.080] | -0.106 | 0.067 | [-0.241, 0.027] |
| Team gender | -0.042 | 0.077 | [-0.188, 0.110] | -0.031 | 0.070 | [-0.163, 0.109] | -0.013 | 0.073 | [-0.158, 0.128] |
| Team education | -0.016 | 0.092 | [-0.191, 0.173] | 0.011 | 0.088 | [-0.159, 0.188] | 0.023 | 0.089 | [-0.153, 0.195] |
| Team IQ | 0.123 | 0.070 | [-0.007, 0.265] | 0.151 | 0.070 | [0.013, 0.297] | 0.052 | 0.062 | [-0.070, 0.177] |
| Team AI use | 0.011 | 0.081 | [-0.142, 0.171] | -0.023 | 0.073 | [-0.166, 0.114] | -0.043 | 0.071 | [-0.184, 0.089] |
| Team size | 0.079 | 0.073 | [-0.062, 0.224] | 0.121 | 0.066 | [-0.008, 0.249] | 0.051 | 0.066 | [-0.079, 0.183] |
| Team familiarity | 0.027 | 0.095 | [-0.175, 0.120] | -0.011 | 0.083 | [-0.168, 0.153] | -0.098 | 0.084 | [-0.261, 0.070] |
| Intercept | 6.043 | 0.103 | [5.842, 6.242] | 5.833 | 0.099 | [5.651, 6.027] | 5.899 | 0.085 | [5.734, 6.071] |
| Multiple-AI | -0.024 | 0.128 | [-0.273, 0.200] | 0.094 | 0.141 | [-0.170, 0.367] | 0.065 | 0.115 | [-0.154, 0.296] |
| Team age | -0.030 | 0.072 | [-0.176, 0.107] | -0.102 | 0.074 | [-0.246, 0.045] | -0.099 | 0.078 | [-0.255, 0.059] |
| Team gender | -0.043 | 0.077 | [-0.202, 0.102] | -0.028 | 0.067 | [-0.157, 0.104] | -0.010 | 0.075 | [-0.156, 0.142] |
| Team education | 0.005 | 0.086 | [-0.159, 0.178] | 0.016 | 0.082 | [-0.147, 0.178] | -0.005 | 0.082 | [-0.169, 0.156] |
| Team IQ | 0.131 | 0.073 | [-0.027, 0.270] | 0.141 | 0.060 | [0.018, 0.256] | 0.020 | 0.065 | [-0.105, 0.142] |
| Team AI use | 0.011 | 0.077 | [-0.141, 0.149] | 0.001 | 0.073 | [-0.143, 0.147] | -0.054 | 0.070 | [-0.193, 0.087] |
| Team size | 0.093 | 0.069 | [-0.053, 0.219] | 0.133 | 0.068 | [-0.001, 0.261] | 0.069 | 0.067 | [-0.061, 0.210] |
| Team familiarity | 0.006 | 0.081 | [-0.156, 0.158] | -0.030 | 0.084 | [-0.200, 0.131] | -0.106 | 0.085 | [-0.270, 0.064] |
| Intercept | 6.028 | 0.120 | [5.789, 6.254] | 5.788 | 0.113 | [5.571, 6.011] | 5.832 | 0.112 | [5.619, 6.066] |
| Bayes factor (inverse) | 1355 |  |  | 1277 |  |  | 1261 |  |  |

*Notes:* Note: N=160. We control the task effect in the regression models. MCMC iterations =12500, Burn-in=2500, MCMC sample size=10000.

### Table 5 (p. 41) — Heterogeneity effects (Experiment I, only AI team)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness | (7) Overall | (8) Novelty | (9) Usefulness |
|---|---|---|---|---|---|---|---|---|---|
| Multiple-AI team*Team IQ | 0.279* | 0.210 | 0.243* |  |  |  |  |  |  |
| Multiple-AI team*Team IQ (SE) | (0.155) | (0.155) | (0.147) |  |  |  |  |  |  |
| Multiple-AI team*Team size |  |  |  | 0.288** | 0.235* | 0.252* |  |  |  |
| Multiple-AI team*Team size (SE) |  |  |  | (0.138) | (0.139) | (0.142) |  |  |  |
| Multiple-AI team*Team familiarity |  |  |  |  |  |  | 0.248* | 0.275* | 0.278** |
| Multiple-AI team*Team familiarity (SE) |  |  |  |  |  |  | (0.145) | (0.140) | (0.139) |
| Multiple-AI team | 0.015 | 0.078 | 0.122 | -0.064 | 0.017 | 0.054 | 0.020 | 0.096 | 0.136 |
| Multiple-AI team (SE) | (0.134) | (0.137) | (0.141) | (0.138) | (0.140) | (0.144) | (0.138) | (0.141) | (0.144) |
| Team age | -0.030 | -0.087 | -0.102 | -0.027 | -0.084 | -0.099 | -0.057 | -0.115 | -0.131* |
| Team age (SE) | (0.076) | (0.071) | (0.067) | (0.075) | (0.071) | (0.067) | (0.082) | (0.077) | (0.072) |
| Team gender | -0.041 | -0.037 | -0.010 | -0.039 | -0.036 | -0.008 | -0.048 | -0.045 | -0.017 |
| Team gender (SE) | (0.072) | (0.068) | (0.074) | (0.070) | (0.067) | (0.073) | (0.068) | (0.065) | (0.071) |
| Team education | 0.021 | 0.019 | 0.023 | 0.056 | 0.048 | 0.054 | 0.013 | 0.014 | 0.017 |
| Team education (SE) | (0.075) | (0.077) | (0.077) | (0.079) | (0.076) | (0.083) | (0.078) | (0.077) | (0.080) |
| Team IQ | -0.006 | 0.033 | -0.087 | 0.110 | 0.119 | 0.014 | 0.126 | 0.131* | 0.027 |
| Team IQ (SE) | (0.110) | (0.106) | (0.091) | (0.079) | (0.074) | (0.074) | (0.077) | (0.072) | (0.072) |
| Team AI use | 0.039 | 0.006 | -0.008 | 0.006 | -0.019 | -0.036 | 0.020 | -0.004 | -0.021 |
| Team AI use (SE) | (0.074) | (0.073) | (0.076) | (0.071) | (0.070) | (0.072) | (0.071) | (0.068) | (0.072) |
| Team size | 0.066 | 0.111* | 0.046 | -0.026 | 0.034 | -0.035 | 0.101 | 0.144** | 0.081 |
| Team size (SE) | (0.068) | (0.064) | (0.068) | (0.080) | (0.076) | (0.081) | (0.068) | (0.063) | (0.067) |
| Team familiarity | -0.003 | -0.008 | -0.091 | 0.005 | -0.001 | -0.084 | -0.118 | -0.135 | -0.219** |
| Team familiarity (SE) | (0.081) | (0.077) | (0.077) | (0.082) | (0.080) | (0.077) | (0.096) | (0.093) | (0.088) |
| Intercept | 6.009*** | 5.788*** | 5.815*** | 6.042*** | 5.814*** | 5.843*** | 6.015*** | 5.787*** | 5.816*** |
| Intercept (SE) | (0.100) | (0.104) | (0.102) | (0.101) | (0.105) | (0.102) | (0.100) | (0.105) | (0.100) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 160 | 160 | 160 | 160 | 160 | 160 | 160 | 160 | 160 |
| BIC | 443.698 | 432.461 | 444.342 | 443.689 | 431.991 | 444.301 | 445.658 | 432.058 | 444.727 |
| Log Pseudolikelihood | -193.935 | -188.317 | -194.257 | -193.931 | -188.082 | -194.237 | -194.915 | -188.116 | -194.450 |
| R2 | 0.062 | 0.081 | 0.053 | 0.062 | 0.084 | 0.053 | 0.050 | 0.083 | 0.050 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 6 (p. 42) — Team Performance VS Individual-AI Pair Performance (Experiment Ⅱ)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| Individual-AI pair |  | -0.378** |  | -0.410*** |  | -0.438*** |
| Individual-AI pair (SE) |  | (0.151) |  | (0.153) |  | (0.152) |
| AI team (Single & Multiple) |  | 0.463*** |  | 0.411*** |  | 0.295** |
| AI team (Single & Multiple) (SE) |  | (0.144) |  | (0.145) |  | (0.145) |
| Age | 0.033 | -0.067 | -0.001 | -0.099 | -0.005 | -0.092 |
| Age (SE) | (0.084) | (0.080) | (0.080) | (0.076) | (0.083) | (0.081) |
| Gender | -0.047 | -0.035 | -0.045 | -0.034 | -0.045 | -0.038 |
| Gender (SE) | (0.063) | (0.062) | (0.062) | (0.062) | (0.063) | (0.063) |
| Education | 0.036 | 0.015 | 0.072 | 0.052 | 0.059 | 0.039 |
| Education (SE) | (0.073) | (0.067) | (0.072) | (0.066) | (0.074) | (0.069) |
| IQ | 0.119** | 0.159*** | 0.126** | 0.165*** | 0.089 | 0.123** |
| IQ (SE) | (0.060) | (0.059) | (0.059) | (0.058) | (0.062) | (0.062) |
| AI use | 0.179*** | 0.153*** | 0.161*** | 0.135** | 0.178*** | 0.154*** |
| AI use (SE) | (0.058) | (0.057) | (0.058) | (0.057) | (0.059) | (0.059) |
| Intercept | 5.550*** | 5.609*** | 5.372*** | 5.464*** | 5.515*** | 5.658*** |
| Intercept (SE) | (0.074) | (0.131) | (0.078) | (0.138) | (0.077) | (0.134) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 522 | 522 | 522 | 522 | 522 | 522 |
| BIC | 1755.059 | 1724.500 | 1757.490 | 1728.924 | 1770.093 | 1750.019 |
| Log Pseudolikelihood | -855.628 | -834.090 | -856.843 | -836.303 | -863.145 | -846.850 |
| R2 | 0.034 | 0.110 | 0.032 | 0.105 | 0.029 | 0.087 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 7 (p. 43) — Task Completion Time for Different Conditions

Cells found on the page: 60/60 (table_cells).

|  | (1) Task Completion Time | (2) Task Completion Time | (3) Task Completion Time |
|---|---|---|---|
| AI team | 0.037 |  | 0.049 |
| AI team (SE) | (0.068) |  | (0.071) |
| Multiple-AI team |  | 0.128* |  |
| Multiple-AI team (SE) |  | (0.068) |  |
| Individual-AI pair |  |  | -0.659*** |
| Individual-AI pair (SE) |  |  | (0.069) |
| Team age | -0.004 | -0.030 | -0.025 |
| Team age (SE) | (0.032) | (0.036) | (0.035) |
| Team gender | 0.075** | 0.071* | 0.017 |
| Team gender (SE) | (0.029) | (0.039) | (0.024) |
| Team education | 0.020 | 0.116** | 0.011 |
| Team education (SE) | (0.039) | (0.056) | (0.036) |
| Team IQ | 0.002 | 0.015 | 0.036 |
| Team IQ (SE) | (0.029) | (0.036) | (0.025) |
| Team AI use | 0.059** | 0.030 | 0.076*** |
| Team AI use (SE) | (0.030) | (0.038) | (0.025) |
| Team size | 0.007 | 0.022 | -- |
| Team size (SE) | (0.029) | (0.035) | -- |
| Team familiarity | -0.006 | 0.017 | -- |
| Team familiarity (SE) | (0.033) | (0.046) | -- |
| Intercept | 3.496*** | 3.497*** | 3.673*** |
| Intercept (SE) | (0.063) | (0.065) | (0.064) |
| Task | Yes | Yes | Yes |
| N | 235 | 156 | 513 |
| BIC | 327.348 | 210.381 | 871.646 |
| Log Pseudolikelihood | -136.376 | -79.941 | -407.742 |
| R2 | 0.193 | 0.218 | 0.302 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 8 (p. 44) — AI Team (Single & Multiple) and Task Completion Time (Experiment I, only AI team, Bayesian linear regression)

Cells found on the page: 52/52 (table_cells).

| Model | Task Completion Time Mean | Task Completion Time Std. Dev. | Task Completion Time [95% Cred. Interval] |
|---|---|---|---|
| Team age | 0.001 | 0.031 | [-0.058, 0.061] |
| Team gender | 0.071 | 0.027 | [0.020, 0.124] |
| Team education | 0.027 | 0.029 | [-0.028, 0.083] |
| Team IQ | 0.000 | 0.026 | [-0.051, 0.050] |
| Team AI use | 0.053 | 0.028 | [-0.004, 0.106] |
| Team size | 0.010 | 0.029 | [-0.046, 0.068] |
| Team familiarity | -0.011 | 0.028 | [-0.067, 0.045] |
| Intercept | 3.513 | 0.041 | [3.434, 3.595] |
| AI Team (Single & Multiple) | 0.057 | 0.064 | [-0.083, 0.164] |
| Team age | -0.005 | 0.032 | [-0.071, 0.060] |
| Team gender | 0.073 | 0.030 | [0.018, 0.130] |
| Team education | 0.023 | 0.032 | [-0.046, 0.086] |
| Team IQ | -0.006 | 0.024 | [-0.056, 0.039] |
| Team AI use | 0.078 | 0.029 | [0.021, 0.134] |
| Team size | 0.009 | 0.030 | [-0.050, 0.071] |
| Team familiarity | -0.002 | 0.027 | [-0.053, 0.051] |
| Intercept | 3.507 | 0.061 | [3.387, 3.635] |
| Bayes factor (inverse) | 1333 |  |  |

*Notes:* Note: N=235. We control the task effect in the regression models. MCMC iterations =12500, Burn-in=2500, MCMC sample size=10000.

### Table 9 (p. 45) — Team Performance VS Individual-AI Pair Performance (Experiment Ⅱ, control task completion time)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| Individual-AI pair |  | -0.153 |  | -0.173 |  | -0.188 |
| Individual-AI pair (SE) |  | (0.163) |  | (0.164) |  | (0.163) |
| AI team (Single & Multiple) |  | 0.422*** |  | 0.372** |  | 0.251* |
| AI team (Single & Multiple) (SE) |  | (0.144) |  | (0.147) |  | (0.145) |
| Age | -0.023 | -0.078 | -0.057 | -0.109 | -0.063 | -0.104 |
| Age (SE) | (0.078) | (0.077) | (0.073) | (0.073) | (0.078) | (0.078) |
| Gender | -0.058 | -0.046 | -0.054 | -0.044 | -0.055 | -0.048 |
| Gender (SE) | (0.061) | (0.062) | (0.061) | (0.061) | (0.062) | (0.062) |
| Education | 0.034 | 0.025 | 0.070 | 0.060 | 0.059 | 0.051 |
| Education (SE) | (0.067) | (0.065) | (0.064) | (0.063) | (0.068) | (0.067) |
| IQ | 0.120** | 0.147** | 0.126** | 0.151*** | 0.089 | 0.109* |
| IQ (SE) | (0.059) | (0.059) | (0.057) | (0.058) | (0.062) | (0.062) |
| AI use | 0.128** | 0.129** | 0.110* | 0.110** | 0.127** | 0.127** |
| AI use (SE) | (0.057) | (0.056) | (0.057) | (0.056) | (0.059) | (0.058) |
| Task completion time |  | 0.364*** | 0.258*** | 0.364*** | 0.261*** | 0.374*** | 0.287*** |
| Task completion time (SE) |  | (0.051) | (0.054) | (0.052) | (0.054) | (0.052) | (0.055) |
| Intercept | 5.579*** | 5.527*** | 5.404*** | 5.378*** | 5.548*** | 5.568*** |
| Intercept (SE) | (0.070) | (0.132) | (0.074) | (0.139) | (0.074) | (0.134) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 513 | 513 | 513 | 513 | 513 | 513 |
| BIC | 1687.577 | 1682.780 | 1689.270 | 1686.586 | 1701.462 | 1704.678 |
| Log Pseudolikelihood | -818.827 | -810.189 | -819.674 | -812.092 | -825.770 | -821.138 |
| R2 | 0.113 | 0.142 | 0.111 | 0.137 | 0.111 | 0.127 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 10 (p. 46) — Team Performance VS Individual-AI Pair Performance (Experiment Ⅱ, Control task completion time, Bayesian linear regression)

Cells found on the page: 60/60 (table_cells).

| Model | Overall Mean | Overall Std. Dev. | Overall [95% Cred. Interval] | Novelty Mean | Novelty Std. Dev. | Novelty [95% Cred. Interval] | Usefulness Mean | Usefulness Std. Dev. | Usefulness [95% Cred. Interval] |
|---|---|---|---|---|---|---|---|---|---|
| AI team (Single & Multiple) | 0.489 | 0.132 | [0.244, 0.754] | 0.484 | 0.143 | [0.191, 0.765] | 0.357 | 0.130 | [0.100, 0.615] |
| Age | -0.076 | 0.064 | [-0.198, 0.062] | -0.109 | 0.063 | [-0.242, 0.009] | -0.105 | 0.061 | [-0.224, 0.022] |
| Gender | -0.043 | 0.054 | [-0.148, 0.068] | -0.052 | 0.053 | [-0.161, 0.052] | -0.044 | 0.054 | [-0.149, 0.066] |
| Education | 0.039 | 0.058 | [-0.078, 0.145] | 0.060 | 0.057 | [-0.057, 0.169] | 0.060 | 0.059 | [-0.054, 0.176] |
| IQ | 0.146 | 0.054 | [0.036, 0.250] | 0.140 | 0.053 | [0.030, 0.245] | 0.099 | 0.052 | [-0.007, 0.206] |
| AI use | 0.123 | 0.054 | [0.026, 0.232] | 0.112 | 0.057 | [0.002, 0.223] | 0.138 | 0.048 | [0.050, 0.231] |
| Task completion time | 0.298 | 0.062 | [0.179, 0.417] | 0.288 | 0.063 | [0.163, 0.416] | 0.314 | 0.055 | [0.207, 0.416] |
| Intercept | 5.425 | 0.085 | [5.252, 5.582] | 5.246 | 0.090 | [5.089, 5.446] | 5.446 | 0.078 | [5.287, 5.591] |
| Individual | -0.196 | 0.171 | [-0.541, 0.133] | -0.175 | 0.163 | [-0.490, 0.142] | -0.200 | 0.154 | [-0.504, 0.103] |
| AI team (Single & Multiple) | 0.387 | 0.162 | [0.067, 0.701] | 0.347 | 0.158 | [0.041, 0.673] | 0.226 | 0.169 | [-0.096, 0.537] |
| Age | -0.072 | 0.062 | [-0.188, 0.058] | -0.121 | 0.059 | [-0.238, -0.012] | -0.098 | 0.057 | [-0.211, 0.019] |
| Gender | -0.037 | 0.056 | [-0.148, 0.072] | -0.049 | 0.054 | [-0.159, 0.055] | -0.026 | 0.046 | [-0.117, 0.059] |
| Education | 0.018 | 0.057 | [-0.094, 0.129] | 0.073 | 0.055 | [-0.034, 0.172] | 0.035 | 0.053 | [-0.065, 0.140] |
| IQ | 0.148 | 0.057 | [0.035, 0.262] | 0.147 | 0.051 | [0.041, 0.247] | 0.110 | 0.050 | [0.013, 0.206] |
| AI use | 0.124 | 0.059 | [0.007, 0.241] | 0.113 | 0.052 | [0.009, 0.216] | 0.128 | 0.060 | [0.011, 0.247] |
| Task completion time | 0.256 | 0.062 | [0.138, 0.379] | 0.263 | 0.060 | [0.139, 0.378] | 0.274 | 0.057 | [0.159, 0.378] |
| Intercept | 5.559 | 0.141 | [5.294, 5.819] | 5.418 | 0.140 | [5.141, 5.688] | 5.594 | 0.133 | [5.340, 5.849] |
| Bayes factor (inverse) | 263 |  |  | 714 |  |  | 909 |  |  |

*Notes:* Note: N=513. We control the task effect in the regression models. MCMC iterations =12500, Burn-in=2500, MCMC sample size=10000.

### Table 11 (p. 47) — Human-Only Team Performance VS Individual-AI Pair Performance (Experiment Ⅱ, CEM Sample)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| Individual-AI pair |  | -0.097 |  | -0.126 |  | -0.184 |
| Individual-AI pair (SE) |  | (0.238) |  | (0.252) |  | (0.248) |
| Age | -0.023 | -0.025 | -0.006 | -0.008 | -0.021 | -0.023 |
| Age (SE) | (0.119) | (0.119) | (0.133) | (0.134) | (0.121) | (0.121) |
| Gender | 0.016 | 0.010 | 0.022 | 0.015 | -0.017 | -0.027 |
| Gender (SE) | (0.128) | (0.133) | (0.132) | (0.137) | (0.131) | (0.136) |
| Education | -0.173 | -0.177 | -0.117 | -0.124 | -0.109 | -0.118 |
| Education (SE) | (0.118) | (0.121) | (0.125) | (0.128) | (0.120) | (0.123) |
| IQ | 0.225 | 0.226* | 0.200 | 0.203 | 0.220 | 0.224 |
| IQ (SE) | (0.137) | (0.136) | (0.150) | (0.149) | (0.153) | (0.150) |
| AI use | 0.234** | 0.232** | 0.239** | 0.236* | 0.309*** | 0.306** |
| AI use (SE) | (0.107) | (0.109) | (0.117) | (0.119) | (0.115) | (0.118) |
| Intercept | 5.711*** | 5.760*** | 5.547*** | 5.610*** | 5.725*** | 5.819*** |
| Intercept (SE) | (0.129) | (0.145) | (0.142) | (0.165) | (0.142) | (0.157) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 110 | 110 | 110 | 110 | 110 | 110 |
| BIC | 371.299 | 375.802 | 382.650 | 387.050 | 380.559 | 384.603 |
| Log Pseudolikelihood | -169.198 | -169.099 | -174.873 | -174.723 | -173.828 | -173.500 |
| R2 | 0.098 | 0.100 | 0.072 | 0.075 | 0.104 | 0.109 |

*Notes:* Note: Controlling for task completion time based on the data from Table 6, we obtained the same results. Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01

### Table 12 (p. 48) — AI Team Performance VS Individual-AI Pair Performance (Experiment Ⅱ, CEM Sample)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| Individual-AI pair |  | -0.706*** |  | -0.689*** |  | -0.577*** |
| Individual-AI pair (SE) |  | (0.208) |  | (0.211) |  | (0.218) |
| Age | 0.016 | -0.076 | -0.039 | -0.129 | -0.038 | -0.113 |
| Age (SE) | (0.147) | (0.130) | (0.135) | (0.117) | (0.143) | (0.130) |
| Gender | -0.134 | -0.095 | -0.107 | -0.069 | -0.103 | -0.071 |
| Gender (SE) | (0.144) | (0.141) | (0.140) | (0.137) | (0.142) | (0.140) |
| Education | 0.064 | 0.035 | 0.068 | 0.040 | 0.046 | 0.022 |
| Education (SE) | (0.119) | (0.110) | (0.117) | (0.108) | (0.122) | (0.116) |
| IQ | 0.316*** | 0.372*** | 0.323*** | 0.378*** | 0.262** | 0.309*** |
| IQ (SE) | (0.114) | (0.114) | (0.105) | (0.107) | (0.117) | (0.118) |
| AI use | 0.165* | 0.161* | 0.121 | 0.117 | 0.180* | 0.177** |
| AI use (SE) | (0.095) | (0.089) | (0.097) | (0.091) | (0.093) | (0.089) |
| Intercept | 5.599*** | 5.958*** | 5.461*** | 5.812*** | 5.568*** | 5.862*** |
| Intercept (SE) | (0.123) | (0.124) | (0.128) | (0.134) | (0.125) | (0.124) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 154 | 154 | 154 | 154 | 154 | 154 |
| BIC | 535.402 | 528.875 | 535.708 | 529.759 | 538.573 | 536.132 |
| Log Pseudolikelihood | -250.072 | -244.290 | -250.224 | -244.732 | -251.657 | -247.918 |
| R2 | 0.086 | 0.152 | 0.083 | 0.146 | 0.071 | 0.115 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 13 (p. 49) — Mechanism Analysis

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness | (7) Overall | (8) Novelty | (9) Usefulness |
|---|---|---|---|---|---|---|---|---|---|
| Total prompt length | 0.144* | 0.129** | 0.146* |  |  |  |  |  |  |
| Total prompt length (SE) | (0.082) | (0.062) | (0.078) |  |  |  |  |  |  |
| Total interaction round |  |  |  | 0.169*** | 0.210*** | 0.200*** |  |  |  |
| Total interaction round (SE) |  |  |  | (0.056) | (0.063) | (0.060) |  |  |  |
| Human input |  |  |  |  |  |  | 0.202*** | 0.154*** | 0.174*** |
| Human input (SE) |  |  |  |  |  |  | (0.066) | (0.058) | (0.065) |
| Team age | -0.047 | -0.094 | -0.106 | -0.043 | -0.096 | -0.104 | -0.063 | -0.104 | -0.117* |
| Team age (SE) | (0.077) | (0.068) | (0.066) | (0.077) | (0.069) | (0.067) | (0.076) | (0.066) | (0.064) |
| Team gender | -0.052 | -0.041 | -0.014 | -0.079 | -0.075 | -0.046 | -0.039 | -0.031 | -0.002 |
| Team gender (SE) | (0.067) | (0.064) | (0.070) | (0.069) | (0.065) | (0.072) | (0.067) | (0.065) | (0.070) |
| Team education | 0.050 | 0.041 | 0.048 | 0.034 | 0.034 | 0.036 | 0.040 | 0.030 | 0.035 |
| Team education (SE) | (0.076) | (0.078) | (0.080) | (0.073) | (0.073) | (0.076) | (0.079) | (0.079) | (0.081) |
| Team IQ | 0.154** | 0.148** | 0.051 | 0.157** | 0.145** | 0.051 | 0.175** | 0.166** | 0.072 |
| Team IQ (SE) | (0.070) | (0.069) | (0.068) | (0.068) | (0.066) | (0.066) | (0.068) | (0.070) | (0.067) |
| Team AI use | 0.023 | -0.009 | -0.028 | 0.028 | 0.000 | -0.021 | 0.019 | -0.014 | -0.034 |
| Team AI use (SE) | (0.069) | (0.068) | (0.070) | (0.067) | (0.066) | (0.068) | (0.070) | (0.069) | (0.072) |
| Team size | 0.057 | 0.099 | 0.031 | 0.066 | 0.103* | 0.038 | 0.058 | 0.102 | 0.035 |
| Team size (SE) | (0.068) | (0.064) | (0.067) | (0.066) | (0.061) | (0.065) | (0.067) | (0.062) | (0.065) |
| Team familiarity | 0.001 | -0.009 | -0.091 | -0.003 | -0.016 | -0.097 | 0.012 | 0.000 | -0.081 |
| Team familiarity (SE) | (0.077) | (0.075) | (0.074) | (0.075) | (0.072) | (0.072) | (0.077) | (0.078) | (0.073) |
| Intercept | 6.025*** | 5.836*** | 5.880*** | 5.981*** | 5.781*** | 5.829*** | 6.017*** | 5.831*** | 5.874*** |
| Intercept (SE) | (0.081) | (0.093) | (0.085) | (0.083) | (0.091) | (0.085) | (0.080) | (0.094) | (0.085) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 158 | 158 | 158 | 158 | 158 | 158 | 158 | 158 | 158 |
| BIC | 425.741 | 416.353 | 428.906 | 424.255 | 410.090 | 425.125 | 420.772 | 414.352 | 426.635 |
| Log Pseudolikelihood | -187.557 | -182.863 | -189.140 | -186.815 | -179.732 | -187.250 | -185.073 | -181.863 | -188.005 |
| R2 | 0.082 | 0.100 | 0.063 | 0.091 | 0.135 | 0.085 | 0.111 | 0.111 | 0.076 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 14 (p. 50) — Robustness of Mechanism Analysis

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness | (7) Overall | (8) Novelty | (9) Usefulness |
|---|---|---|---|---|---|---|---|---|---|
| Average prompt length | 0.202*** | 0.168*** | 0.161*** |  |  |  |  |  |  |
| Average prompt length (SE) | (0.051) | (0.042) | (0.047) |  |  |  |  |  |  |
| Average interaction round |  |  |  | 0.187*** | 0.200*** | 0.162** |  |  |  |
| Average interaction round (SE) |  |  |  | (0.065) | (0.071) | (0.068) |  |  |  |
| Human input_Top50 |  |  |  |  |  |  | 0.228*** | 0.191*** | 0.200*** |
| Human input_Top50 (SE) |  |  |  |  |  |  | (0.063) | (0.055) | (0.064) |
| Team age | -0.049 | -0.095 | -0.103 | -0.024 | -0.073 | -0.083 | -0.069 | -0.112* | -0.122* |
| Team age (SE) | (0.076) | (0.067) | (0.065) | (0.076) | (0.067) | (0.064) | (0.074) | (0.064) | (0.063) |
| Team gender | -0.050 | -0.039 | -0.012 | -0.069 | -0.059 | -0.029 | -0.050 | -0.040 | -0.012 |
| Team gender (SE) | (0.063) | (0.062) | (0.068) | (0.066) | (0.064) | (0.070) | (0.066) | (0.064) | (0.070) |
| Team education | 0.042 | 0.033 | 0.035 | 0.016 | 0.011 | 0.014 | 0.028 | 0.022 | 0.025 |
| Team education (SE) | (0.076) | (0.077) | (0.081) | (0.073) | (0.074) | (0.079) | (0.078) | (0.077) | (0.080) |
| Team IQ | 0.159** | 0.153** | 0.059 | 0.171** | 0.162** | 0.068 | 0.149** | 0.145** | 0.049 |
| Team IQ (SE) | (0.068) | (0.068) | (0.066) | (0.066) | (0.066) | (0.065) | (0.072) | (0.070) | (0.070) |
| Team AI use | 0.018 | -0.015 | -0.036 | 0.008 | -0.023 | -0.043 | 0.017 | -0.015 | -0.035 |
| Team AI use (SE) | (0.069) | (0.069) | (0.071) | (0.069) | (0.068) | (0.071) | (0.071) | (0.069) | (0.072) |
| Team size | 0.076 | 0.116* | 0.051 | 0.087 | 0.127** | 0.060 | 0.069 | 0.110* | 0.045 |
| Team size (SE) | (0.065) | (0.062) | (0.065) | (0.064) | (0.060) | (0.065) | (0.064) | (0.060) | (0.064) |
| Team familiarity | 0.013 | 0.002 | -0.080 | -0.007 | -0.019 | -0.098 | 0.011 | -0.000 | -0.082 |
| Team familiarity (SE) | (0.076) | (0.075) | (0.074) | (0.075) | (0.073) | (0.073) | (0.076) | (0.076) | (0.074) |
| Intercept | 6.035*** | 5.845*** | 5.889*** | 5.975*** | 5.782*** | 5.838*** | 6.011*** | 5.825*** | 5.869*** |
| Intercept (SE) | (0.080) | (0.093) | (0.084) | (0.086) | (0.097) | (0.090) | (0.081) | (0.093) | (0.085) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 158 | 158 | 158 | 158 | 158 | 158 | 158 | 158 | 158 |
| BIC | 420.374 | 412.923 | 427.395 | 422.312 | 410.351 | 427.667 | 417.773 | 410.979 | 424.238 |
| Log Pseudolikelihood | -184.874 | -181.149 | -188.384 | -185.843 | -179.862 | -188.520 | -183.574 | -180.177 | -186.806 |
| R2 | 0.113 | 0.119 | 0.072 | 0.102 | 0.133 | 0.070 | 0.127 | 0.130 | 0.090 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 15 (p. 51) — Interaction Pattern

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness |
|---|---|---|---|---|---|---|
| Gini of prompt length | 0.187** | 0.249** | 0.196** |  |  |  |
| Gini of prompt length (SE) | (0.089) | (0.094) | (0.094) |  |  |  |
| Gini of interaction round |  |  |  | 0.057 | 0.054 | -0.040 |
| Gini of interaction round (SE) |  |  |  | (0.098) | (0.106) | (0.107) |
| Team age | -0.146 | -0.208** | -0.235** | -0.139 | -0.210* | -0.276** |
| Team age (SE) | (0.093) | (0.094) | (0.095) | (0.107) | (0.109) | (0.111) |
| Team gender | -0.070 | -0.074 | -0.026 | -0.054 | -0.057 | -0.029 |
| Team gender (SE) | (0.100) | (0.103) | (0.112) | (0.111) | (0.116) | (0.123) |
| Team education | 0.192 | 0.204 | 0.246 | 0.162 | 0.162 | 0.204 |
| Team education (SE) | (0.164) | (0.179) | (0.174) | (0.165) | (0.179) | (0.177) |
| Team IQ | 0.234** | 0.246** | 0.133 | 0.198* | 0.194 | 0.082 |
| Team IQ (SE) | (0.099) | (0.108) | (0.112) | (0.105) | (0.117) | (0.117) |
| Team AI use | 0.048 | -0.033 | -0.036 | 0.048 | -0.030 | -0.028 |
| Team AI use (SE) | (0.107) | (0.109) | (0.107) | (0.108) | (0.111) | (0.109) |
| Team size | 0.295** | 0.338** | 0.275** | 0.256** | 0.288** | 0.242* |
| Team size (SE) | (0.127) | (0.130) | (0.133) | (0.128) | (0.131) | (0.137) |
| Team familiarity | 0.150 | 0.160 | 0.070 | 0.141 | 0.155 | 0.089 |
| Team familiarity (SE) | (0.112) | (0.108) | (0.124) | (0.121) | (0.123) | (0.137) |
| Intercept | 6.056*** | 6.003*** | 5.969*** | 6.042*** | 5.986*** | 5.964*** |
| Intercept (SE) | (0.126) | (0.140) | (0.138) | (0.133) | (0.158) | (0.147) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 74 | 74 | 74 | 74 | 74 | 74 |
| BIC | 210.045 | 213.206 | 219.833 | 213.732 | 219.628 | 223.568 |
| Log Pseudolikelihood | -83.502 | -85.083 | -88.396 | -85.346 | -88.293 | -90.264 |
| R2 | 0.189 | 0.267 | 0.174 | 0.148 | 0.201 | 0.131 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 16 (p. 52) — Generative AI Integration and Team Process (Experiment I, including human-only team condition)

Cells found on the page: 60/60 (table_cells).

|  | (1) Team Coordination | (2) Team Coordination | (3) Team Potency | (4) Team Potency | (5) Team Information Elaboration | (6) Team Information Elaboration | (7) Team Satisfaction | (8) Team Satisfaction |
|---|---|---|---|---|---|---|---|---|
| AI team (Single & Multiple) |  | 0.010 |  | 0.313** |  | 0.105 |  | 0.266* |
| AI team (Single & Multiple) (SE) |  | (0.124) |  | (0.149) |  | (0.126) |  | (0.149) |
| Team age | -0.007 | -0.008 | 0.115** | 0.085 | 0.054 | 0.043 | 0.035 | 0.009 |
| Team age (SE) | (0.059) | (0.062) | (0.052) | (0.054) | (0.051) | (0.053) | (0.071) | (0.072) |
| Team gender | -0.035 | -0.034 | -0.021 | 0.000 | -0.012 | -0.004 | -0.040 | -0.022 |
| Team gender (SE) | (0.059) | (0.059) | (0.063) | (0.060) | (0.059) | (0.061) | (0.069) | (0.067) |
| Team education | 0.039 | 0.039 | 0.012 | 0.014 | -0.027 | -0.026 | 0.040 | 0.042 |
| Team education (SE) | (0.052) | (0.053) | (0.062) | (0.062) | (0.051) | (0.051) | (0.063) | (0.063) |
| Team IQ | 0.022 | 0.022 | -0.053 | -0.038 | 0.012 | 0.017 | -0.043 | -0.030 |
| Team IQ (SE) | (0.067) | (0.067) | (0.064) | (0.065) | (0.060) | (0.060) | (0.069) | (0.069) |
| Team AI use | -0.044 | -0.044 | -0.094 | -0.093 | -0.082 | -0.081 | -0.109 | -0.108 |
| Team AI use (SE) | (0.061) | (0.061) | (0.066) | (0.064) | (0.061) | (0.061) | (0.072) | (0.072) |
| Team size | -0.058 | -0.059 | -0.114** | -0.140*** | -0.048 | -0.056 | -0.073 | -0.095* |
| Team size (SE) | (0.048) | (0.048) | (0.055) | (0.051) | (0.052) | (0.050) | (0.059) | (0.056) |
| Team familiarity | 0.107** | 0.107** | 0.141*** | 0.161*** | 0.057 | 0.064 | 0.148*** | 0.166*** |
| Team familiarity (SE) | (0.044) | (0.045) | (0.052) | (0.055) | (0.051) | (0.052) | (0.053) | (0.053) |
| Intercept | 6.100*** | 6.093*** | 5.690*** | 5.485*** | 5.999*** | 5.930*** | 5.839*** | 5.665*** |
| Intercept (SE) | (0.050) | (0.104) | (0.058) | (0.127) | (0.051) | (0.106) | (0.060) | (0.133) |
| N | 122 | 122 | 122 | 122 | 122 | 122 | 122 | 122 |
| BIC | 229.130 | 233.926 | 268.196 | 266.744 | 238.378 | 242.312 | 277.981 | 278.651 |
| Log Pseudolikelihood | -95.349 | -95.345 | -114.882 | -111.754 | -99.973 | -99.538 | -119.774 | -117.708 |
| R2 | 0.064 | 0.064 | 0.125 | 0.168 | 0.046 | 0.053 | 0.095 | 0.125 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Table 17 (p. 53) — Generative AI Integration and Team Process (Experiment I, only AI team)

Cells found on the page: 60/60 (table_cells).

|  | (1) Team Coordination | (2) Team Coordination | (3) Team Potency | (4) Team Potency | (5) Team Information Elaboration | (6) Team Information Elaboration | (7) Team Satisfaction | (8) Team Satisfaction |
|---|---|---|---|---|---|---|---|---|
| Multiple-AI team |  | -0.021 |  | -0.074 |  | -0.003 |  | 0.031 |
| Multiple-AI team (SE) |  | (0.134) |  | (0.128) |  | (0.125) |  | (0.141) |
| Team age | 0.081 | 0.083 | 0.165*** | 0.174*** | 0.095* | 0.095* | 0.100 | 0.096 |
| Team age (SE) | (0.064) | (0.071) | (0.051) | (0.051) | (0.054) | (0.053) | (0.078) | (0.085) |
| Team gender | -0.050 | -0.049 | -0.032 | -0.029 | -0.042 | -0.042 | -0.029 | -0.031 |
| Team gender (SE) | (0.067) | (0.068) | (0.058) | (0.058) | (0.070) | (0.070) | (0.068) | (0.068) |
| Team education | 0.033 | 0.032 | 0.016 | 0.013 | -0.018 | -0.018 | 0.014 | 0.015 |
| Team education (SE) | (0.078) | (0.080) | (0.088) | (0.088) | (0.076) | (0.077) | (0.087) | (0.091) |
| Team IQ | 0.061 | 0.062 | -0.029 | -0.025 | 0.003 | 0.003 | 0.007 | 0.006 |
| Team IQ (SE) | (0.082) | (0.083) | (0.070) | (0.069) | (0.081) | (0.079) | (0.082) | (0.082) |
| Team AI use | -0.074 | -0.075 | -0.118 | -0.124 | -0.095 | -0.095 | -0.100 | -0.098 |
| Team AI use (SE) | (0.074) | (0.078) | (0.078) | (0.082) | (0.076) | (0.081) | (0.082) | (0.084) |
| Team size | -0.074 | -0.075 | -0.148** | -0.151** | -0.033 | -0.033 | -0.121* | -0.119* |
| Team size (SE) | (0.057) | (0.059) | (0.058) | (0.061) | (0.057) | (0.058) | (0.066) | (0.068) |
| Team familiarity | 0.097* | 0.097* | 0.104 | 0.103 | 0.036 | 0.036 | 0.147** | 0.148** |
| Team familiarity (SE) | (0.051) | (0.050) | (0.075) | (0.075) | (0.058) | (0.059) | (0.062) | (0.061) |
| Intercept | 6.092*** | 6.102*** | 5.778*** | 5.813*** | 6.014*** | 6.016*** | 5.923*** | 5.908*** |
| Intercept (SE) | (0.060) | (0.090) | (0.065) | (0.084) | (0.061) | (0.079) | (0.063) | (0.099) |
| N | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 |
| BIC | 145.134 | 149.480 | 155.526 | 159.528 | 152.329 | 156.710 | 161.707 | 166.029 |
| Log Pseudolikelihood | -55.039 | -55.021 | -60.235 | -60.045 | -58.636 | -58.636 | -63.326 | -63.295 |
| R2 | 0.103 | 0.104 | 0.190 | 0.194 | 0.068 | 0.068 | 0.133 | 0.134 |

*Notes:* Note: Robust standard errors in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.

### Figure 1 (p. 26) — Figure 1 Experimental Design for Experiment I

Note: Teams were randomly assigned into three conditions: the human-only team condition (142 participants), the multiple-AI team condition (143 participants, with as many ChatGPT 4.0 touchpoints as team members), and the single-AI team condition (150 participants, with only a single ChatGPT 4.0 touchpoint).

### Figure 2 (p. 27) — Figure 2 Performance Distribution for Experiment I

Note: The chart displays the distribution of team performance under different conditions. In the chart, orange represents human-only teams, green represents single-AI teams, and blue represents multiple-AI teams. The vertical lines indicate the average performance scores for each condition. And the left side shows the scores for the Overall dimension, while the right side, from top to bottom, shows the scores for the Novelty and Usefulness dimensions.

### Figure 3 (p. 28) — Figure 3 Generative AI Integration and Team Performance (Experiment I, including AI team and human-only team conditions)

Note: The chart shows the coefficient plot of our regression analysis, using the human-only teams as the reference group. It employs an OLS regression model, controlling for task fixed effects, and all control variables have been standardized. In the chart, blue represents the Overall dimension, red represents the Novelty dimension, and green represents the Usefulness dimension. The dots indicate regression coefficients. The red vertical line at zero value serves as a reference line. The horizontal lines represent 95% confidence intervals.

### Figure 4 (p. 29) — Figure 4 Generative AI Integration and Team Performance (Experiment I, only AI teams)

Note: The chart shows the coefficient plot of our regression analysis with only AI-team samples, using the single-AI teams as the reference group. It employs an OLS regression model, controlling for task fixed effects, and all control variables have been standardized. In the chart, blue represents the Overall dimension, red represents the Novelty dimension, and green represents the Usefulness dimension. The dots indicate regression coefficients. The red vertical line at zero value serves as a reference line. The horizontal lines represent 95% confidence intervals.

### Figure 5 (p. 30) — Figure 5 Relative Distribution of Single-AI Team and Multiple-AI Team

Note: The chart displays the relative distribution of single-AI teams and multiple-AI teams on team performance, with the single-AI teams as reference group. The left side shows the scores for the Overall dimension, while the right side, from top to bottom, displays scores for the Novelty and Usefulness dimensions. The red horizontal line at the value of 1 serves as a reference line. When the relative density value exceeds 1, it indicates a higher frequency of occurrences at that quantile for multiple-AI teams; conversely, values less than 1 indicate a lower frequency. The vertical lines represent the 95% confidence intervals for relative density values at specific score proportion intervals. Grey vertical lines indicate intervals that include 0, not reaching a significant level.

### Figure 6 (p. 31) — Figure 6 Heterogeneity effects (Experiment I, only AI team)

Note: a) TF represent team familiarity, N=160. b) The chart above displays margins plots with team IQ, team size, and team familiarity as moderating variables. The left side of each set of graphs shows the margins plot for the Overall dimension, while the right side, from top to bottom, displays the margins plots for the Novelty and Usefulness dimensions. The bar graphs represent specific scores when the moderating variable takes different values (mean +/- SD) under specific experimental conditions (single-AI team or multiple-AI team). The vertical lines represent their 95% confidence intervals. For team IQ and team familiarity, the interaction is significant at p < .10, and for team size, the interaction is statistically significant at p < .05.

### Figure 7 (p. 32) — Figure 7 Performance Distribution for Experiment Ⅱ

Note: The chart displays the distribution of team performance under different conditions. In the chart, orange represents individual-AI pairs, green represents human-only teams, and pink represents AI teams (single & multiple). The vertical lines indicate the average performance scores for each condition. And the left side shows the scores for the Overall dimension, while the right side, from top to bottom, shows the scores for the Novelty and Usefulness dimensions.

### Figure 8 (p. 33) — Figure 8 Team Performance VS Individual-AI Pair Performance (Experiment Ⅱ)

Note: The chart displays the coefficient plot of our regression analyses, using the human-only teams as the reference group. The left side shows the regression results without controlling for task completion time, while the right side shows the results with task completion time controlled. The two model both employ an OLS regression model, controlling for task fixed effects, and all control variables have been standardized. In the chart, blue represents the Overall dimension, red represents the Novelty dimension, and green represents the Usefulness dimension. The dots indicate regression coefficients. The red vertical line at zero value serves as a reference line. The horizontal lines represent 95% confidence intervals.

### Figure 1 (p. 54) — Figure 1 Relative Distribution of Individual-AI Pair and Human-Only Team Conditions

Note: The chart displays the relative distribution of individual-AI pairs and human-only teams on team performance, with the human-only teams as reference group. The left side shows the scores for the Overall dimension, while the right side, from top to bottom, displays scores for the Novelty and Usefulness dimensions. The red horizontal line at the value of 1 serves as a reference line. When the relative density value exceeds 1, it indicates a higher frequency of occurrences at that quantile for individual-AI pairs; conversely, values less than 1 indicate a lower frequency. The vertical lines represent the 95% confidence intervals for relative density values at specific score proportion intervals.

### Figure 2 (p. 55) — Figure 2 Relative Distribution of Individual-AI Pair and AI Team (Single & Multiple) Conditions

Note: The chart displays the relative distribution of individual-AI pairs and AI teams (single & multiple) on team performance, with the AI teams (single & multiple) as reference group. The left side shows the scores for the Overall dimension, while the right side, from top to bottom, displays scores for the Novelty and Usefulness dimensions. The red horizontal line at the value of 1 serves as a reference line. When the relative density value exceeds 1, it indicates a higher frequency of occurrences at that quantile for individual-AI pairs; conversely, values less than 1 indicate a lower frequency. The vertical lines represent the 95% confidence intervals for relative density values at specific score intervals.

### Numbers stated in the text

- p. 6 ✓ “In our study, we found that including AI in teams explained only 2-4% additional variance in performance outcomes, a much smaller effect size compared to prior studies at the individual level.” — Explained variance in performance by AI
- p. 6 ✓ “For instance, Li et al. (2024) and Dell’Acqua et al. (2023) showed that working with AI can explain over 20% to 60% variance in individual productivity.” — Explained variance in productivity from previous studies
- p. 9 ✓ “These individuals were randomly allocated to 122 teams, ranging from three to five members, and were tasked with collaboratively completing assignments under varying conditions of AI assistance.” — Number of teams and their size
- p. 9 ✓ “Through the randomized control, 142 participants were assigned to the human-only team, 150 to the single-AI team, and 143 to the multiple-AI team conditions.” — Participant allocation per condition
- p. 9 ✓ “For their participation, each individual received compensation valued at $25, offered in a mix of gifts and cash.” — Base compensation
- p. 9 ✓ “We informed participants that the top 20% of teams, based on the quality and creativity of their task outputs, would receive a gift valued at approximately $50.” — Incentive compensation
- p. 10 ✓ “Each task output was evaluated based on three dimensions: overall quality, novelty, and usefulness (Amabile, 1983), rated on a scale from one to ten (see Supplementary Materials).” — Evaluation dimensions and scale
- p. 10 ✓ “Each task output was assessed by six independent raters.” — Number of raters per task output
- p. 10 ✓ “This approach allowed us to test measurement reliability and to ascertain the level of agreement between raters, resulting in Cronbach’s alpha of 0.759, 0.702, and 0.684 across these three dimensions.” — Reliability scores
- p. 11 ✓ “We enlisted a diverse cohort of 139 participants to our behavior lab.” — Sample size for Experiment II
- p. 11 ✓ “Each task was appraised by six raters from an online panel similar to Experiment I.” — Number of raters per task in Experiment II
- p. 11 ✓ “The reliability of the evaluations was confirmed with Cronbach’s alpha values of 0.770, 0.766, and 0.759 for overall quality, novelty, and usefulness, respectively.” — Reliability scores for Experiment II
- p. 11 ✓ “Consequently, the sample size for the empirical regression analysis totaled to 522 observations.” — Total observations for regression analysis
- p. 12 ✓ “Specifically, single-AI team and multiple-AI team conditions demonstrated superior performance in overall quality, with mean scores of 5.994 and 5.968, respectively, compared to 5.591 for the human-only team condition.” — Mean scores for overall quality across conditions
- p. 12 ✓ “Specifically, as shown in Table 1 in Appendix B, Model 2 indicates a significant enhancement in overall quality when AI is utilized (β = 0.417, p < .01), explaining additional 3.7% variance in performance.” — Effect of AI utilization on overall quality
- p. 13 ✓ “Specifically, as shown in Table 3 in Appendix B, our analysis reveals that the presence of multiple AIs did not substantially change the overall quality of outcomes (β = -0.020, p > .10), and while there was a slight increase in novelty (β = 0.052, p > .10) and a more noticeable improvement in usefulness (β = 0.092, p > .10), these effects did not achieve statistical significance at conventional levels.” — Effect of multiple AIs on performance dimensions
- p. 13 ✓ “The results in Table 4 in Appendix B showed that there is no significant difference in task performance between teams with a single AI and those with multiple AIs (Mean = -0.072, CI = [-0.303, 0.169] for Overall; Mean = 0.025, CI = [-0.220, 0.262] for Novelty; Mean = 0.076, CI = [-0.184, 0.323] for Usefulness).” — Bayesian estimates comparing single and multiple AI
- p. 13 ✓ “For the Overall dimension, the inverse Bayes Factor of the difference between the two models was 1355.” — Inverse Bayes factor for the overall dimension difference
- p. 13 ✓ “This indicates that in our sample, it is 1355 times more likely that the “multiple-AI” variable did not contribute significantly to improvements in the overall dimension.” — Likelihood ratio for null effect
- p. 14 ✓ “and usefulness dimensions, the inverse Bayes Factors of the differences between the models were 1277 and 1261, respectively” — Inverse Bayes factors for novelty and usefulness
- p. 15 ✓ “Specifically, as detailed in Table 5 in Appendix B, the interaction between multiple AI units and team IQ had a notable positive impact on Overall (β = 0.279, p < .10) and Usefulness (β = 0.243, p < .10), suggesting that teams with superior cognitive resources are better equipped to harness the capabilities of multiple AIs.” — Effect of multiple AI interaction with team IQ
- p. 15 ✓ “Likewise, the interaction with team size was significant, enhancing Overall (β = 0.288, p < .05), Novelty (β = 0.235, p < .10), and Usefulness (β = 0.252, p < .10), indicating that larger teams could more effectively utilize additional AI touchpoints to boost these performance metrics.” — Effect of multiple AI interaction with team size
- p. 16 ✓ “positive effects on Overall (β = 0.248, p < .10), Novelty (β = 0.275, p < .10), and Usefulness (β = 0.278, p < .05), underscoring the advantage that well-acquainted teams have in integrating and leveraging multiple AI units” — Effect of multiple AI interaction with team familiarity
- p. 16 ✓ “In the individual-AI pair condition, the task performance of Overall, Novelty, and Usefulness were recorded as 5.219, 5.056, and 5.228, respectively (refer to Table 3 in Appendix A).” — Performance scores for individual-AI pairs
- p. 16 ✓ “Specifically, as detailed in Table 6 in Appendix B, individual-AI pairs showed a notable underperformance across all metrics, with negative impacts on Overall (β = -0.378, p < .05), Novelty (β = -0.410, p < .01), and Usefulness (β = -0.438, p < .01).” — Performance differences of individual-AI pairs vs team conditions
- p. 17 ✓ “The results indicate no significant difference in task completion time between AI teams and human-only teams (β = 0.037, p > .10).” — Effect on task completion time between AI teams and human teams
- p. 17 ✓ “This observed null effect was re-examined using Bayesian linear regression, which provided strong evidence supporting the null effect of AI teams (inverse Bayes factor = 1333) (for details, refer to Table 8 in Appendix B).” — Bayes factor for task completion time differences
- p. 17 ✓ “The results suggest that multiple-AI teams take more time to complete tasks, indicating relatively lower efficiency compared to single-AI teams (Model 2, β = 0.128, p < .10).” — Completion time difference for multiple vs single AI teams
- p. 18 ✓ “individual-AI pair condition demonstrated significantly higher efficiency, completing tasks in less time (Model 3, β = -0.659, p < .01” — Completion time efficiency of individual-AI pair versus teams
- p. 18 ✓ “As shown in Table 9 in Appendix B, individual-AI pairs show no significant impacts on Overall (β = -0.153, p > .10), Novelty (β = -0.173, p > .10), and Usefulness (β = -0.188, p > .10).” — Performance impacts of individual-AI pairs holding time constant
- p. 18 ✓ “Similarly, this observed null effect was re-examined using Bayesian linear regression, which provide strong evidence supporting the null effect of individual-AI pairs (inverse Bayes factor is 263 for Overall, 714 for Novelty, 909 for Usefulness) (for details, refer to Table 10 in Appendix B).” — Inverse Bayes factors for the null effect on performance holding time constant
- p. 18 ✓ “While AI teams (single- and multiple-AI conditions) still shows significant positive impacts on Overall (β = 0.422, p < .01), Novelty (β = 0.372, p > .05), and Usefulness (β = 0.251, p < .10).” — Performance impacts of AI teams holding time constant
- p. 20 ✓ “Specifically, AI teams significantly enhanced team potency (β = 0.313, p < .05) and team satisfaction (β = 0.266, p < .10), while their effects on team coordination (β = 0.010, p > .10) and team information elaboration (β = 0.105, p > .10) were not significant.” — Impacts of AI teams on team process perception metrics

## c. The estimates mapped to the estimands

### e1 — In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e1_1 | main | Table 1, col (2) Overall, row AI Team (Single & Multiple) | OLS regression, controls for team characteristics, task fixed effects, standardized variables |  |  |  |  |  |  | 244 | 0.417*** | 0.417 | regression_coefficient |  | 0.148 |  |  | *** |  |  | p. 37 ✓ “AI Team (Single & Multiple) \| \| 0.417***” | p. 12 ✓ “Specifically, as shown in Table 1 in Appendix B, Model 2 indicates a significant enhancement in overall quality when AI is utilized (β = 0.417, p < .01)” |
| est_e1_2 | robustness | Table 6, col (2) Overall, row AI team (Single & Multiple) | OLS regression with individual and AI team data combined |  |  |  |  |  |  | 522 | 0.463*** | 0.463 | regression_coefficient |  | 0.144 |  |  | *** |  |  | p. 42 ✓ “AI team (Single & Multiple) \| \| 0.463***” |  |

*Why est_e1_1 is the main estimate:* This is the primary regression estimate reported in the main text indicating the main effect of AI teams on overall quality.

### e2 — In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e2_1 | main | Table 1, col (4) Novelty, row AI Team (Single & Multiple) | OLS regression, controls for team characteristics, task fixed effects, standardized variables |  |  |  |  |  |  | 244 | 0.344** | 0.344 | regression_coefficient |  | 0.15 |  |  | ** |  |  | p. 37 ✓ “AI Team (Single & Multiple) 0.417*** 0.344” | p. 12 ✓ “Models 3 and 5 reveal that AI positively influences both the novelty (β = 0.344, p < .05)” |
| est_e2_2 | robustness | Table 6, col (4) Novelty, row AI team (Single & Multiple) | OLS regression with individual and AI team data combined |  |  |  |  |  |  | 522 | 0.411*** | 0.411 | regression_coefficient |  | 0.145 |  |  | *** |  |  | p. 42 ✓ “AI team (Single & Multiple) 0.463*** 0.411” |  |

*Why est_e2_1 is the main estimate:* This is the primary regression estimate for novelty reported in the text.

### e3 — In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Usefulness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e3_1 | main | Table 1, col (6) Usefulness, row AI Team (Single & Multiple) | OLS regression, controls for team characteristics, task fixed effects, standardized variables |  |  |  |  |  |  | 244 | 0.250* | 0.25 | regression_coefficient |  | 0.15 |  |  | * |  |  | p. 37 ✓ “AI Team (Single & Multiple) 0.417*** 0” | p. 13 ✓ “and usefulness (β = 0.250, p < .10)” |
| est_e3_2 | robustness | Table 6, col (6) Usefulness, row AI team (Single & Multiple) | OLS regression with individual and AI team data combined |  |  |  |  |  |  | 522 | 0.295** | 0.295 | regression_coefficient |  | 0.145 |  |  | ** |  |  | p. 42 ✓ “AI team (Single & Multiple) 0” |  |

*Why est_e3_1 is the main estimate:* This is the primary regression estimate for usefulness reported in the text.

### e4 — In Two professional tasks, Single-AI Team versus Human-Only Team on Overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e4_1 | main | Table 2, col (2) Overall, row Single-AI team | OLS regression distinguishing single and multiple AI conditions, with controls |  |  |  |  |  |  | 244 | 0.410** | 0.41 | regression_coefficient |  | 0.161 |  |  | ** |  |  | p. 38 ✓ “Single-AI team \| \| 0.410**” |  |

*Why est_e4_1 is the main estimate:* Primary estimate of the specific Single-AI condition effect from the main results table.

### e5 — In Two professional tasks, Single-AI Team versus Human-Only Team on Novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e5_1 | main | Table 2, col (4) Novelty, row Single-AI team | OLS regression distinguishing single and multiple AI conditions, with controls |  |  |  |  |  |  | 244 | 0.308* | 0.308 | regression_coefficient |  | 0.159 |  |  | * |  |  | p. 38 ✓ “Single-AI team \| \| 0.308*” |  |

*Why est_e5_1 is the main estimate:* Primary estimate of the specific Single-AI condition effect from the main results table.

### e6 — In Two professional tasks, Single-AI Team versus Human-Only Team on Usefulness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e6_1 | main | Table 2, col (6) Usefulness, row Single-AI team | OLS regression distinguishing single and multiple AI conditions, with controls |  |  |  |  |  |  | 244 | 0.198 | 0.198 | regression_coefficient |  | 0.162 |  |  |  |  |  | p. 38 ✓ “Single-AI team \| \| 0.198” |  |

*Why est_e6_1 is the main estimate:* Primary estimate of the specific Single-AI condition effect from the main results table.

### e7 — In Two professional tasks, Multiple-AI Team versus Human-Only Team on Overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e7_1 | main | Table 2, col (2) Overall, row Multiple-AI team | OLS regression distinguishing single and multiple AI conditions, with controls |  |  |  |  |  |  | 244 | 0.425** | 0.425 | regression_coefficient |  | 0.168 |  |  | ** |  |  | p. 38 ✓ “Multiple-AI team \| \| 0.425**” |  |

*Why est_e7_1 is the main estimate:* Primary estimate of the specific Multiple-AI condition effect from the main results table.

### e8 — In Two professional tasks, Multiple-AI Team versus Human-Only Team on Novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e8_1 | main | Table 2, col (4) Novelty, row Multiple-AI team | OLS regression distinguishing single and multiple AI conditions, with controls |  |  |  |  |  |  | 244 | 0.385** | 0.385 | regression_coefficient |  | 0.172 |  |  | ** |  |  | p. 38 ✓ “Multiple-AI team \| \| 0.385**” |  |

*Why est_e8_1 is the main estimate:* Primary estimate of the specific Multiple-AI condition effect from the main results table.

### e9 — In Two professional tasks, Multiple-AI Team versus Human-Only Team on Usefulness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e9_1 | main | Table 2, col (6) Usefulness, row Multiple-AI team | OLS regression distinguishing single and multiple AI conditions, with controls |  |  |  |  |  |  | 244 | 0.311* | 0.311 | regression_coefficient |  | 0.172 |  |  | * |  |  | p. 38 ✓ “Multiple-AI team \| \| 0.311*” |  |

*Why est_e9_1 is the main estimate:* Primary estimate of the specific Multiple-AI condition effect from the main results table.

### e10 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e10_1 | main | Table 3, col (2) Overall, row Multiple-AI team | OLS regression, only AI team sample, controls |  |  |  |  |  |  | 160 | -0.020 | -0.02 | regression_coefficient |  | 0.138 |  |  |  |  |  | p. 39 ✓ “Multiple-AI team \| \| -0.020” | p. 13 ✓ “the presence of multiple AIs did not substantially change the overall quality of outcomes (β = -0.020, p > .10)” |
| est_e10_2 | robustness | Table 4, col Overall Mean, row Multiple-AI | Bayesian linear regression, only AI team |  |  |  |  |  |  | 160 | -0.024 | -0.024 | regression_coefficient |  | 0.128 | [-0.273, 0.2] |  |  |  |  | p. 40 ✓ “Multiple-AI \| -0.024 \| 0.128 \| [-0.273, 0.200]” |  |
| est_e10_3 | robustness | text | Bayesian linear regression check from text |  |  |  |  |  |  | 160 | -0.072 | -0.072 | regression_coefficient |  |  | [-0.303, 0.169] |  |  |  |  | p. 13 ✓ “Mean = -0.072, CI = [-0.303, 0.169] for Overall” |  |

*Why est_e10_1 is the main estimate:* This is the primary regression estimate quoted in the text for comparing multiple AI vs single AI on overall.

### e11 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e11_1 | main | Table 3, col (4) Novelty, row Multiple-AI team | OLS regression, only AI team sample, controls |  |  |  |  |  |  | 160 | 0.052 | 0.052 | regression_coefficient |  | 0.139 |  |  |  |  |  | p. 39 ✓ “Multiple-AI team \| \| 0.052” | p. 13 ✓ “while there was a slight increase in novelty (β = 0.052, p > .10)” |
| est_e11_2 | robustness | Table 4, col Novelty Mean, row Multiple-AI | Bayesian linear regression, only AI team |  |  |  |  |  |  | 160 | 0.094 | 0.094 | regression_coefficient |  | 0.141 | [-0.17, 0.367] |  |  |  |  | p. 40 ✓ “0.094 \| 0.141 \| [-0.170, 0.367]” |  |
| est_e11_3 | robustness | text | Bayesian linear regression check from text |  |  |  |  |  |  | 160 | 0.025 | 0.025 | regression_coefficient |  |  | [-0.22, 0.262] |  |  |  |  | p. 13 ✓ “Mean = 0.025, CI = [-0.220, 0.262] for Novelty” |  |

*Why est_e11_1 is the main estimate:* This is the primary regression estimate quoted in the text for novelty.

### e12 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Usefulness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e12_1 | main | Table 3, col (6) Usefulness, row Multiple-AI team | OLS regression, only AI team sample, controls |  |  |  |  |  |  | 160 | 0.092 | 0.092 | regression_coefficient |  | 0.144 |  |  |  |  |  | p. 39 ✓ “Multiple-AI team \| \| 0.092” | p. 13 ✓ “and a more noticeable improvement in usefulness (β = 0.092, p > .10)” |
| est_e12_2 | robustness | Table 4, col Usefulness Mean, row Multiple-AI | Bayesian linear regression, only AI team |  |  |  |  |  |  | 160 | 0.065 | 0.065 | regression_coefficient |  | 0.115 | [-0.154, 0.296] |  |  |  |  | p. 40 ✓ “0.065 \| 0.115 \| [-0.154, 0.296]” |  |
| est_e12_3 | robustness | text | Bayesian linear regression check from text |  |  |  |  |  |  | 160 | 0.076 | 0.076 | regression_coefficient |  |  | [-0.184, 0.323] |  |  |  |  | p. 13 ✓ “Mean = 0.076, CI = [-0.184, 0.323] for Usefulness” |  |

*Why est_e12_1 is the main estimate:* This is the primary regression estimate quoted in the text for usefulness.

### e13 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Overall quality, for Team IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e13_1 | main | Table 5, col (1) Overall, row Multiple-AI team*Team IQ | Heterogeneity analysis with Team IQ interaction |  |  |  |  |  |  | 160 | 0.279* | 0.279 | interaction |  | 0.155 |  |  | * |  |  | p. 41 ✓ “Multiple-AI team*Team IQ \| 0.279*” | p. 15 ✓ “interaction between multiple AI units and team IQ had a notable positive impact on Overall (β = 0.279, p < .10)” |

*Why est_e13_1 is the main estimate:* Primary estimate of the interaction effect quoted in the text.

### e14 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Novelty, for Team IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e14_1 | main | Table 5, col (2) Novelty, row Multiple-AI team*Team IQ | Heterogeneity analysis with Team IQ interaction |  |  |  |  |  |  | 160 | 0.210 | 0.21 | interaction |  | 0.155 |  |  |  |  |  | p. 41 ✓ “Multiple-AI team*Team IQ 0.279* 0.210” |  |

*Why est_e14_1 is the main estimate:* Primary estimate of the interaction effect.

### e15 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Usefulness, for Team IQ.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e15_1 | main | Table 5, col (3) Usefulness, row Multiple-AI team*Team IQ | Heterogeneity analysis with Team IQ interaction |  |  |  |  |  |  | 160 | 0.243* | 0.243 | interaction |  | 0.147 |  |  | * |  |  | p. 41 ✓ “Multiple-AI team*Team IQ 0.279” | p. 15 ✓ “and Usefulness (β = 0.243, p < .10)” |

*Why est_e15_1 is the main estimate:* Primary estimate of the interaction effect quoted in the text.

### e16 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Overall quality, for Team size.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e16_1 | main | Table 5, col (4) Overall, row Multiple-AI team*Team size | Heterogeneity analysis with Team size interaction |  |  |  |  |  |  | 160 | 0.288** | 0.288 | interaction |  | 0.138 |  |  | ** |  |  | p. 41 ✓ “Multiple-AI team*Team size \| \| \| \| 0.288**” | p. 15 ✓ “enhancing Overall (β = 0.288, p < .05)” |

*Why est_e16_1 is the main estimate:* Primary estimate of the interaction effect quoted in the text.

### e17 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Novelty, for Team size.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e17_1 | main | Table 5, col (5) Novelty, row Multiple-AI team*Team size | Heterogeneity analysis with Team size interaction |  |  |  |  |  |  | 160 | 0.235* | 0.235 | interaction |  | 0.139 |  |  | * |  |  | p. 41 ✓ “Multiple-AI team*Team size 0.288** 0.235” | p. 15 ✓ “Novelty (β = 0.235, p < .10)” |

*Why est_e17_1 is the main estimate:* Primary estimate of the interaction effect quoted in the text.

### e18 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Usefulness, for Team size.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e18_1 | main | Table 5, col (6) Usefulness, row Multiple-AI team*Team size | Heterogeneity analysis with Team size interaction |  |  |  |  |  |  | 160 | 0.252* | 0.252 | interaction |  | 0.142 |  |  | * |  |  | p. 41 ✓ “Multiple-AI team*Team size 0.288** 0.235” | p. 15 ✓ “and Usefulness (β = 0.252, p < .10)” |

*Why est_e18_1 is the main estimate:* Primary estimate of the interaction effect quoted in the text.

### e19 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Overall quality, for Team familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e19_1 | main | Table 5, col (7) Overall, row Multiple-AI team*Team familiarity | Heterogeneity analysis with Team familiarity interaction |  |  |  |  |  |  | 160 | 0.248* | 0.248 | interaction |  | 0.145 |  |  | * |  |  | p. 41 ✓ “Multiple-AI team*Team familiarity \| \| \| \| \| \| \| 0.248*” | p. 16 ✓ “positive effects on Overall (β = 0.248, p < .10)” |

*Why est_e19_1 is the main estimate:* Primary estimate of the interaction effect quoted in the text.

### e20 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Novelty, for Team familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e20_1 | main | Table 5, col (8) Novelty, row Multiple-AI team*Team familiarity | Heterogeneity analysis with Team familiarity interaction |  |  |  |  |  |  | 160 | 0.275* | 0.275 | interaction |  | 0.14 |  |  | * |  |  | p. 41 ✓ “Multiple-AI team*Team familiarity 0.248* 0.275” | p. 16 ✓ “Novelty (β = 0.275, p < .10)” |

*Why est_e20_1 is the main estimate:* Primary estimate of the interaction effect quoted in the text.

### e21 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Usefulness, for Team familiarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e21_1 | main | Table 5, col (9) Usefulness, row Multiple-AI team*Team familiarity | Heterogeneity analysis with Team familiarity interaction |  |  |  |  |  |  | 160 | 0.278** | 0.278 | interaction |  | 0.139 |  |  | ** |  |  | p. 41 ✓ “Multiple-AI team*Team familiarity 0.248* 0.275” | p. 16 ✓ “and Usefulness (β = 0.278, p < .05)” |

*Why est_e21_1 is the main estimate:* Primary estimate of the interaction effect quoted in the text.

### e22 — In Two professional tasks, Individual-AI Pair versus Human-Only Team on Overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e22_1 | main | Table 6, col (2) Overall, row Individual-AI pair | OLS regression, Individual-AI pair vs human-only team baseline |  |  |  |  |  |  | 522 | -0.378** | -0.378 | regression_coefficient |  | 0.151 |  |  | ** |  |  | p. 42 ✓ “Individual-AI pair \| \| -0.378**” | p. 16 ✓ “with negative impacts on Overall (β = -0.378, p < .05)” |

*Why est_e22_1 is the main estimate:* Primary estimate of the effect of Individual-AI pair vs human-only team quoted in text.

### e23 — In Two professional tasks, Individual-AI Pair versus Human-Only Team on Novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e23_1 | main | Table 6, col (4) Novelty, row Individual-AI pair | OLS regression, Individual-AI pair vs human-only team baseline |  |  |  |  |  |  | 522 | -0.410*** | -0.41 | regression_coefficient |  | 0.153 |  |  | *** |  |  | p. 42 ✓ “Individual-AI pair -0.378** -0.410” | p. 16 ✓ “Novelty (β = -0.410, p < .01)” |

*Why est_e23_1 is the main estimate:* Primary estimate of the effect of Individual-AI pair vs human-only team quoted in text.

### e24 — In Two professional tasks, Individual-AI Pair versus Human-Only Team on Usefulness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e24_1 | main | Table 6, col (6) Usefulness, row Individual-AI pair | OLS regression, Individual-AI pair vs human-only team baseline |  |  |  |  |  |  | 522 | -0.438*** | -0.438 | regression_coefficient |  | 0.152 |  |  | *** |  |  | p. 42 ✓ “Individual-AI pair -0.378** -0.410” | p. 16 ✓ “and Usefulness (β = -0.438, p < .01)” |

*Why est_e24_1 is the main estimate:* Primary estimate of the effect of Individual-AI pair vs human-only team quoted in text.

### e25 — In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e25_1 | main | Table 12, col (2) Overall, row Individual-AI pair | CEM sample, Individual-AI vs AI team |  |  |  |  |  |  | 154 | -0.706*** | -0.706 | regression_coefficient |  | 0.208 |  |  | *** |  |  | p. 48 ✓ “Individual-AI pair \| \| -0.706***” |  |

*Why est_e25_1 is the main estimate:* Primary estimate comparing Individual-AI to AI team directly (CEM sample).

### e26 — In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e26_1 | main | Table 12, col (4) Novelty, row Individual-AI pair | CEM sample, Individual-AI vs AI team |  |  |  |  |  |  | 154 | -0.689*** | -0.689 | regression_coefficient |  | 0.211 |  |  | *** |  |  | p. 48 ✓ “Individual-AI pair -0.706*** -0.689” |  |

*Why est_e26_1 is the main estimate:* Primary estimate comparing Individual-AI to AI team directly (CEM sample).

### e27 — In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Usefulness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e27_1 | main | Table 12, col (6) Usefulness, row Individual-AI pair | CEM sample, Individual-AI vs AI team |  |  |  |  |  |  | 154 | -0.577*** | -0.577 | regression_coefficient |  | 0.218 |  |  | *** |  |  | p. 48 ✓ “Individual-AI pair -0.706” |  |

*Why est_e27_1 is the main estimate:* Primary estimate comparing Individual-AI to AI team directly (CEM sample).

### e28 — In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Task completion time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e28_1 | main | Table 7, col (1) Task Completion Time, row AI team | OLS regression for Task completion time, AI team vs human-only team |  |  |  |  |  |  | 235 | 0.037 | 0.037 | regression_coefficient |  | 0.068 |  |  |  |  |  | p. 43 ✓ “AI team \| 0.037” | p. 17 ✓ “The results indicate no significant difference in task completion time between AI teams and human-only teams (β = 0.037, p > .10).” |
| est_e28_2 | supporting | Table 7, col (3) Task Completion Time, row AI team | OLS regression for Task completion time with all conditions |  |  |  |  |  |  | 513 | 0.049 | 0.049 | regression_coefficient |  | 0.071 |  |  |  |  |  | p. 43 ✓ “AI team \| \| \| 0.049” |  |
| est_e28_3 | robustness | Table 8, col Task Completion Time Mean, row AI Team (Single & Multiple) | Bayesian linear regression check |  |  |  |  |  |  | 235 | 0.057 | 0.057 | regression_coefficient |  | 0.064 | [-0.083, 0.164] |  |  |  |  | p. 44 ✓ “AI Team (Single & Multiple) \| 0.057 \| 0.064 \| [-0.083, 0.164]” |  |

*Why est_e28_1 is the main estimate:* Primary estimate for task completion time effect quoted in text.

### e29 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Task completion time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e29_1 | main | Table 7, col (2) Task Completion Time, row Multiple-AI team | OLS regression for Task completion time, multiple vs single AI team |  |  |  |  |  |  | 156 | 0.128* | 0.128 | regression_coefficient |  | 0.068 |  |  | * |  |  | p. 43 ✓ “Multiple-AI team \| \| 0.128*” | p. 17 ✓ “The results suggest that multiple-AI teams take more time to complete tasks... (Model 2, β = 0.128, p < .10).” |

*Why est_e29_1 is the main estimate:* Primary estimate of multiple AI vs single AI on time quoted in text.

### e30 — In Two professional tasks, Individual-AI Pair versus Human-Only Team on Task completion time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e30_1 | main | Table 7, col (3) Task Completion Time, row Individual-AI pair | OLS regression for Task completion time, individual vs human-only team |  |  |  |  |  |  | 513 | -0.659*** | -0.659 | regression_coefficient |  | 0.069 |  |  | *** |  |  | p. 43 ✓ “Individual-AI pair \| \| \| -0.659***” | p. 18 ✓ “individual-AI pair condition demonstrated significantly higher efficiency, completing tasks in less time (Model 3, β = -0.659, p < .01” |

*Why est_e30_1 is the main estimate:* Primary estimate of individual vs human-only team on time quoted in text.

### e31 — In Two professional tasks, Individual-AI Pair versus Human-Only Team on Overall quality, for Control task completion time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e31_1 | main | Table 9, col (2) Overall, row Individual-AI pair | OLS regression controlling for task completion time |  |  |  |  |  |  | 513 | -0.153 | -0.153 | regression_coefficient |  | 0.163 |  |  |  |  |  | p. 45 ✓ “Individual-AI pair \| \| -0.153” | p. 18 ✓ “individual-AI pairs show no significant impacts on Overall (β = -0.153, p > .10)” |
| est_e31_2 | robustness | Table 10, panel bottom block, col Overall Mean, row Individual | Bayesian linear regression controlling for time |  |  |  |  |  |  | 513 | -0.196 | -0.196 | regression_coefficient |  | 0.171 | [-0.541, 0.133] |  |  |  |  | p. 46 ✓ “Individual \| -0.196 \| 0.171 \| [-0.541, 0.133]” |  |
| est_e31_3 | robustness | Table 11, col (2) Overall, row Individual-AI pair | CEM matched sample |  |  |  |  |  |  | 110 | -0.097 | -0.097 | regression_coefficient |  | 0.238 |  |  |  |  |  | p. 47 ✓ “Individual-AI pair \| \| -0.097” |  |

*Why est_e31_1 is the main estimate:* Primary estimate holding time constant quoted in the text.

### e32 — In Two professional tasks, Individual-AI Pair versus Human-Only Team on Novelty, for Control task completion time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e32_1 | main | Table 9, col (4) Novelty, row Individual-AI pair | OLS regression controlling for task completion time |  |  |  |  |  |  | 513 | -0.173 | -0.173 | regression_coefficient |  | 0.164 |  |  |  |  |  | p. 45 ✓ “Individual-AI pair -0.153 -0.173” | p. 18 ✓ “Novelty (β = -0.173, p > .10)” |
| est_e32_2 | robustness | Table 10, panel bottom block, col Novelty Mean, row Individual | Bayesian linear regression controlling for time |  |  |  |  |  |  | 513 | -0.175 | -0.175 | regression_coefficient |  | 0.163 | [-0.49, 0.142] |  |  |  |  | p. 46 ✓ “-0.175 \| 0.163 \| [-0.490, 0.142]” |  |
| est_e32_3 | robustness | Table 11, col (4) Novelty, row Individual-AI pair | CEM matched sample |  |  |  |  |  |  | 110 | -0.126 | -0.126 | regression_coefficient |  | 0.252 |  |  |  |  |  | p. 47 ✓ “Individual-AI pair -0.097 -0.126” |  |

*Why est_e32_1 is the main estimate:* Primary estimate holding time constant quoted in the text.

### e33 — In Two professional tasks, Individual-AI Pair versus Human-Only Team on Usefulness, for Control task completion time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e33_1 | main | Table 9, col (6) Usefulness, row Individual-AI pair | OLS regression controlling for task completion time |  |  |  |  |  |  | 513 | -0.188 | -0.188 | regression_coefficient |  | 0.163 |  |  |  |  |  | p. 45 ✓ “Individual-AI pair -0.153” | p. 18 ✓ “and Usefulness (β = -0.188, p > .10)” |
| est_e33_2 | robustness | Table 10, panel bottom block, col Usefulness Mean, row Individual | Bayesian linear regression controlling for time |  |  |  |  |  |  | 513 | -0.200 | -0.2 | regression_coefficient |  | 0.154 | [-0.504, 0.103] |  |  |  |  | p. 46 ✓ “-0.200 \| 0.154 \| [-0.504, 0.103]” |  |
| est_e33_3 | robustness | Table 11, col (6) Usefulness, row Individual-AI pair | CEM matched sample |  |  |  |  |  |  | 110 | -0.184 | -0.184 | regression_coefficient |  | 0.248 |  |  |  |  |  | p. 47 ✓ “Individual-AI pair -0.097 -0.126” |  |

*Why est_e33_1 is the main estimate:* Primary estimate holding time constant quoted in the text.

### e34 — In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Overall quality, for Control task completion time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e34_1 | main | Table 9, col (2) Overall, row AI team (Single & Multiple) | OLS regression controlling for task completion time |  |  |  |  |  |  | 513 | 0.422*** | 0.422 | regression_coefficient |  | 0.144 |  |  | *** |  |  | p. 45 ✓ “AI team (Single & Multiple) \| \| 0.422***” | p. 18 ✓ “While AI teams (single- and multiple-AI conditions) still shows significant positive impacts on Overall (β = 0.422, p < .01)” |
| est_e34_2 | robustness | Table 10, panel top block, col Overall Mean, row AI team (Single & Multiple) | Bayesian linear regression controlling for time (model 1) |  |  |  |  |  |  | 513 | 0.489 | 0.489 | regression_coefficient |  | 0.132 | [0.244, 0.754] |  |  |  |  | p. 46 ✓ “AI team (Single & Multiple) \| 0.489 \| 0.132 \| [0.244, 0.754]” |  |
| est_e34_3 | robustness | Table 10, panel bottom block, col Overall Mean, row AI team (Single & Multiple) | Bayesian linear regression controlling for time (model 2) |  |  |  |  |  |  | 513 | 0.387 | 0.387 | regression_coefficient |  | 0.162 | [0.067, 0.701] |  |  |  |  | p. 46 ✓ “AI team (Single & Multiple) \| 0.387 \| 0.162 \| [0.067, 0.701]” |  |

*Why est_e34_1 is the main estimate:* Primary estimate holding time constant quoted in the text.

### e35 — In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Novelty, for Control task completion time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e35_1 | main | Table 9, col (4) Novelty, row AI team (Single & Multiple) | OLS regression controlling for task completion time |  |  |  |  |  |  | 513 | 0.372** | 0.372 | regression_coefficient |  | 0.147 |  |  | ** |  |  | p. 45 ✓ “AI team (Single & Multiple) 0.422*** 0.372” | p. 18 ✓ “Novelty (β = 0.372, p > .05)” |
| est_e35_2 | robustness | Table 10, panel top block, col Novelty Mean, row AI team (Single & Multiple) | Bayesian linear regression controlling for time (model 1) |  |  |  |  |  |  | 513 | 0.484 | 0.484 | regression_coefficient |  | 0.143 | [0.191, 0.765] |  |  |  |  | p. 46 ✓ “0.484 \| 0.143 \| [0.191, 0.765]” |  |
| est_e35_3 | robustness | Table 10, panel bottom block, col Novelty Mean, row AI team (Single & Multiple) | Bayesian linear regression controlling for time (model 2) |  |  |  |  |  |  | 513 | 0.347 | 0.347 | regression_coefficient |  | 0.158 | [0.041, 0.673] |  |  |  |  | p. 46 ✓ “0.347 \| 0.158 \| [0.041, 0.673]” |  |

*Why est_e35_1 is the main estimate:* Primary estimate holding time constant quoted in the text.

### e36 — In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Usefulness, for Control task completion time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e36_1 | main | Table 9, col (6) Usefulness, row AI team (Single & Multiple) | OLS regression controlling for task completion time |  |  |  |  |  |  | 513 | 0.251* | 0.251 | regression_coefficient |  | 0.145 |  |  | * |  |  | p. 45 ✓ “AI team (Single & Multiple) 0.422” | p. 18 ✓ “and Usefulness (β = 0.251, p < .10)” |
| est_e36_2 | robustness | Table 10, panel top block, col Usefulness Mean, row AI team (Single & Multiple) | Bayesian linear regression controlling for time (model 1) |  |  |  |  |  |  | 513 | 0.357 | 0.357 | regression_coefficient |  | 0.13 | [0.1, 0.615] |  |  |  |  | p. 46 ✓ “0.357 \| 0.130 \| [0.100, 0.615]” |  |
| est_e36_3 | robustness | Table 10, panel bottom block, col Usefulness Mean, row AI team (Single & Multiple) | Bayesian linear regression controlling for time (model 2) |  |  |  |  |  |  | 513 | 0.226 | 0.226 | regression_coefficient |  | 0.169 | [-0.096, 0.537] |  |  |  |  | p. 46 ✓ “0.226 \| 0.169 \| [-0.096, 0.537]” |  |

*Why est_e36_1 is the main estimate:* Primary estimate holding time constant quoted in the text.

### e37 — In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Team Coordination, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e37_1 | main | Table 16, col (2) Team Coordination, row AI team (Single & Multiple) | OLS regression, Team Process, AI team vs Human-only team |  |  |  |  |  |  | 122 | 0.010 | 0.01 | regression_coefficient |  | 0.124 |  |  |  |  |  | p. 52 ✓ “AI team (Single & Multiple) \| \| 0.010” | p. 20 ✓ “team coordination (β = 0.010, p > .10)” |

*Why est_e37_1 is the main estimate:* Primary estimate of the effect of AI on team coordination quoted in text.

### e38 — In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Team Potency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e38_1 | main | Table 16, col (4) Team Potency, row AI team (Single & Multiple) | OLS regression, Team Process, AI team vs Human-only team |  |  |  |  |  |  | 122 | 0.313** | 0.313 | regression_coefficient |  | 0.149 |  |  | ** |  |  | p. 52 ✓ “AI team (Single & Multiple) 0.010 0.313” | p. 20 ✓ “team potency (β = 0.313, p < .05)” |

*Why est_e38_1 is the main estimate:* Primary estimate of the effect of AI on team potency quoted in text.

### e39 — In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Team Information Elaboration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e39_1 | main | Table 16, col (6) Team Information Elaboration, row AI team (Single & Multiple) | OLS regression, Team Process, AI team vs Human-only team |  |  |  |  |  |  | 122 | 0.105 | 0.105 | regression_coefficient |  | 0.126 |  |  |  |  |  | p. 52 ✓ “AI team (Single & Multiple) 0.010” | p. 20 ✓ “and team information elaboration (β = 0.105, p > .10)” |

*Why est_e39_1 is the main estimate:* Primary estimate of the effect of AI on team information elaboration quoted in text.

### e40 — In Two professional tasks, AI Team (Single & Multiple) versus Human-Only Team on Team Satisfaction, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e40_1 | main | Table 16, col (8) Team Satisfaction, row AI team (Single & Multiple) | OLS regression, Team Process, AI team vs Human-only team |  |  |  |  |  |  | 122 | 0.266* | 0.266 | regression_coefficient |  | 0.149 |  |  | * |  |  | p. 52 ✓ “AI team (Single & Multiple) 0” | p. 20 ✓ “and team satisfaction (β = 0.266, p < .10)” |

*Why est_e40_1 is the main estimate:* Primary estimate of the effect of AI on team satisfaction quoted in text.

### e41 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Team Coordination, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e41_1 | main | Table 17, col (2) Team Coordination, row Multiple-AI team | OLS regression, Team Process, only AI teams |  |  |  |  |  |  | 80 | -0.021 | -0.021 | regression_coefficient |  | 0.134 |  |  |  |  |  | p. 53 ✓ “Multiple-AI team \| \| -0.021” |  |

*Why est_e41_1 is the main estimate:* Primary estimate of difference between multiple AI and single AI for team coordination.

### e42 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Team Potency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e42_1 | main | Table 17, col (4) Team Potency, row Multiple-AI team | OLS regression, Team Process, only AI teams |  |  |  |  |  |  | 80 | -0.074 | -0.074 | regression_coefficient |  | 0.128 |  |  |  |  |  | p. 53 ✓ “Multiple-AI team \| \| \| \| -0.074” |  |

*Why est_e42_1 is the main estimate:* Primary estimate of difference between multiple AI and single AI for team potency.

### e43 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Team Information Elaboration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e43_1 | main | Table 17, col (6) Team Information Elaboration, row Multiple-AI team | OLS regression, Team Process, only AI teams |  |  |  |  |  |  | 80 | -0.003 | -0.003 | regression_coefficient |  | 0.125 |  |  |  |  |  | p. 53 ✓ “Multiple-AI team \| \| \| \| \| \| -0.003” |  |

*Why est_e43_1 is the main estimate:* Primary estimate of difference between multiple AI and single AI for team information elaboration.

### e44 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Team Satisfaction, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e44_1 | main | Table 17, col (8) Team Satisfaction, row Multiple-AI team | OLS regression, Team Process, only AI teams |  |  |  |  |  |  | 80 | 0.031 | 0.031 | regression_coefficient |  | 0.141 |  |  |  |  |  | p. 53 ✓ “Multiple-AI team \| \| \| \| \| \| \| \| 0.031” |  |

*Why est_e44_1 is the main estimate:* Primary estimate of difference between multiple AI and single AI for team satisfaction.

### e45 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Relative distribution of Overall quality, for full sample.

*No estimate mapped.*

### e46 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Relative distribution of Novelty, for full sample.

*No estimate mapped.*

### e47 — In Two professional tasks, Multiple-AI Team versus Single-AI Team on Relative distribution of Usefulness, for full sample.

*No estimate mapped.*

### e48 — In Two professional tasks, Individual-AI Pair versus Human-Only Team on Relative distribution of Overall quality, for full sample.

*No estimate mapped.*

### e49 — In Two professional tasks, Individual-AI Pair versus Human-Only Team on Relative distribution of Novelty, for full sample.

*No estimate mapped.*

### e50 — In Two professional tasks, Individual-AI Pair versus Human-Only Team on Relative distribution of Usefulness, for full sample.

*No estimate mapped.*

### e51 — In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Relative distribution of Overall quality, for full sample.

*No estimate mapped.*

### e52 — In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Relative distribution of Novelty, for full sample.

*No estimate mapped.*

### e53 — In Two professional tasks, Individual-AI Pair versus AI Team (Single & Multiple) on Relative distribution of Usefulness, for full sample.

*No estimate mapped.*

### Estimands without a number

- e45: The exhibits are relative distribution density plots (Figures) without exact numeric point estimates for the treatment effects.
- e46: The exhibits are relative distribution density plots (Figures) without exact numeric point estimates for the treatment effects.
- e47: The exhibits are relative distribution density plots (Figures) without exact numeric point estimates for the treatment effects.
- e48: The exhibits are relative distribution density plots (Figures) without exact numeric point estimates for the treatment effects.
- e49: The exhibits are relative distribution density plots (Figures) without exact numeric point estimates for the treatment effects.
- e50: The exhibits are relative distribution density plots (Figures) without exact numeric point estimates for the treatment effects.
- e51: The exhibits are relative distribution density plots (Figures) without exact numeric point estimates for the treatment effects.
- e52: The exhibits are relative distribution density plots (Figures) without exact numeric point estimates for the treatment effects.
- e53: The exhibits are relative distribution density plots (Figures) without exact numeric point estimates for the treatment effects.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Task Outcomes, Total Overall row: Descriptive means of outcomes by condition
- Table 3, Task Outcomes, Total Overall row: Descriptive means of outcomes for Individual-AI pair
- Table 13, (1) Overall column, Total prompt length row: Correlational effect of Total prompt length on Overall
- Table 13, (2) Novelty column, Total prompt length row: Correlational effect of Total prompt length on Novelty
- Table 13, (3) Usefulness column, Total prompt length row: Correlational effect of Total prompt length on Usefulness
- Table 13, (4) Overall column, Total interaction round row: Correlational effect of Total interaction round on Overall
- Table 13, (5) Novelty column, Total interaction round row: Correlational effect of Total interaction round on Novelty
- Table 13, (6) Usefulness column, Total interaction round row: Correlational effect of Total interaction round on Usefulness
- Table 13, (7) Overall column, Human input row: Correlational effect of Human input on Overall
- Table 13, (8) Novelty column, Human input row: Correlational effect of Human input on Novelty
- Table 13, (9) Usefulness column, Human input row: Correlational effect of Human input on Usefulness
- Table 14, Average prompt length row across columns: Correlational effect of Average prompt length on outcomes
- Table 14, Average interaction round row across columns: Correlational effect of Average interaction round on outcomes
- Table 14, Human input_Top50 row across columns: Correlational effect of Human input_Top50 on outcomes
- Table 15, Gini of prompt length row across columns: Correlational effect of Gini of prompt length on outcomes
- Table 15, Gini of interaction round row across columns: Correlational effect of Gini of interaction round on outcomes

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 8 ✓) |
| experimental_design | "across_person" (p. 9 ✓) |
| unit_of_analysis | "team" (p. 10 ✗) |
| data_source | ["experimental_data"] (p. 8 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 574 (p. 11 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | ["productivity", "substitute_complement"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study consists of two experiments: one assessing AI in teams (435 participants in 122 teams) and one assessing individuals with AI (139 participants). Total sample size is 574." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "content generating tasks and a strategy development task" |
| task_label | "other" [proposed: content generation and strategy development] (p. 9 ✓) |
| soc_major_group | "13" (p. 8 ✗) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Participants completed two distinct professional tasks (content generation and strategy development) that were evaluated by judges." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-Only Team" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "working professionals spanning various industries such as marketing, operations, technology research, and general management, in addition to college students" (p. 8 ✗) |
| sample_population_type | "other" [proposed: mixed professionals and students] (p. 8 ✗) |
| sample_expertise | "mixed" (p. 8 ✗) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["unspecified"] (p. 8 ✓) |
| n_arm | 142 (p. 26 ✓) |
| arm_description | "Operated without AI assistance to collaboratively complete the tasks." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null (p. 9 ✓) |
| ai_role | "none" (p. 9 ✓) |
| is_agentic | null (p. 9 ✓) |
| ai_measure | null (p. 9 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Single-AI Team" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "working professionals spanning various industries such as marketing, operations, technology research, and general management, in addition to college students" (p. 8 ✗) |
| sample_population_type | "other" [proposed: mixed professionals and students] (p. 8 ✗) |
| sample_expertise | "mixed" (p. 8 ✗) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["unspecified"] (p. 8 ✓) |
| n_arm | 150 (p. 26 ✓) |
| arm_description | "Provided with only a single ChatGPT 4.0 touchpoint for the entire team." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4.0" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Multiple-AI Team" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "working professionals spanning various industries such as marketing, operations, technology research, and general management, in addition to college students" (p. 8 ✗) |
| sample_population_type | "other" [proposed: mixed professionals and students] (p. 8 ✗) |
| sample_expertise | "mixed" (p. 8 ✗) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["unspecified"] (p. 8 ✓) |
| n_arm | 143 (p. 26 ✓) |
| arm_description | "Provided with as many ChatGPT 4.0 touchpoints as there were team members." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4.0" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI Team (Single & Multiple)" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "working professionals spanning various industries such as marketing, operations, technology research, and general management, in addition to college students" (p. 8 ✗) |
| sample_population_type | "other" [proposed: mixed professionals and students] (p. 8 ✗) |
| sample_expertise | "mixed" (p. 8 ✗) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["unspecified"] (p. 8 ✓) |
| n_arm | 293 (p. 11 ✓) |
| arm_description | "Provided with at least one ChatGPT 4.0 touchpoint (pooled condition)." (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4.0" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Individual-AI Pair" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "cohort of 139 participants" (p. 11 ✓) |
| sample_population_type | "other" [proposed: mixed professionals and students] (p. 11 ✓) |
| sample_expertise | "mixed" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["unspecified"] (p. 11 ✓) |
| n_arm | 139 (p. 11 ✓) |
| arm_description | "Individual participants working with a single ChatGPT 4.0 touchpoint." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4.0" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

## The assembled record and its checks

1 task(s), 5 arm(s), 98 result row(s) (31 reference-arm rows, 75 marked main). Quotes found: 227/243.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (2) Overall, row AI Team (Single & Multiple) |
| T1 | T3 | C | Overall quality | full sample |  | main | ✓ |  |  |  | 0.417*** | 0.148 | *** | Table 1, col (2) Overall, row AI Team (Single & Multiple) |
| T1 | T3 | C | Overall quality | full sample |  | robustness |  |  |  |  | 0.463*** | 0.144 | *** | Table 6, col (2) Overall, row AI team (Single & Multiple) |
| T1 | C |  | Novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (4) Novelty, row AI Team (Single & Multiple) |
| T1 | T3 | C | Novelty | full sample |  | main | ✓ |  |  |  | 0.344** | 0.15 | ** | Table 1, col (4) Novelty, row AI Team (Single & Multiple) |
| T1 | T3 | C | Novelty | full sample |  | robustness |  |  |  |  | 0.411*** | 0.145 | *** | Table 6, col (4) Novelty, row AI team (Single & Multiple) |
| T1 | C |  | Usefulness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (6) Usefulness, row AI Team (Single & Multiple) |
| T1 | T3 | C | Usefulness | full sample |  | main | ✓ |  |  |  | 0.250* | 0.15 | * | Table 1, col (6) Usefulness, row AI Team (Single & Multiple) |
| T1 | T3 | C | Usefulness | full sample |  | robustness |  |  |  |  | 0.295** | 0.145 | ** | Table 6, col (6) Usefulness, row AI team (Single & Multiple) |
| T1 | T1 | C | Overall quality | full sample |  | main | ✓ |  |  |  | 0.410** | 0.161 | ** | Table 2, col (2) Overall, row Single-AI team |
| T1 | T1 | C | Novelty | full sample |  | main | ✓ |  |  |  | 0.308* | 0.159 | * | Table 2, col (4) Novelty, row Single-AI team |
| T1 | T1 | C | Usefulness | full sample |  | main | ✓ |  |  |  | 0.198 | 0.162 |  | Table 2, col (6) Usefulness, row Single-AI team |
| T1 | T2 | C | Overall quality | full sample |  | main | ✓ |  |  |  | 0.425** | 0.168 | ** | Table 2, col (2) Overall, row Multiple-AI team |
| T1 | T2 | C | Novelty | full sample |  | main | ✓ |  |  |  | 0.385** | 0.172 | ** | Table 2, col (4) Novelty, row Multiple-AI team |
| T1 | T2 | C | Usefulness | full sample |  | main | ✓ |  |  |  | 0.311* | 0.172 | * | Table 2, col (6) Usefulness, row Multiple-AI team |
| T1 | T1 |  | Overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (2) Overall, row Multiple-AI team |
| T1 | T2 | T1 | Overall quality | full sample |  | main | ✓ |  |  |  | -0.020 | 0.138 |  | Table 3, col (2) Overall, row Multiple-AI team |
| T1 | T2 | T1 | Overall quality | full sample |  | robustness |  |  |  |  | -0.024 | 0.128 |  | Table 4, col Overall Mean, row Multiple-AI |
| T1 | T2 | T1 | Overall quality | full sample |  | robustness |  |  |  |  | -0.072 |  |  | text |
| T1 | T1 |  | Novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (4) Novelty, row Multiple-AI team |
| T1 | T2 | T1 | Novelty | full sample |  | main | ✓ |  |  |  | 0.052 | 0.139 |  | Table 3, col (4) Novelty, row Multiple-AI team |
| T1 | T2 | T1 | Novelty | full sample |  | robustness |  |  |  |  | 0.094 | 0.141 |  | Table 4, col Novelty Mean, row Multiple-AI |
| T1 | T2 | T1 | Novelty | full sample |  | robustness |  |  |  |  | 0.025 |  |  | text |
| T1 | T1 |  | Usefulness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (6) Usefulness, row Multiple-AI team |
| T1 | T2 | T1 | Usefulness | full sample |  | main | ✓ |  |  |  | 0.092 | 0.144 |  | Table 3, col (6) Usefulness, row Multiple-AI team |
| T1 | T2 | T1 | Usefulness | full sample |  | robustness |  |  |  |  | 0.065 | 0.115 |  | Table 4, col Usefulness Mean, row Multiple-AI |
| T1 | T2 | T1 | Usefulness | full sample |  | robustness |  |  |  |  | 0.076 |  |  | text |
| T1 | T1 |  | Overall quality | Team IQ |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Overall, row Multiple-AI team*Team IQ |
| T1 | T2 | T1 | Overall quality | Team IQ |  | main | ✓ |  |  |  | 0.279* | 0.155 | * | Table 5, col (1) Overall, row Multiple-AI team*Team IQ |
| T1 | T1 |  | Novelty | Team IQ |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Novelty, row Multiple-AI team*Team IQ |
| T1 | T2 | T1 | Novelty | Team IQ |  | main | ✓ |  |  |  | 0.210 | 0.155 |  | Table 5, col (2) Novelty, row Multiple-AI team*Team IQ |
| T1 | T1 |  | Usefulness | Team IQ |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Usefulness, row Multiple-AI team*Team IQ |
| T1 | T2 | T1 | Usefulness | Team IQ |  | main | ✓ |  |  |  | 0.243* | 0.147 | * | Table 5, col (3) Usefulness, row Multiple-AI team*Team IQ |
| T1 | T1 |  | Overall quality | Team size |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (4) Overall, row Multiple-AI team*Team size |
| T1 | T2 | T1 | Overall quality | Team size |  | main | ✓ |  |  |  | 0.288** | 0.138 | ** | Table 5, col (4) Overall, row Multiple-AI team*Team size |
| T1 | T1 |  | Novelty | Team size |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (5) Novelty, row Multiple-AI team*Team size |
| T1 | T2 | T1 | Novelty | Team size |  | main | ✓ |  |  |  | 0.235* | 0.139 | * | Table 5, col (5) Novelty, row Multiple-AI team*Team size |
| T1 | T1 |  | Usefulness | Team size |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (6) Usefulness, row Multiple-AI team*Team size |
| T1 | T2 | T1 | Usefulness | Team size |  | main | ✓ |  |  |  | 0.252* | 0.142 | * | Table 5, col (6) Usefulness, row Multiple-AI team*Team size |
| T1 | T1 |  | Overall quality | Team familiarity |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (7) Overall, row Multiple-AI team*Team familiarity |
| T1 | T2 | T1 | Overall quality | Team familiarity |  | main | ✓ |  |  |  | 0.248* | 0.145 | * | Table 5, col (7) Overall, row Multiple-AI team*Team familiarity |
| T1 | T1 |  | Novelty | Team familiarity |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (8) Novelty, row Multiple-AI team*Team familiarity |
| T1 | T2 | T1 | Novelty | Team familiarity |  | main | ✓ |  |  |  | 0.275* | 0.14 | * | Table 5, col (8) Novelty, row Multiple-AI team*Team familiarity |
| T1 | T1 |  | Usefulness | Team familiarity |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (9) Usefulness, row Multiple-AI team*Team familiarity |
| T1 | T2 | T1 | Usefulness | Team familiarity |  | main | ✓ |  |  |  | 0.278** | 0.139 | ** | Table 5, col (9) Usefulness, row Multiple-AI team*Team familiarity |
| T1 | T4 | C | Overall quality | full sample |  | main | ✓ |  |  |  | -0.378** | 0.151 | ** | Table 6, col (2) Overall, row Individual-AI pair |
| T1 | T4 | C | Novelty | full sample |  | main | ✓ |  |  |  | -0.410*** | 0.153 | *** | Table 6, col (4) Novelty, row Individual-AI pair |
| T1 | T4 | C | Usefulness | full sample |  | main | ✓ |  |  |  | -0.438*** | 0.152 | *** | Table 6, col (6) Usefulness, row Individual-AI pair |
| T1 | T3 |  | Overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (2) Overall, row Individual-AI pair |
| T1 | T4 | T3 | Overall quality | full sample |  | main | ✓ |  |  |  | -0.706*** | 0.208 | *** | Table 12, col (2) Overall, row Individual-AI pair |
| T1 | T3 |  | Novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (4) Novelty, row Individual-AI pair |
| T1 | T4 | T3 | Novelty | full sample |  | main | ✓ |  |  |  | -0.689*** | 0.211 | *** | Table 12, col (4) Novelty, row Individual-AI pair |
| T1 | T3 |  | Usefulness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (6) Usefulness, row Individual-AI pair |
| T1 | T4 | T3 | Usefulness | full sample |  | main | ✓ |  |  |  | -0.577*** | 0.218 | *** | Table 12, col (6) Usefulness, row Individual-AI pair |
| T1 | C |  | Task completion time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Task Completion Time, row AI team |
| T1 | T3 | C | Task completion time | full sample |  | main | ✓ |  |  |  | 0.037 | 0.068 |  | Table 7, col (1) Task Completion Time, row AI team |
| T1 | T3 | C | Task completion time | full sample |  | supporting |  |  |  |  | 0.049 | 0.071 |  | Table 7, col (3) Task Completion Time, row AI team |
| T1 | T3 | C | Task completion time | full sample |  | robustness |  |  |  |  | 0.057 | 0.064 |  | Table 8, col Task Completion Time Mean, row AI Team (Single & Multiple) |
| T1 | T1 |  | Task completion time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (2) Task Completion Time, row Multiple-AI team |
| T1 | T2 | T1 | Task completion time | full sample |  | main | ✓ |  |  |  | 0.128* | 0.068 | * | Table 7, col (2) Task Completion Time, row Multiple-AI team |
| T1 | T4 | C | Task completion time | full sample |  | main | ✓ |  |  |  | -0.659*** | 0.069 | *** | Table 7, col (3) Task Completion Time, row Individual-AI pair |
| T1 | C |  | Overall quality | Control task completion time |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (2) Overall, row Individual-AI pair |
| T1 | T4 | C | Overall quality | Control task completion time |  | main | ✓ |  |  |  | -0.153 | 0.163 |  | Table 9, col (2) Overall, row Individual-AI pair |
| T1 | T4 | C | Overall quality | Control task completion time |  | robustness |  |  |  |  | -0.196 | 0.171 |  | Table 10, panel bottom block, col Overall Mean, row Individual |
| T1 | T4 | C | Overall quality | Control task completion time |  | robustness |  |  |  |  | -0.097 | 0.238 |  | Table 11, col (2) Overall, row Individual-AI pair |
| T1 | C |  | Novelty | Control task completion time |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (4) Novelty, row Individual-AI pair |
| T1 | T4 | C | Novelty | Control task completion time |  | main | ✓ |  |  |  | -0.173 | 0.164 |  | Table 9, col (4) Novelty, row Individual-AI pair |
| T1 | T4 | C | Novelty | Control task completion time |  | robustness |  |  |  |  | -0.175 | 0.163 |  | Table 10, panel bottom block, col Novelty Mean, row Individual |
| T1 | T4 | C | Novelty | Control task completion time |  | robustness |  |  |  |  | -0.126 | 0.252 |  | Table 11, col (4) Novelty, row Individual-AI pair |
| T1 | C |  | Usefulness | Control task completion time |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (6) Usefulness, row Individual-AI pair |
| T1 | T4 | C | Usefulness | Control task completion time |  | main | ✓ |  |  |  | -0.188 | 0.163 |  | Table 9, col (6) Usefulness, row Individual-AI pair |
| T1 | T4 | C | Usefulness | Control task completion time |  | robustness |  |  |  |  | -0.200 | 0.154 |  | Table 10, panel bottom block, col Usefulness Mean, row Individual |
| T1 | T4 | C | Usefulness | Control task completion time |  | robustness |  |  |  |  | -0.184 | 0.248 |  | Table 11, col (6) Usefulness, row Individual-AI pair |
| T1 | T3 | C | Overall quality | Control task completion time |  | main | ✓ |  |  |  | 0.422*** | 0.144 | *** | Table 9, col (2) Overall, row AI team (Single & Multiple) |
| T1 | T3 | C | Overall quality | Control task completion time |  | robustness |  |  |  |  | 0.489 | 0.132 |  | Table 10, panel top block, col Overall Mean, row AI team (Single & Multiple) |
| T1 | T3 | C | Overall quality | Control task completion time |  | robustness |  |  |  |  | 0.387 | 0.162 |  | Table 10, panel bottom block, col Overall Mean, row AI team (Single & Multiple) |
| T1 | T3 | C | Novelty | Control task completion time |  | main | ✓ |  |  |  | 0.372** | 0.147 | ** | Table 9, col (4) Novelty, row AI team (Single & Multiple) |
| T1 | T3 | C | Novelty | Control task completion time |  | robustness |  |  |  |  | 0.484 | 0.143 |  | Table 10, panel top block, col Novelty Mean, row AI team (Single & Multiple) |
| T1 | T3 | C | Novelty | Control task completion time |  | robustness |  |  |  |  | 0.347 | 0.158 |  | Table 10, panel bottom block, col Novelty Mean, row AI team (Single & Multiple) |
| T1 | T3 | C | Usefulness | Control task completion time |  | main | ✓ |  |  |  | 0.251* | 0.145 | * | Table 9, col (6) Usefulness, row AI team (Single & Multiple) |
| T1 | T3 | C | Usefulness | Control task completion time |  | robustness |  |  |  |  | 0.357 | 0.13 |  | Table 10, panel top block, col Usefulness Mean, row AI team (Single & Multiple) |
| T1 | T3 | C | Usefulness | Control task completion time |  | robustness |  |  |  |  | 0.226 | 0.169 |  | Table 10, panel bottom block, col Usefulness Mean, row AI team (Single & Multiple) |
| T1 | C |  | Team Coordination | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 16, col (2) Team Coordination, row AI team (Single & Multiple) |
| T1 | T3 | C | Team Coordination | full sample |  | main | ✓ |  |  |  | 0.010 | 0.124 |  | Table 16, col (2) Team Coordination, row AI team (Single & Multiple) |
| T1 | C |  | Team Potency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 16, col (4) Team Potency, row AI team (Single & Multiple) |
| T1 | T3 | C | Team Potency | full sample |  | main | ✓ |  |  |  | 0.313** | 0.149 | ** | Table 16, col (4) Team Potency, row AI team (Single & Multiple) |
| T1 | C |  | Team Information Elaboration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 16, col (6) Team Information Elaboration, row AI team (Single & Multiple) |
| T1 | T3 | C | Team Information Elaboration | full sample |  | main | ✓ |  |  |  | 0.105 | 0.126 |  | Table 16, col (6) Team Information Elaboration, row AI team (Single & Multiple) |
| T1 | C |  | Team Satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 16, col (8) Team Satisfaction, row AI team (Single & Multiple) |
| T1 | T3 | C | Team Satisfaction | full sample |  | main | ✓ |  |  |  | 0.266* | 0.149 | * | Table 16, col (8) Team Satisfaction, row AI team (Single & Multiple) |
| T1 | T1 |  | Team Coordination | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 17, col (2) Team Coordination, row Multiple-AI team |
| T1 | T2 | T1 | Team Coordination | full sample |  | main | ✓ |  |  |  | -0.021 | 0.134 |  | Table 17, col (2) Team Coordination, row Multiple-AI team |
| T1 | T1 |  | Team Potency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 17, col (4) Team Potency, row Multiple-AI team |
| T1 | T2 | T1 | Team Potency | full sample |  | main | ✓ |  |  |  | -0.074 | 0.128 |  | Table 17, col (4) Team Potency, row Multiple-AI team |
| T1 | T1 |  | Team Information Elaboration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 17, col (6) Team Information Elaboration, row Multiple-AI team |
| T1 | T2 | T1 | Team Information Elaboration | full sample |  | main | ✓ |  |  |  | -0.003 | 0.125 |  | Table 17, col (6) Team Information Elaboration, row Multiple-AI team |
| T1 | T1 |  | Team Satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 17, col (8) Team Satisfaction, row Multiple-AI team |
| T1 | T2 | T1 | Team Satisfaction | full sample |  | main | ✓ |  |  |  | 0.031 | 0.141 |  | Table 17, col (8) Team Satisfaction, row Multiple-AI team |

### Checks: 25 failing, 329 warnings

- **fail** `study.unit_of_analysis` quote_not_found: quote not found in the PDF text (p. 10): "dataset comprised 244 observational samples from 122 teams"
- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 26): "teams operated without AI assistance to collaboratively complete the tasks"
- **fail** `tasks[0].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].arms[3].sample_population` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].arms[3].sample_population_type` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `tasks[0].arms[3].sample_expertise` quote_not_found: quote not found in the PDF text (p. 8): "working professionals spanning various industries such as marketing, operations, technology research, and general manage"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 574 does not appear in its quote
- **fail** `tasks[0].arms[3].n_arm` number_not_in_quote: n_arm = 293 does not appear in its quote
- **fail** `tasks[0].results[8].effect:effect_value` number_not_in_quote: effect_value = 0.295 does not appear in its quote
- **fail** `tasks[0].results[53].effect:effect_value` number_not_in_quote: effect_value = -0.577 does not appear in its quote
- **fail** `tasks[0].results[72].effect:effect_value` number_not_in_quote: effect_value = -0.184 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 867 exceeds sample_size 574
- **fail** `estimates[est_e34_3]` source_cell_mismatch: effect 0.387 is not printed in the cited cell “0.489” (Table 10, row “AI team (Single & Multiple)”, column “Overall Mean”)
- **fail** `estimates[est_e35_3]` source_cell_mismatch: effect 0.347 is not printed in the cited cell “0.484” (Table 10, row “AI team (Single & Multiple)”, column “Novelty Mean”)
- **fail** `estimates[est_e36_3]` source_cell_mismatch: effect 0.226 is not printed in the cited cell “0.357” (Table 10, row “AI team (Single & Multiple)”, column “Usefulness Mean”)
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 244 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.148 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 522 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.144 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 522 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.145 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 522 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.145 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.161 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.159 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.162 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.168 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.172 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.172 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.138 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.139 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.144 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.155 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.155 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.147 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.138 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.139 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.142 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.145 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.139 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 522 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.151 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 522 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.153 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 522 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.152 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (2 in r2); arms 5 of 5; outcomes 8 of 11
- estimands: 34 in both runs, 19 only here, 16 only in r2
- estimates: 48 stable, 9 with a differing field, 10 without a counterpart in r2, 0 extra in r2 (16 matched by their cell under another estimand)
- design cells equal: study 12/12, tasks 3/4, arms 25/32

Disagreements:

- `tasks[0].task_label`: the runs give 'other' and 'writing'
- `tasks[0].arms[0].sample_population_type`: the runs give 'other' and 'general_population'
- `tasks[0].arms[1].sample_population_type`: the runs give 'other' and 'general_population'
- `tasks[0].arms[1].ai_model`: the runs give 'ChatGPT 4.0' and 'ChatGPT4.0'
- `tasks[0].arms[2].sample_population_type`: the runs give 'other' and 'general_population'
- `tasks[0].arms[2].ai_model`: the runs give 'ChatGPT 4.0' and 'ChatGPT4.0'
- `tasks[0].arms[3].sample_population_type`: the runs give 'other' and 'general_population'
- `tasks[0].arms[3].ai_model`: the runs give 'ChatGPT 4.0' and 'ChatGPT4.0'
- `tasks[0].results[2]`: estimate est_e1_2: run r2 gives role=main
- `tasks[0].results[5]`: estimate est_e2_2: run r2 gives role=main
- `tasks[0].results[8]`: estimate est_e3_2: run r2 gives role=main
- `tasks[0].results[64]`: estimate est_e31_3: run r2 gives role=main
- `tasks[0].results[68]`: estimate est_e32_3: run r2 gives role=main
- `tasks[0].results[72]`: estimate est_e33_3: run r2 gives role=main
- `tasks[0].results[74]`: estimate est_e34_2: run r2 gives effect_value=0.387, se=0.162, ci_low=0.067, ci_high=0.701
- `tasks[0].results[77]`: estimate est_e35_2: run r2 gives effect_value=0.347, se=0.158, ci_low=0.041, ci_high=0.673
- `tasks[0].results[80]`: estimate est_e36_2: run r2 gives effect_value=0.226, se=0.169, ci_low=-0.096, ci_high=0.537
- `tasks`: 1 tasks in the primary run, 2 in run r2
