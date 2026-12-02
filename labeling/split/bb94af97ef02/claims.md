# The abstract's claims — Mind and the Machine: How Does Generative Artificial Intelligence Usage Affect the Coding Performance of Developers? (bb94af97ef02)

Two calls run 2026-11-30 23:30 with gemini-3.1-pro-preview, prompt version de773e57b5; 10,348 input and 6,910 output tokens, about $0.10. The abstract from the pool (not found in the PDF); the introduction pp. 3–5 (7,081 characters, ending at heading: Literature Review), 50 sentences.

14 sentences, 4 results: 0 with a number, 4 without (0 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 3 consistent, 0 partial, 1 none; 0/0 stated numbers printed in the mapped estimates.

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
| A9 | result | From these studies, we find that GenAI usage affects both developers’ coding quantity and quality. |  | I16 (p. 3): “Our findings show that GenAI use is linked to improved coding performance, reflected in a higher volume of completed user stories and enhanced code quality, especially in accuracy, reusability, and testability.” | Est1_1, Est1_2, Est1_3, Est2_1, Est2_2, Est2_3, Est3_1, Est4_1, Est23_1, Est23_2, Est24_1, Est24_2 | consistent |  |  |
| A10 | result | These effects, however, depend critically on how the tool is used. |  | I37 (p. 4): “Our findings show that while GenAI can reduce cognitive load and accelerate coding, outcomes depend on how it is used.” | Est11_1, Est11_2, Est12_1, Est12_2, Est13_1, Est13_2, Est14_1, Est14_2, Est15_1, Est15_2, Est16_1, Est16_2, Est17_1, Est17_2, Est18_1, Est18_2, Est19_1, Est19_2, Est20_1, Est20_2 | consistent |  |  |
| A11 | result | While reduced cognitive effort can be associated with diminished quality, interestingly, GenAI usage enables developers to produce higher-quality code with less cognitive effort. |  | I37 (p. 4): “Our findings show that while GenAI can reduce cognitive load and accelerate coding, outcomes depend on how it is used.” I38 (p. 4): “Accepting GenAI-generated solutions improves speed without sacrificing quality.” I39 (p. 4): “Using GenAI for ideation maintains speed and enhances quality, while applying it for debugging or refine ment produces the highest quality but at the cost of reduced output.” | Est11_1, Est11_2, Est12_1, Est12_2, Est15_1, Est15_2, Est16_1, Est16_2, Est17_1, Est17_2, Est18_1, Est18_2, Est19_1, Est19_2, Est20_1, Est20_2 | consistent |  |  (note: The introduction splits the finding about reduced cognitive effort and improved quality across several sentences.) |
| A12 | result | In this current study, we explain the paradoxical findings through cognitive load theory, showing that GenAI reduces extraneous load while preserving germane processing during ideation and debugging. |  |  |  | none |  | The record lacks estimates for cognitive load, extraneous load, or germane processing, as well as qualitative statements explaining the findings through cognitive load theory. (note: The introduction does not explicitly restate the specific mechanism of extraneous load and germane processing.) |
| A13 | other | Using a multimethod research design that integrates longitudinal field data with a randomized controlled experiment, we link observed performance effects to underlying cognitive mechanisms and usage strategies. |  |  |  |  |  |  |
| A14 | implication | We also offer guidance on effective usage styles and propose boundary conditions for realizing GenAI’s benefits in practice. © 2026 Taylor & Francis Group, LLC. | 2026 |  |  |  |  |  |

## Claims the record does not back in full

- **A12** (none): “In this current study, we explain the paradoxical findings through cognitive load theory, showing that GenAI reduces extraneous load while preserving germane processing during ideation and debugging.” — The record lacks estimates for cognitive load, extraneous load, or germane processing, as well as qualitative statements explaining the findings through cognitive load theory.

## Main estimates no claim rests on

- Est21_1: In Task3, T3 versus C3 on Reliability, for full sample — -0.0125 (Table 11, col (1)b Reliability, row GenAI usage)
- Est22_1: In Task3, T3 versus C3 on Complexity, for full sample — -0.0479 (Table 11, col (2)b Complexity, row GenAI usage)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| Est1_1 | main | In Task1, T1 versus C1 on NumStories, for full sample | 1.082*** | A9 |
| Est1_2 | robustness | In Task1, T1 versus C1 on NumStories, for full sample | 1.852*** | A9 |
| Est1_3 | robustness | In Task1, T1 versus C1 on NumStories, for full sample | 1.421*** | A9 |
| Est2_1 | main | In Task1, T1 versus C1 on LogNumStories, for full sample | 0.158*** | A9 |
| Est2_2 | robustness | In Task1, T1 versus C1 on LogNumStories, for full sample | 0.251*** | A9 |
| Est2_3 | robustness | In Task1, T1 versus C1 on LogNumStories, for full sample | 0.194*** | A9 |
| Est3_1 | main | In Task2, T2 versus C2 on codes, for full sample | 0.245*** | A9 |
| Est4_1 | main | In Task2, T2 versus C2 on accuracy, for full sample | 0.264*** | A9 |
| Est23_1 | main | In Task3, T3 versus C3 on Reusability, for full sample | 0.323*** | A9 |
| Est23_2 | supporting | In Task3, T3 versus C3 on Reusability, for full sample | 0.299*** | A9 |
| Est24_1 | main | In Task3, T3 versus C3 on Testability, for full sample | 0.361*** | A9 |
| Est24_2 | supporting | In Task3, T3 versus C3 on Testability, for full sample | 0.342*** | A9 |
| Est11_1 | main | In Task2, T2_DA versus C2_DA on codes, for full sample | 0.265*** | A10, A11 |
| Est11_2 | supporting | In Task2, T2_DA versus C2_DA on codes, for full sample | 0.251*** | A10, A11 |
| Est12_1 | main | In Task2, T2_DA versus C2_DA on accuracy, for full sample | -0.0302 | A10, A11 |
| Est12_2 | supporting | In Task2, T2_DA versus C2_DA on accuracy, for full sample | -0.0266 | A10, A11 |
| Est13_1 | main | In Task2, T2_Adapt versus C2_Adapt on codes, for full sample | -0.0215 | A10 |
| Est13_2 | supporting | In Task2, T2_Adapt versus C2_Adapt on codes, for full sample | -0.0282 | A10 |
| Est14_1 | main | In Task2, T2_Adapt versus C2_Adapt on accuracy, for full sample | 0.0514* | A10 |
| Est14_2 | supporting | In Task2, T2_Adapt versus C2_Adapt on accuracy, for full sample | 0.0546* | A10 |
| Est15_1 | main | In Task2, T2_Improve versus C2_Improve on codes, for full sample | -0.114** | A10, A11 |
| Est15_2 | supporting | In Task2, T2_Improve versus C2_Improve on codes, for full sample | -0.124** | A10, A11 |
| Est16_1 | main | In Task2, T2_Improve versus C2_Improve on accuracy, for full sample | 0.101*** | A10, A11 |
| Est16_2 | supporting | In Task2, T2_Improve versus C2_Improve on accuracy, for full sample | 0.0878*** | A10, A11 |
| Est17_1 | main | In Task2, T2_Idea versus C2_Idea on codes, for full sample | -0.0111 | A10, A11 |
| Est17_2 | supporting | In Task2, T2_Idea versus C2_Idea on codes, for full sample | -0.0165 | A10, A11 |
| Est18_1 | main | In Task2, T2_Idea versus C2_Idea on accuracy, for full sample | 0.112** | A10, A11 |
| Est18_2 | supporting | In Task2, T2_Idea versus C2_Idea on accuracy, for full sample | 0.101** | A10, A11 |
| Est19_1 | main | In Task2, T2_Debug versus C2_Debug on codes, for full sample | -0.278*** | A10, A11 |
| Est19_2 | supporting | In Task2, T2_Debug versus C2_Debug on codes, for full sample | -0.287*** | A10, A11 |
| Est20_1 | main | In Task2, T2_Debug versus C2_Debug on accuracy, for full sample | 0.0752*** | A10, A11 |
| Est20_2 | supporting | In Task2, T2_Debug versus C2_Debug on accuracy, for full sample | 0.0529** | A10, A11 |
