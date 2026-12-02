# The abstract's claims — Generative AI and Idea Implementation: An Attention-Based View (fe4646de830c)

Two calls run 2026-11-30 23:33 with gemini-3.1-pro-preview, prompt version de773e57b5; 6,115 input and 6,606 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–6 (9,200 characters, ending at heading: THEORY AND HYPOTHESES), 50 sentences.

9 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 1 consistent, 0 partial, 0 none; 2/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Research on innovation has emphasized that generating ideas is insufficient for creating value; ideas must be implemented through collective effort. |  |  |  |  |  |  |
| A2 | background | Although recent scholarship highlights generative artificial intelligence (AI) as a tool for ideation, little theory and evidence explain whether and how it affects idea implementation. |  |  |  |  |  |  |
| A3 | other | We theorize generative AI as a communication technology that facilitates implementation through the attention it helps ideas attract. |  |  |  |  |  |  |
| A4 | background | Implementation depends on whether colleagues notice and engage with an idea, and generative AI lets users express it in terms more accessible and relevant to each audience, drawing greater attention and support. |  |  |  |  |  |  |
| A5 | method | We test this in a longitudinal field experiment at a software company piloting ChatGPT Enterprise. |  |  |  |  |  |  |
| A6 | method | Of 287 workers, 140 were randomly assigned access and 147 served as controls. | 287, 140, 147 |  |  |  |  |  |
| A7 | result | Combining two survey waves with the firm’s performance evaluations in a differencein-differences design, we find that employees with access contributed significantly more to advancing ideas into products, services, and processes. |  | I35 (p. 4): “Our results show that during the treatment period, employees with access to ChatGPT Enterprise were evaluated as making greater contributions to advancing ideas into organizational outcomes than employees in the control group, whereas the control group showed no comparable change.” | est_1_1 | consistent |  |  (note: Restatement in introduction differs slightly in wording) |
| A8 | result | They attracted 23.5% more attention from colleagues, and mediation analyses indicate this attention partially explains the effect, especially for employees in brokerage positions. | 23.5% | I36 (p. 4): “We also find evidence consistent with the proposed attention mechanism: employees using generative AI attracted approximately 23.5% more attention from colleagues for their communications.” I37 (p. 4): “Our mediation analysis indicates that increased attention partially explains the” I38 (p. 5): “4 relationship between generative AI use and enhanced idea implementation.” I39 (p. 5): “This benefit, moreover, was not evenly distributed: it was more pronounced for employees occupying brokerage positions, who span otherwise disconnected groups and for whom mobilizing support has traditionally been most difficult, than for those embedded in more constrained networks.” | est_2_4, est_1_2, est_1_3, est_2_2, est_3_1 | exact | 23.5% (abstract): exact in est_2_4.effect_reported; 23.5% (I36): exact in est_2_4.effect_reported; 4 (I38): not printed | 23.5% matches the percent change in attention from colleagues in est_2_4 (note: Sentence states multiple findings) |
| A9 | other | By theorizing generative AI as a technology that aids implementation, this study reframes it as an enabler of a critical, overlooked stage of innovation. |  |  |  |  |  |  |

## Main estimates no claim rests on

- est_2_1: In T1, T versus C on O_AFC, for full sample, at during the treatment period. — 0.092*** (Table 5, col Model 5, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI))
- est_4_1: In T1, C versus C_pre on O_AFC, for full sample, at during the treatment period. — None (text)
- est_5_1: In T1, T versus T_pre on O_AFC, for full sample, at during the treatment period. — None (text)
- est_6_1: In T1, T versus C on O_POR, for full sample, at during the treatment period. — 0.043*** (Table 7, col Model 1, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI))
- est_9_1: In T1, T versus C on O_IdeaPerf, for full sample, at during the treatment period. — 0.097 (Table 7, col Model 5, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_1_1 | main | In T1, T versus C on O_IdeaImpl, for full sample, at during the treatment period. | 0.841* | A7 |
| est_2_4 | supporting | In T1, T versus C on O_AFC, for full sample, at during the treatment period. | 23.5% | A8 |
| est_1_2 | supporting | In T1, T versus C on O_IdeaImpl, for full sample, at during the treatment period. | 0.328* | A8 |
| est_1_3 | supporting | In T1, T versus C on O_IdeaImpl, for full sample, at during the treatment period. | 0.198* | A8 |
| est_2_2 | supporting | In T1, T versus C on O_AFC, for full sample, at during the treatment period. | 0.097** | A8 |
| est_3_1 | main | In T1, T versus C on O_IdeaImpl, for lower vs higher network constraint, at during the treatment period. | -1.135** | A8 |
