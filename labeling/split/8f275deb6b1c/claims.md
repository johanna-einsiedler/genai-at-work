# The abstract's claims — Beyond Performance: Replacing a Human Coworker with AI Enhances Motivation (8f275deb6b1c)

Two calls run 2026-11-17 12:53 with gemini-3.1-pro-preview, prompt version de773e57b5; 12,449 input and 7,732 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–5 (8,138 characters, ending at heading: 2 Hypotheses), 46 sentences.

7 sentences, 2 results: 2 with a number, 0 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 0 none; 9/12 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative artificial intelligence (GenAI) is rapidly reshaping the workplace, yet its long-term impact depends not only on productivity gains but also on its effects on human motivation. |  |  |  |  |  |  |
| A2 | background | Prior research has documented performance improvements when humans are augmented with AI, but little is known about the motivational consequences of replacing a human coworker with GenAI. |  |  |  |  |  |  |
| A3 | method | Drawing on self-determination theory and team climate theory, we develop and test a framework predicting how GenAI affects individual motivation. |  |  |  |  |  |  |
| A4 | method | In a preregistered experiment ( n = 1 ,091), participants completed a creative task either with another human or with GenAI under identical conditions. | 1 ,091 |  |  |  |  |  |
| A5 | result | Consistent with recent evidence, human–AI teams outperformed all-human teams (Cohen’s d = 0 .3). | 0 .3 | I32 (p. 3): “Quantitatively, the overall effect sizes of GenAI on core psychological needs and team climate (Cohen’s d ranging from 0.1 to 0.5) were at least as large as those observed for work performance (Cohen’s d = 0 .3).” I33 (p. 3): “These performance effects are broadly consistent with meta-analytic findings of 0.23 and 0.27 reported in Holzner et al. (2025) and Vaccaro et al. (2024), as well as the estimate of 0.40 in Noy and Zhang (2023).” I39 (p. 4): “Our results suggest that the performance gains associated with AI extend beyond individual productivity and can also enhance collective performance.” | est_quality_overall_main, est_quality_title_main, est_quality_genre_main, est_quality_background_main | partial | 0 (abstract): rounded in est_quality_overall_main.effect_reported; 0.1 (I32): rounded in est_quality_overall_main.se; 0.5 (I32): rounded in est_quality_overall_main.quote; 0 (I32): rounded in est_quality_overall_main.effect_reported; 0.23 (I33): not printed; 0.27 (I33): not printed; 0.40 (I33): not printed | The record shows that human-AI teams achieved higher overall quality and sub-component scores (title, genre, background) than all-human teams, but it does not report these performance effects as a Cohen's d of 0.3. |
| A6 | result | Contrary to concerns that automation could erode intrinsic motivation, collaborating with GenAI increased perceived relatedness, competence, autonomy, job satisfaction, and interest (Cohen’s d = 0.2–0.5). | 0.2, 0.5 | I28 (p. 3): “Contrary to widespread concerns that automation can erode core psychological needs, we find that replacing a human coworker with GenAI has a positive effect.” I29 (p. 3): “Perhaps most strikingly, workers reported higher levels of relatedness toward GenAI than toward a human coworker.” I31 (p. 3): “The positive impact of GenAI on both core psychological needs and team climate led to higher levels of job satisfaction and job interest, which in turn predict a greater willingness to repeat the task.” I32 (p. 3): “Quantitatively, the overall effect sizes of GenAI on core psychological needs and team climate (Cohen’s d ranging from 0.1 to 0.5) were at least as large as those observed for work performance (Cohen’s d = 0 .3).” | est_relatedness_full_main, est_competence_full_main, est_autonomy_full_main, est_job_satisfaction_full_main, est_job_interest_full_main | partial | 0.2 (abstract): rounded in est_relatedness_full_main.effect_reported; 0.5 (abstract): rounded in est_autonomy_full_main.effect_reported; 0.1 (I32): rounded in est_relatedness_full_main.ci_low; 0.5 (I32): rounded in est_autonomy_full_main.effect_reported; 0 (I32): rounded in est_relatedness_full_main.effect_reported | The record shows positive effects for relatedness, competence, autonomy, job satisfaction, and job interest, but their reported Cohen's d values (ranging from 0.138 to 0.480) do not exactly print the stated bounds of 0.1, 0.2, or 0.5. ⚑ every stated number printed, but not called exact (note: The abstract reports Cohen's d ranging from 0.2 to 0.5, whereas the introduction (I32) states it ranges from 0.1 to 0.5.) |
| A7 | implication | These findings suggest that the psychological mechanisms underlying cooperation are sufficiently flexible to extend to automated partners, with important implications for work design. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “Consistent with recent evidence, human–AI teams outperformed all-human teams (Cohen’s d = 0 .3).” — The record shows that human-AI teams achieved higher overall quality and sub-component scores (title, genre, background) than all-human teams, but it does not report these performance effects as a Cohen's d of 0.3.
- **A6** (partial): “Contrary to concerns that automation could erode intrinsic motivation, collaborating with GenAI increased perceived relatedness, competence, autonomy, job satisfaction, and interest (Cohen’s d = 0.2–0.5).” — The record shows positive effects for relatedness, competence, autonomy, job satisfaction, and job interest, but their reported Cohen's d values (ranging from 0.138 to 0.480) do not exactly print the stated bounds of 0.1, 0.2, or 0.5.

