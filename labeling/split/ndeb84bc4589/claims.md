# The abstract's claims — Enhancing AI-Assisted Group Decision Making through LLM-Powered Devil's Advocate (ndeb84bc4589)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 11,616 input and 5,052 output tokens, about $0.08. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (9,078 characters, ending at heading: 2 RELATED WORK), 41 sentences.

7 sentences, 2 results: 0 with a number, 2 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Group decision making plays a crucial role in our complex and interconnected world. |  |  |  |  |  |  |
| A2 | background | The rise of AI technologies has the potential to provide data-driven insights to facilitate group decision making, although it is found that groups do not always utilize AI assistance appropriately. |  |  |  |  |  |  |
| A3 | background | In this paper, we aim to examine whether and how the introduction of a devil’s advocatein the AI-assisted group decision making processes could help groups better utilize AI assistance and change the perceptions of group processes during decision making. |  |  |  |  |  |  |
| A4 | method | Inspired by the exceptional conversational capabilities exhibited by modern large language models (LLMs), we design four different styles of devil’s advocate powered by LLMs, varying their interactivity (i.e., interactive vs. non-interactive) and their target of objection (i.e., challenge the AI recommendation or the majority opinion within the group). | four |  |  |  |  |  |
| A5 | result | Through a randomized human-subject experiment, we find evidence suggesting that LLM-powered devil’s advocates that argue against the AI model’s decision recommendation have the potential to promote groups’ appropriate reliance on AI. |  | I35 (p. 2): “Our experimental results show that when introducing LLMpowered devil’s advocates that challenge the correctness of AI recommendations, the interactive version that dynamically responds to group members’ arguments helps groups significantly increase their appropriate reliance on AI assistance (mainly on in-distribution decision making instances).” I36 (p. 2): “Meanwhile, the non-interactive version results in a marginal decrease in groups’ under-reliance on AI assistance (mainly on out-of-distribution decision making instances).” | E30_1 | partial |  | The record contains the estimate showing the non-interactive version's effect on increasing reliance on correct AI for out-of-distribution tasks, but lacks the estimates for the interactive version's effect on appropriate reliance on AI for in-distribution tasks. |
| A6 | result | Meanwhile, the introduction of LLM-powered devil’s advocate usually does not lead to substantial increases in people’s perceived workload for completing the group decision making tasks, while interactive LLM-powered devil’s advocates are perceived as more collaborating and of higher quality. |  | I38 (p. 2): “In general, interactive devil’s advocates are perceived as more collaborating and of higher quality.” I39 (p. 2): “Interestingly, while the incorporation of devil’s advocate in AI-assisted group decision making has minimal impact on most aspects of people’s perceived workload in completing the decision making tasks, those who have interacted with the dynamic devil’s advocate challenging AI have the lowest level of self-perceived decision making performance as well as the lowest perceptions of teamwork quality, despite that their actual decision making performance is the highest.” | E4_1, E51_1, E52_1, E78_1, E79_1 | partial |  | The record supports the claims that interactive devil's advocates are perceived as more collaborating and of higher quality, lower perceived teamwork quality (precision of teammates' information), and higher actual decision making accuracy, but it lacks the estimates for their impact on perceived workload and self-perceived decision making performance. |
| A7 | other | We conclude by discussing the practical implications of our findings. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “Through a randomized human-subject experiment, we find evidence suggesting that LLM-powered devil’s advocates that argue against the AI model’s decision recommendation have the potential to promote groups’ appropriate reliance on AI.” — The record contains the estimate showing the non-interactive version's effect on increasing reliance on correct AI for out-of-distribution tasks, but lacks the estimates for the interactive version's effect on appropriate reliance on AI for in-distribution tasks.
- **A6** (partial): “Meanwhile, the introduction of LLM-powered devil’s advocate usually does not lead to substantial increases in people’s perceived workload for completing the group decision making tasks, while interactive LLM-powered devil’s advocates are perceived as more collaborating and of higher quality.” — The record supports the claims that interactive devil's advocates are perceived as more collaborating and of higher quality, lower perceived teamwork quality (precision of teammates' information), and higher actual decision making accuracy, but it lacks the estimates for their impact on perceived workload and self-perceived decision making performance.

## Main estimates no claim rests on

- E6_1: In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on correct AI recommendations, for full sample — 0.200 (text)
- E16_1: In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized decision accuracy, for in-distribution tasks — 0.122 (text)
- E37_1: In Recidivism risk assessment, Pooled Target AI versus Pooled Target Majority on Group's standardized decision accuracy, for full sample — None (text)
- E42_1: In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Group's standardized reliance on incorrect AI recommendations, for full sample — None (text)
- E84_1: In Recidivism risk assessment, Dynamic-AI versus Control on Discussion length, for full sample — 198.25 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E30_1 | main | In Recidivism risk assessment, Static-AI versus Control on Group's standardized reliance on correct AI recommendations,  | 0.619 | A5 |
| E4_1 | main | In Recidivism risk assessment, Dynamic-AI versus Control on Group's standardized decision accuracy, for full sample | 0.135 | A6 |
| E51_1 | main | In Recidivism risk assessment, Dynamic-AI versus Control on Perceived precision of teammates' information, for full samp |  | A6 |
| E52_1 | main | In Recidivism risk assessment, Dynamic-AI versus Static-Majority on Perceived precision of teammates' information, for f |  | A6 |
| E78_1 | main | In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Perceived collaboration with devil's advocate, for |  | A6 |
| E79_1 | main | In Recidivism risk assessment, Pooled Dynamic versus Pooled Static on Perceived quality of devil's advocate, for full sa |  | A6 |
