# The abstract's claims — Conversing with a disagreeing LLM improves people’s inaccurate predictions (46a4c264592c)

Two calls run 2026-11-30 23:25 with gemini-3.1-pro-preview, prompt version de773e57b5; 4,085 input and 7,382 output tokens, about $0.10. The abstract from the pool (not found in the PDF); the introduction pp. 2–2 (5,136 characters, ending at heading: Experiment), 16 sentences.

10 sentences, 3 results: 0 with a number, 3 without (0 given one by the introduction); 1 restated in the introduction. Against the record: 0 exact, 0 consistent, 3 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Accurately predicting the outcome of future events improves decisions in domains ranging from health to finance, yet prediction errors are common. |  |  |  |  |  |  |
| A2 | background | One reliable way to improve accuracy is to engage with disagreeing views through dialogue, which can reveal weak assumptions and facilitate belief revision. | One |  |  |  |  |  |
| A3 | background | However, people often avoid disagreeing exchanges because they are socially and emotionally costly or inconvenient to seek out. |  |  |  |  |  |  |
| A4 | background | Here, we examine whether a disagreeing large language model (LLM) can provide the benefits of disagreement while sidestepping these interpersonal barriers. |  |  |  |  |  |  |
| A5 | method | Across two experiments (total N = 807 adults making 4,564 predictions; Experiment 2 was incentivized and preregistered), participants: i) predicted the likelihood of various events, ii) discussed each prediction with an LLM by articulating their reasoning, and iii) submitted final predictions. | two, 807, 4,564, 2 |  |  |  |  |  |
| A6 | method | Crucially, we manipulated the LLM’s stance during these discussions: it responded either supportively (agreeing) or critically (disagreeing) to participants’ reasoning. |  |  |  |  |  |  |
| A7 | result | The results showed that, when initial predictions were erroneous, conversing with a disagreeing LLM produced more accurate final predictions than conversing with a supportive one. |  |  | est_11, est_12 | partial |  | The record contains the interaction of the disagreeing LLM effect with initial inaccuracy on accuracy improvement, but lacks the simple effect for erroneous initial predictions. (note: The finding is not explicitly stated as a result in the provided introduction, though it is hypothesized in I11 and referred to as 'This advantage' in I2.) |
| A8 | result | This advantage was primarily driven by directionally correct revisions, with participants shifting their final predictions more often toward the realized outcome. |  | I2 (p. 2): “This advantage was primarily driven by directionally correct revisions, with shifting their final predictions more often toward the realized outcome.” | est_5, est_6, est_7, est_8 | partial |  | The record shows the disagreeing LLM increased directionally correct revisions and shifts to the correct side, but lacks a mediation analysis or estimate showing these revisions 'primarily driven' the accuracy advantage. |
| A9 | result | However, interacting with an LLM was not uniformly beneficial as it decreased accuracy when initial predictions were already accurate. |  |  | est_11, est_12 | partial |  | The record contains the interaction of the disagreeing LLM effect with initial inaccuracy on accuracy improvement, but lacks the simple effect showing a decrease in accuracy for initially accurate predictions. |
| A10 | implication | These findings underscore the value of designing LLMs that challenge rather than affirm users’ views and opinions, while highlighting the importance of tailoring their responses to the expected accuracy of initial predictions. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A7** (partial): “The results showed that, when initial predictions were erroneous, conversing with a disagreeing LLM produced more accurate final predictions than conversing with a supportive one.” — The record contains the interaction of the disagreeing LLM effect with initial inaccuracy on accuracy improvement, but lacks the simple effect for erroneous initial predictions.
- **A8** (partial): “This advantage was primarily driven by directionally correct revisions, with participants shifting their final predictions more often toward the realized outcome.” — The record shows the disagreeing LLM increased directionally correct revisions and shifts to the correct side, but lacks a mediation analysis or estimate showing these revisions 'primarily driven' the accuracy advantage.
- **A9** (partial): “However, interacting with an LLM was not uniformly beneficial as it decreased accuracy when initial predictions were already accurate.” — The record contains the interaction of the disagreeing LLM effect with initial inaccuracy on accuracy improvement, but lacks the simple effect showing a decrease in accuracy for initially accurate predictions.

## Main estimates no claim rests on

- est_1: In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of prediction revision. — 0.57 (text)
- est_2: In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of prediction revision. — 0.32 (text)
- est_3: In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Size of prediction revision. — 2.57 (text)
- est_4: In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Size of prediction revision. — 1.99 (text)
- est_9: In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initially expressed undecided beliefs. — None (text)
- est_10: In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initially expressed undecided beliefs. — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_11 | main | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for more inaccurate vs les | 0.05 | A7, A9 |
| est_12 | main | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for more inaccurate vs les | 0.11 | A7, A9 |
| est_5 | main | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of directionally correct revisions, for mor | 2.60 | A8 |
| est_6 | main | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of directionally correct revisions, for mor | 1.96 | A8 |
| est_7 | main | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initial  |  | A8 |
| est_8 | main | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of moving to the correct side, for initial  |  | A8 |
