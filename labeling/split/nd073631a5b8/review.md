# Split extraction, a trial — Offline Reinforcement Learning for Adaptive Support in AI-Assisted Decision-Making (nd073631a5b8)

Four passes run 2026-12-03 05:28 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 300,798 input and 100,857 output tokens, about $1.81. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment 1 Evaluation | Participants completed exercise prescription questions with AI assistance from three policies (SXAI, accuracy, learning). Learning was measured as a post-test and is excluded from outcomes. | 316 participants | p. 11 ✓ “participants completed a series of 33 questions, in which given a vignette about a fictitious character, they were tasked with selecting the optimal set of exercises about the character in question among two sets of exercises.” |
| T2 | Experiment 2 Evaluation | Participants completed exercise prescription questions with AI assistance from six policies (SXAI, explanation, random, accuracy, learning, combined). Learning was measured as a post-test and is excluded from outcomes. | 964 participants | p. 15 ✓ “We used the same task design as in experiment 1. In this experiment, participants were randomly assigned to one of the following conditions:” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | SXAI (Experiment 1) | presented with AI recommendations and explanations in each question | Participants in SXAI condition | 102 | p. 23 ✓ “SXAI: 102 (high: 59, low: 43)” | p. 11 ✓ “Baseline, SXAI. Participants were presented with AI recommendations and explanations in each question.” |
| T1 | T1 |  |  | accuracy policy (Experiment 1) | policy optimized for immediate accuracy | Participants in accuracy condition | 99 | p. 23 ✓ “accuracy: 99 (high: 50, low: 49)” | p. 11 ✓ “Accuracy. Participants interacted with the policy optimized for immediate accuracy for their NFC group.” |
| T2 | T1 |  |  | learning policy (Experiment 1) | policy optimized for learning | Participants in learning condition | 115 | p. 23 ✓ “learning: 115 (high: 63, low: 52)” | p. 11 ✓ “Learning. Participants interacted with the policy optimized for learning for their NFC group.” |
| C2 | T2 | yes | other_ai | SXAI (Experiment 2) | showing AI recommendation and explanation on each question | Participants in SXAI condition | 146 | p. 23 ✓ “SXAI: 146 (high: 81, low: 65)” | p. 15 ✓ “Baseline 1, SXAI. Same as in Experiment 1 – showing AI recommendation and explanation on each question.” |
| C3 | T2 | yes | other_ai | explanation (Experiment 2) | received explanation only as assistance for every question | Participants in explanation condition | 160 | p. 23 ✓ “explanation: 160 (high: 84, low: 76)” | p. 15 ✓ “Baseline 2, explanation only . In this condition, participants received explanation only as assistance for every question” |
| C4 | T2 | yes | other_ai | random (Experiment 2) | randomly provided one of four types of assistance for each question | Participants in random condition | 166 | p. 23 ✓ “random: 166 (high: 90, low: 76)” | p. 15 ✓ “Baseline 3, random policy . Participants were randomly provided one of four types of assistance for each question.” |
| T3 | T2 |  |  | accuracy policy (Experiment 2) | policy optimized for immediate accuracy | Participants in accuracy condition | 161 | p. 23 ✓ “accuracy: 161 (high: 86, low: 75)” | p. 15 ✓ “Accuracy Same as in Experiment 1 – the policy optimized for immediate accuracy.” |
| T4 | T2 |  |  | learning policy (Experiment 2) | policy optimized for distal benefits | Participants in learning condition | 159 | p. 23 ✓ “learning: 159 (high: 94, low: 65)” | p. 15 ✓ “Learning Same as in Experiment 1 – the policy optimized for distal benefits.” |
| T5 | T2 |  |  | combined policy (Experiment 2) | policy that was optimized for both immediate accuracy and learning | Participants in combined condition | 172 | p. 23 ✓ “combined: 172 (high: 94, low: 78)” | p. 15 ✓ “Combined In this condition, participants interacted with a policy that was optimized for both immediate accuracy and learning.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Immediate accuracy | Percentage | up | performance | pass_rate | productivity_quality | worker | Percentage of correct answers in the intervention questions | p. 12 ✓ “Immediate accuracy: Percentage of correct answers in the intervention questions.” |
| O2 | Overreliance | Percentage | down | performance | error_count | productivity_quality | worker | Percentage of incorrect answers in questions where the AI was incorrect | p. 12 ✓ “Overreliance: Percentage of incorrect answers in questions where the AI was incorrect and participants received any type of AI assistance.” |
| O3 | Perceived learning | 5-point scale | up | subjective |  | secondary_outcome | worker | self-report survey | p. 12 ✓ “Perceived learning: Participants responded to “I believe I have learned about selecting exercises that are appropriate” |
| O4 | Task enjoyment | 5-point scale | up | subjective |  | secondary_outcome | worker | self-report survey | p. 12 ✓ “Task enjoyment: Participants responded to “I enjoyed this task. ”” |
| O5 | Mental demand | 5-point scale | down | subjective |  | secondary_outcome | worker | self-report survey | p. 12 ✓ “Mental demand: Participants responded to “I found this task mentally demanding. ”” |
| O6 | Trust | 5-point scale | up | subjective |  | secondary_outcome | worker | self-report survey | p. 12 ✓ “Trust: Participants responded to “I trust this AI’s suggestions for optimal activities. ”” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | high NFC |  | ai_vs_ai |  | Figure 6 | In Experiment 1, accuracy policy versus SXAI on Immediate accuracy, for high NFC | p. 13 ✓ “both NFC groups interacting with the policy optimized for immediate accuracy performed significantly better on immediate tasks than those interacting with SXAI” |
| E2 | T1 | T1 vs C | O1 | low NFC |  | ai_vs_ai |  | Figure 6 | In Experiment 1, accuracy policy versus SXAI on Immediate accuracy, for low NFC | p. 13 ✓ “both NFC groups interacting with the policy optimized for immediate accuracy performed significantly better on immediate tasks than those interacting with SXAI” |
| E3 | T1 | T1 vs T2 | O1 | high NFC |  | ai_vs_ai |  | Figure 6 | In Experiment 1, accuracy policy versus learning policy on Immediate accuracy, for high NFC | p. 13 ✓ “Participants high in NFC who interacted with the accuracy policy performed significantly better on immediate tasks than participants high in NFC who interacted with the learning policy” |
| E4 | T1 | T1 vs T2 | O1 | low NFC |  | ai_vs_ai |  | Figure 6 | In Experiment 1, accuracy policy versus learning policy on Immediate accuracy, for low NFC | p. 13 ✓ “Participants low in NFC interacting with the accuracy policy did not perform significantly better (or worse) on immediate tasks compared to participants low in NFC who interacted with the learning policy” |
| E5 | T1 | T1 vs C | O6 | high NFC |  | ai_vs_ai |  | Figure 7 | In Experiment 1, accuracy policy versus SXAI on Trust, for high NFC | p. 13 ✓ “Each group trusted the policy that was more beneficial for them across objectives... significantly more than the SXAI policy.” |
| E6 | T1 | T2 vs C | O6 | low NFC |  | ai_vs_ai |  | Figure 7 | In Experiment 1, learning policy versus SXAI on Trust, for low NFC | p. 13 ✓ “Each group trusted the policy that was more beneficial for them across objectives... significantly more than the SXAI policy.” |
| E7 | T1 | T1 vs C | O3 | high NFC |  | ai_vs_ai |  | Figure 7 | In Experiment 1, accuracy policy versus SXAI on Perceived learning, for high NFC | p. 13 ✓ “Both groups also perceived that they had learned and enjoyed the task more with the policy that was more beneficial for them across objectives” |
| E8 | T1 | T2 vs C | O3 | low NFC |  | ai_vs_ai |  | Figure 7 | In Experiment 1, learning policy versus SXAI on Perceived learning, for low NFC | p. 13 ✓ “Both groups also perceived that they had learned and enjoyed the task more with the policy that was more beneficial for them across objectives” |
| E9 | T1 | T1 vs C | O4 | high NFC |  | ai_vs_ai |  | Figure 7 | In Experiment 1, accuracy policy versus SXAI on Task enjoyment, for high NFC | p. 13 ✓ “Both groups also perceived that they had learned and enjoyed the task more with the policy that was more beneficial for them across objectives” |
| E10 | T1 | T2 vs C | O4 | low NFC |  | ai_vs_ai |  | Figure 7 | In Experiment 1, learning policy versus SXAI on Task enjoyment, for low NFC | p. 13 ✓ “Both groups also perceived that they had learned and enjoyed the task more with the policy that was more beneficial for them across objectives” |
| E11 | T2 | T3 vs C2 | O1 | high NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, accuracy policy versus SXAI on Immediate accuracy, for high NFC | p. 16 ✓ “both NFC groups interacting with the accuracy policy performed significantly better on immediate tasks than those interacting with any of the baselines: SXAI, explanation only, random policies.” |
| E12 | T2 | T3 vs C2 | O1 | low NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, accuracy policy versus SXAI on Immediate accuracy, for low NFC | p. 16 ✓ “both NFC groups interacting with the accuracy policy performed significantly better on immediate tasks than those interacting with any of the baselines: SXAI, explanation only, random policies.” |
| E13 | T2 | T3 vs C3 | O1 | high NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, accuracy policy versus explanation on Immediate accuracy, for high NFC | p. 16 ✓ “both NFC groups interacting with the accuracy policy performed significantly better on immediate tasks than those interacting with any of the baselines: SXAI, explanation only, random policies.” |
| E14 | T2 | T3 vs C3 | O1 | low NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, accuracy policy versus explanation on Immediate accuracy, for low NFC | p. 16 ✓ “both NFC groups interacting with the accuracy policy performed significantly better on immediate tasks than those interacting with any of the baselines: SXAI, explanation only, random policies.” |
| E15 | T2 | T3 vs C4 | O1 | high NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, accuracy policy versus random on Immediate accuracy, for high NFC | p. 16 ✓ “both NFC groups interacting with the accuracy policy performed significantly better on immediate tasks than those interacting with any of the baselines: SXAI, explanation only, random policies.” |
| E16 | T2 | T3 vs C4 | O1 | low NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, accuracy policy versus random on Immediate accuracy, for low NFC | p. 16 ✓ “both NFC groups interacting with the accuracy policy performed significantly better on immediate tasks than those interacting with any of the baselines: SXAI, explanation only, random policies.” |
| E17 | T2 | T3 vs T4 | O1 | high NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, accuracy policy versus learning policy on Immediate accuracy, for high NFC | p. 17 ✓ “participants who interacted with the policy that was optimized for immediate accuracy performed significantly better on immediate tasks than participants who interacted with the learning-optimized policy.” |
| E18 | T2 | T3 vs T4 | O1 | low NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, accuracy policy versus learning policy on Immediate accuracy, for low NFC | p. 17 ✓ “participants who interacted with the policy that was optimized for immediate accuracy performed significantly better on immediate tasks than participants who interacted with the learning-optimized policy.” |
| E19 | T2 | T5 vs T3 | O1 | high NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, combined policy versus accuracy policy on Immediate accuracy, for high NFC | p. 17 ✓ “participants who interacted with the combined policy did not perform significantly better or worse (Tukey’s HSD – Figure 10) on either target objective compared to participants interacting with the policies that were optimized only for the accuracy objective” |
| E20 | T2 | T5 vs T3 | O1 | low NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, combined policy versus accuracy policy on Immediate accuracy, for low NFC | p. 17 ✓ “participants who interacted with the combined policy did not perform significantly better or worse (Tukey’s HSD – Figure 10) on either target objective compared to participants interacting with the policies that were optimized only for the accuracy objective” |
| E21 | T2 | T5 vs T4 | O1 | high NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, combined policy versus learning policy on Immediate accuracy, for high NFC | p. 17 ✓ “participants who interacted with the combined policy did not perform significantly better or worse (Tukey’s HSD – Figure 10) on either target objective compared to participants interacting with the policies that were optimized only for the accuracy objective (accuracy vs. combined... ) or only the learning objective” |
| E22 | T2 | T5 vs T4 | O1 | low NFC |  | ai_vs_ai |  | Figure 10 | In Experiment 2, combined policy versus learning policy on Immediate accuracy, for low NFC | p. 17 ✓ “participants who interacted with the combined policy did not perform significantly better or worse (Tukey’s HSD – Figure 10) on either target objective compared to participants interacting with the policies that were optimized only for the accuracy objective (accuracy vs. combined... ) or only the learning objective” |
| E23 | T2 | T3 vs C2 | O3 | high NFC |  | ai_vs_ai |  | Figure 11 | In Experiment 2, accuracy policy versus SXAI on Perceived learning, for high NFC | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies” |
| E24 | T2 | T3 vs C4 | O3 | high NFC |  | ai_vs_ai |  | Figure 11 | In Experiment 2, accuracy policy versus random on Perceived learning, for high NFC | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies” |
| E25 | T2 | T3 vs T4 | O3 | high NFC |  | ai_vs_ai |  | Figure 11 | In Experiment 2, accuracy policy versus learning policy on Perceived learning, for high NFC | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies” |
| E26 | T2 | T5 vs C2 | O3 | high NFC |  | ai_vs_ai |  | Figure 11 | In Experiment 2, combined policy versus SXAI on Perceived learning, for high NFC | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies” |
| E27 | T2 | T5 vs C4 | O3 | high NFC |  | ai_vs_ai |  | Figure 11 | In Experiment 2, combined policy versus random on Perceived learning, for high NFC | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies” |
| E28 | T2 | T5 vs T4 | O3 | high NFC |  | ai_vs_ai |  | Figure 11 | In Experiment 2, combined policy versus learning policy on Perceived learning, for high NFC | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies” |
| E29 | T2 | C3 vs C2 | O2 | low NFC |  | ai_variant |  | Figure 9 | In Experiment 2, explanation versus SXAI on Overreliance, for low NFC | p. 19 ✓ “people low in NFC both learned more and overrelied more on AI when interacting with explanation only policy compared to SXAI. Together our findings” |

