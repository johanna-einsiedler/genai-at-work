# The abstract's claims — Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations (0d428ee367ef)

Two calls run 2026-11-17 12:27 with gemini-3.1-pro-preview, prompt version de773e57b5; 9,250 input and 6,460 output tokens, about $0.10. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–4 (7,002 characters, ending at heading: 2 Literature Review), 48 sentences.

12 sentences, 7 results: 0 with a number, 7 without (0 given one by the introduction); 7 restated in the introduction. Against the record: 0 exact, 3 consistent, 1 partial, 3 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Agentic AI systems that autonomously perform service tasks are entering customer service operations. |  |  |  |  |  |  |
| A2 | background | However, limited evidence exists on how human interventions shape service outcomes when agentic AI failures create both cognitive and emotional consequence s. |  |  |  |  |  |  |
| A3 | method | We study this issue through a randomized field experiment on Alibaba’s Taobao platform. |  |  |  |  |  |  |
| A4 | method | Workers in the treatment condition supervised an agentic AI system that resolved AI-eligible chats while continuing to handle AI-ineligible chats, whereas control workers resolved all chats without agentic AI. |  |  |  |  |  |  |
| A5 | result | The findings show that AI deployment reduces average chat duration and has limited effects on retrial rates, but substantially lowers ratings for AI eligible chats. |  | I25 (p. 3): “Using worker-level difference-in-differences analysis, we find that the deployment of agentic AI reduces the average duration of chats and has limited effects on retrial rates, but substantially decreases customer ratings for AI -eligible chats.” | E4_main, E4_robustness, E5_main, E5_robustness, E6_main, E6_robustness | consistent |  |  |
| A6 | result | Moreover, human intervention effectiveness in AI-eligible chats depends on the nature of AI failure, post -escalation intervention effort, and intervention timing. |  | I26 (p. 3): “Furthermore, the results demonstrate that the effectiveness of human intervent ion on AI-eligible chats depends on the nature of AI failure , the post-escalation human intervention effort, and the timing of intervention.” | E10_main, E11_main, E12_main, E13_main, E14_main, E15_main | partial |  | The record provides estimates for different types of escalation (nature of AI failure), but lacks outcomes or subgroups for post-escalation intervention effort and intervention timing. |
| A7 | result | Human intervention preserves service quality in algorithm-triggered technical escalations, i.e., unresolved customer issues beyond the AI’s capability, but is less effective in algorithm-triggered emotional escalations, i.e., where customers express frustration or dissatisfaction. |  | I27 (p. 3): “Human intervention preserves service quality in algorithm-triggered technical escalations, i.e., unresolved customer issues beyond the AI’s capability, but is less effective in algorithm-triggered emotional escalations, i.e., cases where customers have exp ressed frustration or dissatisfaction.” | E11_main, E12_main, E14_main, E15_main | consistent |  |  |
| A8 | result | These differences are partly explained by variation in workers’ post-escalation intervention effort across escalation types. |  | I28 (p. 3): “These differences are partially explained by variations in the post-escalation intervention effort of human workers across different escalation types.” |  | none |  | The record lacks outcomes measuring post-escalation intervention effort. |
| A9 | result | In algorithm-triggered emotional escalations, workers showed lower engagement: they sent fewer messages, contributed a smaller share of total chat rounds, and showed less proactivity in information seeking and solution provision. |  | I29 (p. 3): “For emotional escalations triggered by algorithms, workers exhibited lower engagement—they sent fewer messages, contributed to a smaller share of total chat rounds, and demonstrated less proactivity in information seeking and solution provision.” |  | none |  | The record lacks outcomes measuring the number of messages sent, share of chat rounds, or proactivity. |
| A10 | result | We further find that early intervention is essential for sustaining high post -escalation intervention effort. |  | I33 (p. 3): “Human initiated escalations suggest that earlier intervention can partially prevent this deterioration: when supervisors take over before negative sentiment becomes entrenched, they are better able to sustain effort and limit the decline in service quality.” |  | none |  | The record lacks subgroups for early intervention (timing) and outcomes measuring post-escalation intervention effort. |
| A11 | result | Finally, we document a positive spillover effect on AI-ineligible chats, as treated workers adapted their multitasking workflow to devote greater attention to these chats. |  | I34 (p. 3): “Finally, we document a positive spillover effect on AI-ineligible chats, even though these chats were not directly handled by the agentic AI system.” I35 (p. 3): “The results suggest that by offloading part of the regular workload to AI, treated workers reallocated attention toward AI -ineligible chats that required full human judgment.” I36 (p. 3): “Consistent with this interpretation, multitasking analyses show that treated workers switched away from these focal chats less frequently and spent less time away from them.” | E7_main, E7_robustness, E8_main, E8_robustness, E9_main, E9_robustness, E22_main, E23_main, E24_main | consistent |  |  |
| A12 | implication | These findings offer implications for human-in-theloop process design in human-AI collaboration systems. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A6** (partial): “Moreover, human intervention effectiveness in AI-eligible chats depends on the nature of AI failure, post -escalation intervention effort, and intervention timing.” — The record provides estimates for different types of escalation (nature of AI failure), but lacks outcomes or subgroups for post-escalation intervention effort and intervention timing.
- **A8** (none): “These differences are partly explained by variation in workers’ post-escalation intervention effort across escalation types.” — The record lacks outcomes measuring post-escalation intervention effort.
- **A9** (none): “In algorithm-triggered emotional escalations, workers showed lower engagement: they sent fewer messages, contributed a smaller share of total chat rounds, and showed less proactivity in information seeking and solution provision.” — The record lacks outcomes measuring the number of messages sent, share of chat rounds, or proactivity.
- **A10** (none): “We further find that early intervention is essential for sustaining high post -escalation intervention effort.” — The record lacks subgroups for early intervention (timing) and outcomes measuring post-escalation intervention effort.

