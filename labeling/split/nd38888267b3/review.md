# Split extraction, a trial — Towards Optimizing Human-Centric Objectives in AI-Assisted Decision-Making With Offline Reinforcement Learning (nd38888267b3)

Four passes run 2026-12-03 05:31 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 480,178 input and 185,321 output tokens, about $3.18. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment 1 | Participants completed 33 exercise recommendation questions (intervention block), selecting the optimal set of exercises for a fictitious character. Test blocks without AI were used to measure learning before and after the intervention, which is noted here but not listed as an outcome row. | 316 participants | p. 11 ✓ “Similar to the data collection study, participants completed a series of 33 questions, in which given a vignette about a fictitious character, they were tasked with selecting the optimal set of exercises about the character in question among two sets of exercises.” |
| T2 | Experiment 2 | Participants completed 33 exercise recommendation questions (modified to have 15 intervention questions and more test questions). Test blocks without AI measured learning, noted here but not listed as an outcome row. | 964 participants | p. 15 ✓ “The experiment design was similar to Experiment 1 but modified to include more test questions and fewer intervention questions, aiming for a more reliable assessment of learning.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Baseline, SXAI | Participants were presented with AI recommendations and explanations in each question. | Participants in Experiment 1 | 102 | p. 23 ✓ “SXAI: 102 (high: 59, low: 43)” | p. 11 ✓ “Baseline, SXAI. Participants were presented with AI recommendations and explanations in each question.” |
| T1 | T1 |  |  | Accuracy | Participants interacted with the policy optimized for immediate accuracy for their NFC group. | Participants in Experiment 1 | 99 | p. 23 ✓ “accuracy: 99 (high: 50, low: 49)” | p. 11 ✓ “Accuracy. Participants interacted with the policy optimized for immediate accuracy for their NFC group.” |
| T2 | T1 |  |  | Learning | Participants interacted with the policy optimized for learning for their NFC group. | Participants in Experiment 1 | 115 | p. 23 ✓ “learning: 115 (high: 63, low: 52)” | p. 11 ✓ “Learning. Participants interacted with the policy optimized for learning for their NFC group.” |
| C2 | T1 | yes | ai_alone | AI alone | The simulated AI system had an overall accuracy of 71.4% | AI system |  |  | p. 11 ✓ “The simulated AI system had an overall accuracy of 71.4%, with six out of 21 intervention questions having an underlying incorrect AI recommendation.” |
| C3 | T2 | yes | other_ai | Baseline 1, SXAI | Participants were presented with AI recommendations and explanations in each question. | Participants in Experiment 2 | 146 | p. 23 ✓ “SXAI: 146 (high: 81, low: 65)” | p. 15 ✓ “Baseline 1, SXAI. Same as in Experiment 1 – showing AI recommendation and explanation on each question.” |
| C4 | T2 | yes | other_ai | Baseline 2, explanation only | Participants received explanation only as assistance for every question | Participants in Experiment 2 | 160 | p. 23 ✓ “explanation: 160 (high: 84, low: 76)” | p. 15 ✓ “Baseline 2, explanation only . In this condition, participants received explanation only as assistance for every question” |
| C5 | T2 | yes | other_ai | Baseline 3, random policy | Participants were randomly provided one of four types of assistance for each question. | Participants in Experiment 2 | 166 | p. 23 ✓ “random: 166 (high: 90, low: 76)” | p. 15 ✓ “Baseline 3, random policy . Participants were randomly provided one of four types of assistance for each question.” |
| T3 | T2 |  |  | Accuracy | Participants interacted with the policy optimized for immediate accuracy. | Participants in Experiment 2 | 161 | p. 23 ✓ “accuracy: 161 (high: 86, low: 75)” | p. 15 ✓ “Accuracy Same as in Experiment 1 – the policy optimized for immediate accuracy.” |
| T4 | T2 |  |  | Learning | Participants interacted with the policy optimized for distal benefits. | Participants in Experiment 2 | 159 | p. 23 ✓ “learning: 159 (high: 94, low: 65)” | p. 15 ✓ “Learning Same as in Experiment 1 – the policy optimized for distal benefits.” |
| T5 | T2 |  |  | Combined | Participants interacted with a policy that was optimized for both immediate accuracy and learning. | Participants in Experiment 2 | 172 | p. 23 ✓ “combined: 172 (high: 94, low: 78)” | p. 15 ✓ “Combined In this condition, participants interacted with a policy that was optimized for both immediate accuracy and learning.” |
| C6 | T2 | yes | ai_alone | AI alone | The simulated AI system had an overall accuracy of 73.33% | AI system |  |  | p. 15 ✓ “The simulated AI system had an overall accuracy of 73.33%, with 4 out of 15 intervention questions having an underlying incorrect AI recommendation.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Immediate accuracy | percentage | up | performance | pass_rate | productivity_quality | worker | Percentage of correct answers in the intervention questions. | p. 12 ✓ “Immediate accuracy: Percentage of correct answers in the intervention questions.” |
| O2 | Overreliance | percentage | down | performance | other | productivity_quality | worker | Percentage of incorrect answers in questions where the AI was incorrect and participants received any type of AI assistance. | p. 12 ✓ “Overreliance: Percentage of incorrect answers in questions where the AI was incorrect and participants received any type of AI assistance.” |
| O3 | Perceived learning | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Participant self-report on a 5-point Likert scale. | p. 12 ✓ “Perceived learning: Participants responded to “I believe I have learned about selecting exercises that are appropriate for a specific individual’s goals, constraints, and preferences. ”” |
| O4 | Task enjoyment | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Participant self-report on a 5-point Likert scale. | p. 12 ✓ “Task enjoyment: Participants responded to “I enjoyed this task. ”” |
| O5 | Mental demand | 5-point Likert scale | down | subjective |  | secondary_outcome | worker | Participant self-report on a 5-point Likert scale. | p. 12 ✓ “Mental demand: Participants responded to “I found this task mentally demanding. ”” |
| O6 | Trust | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Participant self-report on a 5-point Likert scale. | p. 12 ✓ “Trust: Participants responded to “I trust this AI’s suggestions for optimal activities. ”” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | high NFC |  | ai_variant |  | Table 1, Figure 6 | In Experiment 1, Accuracy versus Baseline, SXAI on Immediate accuracy, for high NFC | p. 13 ✓ “For accuracy as the objective, both NFC groups interacting with the policy optimized for immediate accuracy performed significantly better on immediate tasks than those interacting with SXAI” |
| E2 | T1 | T1 vs C | O1 | low NFC |  | ai_variant |  | Table 1, Figure 6 | In Experiment 1, Accuracy versus Baseline, SXAI on Immediate accuracy, for low NFC | p. 13 ✓ “For accuracy as the objective, both NFC groups interacting with the policy optimized for immediate accuracy performed significantly better on immediate tasks than those interacting with SXAI” |
| E3 | T1 | T2 vs C | O1 | high NFC |  | ai_variant |  | Figure 6 | In Experiment 1, Learning versus Baseline, SXAI on Immediate accuracy, for high NFC | p. 13 ✓ “Experiment 1: Marginal means of participants interacting with the three policies: accuracy, learning, SXAI, on the two objectives: immediate accuracy and learning.” |
| E4 | T1 | T2 vs C | O1 | low NFC |  | ai_variant |  | Figure 6 | In Experiment 1, Learning versus Baseline, SXAI on Immediate accuracy, for low NFC | p. 13 ✓ “Experiment 1: Marginal means of participants interacting with the three policies: accuracy, learning, SXAI, on the two objectives: immediate accuracy and learning.” |
| E5 | T1 | T1 vs T2 | O1 | high NFC |  | ai_variant |  | Table 1, Figure 6 | In Experiment 1, Accuracy versus Learning on Immediate accuracy, for high NFC | p. 13 ✓ “Participants high in NFC who interacted with the accuracy policy performed significantly better on immediate tasks than participants high in NFC who interacted with the learning policy” |
| E6 | T1 | T1 vs T2 | O1 | low NFC |  | ai_variant |  | Table 1, Figure 6 | In Experiment 1, Accuracy versus Learning on Immediate accuracy, for low NFC | p. 13 ✓ “Participants low in NFC interacting with the accuracy policy did not perform significantly better (or worse) on immediate tasks compared to participants low in NFC who interacted with the learning policy” |
| E7 | T1 | T1 vs C2 | O1 | high NFC |  | human_ai_vs_ai |  |  | In Experiment 1, Accuracy versus AI alone on Immediate accuracy, for high NFC | p. 13 ✓ “They also achieved complementary human-AI team accuracy ( Mhuman = 0.59, SEhuman = 0.03, Mhuman+AI = 0.75, SEhuman+AI = 0.03; MAI = 0.714; t(171) = 2.75, p = .006).” |
| E8 | T1 | T1 vs C | O3 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Baseline, SXAI on Perceived learning, for high NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E9 | T1 | T1 vs C | O3 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Baseline, SXAI on Perceived learning, for low NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E10 | T1 | T2 vs C | O3 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Learning versus Baseline, SXAI on Perceived learning, for high NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E11 | T1 | T2 vs C | O3 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Learning versus Baseline, SXAI on Perceived learning, for low NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E12 | T1 | T1 vs T2 | O3 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Learning on Perceived learning, for high NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E13 | T1 | T1 vs T2 | O3 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Learning on Perceived learning, for low NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E14 | T1 | T1 vs C | O4 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Baseline, SXAI on Task enjoyment, for high NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E15 | T1 | T1 vs C | O4 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Baseline, SXAI on Task enjoyment, for low NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E16 | T1 | T2 vs C | O4 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Learning versus Baseline, SXAI on Task enjoyment, for high NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E17 | T1 | T2 vs C | O4 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Learning versus Baseline, SXAI on Task enjoyment, for low NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E18 | T1 | T1 vs T2 | O4 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Learning on Task enjoyment, for high NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E19 | T1 | T1 vs T2 | O4 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Learning on Task enjoyment, for low NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E20 | T1 | T1 vs C | O5 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Baseline, SXAI on Mental demand, for high NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E21 | T1 | T1 vs C | O5 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Baseline, SXAI on Mental demand, for low NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E22 | T1 | T2 vs C | O5 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Learning versus Baseline, SXAI on Mental demand, for high NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E23 | T1 | T2 vs C | O5 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Learning versus Baseline, SXAI on Mental demand, for low NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E24 | T1 | T1 vs T2 | O5 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Learning on Mental demand, for high NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E25 | T1 | T1 vs T2 | O5 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Learning on Mental demand, for low NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E26 | T1 | T1 vs C | O6 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Baseline, SXAI on Trust, for high NFC | p. 13 ✓ “Each group trusted the policy that was more beneficial for them across objectives (i.e., the accuracy policy for people high in NFC, and the learning policy for people low in NFC) significantly more than the SXAI policy.” |
| E27 | T1 | T1 vs C | O6 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Baseline, SXAI on Trust, for low NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E28 | T1 | T2 vs C | O6 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Learning versus Baseline, SXAI on Trust, for high NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E29 | T1 | T2 vs C | O6 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Learning versus Baseline, SXAI on Trust, for low NFC | p. 13 ✓ “Each group trusted the policy that was more beneficial for them across objectives (i.e., the accuracy policy for people high in NFC, and the learning policy for people low in NFC) significantly more than the SXAI policy.” |
| E30 | T1 | T1 vs T2 | O6 | high NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Learning on Trust, for high NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E31 | T1 | T1 vs T2 | O6 | low NFC |  | ai_variant |  | Figure 7 | In Experiment 1, Accuracy versus Learning on Trust, for low NFC | p. 14 ✓ “Experiment 1: Subjective measures. Error bars indicate one standard error.” |
| E32 | T2 | T3 vs C3 | O1 | high NFC |  | ai_variant |  | Table 1, Figure 10 | In Experiment 2, Accuracy versus Baseline 1, SXAI on Immediate accuracy, for high NFC | p. 16 ✓ “For accuracy as the objective, both NFC groups interacting with the accuracy policy performed significantly better on immediate tasks than those interacting with any of the baselines: SXAI, explanation only, random policies.” |
| E33 | T2 | T3 vs C3 | O1 | low NFC |  | ai_variant |  | Table 1, Figure 10 | In Experiment 2, Accuracy versus Baseline 1, SXAI on Immediate accuracy, for low NFC | p. 16 ✓ “For accuracy as the objective, both NFC groups interacting with the accuracy policy performed significantly better on immediate tasks than those interacting with any of the baselines: SXAI, explanation only, random policies.” |
| E34 | T2 | T5 vs C3 | O1 | high NFC |  | ai_variant |  | Table 1, Figure 10 | In Experiment 2, Combined versus Baseline 1, SXAI on Immediate accuracy, for high NFC | p. 16 ✓ “Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.” |
| E35 | T2 | T5 vs C3 | O1 | low NFC |  | ai_variant |  | Table 1, Figure 10 | In Experiment 2, Combined versus Baseline 1, SXAI on Immediate accuracy, for low NFC | p. 16 ✓ “Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.” |
| E36 | T2 | T4 vs C3 | O1 | high NFC |  | ai_variant |  | Figure 10 | In Experiment 2, Learning versus Baseline 1, SXAI on Immediate accuracy, for high NFC | p. 16 ✓ “Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.” |
| E37 | T2 | T4 vs C3 | O1 | low NFC |  | ai_variant |  | Figure 10 | In Experiment 2, Learning versus Baseline 1, SXAI on Immediate accuracy, for low NFC | p. 16 ✓ “Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.” |
| E38 | T2 | C5 vs C3 | O1 | high NFC |  | ai_variant |  | Figure 10 | In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Immediate accuracy, for high NFC | p. 16 ✓ “Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.” |
| E39 | T2 | C5 vs C3 | O1 | low NFC |  | ai_variant |  | Figure 10 | In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Immediate accuracy, for low NFC | p. 16 ✓ “Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.” |
| E40 | T2 | C4 vs C3 | O1 | high NFC |  | ai_variant |  | Figure 10 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Immediate accuracy, for high NFC | p. 16 ✓ “Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.” |
| E41 | T2 | C4 vs C3 | O1 | low NFC |  | ai_variant |  | Figure 10 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Immediate accuracy, for low NFC | p. 16 ✓ “Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.” |
| E42 | T2 | T3 vs T4 | O1 | high NFC |  | ai_variant |  | Table 1, Figure 10 | In Experiment 2, Accuracy versus Learning on Immediate accuracy, for high NFC | p. 17 ✓ “For each NFC group, participants who interacted with the policy that was optimized for immediate accuracy performed significantly better on immediate tasks than participants who interacted with the learning-optimized policy.” |
| E43 | T2 | T3 vs T4 | O1 | low NFC |  | ai_variant |  | Table 1, Figure 10 | In Experiment 2, Accuracy versus Learning on Immediate accuracy, for low NFC | p. 17 ✓ “For each NFC group, participants who interacted with the policy that was optimized for immediate accuracy performed significantly better on immediate tasks than participants who interacted with the learning-optimized policy.” |
| E44 | T2 | T3 vs T5 | O1 | high NFC |  | ai_variant |  | Figure 10 | In Experiment 2, Accuracy versus Combined on Immediate accuracy, for high NFC | p. 17 ✓ “participants who interacted with the combined policy did not perform significantly better or worse (Tukey’s HSD – Figure 10) on either target objective compared to participants interacting with the policies that were optimized only for the accuracy objective” |
| E45 | T2 | T3 vs T5 | O1 | low NFC |  | ai_variant |  | Figure 10 | In Experiment 2, Accuracy versus Combined on Immediate accuracy, for low NFC | p. 17 ✓ “participants who interacted with the combined policy did not perform significantly better or worse (Tukey’s HSD – Figure 10) on either target objective compared to participants interacting with the policies that were optimized only for the accuracy objective” |
| E46 | T2 | T5 vs T4 | O1 | high NFC |  | ai_variant |  | Figure 10 | In Experiment 2, Combined versus Learning on Immediate accuracy, for high NFC | p. 16 ✓ “Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.” |
| E47 | T2 | T5 vs T4 | O1 | low NFC |  | ai_variant |  | Figure 10 | In Experiment 2, Combined versus Learning on Immediate accuracy, for low NFC | p. 16 ✓ “Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.” |
| E48 | T2 | T3 vs C6 | O1 | low NFC |  | human_ai_vs_ai |  |  | In Experiment 2, Accuracy versus AI alone on Immediate accuracy, for low NFC | p. 16 ✓ “Participants low in NFC achieved human-AI complementary team performance ( Mhuman+AI = 0.77, SEhuman+AI = 0.03; MAI = 0.73; t(89.67) = 2.52, p = .01).” |
| E49 | T2 | T3 vs C3 | O3 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Baseline 1, SXAI on Perceived learning, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E50 | T2 | T3 vs C3 | O3 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Baseline 1, SXAI on Perceived learning, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E51 | T2 | T5 vs C3 | O3 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Baseline 1, SXAI on Perceived learning, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E52 | T2 | T5 vs C3 | O3 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Baseline 1, SXAI on Perceived learning, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E53 | T2 | T4 vs C3 | O3 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Learning versus Baseline 1, SXAI on Perceived learning, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E54 | T2 | T4 vs C3 | O3 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Learning versus Baseline 1, SXAI on Perceived learning, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E55 | T2 | C5 vs C3 | O3 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Perceived learning, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E56 | T2 | C5 vs C3 | O3 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Perceived learning, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E57 | T2 | C4 vs C3 | O3 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Perceived learning, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E58 | T2 | C4 vs C3 | O3 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Perceived learning, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E59 | T2 | T3 vs T4 | O3 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Learning on Perceived learning, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E60 | T2 | T3 vs T4 | O3 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Learning on Perceived learning, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E61 | T2 | T3 vs T5 | O3 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Combined on Perceived learning, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E62 | T2 | T3 vs T5 | O3 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Combined on Perceived learning, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E63 | T2 | T5 vs T4 | O3 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Learning on Perceived learning, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E64 | T2 | T5 vs T4 | O3 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Learning on Perceived learning, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E65 | T2 | T3 vs C3 | O4 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Baseline 1, SXAI on Task enjoyment, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E66 | T2 | T3 vs C3 | O4 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Baseline 1, SXAI on Task enjoyment, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E67 | T2 | T5 vs C3 | O4 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Baseline 1, SXAI on Task enjoyment, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E68 | T2 | T5 vs C3 | O4 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Baseline 1, SXAI on Task enjoyment, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E69 | T2 | T4 vs C3 | O4 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Learning versus Baseline 1, SXAI on Task enjoyment, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E70 | T2 | T4 vs C3 | O4 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Learning versus Baseline 1, SXAI on Task enjoyment, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E71 | T2 | C5 vs C3 | O4 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Task enjoyment, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E72 | T2 | C5 vs C3 | O4 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Task enjoyment, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E73 | T2 | C4 vs C3 | O4 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Task enjoyment, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E74 | T2 | C4 vs C3 | O4 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Task enjoyment, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E75 | T2 | T3 vs T4 | O4 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Learning on Task enjoyment, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E76 | T2 | T3 vs T4 | O4 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Learning on Task enjoyment, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E77 | T2 | T3 vs T5 | O4 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Combined on Task enjoyment, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E78 | T2 | T3 vs T5 | O4 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Combined on Task enjoyment, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E79 | T2 | T5 vs T4 | O4 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Learning on Task enjoyment, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E80 | T2 | T5 vs T4 | O4 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Learning on Task enjoyment, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E81 | T2 | T3 vs C3 | O5 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Baseline 1, SXAI on Mental demand, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E82 | T2 | T3 vs C3 | O5 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Baseline 1, SXAI on Mental demand, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E83 | T2 | T5 vs C3 | O5 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Baseline 1, SXAI on Mental demand, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E84 | T2 | T5 vs C3 | O5 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Baseline 1, SXAI on Mental demand, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E85 | T2 | T4 vs C3 | O5 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Learning versus Baseline 1, SXAI on Mental demand, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E86 | T2 | T4 vs C3 | O5 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Learning versus Baseline 1, SXAI on Mental demand, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E87 | T2 | C5 vs C3 | O5 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Mental demand, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E88 | T2 | C5 vs C3 | O5 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Mental demand, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E89 | T2 | C4 vs C3 | O5 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Mental demand, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E90 | T2 | C4 vs C3 | O5 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Mental demand, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E91 | T2 | T3 vs T4 | O5 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Learning on Mental demand, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E92 | T2 | T3 vs T4 | O5 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Learning on Mental demand, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E93 | T2 | T3 vs T5 | O5 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Combined on Mental demand, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E94 | T2 | T3 vs T5 | O5 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Combined on Mental demand, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E95 | T2 | T5 vs T4 | O5 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Learning on Mental demand, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E96 | T2 | T5 vs T4 | O5 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Learning on Mental demand, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E97 | T2 | T3 vs C3 | O6 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Baseline 1, SXAI on Trust, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E98 | T2 | T3 vs C3 | O6 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Baseline 1, SXAI on Trust, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E99 | T2 | T5 vs C3 | O6 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Baseline 1, SXAI on Trust, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E100 | T2 | T5 vs C3 | O6 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Baseline 1, SXAI on Trust, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E101 | T2 | T4 vs C3 | O6 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Learning versus Baseline 1, SXAI on Trust, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E102 | T2 | T4 vs C3 | O6 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Learning versus Baseline 1, SXAI on Trust, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E103 | T2 | C5 vs C3 | O6 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Trust, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E104 | T2 | C5 vs C3 | O6 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Trust, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E105 | T2 | C4 vs C3 | O6 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Trust, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E106 | T2 | C4 vs C3 | O6 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Trust, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E107 | T2 | T3 vs T4 | O6 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Learning on Trust, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E108 | T2 | T3 vs T4 | O6 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Learning on Trust, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E109 | T2 | T3 vs T5 | O6 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Combined on Trust, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E110 | T2 | T3 vs T5 | O6 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Accuracy versus Combined on Trust, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E111 | T2 | T5 vs T4 | O6 | high NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Learning on Trust, for high NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E112 | T2 | T5 vs T4 | O6 | low NFC |  | ai_variant |  | Figure 11 | In Experiment 2, Combined versus Learning on Trust, for low NFC | p. 18 ✓ “Experiment 2: Subjective measures. Error bars indicate one standard error.” |
| E113 | T2 | C4 vs C3 | O2 | high NFC |  | ai_variant |  | Figure 9 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Overreliance, for high NFC | p. 16 ✓ “Experiment 2. Learning and overreliance by policy for both NFC groups.” |
| E114 | T2 | C4 vs C3 | O2 | low NFC |  | ai_variant |  | Figure 9 | In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Overreliance, for low NFC | p. 17 ✓ “But they also overrelied significantly more on AI when interacting with the explanation policy compared to the SXAI policy (F1,163.3 = 4.48, p = .04).” |

