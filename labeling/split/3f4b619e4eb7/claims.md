# The abstract's claims — ChatGPT-Assisted Decision-Making: An In-Depth Exploration of the Human–AI Interaction (3f4b619e4eb7)

Two calls run 2026-11-17 12:38 with gemini-3.1-pro-preview, prompt version de773e57b5; 12,036 input and 6,353 output tokens, about $0.10. The abstract from the pool (not found in the PDF); the introduction pp. 2–5 (13,341 characters, ending at heading: 3. Method), 67 sentences.

10 sentences, 4 results: 0 with a number, 4 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 2 consistent, 1 partial, 1 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | The use of ChatGPT in assisting decision-making processes presents significant challenges. |  |  |  |  |  |  |
| A2 | background | True experimental studies are largely absent from the literature, and many domains remain under-explored. |  |  |  |  |  |  |
| A3 | background | Reliable data on how users engage with ChatGPT in practice is also scarce. |  |  |  |  |  |  |
| A4 | method | This study experimentally evaluated ChatGPT’s accuracy and efficiency in military decision-making tasks, including report drafting, knowledge summarization, idea generation, and problem-solving. |  |  |  |  |  |  |
| A5 | method | A total of 220 participants were divided between an experimental group using ChatGPT 3.5 and a control group using Google Advanced Search. | 220, 3.5 |  |  |  |  |  |
| A6 | result | ChatGPT improved accuracy in knowledge summarization and idea generation but decreased it in report drafting and problem-solving. |  |  | est_T1_Acc_raw, est_T2_Acc_raw, est_T3_Acc_raw, est_T4_Acc_raw, est_T5_Acc_raw | consistent |  |  (note: The introduction states the research questions regarding these tasks but does not report the findings.) |
| A7 | result | When controlling for time and assistant contribution, the benefits disappeared while the drawbacks persisted. |  |  | est_T1_Acc_reg, est_T2_Acc_reg, est_T3_Acc_reg, est_T4_Acc_reg, est_T5_Acc_reg | consistent |  |  |
| A8 | result | Participants perceived ChatGPT’s outputs as more relevant, sufficient, and trustworthy and preferred working in tandem with the assistant. |  |  | est_T1_Rel, est_T4_Rel, est_T1_Suff, est_T4_Suff, est_T1_Trust, est_T4_Trust | partial |  | The record contains estimates showing higher relevance, sufficiency, and trustworthiness for some tasks, but it lacks any outcome or estimate assessing participants' preference for working in tandem with the assistant. |
| A9 | result | Prompt engineering use was minimal. |  |  |  | none |  | The record lacks any outcome or estimate quantifying the frequency or minimal use of prompt engineering (it only reports the accuracy of 'verbatim users' without providing their proportion). |
| A10 | implication | Overall, ChatGPT can aid decision-making but carries risks, highlighting the need for further experimental research. © 2025 Taylor & Francis Group, LLC. |  |  |  |  |  |  (note: The sentence also contains copyright information at the end, but the primary substance is an implication.) |

## Claims the record does not back in full

- **A8** (partial): “Participants perceived ChatGPT’s outputs as more relevant, sufficient, and trustworthy and preferred working in tandem with the assistant.” — The record contains estimates showing higher relevance, sufficiency, and trustworthiness for some tasks, but it lacks any outcome or estimate assessing participants' preference for working in tandem with the assistant.
- **A9** (none): “Prompt engineering use was minimal.” — The record lacks any outcome or estimate quantifying the frequency or minimal use of prompt engineering (it only reports the accuracy of 'verbatim users' without providing their proportion).

## Main estimates no claim rests on

