# The abstract's claims — Cognitive offloading and the speedup illusion in human-AI interaction (ad557585ae81)

Two calls run 2026-11-30 23:29 with gemini-3.1-pro-preview, prompt version de773e57b5; 11,068 input and 5,157 output tokens, about $0.08. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (4,347 characters, ending at heading: Methods), 25 sentences.

8 sentences, 4 results: 0 with a number, 4 without (1 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 0 consistent, 3 partial, 1 none; 1/2 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Large language models (LLMs) have the potential to boost human productivity by speeding up task completion—provided users know when to offload cognitive work to them. |  |  |  |  |  |  |
| A2 | background | But we do not know if users are well-calibrated in estimating these potential time savings. |  |  |  |  |  |  |
| A3 | method | We conducted a preregistered large-scale behavioral study (N = 1237) to characterize mismatches between expectations and reality, with a focus on simple cognitive tasks. | 1237 |  |  |  |  |  |
| A4 | result | While actual completion times between independent completion and AI-assisted completion did not differ, participants predicted AI to be significantly faster. |  | I21 (p. 1): “Our results support the asymmetric miscalibration account: participants accurately predicted their independent completion times but significantly underestimated how long tasks would take with AI assistance; participant miscalibration holds across task difficulty.” I22 (p. 1): “Furthermore, while AI assistance did not reduce actual completion times, it reduced people’s experienced subjective effort.” | est_t1_ai_time_main, est_t2_effort_main, est_t3_ai_actual_pred_main, est_t3_indep_actual_pred_main | partial |  | The record contains estimates showing that participants predicted AI to be faster, accurately predicted independent times, underestimated AI times, and reported lower subjective effort with AI. However, it lacks an overall estimate comparing actual completion times between the AI and independent groups, as well as estimates across task difficulty. |
| A5 | result | The same bias was not observed when imagining help from another human participant. |  |  |  | none |  | The record lacks estimates comparing predicted completion times for human assistance against independent completion or AI assistance. (note: Not mentioned in the introduction.) |
| A6 | result | We identify aspeedup illusionwhere people have accurate forecasts of independent completion times but significantly underestimate AI-assisted times. |  | I21 (p. 1): “Our results support the asymmetric miscalibration account: participants accurately predicted their independent completion times but significantly underestimated how long tasks would take with AI assistance; participant miscalibration holds across task difficulty.” I23 (p. 1): “Together, these findings suggest that a “speedup illusion” persists even on easy tasks — a finding especially worrying if miscalibration en- 1This study was approved by the Stanford Institutional Review Board (IRB) under protocol 83204 and pre-registered at OSF.” | est_t3_ai_actual_pred_main, est_t3_indep_actual_pred_main | partial | 1 (I23): exact in est_t3_ai_actual_pred_main.quote; 83204 (I23): not printed | The record contains overall estimates showing accurate forecasts of independent completion times and significant underestimation of AI-assisted times, but it lacks the estimates to show this holds across task difficulty or on easy tasks. |
| A7 | result | Additionally, time and effort dissociate: participants reported lower subjective effort with AI despite equivalent completion times. |  | I22 (p. 1): “Furthermore, while AI assistance did not reduce actual completion times, it reduced people’s experienced subjective effort.” | est_t2_effort_main | partial |  | The record contains the estimate showing lower subjective effort with AI assistance, but it lacks an overall estimate showing equivalent actual completion times between the AI and independent conditions. |
| A8 | implication | This suggests that completion time itself is not sufficient to characterize efficiency gains. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “While actual completion times between independent completion and AI-assisted completion did not differ, participants predicted AI to be significantly faster.” — The record contains estimates showing that participants predicted AI to be faster, accurately predicted independent times, underestimated AI times, and reported lower subjective effort with AI. However, it lacks an overall estimate comparing actual completion times between the AI and independent groups, as well as estimates across task difficulty.
- **A5** (none): “The same bias was not observed when imagining help from another human participant.” — The record lacks estimates comparing predicted completion times for human assistance against independent completion or AI assistance.
- **A6** (partial): “We identify aspeedup illusionwhere people have accurate forecasts of independent completion times but significantly underestimate AI-assisted times.” — The record contains overall estimates showing accurate forecasts of independent completion times and significant underestimation of AI-assisted times, but it lacks the estimates to show this holds across task difficulty or on easy tasks.
- **A7** (partial): “Additionally, time and effort dissociate: participants reported lower subjective effort with AI despite equivalent completion times.” — The record contains the estimate showing lower subjective effort with AI assistance, but it lacks an overall estimate showing equivalent actual completion times between the AI and independent conditions.

## Main estimates no claim rests on

- est_t1_ai_human_pref_main: In task_1, arm_t1_ai versus arm_t1_human on Assistance preference — 1.37 (text)
- est_t1_nfc3_main: In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time, for low NFC item 3 vs high NFC item 3 — −6.55 (text)
- est_t1_nfc4_main: In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time, for low NFC item 4 vs high NFC item 4 — −6.66 (text)
- est_t1_logic_main: In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time, for Logic problem — 136.31 (text)
- est_t2_ai_diff_main: In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for Difficult — 26.14 (text)
- est_t2_logic_main: In task_2, arm_t2_ai versus arm_t2_indep on Actual completion time, for Logic problem — −110.66 (text)
- est_t2_copy_effort_main: In task_2, arm_t2_ai_copy versus arm_t2_ai_nocopy on Subjective mental effort (NASA-TLX) — 0.14 (text)
- est_t3_indep_actual_pred_C2_main: In task_3, arm_t3_comp_indep versus arm_t3_pred_indep on Completion time (predicted or actual), for C2 — 29.2 (text)
- est_t3_indep_actual_pred_C4_main: In task_3, arm_t3_comp_indep versus arm_t3_pred_indep on Completion time (predicted or actual), for C4 — −24.25 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_t1_ai_time_main | main | In task_1, arm_t1_ai versus arm_t1_indep on Predicted completion time | 68.5 | A4 |
| est_t2_effort_main | main | In task_2, arm_t2_ai versus arm_t2_indep on Subjective mental effort (NASA-TLX) | 0.61 | A4, A7 |
| est_t3_ai_actual_pred_main | main | In task_3, arm_t3_comp_ai versus arm_t3_pred_ai on Completion time (predicted or actual) | 57.8 | A4, A6 |
| est_t3_indep_actual_pred_main | main | In task_3, arm_t3_comp_indep versus arm_t3_pred_indep on Completion time (predicted or actual) | −2.52 | A4, A6 |