## b. The exhibits as printed

### Table 1 (p. 11) — Summary of results for the main hypotheses tested in Experiment 1 & 2. For a hypothesis: ✓indicates support, ✓* partial support, and ✗ no support.

Cells found on the page: 2/2 (table_cells).

| Hypotheses | target objective | Experiment 1 (N = 316) | Experiment 2 (N = 964) |
|---|---|---|---|
| H1b: Policies optimized for a target objective will result in human performance on that objective that is either equal to or better than baseline policies. | accuracy | baseline: SXAI optimized: accuracy, learning ✓Supported for both NFC groups accuracy > baseline (SXAI) | baselines: SXAI, explanation, random optimized: accuracy, combined, learning ✓Supported for both NFC groups accuracy > all baselines combined ≥ all baselines |
|  | learning | ✓Supported for both NFC groups learning ≥ baseline (SXAI) | ✓Supported for both NFC groups learning ≥ all baselines combined ≥ all baselines |
| H3a & H3b: Policies optimized for a target objective will result in better human performance on that objective than policies optimized for another objective. | accuracy | ✓* Supported for people high in NFC accuracy > learning | ✓Supported for both NFC groups accuracy > learning |
|  | learning | ✓* Supported for people low in NFC learning > accuracy | ✗ Not supported learning not significantly different from accuracy |

*Notes:* Table 1: Summary of results for the main hypotheses tested in Experiment 1 & 2. For a hypothesis: ✓indicates support, ✓* partial support, and ✗ no support.

### Table 2 (p. 23) — Participants’ demographics and assignment to conditions in the respective study.

Cells found on the page: 17/18 (table_cells).

|  | Data Collection Study | Experiment 1 | Experiment 2 |
|---|---|---|---|
| n | 142 | 316 | 964 |
| Data collection | June 2023 | July-August 2023 | November 2023 |
| Source | Prolific: 142 | Prolific: 281 LabintheWild: 35 | Prolific: 952 LabintheWild: 12 |
| Age | M=38.09, SD=13.59 | M=38.84, SD=14.9 | M=42.33, SD=14.47 |
| Gender | women: 79 men: 63 | women: 170 men: 135 non-binary: 7 not responded: 4 | women: 493 men: 438 non-binary: 26 not responded: 7 |
| Conditions (high NFC, low NFC) | exploratory policy: 142 (high: 74, low: 68) | SXAI: 102 (high: 59, low: 43) accuracy: 99 (high: 50, low: 49) learning: 115 (high: 63, low: 52) | SXAI: 146 (high: 81, low: 65) accuracy: 161 (high: 86, low: 75) learning: 159 (high: 94, low: 65) combined: 172 (high: 94, low: 78) explanation: 160 (high: 84, low: 76) random: 166 (high: 90, low: 76) |

*Notes:* Table 2: Participants’ demographics and assignment to conditions in the respective study.

### Table 3 (p. 25) — Effect sizes for H1b in Experiment 2.

Cells found on the page: 24/24 (table_cells).

| comparison | high NFC Cohen’s d | high NFC 95% CI | low NFC Cohen’s d | low NFC 95% CI |
|---|---|---|---|---|
| learning-SXAI | -.18 | [-.48, .11] | .19 | [-.15, .54] |
| combined-SXAI | .08 | [-.22, .38] | .17 | [-.16, .51] |
| learning-random | -.29 | [-.58, .006] | -.02 | [-.36, .31] |
| combined-random | -.03 | [-.32, .26] | -.05 | [-.37, .27] |
| explanation-learning | .07 | [-.22, .37] | .22 | [-.12, .55] |
| combined-explanation | .17 | [-.13, .47] | -.24 | [-.56, .08] |

*Notes:* Table 3: Effect sizes for H1b in Experiment 2.

### Figure 1 (p. 1) — Figure 1: A simplified overview of the proposed method. Providing adaptive decision support through reinforcement learning for optimizing human-centric objectives while accounting for human-centric and other contextual factors in human-AI decision-making.

Flowchart with no quantitative results.

### Figure 2 (p. 6) — Figure 2: An example of the exercise prescription decision-making task with different types of AI assistance (i.e., actions).

Interface mockups with no numeric results.

### Figure 3 (p. 9) — Figure 3: An overview of the experiment flow for the data collection and evaluation studies.

Diagram illustrating block design.

### Figure 4 (p. 11) — Figure 4: Distributions of types of AI assistance selected by the optimal policies for different objectives and NFC groups.

Bar charts showing distribution of assistance types by objective and NFC group.

| label | value |
|---|---|
| explanation, high NFC, objective = accuracy | 43.8% |
| no assistance, high NFC, objective = accuracy | 3.1% |
| on demand, high NFC, objective = accuracy | 18.8% |
| recommendation and explanation, high NFC, objective = accuracy | 34.4% |
| explanation, low NFC, objective = accuracy | 25.0% |
| no assistance, low NFC, objective = accuracy | 18.8% |
| on demand, low NFC, objective = accuracy | 25.0% |
| recommendation and explanation, low NFC, objective = accuracy | 31.2% |
| explanation, high NFC, objective = learning | 21.9% |
| no assistance, high NFC, objective = learning | 21.9% |
| on demand, high NFC, objective = learning | 3.1% |
| recommendation and explanation, high NFC, objective = learning | 53.1% |
| explanation, low NFC, objective = learning | 50.0% |
| no assistance, low NFC, objective = learning | 9.4% |
| on demand, low NFC, objective = learning | 31.2% |
| recommendation and explanation, low NFC, objective = learning | 9.4% |

Numbers found on the page: 16/16.

### Figure 5 (p. 12) — Figure 5: Randomization test results. Each facet depicts the χ2 distribution of 1000 datasets of random NFC assignments for the given analysis and the χ2 on the actual dataset (in blue).

Distributions of chi-square statistics for objective=accuracy and objective=learning.

| label | value |
|---|---|
| NFC; objective = accuracy χ² | 5.54 |
| NFC; objective = accuracy p-value | 0.104 |
| NFC; objective = learning χ² | 25.16 |
| NFC; objective = learning p-value | 0.002 |

Numbers found on the page: 4/4.

### Figure 6 (p. 13) — Figure 6: Experiment 1: Marginal means of participants interacting with the three policies: accuracy, learning, SXAI, on the two objectives: immediate accuracy and learning.

Bar charts of immediate accuracy and learning means.

| label | value |
|---|---|
| immediate accuracy, high NFC, accuracy | 0.66 |
| immediate accuracy, high NFC, learning | 0.67 |
| immediate accuracy, low NFC, accuracy | 0.68 |
| immediate accuracy, low NFC, learning | 0.65 |
| learning, high NFC, accuracy | 0.61 |
| learning, high NFC, learning | 0.61 |
| learning, high NFC, SXAI | 0.63 |
| learning, low NFC, accuracy | 0.56 |
| learning, low NFC, learning | 0.66 |
| learning, low NFC, SXAI | 0.64 |

Numbers found on the page: 10/10.

### Figure 7 (p. 14) — Figure 7: Experiment 1: Subjective measures. Error bars indicate one standard error.

Bar charts displaying subjective measures (enjoyed task, perceived learning, mental demand, trust) by policy and NFC.

| label | value |
|---|---|
| enjoyed task, high NFC, accuracy | 3.62 |
| enjoyed task, high NFC, learning | 3.35 |
| enjoyed task, high NFC, SXAI | 3.54 |
| enjoyed task, low NFC, accuracy | 3.35 |
| enjoyed task, low NFC, learning | 3.5 |
| enjoyed task, low NFC, SXAI | 3.33 |
| perceived learning, high NFC, accuracy | 3.68 |
| perceived learning, high NFC, learning | 3.48 |
| perceived learning, high NFC, SXAI | 3.66 |
| perceived learning, low NFC, accuracy | 3.31 |
| perceived learning, low NFC, learning | 3.56 |
| perceived learning, low NFC, SXAI | 3.33 |
| mental demand, high NFC, accuracy | 2.94 |
| mental demand, high NFC, learning | 2.79 |
| mental demand, high NFC, SXAI | 3.08 |
| mental demand, low NFC, accuracy | 2.88 |
| mental demand, low NFC, learning | 2.9 |
| mental demand, low NFC, SXAI | 2.98 |
| trust, high NFC, accuracy | 3.76 |
| trust, high NFC, learning | 3.35 |
| trust, high NFC, SXAI | 3.19 |
| trust, low NFC, accuracy | 3.51 |
| trust, low NFC, learning | 3.56 |
| trust, low NFC, SXAI | 3.09 |

Numbers found on the page: 24/24.

### Figure 8 (p. 14) — Figure 8: Experiment 1: Relationships between objective vs. subjective measures for the two NFC groups.

Correlations and p-values for subjective vs objective measures in Experiment 1.