## Main estimates no claim rests on

- est_task_orientation_full_main: In T1, T1 versus C on Task Orientation, for Full sample — 0.498 (Table B.5, col Cohen’s d [95% CI], row Task Orientation)
- est_psych_safety_full_main: In T1, T1 versus C on Psychological Safety, for Full sample — 0.249 (Table B.5, col Cohen’s d [95% CI], row Psychological Safety)
- est_core_needs_full_main: In T1, T1 versus C on Core Psychological Needs, for Full sample — -0.39*** (Table B.3, col (3) Difference, row Core Psychological Needs)
- est_team_climate_full_main: In T1, T1 versus C on Team Climate, for Full sample — -0.62*** (Table B.3, col (3) Difference, row Team Climate)
- est_willingness_to_repeat_full_main: In T1, T1 versus C on Willingness to repeat task, for Full sample — -0.03 (Table B.3, col (3) Difference, row Preference for book task)
- est_team_climate_bin_main: In T1, T1 versus C on Team Climate above neutral, for Full sample — None (text)
- est_job_interest_chat_full_main: In T1, T1 versus C on Job Interest (Chat), for Full sample — 0.528 (Table B.5, col Cohen’s d [95% CI], row Job Interest (Chat))
- est_job_satisfaction_chat_full_main: In T1, T1 versus C on Job Satisfaction (Chat), for Full sample — 0.669 (Table B.5, col Cohen’s d [95% CI], row Job Satisfaction (Chat))
- est_relatedness_chat_full_main: In T1, T1 versus C on Relatedness (Chat), for Full sample — 0.378 (Table B.5, col Cohen’s d [95% CI], row Relatedness (Chat))
- est_task_orientation_chat_full_main: In T1, T1 versus C on Task Orientation (Chat), for Full sample — 0.600 (Table B.5, col Cohen’s d [95% CI], row Task Orientation (Chat))
- est_autonomy_chat_full_main: In T1, T1 versus C on Autonomy (Chat), for Full sample — 0.275 (Table B.5, col Cohen’s d [95% CI], row Autonomy (Chat))
- est_competence_chat_full_main: In T1, T1 versus C on Competence (Chat), for Full sample — 0.353 (Table B.5, col Cohen’s d [95% CI], row Competence (Chat))
- est_psych_safety_chat_full_main: In T1, T1 versus C on Psychological Safety (Chat), for Full sample — 0.713 (Table B.5, col Cohen’s d [95% CI], row Psychological Safety (Chat))
- est_chat_task_share_main: In T1, T1 versus C on Share of work-related chats, for Full sample — None (text)
- est_messages_sent_main: In T1, T1 versus C on Messages sent, for Full sample — None (text)
- est_words_per_message_main: In T1, T1 versus C on Words per message, for Full sample — None (text)
- est_total_words_main: In T1, T1 versus C on Total words, for Full sample — None (text)
- est_job_interest_q25_main: In T1, T1 versus C on Job Interest, for Q25 — 0.429** (Table 1, panel Job Interest, col Q25, row Human-AI)
- est_job_interest_q50_main: In T1, T1 versus C on Job Interest, for Q50 — 0.286* (Table 1, panel Job Interest, col Q50, row Human-AI)
- est_job_interest_q75_main: In T1, T1 versus C on Job Interest, for Q75 — 0.286** (Table 1, panel Job Interest, col Q75, row Human-AI)
- est_job_satisfaction_q25_main: In T1, T1 versus C on Job Satisfaction, for Q25 — 0.429** (Table 1, panel Job Satisfaction, col Q25, row Human-AI)
- est_job_satisfaction_q50_main: In T1, T1 versus C on Job Satisfaction, for Q50 — 0.429*** (Table 1, panel Job Satisfaction, col Q50, row Human-AI)
- est_job_satisfaction_q75_main: In T1, T1 versus C on Job Satisfaction, for Q75 — 0.286*** (Table 1, panel Job Satisfaction, col Q75, row Human-AI)
- est_ji_team_exp_robustness: In T1, T1 versus C on Job Interest, for by Team Experience — -0.107 (Table B.9, col Job Interest, row Human-AI × Team Experience)
- est_ji_english_robustness: In T1, T1 versus C on Job Interest, for by English Proficiency — -0.073 (Table B.9, col Job Interest, row Human-AI × English Proficiency)
- est_ji_agree_robustness: In T1, T1 versus C on Job Interest, for by Agreeableness — -0.118* (Table B.9, col Job Interest, row Human-AI × Agreeableness)
- est_ji_extra_robustness: In T1, T1 versus C on Job Interest, for by Extraversion — -0.008 (Table B.9, col Job Interest, row Human-AI × Extraversion)
- est_ji_neuro_robustness: In T1, T1 versus C on Job Interest, for by Neuroticism — -0.007 (Table B.9, col Job Interest, row Human-AI × Neuroticism)
- est_ji_open_robustness: In T1, T1 versus C on Job Interest, for by Openness — 0.009 (Table B.9, col Job Interest, row Human-AI × Openness)
- est_ji_age_robustness: In T1, T1 versus C on Job Interest, for by Age — 0.007 (Table B.9, col Job Interest, row Human-AI × Age)
- est_ji_team_work_robustness: In T1, T1 versus C on Job Interest, for by Team Working — -0.000 (Table B.9, col Job Interest, row Human-AI × Team Working)
- est_ji_ai_use_robustness: In T1, T1 versus C on Job Interest, for by AI Use — 0.039 (Table B.9, col Job Interest, row Human-AI × AI Use)
- est_ji_woman_robustness: In T1, T1 versus C on Job Interest, for by Woman — -0.083 (Table B.9, col Job Interest, row Human-AI × Woman)
- est_ji_consc_robustness: In T1, T1 versus C on Job Interest, for by Conscientiousness — 0.102 (Table B.9, col Job Interest, row Human-AI × Conscientiousness)
- est_js_team_exp_robustness: In T1, T1 versus C on Job Satisfaction, for by Team Experience — -0.226*** (Table B.9, col Job Satisfaction, row Human-AI × Team Experience)
- est_js_english_robustness: In T1, T1 versus C on Job Satisfaction, for by English Proficiency — -0.092* (Table B.9, col Job Satisfaction, row Human-AI × English Proficiency)
- est_js_agree_robustness: In T1, T1 versus C on Job Satisfaction, for by Agreeableness — -0.084 (Table B.9, col Job Satisfaction, row Human-AI × Agreeableness)
- est_js_extra_robustness: In T1, T1 versus C on Job Satisfaction, for by Extraversion — -0.036 (Table B.9, col Job Satisfaction, row Human-AI × Extraversion)
- est_js_neuro_robustness: In T1, T1 versus C on Job Satisfaction, for by Neuroticism — -0.026 (Table B.9, col Job Satisfaction, row Human-AI × Neuroticism)
- est_js_open_robustness: In T1, T1 versus C on Job Satisfaction, for by Openness — -0.000 (Table B.9, col Job Satisfaction, row Human-AI × Openness)
- est_js_age_robustness: In T1, T1 versus C on Job Satisfaction, for by Age — 0.042 (Table B.9, col Job Satisfaction, row Human-AI × Age)
- est_js_team_work_robustness: In T1, T1 versus C on Job Satisfaction, for by Team Working — 0.023 (Table B.9, col Job Satisfaction, row Human-AI × Team Working)
- est_js_ai_use_robustness: In T1, T1 versus C on Job Satisfaction, for by AI Use — 0.347*** (Table B.9, col Job Satisfaction, row Human-AI × AI Use)
- est_js_woman_robustness: In T1, T1 versus C on Job Satisfaction, for by Woman — 0.014 (Table B.9, col Job Satisfaction, row Human-AI × Woman)
- est_js_consc_robustness: In T1, T1 versus C on Job Satisfaction, for by Conscientiousness — 0.054 (Table B.9, col Job Satisfaction, row Human-AI × Conscientiousness)
- est_job_interest_iqr_full_main: In T1, T1 versus C on Interquartile spread of Job Interest, for Full sample — None (text)
- est_job_satisfaction_iqr_full_main: In T1, T1 versus C on Interquartile spread of Job Satisfaction, for Full sample — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_quality_overall_main | main | In T1, T1 versus C on Quality (overall), for Full sample | 0.413*** | A5 |
| est_quality_title_main | main | In T1, T1 versus C on Title quality, for Full sample | 0.377*** | A5 |
| est_quality_genre_main | main | In T1, T1 versus C on Genre quality, for Full sample | 0.546*** | A5 |
| est_quality_background_main | main | In T1, T1 versus C on Background quality, for Full sample | 0.251** | A5 |
| est_relatedness_full_main | main | In T1, T1 versus C on Relatedness, for Full sample | 0.189 | A6 |
| est_competence_full_main | main | In T1, T1 versus C on Competence, for Full sample | 0.138 | A6 |
| est_autonomy_full_main | main | In T1, T1 versus C on Autonomy, for Full sample | 0.480 | A6 |
| est_job_satisfaction_full_main | main | In T1, T1 versus C on Job Satisfaction, for Full sample | 0.323 | A6 |
| est_job_interest_full_main | main | In T1, T1 versus C on Job Interest, for Full sample | 0.182 | A6 |
