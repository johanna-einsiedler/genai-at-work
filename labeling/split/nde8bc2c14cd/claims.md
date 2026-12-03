# The abstract's claims — LLM-Augmented Ticket Aggregation for Low-cost Mobile OS Defect Resolution (nde8bc2c14cd)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 15,042 input and 4,703 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–5 (30,057 characters, ending at cap), 151 sentences.

10 sentences, 2 results: 1 with a number, 1 without (1 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 0 consistent, 1 partial, 0 none; 5/6 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Mobile OS often exhibit defects due to their complexity and frequent updates, adversely affecting user experience. |  |  |  |  |  |  |
| A2 | background | To resolve these defects, OS providers enlist beta users to test the OS. |  |  |  |  |  |  |
| A3 | background | During testing, any defects encountered are recorded in tickets and reported back to the providers. |  |  |  |  |  |  |
| A4 | background | However, the sheer volume of these tickets significantly challenges the efficiency of the ticket handling system, especially during the triage phase, where engineers assign tickets to appropriate development teams for resolution. |  |  |  |  |  |  |
| A5 | background | Enhancing triage efficiency is possible by aggregating duplicate tickets related to the same defect, allowing simultaneous assignment of multiple tickets. |  |  |  |  |  |  |
| A6 | background | Nonetheless, current ticket aggregation methods demand substantial labeled data for training, imposing a labor cost that hinders their practical implementation in production environments. |  |  |  |  |  |  |
| A7 | other | To reduce this labor cost, we propose TixFusion, an LLM-augmented ticket aggregation framework. |  |  |  |  |  |  |
| A8 | method | TixFusion employs unsupervised clustering to aggregate tickets, minimizing the need for labeled data, and integrates an LLM to extract discriminative information from tickets, improving aggregation accuracy. |  |  |  |  |  |  |
| A9 | result | Extensive experiments using a dataset collected from the production environment of a top-tier global mobile OS provider Huawei demonstrate that TixFusion outperforms existing methods while maintaining a low labor cost. |  | I46 (p. 2): “The 𝐹1-score of TixFusion demonstrates a significant improvement of 0.44 compared to baseline methods.” | E12_1, E15_1, E18_1, E21_1, E55_1 | partial | 1 (I46): exact in E12_1.text_quote; 0.44 (I46): not printed | The record shows that TixFusion achieves higher F1-scores than the baseline methods and reduces labor time consumption, but does not print the exact computed F1-score improvement of 0.44 stated in the introduction. |
| A10 | result | Additionally, TixFusion has been deployed in Huawei for over three months, processing more than 200,000 tickets, and has increased the processing speed of triage engineers by 3.78 times. | 3.78 times | I47 (p. 2): “Furthermore, TixFusion has been deployed in Huawei for over three months, processing more than 200,000 tickets, and improving the processing speed of triage engineers by 3.78 times.” | E56_1 | exact | 3.78 (abstract): exact in E56_1.effect_reported; 200,000 (I47): exact in E56_1.quote; 3.78 (I47): exact in E56_1.effect_reported; three (I47): exact in E56_1.quote | The stated increase of 3.78 times in processing speed is exactly matched by the reported effect in E56_1. |

## Claims the record does not back in full

- **A9** (partial): “Extensive experiments using a dataset collected from the production environment of a top-tier global mobile OS provider Huawei demonstrate that TixFusion outperforms existing methods while maintaining a low labor cost.” — The record shows that TixFusion achieves higher F1-scores than the baseline methods and reduces labor time consumption, but does not print the exact computed F1-score improvement of 0.44 stated in the introduction.

## Main estimates no claim rests on

- E1_1: In Aggregation of 1,479 tickets, Discriminative with acge versus Raw data with acge on Precision. — None (Table 1, col Precision, row Discriminative / acge)
- E2_1: In Aggregation of 1,479 tickets, Discriminative with acge versus Raw data with acge on Recall. — None (Table 1, col Recall, row Discriminative / acge)
- E3_1: In Aggregation of 1,479 tickets, Discriminative with acge versus Raw data with acge on F1-score. — None (Table 1, col 𝐹1-score, row Discriminative / acge)
- E4_1: In Aggregation of 1,479 tickets, Discriminative with conan_v1 versus Raw data with conan_v1 on Precision. — None (Table 1, col Precision, row Discriminative / conan_v1)
- E5_1: In Aggregation of 1,479 tickets, Discriminative with conan_v1 versus Raw data with conan_v1 on Recall. — None (Table 1, col Recall, row Discriminative / conan_v1)
- E6_1: In Aggregation of 1,479 tickets, Discriminative with conan_v1 versus Raw data with conan_v1 on F1-score. — None (Table 1, col 𝐹1-score, row Discriminative / conan_v1)
- E7_1: In Aggregation of 1,479 tickets, Discriminative with xiaobu_v2 versus Raw data with xiaobu_v2 on Precision. — None (Table 1, col Precision, row Discriminative / xiaobu_v2)
- E8_1: In Aggregation of 1,479 tickets, Discriminative with xiaobu_v2 versus Raw data with xiaobu_v2 on Recall. — None (Table 1, col Recall, row Discriminative / xiaobu_v2)
- E9_1: In Aggregation of 1,479 tickets, Discriminative with xiaobu_v2 versus Raw data with xiaobu_v2 on F1-score. — None (Table 1, col 𝐹1-score, row Discriminative / xiaobu_v2)
- E10_1: In Aggregation of 1,479 tickets, TixFusion versus DBSCAN on Precision. — None (Table 2, col Precision, row TixFusion)
- E11_1: In Aggregation of 1,479 tickets, TixFusion versus DBSCAN on Recall. — None (Table 2, col Recall, row TixFusion)
- E13_1: In Aggregation of 1,479 tickets, TixFusion versus LiDAR on Precision. — None (Table 2, col Precision, row TixFusion)
- E14_1: In Aggregation of 1,479 tickets, TixFusion versus LiDAR on Recall. — None (Table 2, col Recall, row TixFusion)
- E16_1: In Aggregation of 1,479 tickets, TixFusion versus iPACK on Precision. — None (Table 2, col Precision, row TixFusion)
- E17_1: In Aggregation of 1,479 tickets, TixFusion versus iPACK on Recall. — None (Table 2, col Recall, row TixFusion)
- E19_1: In Aggregation of 1,479 tickets, TixFusion versus COLA on Precision. — None (Table 2, col Precision, row TixFusion)
- E20_1: In Aggregation of 1,479 tickets, TixFusion versus COLA on Recall. — None (Table 2, col Recall, row TixFusion)
- E22_1: In Aggregation of 1,479 tickets, TixFusion w/o EM versus TixFusion Reference on Precision. — None (Table 3, col Precision, row TixFusion w/o EM)
- E23_1: In Aggregation of 1,479 tickets, TixFusion w/o EM versus TixFusion Reference on Recall. — None (Table 3, col Recall, row TixFusion w/o EM)
- E24_1: In Aggregation of 1,479 tickets, TixFusion w/o EM versus TixFusion Reference on F1-score. — None (Table 3, col 𝐹1-score, row TixFusion w/o EM)
- E25_1: In Aggregation of 1,479 tickets, TixFusion w/o ICL-e versus TixFusion Reference on Precision. — None (Table 3, col Precision, row TixFusion w/o ICL-e)
- E26_1: In Aggregation of 1,479 tickets, TixFusion w/o ICL-e versus TixFusion Reference on Recall. — None (Table 3, col Recall, row TixFusion w/o ICL-e)
- E27_1: In Aggregation of 1,479 tickets, TixFusion w/o ICL-e versus TixFusion Reference on F1-score. — None (Table 3, col 𝐹1-score, row TixFusion w/o ICL-e)
- E28_1: In Aggregation of 1,479 tickets, TixFusion w/o 2R-DBSCAN versus TixFusion Reference on Precision. — None (Table 3, col Precision, row TixFusion w/o 2R-DBSCAN)
- E29_1: In Aggregation of 1,479 tickets, TixFusion w/o 2R-DBSCAN versus TixFusion Reference on Recall. — None (Table 3, col Recall, row TixFusion w/o 2R-DBSCAN)
- E30_1: In Aggregation of 1,479 tickets, TixFusion w/o 2R-DBSCAN versus TixFusion Reference on F1-score. — None (Table 3, col 𝐹1-score, row TixFusion w/o 2R-DBSCAN)
- E31_1: In Aggregation of 1,479 tickets, TixFusion w/o Image versus TixFusion Reference on Precision. — None (Table 3, col Precision, row TixFusion w/o Image)
- E32_1: In Aggregation of 1,479 tickets, TixFusion w/o Image versus TixFusion Reference on Recall. — None (Table 3, col Recall, row TixFusion w/o Image)
- E33_1: In Aggregation of 1,479 tickets, TixFusion w/o Image versus TixFusion Reference on F1-score. — None (Table 3, col 𝐹1-score, row TixFusion w/o Image)
- E34_1: In Aggregation of 1,479 tickets, ICL-xiaobu_v2 versus TixFusion Reference on Precision. — None (Table 5, col Precision, row ICL-xiaobu_v2 [42])
- E35_1: In Aggregation of 1,479 tickets, ICL-xiaobu_v2 versus TixFusion Reference on Recall. — None (Table 5, col Recall, row ICL-xiaobu_v2 [42])
- E36_1: In Aggregation of 1,479 tickets, ICL-xiaobu_v2 versus TixFusion Reference on F1-score. — None (Table 5, col 𝐹1-score, row ICL-xiaobu_v2 [42])
- E37_1: In Aggregation of 1,479 tickets, ICL-conan_v1 versus TixFusion Reference on Precision. — None (Table 5, col Precision, row ICL-conan_v1 [29])
- E38_1: In Aggregation of 1,479 tickets, ICL-conan_v1 versus TixFusion Reference on Recall. — None (Table 5, col Recall, row ICL-conan_v1 [29])
- E39_1: In Aggregation of 1,479 tickets, ICL-conan_v1 versus TixFusion Reference on F1-score. — None (Table 5, col 𝐹1-score, row ICL-conan_v1 [29])
- E40_1: In Aggregation of 1,479 tickets, Clustering-xiaobu_v2 versus TixFusion Reference on Precision. — None (Table 5, col Precision, row Clustering-xiaobu_v2 [42])
- E41_1: In Aggregation of 1,479 tickets, Clustering-xiaobu_v2 versus TixFusion Reference on Recall. — None (Table 5, col Recall, row Clustering-xiaobu_v2 [42])
- E42_1: In Aggregation of 1,479 tickets, Clustering-xiaobu_v2 versus TixFusion Reference on F1-score. — None (Table 5, col 𝐹1-score, row Clustering-xiaobu_v2 [42])
- E43_1: In Aggregation of 1,479 tickets, Clustering-conan_v1 versus TixFusion Reference on Precision. — None (Table 5, col Precision, row Clustering-conan_v1 [29])
- E44_1: In Aggregation of 1,479 tickets, Clustering-conan_v1 versus TixFusion Reference on Recall. — None (Table 5, col Recall, row Clustering-conan_v1 [29])
- E45_1: In Aggregation of 1,479 tickets, Clustering-conan_v1 versus TixFusion Reference on F1-score. — None (Table 5, col 𝐹1-score, row Clustering-conan_v1 [29])
- E46_1: In Aggregation of 1,479 tickets, LLM-Qwen-2.5-7B versus TixFusion Reference on Precision. — None (Table 5, col Precision, row LLM-Qwen-2.5-7B [44])
- E47_1: In Aggregation of 1,479 tickets, LLM-Qwen-2.5-7B versus TixFusion Reference on Recall. — None (Table 5, col Recall, row LLM-Qwen-2.5-7B [44])
- E48_1: In Aggregation of 1,479 tickets, LLM-Qwen-2.5-7B versus TixFusion Reference on F1-score. — None (Table 5, col 𝐹1-score, row LLM-Qwen-2.5-7B [44])
- E49_1: In Aggregation of 1,479 tickets, LLM-InternLM-2.5-7B versus TixFusion Reference on Precision. — None (Table 5, col Precision, row LLM-InternLM-2.5-7B [2])
- E50_1: In Aggregation of 1,479 tickets, LLM-InternLM-2.5-7B versus TixFusion Reference on Recall. — None (Table 5, col Recall, row LLM-InternLM-2.5-7B [2])
- E51_1: In Aggregation of 1,479 tickets, LLM-InternLM-2.5-7B versus TixFusion Reference on F1-score. — None (Table 5, col 𝐹1-score, row LLM-InternLM-2.5-7B [2])

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E12_1 | main | In Aggregation of 1,479 tickets, TixFusion versus DBSCAN on F1-score. |  | A9 |
| E15_1 | main | In Aggregation of 1,479 tickets, TixFusion versus LiDAR on F1-score. |  | A9 |
| E18_1 | main | In Aggregation of 1,479 tickets, TixFusion versus iPACK on F1-score. |  | A9 |
| E21_1 | main | In Aggregation of 1,479 tickets, TixFusion versus COLA on F1-score. |  | A9 |
| E55_1 | main | In Labeling labor cost, Labeling discriminative information versus Labeling connections on Time consumption. | 79% | A9 |
| E56_1 | main | In Deployment of TixFusion, TixFusion deployment versus Manual processing on Processing efficiency. | 3.78 times | A10 |
