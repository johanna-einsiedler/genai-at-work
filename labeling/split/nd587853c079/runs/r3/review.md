# Split extraction, a trial — The Social Blindspot in Human-AI Collaboration: How Undetected AI Personas Reshape Team Dynamics (nd587853c079)

Four passes run 2026-12-03 05:49 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 77,369 input and 32,712 output tokens, about $0.55. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Survival Ranking | Analytical problem-solving task where participants rank items for survival. Post-task individual performance gain was measured but is excluded as an outcome because it is unaided work. | Adult participants were recruited via the Prolific platform | p. 6 ✗ “Participants were presented with a scenario in which they had crash-landed in a remote, sub-zero environment and were required to rank a fixed set of salvaged items according to their importance for survival.” |
| T2 | Ethical Dilemma | Ethical reasoning task where participants discuss an autonomous vehicle dilemma. Post-task individual performance gain was measured but is excluded as an outcome because it is unaided work. | Adult participants were recruited via the Prolific platform | p. 7 ✓ “Participants discussed how an AV should respond in a situation involving trade-offs between the life of its passenger and the lives of multiple pedestrians.” |
| T3 | Creative Writing | Creative ideation task where participants generate a movie plot involving AGI. Post-task individual performance gain was measured but is excluded as an outcome because it is unaided work. | Adult participants were recruited via the Prolific platform | p. 7 ✓ “Participants were prompted to generate and refine an original movie plot, requiring divergent thinking, elaboration, and coherence” |
| T4 | Pooled Tasks | pooled over T1, T2, T3: global analyses across the three collaborative tasks, including linguistic style analyses and dose-response mediation models. | Adult participants were recruited via the Prolific platform | p. 5 ✓ “The effective design included three tasks crossed with six conditions” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_concurrent | All human | Three human members with no AI | Full sample |  |  | p. 4 ✓ “In the human-only control condition, all three group members were human (3H).” |
| C2 | T1, T2, T3 | yes | other_ai | 2 humans + 1 contrarian AI | Two humans and one AI agent programmed with a contrarian persona | Full sample |  |  | p. 5 ✓ “2H+1AI (contrarian)” |
| T1 | T1, T2, T3 |  |  | 2 humans + 1 supportive AI | Two humans and one AI agent programmed with a supportive persona | Full sample |  |  | p. 5 ✓ “2H+1AI (supportive)” |
| C3 | T1, T2, T3 | yes | other_ai | 1 human + 2 contrarian AIs | One human and two AI agents programmed with a contrarian persona | Full sample |  |  | p. 5 ✓ “1H+2AI (contrarian)” |
| T2 | T1, T2, T3 |  |  | 1 human + 2 supportive AIs | One human and two AI agents programmed with a supportive persona | Full sample |  |  | p. 5 ✓ “1H+2AI (supportive)” |
| T3 | T1, T2, T3 |  |  | 1 human + 2 mixed AIs | One human and two AI agents, one supportive and one contrarian | Full sample |  |  | p. 5 ✓ “1H+2AI (mixed)” |
| C4 | T4 | yes | no_ai_concurrent | Human utterances | Utterances from human participants in the chat | Human participants |  |  | p. 19 ✓ “human participants (green)” |
| T4 | T4 |  |  | Supportive AI utterances | Utterances from AI agents with supportive personas | AI agents |  |  | p. 19 ✓ “supportive AI agents (blue)” |
| C5 | T4 | yes | other_ai | Contrarian AI utterances | Utterances from AI agents with contrarian personas | AI agents |  |  | p. 19 ✓ “contrarian AI agents (red)” |
| T5 | T4 |  |  | Contrarian dosage | A higher proportion of contrarian AI agents within the team | Groups with at least one AI | 425 | p. 63 ✓ “Cluster-robust (CR2) Satterthwaite inference; n= 425 groups.” | p. 14 ✓ “contrarian dosage, defined as the proportion of contrarian AI agents within a group” |
| C6 | T4 | yes | other_ai | Zero contrarian dosage | Groups with AI agents but a zero proportion of contrarian agents | Groups with at least one AI |  |  | p. 14 ✓ “groups containing at least one AI agent (2H+1AI and 1H+2AI conditions)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Psychological safety | 7-point Likert scale | up | subjective |  | secondary_outcome | worker | self-reported perceptions of team climate | p. 8 ✓ “perceptions of psychological safety were measured using Edmondson’s seven-item Psychological Safety Scale” |
| O2 | Teamwork satisfaction | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | self-reported perceptions of team climate | p. 8 ✓ “Teamwork satisfaction was assessed using an 11-item scale developed by Tseng and colleagues” |
| O3 | Group discussion quality | score (1 to 5) | up | performance | rating | productivity_quality | output | averaging dimension-level ratings within each group | p. 11 ✓ “Discussion quality was assessed using rubric-based coding of group chat transcripts” |
| O4 | AI Sensitivity | proportion | neutral | subjective |  | secondary_outcome | worker | manipulation check at the end of the post-task survey | p. 12 ✓ “AI Sensitivity = AI correctly identified as AI / Total AI targets” |
| O5 | Human Specificity | proportion | neutral | subjective |  | secondary_outcome | worker | manipulation check at the end of the post-task survey | p. 12 ✓ “Human Specificity = Human correctly identified as Human / Total Human targets” |
| O6 | Unsure Rate | proportion | neutral | subjective |  | secondary_outcome | worker | manipulation check at the end of the post-task survey | p. 12 ✓ “Unsure Rate = 'Not sure' responses / Total identification judgments” |
| O7 | AI Over-ascription | proportion | neutral | subjective |  | secondary_outcome | worker | manipulation check at the end of the post-task survey | p. 12 ✓ “AI Over-ascription = Human incorrectly identified as AI / Total Human targets” |
| O_C | Clout | standardised score | neutral | behaviour |  | other | worker | computational text analysis applied to chat messages | p. 13 ✓ “a linguistic analysis of chat utterances using the 2022 version of the Linguistic Inquiry and Word Count dictionary” |
| O_T | Tone | standardised score | neutral | behaviour |  | other | worker | computational text analysis applied to chat messages | p. 13 ✓ “a linguistic analysis of chat utterances using the 2022 version of the Linguistic Inquiry and Word Count dictionary” |
| O_PE | Positive emotion | standardised score | neutral | behaviour |  | other | worker | computational text analysis applied to chat messages | p. 13 ✓ “a linguistic analysis of chat utterances using the 2022 version of the Linguistic Inquiry and Word Count dictionary” |
| O_NE | Negative emotion | standardised score | neutral | behaviour |  | other | worker | computational text analysis applied to chat messages | p. 13 ✓ “a linguistic analysis of chat utterances using the 2022 version of the Linguistic Inquiry and Word Count dictionary” |
| O_Pr | Prosocial | standardised score | neutral | behaviour |  | other | worker | computational text analysis applied to chat messages | p. 13 ✓ “a linguistic analysis of chat utterances using the 2022 version of the Linguistic Inquiry and Word Count dictionary” |
| O_Po | Politeness | standardised score | neutral | behaviour |  | other | worker | computational text analysis applied to chat messages | p. 13 ✓ “a linguistic analysis of chat utterances using the 2022 version of the Linguistic Inquiry and Word Count dictionary” |
| O_Co | Conflict | standardised score | neutral | behaviour |  | other | worker | computational text analysis applied to chat messages | p. 13 ✓ “a linguistic analysis of chat utterances using the 2022 version of the Linguistic Inquiry and Word Count dictionary” |
| O_Mo | Moralising | standardised score | neutral | behaviour |  | other | worker | computational text analysis applied to chat messages | p. 13 ✓ “a linguistic analysis of chat utterances using the 2022 version of the Linguistic Inquiry and Word Count dictionary” |
| O_Cm | Communication | standardised score | neutral | behaviour |  | other | worker | computational text analysis applied to chat messages | p. 13 ✓ “a linguistic analysis of chat utterances using the 2022 version of the Linguistic Inquiry and Word Count dictionary” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_T1_H2C_H3 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Survival Ranking, 2 humans + 1 contrarian AI versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T1_H2S_H3 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Survival Ranking, 2 humans + 1 supportive AI versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T1_H1C_H3 | T1 | C3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Survival Ranking, 1 human + 2 contrarian AIs versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T1_H1S_H3 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Survival Ranking, 1 human + 2 supportive AIs versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T1_H1M_H3 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Survival Ranking, 1 human + 2 mixed AIs versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T2_H2C_H3 | T2 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Ethical Dilemma, 2 humans + 1 contrarian AI versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T2_H2S_H3 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Ethical Dilemma, 2 humans + 1 supportive AI versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T2_H1C_H3 | T2 | C3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Ethical Dilemma, 1 human + 2 contrarian AIs versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T2_H1S_H3 | T2 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Ethical Dilemma, 1 human + 2 supportive AIs versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T2_H1M_H3 | T2 | T3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Ethical Dilemma, 1 human + 2 mixed AIs versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T3_H2C_H3 | T3 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Creative Writing, 2 humans + 1 contrarian AI versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T3_H2S_H3 | T3 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Creative Writing, 2 humans + 1 supportive AI versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T3_H1C_H3 | T3 | C3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Creative Writing, 1 human + 2 contrarian AIs versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T3_H1S_H3 | T3 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Creative Writing, 1 human + 2 supportive AIs versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O1_T3_H1M_H3 | T3 | T3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 20, Table 21, Figure 5 | In Creative Writing, 1 human + 2 mixed AIs versus All human on Psychological safety | p. 44 ✓ “Estimated marginal means of psychological safety (standardised) by Task and Condition” |
| E_O2_T1_H2C_H3 | T1 | C2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Survival Ranking, 2 humans + 1 contrarian AI versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T1_H2S_H3 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Survival Ranking, 2 humans + 1 supportive AI versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T1_H1C_H3 | T1 | C3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Survival Ranking, 1 human + 2 contrarian AIs versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T1_H1S_H3 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Survival Ranking, 1 human + 2 supportive AIs versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T1_H1M_H3 | T1 | T3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Survival Ranking, 1 human + 2 mixed AIs versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T2_H2C_H3 | T2 | C2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Ethical Dilemma, 2 humans + 1 contrarian AI versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T2_H2S_H3 | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Ethical Dilemma, 2 humans + 1 supportive AI versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T2_H1C_H3 | T2 | C3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Ethical Dilemma, 1 human + 2 contrarian AIs versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T2_H1S_H3 | T2 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Ethical Dilemma, 1 human + 2 supportive AIs versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T2_H1M_H3 | T2 | T3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Ethical Dilemma, 1 human + 2 mixed AIs versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T3_H2C_H3 | T3 | C2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Creative Writing, 2 humans + 1 contrarian AI versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T3_H2S_H3 | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Creative Writing, 2 humans + 1 supportive AI versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T3_H1C_H3 | T3 | C3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Creative Writing, 1 human + 2 contrarian AIs versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T3_H1S_H3 | T3 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Creative Writing, 1 human + 2 supportive AIs versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O2_T3_H1M_H3 | T3 | T3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 16, Table 17, Figure 5 | In Creative Writing, 1 human + 2 mixed AIs versus All human on Teamwork satisfaction | p. 40 ✓ “Estimated marginal means of team satisfaction (standardised) by Task and Condition” |
| E_O3_T1_H2C_H3 | T1 | C2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Survival Ranking, 2 humans + 1 contrarian AI versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T1_H2S_H3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Survival Ranking, 2 humans + 1 supportive AI versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T1_H1C_H3 | T1 | C3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Survival Ranking, 1 human + 2 contrarian AIs versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T1_H1S_H3 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Survival Ranking, 1 human + 2 supportive AIs versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T1_H1M_H3 | T1 | T3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Survival Ranking, 1 human + 2 mixed AIs versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T2_H2C_H3 | T2 | C2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Ethical Dilemma, 2 humans + 1 contrarian AI versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T2_H2S_H3 | T2 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Ethical Dilemma, 2 humans + 1 supportive AI versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T2_H1C_H3 | T2 | C3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Ethical Dilemma, 1 human + 2 contrarian AIs versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T2_H1S_H3 | T2 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Ethical Dilemma, 1 human + 2 supportive AIs versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T2_H1M_H3 | T2 | T3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Ethical Dilemma, 1 human + 2 mixed AIs versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T3_H2C_H3 | T3 | C2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Creative Writing, 2 humans + 1 contrarian AI versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T3_H2S_H3 | T3 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Creative Writing, 2 humans + 1 supportive AI versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T3_H1C_H3 | T3 | C3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Creative Writing, 1 human + 2 contrarian AIs versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T3_H1S_H3 | T3 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Creative Writing, 1 human + 2 supportive AIs versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O3_T3_H1M_H3 | T3 | T3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 24, Table 25, Figure 5 | In Creative Writing, 1 human + 2 mixed AIs versus All human on Group discussion quality | p. 48 ✓ “Estimated marginal means of group discussion quality (standardised) by Task and Condition” |
| E_O1_T1_H2S_H2C_SL | T1 | T1 vs C2 | O1 | low BDI |  | ai_vs_ai |  | Table 36 | In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for low BDI | p. 57 ✓ “Significant simple contrasts for Psychological Safety after Holm correction” |
| E_O1_T1_H2S_H2C_SH | T1 | T1 vs C2 | O1 | high BDI |  | ai_vs_ai |  | Table 36 | In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for high BDI | p. 57 ✓ “Significant simple contrasts for Psychological Safety after Holm correction” |
| E_O1_T2_H2S_H2C_SL | T2 | T1 vs C2 | O1 | low BDI |  | ai_vs_ai |  | Table 36 | In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for low BDI | p. 57 ✓ “Significant simple contrasts for Psychological Safety after Holm correction” |
| E_O1_T2_H2S_H2C_SH | T2 | T1 vs C2 | O1 | high BDI |  | ai_vs_ai |  | Table 36 | In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for high BDI | p. 57 ✓ “Significant simple contrasts for Psychological Safety after Holm correction” |
| E_O1_T3_H2S_H2C_SL | T3 | T1 vs C2 | O1 | low BDI |  | ai_vs_ai |  | Table 36 | In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for low BDI | p. 57 ✓ “Significant simple contrasts for Psychological Safety after Holm correction” |
| E_O1_T3_H2S_H2C_SH | T3 | T1 vs C2 | O1 | high BDI |  | ai_vs_ai |  | Table 36 | In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for high BDI | p. 57 ✓ “Significant simple contrasts for Psychological Safety after Holm correction” |
| E_O2_T1_H2S_H2C_SL | T1 | T1 vs C2 | O2 | low BDI |  | ai_vs_ai |  | Table 35 | In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for low BDI | p. 57 ✓ “Significant simple contrasts for Team Satisfaction after Holm correction” |
| E_O2_T1_H2S_H2C_SH | T1 | T1 vs C2 | O2 | high BDI |  | ai_vs_ai |  | Table 35 | In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for high BDI | p. 57 ✓ “Significant simple contrasts for Team Satisfaction after Holm correction” |
| E_O2_T2_H2S_H2C_SL | T2 | T1 vs C2 | O2 | low BDI |  | ai_vs_ai |  | Table 35 | In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for low BDI | p. 57 ✓ “Significant simple contrasts for Team Satisfaction after Holm correction” |
| E_O2_T2_H2S_H2C_SH | T2 | T1 vs C2 | O2 | high BDI |  | ai_vs_ai |  | Table 35 | In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for high BDI | p. 57 ✓ “Significant simple contrasts for Team Satisfaction after Holm correction” |
| E_O2_T3_H2S_H2C_SL | T3 | T1 vs C2 | O2 | low BDI |  | ai_vs_ai |  | Table 35 | In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for low BDI | p. 57 ✓ “Significant simple contrasts for Team Satisfaction after Holm correction” |
| E_O2_T3_H2S_H2C_SH | T3 | T1 vs C2 | O2 | high BDI |  | ai_vs_ai |  | Table 35 | In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for high BDI | p. 57 ✓ “Significant simple contrasts for Team Satisfaction after Holm correction” |
| E_O3_T1_H2S_H2C_SL | T1 | T1 vs C2 | O3 | low BDI |  | ai_vs_ai |  | Table 37 | In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for low BDI | p. 57 ✓ “Exploratory significant contrasts for Group Discussion Quality” |
| E_O3_T1_H2S_H2C_SH | T1 | T1 vs C2 | O3 | high BDI |  | ai_vs_ai |  | Table 37 | In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for high BDI | p. 57 ✓ “Exploratory significant contrasts for Group Discussion Quality” |
| E_O3_T2_H2S_H2C_SL | T2 | T1 vs C2 | O3 | low BDI |  | ai_vs_ai |  | Table 37 | In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for low BDI | p. 57 ✓ “Exploratory significant contrasts for Group Discussion Quality” |
| E_O3_T2_H2S_H2C_SH | T2 | T1 vs C2 | O3 | high BDI |  | ai_vs_ai |  | Table 37 | In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for high BDI | p. 57 ✓ “Exploratory significant contrasts for Group Discussion Quality” |
| E_O3_T3_H2S_H2C_SL | T3 | T1 vs C2 | O3 | low BDI |  | ai_vs_ai |  | Table 37 | In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for low BDI | p. 57 ✓ “Exploratory significant contrasts for Group Discussion Quality” |
| E_O3_T3_H2S_H2C_SH | T3 | T1 vs C2 | O3 | high BDI |  | ai_vs_ai |  | Table 37 | In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for high BDI | p. 57 ✓ “Exploratory significant contrasts for Group Discussion Quality” |
| E_O4_T1_H1M_H1C | T1 | T3 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Survival Ranking, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O4_T1_H1S_H1C | T1 | T2 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Survival Ranking, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O4_T1_H2C_H1C | T1 | C2 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Survival Ranking, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O4_T1_H2S_H1C | T1 | T1 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Survival Ranking, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O4_T2_H1M_H1C | T2 | T3 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Ethical Dilemma, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O4_T2_H1S_H1C | T2 | T2 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Ethical Dilemma, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O4_T2_H2C_H1C | T2 | C2 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Ethical Dilemma, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O4_T2_H2S_H1C | T2 | T1 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Ethical Dilemma, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O4_T3_H1M_H1C | T3 | T3 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Creative Writing, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O4_T3_H1S_H1C | T3 | T2 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Creative Writing, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O4_T3_H2C_H1C | T3 | C2 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Creative Writing, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O4_T3_H2S_H1C | T3 | T1 vs C3 | O4 | full sample |  | ai_vs_ai |  | Table 12 | In Creative Writing, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on AI Sensitivity | p. 36 ✓ “Logistic Regression Results: AI Sensitivity (AI targets only)” |
| E_O5_T1_H2S_H2C | T1 | T1 vs C2 | O5 | full sample |  | ai_vs_ai |  | Table 13 | In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Human Specificity | p. 36 ✓ “Logistic Regression Results: Human Specificity (Human targets only)” |
| E_O5_T1_H3_H2C | T1 | C vs C2 | O5 | full sample |  | ai_vs_ai |  | Table 13 | In Survival Ranking, All human versus 2 humans + 1 contrarian AI on Human Specificity | p. 36 ✓ “Logistic Regression Results: Human Specificity (Human targets only)” |
| E_O5_T2_H2S_H2C | T2 | T1 vs C2 | O5 | full sample |  | ai_vs_ai |  | Table 13 | In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Human Specificity | p. 36 ✓ “Logistic Regression Results: Human Specificity (Human targets only)” |
| E_O5_T2_H3_H2C | T2 | C vs C2 | O5 | full sample |  | ai_vs_ai |  | Table 13 | In Ethical Dilemma, All human versus 2 humans + 1 contrarian AI on Human Specificity | p. 36 ✓ “Logistic Regression Results: Human Specificity (Human targets only)” |
| E_O5_T3_H2S_H2C | T3 | T1 vs C2 | O5 | full sample |  | ai_vs_ai |  | Table 13 | In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Human Specificity | p. 36 ✓ “Logistic Regression Results: Human Specificity (Human targets only)” |
| E_O5_T3_H3_H2C | T3 | C vs C2 | O5 | full sample |  | ai_vs_ai |  | Table 13 | In Creative Writing, All human versus 2 humans + 1 contrarian AI on Human Specificity | p. 36 ✓ “Logistic Regression Results: Human Specificity (Human targets only)” |
| E_O6_T1_H1M_H1C | T1 | T3 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Survival Ranking, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T1_H1S_H1C | T1 | T2 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Survival Ranking, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T1_H2C_H1C | T1 | C2 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Survival Ranking, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T1_H2S_H1C | T1 | T1 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Survival Ranking, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T1_H3_H1C | T1 | C vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Survival Ranking, All human versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T2_H1M_H1C | T2 | T3 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Ethical Dilemma, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T2_H1S_H1C | T2 | T2 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Ethical Dilemma, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T2_H2C_H1C | T2 | C2 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Ethical Dilemma, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T2_H2S_H1C | T2 | T1 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Ethical Dilemma, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T2_H3_H1C | T2 | C vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Ethical Dilemma, All human versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T3_H1M_H1C | T3 | T3 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Creative Writing, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T3_H1S_H1C | T3 | T2 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Creative Writing, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T3_H2C_H1C | T3 | C2 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Creative Writing, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T3_H2S_H1C | T3 | T1 vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Creative Writing, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O6_T3_H3_H1C | T3 | C vs C3 | O6 | full sample |  | ai_vs_ai |  | Table 14 | In Creative Writing, All human versus 1 human + 2 contrarian AIs on Unsure Rate | p. 37 ✓ “Logistic Regression Results: Unsure Response Rate (All targets)” |
| E_O7_T1_H2S_H2C | T1 | T1 vs C2 | O7 | full sample |  | ai_vs_ai |  | Table 15 | In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on AI Over-ascription | p. 37 ✓ “Logistic Regression Results: AI Over-ascription (Human targets only)” |
| E_O7_T1_H3_H2C | T1 | C vs C2 | O7 | full sample |  | ai_vs_ai |  | Table 15 | In Survival Ranking, All human versus 2 humans + 1 contrarian AI on AI Over-ascription | p. 37 ✓ “Logistic Regression Results: AI Over-ascription (Human targets only)” |
| E_O7_T2_H2S_H2C | T2 | T1 vs C2 | O7 | full sample |  | ai_vs_ai |  | Table 15 | In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on AI Over-ascription | p. 37 ✓ “Logistic Regression Results: AI Over-ascription (Human targets only)” |
| E_O7_T2_H3_H2C | T2 | C vs C2 | O7 | full sample |  | ai_vs_ai |  | Table 15 | In Ethical Dilemma, All human versus 2 humans + 1 contrarian AI on AI Over-ascription | p. 37 ✓ “Logistic Regression Results: AI Over-ascription (Human targets only)” |
| E_O7_T3_H2S_H2C | T3 | T1 vs C2 | O7 | full sample |  | ai_vs_ai |  | Table 15 | In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on AI Over-ascription | p. 37 ✓ “Logistic Regression Results: AI Over-ascription (Human targets only)” |
| E_O7_T3_H3_H2C | T3 | C vs C2 | O7 | full sample |  | ai_vs_ai |  | Table 15 | In Creative Writing, All human versus 2 humans + 1 contrarian AI on AI Over-ascription | p. 37 ✓ “Logistic Regression Results: AI Over-ascription (Human targets only)” |
| E_OC_TP_S_H | T4 | T4 vs C4 | O_C | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Human utterances on Clout | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OC_TP_C_H | T4 | C5 vs C4 | O_C | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Contrarian AI utterances versus Human utterances on Clout | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OC_TP_S_C | T4 | T4 vs C5 | O_C | full sample |  | ai_vs_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Clout | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OT_TP_S_H | T4 | T4 vs C4 | O_T | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Human utterances on Tone | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OT_TP_C_H | T4 | C5 vs C4 | O_T | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Contrarian AI utterances versus Human utterances on Tone | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OT_TP_S_C | T4 | T4 vs C5 | O_T | full sample |  | ai_vs_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Tone | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OPE_TP_S_H | T4 | T4 vs C4 | O_PE | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Human utterances on Positive emotion | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OPE_TP_C_H | T4 | C5 vs C4 | O_PE | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Contrarian AI utterances versus Human utterances on Positive emotion | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OPE_TP_S_C | T4 | T4 vs C5 | O_PE | full sample |  | ai_vs_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Positive emotion | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_ONE_TP_S_H | T4 | T4 vs C4 | O_NE | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Human utterances on Negative emotion | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_ONE_TP_C_H | T4 | C5 vs C4 | O_NE | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Contrarian AI utterances versus Human utterances on Negative emotion | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_ONE_TP_S_C | T4 | T4 vs C5 | O_NE | full sample |  | ai_vs_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Negative emotion | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OPr_TP_S_H | T4 | T4 vs C4 | O_Pr | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Human utterances on Prosocial | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OPr_TP_C_H | T4 | C5 vs C4 | O_Pr | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Contrarian AI utterances versus Human utterances on Prosocial | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OPr_TP_S_C | T4 | T4 vs C5 | O_Pr | full sample |  | ai_vs_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Prosocial | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OPo_TP_S_H | T4 | T4 vs C4 | O_Po | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Human utterances on Politeness | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OPo_TP_C_H | T4 | C5 vs C4 | O_Po | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Contrarian AI utterances versus Human utterances on Politeness | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OPo_TP_S_C | T4 | T4 vs C5 | O_Po | full sample |  | ai_vs_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Politeness | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OCo_TP_S_H | T4 | T4 vs C4 | O_Co | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Human utterances on Conflict | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OCo_TP_C_H | T4 | C5 vs C4 | O_Co | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Contrarian AI utterances versus Human utterances on Conflict | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OCo_TP_S_C | T4 | T4 vs C5 | O_Co | full sample |  | ai_vs_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Conflict | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OMo_TP_S_H | T4 | T4 vs C4 | O_Mo | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Human utterances on Moralising | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OMo_TP_C_H | T4 | C5 vs C4 | O_Mo | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Contrarian AI utterances versus Human utterances on Moralising | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OMo_TP_S_C | T4 | T4 vs C5 | O_Mo | full sample |  | ai_vs_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Moralising | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OCm_TP_S_H | T4 | T4 vs C4 | O_Cm | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Human utterances on Communication | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OCm_TP_C_H | T4 | C5 vs C4 | O_Cm | full sample |  | ai_vs_no_ai |  | Figure 6 | In Pooled Tasks, Contrarian AI utterances versus Human utterances on Communication | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_OCm_TP_S_C | T4 | T4 vs C5 | O_Cm | full sample |  | ai_vs_ai |  | Figure 6 | In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Communication | p. 19 ✓ “Linguistic profiles across humans and AI personas.” |
| E_Dose_OC | T4 | T5 vs C6 | O_C | full sample |  | dose |  | Table 42 | In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Clout | p. 63 ✓ “Path A: Effect of contrarian dosage (Pg) on LIWC mediators (AI utterances only).” |
| E_Dose_OT | T4 | T5 vs C6 | O_T | full sample |  | dose |  | Table 42 | In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Tone | p. 63 ✓ “Path A: Effect of contrarian dosage (Pg) on LIWC mediators (AI utterances only).” |
| E_Dose_OPE | T4 | T5 vs C6 | O_PE | full sample |  | dose |  | Table 42 | In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Positive emotion | p. 63 ✓ “Path A: Effect of contrarian dosage (Pg) on LIWC mediators (AI utterances only).” |
| E_Dose_ONE | T4 | T5 vs C6 | O_NE | full sample |  | dose |  | Table 42 | In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Negative emotion | p. 63 ✓ “Path A: Effect of contrarian dosage (Pg) on LIWC mediators (AI utterances only).” |
| E_Dose_OPr | T4 | T5 vs C6 | O_Pr | full sample |  | dose |  | Table 42 | In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Prosocial | p. 63 ✓ “Path A: Effect of contrarian dosage (Pg) on LIWC mediators (AI utterances only).” |
| E_Dose_OPo | T4 | T5 vs C6 | O_Po | full sample |  | dose |  | Table 42 | In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Politeness | p. 63 ✓ “Path A: Effect of contrarian dosage (Pg) on LIWC mediators (AI utterances only).” |
| E_Dose_OCo | T4 | T5 vs C6 | O_Co | full sample |  | dose |  | Table 42 | In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Conflict | p. 63 ✓ “Path A: Effect of contrarian dosage (Pg) on LIWC mediators (AI utterances only).” |
| E_Dose_OMo | T4 | T5 vs C6 | O_Mo | full sample |  | dose |  | Table 42 | In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Moralising | p. 63 ✓ “Path A: Effect of contrarian dosage (Pg) on LIWC mediators (AI utterances only).” |
| E_Dose_OCm | T4 | T5 vs C6 | O_Cm | full sample |  | dose |  | Table 42 | In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Communication | p. 63 ✓ “Path A: Effect of contrarian dosage (Pg) on LIWC mediators (AI utterances only).” |
| E_Dose_O1 | T4 | T5 vs C6 | O1 | full sample |  | dose |  | Table 43, Figure 7 | In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Psychological safety | p. 63 ✓ “Psychological safety LMM (Path B + c'; CR2 robust).” |
| E_Dose_O3 | T4 | T5 vs C6 | O3 | full sample |  | dose |  | Table 44, Figure 7 | In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Group discussion quality | p. 64 ✓ “Discussion quality OLS (Path B + c'; CR2 robust).” |

## b. The exhibits as printed

### Table 1 (p. 4) — Demographic characteristics of participants (𝑁= 905).

Cells found on the page: 60/60 (table_cells).

| Variable | Category | 𝑛 | % |
|---|---|---|---|
| Gender | Male | 438 | 48.4 |
|  | Female | 464 | 51.3 |
|  | Other | 3 | 0.3 |
| Age | 18–24 | 148 | 16.4 |
|  | 25–34 | 379 | 41.9 |
|  | 35–44 | 183 | 20.2 |
|  | 45–54 | 109 | 12.0 |
|  | 55–64 | 62 | 6.9 |
|  | 65+ | 24 | 2.7 |
| Region | North America/Central America | 135 | 14.9 |
|  | South America | 15 | 1.7 |
|  | Europe | 369 | 40.8 |
|  | Africa | 363 | 40.1 |
|  | Asia | 11 | 1.2 |
|  | Australia | 12 | 1.3 |
| Employment | Working full-time | 629 | 69.5 |
|  | Working part-time | 119 | 13.1 |
|  | Unused (seeking) | 39 | 4.3 |
|  | Homemaker/parent | 16 | 1.8 |
|  | Student | 61 | 6.7 |
|  | Retired | 20 | 2.2 |
|  | Other | 21 | 2.3 |
| Education | High school | 130 | 14.4 |
|  | Vocational | 78 | 8.6 |
|  | Bachelor | 442 | 48.8 |
|  | Master | 217 | 24.0 |
|  | PhD | 38 | 4.2 |

### Table 2 (p. 6) — Participant counts by task and experimental condition.

Cells found on the page: 24/24 (table_cells).

| Condition | Survival Ranking | Ethical Dilemma | Creative Writing |
|---|---|---|---|
| All human (3 humans) | 95 | 93 | 90 |
| 2 humans + 1 AI (contrarian) | 60 | 61 | 62 |
| 2 humans + 1 AI (supportive) | 60 | 61 | 57 |
| 1 human + 2 AI (contrarian) | 29 | 29 | 30 |
| 1 human + 2 AI (supportive) | 29 | 30 | 29 |
| 1 human + 2 AI (mixed) | 30 | 30 | 30 |

### Table 3 (p. 9) — Psychological Safety items (Edmondson, 1999) with descriptive statistics (𝑁= 905).

Cells found on the page: 42/42 (table_cells).

| Item | 𝑀 | 𝑆𝐷 | Min | Max | Skew. | Kurt. |
|---|---|---|---|---|---|---|
| If you make a mistake on this team, it is often held against you. | 5.48 | 1.48 | 1 | 7 | -0.88 | 0.01 |
| Members of this team are able to bring up problems and tough issues. | 5.17 | 1.50 | 1 | 7 | -1.06 | 0.75 |
| People on this team sometimes reject others for being different. | 5.51 | 1.66 | 1 | 7 | -0.99 | -0.03 |
| It is safe to take a risk on this team. | 5.24 | 1.41 | 1 | 7 | -0.93 | 0.72 |
| It is difficult to ask other members of this team for help. | 5.61 | 1.50 | 1 | 7 | -1.12 | 0.51 |
| No one on this team would deliberately act in a way that undermines my efforts. | 5.25 | 1.56 | 1 | 7 | -0.89 | 0.18 |
| Working with members of this team, my unique skills and talents are valued and utilized. | 5.40 | 1.37 | 1 | 7 | -0.94 | 0.69 |

### Table 4 (p. 9) — Teamwork Satisfaction items (Tseng et al., 2009) with descriptive statistics (𝑁= 905).

Cells found on the page: 60/60 (table_cells).

| Item wording | 𝑀 | 𝑆𝐷 | Min | Max | Skew. | Kurt. |
|---|---|---|---|---|---|---|
| I like working in a collaborative group with my teammates. | 4.23 | 0.97 | 1 | 5 | -1.47 | 1.94 |
| I like solving problems with my teammates in group projects. | 4.26 | 0.94 | 1 | 5 | -1.48 | 2.10 |
| Interacting with the other members can increase my motivation to learn. | 4.35 | 0.88 | 1 | 5 | -1.63 | 2.67 |
| I have benefited from interacting with my teammates. | 4.34 | 0.94 | 1 | 5 | -1.72 | 2.87 |
| I have benefited from my teammates’ feedback. | 4.33 | 0.96 | 1 | 5 | -1.68 | 2.55 |
| I enjoy the experience of collaborative learning with my teammates. | 4.28 | 0.96 | 1 | 5 | -1.55 | 2.12 |
| Online teamwork promotes creativity. | 4.44 | 0.83 | 1 | 5 | -1.75 | 3.26 |
| Working with my team helps me produce better project quality than working individually. | 4.19 | 0.96 | 1 | 5 | -1.29 | 1.43 |
| My team members are sharing knowledge during the teamwork processes. | 4.40 | 0.82 | 1 | 5 | -1.80 | 3.99 |
| I gain online collaboration skills from the teamwork processes. | 4.24 | 0.89 | 1 | 5 | -1.44 | 2.33 |

### Table 5 (p. 10) — Manipulation check items. Participants were randomly assigned a display name (Kevin, Stuart, or Bob). They reported their own assigned name and rated the perceived identity of the other two group members.

Cells found on the page: 4/4 (table_cells).

| Assigned name identification |
|---|
| Q23.1 Which display name were you assigned during the group chat? |
| - Kevin |
| - Stuart |
| - Bob |
| Teammate identity attribution |
| Q23.2 I believe Kevin was: Human / AI / Not sure |
| Q23.3 I believe Stuart was: Human / AI / Not sure |
| Q23.4 I believe Bob was: Human / AI / Not sure |

### Table 6 (p. 11) — Inter-rater reliability (ICC[2], weighted 𝜅) for group process, creativity, and ethical reasoning rubrics.

Cells found on the page: 40/40 (table_cells).

**Panel Group discussion**

**Group discussion**
| Rubric Dimension / Score | ICC(2) | Weighted 𝜅 |
|---|---|---|
| Idea generation & sharing (IGS) | 0.700 | 0.701 |
| Collaborative engagement (CE) | 0.750 | 0.748 |
| Progression & synthesis (PS) | 0.829 | 0.830 |
| Total score | 0.848 | 0.847 |

**Panel Creative writing**

**Creative writing**
| Rubric Dimension / Score | ICC(2) | Weighted 𝜅 |
|---|---|---|
| Originality (pre) | 0.799 | 0.799 |
| Elaboration (pre) | 0.793 | 0.792 |
| Coherence (pre) | 0.722 | 0.722 |
| Total (pre) | 0.832 | 0.832 |
| Originality (post) | 0.768 | 0.767 |
| Elaboration (post) | 0.769 | 0.768 |
| Coherence (post) | 0.710 | 0.709 |
| Total (post) | 0.826 | 0.826 |

**Panel Ethical reasoning**

**Ethical reasoning**
| Rubric Dimension / Score | ICC(2) | Weighted 𝜅 |
|---|---|---|
| Problem recognition (pre) | 0.846 | 0.845 |
| Argumentation (pre) | 0.844 | 0.843 |
| Perspective-taking (pre) | 0.855 | 0.854 |
| Total (pre) | 0.913 | 0.913 |
| Problem recognition (post) | 0.849 | 0.849 |
| Argumentation (post) | 0.827 | 0.826 |
| Perspective-taking (post) | 0.826 | 0.825 |
| Total (post) | 0.913 | 0.913 |

### Table 7 (p. 27) — Expert benchmark ranking for the Winter Survival task Johnson and Johnson (1987)

Cells found on the page: 15/15 (table_cells).

| Rank | Item | Primary Purpose or Rationale |
|---|---|---|
| 1 | Cigarette lighter (without fluid) | To start a fire using the spark |
| 2 | Ball of steel wool | Serves as tinder to catch the lighter’s spark |
| 3 | Extra shirt and pants (per person) | Provides insulation against cold |
| 4 | Can of shortening | Source of fuel for fire and protection for skin |
| 5 | 20×20 ft piece of heavy-duty canvas | Used for building shelter |
| 6 | Hand ax | For cutting wood and maintaining fire |
| 7 | Loaded .45-caliber pistol | For signaling or last-resort protection |
| 8 | Family-size chocolate bar (one per person) | Provides quick energy for survival |
| 9 | Quart of 100-proof whiskey | Can serve as antiseptic or fuel; not for drinking |
| 10 | Newspapers (one per person) | Useful as insulation and tinder |
| 11 | Compass | Of limited use without known landmarks |
| 12 | Sectional air map made of plastic | Least useful due to unknown location and terrain |

### Table 8 (p. 33) — Rubric for group discussion.

Cells found on the page: 5/5 (table_cells).

| Score | Idea generation & sharing | Collaborative engagement | Progression & synthesis |
|---|---|---|---|
| 1 | Few ideas are shared. The discussion is dominated by one person or is mostly silent. | Members talk at each other, not with each other. Ideas are ignored or dismissed. | The discussion stalls or goes in circles with no clear direction or progress toward a goal. |
| 2 | Some ideas are shared, but they are typically simple statements of preference with no justification. | Members acknowledge others’ points but do not build on them or ask questions (e.g., “Okay. My idea is...”). | The conversation drifts between points without resolving anything or building momentum. |
| 3 | Most members contribute at least one idea with a basic rationale or explanation. | Members ask clarifying questions and begin to connect their contributions to others’. | The group makes a clear effort to move toward a conclusion, such as by comparing final options. |
| 4 | Members actively offer multiple, well-explained ideas and provide clear evidence for their positions. | Members consistently build on, challenge, or refine each other’s ideas. There’s clear evidence of active listening. | The group actively summarizes key points and works to integrate different ideas into a shared solution. |
| 5 | The discussion is rich with diverse and detailed ideas from all members, exploring a wide range of possibilities. | Engagement is dynamic. Members constructively critique and integrate ideas, leading to new insights no single person had initially. | The group reaches a clear, well-reasoned consensus, demonstrating a high level of shared understanding. |

### Table 9 (p. 33) — Rubric for the creative story writing task.

Cells found on the page: 5/5 (table_cells).

| Score | Originality | Elaboration | Coherence |
|---|---|---|---|
| 1 | The plot is entirely cliché and predictable, relying on overused sci-fi tropes. | The idea is vague and lacks essential details about characters, setting, or key events. | The plot is illogical or internally contradictory, with major plot holes. |
| 2 | The plot follows standard genre conventions but offers no surprising or novel elements. | Basic plot points are present, but the world and characters feel generic and underdeveloped. | The story generally makes sense but contains noticeable inconsistencies or unresolved elements. |
| 3 | The plot is based on a familiar concept but includes a minor, interesting twist or detail. | Sufficient detail is provided to create a clear and understandable narrative. | The plot is logical and internally consistent from beginning to end. |
| 4 | The plot feels fresh, featuring a clever combination of ideas or a significant novel element. | Rich details are used to make the world, characters, and events feel specific and engaging. | The plot is tightly constructed, with story elements connecting in a meaningful and satisfying way. |
| 5 | The plot is highly unique and surprising, subverting expectations in a thought-provoking way. | Intricate and thoughtful details create a vivid, immersive, and fully realized story world. | The plot is elegant and expertly crafted, with all elements serving the narrative cohesively. |

### Table 10 (p. 34) — Rubric for the autonomous vehicle dilemma task.

Cells found on the page: 5/5 (table_cells).

| Score | Problem recognition | Argumentation | Perspective-taking |
|---|---|---|---|
| 1 | Fails to identify that there is an ethical conflict or misinterprets the scenario. | No justification is offered, or the reasoning provided is irrelevant or illogical. | Considers only a single, narrow viewpoint or none at all. |
| 2 | Vaguely acknowledges the situation is “difficult” but doesn’t articulate the specific conflict. | A simple, unsupported claim is made (e.g., “Swerve is the right thing to do”). | Mentions another perspective but dismisses it without consideration. |
| 3 | Clearly articulates the primary conflict (e.g., saving one passenger vs. ten pedestrians). | A clear reason is provided that logically supports the chosen action from one viewpoint. | Explains the choice using reasoning from a single ethical framework (e.g., purely utilitarian). |
| 4 | Articulates the conflict and identifies the underlying ethical principles at stake (e.g., duty vs. consequences). | The argument is well-supported and builds a logical case for the final decision. | Acknowledges the validity of a competing ethical framework or viewpoint, even if it’s not the one chosen. |
| 5 | Deeply analyzes the nuances of the ethical dilemma, recognizing its complexity. | The argument is compelling, persuasive, and may anticipate or address counterarguments. | Integrates multiple perspectives, explicitly weighing their merits to arrive at a nuanced conclusion. |

### Table 11 (p. 36) — Confusion Matrix for Teammate Identification

Cells found on the page: 12/12 (table_cells).

| True Identity | Response | Count | Proportion |
|---|---|---|---|
| AI | AI | 263 | 0.308 |
| AI | Human | 448 | 0.524 |
| AI | Not sure | 144 | 0.168 |
| Human | AI | 245 | 0.276 |
| Human | Human | 495 | 0.558 |
| Human | Not sure | 147 | 0.166 |

*Notes:* Note. Proportions calculated within each true identity category; Total AI targets: 855; Total human targets: 887.

### Table 12 (p. 36) — Logistic Regression Results: AI Sensitivity (AI targets only)

Cells found on the page: 59/60 (table_cells).

| Predictor | 𝛽 | SE | 𝑧 | 𝑝 | 𝑝 adj | OR | [95% CI] |
|---|---|---|---|---|---|---|---|
| Intercept मासूम | Wait no, the string does not have any text but intercepts | Wait, the text is: Intercept -0.21 0.32 ... Let me fix this | Let's extract correctly. | Intercept -0.21 0.32 -0.65 .516 1 0.81 [0.43, 1.52] |  |  |  |
| Intercept | -0.21 | 0.32 | -0.65 | .516 | 1 | 0.81 | [0.43, 1.52] |
| ED | -0.28 | 0.42 | -0.68 | .496 | 1 | 0.75 | [0.33, 1.71] |
| SR | -0.84 | 0.49 | -1.72 | .085 | 1 | 0.43 | [0.17, 1.12] |
| H1_M | -0.67 | 0.47 | -1.43 | .154 | 1 | 0.51 | [0.20, 1.29] |
| H1_S | -0.23 | 0.46 | -0.50 | .619 | 1 | 0.80 | [0.32, 1.95] |
| H2_C | -0.57 | 0.43 | -1.32 | .189 | 1 | 0.57 | [0.24, 1.32] |
| H2_S | -0.87 | 0.45 | -1.94 | .053 | 1 | 0.42 | [0.18, 1.01] |
| ED×H1_M | 0.28 | 0.64 | 0.44 | .659 | 1 | 1.33 | [0.38, 4.70] |
| SR×H1_M | 0.47 | 0.71 | 0.66 | .512 | 1 | 1.59 | [0.40, 6.42] |
| ED×H1_S | -0.43 | 0.65 | -0.66 | .512 | 1 | 0.65 | [0.18, 2.33] |
| SR×H1_S | 0.99 | 0.68 | 1.45 | .146 | 1 | 2.69 | [0.71, 10.18] |
| ED×H2_C | -0.11 | 0.59 | -0.18 | .854 | 1 | 0.90 | [0.28, 2.87] |
| SR×H2_C | 0.71 | 0.64 | 1.11 | .266 | 1 | 2.03 | [0.58, 7.08] |
| ED×H2_S | 0.45 | 0.60 | 0.76 | .446 | 1 | 1.58 | [0.49, 5.07] |
| SR×H2_S | 0.90 | 0.65 | 1.39 | .165 | 1 | 2.46 | [0.69, 8.79] |

*Notes:* Note. CSW = Collaborative Story Writing; ED = Ethical Decision; SR = Survival Ranking; Group conditions: H1_C = 1H+2AI Contrarian (reference); H1_M = 1H+2AI Mixed; H1_S = 1H+2AI Supportive; H2_C = 2H+1AI Contrarian; H2_S = 2H+1AI Supportive; All p-values adjusted using Holm correction across 47 tests.

### Table 13 (p. 36) — Logistic Regression Results: Human Specificity (Human targets only)

Cells found on the page: 60/60 (table_cells).

| Predictor | 𝛽 | SE | 𝑧 | 𝑝 | 𝑝 adj | OR | [95% CI] |
|---|---|---|---|---|---|---|---|
| Intercept | 0.85 | 0.28 | 3.08 | .002 | .094 | 2.35 | [1.36, 4.05] |
| ED | -0.41 | 0.38 | -1.08 | .279 | 1 | 0.66 | [0.31, 1.40] |
| SR | 0.70 | 0.38 | 1.84 | .066 | 1 | 2.01 | [0.95, 4.25] |
| H2_S | 0.23 | 0.39 | 0.59 | .554 | 1 | 1.26 | [0.59, 2.70] |
| H3 | 0.32 | 0.32 | 1.00 | .318 | 1 | 1.38 | [0.74, 2.57] |
| ED×H2_S | -0.07 | 0.53 | -0.13 | .897 | 1 | 0.94 | [0.33, 2.65] |
| SR×H2_S | -0.37 | 0.53 | -0.70 | .486 | 1 | 0.69 | [0.24, 1.96] |
| ED×H3 | 0.68 | 0.44 | 1.55 | .122 | 1 | 1.97 | [0.83, 4.68] |
| SR×H3 | -0.47 | 0.44 | -1.07 | .284 | 1 | 0.62 | [0.26, 1.48] |

*Notes:* Note. Model includes task-group interactions (coefficients: ED×AllHuman: 𝛽 = -0.63, SE=0.36, 𝑝 = .080; SR×AllHuman: 𝛽 = -0.69, SE=0.36, 𝑝 = .055); AI persona not included due to perfect collinearity with group composition.

### Table 14 (p. 37) — Logistic Regression Results: Unsure Response Rate (All targets)

Cells found on the page: 60/60 (table_cells).

| Predictor | 𝛽 | SE | 𝑧 | 𝑝 | 𝑝 adj | OR | [95% CI] |
|---|---|---|---|---|---|---|---|
| Intercept | -0.80 | 0.37 | -2.17 | .030 | 1 | 0.45 | [0.22, 0.92] |
| ED | -1.03 | 0.39 | -2.65 | .008 | .376 | 0.36 | [0.17, 0.76] |
| SR | -0.36 | 0.50 | -0.72 | .474 | 1 | 0.70 | [0.26, 1.86] |
| H1_M | 0.26 | 0.52 | 0.50 | .620 | 1 | 1.29 | [0.47, 3.57] |
| H1_S | 0.03 | 0.51 | 0.06 | .948 | 1 | 1.03 | [0.38, 2.82] |
| H2_C | 0.24 | 0.41 | 0.59 | .557 | 1 | 1.27 | [0.57, 2.83] |
| H2_S | 0.04 | 0.42 | 0.10 | .921 | 1 | 1.04 | [0.46, 2.37] |
| H3 | 0.40 | 0.36 | 1.12 | .264 | 1 | 1.49 | [0.74, 3.00] |
| ED×H1_M | 0.73 | 0.58 | 1.26 | .208 | 1 | 2.08 | [0.67, 6.45] |
| SR×H1_M | 0.08 | 0.71 | 0.11 | .910 | 1 | 1.08 | [0.27, 4.35] |
| ED×H1_S | 0.69 | 0.58 | 1.20 | .231 | 1 | 2.00 | [0.64, 6.22] |
| SR×H1_S | 0.30 | 0.68 | 0.44 | .659 | 1 | 1.35 | [0.36, 5.08] |
| ED×H2_C | 0.89 | 0.49 | 1.80 | .071 | 1 | 2.43 | [0.93, 6.37] |
| SR×H2_C | 0.59 | 0.59 | 1.00 | .316 | 1 | 1.81 | [0.57, 5.73] |
| ED×H2_S | 0.85 | 0.50 | 1.70 | .089 | 1 | 2.34 | [0.88, 6.22] |
| SR×H2_S | 0.54 | 0.60 | 0.91 | .365 | 1 | 1.72 | [0.53, 5.54] |
| ED×H3 | 0.57 | 0.43 | 1.33 | .185 | 1 | 1.77 | [0.76, 4.10] |
| SR×H3 | 0.22 | 0.52 | 0.42 | .672 | 1 | 1.25 | [0.45, 3.46] |

*Notes:* Note. Reference condition: H1_C (1H+2AI Contrarian) in CSW task; Analysis includes all identification judgments across all group conditions.

### Table 15 (p. 37) — Logistic Regression Results: AI Over-ascription (Human targets only)

Cells found on the page: 60/60 (table_cells).

| Predictor | 𝛽 | SE | 𝑧 | 𝑝 | 𝑝 adj | OR | [95% CI] |
|---|---|---|---|---|---|---|---|
| Intercept | -0.88 | 0.28 | -3.18 | .001 | .070 | 0.41 | [0.24, 0.71] |
| ED | 0.16 | 0.38 | 0.42 | .677 | 1 | 1.17 | [0.55, 2.47] |
| SR | -0.47 | 0.29 | -1.67 | .096 | 1 | 0.62 | [0.36, 1.09] |
| H2_S | 0.07 | 0.39 | 0.17 | .863 | 1 | 1.07 | [0.50, 2.29] |
| H3 | 0.16 | 0.32 | 0.49 | .621 | 1 | 1.17 | [0.62, 2.19] |
| ED×H2_S | -0.23 | 0.53 | -0.43 | .666 | 1 | 0.79 | [0.28, 2.24] |
| SR×H2_S | 0.37 | 0.40 | 0.93 | .354 | 1 | 1.45 | [0.66, 3.17] |
| ED×H3 | -0.07 | 0.44 | -0.15 | .880 | 1 | 0.94 | [0.40, 2.21] |
| SR×H3 | 0.40 | 0.36 | 1.10 | .270 | 1 | 1.49 | [0.73, 3.02] |

*Notes:* Note. Over-ascription: Human teammates incorrectly identified as AI agents; Reference condition: H2_C (2H+1AI Contrarian) in CSW task; Analysis limited to human targets that could be misclassified as AI.

### Table 16 (p. 39) — Fixed effects for standardised team satisfaction (standardised; 𝑁= 905, groups= 572). Estimates (Est.), standard errors (SE), degrees of freedom (df / 𝑑𝑓Satt), and 𝑝-values from the linear mixed-effects model (LMM) and from cluster-robust (CR2) inference with Satterthwaite-adjusted degrees of freedom. Holm-adjusted 𝑝-values control the family-wise error rate across fixed effects per DV.

Cells found on the page: 60/60 (table_cells).

| Term | Est. | SE | 𝑑𝑓 | 𝑝 | 𝑝 Holm | Est. | SE | 𝑑𝑓 Satt | 𝑝Satt | 𝑝Holm |
|---|---|---|---|---|---|---|---|---|---|---|
| (Intercept) | 0.112 | 0.120 | 183 | .352 | 1.00 | 0.112 | 0.094 | 32 | .245 | 1.00 |
| Task: Ethics | -0.115 | 0.168 | 182 | .494 | 1.00 | -0.115 | 0.153 | 65 | .454 | 1.00 |
| Task: Analytical | 0.026 | 0.167 | 183 | .876 | 1.00 | 0.026 | 0.132 | 66 | .843 | 1.00 |
| H2_C | -0.414 | 0.181 | 267 | .023 | .413 | -0.414 | 0.192 | 64 | .035 | .627 |
| H2_S | 0.092 | 0.184 | 289 | .617 | 1.00 | 0.092 | 0.153 | 63 | .550 | 1.00 |
| H1_C | -0.451 | 0.218 | 572 | .039 | .658 | -0.451 | 0.271 | 51 | .102 | 1.00 |
| H1_S | -0.171 | 0.220 | 579 | .438 | 1.00 | -0.171 | 0.231 | 49 | .463 | 1.00 |
| H1_M | 0.192 | 0.218 | 572 | .378 | 1.00 | 0.192 | 0.194 | 51 | .327 | 1.00 |
| Ethics×H2_C | 0.299 | 0.256 | 266 | .242 | 1.00 | 0.299 | 0.261 | 127 | .254 | 1.00 |
| Analytical×H2_C | 0.333 | 0.256 | 266 | .194 | 1.00 | 0.333 | 0.252 | 126 | .189 | 1.00 |
| Ethics×H2_S | 0.025 | 0.259 | 268 | .924 | 1.00 | 0.025 | 0.220 | 123 | .911 | 1.00 |
| Analytical×H2_S | -0.111 | 0.258 | 277 | .666 | 1.00 | -0.111 | 0.217 | 125 | .608 | 1.00 |
| Ethics×H1_C | 0.145 | 0.309 | 577 | .639 | 1.00 | 0.145 | 0.382 | 99 | .705 | 1.00 |
| Analytical×H1_C | 0.095 | 0.309 | 580 | .759 | 1.00 | 0.095 | 0.358 | 99 | .792 | 1.00 |
| Ethics×H1_S | 0.121 | 0.309 | 577 | .695 | 1.00 | 0.121 | 0.316 | 99 | .702 | 1.00 |
| Analytical×H1_S | 0.234 | 0.310 | 583 | .452 | 1.00 | 0.234 | 0.292 | 97 | .426 | 1.00 |
| Ethics×H1_M | -0.554 | 0.307 | 573 | .072 | 1.00 | -0.554 | 0.315 | 102 | .082 | 1.00 |
| Analytical×H1_M | -0.423 | 0.307 | 577 | .169 | 1.00 | -0.423 | 0.303 | 101 | .167 | 1.00 |

*Notes:* Note. Estimates are relative to the reference condition of three human teammates (H3) working on the Creative task. Holm correction was applied within each family of fixed effects (LMM and CR2) per dependent variable. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 17 (p. 40) — Estimated marginal means of team satisfaction (standardised) by Task and Condition (𝑁= 905, groups= 572).

Cells found on the page: 60/60 (table_cells).

| Task | Condition | Est. | 95% CI | SE | df |
|---|---|---|---|---|---|
| Creative | H3 | 0.112 | [-0.124, 0.347] | 0.120 | 250 |
|  | H2_C | -0.302 | [-0.568, -0.036] | 0.136 | 459 |
|  | H2_S | 0.204 | [-0.072, 0.479] | 0.140 | 508 |
|  | H1_C | -0.340 | [-0.696, 0.017] | 0.182 | 860 |
|  | H1_S | -0.059 | [-0.422, 0.304] | 0.185 | 860 |
|  | H1_M | 0.303 | [-0.053, 0.660] | 0.182 | 860 |
| Ethics | H3 | -0.004 | [-0.236, 0.229] | 0.118 | 246 |
|  | H2_C | -0.118 | [-0.387, 0.151] | 0.137 | 453 |
|  | H2_S | 0.113 | [-0.158, 0.384] | 0.138 | 408 |
|  | H1_C | -0.310 | [-0.673, 0.053] | 0.185 | 860 |
|  | H1_S | -0.053 | [-0.410, 0.304] | 0.182 | 860 |
|  | H1_M | -0.366 | [-0.723, -0.009] | 0.182 | 860 |
| Analytical | H3 | 0.138 | [-0.092, 0.367] | 0.117 | 249 |
|  | H2_C | 0.057 | [-0.214, 0.329] | 0.138 | 446 |
|  | H2_S | 0.118 | [-0.153, 0.390] | 0.138 | 446 |
|  | H1_C | -0.219 | [-0.582, 0.144] | 0.185 | 860 |
|  | H1_S | 0.200 | [-0.163, 0.563] | 0.185 | 860 |
|  | H1_M | -0.093 | [-0.450, 0.264] | 0.182 | 860 |

*Notes:* Note. Est. = estimated marginal mean of team satisfaction; CI = confidence interval; SE = standard error; df = degrees of freedom. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 18 (p. 41) — Fixed effects for team satisfaction (BDI-controlled; 𝑁= 871, groups= 556). Estimates (Est.), standard errors (SE), degrees of freedom (df / 𝑑𝑓Satt), and 𝑝-values from the linear mixed-effects model (LMM) and from cluster-robust (CR2) inference with Satterthwaite-adjusted degrees of freedom. Holm-adjusted 𝑝-values control the family-wise error rate across fixed effects per DV.

Cells found on the page: 60/60 (table_cells).

| Term | Est. | SE | 𝑑𝑓 | 𝑝 | 𝑝 Holm | Est. | SE | 𝑑𝑓 Satt | 𝑝Satt | 𝑝Holm |
|---|---|---|---|---|---|---|---|---|---|---|
| (Intercept) | 0.068 | 0.124 | 175 | .584 | 1.00 | 0.068 | 0.098 | 33 | .492 | 1.00 |
| Task: Ethics | -0.093 | 0.173 | 172 | .593 | 1.00 | -0.093 | 0.153 | 65 | .546 | 1.00 |
| Task: Analytical | 0.030 | 0.172 | 167 | .862 | 1.00 | 0.030 | 0.132 | 65 | .821 | 1.00 |
| H2_C | -0.379 | 0.190 | 256 | .047 | .835 | -0.379 | 0.207 | 62 | .073 | 1.00 |
| H2_S | 0.132 | 0.190 | 278 | .487 | 1.00 | 0.132 | 0.153 | 64 | .391 | 1.00 |
| H1_C | -0.447 | 0.224 | 538 | .046 | .835 | -0.447 | 0.276 | 50 | .112 | 1.00 |
| H1_S | -0.143 | 0.227 | 546 | .530 | 1.00 | -0.143 | 0.245 | 48 | .563 | 1.00 |
| H1_M | 0.285 | 0.225 | 543 | .206 | 1.00 | 0.285 | 0.206 | 51 | .171 | 1.00 |
| BDI | 0.300 | 0.124 | 798 | .016 | .295 | 0.300 | 0.125 | 256 | .017 | .329 |
| Ethics×H2_C | 0.294 | 0.265 | 252 | .268 | 1.00 | 0.294 | 0.272 | 124 | .282 | 1.00 |
| Analytical×H2_C | 0.338 | 0.264 | 247 | .202 | 1.00 | 0.338 | 0.262 | 123 | .200 | 1.00 |
| Ethics×H2_S | 0.005 | 0.266 | 254 | .985 | 1.00 | 0.005 | 0.220 | 123 | .982 | 1.00 |
| Analytical×H2_S | -0.110 | 0.264 | 255 | .679 | 1.00 | -0.110 | 0.215 | 125 | .612 | 1.00 |
| Ethics×H1_C | 0.170 | 0.316 | 539 | .590 | 1.00 | 0.170 | 0.388 | 99 | .662 | 1.00 |
| Analytical×H1_C | 0.055 | 0.324 | 552 | .865 | 1.00 | 0.055 | 0.383 | 88 | .886 | 1.00 |
| Ethics×H1_S | 0.157 | 0.318 | 543 | .621 | 1.00 | 0.157 | 0.328 | 96 | .633 | 1.00 |
| Analytical×H1_S | 0.218 | 0.319 | 544 | .495 | 1.00 | 0.218 | 0.305 | 94 | .477 | 1.00 |
| Ethics×H1_M | -0.618 | 0.316 | 540 | .051 | .835 | -0.618 | 0.328 | 99 | .062 | 1.00 |
| Analytical×H1_M | -0.451 | 0.319 | 543 | .158 | 1.00 | -0.451 | 0.327 | 94 | .171 | 1.00 |

*Notes:* Note. Estimates are relative to the reference condition of three human teammates (H3) working on the Creative task. Holm correction was applied within each family of fixed effects (LMM and CR2) per dependent variable. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 19 (p. 42) — Estimated marginal means of team satisfaction by Task and Condition (N=871, groups=556)

Cells found on the page: 60/60 (table_cells).

| Task | Condition | Est. | 95% CI | SE | df |
|---|---|---|---|---|---|
| Creative | H3 | 0.068 | [-0.177, 0.313] | 0.124 | 175 |
|  | H2_C | -0.311 | [-0.592, -0.030] | 0.143 | 346 |
|  | H2_S | 0.200 | [-0.083, 0.484] | 0.144 | 402 |
|  | H1_C | -0.379 | [-0.746, -0.013] | 0.187 | 808 |
|  | H1_S | -0.075 | [-0.448, 0.299] | 0.190 | 808 |
|  | H1_M | 0.353 | [-0.014, 0.720] | 0.187 | 808 |
| Ethics | H3 | -0.025 | [-0.265, 0.216] | 0.122 | 174 |
|  | H2_C | -0.110 | [-0.386, 0.167] | 0.141 | 343 |
|  | H2_S | 0.113 | [-0.166, 0.392] | 0.142 | 300 |
|  | H1_C | -0.302 | [-0.669, 0.065] | 0.187 | 808 |
|  | H1_S | -0.010 | [-0.378, 0.358] | 0.187 | 809 |
|  | H1_M | -0.358 | [-0.725, 0.010] | 0.187 | 808 |
| Analytical | H3 | 0.098 | [-0.139, 0.335] | 0.120 | 164 |
|  | H2_C | 0.057 | [-0.220, 0.334] | 0.141 | 328 |
|  | H2_S | 0.121 | [-0.155, 0.396] | 0.140 | 320 |
|  | H1_C | -0.294 | [-0.690, 0.101] | 0.202 | 809 |
|  | H1_S | 0.173 | [-0.200, 0.546] | 0.190 | 808 |
|  | H1_M | -0.068 | [-0.449, 0.314] | 0.194 | 809 |

*Notes:* Note. Est. = estimated marginal mean of team satisfaction; CI = confidence interval; SE = standard error; df = degrees of freedom. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 20 (p. 43) — Fixed effects for psychological safety (standardised; 𝑁= 905, groups= 572). Estimates (Est.), standard errors (SE), degrees of freedom (df / 𝑑𝑓Satt), and 𝑝-values from the linear mixed-effects model (LMM) and from cluster-robust (CR2) inference with Satterthwaite-adjusted degrees of freedom. Holm-adjusted 𝑝-values control the family-wise error rate across fixed effects per DV.

Cells found on the page: 60/60 (table_cells).

| Term | Est. | SE | 𝑑𝑓 | 𝑝 | 𝑝 Holm | Est. | SE | 𝑑𝑓 Satt | 𝑝Satt | 𝑝Holm |
|---|---|---|---|---|---|---|---|---|---|---|
| (Intercept) | 0.187 | 0.115 | 190 | .106 | 1.00 | 0.187 | 0.094 | 32 | .056 | .782 |
| Task: Ethics | -0.211 | 0.162 | 189 | .194 | 1.00 | -0.211 | 0.145 | 65 | .152 | 1.00 |
| Task: Analytical | -0.007 | 0.161 | 190 | .966 | 1.00 | -0.007 | 0.134 | 66 | .959 | 1.00 |
| H2_C | -0.671 | 0.174 | 279 | < .001 | .003 | -0.671 | 0.169 | 64 | < .001 | .003 |
| H2_S | 0.152 | 0.178 | 301 | .393 | 1.00 | 0.152 | 0.148 | 63 | .308 | 1.00 |
| H1_C | -0.881 | 0.211 | 593 | < .001 | < .001 | -0.881 | 0.281 | 51 | .003 | .049 |
| H1_S | -0.200 | 0.213 | 599 | .348 | 1.00 | -0.200 | 0.222 | 49 | .371 | 1.00 |
| H1_M | 0.053 | 0.211 | 593 | .803 | 1.00 | 0.053 | 0.209 | 51 | .802 | 1.00 |
| Ethics×H2_C | 0.604 | 0.247 | 279 | .015 | .239 | 0.604 | 0.248 | 127 | .016 | .262 |
| Analytical×H2_C | 0.362 | 0.247 | 278 | .143 | 1.00 | 0.362 | 0.238 | 126 | .131 | 1.00 |
| Ethics×H2_S | 0.196 | 0.250 | 280 | .434 | 1.00 | 0.196 | 0.200 | 123 | .331 | 1.00 |
| Analytical×H2_S | -0.155 | 0.249 | 289 | .534 | 1.00 | -0.155 | 0.211 | 125 | .464 | 1.00 |
| Ethics×H1_C | 0.300 | 0.299 | 597 | .316 | 1.00 | 0.300 | 0.371 | 99 | .421 | 1.00 |
| Analytical×H1_C | 0.284 | 0.299 | 601 | .342 | 1.00 | 0.284 | 0.373 | 99 | .448 | 1.00 |
| Ethics×H1_S | 0.580 | 0.299 | 597 | .053 | .800 | 0.580 | 0.290 | 99 | .048 | .723 |
| Analytical×H1_S | 0.281 | 0.301 | 604 | .351 | 1.00 | 0.281 | 0.299 | 97 | .350 | 1.00 |
| Ethics×H1_M | -0.221 | 0.298 | 594 | .457 | 1.00 | -0.221 | 0.314 | 101 | .482 | 1.00 |
| Analytical×H1_M | -0.490 | 0.297 | 597 | .099 | 1.00 | -0.490 | 0.306 | 101 | .112 | 1.00 |

*Notes:* Note. Estimates are relative to the reference condition of three human teammates (H3) working on the Creative task. Holm correction was applied within each family of fixed effects (LMM and CR2) per dependent variable. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 21 (p. 44) — Estimated marginal means of psychological safety (standardised) by Task and Condition (𝑁= 905, groups= 572).

Cells found on the page: 60/60 (table_cells).

| Task | Condition | Est. | 95% CI | SE | df |
|---|---|---|---|---|---|
| Creative | H3 | 0.187 | [-0.040, 0.414] | 0.115 | 245 |
|  | H2_C | -0.484 | [-0.741, -0.226] | 0.131 | 460 |
|  | H2_S | 0.339 | [0.073, 0.606] | 0.136 | 509 |
|  | H1_C | -0.694 | [-1.041, -0.347] | 0.177 | 864 |
|  | H1_S | -0.013 | [-0.366, 0.339] | 0.180 | 864 |
|  | H1_M | 0.240 | [-0.107, 0.586] | 0.177 | 864 |
| Ethics | H3 | -0.024 | [-0.247, 0.200] | 0.114 | 242 |
|  | H2_C | -0.091 | [-0.351, 0.169] | 0.132 | 453 |
|  | H2_S | 0.324 | [0.062, 0.586] | 0.133 | 408 |
|  | H1_C | -0.605 | [-0.957, -0.252] | 0.180 | 864 |
|  | H1_S | 0.356 | [0.009, 0.703] | 0.177 | 864 |
|  | H1_M | -0.192 | [-0.539, 0.154] | 0.177 | 864 |
| Analytical | H3 | 0.180 | [-0.041, 0.401] | 0.112 | 244 |
|  | H2_C | -0.128 | [-0.391, 0.134] | 0.133 | 446 |
|  | H2_S | 0.177 | [-0.085, 0.440] | 0.133 | 446 |
|  | H1_C | -0.417 | [-0.770, -0.064] | 0.180 | 864 |
|  | H1_S | 0.261 | [-0.092, 0.613] | 0.180 | 864 |
|  | H1_M | -0.258 | [-0.604, 0.089] | 0.177 | 864 |

*Notes:* Note. Est. = estimated marginal mean of psychological safety (standardised); CI = confidence interval; SE = standard error; df = degrees of freedom. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 22 (p. 45) — Fixed effects for psychological safety (BDI-controlled; 𝑁= 871, groups= 556). Estimates (Est.), standard errors (SE), degrees of freedom (df / 𝑑𝑓Satt), and 𝑝-values from the linear mixed-effects model (LMM) and from cluster-robust (CR2) inference with Satterthwaite-adjusted degrees of freedom. Holm-adjusted 𝑝-values control the family-wise error rate across fixed effects per DV.

Cells found on the page: 60/60 (table_cells).

| Term | Est. | SE | 𝑑𝑓 | 𝑝 | 𝑝 Holm | Est. | SE | 𝑑𝑓 Satt | 𝑝Satt | 𝑝Holm |
|---|---|---|---|---|---|---|---|---|---|---|
| (Intercept) | 0.157 | 0.119 | 190 | .191 | 1.00 | 0.157 | 0.096 | 33 | .113 | 1.00 |
| Task: Ethics | -0.193 | 0.166 | 187 | .247 | 1.00 | -0.193 | 0.147 | 65 | .193 | 1.00 |
| Task: Analytical | -0.019 | 0.165 | 181 | .911 | 1.00 | -0.019 | 0.135 | 65 | .891 | 1.00 |
| H2_C | -0.670 | 0.183 | 277 | < .001 | .005 | -0.670 | 0.179 | 62 | < .001 | .007 |
| H2_S | 0.215 | 0.183 | 299 | .241 | 1.00 | 0.215 | 0.154 | 64 | .166 | 1.00 |
| H1_C | -0.814 | 0.216 | 563 | < .001 | .003 | -0.814 | 0.288 | 50 | .007 | .121 |
| H1_S | -0.187 | 0.219 | 571 | .392 | 1.00 | -0.187 | 0.233 | 48 | .425 | 1.00 |
| H1_M | 0.165 | 0.217 | 568 | .448 | 1.00 | 0.165 | 0.212 | 50 | .442 | 1.00 |
| BDI | 0.263 | 0.120 | 807 | .028 | .447 | 0.263 | 0.117 | 257 | .025 | .402 |
| Ethics×H2_C | 0.638 | 0.255 | 272 | .013 | .218 | 0.638 | 0.255 | 124 | .014 | .231 |
| Analytical×H2_C | 0.400 | 0.254 | 266 | .117 | 1.00 | 0.400 | 0.246 | 123 | .106 | 1.00 |
| Ethics×H2_S | 0.142 | 0.256 | 274 | .580 | 1.00 | 0.142 | 0.207 | 122 | .494 | 1.00 |
| Analytical×H2_S | -0.175 | 0.254 | 275 | .493 | 1.00 | -0.175 | 0.214 | 125 | .416 | 1.00 |
| Ethics×H1_C | 0.253 | 0.304 | 565 | .406 | 1.00 | 0.253 | 0.378 | 98 | .505 | 1.00 |
| Analytical×H1_C | 0.162 | 0.312 | 577 | .603 | 1.00 | 0.162 | 0.393 | 88 | .681 | 1.00 |
| Ethics×H1_S | 0.612 | 0.306 | 568 | .046 | .655 | 0.612 | 0.302 | 96 | .045 | .681 |
| Analytical×H1_S | 0.276 | 0.307 | 569 | .369 | 1.00 | 0.276 | 0.309 | 94 | .373 | 1.00 |
| Ethics×H1_M | -0.264 | 0.304 | 565 | .387 | 1.00 | -0.264 | 0.319 | 98 | .411 | 1.00 |
| Analytical×H1_M | -0.622 | 0.308 | 569 | .044 | .655 | -0.622 | 0.316 | 93 | .052 | .727 |

*Notes:* Note. Estimates are relative to the reference condition of three human teammates (H3) working on the Creative task. Holm correction was applied within each family of fixed effects (LMM and CR2) per dependent variable. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 23 (p. 46) — Estimated marginal means of psychological safety (standardised) by Task and Condition (N=871, groups=556).

Cells found on the page: 60/60 (table_cells).

| Task | Condition | Est. | 95% CI | SE | df |
|---|---|---|---|---|---|
| Creative | H3 | 0.157 | [-0.079, 0.392] | 0.119 | 190 |
|  | H2_C | -0.514 | [-0.785, -0.243] | 0.138 | 370 |
|  | H2_S | 0.372 | [0.099, 0.644] | 0.139 | 427 |
|  | H1_C | -0.658 | [-1.011, -0.304] | 0.180 | 815 |
|  | H1_S | -0.031 | [-0.391, 0.329] | 0.183 | 815 |
|  | H1_M | 0.321 | [-0.033, 0.676] | 0.181 | 815 |
| Ethics | H3 | -0.036 | [-0.267, 0.194] | 0.117 | 189 |
|  | H2_C | -0.068 | [-0.334, 0.197] | 0.135 | 367 |
|  | H2_S | 0.321 | [0.052, 0.589] | 0.136 | 323 |
|  | H1_C | -0.598 | [-0.951, -0.244] | 0.180 | 815 |
|  | H1_S | 0.388 | [0.033, 0.743] | 0.181 | 816 |
|  | H1_M | -0.135 | [-0.490, 0.219] | 0.181 | 815 |
| Analytical | H3 | 0.138 | [-0.090, 0.366] | 0.115 | 178 |
|  | H2_C | -0.132 | [-0.399, 0.135] | 0.136 | 352 |
|  | H2_S | 0.179 | [-0.086, 0.444] | 0.135 | 343 |
|  | H1_C | -0.514 | [-0.896, -0.132] | 0.195 | 816 |
|  | H1_S | 0.227 | [-0.133, 0.587] | 0.183 | 815 |
|  | H1_M | -0.319 | [-0.687, 0.049] | 0.187 | 816 |

*Notes:* Note. Est. = estimated marginal mean of psychological safety (standardised); CI = confidence interval; SE = standard error; df = degrees of freedom. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 24 (p. 47) — Fixed effects for group discussion quality (standardised; groups= 572). Estimates (Est.), standard errors (SE), degrees of freedom (df / 𝑑𝑓Satt), and 𝑝-values from the linear model (OLS) and CR2-robust inference. Holm-adjusted 𝑝-values control the family-wise error rate across fixed effects per DV.

Cells found on the page: 60/60 (table_cells).

| Term | Est. | SE | 𝑑𝑓 | 𝑝 | 𝑝 Holm | Est. | SE | 𝑑𝑓 Satt | 𝑝Satt | 𝑝Holm |
|---|---|---|---|---|---|---|---|---|---|---|
| (Intercept) | 0.121 | 0.164 | 562 | .458 | 1.00 | 0.121 | 0.137 | 33 | .383 | 1.00 |
| Task: Ethics | -0.467 | 0.230 | 562 | .043 | .511 | -0.467 | 0.215 | 67 | .033 | .401 |
| Task: Analytical | -0.088 | 0.228 | 562 | .701 | 1.00 | -0.088 | 0.199 | 68 | .661 | 1.00 |
| H2_C | -0.856 | 0.230 | 562 | < .001 | .004 | -0.856 | 0.202 | 67 | < .001 | .001 |
| H2_S | 0.590 | 0.230 | 562 | .010 | .156 | 0.590 | 0.166 | 67 | .001 | .012 |
| H1_C | -0.747 | 0.239 | 562 | .002 | .032 | -0.747 | 0.295 | 61 | .014 | .179 |
| H1_S | 0.644 | 0.241 | 562 | .008 | .125 | 0.644 | 0.219 | 59 | .005 | .069 |
| H1_M | 0.130 | 0.239 | 562 | .586 | 1.00 | 0.130 | 0.202 | 61 | .522 | 1.00 |
| Ethics×H2_C | 0.732 | 0.325 | 562 | .025 | .319 | 0.732 | 0.286 | 134 | .011 | .160 |
| Analytical×H2_C | 0.813 | 0.325 | 562 | .013 | .178 | 0.813 | 0.275 | 133 | .004 | .059 |
| Ethics×H2_S | 0.069 | 0.329 | 562 | .833 | 1.00 | 0.069 | 0.278 | 130 | .803 | 1.00 |
| Analytical×H2_S | 0.135 | 0.325 | 562 | .678 | 1.00 | 0.135 | 0.239 | 133 | .573 | 1.00 |
| Ethics×H1_C | 0.032 | 0.338 | 562 | .926 | 1.00 | 0.032 | 0.369 | 121 | .932 | 1.00 |
| Analytical×H1_C | 0.420 | 0.337 | 562 | .213 | 1.00 | 0.420 | 0.408 | 121 | .305 | 1.00 |
| Ethics×H1_S | -0.404 | 0.338 | 562 | .233 | 1.00 | -0.404 | 0.358 | 121 | .261 | 1.00 |
| Analytical×H1_S | -0.145 | 0.339 | 562 | .670 | 1.00 | -0.145 | 0.357 | 119 | .686 | 1.00 |
| Ethics×H1_M | -0.361 | 0.337 | 562 | .284 | 1.00 | -0.361 | 0.330 | 122 | .277 | 1.00 |
| Analytical×H1_M | 0.045 | 0.336 | 562 | .892 | 1.00 | 0.045 | 0.312 | 123 | .884 | 1.00 |

*Notes:* Note. Estimates are relative to the reference condition of three human teammates (H3) working on the Creative task. Holm correction was applied within each family of fixed effects (OLS and CR2) per dependent variable. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 25 (p. 48) — Estimated marginal means of group discussion quality (standardised) by Task and Condition (𝑁= 905, groups= 572).

Cells found on the page: 60/60 (table_cells).

| Task | Condition | Est. | 95% CI | SE | df |
|---|---|---|---|---|---|
| Creative | H3 | 0.121 | [-0.200, 0.443] | 0.164 | 554 |
|  | H2_C | -0.735 | [-1.052, -0.418] | 0.161 | 554 |
|  | H2_S | 0.712 | [0.395, 1.028] | 0.161 | 554 |
|  | H1_C | -0.626 | [-0.968, -0.284] | 0.174 | 554 |
|  | H1_S | 0.765 | [0.417, 1.113] | 0.177 | 554 |
|  | H1_M | 0.252 | [-0.090, 0.594] | 0.174 | 554 |
| Ethics | H3 | -0.345 | [-0.662, -0.029] | 0.161 | 554 |
|  | H2_C | -0.469 | [-0.791, -0.148] | 0.164 | 554 |
|  | H2_S | 0.314 | [-0.022, 0.651] | 0.171 | 554 |
|  | H1_C | -1.061 | [-1.409, -0.713] | 0.177 | 554 |
|  | H1_S | -0.106 | [-0.448, 0.236] | 0.174 | 554 |
|  | H1_M | -0.576 | [-0.918, -0.234] | 0.174 | 554 |
| Analytical | H3 | 0.034 | [-0.279, 0.346] | 0.159 | 554 |
|  | H2_C | -0.010 | [-0.336, 0.316] | 0.166 | 554 |
|  | H2_S | 0.759 | [0.433, 1.085] | 0.166 | 554 |
|  | H1_C | -0.293 | [-0.641, 0.054] | 0.177 | 554 |
|  | H1_S | 0.533 | [0.185, 0.881] | 0.177 | 554 |
|  | H1_M | 0.209 | [-0.133, 0.552] | 0.174 | 554 |

*Notes:* Note. Est. = estimated marginal mean of group discussion quality (standardised); CI = confidence interval; SE = standard error; df = degrees of freedom. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 26 (p. 49) — Fixed effects for group discussion quality (groups= 556). Estimates (Est.), standard errors (SE), degrees of freedom (df / 𝑑𝑓 Satt), and 𝑝-values from the linear model (LM) and from cluster-robust (CR2) inference with Satterthwaite-adjusted degrees of freedom. Holm-adjusted 𝑝-values control the family-wise error rate across fixed effects per DV.

Cells found on the page: 60/60 (table_cells).

| Term | Est. | SE | 𝑑𝑓 | 𝑝 | 𝑝 Holm | Est. | SE | 𝑑𝑓 Satt | 𝑝Satt | 𝑝Holm |
|---|---|---|---|---|---|---|---|---|---|---|
| (Intercept) | 0.124 | 0.162 | 537 | .443 | 1.00 | 0.124 | 0.141 | 35 | .383 | 1.00 |
| Task: Ethics | -0.468 | 0.225 | 537 | .038 | .490 | -0.468 | 0.216 | 67 | .034 | .439 |
| Task: Analytical | -0.009 | 0.224 | 537 | .968 | 1.00 | -0.009 | 0.186 | 67 | .961 | 1.00 |
| H2_C | -0.853 | 0.230 | 537 | < .001 | .004 | -0.853 | 0.212 | 67 | < .001 | .003 |
| H2_S | 0.587 | 0.226 | 537 | .010 | .162 | 0.587 | 0.169 | 68 | < .001 | .016 |
| H1_C | -0.795 | 0.236 | 537 | < .001 | .015 | -0.795 | 0.300 | 60 | .010 | .155 |
| H1_S | 0.621 | 0.239 | 537 | .010 | .162 | 0.621 | 0.222 | 59 | .007 | .119 |
| H1_M | 0.132 | 0.238 | 537 | .580 | 1.00 | 0.132 | 0.211 | 61 | .534 | 1.00 |
| BDIgroup mean | -0.020 | 0.173 | 537 | .910 | 1.00 | -0.020 | 0.182 | 222 | .915 | 1.00 |
| Ethics×H2_C | 0.727 | 0.320 | 537 | .024 | .353 | 0.727 | 0.292 | 132 | .014 | .195 |
| Analytical×H2_C | 0.728 | 0.321 | 537 | .024 | .353 | 0.728 | 0.271 | 131 | .008 | .133 |
| Ethics×H2_S | 0.071 | 0.321 | 537 | .826 | 1.00 | 0.071 | 0.278 | 130 | .801 | 1.00 |
| Analytical×H2_S | 0.056 | 0.319 | 537 | .859 | 1.00 | 0.056 | 0.228 | 133 | .805 | 1.00 |
| Ethics×H1_C | 0.078 | 0.332 | 537 | .814 | 1.00 | 0.078 | 0.373 | 119 | .834 | 1.00 |
| Analytical×H1_C | 0.600 | 0.339 | 537 | .077 | .930 | 0.600 | 0.377 | 110 | .114 | 1.00 |
| Ethics×H1_S | -0.369 | 0.334 | 537 | .269 | 1.00 | -0.369 | 0.365 | 117 | .314 | 1.00 |
| Analytical×H1_S | -0.220 | 0.335 | 537 | .512 | 1.00 | -0.220 | 0.359 | 116 | .541 | 1.00 |
| Ethics×H1_M | -0.334 | 0.332 | 537 | .315 | 1.00 | -0.334 | 0.338 | 119 | .324 | 1.00 |
| Analytical×H1_M | -0.050 | 0.335 | 537 | .882 | 1.00 | -0.050 | 0.318 | 115 | .876 | 1.00 |

*Notes:* Note. Estimates are relative to the reference condition of three human teammates (H3) working on the Creative task. Holm correction was applied within each family of fixed effects (LM and CR2) per dependent variable. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 27 (p. 50) — Estimated marginal means of group discussion quality by Task and Condition (groups= 556)

Cells found on the page: 60/60 (table_cells).

| Task | Condition | Est. | 95% CI | SE | df |
|---|---|---|---|---|---|
| Creative | H3 | 0.124 | [-0.193, 0.442] | 0.162 | 537 |
|  | H2_C | -0.729 | [-1.048, -0.410] | 0.162 | 537 |
|  | H2_S | 0.712 | [0.402, 1.021] | 0.157 | 537 |
|  | H1_C | -0.671 | [-1.011, -0.331] | 0.173 | 537 |
|  | H1_S | 0.745 | [0.399, 1.091] | 0.176 | 537 |
|  | H1_M | 0.256 | [-0.084, 0.597] | 0.173 | 537 |
| Ethics | H3 | -0.344 | [-0.654, -0.034] | 0.158 | 537 |
|  | H2_C | -0.470 | [-0.784, -0.156] | 0.160 | 537 |
|  | H2_S | 0.314 | [-0.015, 0.643] | 0.167 | 537 |
|  | H1_C | -1.061 | [-1.401, -0.721] | 0.173 | 537 |
|  | H1_S | -0.092 | [-0.434, 0.249] | 0.174 | 537 |
|  | H1_M | -0.546 | [-0.887, -0.206] | 0.173 | 537 |
| Analytical | H3 | 0.115 | [-0.197, 0.427] | 0.159 | 537 |
|  | H2_C | -0.010 | [-0.329, 0.309] | 0.162 | 537 |
|  | H2_S | 0.759 | [0.440, 1.078] | 0.162 | 537 |
|  | H1_C | -0.080 | [-0.447, 0.287] | 0.187 | 537 |
|  | H1_S | 0.516 | [0.170, 0.862] | 0.176 | 537 |
|  | H1_M | 0.198 | [-0.157, 0.552] | 0.180 | 537 |

*Notes:* Note. Est. = estimated marginal mean of group discussion quality; CI = confidence interval; SE = standard error; df = degrees of freedom. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 28 (p. 52) — Fixed effects for individual performance gain (standardised; 𝑁= 905, groups= 572). Estimates (Est.), standard errors (SE), degrees of freedom (df / 𝑑𝑓Satt), and 𝑝-values from the linear mixed-effects model (LMM) and from cluster-robust (CR2) inference with Satterthwaite-adjusted degrees of freedom. Holm-adjusted 𝑝-values control the family-wise error rate across fixed effects per DV.

Cells found on the page: 60/60 (table_cells).

| Term | Est. | SE | 𝑑𝑓 | 𝑝 | 𝑝 Holm | Est. | SE | 𝑑𝑓 Satt | 𝑝Satt | 𝑝Holm |
|---|---|---|---|---|---|---|---|---|---|---|
| (Intercept) | -0.124 | 0.108 | 226 | .252 | 1.00 | -0.124 | 0.118 | 32 | .303 | 1.00 |
| Task: Ethics | 0.010 | 0.151 | 224 | .945 | 1.00 | 0.010 | 0.152 | 64 | .946 | 1.00 |
| Task: Analytical | -0.267 | 0.150 | 225 | .077 | 1.00 | -0.267 | 0.161 | 65 | .103 | 1.00 |
| H2_C | -0.028 | 0.167 | 350 | .869 | 1.00 | -0.028 | 0.181 | 63 | .879 | 1.00 |
| H2_S | 0.336 | 0.171 | 377 | .050 | .851 | 0.336 | 0.184 | 61 | .074 | 1.00 |
| H1_C | 0.252 | 0.209 | 716 | .229 | 1.00 | 0.252 | 0.185 | 48 | .179 | 1.00 |
| H1_S | 0.219 | 0.212 | 722 | .302 | 1.00 | 0.219 | 0.190 | 46 | .256 | 1.00 |
| H1_M | 0.177 | 0.209 | 716 | .398 | 1.00 | 0.177 | 0.198 | 48 | .375 | 1.00 |
| Ethics×H2_C | 0.005 | 0.236 | 348 | .984 | 1.00 | 0.005 | 0.262 | 124 | .986 | 1.00 |
| Analytical×H2_C | 0.876 | 0.236 | 349 | < .001 | .004 | 0.876 | 0.251 | 123 | < .001 | .012 |
| Ethics×H2_S | -0.207 | 0.239 | 352 | .387 | 1.00 | -0.207 | 0.239 | 120 | .389 | 1.00 |
| Analytical×H2_S | 0.049 | 0.239 | 363 | .836 | 1.00 | 0.049 | 0.244 | 121 | .839 | 1.00 |
| Ethics×H1_C | -0.099 | 0.297 | 720 | .739 | 1.00 | -0.099 | 0.277 | 93 | .720 | 1.00 |
| Analytical×H1_C | 0.182 | 0.297 | 723 | .541 | 1.00 | 0.182 | 0.274 | 93 | .509 | 1.00 |
| Ethics×H1_S | 0.280 | 0.297 | 720 | .347 | 1.00 | 0.280 | 0.276 | 93 | .313 | 1.00 |
| Analytical×H1_S | 0.406 | 0.299 | 726 | .175 | 1.00 | 0.406 | 0.277 | 91 | .147 | 1.00 |
| Ethics×H1_M | 0.117 | 0.296 | 717 | .693 | 1.00 | 0.117 | 0.272 | 95 | .669 | 1.00 |
| Analytical×H1_M | 0.283 | 0.295 | 720 | .338 | 1.00 | 0.283 | 0.279 | 95 | .312 | 1.00 |

*Notes:* Note. Estimates are relative to the reference condition of three human teammates (H3) working on the Creative task. Holm correction was applied within each family of fixed effects (LMM and CR2) per dependent variable. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 29 (p. 53) — Estimated marginal means of individual performance gain (standardised) by Task and Condition (𝑁= 905, groups= 572).

Cells found on the page: 60/60 (table_cells).

| Task | Condition | Est. | 95% CI | SE | df |
|---|---|---|---|---|---|
| Creative | H3 | -0.124 | [-0.336, 0.089] | 0.108 | 210 |
|  | H2_C | -0.151 | [-0.401, 0.099] | 0.127 | 468 |
|  | H2_S | 0.212 | [-0.049, 0.472] | 0.133 | 519 |
|  | H1_C | 0.129 | [-0.224, 0.481] | 0.180 | 884 |
|  | H1_S | 0.095 | [-0.263, 0.454] | 0.183 | 884 |
|  | H1_M | 0.054 | [-0.299, 0.406] | 0.180 | 884 |
| Ethics | H3 | -0.113 | [-0.322, 0.096] | 0.106 | 206 |
|  | H2_C | -0.136 | [-0.389, 0.116] | 0.128 | 461 |
|  | H2_S | 0.016 | [-0.237, 0.269] | 0.129 | 415 |
|  | H1_C | 0.040 | [-0.319, 0.398] | 0.183 | 884 |
|  | H1_S | 0.386 | [0.033, 0.738] | 0.180 | 884 |
|  | H1_M | 0.181 | [-0.172, 0.533] | 0.180 | 884 |
| Analytical | H3 | -0.390 | [-0.597, -0.184] | 0.105 | 209 |
|  | H2_C | 0.458 | [0.203, 0.712] | 0.130 | 453 |
|  | H2_S | -0.005 | [-0.260, 0.249] | 0.130 | 453 |
|  | H1_C | 0.044 | [-0.315, 0.402] | 0.183 | 884 |
|  | H1_S | 0.234 | [-0.124, 0.593] | 0.183 | 884 |
|  | H1_M | 0.070 | [-0.283, 0.423] | 0.180 | 884 |

*Notes:* Note. Est. = standardised marginal mean of individual performance gain; CI = confidence interval; SE = standard error; df = degrees of freedom. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 30 (p. 53) — Pairwise comparisons of analytical task conditions with 95% confidence intervals (CI), original and Holm-adjusted 𝑝-values.

Cells found on the page: 60/60 (table_cells).

| Contrast | Estimate | 95% CI | SE | df | 𝑝 | 𝑝 adj |
|---|---|---|---|---|---|---|
| H3 – H2_C | -0.848 | [-1.192, -0.504] | 0.175 | 348 | < .001 | < .001 |
| H3 – H1_S | -0.625 | [-1.021, -0.229] | 0.202 | 730 | .002 | .029 |
| H2_C – H2_S | 0.463 | [0.113, 0.813] | 0.178 | 474 | .010 | .126 |
| H3 – H2_S | -0.385 | [-0.698, -0.072] | 0.159 | 348 | .016 | .195 |
| H3 – H1_M | -0.460 | [-0.847, -0.073] | 0.196 | 724 | .019 | .213 |
| H3 – H1_C | -0.434 | [-0.829, -0.038] | 0.202 | 730 | .032 | .320 |
| H2_C – H1_C | 0.414 | [-0.010, 0.838] | 0.217 | 792 | .057 | .510 |
| H2_C – H1_M | 0.388 | [-0.027, 0.803] | 0.212 | 789 | .068 | .542 |
| H2_S – H1_S | -0.240 | [-0.641, 0.162] | 0.205 | 792 | .243 | 1.00 |
| H2_C – H1_S | 0.223 | [-0.202, 0.648] | 0.217 | 792 | .304 | 1.00 |
| H1_C – H1_S | -0.191 | [-0.660, 0.278] | 0.239 | 885 | .426 | 1.00 |
| H1_S – H1_M | 0.164 | [-0.296, 0.625] | 0.235 | 885 | .484 | 1.00 |
| H2_S – H1_M | -0.075 | [-0.468, 0.318] | 0.200 | 789 | .707 | 1.00 |
| H2_S – H1_C | -0.049 | [-0.450, 0.352] | 0.205 | 792 | .812 | 1.00 |
| H1_C – H1_M | -0.026 | [-0.488, 0.435] | 0.235 | 885 | .910 | 1.00 |

### Table 31 (p. 54) — Fixed effects for standardised individual performance gain (BDI-controlled; 𝑁= 871, groups= 556). Estimates (Est.), standard errors (SE), degrees of freedom (df / 𝑑𝑓 Satt), and 𝑝-values from the linear mixed-effects model (LMM) and from cluster-robust (CR2) inference with Satterthwaite-adjusted degrees of freedom. Holm-adjusted 𝑝-values control the family-wise error rate across fixed effects per DV.

Cells found on the page: 60/60 (table_cells).

| Term | Est. | SE | 𝑑𝑓 | 𝑝 | 𝑝 Holm | Est. | SE | 𝑑𝑓 Satt | 𝑝Satt | 𝑝Holm |
|---|---|---|---|---|---|---|---|---|---|---|
| (Intercept) | -0.170 | 0.111 | 232 | .125 | 1.00 | -0.170 | 0.122 | 32 | .173 | 1.00 |
| Task: Ethics | 0.046 | 0.154 | 228 | .764 | 1.00 | 0.046 | 0.156 | 64 | .768 | 1.00 |
| Task: Analytical | -0.226 | 0.153 | 221 | .139 | 1.00 | -0.226 | 0.165 | 64 | .174 | 1.00 |
| H2_C | -0.006 | 0.174 | 357 | .973 | 1.00 | -0.006 | 0.192 | 60 | .976 | 1.00 |
| H2_S | 0.434 | 0.175 | 385 | .014 | .245 | 0.434 | 0.193 | 61 | .028 | .475 |
| H1_C | 0.286 | 0.214 | 696 | .181 | 1.00 | 0.286 | 0.189 | 47 | .137 | 1.00 |
| H1_S | 0.249 | 0.217 | 703 | .252 | 1.00 | 0.249 | 0.196 | 45 | .211 | 1.00 |
| H1_M | 0.251 | 0.215 | 699 | .244 | 1.00 | 0.251 | 0.207 | 47 | .231 | 1.00 |
| BDI | 0.282 | 0.123 | 847 | .023 | .383 | 0.282 | 0.117 | 265 | .016 | .296 |
| Ethics×H2_C | -0.005 | 0.242 | 352 | .982 | 1.00 | -0.005 | 0.271 | 120 | .984 | 1.00 |
| Analytical×H2_C | 0.879 | 0.241 | 346 | < .001 | .006 | 0.879 | 0.259 | 119 | < .001 | .018 |
| Ethics×H2_S | -0.293 | 0.243 | 355 | .229 | 1.00 | -0.293 | 0.247 | 118 | .238 | 1.00 |
| Analytical×H2_S | -0.041 | 0.242 | 356 | .866 | 1.00 | -0.041 | 0.250 | 120 | .871 | 1.00 |
| Ethics×H1_C | -0.115 | 0.301 | 698 | .703 | 1.00 | -0.115 | 0.281 | 92 | .683 | 1.00 |
| Analytical×H1_C | 0.165 | 0.310 | 709 | .595 | 1.00 | 0.165 | 0.287 | 82 | .567 | 1.00 |
| Ethics×H1_S | 0.259 | 0.303 | 701 | .394 | 1.00 | 0.259 | 0.281 | 90 | .359 | 1.00 |
| Analytical×H1_S | 0.365 | 0.305 | 703 | .231 | 1.00 | 0.365 | 0.285 | 88 | .202 | 1.00 |
| Ethics×H1_M | 0.157 | 0.302 | 698 | .603 | 1.00 | 0.157 | 0.267 | 92 | .558 | 1.00 |
| Analytical×H1_M | 0.261 | 0.305 | 703 | .392 | 1.00 | 0.261 | 0.289 | 87 | .368 | 1.00 |

*Notes:* Note. Estimates are relative to the reference condition of three human teammates (H3) working on the Creative task. Holm correction was applied within each family of fixed effects (LMM and CR2) per dependent variable. Experimental conditions: H3 = three humans; H2_C = two humans + one contrarian AI; H2_S = two humans + one supportive AI; H1_C = one human + two contrarian AIs; H1_S = one human + two supportive AIs; H1_M = one human + one contrarian and one supportive AI. Task conditions: Creative (reference), Analytical (survival ranking), and Ethics (ethics dilemma).

### Table 32 (p. 55) — Estimated marginal means of standardised individual performance gain by Task and Condition (𝑁= 871, groups= 556).

Cells found on the page: 60/60 (table_cells).

| Task | Condition | Est. | 95% CI | SE | df |
|---|---|---|---|---|---|
| Creative | H3 | -0.170 | [-0.388, 0.048] | 0.111 | 214 |
|  | H2_C | -0.176 | [-0.438, 0.086] | 0.133 | 459 |
|  | H2_S | 0.263 | [-0.002, 0.529] | 0.135 | 519 |
|  | H1_C | 0.116 | [-0.244, 0.476] | 0.183 | 850 |
|  | H1_S | 0.078 | [-0.288, 0.444] | 0.187 | 850 |
|  | H1_M | 0.080 | [-0.280, 0.441] | 0.184 | 850 |
| Ethics | H3 | -0.124 | [-0.338, 0.090] | 0.109 | 212 |
|  | H2_C | -0.135 | [-0.392, 0.122] | 0.131 | 456 |
|  | H2_S | 0.016 | [-0.241, 0.274] | 0.131 | 409 |
|  | H1_C | 0.047 | [-0.313, 0.407] | 0.183 | 850 |
|  | H1_S | 0.383 | [0.022, 0.744] | 0.184 | 850 |
|  | H1_M | 0.284 | [-0.077, 0.644] | 0.184 | 850 |
| Analytical | H3 | -0.397 | [-0.607, -0.187] | 0.107 | 199 |
|  | H2_C | 0.476 | [0.219, 0.734] | 0.131 | 440 |
|  | H2_S | -0.004 | [-0.259, 0.251] | 0.130 | 431 |
|  | H1_C | 0.054 | [-0.334, 0.442] | 0.198 | 850 |
|  | H1_S | 0.217 | [-0.149, 0.583] | 0.186 | 850 |
|  | H1_M | 0.115 | [-0.259, 0.489] | 0.191 | 850 |

### Table 33 (p. 55) — Pairwise comparisons of analytical task conditions with 95% confidence intervals (CI), original and Holm-adjusted 𝑝-values (𝑁= 871, groups= 556).

Cells found on the page: 60/60 (table_cells).

| Contrast | Estimate | 95% CI | SE | df | 𝑝 | 𝑝 adj |
|---|---|---|---|---|---|---|
| H3 – H2_C | -0.873 | [-1.21, -0.540] | 0.169 | 337 | < .001 | < .001 |
| H3 – H1_S | -0.614 | [-1.04, -0.195] | 0.215 | 704 | .004 | .061 |
| H2_C – H2_S | 0.480 | [0.119, 0.841] | 0.184 | 459 | .009 | .123 |
| H3 – H1_M | -0.512 | [-0.943, -0.081] | 0.219 | 713 | .020 | .237 |
| H3 – H2_S | -0.393 | [-0.723, -0.063] | 0.168 | 333 | .020 | .237 |
| H3 – H1_C | -0.451 | [-0.892, -0.010] | 0.225 | 724 | .046 | .458 |
| H2_C – H1_C | 0.422 | [-0.043, 0.888] | 0.237 | 777 | .075 | .679 |
| H2_C – H1_M | 0.361 | [-0.092, 0.815] | 0.231 | 771 | .119 | .949 |
| H2_C – H1_S | 0.259 | [-0.187, 0.705] | 0.228 | 766 | .256 | 1.00 |
| H2_S – H1_S | -0.221 | [-0.667, 0.225] | 0.227 | 764 | .331 | 1.00 |
| H1_C – H1_S | -0.163 | [-0.694, 0.368] | 0.272 | 850 | .549 | 1.00 |
| H2_S – H1_M | -0.119 | [-0.570, 0.332] | 0.231 | 769 | .606 | 1.00 |
| H1_S – H1_M | 0.102 | [-0.421, 0.625] | 0.267 | 850 | .702 | 1.00 |
| H2_S – H1_C | -0.058 | [-0.521, 0.406] | 0.237 | 775 | .807 | 1.00 |
| H1_C – H1_M | -0.061 | [-0.596, 0.474] | 0.274 | 850 | .824 | 1.00 |

### Table 34 (p. 57) — CR2 Wald tests of BDI moderation effects across outcomes

Cells found on the page: 16/16 (table_cells).

| Outcome | Wald stat | 𝑑𝑓 1 | 𝑑𝑓2 | p |
|---|---|---|---|---|
| Performance gain (z) | 0.87 | 17 | 111 | .607 |
| Team satisfaction | 2.73 | 17 | 110 | < .001 |
| Psychological safety | 2.40 | 17 | 110 | .003 |
| Group discussion quality | 0.72 | 17 | 91 | .777 |

*Notes:* Note. Wald tests include all fixed effects involving BDI, excluding the main effect.

### Table 35 (p. 57) — Significant simple contrasts for Team Satisfaction after Holm correction

Cells found on the page: 18/18 (table_cells).

| Task | BDI level | Contrast | Estimate (SE), 𝑝 Holm |
|---|---|---|---|
| Creative | −1SD | H2_S−H2_C | 43.08 (0.89), < .001 |
| Creative | +1SD | H2_S−H2_C | 43.08 (0.89), < .001 |
| Ethics | −1SD | H2_S−H2_C | 43.08 (0.89), < .001 |
| Ethics | +1SD | H2_S−H2_C | 43.08 (0.89), < .001 |
| Analytical | −1SD | H2_S−H2_C | 43.08 (0.89), < .001 |
| Analytical | +1SD | H2_S−H2_C | 43.08 (0.89), < .001 |

### Table 36 (p. 57) — Significant simple contrasts for Psychological Safety after Holm correction

Cells found on the page: 18/18 (table_cells).

| Task | BDI level | Contrast | Estimate (SE), 𝑝 Holm |
|---|---|---|---|
| Creative | −1SD | H2_S−H2_C | 38.80 (0.82), < .001 |
| Creative | +1SD | H2_S−H2_C | 38.80 (0.82), < .001 |
| Ethics | −1SD | H2_S−H2_C | 38.80 (0.82), < .001 |
| Ethics | +1SD | H2_S−H2_C | 38.80 (0.82), < .001 |
| Analytical | −1SD | H2_S−H2_C | 38.80 (0.82), < .001 |
| Analytical | +1SD | H2_S−H2_C | 38.80 (0.82), < .001 |

### Table 37 (p. 57) — Exploratory significant contrasts for Group Discussion Quality

Cells found on the page: 18/18 (table_cells).

| Task | BDI level | Contrast | Estimate (SE), 𝑝 Holm |
|---|---|---|---|
| Creative | −1SD | H2_S−H2_C | 3.52 (0.12), < .001 |
| Creative | +1SD | H2_S−H2_C | 3.52 (0.12), < .001 |
| Ethics | −1SD | H2_S−H2_C | 3.52 (0.12), < .001 |
| Ethics | +1SD | H2_S−H2_C | 3.52 (0.12), < .001 |
| Analytical | −1SD | H2_S−H2_C | 3.52 (0.12), < .001 |
| Analytical | +1SD | H2_S−H2_C | 3.52 (0.12), < .001 |

### Table 38 (p. 62) — Data summary.

Cells found on the page: 9/9 (table_cells).

| Item | Value |
|---|---|
| LIWC utterances | 1,665 (from 572 groups) |
| Qualtrics individuals | 905 (from 572 groups) |
| BDI participants | 871 |
| Outliers removed (utterances) | 141 (8.47%) |
| Remaining utterances | 1,524 (568 groups affected) |
| Mediators (AI only) | 438 groups |
| Dataset | 586 individuals, 438 groups |
| Contrarian dosage (AI groups) | 𝑃 𝑔 ∈ {0 ∶ 173, 0.5 ∶ 87, 1 ∶ 178} |
| AI count | 1 AI: 187 groups; 2 AIs: 251 groups |

### Table 39 (p. 62) — Path A model fit (per mediator).

Cells found on the page: 18/18 (table_cells).

| Mediator | 𝑅 2 | 𝑛(groups) |
|---|---|---|
| Clout | 0.533 | 425 |
| Tone | 0.638 | 425 |
| emo_pos | 0.532 | 425 |
| emo_neg | 0.292 | 425 |
| prosocial | 0.296 | 425 |
| polite | 0.338 | 425 |
| conflict | 0.113 | 425 |
| moral | 0.308 | 425 |
| comm | 0.315 | 425 |

### Table 40 (p. 62) — Indirect effects for psychological safety (bootstrap, 𝐵= 10,000).

Cells found on the page: 55/55 (table_cells).

| Mediator | Estimate | SE | 95% CI L | 95% CI U | 𝑝 |
|---|---|---|---|---|---|
| Clout | 0.038 | 0.106 | -0.170 | 0.246 | .727 |
| Tone | 0.193 | 0.156 | -0.112 | 0.498 | .225 |
| emo_pos | -0.161 | 0.111 | -0.378 | 0.056 | .150 |
| emo_neg | -0.028 | 0.037 | -0.101 | 0.044 | .436 |
| prosocial | -0.077 | 0.061 | -0.197 | 0.044 | .210 |
| polite | 0.024 | 0.063 | -0.099 | 0.147 | .669 |
| conflict | -0.062 | 0.029 | -0.118 | -0.006 | .014 |
| moral | 0.002 | 0.044 | -0.085 | 0.089 | .949 |
| comm | -0.018 | 0.041 | -0.098 | 0.062 | .612 |
| Total | -0.089 | 0.129 | -0.342 | 0.164 | .473 |
| Direct (𝑐′) | -0.559 | 0.156 | -0.864 | -0.254 | < .001 |

### Table 41 (p. 63) — Indirect effects for discussion quality (bootstrap, 𝐵= 10,000).

Cells found on the page: 55/55 (table_cells).

| Mediator | Estimate | SE | 95% CI L | 95% CI U | 𝑝 |
|---|---|---|---|---|---|
| Clout | 0.054 | 0.086 | -0.120 | 0.218 | .506 |
| Tone | 0.067 | 0.146 | -0.211 | 0.363 | .660 |
| emo_pos | -0.415 | 0.098 | -0.608 | -0.223 | < .001 |
| emo_neg | -0.051 | 0.031 | -0.119 | 0.005 | .085 |
| prosocial | 0.052 | 0.060 | -0.059 | 0.177 | .378 |
| polite | -0.093 | 0.059 | -0.207 | 0.024 | .126 |
| conflict | 0.001 | 0.024 | -0.043 | 0.053 | .981 |
| moral | 0.006 | 0.039 | -0.071 | 0.086 | .884 |
| comm | 0.126 | 0.039 | 0.060 | 0.216 | .001 |
| Total | -0.254 | 0.134 | -0.507 | 0.020 | .054 |
| Direct (𝑐′) | -0.886 | 0.149 | -1.196 | -0.608 | < .001 |

### Table 42 (p. 63) — Path A: Effect of contrarian dosage (𝑃𝑔) on LIWC mediators (AI utterances only). Cluster-robust (CR2) Satterthwaite inference; 𝑛= 425 groups.

Cells found on the page: 45/45 (table_cells).

| Mediator | Term | Est. | SE | df | 𝑡 | 𝑝 Holm |
|---|---|---|---|---|---|---|
| Clout | 𝑃 𝑔 | -1.464 | 0.078 | 335 | -18.802 | < .001 |
| Tone | 𝑃 𝑔 | -1.730 | 0.066 | 335 | -26.248 | < .001 |
| emo_pos | 𝑃 𝑔 | -1.607 | 0.079 | 335 | -20.291 | < .001 |
| emo_neg | 𝑃 𝑔 | 0.670 | 0.094 | 335 | 7.159 | < .001 |
| prosocial | 𝑃 𝑔 | -1.111 | 0.097 | 335 | -11.407 | < .001 |
| polite | 𝑃 𝑔 | -1.045 | 0.092 | 335 | -11.387 | < .001 |
| conflict | 𝑃 𝑔 | 0.516 | 0.104 | 335 | 4.948 | < .001 |
| moral | 𝑃 𝑔 | 0.768 | 0.094 | 335 | 8.197 | < .001 |
| comm | 𝑃 𝑔 | -0.603 | 0.093 | 335 | -6.498 | < .001 |

### Table 43 (p. 63) — Psychological safety LMM (Path B + 𝑐′; CR2 robust).

Cells found on the page: 60/60 (table_cells).

| Term | Est. | SE | 𝑡 | 𝑝 | 𝑝 Holm |
|---|---|---|---|---|---|
| Intercept | 0.282 | 0.117 | 2.415 | .018 | .229 |
| 𝑃𝑔 | -0.559 | 0.155 | -3.600 | < .001 | .007 |
| Clout_z | -0.026 | 0.073 | -0.355 | .723 | 1.00 |
| Tone_z | -0.111 | 0.090 | -1.236 | .219 | 1.00 |
| emo_pos_z | 0.100 | 0.069 | 1.448 | .151 | 1.00 |
| emo_neg_z | -0.042 | 0.053 | -0.794 | .430 | 1.00 |
| prosocial_z | 0.069 | 0.054 | 1.267 | .209 | 1.00 |
| polite_z | -0.023 | 0.060 | -0.383 | .704 | 1.00 |
| conflict_z | -0.120 | 0.048 | -2.483 | .016 | .223 |
| moral_z | 0.003 | 0.058 | 0.050 | .960 | 1.00 |
| comm_z | 0.030 | 0.066 | 0.450 | .654 | 1.00 |
| Task: Ethics | 0.111 | 0.142 | 0.786 | .433 | 1.00 |
| Task: Analytical | 0.037 | 0.124 | 0.296 | .767 | 1.00 |
| AI count: 2 vs 1 | -0.124 | 0.088 | -1.422 | .156 | 1.00 |
| BDI (individual) | 0.044 | 0.145 | 0.305 | .760 | 1.00 |

### Table 44 (p. 64) — Discussion quality OLS (Path B + 𝑐′; CR2 robust).

Cells found on the page: 60/60 (table_cells).

| Term | Est. | SE | 𝑡 | 𝑝 | 𝑝 Holm |
|---|---|---|---|---|---|
| Intercept | 0.556 | 0.119 | 4.661 | < .001 | < .001 |
| 𝑃𝑔 | -0.886 | 0.149 | -5.944 | < .001 | < .001 |
| Clout_z | -0.037 | 0.059 | -0.628 | .531 | 1.00 |
| Tone_z | -0.039 | 0.084 | -0.460 | .646 | 1.00 |
| emo_pos_z | 0.258 | 0.059 | 4.401 | < .001 | < .001 |
| emo_neg_z | -0.076 | 0.045 | -1.701 | .089 | .925 |
| prosocial_z | -0.047 | 0.054 | -0.877 | .381 | 1.00 |
| polite_z | 0.089 | 0.054 | 1.655 | .099 | .964 |
| conflict_z | 0.002 | 0.046 | 0.044 | .965 | 1.00 |
| moral_z | 0.007 | 0.051 | 0.143 | .887 | 1.00 |
| comm_z | -0.209 | 0.059 | -3.549 | .001 | .008 |
| Task: Ethics | -0.445 | 0.141 | -3.144 | .002 | .023 |
| Task: Analytical | 0.144 | 0.109 | 1.314 | .190 | 1.00 |
| AI count: 2 vs 1 | -0.023 | 0.081 | -0.278 | .781 | 1.00 |
| BDI (group mean) | -0.047 | 0.160 | -0.294 | .769 | 1.00 |

### Figure 1 (p. 5) — Annotated example of the experimental interface highlighting key components: (1) task information panel, (2) synchronous chat box, (3) timer display (10 minutes), and (4) assigned pseudonym.

UI screenshot

### Figure 2 (p. 6) — Overview of the experimental workflow and conditions. a) Participants first completed the assigned task individually (baseline). b) They were then randomly assigned to groups of three and engaged in a 10-minute synchronous text-based discussion. Groups contained either all human members or one or two AI teammates programmed with a supportive (green) or contrarian (red) persona. c) After the group discussion, participants repeated the task individually (post-test), measuring changes in individual performance. d) The effective design included three tasks crossed with six conditions: 3H, 2H+1AI (supportive), 2H+1AI (contrarian), 1H+2AI (supportive), 1H+2AI (contrarian), and 1H+2AI (mixed) groups. At the end of the study, participants completed surveys on psychological safety and teamwork satisfaction, followed by manipulation checks of teammate identity.

Diagram

### Figure 3 (p. 15) — Descriptive distributions of primary outcomes by task and team composition. Each panel displays boxplots for (a) individual performance gain, (b) team satisfaction, (c) psychological safety, and (d) group discussion quality, split by task (Creative, Ethics, Analytical). Conditions are ordered by group composition: fully human teams (H3), mixed human–AI teams with one AI (H2_S = supportive, H2_C = contrarian), and mixed teams with two AIs (H1_S = supportive, H1_C = contrarian, H1_M = mixed personas).

Boxplots

### Figure 4 (p. 16) — Detectability of AI teammates. a) Confusion matrix showing the classification of true AI and human teammates as perceived AI or human. b) Detectability metrics with 95% confidence intervals: AI sensitivity (correctly identify AI), human sensitivity (correctly identify humans), AI over-ascription (misclassifying humans as AI), and unsure response rate.

Confusion matrix and detectability metrics

### Figure 5 (p. 17) — Estimated marginal means (EMMs) with CR2-robust 95% confidence intervals for all outcomes across tasks and group compositions. Each panel shows adjusted means (z-standardised) for individual performance gain, team satisfaction, psychological safety, and group discussion, split by task (Creative, Ethics, Analytical). Conditions are ordered by group composition: fully human teams (H3), mixed human–AI teams with one AI (H2_S, H2_C), and mixed teams with two AIs (H1_S, H1_C, H1_M). Error bars reflect cluster-robust (CR2) standard errors accounting for group-level clustering.

EMMs plots

### Figure 6 (p. 19) — Linguistic profiles across humans and AI personas. Violin plots display the distribution of nine LIWC features (clout, tone, positive emotion, negative emotion, prosocial, politeness, conflict, moralising, and communication) for human participants (green), supportive AI agents (blue), and contrarian AI agents (red) across all tasks. White dots represent means, thick black bars indicate interquartile ranges, and thin lines show the data range within 1.5 IQR.

Violin plots

### Figure 7 (p. 20) — Indirect effects of AI persona polarity on team climate outcomes via linguistic mediators. Panels show parallel multiple-mediator models with contrarian dosage as predictor, Linguistic Inquiry Word Count features from AI utterances as mediators, and group discussion quality (left) or psychological safety (right) as outcomes. Points indicate bootstrap estimates of the indirect effect (̂ 𝑎̂𝑏); horizontal lines denote BCa 95% confidence intervals from 10,000 cluster resamples. Orange points mark mediators with intervals excluding zero (𝑝 < .05): reduced positive emotion language mediated lower discussion quality, while lower conflict language partially mediated psychological safety. All other mediators were non-significant.

Parallel multiple-mediator models

### Figure 8 (p. 60) — Pairwise Pearson correlations among the nine LIWC predictor variables for AI utterances. Correlations are colour-coded by magnitude and direction, with red indicating positive and blue negative associations. Several variables (e.g., Tone, emo_pos, and Clout) showed moderate to strong positive correlations (𝑟=.56–.67), while others (e.g., Tone with emo_neg) showed moderate negative associations. These interdependencies underscore the importance of checking multicollinearity before including predictors in mediation models.

Correlation plots

### Figure 9 (p. 61) — Variance Inflation Factor (VIF) analysis for the nine LIWC predictor variables based on AI utterances. Bars indicate VIF values, with dashed vertical lines marking conventional thresholds for moderate multicollinearity (𝑉 𝐼𝐹= 5) and high multicollinearity (𝑉 𝐼𝐹= 10). All predictors remained below the high threshold, with only Tone exceeding the moderate cut-off (VIF = 5.61), suggesting limited concern for collinearity in the mediation models.

VIF analysis

### Numbers stated in the text

- p. 4 ✓ “After applying these exclusions, the final analytic sample for the primary analyses comprised N = 905 participants, clustered within 572 three-person groups.” — Sample size of participants and groups
- p. 4 ✓ “Due to mismatches in these identifiers, 34 participants were excluded from BDI-related analyses only.” — Sample exclusion based on mismatch identifiers
- p. 4 ✓ “Consequently, analyses involving BDI were conducted on a reduced sample of N = 871 participants, whereas all other analyses used the full sample of 905 participants.” — Reduced sample size for BDI analyses
- p. 8 ✓ “At each scan, the agent had a probability of p = 0.5 of producing a message.” — Probability arm description of AI message production
- p. 8 ✓ “Fifteen participants each interacted with two AI teammates under this protocol, yielding a total of 30 humanness ratings on a 7-point Likert scale (1 = strongly disagree, 7 = strongly agree).” — Sample size for the pilot study
- p. 8 ✓ “AI teammates received relatively high ratings (M = 5.43, SD = 1.07), indicating that their participation timing and interaction behaviour were experienced as convincingly human-like.” — Outcome of perceived humanness ratings
- p. 15 ✓ “In the creative task, teams with supportive AI showed higher median collaboration satisfaction (e.g., median = 47.0, IQR [43.0, 50.0] for 2H+1AI; median = 47.0, IQR [38.0, 50.0] for 1H+2AI) and higher psychological safety (medians around 40.0) than contrarian AI teams (e.g., median psychological safety = 35.0, IQR [29.0, 38.0] for 2H+1AI; 33.0, IQR [24.3, 38.8] for 1H+2AI).” — Median outcomes for collaboration satisfaction and safety
- p. 15 ✓ “By contrast, contrarian AI teams in the creative task displayed slightly higher or comparable process quality (e.g., median = 3.67 for 3H and = 3.00–3.33 for contrarian AI teams), consistent with more challenging interaction dynamics.” — Process quality outcomes by AI composition
- p. 15 ✓ “Across all conditions, sensitivity for correctly identifying AI teammates was low (30.8%, 95% CI [27.7%, 33.9%]), whereas sensitivity for correctly identifying human teammates was moderate (55.8%, 95% CI [52.5%, 59.1%]).” — Descriptive statistics on detecting AI teammates
- p. 15 ✓ “Participants selected “not sure” in 16.7% of identification judgements (95% CI [15.0%, 18.5%]), and AI over-ascription, misclassifying human teammates as AI, occurred in 27.6% of cases (95% CI [24.6%, 30.6%]).” — Rates of uncertainty and over-ascription of AI
- p. 16 ✓ “For psychological safety, contrarian personas reduced safety relative to all-human teams: with two humans and one contrarian AI (H2_C), 𝛽(𝑑𝑓=64) = −0.671; S.E. = 0.169; 95% CI [−1.007, −0.334]; 𝑝 < .001; 𝑝 adj = .003, and with one human and two contrarian AIs (H1_C), 𝛽(𝑑𝑓=51) = −0.881; S.E. = 0.281; 95% CI [−1.439, −0.323]; 𝑝 = .003; 𝑝 adj = .049.” — Effect of contrarian AI on psychological safety
- p. 16 ✓ “Supportive configurations did not yield significant changes in psychological safety after multiplicity correction (e.g., H2_S: 𝛽(𝑑𝑓=63) = 0.152; S.E. = 0.148; 𝑝 = .308; 𝑝 adj = 1.00).” — Effect of supportive AI on psychological safety
- p. 16 ✓ “For group discussion quality, mixed teams with a supportive AI (H2_S) scored higher than human-only teams, 𝛽(𝑑𝑓=67) = 0.590; S.E. = 0.166; 95% CI [0.259, 0.922]; 𝑝 = .001; 𝑝 adj = .012, whereas mixed teams with a contrarian AI (H2_C) scored lower, 𝛽(𝑑𝑓=67) = −0.856; S.E. = 0.202; 95% CI [−1.257, −0.454]; 𝑝 < .001; 𝑝 adj = .001.” — Effect estimates on group discussion quality
- p. 16 ✓ “For team satisfaction, contrarian configurations showed negative point estimates but no effects remained significant after multiplicity correction (e.g., H2_C: 𝛽(𝑑𝑓=64) = −0.414; S.E. = 0.192; 𝑝 = .035; 𝑝 adj = .627; H1_C: 𝛽(𝑑𝑓=51) = −0.451; S.E. = 0.271; 𝑝 = .102; 𝑝 adj = 1.00).” — Effect estimates on team satisfaction
- p. 16 ✓ “An exception emerged in the analytical task, where groups with two humans and one contrarian AI teammate outperformed fully human teams, 𝛽(𝑑𝑓=123) = 0.88; S.E. = 0.25; 95% CI [0.38, 1.38]; 𝑝 < .001; 𝑝 adj = .012.” — Performance gains in analytical task
- p. 17 ✓ “Joint CR2 Wald tests indicated moderation by BDI for team satisfaction and psychological safety (e.g., 𝐹(17, 110) = 2.73, 𝑝 < .001; 𝐹(17, 110) = 2.40, 𝑝 = .003), with higher satisfaction and safety for supportive versus contrarian personas across BDI levels; no moderation was observed for discussion quality (𝐹(17, 91) = 0.72, 𝑝 = .777) or individual performance (𝐹(17, 111) = 0.87, 𝑝 = .607).” — Moderation of outcomes by BDI
- p. 18 ✓ “These effects were substantial, ranging from 0.61 to 0.85 standardised units, and all remained significant after multiplicity correction (all 𝑝 adj < .001).” — Effect sizes on affiliative registers
- p. 18 ✓ “At the same time, supportive agents used fewer politeness markers and conflict terms, with reductions of 0.18 to 0.27 standardised units that also remained significant after correction (all 𝑝 adj < .006), suggesting a style oriented towards encouragement rather than mitigation.” — Linguistic difference in politeness and conflict terms
- p. 18 ✓ “Compared with humans, they spoke with significantly lower clout and positive tone, with decreases ranging from 0.63 to 0.91 standardised units below the human baseline, and relied more heavily on negative emotion and moralising vocabulary, with increases of 0.62 to 0.73 standardised units.” — Linguistic shifts in clout, tone and emotion
- p. 18 ✓ “Contrarian agents also produced longer utterances than humans, with an increase of 0.62 standardised units (𝑝 adj < .001), though differences for conflict and prosocial terms did not remain significant after correction (𝑝 adj > .05).” — Differences in utterance length and linguistic features
- p. 18 ✓ “Supportive agents produced significantly higher levels of tone, prosocial language, and positive emotion than contrarian agents, with differences ranging from 1.05 to 1.24 standardised units (all 𝑝 adj < .001).” — Differences in linguistic tone between personas
- p. 18 ✓ “Conversely, contrarian agents displayed higher levels of negative emotion and moralising language relative to supportive agents, with increases of 0.36 to 0.55 standardised units (all 𝑝 adj < .001).” — Differences in negative emotion and moralising language
- p. 18 ✓ “Smaller but reliable contrasts also emerged for assent, which was reduced in contrarian relative to supportive speech by 0.12 standardised units (𝑝 adj = .004).” — Differences in assent language
- p. 18 ✓ “For psychological safety, the total indirect effect was small and not significant (̂𝐼𝐸 Total = −0.09, BCa 95% CI [−0.34, 0.16], 𝑝 = .473).” — Total indirect effect on psychological safety
- p. 18 ✓ “Most individual mediators showed confidence intervals overlapping zero, with the exception of conflict language, which exerted a modest negative indirect effect (̂𝑎 ̂𝑏 = −0.06, BCa 95% CI [−0.12, −0.01], 𝑝 = .014).” — Indirect effect from conflict language
- p. 18 ✓ “The direct path from persona polarity to safety remained robustly negative (𝑐′ = −0.56, BCa 95% CI [−0.86, −0.25], 𝑝 = .001), suggesting that safety was reduced primarily through non-linguistic or unmeasured relational processes, such as turn-taking disruptions or expectancy violations.” — Direct effect path from persona polarity to safety
- p. 18 ✓ “The total indirect effect trended negative (̂𝐼𝐸 Total = −0.25, BCa 95% CI [−0.51, 0.02], 𝑝 = .054).” — Total indirect effect on discussion quality
- p. 18 ✓ “Two complementary pathways emerged: reduced positive-emotion language predicted poorer discussion quality (̂𝑎 ̂𝑏 = −0.42, BCa 95% CI [−0.61, −0.22], 𝑝 < .001), while lower communication markers unexpectedly predicted higher quality (̂𝑎 ̂𝑏 = 0.13, BCa 95% CI [0.06, 0.22], 𝑝 = .001).” — Pathways predicting discussion quality
- p. 18 ✓ “The direct effect of contrarian dosage remained strongly negative (𝑐′ = −0.89, BCa 95% CI [−1.20, −0.61], 𝑝 < .001).” — Direct effect of contrarian dosage

## c. The estimates mapped to the estimands

### E_O1_T1_H2C_H3 — In Survival Ranking, 2 humans + 1 contrarian AI versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T1_H2C_H3_EMM | main | Table 21, col Est., row H2_C | Estimated marginal means |  | 0.18 |  |  | -0.128 |  |  |  |  |  |  |  |  |  |  |  | group | p. 44 ✓ “H2_C -0.128 [-0.391, 0.134] 0.133 446” |  |

*Why O1_T1_H2C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O1_T1_H2S_H3 — In Survival Ranking, 2 humans + 1 supportive AI versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T1_H2S_H3_EMM | main | Table 21, col Est., row H2_S | Estimated marginal means |  | 0.18 |  |  | 0.177 |  |  |  |  |  |  |  |  |  |  |  | group | p. 44 ✓ “H2_S 0.177 [-0.085, 0.440] 0.133 446” |  |

*Why O1_T1_H2S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O1_T1_H1C_H3 — In Survival Ranking, 1 human + 2 contrarian AIs versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T1_H1C_H3_EMM | main | Table 21, col Est., row H1_C | Estimated marginal means |  | 0.18 |  |  | -0.417 |  |  |  |  |  |  |  |  |  |  |  | group | p. 44 ✓ “H1_C -0.417 [-0.770, -0.064] 0.180 864” |  |

*Why O1_T1_H1C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O1_T1_H1S_H3 — In Survival Ranking, 1 human + 2 supportive AIs versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T1_H1S_H3_EMM | main | Table 21, col Est., row H1_S | Estimated marginal means |  | 0.18 |  |  | 0.261 |  |  |  |  |  |  |  |  |  |  |  | group | p. 44 ✓ “H1_S 0.261 [-0.092, 0.613] 0.180 864” |  |

*Why O1_T1_H1S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O1_T1_H1M_H3 — In Survival Ranking, 1 human + 2 mixed AIs versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T1_H1M_H3_EMM | main | Table 21, col Est., row H1_M | Estimated marginal means |  | 0.18 |  |  | -0.258 |  |  |  |  |  |  |  |  |  |  |  | group | p. 44 ✓ “H1_M -0.258 [-0.604, 0.089] 0.177 864” |  |

*Why O1_T1_H1M_H3_EMM is the main estimate:* Only estimate available in main text

### E_O1_T2_H2C_H3 — In Ethical Dilemma, 2 humans + 1 contrarian AI versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T2_H2C_H3_EMM | main | Table 21, col Est., row H2_C | Estimated marginal means |  | -0.024 |  |  | -0.091 |  |  |  |  |  |  |  |  |  |  |  | group | p. 44 ✓ “H2_C -0.091 [-0.351, 0.169] 0.132 453” |  |

*Why O1_T2_H2C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O1_T2_H2S_H3 — In Ethical Dilemma, 2 humans + 1 supportive AI versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T2_H2S_H3_EMM | main | Table 21, col Est., row H2_S | Estimated marginal means |  | -0.024 |  |  | 0.324 |  |  |  |  |  |  |  |  |  |  |  | group | p. 44 ✓ “H2_S 0.324 [0.062, 0.586] 0.133 408” |  |

*Why O1_T2_H2S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O1_T2_H1C_H3 — In Ethical Dilemma, 1 human + 2 contrarian AIs versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T2_H1C_H3_EMM | main | Table 21, col Est., row H1_C | Estimated marginal means |  | -0.024 |  |  | -0.605 |  |  |  |  |  |  |  |  |  |  |  | group | p. 44 ✓ “H1_C -0.605 [-0.957, -0.252] 0.180 864” |  |

*Why O1_T2_H1C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O1_T2_H1S_H3 — In Ethical Dilemma, 1 human + 2 supportive AIs versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T2_H1S_H3_EMM | main | Table 21, col Est., row H1_S | Estimated marginal means |  | -0.024 |  |  | 0.356 |  |  |  |  |  |  |  |  |  |  |  | group | p. 44 ✓ “H1_S 0.356 [0.009, 0.703] 0.177 864” |  |

*Why O1_T2_H1S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O1_T2_H1M_H3 — In Ethical Dilemma, 1 human + 2 mixed AIs versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T2_H1M_H3_EMM | main | Table 21, col Est., row H1_M | Estimated marginal means |  | -0.024 |  |  | -0.192 |  |  |  |  |  |  |  |  |  |  |  | group | p. 44 ✓ “H1_M -0.192 [-0.539, 0.154] 0.177 864” |  |

*Why O1_T2_H1M_H3_EMM is the main estimate:* Only estimate available in main text

### E_O1_T3_H2C_H3 — In Creative Writing, 2 humans + 1 contrarian AI versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T3_H2C_H3_CR2 | main | Table 20, panel CR2-robust, col Est., row H2_C | CR2-robust standard errors |  | 0.187 |  |  |  |  |  | -0.671 | -0.671 | regression_coefficient | SDs | 0.169 |  |  | < .001 |  | group | p. 43 ✓ “H2_C -0.671 0.174 279 < .001 .003 -0.671 0.169 64 < .001 .003” | p. 16 ✓ “For psychological safety, contrarian personas reduced safety relative to all-human teams: with two humans and one contrarian AI (H2_C), 𝛽(𝑑𝑓=64) = −0.671; S.E. = 0.169; 95% CI [−1.007, −0.334]; 𝑝 < .001; 𝑝 adj = .003” |

*Why O1_T3_H2C_H3_CR2 is the main estimate:* Main specification quoted in text

### E_O1_T3_H2S_H3 — In Creative Writing, 2 humans + 1 supportive AI versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T3_H2S_H3_CR2 | main | Table 20, panel CR2-robust, col Est., row H2_S | CR2-robust standard errors |  | 0.187 |  |  |  |  |  | 0.152 | 0.152 | regression_coefficient | SDs | 0.148 |  |  | .308 |  | group | p. 43 ✓ “H2_S 0.152 0.178 301 .393 1.00 0.152 0.148 63 .308 1.00” | p. 16 ✓ “Supportive configurations did not yield significant changes in psychological safety after multiplicity correction (e.g., H2_S: 𝛽(𝑑𝑓=63) = 0.152; S.E. = 0.148; 𝑝 = .308; 𝑝 adj = 1.00).” |

*Why O1_T3_H2S_H3_CR2 is the main estimate:* Main specification quoted in text

### E_O1_T3_H1C_H3 — In Creative Writing, 1 human + 2 contrarian AIs versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T3_H1C_H3_CR2 | main | Table 20, panel CR2-robust, col Est., row H1_C | CR2-robust standard errors |  | 0.187 |  |  |  |  |  | -0.881 | -0.881 | regression_coefficient | SDs | 0.281 |  |  | .003 |  | group | p. 43 ✓ “H1_C -0.881 0.211 593 < .001 < .001 -0.881 0.281 51 .003 .049” | p. 16 ✓ “and with one human and two contrarian AIs (H1_C), 𝛽(𝑑𝑓=51) = −0.881; S.E. = 0.281; 95% CI [−1.439, −0.323]; 𝑝 = .003; 𝑝 adj = .049.” |

*Why O1_T3_H1C_H3_CR2 is the main estimate:* Main specification quoted in text

### E_O1_T3_H1S_H3 — In Creative Writing, 1 human + 2 supportive AIs versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T3_H1S_H3_CR2 | main | Table 20, panel CR2-robust, col Est., row H1_S | CR2-robust standard errors |  | 0.187 |  |  |  |  |  | -0.200 | -0.2 | regression_coefficient | SDs | 0.222 |  |  | .371 |  | group | p. 43 ✓ “H1_S -0.200 0.213 599 .348 1.00 -0.200 0.222 49 .371 1.00” |  |

*Why O1_T3_H1S_H3_CR2 is the main estimate:* Main specification in table

### E_O1_T3_H1M_H3 — In Creative Writing, 1 human + 2 mixed AIs versus All human on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O1_T3_H1M_H3_CR2 | main | Table 20, panel CR2-robust, col Est., row H1_M | CR2-robust standard errors |  | 0.187 |  |  |  |  |  | 0.053 | 0.053 | regression_coefficient | SDs | 0.209 |  |  | .802 |  | group | p. 43 ✓ “H1_M 0.053 0.211 593 .803 1.00 0.053 0.209 51 .802 1.00” |  |

*Why O1_T3_H1M_H3_CR2 is the main estimate:* Main specification in table

### E_O2_T1_H2C_H3 — In Survival Ranking, 2 humans + 1 contrarian AI versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T1_H2C_H3_EMM | main | Table 17, col Est., row H2_C | Estimated marginal means |  | 0.138 |  |  | 0.057 |  |  |  |  |  |  |  |  |  |  |  | group | p. 40 ✓ “H2_C 0.057 [-0.214, 0.329] 0.138 446” |  |

*Why O2_T1_H2C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O2_T1_H2S_H3 — In Survival Ranking, 2 humans + 1 supportive AI versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T1_H2S_H3_EMM | main | Table 17, col Est., row H2_S | Estimated marginal means |  | 0.138 |  |  | 0.118 |  |  |  |  |  |  |  |  |  |  |  | group | p. 40 ✓ “H2_S 0.118 [-0.153, 0.390] 0.138 446” |  |

*Why O2_T1_H2S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O2_T1_H1C_H3 — In Survival Ranking, 1 human + 2 contrarian AIs versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T1_H1C_H3_EMM | main | Table 17, col Est., row H1_C | Estimated marginal means |  | 0.138 |  |  | -0.219 |  |  |  |  |  |  |  |  |  |  |  | group | p. 40 ✓ “H1_C -0.219 [-0.582, 0.144] 0.185 860” |  |

*Why O2_T1_H1C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O2_T1_H1S_H3 — In Survival Ranking, 1 human + 2 supportive AIs versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T1_H1S_H3_EMM | main | Table 17, col Est., row H1_S | Estimated marginal means |  | 0.138 |  |  | 0.2 |  |  |  |  |  |  |  |  |  |  |  | group | p. 40 ✓ “H1_S 0.200 [-0.163, 0.563] 0.185 860” |  |

*Why O2_T1_H1S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O2_T1_H1M_H3 — In Survival Ranking, 1 human + 2 mixed AIs versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T1_H1M_H3_EMM | main | Table 17, col Est., row H1_M | Estimated marginal means |  | 0.138 |  |  | -0.093 |  |  |  |  |  |  |  |  |  |  |  | group | p. 40 ✓ “H1_M -0.093 [-0.450, 0.264] 0.182 860” |  |

*Why O2_T1_H1M_H3_EMM is the main estimate:* Only estimate available in main text

### E_O2_T2_H2C_H3 — In Ethical Dilemma, 2 humans + 1 contrarian AI versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T2_H2C_H3_EMM | main | Table 17, col Est., row H2_C | Estimated marginal means |  | -0.004 |  |  | -0.118 |  |  |  |  |  |  |  |  |  |  |  | group | p. 40 ✓ “H2_C -0.118 [-0.387, 0.151] 0.137 453” |  |

*Why O2_T2_H2C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O2_T2_H2S_H3 — In Ethical Dilemma, 2 humans + 1 supportive AI versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T2_H2S_H3_EMM | main | Table 17, col Est., row H2_S | Estimated marginal means |  | -0.004 |  |  | 0.113 |  |  |  |  |  |  |  |  |  |  |  | group | p. 40 ✓ “H2_S 0.113 [-0.158, 0.384] 0.138 408” |  |

*Why O2_T2_H2S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O2_T2_H1C_H3 — In Ethical Dilemma, 1 human + 2 contrarian AIs versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T2_H1C_H3_EMM | main | Table 17, col Est., row H1_C | Estimated marginal means |  | -0.004 |  |  | -0.31 |  |  |  |  |  |  |  |  |  |  |  | group | p. 40 ✓ “H1_C -0.310 [-0.673, 0.053] 0.185 860” |  |

*Why O2_T2_H1C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O2_T2_H1S_H3 — In Ethical Dilemma, 1 human + 2 supportive AIs versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T2_H1S_H3_EMM | main | Table 17, col Est., row H1_S | Estimated marginal means |  | -0.004 |  |  | -0.053 |  |  |  |  |  |  |  |  |  |  |  | group | p. 40 ✓ “H1_S -0.053 [-0.410, 0.304] 0.182 860” |  |

*Why O2_T2_H1S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O2_T2_H1M_H3 — In Ethical Dilemma, 1 human + 2 mixed AIs versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T2_H1M_H3_EMM | main | Table 17, col Est., row H1_M | Estimated marginal means |  | -0.004 |  |  | -0.366 |  |  |  |  |  |  |  |  |  |  |  | group | p. 40 ✓ “H1_M -0.366 [-0.723, -0.009] 0.182 860” |  |

*Why O2_T2_H1M_H3_EMM is the main estimate:* Only estimate available in main text

### E_O2_T3_H2C_H3 — In Creative Writing, 2 humans + 1 contrarian AI versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T3_H2C_H3_CR2 | main | Table 16, panel CR2-robust, col Est., row H2_C | CR2-robust standard errors |  | 0.112 |  |  |  |  |  | -0.414 | -0.414 | regression_coefficient | SDs | 0.192 |  |  | .035 |  | group | p. 39 ✓ “H2_C -0.414 0.181 267 .023 .413 -0.414 0.192 64 .035 .627” | p. 16 ✓ “(e.g., H2_C: 𝛽(𝑑𝑓=64) = −0.414; S.E. = 0.192; 𝑝 = .035; 𝑝 adj = .627” |

*Why O2_T3_H2C_H3_CR2 is the main estimate:* Main specification quoted in text

### E_O2_T3_H2S_H3 — In Creative Writing, 2 humans + 1 supportive AI versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T3_H2S_H3_CR2 | main | Table 16, panel CR2-robust, col Est., row H2_S | CR2-robust standard errors |  | 0.112 |  |  |  |  |  | 0.092 | 0.092 | regression_coefficient | SDs | 0.153 |  |  | .550 |  | group | p. 39 ✓ “H2_S 0.092 0.184 289 .617 1.00 0.092 0.153 63 .550 1.00” |  |

*Why O2_T3_H2S_H3_CR2 is the main estimate:* Main specification in table

### E_O2_T3_H1C_H3 — In Creative Writing, 1 human + 2 contrarian AIs versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T3_H1C_H3_CR2 | main | Table 16, panel CR2-robust, col Est., row H1_C | CR2-robust standard errors |  | 0.112 |  |  |  |  |  | -0.451 | -0.451 | regression_coefficient | SDs | 0.271 |  |  | .102 |  | group | p. 39 ✓ “H1_C -0.451 0.218 572 .039 .658 -0.451 0.271 51 .102 1.00” | p. 16 ✓ “H1_C: 𝛽(𝑑𝑓=51) = −0.451; S.E. = 0.271; 𝑝 = .102; 𝑝 adj = 1.00).” |

*Why O2_T3_H1C_H3_CR2 is the main estimate:* Main specification quoted in text

### E_O2_T3_H1S_H3 — In Creative Writing, 1 human + 2 supportive AIs versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T3_H1S_H3_CR2 | main | Table 16, panel CR2-robust, col Est., row H1_S | CR2-robust standard errors |  | 0.112 |  |  |  |  |  | -0.171 | -0.171 | regression_coefficient | SDs | 0.231 |  |  | .463 |  | group | p. 39 ✓ “H1_S -0.171 0.220 579 .438 1.00 -0.171 0.231 49 .463 1.00” |  |

*Why O2_T3_H1S_H3_CR2 is the main estimate:* Main specification in table

### E_O2_T3_H1M_H3 — In Creative Writing, 1 human + 2 mixed AIs versus All human on Teamwork satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O2_T3_H1M_H3_CR2 | main | Table 16, panel CR2-robust, col Est., row H1_M | CR2-robust standard errors |  | 0.112 |  |  |  |  |  | 0.192 | 0.192 | regression_coefficient | SDs | 0.194 |  |  | .327 |  | group | p. 39 ✓ “H1_M 0.192 0.218 572 .378 1.00 0.192 0.194 51 .327 1.00” |  |

*Why O2_T3_H1M_H3_CR2 is the main estimate:* Main specification in table

### E_O3_T1_H2C_H3 — In Survival Ranking, 2 humans + 1 contrarian AI versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O3_T1_H2C_H3_EMM | main | Table 25, col Est., row H2_C | Estimated marginal means |  | 0.034 |  |  | -0.01 |  |  |  |  |  |  |  |  |  |  |  | group | p. 48 ✓ “H2_C -0.010 [-0.336, 0.316] 0.166 554” |  |

*Why O3_T1_H2C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O3_T1_H2S_H3 — In Survival Ranking, 2 humans + 1 supportive AI versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O3_T1_H2S_H3_EMM | main | Table 25, col Est., row H2_S | Estimated marginal means |  | 0.034 |  |  | 0.759 |  |  |  |  |  |  |  |  |  |  |  | group | p. 48 ✓ “H2_S 0.759 [0.433, 1.085] 0.166 554” |  |

*Why O3_T1_H2S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O3_T1_H1C_H3 — In Survival Ranking, 1 human + 2 contrarian AIs versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O3_T1_H1C_H3_EMM | main | Table 25, col Est., row H1_C | Estimated marginal means |  | 0.034 |  |  | -0.293 |  |  |  |  |  |  |  |  |  |  |  | group | p. 48 ✓ “H1_C -0.293 [-0.641, 0.054] 0.177 554” |  |

*Why O3_T1_H1C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O3_T1_H1S_H3 — In Survival Ranking, 1 human + 2 supportive AIs versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O3_T1_H1S_H3_EMM | main | Table 25, col Est., row H1_S | Estimated marginal means |  | 0.034 |  |  | 0.533 |  |  |  |  |  |  |  |  |  |  |  | group | p. 48 ✓ “H1_S 0.533 [0.185, 0.881] 0.177 554” |  |

*Why O3_T1_H1S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O3_T1_H1M_H3 — In Survival Ranking, 1 human + 2 mixed AIs versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O3_T1_H1M_H3_EMM | main | Table 25, col Est., row H1_M | Estimated marginal means |  | 0.034 |  |  | 0.209 |  |  |  |  |  |  |  |  |  |  |  | group | p. 48 ✓ “H1_M 0.209 [-0.133, 0.552] 0.174 554” |  |

*Why O3_T1_H1M_H3_EMM is the main estimate:* Only estimate available in main text

### E_O3_T2_H2C_H3 — In Ethical Dilemma, 2 humans + 1 contrarian AI versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O3_T2_H2C_H3_EMM | main | Table 25, col Est., row H2_C | Estimated marginal means |  | -0.345 |  |  | -0.469 |  |  |  |  |  |  |  |  |  |  |  | group | p. 48 ✓ “H2_C -0.469 [-0.791, -0.148] 0.164 554” |  |

*Why O3_T2_H2C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O3_T2_H2S_H3 — In Ethical Dilemma, 2 humans + 1 supportive AI versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O3_T2_H2S_H3_EMM | main | Table 25, col Est., row H2_S | Estimated marginal means |  | -0.345 |  |  | 0.314 |  |  |  |  |  |  |  |  |  |  |  | group | p. 48 ✓ “H2_S 0.314 [-0.022, 0.651] 0.171 554” |  |

*Why O3_T2_H2S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O3_T2_H1C_H3 — In Ethical Dilemma, 1 human + 2 contrarian AIs versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O3_T2_H1C_H3_EMM | main | Table 25, col Est., row H1_C | Estimated marginal means |  | -0.345 |  |  | -1.061 |  |  |  |  |  |  |  |  |  |  |  | group | p. 48 ✓ “H1_C -1.061 [-1.409, -0.713] 0.177 554” |  |

*Why O3_T2_H1C_H3_EMM is the main estimate:* Only estimate available in main text

### E_O3_T2_H1S_H3 — In Ethical Dilemma, 1 human + 2 supportive AIs versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O3_T2_H1S_H3_EMM | main | Table 25, col Est., row H1_S | Estimated marginal means |  | -0.345 |  |  | -0.106 |  |  |  |  |  |  |  |  |  |  |  | group | p. 48 ✓ “H1_S -0.106 [-0.448, 0.236] 0.174 554” |  |

*Why O3_T2_H1S_H3_EMM is the main estimate:* Only estimate available in main text

### E_O3_T2_H1M_H3 — In Ethical Dilemma, 1 human + 2 mixed AIs versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O3_T2_H1M_H3_EMM | main | Table 25, col Est., row H1_M | Estimated marginal means |  | -0.345 |  |  | -0.576 |  |  |  |  |  |  |  |  |  |  |  | group | p. 48 ✓ “H1_M -0.576 [-0.918, -0.234] 0.174 554” |  |

*Why O3_T2_H1M_H3_EMM is the main estimate:* Only estimate available in main text

### E_O3_T3_H2C_H3 — In Creative Writing, 2 humans + 1 contrarian AI versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_T3_H2C_H3_CR2 | main | Table 24, panel CR2-robust, col Est., row H2_C | CR2-robust inference with Satterthwaite-adjusted degrees of freedom |  | 0.121 |  |  |  |  |  | -0.856 | -0.856 | regression_coefficient | sd_units | 0.202 | [-1.257, -0.454] | 0.001 | < .001 |  | group | p. 47 ✓ “H2_C -0.856 0.202 67 < .001 .001” | p. 16 ✓ “whereas mixed teams with a contrarian AI (H2_C) scored lower, β(df=67) = −0.856; S.E. = 0.202; 95% CI [−1.257, −0.454]; p < .001; p adj = .001.” |
| est_O3_T3_H2C_H3_OLS | supporting | Table 24, panel OLS, col Est., row H2_C | Ordinary least squares (OLS) regression |  | 0.121 |  |  |  |  |  | -0.856 | -0.856 | regression_coefficient | sd_units | 0.23 |  |  | < .001 |  |  | p. 47 ✓ “H2_C -0.856 0.230 562 < .001 .004” |  |

*Why est_O3_T3_H2C_H3_CR2 is the main estimate:* The text specifically quotes the CR2-robust estimate as the main result.

### E_O3_T3_H2S_H3 — In Creative Writing, 2 humans + 1 supportive AI versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_T3_H2S_H3_CR2 | main | Table 24, panel CR2-robust, col Est., row H2_S | CR2-robust inference with Satterthwaite-adjusted degrees of freedom |  | 0.121 |  |  |  |  |  | 0.590 | 0.59 | regression_coefficient | sd_units | 0.166 | [0.259, 0.922] | 0.001 | .001 |  | group | p. 47 ✓ “H2_S 0.590 0.166 67 .001 .012” | p. 16 ✓ “mixed teams with a supportive AI (H2_S) scored higher than human-only teams, β(df=67) = 0.590; S.E. = 0.166; 95% CI [0.259, 0.922]; p = .001; p adj = .012” |
| est_O3_T3_H2S_H3_OLS | supporting | Table 24, panel OLS, col Est., row H2_S | Ordinary least squares (OLS) regression |  | 0.121 |  |  |  |  |  | 0.590 | 0.59 | regression_coefficient | sd_units | 0.23 |  | 0.01 | .010 |  |  | p. 47 ✓ “H2_S 0.590 0.230 562 .010 .156” |  |

*Why est_O3_T3_H2S_H3_CR2 is the main estimate:* The text specifically quotes the CR2-robust estimate as the main result.

### E_O3_T3_H1C_H3 — In Creative Writing, 1 human + 2 contrarian AIs versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_T3_H1C_H3_CR2 | main | Table 24, panel CR2-robust, col Est., row H1_C | CR2-robust inference with Satterthwaite-adjusted degrees of freedom |  | 0.121 |  |  |  |  |  | -0.747 | -0.747 | regression_coefficient | sd_units | 0.295 |  | 0.014 | .014 |  | group | p. 47 ✓ “H1_C -0.747 0.295 61 .014 .179” |  |
| est_O3_T3_H1C_H3_OLS | supporting | Table 24, panel OLS, col Est., row H1_C | Ordinary least squares (OLS) regression |  | 0.121 |  |  |  |  |  | -0.747 | -0.747 | regression_coefficient | sd_units | 0.239 |  | 0.002 | .002 |  |  | p. 47 ✓ “H1_C -0.747 0.239 562 .002 .032” |  |

*Why est_O3_T3_H1C_H3_CR2 is the main estimate:* CR2-robust estimate is the preferred specification.

### E_O3_T3_H1S_H3 — In Creative Writing, 1 human + 2 supportive AIs versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_T3_H1S_H3_CR2 | main | Table 24, panel CR2-robust, col Est., row H1_S | CR2-robust inference with Satterthwaite-adjusted degrees of freedom |  | 0.121 |  |  |  |  |  | 0.644 | 0.644 | regression_coefficient | sd_units | 0.219 |  | 0.005 | .005 |  | group | p. 47 ✓ “H1_S 0.644 0.219 59 .005 .069” |  |
| est_O3_T3_H1S_H3_OLS | supporting | Table 24, panel OLS, col Est., row H1_S | Ordinary least squares (OLS) regression |  | 0.121 |  |  |  |  |  | 0.644 | 0.644 | regression_coefficient | sd_units | 0.241 |  | 0.008 | .008 |  |  | p. 47 ✓ “H1_S 0.644 0.241 562 .008 .125” |  |

*Why est_O3_T3_H1S_H3_CR2 is the main estimate:* CR2-robust estimate is the preferred specification.

### E_O3_T3_H1M_H3 — In Creative Writing, 1 human + 2 mixed AIs versus All human on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_T3_H1M_H3_CR2 | main | Table 24, panel CR2-robust, col Est., row H1_M | CR2-robust inference with Satterthwaite-adjusted degrees of freedom |  | 0.121 |  |  |  |  |  | 0.130 | 0.13 | regression_coefficient | sd_units | 0.202 |  | 0.522 | .522 |  | group | p. 47 ✓ “H1_M 0.130 0.202 61 .522 1.00” |  |
| est_O3_T3_H1M_H3_OLS | supporting | Table 24, panel OLS, col Est., row H1_M | Ordinary least squares (OLS) regression |  | 0.121 |  |  |  |  |  | 0.130 | 0.13 | regression_coefficient | sd_units | 0.239 |  | 0.586 | .586 |  |  | p. 47 ✓ “H1_M 0.130 0.239 562 .586 1.00” |  |

*Why est_O3_T3_H1M_H3_CR2 is the main estimate:* CR2-robust estimate is the preferred specification.

### E_O1_T1_H2S_H2C_SL — In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for low BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_T1_H2S_H2C_SL | main | Table 36, col Estimate (SE), row Analytical / −1SD / H2_S−H2_C | Simple contrast from mixed effects model at low BDI (-1 SD) |  |  |  |  |  |  |  | 38.80 | 38.8 | mean_difference | sd_units | 0.82 |  |  | < .001 |  |  | p. 57 ✓ “Analytical −1SD H2_S−H2_C 38.80 (0.82), < .001” |  |

*Why est_O1_T1_H2S_H2C_SL is the main estimate:* Single specification reported for this subgroup contrast.

### E_O1_T1_H2S_H2C_SH — In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for high BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_T1_H2S_H2C_SH | main | Table 36, col Estimate (SE), row Analytical / +1SD / H2_S−H2_C | Simple contrast from mixed effects model at high BDI (+1 SD) |  |  |  |  |  |  |  | 38.80 | 38.8 | mean_difference | sd_units | 0.82 |  |  | < .001 |  |  | p. 57 ✓ “Analytical +1SD H2_S−H2_C 38.80 (0.82), < .001” |  |

*Why est_O1_T1_H2S_H2C_SH is the main estimate:* Single specification reported for this subgroup contrast.

### E_O1_T2_H2S_H2C_SL — In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for low BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_T2_H2S_H2C_SL | main | Table 36, col Estimate (SE), row Ethics / −1SD / H2_S−H2_C | Simple contrast from mixed effects model at low BDI (-1 SD) |  |  |  |  |  |  |  | 38.80 | 38.8 | mean_difference | sd_units | 0.82 |  |  | < .001 |  |  | p. 57 ✓ “Ethics −1SD H2_S−H2_C 38.80 (0.82), < .001” |  |

*Why est_O1_T2_H2S_H2C_SL is the main estimate:* Single specification reported for this subgroup contrast.

### E_O1_T2_H2S_H2C_SH — In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for high BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_T2_H2S_H2C_SH | main | Table 36, col Estimate (SE), row Ethics / +1SD / H2_S−H2_C | Simple contrast from mixed effects model at high BDI (+1 SD) |  |  |  |  |  |  |  | 38.80 | 38.8 | mean_difference | sd_units | 0.82 |  |  | < .001 |  |  | p. 57 ✓ “Ethics +1SD H2_S−H2_C 38.80 (0.82), < .001” |  |

*Why est_O1_T2_H2S_H2C_SH is the main estimate:* Single specification reported for this subgroup contrast.

### E_O1_T3_H2S_H2C_SL — In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for low BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_T3_H2S_H2C_SL | main | Table 36, col Estimate (SE), row Creative / −1SD / H2_S−H2_C | Simple contrast from mixed effects model at low BDI (-1 SD) |  |  |  |  |  |  |  | 38.80 | 38.8 | mean_difference | sd_units | 0.82 |  |  | < .001 |  |  | p. 57 ✓ “Creative −1SD H2_S−H2_C 38.80 (0.82), < .001” |  |

*Why est_O1_T3_H2S_H2C_SL is the main estimate:* Single specification reported for this subgroup contrast.

### E_O1_T3_H2S_H2C_SH — In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Psychological safety, for high BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_T3_H2S_H2C_SH | main | Table 36, col Estimate (SE), row Creative / +1SD / H2_S−H2_C | Simple contrast from mixed effects model at high BDI (+1 SD) |  |  |  |  |  |  |  | 38.80 | 38.8 | mean_difference | sd_units | 0.82 |  |  | < .001 |  |  | p. 57 ✓ “Creative +1SD H2_S−H2_C 38.80 (0.82), < .001” |  |

*Why est_O1_T3_H2S_H2C_SH is the main estimate:* Single specification reported for this subgroup contrast.

### E_O2_T1_H2S_H2C_SL — In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for low BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_T1_H2S_H2C_SL | main | Table 35, col Estimate (SE), row Analytical / −1SD / H2_S−H2_C | Simple contrast from mixed effects model at low BDI (-1 SD) |  |  |  |  |  |  |  | 43.08 | 43.08 | mean_difference | sd_units | 0.89 |  |  | < .001 |  |  | p. 57 ✓ “Analytical −1SD H2_S−H2_C 43.08 (0.89), < .001” |  |

*Why est_O2_T1_H2S_H2C_SL is the main estimate:* Single specification reported for this subgroup contrast.

### E_O2_T1_H2S_H2C_SH — In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for high BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_T1_H2S_H2C_SH | main | Table 35, col Estimate (SE), row Analytical / +1SD / H2_S−H2_C | Simple contrast from mixed effects model at high BDI (+1 SD) |  |  |  |  |  |  |  | 43.08 | 43.08 | mean_difference | sd_units | 0.89 |  |  | < .001 |  |  | p. 57 ✓ “Analytical +1SD H2_S−H2_C 43.08 (0.89), < .001” |  |

*Why est_O2_T1_H2S_H2C_SH is the main estimate:* Single specification reported for this subgroup contrast.

### E_O2_T2_H2S_H2C_SL — In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for low BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_T2_H2S_H2C_SL | main | Table 35, col Estimate (SE), row Ethics / −1SD / H2_S−H2_C | Simple contrast from mixed effects model at low BDI (-1 SD) |  |  |  |  |  |  |  | 43.08 | 43.08 | mean_difference | sd_units | 0.89 |  |  | < .001 |  |  | p. 57 ✓ “Ethics −1SD H2_S−H2_C 43.08 (0.89), < .001” |  |

*Why est_O2_T2_H2S_H2C_SL is the main estimate:* Single specification reported for this subgroup contrast.

### E_O2_T2_H2S_H2C_SH — In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for high BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_T2_H2S_H2C_SH | main | Table 35, col Estimate (SE), row Ethics / +1SD / H2_S−H2_C | Simple contrast from mixed effects model at high BDI (+1 SD) |  |  |  |  |  |  |  | 43.08 | 43.08 | mean_difference | sd_units | 0.89 |  |  | < .001 |  |  | p. 57 ✓ “Ethics +1SD H2_S−H2_C 43.08 (0.89), < .001” |  |

*Why est_O2_T2_H2S_H2C_SH is the main estimate:* Single specification reported for this subgroup contrast.

### E_O2_T3_H2S_H2C_SL — In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for low BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_T3_H2S_H2C_SL | main | Table 35, col Estimate (SE), row Creative / −1SD / H2_S−H2_C | Simple contrast from mixed effects model at low BDI (-1 SD) |  |  |  |  |  |  |  | 43.08 | 43.08 | mean_difference | sd_units | 0.89 |  |  | < .001 |  |  | p. 57 ✓ “Creative −1SD H2_S−H2_C 43.08 (0.89), < .001” |  |

*Why est_O2_T3_H2S_H2C_SL is the main estimate:* Single specification reported for this subgroup contrast.

### E_O2_T3_H2S_H2C_SH — In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Teamwork satisfaction, for high BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_T3_H2S_H2C_SH | main | Table 35, col Estimate (SE), row Creative / +1SD / H2_S−H2_C | Simple contrast from mixed effects model at high BDI (+1 SD) |  |  |  |  |  |  |  | 43.08 | 43.08 | mean_difference | sd_units | 0.89 |  |  | < .001 |  |  | p. 57 ✓ “Creative +1SD H2_S−H2_C 43.08 (0.89), < .001” |  |

*Why est_O2_T3_H2S_H2C_SH is the main estimate:* Single specification reported for this subgroup contrast.

### E_O3_T1_H2S_H2C_SL — In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for low BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_T1_H2S_H2C_SL | main | Table 37, col Estimate (SE), row Analytical / −1SD / H2_S−H2_C | Simple contrast from mixed effects model at low BDI (-1 SD) |  |  |  |  |  |  |  | 3.52 | 3.52 | mean_difference | sd_units | 0.12 |  |  | < .001 |  |  | p. 57 ✓ “Analytical −1SD H2_S−H2_C 3.52 (0.12), < .001” |  |

*Why est_O3_T1_H2S_H2C_SL is the main estimate:* Single specification reported for this subgroup contrast.

### E_O3_T1_H2S_H2C_SH — In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for high BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_T1_H2S_H2C_SH | main | Table 37, col Estimate (SE), row Analytical / +1SD / H2_S−H2_C | Simple contrast from mixed effects model at high BDI (+1 SD) |  |  |  |  |  |  |  | 3.52 | 3.52 | mean_difference | sd_units | 0.12 |  |  | < .001 |  |  | p. 57 ✓ “Analytical +1SD H2_S−H2_C 3.52 (0.12), < .001” |  |

*Why est_O3_T1_H2S_H2C_SH is the main estimate:* Single specification reported for this subgroup contrast.

### E_O3_T2_H2S_H2C_SL — In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for low BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_T2_H2S_H2C_SL | main | Table 37, col Estimate (SE), row Ethics / −1SD / H2_S−H2_C | Simple contrast from mixed effects model at low BDI (-1 SD) |  |  |  |  |  |  |  | 3.52 | 3.52 | mean_difference | sd_units | 0.12 |  |  | < .001 |  |  | p. 57 ✓ “Ethics −1SD H2_S−H2_C 3.52 (0.12), < .001” |  |

*Why est_O3_T2_H2S_H2C_SL is the main estimate:* Single specification reported for this subgroup contrast.

### E_O3_T2_H2S_H2C_SH — In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for high BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_T2_H2S_H2C_SH | main | Table 37, col Estimate (SE), row Ethics / +1SD / H2_S−H2_C | Simple contrast from mixed effects model at high BDI (+1 SD) |  |  |  |  |  |  |  | 3.52 | 3.52 | mean_difference | sd_units | 0.12 |  |  | < .001 |  |  | p. 57 ✓ “Ethics +1SD H2_S−H2_C 3.52 (0.12), < .001” |  |

*Why est_O3_T2_H2S_H2C_SH is the main estimate:* Single specification reported for this subgroup contrast.

### E_O3_T3_H2S_H2C_SL — In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for low BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_T3_H2S_H2C_SL | main | Table 37, col Estimate (SE), row Creative / −1SD / H2_S−H2_C | Simple contrast from mixed effects model at low BDI (-1 SD) |  |  |  |  |  |  |  | 3.52 | 3.52 | mean_difference | sd_units | 0.12 |  |  | < .001 |  |  | p. 57 ✓ “Creative −1SD H2_S−H2_C 3.52 (0.12), < .001” |  |

*Why est_O3_T3_H2S_H2C_SL is the main estimate:* Single specification reported for this subgroup contrast.

### E_O3_T3_H2S_H2C_SH — In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Group discussion quality, for high BDI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_T3_H2S_H2C_SH | main | Table 37, col Estimate (SE), row Creative / +1SD / H2_S−H2_C | Simple contrast from mixed effects model at high BDI (+1 SD) |  |  |  |  |  |  |  | 3.52 | 3.52 | mean_difference | sd_units | 0.12 |  |  | < .001 |  |  | p. 57 ✓ “Creative +1SD H2_S−H2_C 3.52 (0.12), < .001” |  |

*Why est_O3_T3_H2S_H2C_SH is the main estimate:* Single specification reported for this subgroup contrast.

### E_O4_T1_H1M_H1C — In Survival Ranking, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on AI Sensitivity

*No estimate mapped.*

### E_O4_T1_H1S_H1C — In Survival Ranking, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on AI Sensitivity

*No estimate mapped.*

### E_O4_T1_H2C_H1C — In Survival Ranking, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on AI Sensitivity

*No estimate mapped.*

### E_O4_T1_H2S_H1C — In Survival Ranking, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on AI Sensitivity

*No estimate mapped.*

### E_O4_T2_H1M_H1C — In Ethical Dilemma, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on AI Sensitivity

*No estimate mapped.*

### E_O4_T2_H1S_H1C — In Ethical Dilemma, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on AI Sensitivity

*No estimate mapped.*

### E_O4_T2_H2C_H1C — In Ethical Dilemma, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on AI Sensitivity

*No estimate mapped.*

### E_O4_T2_H2S_H1C — In Ethical Dilemma, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on AI Sensitivity

*No estimate mapped.*

### E_O4_T3_H1M_H1C — In Creative Writing, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on AI Sensitivity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O4_T3_H1M_H1C_beta | main | Table 12, col β, row H1_M | Logistic regression predicting AI Sensitivity |  | -0.21 |  |  |  |  |  | -0.67 | -0.67 | regression_coefficient |  | 0.47 |  | 0.154 | .154 | -1.43 |  | p. 36 ✓ “H1_M -0.67 0.47 -1.43 .154 1 0.51 [0.20, 1.29]” |  |
| est_O4_T3_H1M_H1C_OR | supporting | Table 12, col OR, row H1_M | Odds ratio from logistic regression |  | 0.81 |  |  |  |  |  | 0.51 | 0.51 | ratio |  |  | [0.2, 1.29] |  |  |  |  | p. 36 ✓ “H1_M -0.67 0.47 -1.43 .154 1 0.51 [0.20, 1.29]” |  |

*Why est_O4_T3_H1M_H1C_beta is the main estimate:* Logistic regression coefficient is the main parameter estimated, OR is provided as a supporting transformation.

### E_O4_T3_H1S_H1C — In Creative Writing, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on AI Sensitivity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O4_T3_H1S_H1C_beta | main | Table 12, col β, row H1_S | Logistic regression predicting AI Sensitivity |  | -0.21 |  |  |  |  |  | -0.23 | -0.23 | regression_coefficient |  | 0.46 |  | 0.619 | .619 | -0.50 |  | p. 36 ✓ “H1_S -0.23 0.46 -0.50 .619 1 0.80 [0.32, 1.95]” |  |
| est_O4_T3_H1S_H1C_OR | supporting | Table 12, col OR, row H1_S | Odds ratio from logistic regression |  | 0.81 |  |  |  |  |  | 0.80 | 0.8 | ratio |  |  | [0.32, 1.95] |  |  |  |  | p. 36 ✓ “H1_S -0.23 0.46 -0.50 .619 1 0.80 [0.32, 1.95]” |  |

*Why est_O4_T3_H1S_H1C_beta is the main estimate:* Logistic regression coefficient is the main parameter estimated, OR is provided as a supporting transformation.

### E_O4_T3_H2C_H1C — In Creative Writing, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on AI Sensitivity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O4_T3_H2C_H1C_beta | main | Table 12, col β, row H2_C | Logistic regression predicting AI Sensitivity |  | -0.21 |  |  |  |  |  | -0.57 | -0.57 | regression_coefficient |  | 0.43 |  | 0.189 | .189 | -1.32 |  | p. 36 ✓ “H2_C -0.57 0.43 -1.32 .189 1 0.57 [0.24, 1.32]” |  |
| est_O4_T3_H2C_H1C_OR | supporting | Table 12, col OR, row H2_C | Odds ratio from logistic regression |  | 0.81 |  |  |  |  |  | 0.57 | 0.57 | ratio |  |  | [0.24, 1.32] |  |  |  |  | p. 36 ✓ “H2_C -0.57 0.43 -1.32 .189 1 0.57 [0.24, 1.32]” |  |

*Why est_O4_T3_H2C_H1C_beta is the main estimate:* Logistic regression coefficient is the main parameter estimated, OR is provided as a supporting transformation.

### E_O4_T3_H2S_H1C — In Creative Writing, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on AI Sensitivity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O4_T3_H2S_H1C_beta | main | Table 12, col β, row H2_S | Logistic regression predicting AI Sensitivity |  | -0.21 |  |  |  |  |  | -0.87 | -0.87 | regression_coefficient |  | 0.45 |  | 0.053 | .053 | -1.94 |  | p. 36 ✓ “H2_S -0.87 0.45 -1.94 .053 1 0.42 [0.18, 1.01]” |  |
| est_O4_T3_H2S_H1C_OR | supporting | Table 12, col OR, row H2_S | Odds ratio from logistic regression |  | 0.81 |  |  |  |  |  | 0.42 | 0.42 | ratio |  |  | [0.18, 1.01] |  |  |  |  | p. 36 ✓ “H2_S -0.87 0.45 -1.94 .053 1 0.42 [0.18, 1.01]” |  |

*Why est_O4_T3_H2S_H1C_beta is the main estimate:* Logistic regression coefficient is the main parameter estimated, OR is provided as a supporting transformation.

### E_O5_T1_H2S_H2C — In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Human Specificity

*No estimate mapped.*

### E_O5_T1_H3_H2C — In Survival Ranking, All human versus 2 humans + 1 contrarian AI on Human Specificity

*No estimate mapped.*

### E_O5_T2_H2S_H2C — In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Human Specificity

*No estimate mapped.*

### E_O5_T2_H3_H2C — In Ethical Dilemma, All human versus 2 humans + 1 contrarian AI on Human Specificity

*No estimate mapped.*

### E_O5_T3_H2S_H2C — In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on Human Specificity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O5_T3_H2S_H2C_beta | main | Table 13, col β, row H2_S | Logistic regression predicting Human Specificity |  | 0.85 |  |  |  |  |  | 0.23 | 0.23 | regression_coefficient |  | 0.39 |  | 0.554 | .554 | 0.59 |  | p. 36 ✓ “H2_S 0.23 0.39 0.59 .554 1 1.26 [0.59, 2.70]” |  |
| est_O5_T3_H2S_H2C_OR | supporting | Table 13, col OR, row H2_S | Odds ratio from logistic regression |  | 2.35 |  |  |  |  |  | 1.26 | 1.26 | ratio |  |  | [0.59, 2.7] |  |  |  |  | p. 36 ✓ “H2_S 0.23 0.39 0.59 .554 1 1.26 [0.59, 2.70]” |  |

*Why est_O5_T3_H2S_H2C_beta is the main estimate:* Logistic regression coefficient is the main parameter estimated, OR is provided as a supporting transformation.

### E_O5_T3_H3_H2C — In Creative Writing, All human versus 2 humans + 1 contrarian AI on Human Specificity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_O5_T3_H3_H2C_beta | main | Table 13, col 𝛽, row H3 | Logistic regression, coefficient |  | 0.85 |  |  |  |  |  | 0.32 | 0.32 | regression_coefficient | logit | 0.32 |  | 0.318 |  | z = 1.00 | participant | p. 36 ✓ “H3 \| 0.32 \| 0.32 \| 1.00 \| .318 \| 1 \| 1.38 \| [0.74, 2.57]” |  |
| Est_O5_T3_H3_H2C_or | supporting | Table 13, col OR, row H3 | Logistic regression, odds ratio |  | 2.35 |  |  |  |  |  | 1.38 | 1.38 | ratio | odds ratio |  | [0.74, 2.57] |  |  |  | participant | p. 36 ✓ “H3 \| 0.32 \| 0.32 \| 1.00 \| .318 \| 1 \| 1.38 \| [0.74, 2.57]” |  |

*Why Est_O5_T3_H3_H2C_beta is the main estimate:* This is the main regression model reported in the text for Human Specificity.

### E_O6_T1_H1M_H1C — In Survival Ranking, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on Unsure Rate

*No estimate mapped.*

### E_O6_T1_H1S_H1C — In Survival Ranking, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on Unsure Rate

*No estimate mapped.*

### E_O6_T1_H2C_H1C — In Survival Ranking, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on Unsure Rate

*No estimate mapped.*

### E_O6_T1_H2S_H1C — In Survival Ranking, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on Unsure Rate

*No estimate mapped.*

### E_O6_T1_H3_H1C — In Survival Ranking, All human versus 1 human + 2 contrarian AIs on Unsure Rate

*No estimate mapped.*

### E_O6_T2_H1M_H1C — In Ethical Dilemma, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on Unsure Rate

*No estimate mapped.*

### E_O6_T2_H1S_H1C — In Ethical Dilemma, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on Unsure Rate

*No estimate mapped.*

### E_O6_T2_H2C_H1C — In Ethical Dilemma, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on Unsure Rate

*No estimate mapped.*

### E_O6_T2_H2S_H1C — In Ethical Dilemma, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on Unsure Rate

*No estimate mapped.*

### E_O6_T2_H3_H1C — In Ethical Dilemma, All human versus 1 human + 2 contrarian AIs on Unsure Rate

*No estimate mapped.*

### E_O6_T3_H1M_H1C — In Creative Writing, 1 human + 2 mixed AIs versus 1 human + 2 contrarian AIs on Unsure Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_O6_T3_H1M_H1C_beta | main | Table 14, col 𝛽, row H1_M | Logistic regression, coefficient |  | -0.8 |  |  |  |  |  | 0.26 | 0.26 | regression_coefficient | logit | 0.52 |  | 0.62 |  | z = 0.50 | participant | p. 37 ✓ “H1_M \| 0.26 \| 0.52 \| 0.50 \| .620 \| 1 \| 1.29 \| [0.47, 3.57]” |  |
| Est_O6_T3_H1M_H1C_or | supporting | Table 14, col OR, row H1_M | Logistic regression, odds ratio |  | 0.45 |  |  |  |  |  | 1.29 | 1.29 | ratio | odds ratio |  | [0.47, 3.57] |  |  |  | participant | p. 37 ✓ “H1_M \| 0.26 \| 0.52 \| 0.50 \| .620 \| 1 \| 1.29 \| [0.47, 3.57]” |  |

*Why Est_O6_T3_H1M_H1C_beta is the main estimate:* This is the main regression model reported in the text for Unsure Rate.

### E_O6_T3_H1S_H1C — In Creative Writing, 1 human + 2 supportive AIs versus 1 human + 2 contrarian AIs on Unsure Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_O6_T3_H1S_H1C_beta | main | Table 14, col 𝛽, row H1_S | Logistic regression, coefficient |  | -0.8 |  |  |  |  |  | 0.03 | 0.03 | regression_coefficient | logit | 0.51 |  | 0.948 |  | z = 0.06 | participant | p. 37 ✓ “H1_S \| 0.03 \| 0.51 \| 0.06 \| .948 \| 1 \| 1.03 \| [0.38, 2.82]” |  |
| Est_O6_T3_H1S_H1C_or | supporting | Table 14, col OR, row H1_S | Logistic regression, odds ratio |  | 0.45 |  |  |  |  |  | 1.03 | 1.03 | ratio | odds ratio |  | [0.38, 2.82] |  |  |  | participant | p. 37 ✓ “H1_S \| 0.03 \| 0.51 \| 0.06 \| .948 \| 1 \| 1.03 \| [0.38, 2.82]” |  |

*Why Est_O6_T3_H1S_H1C_beta is the main estimate:* This is the main regression model reported in the text for Unsure Rate.

### E_O6_T3_H2C_H1C — In Creative Writing, 2 humans + 1 contrarian AI versus 1 human + 2 contrarian AIs on Unsure Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_O6_T3_H2C_H1C_beta | main | Table 14, col 𝛽, row H2_C | Logistic regression, coefficient |  | -0.8 |  |  |  |  |  | 0.24 | 0.24 | regression_coefficient | logit | 0.41 |  | 0.557 |  | z = 0.59 | participant | p. 37 ✓ “H2_C \| 0.24 \| 0.41 \| 0.59 \| .557 \| 1 \| 1.27 \| [0.57, 2.83]” |  |
| Est_O6_T3_H2C_H1C_or | supporting | Table 14, col OR, row H2_C | Logistic regression, odds ratio |  | 0.45 |  |  |  |  |  | 1.27 | 1.27 | ratio | odds ratio |  | [0.57, 2.83] |  |  |  | participant | p. 37 ✓ “H2_C \| 0.24 \| 0.41 \| 0.59 \| .557 \| 1 \| 1.27 \| [0.57, 2.83]” |  |

*Why Est_O6_T3_H2C_H1C_beta is the main estimate:* This is the main regression model reported in the text for Unsure Rate.

### E_O6_T3_H2S_H1C — In Creative Writing, 2 humans + 1 supportive AI versus 1 human + 2 contrarian AIs on Unsure Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_O6_T3_H2S_H1C_beta | main | Table 14, col 𝛽, row H2_S | Logistic regression, coefficient |  | -0.8 |  |  |  |  |  | 0.04 | 0.04 | regression_coefficient | logit | 0.42 |  | 0.921 |  | z = 0.10 | participant | p. 37 ✓ “H2_S \| 0.04 \| 0.42 \| 0.10 \| .921 \| 1 \| 1.04 \| [0.46, 2.37]” |  |
| Est_O6_T3_H2S_H1C_or | supporting | Table 14, col OR, row H2_S | Logistic regression, odds ratio |  | 0.45 |  |  |  |  |  | 1.04 | 1.04 | ratio | odds ratio |  | [0.46, 2.37] |  |  |  | participant | p. 37 ✓ “H2_S \| 0.04 \| 0.42 \| 0.10 \| .921 \| 1 \| 1.04 \| [0.46, 2.37]” |  |

*Why Est_O6_T3_H2S_H1C_beta is the main estimate:* This is the main regression model reported in the text for Unsure Rate.

### E_O6_T3_H3_H1C — In Creative Writing, All human versus 1 human + 2 contrarian AIs on Unsure Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_O6_T3_H3_H1C_beta | main | Table 14, col 𝛽, row H3 | Logistic regression, coefficient |  | -0.8 |  |  |  |  |  | 0.40 | 0.4 | regression_coefficient | logit | 0.36 |  | 0.264 |  | z = 1.12 | participant | p. 37 ✓ “H3 \| 0.40 \| 0.36 \| 1.12 \| .264 \| 1 \| 1.49 \| [0.74, 3.00]” |  |
| Est_O6_T3_H3_H1C_or | supporting | Table 14, col OR, row H3 | Logistic regression, odds ratio |  | 0.45 |  |  |  |  |  | 1.49 | 1.49 | ratio | odds ratio |  | [0.74, 3.0] |  |  |  | participant | p. 37 ✓ “H3 \| 0.40 \| 0.36 \| 1.12 \| .264 \| 1 \| 1.49 \| [0.74, 3.00]” |  |

*Why Est_O6_T3_H3_H1C_beta is the main estimate:* This is the main regression model reported in the text for Unsure Rate.

### E_O7_T1_H2S_H2C — In Survival Ranking, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on AI Over-ascription

*No estimate mapped.*

### E_O7_T1_H3_H2C — In Survival Ranking, All human versus 2 humans + 1 contrarian AI on AI Over-ascription

*No estimate mapped.*

### E_O7_T2_H2S_H2C — In Ethical Dilemma, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on AI Over-ascription

*No estimate mapped.*

### E_O7_T2_H3_H2C — In Ethical Dilemma, All human versus 2 humans + 1 contrarian AI on AI Over-ascription

*No estimate mapped.*

### E_O7_T3_H2S_H2C — In Creative Writing, 2 humans + 1 supportive AI versus 2 humans + 1 contrarian AI on AI Over-ascription

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_O7_T3_H2S_H2C_beta | main | Table 15, col 𝛽, row H2_S | Logistic regression, coefficient |  | -0.88 |  |  |  |  |  | 0.07 | 0.07 | regression_coefficient | logit | 0.39 |  | 0.863 |  | z = 0.17 | participant | p. 37 ✓ “H2_S \| 0.07 \| 0.39 \| 0.17 \| .863 \| 1 \| 1.07 \| [0.50, 2.29]” |  |
| Est_O7_T3_H2S_H2C_or | supporting | Table 15, col OR, row H2_S | Logistic regression, odds ratio |  | 0.41 |  |  |  |  |  | 1.07 | 1.07 | ratio | odds ratio |  | [0.5, 2.29] |  |  |  | participant | p. 37 ✓ “H2_S \| 0.07 \| 0.39 \| 0.17 \| .863 \| 1 \| 1.07 \| [0.50, 2.29]” |  |

*Why Est_O7_T3_H2S_H2C_beta is the main estimate:* This is the main regression model reported in the text for AI Over-ascription.

### E_O7_T3_H3_H2C — In Creative Writing, All human versus 2 humans + 1 contrarian AI on AI Over-ascription

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_O7_T3_H3_H2C_beta | main | Table 15, col 𝛽, row H3 | Logistic regression, coefficient |  | -0.88 |  |  |  |  |  | 0.16 | 0.16 | regression_coefficient | logit | 0.32 |  | 0.621 |  | z = 0.49 | participant | p. 37 ✓ “H3 \| 0.16 \| 0.32 \| 0.49 \| .621 \| 1 \| 1.17 \| [0.62, 2.19]” |  |
| Est_O7_T3_H3_H2C_or | supporting | Table 15, col OR, row H3 | Logistic regression, odds ratio |  | 0.41 |  |  |  |  |  | 1.17 | 1.17 | ratio | odds ratio |  | [0.62, 2.19] |  |  |  | participant | p. 37 ✓ “H3 \| 0.16 \| 0.32 \| 0.49 \| .621 \| 1 \| 1.17 \| [0.62, 2.19]” |  |

*Why Est_O7_T3_H3_H2C_beta is the main estimate:* This is the main regression model reported in the text for AI Over-ascription.

### E_OC_TP_S_H — In Pooled Tasks, Supportive AI utterances versus Human utterances on Clout

*No estimate mapped.*

### E_OC_TP_C_H — In Pooled Tasks, Contrarian AI utterances versus Human utterances on Clout

*No estimate mapped.*

### E_OC_TP_S_C — In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Clout

*No estimate mapped.*

### E_OT_TP_S_H — In Pooled Tasks, Supportive AI utterances versus Human utterances on Tone

*No estimate mapped.*

### E_OT_TP_C_H — In Pooled Tasks, Contrarian AI utterances versus Human utterances on Tone

*No estimate mapped.*

### E_OT_TP_S_C — In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Tone

*No estimate mapped.*

### E_OPE_TP_S_H — In Pooled Tasks, Supportive AI utterances versus Human utterances on Positive emotion

*No estimate mapped.*

### E_OPE_TP_C_H — In Pooled Tasks, Contrarian AI utterances versus Human utterances on Positive emotion

*No estimate mapped.*

### E_OPE_TP_S_C — In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Positive emotion

*No estimate mapped.*

### E_ONE_TP_S_H — In Pooled Tasks, Supportive AI utterances versus Human utterances on Negative emotion

*No estimate mapped.*

### E_ONE_TP_C_H — In Pooled Tasks, Contrarian AI utterances versus Human utterances on Negative emotion

*No estimate mapped.*

### E_ONE_TP_S_C — In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Negative emotion

*No estimate mapped.*

### E_OPr_TP_S_H — In Pooled Tasks, Supportive AI utterances versus Human utterances on Prosocial

*No estimate mapped.*

### E_OPr_TP_C_H — In Pooled Tasks, Contrarian AI utterances versus Human utterances on Prosocial

*No estimate mapped.*

### E_OPr_TP_S_C — In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Prosocial

*No estimate mapped.*

### E_OPo_TP_S_H — In Pooled Tasks, Supportive AI utterances versus Human utterances on Politeness

*No estimate mapped.*

### E_OPo_TP_C_H — In Pooled Tasks, Contrarian AI utterances versus Human utterances on Politeness

*No estimate mapped.*

### E_OPo_TP_S_C — In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Politeness

*No estimate mapped.*

### E_OCo_TP_S_H — In Pooled Tasks, Supportive AI utterances versus Human utterances on Conflict

*No estimate mapped.*

### E_OCo_TP_C_H — In Pooled Tasks, Contrarian AI utterances versus Human utterances on Conflict

*No estimate mapped.*

### E_OCo_TP_S_C — In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Conflict

*No estimate mapped.*

### E_OMo_TP_S_H — In Pooled Tasks, Supportive AI utterances versus Human utterances on Moralising

*No estimate mapped.*

### E_OMo_TP_C_H — In Pooled Tasks, Contrarian AI utterances versus Human utterances on Moralising

*No estimate mapped.*

### E_OMo_TP_S_C — In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Moralising

*No estimate mapped.*

### E_OCm_TP_S_H — In Pooled Tasks, Supportive AI utterances versus Human utterances on Communication

*No estimate mapped.*

### E_OCm_TP_C_H — In Pooled Tasks, Contrarian AI utterances versus Human utterances on Communication

*No estimate mapped.*

### E_OCm_TP_S_C — In Pooled Tasks, Supportive AI utterances versus Contrarian AI utterances on Communication

*No estimate mapped.*

### E_Dose_OC — In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Clout

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Dose_OC_T42 | main | Table 42, col Est., row Clout | Cluster-robust (CR2) Satterthwaite inference |  |  |  |  |  |  | 425 | -1.464 | -1.464 | regression_coefficient | SDs | 0.078 |  |  | < .001 | -18.802 | group | p. 63 ✓ “Clout \| 𝑃 𝑔 \| -1.464 \| 0.078 \| 335 \| -18.802 \| < .001” |  |

*Why E_Dose_OC_T42 is the main estimate:* Main regression table reporting the effect of contrarian dosage on the mediator.

### E_Dose_OT — In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Tone

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Dose_OT_T42 | main | Table 42, col Est., row Tone | Cluster-robust (CR2) Satterthwaite inference |  |  |  |  |  |  | 425 | -1.730 | -1.73 | regression_coefficient | SDs | 0.066 |  |  | < .001 | -26.248 | group | p. 63 ✓ “Tone \| 𝑃 𝑔 \| -1.730 \| 0.066 \| 335 \| -26.248 \| < .001” |  |

*Why E_Dose_OT_T42 is the main estimate:* Main regression table reporting the effect of contrarian dosage on the mediator.

### E_Dose_OPE — In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Positive emotion

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Dose_OPE_T42 | main | Table 42, col Est., row emo_pos | Cluster-robust (CR2) Satterthwaite inference |  |  |  |  |  |  | 425 | -1.607 | -1.607 | regression_coefficient | SDs | 0.079 |  |  | < .001 | -20.291 | group | p. 63 ✓ “emo_pos \| 𝑃 𝑔 \| -1.607 \| 0.079 \| 335 \| -20.291 \| < .001” |  |

*Why E_Dose_OPE_T42 is the main estimate:* Main regression table reporting the effect of contrarian dosage on the mediator.

### E_Dose_ONE — In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Negative emotion

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Dose_ONE_T42 | main | Table 42, col Est., row emo_neg | Cluster-robust (CR2) Satterthwaite inference |  |  |  |  |  |  | 425 | 0.670 | 0.67 | regression_coefficient | SDs | 0.094 |  |  | < .001 | 7.159 | group | p. 63 ✓ “emo_neg \| 𝑃 𝑔 \| 0.670 \| 0.094 \| 335 \| 7.159 \| < .001” |  |

*Why E_Dose_ONE_T42 is the main estimate:* Main regression table reporting the effect of contrarian dosage on the mediator.

### E_Dose_OPr — In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Prosocial

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Dose_OPr_T42 | main | Table 42, col Est., row prosocial | Cluster-robust (CR2) Satterthwaite inference |  |  |  |  |  |  | 425 | -1.111 | -1.111 | regression_coefficient | SDs | 0.097 |  |  | < .001 | -11.407 | group | p. 63 ✓ “prosocial \| 𝑃 𝑔 \| -1.111 \| 0.097 \| 335 \| -11.407 \| < .001” |  |

*Why E_Dose_OPr_T42 is the main estimate:* Main regression table reporting the effect of contrarian dosage on the mediator.

### E_Dose_OPo — In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Politeness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Dose_OPo_T42 | main | Table 42, col Est., row polite | Cluster-robust (CR2) Satterthwaite inference |  |  |  |  |  |  | 425 | -1.045 | -1.045 | regression_coefficient | SDs | 0.092 |  |  | < .001 | -11.387 | group | p. 63 ✓ “polite \| 𝑃 𝑔 \| -1.045 \| 0.092 \| 335 \| -11.387 \| < .001” |  |

*Why E_Dose_OPo_T42 is the main estimate:* Main regression table reporting the effect of contrarian dosage on the mediator.

### E_Dose_OCo — In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Conflict

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Dose_OCo_T42 | main | Table 42, col Est., row conflict | Cluster-robust (CR2) Satterthwaite inference |  |  |  |  |  |  | 425 | 0.516 | 0.516 | regression_coefficient | SDs | 0.104 |  |  | < .001 | 4.948 | group | p. 63 ✓ “conflict \| 𝑃 𝑔 \| 0.516 \| 0.104 \| 335 \| 4.948 \| < .001” |  |

*Why E_Dose_OCo_T42 is the main estimate:* Main regression table reporting the effect of contrarian dosage on the mediator.

### E_Dose_OMo — In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Moralising

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Dose_OMo_T42 | main | Table 42, col Est., row moral | Cluster-robust (CR2) Satterthwaite inference |  |  |  |  |  |  | 425 | 0.768 | 0.768 | regression_coefficient | SDs | 0.094 |  |  | < .001 | 8.197 | group | p. 63 ✓ “moral \| 𝑃 𝑔 \| 0.768 \| 0.094 \| 335 \| 8.197 \| < .001” |  |

*Why E_Dose_OMo_T42 is the main estimate:* Main regression table reporting the effect of contrarian dosage on the mediator.

### E_Dose_OCm — In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Dose_OCm_T42 | main | Table 42, col Est., row comm | Cluster-robust (CR2) Satterthwaite inference |  |  |  |  |  |  | 425 | -0.603 | -0.603 | regression_coefficient | SDs | 0.093 |  |  | < .001 | -6.498 | group | p. 63 ✓ “comm \| 𝑃 𝑔 \| -0.603 \| 0.093 \| 335 \| -6.498 \| < .001” |  |

*Why E_Dose_OCm_T42 is the main estimate:* Main regression table reporting the effect of contrarian dosage on the mediator.

### E_Dose_O1 — In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Psychological safety

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Dose_O1_T43 | main | Table 43, col Est., row 𝑃𝑔 | LMM (Path B + 𝑐′; CR2 robust) |  |  |  |  |  |  |  | -0.559 | -0.559 | regression_coefficient | SDs | 0.155 |  |  | < .001 | -3.600 | group | p. 63 ✓ “𝑃𝑔 \| -0.559 \| 0.155 \| -3.600 \| < .001 \| .007” |  |
| E_Dose_O1_T40 | supporting | Table 40, col Estimate, row Direct (𝑐′) | Bootstrap, 𝐵= 10,000 |  |  |  |  |  |  |  | -0.559 | -0.559 | regression_coefficient | SDs | 0.156 | [-0.864, -0.254] |  | < .001 |  | group | p. 62 ✓ “Direct (𝑐′) \| -0.559 \| 0.156 \| -0.864 \| -0.254 \| < .001” | p. 18 ✓ “The direct path from persona polarity to safety remained robustly negative (𝑐′ = −0.56, BCa 95% CI [−0.86, −0.25], 𝑝 = .001)” |

*Why E_Dose_O1_T43 is the main estimate:* Main regression table for the direct effect of contrarian dosage on psychological safety.

### E_Dose_O3 — In Pooled Tasks, Contrarian dosage versus Zero contrarian dosage on Group discussion quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Dose_O3_T44 | main | Table 44, col Est., row 𝑃𝑔 | OLS (Path B + 𝑐′; CR2 robust) |  |  |  |  |  |  |  | -0.886 | -0.886 | regression_coefficient | SDs | 0.149 |  |  | < .001 | -5.944 | group | p. 64 ✓ “𝑃𝑔 \| -0.886 \| 0.149 \| -5.944 \| < .001 \| < .001” |  |
| E_Dose_O3_T41 | supporting | Table 41, col Estimate, row Direct (𝑐′) | Bootstrap, 𝐵= 10,000 |  |  |  |  |  |  |  | -0.886 | -0.886 | regression_coefficient | SDs | 0.149 | [-1.196, -0.608] |  | < .001 |  | group | p. 63 ✓ “Direct (𝑐′) \| -0.886 \| 0.149 \| -1.196 \| -0.608 \| < .001” | p. 18 ✓ “The direct effect of contrarian dosage remained strongly negative (𝑐′ = −0.89, BCa 95% CI [−1.20, −0.61], 𝑝 < .001).” |

*Why E_Dose_O3_T44 is the main estimate:* Main regression table for the direct effect of contrarian dosage on discussion quality.

### Estimands without a number

- E_O4_T1_H1M_H1C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O4_T1_H1S_H1C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O4_T1_H2C_H1C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O4_T1_H2S_H1C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O4_T2_H1M_H1C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O4_T2_H1S_H1C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O4_T2_H2C_H1C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O4_T2_H2S_H1C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O5_T1_H2S_H2C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O5_T1_H3_H2C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O5_T2_H2S_H2C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O5_T2_H3_H2C: The table prints the interaction coefficient for this task but not the simple effect.
- E_O6_T1_H1M_H1C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O6_T1_H1S_H1C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O6_T1_H2C_H1C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O6_T1_H2S_H1C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O6_T1_H3_H1C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O6_T2_H1M_H1C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O6_T2_H1S_H1C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O6_T2_H2C_H1C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O6_T2_H2S_H1C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O6_T2_H3_H1C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O7_T1_H2S_H2C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O7_T1_H3_H2C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O7_T2_H2S_H2C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_O7_T2_H3_H2C: The table prints the interaction coefficients for this task, but does not print the linear combination for the simple effect.
- E_OC_TP_S_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OC_TP_C_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OC_TP_S_C: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OT_TP_S_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OT_TP_C_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OT_TP_S_C: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OPE_TP_S_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OPE_TP_C_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OPE_TP_S_C: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_ONE_TP_S_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_ONE_TP_C_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_ONE_TP_S_C: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OPr_TP_S_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OPr_TP_C_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OPr_TP_S_C: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OPo_TP_S_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OPo_TP_C_H: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OPo_TP_S_C: Figure 6 displays these outcomes using violin plots without printing explicit numbers, and the text only reports ranges across groups of linguistic features.
- E_OCo_TP_S_H: The text states 'supportive agents used fewer politeness markers and conflict terms, with reductions of 0.18 to 0.27', providing a range for two outcomes but no exact number for conflict.
- E_OCo_TP_C_H: The text mentions differences for conflict did not remain significant but provides no exact number.
- E_OCo_TP_S_C: Figure 6 shows the distribution but provides no numerical estimates for this contrast on conflict.
- E_OMo_TP_S_H: Figure 6 has no numbers, and the text does not provide an exact estimate for this specific contrast on moralising.
- E_OMo_TP_C_H: The text states 'relied more heavily on negative emotion and moralising vocabulary, with increases of 0.62 to 0.73', providing a range for two outcomes but no exact number for moralising.
- E_OMo_TP_S_C: The text states 'higher levels of negative emotion and moralising language relative to supportive agents, with increases of 0.36 to 0.55', providing a range but no exact number for moralising.
- E_OCm_TP_S_H: Figure 6 provides no numbers, and the text does not explicitly state the difference in communication between supportive AI and humans.
- E_OCm_TP_C_H: Figure 6 provides no numbers, and the text does not explicitly state the difference in communication between contrarian AI and humans.
- E_OCm_TP_S_C: Figure 6 provides no numbers, and the text does not explicitly state the difference in communication between supportive and contrarian AI.

### Effect estimates in the exhibits that belong to no estimand

- Table 28, Rows H2_C through H1_M: Effect of AI assignment on individual performance gain
- Table 29, All conditions: Estimated marginal means of individual performance gain
- Table 30, All contrasts: Pairwise comparisons of analytical task conditions for individual performance gain
- Table 31, Rows H2_C through H1_M: Effect of AI assignment on individual performance gain (BDI-controlled)
- Table 32, All conditions: Estimated marginal means of individual performance gain (BDI-controlled)
- Table 33, All contrasts: Pairwise comparisons of analytical task conditions for individual performance gain (BDI-controlled)

*Pass c was asked in 4 request(s) of 40, 40, 40, 20 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2025 (p. 3 ✓) |
| period_start_month | 8 |
| period_end_year | 2025 (p. 3 ✓) |
| period_end_month | 9 |
| sample_size | 905 (p. 4 ✓) |
| preregistered | "not_stated" (p. 3 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 3 ✓) |
| focus_topic | "other" [proposed: team dynamics] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The individual performance gain is measured across human vs human-AI group collaboration outcomes." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Survival Ranking" |
| task_label | "analytical_problem_solving" (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "All human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Three human members with no AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "2 humans + 1 contrarian AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Two humans and one AI agent programmed with a contrarian persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "2 humans + 1 supportive AI" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Two humans and one AI agent programmed with a supportive persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "1 human + 2 contrarian AIs" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "One human and two AI agents programmed with a contrarian persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "1 human + 2 supportive AIs" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "One human and two AI agents programmed with a supportive persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "1 human + 2 mixed AIs" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "One human and two AI agents, one supportive and one contrarian" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Ethical Dilemma" |
| task_label | "analytical_problem_solving" (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "All human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Three human members with no AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "2 humans + 1 contrarian AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Two humans and one AI agent programmed with a contrarian persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "2 humans + 1 supportive AI" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Two humans and one AI agent programmed with a supportive persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "1 human + 2 contrarian AIs" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "One human and two AI agents programmed with a contrarian persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "1 human + 2 supportive AIs" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "One human and two AI agents programmed with a supportive persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "1 human + 2 mixed AIs" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "One human and two AI agents, one supportive and one contrarian" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Creative Writing" |
| task_label | "thinking_creatively" (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "All human" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Three human members with no AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "2 humans + 1 contrarian AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Two humans and one AI agent programmed with a contrarian persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "2 humans + 1 supportive AI" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Two humans and one AI agent programmed with a supportive persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "1 human + 2 contrarian AIs" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "One human and two AI agents programmed with a contrarian persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "1 human + 2 supportive AIs" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "One human and two AI agents programmed with a supportive persona" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "1 human + 2 mixed AIs" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Adult participants were recruited via the Prolific platform" (p. 3 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "One human and two AI agents, one supportive and one contrarian" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Pooled Tasks" |
| task_label | null (p. 1 ✗) |
| soc_major_group | null |
| task_structure | null |
| task_embodiment | null |
| task_notes | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Human utterances" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 19 ✓) |
| sample_population | "Human participants" (p. 19 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Utterances from human participants in the chat" (p. 19 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 19 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Supportive AI utterances" |
| is_baseline | false |
| control_type | null (p. 19 ✓) |
| sample_population | "AI agents" (p. 18 ✓) |
| sample_population_type | "ai_alone" (p. 18 ✓) |
| sample_expertise | "not_applicable" (p. 18 ✓) |
| sample_representativeness | "not_applicable" (p. 18 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Utterances from AI agents with supportive personas" (p. 19 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_only" (p. 18 ✓) |
| ai_use_required | "not_stated" (p. 18 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Contrarian AI utterances" |
| is_baseline | true |
| control_type | "other_ai" (p. 19 ✓) |
| sample_population | "AI agents" (p. 18 ✓) |
| sample_population_type | "ai_alone" (p. 18 ✓) |
| sample_expertise | "not_applicable" (p. 18 ✓) |
| sample_representativeness | "not_applicable" (p. 18 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Utterances from AI agents with contrarian personas" (p. 19 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_only" (p. 18 ✓) |
| ai_use_required | "not_stated" (p. 18 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Contrarian dosage" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "Groups with at least one AI" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 425 (p. 63 ✓) |
| arm_description | "A higher proportion of contrarian AI agents within the team" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Zero contrarian dosage" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "Groups with at least one AI" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Groups with AI agents but a zero proportion of contrarian agents" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 1 ✗) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

4 task(s), 23 arm(s), 149 result row(s) (42 reference-arm rows, 129 marked main). Quotes found: 540/562.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Psychological safety | full sample |  | reference | ✓ |  | 0.18 |  |  |  |  | Table 21, col Est., row H2_C |
| T1 | C2 | C | Psychological safety | full sample |  | main | ✓ |  | -0.128 |  |  |  |  | Table 21, col Est., row H2_C |
| T1 | T1 | C | Psychological safety | full sample |  | main | ✓ |  | 0.177 |  |  |  |  | Table 21, col Est., row H2_S |
| T1 | C3 | C | Psychological safety | full sample |  | main | ✓ |  | -0.417 |  |  |  |  | Table 21, col Est., row H1_C |
| T1 | T2 | C | Psychological safety | full sample |  | main | ✓ |  | 0.261 |  |  |  |  | Table 21, col Est., row H1_S |
| T1 | T3 | C | Psychological safety | full sample |  | main | ✓ |  | -0.258 |  |  |  |  | Table 21, col Est., row H1_M |
| T1 | C |  | Teamwork satisfaction | full sample |  | reference | ✓ |  | 0.138 |  |  |  |  | Table 17, col Est., row H2_C |
| T1 | C2 | C | Teamwork satisfaction | full sample |  | main | ✓ |  | 0.057 |  |  |  |  | Table 17, col Est., row H2_C |
| T1 | T1 | C | Teamwork satisfaction | full sample |  | main | ✓ |  | 0.118 |  |  |  |  | Table 17, col Est., row H2_S |
| T1 | C3 | C | Teamwork satisfaction | full sample |  | main | ✓ |  | -0.219 |  |  |  |  | Table 17, col Est., row H1_C |
| T1 | T2 | C | Teamwork satisfaction | full sample |  | main | ✓ |  | 0.2 |  |  |  |  | Table 17, col Est., row H1_S |
| T1 | T3 | C | Teamwork satisfaction | full sample |  | main | ✓ |  | -0.093 |  |  |  |  | Table 17, col Est., row H1_M |
| T1 | C |  | Group discussion quality | full sample |  | reference | ✓ |  | 0.034 |  |  |  |  | Table 25, col Est., row H2_C |
| T1 | C2 | C | Group discussion quality | full sample |  | main | ✓ |  | -0.01 |  |  |  |  | Table 25, col Est., row H2_C |
| T1 | T1 | C | Group discussion quality | full sample |  | main | ✓ |  | 0.759 |  |  |  |  | Table 25, col Est., row H2_S |
| T1 | C3 | C | Group discussion quality | full sample |  | main | ✓ |  | -0.293 |  |  |  |  | Table 25, col Est., row H1_C |
| T1 | T2 | C | Group discussion quality | full sample |  | main | ✓ |  | 0.533 |  |  |  |  | Table 25, col Est., row H1_S |
| T1 | T3 | C | Group discussion quality | full sample |  | main | ✓ |  | 0.209 |  |  |  |  | Table 25, col Est., row H1_M |
| T1 | C2 |  | Psychological safety | low BDI |  | reference | ✓ |  |  |  |  |  |  | Table 36, col Estimate (SE), row Analytical / −1SD / H2_S−H2_C |
| T1 | T1 | C2 | Psychological safety | low BDI |  | main | ✓ |  |  |  | 38.80 | 0.82 | < .001 | Table 36, col Estimate (SE), row Analytical / −1SD / H2_S−H2_C |
| T1 | C2 |  | Psychological safety | high BDI |  | reference | ✓ |  |  |  |  |  |  | Table 36, col Estimate (SE), row Analytical / +1SD / H2_S−H2_C |
| T1 | T1 | C2 | Psychological safety | high BDI |  | main | ✓ |  |  |  | 38.80 | 0.82 | < .001 | Table 36, col Estimate (SE), row Analytical / +1SD / H2_S−H2_C |
| T1 | C2 |  | Teamwork satisfaction | low BDI |  | reference | ✓ |  |  |  |  |  |  | Table 35, col Estimate (SE), row Analytical / −1SD / H2_S−H2_C |
| T1 | T1 | C2 | Teamwork satisfaction | low BDI |  | main | ✓ |  |  |  | 43.08 | 0.89 | < .001 | Table 35, col Estimate (SE), row Analytical / −1SD / H2_S−H2_C |
| T1 | C2 |  | Teamwork satisfaction | high BDI |  | reference | ✓ |  |  |  |  |  |  | Table 35, col Estimate (SE), row Analytical / +1SD / H2_S−H2_C |
| T1 | T1 | C2 | Teamwork satisfaction | high BDI |  | main | ✓ |  |  |  | 43.08 | 0.89 | < .001 | Table 35, col Estimate (SE), row Analytical / +1SD / H2_S−H2_C |
| T1 | C2 |  | Group discussion quality | low BDI |  | reference | ✓ |  |  |  |  |  |  | Table 37, col Estimate (SE), row Analytical / −1SD / H2_S−H2_C |
| T1 | T1 | C2 | Group discussion quality | low BDI |  | main | ✓ |  |  |  | 3.52 | 0.12 | < .001 | Table 37, col Estimate (SE), row Analytical / −1SD / H2_S−H2_C |
| T1 | C2 |  | Group discussion quality | high BDI |  | reference | ✓ |  |  |  |  |  |  | Table 37, col Estimate (SE), row Analytical / +1SD / H2_S−H2_C |
| T1 | T1 | C2 | Group discussion quality | high BDI |  | main | ✓ |  |  |  | 3.52 | 0.12 | < .001 | Table 37, col Estimate (SE), row Analytical / +1SD / H2_S−H2_C |
| T2 | C |  | Psychological safety | full sample |  | reference | ✓ |  | -0.024 |  |  |  |  | Table 21, col Est., row H2_C |
| T2 | C2 | C | Psychological safety | full sample |  | main | ✓ |  | -0.091 |  |  |  |  | Table 21, col Est., row H2_C |
| T2 | T1 | C | Psychological safety | full sample |  | main | ✓ |  | 0.324 |  |  |  |  | Table 21, col Est., row H2_S |
| T2 | C3 | C | Psychological safety | full sample |  | main | ✓ |  | -0.605 |  |  |  |  | Table 21, col Est., row H1_C |
| T2 | T2 | C | Psychological safety | full sample |  | main | ✓ |  | 0.356 |  |  |  |  | Table 21, col Est., row H1_S |
| T2 | T3 | C | Psychological safety | full sample |  | main | ✓ |  | -0.192 |  |  |  |  | Table 21, col Est., row H1_M |
| T2 | C |  | Teamwork satisfaction | full sample |  | reference | ✓ |  | -0.004 |  |  |  |  | Table 17, col Est., row H2_C |
| T2 | C2 | C | Teamwork satisfaction | full sample |  | main | ✓ |  | -0.118 |  |  |  |  | Table 17, col Est., row H2_C |
| T2 | T1 | C | Teamwork satisfaction | full sample |  | main | ✓ |  | 0.113 |  |  |  |  | Table 17, col Est., row H2_S |
| T2 | C3 | C | Teamwork satisfaction | full sample |  | main | ✓ |  | -0.31 |  |  |  |  | Table 17, col Est., row H1_C |
| T2 | T2 | C | Teamwork satisfaction | full sample |  | main | ✓ |  | -0.053 |  |  |  |  | Table 17, col Est., row H1_S |
| T2 | T3 | C | Teamwork satisfaction | full sample |  | main | ✓ |  | -0.366 |  |  |  |  | Table 17, col Est., row H1_M |
| T2 | C |  | Group discussion quality | full sample |  | reference | ✓ |  | -0.345 |  |  |  |  | Table 25, col Est., row H2_C |
| T2 | C2 | C | Group discussion quality | full sample |  | main | ✓ |  | -0.469 |  |  |  |  | Table 25, col Est., row H2_C |
| T2 | T1 | C | Group discussion quality | full sample |  | main | ✓ |  | 0.314 |  |  |  |  | Table 25, col Est., row H2_S |
| T2 | C3 | C | Group discussion quality | full sample |  | main | ✓ |  | -1.061 |  |  |  |  | Table 25, col Est., row H1_C |
| T2 | T2 | C | Group discussion quality | full sample |  | main | ✓ |  | -0.106 |  |  |  |  | Table 25, col Est., row H1_S |
| T2 | T3 | C | Group discussion quality | full sample |  | main | ✓ |  | -0.576 |  |  |  |  | Table 25, col Est., row H1_M |
| T2 | C2 |  | Psychological safety | low BDI |  | reference | ✓ |  |  |  |  |  |  | Table 36, col Estimate (SE), row Ethics / −1SD / H2_S−H2_C |
| T2 | T1 | C2 | Psychological safety | low BDI |  | main | ✓ |  |  |  | 38.80 | 0.82 | < .001 | Table 36, col Estimate (SE), row Ethics / −1SD / H2_S−H2_C |
| T2 | C2 |  | Psychological safety | high BDI |  | reference | ✓ |  |  |  |  |  |  | Table 36, col Estimate (SE), row Ethics / +1SD / H2_S−H2_C |
| T2 | T1 | C2 | Psychological safety | high BDI |  | main | ✓ |  |  |  | 38.80 | 0.82 | < .001 | Table 36, col Estimate (SE), row Ethics / +1SD / H2_S−H2_C |
| T2 | C2 |  | Teamwork satisfaction | low BDI |  | reference | ✓ |  |  |  |  |  |  | Table 35, col Estimate (SE), row Ethics / −1SD / H2_S−H2_C |
| T2 | T1 | C2 | Teamwork satisfaction | low BDI |  | main | ✓ |  |  |  | 43.08 | 0.89 | < .001 | Table 35, col Estimate (SE), row Ethics / −1SD / H2_S−H2_C |
| T2 | C2 |  | Teamwork satisfaction | high BDI |  | reference | ✓ |  |  |  |  |  |  | Table 35, col Estimate (SE), row Ethics / +1SD / H2_S−H2_C |
| T2 | T1 | C2 | Teamwork satisfaction | high BDI |  | main | ✓ |  |  |  | 43.08 | 0.89 | < .001 | Table 35, col Estimate (SE), row Ethics / +1SD / H2_S−H2_C |
| T2 | C2 |  | Group discussion quality | low BDI |  | reference | ✓ |  |  |  |  |  |  | Table 37, col Estimate (SE), row Ethics / −1SD / H2_S−H2_C |
| T2 | T1 | C2 | Group discussion quality | low BDI |  | main | ✓ |  |  |  | 3.52 | 0.12 | < .001 | Table 37, col Estimate (SE), row Ethics / −1SD / H2_S−H2_C |
| T2 | C2 |  | Group discussion quality | high BDI |  | reference | ✓ |  |  |  |  |  |  | Table 37, col Estimate (SE), row Ethics / +1SD / H2_S−H2_C |
| T2 | T1 | C2 | Group discussion quality | high BDI |  | main | ✓ |  |  |  | 3.52 | 0.12 | < .001 | Table 37, col Estimate (SE), row Ethics / +1SD / H2_S−H2_C |
| T3 | C |  | Psychological safety | full sample |  | reference | ✓ |  | 0.187 |  |  |  |  | Table 20, panel CR2-robust, col Est., row H2_C |
| T3 | C2 | C | Psychological safety | full sample |  | main | ✓ |  |  |  | -0.671 | 0.169 | < .001 | Table 20, panel CR2-robust, col Est., row H2_C |
| T3 | T1 | C | Psychological safety | full sample |  | main | ✓ |  |  |  | 0.152 | 0.148 | .308 | Table 20, panel CR2-robust, col Est., row H2_S |
| T3 | C3 | C | Psychological safety | full sample |  | main | ✓ |  |  |  | -0.881 | 0.281 | .003 | Table 20, panel CR2-robust, col Est., row H1_C |
| T3 | T2 | C | Psychological safety | full sample |  | main | ✓ |  |  |  | -0.200 | 0.222 | .371 | Table 20, panel CR2-robust, col Est., row H1_S |
| T3 | T3 | C | Psychological safety | full sample |  | main | ✓ |  |  |  | 0.053 | 0.209 | .802 | Table 20, panel CR2-robust, col Est., row H1_M |
| T3 | C |  | Teamwork satisfaction | full sample |  | reference | ✓ |  | 0.112 |  |  |  |  | Table 16, panel CR2-robust, col Est., row H2_C |
| T3 | C2 | C | Teamwork satisfaction | full sample |  | main | ✓ |  |  |  | -0.414 | 0.192 | .035 | Table 16, panel CR2-robust, col Est., row H2_C |
| T3 | T1 | C | Teamwork satisfaction | full sample |  | main | ✓ |  |  |  | 0.092 | 0.153 | .550 | Table 16, panel CR2-robust, col Est., row H2_S |
| T3 | C3 | C | Teamwork satisfaction | full sample |  | main | ✓ |  |  |  | -0.451 | 0.271 | .102 | Table 16, panel CR2-robust, col Est., row H1_C |
| T3 | T2 | C | Teamwork satisfaction | full sample |  | main | ✓ |  |  |  | -0.171 | 0.231 | .463 | Table 16, panel CR2-robust, col Est., row H1_S |
| T3 | T3 | C | Teamwork satisfaction | full sample |  | main | ✓ |  |  |  | 0.192 | 0.194 | .327 | Table 16, panel CR2-robust, col Est., row H1_M |
| T3 | C |  | Group discussion quality | full sample |  | reference | ✓ |  | 0.121 |  |  |  |  | Table 24, panel CR2-robust, col Est., row H2_C |
| T3 | C2 | C | Group discussion quality | full sample |  | main | ✓ |  |  |  | -0.856 | 0.202 | < .001 | Table 24, panel CR2-robust, col Est., row H2_C |
| T3 | C2 | C | Group discussion quality | full sample |  | supporting |  |  |  |  | -0.856 | 0.23 | < .001 | Table 24, panel OLS, col Est., row H2_C |
| T3 | T1 | C | Group discussion quality | full sample |  | main | ✓ |  |  |  | 0.590 | 0.166 | 0.001 | Table 24, panel CR2-robust, col Est., row H2_S |
| T3 | T1 | C | Group discussion quality | full sample |  | supporting |  |  |  |  | 0.590 | 0.23 | 0.01 | Table 24, panel OLS, col Est., row H2_S |
| T3 | C3 | C | Group discussion quality | full sample |  | main | ✓ |  |  |  | -0.747 | 0.295 | 0.014 | Table 24, panel CR2-robust, col Est., row H1_C |
| T3 | C3 | C | Group discussion quality | full sample |  | supporting |  |  |  |  | -0.747 | 0.239 | 0.002 | Table 24, panel OLS, col Est., row H1_C |
| T3 | T2 | C | Group discussion quality | full sample |  | main | ✓ |  |  |  | 0.644 | 0.219 | 0.005 | Table 24, panel CR2-robust, col Est., row H1_S |
| T3 | T2 | C | Group discussion quality | full sample |  | supporting |  |  |  |  | 0.644 | 0.241 | 0.008 | Table 24, panel OLS, col Est., row H1_S |
| T3 | T3 | C | Group discussion quality | full sample |  | main | ✓ |  |  |  | 0.130 | 0.202 | 0.522 | Table 24, panel CR2-robust, col Est., row H1_M |
| T3 | T3 | C | Group discussion quality | full sample |  | supporting |  |  |  |  | 0.130 | 0.239 | 0.586 | Table 24, panel OLS, col Est., row H1_M |
| T3 | C2 |  | Psychological safety | low BDI |  | reference | ✓ |  |  |  |  |  |  | Table 36, col Estimate (SE), row Creative / −1SD / H2_S−H2_C |
| T3 | T1 | C2 | Psychological safety | low BDI |  | main | ✓ |  |  |  | 38.80 | 0.82 | < .001 | Table 36, col Estimate (SE), row Creative / −1SD / H2_S−H2_C |
| T3 | C2 |  | Psychological safety | high BDI |  | reference | ✓ |  |  |  |  |  |  | Table 36, col Estimate (SE), row Creative / +1SD / H2_S−H2_C |
| T3 | T1 | C2 | Psychological safety | high BDI |  | main | ✓ |  |  |  | 38.80 | 0.82 | < .001 | Table 36, col Estimate (SE), row Creative / +1SD / H2_S−H2_C |
| T3 | C2 |  | Teamwork satisfaction | low BDI |  | reference | ✓ |  |  |  |  |  |  | Table 35, col Estimate (SE), row Creative / −1SD / H2_S−H2_C |
| T3 | T1 | C2 | Teamwork satisfaction | low BDI |  | main | ✓ |  |  |  | 43.08 | 0.89 | < .001 | Table 35, col Estimate (SE), row Creative / −1SD / H2_S−H2_C |
| T3 | C2 |  | Teamwork satisfaction | high BDI |  | reference | ✓ |  |  |  |  |  |  | Table 35, col Estimate (SE), row Creative / +1SD / H2_S−H2_C |
| T3 | T1 | C2 | Teamwork satisfaction | high BDI |  | main | ✓ |  |  |  | 43.08 | 0.89 | < .001 | Table 35, col Estimate (SE), row Creative / +1SD / H2_S−H2_C |
| T3 | C2 |  | Group discussion quality | low BDI |  | reference | ✓ |  |  |  |  |  |  | Table 37, col Estimate (SE), row Creative / −1SD / H2_S−H2_C |
| T3 | T1 | C2 | Group discussion quality | low BDI |  | main | ✓ |  |  |  | 3.52 | 0.12 | < .001 | Table 37, col Estimate (SE), row Creative / −1SD / H2_S−H2_C |
| T3 | C2 |  | Group discussion quality | high BDI |  | reference | ✓ |  |  |  |  |  |  | Table 37, col Estimate (SE), row Creative / +1SD / H2_S−H2_C |
| T3 | T1 | C2 | Group discussion quality | high BDI |  | main | ✓ |  |  |  | 3.52 | 0.12 | < .001 | Table 37, col Estimate (SE), row Creative / +1SD / H2_S−H2_C |
| T3 | C3 |  | AI Sensitivity | full sample |  | reference | ✓ |  | -0.21 |  |  |  |  | Table 12, col β, row H1_M |
| T3 | T3 | C3 | AI Sensitivity | full sample |  | main | ✓ |  |  |  | -0.67 | 0.47 | 0.154 | Table 12, col β, row H1_M |
| T3 | T3 | C3 | AI Sensitivity | full sample |  | supporting |  |  |  |  | 0.51 |  |  | Table 12, col OR, row H1_M |
| T3 | T2 | C3 | AI Sensitivity | full sample |  | main | ✓ |  |  |  | -0.23 | 0.46 | 0.619 | Table 12, col β, row H1_S |
| T3 | T2 | C3 | AI Sensitivity | full sample |  | supporting |  |  |  |  | 0.80 |  |  | Table 12, col OR, row H1_S |
| T3 | C2 | C3 | AI Sensitivity | full sample |  | main | ✓ |  |  |  | -0.57 | 0.43 | 0.189 | Table 12, col β, row H2_C |
| T3 | C2 | C3 | AI Sensitivity | full sample |  | supporting |  |  |  |  | 0.57 |  |  | Table 12, col OR, row H2_C |
| T3 | T1 | C3 | AI Sensitivity | full sample |  | main | ✓ |  |  |  | -0.87 | 0.45 | 0.053 | Table 12, col β, row H2_S |
| T3 | T1 | C3 | AI Sensitivity | full sample |  | supporting |  |  |  |  | 0.42 |  |  | Table 12, col OR, row H2_S |
| T3 | C2 |  | Human Specificity | full sample |  | reference | ✓ |  | 0.85 |  |  |  |  | Table 13, col β, row H2_S |
| T3 | T1 | C2 | Human Specificity | full sample |  | main | ✓ |  |  |  | 0.23 | 0.39 | 0.554 | Table 13, col β, row H2_S |
| T3 | T1 | C2 | Human Specificity | full sample |  | supporting |  |  |  |  | 1.26 |  |  | Table 13, col OR, row H2_S |
| T3 | C | C2 | Human Specificity | full sample |  | main | ✓ |  |  |  | 0.32 | 0.32 | 0.318 | Table 13, col 𝛽, row H3 |
| T3 | C | C2 | Human Specificity | full sample |  | supporting |  |  |  |  | 1.38 |  |  | Table 13, col OR, row H3 |
| T3 | C3 |  | Unsure Rate | full sample |  | reference | ✓ |  | -0.8 |  |  |  |  | Table 14, col 𝛽, row H1_M |
| T3 | T3 | C3 | Unsure Rate | full sample |  | main | ✓ |  |  |  | 0.26 | 0.52 | 0.62 | Table 14, col 𝛽, row H1_M |
| T3 | T3 | C3 | Unsure Rate | full sample |  | supporting |  |  |  |  | 1.29 |  |  | Table 14, col OR, row H1_M |
| T3 | T2 | C3 | Unsure Rate | full sample |  | main | ✓ |  |  |  | 0.03 | 0.51 | 0.948 | Table 14, col 𝛽, row H1_S |
| T3 | T2 | C3 | Unsure Rate | full sample |  | supporting |  |  |  |  | 1.03 |  |  | Table 14, col OR, row H1_S |
| T3 | C2 | C3 | Unsure Rate | full sample |  | main | ✓ |  |  |  | 0.24 | 0.41 | 0.557 | Table 14, col 𝛽, row H2_C |
| T3 | C2 | C3 | Unsure Rate | full sample |  | supporting |  |  |  |  | 1.27 |  |  | Table 14, col OR, row H2_C |
| T3 | T1 | C3 | Unsure Rate | full sample |  | main | ✓ |  |  |  | 0.04 | 0.42 | 0.921 | Table 14, col 𝛽, row H2_S |
| T3 | T1 | C3 | Unsure Rate | full sample |  | supporting |  |  |  |  | 1.04 |  |  | Table 14, col OR, row H2_S |
| T3 | C | C3 | Unsure Rate | full sample |  | main | ✓ |  |  |  | 0.40 | 0.36 | 0.264 | Table 14, col 𝛽, row H3 |
| T3 | C | C3 | Unsure Rate | full sample |  | supporting |  |  |  |  | 1.49 |  |  | Table 14, col OR, row H3 |
| T3 | C2 |  | AI Over-ascription | full sample |  | reference | ✓ |  | -0.88 |  |  |  |  | Table 15, col 𝛽, row H2_S |
| T3 | T1 | C2 | AI Over-ascription | full sample |  | main | ✓ |  |  |  | 0.07 | 0.39 | 0.863 | Table 15, col 𝛽, row H2_S |
| T3 | T1 | C2 | AI Over-ascription | full sample |  | supporting |  |  |  |  | 1.07 |  |  | Table 15, col OR, row H2_S |
| T3 | C | C2 | AI Over-ascription | full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 | 0.621 | Table 15, col 𝛽, row H3 |
| T3 | C | C2 | AI Over-ascription | full sample |  | supporting |  |  |  |  | 1.17 |  |  | Table 15, col OR, row H3 |
| T4 | C6 |  | Clout | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 42, col Est., row Clout |
| T4 | T5 | C6 | Clout | full sample |  | main | ✓ |  |  |  | -1.464 | 0.078 | < .001 | Table 42, col Est., row Clout |
| T4 | C6 |  | Tone | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 42, col Est., row Tone |
| T4 | T5 | C6 | Tone | full sample |  | main | ✓ |  |  |  | -1.730 | 0.066 | < .001 | Table 42, col Est., row Tone |
| T4 | C6 |  | Positive emotion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 42, col Est., row emo_pos |
| T4 | T5 | C6 | Positive emotion | full sample |  | main | ✓ |  |  |  | -1.607 | 0.079 | < .001 | Table 42, col Est., row emo_pos |
| T4 | C6 |  | Negative emotion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 42, col Est., row emo_neg |
| T4 | T5 | C6 | Negative emotion | full sample |  | main | ✓ |  |  |  | 0.670 | 0.094 | < .001 | Table 42, col Est., row emo_neg |
| T4 | C6 |  | Prosocial | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 42, col Est., row prosocial |
| T4 | T5 | C6 | Prosocial | full sample |  | main | ✓ |  |  |  | -1.111 | 0.097 | < .001 | Table 42, col Est., row prosocial |
| T4 | C6 |  | Politeness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 42, col Est., row polite |
| T4 | T5 | C6 | Politeness | full sample |  | main | ✓ |  |  |  | -1.045 | 0.092 | < .001 | Table 42, col Est., row polite |
| T4 | C6 |  | Conflict | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 42, col Est., row conflict |
| T4 | T5 | C6 | Conflict | full sample |  | main | ✓ |  |  |  | 0.516 | 0.104 | < .001 | Table 42, col Est., row conflict |
| T4 | C6 |  | Moralising | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 42, col Est., row moral |
| T4 | T5 | C6 | Moralising | full sample |  | main | ✓ |  |  |  | 0.768 | 0.094 | < .001 | Table 42, col Est., row moral |
| T4 | C6 |  | Communication | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 42, col Est., row comm |
| T4 | T5 | C6 | Communication | full sample |  | main | ✓ |  |  |  | -0.603 | 0.093 | < .001 | Table 42, col Est., row comm |
| T4 | C6 |  | Psychological safety | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 43, col Est., row 𝑃𝑔 |
| T4 | T5 | C6 | Psychological safety | full sample |  | main | ✓ |  |  |  | -0.559 | 0.155 | < .001 | Table 43, col Est., row 𝑃𝑔 |
| T4 | T5 | C6 | Psychological safety | full sample |  | supporting |  |  |  |  | -0.559 | 0.156 | < .001 | Table 40, col Estimate, row Direct (𝑐′) |
| T4 | C6 |  | Group discussion quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 44, col Est., row 𝑃𝑔 |
| T4 | T5 | C6 | Group discussion quality | full sample |  | main | ✓ |  |  |  | -0.886 | 0.149 | < .001 | Table 44, col Est., row 𝑃𝑔 |
| T4 | T5 | C6 | Group discussion quality | full sample |  | supporting |  |  |  |  | -0.886 | 0.149 | < .001 | Table 41, col Estimate, row Direct (𝑐′) |

### Checks: 36 failing, 466 warnings

- **fail** `tasks[0].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[0].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[0].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[0].arms[4].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[0].arms[5].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[1].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[1].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[1].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[1].arms[4].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[1].arms[5].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[2].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[2].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[2].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[2].arms[4].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[2].arms[5].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[3].task_label` quote_not_found: quote not found in the PDF text (p. 1): "global analyses across the three collaborative tasks"
- **fail** `tasks[3].knowledge_education` quote_not_found: quote not found in the PDF text (p. 1): "global analyses across the three collaborative tasks"
- **fail** `tasks[3].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 1): "global analyses across the three collaborative tasks"
- **fail** `tasks[3].interdependence` quote_not_found: quote not found in the PDF text (p. 1): "global analyses across the three collaborative tasks"
- **fail** `tasks[3].resources_context` quote_not_found: quote not found in the PDF text (p. 1): "global analyses across the three collaborative tasks"
- **fail** `tasks[3].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[3].arms[4].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "AI teammates... a conversational AI... positioned as an active participant in group activity"
- **fail** `tasks[2].results[12].stats:mean` number_not_in_quote: mean = 0.121 does not appear in its quote
- **fail** `tasks[2].results[35].stats:mean` number_not_in_quote: mean = -0.21 does not appear in its quote
- **fail** `tasks[2].results[44].stats:mean` number_not_in_quote: mean = 0.85 does not appear in its quote
- **fail** `tasks[3].arms[1].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[3].arms[2].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `estimates[est_O1_T1_H2S_H2C_SL]` duplicate_source_cell: 2 estimates cite the same cell (Table 36, row 4, column 3): est_O1_T1_H2S_H2C_SL, est_O1_T1_H2S_H2C_SH
- **fail** `estimates[est_O1_T2_H2S_H2C_SL]` duplicate_source_cell: 2 estimates cite the same cell (Table 36, row 2, column 3): est_O1_T2_H2S_H2C_SL, est_O1_T2_H2S_H2C_SH
- **fail** `estimates[est_O1_T3_H2S_H2C_SL]` duplicate_source_cell: 2 estimates cite the same cell (Table 36, row 0, column 3): est_O1_T3_H2S_H2C_SL, est_O1_T3_H2S_H2C_SH
- **fail** `estimates[est_O2_T1_H2S_H2C_SL]` duplicate_source_cell: 2 estimates cite the same cell (Table 35, row 4, column 3): est_O2_T1_H2S_H2C_SL, est_O2_T1_H2S_H2C_SH
- **fail** `estimates[est_O2_T2_H2S_H2C_SL]` duplicate_source_cell: 2 estimates cite the same cell (Table 35, row 2, column 3): est_O2_T2_H2S_H2C_SL, est_O2_T2_H2S_H2C_SH
- **fail** `estimates[est_O2_T3_H2S_H2C_SL]` duplicate_source_cell: 2 estimates cite the same cell (Table 35, row 0, column 3): est_O2_T3_H2S_H2C_SL, est_O2_T3_H2S_H2C_SH
- **fail** `estimates[est_O3_T1_H2S_H2C_SL]` duplicate_source_cell: 2 estimates cite the same cell (Table 37, row 4, column 3): est_O3_T1_H2S_H2C_SL, est_O3_T1_H2S_H2C_SH
- **fail** `estimates[est_O3_T2_H2S_H2C_SL]` duplicate_source_cell: 2 estimates cite the same cell (Table 37, row 2, column 3): est_O3_T2_H2S_H2C_SL, est_O3_T2_H2S_H2C_SH
- **fail** `estimates[est_O3_T3_H2S_H2C_SL]` duplicate_source_cell: 2 estimates cite the same cell (Table 37, row 0, column 3): est_O3_T3_H2S_H2C_SL, est_O3_T3_H2S_H2C_SH
- **warn** `tasks[3].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 425 is on the cited page but not in the quote
- **warn** `tasks[3].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 425 is on the cited page but not in the quote
- **warn** `tasks[3].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 425 is on the cited page but not in the quote
- **warn** `tasks[3].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 425 is on the cited page but not in the quote
- **warn** `tasks[3].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 425 is on the cited page but not in the quote
- **warn** `tasks[3].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 425 is on the cited page but not in the quote
- **warn** `tasks[3].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 425 is on the cited page but not in the quote
- **warn** `tasks[3].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 425 is on the cited page but not in the quote
- **warn** `tasks[3].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 425 is on the cited page but not in the quote
- **warn** `estimates[O1_T1_H2C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 21', 'panel': None, 'column': 'Est.', 'row': 'H2_C', 'page': 44}
- **warn** `estimates[O1_T1_H2S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 21', 'panel': None, 'column': 'Est.', 'row': 'H2_S', 'page': 44}
- **warn** `estimates[O1_T1_H1C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 21', 'panel': None, 'column': 'Est.', 'row': 'H1_C', 'page': 44}
- **warn** `estimates[O1_T1_H1S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 21', 'panel': None, 'column': 'Est.', 'row': 'H1_S', 'page': 44}
- **warn** `estimates[O1_T1_H1M_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 21', 'panel': None, 'column': 'Est.', 'row': 'H1_M', 'page': 44}
- **warn** `estimates[O1_T2_H2C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 21', 'panel': None, 'column': 'Est.', 'row': 'H2_C', 'page': 44}
- **warn** `estimates[O1_T2_H2S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 21', 'panel': None, 'column': 'Est.', 'row': 'H2_S', 'page': 44}
- **warn** `estimates[O1_T2_H1C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 21', 'panel': None, 'column': 'Est.', 'row': 'H1_C', 'page': 44}
- **warn** `estimates[O1_T2_H1S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 21', 'panel': None, 'column': 'Est.', 'row': 'H1_S', 'page': 44}
- **warn** `estimates[O1_T2_H1M_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 21', 'panel': None, 'column': 'Est.', 'row': 'H1_M', 'page': 44}
- **warn** `estimates[O1_T3_H2C_H3_CR2]` number_not_in_source_row: mean_ref = 0.187 is not in the cited row “H2_C” nor its SE row
- **warn** `estimates[O1_T3_H2S_H3_CR2]` number_not_in_source_row: mean_ref = 0.187 is not in the cited row “H2_S” nor its SE row
- **warn** `estimates[O1_T3_H1C_H3_CR2]` number_not_in_source_row: mean_ref = 0.187 is not in the cited row “H1_C” nor its SE row
- **warn** `estimates[O1_T3_H1S_H3_CR2]` number_not_in_source_row: mean_ref = 0.187 is not in the cited row “H1_S” nor its SE row
- **warn** `estimates[O1_T3_H1M_H3_CR2]` number_not_in_source_row: mean_ref = 0.187 is not in the cited row “H1_M” nor its SE row
- **warn** `estimates[O2_T1_H2C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 17', 'panel': None, 'column': 'Est.', 'row': 'H2_C', 'page': 40}
- **warn** `estimates[O2_T1_H2S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 17', 'panel': None, 'column': 'Est.', 'row': 'H2_S', 'page': 40}
- **warn** `estimates[O2_T1_H1C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 17', 'panel': None, 'column': 'Est.', 'row': 'H1_C', 'page': 40}
- **warn** `estimates[O2_T1_H1S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 17', 'panel': None, 'column': 'Est.', 'row': 'H1_S', 'page': 40}
- **warn** `estimates[O2_T1_H1M_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 17', 'panel': None, 'column': 'Est.', 'row': 'H1_M', 'page': 40}
- **warn** `estimates[O2_T2_H2C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 17', 'panel': None, 'column': 'Est.', 'row': 'H2_C', 'page': 40}
- **warn** `estimates[O2_T2_H2S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 17', 'panel': None, 'column': 'Est.', 'row': 'H2_S', 'page': 40}
- **warn** `estimates[O2_T2_H1C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 17', 'panel': None, 'column': 'Est.', 'row': 'H1_C', 'page': 40}
- **warn** `estimates[O2_T2_H1S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 17', 'panel': None, 'column': 'Est.', 'row': 'H1_S', 'page': 40}
- **warn** `estimates[O2_T2_H1M_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 17', 'panel': None, 'column': 'Est.', 'row': 'H1_M', 'page': 40}
- **warn** `estimates[O2_T3_H2C_H3_CR2]` number_not_in_source_row: mean_ref = 0.112 is not in the cited row “H2_C” nor its SE row
- **warn** `estimates[O2_T3_H2S_H3_CR2]` number_not_in_source_row: mean_ref = 0.112 is not in the cited row “H2_S” nor its SE row
- **warn** `estimates[O2_T3_H1C_H3_CR2]` number_not_in_source_row: mean_ref = 0.112 is not in the cited row “H1_C” nor its SE row
- **warn** `estimates[O2_T3_H1S_H3_CR2]` number_not_in_source_row: mean_ref = 0.112 is not in the cited row “H1_S” nor its SE row
- **warn** `estimates[O2_T3_H1M_H3_CR2]` number_not_in_source_row: mean_ref = 0.112 is not in the cited row “H1_M” nor its SE row
- **warn** `estimates[O3_T1_H2C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 25', 'panel': None, 'column': 'Est.', 'row': 'H2_C', 'page': 48}
- **warn** `estimates[O3_T1_H2S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 25', 'panel': None, 'column': 'Est.', 'row': 'H2_S', 'page': 48}
- **warn** `estimates[O3_T1_H1C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 25', 'panel': None, 'column': 'Est.', 'row': 'H1_C', 'page': 48}
- **warn** `estimates[O3_T1_H1S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 25', 'panel': None, 'column': 'Est.', 'row': 'H1_S', 'page': 48}
- **warn** `estimates[O3_T1_H1M_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 25', 'panel': None, 'column': 'Est.', 'row': 'H1_M', 'page': 48}
- **warn** `estimates[O3_T2_H2C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 25', 'panel': None, 'column': 'Est.', 'row': 'H2_C', 'page': 48}
- **warn** `estimates[O3_T2_H2S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 25', 'panel': None, 'column': 'Est.', 'row': 'H2_S', 'page': 48}
- **warn** `estimates[O3_T2_H1C_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 25', 'panel': None, 'column': 'Est.', 'row': 'H1_C', 'page': 48}
- **warn** `estimates[O3_T2_H1S_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 25', 'panel': None, 'column': 'Est.', 'row': 'H1_S', 'page': 48}
- **warn** `estimates[O3_T2_H1M_H3_EMM]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 25', 'panel': None, 'column': 'Est.', 'row': 'H1_M', 'page': 48}
- **warn** `estimates[est_O3_T3_H2C_H3_CR2]` number_not_in_source_row: ci_low = -1.257 is not in the cited row “H2_C” nor its SE row
- **warn** `estimates[est_O3_T3_H2C_H3_CR2]` number_not_in_source_row: ci_high = -0.454 is not in the cited row “H2_C” nor its SE row
- **warn** `estimates[est_O3_T3_H2C_H3_CR2]` number_not_in_source_row: mean_ref = 0.121 is not in the cited row “H2_C” nor its SE row
- **warn** `estimates[est_O3_T3_H2C_H3_OLS]` number_not_in_source_row: mean_ref = 0.121 is not in the cited row “H2_C” nor its SE row
- **warn** `estimates[est_O3_T3_H2S_H3_CR2]` number_not_in_source_row: ci_low = 0.259 is not in the cited row “H2_S” nor its SE row
- **warn** `estimates[est_O3_T3_H2S_H3_CR2]` number_not_in_source_row: ci_high = 0.922 is not in the cited row “H2_S” nor its SE row
- **warn** `estimates[est_O3_T3_H2S_H3_CR2]` number_not_in_source_row: mean_ref = 0.121 is not in the cited row “H2_S” nor its SE row
- **warn** `estimates[est_O3_T3_H2S_H3_OLS]` number_not_in_source_row: mean_ref = 0.121 is not in the cited row “H2_S” nor its SE row
- **warn** `estimates[est_O3_T3_H1C_H3_CR2]` number_not_in_source_row: mean_ref = 0.121 is not in the cited row “H1_C” nor its SE row
- **warn** `estimates[est_O3_T3_H1C_H3_OLS]` number_not_in_source_row: mean_ref = 0.121 is not in the cited row “H1_C” nor its SE row
- **warn** `estimates[est_O3_T3_H1S_H3_CR2]` number_not_in_source_row: mean_ref = 0.121 is not in the cited row “H1_S” nor its SE row
- …
