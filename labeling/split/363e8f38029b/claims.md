# The abstract's claims — Less stress, better scores, same learning: The dissociation of performance and learning in AI-supported programming education (363e8f38029b)

Two calls run 2026-11-17 12:36 with gemini-3.1-pro-preview, prompt version de773e57b5; 14,854 input and 9,021 output tokens, about $0.14. The abstract from the pool (not found in the PDF); the introduction pp. 1–5 (30,038 characters, ending at cap), 153 sentences.

15 sentences, 5 results: 0 with a number, 5 without (0 given one by the introduction); 4 restated in the introduction. Against the record: 0 exact, 3 consistent, 1 partial, 1 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Introduction Generative AI is reshaping programming education, yet its effects on conceptual learning, intrinsic motivation, and cognitive load remain unclear. |  |  |  |  |  |  |
| A2 | background | This study tests whether assistance deepens understanding or primarily boosts task completion, and how scaffolded versus answer-giving designs matter. |  |  |  |  |  |  |
| A3 | method | Objectives This study compares performance, learning, cognitive load, frustration, and motivation across three AI support types, and examines students’ perceptions. | three |  |  |  |  |  |
| A4 | method | Methods A three-arm randomized controlled trial was conducted in an introductory programming (CS1) course at TUM (N=275). | three-arm, 1, 275 |  |  |  |  |  |
| A5 | method | Participants completed a 90-minute exercise on concurrency, implementing a parallel sum with threading in one of three conditions: (1) Iris , a scaffolded tutor providing calibrated hints while withholding full solutions; (2) ChatGPT , unrestricted assistance that can provide complete solutions; (3) no-AI control using traditional web resources. | 90-minute, one, three, 1, 2, 3 |  |  |  |  |  |
| A6 | method | Pre- and post-knowledge tests and a code comprehension task measured learning, while auto-graded test coverage measured performance. |  |  |  |  |  |  |
| A7 | method | Validated scales captured intrinsic, germane, and extraneous cognitive load, frustration, and intrinsic motivation. |  |  |  |  |  |  |
| A8 | result | Results Both AI groups achieved substantially higher exercise scores than the control group, with distinct distributions: ChatGPT users clustered at high scores, control participants at low scores, and Iris users spread across the full range. |  | I34 (p. 2): “While both AI-assisted groups enabled students to achieve higher exercise scores, this study found no statis­ tically significant differences in learning gains compared to traditional resources.” | E1_tab5, E2_tab5 | partial |  | The record supports the higher exercise scores for the AI groups, but lacks data on the distribution shapes (such as clustering or spread) mentioned in the claim. (note: The introduction restates the higher scores but omits the finding regarding the distinct distributions.) |
| A9 | result | Despite these performance gains, neither AI condition produced greater pre–post knowledge gains or code-comprehension advantages. |  | I34 (p. 2): “While both AI-assisted groups enabled students to achieve higher exercise scores, this study found no statis­ tically significant differences in learning gains compared to traditional resources.” |  | none |  | The record explicitly excludes outcomes for the post-tests measuring knowledge assessment and code comprehension. |
| A10 | result | Both AI groups reported lower frustration and reduced extraneous and germane load than the control group, while intrinsic load did not differ. |  |  | E6_tab8, E7_tab8, E12_tab7, E13_tab7, E14_tab8, E15_tab8, E17_tab8, E18_tab8 | consistent |  |  (note: This finding on cognitive load and frustration is not restated in the introduction.) |
| A11 | result | Only Iris increased intrinsic motivation. |  | I35 (p. 2): “More intriguingly, only the Iris group enhanced student mo­ tivation, while the ChatGPT group—despite being perceived as more helpful—showed no motivational benefit.” | E9_tab8, E10_tab8 | consistent |  |  |
| A12 | result | Students rated ChatGPT as easier to use and more helpful. |  | I35 (p. 2): “More intriguingly, only the Iris group enhanced student mo­ tivation, while the ChatGPT group—despite being perceived as more helpful—showed no motivational benefit.” | E21_tab9, E23_tab9, E24_tab9, E25_tab9, E26_tab9, E27_tab9 | consistent |  |  (note: The introduction mentions that ChatGPT was perceived as more helpful, but does not restate that it was rated as easier to use.) |
| A13 | implication | Conclusion In this setting, generative AI acted primarily as a performance aid rather than a learning enhancer. |  |  |  |  |  |  |
| A14 | implication | Scaffolded, hint-first design preserved motivational benefits, whereas AI providing unrestricted solutions encouraged a “comfort trap” where students’ preferences misaligned with pedagogical effectiveness. |  |  |  |  |  |  |
| A15 | implication | These findings motivate scaffolded AI integration and assessment designs resilient to environments where performance no longer reliably tracks understanding. © 2025 The Author(s). | 2025 |  |  |  |  |  |

