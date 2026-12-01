# The abstract's claims — Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations (0d428ee367ef)

Two calls run 2026-11-30 23:23 with gemini-3.1-pro-preview, prompt version de773e57b5; 10,004 input and 7,805 output tokens, about $0.11. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–4 (7,002 characters, ending at heading: 2 Literature Review), 48 sentences.

12 sentences, 7 results: 0 with a number, 7 without (0 given one by the introduction); 7 restated in the introduction. Against the record: 0 exact, 3 consistent, 1 partial, 3 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Agentic AI systems that autonomously perform service tasks are entering customer service operations. |  |  |  |  |  |  |
| A2 | background | However, limited evidence exists on how human interventions shape service outcomes when agentic AI failures create both cognitive and emotional consequence s. |  |  |  |  |  |  |
| A3 | method | We study this issue through a randomized field experiment on Alibaba’s Taobao platform. |  |  |  |  |  |  |
| A4 | method | Workers in the treatment condition supervised an agentic AI system that resolved AI-eligible chats while continuing to handle AI-ineligible chats, whereas control workers resolved all chats without agentic AI. |  |  |  |  |  |  |
| A5 | result | The findings show that AI deployment reduces average chat duration and has limited effects on retrial rates, but substantially lowers ratings for AI eligible chats. |  | I25 (p. 3): “Using worker-level difference-in-differences analysis, we find that the deployment of agentic AI reduces the average duration of chats and has limited effects on retrial rates, but substantially decreases customer ratings for AI -eligible chats.” | est_1_main, est_1_rob, est_2_main, est_2_rob, est_8_main, est_8_rob | consistent |  |  |
| A6 | result | Moreover, human intervention effectiveness in AI-eligible chats depends on the nature of AI failure, post -escalation intervention effort, and intervention timing. |  | I26 (p. 3): “Furthermore, the results demonstrate that the effectiveness of human intervent ion on AI-eligible chats depends on the nature of AI failure , the post-escalation human intervention effort, and the timing of intervention.” | est_18_main, est_19_main, est_21_main, est_22_main | partial |  | The record shows that effectiveness depends on the nature of the escalation (technical vs. emotional), but lacks estimands measuring post-escalation intervention effort or intervention timing. |
| A7 | result | Human intervention preserves service quality in algorithm-triggered technical escalations, i.e., unresolved customer issues beyond the AI’s capability, but is less effective in algorithm-triggered emotional escalations, i.e., where customers express frustration or dissatisfaction. |  | I27 (p. 3): “Human intervention preserves service quality in algorithm-triggered technical escalations, i.e., unresolved customer issues beyond the AI’s capability, but is less effective in algorithm-triggered emotional escalations, i.e., cases where customers have exp ressed frustration or dissatisfaction.” | est_18_main, est_19_main, est_21_main, est_22_main | consistent |  |  |
| A8 | result | These differences are partly explained by variation in workers’ post-escalation intervention effort across escalation types. |  | I28 (p. 3): “These differences are partially explained by variations in the post-escalation intervention effort of human workers across different escalation types.” |  | none |  | The record lacks any estimands measuring workers' post-escalation intervention effort. |
| A9 | result | In algorithm-triggered emotional escalations, workers showed lower engagement: they sent fewer messages, contributed a smaller share of total chat rounds, and showed less proactivity in information seeking and solution provision. |  | I29 (p. 3): “For emotional escalations triggered by algorithms, workers exhibited lower engagement—they sent fewer messages, contributed to a smaller share of total chat rounds, and demonstrated less proactivity in information seeking and solution provision.” |  | none |  | The record lacks any outcomes measuring engagement metrics such as number of messages sent, share of chat rounds, or proactivity. |
| A10 | result | We further find that early intervention is essential for sustaining high post -escalation intervention effort. |  | I33 (p. 3): “Human initiated escalations suggest that earlier intervention can partially prevent this deterioration: when supervisors take over before negative sentiment becomes entrenched, they are better able to sustain effort and limit the decline in service quality.” |  | none |  | The record lacks estimands evaluating the timing of intervention (early vs. late) and post-escalation intervention effort. |
| A11 | result | Finally, we document a positive spillover effect on AI-ineligible chats, as treated workers adapted their multitasking workflow to devote greater attention to these chats. |  | I34 (p. 3): “Finally, we document a positive spillover effect on AI-ineligible chats, even though these chats were not directly handled by the agentic AI system.” I35 (p. 3): “The results suggest that by offloading part of the regular workload to AI, treated workers reallocated attention toward AI -ineligible chats that required full human judgment.” I36 (p. 3): “Consistent with this interpretation, multitasking analyses show that treated workers switched away from these focal chats less frequently and spent less time away from them.” | est_12_main, est_12_rob, est_14_main, est_15_main, est_16_main | consistent |  |  |
| A12 | implication | These findings offer implications for human-in-theloop process design in human-AI collaboration systems. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A6** (partial): “Moreover, human intervention effectiveness in AI-eligible chats depends on the nature of AI failure, post -escalation intervention effort, and intervention timing.” — The record shows that effectiveness depends on the nature of the escalation (technical vs. emotional), but lacks estimands measuring post-escalation intervention effort or intervention timing.
- **A8** (none): “These differences are partly explained by variation in workers’ post-escalation intervention effort across escalation types.” — The record lacks any estimands measuring workers' post-escalation intervention effort.
- **A9** (none): “In algorithm-triggered emotional escalations, workers showed lower engagement: they sent fewer messages, contributed a smaller share of total chat rounds, and showed less proactivity in information seeking and solution provision.” — The record lacks any outcomes measuring engagement metrics such as number of messages sent, share of chat rounds, or proactivity.
- **A10** (none): “We further find that early intervention is essential for sustaining high post -escalation intervention effort.” — The record lacks estimands evaluating the timing of intervention (early vs. late) and post-escalation intervention effort.

