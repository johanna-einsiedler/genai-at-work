# The abstract's claims — Generative AI and Idea Implementation: An Attention-Based View (fe4646de830c)

Two calls run 2026-11-17 13:22 with gemini-3.1-pro-preview, prompt version de773e57b5; 6,009 input and 6,801 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–6 (9,200 characters, ending at heading: THEORY AND HYPOTHESES), 50 sentences.

9 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 1 consistent, 1 partial, 0 none; 0/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Research on innovation has emphasized that generating ideas is insufficient for creating value; ideas must be implemented through collective effort. |  |  |  |  |  |  |
| A2 | background | Although recent scholarship highlights generative artificial intelligence (AI) as a tool for ideation, little theory and evidence explain whether and how it affects idea implementation. |  |  |  |  |  |  |
| A3 | other | We theorize generative AI as a communication technology that facilitates implementation through the attention it helps ideas attract. |  |  |  |  |  |  |
| A4 | background | Implementation depends on whether colleagues notice and engage with an idea, and generative AI lets users express it in terms more accessible and relevant to each audience, drawing greater attention and support. |  |  |  |  |  |  |
| A5 | method | We test this in a longitudinal field experiment at a software company piloting ChatGPT Enterprise. |  |  |  |  |  |  |
| A6 | method | Of 287 workers, 140 were randomly assigned access and 147 served as controls. | 287, 140, 147 |  |  |  |  |  |
| A7 | result | Combining two survey waves with the firm’s performance evaluations in a differencein-differences design, we find that employees with access contributed significantly more to advancing ideas into products, services, and processes. |  | I35 (p. 4): “Our results show that during the treatment period, employees with access to ChatGPT Enterprise were evaluated as making greater contributions to advancing ideas into organizational outcomes than employees in the control group, whereas the control group showed no comparable change.” | E1_T5_M2 | consistent |  |  (note: Restatement in introduction differs slightly in wording) |
| A8 | result | They attracted 23.5% more attention from colleagues, and mediation analyses indicate this attention partially explains the effect, especially for employees in brokerage positions. | 23.5% | I36 (p. 4): “We also find evidence consistent with the proposed attention mechanism: employees using generative AI attracted approximately 23.5% more attention from colleagues for their communications.” I37 (p. 4): “Our mediation analysis indicates that increased attention partially explains the” I38 (p. 5): “4 relationship between generative AI use and enhanced idea implementation.” I39 (p. 5): “This benefit, moreover, was not evenly distributed: it was more pronounced for employees occupying brokerage positions, who span otherwise disconnected groups and for whom mobilizing support has traditionally been most difficult, than for those embedded in more constrained networks.” | E3_T5_M5, E1_T5_M3, E2_T5_M6 | partial | 23.5% (abstract): not printed; 23.5% (I36): not printed; 4 (I38): not printed | The record does not contain the 23.5% figure (which is likely a computed percentage), but it supports the increase in attention, the partial mediation, and the interaction with network constraint (brokerage). (note: Sentence states multiple findings) |
| A9 | other | By theorizing generative AI as a technology that aids implementation, this study reframes it as an enabler of a critical, overlooked stage of innovation. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A8** (partial): “They attracted 23.5% more attention from colleagues, and mediation analyses indicate this attention partially explains the effect, especially for employees in brokerage positions.” — The record does not contain the 23.5% figure (which is likely a computed percentage), but it supports the increase in attention, the partial mediation, and the interaction with network constraint (brokerage).

## Main estimates no claim rests on

- E4_text: In T1, T1 versus T1_pre on Attention from Colleagues (AFC), for full sample. — None (text)
- E5_text: In T1, C versus C_pre on Attention from Colleagues (AFC), for full sample. — None (text)
- E6_T7_M1: In T1, T1 versus C on Change in Perception of Relevance (POR), for full sample. — 0.043*** (Table 7, col Model 1, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI))
- E7_T7_M2: In T1, T1 versus C on Change in Perception of Relevance (POR), for more versus less frequent users. — 0.133** (Table 7, col Model 2, row Frequency of Generative AI Use for Communication)
- E8_T7_M3: In T1, T1 versus C on Change in Attention from Colleagues (AFC), for more versus less frequent users. — 0.126* (Table 7, col Model 3, row Frequency of Generative AI Use for Communication)
- E9_T7_M5: In T1, T1 versus C on Change in Idea Performance, for full sample. — 0.097 (Table 7, col Model 5, row Treatment Group (1 = GenAI Adoption; 0 = No GenAI))
- E10_T7_M4: In T1, T1 versus C on Change in Attention from Colleagues (AFC), for other AI tool users versus non-users. — 0.006 (Table 7, col Model 4, row Other AI Tool Use)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_T5_M2 | main | In T1, T1 versus C on Change in Idea Implementation Performance, for full sample. | 0.841* | A7 |
| E3_T5_M5 | main | In T1, T1 versus C on Change in Attention from Colleagues (AFC), for full sample. | 0.092*** | A8 |
| E1_T5_M3 | supporting | In T1, T1 versus C on Change in Idea Implementation Performance, for full sample. | 0.328* | A8 |
| E2_T5_M6 | main | In T1, T1 versus C on Change in Idea Implementation Performance, by network constraint. | -1.135** | A8 |
