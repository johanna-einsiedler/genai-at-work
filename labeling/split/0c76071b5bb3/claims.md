# The abstract's claims — Generative AI at Work (0c76071b5bb3)

Two calls run 2026-11-17 06:52 with gemini-3.1-pro-preview, prompt version de773e57b5; 15,642 input and 9,912 output tokens, about $0.15. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–10 (23,920 characters, ending at heading: 2 Our Setting: LLMs for Customer Support), 128 sentences.

6 sentences, 4 results: 1 with a number, 3 without (1 given one by the introduction); 4 restated in the introduction. Against the record: 0 exact, 2 consistent, 2 partial, 0 none; 5/7 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | New AI tools have the potential to change the way workers perform and learn, but little is known about their impacts on the job. |  |  |  |  |  |  |
| A2 | method | In this paper, we study the staggered introduction of a generative AI-based conversational assistant using data from 5,179 customer support agents. | 5,179 |  |  |  |  |  |
| A3 | result | Access to the tool increases productivity, as measured by issues resolved per hour, by 14% on average, including a 34% improvement for novice and low-skilled workers but with minimal impact on experienced and highly skilled workers. | 14%, 34% | I5 (p. 3): “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” I31 (p. 4): “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” I34 (p. 4): “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” I36 (p. 4): “In contrast, we find minimal impacts on the productivity of more-experienced or more-skilled workers.” | est_E1_table2_col6, est_E16_text_q1 | partial | 14% (abstract): exact in est_E1_table2_col6.text_quote; 34% (abstract): exact in est_E16_text_q1.quote; 14% (I5): exact in est_E1_table2_col6.text_quote; 14% (I31): exact in est_E1_table2_col6.text_quote; 34% (I34): exact in est_E16_text_q1.quote | The claim rests on computed percentage changes (14% and 34%) that are not printed as such in the record, which instead provides the underlying regression coefficients of 0.138 and 0.29 log points; additionally, the record lacks estimates for the impact on experienced and highly skilled workers. ⚑ every stated number printed, but not called exact |
| A4 | result | We provide suggestive evidence that the AI model disseminates the best practices of more able workers and helps newer workers move down the experience curve. |  | I6 (p. 3): “In contrast to studies of prior waves of computerization, we find that these gains accrue disproportionately to less-experienced and lower-skill workers.2 We argue that this occurs because generative AI systems work by capturing and disseminating the patterns of behavior that characterize the most productive agents, including knowledge that has eluded automation from earlier waves of computerization.” I35 (p. 4): “Access to the AI tool helps newer agents move more quickly down the experience curve: treated agents with two months of tenure perform just as well as untreated agents with more than six months of tenure.” I45 (p. 5): “Finally, we analyze the text of agents’ chats and provide suggestive evidence that access to AI drives convergence in communication patterns: low-skill agents begin communicating more like high-skill agents.” | est_E50_text | partial | two (I35): not printed; six (I35): not printed | The record supports the dissemination of best practices with a descriptive increase in text similarity between high- and low-skill workers (from 0.55 to 0.61), but it lacks a direct contrast estimate showing that newer agents with two months of tenure perform as well as untreated agents with six months of tenure. |
| A5 | result | In addition, we find that AI assistance improves customer sentiment, increases employee retention, and may lead to worker learning. |  | I42 (p. 5): “We also find that engagement with AI recommendations can generate durable learning.” I50 (p. 5): “We show that access to AI assistance markedly improves how customers treat agents, as measured by the sentiment of their chat messages.” I52 (p. 5): “These changes come alongside a substantial decrease in worker attrition, which is driven by the retention of newer workers.” I53 (p. 5): “OuroverallfindingsshowthataccesstogenerativeAIcanincreasetheproductivityandretention of individual workers.” | est_E11_table4_col1, est_E31_text, est_E45_text, est_E46_text | consistent |  |  |
| A6 | result | Our results suggest that access to generative AI can increase productivity, with large heterogeneity in effects across workers. |  | I33 (p. 4): “The productivity impacts of AI assistance are highly uneven.” I53 (p. 5): “OuroverallfindingsshowthataccesstogenerativeAIcanincreasetheproductivityandretention of individual workers.” | est_E1_table2_col6, est_E16_text_q1, est_E24_text_q1 | consistent |  |  |

## Claims the record does not back in full

- **A3** (partial): “Access to the tool increases productivity, as measured by issues resolved per hour, by 14% on average, including a 34% improvement for novice and low-skilled workers but with minimal impact on experienced and highly skilled workers.” — The claim rests on computed percentage changes (14% and 34%) that are not printed as such in the record, which instead provides the underlying regression coefficients of 0.138 and 0.29 log points; additionally, the record lacks estimates for the impact on experienced and highly skilled workers.
- **A4** (partial): “We provide suggestive evidence that the AI model disseminates the best practices of more able workers and helps newer workers move down the experience curve.” — The record supports the dissemination of best practices with a descriptive increase in text similarity between high- and low-skill workers (from 0.55 to 0.61), but it lacks a direct contrast estimate showing that newer agents with two months of tenure perform as well as untreated agents with six months of tenure.

## Main estimates no claim rests on

- est_E3_table3_col5: In T1, T1 versus C1 on O2, for Full sample — -0.0851*** (Table 3, col (5) Log(AHT), row Post AI X Ever Treated)
- est_E4_table3_col6: In T1, T1 versus C1 on O3, for Full sample — 0.149*** (Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated)
- est_E5_table3_col7: In T1, T1 versus C1 on O4, for Full sample — 0.00973* (Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated)
- est_E6_table3_col8: In T1, T1 versus C1 on O5, for Full sample — -0.000406 (Table 3, col (8) Log(NPS), row Post AI X Ever Treated)
- est_E12_table4_col2: In T1, T1 versus C1 on O7, for Full sample — 0.0198*** (Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated)
- est_E15_text: In T1, T1 versus C1 on O8, for Full sample, at Event time -10 to 5 months — -25% (text)
- est_E37_text_q1: In T1, T1 versus C1 on O1, for Initial Adherence at AI Deployment (Q1 to Q5) — 10% (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E1_table2_col6 | main | In T1, T1 versus C1 on O1, for Full sample | 0.138*** | A3, A6 |
| est_E16_text_q1 | main | In T1, T1 versus C1 on O1, for Agent skill at AI deployment (Q1 to Q5) | .29 | A3, A6 |
| est_E50_text | main | In T1, T1 versus C1 on O12, for Full sample, at Calendar time |  | A4 |
| est_E11_table4_col1 | main | In T1, T1 versus C1 on O6, for Full sample | 0.177*** | A5 |
| est_E31_text | main | In T1, T1 versus C1 on O9, for Agent tenure at AI deployment (0 Mos to >12 Mos) | 10 | A5 |
| est_E45_text | main | In T1, T1 versus C1 on O2, for Full sample, at Event time -20 to 20 weeks | 10% to 15% | A5 |
| est_E46_text | main | In T1, C2 versus C1 on O2, for Full sample, at Event time -20 to 20 weeks | 15% to 25% | A5 |
| est_E24_text_q1 | main | In T1, T1 versus C1 on O1, for Agent tenure at AI deployment (0 Mos to >12 Mos) | .38 | A6 |
