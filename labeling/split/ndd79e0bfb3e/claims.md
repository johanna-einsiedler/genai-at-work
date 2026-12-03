# The abstract's claims — Althea: The Fact-Checking--Metalearning Tradeoff in AI-Assisted Verification (ndd79e0bfb3e)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 17,836 input and 8,517 output tokens, about $0.14. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 2–4 (8,684 characters, ending at heading: 2 Related Work), 40 sentences.

6 sentences, 2 results: 0 with a number, 2 without (2 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 1 consistent, 1 partial, 0 none; 1/3 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Fact-checking systems must be scalable and epistemically trustworthy. |  |  |  |  |  |  |
| A2 | result | We introduce Althea, a retrieval -augmented system for user driven claim evaluation that matches standard pipelines on the AVeriTeC dataset and shows a particular improvement on challenging cases with mixed evidence. |  | I36 (p. 3): “Althea, a retrieval-augmented fact-checking system whose four user-selectable strategies (Source, Fact-Checking, Evidence, Controversial) keep evidence exploration and the provisional judgment with the user.” I37 (p. 3): “On the AVeriTeC benchmark it achieves the best Macro-F1 of the four systems compared, so the user-study results below are not artifacts of a weak verdict engine.” | E1_1, E2_1, E3_1 | consistent | four (I36): not printed; four (I37): not printed |  (note: I37 restates the AVeriTeC benchmark performance but does not explicitly mention the improvement on challenging cases with mixed evidence.) |
| A3 | method | A longitudinal survey experiment (𝑁 = 961) treats a ten-day follow-up as a fading test: after modeling a verification procedure, we remove the system and ask whether users reproduce it unaided, testing metalearning rather than one -time accuracy. | 961, ten, one |  |  |  |  |  |
| A4 | method | We compare two AI -assisted treatments, Exploratory (guided reasoning) and Summary (synthesized verdicts), against two baselines, unrelated news and Self-search. | two, two |  |  |  |  |  |
| A5 | result | The treatments yield the strongest immediate accuracy and confidence gains but do not survive the fading test: on unseen claims they perform no better than news, while Self-search, with no procedure to fade, retains a Authors’ Contact Information: Svetlana Churina 2 , churinas@nus.edu.sg; Kokil Jaidka 4 , jaidka@nus.edu.sg; Anab Maulana Barik 3 , anabmaulana@u.nus.edu; Harshit Aneja, contactaneja@gmail.com; Cai Yang4 , cai.yang@u.nus.edu; Insyirah Binte Imam Mujtahid, insyirah@nus.edu.sg; Wynne Hsu2,3 , whsu@comp.nus.edu.sg; Mong Li Lee 2 , leeml@comp.nus.edu.sg, Centre for Trusted Internet & Community (CTIC), and 2 Institute of Data Science, and 3 School of Computing, and 4 Department of Communications and New Media, National University of Singapore (NUS), Singapore, Singapore. |  | I39 (p. 4): “Both AI -assisted treatments produce the largest immediate gains (𝑑 ≈ 1.0 over the passive baseline) and neither survives the fading test: on claims no condition had seen, they are indistinguishable from Random News, while the unassisted Self-search baseline alone generalizes.” I40 (p. 4): “The conditions that most improve accuracy at the point of use are the least likely to leave a user able to verify without the system.” | E13_1, E14_1, E17_1, E18_1 | partial | 1.0 (I39): exact in E13_1.quote | The record matches the immediate accuracy gain of d ≈ 1.0 for both treatments (E13_1, E14_1) and shows immediate confidence gains (E17_1, E18_1), but lacks estimates for the fading test on unseen claims, particularly for the Self-search condition. ⚑ every stated number printed, but not called exact (note: The abstract sentence was cut off and merged with the authors' contact information due to a PDF parsing error.) |
| A6 | other | Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first pa ge. |  |  |  |  |  |  (note: Copyright boilerplate text.) |

## Claims the record does not back in full

- **A5** (partial): “The treatments yield the strongest immediate accuracy and confidence gains but do not survive the fading test: on unseen claims they perform no better than news, while Self-search, with no procedure to fade, retains a Authors’ Contact Information: Svetlana Churina 2 , churinas@nus.edu.sg; Kokil Jaidka 4 , jaidka@nus.edu.sg; Anab Maulana Barik 3 , anabmaulana@u.nus.edu; Harshit Aneja, contactaneja@gmail.com; Cai Yang4 , cai.yang@u.nus.edu; Insyirah Binte Imam Mujtahid, insyirah@nus.edu.sg; Wynne Hsu2,3 , whsu@comp.nus.edu.sg; Mong Li Lee 2 , leeml@comp.nus.edu.sg, Centre for Trusted Internet & Community (CTIC), and 2 Institute of Data Science, and 3 School of Computing, and 4 Department of Communications and New Media, National University of Singapore (NUS), Singapore, Singapore.” — The record matches the immediate accuracy gain of d ≈ 1.0 for both treatments (E13_1, E14_1) and shows immediate confidence gains (E17_1, E18_1), but lacks estimates for the fading test on unseen claims, particularly for the Self-search condition.

## Main estimates no claim rests on

- E4_1: In AVeriTeC Benchmark Evaluation, Althea versus baseline on Supported F1 — None (Table 1, col Sup, row Althea)
- E5_1: In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Supported F1 — None (Table 1, col Sup, row Althea)
- E6_1: In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Supported F1 — None (Table 1, col Sup, row Althea)
- E7_1: In AVeriTeC Benchmark Evaluation, Althea versus baseline on Refuted F1 — None (Table 1, col Ref, row Althea)
- E8_1: In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Refuted F1 — None (Table 1, col Ref, row Althea)
- E9_1: In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Refuted F1 — -0.04 (text)
- E10_1: In AVeriTeC Benchmark Evaluation, Althea versus baseline on Nee+Conf F1 — None (Table 1, col Nee+Conf, row Althea)
- E11_1: In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Nee+Conf F1 — None (Table 1, col Nee+Conf, row Althea)
- E12_1: In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Nee+Conf F1 — 64 (text)
- E15_1: In Survey Experiment (Study 2), Self-search versus Random News (Control) on Mean fact-checking accuracy, at Wave 1 — None (text)
- E16_1: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, at Wave 1 — 0.02 (text)
- E19_1: In Survey Experiment (Study 2), Self-search versus Random News (Control) on Fact-checking confidence, at Wave 1 — None (text)
- E20_1: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Fact-checking confidence, at Wave 1 — None (text)
- E21_1: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at Wave 1 — None (Table 16, col Summary Mode, row After 1 Intervention)
- E22_1: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at Wave 1 — None (Table 16, col Exploratory Mode, row After 1 Intervention)
- E27_1: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Expert search, at Wave 1 — 0.72 (text)
- E31_1: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Perspective integration, at Wave 1 — 0.41 (text)
- E32_1: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Strategy use: Perspective integration, at Wave 1 — 1.51 (text)
- E34_1: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Strategy use: Perspective integration, at Wave 1 — None (text)
- est_E46_1: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Number of distinct strategies used, at Wave 1 — None (text)
- est_E50: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Total strategy uses, at Wave 1 — None (text)
- est_E59: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Cognitive load, at Wave 1 — None (text)
- est_E60: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on User engagement, at Wave 1 — None (text)
- est_E61: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Overall improvement, at Wave 1 — 1.393 (Table 18, col Model 1 | b (SE), row Summary Mode)
- est_E62: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Overall improvement, at Wave 1 — 1.438 (Table 18, col Model 1 | b (SE), row Exploratory Mode)
- est_E63: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Overall improvement, for Democrat-leaning vs Republican-leaning, at Wave 1 — −0.035 (Table 18, col Model 2 | b (SE), row Summary Mode × Party identification)
- est_E64: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Overall improvement, for Democrat-leaning vs Republican-leaning, at Wave 1 — −0.123 (Table 18, col Model 2 | b (SE), row Exploratory Mode × Party identification)
- est_E65: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at After 1 Intervention — None (Table 14, col Summary Mode, row After 1 Intervention)
- est_E66: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at After 1 Intervention — None (Table 14, col Exploratory Mode, row After 1 Intervention)
- est_E67: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at After 2 Interventions — None (Table 14, col Summary Mode, row After 2 Interventions)
- est_E68: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at After 2 Interventions — None (Table 14, col Exploratory Mode, row After 2 Interventions)
- est_E69: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at After 5 Interventions — None (Table 14, col Summary Mode, row After 5 Interventions)
- est_E70: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at After 5 Interventions — None (Table 14, col Exploratory Mode, row After 5 Interventions)
- est_E71: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at After 1 Intervention — None (Table 15, col Summary Mode, row After 1 Intervention)
- est_E72: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at After 1 Intervention — None (Table 15, col Exploratory Mode, row After 1 Intervention)
- est_E73: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at After 2 Interventions — None (Table 15, col Summary Mode, row After 2 Interventions)
- est_E74: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at After 2 Interventions — None (Table 15, col Exploratory Mode, row After 2 Interventions)
- est_E75: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at After 5 Interventions — None (Table 15, col Summary Mode, row After 5 Interventions)
- est_E76: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at After 5 Interventions — None (Table 15, col Exploratory Mode, row After 5 Interventions)
- est_E77: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at After 1 Intervention — None (Table 16, col Summary Mode, row After 1 Intervention)
- est_E78: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at After 1 Intervention — None (Table 16, col Exploratory Mode, row After 1 Intervention)
- est_E79: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at After 2 Interventions — None (Table 16, col Summary Mode, row After 2 Interventions)
- est_E80: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at After 2 Interventions — None (Table 16, col Exploratory Mode, row After 2 Interventions)
- E81_T16: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at After 5 Interventions — None (Table 16, col Summary Mode, row After 5 Interventions)
- E82_T16: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at After 5 Interventions — None (Table 16, col Exploratory Mode, row After 5 Interventions)
- E83_T17: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS015, at Wave 1 — None (Table 17, col Summary, row STS015)
- E84_T17: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS015, at Wave 1 — None (Table 17, col Exploratory, row STS015)
- E85_T17: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS015, at Wave 1 — None (Table 17, col Exploratory, row STS015)
- E86_T17: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS107, at Wave 1 — None (Table 17, col Summary, row STS107)
- E87_T17: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS107, at Wave 1 — None (Table 17, col Exploratory, row STS107)
- E88_T17: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS107, at Wave 1 — None (Table 17, col Exploratory, row STS107)
- E89_T17: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS006, at Wave 1 — None (Table 17, col Summary, row STS006)
- E90_T17: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS006, at Wave 1 — None (Table 17, col Exploratory, row STS006)
- E91_T17: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS006, at Wave 1 — None (Table 17, col Exploratory, row STS006)
- E92_T17: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS104, at Wave 1 — None (Table 17, col Summary, row STS104)
- E93_T17: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS104, at Wave 1 — None (Table 17, col Exploratory, row STS104)
- E94_T17: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS104, at Wave 1 — None (Table 17, col Exploratory, row STS104)
- E95_T17: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS106, at Wave 1 — None (Table 17, col Summary, row STS106)
- E96_T17: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS106, at Wave 1 — None (Table 17, col Exploratory, row STS106)
- E97_T17: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS106, at Wave 1 — +9.6pp (Table 17, col Exploratory, row STS106)
- E98_T17: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS016, at Wave 1 — None (Table 17, col Summary, row STS016)
- E99_T17: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS016, at Wave 1 — None (Table 17, col Exploratory, row STS016)
- E100_T17: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS016, at Wave 1 — None (Table 17, col Exploratory, row STS016)
- E101_T17: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS001, at Wave 1 — None (Table 17, col Summary, row STS001)
- E102_T17: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS001, at Wave 1 — None (Table 17, col Exploratory, row STS001)
- E103_T17: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS001, at Wave 1 — None (Table 17, col Exploratory, row STS001)
- E104_T17: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS017, at Wave 1 — None (Table 17, col Summary, row STS017)
- E105_T17: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS017, at Wave 1 — None (Table 17, col Exploratory, row STS017)
- E106_T17: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS017, at Wave 1 — +11.8pp (Table 17, col Exploratory, row STS017)
- E107_T17: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS005, at Wave 1 — None (Table 17, col Summary, row STS005)
- E108_T17: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS005, at Wave 1 — None (Table 17, col Exploratory, row STS005)
- E109_T17: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS005, at Wave 1 — None (Table 17, col Exploratory, row STS005)
- E110_T17: In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS014, at Wave 1 — None (Table 17, col Summary, row STS014)
- E111_T17: In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS014, at Wave 1 — None (Table 17, col Exploratory, row STS014)
- E112_T17: In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS014, at Wave 1 — None (Table 17, col Exploratory, row STS014)
- E113_T11: In Post-hoc comparison of tools, Althea versus Perplexity on Correct verdicts — None (Table 11, col Althea, row Correct / 10)
- E114_T11: In Post-hoc comparison of tools, Althea versus ChatGPT on Correct verdicts — None (Table 11, col Althea, row Correct / 10)
- E115_T11: In Post-hoc comparison of tools, Althea versus Google Search on Correct verdicts — None (Table 11, col Althea, row Correct / 10)
- E116_T11: In Post-hoc comparison of tools, Althea versus Google AI Mode on Correct verdicts — None (Table 11, col Althea, row Correct / 10)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_1 | main | In AVeriTeC Benchmark Evaluation, Althea versus baseline on Macro-F1 |  | A2 |
| E2_1 | main | In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Macro-F1 |  | A2 |
| E3_1 | main | In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Macro-F1 |  | A2 |
| E13_1 | main | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at Wave 1 | 1.04 | A5 |
| E14_1 | main | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at Wave 1 | 1.00 | A5 |
| E17_1 | main | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at Wave 1 | 0.88 | A5 |
| E18_1 | main | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at Wave 1 | 0.77 | A5 |
