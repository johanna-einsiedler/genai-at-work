# The abstract's claims — Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality (43d60f4bf29e)

Two calls run 2026-10-30 21:29 with gemini-3.1-pro-preview, prompt version de773e57b5; 17,360 input and 7,133 output tokens, about $0.12. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–5 (16,466 characters, ending at heading: Online Appendix F), 82 sentences.

7 sentences, 3 results: 2 with a number, 1 without (0 given one by the introduction); 3 restated in the introduction. Against the record: 1 exact, 1 consistent, 1 partial, 0 none; 1/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | result | We introduce and study the concept of a “jagged technology frontier” to describe the uneven impact of artificial intelligence (AI) capabilities, where AI assistance improves performance for some tasks but worsens it for others, even within the same knowledge workflow and with a seemingly similar level of difficulty. |  | I9 (p. 3): “Our results demonstrate that AI capabilities cover an uneven set of knowledge work, and we introduce the con cept of a “jagged technological frontier” to characterize the performance of AI when used by knowledge workers.” I10 (p. 3): “Tasks that appear to human knowledge workers to be of similar difficulty may be performed either better or worse by humans using AI.” I13 (p. 3): “AI assistance improves human per formance only for tasks within current AI capabilities— within the jagged technological frontier—and worsens human performance outside of it.” I48 (p. 4): “Our research suggests that this feature of LLMs as used by humans creates a “jagged frontier,” where tasks that appear to be of simi lar difficulty are performed better or worse by humans using AI.” | E1_t4c1, E2_t4c1, E9_t5c1, E10_t5c1, E12_t6c1, E13_t6c1, E21_t7c1, E22_t7c1, E24_text | consistent |  |  |
| A2 | method | In collaboration with the global management consulting firm Boston Consulting Group, we have developed realistic management consulting tasks and examined the human performance implications of using AI to perform complex and knowledge-intensive work. |  |  |  |  |  |  |
| A3 | method | The preregistered experi ment involved 758 knowledge workers. | 758 |  |  |  |  |  |
| A4 | method | After establishing a performance baseline on simi lar tasks, subjects were randomly assigned to one of three conditions: no AI access, GPT-4 AI access, or GPT-4 AI access with a prompt engineering overview. | one, three, 4, 4 |  |  |  |  |  |
| A5 | result | For each one of a set of 18 realistic knowledge tasks within the frontier of AI capabilities ranging from creative to analytical tasks, subjects using AI outperformed those not using AI, completing 12.2% more tasks and completing them 25.1% more quickly on average while also delivering solutions of significantly improved quality. | 12.2%, 25.1% | I64 (p. 4): “For inside-the-frontier tasks, we show that this generation of LLMs is highly capable of significantly increasing quality and productiv ity, leading to substantial productivity benefits across multiple dimensions when used by humans.” | E1_t4c1, E2_t4c1, E9_t5c1, E10_t5c1, E12_t6c1, E13_t6c1 | partial | 12.2% (abstract): not printed; 25.1% (abstract): not printed | The stated 12.2% and 25.1% are computed as relative changes over the control means, whereas the record reports absolute differences in proportions and seconds. |
| A6 | result | However, for a complex managerial task selected to be outside the frontier, subjects using AI were 19% less likely to produce correct solutions compared with those without AI, pointing to potential limitations of AI support ing knowledge workers. | 19% | I12 (p. 3): “However, outside the frontier, AI output is inaccurate, is less useful, and can degrade human performance.” I65 (p. 4): “However, quality drops substantially when knowledge workers deploy AI to solve tasks that are beyond AI’s capability” | E24_text | exact | 19% (abstract): exact in E24_text.effect_reported | -0.19 in E24_text |
| A7 | other | We discuss the positive and negative implications of AI-aided human performance in knowledge-intensive tasks. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “For each one of a set of 18 realistic knowledge tasks within the frontier of AI capabilities ranging from creative to analytical tasks, subjects using AI outperformed those not using AI, completing 12.2% more tasks and completing them 25.1% more quickly on average while also delivering solutions of significantly improved quality.” — The stated 12.2% and 25.1% are computed as relative changes over the control means, whereas the record reports absolute differences in proportions and seconds.

## Main estimates no claim rests on

