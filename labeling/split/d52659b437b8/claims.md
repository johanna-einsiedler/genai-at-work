# The abstract's claims — Scaling Laws for Economic Productivity: Experimental Evidence in LLM-Assisted Translation (d52659b437b8)

Two calls run 2026-11-17 13:12 with gemini-3.1-pro-preview, prompt version de773e57b5; 6,561 input and 7,518 output tokens, about $0.10. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–5 (8,321 characters, ending at heading: 2 Experimental Design), 53 sentences.

5 sentences, 2 results: 2 with a number, 0 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 0 none; 17/20 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | This paper derives ”scaling laws”—empirical relationship s between the training compute of Large Language Models (LLMs) and the ir performance—for economic outcomes. |  |  |  |  |  |  |
| A2 | method | In a preregistered online experiment, 300 professional translators completed 1,800 tasks u sing one of 13 LLMs (or a control). | 300, 1,800, one, 13 |  |  |  |  |  |
| A3 | result | A tenfold increase in model compute im proved task completion speed by 12.3%, grades by 0.18 standard devi ations, and earnings per minute by 16.1%. | tenfold, 12.3%, 0.18, 16.1% | I14 (p. 2): “For every 10x increase in model training co mpute, translator’s managed to complete a task 12.3% quicker (p=0.001).” I17 (p. 2): “For every 10x increase in model compute grades improved by 0.25 points on a 7-point scale or by 0.18 standard deviations (p=0.000).” I18 (p. 2): “This means that the tran slator’s overall productivity improvements (measured in earnings per minut e, inclusive of bonuses) was even greater than the reduction in time taken alone with a 16.1% increase in earnings per 10x increase in model compute or a 29 .7% increase per ‘GPT-jump’ (p=0.001).” | est_3_1, est_3_3, est_5_1, est_5_2, est_5_3, est_6_1, est_6_3 | partial | 12.3% (abstract): exact in est_3_1.text_quote; 0.18 (abstract): exact in est_5_3.effect_reported; 16.1% (abstract): exact in est_6_3.effect_reported; 10 (I14): exact in est_3_1.text_quote; 12.3% (I14): exact in est_3_1.text_quote; 0.001 (I14): exact in est_3_1.p_value; 10 (I17): exact in est_3_1.text_quote; 0.25 (I17): exact in est_5_1.text_quote; 7 (I17): exact in est_5_1.text_quote; 0.18 (I17): exact in est_5_3.effect_reported; 0.000 (I17): exact in est_5_1.p_value; 16.1% (I18): exact in est_6_3.effect_reported; 10 (I18): exact in est_3_1.text_quote; 29 (I18): not printed; 0.001 (I18): exact in est_3_1.p_value | The record prints the 12.3%, 0.18 SDs, and 16.1% effects stated in the abstract, but lacks the 29.7% increase and exactly 0.25 points mentioned in the introduction. |
| A4 | result | Gains were four times large r for lower-skilled workers. | four | I22 (p. 3): “Those with ‘high-s kill’ reduced their time taken per task by 4.9% whilst those with ‘low-skill’ saw a more than 4x larger reduction of 21.1% (p=0.017).” | est_7_3, est_8_1, est_9_1 | partial | four (abstract): not printed; 4.9% (I22): exact in est_7_3.effect_reported; 4 (I22): not printed; 21.1% (I22): exact in est_8_1.effect_reported; 0.017 (I22): exact in est_9_1.p_value | The record prints the 4.9% and 21.1% reductions for high- and low-skill workers, but the fourfold ratio stated in the abstract and introduction is a computed comparison not printed in any estimate. |
| A5 | implication | These ﬁndings suggest continued mo del scaling could boost U.S. productivity by at least 6.9% over the next d ecade. | 6.9% |  |  |  |  |  |

## Claims the record does not back in full

- **A3** (partial): “A tenfold increase in model compute im proved task completion speed by 12.3%, grades by 0.18 standard devi ations, and earnings per minute by 16.1%.” — The record prints the 12.3%, 0.18 SDs, and 16.1% effects stated in the abstract, but lacks the 29.7% increase and exactly 0.25 points mentioned in the introduction.
- **A4** (partial): “Gains were four times large r for lower-skilled workers.” — The record prints the 4.9% and 21.1% reductions for high- and low-skill workers, but the fourfold ratio stated in the abstract and introduction is a computed comparison not printed in any estimate.

## Main estimates no claim rests on

- est_1_1: In Five translation tasks, Treatment (Any AI) versus Control (No AI) on Time taken, for full sample — -186.8728 (Table 2, col (1) Time, row AI)
- est_2_1: In Five translation tasks, Treatment (Any AI) versus Control (No AI) on Quality grade, for full sample — 0.2038 (Table 2, col (1) Grade, row AI)
- est_4_1: In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken (log), for full sample — -0.0956 (Table 3, col (3) Time (log), row Training Compute (log))
- est_7_1: In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for high-skill — -20.845 (Table 1, col (1) Coeﬃcient, row logmodelcompute)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_3_1 | main | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for full sample | -51.35 | A3 |
| est_3_3 | supporting | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for full sample | 12.3% | A3 |
| est_5_1 | main | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Quality grade, for full sample | 0.2584 | A3 |
| est_5_2 | supporting | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Quality grade, for full sample | 0.2510 | A3 |
| est_5_3 | supporting | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Quality grade, for full sample | 0.18 | A3 |
| est_6_1 | main | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Earnings per minute, for full sample | 0.1921 | A3 |
| est_6_3 | supporting | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Earnings per minute, for full sample | 16.1% | A3 |
| est_7_3 | supporting | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for high-skill | 4.9% | A4 |
| est_8_1 | main | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for low-skill | 21.1% | A4 |
| est_9_1 | main | In Five translation tasks, Higher Compute AI versus Lower Compute AI on Time taken, for high-skill vs low-skill | -69.399** | A4 |
