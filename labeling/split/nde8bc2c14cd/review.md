# Split extraction, a trial — LLM-Augmented Ticket Aggregation for Low-cost Mobile OS Defect Resolution (nde8bc2c14cd)

Four passes run 2026-12-03 01:06 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 131,011 input and 123,978 output tokens, about $1.75. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Aggregation of 1,479 tickets | Clustering of 1,479 collected tickets using various aggregation methods. | 1,479 tickets collected from Huawei | p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36] on a test set comprising 1,479 tickets collected from Huawei.” |
| T2 | Explainability ranking | Triage engineers rank the generated explanations for each group of aggregated tickets on a scale from 1 to 3. | triage engineers | p. 7 ✓ “To validate the role of image data in enhancing explainability, we generate three types of explanations for each group of aggregated tickets” |
| T3 | Labeling labor cost | Two groups of triage engineers label 1,200 tickets using two distinct methods to measure labor cost. | two groups of triage engineers | p. 8 ✓ “To evaluate TixFusion’s effectiveness in reducing labeling labor costs, we conducted a study involving two groups of triage engineers tasked with labeling 1,200 tickets using two distinct methods.” |
| T4 | Deployment of TixFusion | Deployment of TixFusion in the ticket handling system of Huawei to measure improvement in processing speed. | triage engineers at Huawei | p. 8 ✓ “We have integrated the proposed method, TixFusion, into the ticket handling system of Huawei for trial implementation.” |
| T5 | Cosine similarity comparison | Comparison of cosine similarity matrices between original defect descriptions and extracted discriminative information. | a group of duplicate tickets | p. 9 ✓ “Figure 7, which presents the cosine similarity matrices comparing the original defect descriptions and the extracted discriminative information.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Raw data with acge | Unsupervised clustering using raw tickets with acge embedding model | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 3 ✓ “The top three rows represent the aggregation performance of unsupervised clustering using raw tickets” |
| T1 | T1 |  |  | Discriminative with acge | Discriminative information extracted by the LLM with acge embedding model | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 3 ✓ “while the bottom three rows show its performance when discriminative information is used.” |
| C2 | T1 | yes | placebo_tool | Raw data with conan_v1 | Unsupervised clustering using raw tickets with conan_v1 embedding model | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36]” |
| T2 | T1 |  |  | Discriminative with conan_v1 | Discriminative information extracted by the LLM with conan_v1 embedding model | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36]” |
| C3 | T1 | yes | placebo_tool | Raw data with xiaobu_v2 | Unsupervised clustering using raw tickets with xiaobu_v2 embedding model | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36]” |
| T3 | T1 |  |  | Discriminative with xiaobu_v2 | Discriminative information extracted by the LLM with xiaobu_v2 embedding model | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36]” |
| C4 | T1 | yes | placebo_tool | DBSCAN | DBSCAN clustering algorithm on raw tickets | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 6 ✓ “We use a pre-trained Sentence-BERT model acge [22] to vectorize tickets and subsequently apply DBSCAN clustering to aggregate duplicate tickets.” |
| C5 | T1 | yes | other_ai | LiDAR | LiDAR deep learning-based ticket aggregation | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 6 ✓ “LiDAR [8]: LiDAR is a deep learning-based approach to identify linked incidents in cloud systems.” |
| C6 | T1 | yes | other_ai | iPACK | iPACK incident-aware ticket aggregation method | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 6 ✓ “iPACK [32]: iPACK is an incident-aware method used to aggregate duplicate customer support tickets in cloud systems.” |
| C7 | T1 | yes | other_ai | COLA | COLA alert aggregation using LLM reasoning | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 6 ✓ “COLA [27]: COLA combines correlation mining and LLM reasoning to aggregate alerts in cloud systems.” |
| T4 | T1 |  |  | TixFusion | TixFusion framework for ticket aggregation | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| C8 | T1 | yes | other_ai | TixFusion Reference | TixFusion framework for ticket aggregation | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 6 ✓ “TixFusion addresses these challenges by employing an LLM to extract discriminative information from tickets before applying unsupervised aggregation, resulting in a marked performance improvement.” |
| T5 | T1 |  |  | TixFusion w/o EM | TixFusion without the extraction module | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 7 ✓ “Experiments are conducted under two configurations: one without the extraction module, using raw ticket descriptions directly (denoted as w/o EM)” |
| T6 | T1 |  |  | TixFusion w/o ICL-e | TixFusion without ICL-based enhancement | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 7 ✓ “and another with the extraction module but without the ICL-based enhancement (denoted as w/o ICL-e).” |
| T7 | T1 |  |  | TixFusion w/o 2R-DBSCAN | TixFusion using single-round DBSCAN | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 7 ✓ “This method is compared against a single-round DBSCAN approach using a smaller, fixed epsilon value (denoted as w/o 2R-DBSCAN).” |
| T8 | T1 |  |  | TixFusion w/o Image | TixFusion without image data utilization | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 7 ✓ “When evaluating aggregation results without utilizing image data (denoted as w/o Image), we observe only minimal improvements” |
| T9 | T1 |  |  | ICL-xiaobu_v2 | TixFusion with xiaobu_v2 embedding for ICL | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| T10 | T1 |  |  | ICL-conan_v1 | TixFusion with conan_v1 embedding for ICL | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| T11 | T1 |  |  | Clustering-xiaobu_v2 | TixFusion with xiaobu_v2 embedding for clustering | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| T12 | T1 |  |  | Clustering-conan_v1 | TixFusion with conan_v1 embedding for clustering | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| T13 | T1 |  |  | LLM-Qwen-2.5-7B | TixFusion using Qwen-2.5-7B LLM | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 8 ✓ “Its performance is compared against two similarly sized state-of-the-art models: Qwen-2.5-7B [44] and InternLM-2.5-7B [2].” |
| T14 | T1 |  |  | LLM-InternLM-2.5-7B | TixFusion using InternLM-2.5-7B LLM | 1,479 tickets | 1479 | p. 3 ✓ “a test set comprising 1,479 tickets collected from Huawei.” | p. 8 ✓ “Its performance is compared against two similarly sized state-of-the-art models: Qwen-2.5-7B [44] and InternLM-2.5-7B [2].” |
| C9 | T2 | yes | placebo_tool | Rule-based explanations | Rule-based explanations for ticket groups | triage engineers |  |  | p. 7 ✓ “To validate the role of image data in enhancing explainability, we generate three types of explanations for each group of aggregated tickets: (1) using both text and image data, (2) using only text data, and (3) rule-based explanations.” |
| C10 | T2 | yes | other_ai | Text explanation | Explanations generated using only text data | triage engineers |  |  | p. 7 ✓ “To validate the role of image data in enhancing explainability, we generate three types of explanations for each group of aggregated tickets: (1) using both text and image data, (2) using only text data, and (3) rule-based explanations.” |
| T15 | T2 |  |  | Text and image explanation | Explanations generated using both text and image data | triage engineers |  |  | p. 7 ✓ “To validate the role of image data in enhancing explainability, we generate three types of explanations for each group of aggregated tickets: (1) using both text and image data, (2) using only text data, and (3) rule-based explanations.” |
| C11 | T3 | yes | no_ai_concurrent | Labeling connections | Manual labeling of connections between tickets | two groups of triage engineers |  |  | p. 8 ✓ “Labeling of connections: This method, corresponding to existing ticket aggregation approaches, involves two steps” |
| T16 | T3 |  |  | Labeling discriminative information | Manual labeling of discriminative information | two groups of triage engineers |  |  | p. 8 ✓ “Labeling of discriminative information: This method aligns with the labeling required by TixFusion and also comprises two steps” |
| C12 | T4 | yes | no_ai_prior | Manual processing | Manual ticket processing without TixFusion | triage engineers at Huawei |  |  | p. 2 ✓ “On average, an experienced triage engineer can process only about 40 tickets per day.” |
| T17 | T4 |  |  | TixFusion deployment | Ticket processing with deployed TixFusion system | triage engineers at Huawei |  |  | p. 8 ✓ “We have integrated the proposed method, TixFusion, into the ticket handling system of Huawei for trial implementation.” |
| C13 | T5 | yes | placebo_tool | Original defect descriptions | Original defect descriptions | a group of duplicate tickets |  |  | p. 9 ✗ “The relatively low cosine similarities among the original descriptions indicate challenges in grouping the tickets directly based on raw input” |
| T18 | T5 |  |  | Extracted discriminative information | Discriminative information extracted by LLM | a group of duplicate tickets |  |  | p. 9 ✓ “the higher cosine similarities among the extracted discriminative information highlight the effectiveness of the extraction step in enhancing aggregation accuracy.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_precision | Precision | index | up | performance | pass_rate | productivity_quality | output | calculated by comparing the aggregation results with the ground truth | p. 6 ✓ “calculates Precision, Recall, and 𝐹1-score by measuring the similarity between the aggregation result and the ground truth.” |
| out_recall | Recall | index | up | performance | pass_rate | productivity_quality | output | calculated by comparing the aggregation results with the ground truth | p. 6 ✓ “calculates Precision, Recall, and 𝐹1-score by measuring the similarity between the aggregation result and the ground truth.” |
| out_f1 | F1-score | index | up | performance | pass_rate | productivity_quality | output | calculated by comparing the aggregation results with the ground truth | p. 6 ✓ “calculates Precision, Recall, and 𝐹1-score by measuring the similarity between the aggregation result and the ground truth.” |
| out_rank | Effectiveness and readability rank | scale 1-3 | down | performance | rating | productivity_quality | output | ranked by triage engineers | p. 7 ✓ “Triage engineers rank the explanations on a scale from 1 to 3, where a ranking of 1 denotes the most effective and readable explanation” |
| out_time | Time consumption | person-days | down | performance | duration | productivity_time | worker | recorded for both methods | p. 8 ✓ “The total time consumption (measured in person-days) is recorded for both methods” |
| out_efficiency | Processing efficiency | times | up | performance | throughput | productivity_time | worker | measured during trial implementation | p. 8 ✓ “improving the processing speed of triage engineers by 3.78 times.” |
| out_similarity | Cosine similarity | index | up | performance | dispersion | performance_dispersion | output | calculated between tickets | p. 9 ✓ “Figure 7, which presents the cosine similarity matrices comparing the original defect descriptions and the extracted discriminative information.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | out_precision | full sample |  | ai_vs_no_ai |  | Table 1 | In Aggregation of 1,479 tickets, Discriminative with acge versus Raw data with acge on Precision. | p. 3 ✓ “while the bottom three rows show its performance when discriminative information is used.” |
| E2 | T1 | T1 vs C | out_recall | full sample |  | ai_vs_no_ai |  | Table 1 | In Aggregation of 1,479 tickets, Discriminative with acge versus Raw data with acge on Recall. | p. 3 ✓ “while the bottom three rows show its performance when discriminative information is used.” |
| E3 | T1 | T1 vs C | out_f1 | full sample |  | ai_vs_no_ai |  | Table 1 | In Aggregation of 1,479 tickets, Discriminative with acge versus Raw data with acge on F1-score. | p. 3 ✓ “while the bottom three rows show its performance when discriminative information is used.” |
| E4 | T1 | T2 vs C2 | out_precision | full sample |  | ai_vs_no_ai |  | Table 1 | In Aggregation of 1,479 tickets, Discriminative with conan_v1 versus Raw data with conan_v1 on Precision. | p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36]” |
| E5 | T1 | T2 vs C2 | out_recall | full sample |  | ai_vs_no_ai |  | Table 1 | In Aggregation of 1,479 tickets, Discriminative with conan_v1 versus Raw data with conan_v1 on Recall. | p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36]” |
| E6 | T1 | T2 vs C2 | out_f1 | full sample |  | ai_vs_no_ai |  | Table 1 | In Aggregation of 1,479 tickets, Discriminative with conan_v1 versus Raw data with conan_v1 on F1-score. | p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36]” |
| E7 | T1 | T3 vs C3 | out_precision | full sample |  | ai_vs_no_ai |  | Table 1 | In Aggregation of 1,479 tickets, Discriminative with xiaobu_v2 versus Raw data with xiaobu_v2 on Precision. | p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36]” |
| E8 | T1 | T3 vs C3 | out_recall | full sample |  | ai_vs_no_ai |  | Table 1 | In Aggregation of 1,479 tickets, Discriminative with xiaobu_v2 versus Raw data with xiaobu_v2 on Recall. | p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36]” |
| E9 | T1 | T3 vs C3 | out_f1 | full sample |  | ai_vs_no_ai |  | Table 1 | In Aggregation of 1,479 tickets, Discriminative with xiaobu_v2 versus Raw data with xiaobu_v2 on F1-score. | p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36]” |
| E10 | T1 | T4 vs C4 | out_precision | full sample |  | ai_vs_no_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus DBSCAN on Precision. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E11 | T1 | T4 vs C4 | out_recall | full sample |  | ai_vs_no_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus DBSCAN on Recall. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E12 | T1 | T4 vs C4 | out_f1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus DBSCAN on F1-score. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E13 | T1 | T4 vs C5 | out_precision | full sample |  | ai_vs_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus LiDAR on Precision. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E14 | T1 | T4 vs C5 | out_recall | full sample |  | ai_vs_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus LiDAR on Recall. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E15 | T1 | T4 vs C5 | out_f1 | full sample |  | ai_vs_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus LiDAR on F1-score. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E16 | T1 | T4 vs C6 | out_precision | full sample |  | ai_vs_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus iPACK on Precision. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E17 | T1 | T4 vs C6 | out_recall | full sample |  | ai_vs_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus iPACK on Recall. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E18 | T1 | T4 vs C6 | out_f1 | full sample |  | ai_vs_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus iPACK on F1-score. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E19 | T1 | T4 vs C7 | out_precision | full sample |  | ai_vs_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus COLA on Precision. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E20 | T1 | T4 vs C7 | out_recall | full sample |  | ai_vs_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus COLA on Recall. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E21 | T1 | T4 vs C7 | out_f1 | full sample |  | ai_vs_ai |  | Table 2 | In Aggregation of 1,479 tickets, TixFusion versus COLA on F1-score. | p. 2 ✓ “This paper presents TixFusion, an LLM-augmented ticket aggregation framework. To address Challenge 1, we propose an in-context learning-based method to extract discriminative information from tickets.” |
| E22 | T1 | T5 vs C8 | out_precision | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o EM versus TixFusion Reference on Precision. | p. 7 ✓ “Experiments are conducted under two configurations: one without the extraction module, using raw ticket descriptions directly (denoted as w/o EM)” |
| E23 | T1 | T5 vs C8 | out_recall | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o EM versus TixFusion Reference on Recall. | p. 7 ✓ “Experiments are conducted under two configurations: one without the extraction module, using raw ticket descriptions directly (denoted as w/o EM)” |
| E24 | T1 | T5 vs C8 | out_f1 | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o EM versus TixFusion Reference on F1-score. | p. 7 ✓ “Experiments are conducted under two configurations: one without the extraction module, using raw ticket descriptions directly (denoted as w/o EM)” |
| E25 | T1 | T6 vs C8 | out_precision | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o ICL-e versus TixFusion Reference on Precision. | p. 7 ✓ “and another with the extraction module but without the ICL-based enhancement (denoted as w/o ICL-e).” |
| E26 | T1 | T6 vs C8 | out_recall | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o ICL-e versus TixFusion Reference on Recall. | p. 7 ✓ “and another with the extraction module but without the ICL-based enhancement (denoted as w/o ICL-e).” |
| E27 | T1 | T6 vs C8 | out_f1 | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o ICL-e versus TixFusion Reference on F1-score. | p. 7 ✓ “and another with the extraction module but without the ICL-based enhancement (denoted as w/o ICL-e).” |
| E28 | T1 | T7 vs C8 | out_precision | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o 2R-DBSCAN versus TixFusion Reference on Precision. | p. 7 ✓ “This method is compared against a single-round DBSCAN approach using a smaller, fixed epsilon value (denoted as w/o 2R-DBSCAN).” |
| E29 | T1 | T7 vs C8 | out_recall | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o 2R-DBSCAN versus TixFusion Reference on Recall. | p. 7 ✓ “This method is compared against a single-round DBSCAN approach using a smaller, fixed epsilon value (denoted as w/o 2R-DBSCAN).” |
| E30 | T1 | T7 vs C8 | out_f1 | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o 2R-DBSCAN versus TixFusion Reference on F1-score. | p. 7 ✓ “This method is compared against a single-round DBSCAN approach using a smaller, fixed epsilon value (denoted as w/o 2R-DBSCAN).” |
| E31 | T1 | T8 vs C8 | out_precision | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o Image versus TixFusion Reference on Precision. | p. 7 ✓ “When evaluating aggregation results without utilizing image data (denoted as w/o Image), we observe only minimal improvements” |
| E32 | T1 | T8 vs C8 | out_recall | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o Image versus TixFusion Reference on Recall. | p. 7 ✓ “When evaluating aggregation results without utilizing image data (denoted as w/o Image), we observe only minimal improvements” |
| E33 | T1 | T8 vs C8 | out_f1 | full sample |  | ai_variant |  | Table 3 | In Aggregation of 1,479 tickets, TixFusion w/o Image versus TixFusion Reference on F1-score. | p. 7 ✓ “When evaluating aggregation results without utilizing image data (denoted as w/o Image), we observe only minimal improvements” |
| E34 | T1 | T9 vs C8 | out_precision | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, ICL-xiaobu_v2 versus TixFusion Reference on Precision. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E35 | T1 | T9 vs C8 | out_recall | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, ICL-xiaobu_v2 versus TixFusion Reference on Recall. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E36 | T1 | T9 vs C8 | out_f1 | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, ICL-xiaobu_v2 versus TixFusion Reference on F1-score. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E37 | T1 | T10 vs C8 | out_precision | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, ICL-conan_v1 versus TixFusion Reference on Precision. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E38 | T1 | T10 vs C8 | out_recall | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, ICL-conan_v1 versus TixFusion Reference on Recall. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E39 | T1 | T10 vs C8 | out_f1 | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, ICL-conan_v1 versus TixFusion Reference on F1-score. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E40 | T1 | T11 vs C8 | out_precision | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, Clustering-xiaobu_v2 versus TixFusion Reference on Precision. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E41 | T1 | T11 vs C8 | out_recall | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, Clustering-xiaobu_v2 versus TixFusion Reference on Recall. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E42 | T1 | T11 vs C8 | out_f1 | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, Clustering-xiaobu_v2 versus TixFusion Reference on F1-score. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E43 | T1 | T12 vs C8 | out_precision | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, Clustering-conan_v1 versus TixFusion Reference on Precision. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E44 | T1 | T12 vs C8 | out_recall | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, Clustering-conan_v1 versus TixFusion Reference on Recall. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E45 | T1 | T12 vs C8 | out_f1 | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, Clustering-conan_v1 versus TixFusion Reference on F1-score. | p. 8 ✓ “We compare acge against two other embedding models from the same benchmark.” |
| E46 | T1 | T13 vs C8 | out_precision | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, LLM-Qwen-2.5-7B versus TixFusion Reference on Precision. | p. 8 ✓ “Its performance is compared against two similarly sized state-of-the-art models: Qwen-2.5-7B [44] and InternLM-2.5-7B [2].” |
| E47 | T1 | T13 vs C8 | out_recall | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, LLM-Qwen-2.5-7B versus TixFusion Reference on Recall. | p. 8 ✓ “Its performance is compared against two similarly sized state-of-the-art models: Qwen-2.5-7B [44] and InternLM-2.5-7B [2].” |
| E48 | T1 | T13 vs C8 | out_f1 | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, LLM-Qwen-2.5-7B versus TixFusion Reference on F1-score. | p. 8 ✓ “Its performance is compared against two similarly sized state-of-the-art models: Qwen-2.5-7B [44] and InternLM-2.5-7B [2].” |
| E49 | T1 | T14 vs C8 | out_precision | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, LLM-InternLM-2.5-7B versus TixFusion Reference on Precision. | p. 8 ✓ “Its performance is compared against two similarly sized state-of-the-art models: Qwen-2.5-7B [44] and InternLM-2.5-7B [2].” |
| E50 | T1 | T14 vs C8 | out_recall | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, LLM-InternLM-2.5-7B versus TixFusion Reference on Recall. | p. 8 ✓ “Its performance is compared against two similarly sized state-of-the-art models: Qwen-2.5-7B [44] and InternLM-2.5-7B [2].” |
| E51 | T1 | T14 vs C8 | out_f1 | full sample |  | ai_variant |  | Table 5 | In Aggregation of 1,479 tickets, LLM-InternLM-2.5-7B versus TixFusion Reference on F1-score. | p. 8 ✓ “Its performance is compared against two similarly sized state-of-the-art models: Qwen-2.5-7B [44] and InternLM-2.5-7B [2].” |
| E52 | T2 | C10 vs C9 | out_rank | full sample |  | ai_vs_no_ai |  | Figure 4 | In Explainability ranking, Text explanation versus Rule-based explanations on Effectiveness and readability rank. | p. 7 ✓ “To validate the role of image data in enhancing explainability, we generate three types of explanations for each group of aggregated tickets: (1) using both text and image data, (2) using only text data, and (3) rule-based explanations.” |
| E53 | T2 | T15 vs C9 | out_rank | full sample |  | ai_vs_no_ai |  | Figure 4 | In Explainability ranking, Text and image explanation versus Rule-based explanations on Effectiveness and readability rank. | p. 7 ✓ “To validate the role of image data in enhancing explainability, we generate three types of explanations for each group of aggregated tickets: (1) using both text and image data, (2) using only text data, and (3) rule-based explanations.” |
| E54 | T2 | T15 vs C10 | out_rank | full sample |  | ai_variant |  | Figure 4 | In Explainability ranking, Text and image explanation versus Text explanation on Effectiveness and readability rank. | p. 7 ✓ “To validate the role of image data in enhancing explainability, we generate three types of explanations for each group of aggregated tickets: (1) using both text and image data, (2) using only text data, and (3) rule-based explanations.” |
| E55 | T3 | T16 vs C11 | out_time | full sample |  | ai_vs_no_ai |  | Table 4 | In Labeling labor cost, Labeling discriminative information versus Labeling connections on Time consumption. | p. 8 ✓ “Labeling of discriminative information: This method aligns with the labeling required by TixFusion and also comprises two steps” |
| E56 | T4 | T17 vs C12 | out_efficiency | full sample |  | pre_vs_post |  |  | In Deployment of TixFusion, TixFusion deployment versus Manual processing on Processing efficiency. | p. 8 ✓ “We have integrated the proposed method, TixFusion, into the ticket handling system of Huawei for trial implementation.” |
| E57 | T5 | T18 vs C13 | out_similarity | full sample |  | ai_vs_no_ai |  | Figure 7 | In Cosine similarity comparison, Extracted discriminative information versus Original defect descriptions on Cosine similarity. | p. 9 ✓ “the higher cosine similarities among the extracted discriminative information highlight the effectiveness of the extraction step in enhancing aggregation accuracy.” |

