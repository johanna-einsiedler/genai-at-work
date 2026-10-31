# The abstract's claims — Generative AI at Work (cdac0b88059a)

Two calls run 2026-10-31 03:08 with gemini-3.1-pro-preview, prompt version de773e57b5; 14,671 input and 6,734 output tokens, about $0.11. The abstract as printed in the PDF (p. 2, head); the introduction pp. 2–10 (23,920 characters, ending at heading: 2 Our Setting: LLMs for Customer Support), 128 sentences.

6 sentences, 3 results: 1 with a number, 2 without (1 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 2 consistent, 1 partial, 0 none; 5/7 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | New AI tools have the potential to change the way workers perform and learn, but little is known about their impacts on the job. |  |  |  |  |  |  |
| A2 | method | In this paper, we study the staggered introduction of a generative AI-based conversational assistant using data from 5,179 customer support agents. | 5,179 |  |  |  |  |  |
| A3 | result | Access to the tool increases productivity, as measured by issues resolved per hour, by 14% on average, including a 34% improvement for novice and low-skilled workers but with minimal impact on experienced and highly skilled workers. | 14%, 34% | I5 (p. 3): “We find that access to AI assistance increases the productivity of agents by 14%, as measured by the number of customer issues they are able to resolve per hour.” I31 (p. 4): “First, AI assistance increases worker productivity, resulting in a 14% increase in the number of chats that an agent successfully resolves per hour.” I33 (p. 4): “The productivity impacts of AI assistance are highly uneven.” I34 (p. 4): “We find that less-skilled and less-experienced workers improve significantly across all productivity measures we consider, including a 34% increase in the number of issues they are able to resolve per hour.” I36 (p. 4): “In contrast, we find minimal impacts on the productivity of more-experienced or more-skilled workers.” | E1_T2_C6, E9_Text_1 + unknown E13 | partial | 14% (abstract): exact in E1_T2_C6.text_quote; 34% (abstract): exact in E9_Text_1.quote; 14% (I5): exact in E1_T2_C6.text_quote; 14% (I31): exact in E1_T2_C6.text_quote; 34% (I34): exact in E9_Text_1.quote | The record reports the productivity increases as 0.138 and 0.29 log points rather than the 14% and 34% percentages stated in the claim, and lacks quantitative estimates for the minimal impact on experienced and highly skilled workers. ⚑ every stated number printed, but not called exact |
| A4 | result | We provide suggestive evidence that the AI model disseminates the best practices of more able workers and helps newer workers move down the experience curve. |  | I6 (p. 3): “In contrast to studies of prior waves of computerization, we find that these gains accrue disproportionately to less-experienced and lower-skill workers.2 We argue that this occurs because generative AI systems work by capturing and disseminating the patterns of behavior that characterize the most productive agents, including knowledge that has eluded automation from earlier waves of computerization.” I35 (p. 4): “Access to the AI tool helps newer agents move more quickly down the experience curve: treated agents with two months of tenure perform just as well as untreated agents with more than six months of tenure.” I45 (p. 5): “Finally, we analyze the text of agents’ chats and provide suggestive evidence that access to AI drives convergence in communication patterns: low-skill agents begin communicating more like high-skill agents.” | E22_Text_1, E41_Text_1 + unknown E31 | consistent | two (I35): not printed; six (I35): not printed |  |
| A5 | result | In addition, we find that AI assistance improves customer sentiment, increases employee retention, and may lead to worker learning. |  | I42 (p. 5): “We also find that engagement with AI recommendations can generate durable learning.” I50 (p. 5): “We show that access to AI assistance markedly improves how customers treat agents, as measured by the sentiment of their chat messages.” I52 (p. 5): “These changes come alongside a substantial decrease in worker attrition, which is driven by the retention of newer workers.” | E6_T4_C1, E37_Text_1, E38_Text_1, E42_Text_1 | consistent |  |  |
| A6 | implication | Our results suggest that access to generative AI can increase productivity, with large heterogeneity in effects across workers. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A3** (partial): “Access to the tool increases productivity, as measured by issues resolved per hour, by 14% on average, including a 34% improvement for novice and low-skilled workers but with minimal impact on experienced and highly skilled workers.” — The record reports the productivity increases as 0.138 and 0.29 log points rather than the 14% and 34% percentages stated in the claim, and lacks quantitative estimates for the minimal impact on experienced and highly skilled workers.

## Main estimates no claim rests on

- E2_T3_C1: In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for full sample, at post-deployment — -3.750*** (Table 3, col (1) AHT, row Post AI X Ever Treated)
- E3_T3_C2: In Customer support chats, With AI assistance versus Without AI assistance on Chats per hour, for full sample, at post-deployment — 0.366*** (Table 3, col (2) Calls/Hr, row Post AI X Ever Treated)
- E4_T3_C3: In Customer support chats, With AI assistance versus Without AI assistance on Resolution rate, for full sample, at post-deployment — 0.0128* (Table 3, col (3) Res. Rate, row Post AI X Ever Treated)
- E5_T3_C4: In Customer support chats, With AI assistance versus Without AI assistance on Customer satisfaction (NPS), for full sample, at post-deployment — -0.128 (Table 3, col (4) NPS, row Post AI X Ever Treated)
- E7_T4_C2: In Customer support chats, With AI assistance versus Without AI assistance on Agent sentiment, for full sample, at post-deployment — 0.0198*** (Table 4, col (2) Mean(Agent Sentiment), row Post AI X Ever Treated)
- E8_Text_1: In Customer support chats, With AI assistance versus Without AI assistance on Chat escalation, for full sample, at post-deployment — 25% (text)
- E33_Text_1: In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for initial adherence quintile 1 (lowest), at post-deployment — 10% (text)
- E34_Text_1: In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for initial adherence quintile 5 (highest), at post-deployment — 25% (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_T2_C6 | main | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for full sample, at  | 0.138*** | A3 |
| E9_Text_1 | main | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for pre-AI skill qui | .29 | A3 |
| E22_Text_1 | main | In Customer support chats, With AI assistance versus Without AI assistance on Resolutions per hour, for 0 months tenure, | .38 | A4 |
| E41_Text_1 | main | In Customer support chats, With AI assistance versus Without AI assistance on Text similarity between high- and low-skil | 0.06 | A4 |
| E6_T4_C1 | main | In Customer support chats, With AI assistance versus Without AI assistance on Customer sentiment, for full sample, at po | 0.177*** | A5 |
| E37_Text_1 | main | In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for full sample, at p | 10% to 15% | A5 |
| E38_Text_1 | main | In Customer support chats, With AI assistance versus Without AI assistance on Average handle time, for full sample, at p | 15% to 25% | A5 |
| E42_Text_1 | main | In Customer support chats, With AI assistance versus Without AI assistance on Worker attrition, for 0 months tenure, at  | 10 percentage points | A5 |
