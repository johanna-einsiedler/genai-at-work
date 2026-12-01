# The abstract's claims — Scaling Laws for Economic Productivity: Experimental Evidence in LLM-Assisted Consulting, Data Analyst, and Management Tasks (9505d2b709f9)

Two calls run 2026-11-30 23:28 with gemini-3.1-pro-preview, prompt version de773e57b5; 14,912 input and 4,631 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–4 (6,015 characters, ending at heading: 2 Related Literature), 35 sentences.

5 sentences, 2 results: 1 with a number, 1 without (1 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 0 consistent, 1 partial, 0 none; 6/11 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | This paper derives “Scaling Laws for Economic Impacts”- empirical relationships between the training compute of Large Language Models (LLMs) and professional productivity. |  |  |  |  |  |  |
| A2 | method | In a preregistered experiment, over 500 consultants, data analysts, and managers completed professional tasks using one of 13 LLMs. | 500, one, 13 |  |  |  |  |  |
| A3 | result | We find that each year of model progress reduced task time by 8%, with 56% of gains driven by increased compute and 44% by algorithmic progress. | 8%, 56%, 44% | I14 (p. 2): “First, we identify a robust ”calendar-time” scaling effect—which captures the aggregate of both factors—where each year of frontier model progress is associated with an 8% reduction in task completion time (p <0.05).” I16 (p. 2): “When decomposing these gains, we find that approximately 44% of the observed improvement is attributable to algorithmic progress over time, while the remainder is driven 2” | E16_supp2 | partial | 8% (abstract): exact in E16_supp2.effect_reported; 56% (abstract): not printed; 44% (abstract): not printed; 8% (I14): exact in E16_supp2.effect_reported; 0.05 (I14): not printed; 44% (I16): not printed; 2 (I16): not printed | The record contains the 8% reduction in task time per year, but lacks estimates decomposing the gains into 56% from increased compute and 44% from algorithmic progress. (note: I16 implies the 56% as 'the remainder'.) |
| A4 | result | However, productivity gains were significantly larger for non-agentic analytical tasks compared to agentic workflows requiring tool use. |  | I20 (p. 3): “However, we uncover significant heterogeneities in these gains across task types.” I21 (p. 3): “While AI assistance delivered total earnings gains of$1.58 per minute on non-agentic, analytical tasks, the gain fell to just$0.34 per minute for ”agentic” tasks requiring multi-step interactions with external tools—a disparity significant at the 5% level (p= 0.043).” | E11_supp1, E12_main, E13_main | exact | 1.58 (I21): exact in E11_supp1.effect_reported; 0.34 (I21): exact in E12_main.effect_reported; 5% (I21): exact in E13_main.text_quote; 0.043 (I21): exact in E13_main.p_value | 1.58 in E11_supp1, 0.34 in E12_main, and the p-value 0.043 in E13_main. |
| A5 | implication | These findings suggest continued model scaling could boost U.S. productivity by approximately 20% over the next decade. | 20% |  |  |  |  |  |

## Claims the record does not back in full

- **A3** (partial): “We find that each year of model progress reduced task time by 8%, with 56% of gains driven by increased compute and 44% by algorithmic progress.” — The record contains the 8% reduction in task time per year, but lacks estimates decomposing the gains into 56% from increased compute and 44% from algorithmic progress.

## Main estimates no claim rests on

- E1_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute. — 0.558*** (Table 1, col (2) EPM, row Bot Dummy)
- E2_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality. — 0.595*** (Table 2, col (2) Grade, row Bot Dummy)
- E3_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earnings Per Minute. — 1.060*** (Table 3, col (2) TEPM, row Bot Dummy)
- E4_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Time Taken. — -143.47 (Table 7, col (2) Time (seconds), row Bot Dummy)
- E5_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute, for Non-agentic tasks. — 0.832*** (Table 4, col (1) EPM ($/min), row Bot Dummy)
- E6_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute, for Agentic tasks. — $0.18 (text)
- E7_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute, for Agentic vs non-agentic tasks. — -0.654** (Table 4, col (1) EPM ($/min), row Bot Dummy×Agentic)
- E8_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality, for Non-agentic tasks. — 0.824*** (Table 5, col (1) Grade (0–7), row Bot Dummy)
- E9_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality, for Agentic tasks. — 0.27 (text)
- E10_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality, for Agentic vs non-agentic tasks. — -0.553 (Table 5, col (1) Grade (0–7), row Bot Dummy×Agentic)
- E11_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earnings Per Minute, for Non-agentic tasks. — 1.576*** (Table 6, col (1) TEPM ($/min), row Bot Dummy)
- E14_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Time Taken, for Non-agentic tasks. — -171.45 (Table 8, col (1) Time (seconds), row Bot Dummy)
- E15_main: In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Time Taken, for Agentic vs non-agentic tasks. — 66.83 (Table 8, col (1) Time (seconds), row Bot Dummy×Agentic)
- E16_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken. — -0.0069** (Table 9, col (2) Log Time, row Months since Nov 2022)
- E17_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Consultants. — 15% (Figure A2)
- E18_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Data Analysts. — 8% (Figure A2)
- E19_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Managers. — 4% (Figure A2)
- E20_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Earnings Per Minute. — 0.0194*** (Table 10, col (1) EPM ($/min), row Months since Nov 2022)
- E21_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Total Earnings Per Minute. — 0.0365*** (Table 11, col (1) TEPM ($/min), row Months since Nov 2022)
- E22_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Non-agentic tasks. — -0.0095** (Table 16, col (1) Log Time, row Months since Nov 2022)
- E23_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Agentic tasks. — -0.0041 (Table 17, col (1) Log Time, row Months since Nov 2022)
- E24_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Earnings Per Minute, for Non-agentic tasks. — 0.0280*** (Table 20, col (1) EPM ($/min), row Months since Nov 2022)
- E25_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Earnings Per Minute, for Agentic tasks. — 0.0070 (Table 21, col (1) EPM ($/min), row Months since Nov 2022)
- E26_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Total Earnings Per Minute, for Non-agentic tasks. — 0.0541*** (Table 24, col (1) TEPM ($/min), row Months since Nov 2022)
- E27_main: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Total Earnings Per Minute, for Agentic tasks. — 0.0112 (Table 25, col (1) TEPM ($/min), row Months since Nov 2022)
- E28_T28_C1: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Output Quality, for Non-agentic tasks. — 0.0320*** (Table 28, col (1) Non-agentic, row Months since Nov 2022)
- E29_T28_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Output Quality, for Agentic tasks. — 0.0042 (Table 28, col (2) Agentic, row Months since Nov 2022)
- E30_T12_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken. — -0.0608 (Table 12, col (2) Log Time, row Log training compute)
- E31_T13_C1: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Consultants. — 0.0564 (Table 13, col (1) Consultants, row Log training compute)
- E32_T13_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Data Analysts. — -0.0959 (Table 13, col (2) Data Analysts, row Log training compute)
- E33_T13_C3: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Managers. — -0.0963 (Table 13, col (3) Managers, row Log training compute)
- E34_T14_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Earnings Per Minute. — 0.1213 (Table 14, col (2) EPM ($/min), row Log training compute)
- E35_T15_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Total Earnings Per Minute. — 0.2211 (Table 15, col (2) TEPM ($/min), row Log training compute)
- E36_T18_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Non-agentic tasks. — -0.0097 (Table 18, col (2) Log Time, row Log training compute)
- E37_T19_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Agentic tasks. — -0.0726 (Table 19, col (2) Log Time, row Log training compute)
- E38_T22_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Earnings Per Minute, for Non-agentic tasks. — -0.0082 (Table 22, col (2) EPM ($/min), row Log training compute)
- E39_T23_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Earnings Per Minute, for Agentic tasks. — 0.1353 (Table 23, col (2) EPM ($/min), row Log training compute)
- E40_T26_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Total Earnings Per Minute, for Non-agentic tasks. — 0.0707 (Table 26, col (2) TEPM ($/min), row Log training compute)
- E41_T27_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Total Earnings Per Minute, for Agentic tasks. — 0.1772 (Table 27, col (2) TEPM ($/min), row Log training compute)
- E42_T29_C1: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Output Quality, for Non-agentic tasks. — -0.0302 (Table 29, col (1) Non-agentic, row Log training compute)
- E43_T29_C2: In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Output Quality, for Agentic tasks. — -0.0151 (Table 29, col (2) Agentic, row Log training compute)
- E44_T30_C1: In AI-only non-agentic tasks, Advanced AI model versus Baseline AI model on Output Quality. — 0.513*** (Table 30, col (1) Grade (0–7), row Log training compute)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E16_supp2 | supporting | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken. | 8% | A3 |
| E11_supp1 | supporting | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earn | 1.58 | A4 |
| E12_main | main | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earn | 0.34 | A4 |
| E13_main | main | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earn | -1.232** | A4 |