- est_T1_Time: In T1, T versus C on O_Time, for full sample — d = -0.44 (Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 1. The SALUTE report (report drafting))
- est_T1_Contrib: In T1, T versus C on O_Contrib, for full sample — d = 1.24 (Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 1. The SALUTE report (report drafting))
- est_T1_Acc_Verb: In T1, T versus C on O_Acc, for verbatim users — d = -0.42 (text)
- est_T2_Time: In T2, T versus C on O_Time, for full sample — d = -0.67 (Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 2. Should I go by my feeling? (knowledge summarization))
- est_T2_Contrib: In T2, T versus C on O_Contrib, for full sample — d = 2.24 (Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 2. Should I go by my feeling? (knowledge summarization))
- est_T2_Acc_Verb_Sum: In T2, T versus C on O_Acc, for verbatim or summarized users — d = 0.17 (text)
- est_T2_Unjust: In T2, T versus C on O_Unjustified, for full sample — None (text)
- est_T2_Env: In T2, T versus C on O_Env, for full sample — d = 0.39 (text)
- est_T3_Time: In T3, T versus C on O_Time, for full sample — d = -0.44 (Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 3. Reducing insurgency control (idea generation))
- est_T3_Contrib: In T3, T versus C on O_Contrib, for full sample — d = 2.57 (Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 3. Reducing insurgency control (idea generation))
- est_T3_Acc_NovVsExp: In T3, T versus C on O_Acc, for novices (experimental) vs experienced (control) — d = 0.84 (text)
- est_T3_Acc_Verb_item4: In T3, T versus C on O_Acc, for verbatim users — d = 0.30 (text)
- est_T4_Time: In T4, T versus C on O_Time, for full sample — d = -0.28 (Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 4. A kiss on the cheek (problem solving based on knowledge of principles))
- est_T4_Contrib: In T4, T versus C on O_Contrib, for full sample — d = 1.06 (Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 4. A kiss on the cheek (problem solving based on knowledge of principles))
- est_T5_Time: In T5, T versus C on O_Time, for full sample — d = 0.20 (Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 5. The dubious bag pack (problem solving based on procedural knowledge))
- est_T5_Contrib: In T5, T versus C on O_Contrib, for full sample — d = 2.37 (Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 5. The dubious bag pack (problem solving based on procedural knowledge))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_T1_Acc_raw | main | In T1, T versus C on O_Acc, for full sample | d = -0.53 | A6 |
| est_T2_Acc_raw | main | In T2, T versus C on O_Acc, for full sample | d = 0.33 | A6 |
| est_T3_Acc_raw | main | In T3, T versus C on O_Acc, for full sample | d = 0.96 | A6 |
| est_T4_Acc_raw | main | In T4, T versus C on O_Acc, for full sample | d = -0.27 | A6 |
| est_T5_Acc_raw | main | In T5, T versus C on O_Acc, for full sample | d = -0.06 | A6 |
| est_T1_Acc_reg | supporting | In T1, T versus C on O_Acc, for full sample | b = 0.22 | A7 |
| est_T2_Acc_reg | supporting | In T2, T versus C on O_Acc, for full sample | b = -0.04 | A7 |
| est_T3_Acc_reg | supporting | In T3, T versus C on O_Acc, for full sample | b = -0.19 | A7 |
| est_T4_Acc_reg | supporting | In T4, T versus C on O_Acc, for full sample | b = 0.20 | A7 |
| est_T5_Acc_reg | supporting | In T5, T versus C on O_Acc, for full sample | b = 0.25 | A7 |
| est_T1_Rel | main | In T1, T versus C on O_Rel, for full sample |  | A8 |
| est_T4_Rel | main | In T4, T versus C on O_Rel, for full sample |  | A8 |
| est_T1_Suff | main | In T1, T versus C on O_Suff, for full sample |  | A8 |
| est_T4_Suff | main | In T4, T versus C on O_Suff, for full sample |  | A8 |
| est_T1_Trust | main | In T1, T versus C on O_Trust, for full sample |  | A8 |
| est_T4_Trust | main | In T4, T versus C on O_Trust, for full sample |  | A8 |