## b. The exhibits as printed

### Table 1 (p. 3) — Comparison of aggregation performance.

Cells found on the page: 23/23 (table_cells).

| Data | Embedding model | Precision | Recall | 𝐹1-score |
|---|---|---|---|---|
| Raw | acge [22] | 0.163 | 0.332 | 0.219 |
| Raw | conan_v1 [29] | 0.141 | 0.416 | 0.211 |
| Raw | xiaobu_v2 [42] | 0.134 | 0.437 | 0.205 |
| Discriminative | acge | 0.657 | 0.835 | 0.735 |
| Discriminative | conan_v1 | 0.635 | 0.826 | 0.718 |
| Discriminative | xiaobu_v2 | 0.644 | 0.823 | 0.723 |

### Table 2 (p. 6) — Performance comparison of different methods.

Cells found on the page: 15/15 (table_cells).

| Method | Precision | Recall | 𝐹1-score |
|---|---|---|---|
| DBSCAN | 0.107 | 0.599 | 0.181 |
| LiDAR | 0.135 | 0.379 | 0.199 |
| iPACK | 0.124 | 0.348 | 0.182 |
| COLA | 0.203 | 0.657 | 0.310 |
| TixFusion | 0.657 | 0.835 | 0.735 |

### Table 3 (p. 7) — Effectiveness of each component in TixFusion.