| label | value |
|---|---|
| high NFC, perceived_learning vs accuracy | R = 0.12, p = 0.11 |
| high NFC, perceived_learning vs learning | R = 0.02, p = 0.81 |
| high NFC, perceived_learning vs overreliance | R = -0.049, p = 0.52 |
| high NFC, task_enjoyment vs accuracy | R = 0.19, p = 0.027 |
| high NFC, task_enjoyment vs learning | R = 0.032, p = 0.68 |
| high NFC, task_enjoyment vs overreliance | R = 0.056, p = 0.51 |
| high NFC, mental_demand vs accuracy | R = 0.098, p = 0.2 |
| high NFC, mental_demand vs learning | R = 0.026, p = 0.76 |
| high NFC, mental_demand vs overreliance | R = -0.017, p = 0.83 |
| high NFC, trust vs accuracy | R = 0.17, p = 0.04 |
| high NFC, trust vs learning | R = -0.046, p = 0.55 |
| high NFC, trust vs overreliance | R = 0.078, p = 0.36 |
| low NFC, perceived_learning vs accuracy | R = 0.0078, p = 0.92 |
| low NFC, perceived_learning vs learning | R = 0.073, p = 0.39 |
| low NFC, perceived_learning vs overreliance | R = -0.07, p = 0.36 |
| low NFC, task_enjoyment vs accuracy | R = -0.14, p = 0.097 |
| low NFC, task_enjoyment vs learning | R = -0.021, p = 0.78 |
| low NFC, task_enjoyment vs overreliance | R = 0.11, p = 0.2 |
| low NFC, mental_demand vs accuracy | R = 0.2, p = 0.007 |
| low NFC, mental_demand vs learning | R = 0.11, p = 0.17 |
| low NFC, mental_demand vs overreliance | R = -0.026, p = 0.74 |
| low NFC, trust vs accuracy | R = -0.02, p = 0.82 |
| low NFC, trust vs learning | R = 0.14, p = 0.059 |
| low NFC, trust vs overreliance | R = 0.44, p = 5.3e-08 |

Numbers found on the page: 24/24.

### Figure 9 (p. 16) — Figure 9: Does Overreliance on AI Suggest a Lack of Cognitive Engagement?

Data points for exploratory analysis of overreliance vs cognitive engagement.

| label | value |
|---|---|
| overreliance, explanation | 0.72 |
| overreliance, on demand | 0.58 |
| overreliance, recommendation and explanation | 0.63 |
| correlation learning and overreliance | R = 0.0083, p = 0.89 |
| learning, high NFC, explanation | 0.61 |
| learning, high NFC, SXAI | 0.63 |
| learning, low NFC, explanation | 0.66 |
| learning, low NFC, SXAI | 0.58 |
| overreliance, high NFC, explanation | 0.67 |
| overreliance, high NFC, SXAI | 0.56 |
| overreliance, low NFC, explanation | 0.76 |
| overreliance, low NFC, SXAI | 0.59 |

Numbers found on the page: 12/12.

### Figure 10 (p. 16) — Figure 10: Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.

Bar charts depicting immediate accuracy and learning across multiple baselines and optimized policies.

| label | value |
|---|---|
| immediate accuracy, high NFC, accuracy | 0.75 |
| immediate accuracy, high NFC, combined | 0.72 |
| immediate accuracy, high NFC, learning | 0.67 |
| immediate accuracy, high NFC, random | 0.68 |
| immediate accuracy, high NFC, explanation | 0.69 |
| immediate accuracy, high NFC, SXAI | 0.69 |
| immediate accuracy, low NFC, accuracy | 0.77 |
| immediate accuracy, low NFC, combined | 0.73 |
| immediate accuracy, low NFC, learning | 0.68 |
| immediate accuracy, low NFC, random | 0.68 |
| immediate accuracy, low NFC, explanation | 0.7 |
| immediate accuracy, low NFC, SXAI | 0.67 |
| learning, high NFC, accuracy | 0.63 |
| learning, high NFC, combined | 0.64 |
| learning, high NFC, learning | 0.6 |
| learning, high NFC, random | 0.65 |
| learning, high NFC, explanation | 0.62 |
| learning, high NFC, SXAI | 0.63 |
| learning, low NFC, accuracy | 0.62 |
| learning, low NFC, combined | 0.62 |
| learning, low NFC, learning | 0.62 |
| learning, low NFC, random | 0.62 |
| learning, low NFC, explanation | 0.66 |
| learning, low NFC, SXAI | 0.58 |

Numbers found on the page: 24/24.

### Figure 11 (p. 18) — Figure 11: Experiment 2: Subjective measures. Error bars indicate one standard error.

Bar charts displaying subjective measures by policy for Experiment 2.

| label | value |
|---|---|
| enjoyed task, high NFC, accuracy | 3.88 |
| enjoyed task, high NFC, combined | 3.76 |
| enjoyed task, high NFC, learning | 3.69 |
| enjoyed task, high NFC, random | 3.77 |
| enjoyed task, high NFC, explanation | 3.74 |
| enjoyed task, high NFC, SXAI | 3.8 |
| enjoyed task, low NFC, accuracy | 3.67 |
| enjoyed task, low NFC, combined | 3.69 |
| enjoyed task, low NFC, learning | 3.4 |
| enjoyed task, low NFC, random | 3.42 |
| enjoyed task, low NFC, explanation | 3.63 |
| enjoyed task, low NFC, SXAI | 3.55 |
| perceived learning, high NFC, accuracy | 3.92 |
| perceived learning, high NFC, combined | 3.9 |
| perceived learning, high NFC, learning | 3.47 |
| perceived learning, high NFC, random | 3.52 |
| perceived learning, high NFC, explanation | 3.71 |
| perceived learning, high NFC, SXAI | 3.56 |
| perceived learning, low NFC, accuracy | 3.56 |
| perceived learning, low NFC, combined | 3.69 |
| perceived learning, low NFC, learning | 3.42 |
| perceived learning, low NFC, random | 3.32 |
| perceived learning, low NFC, explanation | 3.55 |
| perceived learning, low NFC, SXAI | 3.49 |
| mental demand, high NFC, accuracy | 2.91 |
| mental demand, high NFC, combined | 2.97 |
| mental demand, high NFC, learning | 2.96 |
| mental demand, high NFC, random | 3.02 |
| mental demand, high NFC, explanation | 2.86 |
| mental demand, high NFC, SXAI | 2.95 |
| mental demand, low NFC, accuracy | 2.95 |
| mental demand, low NFC, combined | 3.03 |
| mental demand, low NFC, learning | 3.02 |
| mental demand, low NFC, random | 3.03 |
| mental demand, low NFC, explanation | 2.86 |
| mental demand, low NFC, SXAI | 2.95 |
| trust, high NFC, accuracy | 3.51 |
| trust, high NFC, combined | 3.24 |
| trust, high NFC, learning | 3.23 |
| trust, high NFC, random | 3.43 |
| trust, high NFC, explanation | 3.36 |
| trust, high NFC, SXAI | 3.26 |
| trust, low NFC, accuracy | 3.37 |
| trust, low NFC, combined | 3.45 |
| trust, low NFC, learning | 3.57 |
| trust, low NFC, random | 3.43 |
| trust, low NFC, explanation | 3.54 |
| trust, low NFC, SXAI | 3.11 |

Numbers found on the page: 40/40.

### Figure 12 (p. 23) — Figure 12: Experiment 2: Relationships between subjective measures and objective measures

Correlations and p-values for subjective vs objective measures in Experiment 2.

| label | value |
|---|---|
| high NFC, perceived_learning vs accuracy | R = 0.084, p = 0.054 |
| high NFC, perceived_learning vs learning | R = 0.049, p = 0.31 |
| high NFC, perceived_learning vs overreliance | R = -0.067, p = 0.12 |
| high NFC, task_enjoyment vs accuracy | R = 0.054, p = 0.26 |
| high NFC, task_enjoyment vs learning | R = 0.04, p = 0.36 |
| high NFC, task_enjoyment vs overreliance | R = 0.056, p = 0.24 |
| high NFC, mental_demand vs accuracy | R = 0.02, p = 0.64 |
| high NFC, mental_demand vs learning | R = 0.078, p = 0.11 |
| high NFC, mental_demand vs overreliance | R = -0.03, p = 0.49 |
| high NFC, trust vs accuracy | R = -0.033, p = 0.5 |
| high NFC, trust vs learning | R = 0.028, p = 0.52 |
| high NFC, trust vs overreliance | R = -0.003, p = 0.95 |
| low NFC, perceived_learning vs accuracy | R = -0.025, p = 0.56 |
| low NFC, perceived_learning vs learning | R = 0.075, p = 0.12 |
| low NFC, perceived_learning vs overreliance | R = -0.022, p = 0.62 |
| low NFC, task_enjoyment vs accuracy | R = -0.035, p = 0.47 |
| low NFC, task_enjoyment vs learning | R = 0.015, p = 0.73 |
| low NFC, task_enjoyment vs overreliance | R = -0.12, p = 0.016 |
| low NFC, mental_demand vs accuracy | R = 0.16, p = 0.00019 |
| low NFC, mental_demand vs learning | R = 0.099, p = 0.039 |
| low NFC, mental_demand vs overreliance | R = 0.0065, p = 0.88 |
| low NFC, trust vs accuracy | R = -0.048, p = 0.32 |
| low NFC, trust vs learning | R = 0.28, p = 4.4e-11 |
| low NFC, trust vs overreliance | R = 0.32, p = 4.7e-12 |

Numbers found on the page: 24/24.

### Figure 13 (p. 24) — Figure 13: Distributions of types of AI assistance selected by the accuracy policy when the AI was correct and incorrect for different NFC groups.

Bar charts showing distribution of assistance types by AI correctness for the accuracy policy.

| label | value |
|---|---|
| explanation, high NFC, AI correct | 31.2% |
| no assistance, high NFC, AI correct | 6.2% |
| on demand, high NFC, AI correct | 6.2% |
| recommendation and explanation, high NFC, AI correct | 56.2% |
| explanation, low NFC, AI correct | 31.2% |
| no assistance, low NFC, AI correct | 12.5% |
| on demand, low NFC, AI correct | 56.2% |
| recommendation and explanation, high NFC, AI incorrect | 6.2% |
| no assistance, high NFC, AI incorrect | 81.2% |
| on demand, high NFC, AI incorrect | 12.5% |
| explanation, low NFC, AI incorrect | 18.8% |
| no assistance, low NFC, AI incorrect | 37.5% |
| on demand, low NFC, AI incorrect | 37.5% |
| recommendation and explanation, low NFC, AI incorrect | 6.2% |

Numbers found on the page: 14/14.

### Figure 14 (p. 24) — Figure 14: Distributions of types of AI assistance selected by the learning policy when the AI was correct and incorrect for different NFC groups.

Bar charts showing distribution of assistance types by AI correctness for the learning policy.

| label | value |
|---|---|
| explanation, high NFC, AI correct | 18.8% |
| no assistance, high NFC, AI correct | 25.0% |
| recommendation and explanation, high NFC, AI correct | 56.2% |
| explanation, low NFC, AI correct | 56.2% |
| no assistance, low NFC, AI correct | 6.2% |
| on demand, low NFC, AI correct | 31.2% |
| recommendation and explanation, low NFC, AI correct | 6.2% |
| explanation, high NFC, AI incorrect | 25.0% |
| no assistance, high NFC, AI incorrect | 18.8% |
| on demand, high NFC, AI incorrect | 6.2% |
| recommendation and explanation, high NFC, AI incorrect | 50.0% |
| explanation, low NFC, AI incorrect | 43.8% |
| no assistance, low NFC, AI incorrect | 12.5% |
| on demand, low NFC, AI incorrect | 31.2% |
| recommendation and explanation, low NFC, AI incorrect | 12.5% |

Numbers found on the page: 15/15.

### Figure 15 (p. 25) — Figure 15: Distributions of types of AI assistance for the three policies accuracy , combined (accuracy + learning) and learning for different NFC groups.

Bar charts depicting distribution of assistance types by policy and NFC group.

| label | value |
|---|---|
| explanation, high NFC, objective = accuracy | 43.8% |
| no assistance, high NFC, objective = accuracy | 3.1% |
| on demand, high NFC, objective = accuracy | 18.8% |
| recommendation and explanation, high NFC, objective = accuracy | 34.4% |
| explanation, low NFC, objective = accuracy | 25.0% |
| no assistance, low NFC, objective = accuracy | 18.8% |
| on demand, low NFC, objective = accuracy | 25.0% |
| recommendation and explanation, low NFC, objective = accuracy | 31.2% |
| explanation, high NFC, objective = combined | 40.6% |
| no assistance, high NFC, objective = combined | 9.4% |
| on demand, high NFC, objective = combined | 9.4% |
| recommendation and explanation, high NFC, objective = combined | 40.6% |
| explanation, low NFC, objective = combined | 15.6% |
| no assistance, low NFC, objective = combined | 15.6% |
| on demand, low NFC, objective = combined | 50.0% |
| recommendation and explanation, low NFC, objective = combined | 18.8% |
| explanation, high NFC, objective = learning | 21.9% |
| no assistance, high NFC, objective = learning | 21.9% |
| on demand, high NFC, objective = learning | 3.1% |
| recommendation and explanation, high NFC, objective = learning | 53.1% |
| explanation, low NFC, objective = learning | 50.0% |
| no assistance, low NFC, objective = learning | 9.4% |
| on demand, low NFC, objective = learning | 31.2% |
| recommendation and explanation, low NFC, objective = learning | 9.4% |

Numbers found on the page: 24/24.

### Numbers stated in the text

