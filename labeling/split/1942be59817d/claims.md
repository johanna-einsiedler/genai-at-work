# The abstract's claims — Generative AI Enhances Team Performance and Reduces Need for Traditional Teams (1942be59817d)

Two calls run 2026-11-17 12:29 with gemini-3.1-pro-preview, prompt version de773e57b5; 19,774 input and 5,491 output tokens, about $0.11. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 3–18 (31,821 characters, ending at cap), 169 sentences.

8 sentences, 5 results: 0 with a number, 5 without (1 given one by the introduction); 5 restated in the introduction. Against the record: 0 exact, 4 consistent, 0 partial, 1 none; 0/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Recent advancements in generative artificial intelligence (AI) have transformed collaborative work processes, yet the impact on team performance remains underexplored. |  |  |  |  |  |  |
| A2 | method | Here we examine the role of generative AI in enhancing or replacing traditional team dynamics using a randomized controlled experiment with 435 participants across 122 teams. | 435, 122 |  |  |  |  |  |
| A3 | result | We show that teams augmented with generative AI significantly outperformed those relying solely on human collaboration across various performance measures. |  | I31 (p. 6): “Consistent with prior findings that generative AI improves productivity (Noy & Zhang, 2023), AI-assisted teams consistently outperformed human-only teams across all performance dimensions.” I53 (p. 8): “Our findings indicate that while AI-assisted teams outperform human-only teams, the benefits of AI integration are complex and multifaceted.” | E1_main, E2_main, E3_main | consistent |  |  |
| A4 | result | Interestingly, teams with multiple AIs did not exhibit further gains, indicating diminishing returns with increased AI integration. |  | I36 (p. 6): “In particular, the structure of AI integration—whether a single AI or multiple AI units—did not result in significant differences in average performance.” I37 (p. 6): “Teams with multiple AI units did not necessarily outperform those with a single AI, suggesting diminishing returns for increased” | E13_main, E14_main, E15_main | consistent |  |  |
| A5 | result | Our analysis suggests that centralized AI usage by a few team members is more effective than distributed engagement. |  | I39 (p. 7): “Analyzing human-AI interaction mechanisms, particularly in the multiple-AI condition, revealed that more centralized AI usage—where one or a few team members engaged more deeply with AI—yielded better team outcomes.” |  | none | one (I39): not printed | The record lacks estimates for the effect of centralized versus distributed AI usage within teams. |
| A6 | result | Additionally, individual-AI pairs matched the performance of conventional teams, suggesting a reduced need for traditional team structures in some contexts. |  | I47 (p. 7): “When individual-AI pairs dedicated similar amounts of time to tasks as teams, their performance matched that of human-only teams but still lagged behind AI-assisted teams.” I48 (p. 7): “This suggests that while individual-AI pairs can reach the performance levels of traditional teams if they spend sufficient time on tasks, AI-assisted teams still hold an advantage.” I54 (p. 8): “Individual-AI pairs completed tasks in a shorter of amount of time and could match human-only team performance when spending a similar amount of time on the tasks, suggesting potential for reducing reliance on traditional teams.” | E28_main, E29_main, E30_main, E36_main, E37_main, E38_main, E39_main | consistent |  |  (note: The abstract does not specify that individual-AI pairs matched conventional teams only when they spent similar amounts of time on tasks, which is stated in the introduction.) |
| A7 | result | However, despite this capability, individual-AI pairs still fell short of the performance levels achieved by AI-assisted teams. |  | I47 (p. 7): “When individual-AI pairs dedicated similar amounts of time to tasks as teams, their performance matched that of human-only teams but still lagged behind AI-assisted teams.” I48 (p. 7): “This suggests that while individual-AI pairs can reach the performance levels of traditional teams if they spend sufficient time on tasks, AI-assisted teams still hold an advantage.” I55 (p. 8): “However, considering that AI-assisted teams still outperformed individual-AI pairs, the inherent advantages of collaboration remain significant, highlighting the importance of balancing AI integration with human teamwork to optimize productivity and innovation.” | E40_main, E41_main, E42_main | consistent |  |  |
| A8 | implication | These findings underscore that while generative AI can replace some traditional team functions, more comprehensively integrating AI within team structures provides superior benefits, enhancing overall effectiveness beyond individual efforts. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (none): “Our analysis suggests that centralized AI usage by a few team members is more effective than distributed engagement.” — The record lacks estimates for the effect of centralized versus distributed AI usage within teams.

