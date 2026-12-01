# The abstract's claims — Generating creativity through ChatGPT: an empirical investigation in open innovation platforms (c0fbc23e20bc)

Two calls run 2026-11-30 23:30 with gemini-3.1-pro-preview, prompt version de773e57b5; 19,765 input and 8,766 output tokens, about $0.14. The abstract from the pool (not found in the PDF); the introduction pp. 1–6 (27,523 characters, ending at heading: 3 Data), 168 sentences.

11 sentences, 5 results: 1 with a number, 4 without (2 given one by the introduction); 5 restated in the introduction. Against the record: 1 exact, 4 consistent, 0 partial, 0 none; 2/5 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Since the release of ChatGPT, the remarkable content comprehension and generation abilities of large language models (LLMs) have spurred knowledge democratization, however, on the one hand, they can lower the barriers to individual innovation, potentially facilitating the enhancement of personal innovative capabilities. |  |  |  |  |  |  |
| A2 | background | On the other hand, their exceptional capabilities and popularity may lead to resistance and speculation, hindering demand for innovation. |  |  |  |  |  |  |
| A3 | background | This work aims to examine whether they can assist people in creative tasks. |  |  |  |  |  |  |
| A4 | method | This study utilizes an extensive dataset from an Open Innovation Platform (OIP), known for fostering creativity through external ideas. |  |  |  |  |  |  |
| A5 | method | Leveraging ChatGPT’s release as a natural experiment, it employs the Difference-in-Difference (DID) technique to examine how LLMs impact people’s creative participation. |  |  |  |  |  |  |
| A6 | result | The results indicate that the launching enhances peoples’ willingness to engage in creative tasks, reflected in increased works. |  | I25 (p. 2): “Firstly, the release of ChatGPT increases the quantity and enhances the quality of user-generated works on the platform.” | est_main_1_t2 | consistent |  |  |
| A7 | result | And this enhancement is not necessarily a threat to the quality of innovation, as the works have increased in length by 44%, complexity by 35%, and votes by 1.5% on average. | 44%, 35%, 1.5% | I25 (p. 2): “Firstly, the release of ChatGPT increases the quantity and enhances the quality of user-generated works on the platform.” | est_main_2_t2, est_main_3_t2, est_main_5_t2 | exact | 44% (abstract): exact in est_main_3_t2.text_quote; 35% (abstract): exact in est_main_2_t2.text_quote; 1.5% (abstract): not printed | The stated 44%, 35%, and 1.5% match the 0.439, 0.353, and 0.015 log-point differences estimated for length, readability (complexity), and upvotes (votes) in est_main_3_t2, est_main_2_t2, and est_main_5_t2. (note: The introduction restates the quality finding but does not give the exact numbers.) |
| A8 | result | Additionally, heterogeneity analysis shows these effects are more pronounced in higher-tier innovation works and among less experienced users. |  | I26 (p. 2): “More over, the impact of the release of ChatGPT is more pro nounced on high-tier innovative works.” I27 (p. 2): “Additionally, after the release of the ChatGPT, experienced users show a modest improvement in their innovation performance.” I71 (p. 4): “provide greater assistance to low-experience users and play a more significant role in the development of hightier works.” | est_het_type_6_1, est_het_type_11_1, est_het_exp_1_1, est_het_exp_2_1, est_het_exp_3_1, est_het_exp_4_1, est_het_exp_5_1 | consistent |  |  |
| A9 | result | Further mechanism analysis suggests that the improvement in innovation performance in OIPs stems from the lowering of the innovation threshold enabled by ChatGPT. |  | I28 (p. 2): “Mecha nism analysis quantitatively indicates that LLMs can lower the innovation threshold and enhance user innovation abil ity, as more new users have been attracted and more users tend to innovate across tiers, especially moving from lowertier works to higher-tier works.” I77 (p. 4): “Our findings suggest that LLMs can enhance innovation performance through two main avenues: lower ing the innovation threshold and increasing interaction feedback.” | est_mech_1_1, est_mech_2_1, est_mech_3_1 | consistent | two (I77): not printed |  |
| A10 | result | Moreover, LLMs can increase interaction feedback to stimulate external creativity, thereby improving innovation performance. |  | I29 (p. 2): “Additionally, LLMs can accelerate the occurrence and enhancement of innovation by facilitating user interaction performance, promoting the acquisition of external creativity, and expanding the market.” I77 (p. 4): “Our findings suggest that LLMs can enhance innovation performance through two main avenues: lower ing the innovation threshold and increasing interaction feedback.” | est_inter_1_1, est_inter_2_1, est_inter_3_1 | consistent | two (I77): not printed |  |
| A11 | other | This study’s conclusions contribute to understanding the impact of the new technology, LLMs, on innovation activities across diverse populations. © The Author(s), under exclusive licence to Springer Science+Business Media, LLC, part of Springer Nature 2025. |  |  |  |  |  |  |

