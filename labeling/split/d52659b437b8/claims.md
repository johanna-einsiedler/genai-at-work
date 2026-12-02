# The abstract's claims — Scaling Laws for Economic Productivity: Experimental Evidence in LLM-Assisted Translation (d52659b437b8)

Two calls run 2026-11-30 23:31 with gemini-3.1-pro-preview, prompt version de773e57b5; 7,317 input and 4,440 output tokens, about $0.07. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–5 (8,321 characters, ending at heading: 2 Experimental Design), 53 sentences.

5 sentences, 2 results: 2 with a number, 0 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 2 exact, 0 consistent, 0 partial, 0 none; 13/20 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | This paper derives ”scaling laws”—empirical relationship s between the training compute of Large Language Models (LLMs) and the ir performance—for economic outcomes. |  |  |  |  |  |  |
| A2 | method | In a preregistered online experiment, 300 professional translators completed 1,800 tasks u sing one of 13 LLMs (or a control). | 300, 1,800, one, 13 |  |  |  |  |  |
| A3 | result | A tenfold increase in model compute im proved task completion speed by 12.3%, grades by 0.18 standard devi ations, and earnings per minute by 16.1%. | tenfold, 12.3%, 0.18, 16.1% | I14 (p. 2): “For every 10x increase in model training co mpute, translator’s managed to complete a task 12.3% quicker (p=0.001).” I17 (p. 2): “For every 10x increase in model compute grades improved by 0.25 points on a 7-point scale or by 0.18 standard deviations (p=0.000).” I18 (p. 2): “This means that the tran slator’s overall productivity improvements (measured in earnings per minut e, inclusive of bonuses) was even greater than the reduction in time taken alone with a 16.1% increase in earnings per 10x increase in model compute or a 29 .7% increase per ‘GPT-jump’ (p=0.001).” | est_E3_5, est_E4_3, est_E5_3 | exact | 12.3% (abstract): exact in est_E3_5.effect_reported; 0.18 (abstract): exact in est_E4_3.effect_reported; 16.1% (abstract): exact in est_E5_3.effect_reported; 10 (I14): exact in est_E5_3.quote; 12.3% (I14): exact in est_E3_5.effect_reported; 0.001 (I14): exact in est_E3_5.quote; 10 (I17): exact in est_E5_3.quote; 0.25 (I17): not printed; 7 (I17): not printed; 0.18 (I17): exact in est_E4_3.effect_reported; 0.000 (I17): not printed; 16.1% (I18): exact in est_E5_3.effect_reported; 10 (I18): exact in est_E5_3.quote; 29 (I18): not printed; 0.001 (I18): exact in est_E3_5.quote | 12.3% in est_E3_5, 0.18 SDs in est_E4_3, and 16.1% in est_E5_3 |
| A4 | result | Gains were four times large r for lower-skilled workers. | four | I22 (p. 3): “Those with ‘high-s kill’ reduced their time taken per task by 4.9% whilst those with ‘low-skill’ saw a more than 4x larger reduction of 21.1% (p=0.017).” | est_E6_3, est_E7_1 | exact | four (abstract): not printed; 4.9% (I22): exact in est_E6_3.effect_reported; 4 (I22): not printed; 21.1% (I22): exact in est_E7_1.effect_reported; 0.017 (I22): not printed | 4.9% in est_E6_3 and 21.1% in est_E7_1 |
| A5 | implication | These ﬁndings suggest continued mo del scaling could boost U.S. productivity by at least 6.9% over the next d ecade. | 6.9% |  |  |  |  |  |

## Main estimates no claim rests on

- est_E1_1: In T1, Any AI versus Control on Time taken. — -186.8728 (Table 2, col (1) Time, row AI)
- est_E2_1: In T1, Any AI versus Control on Quality. — 0.2038 (Table 2, col (1) Grade, row AI)
- est_E3_1: In T1, AI (10x Compute) versus AI Reference (Base Compute) on Time taken. — -51.35 (Table 3, col (1) Time, row Training Compute (log))
- est_E4_1: In T1, AI (10x Compute) versus AI Reference (Base Compute) on Quality. — 0.2584 (Table 4, col (1) Grade, row logmodelcompute)
- est_E5_1: In T1, AI (10x Compute) versus AI Reference (Base Compute) on Earnings per minute. — 0.1921 (Table 5, col (1) Total epm, row logmodelcompute)
- est_E6_1: In T1, AI (10x Compute) versus AI Reference (Base Compute) on Time taken, for high-skill. — -20.845 (Table 1, col (1) Coeﬃcient, row logmodelcompute)
- est_E8_1: In T1, AI (10x Compute) versus AI Reference (Base Compute) on Time taken, for low-skill vs high-skill. — -69.399** (Table 1, col (1) Coeﬃcient, row Skill logmodelcompute)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E3_5 | supporting | In T1, AI (10x Compute) versus AI Reference (Base Compute) on Time taken. | 12.3 | A3 |
| est_E4_3 | supporting | In T1, AI (10x Compute) versus AI Reference (Base Compute) on Quality. | 0.18 | A3 |
| est_E5_3 | supporting | In T1, AI (10x Compute) versus AI Reference (Base Compute) on Earnings per minute. | 16.1 | A3 |
| est_E6_3 | supporting | In T1, AI (10x Compute) versus AI Reference (Base Compute) on Time taken, for high-skill. | 4.9 | A4 |
| est_E7_1 | main | In T1, AI (10x Compute) versus AI Reference (Base Compute) on Time taken, for low-skill. | 21.1 | A4 |
