# The abstract's claims — Can AI help teachers? Experimental evidence on the effects of generative AI use and AI training on teachers’ lesson preparation (a57bcd6a998d)

Two calls run 2026-11-17 13:02 with gemini-3.1-pro-preview, prompt version de773e57b5; 10,726 input and 7,632 output tokens, about $0.11. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 3–6 (12,363 characters, ending at heading: 4. Method), 64 sentences.

12 sentences, 5 results: 2 with a number, 3 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 3 consistent, 2 partial, 0 none; 1/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Teachers face considerable workload outside the classroom. |  |  |  |  |  |  |
| A2 | background | Generative Artificial Intelligence (GenAI) could support teachers by enhancing lesson preparation while decreasing workload. |  |  |  |  |  |  |
| A3 | background | Moreover, training on GenAI could further enhance its effectiveness and is increasingly demanded by practitioners. |  |  |  |  |  |  |
| A4 | background | The present study examines whether GenAI (ChatGPT) effectively support s teachers during lesson preparation, and whether participation in AI training improves outcomes . |  |  |  |  |  |  |
| A5 | method | For this purpose, w e conducted a preregistered, RCT with N = 204 teachers who were randomly assigned to one of three groups: (1) No access to ChatGPT, (2) access to ChatGPT, and (3) access to ChatGPT with prior AI training. | 204, one, three, 1, 2, 3 |  |  |  |  |  |
| A6 | method | Teachers completed four incentivized lesson preparation tasks: Crafting an introductory quiz, writing a course mail, extending a textbook exercise and creating text and transfer questions. | four |  |  |  |  |  |
| A7 | method | Dependent variables were (a) quality of the prepared materials, assessed by blinded expert ratings based on weighted criteria and (b) time spe nt on total preparation. |  |  |  |  |  |  |
| A8 | result | Results indicated that GenAI effectively helped teachers during lesson preparation tasks , demonstrated by improved lesson preparation quality and a 34 % reduction in preparation time. | 34 % |  | est_qual_avg_T1_C_main, est_time_total_T1_C_main | partial | 34 (abstract): rounded in est_time_total_T1_C_main.effect_reported | the record reports a reduction of about 34 minutes, not 34 percent ⚑ every stated number printed, but not called exact |
| A9 | result | AI training did not further improve lesson 2 preparation quality but led to an additional 21 % reduction in preparation time. | 2, 21 % |  | est_qual_avg_T2_T1_main, est_time_total_T2_T1_main | partial | 2 (abstract): not printed; 21 (abstract): not printed | the record reports the additional time reduction in minutes (-13.1), not as a percentage, and does not print the number 21 (note: The number 2 appears to be a typo in the original text for 'lesson preparation'.) |
| A10 | result | As revealed by prompt data, AI training led to a distinct prompt strategy (as intended): Teachers with prior training wrote longer and more detailed prompts, that needed less refinement afterwards. |  |  | est_prompt_words_T2_T1_main, est_prompt_sim_desc_T2_T1_main, est_prompt_count_T2_T1_main | consistent |  |  |
| A11 | result | Untrained teachers used shorter prompts that required more subsequent prompt iterations. |  |  | est_prompt_words_T2_T1_main, est_prompt_count_T2_T1_main | consistent |  |  |
| A12 | result | Although the first strategy required less preparation time, both strategies led to equal output quality. |  |  | est_time_total_T2_T1_main, est_qual_avg_T2_T1_main | consistent |  |  |

## Claims the record does not back in full

- **A8** (partial): “Results indicated that GenAI effectively helped teachers during lesson preparation tasks , demonstrated by improved lesson preparation quality and a 34 % reduction in preparation time.” — the record reports a reduction of about 34 minutes, not 34 percent
- **A9** (partial): “AI training did not further improve lesson 2 preparation quality but led to an additional 21 % reduction in preparation time.” — the record reports the additional time reduction in minutes (-13.1), not as a percentage, and does not print the number 21

## Main estimates no claim rests on

