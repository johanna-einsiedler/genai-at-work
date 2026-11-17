# The abstract's claims — Mind and the Machine: How Does Generative Artificial Intelligence Usage Affect the Coding Performance of Developers? (bb94af97ef02)

Two calls run 2026-11-17 13:07 with gemini-3.1-pro-preview, prompt version de773e57b5; 10,667 input and 5,999 output tokens, about $0.09. The abstract from the pool (not found in the PDF); the introduction pp. 3–5 (7,081 characters, ending at heading: Literature Review), 50 sentences.

14 sentences, 4 results: 0 with a number, 4 without (0 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 2 consistent, 1 partial, 1 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative AI (GenAI) has advanced rapidly and made significant impacts. |  |  |  |  |  |  |
| A2 | background | However, its effect on developers remains a topic of industry debate. |  |  |  |  |  |  |
| A3 | background | Companies want to know whether GenAI can enhance developers’ coding performance, as an unclear understanding may put companies at a disadvantage. |  |  |  |  |  |  |
| A4 | background | While the literature has begun addressing this issue, a formal understanding of GenAI’s impact remains incomplete. |  |  |  |  |  |  |
| A5 | background | Moreover, existing findings are often short-term, fragmented, or lack explanatory mechanisms. |  |  |  |  |  |  |
| A6 | method | To fill these gaps, we designed a multimethod research program comprising a longitudinal field study and a randomized controlled experiment. |  |  |  |  |  |  |
| A7 | method | In Study 1, we collaborated with a global information technology organization and applied a difference-in-differences approach to over 27 weeks of proprietary data. | 1, 27 |  |  |  |  |  |
| A8 | method | In Study 2, we designed a randomized experiment involving 253 software developers. | 2, 253 |  |  |  |  |  |
| A9 | result | From these studies, we find that GenAI usage affects both developers’ coding quantity and quality. |  | I16 (p. 3): “Our findings show that GenAI use is linked to improved coding performance, reflected in a higher volume of completed user stories and enhanced code quality, especially in accuracy, reusability, and testability.” | est_task1_numstories_main, est_task1_lognumstories_main, est_task2_numcodes_main, est_task2_accuracy_main, est_task3_reusability_main, est_task3_testability_main | consistent |  |  |
| A10 | result | These effects, however, depend critically on how the tool is used. |  | I37 (p. 4): “Our findings show that while GenAI can reduce cognitive load and accelerate coding, outcomes depend on how it is used.” | est_usage_direct_numcodes_main, est_usage_direct_accuracy_main, est_usage_adapt_numcodes_main, est_usage_adapt_accuracy_main, est_usage_improve_numcodes_main, est_usage_improve_accuracy_main, est_usage_ideation_numcodes_main, est_usage_ideation_accuracy_main, est_usage_debug_numcodes_main, est_usage_debug_accuracy_main | consistent |  |  |
| A11 | result | While reduced cognitive effort can be associated with diminished quality, interestingly, GenAI usage enables developers to produce higher-quality code with less cognitive effort. |  | I37 (p. 4): “Our findings show that while GenAI can reduce cognitive load and accelerate coding, outcomes depend on how it is used.” I38 (p. 4): “Accepting GenAI-generated solutions improves speed without sacrificing quality.” I39 (p. 4): “Using GenAI for ideation maintains speed and enhances quality, while applying it for debugging or refine ment produces the highest quality but at the cost of reduced output.” | est_usage_direct_numcodes_main, est_usage_direct_accuracy_main, est_usage_ideation_numcodes_main, est_usage_ideation_accuracy_main, est_usage_improve_numcodes_main, est_usage_improve_accuracy_main, est_usage_debug_numcodes_main, est_usage_debug_accuracy_main | partial |  | The record provides estimates for the effects of different usages (direct acceptance, ideation, improving, and debugging) on output and accuracy, but lacks numerical estimates measuring cognitive effort. (note: The introduction splits the finding about reduced cognitive effort and improved quality across several sentences.) |
| A12 | result | In this current study, we explain the paradoxical findings through cognitive load theory, showing that GenAI reduces extraneous load while preserving germane processing during ideation and debugging. |  |  |  | none |  | The record lacks estimates measuring extraneous load or germane processing, and does not contain numerical estimates for cognitive load. (note: The introduction does not explicitly restate the specific mechanism of extraneous load and germane processing.) |
| A13 | other | Using a multimethod research design that integrates longitudinal field data with a randomized controlled experiment, we link observed performance effects to underlying cognitive mechanisms and usage strategies. |  |  |  |  |  |  |
| A14 | implication | We also offer guidance on effective usage styles and propose boundary conditions for realizing GenAI’s benefits in practice. © 2026 Taylor & Francis Group, LLC. | 2026 |  |  |  |  |  |

## Claims the record does not back in full

- **A11** (partial): “While reduced cognitive effort can be associated with diminished quality, interestingly, GenAI usage enables developers to produce higher-quality code with less cognitive effort.” — The record provides estimates for the effects of different usages (direct acceptance, ideation, improving, and debugging) on output and accuracy, but lacks numerical estimates measuring cognitive effort.
- **A12** (none): “In this current study, we explain the paradoxical findings through cognitive load theory, showing that GenAI reduces extraneous load while preserving germane processing during ideation and debugging.” — The record lacks estimates measuring extraneous load or germane processing, and does not contain numerical estimates for cognitive load.

## Main estimates no claim rests on

- est_task3_reliability_main: In Task_3, T3_GenAI versus T3_Control on Reliability, for full sample. — -0.0405 (Table 11, col (5)c Reliability, row GenAI usage)
- est_task3_complexity_main: In Task_3, T3_GenAI versus T3_Control on Complexity, for full sample. — -0.0737 (Table 11, col (6)c Complexity, row GenAI usage)
- est_task4_numcodes_main: In Task_4, T4_GenAI versus T4_Control on NumCodes, for full sample. — 0.283 (text)
- est_task4_accuracy_main: In Task_4, T4_GenAI versus T4_Control on Accuracy, for full sample. — 0.124 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_task1_numstories_main | main | In Task_1, T1_GenAI versus T1_Control on NumStories, for full sample. | 1.082*** | A9 |
| est_task1_lognumstories_main | main | In Task_1, T1_GenAI versus T1_Control on LogNumStories, for full sample. | 0.158*** | A9 |
| est_task2_numcodes_main | main | In Task_2, T2_GenAI versus T2_Control on NumCodes, for full sample. | 0.245*** | A9 |
| est_task2_accuracy_main | main | In Task_2, T2_GenAI versus T2_Control on Accuracy, for full sample. | 0.264*** | A9 |
| est_task3_reusability_main | main | In Task_3, T3_GenAI versus T3_Control on Reusability, for full sample. | 0.299*** | A9 |
| est_task3_testability_main | main | In Task_3, T3_GenAI versus T3_Control on Testability, for full sample. | 0.342*** | A9 |
| est_usage_direct_numcodes_main | main | In Task_2, T2_Direct versus T2_NotDirect on NumCodes, for full sample. | 0.251*** | A10, A11 |
| est_usage_direct_accuracy_main | main | In Task_2, T2_Direct versus T2_NotDirect on Accuracy, for full sample. | -0.0266 | A10, A11 |
| est_usage_adapt_numcodes_main | main | In Task_2, T2_Adapt versus T2_NotAdapt on NumCodes, for full sample. | -0.0282 | A10 |
| est_usage_adapt_accuracy_main | main | In Task_2, T2_Adapt versus T2_NotAdapt on Accuracy, for full sample. | 0.0546* | A10 |
| est_usage_improve_numcodes_main | main | In Task_2, T2_Improve versus T2_NotImprove on NumCodes, for full sample. | -0.124** | A10, A11 |
| est_usage_improve_accuracy_main | main | In Task_2, T2_Improve versus T2_NotImprove on Accuracy, for full sample. | 0.0878*** | A10, A11 |
| est_usage_ideation_numcodes_main | main | In Task_2, T2_Ideation versus T2_NotIdeation on NumCodes, for full sample. | -0.0165 | A10, A11 |
| est_usage_ideation_accuracy_main | main | In Task_2, T2_Ideation versus T2_NotIdeation on Accuracy, for full sample. | 0.101** | A10, A11 |
| est_usage_debug_numcodes_main | main | In Task_2, T2_Debug versus T2_NotDebug on NumCodes, for full sample. | -0.287*** | A10, A11 |
| est_usage_debug_accuracy_main | main | In Task_2, T2_Debug versus T2_NotDebug on Accuracy, for full sample. | 0.0529** | A10, A11 |