## Main estimates no claim rests on

- est_main_4_t2: In publishing and discussing works, Treatment group versus Control group on novelty score. — 0.127* (Table 2, col Novelty, row T reat × P ost)
- est_trend_1_t3: In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-7). — -0.003 (Table 3, col Ln(1+#Works), row Pre (-7))
- est_trend_2_t3: In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-6). — -0.001 (Table 3, col Ln(1+#Works), row Pre (-6))
- est_trend_3_t3: In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-5). — 0.001 (Table 3, col Ln(1+#Works), row Pre (-5))
- est_trend_4_t3: In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-4). — 0.002 (Table 3, col Ln(1+#Works), row Pre (-4))
- est_trend_5_t3: In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-3). — -0.002 (Table 3, col Ln(1+#Works), row Pre (-3))
- est_trend_6_t3: In publishing and discussing works, Treatment group versus Control group on number of works, at Pre (-2). — 0.003 (Table 3, col Ln(1+#Works), row Pre (-2))
- est_trend_7_t3: In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-7). — -0.326 (Table 3, col Ln(1 + Smog), row Pre (-7))
- est_trend_8_t3: In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-6). — -0.030 (Table 3, col Ln(1 + Smog), row Pre (-6))
- est_trend_9_t3: In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-5). — 0.420 (Table 3, col Ln(1 + Smog), row Pre (-5))
- est_trend_10_t3: In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-4). — -0.119 (Table 3, col Ln(1 + Smog), row Pre (-4))
- est_trend_11_t3: In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-3). — 0.045 (Table 3, col Ln(1 + Smog), row Pre (-3))
- est_trend_12_t3: In publishing and discussing works, Treatment group versus Control group on readability score, at Pre (-2). — 0.105 (Table 3, col Ln(1 + Smog), row Pre (-2))
- est_trend_13_t3: In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-7). — -0.455 (Table 3, col Ln(1 + Length), row Pre (-7))
- est_trend_14_t3: In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-6). — 0.013 (Table 3, col Ln(1 + Length), row Pre (-6))
- est_trend_15_t3: In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-5). — 0.431 (Table 3, col Ln(1 + Length), row Pre (-5))
- est_trend_16_t3: In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-4). — -0.192 (Table 3, col Ln(1 + Length), row Pre (-4))
- est_trend_17_t3: In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-3). — -0.105 (Table 3, col Ln(1 + Length), row Pre (-3))
- est_trend_18_t3: In publishing and discussing works, Treatment group versus Control group on length of works, at Pre (-2). — -0.115 (Table 3, col Ln(1 + Length), row Pre (-2))
- est_trend_19_t3: In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-7). — -0.040 (Table 3, col Novelty, row Pre (-7))
- est_trend_20_t3: In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-6). — 0.240 (Table 3, col Novelty, row Pre (-6))
- est_trend_21_t3: In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-5). — -0.145 (Table 3, col Novelty, row Pre (-5))
- est_trend_22_t3: In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-4). — 0.161 (Table 3, col Novelty, row Pre (-4))
- est_trend_23_t3: In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-3). — 0.016 (Table 3, col Novelty, row Pre (-3))
- est_trend_24_t3: In publishing and discussing works, Treatment group versus Control group on novelty score, at Pre (-2). — -0.168 (Table 3, col Novelty, row Pre (-2))
- est_trend_25_t3: In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-7). — -0.006 (Table 3, col Ln(1 + Points), row Pre (-7))
- est_trend_26_t3: In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-6). — -0.006 (Table 3, col Ln(1 + Points), row Pre (-6))
- est_trend_27_t3: In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-5). — 0.009 (Table 3, col Ln(1 + Points), row Pre (-5))
- est_trend_28_t3: In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-4). — 0.002 (Table 3, col Ln(1 + Points), row Pre (-4))
- est_trend_29_t3: In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-3). — -0.009 (Table 3, col Ln(1 + Points), row Pre (-3))
- est_trend_30_t3: In publishing and discussing works, Treatment group versus Control group on upvotes, at Pre (-2). — 0.010 (Table 3, col Ln(1 + Points), row Pre (-2))
- est_het_type_1_t4: In publishing and discussing works, Treatment group versus Control group on number of works, for Basic. — 0.004*** (Table 4, col Basic, row Ln(1+# Works))
- est_het_type_2_t4: In publishing and discussing works, Treatment group versus Control group on readability score, for Basic. — 0.284*** (Table 4, col Basic, row Ln(1 + Smog))
- est_het_type_3_t4: In publishing and discussing works, Treatment group versus Control group on length of works, for Basic. — 0.357*** (Table 4, col Basic, row Ln(1 + Length))
- est_het_type_4_t4: In publishing and discussing works, Treatment group versus Control group on novelty score, for Basic. — 0.092 (Table 4, col Basic, row Novelty)
- est_het_type_5_t4: In publishing and discussing works, Treatment group versus Control group on upvotes, for Basic. — 0.007* (Table 4, col Basic, row Ln(1 + Points))
- est_het_type_7_1: In publishing and discussing works, Treatment group versus Control group on readability score, for Entertainment. — 0.398*** (Table 4, col Entertainment, row Ln(1 + Smog))
- est_het_type_8_1: In publishing and discussing works, Treatment group versus Control group on length of works, for Entertainment. — 0.480*** (Table 4, col Entertainment, row Ln(1 + Length))
- est_het_type_9_1: In publishing and discussing works, Treatment group versus Control group on novelty score, for Entertainment. — 0.093 (Table 4, col Entertainment, row Novelty)
- est_het_type_10_1: In publishing and discussing works, Treatment group versus Control group on upvotes, for Entertainment. — 0.018*** (Table 4, col Entertainment, row Ln(1 + Points))
- est_het_type_12_1: In publishing and discussing works, Treatment group versus Control group on readability score, for Professional. — 0.402*** (Table 4, col Professional, row Ln(1 + Smog))
- est_het_type_13_1: In publishing and discussing works, Treatment group versus Control group on length of works, for Professional. — 0.492*** (Table 4, col Professional, row Ln(1 + Length))
- est_het_type_14_1: In publishing and discussing works, Treatment group versus Control group on novelty score, for Professional. — 0.223* (Table 4, col Professional, row Novelty)
- est_het_type_15_1: In publishing and discussing works, Treatment group versus Control group on upvotes, for Professional. — 0.017*** (Table 4, col Professional, row Ln(1 + Points))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_main_1_t2 | main | In publishing and discussing works, Treatment group versus Control group on number of works. | 0.008*** | A6 |
| est_main_2_t2 | main | In publishing and discussing works, Treatment group versus Control group on readability score. | 0.353*** | A7 |
| est_main_3_t2 | main | In publishing and discussing works, Treatment group versus Control group on length of works. | 0.439*** | A7 |
| est_main_5_t2 | main | In publishing and discussing works, Treatment group versus Control group on upvotes. | 0.015*** | A7 |
| est_het_type_6_1 | main | In publishing and discussing works, Treatment group versus Control group on number of works, for Entertainment. | 0.008*** | A8 |
| est_het_type_11_1 | main | In publishing and discussing works, Treatment group versus Control group on number of works, for Professional. | 0.010*** | A8 |
| est_het_exp_1_1 | main | In publishing and discussing works, Treatment group versus Control group on number of works, for experienced users vs in | -0.722*** | A8 |
| est_het_exp_2_1 | main | In publishing and discussing works, Treatment group versus Control group on readability score, for experienced users vs  | -0.248*** | A8 |
| est_het_exp_3_1 | main | In publishing and discussing works, Treatment group versus Control group on length of works, for experienced users vs in | -0.353*** | A8 |
| est_het_exp_4_1 | main | In publishing and discussing works, Treatment group versus Control group on novelty score, for experienced users vs inex | -0.569*** | A8 |
| est_het_exp_5_1 | main | In publishing and discussing works, Treatment group versus Control group on upvotes, for experienced users vs inexperien | -1.976*** | A8 |
| est_mech_1_1 | main | In publishing and discussing works, Treatment group versus Control group on diversity of works. | 0.011*** | A9 |
| est_mech_2_1 | main | In publishing and discussing works, Treatment group versus Control group on shift to high-tier works. | 0.008*** | A9 |
| est_mech_3_1 | main | In publishing and discussing works, Treatment group versus Control group on new user posting. | 0.001*** | A9 |
| est_inter_1_1 | main | In publishing and discussing works, Treatment group versus Control group on comments received. | 0.005*** | A10 |
| est_inter_2_1 | main | In publishing and discussing works, Treatment group versus Control group on author comments made. | 0.004*** | A10 |
| est_inter_3_1 | main | In publishing and discussing works, Treatment group versus Control group on length of author comments. | 0.468** | A10 |