## b. The exhibits as printed

### Table 1 (p. 11) — Summary of results for the main hypotheses tested in Experiment 1 & 2. For a hypothesis: ✓indicates support, ✓* partial support, and ✗ no support.

Cells found on the page: 4/4 (table_cells).

| Hypotheses | target objective | Experiment 1 (N = 316) baseline: SXAI optimized: accuracy, learning | Experiment 2 (N = 964) baselines: SXAI, explanation, random optimized: accuracy, combined, learning |
|---|---|---|---|
| H1b: Policies optimized for a target objective will result in human performance on that objective that is either equal to or better than baseline policies. | accuracy | ✓Supported for both NFC groups accuracy > baseline (SXAI) | ✓Supported for both NFC groups accuracy > all baselines combined ≥ all baselines |
| H1b: Policies optimized for a target objective will result in human performance on that objective that is either equal to or better than baseline policies. | learning | ✓Supported for both NFC groups learning ≥ baseline (SXAI) | ✓Supported for both NFC groups learning ≥ all baselines combined ≥ all baselines |
| H3a & H3b: Policies optimized for a target objective will result in better human performance on that objective than policies optimized for another objective. | accuracy | ✓* Supported for people high in NFC accuracy > learning | ✓Supported for both NFC groups accuracy > learning |
| H3a & H3b: Policies optimized for a target objective will result in better human performance on that objective than policies optimized for another objective. | learning | ✓* Supported for people low in NFC learning > accuracy | ✗ Not supported learning not significantly different from accuracy |

*Notes:* Summary of results for the main hypotheses tested in Experiment 1 & 2. For a hypothesis: ✓indicates support, ✓* partial support, and ✗ no support.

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

### Figure 1 (p. 1) — A simplified overview of the proposed method. Providing adaptive decision support through reinforcement learning for optimizing human-centric objectives while accounting for human-centric and other contextual factors in human-AI decision-making.

Flowchart with no numbers.

### Figure 2 (p. 6) — An example of the exercise prescription decision-making task with different types of AI assistance (i.e., actions). Participants were assisted in choosing between the two sets of exercises as depicted for different conditions. In the No-AI condition (not shown) participants were not provided with any AI assistance.

Screenshot with age but no estimation of an effect or arm.

### Figure 3 (p. 9) — An overview of the experiment flow for the data collection and evaluation studies. In the evaluation studies, participants were randomly assigned to one of the optimal policies (that matched their NFC level) or a baseline policy.

Flowchart with no numbers estimating an effect.

### Figure 4 (p. 11) — Distributions of types of AI assistance selected by the optimal policies for different objectives and NFC groups. Each bar in the figure represents the percentage of states in which an action was the top action, with the numerator being the number of states where the action was the top choice and the denominator being the total number of states in the analysis.

Bar charts depicting action distributions.

| label | value |
|---|---|
| x-axis | 0% |
| x-axis | 20% |
| x-axis | 40% |
| x-axis | 60% |
| bar label | 43.8% |
| bar label | 3.1% |
| bar label | 18.8% |
| bar label | 34.4% |
| bar label | 25.0% |
| bar label | 18.8% |
| bar label | 25.0% |
| bar label | 31.2% |
| bar label | 21.9% |
| bar label | 21.9% |
| bar label | 3.1% |
| bar label | 53.1% |
| bar label | 9.4% |
| bar label | 31.2% |
| bar label | 50.0% |
| bar label | 9.4% |

Numbers found on the page: 20/20.

### Figure 5 (p. 12) — Randomization test results. Each facet depicts the χ2 distribution of 1000 datasets of random NFC assignments for the given analysis and the χ2 on the actual dataset (in blue). “NFC objective = accuracy”, for example, shows the difference of distributions of actions between the two NFC groups for the accuracy as the objective. P-value is computed as the fraction of sampled datasets in which the dataset’s χ2 exceeded the actual χ2.

Histograms of chi-square statistics.

| label | value |
|---|---|
| annotation | X² = 5.54 |
| annotation | p = 0.104 |
| annotation | X² = 25.16 |
| annotation | p = 0.002 |
| x-axis | 0 |
| x-axis | 10 |
| x-axis | 20 |
| y-axis | 0 |
| y-axis | 50 |
| y-axis | 100 |
| y-axis | 150 |
| y-axis | 200 |

Numbers found on the page: 12/12.

### Figure 6 (p. 13) — Experiment 1: Marginal means of participants interacting with the three policies: accuracy, learning, SXAI, on the two objectives: immediate accuracy and learning. Error bars indicate one standard error. The dashed line in (a) indicates the performance of the AI. Significance levels (if any) are depicted with letters. Conditions not connected by the same letter are significantly different.

Bar graphs showing participant performance on accuracy and learning.

| label | value |
|---|---|
| bar annotation | 0.75 |
| bar annotation | 0.66 |
| bar annotation | 0.67 |
| bar annotation | 0.7 |
| bar annotation | 0.68 |
| bar annotation | 0.65 |
| y-axis | 0.00 |
| y-axis | 0.25 |
| y-axis | 0.50 |
| y-axis | 0.75 |
| bar annotation | 0.61 |
| bar annotation | 0.61 |
| bar annotation | 0.63 |
| bar annotation | 0.56 |
| bar annotation | 0.66 |
| bar annotation | 0.64 |
| y-axis | 0.0 |
| y-axis | 0.2 |
| y-axis | 0.4 |
| y-axis | 0.6 |

Numbers found on the page: 20/20.

### Figure 7 (p. 14) — Experiment 1: Subjective measures. Error bars indicate one standard error. Significance levels (if any) are depicted with letters. Conditions not sharing the same letter are significantly different.

Bar graphs showing means of subjective ratings.