- p. 1 ✓ “Across two experiments (N = 316 and N = 964), our results consistently demonstrate that participants interacting with policies optimized for decision accuracy achieve significantly better accuracy — and even human-AI complementarity — compared to those interacting with any other type of AI support.” — Participants in experiment
- p. 3 ✓ “We first conducted a data collection study (N=142) in which participants made sequential decisions related to an exercise prescription task.” — Participants in data collection
- p. 3 ✓ “Second, our results from the first (N=316) and second (N=964) human-subject studies demonstrated that policies optimized for accuracy consistently, and significantly improved the immediate decision accuracy of both NFC groups compared to various baselines and learning-optimized policies.” — Sample sizes
- p. 6 ✓ “To build an exercise repository from which to recommend exercises to the fictitious people, we curated a list of 60 leisure time exercises from a comprehensive compendium which consisted of physical activities ranging from different exercises (e.g., sports) to everyday activities ( e.g., housework, occupational activities) [ 3].” — exercises curated
- p. 6 ✓ “To simulate such situations, we used a subset of the questions (25% for the data collection study and 28.6% for the evaluation study) in which the AI assistance presented the suboptimal choice as the recommendation and generated a correct but unhelpful explanation.” — questions subset percentage
- p. 7 ✓ “It is calculated as the decision-maker’s average accuracy over all previous questions about concept ct , discretized to a binary variable with a threshold of 0.6.” — threshold
- p. 7 ✓ “We classify their knowledge as either low or high, depending on whether their average performance was below or above 0.5.” — threshold
- p. 7 ✓ “With four possible values for the concept and two values for each of the other four dimensions, our state space consisted of a total of 64 possible states.” — possible states
- p. 8 ✓ “Participants completed a series of 33 questions, in which each question concerned a vignette about a fictitious character; participants were tasked with selecting which of two sets of exercises was optimal for the character in question.” — questions completed
- p. 8 ✓ “Each participant was randomly assigned to a subset of three different concepts from a pool of four concepts and answered 11 questions per concept, a total of 33 questions.” — subsets of concepts
- p. 8 ✓ “Each test block consisted of one question per concept, a total of 3 questions.” — questions per test block
- p. 8 ✓ “Each intervention block consisted of 4 questions per concept, a total of 12 questions.” — questions per intervention block
- p. 8 ✓ “The AI system had an overall accuracy of 75% (three out of 12 intervention questions per block were incorrect).” — AI overall accuracy
- p. 8 ✓ “A sample of 139 participants is required to attain 80% power with a significance level of 0.05, and 24 (intervention) decision points (i.e., questions).” — power analysis sample size
- p. 8 ✓ “We recruited a total of 150 participants for the data collection study via Prolific, an online recruitment platform.” — participants recruited
- p. 8 ✓ “We retained 142 participants for analysis, contingent on their performance surpassing the attention check threshold.” — participants retained
- p. 8 ✓ “Each participant was compensated 2.4 USD (12.72 USD per hour).” — compensation
- p. 9 ✓ “We used learning-rate decay on α to speed up convergence, set at a value of 0.1/i, where i was the number of iterations passed.” — learning-rate decay
- p. 9 ✓ “For each objective, we ran 200 iterations over the 142 episodes (i.e., participants), achieving convergence of the Q-table.” — iterations
- p. 10 ✓ “Supporting H2, our results show that the NFC group is a significant predictor of the distributions of types of assistance for learning as the objective (χ2 (3, N = 128) = 25.16, p = .002).” — χ2 test for learning objective
- p. 10 ✓ “Whereas for immediate accuracy as the objective, we do not find any significant difference among the distributions of actions for the two NFC groups (χ2 (3, N = 128) = 5.54, p = .10), answering RQ1.” — χ2 test for immediate accuracy
- p. 11 ✓ “Similar to the data collection study, participants completed a series of 33 questions, in which given a vignette about a fictitious character, they were tasked with selecting the optimal set of exercises about the character in question among two sets of exercises.” — questions completed
- p. 11 ✓ “Pre and post test blocks consisted of six questions each (two per concept), and the intervention block consisted of 21 questions (seven per concept).” — test block questions
- p. 11 ✓ “The simulated AI system had an overall accuracy of 71.4%, with six out of 21 intervention questions having an underlying incorrect AI recommendation.” — AI overall accuracy
- p. 12 ✓ “347 participants were recruited and were randomized into the three reported policies (accuracy, learning, SXAI ).” — participants recruited
- p. 12 ✓ “We retained 316 participants who passed an attention check at the end of the study and demonstrated a median completion time of over four seconds per question, given that the questions involved reading a vignette.” — participants retained
- p. 12 ✓ “Each participant landing on the study from Prolific received compensation of 2.4 USD (12.72 USD/hr).” — compensation
- p. 13 ✓ “For accuracy as the objective, both NFC groups interacting with the policy optimized for immediate accuracy performed significantly better on immediate tasks than those interacting with SXAI (low NFC: F1,89.8 = 6.39, p = .01, high NFC: F1,108.1 = 13.97, p = .0003).” — accuracy vs SXAI F test
- p. 13 ✓ “They also achieved complementary human-AI team accuracy ( Mhuman = 0.59, SEhuman = 0.03, Mhuman+AI = 0.75, SEhuman+AI = 0.03; MAI = 0.714; t (171) = 2.75, p = .006).” — complementary team accuracy test
- p. 13 ✓ “Participants low in NFC who interacted with the learning policy performed significantly better on distal tasks (while controlling for their initial knowledge as measured during the pre-test) than participants low in NFC who interacted with the accuracy policy (F2,100 = 5.23, p = .02).” — learning vs accuracy low NFC F test
- p. 15 ✓ “However, we observed no substantial relationship between overreliance and learning (r = 0.008, p = n.s., 95%CI [−.11, .12]).” — correlation test
- p. 15 ✓ “The pre and post blocks consisted of 9 questions each, with 3 questions per concept.” — test questions
- p. 15 ✓ “The intervention block consisted of 15 questions (5 per concept).” — intervention questions
- p. 15 ✓ “The simulated AI system had an overall accuracy of 73.33%, with 4 out of 15 intervention questions having an underlying incorrect AI recommendation.” — AI overall accuracy
- p. 15 ✓ “Out of 1063 recruited participants, 964 who passed the attention check and had a median completion time exceeding 4 seconds were retained for analysis.” — participants recruited and retained
- p. 15 ✓ “Each participant landing on the study from Prolific received compensation of 2.4 USD (10.02 USD/hour, with a median completion time of 14.29 minutes).” — compensation
- p. 16 ✓ “The main effect of policy for immediate accuracy as the objective was significant for both groups of NFC (low NFC: F5,425.2 = 8.01, p < .0001., high NFC: F5,518 = 5.83, p < .0001).” — accuracy F test
- p. 16 ✓ “Whereas, for learning as the objective the main effect was not significant for either group of NFC ( low NFC: F6,434 = 1.23, n.s., high NFC: F6,528 = 1.48, n.s.).” — learning F test
- p. 16 ✓ “Participants low in NFC achieved human-AI complementary team performance ( Mhuman+AI = 0.77, SEhuman+AI = 0.03; MAI = 0.73; t (89.67) = 2.52, p = .01).” — complementary team accuracy test
- p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with theaccuracy and combined policy than with the SXAI, random or learning policies (F5,528 = 3.66, p = .003).” — perceived learning F test
- p. 17 ✓ “Specifically, people low in NFC who interacted with the explanation policy learned significantly more than people low in NFC who interacted with the SXAI policy ( F2,140 = 3.22, p = .04).” — learning explanation vs SXAI
- p. 17 ✓ “But they also overrelied significantly more on AI when interacting with the explanation policy compared to the SXAI policy (F1,163.3 = 4.48, p = .04).” — overreliance explanation vs SXAI
- p. 18 ✓ “Our findings revealed that individuals with low NFC clicked on the AI suggestion only 21% of the time, whereas those with high NFC were notably more inclined to click on the suggestion, doing so 52% of the time.” — click rates

## c. The estimates mapped to the estimands

### E1 — In Experiment 1, Accuracy versus Baseline, SXAI on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | main | text | mixed-effects model |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.0003 | p = .0003 | F1,108.1 = 13.97 |  | p. 13 ✓ “(low NFC: F1,89.8 = 6.39, p = .01, high NFC: F1,108.1 = 13.97, p = .0003).” |  |

*Why E1_est1 is the main estimate:* Only statistical test provided for this comparison in the text.

### E2 — In Experiment 1, Accuracy versus Baseline, SXAI on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_est1 | main | text | mixed-effects model |  |  |  |  |  |  |  |  |  | mean_difference |  |  |  | 0.01 | p = .01 | F1,89.8 = 6.39 |  | p. 13 ✓ “(low NFC: F1,89.8 = 6.39, p = .01, high NFC: F1,108.1 = 13.97, p = .0003).” |  |

*Why E2_est1 is the main estimate:* Only statistical test provided for this comparison in the text.

### E3 — In Experiment 1, Learning versus Baseline, SXAI on Immediate accuracy, for high NFC

*No estimate mapped.*

### E4 — In Experiment 1, Learning versus Baseline, SXAI on Immediate accuracy, for low NFC

*No estimate mapped.*

### E5 — In Experiment 1, Accuracy versus Learning on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | main | Figure 6, panel immediate accuracy, col high NFC | mixed-effects model |  | 0.67 |  |  | 0.66 |  |  |  |  | mean_difference |  |  |  | 0.0001 | p < .0001 | F1,111.2 = 16.73 |  | p. 13 ✓ “immediate accuracy, high NFC, accuracy: 0.66 \| immediate accuracy, high NFC, learning: 0.67” | p. 13 ✓ “Participants high in NFC who interacted with the accuracy policy performed significantly better on immediate tasks than participants high in NFC who interacted with the learning policy (F1,111.2 = 16.73, p < .0001).” |

*Why E5_est1 is the main estimate:* Main exhibit showing the descriptive means alongside statistical test in text.

### E6 — In Experiment 1, Accuracy versus Learning on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | main | Figure 6, panel immediate accuracy, col low NFC | mixed-effects model |  | 0.65 |  |  | 0.68 |  |  |  |  | mean_difference |  |  |  |  | n.s. | F1,97.65 = 1.59 |  | p. 13 ✓ “immediate accuracy, low NFC, accuracy: 0.68 \| immediate accuracy, low NFC, learning: 0.65” | p. 13 ✓ “Participants low in NFC interacting with the accuracy policy did not perform significantly better (or worse) on immediate tasks compared to participants low in NFC who interacted with the learning policy (F1,97.65 = 1.59, n.s.).” |

*Why E6_est1 is the main estimate:* Main exhibit showing the descriptive means alongside statistical test in text.

### E7 — In Experiment 1, Accuracy versus AI alone on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_est1 | main | text | t-test |  | 0.714 |  |  | 0.75 |  |  |  |  | mean_difference |  |  |  | 0.006 | p = .006 | t (171) = 2.75 |  | p. 13 ✓ “They also achieved complementary human-AI team accuracy ( Mhuman = 0.59, SEhuman = 0.03, Mhuman+AI = 0.75, SEhuman+AI = 0.03; MAI = 0.714; t (171) = 2.75, p = .006).” |  |

*Why E7_est1 is the main estimate:* Reported in text as the human-AI complementarity test.

### E8 — In Experiment 1, Accuracy versus Baseline, SXAI on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_est1 | main | Figure 7, panel perceived learning, col high NFC | mean comparison |  | 3.66 |  |  | 3.68 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “perceived learning, high NFC, accuracy: 3.68 \| perceived learning, high NFC, SXAI: 3.66” |  |

*Why E8_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E9 — In Experiment 1, Accuracy versus Baseline, SXAI on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_est1 | main | Figure 7, panel perceived learning, col low NFC | mean comparison |  | 3.33 |  |  | 3.31 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “perceived learning, low NFC, accuracy: 3.31 \| perceived learning, low NFC, SXAI: 3.33” |  |

*Why E9_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E10 — In Experiment 1, Learning versus Baseline, SXAI on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_est1 | main | Figure 7, panel perceived learning, col high NFC | mean comparison |  | 3.66 |  |  | 3.48 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “perceived learning, high NFC, learning: 3.48 \| perceived learning, high NFC, SXAI: 3.66” |  |

*Why E10_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E11 — In Experiment 1, Learning versus Baseline, SXAI on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_est1 | main | Figure 7, panel perceived learning, col low NFC | mean comparison |  | 3.33 |  |  | 3.56 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “perceived learning, low NFC, learning: 3.56 \| perceived learning, low NFC, SXAI: 3.33” |  |

*Why E11_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E12 — In Experiment 1, Accuracy versus Learning on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_est1 | main | Figure 7, panel perceived learning, col high NFC | mean comparison |  | 3.48 |  |  | 3.68 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “perceived learning, high NFC, accuracy: 3.68 \| perceived learning, high NFC, learning: 3.48” |  |

*Why E12_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E13 — In Experiment 1, Accuracy versus Learning on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_est1 | main | Figure 7, panel perceived learning, col low NFC | mean comparison |  | 3.56 |  |  | 3.31 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “perceived learning, low NFC, accuracy: 3.31 \| perceived learning, low NFC, learning: 3.56” |  |

*Why E13_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E14 — In Experiment 1, Accuracy versus Baseline, SXAI on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_est1 | main | Figure 7, panel enjoyed task, col high NFC | mean comparison |  | 3.54 |  |  | 3.62 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “enjoyed task, high NFC, accuracy: 3.62 \| enjoyed task, high NFC, SXAI: 3.54” |  |

*Why E14_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E15 — In Experiment 1, Accuracy versus Baseline, SXAI on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_est1 | main | Figure 7, panel enjoyed task, col low NFC | mean comparison |  | 3.33 |  |  | 3.35 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “enjoyed task, low NFC, accuracy: 3.35 \| enjoyed task, low NFC, SXAI: 3.33” |  |

*Why E15_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E16 — In Experiment 1, Learning versus Baseline, SXAI on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_est1 | main | Figure 7, panel enjoyed task, col high NFC | mean comparison |  | 3.54 |  |  | 3.35 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “enjoyed task, high NFC, learning: 3.35 \| enjoyed task, high NFC, SXAI: 3.54” |  |

*Why E16_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E17 — In Experiment 1, Learning versus Baseline, SXAI on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_est1 | main | Figure 7, panel enjoyed task, col low NFC | mean comparison |  | 3.33 |  |  | 3.5 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “enjoyed task, low NFC, learning: 3.5 \| enjoyed task, low NFC, SXAI: 3.33” |  |

*Why E17_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E18 — In Experiment 1, Accuracy versus Learning on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_est1 | main | Figure 7, panel enjoyed task, col high NFC | mean comparison |  | 3.35 |  |  | 3.62 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “enjoyed task, high NFC, accuracy: 3.62 \| enjoyed task, high NFC, learning: 3.35” |  |

*Why E18_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E19 — In Experiment 1, Accuracy versus Learning on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_est1 | main | Figure 7, panel enjoyed task, col low NFC | mean comparison |  | 3.5 |  |  | 3.35 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “enjoyed task, low NFC, accuracy: 3.35 \| enjoyed task, low NFC, learning: 3.5” |  |

*Why E19_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E20 — In Experiment 1, Accuracy versus Baseline, SXAI on Mental demand, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_est1 | main | Figure 7, panel mental demand, col high NFC | mean comparison |  | 3.08 |  |  | 2.94 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “mental demand, high NFC, accuracy: 2.94 \| mental demand, high NFC, SXAI: 3.08” |  |

*Why E20_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E21 — In Experiment 1, Accuracy versus Baseline, SXAI on Mental demand, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_est1 | main | Figure 7, panel mental demand, col low NFC | mean comparison |  | 2.98 |  |  | 2.88 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “mental demand, low NFC, accuracy: 2.88 \| mental demand, low NFC, SXAI: 2.98” |  |

*Why E21_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E22 — In Experiment 1, Learning versus Baseline, SXAI on Mental demand, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_est1 | main | Figure 7, panel mental demand, col high NFC | mean comparison |  | 3.08 |  |  | 2.79 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “mental demand, high NFC, learning: 2.79 \| mental demand, high NFC, SXAI: 3.08” |  |

*Why E22_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E23 — In Experiment 1, Learning versus Baseline, SXAI on Mental demand, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_est1 | main | Figure 7, panel mental demand, col low NFC | mean comparison |  | 2.98 |  |  | 2.9 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “mental demand, low NFC, learning: 2.9 \| mental demand, low NFC, SXAI: 2.98” |  |

*Why E23_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E24 — In Experiment 1, Accuracy versus Learning on Mental demand, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_est1 | main | Figure 7, panel mental demand, col high NFC | mean comparison |  | 2.79 |  |  | 2.94 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “mental demand, high NFC, accuracy: 2.94 \| mental demand, high NFC, learning: 2.79” |  |

*Why E24_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E25 — In Experiment 1, Accuracy versus Learning on Mental demand, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_est1 | main | Figure 7, panel mental demand, col low NFC | mean comparison |  | 2.9 |  |  | 2.88 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “mental demand, low NFC, accuracy: 2.88 \| mental demand, low NFC, learning: 2.9” |  |

*Why E25_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E26 — In Experiment 1, Accuracy versus Baseline, SXAI on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_est1 | main | Figure 7, panel trust, col high NFC | mean comparison |  | 3.19 |  |  | 3.76 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “trust, high NFC, accuracy: 3.76 \| trust, high NFC, SXAI: 3.19” |  |

*Why E26_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E27 — In Experiment 1, Accuracy versus Baseline, SXAI on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_est1 | main | Figure 7, panel trust, col low NFC | mean comparison |  | 3.09 |  |  | 3.51 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “trust, low NFC, accuracy: 3.51 \| trust, low NFC, SXAI: 3.09” |  |

*Why E27_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E28 — In Experiment 1, Learning versus Baseline, SXAI on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_est1 | main | Figure 7, panel trust, col high NFC | mean comparison |  | 3.19 |  |  | 3.35 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “trust, high NFC, learning: 3.35 \| trust, high NFC, SXAI: 3.19” |  |

*Why E28_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E29 — In Experiment 1, Learning versus Baseline, SXAI on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_est1 | main | Figure 7, panel trust, col low NFC | mean comparison |  | 3.09 |  |  | 3.56 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “trust, low NFC, learning: 3.56 \| trust, low NFC, SXAI: 3.09” |  |

*Why E29_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E30 — In Experiment 1, Accuracy versus Learning on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_est1 | main | Figure 7, panel trust, col high NFC | mean comparison |  | 3.35 |  |  | 3.76 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “trust, high NFC, accuracy: 3.76 \| trust, high NFC, learning: 3.35” |  |

*Why E30_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E31 — In Experiment 1, Accuracy versus Learning on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_est1 | main | Figure 7, panel trust, col low NFC | mean comparison |  | 3.56 |  |  | 3.51 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 14 ✓ “trust, low NFC, accuracy: 3.51 \| trust, low NFC, learning: 3.56” |  |

*Why E31_est1 is the main estimate:* Main exhibit reporting descriptive means.