## Claims the record does not back in full

- **A8** (partial): “Results Both AI groups achieved substantially higher exercise scores than the control group, with distinct distributions: ChatGPT users clustered at high scores, control participants at low scores, and Iris users spread across the full range.” — The record supports the higher exercise scores for the AI groups, but lacks data on the distribution shapes (such as clustering or spread) mentioned in the claim.
- **A9** (none): “Despite these performance gains, neither AI condition produced greater pre–post knowledge gains or code-comprehension advantages.” — The record explicitly excludes outcomes for the post-tests measuring knowledge assessment and code comprehension.

## Main estimates no claim rests on

- E3_tab5: In T1, T2 versus C2 on O_EP, for full sample — 14.339 (Table 5, col Mean difference, row GPT vs. IRIS)
- E4_tab4: In T1, T1 versus C1 on O_ED, for full sample — None (Table 4, col IRIS (n = 91) | NOAI (n = 96), row Exercise Duration (min))
- E5_tab4: In T1, T2 versus C1 on O_ED, for full sample — None (Table 4, col GPT (n = 88) | NOAI (n = 96), row Exercise Duration (min))
- E8_tab8: In T1, T2 versus C2 on O_FR, for full sample — −0.084 (Table 8, panel FR, col Mean difference, row GPT vs. IRIS)
- E11_tab8: In T1, T2 versus C2 on O_IM, for full sample — −0.170 (Table 8, panel IM, col Mean difference, row GPT vs. IRIS)
- E16_tab8: In T1, T2 versus C2 on O_GCL, for full sample — −0.267 (Table 8, panel GCL, col Mean difference, row GPT vs. IRIS)
- E19_tab8: In T1, T2 versus C2 on O_ECL, for full sample — −0.175 (Table 8, panel ECL, col Mean difference, row GPT vs. IRIS)
- E20_tab9: In T1, T2 versus C2 on O_AI_EXP, for full sample — −0.29 (Table 9, panel General AI Perceptions, col Cohen's d, row Overall AI experience)
- E22_tab9: In T1, T2 versus C2 on O_AI_TRAD, for full sample — 0.22 (Table 9, panel General AI Perceptions, col Cohen's d, row More effective than traditional)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_tab5 | main | In T1, T1 versus C1 on O_EP, for full sample | 27.649 | A8 |
| E2_tab5 | main | In T1, T2 versus C1 on O_EP, for full sample | 41.988 | A8 |
| E6_tab8 | main | In T1, T1 versus C1 on O_FR, for full sample | −0.885 | A10 |
| E7_tab8 | main | In T1, T2 versus C1 on O_FR, for full sample | −0.969 | A10 |
| E12_tab7 | main | In T1, T1 versus C1 on O_ICL, for full sample |  | A10 |
| E13_tab7 | main | In T1, T2 versus C1 on O_ICL, for full sample |  | A10 |
| E14_tab8 | main | In T1, T1 versus C1 on O_GCL, for full sample | −0.452 | A10 |
| E15_tab8 | main | In T1, T2 versus C1 on O_GCL, for full sample | −0.719 | A10 |
| E17_tab8 | main | In T1, T1 versus C1 on O_ECL, for full sample | −0.553 | A10 |
| E18_tab8 | main | In T1, T2 versus C1 on O_ECL, for full sample | −0.729 | A10 |
| E9_tab8 | main | In T1, T1 versus C1 on O_IM, for full sample | 0.395 | A11 |
| E10_tab8 | main | In T1, T2 versus C1 on O_IM, for full sample | 0.225 | A11 |
| E21_tab9 | main | In T1, T2 versus C2 on O_AI_EASE, for full sample | 0.45 | A12 |
| E23_tab9 | main | In T1, T2 versus C2 on O_AI_FEEDBACK, for full sample | 0.44 | A12 |
| E24_tab9 | main | In T1, T2 versus C2 on O_AI_QUERY, for full sample | 0.38 | A12 |
| E25_tab9 | main | In T1, T2 versus C2 on O_AI_RESOLVE, for full sample | 0.63 | A12 |
| E26_tab9 | main | In T1, T2 versus C2 on O_AI_CONCEPT, for full sample | 0.49 | A12 |
| E27_tab9 | main | In T1, T2 versus C2 on O_AI_GENHELP, for full sample | 0.14 | A12 |
