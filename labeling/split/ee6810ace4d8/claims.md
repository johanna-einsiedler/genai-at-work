# The abstract's claims — No Great Equalizer: Experimental Evidence on Productivity Effects of Generative AI Use in the UK Labor Market (ee6810ace4d8)

Two calls run 2026-11-30 23:32 with gemini-3.1-pro-preview, prompt version de773e57b5; 20,398 input and 10,399 output tokens, about $0.17. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–5 (10,310 characters, ending at heading: Productivity), 50 sentences.

8 sentences, 3 results: 0 with a number, 3 without (0 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 1 consistent, 2 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | An emerging consensus holds that generative artificial intelligence (AI) equalizes workers’ performance within tasks, reducing productivity differences across workers. |  |  |  |  |  |  |
| A2 | background | Existing research has largely studied productivity within single occupational groups and task structures. |  |  |  |  |  |  |
| A3 | background | Whether this equalizing pattern generalizes to the labor market at large remains unclear. |  |  |  |  |  |  |
| A4 | background | Observed performance equalization within groups of workers is compatible with both increasing and decreasing inequality between groups. |  |  |  |  |  |  |
| A5 | method | To distinguish these outcomes, we conducted a large pre-registered online experiment with a sample of the UK working age population which randomly assigned participants to treatments that encouraged or discouraged the use of ChatGPT and then asked them to complete a set of realistic work tasks. |  |  |  |  |  |  |
| A6 | result | We find that ChatGPT use increased productivity in all tasks, with greater benefits observed in more complex and less ambiguous tasks. |  | I18 (p. 3): “Our findings suggest that the size of productivity increases depends on the complexity and ambiguity of the tasks at hand, limiting compression effects between tasks.” | T1_time_full_main, T1_score_full_main, T2_time_full_main, T2_score_full_main, T3_time_full_main, T3_score_full_main | partial |  | The record shows increased scores and reduced time for all three tasks, but lacks a classification of tasks by complexity and ambiguity to support the comparison of benefits. |
| A7 | result | However, compression effects between tasks were limited. |  | I18 (p. 3): “Our findings suggest that the size of productivity increases depends on the complexity and ambiguity of the tasks at hand, limiting compression effects between tasks.” | T1_time_full_main, T1_score_full_main, T2_time_full_main, T2_score_full_main, T3_time_full_main, T3_score_full_main, T1_cv_full_main, T2_cv_full_main, T3_cv_full_main | partial |  | The record shows varying productivity gains across tasks and mixed changes in within-task variation, but does not explicitly quantify 'compression effects between tasks' as a distinct estimand. |
| A8 | result | Moreover, Chat- GPT use did not affect productivity differentials between gender, age, educational or occupational groups. |  | I19 (p. 3): “Moreover, ChatGPT use did not materially affect performance inequality between socio-demographic groups.” | T1_time_fem_vs_male_main, T1_score_fem_vs_male_LATE, T2_time_fem_vs_male_LATE, T2_score_fem_vs_male_LATE, T3_time_fem_vs_male_LATE, T3_score_fem_vs_male_LATE, T1_time_u40_vs_40p_LATE, T1_score_u40_vs_40p_LATE, T2_time_u40_vs_40p_LATE, T2_score_u40_vs_40p_LATE, T3_time_u40_vs_40p_LATE, T3_score_u40_vs_40p_LATE, T1_time_deg_vs_nodeg_LATE, T1_score_deg_vs_nodeg_LATE, T2_time_deg_vs_nodeg_LATE, T2_score_deg_vs_nodeg_LATE, T3_time_deg_vs_nodeg_LATE, T3_score_deg_vs_nodeg_LATE, T1_time_prof_vs_nonprof_LATE, est_T1_score_prof_vs_nonprof_main, est_T2_time_prof_vs_nonprof_main, est_T2_score_prof_vs_nonprof_main, est_T3_time_prof_vs_nonprof_main, est_T3_score_prof_vs_nonprof_main | consistent |  |  |

## Claims the record does not back in full

- **A6** (partial): “We find that ChatGPT use increased productivity in all tasks, with greater benefits observed in more complex and less ambiguous tasks.” — The record shows increased scores and reduced time for all three tasks, but lacks a classification of tasks by complexity and ambiguity to support the comparison of benefits.
- **A7** (partial): “However, compression effects between tasks were limited.” — The record shows varying productivity gains across tasks and mixed changes in within-task variation, but does not explicitly quantify 'compression effects between tasks' as a distinct estimand.

## Main estimates no claim rests on

- T1_ai_use_full_main: In T1, T versus C on ai_use — 0.666*** (Table S1, panel Panel B: First stage, col Email Time (1), row Treatment)
- T2_ai_use_full_main: In T2, T versus C on ai_use — 0.668*** (Table S1, panel Panel B: First stage, col Ass. Time (2), row Treatment)
- T3_ai_use_full_main: In T3, T versus C on ai_use — 0.631*** (Table S1, panel Panel B: First stage, col Comp. Time (3), row Treatment)
- T1_turnitin_full_main: In T1, T versus C on turnitin_ai — None (Table S17, col Treat., row Mean)
- T2_turnitin_full_main: In T2, T versus C on turnitin_ai — None (Table S17, col Treat., row Mean)
- T3_turnitin_full_main: In T3, T versus C on turnitin_ai — None (Table S17, col Treat., row Mean)
- T1_grade_r1_full_main: In T1, T versus C on grade_human_r1 — 0.9 (Table S10, col C, row R1)
- T2_grade_r1_full_main: In T2, T versus C on grade_human_r1 — 0.3 (Table S10, col C, row R1)
- T3_grade_r1_full_main: In T3, T versus C on grade_human_r1 — 1.1 (Table S10, col C, row R1)
- T1_icc_full_main: In T1, T versus C on icc — None (Table S9, col T, row Email)
- T2_icc_full_main: In T2, T versus C on icc — None (Table S9, col T, row Assessment)
- T3_icc_full_main: In T3, T versus C on icc — None (Table S9, col T, row Comprehension)
- T1_time_freq_vs_infreq_main: In T1, T versus C on time_spent, for Frequent vs Infrequent — 17.484 (Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user)
- T1_score_freq_vs_infreq_main: In T1, T versus C on grade_gpt4, for Frequent vs Infrequent — 0.006 (Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user)
- T2_time_freq_vs_infreq_main: In T2, T versus C on time_spent, for Frequent vs Infrequent — -19.931 (Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user)
- T2_score_freq_vs_infreq_main: In T2, T versus C on grade_gpt4, for Frequent vs Infrequent — 0.623** (Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user)
- T3_time_freq_vs_infreq_main: In T3, T versus C on time_spent, for Frequent vs Infrequent — -17.493 (Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user)
- T3_score_freq_vs_infreq_main: In T3, T versus C on grade_gpt4, for Frequent vs Infrequent — 0.596* (Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user)
- T1_time_infreq_main: In T1, T versus C on time_spent, for Infrequent — -139.413*** (Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI)
- T1_score_infreq_main: In T1, T versus C on grade_gpt4, for Infrequent — 1.334*** (Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI)
- T1_time_u50_vs_50p_LATE: In T1, T versus C on time_spent, for Under 50 vs 50+ — 115.879* (Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50)
- T1_score_u50_vs_50p_LATE: In T1, T versus C on grade_gpt4, for Under 50 vs 50+ — 0.241 (Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50)
- est_T1_time_nonprof_main: In T1, T versus C on time_spent, for Non-professional — -131.182*** (Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI)
- est_T1_score_nonprof_main: In T1, T versus C on grade_gpt4, for Non-professional — 1.324*** (Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI)
- est_T1_ai_use_mobile_main: In T1, T versus C on ai_use, for Mobile device — None (Table S12, col Mobile device, row AI: Yes)
- est_T1_ai_use_other_main: In T1, T versus C on ai_use, for Other device — None (Table S12, col Other device, row AI: Yes)
- est_T1_ai_use_15_35_main: In T1, T versus C on ai_use, for 15 - 35 — None (Table S16, col Control Non-complier / Treatment Complier, row 15 - 35)
- est_T1_ai_use_36_50_main: In T1, T versus C on ai_use, for 36 - 50 — None (Table S16, col Control Non-complier / Treatment Complier, row 36 - 50)
- est_T1_ai_use_51p_main: In T1, T versus C on ai_use, for 51+ — None (Table S16, col Control Non-complier / Treatment Complier, row 51+)
- est_T1_time_compliers_main: In T1, T versus C on time_spent, for Compliers — -116.245*** (Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment)
- est_T1_score_compliers_main: In T1, T versus C on grade_gpt4, for Compliers — 1.061*** (Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Score (4), row Treatment)
- est_T1_cv_professionals_main: In T1, T versus C on grade_cv, for Professionals — None (Table S18, panel Professionals, row Email)
- est_T1_cv_managers_main: In T1, T versus C on grade_cv, for Managers — None (Table S18, panel Managers, row Email)
- est_T1_cv_clerical_main: In T1, T versus C on grade_cv, for Clerical & Service — None (Table S18, panel Clerical & Service, row Email)
- est_T1_cv_manual_main: In T1, T versus C on grade_cv, for Manual — None (Table S18, panel Manual, row Email)
- est_T1_cv_other_main: In T1, T versus C on grade_cv, for Other — None (Table S18, panel Other, row Email)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| T1_time_full_main | main | In T1, T versus C on time_spent | -134.010*** | A6, A7 |
| T1_score_full_main | main | In T1, T versus C on grade_gpt4 | 1.262*** | A6, A7 |
| T2_time_full_main | main | In T2, T versus C on time_spent | -234.902*** | A6, A7 |
| T2_score_full_main | main | In T2, T versus C on grade_gpt4 | 0.645*** | A6, A7 |
| T3_time_full_main | main | In T3, T versus C on time_spent | -101.230*** | A6, A7 |
| T3_score_full_main | main | In T3, T versus C on grade_gpt4 | 2.137*** | A6, A7 |
| T1_cv_full_main | main | In T1, T versus C on grade_cv |  | A7 |
| T2_cv_full_main | main | In T2, T versus C on grade_cv |  | A7 |
| T3_cv_full_main | main | In T3, T versus C on grade_cv |  | A7 |
| T1_time_fem_vs_male_main | main | In T1, T versus C on time_spent, for Female vs Male | 23.157 | A8 |
| T1_score_fem_vs_male_LATE | main | In T1, T versus C on grade_gpt4, for Female vs Male | -0.441 | A8 |
| T2_time_fem_vs_male_LATE | main | In T2, T versus C on time_spent, for Female vs Male | 33.796 | A8 |
| T2_score_fem_vs_male_LATE | main | In T2, T versus C on grade_gpt4, for Female vs Male | -0.045 | A8 |
| T3_time_fem_vs_male_LATE | main | In T3, T versus C on time_spent, for Female vs Male | 64.484 | A8 |
| T3_score_fem_vs_male_LATE | main | In T3, T versus C on grade_gpt4, for Female vs Male | 0.137 | A8 |
| T1_time_u40_vs_40p_LATE | main | In T1, T versus C on time_spent, for Under 40 vs 40+ | 36.034 | A8 |
| T1_score_u40_vs_40p_LATE | main | In T1, T versus C on grade_gpt4, for Under 40 vs 40+ | 0.079 | A8 |
| T2_time_u40_vs_40p_LATE | main | In T2, T versus C on time_spent, for Under 40 vs 40+ | 61.717 | A8 |
| T2_score_u40_vs_40p_LATE | main | In T2, T versus C on grade_gpt4, for Under 40 vs 40+ | -0.010 | A8 |
| T3_time_u40_vs_40p_LATE | main | In T3, T versus C on time_spent, for Under 40 vs 40+ | 3.525 | A8 |
| T3_score_u40_vs_40p_LATE | main | In T3, T versus C on grade_gpt4, for Under 40 vs 40+ | -0.229 | A8 |
| T1_time_deg_vs_nodeg_LATE | main | In T1, T versus C on time_spent, for Degree vs No degree | -11.028 | A8 |
| T1_score_deg_vs_nodeg_LATE | main | In T1, T versus C on grade_gpt4, for Degree vs No degree | 0.215 | A8 |
| T2_time_deg_vs_nodeg_LATE | main | In T2, T versus C on time_spent, for Degree vs No degree | -55.758 | A8 |
| T2_score_deg_vs_nodeg_LATE | main | In T2, T versus C on grade_gpt4, for Degree vs No degree | 0.037 | A8 |
| T3_time_deg_vs_nodeg_LATE | main | In T3, T versus C on time_spent, for Degree vs No degree | -14.318 | A8 |
| T3_score_deg_vs_nodeg_LATE | main | In T3, T versus C on grade_gpt4, for Degree vs No degree | -0.122 | A8 |
| T1_time_prof_vs_nonprof_LATE | main | In T1, T versus C on time_spent, for Professional vs Non-professional | -4.803 | A8 |
| est_T1_score_prof_vs_nonprof_main | main | In T1, T versus C on grade_gpt4, for Professional vs Non-professional | -0.095 | A8 |
| est_T2_time_prof_vs_nonprof_main | main | In T2, T versus C on time_spent, for Professional vs Non-professional | -43.670 | A8 |
| est_T2_score_prof_vs_nonprof_main | main | In T2, T versus C on grade_gpt4, for Professional vs Non-professional | 0.050 | A8 |
| est_T3_time_prof_vs_nonprof_main | main | In T3, T versus C on time_spent, for Professional vs Non-professional | 12.397 | A8 |
| est_T3_score_prof_vs_nonprof_main | main | In T3, T versus C on grade_gpt4, for Professional vs Non-professional | -0.048 | A8 |