| label | value |
|---|---|
| bar annotation | 3.62 |
| bar annotation | 3.35 |
| bar annotation | 3.54 |
| bar annotation | 3.35 |
| bar annotation | 3.5 |
| bar annotation | 3.33 |
| bar annotation | 3.68 |
| bar annotation | 3.48 |
| bar annotation | 3.66 |
| bar annotation | 3.31 |
| bar annotation | 3.56 |
| bar annotation | 3.33 |
| bar annotation | 2.94 |
| bar annotation | 2.79 |
| bar annotation | 3.08 |
| bar annotation | 2.88 |
| bar annotation | 2.9 |
| bar annotation | 2.98 |
| bar annotation | 3.76 |
| bar annotation | 3.35 |
| bar annotation | 3.19 |
| bar annotation | 3.51 |
| bar annotation | 3.56 |
| bar annotation | 3.09 |
| y-axis | 0 |
| y-axis | 1 |
| y-axis | 2 |
| y-axis | 3 |
| y-axis | 4 |

Numbers found on the page: 29/29.

### Figure 8 (p. 14) — Experiment 1: Relationships between objective vs. subjective measures for the two NFC groups.

Scatterplots showing correlations.

| label | value |
|---|---|
| correlation | R = 0.12, p = 0.11 |
| correlation | R = 0.02, p = 0.81 |
| correlation | R = − 0.049, p = 0.52 |
| correlation | R = 0.19, p = 0.027 |
| correlation | R = 0.032, p = 0.68 |
| correlation | R = 0.056, p = 0.51 |
| correlation | R = 0.098, p = 0.2 |
| correlation | R = 0.026, p = 0.76 |
| correlation | R = −0.017, p = 0.83 |
| correlation | R = 0.17, p = 0.04 |
| correlation | R = −0.046, p = 0.55 |
| correlation | R = 0.078, p = 0.36 |
| correlation | R = 0.0078, p = 0.92 |
| correlation | R = 0.073, p = 0.39 |
| correlation | R = − 0.07, p = 0.36 |
| correlation | R = − 0.14, p = 0.097 |
| correlation | R = − 0.021, p = 0.78 |
| correlation | R = 0.11, p = 0.2 |
| correlation | R = 0.2, p = 0.007 |
| correlation | R = 0.11, p = 0.17 |
| correlation | R = −0.026, p = 0.74 |
| correlation | R = −0.02, p = 0.82 |
| correlation | R = 0.14, p = 0.059 |
| correlation | R = 0.44, p = 5.3e−08 |
| x-axis | 1 |
| x-axis | 2 |
| x-axis | 3 |
| x-axis | 4 |
| x-axis | 5 |
| y-axis | 0.6 |
| y-axis | 0.7 |
| y-axis | 0.8 |
| y-axis | 0.9 |
| y-axis | 1.0 |
| y-axis | 0.2 |
| y-axis | 0.4 |

Numbers found on the page: 36/36.

### Figure 9 (p. 16) — Does Overreliance on AI Suggest a Lack of Cognitive Engagement?

Bar charts and a scatterplot.

| label | value |
|---|---|
| bar annotation | 0.72 |
| bar annotation | 0.58 |
| bar annotation | 0.63 |
| y-axis | 0.0 |
| y-axis | 0.2 |
| y-axis | 0.4 |
| y-axis | 0.6 |
| y-axis | 0.8 |
| correlation | R = 0.0083, p = 0.89 |
| y-axis | 0.6 |
| y-axis | 0.7 |
| y-axis | 0.8 |
| y-axis | 0.9 |
| y-axis | 1.0 |
| x-axis | 0.00 |
| x-axis | 0.25 |
| x-axis | 0.50 |
| x-axis | 0.75 |
| x-axis | 1.00 |
| bar annotation | 0.61 |
| bar annotation | 0.63 |
| bar annotation | 0.66 |
| bar annotation | 0.58 |
| bar annotation | 0.67 |
| bar annotation | 0.56 |
| bar annotation | 0.76 |
| bar annotation | 0.59 |
| y-axis | 0.00 |
| y-axis | 0.25 |
| y-axis | 0.50 |
| y-axis | 0.75 |

Numbers found on the page: 31/31.

### Figure 10 (p. 16) — Experiment 2: Performance of participants interacting with six policies on the two objectives: accuracy and learning.

Bar graphs showing participant performance.

| label | value |
|---|---|
| bar annotation | 0.75 |
| bar annotation | 0.72 |
| bar annotation | 0.67 |
| bar annotation | 0.68 |
| bar annotation | 0.69 |
| bar annotation | 0.69 |
| bar annotation | 0.77 |
| bar annotation | 0.73 |
| bar annotation | 0.68 |
| bar annotation | 0.68 |
| bar annotation | 0.7 |
| bar annotation | 0.67 |
| y-axis | 0.00 |
| y-axis | 0.25 |
| y-axis | 0.50 |
| y-axis | 0.75 |
| bar annotation | 0.63 |
| bar annotation | 0.64 |
| bar annotation | 0.6 |
| bar annotation | 0.65 |
| bar annotation | 0.62 |
| bar annotation | 0.63 |
| bar annotation | 0.62 |
| bar annotation | 0.62 |
| bar annotation | 0.62 |
| bar annotation | 0.62 |
| bar annotation | 0.66 |
| bar annotation | 0.58 |
| y-axis | 0.0 |
| y-axis | 0.2 |
| y-axis | 0.4 |
| y-axis | 0.6 |

Numbers found on the page: 32/32.

### Figure 11 (p. 18) — Experiment 2: Subjective measures. Error bars indicate one standard error. Significance levels (if any) are depicted with letters. Conditions not sharing the same letter are significantly different.

Bar graphs of subjective measures.

| label | value |
|---|---|
| bar annotation | 3.88 |
| bar annotation | 3.76 |
| bar annotation | 3.69 |
| bar annotation | 3.77 |
| bar annotation | 3.74 |
| bar annotation | 3.8 |
| bar annotation | 3.67 |
| bar annotation | 3.69 |
| bar annotation | 3.4 |
| bar annotation | 3.42 |
| bar annotation | 3.63 |
| bar annotation | 3.55 |
| bar annotation | 3.92 |
| bar annotation | 3.9 |
| bar annotation | 3.47 |
| bar annotation | 3.52 |
| bar annotation | 3.71 |
| bar annotation | 3.56 |
| bar annotation | 3.56 |
| bar annotation | 3.69 |
| bar annotation | 3.42 |
| bar annotation | 3.32 |
| bar annotation | 3.55 |
| bar annotation | 3.49 |
| bar annotation | 2.91 |
| bar annotation | 2.97 |
| bar annotation | 2.96 |
| bar annotation | 3.02 |
| bar annotation | 2.86 |
| bar annotation | 2.95 |
| bar annotation | 2.95 |
| bar annotation | 3.03 |
| bar annotation | 3.02 |
| bar annotation | 3.03 |
| bar annotation | 2.86 |
| bar annotation | 2.95 |
| bar annotation | 3.51 |
| bar annotation | 3.24 |
| bar annotation | 3.23 |
| bar annotation | 3.43 |
| bar annotation | 3.36 |
| bar annotation | 3.26 |
| bar annotation | 3.37 |
| bar annotation | 3.45 |
| bar annotation | 3.57 |
| bar annotation | 3.43 |
| bar annotation | 3.54 |
| bar annotation | 3.11 |
| y-axis | 0 |
| y-axis | 1 |
| y-axis | 2 |
| y-axis | 3 |
| y-axis | 4 |

Numbers found on the page: 40/40.

### Figure 12 (p. 23) — Experiment 2: Relationships between subjective measures and objective measures

Scatterplots with correlation estimates.

| label | value |
|---|---|
| correlation | R = 0.084, p = 0.054 |
| correlation | R = 0.049, p = 0.31 |
| correlation | R = − 0.067, p = 0.12 |
| correlation | R = 0.054, p = 0.26 |
| correlation | R = 0.04, p = 0.36 |
| correlation | R = 0.056, p = 0.24 |
| correlation | R = 0.02, p = 0.64 |
| correlation | R = 0.078, p = 0.11 |
| correlation | R = −0.03, p = 0.49 |
| correlation | R = −0.033, p = 0.5 |
| correlation | R = 0.028, p = 0.52 |
| correlation | R = −0.003, p = 0.95 |
| correlation | R = − 0.025, p = 0.56 |
| correlation | R = 0.075, p = 0.12 |
| correlation | R = − 0.022, p = 0.62 |
| correlation | R = − 0.035, p = 0.47 |
| correlation | R = 0.015, p = 0.73 |
| correlation | R = − 0.12, p = 0.016 |
| correlation | R = 0.16, p = 0.00019 |
| correlation | R = 0.099, p = 0.039 |
| correlation | R = 0.0065, p = 0.88 |
| correlation | R = −0.048, p = 0.32 |
| correlation | R = 0.28, p = 4.4e−11 |
| correlation | R = 0.32, p = 4.7e−12 |
| x-axis | 1 |
| x-axis | 2 |
| x-axis | 3 |
| x-axis | 4 |
| x-axis | 5 |
| y-axis | 0.7 |
| y-axis | 0.8 |
| y-axis | 0.9 |
| y-axis | 1.0 |
| y-axis | 0.6 |
| y-axis | 0.4 |

Numbers found on the page: 35/35.

### Figure 13 (p. 24) — Distributions of types of AI assistance selected by the accuracy policy when the AI was correct and incorrect for different NFC groups.

Bar charts showing action distributions.

| label | value |
|---|---|
| bar label | 31.2% |
| bar label | 6.2% |
| bar label | 6.2% |
| bar label | 56.2% |
| bar label | 31.2% |
| bar label | 12.5% |
| bar label | 56.2% |
| bar label | 6.2% |
| bar label | 81.2% |
| bar label | 12.5% |
| bar label | 18.8% |
| bar label | 37.5% |
| bar label | 37.5% |
| bar label | 6.2% |
| x-axis | 0% |
| x-axis | 25% |
| x-axis | 50% |
| x-axis | 75% |
| x-axis | 100% |

Numbers found on the page: 19/19.

### Figure 14 (p. 24) — Distributions of types of AI assistance selected by the learning policy when the AI was correct and incorrect for different NFC groups.

Bar charts showing action distributions.