- est_qual_avg_T2_C_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Average quality per task. — 0.418 *** (Table A1, col Lasso - C as ref, row ChatGPT + Training (T2))
- est_time_total_T2_C_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Total time on tasks. — -47.370 *** (Table A2, col Lasso - C as ref, row ChatGPT + Training (T2))
- est_qual_1_T1_C_main: In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Intro quiz. — 0.041 (Table A3, col Lasso - C as ref, row ChatGPT (T1))
- est_qual_1_T2_C_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Intro quiz. — 0.199 (Table A3, col Lasso - C as ref, row ChatGPT + Training (T2))
- est_qual_1_T2_T1_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Intro quiz. — 0.157 (Table A3, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- est_qual_2_T1_C_main: In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Course mail. — 0.549 *** (Table A4, col Lasso - C as ref, row ChatGPT (T1))
- est_qual_2_T2_C_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Course mail. — 0.606 *** (Table A4, col Lasso - C as ref, row ChatGPT + Training (T2))
- est_qual_2_T2_T1_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Course mail. — 0.057 (Table A4, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- est_qual_3_T1_C_main: In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Extended textbook exercise. — 0.047 (Table A5, col Lasso - C as ref, row ChatGPT (T1))
- est_qual_3_T2_C_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Extended textbook exercise. — 0.221 (Table A5, col Lasso - C as ref, row ChatGPT + Training (T2))
- est_qual_3_T2_T1_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Extended textbook exercise. — 0.174 (Table A5, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- est_qual_4_T1_C_main: In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Text & transfer questions. — 0.869 *** (Table A6, col Lasso - C as ref, row ChatGPT (T1))
- est_qual_4_T2_C_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Text & transfer questions. — 0.871 *** (Table A6, col Lasso - C as ref, row ChatGPT + Training (T2))
- est_qual_4_T2_T1_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Text & transfer questions. — 0.002 (Table A6, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- est_time_1_T1_C_main: In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Intro quiz. — -19.693 *** (Table A7, col Lasso - C as ref, row ChatGPT (T1))
- est_time_1_T2_C_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Intro quiz. — -25.269 *** (Table A7, col Lasso - C as ref, row ChatGPT + Training (T2))
- est_time_1_T2_T1_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Intro quiz. — -5.576 * (Table A7, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- est_time_2_T1_C_main: In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Course mail. — -8.176 *** (Table A8, col Lasso - C as ref, row ChatGPT (T1))
- est_time_2_T2_C_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Course mail. — -9.171 *** (Table A8, col Lasso - C as ref, row ChatGPT + Training (T2))
- est_time_2_T2_T1_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Course mail. — -0.995 (Table A8, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- est_time_3_T1_C_main: In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Extended textbook exercise. — -3.217 (Table A9, col Lasso - C as ref, row ChatGPT (T1))
- est_time_3_T2_C_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Extended textbook exercise. — -5.843 * (Table A9, col Lasso - C as ref, row ChatGPT + Training (T2))
- est_time_3_T2_T1_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Extended textbook exercise. — -2.626 (Table A9, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- est_time_4_T1_C_main: In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Text & transfer questions. — -4.246 * (Table A10, col Lasso - C as ref, row ChatGPT (T1))
- est_time_4_T2_C_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Text & transfer questions. — -6.811 *** (Table A10, col Lasso - C as ref, row ChatGPT + Training (T2))
- est_time_4_T2_T1_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Text & transfer questions. — -2.566 * (Table A10, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- est_prompt_chats_T2_T1_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average number of open chats per task. — None (Table 5, col p-value, row Average number of open chats per task)
- est_prompt_sim_out_T2_T1_main: In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on TF-IDF cosine similarity between ChatGPT outputs and teachers' submitted answers. — None (Table 5, col p-value, row TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_qual_avg_T1_C_main | main | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Average quality per task. | 0.368 ** | A8 |
| est_time_total_T1_C_main | main | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Total time on tasks. | -34.266 *** | A8 |
| est_qual_avg_T2_T1_main | main | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average quality per task. | 0.050 | A9, A12 |
| est_time_total_T2_T1_main | main | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Total time on tasks. | -13.104 * | A9, A12 |
| est_prompt_words_T2_T1_main | main | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average words per prompt and task. |  | A10, A11 |
| est_prompt_sim_desc_T2_T1_main | main | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on TF-IDF cosine similarity between prompts and |  | A10 |
| est_prompt_count_T2_T1_main | main | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average number of prompts per task. |  | A10, A11 |
