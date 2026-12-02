# The abstract's claims — Creative or uncreative partner: Comparing humans and AI in collaborative creative tasks (409d732b51ea)

Two calls run 2026-11-30 23:25 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,500 input and 5,483 output tokens, about $0.08. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (12,668 characters, ending at heading: 2. Methods), 62 sentences.

8 sentences, 3 results: 0 with a number, 3 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 3 consistent, 0 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Creativity is fundamentally a collaborative process. |  |  |  |  |  |  |
| A2 | background | As generative AI becomes increasingly integrated into cre ative work, understanding how it reshapes collaboration becomes critical. |  |  |  |  |  |  |
| A3 | method | This pre-registered study directly compares human-human and human-AI collaboration dynamics across two creative tasks: the Alternate Uses Task (AUT) and creative short story writing. | two |  |  |  |  |  |
| A4 | method | Participants were randomly assigned to pairs in either human- human (N = 68 pairs) or human-AI (GPT-4o; N = 72 pairs) conditions, with partners alternating turns as first responders to examine how initiation order shapes the creative process. | 68, 72 |  |  |  |  |  |
| A5 | result | Our findings reveal that the apparent “ AI advantage ” in creative collaboration is illusory, driven primarily by increased AI verbosity rather than enhanced creativity. |  |  | aut_orig_full_cov, aut_orig_full_base, aut_elab_full_cov, story_orig_full_cov, story_orig_full_base, story_elab_full_reg | consistent |  |  |
| A6 | result | Critically, collaboration with AI partners negatively impacted humans' own creative responses compared to human-human partnerships, with human-AI collaboration failing to enhance idea originality or diversity relative to human-human collaboration. |  |  | aut_orig_human_only, aut_orig_random_human, aut_div_var_full_levene, aut_div_var_human_levene, story_orig_full_cov, story_div_cont_full_mw, story_div_flow_full_reg | consistent |  |  |
| A7 | result | Human partners demonstrated higher collaborative creativity that strengthened over time, indicating that current generative AI systems, while producing more verbose out puts, do not replicate the collective creativity characteristic of human-human collaboration. |  |  | aut_div_flow_full_reg, aut_div_flow_human_reg, aut_elab_full_cov, story_elab_full_reg | consistent |  |  |
| A8 | implication | These results challenge assumptions about AI's creative potential, with direct implications for AI system design and collabo rative creative practice. |  |  |  |  |  |  |

## Main estimates no claim rests on

- aut_orig_role_cov: In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Role B vs Role A. — 0.002 (Table 2, col Covariates, row Condition × Role B)
- aut_orig_human_role_only: In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Role B vs Role A among human responses. — 0.012 (Table 2, col Human-Only, row Condition × Role B)
- aut_elab_role_cov: In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses, for Role B vs Role A. — 2.56*** (Table 3, col Covariates, row Condition × Role B)
- aut_elab_human_only: In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses, for Human responses only. — 5.04*** (Table 3, col Human-Only, row Condition (Human- Human))
- aut_elab_human_role_only: In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses, for Role B vs Role A among human responses. — 3.15*** (Table 3, col Human-Only, row Condition × Role B)
- story_orig_role_cov: In Creative Short Story Task, Human-AI versus Human-Human on Originality of short stories, for Role B vs Role A. — 0.020 (text)
- story_elab_role_reg: In Creative Short Story Task, Human-AI versus Human-Human on Elaboration of short stories, for Role B vs Role A. — 7.14 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| aut_orig_full_cov | main | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses. | 0.010 | A5 |
| aut_orig_full_base | supporting | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses. | 0.065*** | A5 |
| aut_elab_full_cov | main | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Elaboration of AUT responses. | 9.13*** | A5, A7 |
| story_orig_full_cov | main | In Creative Short Story Task, Human-AI versus Human-Human on Originality of short stories. | 0.006 | A5, A6 |
| story_orig_full_base | supporting | In Creative Short Story Task, Human-AI versus Human-Human on Originality of short stories. | 0.006 | A5 |
| story_elab_full_reg | main | In Creative Short Story Task, Human-AI versus Human-Human on Elaboration of short stories. | 48.38 | A5, A7 |
| aut_orig_human_only | main | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Human responses only. | 0.029** | A6 |
| aut_orig_random_human | main | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Originality of AUT responses, for Randomly selected human r | 0.027 | A6 |
| aut_div_var_full_levene | main | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Variance in AUT originality scores. |  | A6 |
| aut_div_var_human_levene | main | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Variance in AUT originality scores, for Human responses onl |  | A6 |
| story_div_cont_full_mw | main | In Creative Short Story Task, Human-AI versus Human-Human on Diversity contribution score of short stories. |  | A6 |
| story_div_flow_full_reg | main | In Creative Short Story Task, Human-AI versus Human-Human on Semantic distance across sentences (forward flow). | 0.002 | A6 |
| aut_div_flow_full_reg | main | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Semantic distance between consecutive ideas (forward flow). | 0.091 | A7 |
| aut_div_flow_human_reg | main | In Alternate Uses Task (AUT), Human-AI versus Human-Human on Semantic distance between consecutive ideas (forward flow), | 0.064 | A7 |