| label | value |
|---|---|
| bar label | 18.8% |
| bar label | 25.0% |
| bar label | 56.2% |
| bar label | 56.2% |
| bar label | 6.2% |
| bar label | 31.2% |
| bar label | 6.2% |
| bar label | 6.2% |
| bar label | 25.0% |
| bar label | 18.8% |
| bar label | 50.0% |
| bar label | 43.8% |
| bar label | 12.5% |
| bar label | 31.2% |
| bar label | 12.5% |
| x-axis | 0% |
| x-axis | 25% |
| x-axis | 50% |
| x-axis | 75% |
| x-axis | 100% |

Numbers found on the page: 20/20.

### Figure 15 (p. 25) — Distributions of types of AI assistance for the three policies accuracy , combined (accuracy + learning) and learning for different NFC groups.

Bar charts showing action distributions.

| label | value |
|---|---|
| bar label | 43.8% |
| bar label | 3.1% |
| bar label | 18.8% |
| bar label | 34.4% |
| bar label | 25.0% |
| bar label | 18.8% |
| bar label | 25.0% |
| bar label | 31.2% |
| bar label | 40.6% |
| bar label | 9.4% |
| bar label | 9.4% |
| bar label | 40.6% |
| bar label | 15.6% |
| bar label | 15.6% |
| bar label | 50.0% |
| bar label | 18.8% |
| bar label | 21.9% |
| bar label | 21.9% |
| bar label | 3.1% |
| bar label | 53.1% |
| bar label | 9.4% |
| bar label | 31.2% |
| bar label | 50.0% |
| bar label | 9.4% |
| x-axis | 0% |
| x-axis | 25% |
| x-axis | 50% |
| x-axis | 75% |
| x-axis | 100% |

Numbers found on the page: 29/29.

### Numbers stated in the text

- p. 2 ✓ “We first conducted a data collection study (N=142) in which participants made sequential decisions related to an exercise prescription task.” — sample size of the data collection study
- p. 3 ✓ “Second, our results from the first (N=316) and second (N=964) human-subject studies demonstrated that policies optimized for accuracy consistently, and significantly improved the immediate decision accuracy of both NFC groups compared to various baselines and learning-optimized policies.” — sample sizes of the two human-subject studies
- p. 6 ✓ “We generated 44 vignettes of fictitious people by randomly sampling their demographics (age, gender, BMI, physical activity level, occupation, smoking status) and accordingly manipulating the following six factors which were deemed important for exercise prescription by the expert:” — number of vignettes and manipulated factors
- p. 6 ✓ “To build an exercise repository from which to recommend exercises to the fictitious people, we curated a list of 60 leisure time exercises from a comprehensive compendium which consisted of physical activities ranging from different exercises (e.g., sports) to everyday activities ( e.g., housework, occupational activities) [ 3].” — number of leisure time exercises in repository
- p. 6 ✓ “To simulate such situations, we used a subset of the questions (25% for the data collection study and 28.6% for the evaluation study) in which the AI assistance presented the suboptimal choice as the recommendation and generated a correct but unhelpful explanation.” — percentage of questions with incorrect AI recommendations
- p. 7 ✓ “It is calculated as the decision-maker’s average accuracy over all previous questions about concept 𝑐𝑡 , discretized to a binary variable with a threshold of 0.6.” — threshold for average accuracy discretization
- p. 7 ✓ “We classify their knowledge as either low or high, depending on whether their average performance was below or above 0.5.” — threshold for classifying initial knowledge
- p. 7 ✓ “With four possible values for the concept and two values for each of the other four dimensions, our state space consisted of a total of 64 possible states.” — total number of possible states in state space
- p. 7 ✓ “where 𝑇 is constant and presents the length of the experiment (24 questions), 𝑆𝑡 ∈ S , 𝐴𝑡 ∈ A , and𝑅𝑡 ∈ R (the reward received at time step 𝑡).” — length of the experiment in questions
- p. 8 ✓ “Participants completed a series of 33 questions, in which each question concerned a vignette about a fictitious character; participants were tasked with selecting which of two sets of exercises was optimal for the character in question.” — total number of questions completed
- p. 8 ✓ “As such, each participant was randomly assigned to a subset of three different concepts from a pool of four concepts and answered 11 questions per concept, a total of 33 questions.” — number of questions per concept and total questions
- p. 8 ✓ “Each test block consisted of one question per concept, a total of 3 questions.” — number of questions in each test block
- p. 8 ✓ “Each intervention block consisted of 4 questions per concept, a total of 12 questions.” — number of questions in each intervention block
- p. 8 ✓ “The AI system had an overall accuracy of 75% (three out of 12 intervention questions per block were incorrect).” — accuracy of the AI system
- p. 8 ✓ “A sample of 139 participants is required to attain 80% power with a significance level of 0.05, and 24 (intervention) decision points (i.e., questions).” — sample size required for power calculation
- p. 8 ✓ “We recruited a total of 150 participants for the data collection study via Prolific, an online recruitment platform.” — total participants recruited for data collection study
- p. 8 ✓ “We retained 142 participants for analysis, contingent on their performance surpassing the attention check threshold.” — number of participants retained for analysis
- p. 8 ✓ “Each participant was compensated 2.4 USD (12.72 USD per hour).” — participant compensation amount
- p. 8 ✓ “The task consisted of answering 33 questions involving exercise recommendation for a series of fictitious characters.” — total number of questions in the task
- p. 9 ✓ “We used learning-rate decay on 𝛼 to speed up convergence, set at a value of 0.1/𝑖, where 𝑖 was the number of iterations passed.” — learning-rate decay value
- p. 9 ✓ “On the other hand, optimizing learning requires consideration of both the learning (𝜆 = 1) and the future rewards (𝛾 = .99).” — hyperparameters for optimizing learning
- p. 9 ✓ “For each objective, we ran 200 iterations over the 142 episodes (i.e., participants), achieving convergence of the Q-table.” — number of iterations run for each objective
- p. 10 ✓ “We constructed 1000 such datasets with random NFC assignment.” — number of datasets constructed for randomization test
- p. 10 ✓ “Supporting H2, our results show that the NFC group is a significant predictor of the distributions of types of assistance for learning as the objective (𝜒 2 (3, 𝑁 = 128) = 25.16, 𝑝 = .002).” — chi-square test result for learning objective by NFC group
- p. 10 ✓ “Whereas for immediate accuracy as the objective, we do not find any significant difference among the distributions of actions for the two NFC groups (𝜒 2 (3, 𝑁 = 128) = 5.54, 𝑝 = .10), answering RQ1.” — chi-square test result for immediate accuracy objective by NFC group
- p. 11 ✓ “The total 33 questions were presented in three blocks (as shown in Fig 3): pre, intervention, post.” — total questions presented
- p. 11 ✓ “Pre and post test blocks consisted of six questions each (two per concept), and the intervention block consisted of 21 questions (seven per concept).” — number of questions in different blocks
- p. 11 ✓ “The simulated AI system had an overall accuracy of 71.4%, with six out of 21 intervention questions having an underlying incorrect AI recommendation.” — simulated AI system accuracy and number of incorrect questions
- p. 12 ✓ “347 participants were recruited and were randomized into the three reported policies (accuracy, learning, SXAI ).” — number of recruited participants
- p. 12 ✓ “We retained 316 participants who passed an attention check at the end of the study and demonstrated a median completion time of over four seconds per question, given that the questions involved reading a vignette.” — number of retained participants for analysis
- p. 12 ✓ “Each participant landing on the study from Prolific received compensation of 2.4 USD (12.72 USD/hr).” — participant compensation amount
- p. 12 ✓ “For analyzing learning, it is important to note that participants responded to only 6 post-intervention questions (2 for each concept).” — number of post-intervention questions
- p. 13 ✓ “For accuracy as the objective, both NFC groups interacting with the policy optimized for immediate accuracy performed significantly better on immediate tasks than those interacting with SXAI (low NFC: 𝐹1,89.8 = 6.39, 𝑝 = .01, high NFC: 𝐹1,108.1 = 13.97, 𝑝 = .0003).” — effect of policy optimized for immediate accuracy compared to SXAI
- p. 13 ✓ “For learning as the objective, both high and low NFC participants’ performance on distal tasks with SXAI was not significantly better or worse than their performance on distal tasks when they interacted with the learning policy (low NFC: 𝐹2,92 = 0.06, 𝑝 = .80, Cohen’s𝑑 = 0.06, 95% CI [-0.34, 0.48]; high NFC: 𝐹2,119 = 0.22, 𝑝 = .64., Cohen’s𝑑 = −0.07, 95% CI [-0.43, 0.28]).” — effect of learning policy compared to SXAI on distal tasks
- p. 13 ✓ “Participants high in NFC who interacted with the accuracy policy performed significantly better on immediate tasks than participants high in NFC who interacted with the learning policy (𝐹1,111.2 = 16.73, 𝑝 < .0001).” — effect of accuracy policy versus learning policy for high NFC group
- p. 13 ✓ “They also achieved complementary human-AI team accuracy ( 𝑀ℎ𝑢𝑚𝑎𝑛 = 0.59, 𝑆𝐸ℎ𝑢𝑚𝑎𝑛 = 0.03, 𝑀ℎ𝑢𝑚𝑎𝑛+𝐴𝐼 = 0.75, 𝑆𝐸ℎ𝑢𝑚𝑎𝑛+𝐴𝐼 = 0.03; 𝑀𝐴𝐼 = 0.714; 𝑡 (171) = 2.75, 𝑝 = .006).” — complementary human-AI team accuracy
- p. 13 ✓ “Participants low in NFC interacting with the accuracy policy did not perform significantly better (or worse) on immediate tasks compared to participants low in NFC who interacted with the learning policy (𝐹1,97.65 = 1.59, 𝑛.𝑠.).” — effect of accuracy policy versus learning policy for low NFC group
- p. 13 ✓ “Participants low in NFC who interacted with the learning policy performed significantly better on distal tasks (while controlling for their initial knowledge as measured during the pre-test) than participants low in NFC who interacted with the accuracy policy (𝐹2,100 = 5.23, 𝑝 = .02).” — effect of learning policy versus accuracy policy on distal tasks for low NFC group
- p. 13 ✓ “Whereas, participants high in NFC who interacted with the learning policy did not perform significantly better (or worse) on distal tasks compared to participants high in NFC who interacted with the accuracy policy (𝐹2,87 = 0.10, 𝑝 = 𝑛.𝑠. ).” — effect of learning policy versus accuracy policy on distal tasks for high NFC group
- p. 15 ✓ “However, we observed no substantial relationship between overreliance and learning (𝑟 = 0.008, 𝑝 = 𝑛.𝑠., 95%𝐶𝐼 [−.11, .12]).” — correlation between overreliance and learning
- p. 15 ✓ “Bootstrapped 95% confidence intervals on 𝑟 were computed with 1000 bootstrapped datasets.” — number of bootstrapped datasets used for confidence intervals
- p. 15 ✓ “To understand if it is possible to optimize participants’ accuracy and learning jointly, we introduced a combined policy, an RL-based policy which was optimized for both accuracy and learning, by considering both immediate and distal rewards 3 (𝜆 = 0.5, 𝛾 = 0).” — hyperparameters for combined policy optimization
- p. 15 ✓ “The pre and post blocks consisted of 9 questions each, with 3 questions per concept.” — number of questions in pre and post blocks
- p. 15 ✓ “The intervention block consisted of 15 questions (5 per concept).” — number of questions in intervention block
- p. 15 ✓ “The simulated AI system had an overall accuracy of 73.33%, with 4 out of 15 intervention questions having an underlying incorrect AI recommendation.” — simulated AI system accuracy and number of incorrect questions
- p. 15 ✓ “Out of 1063 recruited participants, 964 who passed the attention check and had a median completion time exceeding 4 seconds were retained for analysis.” — number of participants retained for analysis
- p. 15 ✓ “Each participant landing on the study from Prolific received compensation of 2.4 USD (10.02 USD/hour, with a median completion time of 14.29 minutes).” — participant compensation amount and rate
- p. 16 ✓ “The main effect of policy for immediate accuracy as the objective was significant for both groups of NFC (low NFC: 𝐹5,425.2 = 8.01, 𝑝 < .0001., high NFC: 𝐹5,518 = 5.83, 𝑝 < .0001).” — main effect of policy on immediate accuracy
- p. 16 ✓ “Whereas, for learning as the objective the main effect was not significant for either group of NFC ( low NFC: 𝐹6,434 = 1.23, 𝑛.𝑠., high NFC: 𝐹6,528 = 1.48, 𝑛.𝑠.).” — main effect of policy on learning
- p. 16 ✓ “Participants low in NFC achieved human-AI complementary team performance ( 𝑀ℎ𝑢𝑚𝑎𝑛+𝐴𝐼 = 0.77, 𝑆𝐸ℎ𝑢𝑚𝑎𝑛+𝐴𝐼 = 0.03; 𝑀𝐴𝐼 = 0.73; 𝑡 (89.67) = 2.52, 𝑝 = .01).” — human-AI complementary team performance
- p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with theaccuracy and combined policy than with the SXAI, random or learning policies (𝐹5,528 = 3.66, 𝑝 = .003).” — perceived learning for participants high in NFC
- p. 17 ✓ “Specifically, people low in NFC who interacted with the explanation policy learned significantly more than people low in NFC who interacted with the SXAI policy ( 𝐹2,140 = 3.22, 𝑝 = .04).” — effect of explanation policy on learning for low NFC group
- p. 17 ✓ “But they also overrelied significantly more on AI when interacting with the explanation policy compared to the SXAI policy (𝐹1,163.3 = 4.48, 𝑝 = .04).” — effect of explanation policy on overreliance for low NFC group
- p. 18 ✓ “Our findings revealed that individuals with low NFC clicked on the AI suggestion only 21% of the time, whereas those with high NFC were notably more inclined to click on the suggestion, doing so 52% of the time.” — percentage of time participants clicked on AI suggestions by NFC group