Cells found on the page: 16/16 (table_cells).

| Method | Precision | Recall | 𝐹1-score |
|---|---|---|---|
| TixFusion w/o EM | 0.163 | 0.332 | 0.219 |
| TixFusion w/o ICL-e | 0.586 | 0.714 | 0.643 |
| TixFusion w/o 2R-DBSCAN | 0.656 | 0.812 | 0.726 |
| TixFusion w/o Image | 0.654 | 0.830 | 0.732 |
| TixFusion | 0.657 | 0.835 | 0.735 |

### Table 4 (p. 8) — Comparison of labeling methods.

Cells found on the page: 6/6 (table_cells).

| Labeling | Step 1 Prop. | Step 2 Prop. | Time Consumption |
|---|---|---|---|
| Connections | 0.15 | 0.85 | 9.6 person-days |
| Discriminative | 0.5 | 0.5 | 2.0 person-days |

### Table 5 (p. 8) — Comparison of embedding models and LLMs.

Cells found on the page: 36/36 (table_cells).

| Method | Precision | Recall | 𝐹1-score |
|---|---|---|---|
| ICL-xiaobu_v2 [42] | 0.644 | 0.823 | 0.723 |
| ICL-conan_v1 [29] | 0.635 | 0.826 | 0.718 |
| ICL-acge [22] | 0.657 | 0.835 | 0.735 |
| Clustering-xiaobu_v2 [42] | 0.581 | 0.729 | 0.647 |
| Clustering-conan_v1 [29] | 0.554 | 0.676 | 0.609 |
| Clustering-acge [22] | 0.657 | 0.835 | 0.735 |
| LLM-Qwen-2.5-7B [44] | 0.569 | 0.669 | 0.615 |
| LLM-InternLM-2.5-7B [2] | 0.574 | 0.626 | 0.599 |
| LLM-GLM-4-9B [16] | 0.657 | 0.835 | 0.735 |

### Figure 1 (p. 2) — Illustration of duplicate tickets and overview of the ticket handling system.

Flowchart diagram illustrating duplicate tickets and the process of the ticket handling system; contains timestamps and IDs but no analysis numbers.

### Figure 2 (p. 4) — The framework of TixFusion.

Diagram illustrating the offline and online processing pipeline of the TixFusion framework.

### Figure 3 (p. 5) — Illustration of knowledge base construction.

Diagram explaining how knowledge examples are constructed from descriptions.

### Figure 4 (p. 7) — The ranking given by triage engineers.

A stacked bar chart mapping combinations of explanation types to the ranking scores (1, 2, and 3).

| label | value |
|---|---|
| Rank | 1 |
| Rank | 2 |
| Rank | 3 |

Numbers found on the page: 3/3.

### Figure 5 (p. 8) — The deployment of TixFusion on the ticket handling system.

Diagram depicting how TixFusion is deployed into the system workflow.

### Figure 6 (p. 9) — The workflow of an example.

Example illustration showing 5 tickets being processed, grouped, and explained.

### Figure 7 (p. 9) — Similarity matrices of the example.

Heatmap matrices showing cosine similarities between original descriptions and extracted discriminative information.

| label | value |
|---|---|
| colorbar tick | 0.6 |
| colorbar tick | 0.7 |
| colorbar tick | 0.8 |
| colorbar tick | 0.9 |
| colorbar tick | 1.0 |

Numbers found on the page: 5/5.

### Numbers stated in the text

- p. 1 ✓ “With the advancement of mobile Internet technology, the global user base of smart mobile devices has exceeded 4.3 billion [ 17].” — Global user base of smart mobile devices
- p. 1 ✓ “This defect affected approximately 1.5 billion Android users, severely harming Google’s reputation [45].” — Number of Android users affected by the MediaProvider defect
- p. 1 ✓ “A vast volume of tickets is generated every day (e.g., over 3,000 in a top-tier global mobile OS provider).” — Number of tickets generated daily
- p. 1 ✓ “On average, an experienced triage engineer can process only about 40 tickets per day.” — Number of tickets processed per day by an engineer
- p. 2 ✓ “The 𝐹1-score of TixFusion demonstrates a significant improvement of 0.44 compared to baseline methods.” — F1-score improvement compared to baseline methods
- p. 2 ✓ “Furthermore, TixFusion has been deployed in Huawei for over three months, processing more than 200,000 tickets, and improving the processing speed of triage engineers by 3.78 times.” — Duration of deployment, tickets processed, and speed improvement
- p. 3 ✓ “The ticket handling system of Huawei generates over 3,000 tickets per day, presenting a significant challenge to the efficiency of triage engineers.” — Number of tickets generated daily by Huawei
- p. 3 ✓ “Our evaluation in Section5.4 reveals that preparing the dataset for large-scale deployment of existing methods would require over 1,000 person-days.” — Estimated person-days required to prepare the dataset
- p. 3 ✓ “The DBSCAN clustering algorithm is tested with three embedding models from a widely recognized text embedding benchmark MTEB [36] on a test set comprising 1,479 tickets collected from Huawei.” — Size of the test set used
- p. 3 ✓ “In contrast, when discriminative information extracted by the LLM is employed, the average 𝐹1-score improves by 0.514, demonstrating the significant enhancement in aggregation performance achieved by this extraction strategy.” — Average F1-score improvement with LLM extraction
- p. 3 ✓ “The review process is time-consuming, requiring engineers to examine 20% to 30% of the tickets in each group to confirm assignments, with each ticket review taking about one minute.” — Percentage of tickets examined per group and review duration
- p. 4 ✓ “Therefore, we request experienced triage engineers to label a small number (e.g., 10,000 in our scenario) of tickets and extract their knowledge from these labels.” — Number of tickets labeled to construct the knowledge base
- p. 6 ✓ “We collect a total of 11,431 tickets from the production environment of Huawei.” — Total number of tickets collected
- p. 6 ✓ “Among these, 9,952 tickets are used for training, and the remaining 1,479 tickets are utilized to evaluate aggregation performance.” — Number of tickets assigned to training and evaluation sets
- p. 6 ✓ “To ensure comparability between the labor costs of labeling training data for baseline methods and TixFusion, the size of the baseline training dataset is fixed at 2,000 tickets.” — Size of the baseline training dataset
- p. 6 ✓ “The comparative analysis, summarized in Table 2, highlights the superior performance of TixFusion, which achieves an 𝐹1-score of 0.735, significantly outperforming the baseline approaches.” — F1-score achieved by TixFusion
- p. 7 ✓ “As shown in Figure 4, explanations integrating both text and image data are rated as the most effective and readable in over 86% of groups.” — Percentage of groups rating combined explanations as highly effective
- p. 8 ✓ “To evaluate TixFusion’s effectiveness in reducing labeling labor costs, we conducted a study involving two groups of triage engineers tasked with labeling 1,200 tickets using two distinct methods.” — Number of tickets labeled during the labor cost study
- p. 8 ✓ “Labeling discriminative information for 1,200 tickets using TixFusion’s method required only 2.0 person-days, reflecting a 79% reduction in labor compared to labeling connections.” — Person-days and reduction in labor for labeling discriminative information
- p. 8 ✓ “For TixFusion, we estimate that approximately 100,000 labeled tickets will be required to ensure robust performance in large-scale deployment.” — Estimated number of labeled tickets needed for large-scale deployment
- p. 8 ✓ “Based on this scale, we project that TixFusion will require 167 person-days to label the dataset, representing an 89% reduction compared to the 1,480 person-days required by baseline methods.” — Projected person-days and labor reduction for large-scale dataset labeling
- p. 8 ✓ “Over a stable operation period exceeding three months, TixFusion has processed more than 200,000 tickets and has improved the efficiency of triage engineers by 3.78 times.” — Processing period, total tickets handled, and efficiency increase
- p. 9 ✓ “The group comprises five tickets, all reporting the same system defect: the unresponsiveness or malfunction of the “AI navigation bar”.” — Number of duplicate tickets in the sample group
- p. 10 ✓ “Additionally, TixFusion has been deployed in Huawei for over three months, during which it has achieved a 3.78-fold increase in the processing efficiency of triage engineers.” — Deployment duration and processing efficiency boost

