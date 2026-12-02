# The abstract's claims — Generative AI as a Global Productivity Equalizer: Evidence from Cross-Country Experiments (97ec52b42321)

Two calls run 2026-11-30 23:28 with gemini-3.1-pro-preview, prompt version de773e57b5; 9,707 input and 8,424 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–4 (4,827 characters, ending at heading: 2 Conceptual Framework: GenAI and Global), 38 sentences.

7 sentences, 3 results: 2 with a number, 1 without (0 given one by the introduction); 3 restated in the introduction. Against the record: 1 exact, 1 consistent, 1 partial, 0 none; 10/11 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We study how generative AI affects cross-country productivity differences in knowledge work using randomized experiments with 783 participants from the United States and South Africa. | 783 |  |  |  |  |  |
| A2 | method | Workers completed professional tasks with or without AI assistance, with outputs evaluated by blinded human raters and a calibrated NLP model. |  |  |  |  |  |  |
| A3 | result | Three key findings emerge: First, AI significantly improves performance across all participants (+14.6 points on a 100-point scale, p < 0.001) but yields larger gains for South African workers (+17.4) than for US workers (+11.9), statistically eliminating the pre-existing 11.3-point productivity gap. | +14.6, +17.4, +11.9, 11.3-point | I10 (p. 2): “First, GenAI significantly improves performance for all participants but delivers disproportionately large gains for workers from South Africa.” I11 (p. 2): “Without AI assistance, South African workers score 11.3 points below their U.S. counterparts on a 100-point quality scale.” I12 (p. 2): “With GenAI access, this gap narrows to just 5.8 points and becomes statistically indistinguishable in blinded evaluations.” | E1_main, E8_main, E9_main, E10_main | partial | 14.6 (abstract): exact in E1_main.effect_reported; 17.4 (abstract): exact in E1_main.ci_high; 11.9 (abstract): exact in E1_main.ci_low; 11.3 (abstract): exact in E9_main.sd_ref; 11.3 (I11): exact in E9_main.sd_ref; 100 (I11): exact in E1_main.quote; 5.8 (I12): not printed | The record provides the treatment effects of +14.6 (E1_main), +11.9 (E8_main), and +17.4 (E9_main), but the baseline 11.3-point gap and the narrowed 5.8-point gap are computed quantities derived from subgroup means, not printed as standalone estimates. |
| A4 | result | Second, AI disproportionately benefits workers in the lowest performance quartile (+18.5 points) compared to the highest quartile (+8.2 points), compressing the productivity distribution. | +18.5, +8.2 | I13 (p. 2): “Second, GenAI compresses the productivity distribution by elevating lower-performing workers more than higher performers.” I14 (p. 2): “Participants in the lowest baseline performance quartile gain 18.5 points from AI assistance, compared to only 8.2 points for those in the highest quartile.” | E26_text, E29_text | exact | 18.5 (abstract): exact in E26_text.effect_reported; 8.2 (abstract): exact in E26_text.quote; 18.5 (I14): exact in E26_text.effect_reported; 8.2 (I14): exact in E26_text.quote | The stated numbers exactly match the treatment effects on the composite score for the lowest quartile (+18.5 in E26_text) and the highest quartile (+8.2 in E29_text). |
| A5 | result | Third, despite substantial objective improvements, workers show no increase in confidence or perceived task mastery, revealing a metacognitive disconnect between actual and self-assessed performance. |  | I15 (p. 2): “Third, despite substantial objective improvements, workers show no corresponding increase in confidence or perceived task mastery, revealing a systematic disconnect between actual and self-assessed performance.” | E1_main, E6_main, E7_main | consistent |  |  |
| A6 | implication | These patterns suggest generative AI functions as a global productivity equalizer, reducing performance differentials and cross-border coordination frictions that traditionally segment service labor markets. |  |  |  |  |  |  |
| A7 | implication | The results challenge conventional skill-biased technological change models by demonstrating that AI can reduce rather than amplify international productivity inequality. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A3** (partial): “Three key findings emerge: First, AI significantly improves performance across all participants (+14.6 points on a 100-point scale, p < 0.001) but yields larger gains for South African workers (+17.4) than for US workers (+11.9), statistically eliminating the pre-existing 11.3-point productivity gap.” — The record provides the treatment effects of +14.6 (E1_main), +11.9 (E8_main), and +17.4 (E9_main), but the baseline 11.3-point gap and the narrowed 5.8-point gap are computed quantities derived from subgroup means, not printed as standalone estimates.

## Main estimates no claim rests on

