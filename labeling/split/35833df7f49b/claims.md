# The abstract's claims — The Value of AI-Generated Metadata for UGC Platforms: Evidence from a Large-scale Field Experiment (35833df7f49b)

Two calls run 2026-11-17 12:35 with gemini-3.1-pro-preview, prompt version de773e57b5; 19,798 input and 7,095 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–6 (14,919 characters, ending at heading: 2. Literature Review), 99 sentences.

11 sentences, 7 results: 3 with a number, 4 without (1 given one by the introduction); 7 restated in the introduction. Against the record: 1 exact, 3 consistent, 3 partial, 0 none; 13/14 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | AI-generated content (AIGC), such as advertisement copy, product descriptions, and social media posts, is becoming ubiquitous in business practices. |  |  |  |  |  |  |
| A2 | background | However, the value of AI-generated metadata, such as title, remains unclear on user-generated content (UGC) platforms. |  |  |  |  |  |  |
| A3 | method | To address this gap, we conducted a largescale field experiment on a leading short-video platform in Asia to provide about 1 million users access to AI-generated titles for their uploaded videos. | 1 million |  |  |  |  |  |
| A4 | result | Our findings show that the provision of AI-generated titles significantly boosted content consumption, increasing valid watches by 1.6% and watch duration by 0.9%. | 1.6%, 0.9% | I56 (p. 4): “First, we find that access to AI-generated video titles significantly boosted video consumption, increasing valid watches9 by 1.6%, and watch duration by 0.9%.” | est_1, est_2 | exact | 1.6% (abstract): exact in est_1.text_quote; 0.9% (abstract): exact in est_1.text_quote; 1.6% (I56): exact in est_1.text_quote; 0.9% (I56): exact in est_1.text_quote | The percentages 1.6% and 0.9% match the printed coefficients 0.016 and 0.009 in est_1 and est_2. |
| A5 | result | When producers adopted these titles, these increases jumped to 7.1% and 4.1% respectively. | 7.1%, 4.1% | I57 (p. 4): “When producers adopted these titles, the increase jumped to 7.1% and 4.1% respectively.” | est_13, est_14 | partial | 7.1% (abstract): exact in est_13.text_quote; 4.1% (abstract): exact in est_13.text_quote; 7.1% (I57): exact in est_13.text_quote; 4.1% (I57): exact in est_13.text_quote | The stated percentages 7.1% and 4.1% are calculated from the reported regression coefficients 0.069 and 0.040 in est_13 and est_14 (e.g. by exponentiating), which are not printed as such. ⚑ every stated number printed, but not called exact |
| A6 | result | This viewershipboost effect was largely attributed to the use of this generative AI (GAI) tool increasing the likelihood of videos having a title by 41.4%. | 41.4% | I61 (p. 5): “5 due to reduced title sparsity on Platform A. We find that access to AI-generated titles increased the likelihood of a video having a title by 41.4% and tags by 72.4%.” | est_3, est_4 | partial | 41.4% (abstract): exact in est_3.text_quote; 5 (I61): not printed; 41.4% (I61): exact in est_3.text_quote; 72.4% (I61): exact in est_3.text_quote | The stated percentages 41.4% and 72.4% are computed from the treatment effects divided by control means (0.244 / 0.590 and 0.247 / 0.341 in est_3 and est_4) and are not printed. |
| A7 | result | The effect was more pronounced for the groups more affected by metadata sparsity. |  | I62 (p. 5): “Third, AI-generated titles disproportionately benefited hedonic-content videos (e.g., personal vlogs) and low-skilled content producers more due to their originally sparse video titles.” | est_7, est_8, est_11, est_12 | consistent |  |  |
| A8 | result | Mechanism analysis revealed that AI-generated metadata improved user-video matching accuracy in the platform’s recommender system. |  | I71 (p. 5): “These findings confirm that AI-generated metadata indeed addressed sparse metadata issues, improved user-video matching accuracy, and ultimately drove higher video consumption and engagement.” | est_23, est_24, est_25 | consistent |  |  |
| A9 | result | Interestingly, for a video for which the producer would anyway have posted a title, adopting the AI-generated title will decrease its viewership on average, implying that AIgenerated titles may be of lower quality than human-generated ones. |  | I73 (p. 5): “Interestingly, we find that when videos already had human-generated titles, access to AI-generated titles decreased content consumption, with declines of 37.9% in valid watches and 32.6% in watch duration.” I74 (p. 5): “This suggests that AI-generated titles were generally of lower quality than existing human-generated ones.” | est_26, est_27 | partial | 37.9% (I73): exact in est_26.text_quote; 32.6% (I73): exact in est_26.text_quote | The stated percentage declines of 37.9% and 32.6% are calculated from the reported regression coefficients -0.476 and -0.394 in est_26 and est_27, which are not printed directly. ⚑ every stated number printed, but not called exact |
| A10 | result | However, when producers chose to cocreate with GAI and significantly revised the AI-generated titles, the videos outperformed their counterparts with either fully AI-generated or human-generated titles, showcasing the benefits of human-AI co-creation. |  | I75 (p. 5): “However, when producers chose to co-create with AI to significantly revise AI-generated titles, content consumption would improve.” | est_28, est_29, est_30, est_31, est_32, est_33 | consistent |  |  |
| A11 | implication | This study highlights the value of AI-generated metadata and human-AI metadata co-creation in enhancing user-content matching and content consumption for UGC platforms. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “When producers adopted these titles, these increases jumped to 7.1% and 4.1% respectively.” — The stated percentages 7.1% and 4.1% are calculated from the reported regression coefficients 0.069 and 0.040 in est_13 and est_14 (e.g. by exponentiating), which are not printed as such.
- **A6** (partial): “This viewershipboost effect was largely attributed to the use of this generative AI (GAI) tool increasing the likelihood of videos having a title by 41.4%.” — The stated percentages 41.4% and 72.4% are computed from the treatment effects divided by control means (0.244 / 0.590 and 0.247 / 0.341 in est_3 and est_4) and are not printed.
- **A9** (partial): “Interestingly, for a video for which the producer would anyway have posted a title, adopting the AI-generated title will decrease its viewership on average, implying that AIgenerated titles may be of lower quality than human-generated ones.” — The stated percentage declines of 37.9% and 32.6% are calculated from the reported regression coefficients -0.476 and -0.394 in est_26 and est_27, which are not printed directly.

