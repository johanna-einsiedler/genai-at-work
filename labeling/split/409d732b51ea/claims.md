# The abstract's claims — Creative or uncreative partner: Comparing humans and AI in collaborative creative tasks (409d732b51ea)

Two calls run 2026-11-17 12:38 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,963 input and 5,059 output tokens, about $0.08. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (12,668 characters, ending at heading: 2. Methods), 62 sentences.

8 sentences, 3 results: 0 with a number, 3 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 3 consistent, 0 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Creativity is fundamentally a collaborative process. |  |  |  |  |  |  |
| A2 | background | As generative AI becomes increasingly integrated into cre ative work, understanding how it reshapes collaboration becomes critical. |  |  |  |  |  |  |
| A3 | method | This pre-registered study directly compares human-human and human-AI collaboration dynamics across two creative tasks: the Alternate Uses Task (AUT) and creative short story writing. | two |  |  |  |  |  |
| A4 | method | Participants were randomly assigned to pairs in either human- human (N = 68 pairs) or human-AI (GPT-4o; N = 72 pairs) conditions, with partners alternating turns as first responders to examine how initiation order shapes the creative process. | 68, 72 |  |  |  |  |  |
| A5 | result | Our findings reveal that the apparent “ AI advantage ” in creative collaboration is illusory, driven primarily by increased AI verbosity rather than enhanced creativity. |  |  | est_E1_base, est_E1_cov, est_E14_base, est_E14_cov, est_E20_base, est_E20_cov, est_E28 | consistent |  |  |
| A6 | result | Critically, collaboration with AI partners negatively impacted humans' own creative responses compared to human-human partnerships, with human-AI collaboration failing to enhance idea originality or diversity relative to human-human collaboration. |  |  | est_E1_base, est_E5, est_E7, est_E8, est_E20_base, est_E24_mw, est_E24_ks | consistent |  |  |
| A7 | result | Human partners demonstrated higher collaborative creativity that strengthened over time, indicating that current generative AI systems, while producing more verbose out puts, do not replicate the collective creativity characteristic of human-human collaboration. |  |  | est_E10, est_E12, est_E14_base, est_E27, est_E28 | consistent |  |  |
| A8 | implication | These results challenge assumptions about AI's creative potential, with direct implications for AI system design and collabo rative creative practice. |  |  |  |  |  |  |

## Main estimates no claim rests on

- est_E2_cov: In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for Role B vs Role A. — 0.002 (Table 2, panel Fixed Effects, col Covariates, row Condition × Role B)
- est_E6: In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for human responses only, Role B vs Role A. — 0.012 (Table 2, panel Fixed Effects, col Human-Only, row Condition × Role B)
- est_E9: In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Variance of AUT originality scores, for human responses only. — None (text)
- est_E11: In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive AUT responses, for by sequence position. — None (text)
- est_E13: In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive AUT responses, for human responses only, by sequence position. — None (text)
- est_E15_cov: In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for Role B vs Role A. — 2.56*** (Table 3, panel Fixed Effects, col Covariates, row Condition × Role B)
- est_E18: In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for human responses only, Role A. — 5.04*** (Table 3, panel Fixed Effects, col Human-Only, row Condition (Human- Human))
- est_E19: In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for human responses only, Role B vs Role A. — 3.15*** (Table 3, panel Fixed Effects, col Human-Only, row Condition × Role B)
- est_E21_cov: In Creative Short Story Task, Human-AI condition versus Human-Human condition on Originality of creative short stories, for Role B vs Role A. — 0.020 (text)
- est_E26: In Creative Short Story Task, Human-AI condition versus Human-Human condition on Semantic distance across sentences in short stories, for full sample. — 0.002 (text)
- est_E29: In Creative Short Story Task, Human-AI condition versus Human-Human condition on Elaboration of short stories, for Role B vs Role A. — 7.14 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E1_base | supporting | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for Role A. | 0.065*** | A5, A6 |
| est_E1_cov | main | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for Role A. | 0.010 | A5 |
| est_E14_base | supporting | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for Role  | 7.08*** | A5, A7 |
| est_E14_cov | main | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Elaboration of AUT responses, for Role  | 9.13*** | A5 |
| est_E20_base | supporting | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Originality of creative short stories,  | 0.006 | A5, A6 |
| est_E20_cov | main | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Originality of creative short stories,  | 0.006 | A5 |
| est_E28 | main | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Elaboration of short stories, for Role  | 48.38 | A5, A7 |
| est_E5 | main | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for human respon | 0.029** | A6 |
| est_E7 | main | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on AUT originality score, for randomly sel | 0.027 | A6 |
| est_E8 | main | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Variance of AUT originality scores, for |  | A6 |
| est_E24_mw | main | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Diversity contribution score of short s |  | A6 |
| est_E24_ks | supporting | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Diversity contribution score of short s |  | A6 |
| est_E10 | main | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive A | 0.091 | A7 |
| est_E12 | main | In Alternate Uses Task (AUT), Human-AI condition versus Human-Human condition on Semantic distance between consecutive A | 0.064 | A7 |
| est_E27 | main | In Creative Short Story Task, Human-AI condition versus Human-Human condition on Semantic distance across sentences in s | 0.004 | A7 |