- E2_main: In Experiment 1 tasks, GenAI versus Control on Email task score, for full sample — +14.5 (Table 2, col Diff., row Email task score)
- E3_main: In Experiment 1 tasks, GenAI versus Control on Creative task score, for full sample — +20.6 (Table 2, col Diff., row Creative task score)
- E4_main: In Experiment 1 tasks, GenAI versus Control on Data analysis score, for full sample — +8.7 (Table 2, col Diff., row Data analysis score)
- E5_main: In Experiment 1 tasks, GenAI versus Control on Task completion time, for full sample — -5.3 (Table 2, col Diff., row Task time (min))
- E11_main: In Experiment 1 tasks, GenAI versus Control on Email task score, for US Participants — +11.6*** (Table 3, col US Participants, row Email task score)
- E12_main: In Experiment 1 tasks, GenAI versus Control on Email task score, for SA Participants — +16.4*** (Table 3, col SA Participants, row Email task score)
- E13_main: In Experiment 1 tasks, GenAI versus Control on Email task score, for SA vs US Participants — +4.8* (Table 3, col Diff-in-Diff, row Email task score)
- E14_main: In Experiment 1 tasks, GenAI versus Control on Creative task score, for US Participants — +17.9*** (Table 3, col US Participants, row Creative task score)
- E15_main: In Experiment 1 tasks, GenAI versus Control on Creative task score, for SA Participants — +22.8*** (Table 3, col SA Participants, row Creative task score)
- E16_main: In Experiment 1 tasks, GenAI versus Control on Creative task score, for SA vs US Participants — +4.9 (Table 3, col Diff-in-Diff, row Creative task score)
- E17_main: In Experiment 1 tasks, GenAI versus Control on Data analysis score, for US Participants — +6.2* (Table 3, col US Participants, row Data analysis score)
- E18_main: In Experiment 1 tasks, GenAI versus Control on Data analysis score, for SA Participants — +13.1*** (Table 3, col SA Participants, row Data analysis score)
- E19_main: In Experiment 1 tasks, GenAI versus Control on Data analysis score, for SA vs US Participants — +6.9* (Table 3, col Diff-in-Diff, row Data analysis score)
- E20_main: In Experiment 1 tasks, GenAI versus Control on Task completion time, for US Participants — -5.6*** (Table 3, col US Participants, row Task completion time (min))
- E21_main: In Experiment 1 tasks, GenAI versus Control on Task completion time, for SA Participants — -5.2*** (Table 3, col SA Participants, row Task completion time (min))
- E22_main: In Experiment 1 tasks, GenAI versus Control on Task completion time, for SA vs US Participants — +0.4 (Table 3, col Diff-in-Diff, row Task completion time (min))
- E23_main: In Experiment 1 tasks, GenAI versus Control on Quality per Dollar Index (QDI), for US Participants — +0.21*** (Table 3, col US Participants, row QDI (quality per dollar))
- E24_main: In Experiment 1 tasks, GenAI versus Control on Quality per Dollar Index (QDI), for SA Participants — +0.62*** (Table 3, col SA Participants, row QDI (quality per dollar))
- E25_main: In Experiment 1 tasks, GenAI versus Control on Quality per Dollar Index (QDI), for SA vs US Participants — +0.41*** (Table 3, col Diff-in-Diff, row QDI (quality per dollar))
- E30_main: In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q1 — +15.3*** (Table 4, col US Participants, row Q1 (Lowest))
- E31_main: In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q1 — +21.7*** (Table 4, col SA Participants, row Q1 (Lowest))
- E32_main: In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q2 — +12.8*** (Table 4, col US Participants, row Q2)
- E33_main: In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q2 — +18.1*** (Table 4, col SA Participants, row Q2)
- E34_main: In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q3 — +10.1*** (Table 4, col US Participants, row Q3)
- E35_main: In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q3 — +14.7*** (Table 4, col SA Participants, row Q3)
- E36_main: In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q4 — +6.8* (Table 4, col US Participants, row Q4 (Highest))
- E37_main: In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q4 — +9.6** (Table 4, col SA Participants, row Q4 (Highest))
- E38_text: In Experiment 1 tasks, GenAI versus Control on Confidence rating, for SA Participants — +0 .3 (text)
- E39_main: In Experiment 2 tasks, GenAI versus Control on Administrative task – Correct, for full sample — +21.0 (Table 5, col Diff., row Administrative task – Correct (%))
- E40_main: In Experiment 2 tasks, GenAI versus Control on Administrative task – Partially, for full sample — -2.0 (Table 5, col Diff., row Administrative task – Partially (%))
- E41_main: In Experiment 2 tasks, GenAI versus Control on Administrative task – Incorrect, for full sample — -19.0 (Table 5, col Diff., row Administrative task – Incorrect (%))
- E42_main: In Experiment 2 tasks, GenAI versus Control on Cultural task – High comprehension, for full sample — +8.7 (Table 5, col Diff., row Cultural task – High comprehension (%))
- E43_main: In Experiment 2 tasks, GenAI versus Control on Cultural task – Moderate, for full sample — +6.8 (Table 5, col Diff., row Cultural task – Moderate (%))
- E44_main: In Experiment 2 tasks, GenAI versus Control on Cultural task – Low comprehension, for full sample — -15.5 (Table 5, col Diff., row Cultural task – Low comprehension (%))
- E45_main: In Experiment 2 tasks, GenAI versus Control on Administrative task – Correct, for SA vs US Participants — None (Table 5, col p-value, row Interaction (Country × Treatment))
- E46_main: In Experiment 2 tasks, GenAI versus Control on Cultural task – High comprehension, for SA vs US Participants — None (Table 5, col p-value, row Interaction (Country × Treatment))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_main | main | In Experiment 1 tasks, GenAI versus Control on Composite score, for full sample | +14.6 | A3, A5 |
| E8_main | main | In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants | +11.9*** | A3 |
| E9_main | main | In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants | +17.4*** | A3 |
| E10_main | main | In Experiment 1 tasks, GenAI versus Control on Composite score, for SA vs US Participants | +5.5* | A3 |
| E26_text | main | In Experiment 1 tasks, GenAI versus Control on Composite score, for Q1 (Lowest) | 18.5 | A4 |
| E29_text | main | In Experiment 1 tasks, GenAI versus Control on Composite score, for Q4 (Highest) | 8.2 | A4 |
| E6_main | main | In Experiment 1 tasks, GenAI versus Control on Confidence rating, for full sample | +0.2 | A5 |
| E7_main | main | In Experiment 1 tasks, GenAI versus Control on Perceived difficulty, for full sample | -0.1 | A5 |
