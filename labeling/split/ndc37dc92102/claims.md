# The abstract's claims — Исследование отечественного и глобального рынка консалтинговых услуг: эволюция и современное состояние (ndc37dc92102)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 13,688 input and 9,439 output tokens, about $0.14. The abstract from the pool (not found in the PDF); the introduction pp. 5–9 (10,308 characters, ending at heading: 2 Methods), 51 sentences.

9 sentences, 5 results: 3 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 2 exact, 0 consistent, 1 partial, 2 none; 3/7 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | The public release of Large Language Models (LLMs) has sparked tremendous interest in how humans will use Artificial Intelligence (AI) to accomplish a variety of tasks. |  |  |  |  |  |  |
| A2 | method | In our study conducted with Boston Consulting Group, a global management consulting firm, we examine the performance implications of AI on realistic, complex, and knowledge-intensive tasks. |  |  |  |  |  |  |
| A3 | method | The pre-registered experiment involved 758 consultants comprising about 7% of the individual contributor-level consultants at the company. | 758, 7% |  |  |  |  |  |
| A4 | method | After establishing a performance baseline on a similar task, subjects were randomly assigned to one of three conditions: no AI access, GPT-4 AI access, or GPT-4 AI access with a prompt engineering overview. | one, three |  |  |  |  |  |
| A5 | result | We suggest that the capabilities of AI create a "jagged technological frontier" where some tasks are easily done by AI, while others, though seemingly similar in difficulty level, are outside the current capability of AI.For each one of a set of 18 realistic consulting tasks within the frontier of AI capabilities, consultants using AI were significantly more productive (they completed 12.2% more tasks on average, and completed tasks 25.1% more quickly), and produced significantly higher quality results (more than 40% higher quality compared to a control group). | 12.2%, 25.1%, 40% | I4 (p. 5): “Our results demonstrate that AI capabilities cover an expanding, but uneven, set of knowledge work we call a "jagged technological frontier.”” I5 (p. 5): “Within this growing frontier, AI can complement or even displace human work; outside of the frontier, AI output is inaccurate, less useful, and degrades human performance.” I7 (p. 5): “We find that professionals who skillfully navigate this frontier gain large productivity benefits when working with the AI, while AI can actually decrease performance when used for work outside of the frontier.” I50 (p. 8): “Our results show that this generation of LLMs are highly capable of causing significant increases in quality and productivity, or even completely automating some tasks, but the actual tasks that AI can do are surprising and not immediately obvious to individuals or even to producers of LLMs themselves.” | E1_est1, E2_est1, E9_est1, E10_est1, E12_est1, E13_est1 | partial | 12.2% (abstract): not printed; 25.1% (abstract): not printed; 40% (abstract): not printed | The record provides the raw differences in quality score points, completion proportion points, and duration in seconds, but does not print the computed relative percentage changes (12.2%, 25.1%, 40%) stated in the claim. (note: The abstract combines two sentences into one text block here; the introduction restates these findings qualitatively but omits the exact numerical values.) |
| A6 | result | Consultants across the skills distribution benefited significantly from having AI augmentation, with those below the average performance threshold increasing by 43% and those above increasing by 17% compared to their own scores. | 43%, 17% |  | E15_est1, E16_est1 | exact | 43% (abstract): exact in E15_est1.quote; 17% (abstract): exact in E15_est1.effect_reported | 17% and 43% are exactly printed in E15_est1 and E16_est1 as the relative change in quality for top-half and bottom-half skill performers, respectively. (note: The introduction does not restate the specific findings regarding the skills distribution.) |
| A7 | result | For a task selected to be outside the frontier, however, consultants using AI were 19 percentage points less likely to produce correct solutions compared to those without AI.Further, our analysis shows the emergence of two distinctive patterns of successful AI use by humans along a spectrum of human-AI integration. | 19, two | I5 (p. 5): “Within this growing frontier, AI can complement or even displace human work; outside of the frontier, AI output is inaccurate, less useful, and degrades human performance.” I7 (p. 5): “We find that professionals who skillfully navigate this frontier gain large productivity benefits when working with the AI, while AI can actually decrease performance when used for work outside of the frontier.” | E27_est1 | exact | 19 (abstract): exact in E27_est1.effect_reported; two (abstract): not printed | -19 percentage points is exactly printed in E27_est1 as the effect of the combined AI treatment on correctness compared to the control group. (note: This block contains two findings (performance drop outside the frontier and two patterns of AI integration); the introduction restates the performance drop qualitatively but not the patterns of integration.) |
| A8 | result | One set of consultants acted as "Centaurs," like the mythical halfhorse/half-human creature, dividing and delegating their solution-creation activities to the AI or to themselves. |  |  |  | none |  | The claim describes a qualitative classification of user behavior ('Centaurs') which is not captured as an estimand in the record. (note: The introduction does not mention the 'Centaurs' pattern.) |
| A9 | result | Another set of consultants acted more like "Cyborgs," completely integrating their task flow with the AI and continually interacting with the technology.2 |  |  |  | none |  | The claim describes a qualitative classification of user behavior ('Cyborgs') which is not captured as an estimand in the record. (note: The introduction does not mention the 'Cyborgs' pattern. The '2' at the end of the sentence is a footnote marker, not a finding quantity.) |