- E3_t4c1: In task_inside, T2_inside versus T1_inside on O_quality_human, for full sample — None (Table 4, col (1) Quality, row GPT = GPT + overview)
- E6_t4c4: In task_inside, T1_inside versus C_inside on O_quality_gpt, for full sample — 1.216*** (Table 4, col (4) Quality (GPT), row GPT only)
- E7_t4c4: In task_inside, T2_inside versus C_inside on O_quality_gpt, for full sample — 1.349*** (Table 4, col (4) Quality (GPT), row GPT + overview)
- E8_t4c4: In task_inside, T2_inside versus T1_inside on O_quality_gpt, for full sample — None (Table 4, col (4) Quality (GPT), row GPT = GPT + overview)
- E11_t5c1: In task_inside, T2_inside versus T1_inside on O_completion, for full sample — None (Table 5, col (1) Percentage Completion, row GPT = GPT + overview)
- E14_t6c1: In task_inside, T2_inside versus T1_inside on O_timing_inside, for full sample — None (Table 6, col (1) Timing, row GPT = GPT + overview)
- E15_t11c1: In task_inside, T1_inside versus C_inside on O_quality_individual, for full sample — 0.471*** (Table 11, col (1) Quality, row GPT only)
- E16_t11c1: In task_inside, T2_inside versus C_inside on O_quality_individual, for full sample — 0.566*** (Table 11, col (1) Quality, row GPT + overview)
- E17_t11c1: In task_inside, T2_inside versus T1_inside on O_quality_individual, for full sample — None (Table 11, col (1) Quality, row GPT = GPT + overview)
- E18_t12c1: In task_inside, T1_inside versus C_inside on O_quality_design, for full sample — 1.613*** (Table 12, col (1) Quality, row GPT only)
- E19_t12c1: In task_inside, T2_inside versus C_inside on O_quality_design, for full sample — 1.748*** (Table 12, col (1) Quality, row GPT + overview)
- E20_t12c1: In task_inside, T2_inside versus T1_inside on O_quality_design, for full sample — None (Table 12, col (1) Quality, row GPT = GPT + overview)
- E23_t7c1: In task_outside, T2_outside versus T1_outside on O_correctness, for full sample — None (Table 7, col (1) Correctness, row GPT = GPT + overview)
- E25_t8c1: In task_outside, T1_outside versus C_outside on O_timing_outside, for full sample — -407.329*** (Table 8, col (1) Timing, row GPT only)
- E26_t8c1: In task_outside, T2_outside versus C_outside on O_timing_outside, for full sample — -689.191*** (Table 8, col (1) Timing, row GPT + overview)
- E27_t8c1: In task_outside, T2_outside versus T1_outside on O_timing_outside, for full sample — None (Table 8, col (1) Timing, row GPT = GPT + overview)
- E28_t9c1: In task_outside, T1_outside versus C_outside on O_coherence, for full sample — 1.046*** (Table 9, col (1) Subjective Coherence Quality, row GPT only)
- E29_t9c1: In task_outside, T2_outside versus C_outside on O_coherence, for full sample — 1.475*** (Table 9, col (1) Subjective Coherence Quality, row GPT + overview)
- E30_t9c1: In task_outside, T2_outside versus T1_outside on O_coherence, for full sample — None (Table 9, col (1) Subjective Coherence Quality, row GPT = GPT + overview)
- E31_t9c3: In task_outside, T1_outside versus C_outside on O_coherence, for incorrect response — 1.777** (Table 9, col (3) Subjective Coherence Quality, row GPT only)
- E32_t9c3: In task_outside, T2_outside versus C_outside on O_coherence, for incorrect response — 1.448** (Table 9, col (3) Subjective Coherence Quality, row GPT + overview)
- E33_t9c3: In task_outside, T2_outside versus T1_outside on O_coherence, for incorrect response — None (Table 9, col (3) Subjective Coherence Quality, row GPT = GPT + overview)
- E34_t9c4: In task_outside, T1_outside versus C_outside on O_coherence, for correct response — 0.724** (Table 9, col (4) Subjective Coherence Quality, row GPT only)
- E35_t9c4: In task_outside, T2_outside versus C_outside on O_coherence, for correct response — 1.493*** (Table 9, col (4) Subjective Coherence Quality, row GPT + overview)
- E36_t9c4: In task_outside, T2_outside versus T1_outside on O_coherence, for correct response — None (Table 9, col (4) Subjective Coherence Quality, row GPT = GPT + overview)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_t4c1 | main | In task_inside, T1_inside versus C_inside on O_quality_human, for full sample | 1.307*** | A1, A5 |
| E2_t4c1 | main | In task_inside, T2_inside versus C_inside on O_quality_human, for full sample | 1.482*** | A1, A5 |
| E9_t5c1 | main | In task_inside, T1_inside versus C_inside on O_completion, for full sample | 0.090*** | A1, A5 |
| E10_t5c1 | main | In task_inside, T2_inside versus C_inside on O_completion, for full sample | 0.111*** | A1, A5 |
| E12_t6c1 | main | In task_inside, T1_inside versus C_inside on O_timing_inside, for full sample | -1,388.415*** | A1, A5 |
| E13_t6c1 | main | In task_inside, T2_inside versus C_inside on O_timing_inside, for full sample | -1,129.143*** | A1, A5 |
| E21_t7c1 | main | In task_outside, T1_outside versus C_outside on O_correctness, for full sample | -0.139*** | A1 |
| E22_t7c1 | main | In task_outside, T2_outside versus C_outside on O_correctness, for full sample | -0.245*** | A1 |
| E24_text | main | In task_outside, T3_outside versus C_outside on O_correctness, for full sample | decrease of 19 percentage points | A1, A6 |