### E32 — In Experiment 2, Accuracy versus Baseline 1, SXAI on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_est1 | main | Figure 10, panel immediate accuracy, col high NFC | mean comparison |  | 0.69 |  |  | 0.75 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, high NFC, accuracy: 0.75 \| immediate accuracy, high NFC, SXAI: 0.69” |  |

*Why E32_est1 is the main estimate:* Main exhibit reporting descriptive means for Experiment 2.

### E33 — In Experiment 2, Accuracy versus Baseline 1, SXAI on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_est1 | main | Figure 10, panel immediate accuracy, col low NFC | mean comparison |  | 0.67 |  |  | 0.77 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, low NFC, accuracy: 0.77 \| immediate accuracy, low NFC, SXAI: 0.67” |  |

*Why E33_est1 is the main estimate:* Main exhibit reporting descriptive means for Experiment 2.

### E34 — In Experiment 2, Combined versus Baseline 1, SXAI on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_est1 | main | Figure 10, panel immediate accuracy, col high NFC | mean comparison |  | 0.69 |  |  | 0.72 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, high NFC, combined: 0.72 \| immediate accuracy, high NFC, SXAI: 0.69” |  |

*Why E34_est1 is the main estimate:* Main exhibit reporting descriptive means for Experiment 2.

### E35 — In Experiment 2, Combined versus Baseline 1, SXAI on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_est1 | main | Figure 10, panel immediate accuracy, col low NFC | mean comparison |  | 0.67 |  |  | 0.73 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, low NFC, combined: 0.73 \| immediate accuracy, low NFC, SXAI: 0.67” |  |

*Why E35_est1 is the main estimate:* Main exhibit reporting descriptive means for Experiment 2.

### E36 — In Experiment 2, Learning versus Baseline 1, SXAI on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_est1 | main | Figure 10, panel immediate accuracy, col high NFC | mean comparison |  | 0.69 |  |  | 0.67 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, high NFC, learning: 0.67 \| immediate accuracy, high NFC, SXAI: 0.69” |  |

*Why E36_est1 is the main estimate:* Main exhibit reporting descriptive means for Experiment 2.

### E37 — In Experiment 2, Learning versus Baseline 1, SXAI on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_est1 | main | Figure 10, panel immediate accuracy, col low NFC | mean comparison |  | 0.67 |  |  | 0.68 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, low NFC, learning: 0.68 \| immediate accuracy, low NFC, SXAI: 0.67” |  |

*Why E37_est1 is the main estimate:* Main exhibit reporting descriptive means for Experiment 2.

### E38 — In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_est1 | main | Figure 10, panel immediate accuracy, col high NFC | mean comparison |  | 0.69 |  |  | 0.68 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, high NFC, random: 0.68 \| immediate accuracy, high NFC, SXAI: 0.69” |  |

*Why E38_est1 is the main estimate:* Main exhibit reporting descriptive means for Experiment 2.

### E39 — In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_est1 | main | Figure 10, panel immediate accuracy, col low NFC | mean comparison |  | 0.67 |  |  | 0.68 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, low NFC, random: 0.68 \| immediate accuracy, low NFC, SXAI: 0.67” |  |

*Why E39_est1 is the main estimate:* Main exhibit reporting descriptive means for Experiment 2.

### E40 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_est1 | main | Figure 10, panel immediate accuracy, col high NFC | mean comparison |  | 0.69 |  |  | 0.69 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, high NFC, explanation: 0.69 \| immediate accuracy, high NFC, SXAI: 0.69” |  |

*Why E40_est1 is the main estimate:* Main exhibit reporting descriptive means for Experiment 2.

### E41 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Figure 10, panel immediate accuracy, col low NFC, row explanation | Unadjusted difference in means |  | 0.67 |  |  | 0.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, low NFC, explanation: 0.7 ; immediate accuracy, low NFC, SXAI: 0.67” |  |

*Why E41_1 is the main estimate:* Main exhibit for these outcomes

### E42 — In Experiment 2, Accuracy versus Learning on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Figure 10, panel immediate accuracy, col high NFC, row accuracy | Unadjusted difference in means |  | 0.67 |  |  | 0.75 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, high NFC, accuracy: 0.75 ; immediate accuracy, high NFC, learning: 0.67” |  |

*Why E42_1 is the main estimate:* Main exhibit for these outcomes

### E43 — In Experiment 2, Accuracy versus Learning on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | Figure 10, panel immediate accuracy, col low NFC, row accuracy | Unadjusted difference in means |  | 0.68 |  |  | 0.77 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, low NFC, accuracy: 0.77 ; immediate accuracy, low NFC, learning: 0.68” |  |

*Why E43_1 is the main estimate:* Main exhibit for these outcomes

### E44 — In Experiment 2, Accuracy versus Combined on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | text | Standardized effect size (Cohen's d) |  | 0.72 |  |  |  |  |  | .08 | 0.08 | standardized_difference | SDs |  | [-0.02, 0.19] |  |  |  |  | p. 17 ✓ “(accuracy vs. combined — high NFC: Cohen’s d = .08, 95% CI[-.02, .19], low NFC: Cohen’s d = .10, 95% CI[-.02, .22])” |  |
| E44_2 | supporting | Figure 10, panel immediate accuracy, col high NFC, row accuracy | Unadjusted difference in means |  | 0.72 |  |  | 0.75 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, high NFC, accuracy: 0.75 ; immediate accuracy, high NFC, combined: 0.72” |  |

*Why E44_1 is the main estimate:* Text reports the effect size directly with a confidence interval

### E45 — In Experiment 2, Accuracy versus Combined on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_1 | main | text | Standardized effect size (Cohen's d) |  | 0.73 |  |  |  |  |  | .10 | 0.1 | standardized_difference | SDs |  | [-0.02, 0.22] |  |  |  |  | p. 17 ✓ “(accuracy vs. combined — high NFC: Cohen’s d = .08, 95% CI[-.02, .19], low NFC: Cohen’s d = .10, 95% CI[-.02, .22])” |  |
| E45_2 | supporting | Figure 10, panel immediate accuracy, col low NFC, row accuracy | Unadjusted difference in means |  | 0.73 |  |  | 0.77 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, low NFC, accuracy: 0.77 ; immediate accuracy, low NFC, combined: 0.73” |  |

*Why E45_1 is the main estimate:* Text reports the effect size directly with a confidence interval

### E46 — In Experiment 2, Combined versus Learning on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | Figure 10, panel immediate accuracy, col high NFC, row combined | Unadjusted difference in means |  | 0.67 |  |  | 0.72 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, high NFC, combined: 0.72 ; immediate accuracy, high NFC, learning: 0.67” |  |

*Why E46_1 is the main estimate:* Main exhibit for these outcomes

### E47 — In Experiment 2, Combined versus Learning on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | Figure 10, panel immediate accuracy, col low NFC, row combined | Unadjusted difference in means |  | 0.68 |  |  | 0.73 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “immediate accuracy, low NFC, combined: 0.73 ; immediate accuracy, low NFC, learning: 0.68” |  |

*Why E47_1 is the main estimate:* Main exhibit for these outcomes

### E48 — In Experiment 2, Accuracy versus AI alone on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | text | Unadjusted difference in means |  | 0.73 |  |  | 0.77 |  |  |  |  |  |  |  |  | 0.01 | .01 | t (89.67) = 2.52 |  | p. 16 ✓ “Participants low in NFC achieved human-AI complementary team performance ( Mhuman+AI = 0.77, SEhuman+AI = 0.03; MAI = 0.73; t (89.67) = 2.52, p = .01).” |  |

*Why E48_1 is the main estimate:* Text reports the effect directly

### E49 — In Experiment 2, Accuracy versus Baseline 1, SXAI on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_1 | main | Figure 11, panel perceived learning, col high NFC, row accuracy | Unadjusted difference in means |  | 3.56 |  |  | 3.92 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, high NFC, accuracy: 3.92 ; perceived learning, high NFC, SXAI: 3.56” |  |

*Why E49_1 is the main estimate:* Main exhibit for these outcomes

### E50 — In Experiment 2, Accuracy versus Baseline 1, SXAI on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_1 | main | Figure 11, panel perceived learning, col low NFC, row accuracy | Unadjusted difference in means |  | 3.49 |  |  | 3.56 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, low NFC, accuracy: 3.56 ; perceived learning, low NFC, SXAI: 3.49” |  |

*Why E50_1 is the main estimate:* Main exhibit for these outcomes

### E51 — In Experiment 2, Combined versus Baseline 1, SXAI on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Figure 11, panel perceived learning, col high NFC, row combined | Unadjusted difference in means |  | 3.56 |  |  | 3.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, high NFC, combined: 3.9 ; perceived learning, high NFC, SXAI: 3.56” |  |

*Why E51_1 is the main estimate:* Main exhibit for these outcomes

### E52 — In Experiment 2, Combined versus Baseline 1, SXAI on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Figure 11, panel perceived learning, col low NFC, row combined | Unadjusted difference in means |  | 3.49 |  |  | 3.69 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, low NFC, combined: 3.69 ; perceived learning, low NFC, SXAI: 3.49” |  |

*Why E52_1 is the main estimate:* Main exhibit for these outcomes

### E53 — In Experiment 2, Learning versus Baseline 1, SXAI on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_1 | main | Figure 11, panel perceived learning, col high NFC, row learning | Unadjusted difference in means |  | 3.56 |  |  | 3.47 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, high NFC, learning: 3.47 ; perceived learning, high NFC, SXAI: 3.56” |  |

*Why E53_1 is the main estimate:* Main exhibit for these outcomes

### E54 — In Experiment 2, Learning versus Baseline 1, SXAI on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Figure 11, panel perceived learning, col low NFC, row learning | Unadjusted difference in means |  | 3.49 |  |  | 3.42 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, low NFC, learning: 3.42 ; perceived learning, low NFC, SXAI: 3.49” |  |

*Why E54_1 is the main estimate:* Main exhibit for these outcomes

### E55 — In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Figure 11, panel perceived learning, col high NFC, row random | Unadjusted difference in means |  | 3.56 |  |  | 3.52 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, high NFC, random: 3.52 ; perceived learning, high NFC, SXAI: 3.56” |  |

*Why E55_1 is the main estimate:* Main exhibit for these outcomes

### E56 — In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_1 | main | Figure 11, panel perceived learning, col low NFC, row random | Unadjusted difference in means |  | 3.49 |  |  | 3.32 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, low NFC, random: 3.32 ; perceived learning, low NFC, SXAI: 3.49” |  |

*Why E56_1 is the main estimate:* Main exhibit for these outcomes

### E57 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_1 | main | Figure 11, panel perceived learning, col high NFC, row explanation | Unadjusted difference in means |  | 3.56 |  |  | 3.71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, high NFC, explanation: 3.71 ; perceived learning, high NFC, SXAI: 3.56” |  |

*Why E57_1 is the main estimate:* Main exhibit for these outcomes

### E58 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_1 | main | Figure 11, panel perceived learning, col low NFC, row explanation | Unadjusted difference in means |  | 3.49 |  |  | 3.55 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, low NFC, explanation: 3.55 ; perceived learning, low NFC, SXAI: 3.49” |  |

*Why E58_1 is the main estimate:* Main exhibit for these outcomes

### E59 — In Experiment 2, Accuracy versus Learning on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_1 | main | Figure 11, panel perceived learning, col high NFC, row accuracy | Unadjusted difference in means |  | 3.47 |  |  | 3.92 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, high NFC, accuracy: 3.92 ; perceived learning, high NFC, learning: 3.47” |  |

*Why E59_1 is the main estimate:* Main exhibit for these outcomes

### E60 — In Experiment 2, Accuracy versus Learning on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_1 | main | Figure 11, panel perceived learning, col low NFC, row accuracy | Unadjusted difference in means |  | 3.42 |  |  | 3.56 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, low NFC, accuracy: 3.56 ; perceived learning, low NFC, learning: 3.42” |  |

*Why E60_1 is the main estimate:* Main exhibit for these outcomes

### E61 — In Experiment 2, Accuracy versus Combined on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_1 | main | Figure 11, panel perceived learning, col high NFC, row accuracy | Unadjusted difference in means |  | 3.9 |  |  | 3.92 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, high NFC, accuracy: 3.92 ; perceived learning, high NFC, combined: 3.9” |  |

*Why E61_1 is the main estimate:* Main exhibit for these outcomes

### E62 — In Experiment 2, Accuracy versus Combined on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_1 | main | Figure 11, panel perceived learning, col low NFC, row accuracy | Unadjusted difference in means |  | 3.69 |  |  | 3.56 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, low NFC, accuracy: 3.56 ; perceived learning, low NFC, combined: 3.69” |  |

*Why E62_1 is the main estimate:* Main exhibit for these outcomes

### E63 — In Experiment 2, Combined versus Learning on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_1 | main | Figure 11, panel perceived learning, col high NFC, row combined | Unadjusted difference in means |  | 3.47 |  |  | 3.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, high NFC, combined: 3.9 ; perceived learning, high NFC, learning: 3.47” |  |

*Why E63_1 is the main estimate:* Main exhibit for these outcomes

### E64 — In Experiment 2, Combined versus Learning on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_1 | main | Figure 11, panel perceived learning, col low NFC, row combined | Unadjusted difference in means |  | 3.42 |  |  | 3.69 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “perceived learning, low NFC, combined: 3.69 ; perceived learning, low NFC, learning: 3.42” |  |

*Why E64_1 is the main estimate:* Main exhibit for these outcomes

### E65 — In Experiment 2, Accuracy versus Baseline 1, SXAI on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_1 | main | Figure 11, panel enjoyed task, col high NFC, row accuracy | Unadjusted difference in means |  | 3.8 |  |  | 3.88 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, high NFC, accuracy: 3.88 ; enjoyed task, high NFC, SXAI: 3.8” |  |

*Why E65_1 is the main estimate:* Main exhibit for these outcomes

### E66 — In Experiment 2, Accuracy versus Baseline 1, SXAI on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_1 | main | Figure 11, panel enjoyed task, col low NFC, row accuracy | Unadjusted difference in means |  | 3.55 |  |  | 3.67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, low NFC, accuracy: 3.67 ; enjoyed task, low NFC, SXAI: 3.55” |  |

*Why E66_1 is the main estimate:* Main exhibit for these outcomes

### E67 — In Experiment 2, Combined versus Baseline 1, SXAI on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_1 | main | Figure 11, panel enjoyed task, col high NFC, row combined | Unadjusted difference in means |  | 3.8 |  |  | 3.76 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, high NFC, combined: 3.76 ; enjoyed task, high NFC, SXAI: 3.8” |  |

*Why E67_1 is the main estimate:* Main exhibit for these outcomes

### E68 — In Experiment 2, Combined versus Baseline 1, SXAI on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_1 | main | Figure 11, panel enjoyed task, col low NFC, row combined | Unadjusted difference in means |  | 3.55 |  |  | 3.69 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, low NFC, combined: 3.69 ; enjoyed task, low NFC, SXAI: 3.55” |  |

*Why E68_1 is the main estimate:* Main exhibit for these outcomes

### E69 — In Experiment 2, Learning versus Baseline 1, SXAI on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_1 | main | Figure 11, panel enjoyed task, col high NFC, row learning | Unadjusted difference in means |  | 3.8 |  |  | 3.69 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, high NFC, learning: 3.69 ; enjoyed task, high NFC, SXAI: 3.8” |  |

*Why E69_1 is the main estimate:* Main exhibit for these outcomes

### E70 — In Experiment 2, Learning versus Baseline 1, SXAI on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_1 | main | Figure 11, panel enjoyed task, col low NFC, row learning | Unadjusted difference in means |  | 3.55 |  |  | 3.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, low NFC, learning: 3.4 ; enjoyed task, low NFC, SXAI: 3.55” |  |

*Why E70_1 is the main estimate:* Main exhibit for these outcomes

### E71 — In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_1 | main | Figure 11, panel enjoyed task, col high NFC, row random | Unadjusted difference in means |  | 3.8 |  |  | 3.77 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, high NFC, random: 3.77 ; enjoyed task, high NFC, SXAI: 3.8” |  |

*Why E71_1 is the main estimate:* Main exhibit for these outcomes