## Claims the record does not back in full

- **A5** (partial): “We suggest that the capabilities of AI create a "jagged technological frontier" where some tasks are easily done by AI, while others, though seemingly similar in difficulty level, are outside the current capability of AI.For each one of a set of 18 realistic consulting tasks within the frontier of AI capabilities, consultants using AI were significantly more productive (they completed 12.2% more tasks on average, and completed tasks 25.1% more quickly), and produced significantly higher quality results (more than 40% higher quality compared to a control group).” — The record provides the raw differences in quality score points, completion proportion points, and duration in seconds, but does not print the computed relative percentage changes (12.2%, 25.1%, 40%) stated in the claim.
- **A8** (none): “One set of consultants acted as "Centaurs," like the mythical halfhorse/half-human creature, dividing and delegating their solution-creation activities to the AI or to themselves.” — The claim describes a qualitative classification of user behavior ('Centaurs') which is not captured as an estimand in the record.
- **A9** (none): “Another set of consultants acted more like "Cyborgs," completely integrating their task flow with the AI and continually interacting with the technology.2” — The claim describes a qualitative classification of user behavior ('Cyborgs') which is not captured as an estimand in the record.

## Main estimates no claim rests on

- E3_est1: In T_inside, T_GPT_Overview versus T_GPT on O_Quality_Human. — 0.029 (Table 1, col (1) Quality, row GPT = GPT + Overview)
- E4_est1: In T_inside, T_GPT versus C_control on O_Quality_GPT. — 1.216*** (Table 1, col (4) Quality (GPT), row GPT Only)
- E5_est1: In T_inside, T_GPT_Overview versus C_control on O_Quality_GPT. — 1.349*** (Table 1, col (4) Quality (GPT), row GPT + Overview)
- E6_est1: In T_inside, T_GPT_Overview versus T_GPT on O_Quality_GPT. — 0.049 (Table 1, col (4) Quality (GPT), row GPT = GPT + Overview)
- E11_est1: In T_inside, T_GPT_Overview versus T_GPT on O_Percent_Compl. — 0.282 (Table 2, col (1) Percent Compl., row GPT = GPT + Overview)
- E14_est1: In T_inside, T_GPT_Overview versus T_GPT on O_Timing_Inside. — 0.137 (Table 3, col (1) Timing, row GPT = GPT + Overview)
- E24_est1: In T_outside, T_GPT versus C_control on O_Correctness. — -0.139*** (Table 4, col (1) Correctness, row GPT Only)
- E25_est1: In T_outside, T_GPT_Overview versus C_control on O_Correctness. — -0.245*** (Table 4, col (1) Correctness, row GPT + Overview)
- E26_est1: In T_outside, T_GPT_Overview versus T_GPT on O_Correctness. — 0.082 (Table 4, col (1) Correctness, row GPT = GPT + Overview)
- E28_est1: In T_outside, T_GPT versus C_control on O_Timing_Outside. — -407.329*** (Table 5, col (1) Timing, row GPT Only)
- E29_est1: In T_outside, T_GPT_Overview versus C_control on O_Timing_Outside. — -689.191*** (Table 5, col (1) Timing, row GPT + Overview)
- E30_est1: In T_outside, T_GPT_Overview versus T_GPT on O_Timing_Outside. — 0.022 (Table 5, col (1) Timing, row GPT = GPT + Overview)
- E31_est1: In T_outside, T_GPT versus C_control on O_Recommendation_Quality. — 1.046*** (Table 6, col (1) Rec. Quality, row GPT Only)
- E32_est1: In T_outside, T_GPT_Overview versus C_control on O_Recommendation_Quality. — 1.475*** (Table 6, col (1) Rec. Quality, row GPT + Overview)
- E33_est1: In T_outside, T_GPT_Overview versus T_GPT on O_Recommendation_Quality. — 0.098 (Table 6, col (1) Rec. Quality, row GPT = GPT + Overview)
- E34_est1: In T_outside, T_GPT versus C_control on O_Recommendation_Quality, for incorrect response. — 1.570* (Table 6, col (3) Rec. Quality, row GPT Only)
- E35_est1: In T_outside, T_GPT_Overview versus C_control on O_Recommendation_Quality, for incorrect response. — 1.343* (Table 6, col (3) Rec. Quality, row GPT + Overview)
- E36_est1: In T_outside, T_GPT_Overview versus T_GPT on O_Recommendation_Quality, for incorrect response. — 0.664 (Table 6, col (3) Rec. Quality, row GPT = GPT + Overview)
- E37_est1: In T_outside, T_GPT versus C_control on O_Recommendation_Quality, for correct response. — 0.841*** (Table 6, col (4) Rec. Quality, row GPT Only)
- E38_est1: In T_outside, T_GPT_Overview versus C_control on O_Recommendation_Quality, for correct response. — 1.544*** (Table 6, col (4) Rec. Quality, row GPT + Overview)
- E39_est1: In T_outside, T_GPT_Overview versus T_GPT on O_Recommendation_Quality, for correct response. — 0.011 (Table 6, col (4) Rec. Quality, row GPT = GPT + Overview)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_est1 | main | In T_inside, T_GPT versus C_control on O_Quality_Human. | 1.556*** | A5 |
| E2_est1 | main | In T_inside, T_GPT_Overview versus C_control on O_Quality_Human. | 1.746*** | A5 |
| E9_est1 | main | In T_inside, T_GPT versus C_control on O_Percent_Compl. | 0.090*** | A5 |
| E10_est1 | main | In T_inside, T_GPT_Overview versus C_control on O_Percent_Compl. | 0.111*** | A5 |
| E12_est1 | main | In T_inside, T_GPT versus C_control on O_Timing_Inside. | -1388.415*** | A5 |
| E13_est1 | main | In T_inside, T_GPT_Overview versus C_control on O_Timing_Inside. | -1129.143*** | A5 |
| E15_est1 | main | In T_inside, T_AI_Combined versus C_prior on O_Quality_Human, for Top-half-skill performers, at experimental task. | 17% | A6 |
| E16_est1 | main | In T_inside, T_AI_Combined versus C_prior on O_Quality_Human, for Bottom-half-skill performers, at experimental task. | 43% | A6 |
| E27_est1 | main | In T_outside, T_AI_Combined versus C_control on O_Correctness. | -19 percentage points | A7 |
