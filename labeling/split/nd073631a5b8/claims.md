# The abstract's claims — Offline Reinforcement Learning for Adaptive Support in AI-Assisted Decision-Making (nd073631a5b8)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 7,899 input and 10,385 output tokens, about $0.14. The abstract from the pool (not found in the PDF); the introduction pp. 1–3 (12,176 characters, ending at heading: 2 BACKGROUND & RELATED WORK), 48 sentences.

11 sentences, 3 results: 0 with a number, 3 without (1 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 0 consistent, 1 partial, 2 none; 2/7 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | AI decision-support tools typically offer a fixed type of assistance, like AI recommendations and explanations, regardless of the specific decision, individual, or broader context. |  |  |  |  |  |  |
| A2 | background | This fixed design has been shown to hinder both human-AI decision accuracy and human skill improvement in the task. |  |  |  |  |  |  |
| A3 | background | We posit that AI assistance needs to be dynamic, changing in response to contextual factors (e.g., AI uncertainty, task difficulty), individual differences, and specified objectives (e.g., decision accuracy, skill improvement). |  |  |  |  |  |  |
| A4 | other | To enable such adaptive support, we propose reinforcement learning (RL) as a general approach for modeling human-AI decision-making to optimize human-AI interaction for diverse objectives. |  |  |  |  |  |  (note: Classified as 'other' because it states the paper's proposal/contribution.) |
| A5 | background | RL enables optimizing various objectives in AI-assisted decision-making by tailoring and adaptively providing decision support to humans - the right type of assistance, to the right person, at the right time. |  |  |  |  |  |  |
| A6 | method | We instantiated our approach with two objectives: human-AI accuracy on the decision-making task and human skill improvement (i.e., learning about the task) and learned decision support policies from previous human-AI interaction data. | two |  |  |  |  |  |
| A7 | method | We compared the optimized policies against several baselines in AI-assisted decision-making. |  |  |  |  |  |  |
| A8 | result | Across two experiments (N = 316 and N = 964), our results consistently demonstrated that people interacting with policies optimized for accuracy achieve significantly higher accuracy - and even human-AI complementarity - compared to those interacting with any other type of AI support. |  | I5 (p. 1): “Across two experiments (N = 316 and N = 964), our results consistently demonstrated that people interacting with policies optimized for arXiv:2403.05911v2 [cs.HC] 14 Apr 2024” I6 (p. 2): “accuracy achieve significantly better accuracy — and even human- AI complementarity — compared to those interacting with any other type of AI support.” I45 (p. 3): “Second, our results from the first (N=316) and second (N=964) human-subject studies demonstrated that policies optimized for accuracy consistently, and significantly improved the immediate decision accuracy of both NFC groups compared to various baselines and learningoptimized policies.” | est_E1, est_E2, est_E3, est_E4, est_E11, est_E12, est_E13, est_E14, est_E15, est_E16, est_E17, est_E18, est_E19_1, est_E20_1 | partial | 316 (I5): not printed; 964 (I5): not printed; 2403.05911 (I5): not printed; 14 (I5): rounded in est_E1.statistic; two (I5): rounded in est_E4.statistic; 316 (I45): not printed; 964 (I45): not printed | The record supports the higher immediate accuracy of the accuracy-optimized policy compared to all other types of AI support, but it lacks an estimate for human-AI complementarity (such as a comparison to a human-alone baseline). (note: Quantities 'two', '316' and '964' are omitted as they relate to the number of experiments and sample sizes, not the quantities of the finding itself.) |
| A9 | result | Our results further indicated that human learning was more difficult to optimize than accuracy. |  | I7 (p. 2): “Our results further indicated that human learning was more difficult to optimize than accuracy, with participants who interacted with learning-optimized policies showing significant learning improvement only at times.” I47 (p. 3): “Our results indicate that it was more challenging to optimize for learning compared to immediate decision accuracy.” |  | none |  | The record explicitly notes that the actual learning outcome was measured as a post-test and is excluded from the outcomes, making it impossible to support claims about human learning. |
| A10 | result | While the policies learned the best available actions to optimize learning, participants who interacted with learning-optimized policies showed significant learning improvement only at times. |  | I7 (p. 2): “Our results further indicated that human learning was more difficult to optimize than accuracy, with participants who interacted with learning-optimized policies showing significant learning improvement only at times.” I46 (p. 3): “On the other hand, the learning-optimized policy led to significantly more learning than the accuracy-optimized policy only for the group low in NFC and only in the first experiment.” |  | none |  | The record excludes the actual learning outcome, so it lacks the estimates comparing the learning-optimized policy to the accuracy-optimized policy on actual learning. |
| A11 | implication | Our research (1) demonstrates offline RL to be a promising approach to model the dynamics of human-AI decision-making, leading to policies that may optimize various objectives and provide novel insights about the AI-assisted decision-making space, and (2) emphasizes the importance of considering skill improvement and other human-centric objectives beyond accuracy in AI-assisted decision-making, opening up the novel research challenge of optimizing human-AI interaction for such objectives. |  |  |  |  |  |  (note: The digits '(1)' and '(2)' serve as formatting items for listing rather than quantities.) |

## Claims the record does not back in full

- **A8** (partial): “Across two experiments (N = 316 and N = 964), our results consistently demonstrated that people interacting with policies optimized for accuracy achieve significantly higher accuracy - and even human-AI complementarity - compared to those interacting with any other type of AI support.” — The record supports the higher immediate accuracy of the accuracy-optimized policy compared to all other types of AI support, but it lacks an estimate for human-AI complementarity (such as a comparison to a human-alone baseline).
- **A9** (none): “Our results further indicated that human learning was more difficult to optimize than accuracy.” — The record explicitly notes that the actual learning outcome was measured as a post-test and is excluded from the outcomes, making it impossible to support claims about human learning.
- **A10** (none): “While the policies learned the best available actions to optimize learning, participants who interacted with learning-optimized policies showed significant learning improvement only at times.” — The record excludes the actual learning outcome, so it lacks the estimates comparing the learning-optimized policy to the accuracy-optimized policy on actual learning.

## Main estimates no claim rests on

- est_E5: In Experiment 1, accuracy policy versus SXAI on Trust, for high NFC — None (Figure 7, panel trust, col high NFC)
- est_E6: In Experiment 1, learning policy versus SXAI on Trust, for low NFC — None (Figure 7, panel trust, col low NFC)
- est_E7: In Experiment 1, accuracy policy versus SXAI on Perceived learning, for high NFC — None (Figure 7, panel perceived learning, col high NFC)
- est_E8: In Experiment 1, learning policy versus SXAI on Perceived learning, for low NFC — None (Figure 7, panel perceived learning, col low NFC)
- est_E9: In Experiment 1, accuracy policy versus SXAI on Task enjoyment, for high NFC — None (Figure 7, panel enjoyed task, col high NFC)
- est_E10: In Experiment 1, learning policy versus SXAI on Task enjoyment, for low NFC — None (Figure 7, panel enjoyed task, col low NFC)
- est_E21: In Experiment 2, combined policy versus learning policy on Immediate accuracy, for high NFC — None (Figure 10, panel (a) Immediate accuracy, col high NFC)
- est_E22: In Experiment 2, combined policy versus learning policy on Immediate accuracy, for low NFC — None (Figure 10, panel (a) Immediate accuracy, col low NFC)
- est_E23: In Experiment 2, accuracy policy versus SXAI on Perceived learning, for high NFC — None (Figure 11, panel perceived learning, col high NFC)
- est_E24: In Experiment 2, accuracy policy versus random on Perceived learning, for high NFC — None (Figure 11, panel perceived learning, col high NFC)
- est_E25: In Experiment 2, accuracy policy versus learning policy on Perceived learning, for high NFC — None (Figure 11, panel perceived learning, col high NFC)
- est_E26: In Experiment 2, combined policy versus SXAI on Perceived learning, for high NFC — None (Figure 11, panel perceived learning, col high NFC)
- est_E27: In Experiment 2, combined policy versus random on Perceived learning, for high NFC — None (Figure 11, panel perceived learning, col high NFC)
- est_E28: In Experiment 2, combined policy versus learning policy on Perceived learning, for high NFC — None (Figure 11, panel perceived learning, col high NFC)
- est_E29: In Experiment 2, explanation versus SXAI on Overreliance, for low NFC — None (Figure 9, panel (b) Experiment 2, col low NFC, row overreliance)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E1 | main | In Experiment 1, accuracy policy versus SXAI on Immediate accuracy, for high NFC |  | A8 |
| est_E2 | main | In Experiment 1, accuracy policy versus SXAI on Immediate accuracy, for low NFC |  | A8 |
| est_E3 | main | In Experiment 1, accuracy policy versus learning policy on Immediate accuracy, for high NFC |  | A8 |
| est_E4 | main | In Experiment 1, accuracy policy versus learning policy on Immediate accuracy, for low NFC |  | A8 |
| est_E11 | main | In Experiment 2, accuracy policy versus SXAI on Immediate accuracy, for high NFC |  | A8 |
| est_E12 | main | In Experiment 2, accuracy policy versus SXAI on Immediate accuracy, for low NFC |  | A8 |
| est_E13 | main | In Experiment 2, accuracy policy versus explanation on Immediate accuracy, for high NFC |  | A8 |
| est_E14 | main | In Experiment 2, accuracy policy versus explanation on Immediate accuracy, for low NFC |  | A8 |
| est_E15 | main | In Experiment 2, accuracy policy versus random on Immediate accuracy, for high NFC |  | A8 |
| est_E16 | main | In Experiment 2, accuracy policy versus random on Immediate accuracy, for low NFC |  | A8 |
| est_E17 | main | In Experiment 2, accuracy policy versus learning policy on Immediate accuracy, for high NFC |  | A8 |
| est_E18 | main | In Experiment 2, accuracy policy versus learning policy on Immediate accuracy, for low NFC |  | A8 |
| est_E19_1 | main | In Experiment 2, combined policy versus accuracy policy on Immediate accuracy, for high NFC |  | A8 |
| est_E20_1 | main | In Experiment 2, combined policy versus accuracy policy on Immediate accuracy, for low NFC |  | A8 |
