# The abstract's claims — Leveraging Large Language Models for Event Storming in Domain-Driven Design: A Controlled Experiment (ndb9ef00de01)

Two calls run 2026-12-03 16:03 with gemini-3.1-pro-preview, prompt version de773e57b5; 14,229 input and 5,507 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (13,634 characters, ending at heading: IV. RESEARCH DESIGN), 78 sentences.

10 sentences, 2 results: 1 with a number, 1 without (1 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 0 none; 3/6 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | —Event Storming (ES), as the key modeling technique within the Domain-Driven Design (DDD) methodology, provides teams with a fast, visual approach that helps them deeply understand and explore complex business domains, thereby enabling more effective software system design and development. |  |  |  |  |  |  |
| A2 | background | Compared to traditional UML modeling techniques, ES emphasizes collaborative exploration and rapid iteration. |  |  |  |  |  |  |
| A3 | background | However, its effectiveness is highly dependent on the facilitation of domain experts. |  |  |  |  |  |  |
| A4 | background | Moreover, since ES sessions are typically conducted using physical or digital whiteboards, they often incur high coordination costs, especially in distributed or asynchronous environments. |  |  |  |  |  |  |
| A5 | background | With the recent advances in Large Language Models (LLMs), there is growing interest in leveraging their reasoning and text generation capabilities to support software modeling tasks. |  |  |  |  |  |  |
| A6 | other | This paper presents a controlled experiment to investigate the effectiveness of LLMs in facilitating ES modeling. |  |  |  |  |  |  |
| A7 | method | A total of 240 postgraduate participants (60 teams) were assigned to three conditions: manual ES, LLM-assisted ES with basic prompts, and LLM-assisted ES with optimized prompts. | 240, 60, three |  |  |  |  |  |
| A8 | method | The generated models were quantitatively evaluated in terms of Accuracy, Completeness, and Consistency. |  |  |  |  |  |  |
| A9 | result | The findings show that while LLM-generated ES elements are generally reliable, LLMs tend to overlook or omit a substantial number of critical model elements. |  | I28 (p. 2): “The results suggest that: (1) in ES modeling, LLM-generated elements are generally reliable, but LLMs tend to overlook or ignore a significant number of critical model components; (2) carefully optimized prompts can effectively guide LLMs to infer previously overlooked elements; and (3) for complex business logic, a single optimized prompt may not be sufficient to improve modeling consistency.” | E1_main, E2_main | partial | 1 (I28): rounded in E2_main.p_value; 2 (I28): exact in E2_main.text_quote; 3 (I28): not printed | The record contains p-values for the comparisons between LLM-based and manual ES on Accuracy and Completeness, but lacks the estimated means or directions to show that the elements are 'generally reliable' or that LLMs 'omit a substantial number' of them. |
| A10 | result | Optimized prompts can effectively steer LLMs towards inferring previously missing elements; however, for complex business logic, a single optimized prompt remains insufficient to achieve consistently high-quality modeling. | a single | I26 (p. 2): “With optimized prompts, both mean Accuracyand Completenessincrease.” I27 (p. 2): “Consistencydoes not improve for any LLM, and the average improvement does not differ significantly across LLMs.” I28 (p. 2): “The results suggest that: (1) in ES modeling, LLM-generated elements are generally reliable, but LLMs tend to overlook or ignore a significant number of critical model components; (2) carefully optimized prompts can effectively guide LLMs to infer previously overlooked elements; and (3) for complex business logic, a single optimized prompt may not be sufficient to improve modeling consistency.” | E4_main, E5_main, E6_main | partial | 1 (I28): rounded in E6_main.p_value; 2 (I28): not printed; 3 (I28): not printed | The record reports p-values showing significant differences for Accuracy and Completeness and no significant difference for Consistency when comparing optimized prompts to basic ones, but it lacks the point estimates or means to confirm the direction of these effects (i.e., that Accuracy and Completeness increased). |

## Claims the record does not back in full

- **A9** (partial): “The findings show that while LLM-generated ES elements are generally reliable, LLMs tend to overlook or omit a substantial number of critical model elements.” — The record contains p-values for the comparisons between LLM-based and manual ES on Accuracy and Completeness, but lacks the estimated means or directions to show that the elements are 'generally reliable' or that LLMs 'omit a substantial number' of them.
- **A10** (partial): “Optimized prompts can effectively steer LLMs towards inferring previously missing elements; however, for complex business logic, a single optimized prompt remains insufficient to achieve consistently high-quality modeling.” — The record reports p-values showing significant differences for Accuracy and Completeness and no significant difference for Consistency when comparing optimized prompts to basic ones, but it lacks the point estimates or means to confirm the direction of these effects (i.e., that Accuracy and Completeness increased).

## Main estimates no claim rests on

- E3_main: In Task1, LLM-based ES with basic prompts versus Manual ES on Consistency. — None (TABLE III, col Test p, row Cons M vs B)
- E7_main: In Task1, LLM-based ES with optimized prompts versus Manual ES on Accuracy. — None (TABLE III, col Test p, row Acc M vs O)
- E8_main: In Task1, LLM-based ES with optimized prompts versus Manual ES on Completeness. — None (TABLE III, col Test p, row Comp M vs O)
- E9_main: In Task1, LLM-based ES with optimized prompts versus Manual ES on Consistency. — None (TABLE III, col Test p, row Cons M vs O)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_main | main | In Task1, LLM-based ES with basic prompts versus Manual ES on Accuracy. |  | A9 |
| E2_main | main | In Task1, LLM-based ES with basic prompts versus Manual ES on Completeness. |  | A9 |
| E4_main | main | In Task1, LLM-based ES with optimized prompts versus LLM-based ES with basic prompts on Accuracy. |  | A10 |
| E5_main | main | In Task1, LLM-based ES with optimized prompts versus LLM-based ES with basic prompts on Completeness. |  | A10 |
| E6_main | main | In Task1, LLM-based ES with optimized prompts versus LLM-based ES with basic prompts on Consistency. |  | A10 |