## Main estimates no claim rests on

- E1_main: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Speed: ln(Chat Duration), for All chats. — -0.032**** (Table 2, col (1), row Treat)
- E2_main: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Retrial Rate, for All chats. — 0.003 (Table 2, col (2), row Treat)
- E3_main: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Customer Rating, for All chats. — 0.055 (Table 2, col (3), row Treat)
- E16_main: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Speed: ln(Chat Duration), for Human-Initiated Escalation. — 0.095*** (Table 5, panel Panel C. Human-Initiated Escalation, col (1), row Treat)
- E17_main: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Retrial Rate, for Human-Initiated Escalation. — -0.032* (Table 5, panel Panel C. Human-Initiated Escalation, col (2), row Treat)
- E18_main: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Customer Rating, for Human-Initiated Escalation. — -0.524*** (Table 5, panel Panel C. Human-Initiated Escalation, col (3), row Treat)
- E19_main: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Speed: ln(Chat Duration), for No Escalation. — -0.646**** (Table 5, panel Panel D. No Escalation, col (1), row Treat)
- E20_main: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Retrial Rate, for No Escalation. — -0.006 (Table 5, panel Panel D. No Escalation, col (2), row Treat)
- E21_main: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Customer Rating, for No Escalation. — -0.858**** (Table 5, panel Panel D. No Escalation, col (3), row Treat)
- E25_robustness: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Concurrency, for All chats. — -0.005 (Table A2, col (1), row Treat)
- E26_robustness: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Concurrency, for AI-eligible chats. — 0.004 (Table A2, col (2), row Treat)
- E27_robustness: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Concurrency, for AI-ineligible chats. — -0.003 (Table A2, col (3), row Treat)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E4_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Speed: ln(Chat Duration | -0.168**** | A5 |
| E4_robustness | robustness | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Speed: ln(Chat Duration | -0.140**** | A5 |
| E5_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Retrial Rate,  | 0.023 | A5 |
| E5_robustness | robustness | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Retrial Rate,  | 0.025** | A5 |
| E6_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Customer Ratin | -0.412**** | A5 |
| E6_robustness | robustness | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Customer Ratin | -0.420**** | A5 |
| E10_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Speed: ln(Chat Duration | 0.191**** | A6 |
| E11_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Retrial Rate,  | 0.004 | A6, A7 |
| E12_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Customer Ratin | -0.007 | A6, A7 |
| E13_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Speed: ln(Chat Duration | 0.408**** | A6 |
| E14_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Retrial Rate,  | 0.060*** | A6, A7 |
| E15_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Customer Ratin | -0.928**** | A6, A7 |
| E7_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Speed: ln(Chat Duration | -0.018** | A11 |
| E7_robustness | robustness | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Speed: ln(Chat Duration | -0.025**** | A11 |
| E8_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Retrial Rate,  | 0.002 | A11 |
| E8_robustness | robustness | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Retrial Rate,  | 0.002 | A11 |
| E9_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Customer Ratin | 0.091*** | A11 |
| E9_robustness | robustness | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Quality: Customer Ratin | 0.022 | A11 |
| E22_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Number of Chat Switch-Aways, fo | -0.150** | A11 |
| E23_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Total Away Time from Focal Chat | -5.995** | A11 |
| E24_main | main | In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Share of Away Time from Focal C | -0.008** | A11 |
