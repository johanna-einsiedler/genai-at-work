# The abstract's claims — "I'm Not Sure, But...": Examining the Impact of Large Language Models' Uncertainty Expression on User Reliance and Trust (d1c4da812d67)

Two calls run 2026-11-01 08:47 with gemini-3.1-pro-preview, prompt version de773e57b5; 13,767 input and 6,445 output tokens, about $0.10. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–2 (7,112 characters, ending at heading: 2 RELATED WORK), 38 sentences.

12 sentences, 3 results: 0 with a number, 3 without (0 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 2 consistent, 1 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Widely deployed large language models (LLMs) can produce convincing yet incorrect outputs, potentially misleading users who may rely on them as if they were correct. |  |  |  |  |  |  |
| A2 | background | To reduce such overreliance, there have been calls for LLMs to communicate their uncertainty to end users. |  |  |  |  |  |  |
| A3 | background | However, there has been little empirical work examining how users perceive and act upon LLMs’ expressions of uncertainty. |  |  |  |  |  |  |
| A4 | method | We explore this question through a large-scale, pre-registered, human-subject experiment (N=404) in which participants answer medical questions with or without access to responses from a fictional LLM-infused search engine. | 404 |  |  |  |  |  |
| A5 | method | Using both behavioral and self-reported measures, we examine how different natural language expressions of uncertainty impact participants’ reliance, trust, and overall task performance. |  |  |  |  |  |  |
| A6 | result | We find that firstperson expressions (e.g., “I’m not sure, but...”) decrease participants’ confidence in the system and tendency to agree with the system’s answers, while increasing participants’ accuracy. |  | I32 (p. 2): “We find that participants who are shown first-person expressions of uncertainty are less confident in the system’s answers, agree with the system’s answers less often, and submit more correct answers compared with participants who see no expression of uncertainty.” | est_E2, est_E7, est_E52 | consistent |  |  |
| A7 | result | An exploratory analysis suggests that this increase can be attributed to reduced (but not fully eliminated) overreliance on incorrect answers. |  | I35 (p. 2): “An exploratory analysis suggests that the increased accuracy can be attributed to reduced (but not fully eliminated) overreliance on the system’s incorrect answers.” | est_E71 | partial |  | The record shows a within-condition increase in correctness for incorrect answers, but lacks the numerical estimate for the between-condition comparison (Uncertain1st versus Control) on questions the system answered incorrectly (E66) to fully support the claim about the overall accuracy increase. |
| A8 | result | While we observe similar effects for uncertainty expressed from a general perspective (e.g., “It’s not clear, but...”), these effects are weaker and not statistically significant. |  | I36 (p. 2): “While we observe similar effects for uncertainty expressed from a general perspective, these effects are weaker and not statistically significant.” | est_E3, est_E8, est_E53 | consistent |  |  |
| A9 | implication | Our findings suggest that using natural language expressions of uncertainty may be an effective approach for reducing overreliance on LLMs, but that the precise language used matters. |  |  |  |  |  |  |
| A10 | implication | This highlights the importance of user testing before deploying LLMs at scale. |  |  |  |  |  |  |
| A11 | other | CCS CONCEPTS •Human-centered computing → Empirical studies in HCI ; • Computing methodologies → Artificial intelligence. ∗Most work done during an internship at Microsoft. |  |  |  |  |  |  |
| A12 | other | Permission to make digital or hard copies of part or all of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A7** (partial): “An exploratory analysis suggests that this increase can be attributed to reduced (but not fully eliminated) overreliance on incorrect answers.” — The record shows a within-condition increase in correctness for incorrect answers, but lacks the numerical estimate for the between-condition comparison (Uncertain1st versus Control) on questions the system answered incorrectly (E66) to fully support the claim about the overall accuracy increase.

## Main estimates no claim rests on

- est_E1: In Information-seeking tasks, Control versus No-AI on Agreement with AI system's answer, for full sample — None (Table 1, col No-AI, row Agree(%))
- est_E4: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Agreement with AI system's answer, for full sample — None (Table 1, col Uncertain1st, row Agree(%))
- est_E5: In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Agreement with AI system's answer, for full sample — None (Table 2, panel Uncertain1st, col Uncertain, row Agree (%))
- est_E6: In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Agreement with AI system's answer, for full sample — None (Table 2, panel UncertainGeneral, col Uncertain, row Agree (%))
- est_E9: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Confidence in AI system's answer, for full sample — None (Table 1, col Uncertain1st, row ConfidenceAI(1-5))
- est_E10: In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Confidence in AI system's answer, for full sample — None (Table 2, panel Uncertain1st, col Uncertain, row ConfidenceAI (1-5))
- est_E11: In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Confidence in AI system's answer, for full sample — None (Table 2, panel UncertainGeneral, col Uncertain, row ConfidenceAI (1-5))
- est_E12: In Information-seeking tasks, Control versus No-AI on Confidence in final answer, for full sample — None (Table 1, col No-AI, row ConfidenceAnswer(1-5))
- est_E13: In Information-seeking tasks, Uncertain1st versus Control on Confidence in final answer, for full sample — None (Table 1, col Uncertain1st, row ConfidenceAnswer(1-5))
- est_E14: In Information-seeking tasks, UncertainGeneral versus Control on Confidence in final answer, for full sample — None (Table 1, col UncertainGeneral, row ConfidenceAnswer(1-5))
- est_E15: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Confidence in final answer, for full sample — None (Table 1, col Uncertain1st, row ConfidenceAnswer(1-5))
- est_E16: In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Confidence in final answer, for full sample — None (Table 2, panel Uncertain1st, col Uncertain, row ConfidenceAnswer (1-5))
- est_E17: In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Confidence in final answer, for full sample — None (Table 2, panel UncertainGeneral, col Uncertain, row ConfidenceAnswer (1-5))
- est_E18: In Information-seeking tasks, Uncertain1st versus Control on Clicking on linked sources, for full sample — None (Table 1, col Uncertain1st, row LinkClick(%))
- est_E19: In Information-seeking tasks, UncertainGeneral versus Control on Clicking on linked sources, for full sample — None (Table 1, col UncertainGeneral, row LinkClick(%))
- est_E20: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Clicking on linked sources, for full sample — None (Table 1, col Uncertain1st, row LinkClick(%))
- est_E21: In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Clicking on linked sources, for full sample — None (Table 2, panel Uncertain1st, col Uncertain, row LinkClick (%))
- est_E22: In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Clicking on linked sources, for full sample — None (text)
- est_E23: In Information-seeking tasks, Uncertain1st versus Control on Self-reported use of AI system's answer, for full sample — None (Table 1, col Uncertain1st, row UseAI(%))
- est_E24: In Information-seeking tasks, UncertainGeneral versus Control on Self-reported use of AI system's answer, for full sample — None (Table 1, col UncertainGeneral, row UseAI(%))
- est_E25: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Self-reported use of AI system's answer, for full sample — None (Table 1, col Uncertain1st, row UseAI(%))
- est_E26: In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Self-reported use of AI system's answer, for full sample — None (Table 2, panel Uncertain1st, col Uncertain, row UseAI (%))
- est_E27: In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Self-reported use of AI system's answer, for full sample — None (Table 2, panel UncertainGeneral, col Uncertain, row UseAI (%))
- est_E28: In Information-seeking tasks, Uncertain1st versus Control on Self-reported use of linked sources, for full sample — None (Table 1, col Uncertain1st, row UseLink(%))
- est_E29: In Information-seeking tasks, UncertainGeneral versus Control on Self-reported use of linked sources, for full sample — None (Table 1, col UncertainGeneral, row UseLink(%))
- est_E30: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Self-reported use of linked sources, for full sample — None (Table 1, col Uncertain1st, row UseLink(%))
- est_E31: In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Self-reported use of linked sources, for full sample — None (Table 2, panel Uncertain1st, col Uncertain, row UseLink (%))
- est_E33: In Information-seeking tasks, Control versus No-AI on Self-reported use of internet search, for full sample — None (Table 1, col No-AI, row UseInternet(%))
- est_E34: In Information-seeking tasks, Uncertain1st versus Control on Self-reported use of internet search, for full sample — None (Table 1, col Uncertain1st, row UseInternet(%))
- est_E35: In Information-seeking tasks, UncertainGeneral versus Control on Self-reported use of internet search, for full sample — None (Table 1, col UncertainGeneral, row UseInternet(%))
- est_E36: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Self-reported use of internet search, for full sample — None (Table 1, col Uncertain1st, row UseInternet(%))
- est_E37: In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Self-reported use of internet search, for full sample — None (Table 2, panel Uncertain1st, col Uncertain, row UseInternet (%))
- est_E38: In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Self-reported use of internet search, for full sample — None (Table 2, panel UncertainGeneral, col Uncertain, row UseInternet (%))
- est_E39: In Information-seeking tasks, Uncertain1st versus Control on Trust beliefs about the AI system, for full sample — None (Table 1, col Uncertain1st, row TrustBelief(1-5))
- est_E40: In Information-seeking tasks, UncertainGeneral versus Control on Trust beliefs about the AI system, for full sample — None (Table 1, col UncertainGeneral, row TrustBelief(1-5))
- est_E41: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Trust beliefs about the AI system, for full sample — None (Table 1, col Uncertain1st, row TrustBelief(1-5))
- est_E42: In Information-seeking tasks, Uncertain1st versus Control on Trust intentions toward the AI system, for full sample — None (Table 1, col Uncertain1st, row TrustIntention(1-5))
- est_E43: In Information-seeking tasks, UncertainGeneral versus Control on Trust intentions toward the AI system, for full sample — None (Table 1, col UncertainGeneral, row TrustIntention(1-5))
- est_E44: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Trust intentions toward the AI system, for full sample — None (Table 1, col Uncertain1st, row TrustIntention(1-5))
- est_E45: In Information-seeking tasks, Uncertain1st versus Control on Perceived anthropomorphism of the AI system, for full sample — None (Table 1, col Uncertain1st, row Anthropomorphism(1-5))
- est_E46: In Information-seeking tasks, UncertainGeneral versus Control on Perceived anthropomorphism of the AI system, for full sample — None (Table 1, col UncertainGeneral, row Anthropomorphism(1-5))
- est_E47: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Perceived anthropomorphism of the AI system, for full sample — None (Table 1, col Uncertain1st, row Anthropomorphism(1-5))
- est_E48: In Information-seeking tasks, Uncertain1st versus Control on Perceived transparency of the AI system, for full sample — None (Table 1, col Uncertain1st, row Transparency(1-5))
- est_E49: In Information-seeking tasks, UncertainGeneral versus Control on Perceived transparency of the AI system, for full sample — None (Table 1, col UncertainGeneral, row Transparency(1-5))
- est_E50: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Perceived transparency of the AI system, for full sample — None (Table 1, col Uncertain1st, row Transparency(1-5))
- est_E51: In Information-seeking tasks, Control versus No-AI on Correctness of final answer, for full sample — None (Table 1, col No-AI, row Correct(%))
- est_E54: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Correctness of final answer, for full sample — None (Table 1, col Uncertain1st, row Correct(%))
- est_E55: In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Correctness of final answer, for full sample — None (Table 2, panel Uncertain1st, col Uncertain, row Correct (%))
- est_E56: In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Correctness of final answer, for full sample — None (Table 2, panel UncertainGeneral, col Uncertain, row Correct (%))
- est_E57: In Information-seeking tasks, Control versus No-AI on Time on task, for full sample — None (Table 1, col No-AI, row Time(min))
- est_E58: In Information-seeking tasks, Uncertain1st versus Control on Time on task, for full sample — None (Table 1, col Uncertain1st, row Time(min))
- est_E59: In Information-seeking tasks, UncertainGeneral versus Control on Time on task, for full sample — None (Table 1, col UncertainGeneral, row Time(min))
- est_E60: In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Time on task, for full sample — None (Table 1, col Uncertain1st, row Time(min))
- est_E61: In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Time on task, for full sample — None (Table 2, panel Uncertain1st, col Uncertain, row Time (min))
- est_E62: In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Time on task, for full sample — None (Table 2, panel UncertainGeneral, col Uncertain, row Time (min))
- est_E63: In Information-seeking tasks, Control versus No-AI on Correctness of final answer, for questions the system answered correctly — None (text)
- est_E64: In Information-seeking tasks, Control versus No-AI on Correctness of final answer, for questions the system answered incorrectly — None (text)
- est_E70: In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Correctness of final answer, for questions the system answered correctly — None (text)
- est_E72: In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Correctness of final answer, for questions the system answered correctly — None (text)
- est_E73: In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Correctness of final answer, for questions the system answered incorrectly — None (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E2 | main | In Information-seeking tasks, Uncertain1st versus Control on Agreement with AI system's answer, for full sample |  | A6 |
| est_E7 | main | In Information-seeking tasks, Uncertain1st versus Control on Confidence in AI system's answer, for full sample |  | A6 |
| est_E52 | main | In Information-seeking tasks, Uncertain1st versus Control on Correctness of final answer, for full sample |  | A6 |
| est_E71 | main | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Correctness of final answe |  | A7 |
| est_E3 | main | In Information-seeking tasks, UncertainGeneral versus Control on Agreement with AI system's answer, for full sample |  | A8 |
| est_E8 | main | In Information-seeking tasks, UncertainGeneral versus Control on Confidence in AI system's answer, for full sample |  | A8 |
| est_E53 | main | In Information-seeking tasks, UncertainGeneral versus Control on Correctness of final answer, for full sample |  | A8 |
