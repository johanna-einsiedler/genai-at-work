# The abstract's claims — Conversing with a disagreeing LLM improves people’s inaccurate predictions (46a4c264592c)

Two calls run 2026-11-17 12:40 with gemini-3.1-pro-preview, prompt version de773e57b5; 4,053 input and 5,415 output tokens, about $0.07. The abstract from the pool (not found in the PDF); the introduction pp. 2–2 (5,136 characters, ending at heading: Experiment), 16 sentences.

10 sentences, 3 results: 0 with a number, 3 without (0 given one by the introduction); 1 restated in the introduction. Against the record: 0 exact, 3 consistent, 0 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Accurately predicting the outcome of future events improves decisions in domains ranging from health to finance, yet prediction errors are common. |  |  |  |  |  |  |
| A2 | background | One reliable way to improve accuracy is to engage with disagreeing views through dialogue, which can reveal weak assumptions and facilitate belief revision. | One |  |  |  |  |  |
| A3 | background | However, people often avoid disagreeing exchanges because they are socially and emotionally costly or inconvenient to seek out. |  |  |  |  |  |  |
| A4 | background | Here, we examine whether a disagreeing large language model (LLM) can provide the benefits of disagreement while sidestepping these interpersonal barriers. |  |  |  |  |  |  |
| A5 | method | Across two experiments (total N = 807 adults making 4,564 predictions; Experiment 2 was incentivized and preregistered), participants: i) predicted the likelihood of various events, ii) discussed each prediction with an LLM by articulating their reasoning, and iii) submitted final predictions. | two, 807, 4,564, 2 |  |  |  |  |  |
| A6 | method | Crucially, we manipulated the LLM’s stance during these discussions: it responded either supportively (agreeing) or critically (disagreeing) to participants’ reasoning. |  |  |  |  |  |  |
| A7 | result | The results showed that, when initial predictions were erroneous, conversing with a disagreeing LLM produced more accurate final predictions than conversing with a supportive one. |  |  | E11_main, E12_main | consistent |  |  (note: The finding is not explicitly stated as a result in the provided introduction, though it is hypothesized in I11 and referred to as 'This advantage' in I2.) |
| A8 | result | This advantage was primarily driven by directionally correct revisions, with participants shifting their final predictions more often toward the realized outcome. |  | I2 (p. 2): “This advantage was primarily driven by directionally correct revisions, with shifting their final predictions more often toward the realized outcome.” | E5_main, E6_main | consistent |  |  |
| A9 | result | However, interacting with an LLM was not uniformly beneficial as it decreased accuracy when initial predictions were already accurate. |  |  | E11_main, E12_main | consistent |  |  |
| A10 | implication | These findings underscore the value of designing LLMs that challenge rather than affirm users’ views and opinions, while highlighting the importance of tailoring their responses to the expected accuracy of initial predictions. |  |  |  |  |  |  |

## Main estimates no claim rests on

- E1_main: In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of revision, for Full sample — 0.57 (text)
- E2_main: In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Rate of revision, for Full sample — 0.32 (text)
- E3_main: In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Magnitude of revision, for Full sample — 2.57 (text)
- E4_main: In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Magnitude of revision, for Full sample — 1.99 (text)
- E7_main: In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Crossed to the correct side, for initial predictions on wrong side — None (text)
- E8_main: In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Crossed to the correct side, for initial predictions on wrong side — None (text)
- E9_main: In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Moved to the correct side from undecided, for initially undecided beliefs (50%) — None (text)
- E10_main: In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Moved to the correct side from undecided, for initially undecided beliefs (50%) — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E11_main | main | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for by initial prediction  | 0.05 | A7, A9 |
| E12_main | main | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Accuracy improvement, for by initial prediction  | 0.11 | A7, A9 |
| E5_main | main | In Experiment 1 prediction task, Disagreeing LLM versus Agreeing LLM on Directionally correct revisions, for by initial  | 2.60 | A8 |
| E6_main | main | In Experiment 2 prediction task, Disagreeing LLM versus Agreeing LLM on Directionally correct revisions, for by initial  | 1.96 | A8 |
