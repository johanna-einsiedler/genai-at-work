# The abstract's claims — How and for whom using generative AI affects creativity: A field experiment. (6df65e1380c5)

Two calls run 2026-11-30 23:26 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,076 input and 4,250 output tokens, about $0.07. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–3 (10,993 characters, ending at heading: Theory and Hypothesis Development), 52 sentences.

7 sentences, 2 results: 0 with a number, 2 without (0 given one by the introduction); 1 restated in the introduction. Against the record: 0 exact, 1 consistent, 1 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | We develop a theoretical perspective on how and for whom large language model (LLM) assistance inﬂuences creativity in the workplace. |  |  |  |  |  |  |
| A2 | background | We propose that LLM assistance increases employees ’ creativity by providing cognitive job resources. |  |  |  |  |  |  |
| A3 | background | Furthermore, we hypothesize that employees with high levels of metacognitive strategies —who actively monitor and regulate thei r thinking to achieve goals and solve problems —are more likely to leverage LLM assistance effectively to acquire cognitive job resources, thereby increasing creativity. |  |  |  |  |  |  |
| A4 | method | Our hypotheses were supported by a ﬁeld experiment, in which we randomly assigned employees in a technology consulting ﬁrm to either receive LLM assistance or not. |  |  |  |  |  |  (note: The sentence also states that hypotheses were supported, but primarily describes the experimental design and treatment.) |
| A5 | result | The results are robust across both supervisor and external evaluator ratings of employee creativity. |  |  | E_CREAT_FULL_2, E_NOV_FULL_2, E_USE_FULL_2, E_USE_FULL_4 | consistent |  |  (note: The introduction mentions the two types of ratings in a method context (I40) but does not restate this robustness result.) |
| A6 | result | Our ﬁndings indicate that LLM assistance enhances employees ’ creativity by providing cognitive job resources, especially for employee s with high (vs. low) levels of metaco gnitive strategie s. |  | I43 (p. 2): “Our ﬁndings show that LLMs enhance employees’ creativity by providing cognitive job resources, especially for employees who possess high levels of metacognitive strategies.” | E_CREAT_FULL_2, E_CJR_FULL_2, E_CJR_INT_1, E_CJR_HIGH_1, E_CJR_LOW_1 | partial |  | The record includes the main effects of LLM assistance on creativity and on cognitive job resources, as well as the interaction with metacognitive strategies on cognitive job resources, but it lacks an estimate for the mediation effect itself. |
| A7 | other | Overall, our ﬁeld experiment offers novel insights into the mediating and moderating mechanisms linking LLM assistance and employee cr eativity in the workplace. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A6** (partial): “Our ﬁndings indicate that LLM assistance enhances employees ’ creativity by providing cognitive job resources, especially for employee s with high (vs. low) levels of metaco gnitive strategie s.” — The record includes the main effects of LLM assistance on creativity and on cognitive job resources, as well as the interaction with metacognitive strategies on cognitive job resources, but it lacks an estimate for the mediation effect itself.

## Main estimates no claim rests on

- E_CREAT_INT_1: In Regular consulting work, LLM assistance condition versus Control condition on Creativity, for high vs low metacognitive strategies. — −0.17 (Table 3, col Model 9: Creativity (supervisor rating), row LLM Assistance Condition × Metacognitive Strategies)
- E_NOV_INT_1: In Privacy protection suggestions, LLM assistance condition versus Control condition on Novelty, for high vs low metacognitive strategies. — 0.45 * (Table 3, col Model 10: Novelty (external raters’ rating), row LLM Assistance Condition × Metacognitive Strategies)
- E_USE_INT_1: In Privacy protection suggestions, LLM assistance condition versus Control condition on Usefulness, for high vs low metacognitive strategies. — 0.32 (Table 3, col Model 11: Usefulness (external raters’ rating), row LLM Assistance Condition × Metacognitive Strategies)
- E_USE_FREQ_1: In Regular consulting work, LLM assistance condition versus Control condition on ChatGPT usage frequency. — None (text)
- E_USE_BIN_1: In Regular consulting work, LLM assistance condition versus Control condition on ChatGPT usage. — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E_CREAT_FULL_2 | main | In Regular consulting work, LLM assistance condition versus Control condition on Creativity. | 0.84 *** | A5, A6 |
| E_NOV_FULL_2 | main | In Privacy protection suggestions, LLM assistance condition versus Control condition on Novelty. | 0.25 * | A5 |
| E_USE_FULL_2 | main | In Privacy protection suggestions, LLM assistance condition versus Control condition on Usefulness. | 0.17 | A5 |
| E_USE_FULL_4 | robustness | In Privacy protection suggestions, LLM assistance condition versus Control condition on Usefulness. | 0.28 | A5 |
| E_CJR_FULL_2 | main | In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources. | 0.66*** | A6 |
| E_CJR_INT_1 | main | In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources, for high vs lo | 0.62*** | A6 |
| E_CJR_HIGH_1 | main | In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources, for high metac | 1.01 | A6 |
| E_CJR_LOW_1 | main | In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources, for low metaco | 0.26 | A6 |