## c. The estimates mapped to the estimands

### E1 — In Aggregation of 1,479 tickets, Discriminative with acge versus Raw data with acge on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 1, col Precision, row Discriminative / acge | No controls |  | 0.163 |  |  | 0.657 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “\| Discriminative \| acge \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E1_1 is the main estimate:* Motivating empirical study presented before the main framework evaluation.

### E2 — In Aggregation of 1,479 tickets, Discriminative with acge versus Raw data with acge on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 1, col Recall, row Discriminative / acge | No controls |  | 0.332 |  |  | 0.835 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “\| Discriminative \| acge \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E2_1 is the main estimate:* Motivating empirical study presented before the main framework evaluation.

### E3 — In Aggregation of 1,479 tickets, Discriminative with acge versus Raw data with acge on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 1, col 𝐹1-score, row Discriminative / acge | No controls |  | 0.219 |  |  | 0.735 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “\| Discriminative \| acge \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E3_1 is the main estimate:* Motivating empirical study presented before the main framework evaluation.

### E4 — In Aggregation of 1,479 tickets, Discriminative with conan_v1 versus Raw data with conan_v1 on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 1, col Precision, row Discriminative / conan_v1 | No controls |  | 0.141 |  |  | 0.635 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “\| Discriminative \| conan_v1 \| 0.635 \| 0.826 \| 0.718 \|” |  |

*Why E4_1 is the main estimate:* Motivating empirical study presented before the main framework evaluation.

### E5 — In Aggregation of 1,479 tickets, Discriminative with conan_v1 versus Raw data with conan_v1 on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 1, col Recall, row Discriminative / conan_v1 | No controls |  | 0.416 |  |  | 0.826 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “\| Discriminative \| conan_v1 \| 0.635 \| 0.826 \| 0.718 \|” |  |

*Why E5_1 is the main estimate:* Motivating empirical study presented before the main framework evaluation.

### E6 — In Aggregation of 1,479 tickets, Discriminative with conan_v1 versus Raw data with conan_v1 on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 1, col 𝐹1-score, row Discriminative / conan_v1 | No controls |  | 0.211 |  |  | 0.718 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “\| Discriminative \| conan_v1 \| 0.635 \| 0.826 \| 0.718 \|” |  |

*Why E6_1 is the main estimate:* Motivating empirical study presented before the main framework evaluation.

### E7 — In Aggregation of 1,479 tickets, Discriminative with xiaobu_v2 versus Raw data with xiaobu_v2 on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 1, col Precision, row Discriminative / xiaobu_v2 | No controls |  | 0.134 |  |  | 0.644 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “\| Discriminative \| xiaobu_v2 \| 0.644 \| 0.823 \| 0.723 \|” |  |

*Why E7_1 is the main estimate:* Motivating empirical study presented before the main framework evaluation.

### E8 — In Aggregation of 1,479 tickets, Discriminative with xiaobu_v2 versus Raw data with xiaobu_v2 on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 1, col Recall, row Discriminative / xiaobu_v2 | No controls |  | 0.437 |  |  | 0.823 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “\| Discriminative \| xiaobu_v2 \| 0.644 \| 0.823 \| 0.723 \|” |  |

*Why E8_1 is the main estimate:* Motivating empirical study presented before the main framework evaluation.

### E9 — In Aggregation of 1,479 tickets, Discriminative with xiaobu_v2 versus Raw data with xiaobu_v2 on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 1, col 𝐹1-score, row Discriminative / xiaobu_v2 | No controls |  | 0.205 |  |  | 0.723 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “\| Discriminative \| xiaobu_v2 \| 0.644 \| 0.823 \| 0.723 \|” |  |

*Why E9_1 is the main estimate:* Motivating empirical study presented before the main framework evaluation.

### E10 — In Aggregation of 1,479 tickets, TixFusion versus DBSCAN on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 2, col Precision, row TixFusion | No controls |  | 0.107 |  |  | 0.657 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E10_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E11 — In Aggregation of 1,479 tickets, TixFusion versus DBSCAN on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 2, col Recall, row TixFusion | No controls |  | 0.599 |  |  | 0.835 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E11_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E12 — In Aggregation of 1,479 tickets, TixFusion versus DBSCAN on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 2, col 𝐹1-score, row TixFusion | No controls |  | 0.181 |  |  | 0.735 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” | p. 6 ✓ “The comparative analysis, summarized in Table 2, highlights the superior performance of TixFusion, which achieves an 𝐹1-score of 0.735, significantly outperforming the baseline approaches.” |

*Why E12_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E13 — In Aggregation of 1,479 tickets, TixFusion versus LiDAR on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 2, col Precision, row TixFusion | No controls |  | 0.135 |  |  | 0.657 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E13_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E14 — In Aggregation of 1,479 tickets, TixFusion versus LiDAR on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 2, col Recall, row TixFusion | No controls |  | 0.379 |  |  | 0.835 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E14_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E15 — In Aggregation of 1,479 tickets, TixFusion versus LiDAR on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 2, col 𝐹1-score, row TixFusion | No controls |  | 0.199 |  |  | 0.735 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E15_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E16 — In Aggregation of 1,479 tickets, TixFusion versus iPACK on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 2, col Precision, row TixFusion | No controls |  | 0.124 |  |  | 0.657 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E16_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E17 — In Aggregation of 1,479 tickets, TixFusion versus iPACK on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 2, col Recall, row TixFusion | No controls |  | 0.348 |  |  | 0.835 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E17_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E18 — In Aggregation of 1,479 tickets, TixFusion versus iPACK on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 2, col 𝐹1-score, row TixFusion | No controls |  | 0.182 |  |  | 0.735 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E18_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E19 — In Aggregation of 1,479 tickets, TixFusion versus COLA on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table 2, col Precision, row TixFusion | No controls |  | 0.203 |  |  | 0.657 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E19_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E20 — In Aggregation of 1,479 tickets, TixFusion versus COLA on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 2, col Recall, row TixFusion | No controls |  | 0.657 |  |  | 0.835 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E20_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E21 — In Aggregation of 1,479 tickets, TixFusion versus COLA on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table 2, col 𝐹1-score, row TixFusion | No controls |  | 0.31 |  |  | 0.735 |  |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “\| TixFusion \| 0.657 \| 0.835 \| 0.735 \|” |  |

*Why E21_1 is the main estimate:* Main evaluation of the proposed framework against baseline methods (RQ1).

### E22 — In Aggregation of 1,479 tickets, TixFusion w/o EM versus TixFusion Reference on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table 3, col Precision, row TixFusion w/o EM | No controls |  | 0.657 |  |  | 0.163 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o EM \| 0.163 \| 0.332 \| 0.219 \|” |  |

*Why E22_1 is the main estimate:* Ablation study evaluating the specific impact of the extraction module.

### E23 — In Aggregation of 1,479 tickets, TixFusion w/o EM versus TixFusion Reference on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table 3, col Recall, row TixFusion w/o EM | No controls |  | 0.835 |  |  | 0.332 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o EM \| 0.163 \| 0.332 \| 0.219 \|” |  |

*Why E23_1 is the main estimate:* Ablation study evaluating the specific impact of the extraction module.

### E24 — In Aggregation of 1,479 tickets, TixFusion w/o EM versus TixFusion Reference on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table 3, col 𝐹1-score, row TixFusion w/o EM | No controls |  | 0.735 |  |  | 0.219 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o EM \| 0.163 \| 0.332 \| 0.219 \|” |  |

*Why E24_1 is the main estimate:* Ablation study evaluating the specific impact of the extraction module.

### E25 — In Aggregation of 1,479 tickets, TixFusion w/o ICL-e versus TixFusion Reference on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table 3, col Precision, row TixFusion w/o ICL-e | No controls |  | 0.657 |  |  | 0.586 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o ICL-e \| 0.586 \| 0.714 \| 0.643 \|” |  |

*Why E25_1 is the main estimate:* Ablation study evaluating the specific impact of ICL-based enhancement.

### E26 — In Aggregation of 1,479 tickets, TixFusion w/o ICL-e versus TixFusion Reference on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table 3, col Recall, row TixFusion w/o ICL-e | No controls |  | 0.835 |  |  | 0.714 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o ICL-e \| 0.586 \| 0.714 \| 0.643 \|” |  |

*Why E26_1 is the main estimate:* Ablation study evaluating the specific impact of ICL-based enhancement.

### E27 — In Aggregation of 1,479 tickets, TixFusion w/o ICL-e versus TixFusion Reference on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table 3, col 𝐹1-score, row TixFusion w/o ICL-e | No controls |  | 0.735 |  |  | 0.643 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o ICL-e \| 0.586 \| 0.714 \| 0.643 \|” |  |

*Why E27_1 is the main estimate:* Ablation study evaluating the specific impact of ICL-based enhancement.

### E28 — In Aggregation of 1,479 tickets, TixFusion w/o 2R-DBSCAN versus TixFusion Reference on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table 3, col Precision, row TixFusion w/o 2R-DBSCAN | No controls |  | 0.657 |  |  | 0.656 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o 2R-DBSCAN \| 0.656 \| 0.812 \| 0.726 \|” |  |

*Why E28_1 is the main estimate:* Ablation study evaluating the specific impact of two-round clustering.

### E29 — In Aggregation of 1,479 tickets, TixFusion w/o 2R-DBSCAN versus TixFusion Reference on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table 3, col Recall, row TixFusion w/o 2R-DBSCAN | No controls |  | 0.835 |  |  | 0.812 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o 2R-DBSCAN \| 0.656 \| 0.812 \| 0.726 \|” |  |