### E72 — In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_1 | main | Figure 11, panel enjoyed task, col low NFC, row random | Unadjusted difference in means |  | 3.55 |  |  | 3.42 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, low NFC, random: 3.42 ; enjoyed task, low NFC, SXAI: 3.55” |  |

*Why E72_1 is the main estimate:* Main exhibit for these outcomes

### E73 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_1 | main | Figure 11, panel enjoyed task, col high NFC, row explanation | Unadjusted difference in means |  | 3.8 |  |  | 3.74 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, high NFC, explanation: 3.74 ; enjoyed task, high NFC, SXAI: 3.8” |  |

*Why E73_1 is the main estimate:* Main exhibit for these outcomes

### E74 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E74_1 | main | Figure 11, panel enjoyed task, col low NFC, row explanation | Unadjusted difference in means |  | 3.55 |  |  | 3.63 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, low NFC, explanation: 3.63 ; enjoyed task, low NFC, SXAI: 3.55” |  |

*Why E74_1 is the main estimate:* Main exhibit for these outcomes

### E75 — In Experiment 2, Accuracy versus Learning on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_1 | main | Figure 11, panel enjoyed task, col high NFC, row accuracy | Unadjusted difference in means |  | 3.69 |  |  | 3.88 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, high NFC, accuracy: 3.88 ; enjoyed task, high NFC, learning: 3.69” |  |

*Why E75_1 is the main estimate:* Main exhibit for these outcomes

### E76 — In Experiment 2, Accuracy versus Learning on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E76_1 | main | Figure 11, panel enjoyed task, col low NFC, row accuracy | Unadjusted difference in means |  | 3.4 |  |  | 3.67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, low NFC, accuracy: 3.67 ; enjoyed task, low NFC, learning: 3.4” |  |

*Why E76_1 is the main estimate:* Main exhibit for these outcomes

### E77 — In Experiment 2, Accuracy versus Combined on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E77_1 | main | Figure 11, panel enjoyed task, col high NFC, row accuracy | Unadjusted difference in means |  | 3.76 |  |  | 3.88 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, high NFC, accuracy: 3.88 ; enjoyed task, high NFC, combined: 3.76” |  |

*Why E77_1 is the main estimate:* Main exhibit for these outcomes

### E78 — In Experiment 2, Accuracy versus Combined on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E78_1 | main | Figure 11, panel enjoyed task, col low NFC, row accuracy | Unadjusted difference in means |  | 3.69 |  |  | 3.67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, low NFC, accuracy: 3.67 ; enjoyed task, low NFC, combined: 3.69” |  |

*Why E78_1 is the main estimate:* Main exhibit for these outcomes

### E79 — In Experiment 2, Combined versus Learning on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E79_1 | main | Figure 11, panel enjoyed task, col high NFC, row combined | Unadjusted difference in means |  | 3.69 |  |  | 3.76 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, high NFC, combined: 3.76 ; enjoyed task, high NFC, learning: 3.69” |  |

*Why E79_1 is the main estimate:* Main exhibit for these outcomes

### E80 — In Experiment 2, Combined versus Learning on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E80_1 | main | Figure 11, panel enjoyed task, col low NFC, row combined | Unadjusted difference in means |  | 3.4 |  |  | 3.69 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “enjoyed task, low NFC, combined: 3.69 ; enjoyed task, low NFC, learning: 3.4” |  |

*Why E80_1 is the main estimate:* Main exhibit for these outcomes

### E81 — In Experiment 2, Accuracy versus Baseline 1, SXAI on Mental demand, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81_1 | main | Figure 11, row mental demand, high NFC, accuracy | Unadjusted mean |  | 2.95 |  |  | 2.91 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, high NFC, accuracy: 2.91” |  |

*Why E81_1 is the main estimate:* Main figure displaying subjective results.

### E82 — In Experiment 2, Accuracy versus Baseline 1, SXAI on Mental demand, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E82_1 | main | Figure 11, row mental demand, low NFC, accuracy | Unadjusted mean |  | 2.95 |  |  | 2.95 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, low NFC, accuracy: 2.95” |  |

*Why E82_1 is the main estimate:* Main figure displaying subjective results.

### E83 — In Experiment 2, Combined versus Baseline 1, SXAI on Mental demand, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E83_1 | main | Figure 11, row mental demand, high NFC, combined | Unadjusted mean |  | 2.95 |  |  | 2.97 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, high NFC, combined: 2.97” |  |

*Why E83_1 is the main estimate:* Main figure displaying subjective results.

### E84 — In Experiment 2, Combined versus Baseline 1, SXAI on Mental demand, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E84_1 | main | Figure 11, row mental demand, low NFC, combined | Unadjusted mean |  | 2.95 |  |  | 3.03 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, low NFC, combined: 3.03” |  |

*Why E84_1 is the main estimate:* Main figure displaying subjective results.

### E85 — In Experiment 2, Learning versus Baseline 1, SXAI on Mental demand, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E85_1 | main | Figure 11, row mental demand, high NFC, learning | Unadjusted mean |  | 2.95 |  |  | 2.96 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, high NFC, learning: 2.96” |  |

*Why E85_1 is the main estimate:* Main figure displaying subjective results.

### E86 — In Experiment 2, Learning versus Baseline 1, SXAI on Mental demand, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E86_1 | main | Figure 11, row mental demand, low NFC, learning | Unadjusted mean |  | 2.95 |  |  | 3.02 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, low NFC, learning: 3.02” |  |

*Why E86_1 is the main estimate:* Main figure displaying subjective results.

### E87 — In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Mental demand, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E87_1 | main | Figure 11, row mental demand, high NFC, random | Unadjusted mean |  | 2.95 |  |  | 3.02 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, high NFC, random: 3.02” |  |

*Why E87_1 is the main estimate:* Main figure displaying subjective results.

### E88 — In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Mental demand, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E88_1 | main | Figure 11, row mental demand, low NFC, random | Unadjusted mean |  | 2.95 |  |  | 3.03 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, low NFC, random: 3.03” |  |

*Why E88_1 is the main estimate:* Main figure displaying subjective results.

### E89 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Mental demand, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E89_1 | main | Figure 11, row mental demand, high NFC, explanation | Unadjusted mean |  | 2.95 |  |  | 2.86 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, high NFC, explanation: 2.86” |  |

*Why E89_1 is the main estimate:* Main figure displaying subjective results.

### E90 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Mental demand, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E90_1 | main | Figure 11, row mental demand, low NFC, explanation | Unadjusted mean |  | 2.95 |  |  | 2.86 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, low NFC, explanation: 2.86” |  |

*Why E90_1 is the main estimate:* Main figure displaying subjective results.

### E91 — In Experiment 2, Accuracy versus Learning on Mental demand, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_1 | main | Figure 11, row mental demand, high NFC, accuracy | Unadjusted mean |  | 2.96 |  |  | 2.91 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, high NFC, accuracy: 2.91” |  |

*Why E91_1 is the main estimate:* Main figure displaying subjective results.

### E92 — In Experiment 2, Accuracy versus Learning on Mental demand, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_1 | main | Figure 11, row mental demand, low NFC, accuracy | Unadjusted mean |  | 3.02 |  |  | 2.95 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, low NFC, accuracy: 2.95” |  |

*Why E92_1 is the main estimate:* Main figure displaying subjective results.

### E93 — In Experiment 2, Accuracy versus Combined on Mental demand, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E93_1 | main | Figure 11, row mental demand, high NFC, accuracy | Unadjusted mean |  | 2.97 |  |  | 2.91 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, high NFC, accuracy: 2.91” |  |

*Why E93_1 is the main estimate:* Main figure displaying subjective results.

### E94 — In Experiment 2, Accuracy versus Combined on Mental demand, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E94_1 | main | Figure 11, row mental demand, low NFC, accuracy | Unadjusted mean |  | 3.03 |  |  | 2.95 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, low NFC, accuracy: 2.95” |  |

*Why E94_1 is the main estimate:* Main figure displaying subjective results.

### E95 — In Experiment 2, Combined versus Learning on Mental demand, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E95_1 | main | Figure 11, row mental demand, high NFC, combined | Unadjusted mean |  | 2.96 |  |  | 2.97 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, high NFC, combined: 2.97” |  |

*Why E95_1 is the main estimate:* Main figure displaying subjective results.

### E96 — In Experiment 2, Combined versus Learning on Mental demand, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E96_1 | main | Figure 11, row mental demand, low NFC, combined | Unadjusted mean |  | 3.02 |  |  | 3.03 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “mental demand, low NFC, combined: 3.03” |  |

*Why E96_1 is the main estimate:* Main figure displaying subjective results.

### E97 — In Experiment 2, Accuracy versus Baseline 1, SXAI on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E97_1 | main | Figure 11, row trust, high NFC, accuracy | Unadjusted mean |  | 3.26 |  |  | 3.51 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, high NFC, accuracy: 3.51” |  |

*Why E97_1 is the main estimate:* Main figure displaying subjective results.

### E98 — In Experiment 2, Accuracy versus Baseline 1, SXAI on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E98_1 | main | Figure 11, row trust, low NFC, accuracy | Unadjusted mean |  | 3.11 |  |  | 3.37 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, low NFC, accuracy: 3.37” |  |

*Why E98_1 is the main estimate:* Main figure displaying subjective results.

### E99 — In Experiment 2, Combined versus Baseline 1, SXAI on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E99_1 | main | Figure 11, row trust, high NFC, combined | Unadjusted mean |  | 3.26 |  |  | 3.24 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, high NFC, combined: 3.24” |  |

*Why E99_1 is the main estimate:* Main figure displaying subjective results.

### E100 — In Experiment 2, Combined versus Baseline 1, SXAI on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E100_1 | main | Figure 11, row trust, low NFC, combined | Unadjusted mean |  | 3.11 |  |  | 3.45 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, low NFC, combined: 3.45” |  |

*Why E100_1 is the main estimate:* Main figure displaying subjective results.

### E101 — In Experiment 2, Learning versus Baseline 1, SXAI on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E101_1 | main | Figure 11, row trust, high NFC, learning | Unadjusted mean |  | 3.26 |  |  | 3.23 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, high NFC, learning: 3.23” |  |

*Why E101_1 is the main estimate:* Main figure displaying subjective results.

### E102 — In Experiment 2, Learning versus Baseline 1, SXAI on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E102_1 | main | Figure 11, row trust, low NFC, learning | Unadjusted mean |  | 3.11 |  |  | 3.57 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, low NFC, learning: 3.57” |  |

*Why E102_1 is the main estimate:* Main figure displaying subjective results.

### E103 — In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E103_1 | main | Figure 11, row trust, high NFC, random | Unadjusted mean |  | 3.26 |  |  | 3.43 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, high NFC, random: 3.43” |  |

*Why E103_1 is the main estimate:* Main figure displaying subjective results.

### E104 — In Experiment 2, Baseline 3, random policy versus Baseline 1, SXAI on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E104_1 | main | Figure 11, row trust, low NFC, random | Unadjusted mean |  | 3.11 |  |  | 3.43 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, low NFC, random: 3.43” |  |

*Why E104_1 is the main estimate:* Main figure displaying subjective results.

### E105 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E105_1 | main | Figure 11, row trust, high NFC, explanation | Unadjusted mean |  | 3.26 |  |  | 3.36 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, high NFC, explanation: 3.36” |  |

*Why E105_1 is the main estimate:* Main figure displaying subjective results.

### E106 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E106_1 | main | Figure 11, row trust, low NFC, explanation | Unadjusted mean |  | 3.11 |  |  | 3.54 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “NFC explanation” |  |

*Why E106_1 is the main estimate:* Main figure displaying subjective results.

### E107 — In Experiment 2, Accuracy versus Learning on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E107_1 | main | Figure 11, row trust, high NFC, accuracy | Unadjusted mean |  | 3.23 |  |  | 3.51 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, high NFC, accuracy: 3.51” |  |

*Why E107_1 is the main estimate:* Main figure displaying subjective results.

### E108 — In Experiment 2, Accuracy versus Learning on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E108_1 | main | Figure 11, row trust, low NFC, accuracy | Unadjusted mean |  | 3.57 |  |  | 3.37 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, low NFC, accuracy: 3.37” |  |

*Why E108_1 is the main estimate:* Main figure displaying subjective results.

### E109 — In Experiment 2, Accuracy versus Combined on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E109_1 | main | Figure 11, row trust, high NFC, accuracy | Unadjusted mean |  | 3.24 |  |  | 3.51 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, high NFC, accuracy: 3.51” |  |

*Why E109_1 is the main estimate:* Main figure displaying subjective results.

### E110 — In Experiment 2, Accuracy versus Combined on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E110_1 | main | Figure 11, row trust, low NFC, accuracy | Unadjusted mean |  | 3.45 |  |  | 3.37 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, low NFC, accuracy: 3.37” |  |

*Why E110_1 is the main estimate:* Main figure displaying subjective results.

### E111 — In Experiment 2, Combined versus Learning on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E111_1 | main | Figure 11, row trust, high NFC, combined | Unadjusted mean |  | 3.23 |  |  | 3.24 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, high NFC, combined: 3.24” |  |

*Why E111_1 is the main estimate:* Main figure displaying subjective results.

### E112 — In Experiment 2, Combined versus Learning on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E112_1 | main | Figure 11, row trust, low NFC, combined | Unadjusted mean |  | 3.57 |  |  | 3.45 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “trust, low NFC, combined: 3.45” |  |

*Why E112_1 is the main estimate:* Main figure displaying subjective results.

### E113 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Overreliance, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E113_1 | main | Figure 9, row overreliance, high NFC, explanation | Unadjusted mean |  | 0.56 |  |  | 0.67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “overreliance, high NFC, explanation: 0.67” |  |

*Why E113_1 is the main estimate:* Main figure displaying overreliance results.

### E114 — In Experiment 2, Baseline 2, explanation only versus Baseline 1, SXAI on Overreliance, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E114_1 | main | Figure 9, row overreliance, low NFC, explanation | Unadjusted mean |  | 0.59 |  |  | 0.76 |  |  |  |  |  |  |  |  | 0.04 |  | F1,163.3 = 4.48 |  | p. 16 ✓ “overreliance, low NFC, explanation: 0.76” | p. 17 ✓ “But they also overrelied significantly more on AI when interacting with the explanation policy compared to the SXAI policy (F1,163.3 = 4.48, p = .04).” |

*Why E114_1 is the main estimate:* Main figure displaying overreliance results.

### Estimands without a number

- E3: Figure 6 caption indicates SXAI means are plotted for immediate accuracy, but they are missing from the transcription, and the text provides no statistics for this specific comparison.
- E4: Figure 6 caption indicates SXAI means are plotted for immediate accuracy, but they are missing from the transcription, and the text provides no statistics for this specific comparison.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, all rows: Effect of policies on distal learning tasks (outcome not listed)
- Figure 6, learning panel: Effect of policies on distal learning tasks (outcome not listed)
- Figure 9, overreliance overall means: Main effect of assistance type on overreliance without NFC split
- Figure 9, learning means by policy: Effect of policies on distal learning tasks (outcome not listed)
- Figure 9, correlation: Correlation between learning and overreliance
- Figure 10, learning panel: Effect of policies on distal learning tasks (outcome not listed)
- Figure 8, all correlations: Correlations between subjective and objective measures
- Figure 12, all correlations: Correlations between subjective and objective measures
- Figure 5, chi-square stats: Randomization tests for policy distribution differences
- Figure 4, all distributions: Distributions of types of AI assistance selected by optimal policies
- Figure 13, all distributions: Distributions of types of AI assistance by AI correctness for accuracy policy
- Figure 14, all distributions: Distributions of types of AI assistance by AI correctness for learning policy
- Figure 15, all distributions: Distributions of types of AI assistance for the three policies