## c. The estimates mapped to the estimands

### E1 — In Experiment 1, accuracy policy versus SXAI on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Figure 6, panel (a) Immediate accuracy, col high NFC | Raw means |  | 0.67 |  |  | 0.75 |  |  |  |  |  |  |  |  | 0.0003 |  | F = 13.97 |  | p. 13 ✗ “bar annotation: 0.75” | p. 13 ✓ “For accuracy as the objective, both NFC groups interacting with the policy optimized for immediate accuracy performed significantly better on immediate tasks than those interacting with SXAI (low NFC: 𝐹1,89.8 = 6.39, 𝑝 = .01, high NFC: 𝐹1,108.1 = 13.97, 𝑝 = .0003).” |

*Why est_E1 is the main estimate:* The only estimate for this estimand.

### E2 — In Experiment 1, accuracy policy versus SXAI on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | Figure 6, panel (a) Immediate accuracy, col low NFC | Raw means |  | 0.65 |  |  | 0.7 |  |  |  |  |  |  |  |  | 0.01 |  | F = 6.39 |  | p. 13 ✗ “bar annotation: 0.7” | p. 13 ✓ “For accuracy as the objective, both NFC groups interacting with the policy optimized for immediate accuracy performed significantly better on immediate tasks than those interacting with SXAI (low NFC: 𝐹1,89.8 = 6.39, 𝑝 = .01, high NFC: 𝐹1,108.1 = 13.97, 𝑝 = .0003).” |

*Why est_E2 is the main estimate:* The only estimate for this estimand.

### E3 — In Experiment 1, accuracy policy versus learning policy on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Figure 6, panel (a) Immediate accuracy, col high NFC | Raw means |  | 0.66 |  |  | 0.75 |  |  |  |  |  |  |  |  |  | < .0001 | F = 16.73 |  | p. 13 ✗ “bar annotation: 0.75” | p. 13 ✓ “Participants high in NFC who interacted with the accuracy policy performed significantly better on immediate tasks than participants high in NFC who interacted with the learning policy (𝐹1,111.2 = 16.73, 𝑝 < .0001).” |

*Why est_E3 is the main estimate:* The only estimate for this estimand.

### E4 — In Experiment 1, accuracy policy versus learning policy on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Figure 6, panel (a) Immediate accuracy, col low NFC | Raw means |  | 0.68 |  |  | 0.7 |  |  |  |  |  |  |  |  |  |  | F = 1.59 |  | p. 13 ✗ “bar annotation: 0.7” | p. 13 ✓ “Participants low in NFC interacting with the accuracy policy did not perform significantly better (or worse) on immediate tasks compared to participants low in NFC who interacted with the learning policy (𝐹1,97.65 = 1.59, 𝑛.𝑠.).” |

*Why est_E4 is the main estimate:* The only estimate for this estimand.

### E5 — In Experiment 1, accuracy policy versus SXAI on Trust, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Figure 7, panel trust, col high NFC | Raw means |  | 3.19 |  |  | 3.76 |  |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✗ “bar annotation: 3.76” |  |

*Why est_E5 is the main estimate:* The only estimate for this estimand.

### E6 — In Experiment 1, learning policy versus SXAI on Trust, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Figure 7, panel trust, col low NFC | Raw means |  | 3.09 |  |  | 3.56 |  |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✗ “bar annotation: 3.56” |  |

*Why est_E6 is the main estimate:* The only estimate for this estimand.

### E7 — In Experiment 1, accuracy policy versus SXAI on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Figure 7, panel perceived learning, col high NFC | Raw means |  | 3.66 |  |  | 3.68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✗ “bar annotation: 3.68” |  |

*Why est_E7 is the main estimate:* The only estimate for this estimand.

### E8 — In Experiment 1, learning policy versus SXAI on Perceived learning, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Figure 7, panel perceived learning, col low NFC | Raw means |  | 3.33 |  |  | 3.56 |  |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✗ “bar annotation: 3.56” |  |

*Why est_E8 is the main estimate:* The only estimate for this estimand.

### E9 — In Experiment 1, accuracy policy versus SXAI on Task enjoyment, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | Figure 7, panel enjoyed task, col high NFC | Raw means |  | 3.54 |  |  | 3.62 |  |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✗ “bar annotation: 3.62” |  |

*Why est_E9 is the main estimate:* The only estimate for this estimand.

### E10 — In Experiment 1, learning policy versus SXAI on Task enjoyment, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | Figure 7, panel enjoyed task, col low NFC | Raw means |  | 3.33 |  |  | 3.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✗ “bar annotation: 3.5” |  |

*Why est_E10 is the main estimate:* The only estimate for this estimand.

### E11 — In Experiment 2, accuracy policy versus SXAI on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | Figure 10, panel (a) Immediate accuracy, col high NFC | Raw means |  | 0.69 |  |  | 0.75 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.75” |  |

*Why est_E11 is the main estimate:* The only estimate for this estimand.

### E12 — In Experiment 2, accuracy policy versus SXAI on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Figure 10, panel (a) Immediate accuracy, col low NFC | Raw means |  | 0.67 |  |  | 0.77 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.77” |  |

*Why est_E12 is the main estimate:* The only estimate for this estimand.

### E13 — In Experiment 2, accuracy policy versus explanation on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | Figure 10, panel (a) Immediate accuracy, col high NFC | Raw means |  | 0.69 |  |  | 0.75 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.75” |  |

*Why est_E13 is the main estimate:* The only estimate for this estimand.

### E14 — In Experiment 2, accuracy policy versus explanation on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Figure 10, panel (a) Immediate accuracy, col low NFC | Raw means |  | 0.7 |  |  | 0.77 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.77” |  |

*Why est_E14 is the main estimate:* The only estimate for this estimand.

### E15 — In Experiment 2, accuracy policy versus random on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Figure 10, panel (a) Immediate accuracy, col high NFC | Raw means |  | 0.68 |  |  | 0.75 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.75” |  |

*Why est_E15 is the main estimate:* The only estimate for this estimand.

