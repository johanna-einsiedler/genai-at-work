# The abstract's claims — GenAI-Assisted Writing and Academic Performance: Evidence from the Social and Behavioral Sciences (nd8b7f73bf1a)

Two calls run 2026-12-03 16:02 with gemini-3.1-pro-preview, prompt version de773e57b5; 28,011 input and 11,690 output tokens, about $0.20. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–6 (10,560 characters, ending at heading: 2 Theoretical Framework and Hypotheses), 74 sentences.

10 sentences, 7 results: 4 with a number, 3 without (1 given one by the introduction); 7 restated in the introduction. Against the record: 0 exact, 2 consistent, 3 partial, 2 none; 9/12 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | This paper studies how Generative AI (GenAI)-assisted writing is associated with peerreviewedpublicationoutputandjournalplacementinthesocialandbehavioralsciences. |  |  |  |  |  |  |
| A2 | method | We select lexical markers whose frequency rose sharply after ChatGPT’s release in late 2022 and classify authors as GenAI-assisted writers when the share of these markers in their papers’ titles and abstracts rises relative to their own pre-release baseline. |  |  |  |  |  |  |
| A3 | result | Using matched author-level panel data and a difference-in-differences design, we estimate a 72% increase in publication output among GenAI-assisted writers relative to matched comparison authors in 2025. | 72% | I34 (p. 4): “Relative to comparison authors, publication output rises by approximately 19% in 2023, 42% in 2024, and 72% in 2025.” | est_prod_full_2023_main, est_prod_full_2024_main, est_prod_full_2025_main | partial | 72% (abstract): exact in est_prod_full_2025_main.text_quote; 19% (I34): exact in est_prod_full_2023_main.text_quote; 42% (I34): exact in est_prod_full_2024_main.text_quote; 72% (I34): exact in est_prod_full_2025_main.text_quote | The record reports the estimates as regression coefficients in log points (0.1742, 0.3513, and 0.5413), whereas the claimed percentages (19%, 42%, and 72%) are computed quantities derived by exponentiating these coefficients. ⚑ every stated number printed, but not called exact |
| A4 | result | Across alternative specifications, the estimates range from roughly 52% to 88%. | 52%, 88% | I35 (p. 4): “Across a range of alternative treatment definitions, the magnitude varies, but the estimated increase remains large and exceeds 50% in 2025 even under the most conservative specification.” |  | none | 52% (abstract): not printed; 88% (abstract): not printed; 50% (I35): not printed | The record lacks the alternative specification estimates for publication output in 2025 that would produce the 52% to 88% range. (note: The introduction states the increase exceeds 50% rather than giving the 52% to 88% range.) |
| A5 | result | Mean journal placement based on the SCImago Journal Rank (SJR) improves by roughly 1%, but this modest increase is less consistent across different specifications. | 1% | I36 (p. 4): “At the same time, mean journal placement does not change significantly in 2023 but increases modestly, by approximately 1%, in both 2024 and 2025.” | est_jp_mean_full_2023_main, est_jp_mean_full_2024_main, est_jp_mean_full_2025_main | partial | 1% (abstract): exact in est_jp_mean_full_2024_main.text_quote; 1% (I36): exact in est_jp_mean_full_2024_main.text_quote | The record reports the effects as regression coefficients in log points (0.0094 in both 2024 and 2025), and 1% is a computed quantity derived by exponentiating these coefficients. ⚑ every stated number printed, but not called exact |
| A6 | result | Within authors’ annual publication portfolios, the highest placement improves by 5%, whereas the lowest declines by 3%. | 5%, 3% | I38 (p. 4): “Within authors’ annual portfolios, their highest placements improve and their lowest placements worsen.” | est_jp_max_full_2023_main, est_jp_max_full_2024_main, est_jp_max_full_2025_main, est_jp_min_full_2023_main, est_jp_min_full_2024_main, est_jp_min_full_2025_main | partial | 5% (abstract): exact in est_jp_max_full_2025_main.text_quote; 3% (abstract): rounded in est_jp_min_full_2023_main.text_quote | The record reports the maximum and minimum journal placement effects as regression coefficients in log points (0.0490 and -0.0333 for 2025), and 5% and 3% are computed quantities derived by exponentiating these coefficients. ⚑ every stated number printed, but not called exact (note: The introduction restatement does not include the percentages.) |
| A7 | result | However, only the improvement at the top persists once the annual number of publications is held constant. |  | I39 (p. 4): “Once we condition on the annual number of publications, the improvement at the top remains statistically significant, whereas the decline at the bottom does not.” I58 (p. 5): “Output expands substantially and mean placement rises only modestly, but authors’ best-placed work improves, and that improvement persists once annual portfolio size is taken into account.” I59 (p. 5): “Their lowest placements decline, but that decline largely disappears under the same adjustment.” |  | none |  | The record lacks estimates for the highest and lowest journal placements that condition on the annual number of publications. |
| A8 | result | The increase in output is accompanied by an expansion of collaboration networks and a rise in single-authored publications. |  | I40 (p. 4): “In addition, we find that productivity gains are accompanied by increases in the number of distinct coauthors and single-authored papers, consistent with an expansion in both collaborative and solo-authored research activity.” I62 (p. 5): “Third, we show that GenAI-assisted writing is associated with increases in both collaborative and single-authored output.” | est_coauthors_full_2023_main, est_coauthors_full_2024_main, est_coauthors_full_2025_main, est_single_full_2023_main, est_single_full_2024_main, est_single_full_2025_main | consistent |  |  |
| A9 | result | Productivity gains are largest among early-career researchers and authors from countries linguistically distant from English, groups likely to face greater writing-related barriers to publication. |  | I42 (p. 4): “They are more pronounced among early-career researchers and those from countries linguistically distant from English, but are similar for female and male researchers and across the three fields.” | est_prod_distant_2025_main, est_prod_native_2025_main, est_prod_early_2025, est_prod_senior_2025, est_prod_dist_vs_nat_2025, est_prod_early_vs_sen_2025, est_prod_fem_vs_male_2025, est_20, est_22 | consistent | three (I42): exact in est_22.effect_reported |  ⚑ every stated number printed, but not called exact |
| A10 | implication | The results suggest that GenAIassisted writing may lower these barriers and increase researchers’ capacity to bring more projects to publication. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A3** (partial): “Using matched author-level panel data and a difference-in-differences design, we estimate a 72% increase in publication output among GenAI-assisted writers relative to matched comparison authors in 2025.” — The record reports the estimates as regression coefficients in log points (0.1742, 0.3513, and 0.5413), whereas the claimed percentages (19%, 42%, and 72%) are computed quantities derived by exponentiating these coefficients.
- **A4** (none): “Across alternative specifications, the estimates range from roughly 52% to 88%.” — The record lacks the alternative specification estimates for publication output in 2025 that would produce the 52% to 88% range.
- **A5** (partial): “Mean journal placement based on the SCImago Journal Rank (SJR) improves by roughly 1%, but this modest increase is less consistent across different specifications.” — The record reports the effects as regression coefficients in log points (0.0094 in both 2024 and 2025), and 1% is a computed quantity derived by exponentiating these coefficients.
- **A6** (partial): “Within authors’ annual publication portfolios, the highest placement improves by 5%, whereas the lowest declines by 3%.” — The record reports the maximum and minimum journal placement effects as regression coefficients in log points (0.0490 and -0.0333 for 2025), and 5% and 3% are computed quantities derived by exponentiating these coefficients.
- **A7** (none): “However, only the improvement at the top persists once the annual number of publications is held constant.” — The record lacks estimates for the highest and lowest journal placements that condition on the annual number of publications.

