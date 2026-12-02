# The abstract's claims — Can AI help teachers? Experimental evidence on the effects of generative AI use and AI training on teachers’ lesson preparation (a57bcd6a998d)

Two calls run 2026-11-30 23:29 with gemini-3.1-pro-preview, prompt version de773e57b5; 17,716 input and 8,508 output tokens, about $0.14. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 3–6 (12,363 characters, ending at heading: 4. Method), 64 sentences.

12 sentences, 5 results: 2 with a number, 3 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 1 exact, 3 consistent, 1 partial, 0 none; 2/3 stated numbers printed in the mapped estimates.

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
| A8 | result | Results indicated that GenAI effectively helped teachers during lesson preparation tasks , demonstrated by improved lesson preparation quality and a 34 % reduction in preparation time. | 34 % |  | E1_T3, E1_A1_Biv, E1_A1_Las, E4_T4, E4_A2_Biv, E4_A2_Las, E4_text | exact | 34 (abstract): rounded in E4_T4.sd_treat | 34% matched in E4_text (percent change in time on tasks for ChatGPT versus Control) |
| A9 | result | AI training did not further improve lesson 2 preparation quality but led to an additional 21 % reduction in preparation time. | 2, 21 % |  | E3_T3, E3_A1_Biv, E3_A1_Las, E6_T4, E6_A2_Biv, E6_A2_Las, E6_text | partial | 2 (abstract): not printed; 21 (abstract): exact in E6_text.effect_reported | 21% matched in E6_text (percent change in time for ChatGPT + Training versus ChatGPT); the number 2 is a spurious text extraction artifact not present in the record (note: The number 2 appears to be a typo in the original text for 'lesson preparation'.) |
| A10 | result | As revealed by prompt data, AI training led to a distinct prompt strategy (as intended): Teachers with prior training wrote longer and more detailed prompts, that needed less refinement afterwards. |  |  | E7_main, E8_main, E10_main | consistent |  |  |
| A11 | result | Untrained teachers used shorter prompts that required more subsequent prompt iterations. |  |  | E7_main, E8_main | consistent |  |  |
| A12 | result | Although the first strategy required less preparation time, both strategies led to equal output quality. |  |  | E3_T3, E3_A1_Biv, E3_A1_Las, E6_T4, E6_A2_Biv, E6_A2_Las, E6_text | consistent |  |  |

## Claims the record does not back in full

- **A9** (partial): “AI training did not further improve lesson 2 preparation quality but led to an additional 21 % reduction in preparation time.” — 21% matched in E6_text (percent change in time for ChatGPT + Training versus ChatGPT); the number 2 is a spurious text extraction artifact not present in the record

## Main estimates no claim rests on