### E16 — In Experiment 2, accuracy policy versus random on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Figure 10, panel (a) Immediate accuracy, col low NFC | Raw means |  | 0.68 |  |  | 0.77 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.77” |  |

*Why est_E16 is the main estimate:* The only estimate for this estimand.

### E17 — In Experiment 2, accuracy policy versus learning policy on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | Figure 10, panel (a) Immediate accuracy, col high NFC | Raw means |  | 0.67 |  |  | 0.75 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.75” |  |

*Why est_E17 is the main estimate:* The only estimate for this estimand.

### E18 — In Experiment 2, accuracy policy versus learning policy on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | Figure 10, panel (a) Immediate accuracy, col low NFC | Raw means |  | 0.68 |  |  | 0.77 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.77” |  |

*Why est_E18 is the main estimate:* The only estimate for this estimand.

### E19 — In Experiment 2, combined policy versus accuracy policy on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | Figure 10, panel (a) Immediate accuracy, col high NFC | Raw means |  | 0.75 |  |  | 0.72 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.72” |  |
| est_E19_2 | supporting | text | Standardized effect size |  |  |  |  |  |  |  | .08 | 0.08 | standardized_difference | SDs |  | [-0.02, 0.19] |  |  |  |  | p. 17 ✓ “participants who interacted with the combined policy did not perform significantly better or worse (Tukey’s HSD – Figure 10) on either target objective compared to participants interacting with the policies that were optimized only for the accuracy objective (accuracy vs. combined — high NFC: Cohen’s d = .08, 95% CI[-.02, .19], low NFC: Cohen’s d = .10, 95% CI[-.02, .22])” |  |

*Why est_E19_1 is the main estimate:* Raw group means are prioritized over standardized effect sizes for the main estimate.

### E20 — In Experiment 2, combined policy versus accuracy policy on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | Figure 10, panel (a) Immediate accuracy, col low NFC | Raw means |  | 0.77 |  |  | 0.73 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.73” |  |
| est_E20_2 | supporting | text | Standardized effect size |  |  |  |  |  |  |  | .10 | 0.1 | standardized_difference | SDs |  | [-0.02, 0.22] |  |  |  |  | p. 17 ✓ “participants who interacted with the combined policy did not perform significantly better or worse (Tukey’s HSD – Figure 10) on either target objective compared to participants interacting with the policies that were optimized only for the accuracy objective (accuracy vs. combined — high NFC: Cohen’s d = .08, 95% CI[-.02, .19], low NFC: Cohen’s d = .10, 95% CI[-.02, .22])” |  |

*Why est_E20_1 is the main estimate:* Raw group means are prioritized over standardized effect sizes for the main estimate.

### E21 — In Experiment 2, combined policy versus learning policy on Immediate accuracy, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | Figure 10, panel (a) Immediate accuracy, col high NFC | Raw means |  | 0.67 |  |  | 0.72 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.72” |  |

*Why est_E21 is the main estimate:* The only estimate for this estimand.

### E22 — In Experiment 2, combined policy versus learning policy on Immediate accuracy, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | Figure 10, panel (a) Immediate accuracy, col low NFC | Raw means |  | 0.68 |  |  | 0.73 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✗ “bar annotation: 0.73” |  |

*Why est_E22 is the main estimate:* The only estimate for this estimand.

### E23 — In Experiment 2, accuracy policy versus SXAI on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | Figure 11, panel perceived learning, col high NFC | Raw means |  | 3.55 |  |  | 3.67 |  |  |  |  |  |  |  |  | 0.003 |  | F = 3.66 |  | p. 18 ✗ “bar annotation: 3.67” | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies (𝐹5,528 = 3.66, 𝑝 = .003).” |

*Why est_E23 is the main estimate:* The only estimate for this estimand.

### E24 — In Experiment 2, accuracy policy versus random on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | Figure 11, panel perceived learning, col high NFC | Raw means |  | 3.42 |  |  | 3.67 |  |  |  |  |  |  |  |  | 0.003 |  | F = 3.66 |  | p. 18 ✗ “bar annotation: 3.67” | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies (𝐹5,528 = 3.66, 𝑝 = .003).” |

*Why est_E24 is the main estimate:* The only estimate for this estimand.

### E25 — In Experiment 2, accuracy policy versus learning policy on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | Figure 11, panel perceived learning, col high NFC | Raw means |  | 3.4 |  |  | 3.67 |  |  |  |  |  |  |  |  | 0.003 |  | F = 3.66 |  | p. 18 ✗ “bar annotation: 3.67” | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies (𝐹5,528 = 3.66, 𝑝 = .003).” |

*Why est_E25 is the main estimate:* The only estimate for this estimand.

### E26 — In Experiment 2, combined policy versus SXAI on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | Figure 11, panel perceived learning, col high NFC | Raw means |  | 3.55 |  |  | 3.69 |  |  |  |  |  |  |  |  | 0.003 |  | F = 3.66 |  | p. 18 ✗ “bar annotation: 3.69” | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies (𝐹5,528 = 3.66, 𝑝 = .003).” |

*Why est_E26 is the main estimate:* The only estimate for this estimand.

### E27 — In Experiment 2, combined policy versus random on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | Figure 11, panel perceived learning, col high NFC | Raw means |  | 3.42 |  |  | 3.69 |  |  |  |  |  |  |  |  | 0.003 |  | F = 3.66 |  | p. 18 ✗ “bar annotation: 3.69” | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies (𝐹5,528 = 3.66, 𝑝 = .003).” |

*Why est_E27 is the main estimate:* The only estimate for this estimand.

### E28 — In Experiment 2, combined policy versus learning policy on Perceived learning, for high NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | Figure 11, panel perceived learning, col high NFC | Raw means |  | 3.4 |  |  | 3.69 |  |  |  |  |  |  |  |  | 0.003 |  | F = 3.66 |  | p. 18 ✗ “bar annotation: 3.69” | p. 17 ✓ “Participants high in NFC perceived to have learned significantly more with the accuracy and combined policy than with the SXAI, random or learning policies (𝐹5,528 = 3.66, 𝑝 = .003).” |

*Why est_E28 is the main estimate:* The only estimate for this estimand.

### E29 — In Experiment 2, explanation versus SXAI on Overreliance, for low NFC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29 | main | Figure 9, panel (b) Experiment 2, col low NFC, row overreliance | Raw means |  | 0.59 |  |  | 0.76 |  |  |  |  |  |  |  |  | 0.04 |  | F = 4.48 |  | p. 16 ✗ “bar annotation: 0.76” | p. 17 ✓ “But they also overrelied significantly more on AI when interacting with the explanation policy compared to the SXAI policy (𝐹1,163.3 = 4.48, 𝑝 = .04).” |