## Main estimates no claim rests on

- est_other_pubs_full_2023_main: In Task_1, T1 versus C1 on O_other_pubs, for full sample, at 2023 — 0.1735*** (Table A4, col (1), row GenAI_Writeri ×Year 2023)
- est_other_pubs_full_2024_main: In Task_1, T1 versus C1 on O_other_pubs, for full sample, at 2024 — 0.3509*** (Table A4, col (1), row GenAI_Writeri ×Year 2024)
- est_other_pubs_full_2025_main: In Task_1, T1 versus C1 on O_other_pubs, for full sample, at 2025 — 0.5346*** (Table A4, col (1), row GenAI_Writeri ×Year 2025)
- est_top5_full_2023_main: In Task_1, T1 versus C1 on O_top5, for full sample, at 2023 — 0.1774*** (Table A4, col (2), row GenAI_Writeri ×Year 2023)
- est_top5_full_2024_main: In Task_1, T1 versus C1 on O_top5, for full sample, at 2024 — 0.3520*** (Table A4, col (2), row GenAI_Writeri ×Year 2024)
- est_top5_full_2025_main: In Task_1, T1 versus C1 on O_top5, for full sample, at 2025 — 0.5910*** (Table A4, col (2), row GenAI_Writeri ×Year 2025)
- est_mtld_full_2023_main: In Task_1, T1 versus C1 on O_mtld, for full sample, at 2023 — 0.0146*** (Table A16, col (1), row GenAI_Writeri ×Year 2023)
- est_mtld_full_2024_main: In Task_1, T1 versus C1 on O_mtld, for full sample, at 2024 — 0.0378*** (Table A16, col (1), row GenAI_Writeri ×Year 2024)
- est_mtld_full_2025_main: In Task_1, T1 versus C1 on O_mtld, for full sample, at 2025 — 0.0941*** (Table A16, col (1), row GenAI_Writeri ×Year 2025)
- est_prod_native_2023_main: In Task_1, T1 versus C1 on O_prod, for Native, at 2023 — 0.1862*** (Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2023)
- est_prod_native_2024_main: In Task_1, T1 versus C1 on O_prod, for Native, at 2024 — 0.3085*** (Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2024)
- est_jp_mean_native_2023_main: In Task_1, T1 versus C1 on O_jp_mean, for Native, at 2023 — -0.0041 (Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2023)
- est_jp_mean_native_2024_main: In Task_1, T1 versus C1 on O_jp_mean, for Native, at 2024 — -0.0079 (Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2024)
- est_jp_mean_native_2025_main: In Task_1, T1 versus C1 on O_jp_mean, for Native, at 2025 — -0.0101 (Table A8, panel Panel A: Distance to English, col Native, row GenAI_Writeri ×Year 2025)
- est_prod_distant_2023_main: In Task_1, T1 versus C1 on O_prod, for Distant, at 2023 — 0.1493*** (Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2023)
- est_prod_distant_2024_main: In Task_1, T1 versus C1 on O_prod, for Distant, at 2024 — 0.4449*** (Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2024)
- est_jp_mean_distant_2023_main: In Task_1, T1 versus C1 on O_jp_mean, for Distant, at 2023 — 0.0158** (Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2023)
- est_jp_mean_distant_2024_main: In Task_1, T1 versus C1 on O_jp_mean, for Distant, at 2024 — 0.0218** (Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2024)
- est_jp_mean_distant_2025_main: In Task_1, T1 versus C1 on O_jp_mean, for Distant, at 2025 — 0.0227** (Table A8, panel Panel A: Distance to English, col Distant, row GenAI_Writeri ×Year 2025)
- est_jp_mean_dist_vs_nat_2025: In Task_1, T1 versus C1 on O_jp_mean, for Distant vs Native, at 2025 — 3.3 (Figure 5, panel Panel (a), row Journal Placement)
- est_prod_early_2023: In Task_1, T1 versus C1 on O_prod, for Early, at 2023 — 0.1452*** (Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2023)
- est_prod_early_2024: In Task_1, T1 versus C1 on O_prod, for Early, at 2024 — 0.3785*** (Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2024)
- est_jp_mean_early_2023: In Task_1, T1 versus C1 on O_jp_mean, for Early, at 2023 — -2.7×10 -5 (Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2023)
- est_jp_mean_early_2024: In Task_1, T1 versus C1 on O_jp_mean, for Early, at 2024 — 0.0028 (Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2024)
- est_jp_mean_early_2025: In Task_1, T1 versus C1 on O_jp_mean, for Early, at 2025 — 0.0040 (Table A8, panel Panel B: Career Age, col Early, row GenAI_Writeri ×Year 2025)
- est_prod_senior_2023: In Task_1, T1 versus C1 on O_prod, for Senior, at 2023 — 0.2006*** (Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2023)
- est_prod_senior_2024: In Task_1, T1 versus C1 on O_prod, for Senior, at 2024 — 0.3288*** (Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2024)
- est_jp_mean_senior_2023: In Task_1, T1 versus C1 on O_jp_mean, for Senior, at 2023 — 0.0050 (Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2023)
- est_jp_mean_senior_2024: In Task_1, T1 versus C1 on O_jp_mean, for Senior, at 2024 — 0.0157*** (Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2024)
- est_jp_mean_senior_2025: In Task_1, T1 versus C1 on O_jp_mean, for Senior, at 2025 — 0.0149** (Table A8, panel Panel B: Career Age, col Senior, row GenAI_Writeri ×Year 2025)
- est_jp_mean_early_vs_sen_2025: In Task_1, T1 versus C1 on O_jp_mean, for Early vs Senior, at 2025 — 1.1 (Figure 5, panel Panel (b), row Journal Placement)
- est_prod_female_2023: In Task_1, T1 versus C1 on O_prod, for Female, at 2023 — 0.1723*** (Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2023)
- est_prod_female_2024: In Task_1, T1 versus C1 on O_prod, for Female, at 2024 — 0.3418*** (Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2024)
- est_prod_female_2025: In Task_1, T1 versus C1 on O_prod, for Female, at 2025 — 0.5422*** (Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2025)
- est_jp_mean_female_2023: In Task_1, T1 versus C1 on O_jp_mean, for Female, at 2023 — 0.0019 (Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2023)
- est_jp_mean_female_2024: In Task_1, T1 versus C1 on O_jp_mean, for Female, at 2024 — 0.0086 (Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2024)
- est_jp_mean_female_2025: In Task_1, T1 versus C1 on O_jp_mean, for Female, at 2025 — 0.0112* (Table A8, panel Panel C: Gender, col Female, row GenAI_Writeri ×Year 2025)
- est_prod_male_2023: In Task_1, T1 versus C1 on O_prod, for Male, at 2023 — 0.1761*** (Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2023)
- est_prod_male_2024: In Task_1, T1 versus C1 on O_prod, for Male, at 2024 — 0.3604*** (Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2024)
- est_prod_male_2025: In Task_1, T1 versus C1 on O_prod, for Male, at 2025 — 0.5402*** (Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2025)
- est_jp_mean_male_2023: In Task_1, T1 versus C1 on O_jp_mean, for Male, at 2023 — 0.0031 (Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2023)
- est_jp_mean_male_2024: In Task_1, T1 versus C1 on O_jp_mean, for Male, at 2024 — 0.0100* (Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2024)
- est_jp_mean_male_2025: In Task_1, T1 versus C1 on O_jp_mean, for Male, at 2025 — 0.0076 (Table A8, panel Panel C: Gender, col Male, row GenAI_Writeri ×Year 2025)
- est_1: In Task_1, T1 versus C1 on O_jp_mean, for Female vs Male, at 2025 — -0.4 (Figure 5, panel Panel (c))
- est_2: In Task_1, T1 versus C1 on O_prod, for Economics, at 2023 — 0.2715*** (Table A9, col Econ., row GenAI_Writeri ×Year 2023)
- est_3: In Task_1, T1 versus C1 on O_prod, for Economics, at 2024 — 0.3335*** (Table A9, col Econ., row GenAI_Writeri ×Year 2024)
- est_4: In Task_1, T1 versus C1 on O_prod, for Economics, at 2025 — 0.5272*** (Table A9, col Econ., row GenAI_Writeri ×Year 2025)
- est_5: In Task_1, T1 versus C1 on O_jp_mean, for Economics, at 2023 — -0.0006 (Table A9, col Econ., row GenAI_Writeri ×Year 2023)
- est_6: In Task_1, T1 versus C1 on O_jp_mean, for Economics, at 2024 — 0.0255** (Table A9, col Econ., row GenAI_Writeri ×Year 2024)
- est_7: In Task_1, T1 versus C1 on O_jp_mean, for Economics, at 2025 — 0.0242* (Table A9, col Econ., row GenAI_Writeri ×Year 2025)
- est_8: In Task_1, T1 versus C1 on O_prod, for Psychology, at 2023 — 0.1987*** (Table A9, col Psych., row GenAI_Writeri ×Year 2023)
- est_9: In Task_1, T1 versus C1 on O_prod, for Psychology, at 2024 — 0.3580*** (Table A9, col Psych., row GenAI_Writeri ×Year 2024)
- est_10: In Task_1, T1 versus C1 on O_prod, for Psychology, at 2025 — 0.5286*** (Table A9, col Psych., row GenAI_Writeri ×Year 2025)
- est_11: In Task_1, T1 versus C1 on O_jp_mean, for Psychology, at 2023 — -0.0005 (Table A9, col Psych., row GenAI_Writeri ×Year 2023)
- est_12: In Task_1, T1 versus C1 on O_jp_mean, for Psychology, at 2024 — -0.0022 (Table A9, col Psych., row GenAI_Writeri ×Year 2024)
- est_13: In Task_1, T1 versus C1 on O_jp_mean, for Psychology, at 2025 — -0.0031 (Table A9, col Psych., row GenAI_Writeri ×Year 2025)
- est_14: In Task_1, T1 versus C1 on O_prod, for Other Social Sciences, at 2023 — 0.1362*** (Table A9, col Other, row GenAI_Writeri ×Year 2023)
- est_15: In Task_1, T1 versus C1 on O_prod, for Other Social Sciences, at 2024 — 0.3462*** (Table A9, col Other, row GenAI_Writeri ×Year 2024)
- est_16: In Task_1, T1 versus C1 on O_prod, for Other Social Sciences, at 2025 — 0.5446*** (Table A9, col Other, row GenAI_Writeri ×Year 2025)
- est_17: In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences, at 2023 — 0.0044 (Table A9, col Other, row GenAI_Writeri ×Year 2023)
- est_18: In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences, at 2024 — 0.0103** (Table A9, col Other, row GenAI_Writeri ×Year 2024)
- est_19: In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences, at 2025 — 0.0110* (Table A9, col Other, row GenAI_Writeri ×Year 2025)
- est_21: In Task_1, T1 versus C1 on O_jp_mean, for Psychology vs Economics, at 2025 — -2.8 (Figure 5, panel Panel (d))
- est_23: In Task_1, T1 versus C1 on O_jp_mean, for Other Social Sciences vs Economics, at 2025 — -1.3 (Figure 5, panel Panel (d))
- est_24: In Task_1, T1 versus C1 on O_prod, for Writing-intensive, at 2023 — 0.1465*** (Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2023)
- est_25: In Task_1, T1 versus C1 on O_prod, for Writing-intensive, at 2024 — 0.3306*** (Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2024)
- est_26: In Task_1, T1 versus C1 on O_prod, for Writing-intensive, at 2025 — 0.4828*** (Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2025)
- est_27: In Task_1, T1 versus C1 on O_jp_mean, for Writing-intensive, at 2023 — 0.0155* (Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2023)
- est_28: In Task_1, T1 versus C1 on O_jp_mean, for Writing-intensive, at 2024 — 0.0304*** (Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2024)
- est_29: In Task_1, T1 versus C1 on O_jp_mean, for Writing-intensive, at 2025 — 0.0330*** (Table A8, panel Panel D: Subfield Orientation, col Writing, row GenAI_Writeri ×Year 2025)
- est_30: In Task_1, T1 versus C1 on O_prod, for Coding-intensive, at 2023 — 0.1103 (Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2023)
- est_31: In Task_1, T1 versus C1 on O_prod, for Coding-intensive, at 2024 — 0.3963*** (Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2024)
- est_32: In Task_1, T1 versus C1 on O_prod, for Coding-intensive, at 2025 — 0.6774*** (Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2025)
- est_jp_mean_coding_2023: In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive, at 2023 — -0.0021 (Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2023)
- est_jp_mean_coding_2024: In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive, at 2024 — -0.0049 (Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2024)
- est_jp_mean_coding_2025: In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive, at 2025 — -0.0258 (Table A8, panel Panel D: Subfield Orientation, col Coding, row GenAI_Writeri ×Year 2025)
- est_prod_coding_vs_writing_2025: In Task_1, T1 versus C1 on O_prod, for Coding-intensive vs Writing-intensive, at 2025 — 34.8** (Figure 5, panel Panel (e), col Productivity, row D=34.8 pp**)
- est_jp_mean_coding_vs_writing_2025: In Task_1, T1 versus C1 on O_jp_mean, for Coding-intensive vs Writing-intensive, at 2025 — -5.9* (Figure 5, panel Panel (e), col Journal Placement, row D=-5.9 pp*)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_prod_full_2023_main | main | In Task_1, T1 versus C1 on O_prod, for full sample, at 2023 | 0.1742*** | A3 |
| est_prod_full_2024_main | main | In Task_1, T1 versus C1 on O_prod, for full sample, at 2024 | 0.3513*** | A3 |
| est_prod_full_2025_main | main | In Task_1, T1 versus C1 on O_prod, for full sample, at 2025 | 0.5413*** | A3 |
| est_jp_mean_full_2023_main | main | In Task_1, T1 versus C1 on O_jp_mean, for full sample, at 2023 | 0.0025 | A5 |
| est_jp_mean_full_2024_main | main | In Task_1, T1 versus C1 on O_jp_mean, for full sample, at 2024 | 0.0094** | A5 |
| est_jp_mean_full_2025_main | main | In Task_1, T1 versus C1 on O_jp_mean, for full sample, at 2025 | 0.0094** | A5 |
| est_jp_max_full_2023_main | main | In Task_1, T1 versus C1 on O_jp_max, for full sample, at 2023 | 0.0214*** | A6 |
| est_jp_max_full_2024_main | main | In Task_1, T1 versus C1 on O_jp_max, for full sample, at 2024 | 0.0391*** | A6 |
| est_jp_max_full_2025_main | main | In Task_1, T1 versus C1 on O_jp_max, for full sample, at 2025 | 0.0490*** | A6 |
| est_jp_min_full_2023_main | main | In Task_1, T1 versus C1 on O_jp_min, for full sample, at 2023 | -0.0184*** | A6 |
| est_jp_min_full_2024_main | main | In Task_1, T1 versus C1 on O_jp_min, for full sample, at 2024 | -0.0230*** | A6 |
| est_jp_min_full_2025_main | main | In Task_1, T1 versus C1 on O_jp_min, for full sample, at 2025 | -0.0333*** | A6 |
| est_coauthors_full_2023_main | main | In Task_1, T1 versus C1 on O_coauthors, for full sample, at 2023 | 0.0695*** | A8 |
| est_coauthors_full_2024_main | main | In Task_1, T1 versus C1 on O_coauthors, for full sample, at 2024 | 0.1116*** | A8 |
| est_coauthors_full_2025_main | main | In Task_1, T1 versus C1 on O_coauthors, for full sample, at 2025 | 0.1571*** | A8 |
| est_single_full_2023_main | main | In Task_1, T1 versus C1 on O_single, for full sample, at 2023 | -0.0274 | A8 |
| est_single_full_2024_main | main | In Task_1, T1 versus C1 on O_single, for full sample, at 2024 | 0.1195*** | A8 |
| est_single_full_2025_main | main | In Task_1, T1 versus C1 on O_single, for full sample, at 2025 | 0.3051*** | A8 |
| est_prod_distant_2025_main | main | In Task_1, T1 versus C1 on O_prod, for Distant, at 2025 | 0.6795*** | A9 |
| est_prod_native_2025_main | main | In Task_1, T1 versus C1 on O_prod, for Native, at 2025 | 0.4511*** | A9 |
| est_prod_early_2025 | main | In Task_1, T1 versus C1 on O_prod, for Early, at 2025 | 0.5972*** | A9 |
| est_prod_senior_2025 | main | In Task_1, T1 versus C1 on O_prod, for Senior, at 2025 | 0.4946*** | A9 |
| est_prod_dist_vs_nat_2025 | main | In Task_1, T1 versus C1 on O_prod, for Distant vs Native, at 2025 | 40.3 | A9 |
| est_prod_early_vs_sen_2025 | main | In Task_1, T1 versus C1 on O_prod, for Early vs Senior, at 2025 | -17.7 | A9 |
| est_prod_fem_vs_male_2025 | main | In Task_1, T1 versus C1 on O_prod, for Female vs Male, at 2025 | -0.3 | A9 |
| est_20 | main | In Task_1, T1 versus C1 on O_prod, for Psychology vs Economics, at 2025 | 0.2 | A9 |
| est_22 | main | In Task_1, T1 versus C1 on O_prod, for Other Social Sciences vs Economics, at 2025 | 3.0 | A9 |