*Why E29_1 is the main estimate:* Ablation study evaluating the specific impact of two-round clustering.

### E30 — In Aggregation of 1,479 tickets, TixFusion w/o 2R-DBSCAN versus TixFusion Reference on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table 3, col 𝐹1-score, row TixFusion w/o 2R-DBSCAN | No controls |  | 0.735 |  |  | 0.726 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o 2R-DBSCAN \| 0.656 \| 0.812 \| 0.726 \|” |  |

*Why E30_1 is the main estimate:* Ablation study evaluating the specific impact of two-round clustering.

### E31 — In Aggregation of 1,479 tickets, TixFusion w/o Image versus TixFusion Reference on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table 3, col Precision, row TixFusion w/o Image | No controls |  | 0.657 |  |  | 0.654 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o Image \| 0.654 \| 0.830 \| 0.732 \|” |  |

*Why E31_1 is the main estimate:* Ablation study evaluating the specific impact of image data utilization.

### E32 — In Aggregation of 1,479 tickets, TixFusion w/o Image versus TixFusion Reference on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table 3, col Recall, row TixFusion w/o Image | No controls |  | 0.835 |  |  | 0.83 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o Image \| 0.654 \| 0.830 \| 0.732 \|” |  |

*Why E32_1 is the main estimate:* Ablation study evaluating the specific impact of image data utilization.

### E33 — In Aggregation of 1,479 tickets, TixFusion w/o Image versus TixFusion Reference on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table 3, col 𝐹1-score, row TixFusion w/o Image | No controls |  | 0.735 |  |  | 0.732 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| TixFusion w/o Image \| 0.654 \| 0.830 \| 0.732 \|” |  |

*Why E33_1 is the main estimate:* Ablation study evaluating the specific impact of image data utilization.

### E34 — In Aggregation of 1,479 tickets, ICL-xiaobu_v2 versus TixFusion Reference on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table 5, col Precision, row ICL-xiaobu_v2 [42] | No controls |  | 0.657 |  |  | 0.644 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| ICL-xiaobu_v2 [42] \| 0.644 \| 0.823 \| 0.723 \|” |  |

*Why E34_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E35 — In Aggregation of 1,479 tickets, ICL-xiaobu_v2 versus TixFusion Reference on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table 5, col Recall, row ICL-xiaobu_v2 [42] | No controls |  | 0.835 |  |  | 0.823 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| ICL-xiaobu_v2 [42] \| 0.644 \| 0.823 \| 0.723 \|” |  |

*Why E35_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E36 — In Aggregation of 1,479 tickets, ICL-xiaobu_v2 versus TixFusion Reference on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table 5, col 𝐹1-score, row ICL-xiaobu_v2 [42] | No controls |  | 0.735 |  |  | 0.723 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| ICL-xiaobu_v2 [42] \| 0.644 \| 0.823 \| 0.723 \|” |  |

*Why E36_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E37 — In Aggregation of 1,479 tickets, ICL-conan_v1 versus TixFusion Reference on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | Table 5, col Precision, row ICL-conan_v1 [29] | No controls |  | 0.657 |  |  | 0.635 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| ICL-conan_v1 [29] \| 0.635 \| 0.826 \| 0.718 \|” |  |

*Why E37_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E38 — In Aggregation of 1,479 tickets, ICL-conan_v1 versus TixFusion Reference on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | Table 5, col Recall, row ICL-conan_v1 [29] | No controls |  | 0.835 |  |  | 0.826 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| ICL-conan_v1 [29] \| 0.635 \| 0.826 \| 0.718 \|” |  |

*Why E38_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E39 — In Aggregation of 1,479 tickets, ICL-conan_v1 versus TixFusion Reference on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_1 | main | Table 5, col 𝐹1-score, row ICL-conan_v1 [29] | No controls |  | 0.735 |  |  | 0.718 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| ICL-conan_v1 [29] \| 0.635 \| 0.826 \| 0.718 \|” |  |

*Why E39_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E40 — In Aggregation of 1,479 tickets, Clustering-xiaobu_v2 versus TixFusion Reference on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_1 | main | Table 5, col Precision, row Clustering-xiaobu_v2 [42] | No controls |  | 0.657 |  |  | 0.581 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| Clustering-xiaobu_v2 [42] \| 0.581 \| 0.729 \| 0.647 \|” |  |

*Why E40_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E41 — In Aggregation of 1,479 tickets, Clustering-xiaobu_v2 versus TixFusion Reference on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Table 5, col Recall, row Clustering-xiaobu_v2 [42] | No controls |  | 0.835 |  |  | 0.729 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| Clustering-xiaobu_v2 [42] \| 0.581 \| 0.729 \| 0.647 \|” |  |

*Why E41_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E42 — In Aggregation of 1,479 tickets, Clustering-xiaobu_v2 versus TixFusion Reference on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Table 5, col 𝐹1-score, row Clustering-xiaobu_v2 [42] | No controls |  | 0.735 |  |  | 0.647 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| Clustering-xiaobu_v2 [42] \| 0.581 \| 0.729 \| 0.647 \|” |  |

*Why E42_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E43 — In Aggregation of 1,479 tickets, Clustering-conan_v1 versus TixFusion Reference on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | Table 5, col Precision, row Clustering-conan_v1 [29] | No controls |  | 0.657 |  |  | 0.554 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| Clustering-conan_v1 [29] \| 0.554 \| 0.676 \| 0.609 \|” |  |

*Why E43_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E44 — In Aggregation of 1,479 tickets, Clustering-conan_v1 versus TixFusion Reference on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | Table 5, col Recall, row Clustering-conan_v1 [29] | No controls |  | 0.835 |  |  | 0.676 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| Clustering-conan_v1 [29] \| 0.554 \| 0.676 \| 0.609 \|” |  |

*Why E44_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E45 — In Aggregation of 1,479 tickets, Clustering-conan_v1 versus TixFusion Reference on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_1 | main | Table 5, col 𝐹1-score, row Clustering-conan_v1 [29] | No controls |  | 0.735 |  |  | 0.609 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| Clustering-conan_v1 [29] \| 0.554 \| 0.676 \| 0.609 \|” |  |

*Why E45_1 is the main estimate:* Evaluating choice of embedding models against the chosen TixFusion reference.

### E46 — In Aggregation of 1,479 tickets, LLM-Qwen-2.5-7B versus TixFusion Reference on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | Table 5, col Precision, row LLM-Qwen-2.5-7B [44] | No controls |  | 0.657 |  |  | 0.569 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| LLM-Qwen-2.5-7B [44] \| 0.569 \| 0.669 \| 0.615 \|” |  |

*Why E46_1 is the main estimate:* Evaluating choice of LLMs against the chosen TixFusion reference.

### E47 — In Aggregation of 1,479 tickets, LLM-Qwen-2.5-7B versus TixFusion Reference on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | Table 5, col Recall, row LLM-Qwen-2.5-7B [44] | No controls |  | 0.835 |  |  | 0.669 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| LLM-Qwen-2.5-7B [44] \| 0.569 \| 0.669 \| 0.615 \|” |  |

*Why E47_1 is the main estimate:* Evaluating choice of LLMs against the chosen TixFusion reference.

### E48 — In Aggregation of 1,479 tickets, LLM-Qwen-2.5-7B versus TixFusion Reference on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | Table 5, col 𝐹1-score, row LLM-Qwen-2.5-7B [44] | No controls |  | 0.735 |  |  | 0.615 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| LLM-Qwen-2.5-7B [44] \| 0.569 \| 0.669 \| 0.615 \|” |  |

*Why E48_1 is the main estimate:* Evaluating choice of LLMs against the chosen TixFusion reference.

### E49 — In Aggregation of 1,479 tickets, LLM-InternLM-2.5-7B versus TixFusion Reference on Precision.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_1 | main | Table 5, col Precision, row LLM-InternLM-2.5-7B [2] | No controls |  | 0.657 |  |  | 0.574 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| LLM-InternLM-2.5-7B [2] \| 0.574 \| 0.626 \| 0.599 \|” |  |

*Why E49_1 is the main estimate:* Evaluating choice of LLMs against the chosen TixFusion reference.

### E50 — In Aggregation of 1,479 tickets, LLM-InternLM-2.5-7B versus TixFusion Reference on Recall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_1 | main | Table 5, col Recall, row LLM-InternLM-2.5-7B [2] | No controls |  | 0.835 |  |  | 0.626 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| LLM-InternLM-2.5-7B [2] \| 0.574 \| 0.626 \| 0.599 \|” |  |

*Why E50_1 is the main estimate:* Evaluating choice of LLMs against the chosen TixFusion reference.

### E51 — In Aggregation of 1,479 tickets, LLM-InternLM-2.5-7B versus TixFusion Reference on F1-score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Table 5, col 𝐹1-score, row LLM-InternLM-2.5-7B [2] | No controls |  | 0.735 |  |  | 0.599 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| LLM-InternLM-2.5-7B [2] \| 0.574 \| 0.626 \| 0.599 \|” |  |

*Why E51_1 is the main estimate:* Evaluating choice of LLMs against the chosen TixFusion reference.

### E52 — In Explainability ranking, Text explanation versus Rule-based explanations on Effectiveness and readability rank.

*No estimate mapped.*

### E53 — In Explainability ranking, Text and image explanation versus Rule-based explanations on Effectiveness and readability rank.

*No estimate mapped.*

### E54 — In Explainability ranking, Text and image explanation versus Text explanation on Effectiveness and readability rank.

*No estimate mapped.*

### E55 — In Labeling labor cost, Labeling discriminative information versus Labeling connections on Time consumption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Table 4, col Time Consumption, row Discriminative | No controls |  | 9.6 |  |  | 2.0 |  |  | 79% | 79 | percent_change | percent |  |  |  |  |  |  | p. 8 ✓ “\| Discriminative \| 0.5 \| 0.5 \| 2.0 person-days \|” | p. 8 ✓ “Labeling discriminative information for 1,200 tickets using TixFusion’s method required only 2.0 person-days, reflecting a 79% reduction in labor compared to labeling connections.” |

*Why E55_1 is the main estimate:* Evaluates the labor cost (RQ3).

### E56 — In Deployment of TixFusion, TixFusion deployment versus Manual processing on Processing efficiency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_1 | main | text | No controls |  |  |  |  |  |  |  | 3.78 times | 3.78 | ratio | times |  |  |  |  |  |  | p. 8 ✓ “Over a stable operation period exceeding three months, TixFusion has processed more than 200,000 tickets and has improved the efficiency of triage engineers by 3.78 times.” |  |

*Why E56_1 is the main estimate:* Highlights the real-world impact of the deployment on system efficiency.

