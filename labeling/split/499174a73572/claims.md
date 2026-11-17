# The abstract's claims — How AI assistance enhances work adaptability in the public sector: A mixed-methods study from Southwest China (499174a73572)

Two calls run 2026-11-17 12:41 with gemini-3.1-pro-preview, prompt version de773e57b5; 12,641 input and 7,071 output tokens, about $0.11. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–5 (30,043 characters, ending at cap), 145 sentences.

5 sentences, 2 results: 0 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 2 consistent, 0 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | As artificial intelligence (AI) becomes increasingly embedded in public organizations, a critical challenge is how employees adapt to technological change while maintaining effective job performance.The objective of this study is to examine how AI assistance influences public employees ’ work adaptability. |  |  |  |  |  |  (note: Contains two sentences merged due to a missing space in the source text.) |
| A2 | background | Drawing on Sociotechnical Systems (STS) theory, we develop a moderated mediation model in which AI assistance enhances adaptability through employee creativity, while task complexity serves as a contextual moderator. |  |  |  |  |  |  |
| A3 | result | To test this model, we conducted a 2-by-2 field experiment (AI-assisted vs. non-assisted; complex vs. simple tasks) in the traffic man agement division of a municipal public security bureau in southwestern China, involving 408 participants and complemented by semi-structured interviews with 20 employees.The results show that AI enhances employees ’ work adaptability indirectly by stimulating creativity. |  | I42 (p. 2): “The results demonstrate that AI significantly improves employees ’ adaptability, but the effect is indirect and mediated by creativity.” | est_1_ols_m2, est_1_boot_indirect, est_5_ols_m7 | consistent |  |  (note: The text mixes method details and a finding due to a missing space. Classified as a result sentence, so sample sizes (408, 20) and design parameters (2-by-2) are excluded per instructions.) |
| A4 | result | Moreover, the positive effects of AI are amplified under high task complexity, indicating that AI performs more effectively in cognitively demanding contexts. |  | I44 (p. 2): “Task complexity also moder ates these effects, as AI ’ s positive influence is stronger in complex tasks than in simple ones.” I45 (p. 2): “In this sense, AI functions as a cognitive amplifier that helps employees manage uncertainty and high-pressure environ ments.The study makes several contributions.” | est_2_ols_m5, est_3_ols_m6, est_4_ols_m4 | consistent |  |  |
| A5 | implication | These findings advance the theoretical understanding of the “ technology-task-human ” triadic interaction, extend micro-level behavioral research on AI in public administration, and provide practical guidance for the condi tional deployment of AI in public organizations. |  |  |  |  |  |  |

## Main estimates no claim rests on

- est_6_ols_m8: In T1, T1 versus C on O2, for Simple Task — 0.476*** (Table 4, panel Creativity, col Model 8 Simple Task, row AI Assistance)
- est_7_ols_m9: In T1, T1 versus C on O2, for Complex Task — 0.799*** (Table 4, panel Creativity, col Model 9 Complex Task, row AI Assistance)
- est_8_ols_m13: In T1, T1 versus C on O1, for Low Skill — 1.158*** (Table 6, col Model 13 Low Skill, row AI Assistance)
- est_9_ols_m15: In T1, T1 versus C on O1, for High Skill — 0.603*** (Table 6, col Model 15 High Skill, row AI Assistance)
- est_10_ols_m14: In T1, T1 versus C on O1, for Low Skill, Complex vs Simple Task — 1.005*** (Table 6, col Model 14 Low Skill, row AI Assistance* Task Complexity)
- est_11_ols_m16: In T1, T1 versus C on O1, for High Skill, Complex vs Simple Task — 0.769*** (Table 6, col Model 16 High Skill, row AI Assistance* Task Complexity)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_1_ols_m2 | main | In T1, T1 versus C on O1, for Full sample | 0.883*** | A3 |
| est_1_boot_indirect | robustness | In T1, T1 versus C on O1, for Full sample | 0.171 | A3 |
| est_5_ols_m7 | main | In T1, T1 versus C on O2, for Full sample | 0.641*** | A3 |
| est_2_ols_m5 | main | In T1, T1 versus C on O1, for Simple Task | 0.436*** | A4 |
| est_3_ols_m6 | main | In T1, T1 versus C on O1, for Complex Task | 1.337*** | A4 |
| est_4_ols_m4 | main | In T1, T1 versus C on O1, for Complex vs Simple Task | 0.892*** | A4 |