- E2_A1_Las: In Pooled experimental tasks, ChatGPT + Training versus Control on Average quality per task. — 0.418 *** (Table A1, col Lasso - C as ref, row ChatGPT + Training (T2))
- E5_A2_Las: In Pooled experimental tasks, ChatGPT + Training versus Control on Time on tasks. — -47.370 *** (Table A2, col Lasso - C as ref, row ChatGPT + Training (T2))
- E9_main: In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average number of open chats per task. — None (Table 5, col ChatGPT + Training (T2) N = 72, row Average number of open chats per task)
- E11_main: In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers. — None (Table 5, col ChatGPT + Training (T2) N = 72, row TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers)
- E12_A3_Las: In Task 1 - Intro quiz, ChatGPT versus Control on Average quality per task. — 0.041 (Table A3, col Lasso - C as ref, row ChatGPT (T1))
- E13_A3_Las: In Task 1 - Intro quiz, ChatGPT + Training versus Control on Average quality per task. — 0.199 (Table A3, col Lasso - C as ref, row ChatGPT + Training (T2))
- E14_A3_Las: In Task 1 - Intro quiz, ChatGPT + Training versus ChatGPT on Average quality per task. — 0.157 (Table A3, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- E15_A7_Las: In Task 1 - Intro quiz, ChatGPT versus Control on Time on tasks. — -19.693 *** (Table A7, col Lasso - C as ref, row ChatGPT (T1))
- E16_A7_Las: In Task 1 - Intro quiz, ChatGPT + Training versus Control on Time on tasks. — -25.269 *** (Table A7, col Lasso - C as ref, row ChatGPT + Training (T2))
- E17_A7_Las: In Task 1 - Intro quiz, ChatGPT + Training versus ChatGPT on Time on tasks. — -5.576 * (Table A7, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- E18_A4_Las: In Task 2 - Course mail, ChatGPT versus Control on Average quality per task. — 0.549 *** (Table A4, col Lasso - C as ref, row ChatGPT (T1))
- E19_A4_Las: In Task 2 - Course mail, ChatGPT + Training versus Control on Average quality per task. — 0.606 *** (Table A4, col Lasso - C as ref, row ChatGPT + Training (T2))
- E20_1: In Task 2 - Course mail, ChatGPT + Training versus ChatGPT on Average quality per task. — 0.057 (Table A4, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- E21_1: In Task 2 - Course mail, ChatGPT versus Control on Time on tasks. — -8.176 *** (Table A8, col Lasso - C as ref, row ChatGPT (T1))
- E22_1: In Task 2 - Course mail, ChatGPT + Training versus Control on Time on tasks. — -9.171 *** (Table A8, col Lasso - C as ref, row ChatGPT + Training (T2))
- E23_1: In Task 2 - Course mail, ChatGPT + Training versus ChatGPT on Time on tasks. — -0.995 (Table A8, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- E24_1: In Task 3 - Extended textbook exercise, ChatGPT versus Control on Average quality per task. — 0.047 (Table A5, col Lasso - C as ref, row ChatGPT (T1))
- E25_1: In Task 3 - Extended textbook exercise, ChatGPT + Training versus Control on Average quality per task. — 0.221 (Table A5, col Lasso - C as ref, row ChatGPT + Training (T2))
- E26_1: In Task 3 - Extended textbook exercise, ChatGPT + Training versus ChatGPT on Average quality per task. — 0.174 (Table A5, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- E27_1: In Task 3 - Extended textbook exercise, ChatGPT versus Control on Time on tasks. — -3.217 (Table A9, col Lasso - C as ref, row ChatGPT (T1))
- E28_1: In Task 3 - Extended textbook exercise, ChatGPT + Training versus Control on Time on tasks. — -5.843 * (Table A9, col Lasso - C as ref, row ChatGPT + Training (T2))
- E29_1: In Task 3 - Extended textbook exercise, ChatGPT + Training versus ChatGPT on Time on tasks. — -2.626 (Table A9, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- E30_1: In Task 4 - Text & transfer questions, ChatGPT versus Control on Average quality per task. — 0.869 *** (Table A6, col Lasso - C as ref, row ChatGPT (T1))
- E31_1: In Task 4 - Text & transfer questions, ChatGPT + Training versus Control on Average quality per task. — 0.871 *** (Table A6, col Lasso - C as ref, row ChatGPT + Training (T2))
- E32_1: In Task 4 - Text & transfer questions, ChatGPT + Training versus ChatGPT on Average quality per task. — 0.002 (Table A6, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- E33_1: In Task 4 - Text & transfer questions, ChatGPT versus Control on Time on tasks. — -4.246 * (Table A10, col Lasso - C as ref, row ChatGPT (T1))
- E34_1: In Task 4 - Text & transfer questions, ChatGPT + Training versus Control on Time on tasks. — -6.811 *** (Table A10, col Lasso - C as ref, row ChatGPT + Training (T2))
- E35_1: In Task 4 - Text & transfer questions, ChatGPT + Training versus ChatGPT on Time on tasks. — -2.566 * (Table A10, col Lasso - T1 as ref, row ChatGPT + Training (T2))
- E36_1: In Task 4 - Text & transfer questions, ChatGPT versus Control on Zero value on task quality. — None (text)
- E37_1: In Task 4 - Text & transfer questions, ChatGPT + Training versus Control on Zero value on task quality. — None (text)
- E38_1: In Task 4 - Text & transfer questions, ChatGPT + Training versus ChatGPT on Zero value on task quality. — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_T3 | supporting | In Pooled experimental tasks, ChatGPT versus Control on Average quality per task. |  | A8 |
| E1_A1_Biv | robustness | In Pooled experimental tasks, ChatGPT versus Control on Average quality per task. | 0.311 * | A8 |
| E1_A1_Las | main | In Pooled experimental tasks, ChatGPT versus Control on Average quality per task. | 0.368 ** | A8 |
| E4_T4 | supporting | In Pooled experimental tasks, ChatGPT versus Control on Time on tasks. |  | A8 |
| E4_A2_Biv | robustness | In Pooled experimental tasks, ChatGPT versus Control on Time on tasks. | -35.900 *** രാവിലെ | A8 |
| E4_A2_Las | main | In Pooled experimental tasks, ChatGPT versus Control on Time on tasks. | -34.266 *** | A8 |
| E4_text | supporting | In Pooled experimental tasks, ChatGPT versus Control on Time on tasks. | 34 % | A8 |
| E3_T3 | supporting | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average quality per task. |  | A9, A12 |
| E3_A1_Biv | robustness | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average quality per task. | 0.171 | A9, A12 |
| E3_A1_Las | main | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average quality per task. | 0.050 | A9, A12 |
| E6_T4 | supporting | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Time on tasks. |  | A9, A12 |
| E6_A2_Biv | robustness | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Time on tasks. | -11.357 * | A9, A12 |
| E6_A2_Las | main | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Time on tasks. | -13.104 * | A9, A12 |
| E6_text | supporting | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Time on tasks. | 21 % | A9, A12 |
| E7_main | main | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average words per prompt and task. | 32 | A10, A11 |
| E8_main | main | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average number of prompts per task. | 0.46 | A10, A11 |
| E10_main | main | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on TF-IDF cosine similarity between prompts and task des |  | A10 |
