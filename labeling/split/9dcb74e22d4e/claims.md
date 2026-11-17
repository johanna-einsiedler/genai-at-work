# The abstract's claims — Unraveling the Impact: An Empirical Investigation of ChatGPT’s Exclusion from Stack Overflow (9dcb74e22d4e)

Two calls run 2026-11-17 12:59 with gemini-3.1-pro-preview, prompt version de773e57b5; 13,982 input and 8,842 output tokens, about $0.13. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–5 (10,237 characters, ending at heading: 2 Theoretical Background), 57 sentences.

10 sentences, 6 results: 0 with a number, 6 without (1 given one by the introduction); 6 restated in the introduction. Against the record: 0 exact, 6 consistent, 0 partial, 0 none; 0/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | This study explores the implications of a policy change announced by Stack Overflow, a popular questionand-answer platform, to prohibit the use of ChatGPT for generating questions or answers. |  |  |  |  |  |  |
| A2 | method | T o analyze data from Stack Overflow and Reddit, we employ the difference-in-differences (DID) empirical strategy to examine the impact of Stack Overflow’s policy. |  |  |  |  |  |  |
| A3 | method | Our analysis focuses on the linguistic characteristics of content using natural language processing (NLP) techniques and voting features on both platforms. |  |  |  |  |  |  |
| A4 | result | The results indicate that, after the restriction, the users on Stack Overflow exhibited a change in their answer generation, producing answers that exhibited more language complexity, positivity, and a larger number of words than the users on the AskProgramming subreddit. |  | I19 (p. 3): “Our findings reveal that, relative to the AskProgramming subreddit, answers on Stack Overflow became more positively toned, longer, and more linguistically complex after the restriction.” I22 (p. 3): “Additionally, the complexity of answers on Stack Overflow increased following the restriction of ChatGPT.” I48 (p. 4): “Particularly, we find that while the restriction policy has a limited impact on users who ask questions, it affects users who provide answers, as their answers tend to be more positive and contain more complex language associated with knowledge signaling.” | est_T1_AComplexity_Full_T3, est_T1_APositivity_Full_T3, est_T1_AWords_Full_T3 | consistent |  |  |
| A5 | result | However, there was no discernible impact on the questions asked on Stack Overflow. |  | I23 (p. 3): “No such impact was observed for the questions asked in Stack Overflow.” I48 (p. 4): “Particularly, we find that while the restriction policy has a limited impact on users who ask questions, it affects users who provide answers, as their answers tend to be more positive and contain more complex language associated with knowledge signaling.” | est_T1_QComplexity_Full_T3, est_T1_QPositivity_Full_T3, est_T1_QWords_Full_T3 | consistent |  |  |
| A6 | result | Notably, the answers on Stack Overflow received more upvotes after the restriction, suggesting that the community perceived them to be of higher quality than answers on the subreddit. |  | I25 (p. 3): “Our analysis reveals that, following the restriction of ChatGPT, the answers posted on Stack Overflow received more net upvotes compared to those on the subreddit.” I26 (p. 3): “This finding underscores the positive reception and recognition of the answers provided on Stack Overflow in the absence of ChatGPT-generated content.” I36 (p. 3): “Also, the content generated in the absence of ChatGPT is perceived as higher quality by the platform’s community, compared to a similar platform that allows the use of ChatGPT.” I50 (p. 4): “At the same time, passive users on the platform appreciate the answers more, as evidenced by the increase in net upvotes.” | est_T1_AVotes_Full_T3 | consistent |  |  |
| A7 | result | The frequency analysis reveals a noticeable decrease in the number of questions and answers posted by users on Stack Overflow following the restriction. |  | I28 (p. 3): “However, on the flip side, we observed a decrease in the frequency of questions and answers from users on Stack Overflow after the ChatGPT restriction was implemented.” I35 (p. 3): “Overall, our study demonstrates that implementing a restriction on ChatGPT usage indeed impacts the content-generation behavior of Stack Overflow users, resulting in a lower frequency of question and answer postings.” I49 (p. 4): “However, these positive outcomes come with the concern of a lower frequency of question and answer posts.” | est_T1_QFreq_Full_T8, est_T1_AFreq_Full_T8 | consistent |  |  |
| A8 | result | Additionally, our supplementary analysis suggests a decrease in first-time contributors on Stack Overflow after the restriction. |  | I29 (p. 3): “Our mechanism analysis indicates that this restriction reduced the number of first-time contributors, which may have contributed to the decline in activity.” | est_T1_NewQ_T9, est_T1_NewA_T9 | consistent |  |  |
| A9 | result | W e validate our findings using an independent natural experiment leveraging Italy’s temporary nationwide ChatGPT ban, as well as a scenario-based experiment with 440 participants that provides direct evidence of compensatory knowledge signaling by contributors when AI-generated content is restricted. |  | I21 (p. 3): “Our supplementary analyses, including a natural experiment leveraging Italy’s temporary ChatGPT ban and a scenario-based experiment, provide converging evidence that the improvement on the restricted platform represents a genuine behavioral response rather than solely a relative artifact of degradation on the unrestricted platform.” I40 (p. 4): “Using a DID framework similar to our main analysis, we find consistent effects on linguistic complexity and positivity in r/Italy relative to r/France.” I44 (p. 4): “In addition, we conduct a scenario-based experiment with 440 participants to provide direct evidence that contributors genuinely increase their effort, positivity, and knowledge depth when AI-generated content is restricted, confirming the compensatory knowledge signaling mechanism at the individual level.” | est_T2_AComplexity_TD3, est_T2_APositivity_TD2, est_T3_Effort_Full_TE1, est_T3_Friend_Full_TE1, est_T3_Depth_Full_TE1 | consistent | 440 (I44): not printed |  (note: The quantity '440' was excluded from numbers as it is a sample size.) |
| A10 | other | This study contributes to the existing literature by providing empirical evidence and insights into the decision to prohibit ChatGPT on a question-and-answer platform and provides practical implications to platform managers, informing them about the impact of the restriction on the change in answer content. |  |  |  |  |  |  |

