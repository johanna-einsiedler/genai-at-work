# The abstract's claims — Design and Implementation of a Generative AI–Based Digital Art Creation Assistant System (nd615a9994f9)

Two calls run 2026-12-03 16:01 with gemini-3.1-pro-preview, prompt version de773e57b5; 9,279 input and 4,371 output tokens, about $0.07. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–4 (15,690 characters, ending at heading: Table 1: Module-Level Design of the Digi), 100 sentences.

7 sentences, 2 results: 2 with a number, 0 without (0 given one by the introduction); 1 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 0 none; 5/15 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | To address the recurring problems of missing inspiration, high technical barriers, and low efficiency in digital art creation, this paper designs and implements a generative AI–based digital art creation assistant system. |  |  |  |  |  |  (note: States both the background problem and the paper's contribution.) |
| A2 | method | The system is built around an improved Stable Diffusion backbone and integrates three core modules: text-to-image generation, multi-style transfer, and intelligent asset optimization. | three |  |  |  |  |  |
| A3 | method | A cross-attention enhancement and multi-scale feature fusion strategy are used to improve detail fidelity and style consistency, while a lightweight acceleration layer shortens end-to-end latency. |  |  |  |  |  |  |
| A4 | result | Experiments show that the system supports precise transfer for 15 predefined artistic styles, with an average generation time of 0.78 s for 1024 ×1024 images and a style-transfer match rate of 93.1%. | 15, 0.78, 1024, 1024, 93.1% |  | est_E1_1, est_E2_1, est_E3_1, est_E4_1, est_E5_1 | partial | 15 (abstract): not printed; 0.78 (abstract): exact in est_E1_1.mean_treat; 1024 (abstract): not printed; 93.1% (abstract): exact in est_E4_1.mean_treat | The record confirms the average generation time of 0.78 s for 1024x1024 images and the style-transfer match rate of 93.1%, but does not contain the number 15 for predefined artistic styles. (note: The experimental performance metrics (time, match rate) are not restated in the introduction. The 15 styles are mentioned in I45 as a system feature rather than an experimental finding.) |
| A5 | result | In a mixed user study with 86 professional creators and 152 general users, the system improves creation efficiency by 51.4% compared with traditional tools, and yields a mean satisfaction score of 88.6/100. | 86, 152, 51.4%, 88.6, 100 | I54 (p. 2): “Third, we report an empirical evaluation involving 86 professional creators and 152 general users, showing that the system improves creation efficiency, increases the number of stylistic variations explored, and yields high satisfaction while maintaining a sense of human authorship [7], [8], [12], [15].” | est_E19_1, est_E21_1 | partial | 86 (abstract): not printed; 152 (abstract): not printed; 51.4% (abstract): not printed; 88.6 (abstract): exact in est_E21_1.mean_treat; 100 (abstract): exact in est_E21_1.quote; 86 (I54): not printed; 152 (I54): not printed; 7 (I54): not printed; 8 (I54): rounded in est_E21_1.sd_treat; 12 (I54): not printed; 15 (I54): not printed | The record confirms the sample sizes (86 professionals, 152 general users) in the task descriptions and the mean satisfaction score of 88.6 out of 100, but it lacks the 51.4% figure for improvement in creation efficiency, instead reporting a 34.4% relative reduction in time to a usable draft. (note: The introduction restates the user study sample and qualitative findings but omits the exact efficiency percentage and satisfaction score.) |
| A6 | other | A teaching case further illustrates how the system can be embedded into digital art education. |  |  |  |  |  |  (note: Describes a teaching case included in the paper.) |
| A7 | implication | The results suggest that the proposed system can be widely applied to illustration, game art, and visual effects production, lowering the entry barrier and providing efficient, personalized assistance for creators. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “Experiments show that the system supports precise transfer for 15 predefined artistic styles, with an average generation time of 0.78 s for 1024 ×1024 images and a style-transfer match rate of 93.1%.” — The record confirms the average generation time of 0.78 s for 1024x1024 images and the style-transfer match rate of 93.1%, but does not contain the number 15 for predefined artistic styles.
- **A5** (partial): “In a mixed user study with 86 professional creators and 152 general users, the system improves creation efficiency by 51.4% compared with traditional tools, and yields a mean satisfaction score of 88.6/100.” — The record confirms the sample sizes (86 professionals, 152 general users) in the task descriptions and the mean satisfaction score of 88.6 out of 100, but it lacks the 51.4% figure for improvement in creation efficiency, instead reporting a 34.4% relative reduction in time to a usable draft.

## Main estimates no claim rests on

- est_E8_1: In System Benchmarking, Proposed system versus Traditional toolchain on Mean Quality. — None (Table 3, col Mean Quality (1–5), row Traditional toolchain)
- est_E9_1: In System Benchmarking, Proposed system versus Stable Diffusion baseline on Mean Quality. — None (Table 3, col Mean Quality (1–5), row Stable Diffusion baseline)
- est_E10_1: In System Benchmarking, Proposed system versus SDXL-like heavy model on Mean Quality. — None (Table 3, col Mean Quality (1–5), row SDXL-like heavy model)
- est_E20_1: In User Study (Pooled), Proposed System versus Baseline Tools on Number of iterations. — +76.1% (Table 4, col Relative Change, row Number of iterations)
- est_E22_1: In User Study (Pooled), Proposed System versus Baseline Tools on Perceived control over style. — +35.5% (Table 4, col Relative Change, row Perceived control over style (1–5))
- est_E23_1: In User Study (Pooled), Proposed System versus Baseline Tools on Perceived learning, for students only. — +26.5% (Table 4, col Relative Change, row Perceived learning (students only))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E1_1 | main | In System Benchmarking, Proposed system versus Traditional toolchain on Avg. Time per 1024 × 1024. |  | A4 |
| est_E2_1 | main | In System Benchmarking, Proposed system versus Stable Diffusion baseline on Avg. Time per 1024 × 1024. |  | A4 |
| est_E3_1 | main | In System Benchmarking, Proposed system versus SDXL-like heavy model on Avg. Time per 1024 × 1024. |  | A4 |
| est_E4_1 | main | In System Benchmarking, Proposed system versus Stable Diffusion baseline on Style Match. |  | A4 |
| est_E5_1 | main | In System Benchmarking, Proposed system versus SDXL-like heavy model on Style Match. |  | A4 |
| est_E19_1 | main | In User Study (Pooled), Proposed System versus Baseline Tools on Time to usable draft. | −34.4% | A5 |
| est_E21_1 | main | In User Study (Pooled), Proposed System versus Baseline Tools on Satisfaction. | +21.2% | A5 |