## Main estimates no claim rests on

- E4_main: In task1, T3_ai_team versus C1_human on overall, for Full sample (controlled for time) — 0.422*** (Table 9, col (2) Overall, row AI team (Single & Multiple))
- E5_main: In task1, T3_ai_team versus C1_human on novelty, for Full sample (controlled for time) — 0.372** (Table 9, col (4) Novelty, row AI team (Single & Multiple))
- E6_main: In task1, T3_ai_team versus C1_human on usefulness, for Full sample (controlled for time) — 0.251* (Table 9, col (6) Usefulness, row AI team (Single & Multiple))
- E7_main: In task1, T1_single versus C1_human on overall, for Full sample — 0.410** (Table 2, col (2) Overall, row Single-AI team)
- E8_main: In task1, T1_single versus C1_human on novelty, for Full sample — 0.308* (Table 2, col (4) Novelty, row Single-AI team)
- E9_main: In task1, T1_single versus C1_human on usefulness, for Full sample — 0.198 (Table 2, col (6) Usefulness, row Single-AI team)
- E10_main: In task1, T2_multiple versus C1_human on overall, for Full sample — 0.425** (Table 2, col (2) Overall, row Multiple-AI team)
- E11_main: In task1, T2_multiple versus C1_human on novelty, for Full sample — 0.385** (Table 2, col (4) Novelty, row Multiple-AI team)
- E12_main: In task1, T2_multiple versus C1_human on usefulness, for Full sample — 0.311* (Table 2, col (6) Usefulness, row Multiple-AI team)
- E16_main: In task1, T2_multiple versus C2_single on overall, for Team IQ interaction — 0.279* (Table 5, col (1) Overall, row Multiple-AI team*Team IQ)
- E17_main: In task1, T2_multiple versus C2_single on novelty, for Team IQ interaction — 0.210 (Table 5, col (2) Novelty, row Multiple-AI team*Team IQ)
- E18_main: In task1, T2_multiple versus C2_single on usefulness, for Team IQ interaction — 0.243* (Table 5, col (3) Usefulness, row Multiple-AI team*Team IQ)
- E19_main: In task1, T2_multiple versus C2_single on overall, for Team size interaction — 0.288** (Table 5, col (4) Overall, row Multiple-AI team*Team size)
- E20_main: In task1, T2_multiple versus C2_single on novelty, for Team size interaction — 0.235* (Table 5, col (5) Novelty, row Multiple-AI team*Team size)
- E21_main: In task1, T2_multiple versus C2_single on usefulness, for Team size interaction — 0.252* (Table 5, col (6) Usefulness, row Multiple-AI team*Team size)
- E22_main: In task1, T2_multiple versus C2_single on overall, for Team familiarity interaction — 0.248* (Table 5, col (7) Overall, row Multiple-AI team*Team familiarity)
- E23_main: In task1, T2_multiple versus C2_single on novelty, for Team familiarity interaction — 0.275* (Table 5, col (8) Novelty, row Multiple-AI team*Team familiarity)
- E24_main: In task1, T2_multiple versus C2_single on usefulness, for Team familiarity interaction — 0.278** (Table 5, col (9) Usefulness, row Multiple-AI team*Team familiarity)
- E25_main: In task1, T4_individual versus C1_human on overall, for Full sample — -0.378** (Table 6, col (2) Overall, row Individual-AI pair)
- E26_main: In task1, T4_individual versus C1_human on novelty, for Full sample — -0.410*** (Table 6, col (4) Novelty, row Individual-AI pair)
- E27_main: In task1, T4_individual versus C1_human on usefulness, for Full sample — -0.438*** (Table 6, col (6) Usefulness, row Individual-AI pair)
- E34_main: In task1, T3_ai_team versus C1_human on time, for Full sample — 0.037 (Table 7, col (1) Task Completion Time, row AI team)
- E35_main: In task1, T2_multiple versus C2_single on time, for Full sample — 0.128* (Table 7, col (2) Task Completion Time, row Multiple-AI team)
- E43_main: In task1, T3_ai_team versus C1_human on coordination, for Full sample — 0.010 (Table 16, col (2) Team Coordination, row AI team (Single & Multiple))
- E44_main: In task1, T3_ai_team versus C1_human on potency, for Full sample — 0.313** (Table 16, col (4) Team Potency, row AI team (Single & Multiple))
- E45_main: In task1, T3_ai_team versus C1_human on elaboration, for Full sample — 0.105 (Table 16, col (6) Team Information Elaboration, row AI team (Single & Multiple))
- E46_main: In task1, T3_ai_team versus C1_human on satisfaction, for Full sample — 0.266* (Table 16, col (8) Team Satisfaction, row AI team (Single & Multiple))
- E47_main: In task1, T2_multiple versus C2_single on coordination, for Full sample — -0.021 (Table 17, col (2) Team Coordination, row Multiple-AI team)
- E48_main: In task1, T2_multiple versus C2_single on potency, for Full sample — -0.074 (Table 17, col (4) Team Potency, row Multiple-AI team)
- E49_main: In task1, T2_multiple versus C2_single on elaboration, for Full sample — -0.003 (Table 17, col (6) Team Information Elaboration, row Multiple-AI team)
- E50_main: In task1, T2_multiple versus C2_single on satisfaction, for Full sample — 0.031 (Table 17, col (8) Team Satisfaction, row Multiple-AI team)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_main | main | In task1, T3_ai_team versus C1_human on overall, for Full sample | 0.417*** | A3 |
| E2_main | main | In task1, T3_ai_team versus C1_human on novelty, for Full sample | 0.344** | A3 |
| E3_main | main | In task1, T3_ai_team versus C1_human on usefulness, for Full sample | 0.250* | A3 |
| E13_main | main | In task1, T2_multiple versus C2_single on overall, for Full sample | -0.020 | A4 |
| E14_main | main | In task1, T2_multiple versus C2_single on novelty, for Full sample | 0.052 | A4 |
| E15_main | main | In task1, T2_multiple versus C2_single on usefulness, for Full sample | 0.092 | A4 |
| E28_main | main | In task1, T4_individual versus C1_human on overall, for Full sample (controlled for time) | -0.153 | A6 |
| E29_main | main | In task1, T4_individual versus C1_human on novelty, for Full sample (controlled for time) | -0.173 | A6 |
| E30_main | main | In task1, T4_individual versus C1_human on usefulness, for Full sample (controlled for time) | -0.188 | A6 |
| E36_main | main | In task1, T4_individual versus C1_human on time, for Full sample | -0.659*** | A6 |
| E37_main | main | In task1, T4_individual versus C1_human on overall, for CEM sample | -0.097 | A6 |
| E38_main | main | In task1, T4_individual versus C1_human on novelty, for CEM sample | -0.126 | A6 |
| E39_main | main | In task1, T4_individual versus C1_human on usefulness, for CEM sample | -0.184 | A6 |
| E40_main | main | In task1, T4_individual versus C3_ai_team on overall, for CEM sample | -0.706*** | A7 |
| E41_main | main | In task1, T4_individual versus C3_ai_team on novelty, for CEM sample | -0.689*** | A7 |
| E42_main | main | In task1, T4_individual versus C3_ai_team on usefulness, for CEM sample | -0.577*** | A7 |
