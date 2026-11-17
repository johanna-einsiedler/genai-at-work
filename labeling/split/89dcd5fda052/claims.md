# The abstract's claims — The efficiency-gain illusion: People underestimate the rate of AI use and overestimate its benefits on simple tasks (89dcd5fda052)

Two calls run 2026-11-17 16:47 with gemini-3.1-pro-preview, prompt version de773e57b5; 16,575 input and 8,055 output tokens, about $0.13. The abstract as printed in the PDF (p. 1, label); the introduction pp. 1–3 (4,123 characters, ending at heading: STUDY 1 STUDY 2), 24 sentences.

7 sentences, 3 results: 0 with a number, 3 without (2 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 2 consistent, 1 partial, 0 none; 1/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | People are increasingly turning to AI assistance for simple tasks, e.g., arithmetic, spell-check, and answering simple questions. |  |  |  |  |  |  |
| A2 | background | But does AI assistance actually save users time and effort? |  |  |  |  |  |  |
| A3 | background | We investigate people’s propensity to use AI for cognitively simple tasks and assess whether their reliance is well-calibrated. |  |  |  |  |  |  (note: States the research question/objective.) |
| A4 | result | Across three pre-registered user studies (N = 2691), we find that people frequently choose to use AI even when doing so is inefficient (i.e. provides no meaningful time or effort savings). |  | I13 (p. 2): “Furthermore, using AI did not lead to efficiency gains.” I14 (p. 2): “In Study 2, we seek to understand why people might use AI for simple tasks despite AI use not providing efficiency benefits.” | est_1, est_8, est_9, est_25, est_28, est_36, est_37 | consistent | 2, (I14): rounded in est_9.mean_ref |  ⚑ every stated number printed, but not called exact (note: Excluded 'three' and '2691' as they represent study count and sample size, not quantities of the finding itself.) |
| A5 | result | We identify systematic miscalibration at two levels: (1) a self-estimate miscalibration where people on average believe that they are using AI less than they actually are, and (2) efficiency-gain illusions where people overestimate how much time and effort savings AI use affords. |  | I12 (p. 2): “Comparing the population-level predicted (where participants chose whether they would complete a task independently or using AI) versus actual rates of AI use, we identified aself-estimate miscalibration: people underestimate their self-reported proclivity towards using AI.” I16 (p. 2): “To test this hypothesis, we compared people’s predicted versus actual time and effort completing these tasks with and without AI assistance and identifiedefficiency-gain illusions, where people overestimated both the time and effort that AI saves.” I17 (p. 2): “On average, people predicted AI assistance to save time by 55.7 seconds when it only saved 7.5 seconds.” I23 (p. 3): “Together, our findings provide evidence of people’s cognitive biases about their interactions with AI systems: average predicted AI use rates underestimate observed use, and average predicted time and effort savings exceed observed gains.” | est_1, est_10, est_12, est_17, est_19, est_21, est_23, est_25, est_28 | partial | 55.7 (I17): not printed; 7.5 (I17): not printed | The claim states time savings of 55.7 seconds (predicted) and 7.5 seconds (actual), which the record lacks as explicit estimates, though they can be computed from the reported means (97.1 vs 41.4 in est_10, and 93.7 in est_21 vs 86.2 in est_17). (note: Excluded 'two', '1', and '2' as they serve as structural list elements rather than quantities of the finding itself.) |
| A6 | result | We also identify a session-level carryover effect where a participant’s prior AI use leads to further AI adoption and entrenches their miscalibration about time savings. |  | I20 (p. 2): “We found that after people used AI, they became more miscalibrated about how much time AI saves and exhibited a higher rate of subsequent AI use, which may exacerbate this miscalibration and pose risks of an overreliance feedback loop.” | est_30, est_31, est_32, est_33 | consistent |  |  |
| A7 | implication | Our results shed light on the mechanisms and biases underlying people’s choice of whether to use AI as well as the risk of an overreliance feedback loop. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “We identify systematic miscalibration at two levels: (1) a self-estimate miscalibration where people on average believe that they are using AI less than they actually are, and (2) efficiency-gain illusions where people overestimate how much time and effort savings AI use affords.” — The claim states time savings of 55.7 seconds (predicted) and 7.5 seconds (actual), which the record lacks as explicit estimates, though they can be computed from the reported means (97.1 vs 41.4 in est_10, and 93.7 in est_21 vs 86.2 in est_17).

## Main estimates no claim rests on

- est_3: In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for easy task variants — 1.42 (text)
- est_4: In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for difficult task variants — 0.73 (text)
- est_5: In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for individual tasks — 0.35 (Table B4, panel Easy Tasks, col Estimate, row C1Q1G1)
- est_6: In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for selective users (excluding extreme data) — 0.78 (text)
- est_7: In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for by AIAS score — 0.26 (text)
- est_11: In T1, C_Pred_AI versus C_Pred_Ind on O_Time, for higher vs lower NFC — -5.41 (text)
- est_13: In T1, T_Pred_Other versus C_Pred_Ind on O_Time, for full sample — None (text)
- est_14: In T1, T_Pred_Other versus C_Pred_Ind on O_Effort, for full sample — 0.12 (text)
- est_15: In T1, T_Pred_Other versus C_Pred_AI on O_Time, for full sample — -44.9 (text)
- est_16: In T1, T_Pred_Other versus C_Pred_AI on O_Effort, for full sample — -0.78 (text)
- est_18: In T1, T_S2_AI versus C_Pred_AI on O_Time, for Easy — 39.4 (Table C5, col Estimate, row Easy)
- est_20: In T1, T_S2_AI versus C_Pred_AI on O_Effort, for Easy — -0.009 (Table C6, col AI | Est, row Easy)
- est_22: In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for Easy — -8.93 (text)
- est_24: In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for Easy — -0.29 (Table C6, col Independent | Est, row Easy)
- est_26: In T1, T_S2_AI versus C_S2_Ind on O_Time, for Easy task variants — 10.0 (text)
- est_27: In T1, T_S2_AI versus C_S2_Ind on O_Time, for individual tasks — 89.31 (text)
- est_29: In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_MD, for full sample — 1.39 (Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row mental demand)
- est_34: In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_S3_EffortBelief, for full sample — 0.08 (text)
- est_35: In T2, T_S3_AI_Hard versus C_S3_Control on O_Rate, for full sample — 0.87 (Table D9, col Estimate, row condition5−condition1)
- est_38: In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_Diff, for full sample — 0.27 (text)
- est_39: In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_SpeedupBelief, for full sample — -0.50 (text)
- E18: In T1, T_S2_AI versus C_Pred_AI on O_Time, for Difficult — 46.6 (Table C5, col Estimate, row Difficult)
- E19: In T1, T_S2_AI versus C_Pred_AI on O_Time, for C1 — 38.9 (Table C5, col Estimate, row C1)
- E20: In T1, T_S2_AI versus C_Pred_AI on O_Time, for C2 — 65.1 (Table C5, col Estimate, row C2)
- E21: In T1, T_S2_AI versus C_Pred_AI on O_Time, for C3 — 41.0 (Table C5, col Estimate, row C3)
- E22: In T1, T_S2_AI versus C_Pred_AI on O_Time, for C4 — 26.8 (Table C5, col Estimate, row C4)
- E25: In T1, T_S2_AI versus C_Pred_AI on O_Effort, for Difficult — -0.04 (Table C6, col Est, row Difficult)
- E26: In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C1 — 0.10 (Table C6, col Est, row C1)
- E27: In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C2 — -0.11 (Table C6, col Est, row C2)
- E28: In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C3 — -0.01 (Table C6, col Est, row C3)
- E29: In T1, T_S2_AI versus C_Pred_AI on O_Effort, for C4 — -0.07 (Table C6, col Est, row C4)
- E32: In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for C1 — −9.56 (text)
- E33: In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for C4 — −21.62 (text)
- E36: In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for Difficult — -0.32 (Table C6, col Est, row Difficult)
- E37: In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C1 — -0.18 (Table C6, col Est, row C1)
- E38: In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C2 — -0.39 (Table C6, col Est, row C2)
- E39: In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C3 — -0.29 (Table C6, col Est, row C3)
- E40: In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for C4 — -0.35 (Table C6, col Est, row C4)
- E47: In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_Hur, for full sample — 0.94 (Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row hurried)
- E48: In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_Suc, for full sample — 0.32 (Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row successful)
- E49: In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_HW, for full sample — 1.37 (Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row hard work)
- E50: In T1, C_Pred_AI versus C_Pred_Ind on O_Eff_Ins, for full sample — 0.51 (Table C7, panel Predicted Independent vs. Predicted AI, col Estimate, row insecure)
- E51: In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_MD, for full sample — 0.26 (Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row mental demand)
- E52: In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_Hur, for full sample — 0.12 (Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row hurried)
- E53: In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_Suc, for full sample — 0.05 (Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row successful)
- E54: In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_HW, for full sample — 0.26 (Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row hard work)
- E55: In T1, T_Pred_Other versus C_Pred_Ind on O_Eff_Ins, for full sample — -0.08 (Table C7, panel Predicted Independent vs. Predicted Another Participant, col Estimate, row insecure)
- E56: In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_MD, for full sample — -0.26 (Table C7, panel Actual vs. Predicted (Independent), col Estimate, row mental demand)
- E57: In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_Hur, for full sample — -0.49 (Table C7, panel Actual vs. Predicted (Independent), col Estimate, row hurried)
- E58: In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_Suc, for full sample — -0.09 (Table C7, panel Actual vs. Predicted (Independent), col Estimate, row successful)
- E59: In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_HW, for full sample — -0.26 (Table C7, panel Actual vs. Predicted (Independent), col Estimate, row hard work)
- E60: In T1, C_S2_Ind versus C_Pred_Ind on O_Eff_Ins, for full sample — -0.39 (Table C7, panel Actual vs. Predicted (Independent), col Estimate, row insecure)
- E61: In T1, T_S2_AI versus C_Pred_AI on O_Eff_MD, for full sample — 0.18 (Table C7, panel Actual vs. Predicted (AI), col Estimate, row mental demand)
- E62: In T1, T_S2_AI versus C_Pred_AI on O_Eff_Hur, for full sample — 0.02 (Table C7, panel Actual vs. Predicted (AI), col Estimate, row hurried)
- E63: In T1, T_S2_AI versus C_Pred_AI on O_Eff_Suc, for full sample — -0.22 (Table C7, panel Actual vs. Predicted (AI), col Estimate, row successful)
- E64: In T1, T_S2_AI versus C_Pred_AI on O_Eff_HW, for full sample — 0.13 (Table C7, panel Actual vs. Predicted (AI), col Estimate, row hard work)
- E65: In T1, T_S2_AI versus C_Pred_AI on O_Eff_Ins, for full sample — -0.20 (Table C7, panel Actual vs. Predicted (AI), col Estimate, row insecure)
- E66: In T1, T_S2_AI versus C_S2_Ind on O_Eff_MD, for full sample — 0.94 (Table C7, panel Actual Independent vs. Actual AI, col Estimate, row mental demand)
- E67: In T1, T_S2_AI versus C_S2_Ind on O_Eff_Hur, for full sample — 0.36 (Table C7, panel Actual Independent vs. Actual AI, col Estimate, row hurried)
- E68: In T1, T_S2_AI versus C_S2_Ind on O_Eff_Suc, for full sample — 0.40 (Table C7, panel Actual Independent vs. Actual AI, col Estimate, row successful)
- E69: In T1, T_S2_AI versus C_S2_Ind on O_Eff_HW, for full sample — 0.95 (Table C7, panel Actual Independent vs. Actual AI, col Estimate, row hard work)
- est_1.2: In T1, T_S2_AI versus C_S2_Ind on O_Eff_Ins, for full sample — 0.30 (Table C7, panel Actual Independent vs. Actual AI, col Estimate, row insecure)
- est_2.2: In T2, T_S3_AI_Easy versus C_S3_Control on O_Rate, for full sample — -1.33 (Table D9, col Estimate, row condition5−condition2)
- est_3.2: In T2, C_S3_Ind_Hard versus C_S3_Control on O_Rate, for full sample — 0.11 (Table D9, col Estimate, row condition5−condition3)
- est_4.2: In T2, C_S3_Ind_Easy versus C_S3_Control on O_Rate, for full sample — -0.10 (Table D9, col Estimate, row condition5−condition4)
- est_5.2: In T2, T_S3_AI_Hard versus T_S3_AI_Easy on O_Rate, for full sample — -0.46 (Table D9, col Estimate, row condition1−condition2)
- est_6.2: In T2, T_S3_AI_Hard versus C_S3_Ind_Hard on O_Rate, for full sample — 0.76 (Table D9, col Estimate, row condition1−condition3)
- est_7.2: In T2, T_S3_AI_Hard versus C_S3_Ind_Easy on O_Rate, for full sample — 0.96 (Table D9, col Estimate, row condition1−condition4)
- est_8.2: In T2, T_S3_AI_Easy versus C_S3_Ind_Hard on O_Rate, for full sample — 1.22 (Table D9, col Estimate, row condition2−condition3)
- est_9.2: In T2, T_S3_AI_Easy versus C_S3_Ind_Easy on O_Rate, for full sample — 1.42 (Table D9, col Estimate, row condition2−condition4)
- est_10.2: In T2, C_S3_Ind_Hard versus C_S3_Ind_Easy on O_Rate, for full sample — 0.21 (Table D9, col Estimate, row condition3−condition4)
- est_11.2: In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_EffortBelief, for full sample — 0.41 (text)
- est_12.2: In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_S3_Conf, for full sample — -0.09 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_1 | main | In T1, T_S1_Choice versus C_Pred_Rate on O_Rate, for full sample | 14 percentage points | A4, A5 |
| est_8 | main | In T1, T_S1_AI versus C_S1_Ind on O_Time, for full sample | -5.6 | A4 |
| est_9 | main | In T1, T_S1_AI versus C_S1_Ind on O_Effort, for full sample | -0.12 | A4 |
| est_25 | main | In T1, T_S2_AI versus C_S2_Ind on O_Time, for full sample | 6.17 | A4, A5 |
| est_28 | main | In T1, T_S2_AI versus C_S2_Ind on O_Effort, for full sample | 0.59 | A4, A5 |
| est_36 | main | In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_Time, for full sample | 7.06 | A4 |
| est_37 | main | In T2, T_S3_Test_AI versus C_S3_Test_Ind on O_Effort, for full sample | -0.11 | A4 |
| est_10 | main | In T1, C_Pred_AI versus C_Pred_Ind on O_Time, for full sample | 58 | A5 |
| est_12 | main | In T1, C_Pred_AI versus C_Pred_Ind on O_Effort, for full sample | 35 | A5 |
| est_17 | main | In T1, T_S2_AI versus C_Pred_AI on O_Time, for full sample | 42.9 | A5 |
| est_19 | main | In T1, T_S2_AI versus C_Pred_AI on O_Effort, for full sample | -0.02 | A5 |
| est_21 | main | In T1, C_S2_Ind versus C_Pred_Ind on O_Time, for full sample | -5.38 | A5 |
| est_23 | main | In T1, C_S2_Ind versus C_Pred_Ind on O_Effort, for full sample | -0.30 | A5 |
| est_30 | main | In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_Rate, for full sample | 0.54 | A6 |
| est_31 | main | In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_Rate, for full sample, at First test trial | 0.42 | A6 |
| est_32 | main | In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_Rate, for full sample, at Second test trial | 0.38 | A6 |
| est_33 | main | In T2, T_S3_AI_Exposed versus C_S3_Ind_Exposed on O_S3_SpeedupBelief, for full sample | -0.34 | A6 |
