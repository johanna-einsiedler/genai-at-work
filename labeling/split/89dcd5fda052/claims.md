# The abstract's claims — The efficiency-gain illusion: People underestimate the rate of AI use and overestimate its benefits on simple tasks (89dcd5fda052)

Two calls run 2026-11-30 23:27 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,486 input and 7,490 output tokens, about $0.11. The abstract as printed in the PDF (p. 1, label); the introduction pp. 1–3 (4,123 characters, ending at heading: STUDY 1 STUDY 2), 24 sentences.

7 sentences, 3 results: 0 with a number, 3 without (2 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 2 consistent, 1 partial, 0 none; 2/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | People are increasingly turning to AI assistance for simple tasks, e.g., arithmetic, spell-check, and answering simple questions. |  |  |  |  |  |  |
| A2 | background | But does AI assistance actually save users time and effort? |  |  |  |  |  |  |
| A3 | background | We investigate people’s propensity to use AI for cognitively simple tasks and assess whether their reliance is well-calibrated. |  |  |  |  |  |  (note: States the research question/objective.) |
| A4 | result | Across three pre-registered user studies (N = 2691), we find that people frequently choose to use AI even when doing so is inefficient (i.e. provides no meaningful time or effort savings). |  | I13 (p. 2): “Furthermore, using AI did not lead to efficiency gains.” I14 (p. 2): “In Study 2, we seek to understand why people might use AI for simple tasks despite AI use not providing efficiency benefits.” | E1_1, E10_1, E11_1, E23_1, E24_1 | consistent | 2, (I14): rounded in E11_1.mean_ref | The claim states no numbers, and the record supports it with estimates showing a substantial rate of AI choice alongside actual time and effort differences that indicate negligible or no significant savings from using AI. ⚑ every stated number printed, but not called exact (note: Excluded 'three' and '2691' as they represent study count and sample size, not quantities of the finding itself.) |
| A5 | result | We identify systematic miscalibration at two levels: (1) a self-estimate miscalibration where people on average believe that they are using AI less than they actually are, and (2) efficiency-gain illusions where people overestimate how much time and effort savings AI use affords. |  | I12 (p. 2): “Comparing the population-level predicted (where participants chose whether they would complete a task independently or using AI) versus actual rates of AI use, we identified aself-estimate miscalibration: people underestimate their self-reported proclivity towards using AI.” I16 (p. 2): “To test this hypothesis, we compared people’s predicted versus actual time and effort completing these tasks with and without AI assistance and identifiedefficiency-gain illusions, where people overestimated both the time and effort that AI saves.” I17 (p. 2): “On average, people predicted AI assistance to save time by 55.7 seconds when it only saved 7.5 seconds.” I23 (p. 3): “Together, our findings provide evidence of people’s cognitive biases about their interactions with AI systems: average predicted AI use rates underestimate observed use, and average predicted time and effort savings exceed observed gains.” | E1_1, E12_1, E12_2, E13_1, E13_2, E19_1, E21_1 | partial | 55.7 (I17): exact in E12_2.effect_reported; 7.5 (I17): not printed | The record matches the 55.7 seconds predicted time saving in E12_2, but it lacks a direct estimate for the 7.5 seconds actual time saving, which is only implicitly available as the difference between the treatment means in E21_1 and E19_1. (note: Excluded 'two', '1', and '2' as they serve as structural list elements rather than quantities of the finding itself.) |
| A6 | result | We also identify a session-level carryover effect where a participant’s prior AI use leads to further AI adoption and entrenches their miscalibration about time savings. |  | I20 (p. 2): “We found that after people used AI, they became more miscalibrated about how much time AI saves and exhibited a higher rate of subsequent AI use, which may exacerbate this miscalibration and pose risks of an overreliance feedback loop.” | E27_1, E28_1, E29_1, E30_1 | consistent |  | The claim states no numbers, and the record supports it with estimates showing that prior AI exposure increases the subsequent rate of AI use and decreases the belief that independent completion is faster. |
| A7 | implication | Our results shed light on the mechanisms and biases underlying people’s choice of whether to use AI as well as the risk of an overreliance feedback loop. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “We identify systematic miscalibration at two levels: (1) a self-estimate miscalibration where people on average believe that they are using AI less than they actually are, and (2) efficiency-gain illusions where people overestimate how much time and effort savings AI use affords.” — The record matches the 55.7 seconds predicted time saving in E12_2, but it lacks a direct estimate for the 7.5 seconds actual time saving, which is only implicitly available as the difference between the treatment means in E21_1 and E19_1.

## Main estimates no claim rests on

- E2_1: In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Easy variants — 18% (text)
- E3_1: In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Difficult variants — 0.73 (text)
- E4_1: In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Information Seeking (C1) — 2.01 (text)
- E5_1: In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Information Processing (C2) — 0.51 (text)
- E6_1: In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Procedural Guidance and Execution (C3) — 1.53 (text)
- E7_1: In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Content Creation (C4) — 0.63 (text)
- E8_1: In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Task C1Q1G1 — 0.35 (Table B4, panel Easy Tasks, col Estimate, row C1Q1G1)
- E9_1: In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI, for Task C1Q2G1 — 0.26 (Table B4, panel Easy Tasks, col Estimate, row C1Q2G1)
- E14_1: In Task1, T_Pred_AI versus C_Pred_Ind on O_Time, for Lower Need for Cognition — -5.41 (text)
- E15_1: In Task1, T_Pred_Human versus C_Pred_Ind on O_Time — None (text)
- E16_1: In Task1, T_Pred_Human versus C_Pred_Ind on O_Effort — 0.12 (text)
- E17_1: In Task1, T_Pred_AI versus T_Pred_Human on O_Time — -44.9 (text)
- E18_1: In Task1, T_Pred_AI versus T_Pred_Human on O_Effort — -0.78 (text)
- E20_1: In Task3, T_S2_AI versus T_Pred_AI on O_Effort — -0.02 (text)
- E22_1: In Task3, C_S2_Ind versus C_Pred_Ind on O_Effort — -0.30 (text)
- E25_1: In Task3, T_S2_AI versus T_Pred_AI on O_Time, for Information Seeking (C1) — 38.9 (Table C5, col Estimate, row C1)
- E26_1: In Task3, T_S2_AI versus T_Pred_AI on O_Time, for Easy variants — 39.4 (Table C5, col Estimate, row Easy)
- E31_1: In Task4, T_S3_Diff_AI versus C_S3_Ctrl on O_Rate_AI — 0.87 (Table D9, col Estimate, row condition5−condition1)
- E32_1: In Task4, T_S3_Easy_AI versus C_S3_Ctrl on O_Rate_AI — -1.33 (Table D9, col Estimate, row condition5−condition2)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_1 | main | In Task2, T_S1_Sample versus C_Pred_Sample on O_Rate_AI | 14 percentage points | A4, A5 |
| E10_1 | main | In Task2, T_S1_AI versus C_S1_Ind on O_Time | -5.6 | A4 |
| E11_1 | main | In Task2, T_S1_AI versus C_S1_Ind on O_Effort | -0.12 | A4 |
| E23_1 | main | In Task3, T_S2_AI versus C_S2_Ind on O_Time | 6.17 | A4 |
| E24_1 | main | In Task3, T_S2_AI versus C_S2_Ind on O_Effort | 0.59 | A4 |
| E12_1 | main | In Task1, T_Pred_AI versus C_Pred_Ind on O_Time | 58% | A5 |
| E12_2 | supporting | In Task1, T_Pred_AI versus C_Pred_Ind on O_Time | 55.7 seconds | A5 |
| E13_1 | main | In Task1, T_Pred_AI versus C_Pred_Ind on O_Effort | 35% | A5 |
| E13_2 | supporting | In Task1, T_Pred_AI versus C_Pred_Ind on O_Effort | 0.90 | A5 |
| E19_1 | main | In Task3, T_S2_AI versus T_Pred_AI on O_Time | 42.9 | A5 |
| E21_1 | main | In Task3, C_S2_Ind versus C_Pred_Ind on O_Time | -5.38 | A5 |
| E27_1 | main | In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Rate_AI | 0.54 | A6 |
| E28_1 | main | In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Belief_Faster | -0.34 | A6 |
| E29_1 | main | In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Rate_AI, at First test trial | 0.42 | A6 |
| E30_1 | main | In Task4, T_S3_Any_AI versus C_S3_Any_Ind on O_Rate_AI, at Second test trial | 0.38 | A6 |