## Main estimates no claim rests on

- est_5: In T1, T1 versus C on O1, for Hedonic videos. — 0.018*** (Table 6, col (1), row Treat)
- est_6: In T1, T1 versus C on O2, for Hedonic videos. — 0.011*** (Table 6, col (2), row Treat)
- est_9: In T1, T1 versus C on O1, for HighSkill producers. — 0.004*** (Table 7, col (1), row Treat)
- est_10: In T1, T1 versus C on O2, for HighSkill producers. — -0.001 (Table 7, col (2), row Treat)
- est_15: In T1, T1 versus C on O1, for Hedonic videos, Compliers (LATE). — 0.078*** (Table 9, col (1), row Adopt)
- est_16: In T1, T1 versus C on O2, for Hedonic videos, Compliers (LATE). — 0.049*** (Table 9, col (2), row Adopt)
- est_17: In T1, T1 versus C on O1, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE). — -0.151*** (Table 9, col (1), row Adopt * Utilitarian)
- est_18: In T1, T1 versus C on O2, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE). — -0.141*** (Table 9, col (2), row Adopt * Utilitarian)
- est_19: In T1, T1 versus C on O1, for HighSkill producers, Compliers (LATE). — 0.019*** (Table 10, col (1), row Adopt)
- est_20: In T1, T1 versus C on O2, for HighSkill producers, Compliers (LATE). — -0.004 (Table 10, col (2), row Adopt)
- est_21: In T1, T1 versus C on O1, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE). — 0.065*** (Table 10, col (1), row Adopt * LowSkill)
- est_22: In T1, T1 versus C on O2, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE). — 0.054*** (Table 10, col (2), row Adopt * LowSkill)
- est_34: In T1, T1 versus C on O8, for Similarity = 0. — 0.016*** (Table 15, col (1), row Treat)
- est_35: In T1, T1 versus C on O9, for Similarity = 0. — 0.017*** (Table 15, col (2), row Treat)
- est_36: In T1, T1 versus C on O10, for Similarity = 0. — 0.011*** (Table 15, col (3), row Treat)
- est_37: In T1, T1 versus C on O8, for Interaction: by textual similarity. — -0.245*** (Table 15, col (1), row Treat * Similarity)
- est_38: In T1, T1 versus C on O9, for Interaction: by textual similarity. — -0.301*** (Table 15, col (2), row Treat * Similarity)
- est_39: In T1, T1 versus C on O10, for Interaction: by textual similarity. — -0.442*** (Table 15, col (3), row Treat * Similarity)
- est_40: In T1, T1 versus C on O11, for Full sample. — -0.0001 (Table 19, col Difference)
- est_41: In T1, T1 versus C on O17, for Full sample. — 0.003*** (Table 20, col (1), row Treat)
- est_42: In T1, T1 versus C on O18, for Full sample. — 0.003*** (Table 20, col (2), row Treat)
- est_43: In T1, T1 versus C on O19, for Full sample. — 0.015*** (Table 21, col (1), row Treat)
- est_44: In T1, T1 versus C on O20, for Full sample. — 0.009*** (Table 21, col (2), row Treat)
- est_45: In T1, T1 versus C on O12, for Full sample. — 0.006 (Table 22, col Difference, row NumVideo)
- est_46: In T1, T1 versus C on O13, for Full sample. — -0.008 (Table 22, col Difference, row TimeGap)
- est_47: In T1, T1 versus C on O14, for Full sample. — 0.015*** (Table 23, col (1), row Treat)
- est_48: In T1, T1 versus C on O15, for Full sample. — 0.007*** (Table 23, col (2), row Treat)
- est_49: In T1, T1 versus C on O16, for Full sample. — 0.021*** (Table 23, col (3), row Treat)
- est_50: In T1, T1 versus C on O14, for HighSkill producers. — -0.0003 (Table 24, col (2), row Treat)
- est_51: In T1, T1 versus C on O15, for HighSkill producers. — -0.001 (Table 24, col (4), row Treat)
- est_52: In T1, T1 versus C on O16, for HighSkill producers. — 0.011*** (Table 24, col (6), row Treat)
- est_53: In T1, T1 versus C on O14, for Interaction: LowSkill vs HighSkill producers. — 0.022*** (Table 24, col (2), row Treat * LowSkill)
- est_54: In T1, T1 versus C on O15, for Interaction: LowSkill vs HighSkill producers. — 0.010*** (Table 24, col (4), row Treat * LowSkill)
- est_55: In T1, T1 versus C on O16, for Interaction: LowSkill vs HighSkill producers. — 0.014*** (Table 24, col (6), row Treat * LowSkill)
- est_56: In T1, T1 versus C on O14, for Hedonic videos. — 0.017*** (Table 24, col (1), row Treat)
- est_57: In T1, T1 versus C on O15, for Hedonic videos. — 0.008*** (Table 24, col (3), row Treat)
- est_58: In T1, T1 versus C on O16, for Hedonic videos. — 0.025*** (Table 24, col (5), row Treat)
- est_59: In T1, T1 versus C on O14, for Interaction: Utilitarian vs Hedonic videos. — -0.035*** (Table 24, col (1), row Treat * Utilitarian)
- est_60: In T1, T1 versus C on O15, for Interaction: Utilitarian vs Hedonic videos. — -0.013*** (Table 24, col (3), row Treat * Utilitarian)
- est_61: In T1, T1 versus C on O16, for Interaction: Utilitarian vs Hedonic videos. — -0.056*** (Table 24, col (5), row Treat * Utilitarian)
- est_62: In T1, T1 versus C on O14, for Compliers (LATE). — 0.063*** (Table 25, col (1), row Adopt)
- est_63: In T1, T1 versus C on O15, for Compliers (LATE). — 0.029*** (Table 25, col (2), row Adopt)
- est_64: In T1, T1 versus C on O16, for Compliers (LATE). — 0.091*** (Table 25, col (3), row Adopt)
- est_65: In T1, T1 versus C on O14, for HighSkill producers, Compliers (LATE). — -0.0008 (Table 26, col (2), row Adopt)
- est_66: In T1, T1 versus C on O15, for HighSkill producers, Compliers (LATE). — -0.006 (Table 26, col (4), row Adopt)
- est_67: In T1, T1 versus C on O16, for HighSkill producers, Compliers (LATE). — 0.051*** (Table 26, col (6), row Adopt)
- est_68: In T1, T1 versus C on O14, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE). — 0.089*** (Table 26, col (2), row Adopt * LowSkill)
- est_69: In T1, T1 versus C on O15, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE). — 0.052*** (Table 26, col (4), row Adopt * LowSkill)
- est_70: In T1, T1 versus C on O16, for Interaction: LowSkill vs HighSkill producers, Compliers (LATE). — 0.042*** (Table 26, col (6), row Adopt * LowSkill)
- est_71: In T1, T1 versus C on O14, for Hedonic videos, Compliers (LATE). — 0.073*** (Table 26, col (1), row Adopt)
- est_72: In T1, T1 versus C on O15, for Hedonic videos, Compliers (LATE). — 0.033*** (Table 26, col (3), row Adopt)
- est_73: In T1, T1 versus C on O16, for Hedonic videos, Compliers (LATE). — 0.107*** (Table 26, col (5), row Adopt)
- est_74: In T1, T1 versus C on O14, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE). — -0.162*** (Table 26, col (1), row Adopt * Utilitarian)
- est_75: In T1, T1 versus C on O15, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE). — -0.250*** (Table 26, col (3), row Adopt * Utilitarian)
- est_76: In T1, T1 versus C on O16, for Interaction: Utilitarian vs Hedonic videos, Compliers (LATE). — -0.058*** (Table 26, col (5), row Adopt * Utilitarian)
- est_77: In T1, T1 versus C on O1, for HighSkill (alternative measure). — 0.006*** (Table 27, col (1), row Treat)
- est_78: In T1, T1 versus C on O2, for HighSkill (alternative measure). — -0.0002 (Table 27, col (2), row Treat)
- est_79: In T1, T1 versus C on O1, for Interaction: LowSkill (alternative measure) vs HighSkill. — 0.009*** (Table 27, col (1), row Treat * LowSkill)
- est_80: In T1, T1 versus C on O2, for Interaction: LowSkill (alternative measure) vs HighSkill. — 0.009*** (Table 27, col (2), row Treat * LowSkill)
- est_81: In T1, T1 versus C on O1, for HighSkill (alternative measure), Compliers (LATE). — 0.025*** (Table 27, col (3), row Treat)
- est_82: In T1, T1 versus C on O2, for HighSkill (alternative measure), Compliers (LATE). — -0.0005 (Table 27, col (4), row Treat)
- est_83: In T1, T1 versus C on O1, for Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE). — 0.050*** (Table 27, col (3), row Treat * LowSkill)
- est_84: In T1, T1 versus C on O2, for Interaction: LowSkill (alternative measure) vs HighSkill, Compliers (LATE). — 0.043*** (Table 27, col (4), row Treat * LowSkill)
- est_85: In T1, T1 versus C on O1, for Compliers (LATE >95% similarity). — 0.068*** (Table 28, col (1), row Adopt)
- est_86: In T1, T1 versus C on O1, for Compliers (LATE >90% similarity). — 0.068*** (Table 28, col (2), row Adopt)
- est_87: In T1, T1 versus C on O1, for Compliers (LATE >85% similarity). — 0.067*** (Table 28, col (3), row Adopt)
- est_88: In T1, T1 versus C on O1, for Compliers (LATE >80% similarity). — 0.066*** (Table 28, col (4), row Adopt)
- est_89: In T1, T1 versus C on O1, for Similarity (Levenshtein) = 0. — 0.251*** (Table 29, col (1), row Treat)
- est_90: In T1, T1 versus C on O2, for Similarity (Levenshtein) = 0. — 0.208*** (Table 29, col (2), row Treat)
- est_91: In T1, T1 versus C on O1, for Interaction: by textual similarity (Levenshtein). — -1.062*** (Table 29, col (1), row Treat * Similarity)
- est_92: In T1, T1 versus C on O2, for Interaction: by textual similarity (Levenshtein). — -0.880*** (Table 29, col (2), row Treat * Similarity)
- est_93: In T1, T1 versus C on O8, for Similarity (Levenshtein) = 0. — 0.031*** (Table 30, col (1), row Treat)
- est_94: In T1, T1 versus C on O9, for Similarity (Levenshtein) = 0. — 0.034*** (Table 30, col (2), row Treat)
- est_95: In T1, T1 versus C on O10, for Similarity (Levenshtein) = 0. — 0.030*** (Table 30, col (3), row Treat)
- est_96: In T1, T1 versus C on O8, for Interaction: by textual similarity (Levenshtein). — -0.263*** (Table 30, col (1), row Treat * Similarity)
- est_97: In T1, T1 versus C on O9, for Interaction: by textual similarity (Levenshtein). — -0.322*** (Table 30, col (2), row Treat * Similarity)
- est_98: In T1, T1 versus C on O10, for Interaction: by textual similarity (Levenshtein). — -0.464*** (Table 30, col (3), row Treat * Similarity)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_1 | main | In T1, T1 versus C on O1, for Full sample. | 0.016*** | A4 |
| est_2 | main | In T1, T1 versus C on O2, for Full sample. | 0.009*** | A4 |
| est_13 | main | In T1, T1 versus C on O1, for Compliers (LATE). | 0.069*** | A5 |
| est_14 | main | In T1, T1 versus C on O2, for Compliers (LATE). | 0.040*** | A5 |
| est_3 | main | In T1, T1 versus C on O3, for Full sample. | 0.244*** | A6 |
| est_4 | main | In T1, T1 versus C on O4, for Full sample. | 0.247*** | A6 |
| est_7 | main | In T1, T1 versus C on O1, for Interaction: Utilitarian vs Hedonic videos. | -0.032*** | A7 |
| est_8 | main | In T1, T1 versus C on O2, for Interaction: Utilitarian vs Hedonic videos. | -0.030*** | A7 |
| est_11 | main | In T1, T1 versus C on O1, for Interaction: LowSkill vs HighSkill producers. | 0.016*** | A7 |
| est_12 | main | In T1, T1 versus C on O2, for Interaction: LowSkill vs HighSkill producers. | 0.013*** | A7 |
| est_23 | main | In T1, T1 versus C on O5, for Full sample. | 0.026 | A8 |
| est_24 | main | In T1, T1 versus C on O6, for Full sample. | 0.029 | A8 |
| est_25 | main | In T1, T1 versus C on O7, for Full sample. | 0.019 | A8 |
| est_26 | main | In T1, T1 versus C on O1, for Titled videos (matched sample). | -0.476*** | A9 |
| est_27 | main | In T1, T1 versus C on O2, for Titled videos (matched sample). | -0.394*** | A9 |
| est_28 | main | In T1, T1 versus C on O1, for Similarity = 0. | 0.213*** | A10 |
| est_29 | main | In T1, T1 versus C on O2, for Similarity = 0. | 0.178*** | A10 |
| est_30 | main | In T1, T1 versus C on O1, for Interaction: by textual similarity. | -1.026*** | A10 |
| est_31 | main | In T1, T1 versus C on O2, for Interaction: by textual similarity. | -0.852*** | A10 |
| est_32 | main | In T1, T1 versus C on O1, for Titled videos with similarity < 20% (matched sample). | 0.153*** | A10 |
| est_33 | main | In T1, T1 versus C on O2, for Titled videos with similarity < 20% (matched sample). | 0.121*** | A10 |