*Why est_E29 is the main estimate:* The only estimate for this estimand.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, row combined-SXAI, column high NFC Cohen's d: Effect size of combined policy versus SXAI on learning (excluded outcome) for high NFC
- Figure 7, panel mental demand, column high NFC, bar accuracy: Effect of accuracy policy versus SXAI on mental demand for high NFC
- Figure 8, first scatterplot: Correlation between perceived learning and accuracy for high NFC
- Figure 11, panel mental demand, column high NFC, bar accuracy: Effect of accuracy policy versus SXAI on mental demand for high NFC

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 7 ✓) |
| research_design | "online_rct" (p. 12 ✓) |
| identification_strategy | "random_assignment" (p. 12 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 12 ✓) |
| period_start_year | 2023 (p. 23 ✓) |
| period_start_month | 6 |
| period_end_year | 2023 (p. 23 ✓) |
| period_end_month | 11 |
| sample_size | 964 (p. 15 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 15 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["other"] [proposed: human learning] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study comprises a data collection phase and two evaluation experiments. The metrics involve task performance (immediate decision accuracy) and skill development (human learning, evaluated through questions answered without AI assistance)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "exercise prescription task" |
| task_label | "analytical_problem_solving" (p. 5 ✓) |
| soc_major_group | "29" (p. 5 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Experiment 1 Evaluation" |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "SXAI (Experiment 1)" |
| is_baseline | true |
| control_type | "other_ai" (p. 11 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 102 (p. 23 ✓) |
| arm_description | "presented with AI recommendations and explanations in each question" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_advice" (p. 11 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "accuracy policy (Experiment 1)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 99 (p. 23 ✓) |
| arm_description | "policy optimized for immediate accuracy" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: adaptive AI assistance (dynamic policy)] (p. 9 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "learning policy (Experiment 1)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 115 (p. 23 ✓) |
| arm_description | "policy optimized for learning" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: adaptive AI assistance (dynamic policy)] (p. 9 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "exercise prescription task" |
| task_label | "analytical_problem_solving" (p. 5 ✓) |
| soc_major_group | "29" (p. 5 ✓) |
| task_structure | "closed" (p. 7 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Experiment 2 Evaluation" |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "SXAI (Experiment 2)" |
| is_baseline | true |
| control_type | "other_ai" (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 146 (p. 23 ✓) |
| arm_description | "showing AI recommendation and explanation on each question" (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_advice" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "explanation (Experiment 2)" |
| is_baseline | true |
| control_type | "other_ai" (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 160 (p. 23 ✓) |
| arm_description | "received explanation only as assistance for every question" (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: explanation without decision recommendation] (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "random (Experiment 2)" |
| is_baseline | true |
| control_type | "other_ai" (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 166 (p. 23 ✓) |
| arm_description | "randomly provided one of four types of assistance for each question" (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: random assistance types] (p. 15 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "accuracy policy (Experiment 2)" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 161 (p. 23 ✓) |
| arm_description | "policy optimized for immediate accuracy" (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: adaptive AI assistance (dynamic policy)] (p. 9 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "learning policy (Experiment 2)" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 159 (p. 23 ✓) |
| arm_description | "policy optimized for distal benefits" (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: adaptive AI assistance (dynamic policy)] (p. 9 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "combined policy (Experiment 2)" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "adults in the United States who were fluent in English" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 12 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | 172 (p. 23 ✓) |
| arm_description | "policy that was optimized for both immediate accuracy and learning" (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: adaptive AI assistance (dynamic policy)] (p. 9 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

## The assembled record and its checks

2 task(s), 9 arm(s), 55 result row(s) (24 reference-arm rows, 53 marked main). Quotes found: 138/217.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.67 |  |  |  |  | Figure 6, panel (a) Immediate accuracy, col high NFC |
| T1 | T1 | C | Immediate accuracy | high NFC |  | main | ✓ |  | 0.75 |  |  |  | 0.0003 | Figure 6, panel (a) Immediate accuracy, col high NFC |
| T1 | C |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.65 |  |  |  |  | Figure 6, panel (a) Immediate accuracy, col low NFC |
| T1 | T1 | C | Immediate accuracy | low NFC |  | main | ✓ |  | 0.7 |  |  |  | 0.01 | Figure 6, panel (a) Immediate accuracy, col low NFC |
| T1 | T2 |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.66 |  |  |  |  | Figure 6, panel (a) Immediate accuracy, col high NFC |
| T1 | T1 | T2 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.75 |  |  |  | < .0001 | Figure 6, panel (a) Immediate accuracy, col high NFC |
| T1 | T2 |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.68 |  |  |  |  | Figure 6, panel (a) Immediate accuracy, col low NFC |
| T1 | T1 | T2 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.7 |  |  |  |  | Figure 6, panel (a) Immediate accuracy, col low NFC |
| T1 | C |  | Trust | high NFC |  | reference | ✓ |  | 3.19 |  |  |  |  | Figure 7, panel trust, col high NFC |
| T1 | T1 | C | Trust | high NFC |  | main | ✓ |  | 3.76 |  |  |  |  | Figure 7, panel trust, col high NFC |
| T1 | C |  | Trust | low NFC |  | reference | ✓ |  | 3.09 |  |  |  |  | Figure 7, panel trust, col low NFC |
| T1 | T2 | C | Trust | low NFC |  | main | ✓ |  | 3.56 |  |  |  |  | Figure 7, panel trust, col low NFC |
| T1 | C |  | Perceived learning | high NFC |  | reference | ✓ |  | 3.66 |  |  |  |  | Figure 7, panel perceived learning, col high NFC |
| T1 | T1 | C | Perceived learning | high NFC |  | main | ✓ |  | 3.68 |  |  |  |  | Figure 7, panel perceived learning, col high NFC |
| T1 | C |  | Perceived learning | low NFC |  | reference | ✓ |  | 3.33 |  |  |  |  | Figure 7, panel perceived learning, col low NFC |
| T1 | T2 | C | Perceived learning | low NFC |  | main | ✓ |  | 3.56 |  |  |  |  | Figure 7, panel perceived learning, col low NFC |
| T1 | C |  | Task enjoyment | high NFC |  | reference | ✓ |  | 3.54 |  |  |  |  | Figure 7, panel enjoyed task, col high NFC |
| T1 | T1 | C | Task enjoyment | high NFC |  | main | ✓ |  | 3.62 |  |  |  |  | Figure 7, panel enjoyed task, col high NFC |
| T1 | C |  | Task enjoyment | low NFC |  | reference | ✓ |  | 3.33 |  |  |  |  | Figure 7, panel enjoyed task, col low NFC |
| T1 | T2 | C | Task enjoyment | low NFC |  | main | ✓ |  | 3.5 |  |  |  |  | Figure 7, panel enjoyed task, col low NFC |
| T2 | C2 |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.69 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col high NFC |
| T2 | T3 | C2 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.75 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col high NFC |
| T2 | C2 |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.67 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col low NFC |
| T2 | T3 | C2 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.77 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col low NFC |
| T2 | C3 |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.69 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col high NFC |
| T2 | T3 | C3 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.75 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col high NFC |
| T2 | C3 |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.7 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col low NFC |
| T2 | T3 | C3 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.77 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col low NFC |
| T2 | C4 |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.68 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col high NFC |
| T2 | T3 | C4 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.75 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col high NFC |
| T2 | C4 |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.68 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col low NFC |
| T2 | T3 | C4 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.77 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col low NFC |
| T2 | T4 |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.67 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col high NFC |
| T2 | T3 | T4 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.75 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col high NFC |
| T2 | T4 |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.68 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col low NFC |
| T2 | T3 | T4 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.77 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col low NFC |
| T2 | T3 |  | Immediate accuracy | high NFC |  | reference | ✓ |  | 0.75 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col high NFC |
| T2 | T5 | T3 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.72 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col high NFC |
| T2 | T5 | T3 | Immediate accuracy | high NFC |  | supporting |  |  |  |  | .08 |  |  | text |
| T2 | T3 |  | Immediate accuracy | low NFC |  | reference | ✓ |  | 0.77 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col low NFC |
| T2 | T5 | T3 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.73 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col low NFC |
| T2 | T5 | T3 | Immediate accuracy | low NFC |  | supporting |  |  |  |  | .10 |  |  | text |
| T2 | T5 | T4 | Immediate accuracy | high NFC |  | main | ✓ |  | 0.72 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col high NFC |
| T2 | T5 | T4 | Immediate accuracy | low NFC |  | main | ✓ |  | 0.73 |  |  |  |  | Figure 10, panel (a) Immediate accuracy, col low NFC |
| T2 | C2 |  | Perceived learning | high NFC |  | reference | ✓ |  | 3.55 |  |  |  |  | Figure 11, panel perceived learning, col high NFC |
| T2 | T3 | C2 | Perceived learning | high NFC |  | main | ✓ |  | 3.67 |  |  |  | 0.003 | Figure 11, panel perceived learning, col high NFC |
| T2 | C4 |  | Perceived learning | high NFC |  | reference | ✓ |  | 3.42 |  |  |  |  | Figure 11, panel perceived learning, col high NFC |
| T2 | T3 | C4 | Perceived learning | high NFC |  | main | ✓ |  | 3.67 |  |  |  | 0.003 | Figure 11, panel perceived learning, col high NFC |
| T2 | T4 |  | Perceived learning | high NFC |  | reference | ✓ |  | 3.4 |  |  |  |  | Figure 11, panel perceived learning, col high NFC |
| T2 | T3 | T4 | Perceived learning | high NFC |  | main | ✓ |  | 3.67 |  |  |  | 0.003 | Figure 11, panel perceived learning, col high NFC |
| T2 | T5 | C2 | Perceived learning | high NFC |  | main | ✓ |  | 3.69 |  |  |  | 0.003 | Figure 11, panel perceived learning, col high NFC |
| T2 | T5 | C4 | Perceived learning | high NFC |  | main | ✓ |  | 3.69 |  |  |  | 0.003 | Figure 11, panel perceived learning, col high NFC |
| T2 | T5 | T4 | Perceived learning | high NFC |  | main | ✓ |  | 3.69 |  |  |  | 0.003 | Figure 11, panel perceived learning, col high NFC |
| T2 | C2 |  | Overreliance | low NFC |  | reference | ✓ |  | 0.59 |  |  |  |  | Figure 9, panel (b) Experiment 2, col low NFC, row overreliance |
| T2 | C3 | C2 | Overreliance | low NFC |  | main | ✓ |  | 0.76 |  |  |  | 0.04 | Figure 9, panel (b) Experiment 2, col low NFC, row overreliance |

### Checks: 79 failing, 55 warnings

- **fail** `tasks[0].results[0].stats` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: bar annotation: 0.75; bar annotation: 0.67; y-axis: 0.75 | For accuracy as the objective, both NFC groups inte"
- **fail** `tasks[0].results[1].stats` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: bar annotation: 0.75; bar annotation: 0.67; y-axis: 0.75 | For accuracy as the objective, both NFC groups inte"
- **fail** `tasks[0].results[2].stats` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: bar annotation: 0.75; bar annotation: 0.7; bar annotation: 0.65; y-axis: 0.75 | For accuracy as the objective,"
- **fail** `tasks[0].results[3].stats` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: bar annotation: 0.75; bar annotation: 0.7; bar annotation: 0.65; y-axis: 0.75 | For accuracy as the objective,"
- **fail** `tasks[0].results[3].effect` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: bar annotation: 0.75; bar annotation: 0.7; bar annotation: 0.65; y-axis: 0.75 | For accuracy as the objective,"
- **fail** `tasks[0].results[4].stats` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: bar annotation: 0.75; bar annotation: 0.66; y-axis: 0.75; bar annotation: 0.66 | Participants high in NFC who "
- **fail** `tasks[0].results[5].stats` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: bar annotation: 0.75; bar annotation: 0.66; y-axis: 0.75; bar annotation: 0.66 | Participants high in NFC who "
- **fail** `tasks[0].results[6].stats` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: bar annotation: 0.75; bar annotation: 0.7; bar annotation: 0.68; y-axis: 0.75 | Participants low in NFC intera"
- **fail** `tasks[0].results[7].stats` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: bar annotation: 0.75; bar annotation: 0.7; bar annotation: 0.68; y-axis: 0.75 | Participants low in NFC intera"
- **fail** `tasks[0].results[8].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.76; bar annotation: 3.19"
- **fail** `tasks[0].results[9].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.76; bar annotation: 3.19"
- **fail** `tasks[0].results[9].effect` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.76; bar annotation: 3.19"
- **fail** `tasks[0].results[10].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.56; bar annotation: 3.56; bar annotation: 3.09"
- **fail** `tasks[0].results[11].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.56; bar annotation: 3.56; bar annotation: 3.09"
- **fail** `tasks[0].results[11].effect` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.56; bar annotation: 3.56; bar annotation: 3.09"
- **fail** `tasks[0].results[12].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.68; bar annotation: 3.66"
- **fail** `tasks[0].results[13].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.68; bar annotation: 3.66"
- **fail** `tasks[0].results[13].effect` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.68; bar annotation: 3.66"
- **fail** `tasks[0].results[14].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.33; bar annotation: 3.56; bar annotation: 3.33; bar annotation: 3.56"
- **fail** `tasks[0].results[15].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.33; bar annotation: 3.56; bar annotation: 3.33; bar annotation: 3.56"
- **fail** `tasks[0].results[15].effect` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.33; bar annotation: 3.56; bar annotation: 3.33; bar annotation: 3.56"
- **fail** `tasks[0].results[16].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.62; bar annotation: 3.54"
- **fail** `tasks[0].results[17].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.62; bar annotation: 3.54"
- **fail** `tasks[0].results[17].effect` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.62; bar annotation: 3.54"
- **fail** `tasks[0].results[18].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.54; bar annotation: 3.5; bar annotation: 3.33; bar annotation: 3.56; bar annotation: 3.33; b"
- **fail** `tasks[0].results[19].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.54; bar annotation: 3.5; bar annotation: 3.33; bar annotation: 3.56; bar annotation: 3.33; b"
- **fail** `tasks[0].results[19].effect` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: bar annotation: 3.54; bar annotation: 3.5; bar annotation: 3.33; bar annotation: 3.56; bar annotation: 3.33; b"
- **fail** `tasks[1].results[0].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.69; bar annotation: 0.69; y-axis: 0.75"
- **fail** `tasks[1].results[1].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.69; bar annotation: 0.69; y-axis: 0.75"
- **fail** `tasks[1].results[1].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.69; bar annotation: 0.69; y-axis: 0.75"
- **fail** `tasks[1].results[2].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.67; bar annotation: 0.77; bar annotation: 0.67"
- **fail** `tasks[1].results[3].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.67; bar annotation: 0.77; bar annotation: 0.67"
- **fail** `tasks[1].results[3].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.67; bar annotation: 0.77; bar annotation: 0.67"
- **fail** `tasks[1].results[4].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.69; bar annotation: 0.69; y-axis: 0.75"
- **fail** `tasks[1].results[5].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.69; bar annotation: 0.69; y-axis: 0.75"
- **fail** `tasks[1].results[5].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.69; bar annotation: 0.69; y-axis: 0.75"
- **fail** `tasks[1].results[6].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.72; bar annotation: 0.77; bar annotation: 0.73; bar annotation: 0.7; "
- **fail** `tasks[1].results[7].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.72; bar annotation: 0.77; bar annotation: 0.73; bar annotation: 0.7; "
- **fail** `tasks[1].results[7].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.72; bar annotation: 0.77; bar annotation: 0.73; bar annotation: 0.7; "
- **fail** `tasks[1].results[8].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.68; bar annotation: 0.68; bar annotation: 0.68; y-axis: 0.75"
- **fail** `tasks[1].results[9].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.68; bar annotation: 0.68; bar annotation: 0.68; y-axis: 0.75"
- **fail** `tasks[1].results[9].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.68; bar annotation: 0.68; bar annotation: 0.68; y-axis: 0.75"
- **fail** `tasks[1].results[10].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.68; bar annotation: 0.77; bar annotation: 0.68; bar annotation: 0.68"
- **fail** `tasks[1].results[11].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.68; bar annotation: 0.77; bar annotation: 0.68; bar annotation: 0.68"
- **fail** `tasks[1].results[11].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.68; bar annotation: 0.77; bar annotation: 0.68; bar annotation: 0.68"
- **fail** `tasks[1].results[12].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.67; bar annotation: 0.67; y-axis: 0.75"
- **fail** `tasks[1].results[13].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.67; bar annotation: 0.67; y-axis: 0.75"
- **fail** `tasks[1].results[13].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.67; bar annotation: 0.67; y-axis: 0.75"
- **fail** `tasks[1].results[14].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.68; bar annotation: 0.77; bar annotation: 0.68; bar annotation: 0.68"
- **fail** `tasks[1].results[15].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.68; bar annotation: 0.77; bar annotation: 0.68; bar annotation: 0.68"
- **fail** `tasks[1].results[15].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.68; bar annotation: 0.77; bar annotation: 0.68; bar annotation: 0.68"
- **fail** `tasks[1].results[16].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.72; y-axis: 0.75"
- **fail** `tasks[1].results[17].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.72; y-axis: 0.75"
- **fail** `tasks[1].results[17].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.75; bar annotation: 0.72; y-axis: 0.75"
- **fail** `tasks[1].results[19].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.77; bar annotation: 0.73"
- **fail** `tasks[1].results[20].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.77; bar annotation: 0.73"
- **fail** `tasks[1].results[20].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.77; bar annotation: 0.73"
- **fail** `tasks[1].results[22].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.72; bar annotation: 0.67; bar annotation: 0.67"
- **fail** `tasks[1].results[22].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.72; bar annotation: 0.67; bar annotation: 0.67"
- **fail** `tasks[1].results[23].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.68; bar annotation: 0.73; bar annotation: 0.68; bar annotation: 0.68"
- **fail** `tasks[1].results[23].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 10: bar annotation: 0.68; bar annotation: 0.73; bar annotation: 0.68; bar annotation: 0.68"
- **fail** `tasks[1].results[24].stats` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.67; bar annotation: 3.55; bar annotation: 3.55 | Participants high in NFC perceived to have"
- **fail** `tasks[1].results[25].stats` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.67; bar annotation: 3.55; bar annotation: 3.55 | Participants high in NFC perceived to have"
- **fail** `tasks[1].results[25].effect` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.67; bar annotation: 3.55; bar annotation: 3.55 | Participants high in NFC perceived to have"
- **fail** `tasks[1].results[26].stats` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.67; bar annotation: 3.42; bar annotation: 3.42 | Participants high in NFC perceived to have"
- **fail** `tasks[1].results[27].stats` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.67; bar annotation: 3.42; bar annotation: 3.42 | Participants high in NFC perceived to have"
- **fail** `tasks[1].results[27].effect` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.67; bar annotation: 3.42; bar annotation: 3.42 | Participants high in NFC perceived to have"
- **fail** `tasks[1].results[28].stats` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.67; bar annotation: 3.4; bar annotation: 3.42; bar annotation: 3.47; bar annotation: 3.42; "
- **fail** `tasks[1].results[29].stats` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.67; bar annotation: 3.4; bar annotation: 3.42; bar annotation: 3.47; bar annotation: 3.42; "
- **fail** `tasks[1].results[29].effect` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.67; bar annotation: 3.4; bar annotation: 3.42; bar annotation: 3.47; bar annotation: 3.42; "
- **fail** `tasks[1].results[30].stats` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.69; bar annotation: 3.69; bar annotation: 3.55; bar annotation: 3.69; bar annotation: 3.55 "
- **fail** `tasks[1].results[30].effect` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.69; bar annotation: 3.69; bar annotation: 3.55; bar annotation: 3.69; bar annotation: 3.55 "
- **fail** `tasks[1].results[31].stats` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.69; bar annotation: 3.69; bar annotation: 3.42; bar annotation: 3.69; bar annotation: 3.42 "
- **fail** `tasks[1].results[31].effect` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.69; bar annotation: 3.69; bar annotation: 3.42; bar annotation: 3.69; bar annotation: 3.42 "
- **fail** `tasks[1].results[32].stats` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.69; bar annotation: 3.69; bar annotation: 3.4; bar annotation: 3.42; bar annotation: 3.47; "
- **fail** `tasks[1].results[32].effect` quote_not_found: quote not found in the PDF text (p. 18): "Figure 11: bar annotation: 3.69; bar annotation: 3.69; bar annotation: 3.4; bar annotation: 3.42; bar annotation: 3.47; "
- **fail** `tasks[1].results[33].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 9: bar annotation: 0.76; bar annotation: 0.59 | But they also overrelied significantly more on AI when interactin"
- **fail** `tasks[1].results[34].stats` quote_not_found: quote not found in the PDF text (p. 16): "Figure 9: bar annotation: 0.76; bar annotation: 0.59 | But they also overrelied significantly more on AI when interactin"
- **fail** `tasks[1].results[34].effect` quote_not_found: quote not found in the PDF text (p. 16): "Figure 9: bar annotation: 0.76; bar annotation: 0.59 | But they also overrelied significantly more on AI when interactin"
- **warn** `tasks[1].arms` several_baselines: 3 reference arms and rows compared with a non-reference arm: ['T3', 'T4']
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C2 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C4 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C2 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C2 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C2 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C3 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C3 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C3 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C4 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C4 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C4 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C2 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C2 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C3 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C3 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C3 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C4 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C4 on O1
- **warn** `estimates[est_E11]` duplicate_numbers_across_estimands: the same numbers (mean_treat = 0.75, mean_ref = 0.69) under estimands E11, E13: est_E11, est_E13
- **warn** `estimates[est_E16]` duplicate_numbers_across_estimands: the same numbers (mean_treat = 0.77, mean_ref = 0.68) under estimands E16, E18: est_E16, est_E18
- **info** `estimates[est_E1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E3]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E4]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E5]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E6]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E7]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E8]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E9]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E10]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E11]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E12]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E13]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E14]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E15]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E16]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E17]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E18]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E19_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E19_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E20_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E20_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E21]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E22]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E23]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E24]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E25]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E26]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E27]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E28]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E29]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 9 of 9; outcomes 6 of 6
- estimands: 29 in both runs, 0 only here, 0 only in r2
- estimates: 31 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 8/8, arms 62/72
- design cells over 0 runs and the primary: 76 agree, 9 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: ('other',) by 2 of 3 readings; also () (1)
- `tasks[0].arms[1].ai_role`: 'other' by 2 of 3 readings; also ai_advice (1)
- `tasks[0].arms[2].ai_role`: 'other' by 2 of 3 readings; also ai_advice (1)
- `tasks[1].arms[1].ai_role`: 'ai_advice' by 2 of 3 readings; also other (1)
- `tasks[1].arms[2].ai_role`: 'other' by 2 of 3 readings; also ai_advice (1)
- `tasks[1].arms[3].ai_role`: 'other' by 2 of 3 readings; also ai_advice (1)
- `tasks[1].arms[4].ai_role`: 'other' by 2 of 3 readings; also ai_advice (1)
- `tasks[1].arms[5].ai_role`: 'other' by 2 of 3 readings; also ai_advice (1)
