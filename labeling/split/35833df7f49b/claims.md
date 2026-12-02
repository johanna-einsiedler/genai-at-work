# The abstract's claims — The Value of AI-Generated Metadata for UGC Platforms: Evidence from a Large-scale Field Experiment (35833df7f49b)

Two calls run 2026-11-30 23:25 with gemini-3.1-pro-preview, prompt version de773e57b5; 20,171 input and 5,314 output tokens, about $0.10. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–6 (14,919 characters, ending at heading: 2. Literature Review), 99 sentences.

11 sentences, 7 results: 3 with a number, 4 without (1 given one by the introduction); 7 restated in the introduction. Against the record: 1 exact, 3 consistent, 3 partial, 0 none; 13/14 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | AI-generated content (AIGC), such as advertisement copy, product descriptions, and social media posts, is becoming ubiquitous in business practices. |  |  |  |  |  |  |
| A2 | background | However, the value of AI-generated metadata, such as title, remains unclear on user-generated content (UGC) platforms. |  |  |  |  |  |  |
| A3 | method | To address this gap, we conducted a largescale field experiment on a leading short-video platform in Asia to provide about 1 million users access to AI-generated titles for their uploaded videos. | 1 million |  |  |  |  |  |
| A4 | result | Our findings show that the provision of AI-generated titles significantly boosted content consumption, increasing valid watches by 1.6% and watch duration by 0.9%. | 1.6%, 0.9% | I56 (p. 4): “First, we find that access to AI-generated video titles significantly boosted video consumption, increasing valid watches9 by 1.6%, and watch duration by 0.9%.” | E1_T4_C1, E2_T4_C2 | exact | 1.6% (abstract): exact in E1_T4_C1.quote; 0.9% (abstract): exact in E2_T4_C2.quote; 1.6% (I56): exact in E1_T4_C1.quote; 0.9% (I56): exact in E2_T4_C2.quote | 0.016 and 0.009 log points in E1_T4_C1 and E2_T4_C2 match 1.6% and 0.9% |
| A5 | result | When producers adopted these titles, these increases jumped to 7.1% and 4.1% respectively. | 7.1%, 4.1% | I57 (p. 4): “When producers adopted these titles, the increase jumped to 7.1% and 4.1% respectively.” | E1_T8_C1, E2_T8_C2 | partial | 7.1% (abstract): exact in E1_T8_C1.quote; 4.1% (abstract): exact in E1_T8_C1.text_quote; 7.1% (I57): exact in E1_T8_C1.quote; 4.1% (I57): exact in E1_T8_C1.text_quote | The record prints the effects as 0.069 and 0.040 log points, which correspond to the computed 7.1% and 4.1% increases, but does not print these percentages. ⚑ every stated number printed, but not called exact |
| A6 | result | This viewershipboost effect was largely attributed to the use of this generative AI (GAI) tool increasing the likelihood of videos having a title by 41.4%. | 41.4% | I61 (p. 5): “5 due to reduced title sparsity on Platform A. We find that access to AI-generated titles increased the likelihood of a video having a title by 41.4% and tags by 72.4%.” | E3_T5_C1 | partial | 41.4% (abstract): exact in E3_T5_C1.text_quote; 5 (I61): exact in E3_T5_C1.text_quote; 41.4% (I61): exact in E3_T5_C1.text_quote; 72.4% (I61): not printed | The record prints a treatment effect of 0.244 on the presence of a title over a baseline of 0.59, not the computed 41.4% relative increase. |
| A7 | result | The effect was more pronounced for the groups more affected by metadata sparsity. |  | I62 (p. 5): “Third, AI-generated titles disproportionately benefited hedonic-content videos (e.g., personal vlogs) and low-skilled content producers more due to their originally sparse video titles.” | E7_T6_C1, E10_T6_C2, E13_T7_C1, E16_T7_C2 | consistent |  |  |
| A8 | result | Mechanism analysis revealed that AI-generated metadata improved user-video matching accuracy in the platform’s recommender system. |  | I71 (p. 5): “These findings confirm that AI-generated metadata indeed addressed sparse metadata issues, improved user-video matching accuracy, and ultimately drove higher video consumption and engagement.” | E17_T11_R1, E18_T11_R2, E19_T11_R3 | consistent |  |  |
| A9 | result | Interestingly, for a video for which the producer would anyway have posted a title, adopting the AI-generated title will decrease its viewership on average, implying that AIgenerated titles may be of lower quality than human-generated ones. |  | I73 (p. 5): “Interestingly, we find that when videos already had human-generated titles, access to AI-generated titles decreased content consumption, with declines of 37.9% in valid watches and 32.6% in watch duration.” I74 (p. 5): “This suggests that AI-generated titles were generally of lower quality than existing human-generated ones.” | E20_T12_C1, E21_T12_C2 | partial | 37.9% (I73): exact in E20_T12_C1.text_quote; 32.6% (I73): exact in E21_T12_C2.text_quote | The introduction states declines of 37.9% and 32.6%, but the record prints these effects as -0.476 and -0.394 log points instead. ⚑ every stated number printed, but not called exact |
| A10 | result | However, when producers chose to cocreate with GAI and significantly revised the AI-generated titles, the videos outperformed their counterparts with either fully AI-generated or human-generated titles, showcasing the benefits of human-AI co-creation. |  | I75 (p. 5): “However, when producers chose to co-create with AI to significantly revise AI-generated titles, content consumption would improve.” | E22_T13_C1, E23_T13_C2, E24_T14_C1, E25_T14_C2 | consistent |  |  |
| A11 | implication | This study highlights the value of AI-generated metadata and human-AI metadata co-creation in enhancing user-content matching and content consumption for UGC platforms. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “When producers adopted these titles, these increases jumped to 7.1% and 4.1% respectively.” — The record prints the effects as 0.069 and 0.040 log points, which correspond to the computed 7.1% and 4.1% increases, but does not print these percentages.
- **A6** (partial): “This viewershipboost effect was largely attributed to the use of this generative AI (GAI) tool increasing the likelihood of videos having a title by 41.4%.” — The record prints a treatment effect of 0.244 on the presence of a title over a baseline of 0.59, not the computed 41.4% relative increase.
- **A9** (partial): “Interestingly, for a video for which the producer would anyway have posted a title, adopting the AI-generated title will decrease its viewership on average, implying that AIgenerated titles may be of lower quality than human-generated ones.” — The introduction states declines of 37.9% and 32.6%, but the record prints these effects as -0.476 and -0.394 log points instead.