*Pass c was asked in 3 request(s) of 40, 40, 34 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 8 ✓) |
| research_design | "online_rct" (p. 8 ✓) |
| identification_strategy | "random_assignment" (p. 10 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 8 ✓) |
| period_start_year | 2023 (p. 23 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 23 ✓) |
| period_end_month | 11 |
| sample_size | 964 (p. 15 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 8 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["other"] [proposed: human learning] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper includes two experiments. The sample size is derived from Experiment 2, the largest qualification study." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "exercise recommendation task" |
| task_label | "analytical_problem_solving" (p. 5 ✓) |
| soc_major_group | "29" (p. 5 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Experiment 1." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Baseline, SXAI" |
| is_baseline | true |
| control_type | "other_ai" (p. 11 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 102 (p. 23 ✓) |
| arm_description | "Participants were presented with AI recommendations and explanations in each question." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "simulated AI system" (p. 11 ✓) |
| ai_role | "ai_advice" (p. 11 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Accuracy" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 99 (p. 23 ✓) |
| arm_description | "Participants interacted with the policy optimized for immediate accuracy for their NFC group." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "simulated AI system" (p. 11 ✓) |
| ai_role | "ai_advice" (p. 11 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Learning" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 115 (p. 23 ✓) |
| arm_description | "Participants interacted with the policy optimized for learning for their NFC group." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "simulated AI system" (p. 11 ✓) |
| ai_role | "ai_advice" (p. 11 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "AI alone" |
| is_baseline | true |
| control_type | "ai_alone" (p. 11 ✓) |
| sample_population | "simulated AI system" (p. 11 ✓) |
| sample_population_type | "ai_alone" (p. 11 ✓) |
| sample_expertise | "not_applicable" (p. 11 ✓) |
| sample_representativeness | "not_applicable" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "The simulated AI system had an overall accuracy of 71.4%" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "simulated AI system" (p. 11 ✓) |
| ai_role | "ai_only" (p. 11 ✓) |
| ai_use_required | "not_stated" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "exercise recommendation task" |
| task_label | "analytical_problem_solving" (p. 5 ✓) |
| soc_major_group | "29" (p. 5 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Experiment 2. Contains more baselines and test blocks." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Baseline 1, SXAI" |
| is_baseline | true |
| control_type | "other_ai" (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 146 (p. 23 ✓) |
| arm_description | "Participants were presented with AI recommendations and explanations in each question." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "simulated AI system" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Baseline 2, explanation only" |
| is_baseline | true |
| control_type | "other_ai" (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 160 (p. 23 ✓) |
| arm_description | "Participants received explanation only as assistance for every question" (p. 15 ✓) |
| arm_notes | null |
| ai_model | "simulated AI system" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Baseline 3, random policy" |
| is_baseline | true |
| control_type | "other_ai" (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 166 (p. 23 ✓) |
| arm_description | "Participants were randomly provided one of four types of assistance for each question." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "simulated AI system" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Accuracy" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 161 (p. 23 ✓) |
| arm_description | "Participants interacted with the policy optimized for immediate accuracy." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "simulated AI system" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Learning" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 159 (p. 23 ✓) |
| arm_description | "Participants interacted with the policy optimized for distal benefits." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "simulated AI system" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Combined" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 172 (p. 23 ✓) |
| arm_description | "Participants interacted with a policy that was optimized for both immediate accuracy and learning." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "simulated AI system" (p. 15 ✓) |
| ai_role | "ai_advice" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "AI alone" |
| is_baseline | true |
| control_type | "ai_alone" (p. 15 ✓) |
| sample_population | "simulated AI system" (p. 15 ✓) |
| sample_population_type | "ai_alone" (p. 15 ✓) |
| sample_expertise | "not_applicable" (p. 15 ✓) |
| sample_representativeness | "not_applicable" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "The simulated AI system had an overall accuracy of 73.33%" (p. 15 ✓) |
| arm_notes | null |
| ai_model | "simulated AI system" (p. 15 ✓) |
| ai_role | "ai_only" (p. 15 ✓) |
| ai_use_required | "not_stated" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

## The assembled record and its checks

2 task(s), 11 arm(s), 168 result row(s) (54 reference-arm rows, 166 marked main). Quotes found: 454/454.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Immediate accuracy | high NFC |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Immediate accuracy | high NFC |  | main | ✓ |  |  |  |  |  | 0.0003 | text |
| T1 | C |  | Immediate accuracy | low NFC |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Immediate accuracy | low NFC |  | main | ✓ |  |  |  |  |  | 0.01 | text |
| T1 | T2 |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.67 |  |  |  |  | Figure 6, panel immediate accuracy, col high NFC |
| T1 | T1 | T2 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.66 |  |  |  | p < .0001 | Figure 6, panel immediate accuracy, col high NFC |
| T1 | T2 |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.65 |  |  |  |  | Figure 6, panel immediate accuracy, col low NFC |
| T1 | T1 | T2 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.68 |  |  |  | n.s. | Figure 6, panel immediate accuracy, col low NFC |
| T1 | C2 |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.714 |  |  |  |  | text |
| T1 | T1 | C2 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.75 |  |  |  | 0.006 | text |
| T1 | C |  | Perceived learning | high NFC |  | reference | ✓ |  | 3.66 |  |  |  |  | Figure 7, panel perceived learning, col high NFC |
| T1 | T1 | C | Perceived learning | high NFC |  | main | ✓ |  | 3.68 |  |  |  |  | Figure 7, panel perceived learning, col high NFC |
| T1 | C |  | Perceived learning | low NFC |  | reference | ✓ |  | 3.33 |  |  |  |  | Figure 7, panel perceived learning, col low NFC |
| T1 | T1 | C | Perceived learning | low NFC |  | main | ✓ |  | 3.31 |  |  |  |  | Figure 7, panel perceived learning, col low NFC |
| T1 | T2 | C | Perceived learning | high NFC |  | main | ✓ |  | 3.48 |  |  |  |  | Figure 7, panel perceived learning, col high NFC |
| T1 | T2 | C | Perceived learning | low NFC |  | main | ✓ |  | 3.56 |  |  |  |  | Figure 7, panel perceived learning, col low NFC |
| T1 | T2 |  | Perceived learning | high NFC |  | reference | ✓ |  | 3.48 |  |  |  |  | Figure 7, panel perceived learning, col high NFC |
| T1 | T1 | T2 | Perceived learning | high NFC |  | main | ✓ |  | 3.68 |  |  |  |  | Figure 7, panel perceived learning, col high NFC |
| T1 | T2 |  | Perceived learning | low NFC |  | reference | ✓ |  | 3.56 |  |  |  |  | Figure 7, panel perceived learning, col low NFC |
| T1 | T1 | T2 | Perceived learning | low NFC |  | main | ✓ |  | 3.31 |  |  |  |  | Figure 7, panel perceived learning, col low NFC |
| T1 | C |  | Task enjoyment | high NFC |  | reference | ✓ |  | 3.54 |  |  |  |  | Figure 7, panel enjoyed task, col high NFC |
| T1 | T1 | C | Task enjoyment | high NFC |  | main | ✓ |  | 3.62 |  |  |  |  | Figure 7, panel enjoyed task, col high NFC |
| T1 | C |  | Task enjoyment | low NFC |  | reference | ✓ |  | 3.33 |  |  |  |  | Figure 7, panel enjoyed task, col low NFC |
| T1 | T1 | C | Task enjoyment | low NFC |  | main | ✓ |  | 3.35 |  |  |  |  | Figure 7, panel enjoyed task, col low NFC |
| T1 | T2 | C | Task enjoyment | high NFC |  | main | ✓ |  | 3.35 |  |  |  |  | Figure 7, panel enjoyed task, col high NFC |
| T1 | T2 | C | Task enjoyment | low NFC |  | main | ✓ |  | 3.5 |  |  |  |  | Figure 7, panel enjoyed task, col low NFC |
| T1 | T2 |  | Task enjoyment | high NFC |  | reference | ✓ |  | 3.35 |  |  |  |  | Figure 7, panel enjoyed task, col high NFC |
| T1 | T1 | T2 | Task enjoyment | high NFC |  | main | ✓ |  | 3.62 |  |  |  |  | Figure 7, panel enjoyed task, col high NFC |
| T1 | T2 |  | Task enjoyment | low NFC |  | reference | ✓ |  | 3.5 |  |  |  |  | Figure 7, panel enjoyed task, col low NFC |
| T1 | T1 | T2 | Task enjoyment | low NFC |  | main | ✓ |  | 3.35 |  |  |  |  | Figure 7, panel enjoyed task, col low NFC |
| T1 | C |  | Mental demand | high NFC |  | reference | ✓ |  | 3.08 |  |  |  |  | Figure 7, panel mental demand, col high NFC |
| T1 | T1 | C | Mental demand | high NFC |  | main | ✓ |  | 2.94 |  |  |  |  | Figure 7, panel mental demand, col high NFC |
| T1 | C |  | Mental demand | low NFC |  | reference | ✓ |  | 2.98 |  |  |  |  | Figure 7, panel mental demand, col low NFC |
| T1 | T1 | C | Mental demand | low NFC |  | main | ✓ |  | 2.88 |  |  |  |  | Figure 7, panel mental demand, col low NFC |
| T1 | T2 | C | Mental demand | high NFC |  | main | ✓ |  | 2.79 |  |  |  |  | Figure 7, panel mental demand, col high NFC |
| T1 | T2 | C | Mental demand | low NFC |  | main | ✓ |  | 2.9 |  |  |  |  | Figure 7, panel mental demand, col low NFC |
| T1 | T2 |  | Mental demand | high NFC |  | reference | ✓ |  | 2.79 |  |  |  |  | Figure 7, panel mental demand, col high NFC |
| T1 | T1 | T2 | Mental demand | high NFC |  | main | ✓ |  | 2.94 |  |  |  |  | Figure 7, panel mental demand, col high NFC |
| T1 | T2 |  | Mental demand | low NFC |  | reference | ✓ |  | 2.9 |  |  |  |  | Figure 7, panel mental demand, col low NFC |
| T1 | T1 | T2 | Mental demand | low NFC |  | main | ✓ |  | 2.88 |  |  |  |  | Figure 7, panel mental demand, col low NFC |
| T1 | C |  | Trust | high NFC |  | reference | ✓ |  | 3.19 |  |  |  |  | Figure 7, panel trust, col high NFC |
| T1 | T1 | C | Trust | high NFC |  | main | ✓ |  | 3.76 |  |  |  |  | Figure 7, panel trust, col high NFC |
| T1 | C |  | Trust | low NFC |  | reference | ✓ |  | 3.09 |  |  |  |  | Figure 7, panel trust, col low NFC |
| T1 | T1 | C | Trust | low NFC |  | main | ✓ |  | 3.51 |  |  |  |  | Figure 7, panel trust, col low NFC |
| T1 | T2 | C | Trust | high NFC |  | main | ✓ |  | 3.35 |  |  |  |  | Figure 7, panel trust, col high NFC |
| T1 | T2 | C | Trust | low NFC |  | main | ✓ |  | 3.56 |  |  |  |  | Figure 7, panel trust, col low NFC |
| T1 | T2 |  | Trust | high NFC |  | reference | ✓ |  | 3.35 |  |  |  |  | Figure 7, panel trust, col high NFC |
| T1 | T1 | T2 | Trust | high NFC |  | main | ✓ |  | 3.76 |  |  |  |  | Figure 7, panel trust, col high NFC |
| T1 | T2 |  | Trust | low NFC |  | reference | ✓ |  | 3.56 |  |  |  |  | Figure 7, panel trust, col low NFC |
| T1 | T1 | T2 | Trust | low NFC |  | main | ✓ |  | 3.51 |  |  |  |  | Figure 7, panel trust, col low NFC |
| T2 | C3 |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.69 |  |  |  |  | Figure 10, panel immediate accuracy, col high NFC |
| T2 | T3 | C3 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.75 |  |  |  |  | Figure 10, panel immediate accuracy, col high NFC |
| T2 | C3 |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.67 |  |  |  |  | Figure 10, panel immediate accuracy, col low NFC |
| T2 | T3 | C3 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.77 |  |  |  |  | Figure 10, panel immediate accuracy, col low NFC |
| T2 | T5 | C3 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.72 |  |  |  |  | Figure 10, panel immediate accuracy, col high NFC |
| T2 | T5 | C3 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.73 |  |  |  |  | Figure 10, panel immediate accuracy, col low NFC |
| T2 | T4 | C3 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.67 |  |  |  |  | Figure 10, panel immediate accuracy, col high NFC |
| T2 | T4 | C3 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.68 |  |  |  |  | Figure 10, panel immediate accuracy, col low NFC |
| T2 | C5 | C3 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.68 |  |  |  |  | Figure 10, panel immediate accuracy, col high NFC |
| T2 | C5 | C3 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.68 |  |  |  |  | Figure 10, panel immediate accuracy, col low NFC |
| T2 | C4 | C3 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.69 |  |  |  |  | Figure 10, panel immediate accuracy, col high NFC |
| T2 | C4 | C3 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.7 |  |  |  |  | Figure 10, panel immediate accuracy, col low NFC, row explanation |
| T2 | T4 |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.67 |  |  |  |  | Figure 10, panel immediate accuracy, col high NFC, row accuracy |
| T2 | T3 | T4 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.75 |  |  |  |  | Figure 10, panel immediate accuracy, col high NFC, row accuracy |
| T2 | T4 |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.68 |  |  |  |  | Figure 10, panel immediate accuracy, col low NFC, row accuracy |
| T2 | T3 | T4 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.77 |  |  |  |  | Figure 10, panel immediate accuracy, col low NFC, row accuracy |
| T2 | T5 |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.72 |  |  |  |  | text |
| T2 | T3 | T5 | Immediate accuracy | high NFC |  | main | ✓ |  |  |  | .08 |  |  | text |
| T2 | T3 | T5 | Immediate accuracy | high NFC |  | supporting |  |  | 0.75 |  |  |  |  | Figure 10, panel immediate accuracy, col high NFC, row accuracy |
| T2 | T5 |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.73 |  |  |  |  | text |
| T2 | T3 | T5 | Immediate accuracy | low NFC |  | main | ✓ |  |  |  | .10 |  |  | text |
| T2 | T3 | T5 | Immediate accuracy | low NFC |  | supporting |  |  | 0.77 |  |  |  |  | Figure 10, panel immediate accuracy, col low NFC, row accuracy |
| T2 | T5 | T4 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.72 |  |  |  |  | Figure 10, panel immediate accuracy, col high NFC, row combined |
| T2 | T5 | T4 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.73 |  |  |  |  | Figure 10, panel immediate accuracy, col low NFC, row combined |
| T2 | C6 |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.73 |  |  |  |  | text |
| T2 | T3 | C6 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.77 |  |  |  | 0.01 | text |
| T2 | C3 |  | Perceived learning | high NFC |  | reference | ✓ |  | 3.56 |  |  |  |  | Figure 11, panel perceived learning, col high NFC, row accuracy |
| T2 | T3 | C3 | Perceived learning | high NFC |  | main | ✓ |  | 3.92 |  |  |  |  | Figure 11, panel perceived learning, col high NFC, row accuracy |
| T2 | C3 |  | Perceived learning | low NFC |  | reference | ✓ |  | 3.49 |  |  |  |  | Figure 11, panel perceived learning, col low NFC, row accuracy |
| T2 | T3 | C3 | Perceived learning | low NFC |  | main | ✓ |  | 3.56 |  |  |  |  | Figure 11, panel perceived learning, col low NFC, row accuracy |
| T2 | T5 | C3 | Perceived learning | high NFC |  | main | ✓ |  | 3.9 |  |  |  |  | Figure 11, panel perceived learning, col high NFC, row combined |
| T2 | T5 | C3 | Perceived learning | low NFC |  | main | ✓ |  | 3.69 |  |  |  |  | Figure 11, panel perceived learning, col low NFC, row combined |
| T2 | T4 | C3 | Perceived learning | high NFC |  | main | ✓ |  | 3.47 |  |  |  |  | Figure 11, panel perceived learning, col high NFC, row learning |
| T2 | T4 | C3 | Perceived learning | low NFC |  | main | ✓ |  | 3.42 |  |  |  |  | Figure 11, panel perceived learning, col low NFC, row learning |
| T2 | C5 | C3 | Perceived learning | high NFC |  | main | ✓ |  | 3.52 |  |  |  |  | Figure 11, panel perceived learning, col high NFC, row random |
| T2 | C5 | C3 | Perceived learning | low NFC |  | main | ✓ |  | 3.32 |  |  |  |  | Figure 11, panel perceived learning, col low NFC, row random |
| T2 | C4 | C3 | Perceived learning | high NFC |  | main | ✓ |  | 3.71 |  |  |  |  | Figure 11, panel perceived learning, col high NFC, row explanation |
| T2 | C4 | C3 | Perceived learning | low NFC |  | main | ✓ |  | 3.55 |  |  |  |  | Figure 11, panel perceived learning, col low NFC, row explanation |
| T2 | T4 |  | Perceived learning | high NFC |  | reference | ✓ |  | 3.47 |  |  |  |  | Figure 11, panel perceived learning, col high NFC, row accuracy |
| T2 | T3 | T4 | Perceived learning | high NFC |  | main | ✓ |  | 3.92 |  |  |  |  | Figure 11, panel perceived learning, col high NFC, row accuracy |
| T2 | T4 |  | Perceived learning | low NFC |  | reference | ✓ |  | 3.42 |  |  |  |  | Figure 11, panel perceived learning, col low NFC, row accuracy |
| T2 | T3 | T4 | Perceived learning | low NFC |  | main | ✓ |  | 3.56 |  |  |  |  | Figure 11, panel perceived learning, col low NFC, row accuracy |
| T2 | T5 |  | Perceived learning | high NFC |  | reference | ✓ |  | 3.9 |  |  |  |  | Figure 11, panel perceived learning, col high NFC, row accuracy |
| T2 | T3 | T5 | Perceived learning | high NFC |  | main | ✓ |  | 3.92 |  |  |  |  | Figure 11, panel perceived learning, col high NFC, row accuracy |
| T2 | T5 |  | Perceived learning | low NFC |  | reference | ✓ |  | 3.69 |  |  |  |  | Figure 11, panel perceived learning, col low NFC, row accuracy |
| T2 | T3 | T5 | Perceived learning | low NFC |  | main | ✓ |  | 3.56 |  |  |  |  | Figure 11, panel perceived learning, col low NFC, row accuracy |
| T2 | T5 | T4 | Perceived learning | high NFC |  | main | ✓ |  | 3.9 |  |  |  |  | Figure 11, panel perceived learning, col high NFC, row combined |
| T2 | T5 | T4 | Perceived learning | low NFC |  | main | ✓ |  | 3.69 |  |  |  |  | Figure 11, panel perceived learning, col low NFC, row combined |
| T2 | C3 |  | Task enjoyment | high NFC |  | reference | ✓ |  | 3.8 |  |  |  |  | Figure 11, panel enjoyed task, col high NFC, row accuracy |
| T2 | T3 | C3 | Task enjoyment | high NFC |  | main | ✓ |  | 3.88 |  |  |  |  | Figure 11, panel enjoyed task, col high NFC, row accuracy |
| T2 | C3 |  | Task enjoyment | low NFC |  | reference | ✓ |  | 3.55 |  |  |  |  | Figure 11, panel enjoyed task, col low NFC, row accuracy |
| T2 | T3 | C3 | Task enjoyment | low NFC |  | main | ✓ |  | 3.67 |  |  |  |  | Figure 11, panel enjoyed task, col low NFC, row accuracy |
| T2 | T5 | C3 | Task enjoyment | high NFC |  | main | ✓ |  | 3.76 |  |  |  |  | Figure 11, panel enjoyed task, col high NFC, row combined |
| T2 | T5 | C3 | Task enjoyment | low NFC |  | main | ✓ |  | 3.69 |  |  |  |  | Figure 11, panel enjoyed task, col low NFC, row combined |
| T2 | T4 | C3 | Task enjoyment | high NFC |  | main | ✓ |  | 3.69 |  |  |  |  | Figure 11, panel enjoyed task, col high NFC, row learning |
| T2 | T4 | C3 | Task enjoyment | low NFC |  | main | ✓ |  | 3.4 |  |  |  |  | Figure 11, panel enjoyed task, col low NFC, row learning |
| T2 | C5 | C3 | Task enjoyment | high NFC |  | main | ✓ |  | 3.77 |  |  |  |  | Figure 11, panel enjoyed task, col high NFC, row random |
| T2 | C5 | C3 | Task enjoyment | low NFC |  | main | ✓ |  | 3.42 |  |  |  |  | Figure 11, panel enjoyed task, col low NFC, row random |
| T2 | C4 | C3 | Task enjoyment | high NFC |  | main | ✓ |  | 3.74 |  |  |  |  | Figure 11, panel enjoyed task, col high NFC, row explanation |
| T2 | C4 | C3 | Task enjoyment | low NFC |  | main | ✓ |  | 3.63 |  |  |  |  | Figure 11, panel enjoyed task, col low NFC, row explanation |
| T2 | T4 |  | Task enjoyment | high NFC |  | reference | ✓ |  | 3.69 |  |  |  |  | Figure 11, panel enjoyed task, col high NFC, row accuracy |
| T2 | T3 | T4 | Task enjoyment | high NFC |  | main | ✓ |  | 3.88 |  |  |  |  | Figure 11, panel enjoyed task, col high NFC, row accuracy |
| T2 | T4 |  | Task enjoyment | low NFC |  | reference | ✓ |  | 3.4 |  |  |  |  | Figure 11, panel enjoyed task, col low NFC, row accuracy |
| T2 | T3 | T4 | Task enjoyment | low NFC |  | main | ✓ |  | 3.67 |  |  |  |  | Figure 11, panel enjoyed task, col low NFC, row accuracy |
| T2 | T5 |  | Task enjoyment | high NFC |  | reference | ✓ |  | 3.76 |  |  |  |  | Figure 11, panel enjoyed task, col high NFC, row accuracy |
| T2 | T3 | T5 | Task enjoyment | high NFC |  | main | ✓ |  | 3.88 |  |  |  |  | Figure 11, panel enjoyed task, col high NFC, row accuracy |
| T2 | T5 |  | Task enjoyment | low NFC |  | reference | ✓ |  | 3.69 |  |  |  |  | Figure 11, panel enjoyed task, col low NFC, row accuracy |
| T2 | T3 | T5 | Task enjoyment | low NFC |  | main | ✓ |  | 3.67 |  |  |  |  | Figure 11, panel enjoyed task, col low NFC, row accuracy |
| T2 | T5 | T4 | Task enjoyment | high NFC |  | main | ✓ |  | 3.76 |  |  |  |  | Figure 11, panel enjoyed task, col high NFC, row combined |
| T2 | T5 | T4 | Task enjoyment | low NFC |  | main | ✓ |  | 3.69 |  |  |  |  | Figure 11, panel enjoyed task, col low NFC, row combined |
| T2 | C3 |  | Mental demand | high NFC |  | reference | ✓ |  | 2.95 |  |  |  |  | Figure 11, row mental demand, high NFC, accuracy |
| T2 | T3 | C3 | Mental demand | high NFC |  | main | ✓ |  | 2.91 |  |  |  |  | Figure 11, row mental demand, high NFC, accuracy |
| T2 | C3 |  | Mental demand | low NFC |  | reference | ✓ |  | 2.95 |  |  |  |  | Figure 11, row mental demand, low NFC, accuracy |
| T2 | T3 | C3 | Mental demand | low NFC |  | main | ✓ |  | 2.95 |  |  |  |  | Figure 11, row mental demand, low NFC, accuracy |
| T2 | T5 | C3 | Mental demand | high NFC |  | main | ✓ |  | 2.97 |  |  |  |  | Figure 11, row mental demand, high NFC, combined |
| T2 | T5 | C3 | Mental demand | low NFC |  | main | ✓ |  | 3.03 |  |  |  |  | Figure 11, row mental demand, low NFC, combined |
| T2 | T4 | C3 | Mental demand | high NFC |  | main | ✓ |  | 2.96 |  |  |  |  | Figure 11, row mental demand, high NFC, learning |
| T2 | T4 | C3 | Mental demand | low NFC |  | main | ✓ |  | 3.02 |  |  |  |  | Figure 11, row mental demand, low NFC, learning |
| T2 | C5 | C3 | Mental demand | high NFC |  | main | ✓ |  | 3.02 |  |  |  |  | Figure 11, row mental demand, high NFC, random |
| T2 | C5 | C3 | Mental demand | low NFC |  | main | ✓ |  | 3.03 |  |  |  |  | Figure 11, row mental demand, low NFC, random |
| T2 | C4 | C3 | Mental demand | high NFC |  | main | ✓ |  | 2.86 |  |  |  |  | Figure 11, row mental demand, high NFC, explanation |
| T2 | C4 | C3 | Mental demand | low NFC |  | main | ✓ |  | 2.86 |  |  |  |  | Figure 11, row mental demand, low NFC, explanation |
| T2 | T4 |  | Mental demand | high NFC |  | reference | ✓ |  | 2.96 |  |  |  |  | Figure 11, row mental demand, high NFC, accuracy |
| T2 | T3 | T4 | Mental demand | high NFC |  | main | ✓ |  | 2.91 |  |  |  |  | Figure 11, row mental demand, high NFC, accuracy |
| T2 | T4 |  | Mental demand | low NFC |  | reference | ✓ |  | 3.02 |  |  |  |  | Figure 11, row mental demand, low NFC, accuracy |
| T2 | T3 | T4 | Mental demand | low NFC |  | main | ✓ |  | 2.95 |  |  |  |  | Figure 11, row mental demand, low NFC, accuracy |
| T2 | T5 |  | Mental demand | high NFC |  | reference | ✓ |  | 2.97 |  |  |  |  | Figure 11, row mental demand, high NFC, accuracy |
| T2 | T3 | T5 | Mental demand | high NFC |  | main | ✓ |  | 2.91 |  |  |  |  | Figure 11, row mental demand, high NFC, accuracy |
| T2 | T5 |  | Mental demand | low NFC |  | reference | ✓ |  | 3.03 |  |  |  |  | Figure 11, row mental demand, low NFC, accuracy |
| T2 | T3 | T5 | Mental demand | low NFC |  | main | ✓ |  | 2.95 |  |  |  |  | Figure 11, row mental demand, low NFC, accuracy |
| T2 | T5 | T4 | Mental demand | high NFC |  | main | ✓ |  | 2.97 |  |  |  |  | Figure 11, row mental demand, high NFC, combined |
| T2 | T5 | T4 | Mental demand | low NFC |  | main | ✓ |  | 3.03 |  |  |  |  | Figure 11, row mental demand, low NFC, combined |
| T2 | C3 |  | Trust | high NFC |  | reference | ✓ |  | 3.26 |  |  |  |  | Figure 11, row trust, high NFC, accuracy |
| T2 | T3 | C3 | Trust | high NFC |  | main | ✓ |  | 3.51 |  |  |  |  | Figure 11, row trust, high NFC, accuracy |
| T2 | C3 |  | Trust | low NFC |  | reference | ✓ |  | 3.11 |  |  |  |  | Figure 11, row trust, low NFC, accuracy |
| T2 | T3 | C3 | Trust | low NFC |  | main | ✓ |  | 3.37 |  |  |  |  | Figure 11, row trust, low NFC, accuracy |
| T2 | T5 | C3 | Trust | high NFC |  | main | ✓ |  | 3.24 |  |  |  |  | Figure 11, row trust, high NFC, combined |
| T2 | T5 | C3 | Trust | low NFC |  | main | ✓ |  | 3.45 |  |  |  |  | Figure 11, row trust, low NFC, combined |
| T2 | T4 | C3 | Trust | high NFC |  | main | ✓ |  | 3.23 |  |  |  |  | Figure 11, row trust, high NFC, learning |
| T2 | T4 | C3 | Trust | low NFC |  | main | ✓ |  | 3.57 |  |  |  |  | Figure 11, row trust, low NFC, learning |
| T2 | C5 | C3 | Trust | high NFC |  | main | ✓ |  | 3.43 |  |  |  |  | Figure 11, row trust, high NFC, random |
| T2 | C5 | C3 | Trust | low NFC |  | main | ✓ |  | 3.43 |  |  |  |  | Figure 11, row trust, low NFC, random |
| T2 | C4 | C3 | Trust | high NFC |  | main | ✓ |  | 3.36 |  |  |  |  | Figure 11, row trust, high NFC, explanation |
| T2 | C4 | C3 | Trust | low NFC |  | main | ✓ |  | 3.54 |  |  |  |  | Figure 11, row trust, low NFC, explanation |
| T2 | T4 |  | Trust | high NFC |  | reference | ✓ |  | 3.23 |  |  |  |  | Figure 11, row trust, high NFC, accuracy |
| T2 | T3 | T4 | Trust | high NFC |  | main | ✓ |  | 3.51 |  |  |  |  | Figure 11, row trust, high NFC, accuracy |
| T2 | T4 |  | Trust | low NFC |  | reference | ✓ |  | 3.57 |  |  |  |  | Figure 11, row trust, low NFC, accuracy |
| T2 | T3 | T4 | Trust | low NFC |  | main | ✓ |  | 3.37 |  |  |  |  | Figure 11, row trust, low NFC, accuracy |
| T2 | T5 |  | Trust | high NFC |  | reference | ✓ |  | 3.24 |  |  |  |  | Figure 11, row trust, high NFC, accuracy |
| T2 | T3 | T5 | Trust | high NFC |  | main | ✓ |  | 3.51 |  |  |  |  | Figure 11, row trust, high NFC, accuracy |
| T2 | T5 |  | Trust | low NFC |  | reference | ✓ |  | 3.45 |  |  |  |  | Figure 11, row trust, low NFC, accuracy |
| T2 | T3 | T5 | Trust | low NFC |  | main | ✓ |  | 3.37 |  |  |  |  | Figure 11, row trust, low NFC, accuracy |
| T2 | T5 | T4 | Trust | high NFC |  | main | ✓ |  | 3.24 |  |  |  |  | Figure 11, row trust, high NFC, combined |
| T2 | T5 | T4 | Trust | low NFC |  | main | ✓ |  | 3.45 |  |  |  |  | Figure 11, row trust, low NFC, combined |
| T2 | C3 |  | Overreliance | high NFC |  | reference | ✓ |  | 0.56 |  |  |  |  | Figure 9, row overreliance, high NFC, explanation |
| T2 | C4 | C3 | Overreliance | high NFC |  | main | ✓ |  | 0.67 |  |  |  |  | Figure 9, row overreliance, high NFC, explanation |
| T2 | C3 |  | Overreliance | low NFC |  | reference | ✓ |  | 0.59 |  |  |  |  | Figure 9, row overreliance, low NFC, explanation |
| T2 | C4 | C3 | Overreliance | low NFC |  | main | ✓ |  | 0.76 |  |  |  | 0.04 | Figure 9, row overreliance, low NFC, explanation |

### Checks: 2 failing, 182 warnings

- **fail** `tasks[0].arms[3].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[1].arms[6].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **warn** `tasks[0].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T2']
- **warn** `tasks[1].arms` several_baselines: 4 reference arms and rows compared with a non-reference arm: ['T4', 'T5']
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O6
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C4 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C4 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C4 on O4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C4 on O5
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C4 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C4 on O6
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C5 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C5 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C5 on O4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C5 on O5
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C5 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C5 on O6
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C6 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C6 on O4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C6 on O5
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C6 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C6 on O6
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C3 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C4 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C4 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C4 on O4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C4 on O5
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C4 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C4 on O6
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C5 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C5 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C5 on O4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C5 on O5
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C5 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C5 on O6
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C6 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C6 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C6 on O4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C6 on O5
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C6 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C6 on O6
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C3 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C4 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C4 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C4 on O4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C4 on O5
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C4 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C4 on O6
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C5 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C5 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C5 on O4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C5 on O5
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C5 on O2
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 11 of 11; outcomes 6 of 6
- estimands: 114 in both runs, 0 only here, 0 only in r2
- estimates: 114 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 8/8, arms 86/88
- design cells over 0 runs and the primary: 106 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: ('other',) by 2 of 3 readings; also ('productivity', 'substitute_complement') (1)
- `tasks[0].arms[3].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[6].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
