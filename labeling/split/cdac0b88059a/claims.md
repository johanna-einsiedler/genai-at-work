# The abstract's claims — Generative AI at Work (cdac0b88059a)

Two calls run 2026-11-17 13:09 with gemini-3.1-pro-preview, prompt version de773e57b5; 15,272 input and 5,883 output tokens, about $0.10. The abstract as printed in the PDF (p. 2, head); the introduction pp. 2–10 (23,920 characters, ending at heading: 2 Our Setting: LLMs for Customer Support), 128 sentences.

6 sentences, 3 results: 1 with a number, 2 without (1 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 1 none; 5/7 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | New AI tools have the potential to change the way workers perform and learn, but little is known about their impacts on the job. |  |  |  |  |  |  |
| A2 | method | In this paper, we study the staggered introduction of a generative AI-based conversational assistant using data from 5,179 customer support agents. | 5,179 |  |  |  |  |  |
| A3 | result | Access to the tool increases productivity, as measured by issues resolved per hour, by 14% on average, including a 34% improvement for novice and low-skilled workers but with minimal impact on experienced and highly skilled workers. | 14%, 34% | I5 (p. 3): “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” I31 (p. 4): “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” I33 (p. 4): “The productivity impacts of AI assistance are highly uneven.” I34 (p. 4): “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” I36 (p. 4): “In contrast, we find minimal impacts on the productivity of more-experienced or more-skilled workers.” | est_E2_Tab2_6, est_E19_text, est_E20_text | partial | 14% (abstract): exact in est_E2_Tab2_6.text_quote; 34% (abstract): exact in est_E19_text.quote; 14% (I5): exact in est_E2_Tab2_6.text_quote; 14% (I31): exact in est_E2_Tab2_6.text_quote; 34% (I34): exact in est_E19_text.quote | The record contains an estimate of 0.138 log points that matches the 14% average increase, but lacks the stated 34% estimate for novice and low-skilled workers (providing 0.29 for lowest skill and 0.38 for low tenure instead), and lacks estimates for experienced and highly skilled workers. ⚑ every stated number printed, but not called exact |
| A4 | result | We provide suggestive evidence that the AI model disseminates the best practices of more able workers and helps newer workers move down the experience curve. |  | I6 (p. 3): “In contrast to studies of prior waves of computerization, we find that these gains accrue disproportionately to less-experienced and lower-skill workers.2 We argue that this occurs because generative AI systems work by capturing and disseminating the patterns of behavior that characterize the most productive agents, including knowledge that has eluded automation from earlier waves of computerization.” I35 (p. 4): “Access to the AI tool helps newer agents move more quickly down the experience curve: treated agents with two months of tenure perform just as well as untreated agents with more than six months of tenure.” I45 (p. 5): “Finally, we analyze the text of agents’ chats and provide suggestive evidence that access to AI drives convergence in communication patterns: low-skill agents begin communicating more like high-skill agents.” |  | none | two (I35): not printed; six (I35): not printed | The record lacks numerical estimates for performance comparisons across agent tenure (moving down the experience curve) and for textual similarity between high- and low-skill workers (disseminating best practices). |
| A5 | result | In addition, we find that AI assistance improves customer sentiment, increases employee retention, and may lead to worker learning. |  | I42 (p. 5): “We also find that engagement with AI recommendations can generate durable learning.” I50 (p. 5): “We show that access to AI assistance markedly improves how customers treat agents, as measured by the sentiment of their chat messages.” I52 (p. 5): “These changes come alongside a substantial decrease in worker attrition, which is driven by the retention of newer workers.” | est_E11_Tab4_1, est_E55_text | partial |  | The record supports the claims about customer sentiment and employee retention (attrition) with estimates, but lacks estimands and estimates for worker learning (such as performance during system outages). |
| A6 | implication | Our results suggest that access to generative AI can increase productivity, with large heterogeneity in effects across workers. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A3** (partial): “Access to the tool increases productivity, as measured by issues resolved per hour, by 14% on average, including a 34% improvement for novice and low-skilled workers but with minimal impact on experienced and highly skilled workers.” — The record contains an estimate of 0.138 log points that matches the 14% average increase, but lacks the stated 34% estimate for novice and low-skilled workers (providing 0.29 for lowest skill and 0.38 for low tenure instead), and lacks estimates for experienced and highly skilled workers.
- **A4** (none): “We provide suggestive evidence that the AI model disseminates the best practices of more able workers and helps newer workers move down the experience curve.” — The record lacks numerical estimates for performance comparisons across agent tenure (moving down the experience curve) and for textual similarity between high- and low-skill workers (disseminating best practices).
- **A5** (partial): “In addition, we find that AI assistance improves customer sentiment, increases employee retention, and may lead to worker learning.” — The record supports the claims about customer sentiment and employee retention (attrition) with estimates, but lacks estimands and estimates for worker learning (such as performance during system outages).

## Main estimates no claim rests on

- est_E1_Tab2_3: In T1, T1 versus C on Resolutions per hour, for full sample — 0.301*** (Table 2, col (3) Res./Hr, row Post AI X Ever Treated)
- est_E3_Tab3_1: In T1, T1 versus C on Average handle time, for full sample — _3.750*** (Table 3, col (1) AHT, row Post AI X Ever Treated)
- est_E4_Tab3_2: In T1, T1 versus C on Chats per hour, for full sample — 0.366*** (Table 3, col (2) Calls/Hr, row Post AI X Ever Treated)
- est_E5_Tab3_3: In T1, T1 versus C on Resolution rate, for full sample — 0.0128* (Table 3, col (3) Res. Rate, row Post AI X Ever Treated)
- est_E6_Tab3_4: In T1, T1 versus C on Customer satisfaction (NPS), for full sample — _0.128 (Table 3, col (4) NPS, row Post AI X Ever Treated)
- est_E7_Tab3_5: In T1, T1 versus C on Log(Average handle time), for full sample — _0.0851*** (Table 3, col (5) Log(AHT), row Post AI X Ever Treated)
- est_E8_Tab3_6: In T1, T1 versus C on Log(Chats per hour), for full sample — 0.149*** (Table 3, col (6) Log(Calls/Hr), row Post AI X Ever Treated)
- est_E9_Tab3_7: In T1, T1 versus C on Log(Resolution rate), for full sample — 0.00973* (Table 3, col (7) Log(Res. Rate), row Post AI X Ever Treated)
- est_E10_Tab3_8: In T1, T1 versus C on Log(Customer satisfaction (NPS)), for full sample — _0.000406 (Table 3, col (8) Log(NPS), row Post AI X Ever Treated)
- est_E12_Tab4_2: In T1, T1 versus C on Mean agent sentiment, for full sample — 0.0198*** (Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated)
- est_E34_text_2: In T1, T1 versus C on Log(Resolutions per hour), for Initial Adherence at AI Deployment — 25% (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E2_Tab2_6 | main | In T1, T1 versus C on Log(Resolutions per hour), for full sample | 0.138*** | A3 |
| est_E19_text | main | In T1, T1 versus C on Log(Resolutions per hour), for Agent Skill at AI Deployment | .29 | A3 |
| est_E20_text | main | In T1, T1 versus C on Log(Resolutions per hour), for Agent Tenure at AI Deployment | .38 | A3 |
| est_E11_Tab4_1 | main | In T1, T1 versus C on Mean customer sentiment, for full sample | 0.177*** | A5 |
| est_E55_text | main | In T1, T1 versus C on Attrition likelihood, for Agent Tenure at AI Deployment | 10 | A5 |