### E57 — In Cosine similarity comparison, Extracted discriminative information versus Original defect descriptions on Cosine similarity.

*No estimate mapped.*

### Estimands without a number

- E52: Figure 4 shows ranked effectiveness via stacked bars but contains no precise numbers for a numerical contrast between arms.
- E53: Figure 4 shows ranked effectiveness via stacked bars but contains no precise numbers for a numerical contrast between arms.
- E54: Figure 4 shows ranked effectiveness via stacked bars but contains no precise numbers for a numerical contrast between arms.
- E57: Figure 7 displays heatmaps of cosine similarities without providing explicit numerical effect sizes.

### Effect estimates in the exhibits that belong to no estimand

- text, page 2: Improvement of 0.44 in F1-score for TixFusion compared to baseline methods.
- text, page 3: Average F1-score improvement of 0.514 across three embedding models when using discriminative information extracted by LLM compared to raw data.
- text, page 8: Estimated time consumption of 167 person-days and 89% labor reduction for large-scale labeling projected for 100,000 tickets.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "quasi_experiment" (p. 8 ✓) |
| identification_strategy | "pre_post" (p. 10 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | -1 (p. 8 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper features several interconnected evaluations: an offline clustering benchmark on 1,479 tickets, a human rating of generated explanations, a lab quasi-experiment measuring human labeling time, and a pre-post deployment measuring triage efficiency. We code the study-level experimental design mainly on the basis of the human lab and deployment setups." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Aggregation of 1,479 tickets" |
| task_label | "evaluating_classifying" (p. 3 ✓) |
| soc_major_group | "15" (p. 3 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "This task is carried out entirely by the AI systems in the evaluation; the 'participants' are the tickets themselves." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Raw data with acge" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 3 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "Unsupervised clustering using raw tickets with acge embedding model" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Discriminative with acge" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "Discriminative information extracted by the LLM with acge embedding model" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Raw data with conan_v1" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 3 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "Unsupervised clustering using raw tickets with conan_v1 embedding model" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Discriminative with conan_v1" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "Discriminative information extracted by the LLM with conan_v1 embedding model" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Raw data with xiaobu_v2" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 3 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "Unsupervised clustering using raw tickets with xiaobu_v2 embedding model" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Discriminative with xiaobu_v2" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "Discriminative information extracted by the LLM with xiaobu_v2 embedding model" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "DBSCAN" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 6 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "DBSCAN clustering algorithm on raw tickets" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "LiDAR" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "LiDAR deep learning-based ticket aggregation" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "LiDAR" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "iPACK" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "iPACK incident-aware ticket aggregation method" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "iPACK" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "COLA" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "COLA alert aggregation using LLM reasoning" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "COLA" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "TixFusion" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion framework for ticket aggregation" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "TixFusion Reference" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion framework for ticket aggregation" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 6 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "TixFusion w/o EM" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion without the extraction module" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 7 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "TixFusion w/o ICL-e" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion without ICL-based enhancement" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 7 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "TixFusion w/o 2R-DBSCAN" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion using single-round DBSCAN" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 7 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "TixFusion w/o Image" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion without image data utilization" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 7 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "ICL-xiaobu_v2" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion with xiaobu_v2 embedding for ICL" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 8 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "ICL-conan_v1" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion with conan_v1 embedding for ICL" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 8 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "Clustering-xiaobu_v2" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion with xiaobu_v2 embedding for clustering" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 8 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "Clustering-conan_v1" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion with conan_v1 embedding for clustering" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 8 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "LLM-Qwen-2.5-7B" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion using Qwen-2.5-7B LLM" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "Qwen-2.5-7B" (p. 8 ✓) |
| ai_role | "ai_only" (p. 8 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm T14**

| field | value |
|---|---|
| arm_id | "T14" |
| arm_label | "LLM-InternLM-2.5-7B" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "1,479 tickets collected from Huawei" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 1479 (p. 3 ✓) |
| arm_description | "TixFusion using InternLM-2.5-7B LLM" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "InternLM-2.5-7B" (p. 8 ✓) |
| ai_role | "ai_only" (p. 8 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Explainability ranking" |
| task_label | "evaluating_classifying" (p. 7 ✓) |
| soc_major_group | "15" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Rule-based explanations" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "triage engineers" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Rule-based explanations for ticket groups" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C10**

| field | value |
|---|---|
| arm_id | "C10" |
| arm_label | "Text explanation" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "triage engineers" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Explanations generated using only text data" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_prepares_inputs" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T15**

| field | value |
|---|---|
| arm_id | "T15" |
| arm_label | "Text and image explanation" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "triage engineers" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Explanations generated using both text and image data" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B and GLM-4V-9B" (p. 6 ✓) |
| ai_role | "ai_prepares_inputs" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Labeling labor cost" |
| task_label | "finding_information" (p. 8 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "closed" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Participants are not using an AI tool themselves; instead, the study compares the manual work required to label data for an AI model (discriminative info) vs conventional models (connections)." |

**Arm C11**

| field | value |
|---|---|
| arm_id | "C11" |
| arm_label | "Labeling connections" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "two groups of triage engineers" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Manual labeling of connections between tickets" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T16**

| field | value |
|---|---|
| arm_id | "T16" |
| arm_label | "Labeling discriminative information" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "two groups of triage engineers" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Manual labeling of discriminative information" (p. 8 ✓) |
| arm_notes | "No AI is used during the task. The condition merely evaluates the manual labor required by the data structure needed by the AI framework." |
| ai_model | null |
| ai_role | "other" [proposed: manual_labeling_for_ai] (p. 8 ✓) |
| ai_use_required | "required" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Deployment of TixFusion" |
| task_label | "evaluating_classifying" (p. 1 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C12**

| field | value |
|---|---|
| arm_id | "C12" |
| arm_label | "Manual processing" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 2 ✓) |
| sample_population | "triage engineers at Huawei" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Manual ticket processing without TixFusion" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T17**

| field | value |
|---|---|
| arm_id | "T17" |
| arm_label | "TixFusion deployment" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "triage engineers at Huawei" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Ticket processing with deployed TixFusion system" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "TixFusion" (p. 8 ✓) |
| ai_role | "ai_prepares_inputs" (p. 9 ✓) |
| ai_use_required | "required" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "adoption" (p. 8 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Cosine similarity comparison" |
| task_label | "data_analysis" (p. 9 ✓) |
| soc_major_group | "15" (p. 9 ✓) |
| task_structure | "closed" (p. 9 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "This entry is purely descriptive calculation by the researchers and will likely be flagged as an analysis entry, not a human task." |

**Arm C13**

| field | value |
|---|---|
| arm_id | "C13" |
| arm_label | "Original defect descriptions" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 9 ✗) |
| sample_population | "a group of duplicate tickets" (p. 9 ✓) |
| sample_population_type | "ai_alone" (p. 9 ✓) |
| sample_expertise | "not_applicable" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 9 ✗) |
| arm_description | "Original defect descriptions" (p. 9 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T18**

| field | value |
|---|---|
| arm_id | "T18" |
| arm_label | "Extracted discriminative information" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "a group of duplicate tickets" (p. 9 ✓) |
| sample_population_type | "ai_alone" (p. 9 ✓) |
| sample_expertise | "not_applicable" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Discriminative information extracted by LLM" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GLM-4-9B" (p. 6 ✓) |
| ai_role | "ai_only" (p. 9 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

## The assembled record and its checks

5 task(s), 31 arm(s), 79 result row(s) (26 reference-arm rows, 79 marked main). Quotes found: 528/532.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Precision | full sample |  | reference | ✓ |  | 0.163 |  |  |  |  | Table 1, col Precision, row Discriminative / acge |
| T1 | T1 | C | Precision | full sample |  | main | ✓ |  | 0.657 |  |  |  |  | Table 1, col Precision, row Discriminative / acge |
| T1 | C |  | Recall | full sample |  | reference | ✓ |  | 0.332 |  |  |  |  | Table 1, col Recall, row Discriminative / acge |
| T1 | T1 | C | Recall | full sample |  | main | ✓ |  | 0.835 |  |  |  |  | Table 1, col Recall, row Discriminative / acge |
| T1 | C |  | F1-score | full sample |  | reference | ✓ |  | 0.219 |  |  |  |  | Table 1, col 𝐹1-score, row Discriminative / acge |
| T1 | T1 | C | F1-score | full sample |  | main | ✓ |  | 0.735 |  |  |  |  | Table 1, col 𝐹1-score, row Discriminative / acge |
| T1 | C2 |  | Precision | full sample |  | reference | ✓ |  | 0.141 |  |  |  |  | Table 1, col Precision, row Discriminative / conan_v1 |
| T1 | T2 | C2 | Precision | full sample |  | main | ✓ |  | 0.635 |  |  |  |  | Table 1, col Precision, row Discriminative / conan_v1 |
| T1 | C2 |  | Recall | full sample |  | reference | ✓ |  | 0.416 |  |  |  |  | Table 1, col Recall, row Discriminative / conan_v1 |
| T1 | T2 | C2 | Recall | full sample |  | main | ✓ |  | 0.826 |  |  |  |  | Table 1, col Recall, row Discriminative / conan_v1 |
| T1 | C2 |  | F1-score | full sample |  | reference | ✓ |  | 0.211 |  |  |  |  | Table 1, col 𝐹1-score, row Discriminative / conan_v1 |
| T1 | T2 | C2 | F1-score | full sample |  | main | ✓ |  | 0.718 |  |  |  |  | Table 1, col 𝐹1-score, row Discriminative / conan_v1 |
| T1 | C3 |  | Precision | full sample |  | reference | ✓ |  | 0.134 |  |  |  |  | Table 1, col Precision, row Discriminative / xiaobu_v2 |
| T1 | T3 | C3 | Precision | full sample |  | main | ✓ |  | 0.644 |  |  |  |  | Table 1, col Precision, row Discriminative / xiaobu_v2 |
| T1 | C3 |  | Recall | full sample |  | reference | ✓ |  | 0.437 |  |  |  |  | Table 1, col Recall, row Discriminative / xiaobu_v2 |
| T1 | T3 | C3 | Recall | full sample |  | main | ✓ |  | 0.823 |  |  |  |  | Table 1, col Recall, row Discriminative / xiaobu_v2 |
| T1 | C3 |  | F1-score | full sample |  | reference | ✓ |  | 0.205 |  |  |  |  | Table 1, col 𝐹1-score, row Discriminative / xiaobu_v2 |
| T1 | T3 | C3 | F1-score | full sample |  | main | ✓ |  | 0.723 |  |  |  |  | Table 1, col 𝐹1-score, row Discriminative / xiaobu_v2 |
| T1 | C4 |  | Precision | full sample |  | reference | ✓ |  | 0.107 |  |  |  |  | Table 2, col Precision, row TixFusion |
| T1 | T4 | C4 | Precision | full sample |  | main | ✓ |  | 0.657 |  |  |  |  | Table 2, col Precision, row TixFusion |
| T1 | C4 |  | Recall | full sample |  | reference | ✓ |  | 0.599 |  |  |  |  | Table 2, col Recall, row TixFusion |
| T1 | T4 | C4 | Recall | full sample |  | main | ✓ |  | 0.835 |  |  |  |  | Table 2, col Recall, row TixFusion |
| T1 | C4 |  | F1-score | full sample |  | reference | ✓ |  | 0.181 |  |  |  |  | Table 2, col 𝐹1-score, row TixFusion |
| T1 | T4 | C4 | F1-score | full sample |  | main | ✓ |  | 0.735 |  |  |  |  | Table 2, col 𝐹1-score, row TixFusion |
| T1 | C5 |  | Precision | full sample |  | reference | ✓ |  | 0.135 |  |  |  |  | Table 2, col Precision, row TixFusion |
| T1 | T4 | C5 | Precision | full sample |  | main | ✓ |  | 0.657 |  |  |  |  | Table 2, col Precision, row TixFusion |
| T1 | C5 |  | Recall | full sample |  | reference | ✓ |  | 0.379 |  |  |  |  | Table 2, col Recall, row TixFusion |
| T1 | T4 | C5 | Recall | full sample |  | main | ✓ |  | 0.835 |  |  |  |  | Table 2, col Recall, row TixFusion |
| T1 | C5 |  | F1-score | full sample |  | reference | ✓ |  | 0.199 |  |  |  |  | Table 2, col 𝐹1-score, row TixFusion |
| T1 | T4 | C5 | F1-score | full sample |  | main | ✓ |  | 0.735 |  |  |  |  | Table 2, col 𝐹1-score, row TixFusion |
| T1 | C6 |  | Precision | full sample |  | reference | ✓ |  | 0.124 |  |  |  |  | Table 2, col Precision, row TixFusion |
| T1 | T4 | C6 | Precision | full sample |  | main | ✓ |  | 0.657 |  |  |  |  | Table 2, col Precision, row TixFusion |
| T1 | C6 |  | Recall | full sample |  | reference | ✓ |  | 0.348 |  |  |  |  | Table 2, col Recall, row TixFusion |
| T1 | T4 | C6 | Recall | full sample |  | main | ✓ |  | 0.835 |  |  |  |  | Table 2, col Recall, row TixFusion |
| T1 | C6 |  | F1-score | full sample |  | reference | ✓ |  | 0.182 |  |  |  |  | Table 2, col 𝐹1-score, row TixFusion |
| T1 | T4 | C6 | F1-score | full sample |  | main | ✓ |  | 0.735 |  |  |  |  | Table 2, col 𝐹1-score, row TixFusion |
| T1 | C7 |  | Precision | full sample |  | reference | ✓ |  | 0.203 |  |  |  |  | Table 2, col Precision, row TixFusion |
| T1 | T4 | C7 | Precision | full sample |  | main | ✓ |  | 0.657 |  |  |  |  | Table 2, col Precision, row TixFusion |
| T1 | C7 |  | Recall | full sample |  | reference | ✓ |  | 0.657 |  |  |  |  | Table 2, col Recall, row TixFusion |
| T1 | T4 | C7 | Recall | full sample |  | main | ✓ |  | 0.835 |  |  |  |  | Table 2, col Recall, row TixFusion |
| T1 | C7 |  | F1-score | full sample |  | reference | ✓ |  | 0.31 |  |  |  |  | Table 2, col 𝐹1-score, row TixFusion |
| T1 | T4 | C7 | F1-score | full sample |  | main | ✓ |  | 0.735 |  |  |  |  | Table 2, col 𝐹1-score, row TixFusion |
| T1 | C8 |  | Precision | full sample |  | reference | ✓ |  | 0.657 |  |  |  |  | Table 3, col Precision, row TixFusion w/o EM |
| T1 | T5 | C8 | Precision | full sample |  | main | ✓ |  | 0.163 |  |  |  |  | Table 3, col Precision, row TixFusion w/o EM |
| T1 | C8 |  | Recall | full sample |  | reference | ✓ |  | 0.835 |  |  |  |  | Table 3, col Recall, row TixFusion w/o EM |
| T1 | T5 | C8 | Recall | full sample |  | main | ✓ |  | 0.332 |  |  |  |  | Table 3, col Recall, row TixFusion w/o EM |
| T1 | C8 |  | F1-score | full sample |  | reference | ✓ |  | 0.735 |  |  |  |  | Table 3, col 𝐹1-score, row TixFusion w/o EM |
| T1 | T5 | C8 | F1-score | full sample |  | main | ✓ |  | 0.219 |  |  |  |  | Table 3, col 𝐹1-score, row TixFusion w/o EM |
| T1 | T6 | C8 | Precision | full sample |  | main | ✓ |  | 0.586 |  |  |  |  | Table 3, col Precision, row TixFusion w/o ICL-e |
| T1 | T6 | C8 | Recall | full sample |  | main | ✓ |  | 0.714 |  |  |  |  | Table 3, col Recall, row TixFusion w/o ICL-e |
| T1 | T6 | C8 | F1-score | full sample |  | main | ✓ |  | 0.643 |  |  |  |  | Table 3, col 𝐹1-score, row TixFusion w/o ICL-e |
| T1 | T7 | C8 | Precision | full sample |  | main | ✓ |  | 0.656 |  |  |  |  | Table 3, col Precision, row TixFusion w/o 2R-DBSCAN |
| T1 | T7 | C8 | Recall | full sample |  | main | ✓ |  | 0.812 |  |  |  |  | Table 3, col Recall, row TixFusion w/o 2R-DBSCAN |
| T1 | T7 | C8 | F1-score | full sample |  | main | ✓ |  | 0.726 |  |  |  |  | Table 3, col 𝐹1-score, row TixFusion w/o 2R-DBSCAN |
| T1 | T8 | C8 | Precision | full sample |  | main | ✓ |  | 0.654 |  |  |  |  | Table 3, col Precision, row TixFusion w/o Image |
| T1 | T8 | C8 | Recall | full sample |  | main | ✓ |  | 0.83 |  |  |  |  | Table 3, col Recall, row TixFusion w/o Image |
| T1 | T8 | C8 | F1-score | full sample |  | main | ✓ |  | 0.732 |  |  |  |  | Table 3, col 𝐹1-score, row TixFusion w/o Image |
| T1 | T9 | C8 | Precision | full sample |  | main | ✓ |  | 0.644 |  |  |  |  | Table 5, col Precision, row ICL-xiaobu_v2 [42] |
| T1 | T9 | C8 | Recall | full sample |  | main | ✓ |  | 0.823 |  |  |  |  | Table 5, col Recall, row ICL-xiaobu_v2 [42] |
| T1 | T9 | C8 | F1-score | full sample |  | main | ✓ |  | 0.723 |  |  |  |  | Table 5, col 𝐹1-score, row ICL-xiaobu_v2 [42] |
| T1 | T10 | C8 | Precision | full sample |  | main | ✓ |  | 0.635 |  |  |  |  | Table 5, col Precision, row ICL-conan_v1 [29] |
| T1 | T10 | C8 | Recall | full sample |  | main | ✓ |  | 0.826 |  |  |  |  | Table 5, col Recall, row ICL-conan_v1 [29] |
| T1 | T10 | C8 | F1-score | full sample |  | main | ✓ |  | 0.718 |  |  |  |  | Table 5, col 𝐹1-score, row ICL-conan_v1 [29] |
| T1 | T11 | C8 | Precision | full sample |  | main | ✓ |  | 0.581 |  |  |  |  | Table 5, col Precision, row Clustering-xiaobu_v2 [42] |
| T1 | T11 | C8 | Recall | full sample |  | main | ✓ |  | 0.729 |  |  |  |  | Table 5, col Recall, row Clustering-xiaobu_v2 [42] |
| T1 | T11 | C8 | F1-score | full sample |  | main | ✓ |  | 0.647 |  |  |  |  | Table 5, col 𝐹1-score, row Clustering-xiaobu_v2 [42] |
| T1 | T12 | C8 | Precision | full sample |  | main | ✓ |  | 0.554 |  |  |  |  | Table 5, col Precision, row Clustering-conan_v1 [29] |
| T1 | T12 | C8 | Recall | full sample |  | main | ✓ |  | 0.676 |  |  |  |  | Table 5, col Recall, row Clustering-conan_v1 [29] |
| T1 | T12 | C8 | F1-score | full sample |  | main | ✓ |  | 0.609 |  |  |  |  | Table 5, col 𝐹1-score, row Clustering-conan_v1 [29] |
| T1 | T13 | C8 | Precision | full sample |  | main | ✓ |  | 0.569 |  |  |  |  | Table 5, col Precision, row LLM-Qwen-2.5-7B [44] |
| T1 | T13 | C8 | Recall | full sample |  | main | ✓ |  | 0.669 |  |  |  |  | Table 5, col Recall, row LLM-Qwen-2.5-7B [44] |
| T1 | T13 | C8 | F1-score | full sample |  | main | ✓ |  | 0.615 |  |  |  |  | Table 5, col 𝐹1-score, row LLM-Qwen-2.5-7B [44] |
| T1 | T14 | C8 | Precision | full sample |  | main | ✓ |  | 0.574 |  |  |  |  | Table 5, col Precision, row LLM-InternLM-2.5-7B [2] |
| T1 | T14 | C8 | Recall | full sample |  | main | ✓ |  | 0.626 |  |  |  |  | Table 5, col Recall, row LLM-InternLM-2.5-7B [2] |
| T1 | T14 | C8 | F1-score | full sample |  | main | ✓ |  | 0.599 |  |  |  |  | Table 5, col 𝐹1-score, row LLM-InternLM-2.5-7B [2] |
| T3 | C11 |  | Time consumption | full sample |  | reference | ✓ |  | 9.6 |  |  |  |  | Table 4, col Time Consumption, row Discriminative |
| T3 | T16 | C11 | Time consumption | full sample |  | main | ✓ |  | 2.0 |  | 79% |  |  | Table 4, col Time Consumption, row Discriminative |
| T4 | C12 |  | Processing efficiency | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T17 | C12 | Processing efficiency | full sample |  | main | ✓ |  |  |  | 3.78 times |  |  | text |

### Checks: 12 failing, 366 warnings

- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 2): "carefully review the text and images uploaded by beta users before making assignments"
- **fail** `tasks[4].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 9): "The relatively low cosine similarities among the original descriptions indicate challenges in grouping the tickets direc"
- **fail** `tasks[4].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 9): "The relatively low cosine similarities among the original descriptions indicate challenges in grouping the tickets direc"
- **fail** `tasks[4].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 9): "The relatively low cosine similarities among the original descriptions indicate challenges in grouping the tickets direc"
- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `estimates[E55_1]` source_cell_mismatch: effect 79 is not printed in the cited cell “2.0 person-days” (Table 4, row “Discriminative”, column “Time Consumption”)
- **fail** `estimates[E1_1]` duplicate_source_cell: 3 estimates cite the same cell (Table 1, row 3, column 2): E1_1, E4_1, E7_1
- **fail** `estimates[E2_1]` duplicate_source_cell: 3 estimates cite the same cell (Table 1, row 3, column 3): E2_1, E5_1, E8_1
- **fail** `estimates[E3_1]` duplicate_source_cell: 3 estimates cite the same cell (Table 1, row 3, column 4): E3_1, E6_1, E9_1
- **fail** `estimates[E10_1]` duplicate_source_cell: 4 estimates cite the same cell (Table 2, row 4, column 1): E10_1, E13_1, E16_1, E19_1
- **fail** `estimates[E11_1]` duplicate_source_cell: 4 estimates cite the same cell (Table 2, row 4, column 2): E11_1, E14_1, E17_1, E20_1
- **fail** `estimates[E12_1]` duplicate_source_cell: 4 estimates cite the same cell (Table 2, row 4, column 3): E12_1, E15_1, E18_1, E21_1
- **info** `tasks[2].results[1].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **warn** `estimates[E1_1]` number_not_in_source_row: mean_ref = 0.163 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E2_1]` number_not_in_source_row: mean_ref = 0.332 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E3_1]` number_not_in_source_row: mean_ref = 0.219 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E4_1]` number_not_in_source_row: mean_ref = 0.141 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E4_1]` number_not_in_source_row: mean_treat = 0.635 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E5_1]` number_not_in_source_row: mean_ref = 0.416 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E5_1]` number_not_in_source_row: mean_treat = 0.826 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E6_1]` number_not_in_source_row: mean_ref = 0.211 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E6_1]` number_not_in_source_row: mean_treat = 0.718 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E7_1]` number_not_in_source_row: mean_ref = 0.134 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E7_1]` number_not_in_source_row: mean_treat = 0.644 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E8_1]` number_not_in_source_row: mean_ref = 0.437 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E8_1]` number_not_in_source_row: mean_treat = 0.823 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E9_1]` number_not_in_source_row: mean_ref = 0.205 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E9_1]` number_not_in_source_row: mean_treat = 0.723 is not in the cited row “Discriminative” nor its SE row
- **warn** `estimates[E10_1]` number_not_in_source_row: mean_ref = 0.107 is not in the cited row “TixFusion” nor its SE row
- **warn** `estimates[E11_1]` number_not_in_source_row: mean_ref = 0.599 is not in the cited row “TixFusion” nor its SE row
- **warn** `estimates[E12_1]` number_not_in_source_row: mean_ref = 0.181 is not in the cited row “TixFusion” nor its SE row
- **warn** `estimates[E13_1]` number_not_in_source_row: mean_ref = 0.135 is not in the cited row “TixFusion” nor its SE row
- **warn** `estimates[E14_1]` number_not_in_source_row: mean_ref = 0.379 is not in the cited row “TixFusion” nor its SE row
- **warn** `estimates[E15_1]` number_not_in_source_row: mean_ref = 0.199 is not in the cited row “TixFusion” nor its SE row
- **warn** `estimates[E16_1]` number_not_in_source_row: mean_ref = 0.124 is not in the cited row “TixFusion” nor its SE row
- **warn** `estimates[E17_1]` number_not_in_source_row: mean_ref = 0.348 is not in the cited row “TixFusion” nor its SE row
- **warn** `estimates[E18_1]` number_not_in_source_row: mean_ref = 0.182 is not in the cited row “TixFusion” nor its SE row
- **warn** `estimates[E19_1]` number_not_in_source_row: mean_ref = 0.203 is not in the cited row “TixFusion” nor its SE row
- **warn** `estimates[E21_1]` number_not_in_source_row: mean_ref = 0.31 is not in the cited row “TixFusion” nor its SE row
- **warn** `estimates[E22_1]` number_not_in_source_row: mean_ref = 0.657 is not in the cited row “TixFusion w/o EM” nor its SE row
- **warn** `estimates[E23_1]` number_not_in_source_row: mean_ref = 0.835 is not in the cited row “TixFusion w/o EM” nor its SE row
- **warn** `estimates[E24_1]` number_not_in_source_row: mean_ref = 0.735 is not in the cited row “TixFusion w/o EM” nor its SE row
- **warn** `estimates[E25_1]` number_not_in_source_row: mean_ref = 0.657 is not in the cited row “TixFusion w/o ICL-e” nor its SE row
- **warn** `estimates[E26_1]` number_not_in_source_row: mean_ref = 0.835 is not in the cited row “TixFusion w/o ICL-e” nor its SE row
- **warn** `estimates[E27_1]` number_not_in_source_row: mean_ref = 0.735 is not in the cited row “TixFusion w/o ICL-e” nor its SE row
- **warn** `estimates[E28_1]` number_not_in_source_row: mean_ref = 0.657 is not in the cited row “TixFusion w/o 2R-DBSCAN” nor its SE row
- **warn** `estimates[E29_1]` number_not_in_source_row: mean_ref = 0.835 is not in the cited row “TixFusion w/o 2R-DBSCAN” nor its SE row
- **warn** `estimates[E30_1]` number_not_in_source_row: mean_ref = 0.735 is not in the cited row “TixFusion w/o 2R-DBSCAN” nor its SE row
- **warn** `estimates[E31_1]` number_not_in_source_row: mean_ref = 0.657 is not in the cited row “TixFusion w/o Image” nor its SE row
- **warn** `estimates[E32_1]` number_not_in_source_row: mean_ref = 0.835 is not in the cited row “TixFusion w/o Image” nor its SE row
- **warn** `estimates[E33_1]` number_not_in_source_row: mean_ref = 0.735 is not in the cited row “TixFusion w/o Image” nor its SE row
- **warn** `estimates[E34_1]` number_not_in_source_row: mean_ref = 0.657 is not in the cited row “ICL-xiaobu_v2 [42]” nor its SE row
- **warn** `estimates[E35_1]` number_not_in_source_row: mean_ref = 0.835 is not in the cited row “ICL-xiaobu_v2 [42]” nor its SE row
- **warn** `estimates[E36_1]` number_not_in_source_row: mean_ref = 0.735 is not in the cited row “ICL-xiaobu_v2 [42]” nor its SE row
- **warn** `estimates[E37_1]` number_not_in_source_row: mean_ref = 0.657 is not in the cited row “ICL-conan_v1 [29]” nor its SE row
- **warn** `estimates[E38_1]` number_not_in_source_row: mean_ref = 0.835 is not in the cited row “ICL-conan_v1 [29]” nor its SE row
- **warn** `estimates[E39_1]` number_not_in_source_row: mean_ref = 0.735 is not in the cited row “ICL-conan_v1 [29]” nor its SE row
- **warn** `estimates[E40_1]` number_not_in_source_row: mean_ref = 0.657 is not in the cited row “Clustering-xiaobu_v2 [42]” nor its SE row
- **warn** `estimates[E41_1]` number_not_in_source_row: mean_ref = 0.835 is not in the cited row “Clustering-xiaobu_v2 [42]” nor its SE row
- **warn** `estimates[E42_1]` number_not_in_source_row: mean_ref = 0.735 is not in the cited row “Clustering-xiaobu_v2 [42]” nor its SE row
- **warn** `estimates[E43_1]` number_not_in_source_row: mean_ref = 0.657 is not in the cited row “Clustering-conan_v1 [29]” nor its SE row
- **warn** `estimates[E44_1]` number_not_in_source_row: mean_ref = 0.835 is not in the cited row “Clustering-conan_v1 [29]” nor its SE row
- **warn** `estimates[E45_1]` number_not_in_source_row: mean_ref = 0.735 is not in the cited row “Clustering-conan_v1 [29]” nor its SE row
- **warn** `estimates[E46_1]` number_not_in_source_row: mean_ref = 0.657 is not in the cited row “LLM-Qwen-2.5-7B [44]” nor its SE row
- **warn** `estimates[E47_1]` number_not_in_source_row: mean_ref = 0.835 is not in the cited row “LLM-Qwen-2.5-7B [44]” nor its SE row
- **warn** `estimates[E48_1]` number_not_in_source_row: mean_ref = 0.735 is not in the cited row “LLM-Qwen-2.5-7B [44]” nor its SE row
- **warn** `estimates[E49_1]` number_not_in_source_row: mean_ref = 0.657 is not in the cited row “LLM-InternLM-2.5-7B [2]” nor its SE row
- **warn** `estimates[E50_1]` number_not_in_source_row: mean_ref = 0.835 is not in the cited row “LLM-InternLM-2.5-7B [2]” nor its SE row
- **warn** `estimates[E51_1]` number_not_in_source_row: mean_ref = 0.735 is not in the cited row “LLM-InternLM-2.5-7B [2]” nor its SE row
- **warn** `estimates[E55_1]` number_not_in_source_row: mean_ref = 9.6 is not in the cited row “Discriminative” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Raw” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Raw” of Table 1 carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 31 of 31; outcomes 7 of 7
- estimands: 57 in both runs, 0 only here, 0 only in r2
- estimates: 53 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 16/20, arms 235/248
- design cells over 0 runs and the primary: 269 agree, 11 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `tasks[0].soc_major_group`: '15' by 2 of 3 readings; also not_applicable (1)
- `tasks[2].task_label`: 'evaluating_classifying' by 2 of 3 readings; also finding_information (1)
- `tasks[2].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[2].arms[1].ai_role`: 'none' by 2 of 3 readings; also other (1)
- `tasks[2].arms[1].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[2].arms[1].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[3].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[3].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also experimental_access (1)
- `tasks[4].task_label`: 'data_analysis' by 2 of 3 readings; also evaluating_classifying (1)
- `tasks[4].soc_major_group`: '15' by 2 of 3 readings; also not_applicable (1)
