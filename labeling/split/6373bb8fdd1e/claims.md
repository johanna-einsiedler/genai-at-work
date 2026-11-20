# The abstract's claims — Cross-role transfer of artificial intelligence capabilities: The impact of generative artificial intelligence on Airbnb listing demand (6373bb8fdd1e)

Two calls run 2026-11-20 04:25 with gemini-3.1-pro-preview, prompt version de773e57b5; 11,992 input and 4,895 output tokens, about $0.08. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–5 (30,065 characters, ending at cap), 148 sentences.

7 sentences, 3 results: 1 with a number, 2 without (2 given one by the introduction); 3 restated in the introduction. Against the record: 1 exact, 2 consistent, 0 partial, 0 none; 2/6 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative artificial intelligence (GAI) is reshaping digital platforms, yet little is known about how it enhances hosts' capabilities and shapes market demand in peer-to-peer accommodation. |  |  |  |  |  |  |
| A2 | background | This study examines how hosts ’ proficiency in using large language models (a prominent form of GAI), acquired through their off-platform oc cupations, affects demand for their peer-to-peer listings. |  |  |  |  |  |  |
| A3 | method | Specifically, we construct a novel measure of host GAI penetration and leverage the rollout of ChatGPT as a quasi-natural experiment. |  |  |  |  |  |  |
| A4 | result | Using 32,773 listing – quarter observations from Airbnb and a generalized difference-in-differences design, we find that host GAI penetration significantly increases listing demand. | 32,773 | I34 (p. 2): “Using data on all Airbnb listings in New York City from the fourth quarter of 2021 through the fourth quarter of 2023, we construct a panel dataset of 32,773 listing–quarter observations.” I36 (p. 2): “(2) Host GAI penetration has a significant positive effect on listing demand, indicating that GAI can effectively enhance hosts' operational capabilities and translate these enhance ments into realized market demand.” | est_E1_1 | exact | 32,773 (abstract): exact in est_E1_1.n_obs; 32,773 (I34): exact in est_E1_1.n_obs; quarter (I34): not printed; 2 (I36): not printed | 32,773 observations in est_E1_1 |
| A5 | result | This effect is amplified by service availability signals, including higher response efficiency and response rate. |  | I37 (p. 2): “(3) Service availability plays a positive moderating role in this process: higher response efficiency and higher response rates strengthen the demand-boosting effect of GAI.” | est_E2_1, est_E3_1 | consistent | 3 (I37): not printed |  |
| A6 | result | Mediation analyses further show that GAI enhances demand by increasing the information volume and diversity of listing and host descriptions, thereby improving information architec ture. |  | I38 (p. 2): “(4) Information volume and information diversity play significant medi ating roles in the relationship between GAI penetration and demand.” I40 (p. 2): “Our results suggest that GAI primarily operates by optimizing the information architecture of listings and host profiles.” | est_E1_2, est_E1_3, est_E1_4, est_E1_5, est_E1_6, est_E1_7, est_E1_8, est_E1_9, est_E4_1, est_E5_1, est_E6_1, est_E7_1 | consistent | 4 (I38): not printed |  |
| A7 | implication | The findings highlight cross-role technological capability transfer as a key mechanism shaping platform performance. |  |  |  |  |  |  |

## Main estimates no claim rests on

- est_E8_1: In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for Information Processing and Technical Occupations. — 0.0526*** (Table 7, col (1) Information Processing and Technical Occupations Listing Demand, row HGAIP × Post)
- est_E9_1: In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for Social Interaction and Service Occupations. — 0.0952*** (Table 7, col (2) Social Interaction and Service Occupations Listing Demand, row HGAIP × Post)
- est_E10_1: In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for On-Site Execution and Physical Occupations. — 0.0292 (Table 7, col (3) On-Site Execution and Physical Occupations Listing Demand, row HGAIP × Post)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E1_1 | main | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for the ful | 0.0230*** | A4 |
| est_E2_1 | main | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, by Host's r | 0.0638*** | A5 |
| est_E3_1 | main | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, by Host's r | 0.1096*** | A5 |
| est_E1_2 | supporting | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for the ful | 0.0178*** | A6 |
| est_E1_3 | supporting | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for the ful | 0.0153*** | A6 |
| est_E1_4 | supporting | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for the ful | 0.0178*** | A6 |
| est_E1_5 | supporting | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for the ful | 0.0154*** | A6 |
| est_E1_6 | supporting | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for the ful | 0.0137*** | A6 |
| est_E1_7 | supporting | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for the ful | 0.0122** | A6 |
| est_E1_8 | supporting | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for the ful | 0.0137*** | A6 |
| est_E1_9 | supporting | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Listing Demand, for the ful | 0.0124** | A6 |
| est_E4_1 | main | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Text Length of Listing Desc | 0.0201*** | A6 |
| est_E5_1 | main | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Shannon Entropy of Listing  | 0.0237*** | A6 |
| est_E6_1 | main | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Text Length of Host's Descr | 0.0156*** | A6 |
| est_E7_1 | main | In Airbnb listing management, Post-ChatGPT with varying HGAIP versus Pre-ChatGPT baseline on Shannon Entropy of Host's D | 0.0176*** | A6 |
