# The abstract's claims — Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality (43d60f4bf29e)

Two calls run 2026-11-17 06:56 with gemini-3.1-pro-preview, prompt version de773e57b5; 11,301 input and 6,354 output tokens, about $0.10. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–5 (16,466 characters, ending at heading: Online Appendix F), 82 sentences.

7 sentences, 3 results: 2 with a number, 1 without (0 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 1 consistent, 2 partial, 0 none; 0/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | result | We introduce and study the concept of a “jagged technology frontier” to describe the uneven impact of artificial intelligence (AI) capabilities, where AI assistance improves performance for some tasks but worsens it for others, even within the same knowledge workflow and with a seemingly similar level of difficulty. |  | I9 (p. 3): “Our results demonstrate that AI capabilities cover an uneven set of knowledge work, and we introduce the con cept of a “jagged technological frontier” to characterize the performance of AI when used by knowledge workers.” I10 (p. 3): “Tasks that appear to human knowledge workers to be of similar difficulty may be performed either better or worse by humans using AI.” I13 (p. 3): “AI assistance improves human per formance only for tasks within current AI capabilities— within the jagged technological frontier—and worsens human performance outside of it.” I48 (p. 4): “Our research suggests that this feature of LLMs as used by humans creates a “jagged frontier,” where tasks that appear to be of simi lar difficulty are performed better or worse by humans using AI.” | E1_main, E2_main, E13_main, E14_main | consistent |  |  |
| A2 | method | In collaboration with the global management consulting firm Boston Consulting Group, we have developed realistic management consulting tasks and examined the human performance implications of using AI to perform complex and knowledge-intensive work. |  |  |  |  |  |  |
| A3 | method | The preregistered experi ment involved 758 knowledge workers. | 758 |  |  |  |  |  |
| A4 | method | After establishing a performance baseline on simi lar tasks, subjects were randomly assigned to one of three conditions: no AI access, GPT-4 AI access, or GPT-4 AI access with a prompt engineering overview. | one, three, 4, 4 |  |  |  |  |  |
| A5 | result | For each one of a set of 18 realistic knowledge tasks within the frontier of AI capabilities ranging from creative to analytical tasks, subjects using AI outperformed those not using AI, completing 12.2% more tasks and completing them 25.1% more quickly on average while also delivering solutions of significantly improved quality. | 12.2%, 25.1% | I64 (p. 4): “For inside-the-frontier tasks, we show that this generation of LLMs is highly capable of significantly increasing quality and productiv ity, leading to substantial productivity benefits across multiple dimensions when used by humans.” | E1_main, E2_main, E7_main, E8_main, E10_main, E11_main | partial | 12.2% (abstract): not printed; 25.1% (abstract): not printed | The record confirms the directions of the effects (higher quality, higher completion, less time) for the separate AI arms, but lacks the pooled estimates printing the exact 12.2% and 25.1% percentages stated. |
| A6 | result | However, for a complex managerial task selected to be outside the frontier, subjects using AI were 19% less likely to produce correct solutions compared with those without AI, pointing to potential limitations of AI support ing knowledge workers. | 19% | I12 (p. 3): “However, outside the frontier, AI output is inaccurate, is less useful, and can degrade human performance.” I65 (p. 4): “However, quality drops substantially when knowledge workers deploy AI to solve tasks that are beyond AI’s capability” | E13_main, E14_main | partial | 19% (abstract): not printed | The record confirms the direction of the effect (decrease in correctness for the outside-the-frontier task) for the separate AI arms, but lacks an estimate printing the exact 19% stated, which is likely computed from pooling the arms. |
| A7 | other | We discuss the positive and negative implications of AI-aided human performance in knowledge-intensive tasks. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “For each one of a set of 18 realistic knowledge tasks within the frontier of AI capabilities ranging from creative to analytical tasks, subjects using AI outperformed those not using AI, completing 12.2% more tasks and completing them 25.1% more quickly on average while also delivering solutions of significantly improved quality.” — The record confirms the directions of the effects (higher quality, higher completion, less time) for the separate AI arms, but lacks the pooled estimates printing the exact 12.2% and 25.1% percentages stated.
- **A6** (partial): “However, for a complex managerial task selected to be outside the frontier, subjects using AI were 19% less likely to produce correct solutions compared with those without AI, pointing to potential limitations of AI support ing knowledge workers.” — The record confirms the direction of the effect (decrease in correctness for the outside-the-frontier task) for the separate AI arms, but lacks an estimate printing the exact 19% stated, which is likely computed from pooling the arms.

## Main estimates no claim rests on

- E3_main: In T1, T_GPT_OV versus T_GPT on O_Qual, for full sample — None (Table 4, col (1) Quality, row GPT GPT + overview)
- E4_main: In T1, T_GPT_OV versus C on O_Qual_GPT, for full sample — 1.349*** (Table 4, col (4) Quality (GPT), row GPT + overview)
- E5_main: In T1, T_GPT versus C on O_Qual_GPT, for full sample — 1.216*** (Table 4, col (4) Quality (GPT), row GPT only)
- E6_main: In T1, T_GPT_OV versus T_GPT on O_Qual_GPT, for full sample — None (Table 4, col (4) Quality (GPT), row GPT GPT + overview)
- E9_main: In T1, T_GPT_OV versus T_GPT on O_Comp, for full sample — None (Table 5, col (1) Percentage Completion, row GPT GPT + overview)
- E12_main: In T1, T_GPT_OV versus T_GPT on O_Time_in, for full sample — None (Table 6, col (1) Timing, row GPT GPT + overview)
- E15_main: In T2, T_GPT_OV versus T_GPT on O_Corr, for full sample — None (Table 7, col (1) Correctness, row GPT GPT + overview)
- E16_main: In T2, T_GPT_OV versus C on O_Time_out, for full sample — −689.191*** (Table 8, col (1) Timing, row GPT + overview)
- E17_main: In T2, T_GPT versus C on O_Time_out, for full sample — −407.329*** (Table 8, col (1) Timing, row GPT only)
- E18_main: In T2, T_GPT_OV versus T_GPT on O_Time_out, for full sample — None (Table 8, col (1) Timing, row GPT GPT + overview)
- E19_main: In T2, T_GPT_OV versus C on O_Subj_Coh, for full sample — 1.475*** (Table 9, col (1) Subjective Coherence Quality, row GPT + overview)
- E20_main: In T2, T_GPT versus C on O_Subj_Coh, for full sample — 1.046*** (Table 9, col (1) Subjective Coherence Quality, row GPT only)
- E21_main: In T2, T_GPT_OV versus T_GPT on O_Subj_Coh, for full sample — None (Table 9, col (1) Subjective Coherence Quality, row GPT GPT + overview)
- E22_main: In T2, T_GPT_OV versus C on O_Subj_Coh, for incorrect answers — 1.448** (Table 9, col (3) Subjective Coherence Quality, row GPT + overview)
- E23_main: In T2, T_GPT versus C on O_Subj_Coh, for incorrect answers — 1.777** (Table 9, col (3) Subjective Coherence Quality, row GPT only)
- E24_main: In T2, T_GPT_OV versus T_GPT on O_Subj_Coh, for incorrect answers — None (Table 9, col (3) Subjective Coherence Quality, row GPT GPT + overview)
- E25_main: In T2, T_GPT_OV versus C on O_Subj_Coh, for correct answers — 1.493*** (Table 9, col (4) Subjective Coherence Quality, row GPT + overview)
- E26_main: In T2, T_GPT versus C on O_Subj_Coh, for correct answers — 0.724** (Table 9, col (4) Subjective Coherence Quality, row GPT only)
- E27_main: In T2, T_GPT_OV versus T_GPT on O_Subj_Coh, for correct answers — None (Table 9, col (4) Subjective Coherence Quality, row GPT GPT + overview)
- E30_main: In T1, T_GPT_OV versus C on O_Qual_Ind, for full sample — 0.566*** (Table 11, col (1) Quality, row GPT + overview)
- E31_main: In T1, T_GPT versus C on O_Qual_Ind, for full sample — 0.471*** (Table 11, col (1) Quality, row GPT only)
- E32_main: In T1, T_GPT_OV versus T_GPT on O_Qual_Ind, for full sample — None (Table 11, col (1) Quality, row GPT GPT + overview)
- E33_main: In T1, T_GPT_OV versus C on O_Qual_Des, for full sample — 1.748*** (Table 12, col (1) Quality, row GPT + overview)
- E34_main: In T1, T_GPT versus C on O_Qual_Des, for full sample — 1.613*** (Table 12, col (1) Quality, row GPT only)
- E35_main: In T1, T_GPT_OV versus T_GPT on O_Qual_Des, for full sample — None (Table 12, col (1) Quality, row GPT GPT + overview)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_main | main | In T1, T_GPT_OV versus C on O_Qual, for full sample | 1.482*** | A1, A5 |
| E2_main | main | In T1, T_GPT versus C on O_Qual, for full sample | 1.307*** | A1, A5 |
| E13_main | main | In T2, T_GPT_OV versus C on O_Corr, for full sample | −0.245*** | A1, A6 |
| E14_main | main | In T2, T_GPT versus C on O_Corr, for full sample | −0.139*** | A1, A6 |
| E7_main | main | In T1, T_GPT_OV versus C on O_Comp, for full sample | 0.111*** | A5 |
| E8_main | main | In T1, T_GPT versus C on O_Comp, for full sample | 0.090*** | A5 |
| E10_main | main | In T1, T_GPT_OV versus C on O_Time_in, for full sample | −1,129.143*** | A5 |
| E11_main | main | In T1, T_GPT versus C on O_Time_in, for full sample | −1,388.415*** | A5 |
