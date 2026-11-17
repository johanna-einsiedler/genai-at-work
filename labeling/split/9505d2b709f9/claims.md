# The abstract's claims — Scaling Laws for Economic Productivity: Experimental Evidence in LLM-Assisted Consulting, Data Analyst, and Management Tasks (9505d2b709f9)

Two calls run 2026-11-17 12:55 with gemini-3.1-pro-preview, prompt version de773e57b5; 13,099 input and 4,879 output tokens, about $0.08. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–4 (6,015 characters, ending at heading: 2 Related Literature), 35 sentences.

5 sentences, 2 results: 1 with a number, 1 without (1 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 0 consistent, 1 partial, 0 none; 6/11 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | This paper derives “Scaling Laws for Economic Impacts”- empirical relationships between the training compute of Large Language Models (LLMs) and professional productivity. |  |  |  |  |  |  |
| A2 | method | In a preregistered experiment, over 500 consultants, data analysts, and managers completed professional tasks using one of 13 LLMs. | 500, one, 13 |  |  |  |  |  |
| A3 | result | We find that each year of model progress reduced task time by 8%, with 56% of gains driven by increased compute and 44% by algorithmic progress. | 8%, 56%, 44% | I14 (p. 2): “First, we identify a robust ”calendar-time” scaling effect—which captures the aggregate of both factors—where each year of frontier model progress is associated with an 8% reduction in task completion time (p <0.05).” I16 (p. 2): “When decomposing these gains, we find that approximately 44% of the observed improvement is attributable to algorithmic progress over time, while the remainder is driven 2” | est_15_3 | partial | 8% (abstract): exact in est_15_3.effect_reported; 56% (abstract): not printed; 44% (abstract): not printed; 8% (I14): exact in est_15_3.effect_reported; 0.05 (I14): not printed; 44% (I16): not printed; 2 (I16): not printed | est_15_3 exactly matches the 8% reduction in task time, but the record lacks estimates for the 56% and 44% breakdown of gains into compute and algorithmic progress. (note: I16 implies the 56% as 'the remainder'.) |
| A4 | result | However, productivity gains were significantly larger for non-agentic analytical tasks compared to agentic workflows requiring tool use. |  | I20 (p. 3): “However, we uncover significant heterogeneities in these gains across task types.” I21 (p. 3): “While AI assistance delivered total earnings gains of$1.58 per minute on non-agentic, analytical tasks, the gain fell to just$0.34 per minute for ”agentic” tasks requiring multi-step interactions with external tools—a disparity significant at the 5% level (p= 0.043).” | est_10_1, est_11_2, est_12_1 | exact | 1.58 (I21): exact in est_11_2.effect_reported; 0.34 (I21): exact in est_12_1.effect_reported; 5% (I21): exact in est_10_1.text_quote; 0.043 (I21): exact in est_10_1.text_quote | The introduction sentences state Total Earnings Per Minute gains of $1.58 for non-agentic tasks and $0.34 for agentic tasks, which exactly match est_11_2 and est_12_1 respectively, with est_10_1 confirming the significant disparity. |
| A5 | implication | These findings suggest continued model scaling could boost U.S. productivity by approximately 20% over the next decade. | 20% |  |  |  |  |  |

## Claims the record does not back in full

- **A3** (partial): “We find that each year of model progress reduced task time by 8%, with 56% of gains driven by increased compute and 44% by algorithmic progress.” — est_15_3 exactly matches the 8% reduction in task time, but the record lacks estimates for the 56% and 44% breakdown of gains into compute and algorithmic progress.

## Main estimates no claim rests on

- est_1_1: In T1, T1 versus C on EPM, for Full sample. — 0.558*** (Table 1, col (2) EPM, row Bot Dummy)
- est_2_1: In T1, T1 versus C on Grade, for Full sample. — 0.595*** (Table 2, col (2) Grade, row Bot Dummy)
- est_3_1: In T1, T1 versus C on TEPM, for Full sample. — 1.060*** (Table 3, col (2) TEPM, row Bot Dummy)
- est_4_1: In T1, T1 versus C on EPM, for Non-agentic vs Agentic tasks. — -0.654** (Table 4, col (1) EPM ($/min), row Bot Dummy×Agentic)
- est_5_1: In T1, T1 versus C on EPM, for Non-agentic tasks. — 0.832*** (Table 4, col (1) EPM ($/min), row Bot Dummy)
- est_6_1: In T1, T1 versus C on EPM, for Agentic tasks. — $0.18 (text)
- est_7_1: In T1, T1 versus C on Grade, for Non-agentic vs Agentic tasks. — -0.553 (Table 5, col (1) Grade (0–7), row Bot Dummy×Agentic)
- est_8_1: In T1, T1 versus C on Grade, for Non-agentic tasks. — 0.824*** (Table 5, col (1) Grade (0–7), row Bot Dummy)
- est_9_1: In T1, T1 versus C on Grade, for Agentic tasks. — 0.27 (text)
- est_11_1: In T1, T1 versus C on TEPM, for Non-agentic tasks. — 1.576*** (Table 6, col (1) TEPM ($/min), row Bot Dummy)
- est_13_1: In T1, T1 versus C on Time Taken, for Full sample. — -143.47 (Table 7, col (2) Time (seconds), row Bot Dummy)
- est_14_1: In T1, T1 versus C on Time Taken, for Non-agentic vs Agentic tasks. — 66.83 (Table 8, col (1) Time (seconds), row Bot Dummy×Agentic)
- est_15_1: In T1, T1 versus C on Time Taken, for Full sample. — -0.0069** (Table 9, col (2) Log Time, row Months since Nov 2022)
- est_16_1: In T1, T1 versus C on Time Taken, for Consultants. — 15% (Figure A2, row Consultants)
- est_17_1: In T1, T1 versus C on Time Taken, for Data Analysts. — 8% (Figure A2, row Data Analysts)
- est_18_1: In T1, T1 versus C on Time Taken, for Managers. — 4% (Figure A2, row Managers)
- est_19_1: In T1, T1 versus C on EPM, for Full sample. — 0.0194*** (Table 10, col (1) EPM ($/min), row Months since Nov 2022)
- est_20_1: In T1, T1 versus C on TEPM, for Full sample. — 0.0365*** (Table 11, col (1) TEPM ($/min), row Months since Nov 2022)
- est_21_1: In T1, T1 versus C on Time Taken, for Non-agentic tasks. — -0.0092** (Table 16, col (2) Log Time, row Months since Nov 2022)
- est_22_1: In T1, T1 versus C on Time Taken, for Agentic tasks. — -0.0084 (Table 17, col (2) Log Time, row Months since Nov 2022)
- est_23_1: In T1, T1 versus C on EPM, for Non-agentic tasks. — 0.0323*** (Table 20, col (2) EPM ($/min), row Months since Nov 2022)
- est_24_1: In T1, T1 versus C on EPM, for Agentic tasks. — 0.0108 (Table 21, col (2) EPM ($/min), row Months since Nov 2022)
- est_25_1: In T1, T1 versus C on TEPM, for Non-agentic tasks. — 0.0595*** (Table 24, col (2) TEPM ($/min), row Months since Nov 2022)
- est_26_1: In T1, T1 versus C on TEPM, for Agentic tasks. — 0.0177 (Table 25, col (2) TEPM ($/min), row Months since Nov 2022)
- est_27_1: In T1, T1 versus C on Grade, for Non-agentic tasks. — 0.0320*** (Table 28, col (1) Non-agentic, row Months since Nov 2022)
- est_28_1: In T1, T1 versus C on Grade, for Agentic tasks. — 0.0042 (Table 28, col (2) Agentic, row Months since Nov 2022)
- est_29_1: In T1, T2 versus C2 on Time Taken, for Full sample. — -0.0608 (Table 12, col (2) Log Time, row Log training compute)
- est_30_1: In T1, T2 versus C2 on Time Taken, for Consultants. — 0.0564 (Table 13, col (1) Consultants, row Log training compute)
- est_31_1: In T1, T2 versus C2 on Time Taken, for Data Analysts. — -0.0959 (Table 13, col (2) Data Analysts, row Log training compute)
- est_32_1: In T1, T2 versus C2 on Time Taken, for Managers. — -0.0963 (Table 13, col (3) Managers, row Log training compute)
- est_33_1: In T1, T2 versus C2 on EPM, for Full sample. — 0.1213 (Table 14, col (2) EPM ($/min), row Log training compute)
- est_34_1: In T1, T2 versus C2 on TEPM, for Full sample. — 0.2211 (Table 15, col (2) TEPM ($/min), row Log training compute)
- est_35_1: In T1, T2 versus C2 on Time Taken, for Non-agentic tasks. — -0.0097 (Table 18, col (2) Log Time, row Log training compute)
- est_36_1: In T1, T2 versus C2 on Time Taken, for Agentic tasks. — -0.0726 (Table 19, col (2) Log Time, row Log training compute)
- est_37_1: In T1, T2 versus C2 on EPM, for Non-agentic tasks. — -0.0082 (Table 22, col (2) EPM ($/min), row Log training compute)
- est_38_1: In T1, T2 versus C2 on EPM, for Agentic tasks. — 0.1353 (Table 23, col (2) EPM ($/min), row Log training compute)
- est_39_1: In T1, T2 versus C2 on TEPM, for Non-agentic tasks. — 0.0707 (Table 26, col (2) TEPM ($/min), row Log training compute)
- est_40_1: In T1, T2 versus C2 on TEPM, for Agentic tasks. — 0.1772 (Table 27, col (2) TEPM ($/min), row Log training compute)
- est_41_1: In T1, T2 versus C2 on Grade, for Non-agentic tasks. — -0.0302 (Table 29, col (1) Non-agentic, row Log training compute)
- est_42_1: In T1, T2 versus C2 on Grade, for Agentic tasks. — -0.0151 (Table 29, col (2) Agentic, row Log training compute)
- est_43_1: In T1, T3 versus C3 on Grade, for Non-agentic tasks. — 0.513*** (Table 30, col (1) Grade (0–7), row Log training compute)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_15_3 | supporting | In T1, T1 versus C on Time Taken, for Full sample. | -8% | A3 |
| est_10_1 | main | In T1, T1 versus C on TEPM, for Non-agentic vs Agentic tasks. | -1.232** | A4 |
| est_11_2 | supporting | In T1, T1 versus C on TEPM, for Non-agentic tasks. | 1.58 | A4 |
| est_12_1 | main | In T1, T1 versus C on TEPM, for Agentic tasks. | 0.34 | A4 |