## Main estimates no claim rests on

- est_T1_QWords_Exp_T4: In Task 1, T1 versus C1 on Number of words in questions, for by Experience — -0.0649 (Table 4, col Q Words, row Experience*Treatment)
- est_T1_QWords_Cred_T5: In Task 1, T1 versus C1 on Number of words in questions, for by Credibility — -2.469** (Table 5, col Q Words, row Credibility*Treatment)
- est_T1_AWords_Exp_T4: In Task 1, T1 versus C1 on Number of words in answers, for by Experience — 0.1272 (Table 4, col A Words, row Experience*Treatment)
- est_T1_AWords_Cred_T5: In Task 1, T1 versus C1 on Number of words in answers, for by Credibility — 0.0537 (Table 5, col A Words, row Credibility*Treatment)
- est_T1_QPositivity_Exp_T4: In Task 1, T1 versus C1 on Positivity of questions, for by Experience — -0.0003 (Table 4, col Q Positivity, row Experience*Treatment)
- est_T1_QPositivity_Cred_T5: In Task 1, T1 versus C1 on Positivity of questions, for by Credibility — 0.0003 (Table 5, col Q Positivity, row Credibility*Treatment)
- est_T1_APositivity_Exp_T4: In Task 1, T1 versus C1 on Positivity of answers, for by Experience — -0.0006 (Table 4, col APositivity, row Experience*Treatment)
- est_T1_APositivity_Cred_T5: In Task 1, T1 versus C1 on Positivity of answers, for by Credibility — 4.54e-5 (Table 5, col APositivity, row Credibility*Treatment)
- est_T1_QComplexity_Exp_T4: In Task 1, T1 versus C1 on Linguistic complexity of questions, for by Experience — -0.001 (Table 4, col Q Complexity, row Experience*Treatment)
- est_T1_QComplexity_Cred_T5: In Task 1, T1 versus C1 on Linguistic complexity of questions, for by Credibility — -0.027* (Table 5, col Q Complexity, row Credibility*Treatment)
- est_T1_AComplexity_Exp_T4: In Task 1, T1 versus C1 on Linguistic complexity of answers, for by Experience — 0.001 (Table 4, col AComplexity, row Experience*Treatment)
- est_T1_AComplexity_Cred_T5: In Task 1, T1 versus C1 on Linguistic complexity of answers, for by Credibility — 0.001 (Table 5, col AComplexity, row Credibility*Treatment)
- est_T1_AVotes_Exp_T4: In Task 1, T1 versus C1 on Net votes received by answers, for by Experience — 0.0023 (Table 4, col AVotes, row Experience*Treatment)
- est_T1_AVotes_Cred_T5: In Task 1, T1 versus C1 on Net votes received by answers, for by Credibility — 0.0006 (Table 5, col AVotes, row Credibility*Treatment)
- est_T1_QFreq_Exp_T6: In Task 1, T1 versus C1 on Weekly question frequency, for by Experience — 0.0001 (Table 6, col Weekly Question Frequency, row Experience*Treatment)
- est_T1_QFreq_Rep_TD1: In Task 1, T1 versus C1 on Weekly question frequency, for by Reputation — -0.0007 (Table D1, col Weekly Question Frequency, row Reputation*Treatment)
- est_T1_AFreq_Exp_T6: In Task 1, T1 versus C1 on Weekly answer frequency, for by Experience — -0.0112** (Table 6, col Weekly Answer Frequency, row Experience*Treatment)
- est_T1_AFreq_Rep_TD1: In Task 1, T1 versus C1 on Weekly answer frequency, for by Reputation — -0.0053*** (Table D1, col Weekly Answer Frequency, row Reputation*Treatment)
- est_T1_AFreq_High_T7: In Task 1, T1 versus C1 on Weekly answer frequency, for High-Quality Answers — -0.0853** (Table 7, col High-Quality Answer Frequency, row Treatment)
- est_T1_AFreq_Low_T7: In Task 1, T1 versus C1 on Weekly answer frequency, for Low-Quality Answers — -0.0946*** (Table 7, col Low-Quality Answer Frequency, row Treatment)
- est_T2_QWords_TD2: In Task 2, T2 versus C2 on Number of words in questions, for Full sample — 29.1955 (Table D2, col Q Words, row Treatment)
- est_T2_AWords_TD2: In Task 2, T2 versus C2 on Number of words in answers, for Full sample — 0.3675*** (Table D2, col A Words, row Treatment)
- est_T2_QPositivity_TD2: In Task 2, T2 versus C2 on Positivity of questions, for Full sample — 0.0339 (Table D2, col Q Positivity, row Treatment)
- est_T2_QComplexity_TD3: In Task 2, T2 versus C2 on Linguistic complexity of questions, for Full sample — -1.2853 (Table D3, col Q Complexity, row Treatment)
- est_T2_AVotes_TD3: In Task 2, T2 versus C2 on Net votes received by answers, for Full sample — 0.8073*** (Table D3, col A Votes, row Treatment)
- est_T2_QFreq_TD4: In Task 2, T2 versus C2 on Weekly question frequency, for Full sample — -0.1066 (Table D4, col Weekly Questions, row Treatment)
- est_T2_AFreq_TD4: In Task 2, T2 versus C2 on Weekly answer frequency, for Full sample — -1.1999*** (Table D4, col Weekly Answers, row Treatment)
- est_T3_Effort_Plat_TE2: In Task 3, T3 versus C3 on Self-reported effort, for Platform Restriction Scenario — 0.53 (Table E2, col Mean, row Platform Restriction Scenario)
- est_T3_Effort_Nat_TE2: In Task 3, T3 versus C3 on Self-reported effort, for Full/Nationwide Restriction Scenario — 0.71 (Table E2, col Mean, row Full/Nationwide Restriction Scenario)
- est_T3_Effort_Int_TE2: In Task 3, T3 versus C3 on Self-reported effort, for Platform vs Nationwide Restriction — None (Table E2, col t-statistic, row Platform Restriction Scenario)
- est_T3_Friend_Plat_TE2: In Task 3, T3 versus C3 on Self-reported friendliness, for Platform Restriction Scenario — 0.35 (Table E2, col Mean, row Platform Restriction Scenario)
- est_T3_Friend_Nat_TE2: In Task 3, T3 versus C3 on Self-reported friendliness, for Full/Nationwide Restriction Scenario — 0.40 (Table E2, col Mean, row Full/Nationwide Restriction Scenario)
- est_T3_Friend_Int_TE2: In Task 3, T3 versus C3 on Self-reported friendliness, for Platform vs Nationwide Restriction — None (Table E2, col t-statistic, row Platform Restriction Scenario)
- est_T3_Depth_Plat_TE2: In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Platform Restriction Scenario — 0.10 (Table E2, col Mean, row Platform Restriction Scenario)
- est_T3_Depth_Nat_TE2: In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Full/Nationwide Restriction Scenario — 0.12 (Table E2, col Mean, row Full/Nationwide Restriction Scenario)
- est_T3_Depth_Int_TE2: In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Platform vs Nationwide Restriction — None (Table E2, col t-statistic, row Platform Restriction Scenario)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_T1_AComplexity_Full_T3 | main | In Task 1, T1 versus C1 on Linguistic complexity of answers, for Full sample | 0.0914** | A4 |
| est_T1_APositivity_Full_T3 | main | In Task 1, T1 versus C1 on Positivity of answers, for Full sample | 0.013** | A4 |
| est_T1_AWords_Full_T3 | main | In Task 1, T1 versus C1 on Number of words in answers, for Full sample | 6.363** | A4 |
| est_T1_QComplexity_Full_T3 | main | In Task 1, T1 versus C1 on Linguistic complexity of questions, for Full sample | 0.082 | A5 |
| est_T1_QPositivity_Full_T3 | main | In Task 1, T1 versus C1 on Positivity of questions, for Full sample | 0.017 | A5 |
| est_T1_QWords_Full_T3 | main | In Task 1, T1 versus C1 on Number of words in questions, for Full sample | 7.159 | A5 |
| est_T1_AVotes_Full_T3 | main | In Task 1, T1 versus C1 on Net votes received by answers, for Full sample | 0.398** | A6 |
| est_T1_QFreq_Full_T8 | main | In Task 1, T1 versus C1 on Weekly question frequency, for Full sample | -0.0144* | A7 |
| est_T1_AFreq_Full_T8 | main | In Task 1, T1 versus C1 on Weekly answer frequency, for Full sample | -1.155*** | A7 |
| est_T1_NewQ_T9 | main | In Task 1, T1 versus C1 on Number of first-time question contributors, for Full sample | -688.68*** | A8 |
| est_T1_NewA_T9 | main | In Task 1, T1 versus C1 on Number of first-time answer contributors, for Full sample | -210.78* | A8 |
| est_T2_AComplexity_TD3 | main | In Task 2, T2 versus C2 on Linguistic complexity of answers, for Full sample | 0.2362** | A9 |
| est_T2_APositivity_TD2 | main | In Task 2, T2 versus C2 on Positivity of answers, for Full sample | 0.0266*** | A9 |
| est_T3_Effort_Full_TE1 | main | In Task 3, T3 versus C3 on Self-reported effort, for Full sample | 0.62 | A9 |
| est_T3_Friend_Full_TE1 | main | In Task 3, T3 versus C3 on Self-reported friendliness, for Full sample | 0.38 | A9 |
| est_T3_Depth_Full_TE1 | main | In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Full sample | 0.11 | A9 |