## Main estimates no claim rests on

- est_3_main: In task_1, Treatment versus Control on Customer Rating, for full sample — 0.055 (Table 2, col Service Quality Customer Rating (3), row Treat)
- est_4_main: In task_1, Treatment versus Control on Concurrency, for full sample — -0.005 (Table A2, col All Chats (1), row Treat)
- est_6_main: In task_1, Treatment versus Control on Chat Duration, for AI-Eligible Chats — -0.168**** (Table 3, col Service Speed ln(Chat Duration) (1), row Treat)
- est_7_main: In task_1, Treatment versus Control on Retrial Rate, for AI-Eligible Chats — 0.023 (Table 3, col Service Quality Retrial Rate (2), row Treat)
- est_9_main: In task_1, Treatment versus Control on Concurrency, for AI-Eligible Chats — 0.004 (Table A2, col AI-Eligible Chats (2), row Treat)
- est_10_main: In task_1, Treatment versus Control on Chat Duration, for AI-Ineligible Chats — -0.018** (Table 4, col Service Speed ln(Chat Duration) (1), row Treat)
- est_11_main: In task_1, Treatment versus Control on Retrial Rate, for AI-Ineligible Chats — 0.002 (Table 4, col Service Quality Retrial Rate (2), row Treat)
- est_13_main: In task_1, Treatment versus Control on Concurrency, for AI-Ineligible Chats — -0.003 (Table A2, col AI-Ineligible Chats (3), row Treat)
- est_17_main: In task_1, Treatment versus Control on Chat Duration, for Algorithm-Triggered Technical Escalation — 0.191**** (Table 5, panel Panel A. Algorithm-Triggered Technical Escalation, col Service Speed ln(Chat Duration) (1), row Treat)
- est_20_main: In task_1, Treatment versus Control on Chat Duration, for Algorithm-Triggered Emotional Escalation — 0.408**** (Table 5, panel Panel B. Algorithm-Triggered Emotional Escalation, col Service Speed ln(Chat Duration) (1), row Treat)
- est_23_main: In task_1, Treatment versus Control on Chat Duration, for Human-Initiated Escalation — 0.095*** (Table 5, panel Panel C. Human-Initiated Escalation, col Service Speed ln(Chat Duration) (1), row Treat)
- est_24_main: In task_1, Treatment versus Control on Retrial Rate, for Human-Initiated Escalation — -0.032* (Table 5, panel Panel C. Human-Initiated Escalation, col Service Quality Retrial Rate (2), row Treat)
- est_25_main: In task_1, Treatment versus Control on Customer Rating, for Human-Initiated Escalation — -0.524*** (Table 5, panel Panel C. Human-Initiated Escalation, col Service Quality Customer Rating (3), row Treat)
- est_26_main: In task_1, Treatment versus Control on Chat Duration, for No Escalation — -0.646**** (Table 5, panel Panel D. No Escalation, col Service Speed ln(Chat Duration) (1), row Treat)
- est_27_main: In task_1, Treatment versus Control on Retrial Rate, for No Escalation — -0.006 (Table 5, panel Panel D. No Escalation, col Service Quality Retrial Rate (2), row Treat)
- est_28_main: In task_1, Treatment versus Control on Customer Rating, for No Escalation — -0.858**** (Table 5, panel Panel D. No Escalation, col Service Quality Customer Rating (3), row Treat)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_1_main | main | In task_1, Treatment versus Control on Chat Duration, for full sample | -0.032**** | A5 |
| est_1_rob | robustness | In task_1, Treatment versus Control on Chat Duration, for full sample | -0.014** | A5 |
| est_2_main | main | In task_1, Treatment versus Control on Retrial Rate, for full sample | 0.003 | A5 |
| est_2_rob | robustness | In task_1, Treatment versus Control on Retrial Rate, for full sample | 0.000 | A5 |
| est_8_main | main | In task_1, Treatment versus Control on Customer Rating, for AI-Eligible Chats | -0.412**** | A5 |
| est_8_rob | robustness | In task_1, Treatment versus Control on Customer Rating, for AI-Eligible Chats | -0.420**** | A5 |
| est_18_main | main | In task_1, Treatment versus Control on Retrial Rate, for Algorithm-Triggered Technical Escalation | 0.004 | A6, A7 |
| est_19_main | main | In task_1, Treatment versus Control on Customer Rating, for Algorithm-Triggered Technical Escalation | -0.007 | A6, A7 |
| est_21_main | main | In task_1, Treatment versus Control on Retrial Rate, for Algorithm-Triggered Emotional Escalation | 0.060*** | A6, A7 |
| est_22_main | main | In task_1, Treatment versus Control on Customer Rating, for Algorithm-Triggered Emotional Escalation | -0.928**** | A6, A7 |
| est_12_main | main | In task_1, Treatment versus Control on Customer Rating, for AI-Ineligible Chats | 0.091*** | A11 |
| est_12_rob | robustness | In task_1, Treatment versus Control on Customer Rating, for AI-Ineligible Chats | 0.022 | A11 |
| est_14_main | main | In task_1, Treatment versus Control on Number of Chat Switch-Aways, for AI-Ineligible Chats | -0.150** | A11 |
| est_15_main | main | In task_1, Treatment versus Control on Total Away Time from Focal Chat, for AI-Ineligible Chats | -5.995** | A11 |
| est_16_main | main | In task_1, Treatment versus Control on Share of Away Time from Focal Chat, for AI-Ineligible Chats | -0.008** | A11 |
