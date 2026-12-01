# The abstract's claims — Generative AI at Work (cdac0b88059a)

Two calls run 2026-11-30 23:31 with gemini-3.1-pro-preview, prompt version de773e57b5; 13,155 input and 7,559 output tokens, about $0.12. The abstract as printed in the PDF (p. 2, head); the introduction pp. 2–10 (23,920 characters, ending at heading: 2 Our Setting: LLMs for Customer Support), 128 sentences.

6 sentences, 3 results: 1 with a number, 2 without (1 given one by the introduction); 3 restated in the introduction. Against the record: 1 exact, 1 consistent, 1 partial, 0 none; 5/7 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | New AI tools have the potential to change the way workers perform and learn, but little is known about their impacts on the job. |  |  |  |  |  |  |
| A2 | method | In this paper, we study the staggered introduction of a generative AI-based conversational assistant using data from 5,179 customer support agents. | 5,179 |  |  |  |  |  |
| A3 | result | Access to the tool increases productivity, as measured by issues resolved per hour, by 14% on average, including a 34% improvement for novice and low-skilled workers but with minimal impact on experienced and highly skilled workers. | 14%, 34% | I5 (p. 3): “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” I31 (p. 4): “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” I33 (p. 4): “The productivity impacts of AI assistance are highly uneven.” I34 (p. 4): “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” I36 (p. 4): “In contrast, we find minimal impacts on the productivity of more-experienced or more-skilled workers.” | e1_t2_3_pct, e5_t3_2_pct, e20_text_2 + unknown e21 | exact | 14% (abstract): rounded in e1_t2_3_pct.effect_reported; 34% (abstract): exact in e20_text_2.effect_reported; 14% (I5): rounded in e1_t2_3_pct.effect_reported; 14% (I31): rounded in e1_t2_3_pct.effect_reported; 34% (I34): exact in e20_text_2.effect_reported | 14% in e5_t3_2_pct (and 13.8% in e1_t2_3_pct), and 34% in e20_text_2 |
| A4 | result | We provide suggestive evidence that the AI model disseminates the best practices of more able workers and helps newer workers move down the experience curve. |  | I6 (p. 3): “In contrast to studies of prior waves of computerization, we find that these gains accrue disproportionately to less-experienced and lower-skill workers.2 We argue that this occurs because generative AI systems work by capturing and disseminating the patterns of behavior that characterize the most productive agents, including knowledge that has eluded automation from earlier waves of computerization.” I35 (p. 4): “Access to the AI tool helps newer agents move more quickly down the experience curve: treated agents with two months of tenure perform just as well as untreated agents with more than six months of tenure.” I45 (p. 5): “Finally, we analyze the text of agents’ chats and provide suggestive evidence that access to AI drives convergence in communication patterns: low-skill agents begin communicating more like high-skill agents.” | e16_text_1 + unknown e18, e19, e22 | consistent | two (I35): not printed; six (I35): not printed |  |
| A5 | result | In addition, we find that AI assistance improves customer sentiment, increases employee retention, and may lead to worker learning. |  | I42 (p. 5): “We also find that engagement with AI recommendations can generate durable learning.” I50 (p. 5): “We show that access to AI assistance markedly improves how customers treat agents, as measured by the sentiment of their chat messages.” I52 (p. 5): “These changes come alongside a substantial decrease in worker attrition, which is driven by the retention of newer workers.” | e11_t4_1 + unknown e14 | partial |  | The record supports improved customer sentiment and retention, but lacks estimates for worker learning (performance during AI outages is noted as tracked but not listed as an outcome) |
| A6 | implication | Our results suggest that access to generative AI can increase productivity, with large heterogeneity in effects across workers. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “In addition, we find that AI assistance improves customer sentiment, increases employee retention, and may lead to worker learning.” — The record supports improved customer sentiment and retention, but lacks estimates for worker learning (performance during AI outages is noted as tracked but not listed as an outcome)

## Main estimates no claim rests on

- e1_t2_3: In t1, T vs C on o1 — 0.301*** (Table 2, col (3) Res./Hr, row Post AI X Ever Treated)
- e2_t2_6: In t1, T vs C on o2 — 0.138*** (Table 2, col (6) Log(Res./Hr), row Post AI X Ever Treated)
- e3_t3_1: In t1, T vs C on o3 — -3.750*** (Table 3, col (1) AHT, row Post AI X Ever Treated)
- e4_t3_5: In t1, T vs C on o4 — -0.0851*** (Table 3, col (5) Log(AHT), row Post AI X Ever Treated)
- e5_t3_2: In t1, T vs C on o5 — 0.366*** (Table 3, col (2) Calls/Hr, row Post AI X Ever Treated)
- e6_t3_6: In t1, T vs C on o6 — 0.149*** (Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated)
- e7_t3_3: In t1, T vs C on o7 — 0.0128* (Table 3, col (3) Res. Rate, row Post AI X Ever Treated)
- e8_t3_7: In t1, T vs C on o8 — 0.00973* (Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated)
- e9_t3_4: In t1, T vs C on o9 — -0.128 (Table 3, col (4) NPS, row Post AI X Ever Treated)
- e10_t3_8: In t1, T vs C on o10 — -0.000406 (Table 3, col (8) Log(NPS), row Post AI X Ever Treated)
- e12_t4_2: In t1, T vs C on o12 — 0.0198*** (Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated)
- e13_text_1: In t1, T vs C on o13 — 25% decline (text)
- e20_text_1: In t1, T vs C on o2 for SG1 — .29 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| e1_t2_3_pct | supporting | In t1, T vs C on o1 | 13.8% | A3 |
| e5_t3_2_pct | supporting | In t1, T vs C on o5 | 14% | A3 |
| e20_text_2 | supporting | In t1, T vs C on o2 for SG1 | 34% | A3 |
| e16_text_1 | main | In t1, T vs C on o16 | 0.06 | A4 |
| e11_t4_1 | main | In t1, T vs C on o11 | 0.177*** | A5 |