## Main estimates no claim rests on

- E4_T5_C2: In Content production on Platform A, Treatment versus Control on Presence of tags, for full sample. — 0.247∗∗∗ (Table 5, col (2), row Treat)
- E5_Text_ITT: In Content production on Platform A, Treatment versus Control on Valid watches, for utilitarian. — -1.4 (text)
- E6_T6_C1: In Content production on Platform A, Treatment versus Control on Valid watches, for hedonic. — 0.018∗∗∗ (Table 6, col (1), row Treat)
- E8_Text_ITT: In Content production on Platform A, Treatment versus Control on Watch duration, for utilitarian. — -1.9 (text)
- E9_T6_C2: In Content production on Platform A, Treatment versus Control on Watch duration, for hedonic. — 0.011∗∗∗ (Table 6, col (2), row Treat)
- E12_T7_C1: In Content production on Platform A, Treatment versus Control on Valid watches, for high-skilled. — 0.004∗∗∗ (Table 7, col (1), row Treat)
- E15_T7_C2: In Content production on Platform A, Treatment versus Control on Watch duration, for high-skilled. — -0.001 (Table 7, col (2), row Treat)
- E26_T15_C1: In Content production on Platform A, Treatment versus Control on Lexical density, for by textual similarity. — -0.245∗∗∗ (Table 15, col (1), row Treat * Similarity)
- E28_T15_C2: In Content production on Platform A, Treatment versus Control on Lexical variation, for by textual similarity. — -0.301∗∗∗ (Table 15, col (2), row Treat * Similarity)
- E30_T15_C3: In Content production on Platform A, Treatment versus Control on Entropy, for by textual similarity. — -0.442∗∗∗ (Table 15, col (3), row Treat * Similarity)
- E32_T19: In Content production on Platform A, Treatment versus Control on Herfindahl-Hirschman Index, for full sample. — -0.0001 (Table 19, col (3), row 0.0003)
- E33_T20_C1: In Content production on Platform A, Treatment versus Control on Valid watches from search recommendations, for full sample. — 0.003∗∗∗ (Table 20, col (1), row Treat)
- E34_T20_C2: In Content production on Platform A, Treatment versus Control on Watch duration from search recommendations, for full sample. — 0.003∗∗∗ (Table 20, col (2), row Treat)
- E35_T21_C1: In Content production on Platform A, Treatment versus Control on Valid watches from organic recommendations, for full sample. — 0.015∗∗∗ (Table 21, col (1), row Treat)
- E36_T21_C2: In Content production on Platform A, Treatment versus Control on Watch duration from organic recommendations, for full sample. — 0.009∗∗∗ (Table 21, col (2), row Treat)
- E37_T22: In Content production on Platform A, Treatment versus Control on Number of videos, for full sample. — 0.006 (Table 22, col Difference, row NumVideo)
- est_E38: In Content production on Platform A, Treatment versus Control on Time gaps between videos, for full sample. — -0.008 (Table 22, col Difference, row TimeGap)
- est_E39_1: In Content production on Platform A, Treatment versus Control on Watches, for full sample. — 0.015*** (Table 23, col (1), row Treat)
- est_E40_1: In Content production on Platform A, Treatment versus Control on Complete watches, for full sample. — 0.007*** (Table 23, col (2), row Treat)
- est_E41_1: In Content production on Platform A, Treatment versus Control on Likes, for full sample. — 0.021*** (Table 23, col (3), row Treat)
- est_E43_1: In Content production on Platform A, Treatment versus Control on Watches, for hedonic. — 0.017*** (Table 24, col (1), row Treat)
- est_E44_1: In Content production on Platform A, Treatment versus Control on Watches, for utilitarian vs hedonic. — -0.035*** (Table 24, col (1), row Treat * Utilitarian)
- est_E46_1: In Content production on Platform A, Treatment versus Control on Complete watches, for hedonic. — 0.008*** (Table 24, col (3), row Treat)
- est_E47_1: In Content production on Platform A, Treatment versus Control on Complete watches, for utilitarian vs hedonic. — -0.013*** (Table 24, col (3), row Treat * Utilitarian)
- est_E49_1: In Content production on Platform A, Treatment versus Control on Likes, for hedonic. — 0.025*** (Table 24, col (5), row Treat)
- est_E50_1: In Content production on Platform A, Treatment versus Control on Likes, for utilitarian vs hedonic. — -0.056*** (Table 24, col (5), row Treat * Utilitarian)
- est_E52_1: In Content production on Platform A, Treatment versus Control on Watches, for high-skilled. — -0.0003 (Table 24, col (2), row Treat)
- est_E53_1: In Content production on Platform A, Treatment versus Control on Watches, for low-skilled vs high-skilled. — 0.022*** (Table 24, col (2), row Treat * LowSkill)
- est_E55_1: In Content production on Platform A, Treatment versus Control on Complete watches, for high-skilled. — -0.001 (Table 24, col (4), row Treat)
- est_E56_1: In Content production on Platform A, Treatment versus Control on Complete watches, for low-skilled vs high-skilled. — 0.010*** (Table 24, col (4), row Treat * LowSkill)
- est_E58_1: In Content production on Platform A, Treatment versus Control on Likes, for high-skilled. — 0.011*** (Table 24, col (6), row Treat)
- est_E59_1: In Content production on Platform A, Treatment versus Control on Likes, for low-skilled vs high-skilled. — 0.014*** (Table 24, col (6), row Treat * LowSkill)
- est_E61_1: In Content production on Platform A, Treatment versus Control on Valid watches, for high-skilled (by videos). — 0.006*** (Table 27, col (1), row Treat)
- est_E62_1: In Content production on Platform A, Treatment versus Control on Valid watches, for low-skilled (by videos) vs high-skilled (by videos). — 0.009*** (Table 27, col (1), row Treat * LowSkill)
- est_E64_1: In Content production on Platform A, Treatment versus Control on Watch duration, for high-skilled (by videos). — -0.0002 (Table 27, col (2), row Treat)
- est_E65_1: In Content production on Platform A, Treatment versus Control on Watch duration, for low-skilled (by videos) vs high-skilled (by videos). — 0.009*** (Table 27, col (2), row Treat * LowSkill)
- est_E66: In Content production on Platform A, Treatment versus Control on Valid watches, for by Levenshtein similarity. — -1.062*** (Table 29, col (1), row Treat * Similarity)
- est_E67: In Content production on Platform A, Treatment versus Control on Valid watches, for titled videos. — 0.251*** (Table 29, col (1), row Treat)
- est_E68: In Content production on Platform A, Treatment versus Control on Watch duration, for by Levenshtein similarity. — -0.880*** (Table 29, col (2), row Treat * Similarity)
- est_E69: In Content production on Platform A, Treatment versus Control on Watch duration, for titled videos. — 0.208*** (Table 29, col (2), row Treat)
- est_E70: In Content production on Platform A, Treatment versus Control on Lexical density, for by Levenshtein similarity. — -0.263*** (Table 30, col (1), row Treat * Similarity)
- est_E71: In Content production on Platform A, Treatment versus Control on Lexical density, for titled videos. — 0.031*** (Table 30, col (1), row Treat)
- est_E72: In Content production on Platform A, Treatment versus Control on Lexical variation, for by Levenshtein similarity. — -0.322*** (Table 30, col (2), row Treat * Similarity)
- est_E73: In Content production on Platform A, Treatment versus Control on Lexical variation, for titled videos. — 0.034*** (Table 30, col (2), row Treat)
- est_E74: In Content production on Platform A, Treatment versus Control on Entropy, for by Levenshtein similarity. — -0.464*** (Table 30, col (3), row Treat * Similarity)
- est_E75: In Content production on Platform A, Treatment versus Control on Entropy, for titled videos. — 0.030*** (Table 30, col (3), row Treat)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_T4_C1 | main | In Content production on Platform A, Treatment versus Control on Valid watches, for full sample. | 0.016∗∗∗ | A4 |
| E2_T4_C2 | main | In Content production on Platform A, Treatment versus Control on Watch duration, for full sample. | 0.009∗∗∗ | A4 |
| E1_T8_C1 | supporting | In Content production on Platform A, Treatment versus Control on Valid watches, for full sample. | 0.069∗∗∗ | A5 |
| E2_T8_C2 | supporting | In Content production on Platform A, Treatment versus Control on Watch duration, for full sample. | 0.040∗∗∗ | A5 |
| E3_T5_C1 | main | In Content production on Platform A, Treatment versus Control on Presence of a title, for full sample. | 0.244∗∗∗ | A6 |
| E7_T6_C1 | main | In Content production on Platform A, Treatment versus Control on Valid watches, for utilitarian vs hedonic. | -0.032∗∗∗ | A7 |
| E10_T6_C2 | main | In Content production on Platform A, Treatment versus Control on Watch duration, for utilitarian vs hedonic. | -0.030∗∗∗ | A7 |
| E13_T7_C1 | main | In Content production on Platform A, Treatment versus Control on Valid watches, for low-skilled vs high-skilled. | 0.016∗∗∗ | A7 |
| E16_T7_C2 | main | In Content production on Platform A, Treatment versus Control on Watch duration, for low-skilled vs high-skilled. | 0.013∗∗∗ | A7 |
| E17_T11_R1 | main | In Content production on Platform A, Treatment versus Control on Share prediction AUC, for full sample. | 0.026 | A8 |
| E18_T11_R2 | main | In Content production on Platform A, Treatment versus Control on Like prediction AUC, for full sample. | 0.029 | A8 |
| E19_T11_R3 | main | In Content production on Platform A, Treatment versus Control on Follow prediction AUC, for full sample. | 0.019 | A8 |
| E20_T12_C1 | main | In Content production on Platform A, Treatment versus Control on Valid watches, for titled videos. | -0.476∗∗∗ | A9 |
| E21_T12_C2 | main | In Content production on Platform A, Treatment versus Control on Watch duration, for titled videos. | -0.394∗∗∗ | A9 |
| E22_T13_C1 | main | In Content production on Platform A, Treatment versus Control on Valid watches, for by textual similarity. | -1.026∗∗∗ | A10 |
| E23_T13_C2 | main | In Content production on Platform A, Treatment versus Control on Watch duration, for by textual similarity. | -0.852∗∗∗ | A10 |
| E24_T14_C1 | main | In Content production on Platform A, Treatment versus Control on Valid watches, for titled videos with low similarity. | 0.153∗∗∗ | A10 |
| E25_T14_C2 | main | In Content production on Platform A, Treatment versus Control on Watch duration, for titled videos with low similarity. | 0.121∗∗∗ | A10 |
