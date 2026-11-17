# Split extraction, a trial — Unraveling the Impact: An Empirical Investigation of ChatGPT’s Exclusion from Stack Overflow (9dcb74e22d4e)

Four passes run 2026-11-17 23:43 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 127,295 input and 111,513 output tokens, about $1.59. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Stack Overflow ChatGPT Restriction | Users on Stack Overflow and AskProgramming subreddit post and answer programming questions, exposing behavioral shifts after ChatGPT was restricted on one platform. | Users of Stack Overflow and AskProgramming subreddit | p. 2 ✓ “We collect data from Stack Overflow and the AskProgramming community on Reddit... to empirically demonstrate the implications of Stack Overflow’s decision.” |
| T2 | Italy ChatGPT Restriction | Users on r/Italy and r/France subreddits post and comment, examined around a temporary nationwide ban of ChatGPT in Italy. | Users of r/Italy and r/France subreddits | p. 4 ✓ “We compare r/Italy (treatment group) activity with that on r/France (control group), two national subreddits.” |
| T3 | Scenario-based Experiment | Participants imagined answering a question on a Q&A forum under conditions where generative AI use is allowed versus restricted. | 440 participants on Prolific | p. 4 ✓ “we conduct a scenario-based experiment with 440 participants to provide direct evidence that contributors genuinely increase their effort” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_after | Stack Overflow (AI restricted) | ChatGPT use was restricted/banned on the platform. | Stack Overflow users |  |  | p. 2 ✓ “Stack Overflow... announced the restriction on the use of ChatGPT on its platform on December 5, 2022.” |
| T1 | T1 |  |  | AskProgramming (AI allowed) | No restriction on ChatGPT use. | AskProgramming subreddit users |  |  | p. 2 ✓ “AskProgramming community on Reddit, a comparable platform that has not implemented such a restriction” |
| C2 | T2 | yes | no_ai_after | r/Italy (AI restricted) | Nationwide restriction on ChatGPT in Italy. | r/Italy users |  |  | p. 20 ✓ “Italy implemented a nationwide restriction on ChatGPT... Italian users were officially restricted from accessing ChatGPT” |
| T2 | T2 |  |  | r/France (AI allowed) | No restriction on ChatGPT use. | r/France users |  |  | p. 21 ✓ “while no such restriction existed in other comparable European contexts such as France.” |
| C3 | T3 | yes | no_ai_after | AI restricted scenario | Forum prohibits the use of generative AI. | Prolific participants in restricted scenario | 440 | p. 4 ✓ “we conduct a scenario-based experiment with 440 participants” | p. 22 ✓ “Participants exposed to conditions in which AI-generated content was restricted reported greater effort expenditure” |
| T3 | T3 |  |  | AI allowed scenario | Forum allows the use of generative AI. | Prolific participants in allowed scenario | 440 | p. 4 ✓ “we conduct a scenario-based experiment with 440 participants” | p. 34 ✓ “Consider the same forum in both situations: 1) when the use of generative AI is allowed and 2) when it is not.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1_QWords | Number of words in questions | words | neutral | performance | other | other | output | calculated by counting words after excluding code | p. 9 ✓ “We define Q Words_ikt and A Words_ikt to measure the number of words in the questions and answers” |
| O1_AWords | Number of words in answers | words | neutral | performance | other | other | output | calculated by counting words after excluding code | p. 9 ✓ “We define Q Words_ikt and A Words_ikt to measure the number of words in the questions and answers” |
| O1_QPositivity | Positivity of questions | score (0 to 1) | up | performance | other | productivity_quality | output | TextBlob polarity score rescaled to [0,1] | p. 10 ✓ “Variables Q Positivity_ikt and A Positivity_ikt measure the polarity of questions or answers” |
| O1_APositivity | Positivity of answers | score (0 to 1) | up | performance | other | productivity_quality | output | TextBlob polarity score rescaled to [0,1] | p. 10 ✓ “Variables Q Positivity_ikt and A Positivity_ikt measure the polarity of questions or answers” |
| O1_QComplexity | Linguistic complexity of questions | Flesch-Kincaid score (0 to 100) | up | performance | other | productivity_quality | output | Flesch-Kincaid score calculated on text | p. 10 ✓ “We define Q Complexity_ikt and A Complexity_ikt for questions and answers, respectively” |
| O1_AComplexity | Linguistic complexity of answers | Flesch-Kincaid score (0 to 100) | up | performance | other | productivity_quality | output | Flesch-Kincaid score calculated on text | p. 10 ✓ “We define Q Complexity_ikt and A Complexity_ikt for questions and answers, respectively” |
| O1_AVotes | Net votes received by answers | votes | up | performance | rating | productivity_quality | output | difference between upvotes and downvotes received | p. 10 ✓ “We use this voting score to define A Votes_ikt, a measure that reflects the subjective quality of answers” |
| O1_QFreq | Weekly question frequency | questions per week | up | performance | output_count | productivity_time | worker | number of questions created by user in a week | p. 16 ✓ “Y_it is weekly question or answer frequency calculated by counting the number of questions or answers created” |
| O1_AFreq | Weekly answer frequency | answers per week | up | performance | output_count | productivity_time | worker | number of answers created by user in a week | p. 16 ✓ “Y_it is weekly question or answer frequency calculated by counting the number of questions or answers created” |
| O1_NewQ | Number of first-time question contributors | users | up | behaviour |  | adoption_usage | worker | number of users posting a question for the first time | p. 19 ✓ “examine whether the restriction of ChatGPT impacted activity by first-time participants” |
| O1_NewA | Number of first-time answer contributors | users | up | behaviour |  | adoption_usage | worker | number of users posting an answer for the first time | p. 19 ✓ “examine whether the restriction of ChatGPT impacted activity by first-time participants” |
| O3_Effort | Self-reported effort | 5-point scale (-2 to 2) | up | subjective |  | other | worker | self-reported on a 5-point Likert scale | p. 35 ✓ “indicate how it would affect the effort they invest, the level of friendliness of their response, and the depth of knowledge” |
| O3_Friendliness | Self-reported friendliness | 5-point scale (-2 to 2) | up | subjective |  | other | worker | self-reported on a 5-point Likert scale | p. 35 ✓ “indicate how it would affect the effort they invest, the level of friendliness of their response, and the depth of knowledge” |
| O3_Depth | Self-reported depth of knowledge | 5-point scale (-2 to 2) | up | subjective |  | other | worker | self-reported on a 5-point Likert scale | p. 35 ✓ “indicate how it would affect the effort they invest, the level of friendliness of their response, and the depth of knowledge” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_QWords_Full | T1 | T1 vs C | O1_QWords | Full sample |  | ai_vs_no_ai |  | Table 3 | In Task 1, T1 versus C1 on Number of words in questions, for Full sample | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| Est_T1_QWords_Exp | T1 | T1 vs C | O1_QWords | by Experience |  | interaction |  | Table 4 | In Task 1, T1 versus C1 on Number of words in questions, for by Experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| Est_T1_QWords_Cred | T1 | T1 vs C | O1_QWords | by Credibility |  | interaction |  | Table 5 | In Task 1, T1 versus C1 on Number of words in questions, for by Credibility | p. 16 ✓ “This result demonstrates that, for Stack Overflow users with higher credibility, there was a decrease in the number of words in the questions” |
| Est_T1_AWords_Full | T1 | T1 vs C | O1_AWords | Full sample |  | ai_vs_no_ai |  | Table 3 | In Task 1, T1 versus C1 on Number of words in answers, for Full sample | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| Est_T1_AWords_Exp | T1 | T1 vs C | O1_AWords | by Experience |  | interaction |  | Table 4 | In Task 1, T1 versus C1 on Number of words in answers, for by Experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| Est_T1_AWords_Cred | T1 | T1 vs C | O1_AWords | by Credibility |  | interaction |  | Table 5 | In Task 1, T1 versus C1 on Number of words in answers, for by Credibility | p. 16 ✓ “This result demonstrates that, for Stack Overflow users with higher credibility, there was a decrease in the number of words in the questions” |
| Est_T1_QPositivity_Full | T1 | T1 vs C | O1_QPositivity | Full sample |  | ai_vs_no_ai |  | Table 3 | In Task 1, T1 versus C1 on Positivity of questions, for Full sample | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| Est_T1_QPositivity_Exp | T1 | T1 vs C | O1_QPositivity | by Experience |  | interaction |  | Table 4 | In Task 1, T1 versus C1 on Positivity of questions, for by Experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| Est_T1_QPositivity_Cred | T1 | T1 vs C | O1_QPositivity | by Credibility |  | interaction |  | Table 5 | In Task 1, T1 versus C1 on Positivity of questions, for by Credibility | p. 16 ✓ “This result demonstrates that, for Stack Overflow users with higher credibility, there was a decrease in the number of words in the questions” |
| Est_T1_APositivity_Full | T1 | T1 vs C | O1_APositivity | Full sample |  | ai_vs_no_ai |  | Table 3 | In Task 1, T1 versus C1 on Positivity of answers, for Full sample | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| Est_T1_APositivity_Exp | T1 | T1 vs C | O1_APositivity | by Experience |  | interaction |  | Table 4 | In Task 1, T1 versus C1 on Positivity of answers, for by Experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| Est_T1_APositivity_Cred | T1 | T1 vs C | O1_APositivity | by Credibility |  | interaction |  | Table 5 | In Task 1, T1 versus C1 on Positivity of answers, for by Credibility | p. 16 ✓ “This result demonstrates that, for Stack Overflow users with higher credibility, there was a decrease in the number of words in the questions” |
| Est_T1_QComplexity_Full | T1 | T1 vs C | O1_QComplexity | Full sample |  | ai_vs_no_ai |  | Table 3 | In Task 1, T1 versus C1 on Linguistic complexity of questions, for Full sample | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| Est_T1_QComplexity_Exp | T1 | T1 vs C | O1_QComplexity | by Experience |  | interaction |  | Table 4 | In Task 1, T1 versus C1 on Linguistic complexity of questions, for by Experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| Est_T1_QComplexity_Cred | T1 | T1 vs C | O1_QComplexity | by Credibility |  | interaction |  | Table 5 | In Task 1, T1 versus C1 on Linguistic complexity of questions, for by Credibility | p. 16 ✓ “This result demonstrates that, for Stack Overflow users with higher credibility, there was a decrease in the number of words in the questions” |
| Est_T1_AComplexity_Full | T1 | T1 vs C | O1_AComplexity | Full sample |  | ai_vs_no_ai |  | Table 3 | In Task 1, T1 versus C1 on Linguistic complexity of answers, for Full sample | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| Est_T1_AComplexity_Exp | T1 | T1 vs C | O1_AComplexity | by Experience |  | interaction |  | Table 4 | In Task 1, T1 versus C1 on Linguistic complexity of answers, for by Experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| Est_T1_AComplexity_Cred | T1 | T1 vs C | O1_AComplexity | by Credibility |  | interaction |  | Table 5 | In Task 1, T1 versus C1 on Linguistic complexity of answers, for by Credibility | p. 16 ✓ “This result demonstrates that, for Stack Overflow users with higher credibility, there was a decrease in the number of words in the questions” |
| Est_T1_AVotes_Full | T1 | T1 vs C | O1_AVotes | Full sample |  | ai_vs_no_ai |  | Table 3, Table D5 | In Task 1, T1 versus C1 on Net votes received by answers, for Full sample | p. 23 ✓ “We re-estimate our main model for answer votes with and without this additional control. The results are reported in Table D5” |
| Est_T1_AVotes_Exp | T1 | T1 vs C | O1_AVotes | by Experience |  | interaction |  | Table 4 | In Task 1, T1 versus C1 on Net votes received by answers, for by Experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| Est_T1_AVotes_Cred | T1 | T1 vs C | O1_AVotes | by Credibility |  | interaction |  | Table 5 | In Task 1, T1 versus C1 on Net votes received by answers, for by Credibility | p. 16 ✓ “This result demonstrates that, for Stack Overflow users with higher credibility, there was a decrease in the number of words in the questions” |
| Est_T1_QFreq_Full | T1 | T1 vs C | O1_QFreq | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task 1, T1 versus C1 on Weekly question frequency, for Full sample | p. 18 ✓ “The results, reported in Table 8, show that the coefficient on the number of words is positive” |
| Est_T1_QFreq_Exp | T1 | T1 vs C | O1_QFreq | by Experience |  | interaction |  | Table 6 | In Task 1, T1 versus C1 on Weekly question frequency, for by Experience | p. 16 ✓ “The results of Equation 4 corresponding to the user experience are in Table 6.” |
| Est_T1_QFreq_Rep | T1 | T1 vs C | O1_QFreq | by Reputation |  | interaction |  | Table D1 | In Task 1, T1 versus C1 on Weekly question frequency, for by Reputation | p. 17 ✓ “Similar results are observed when we consider the reputation of the users. The corresponding results are in Table D1 of the appendix.” |
| Est_T1_AFreq_Full | T1 | T1 vs C | O1_AFreq | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task 1, T1 versus C1 on Weekly answer frequency, for Full sample | p. 18 ✓ “The results, reported in Table 8, show that the coefficient on the number of words is positive” |
| Est_T1_AFreq_Exp | T1 | T1 vs C | O1_AFreq | by Experience |  | interaction |  | Table 6 | In Task 1, T1 versus C1 on Weekly answer frequency, for by Experience | p. 16 ✓ “The results of Equation 4 corresponding to the user experience are in Table 6.” |
| Est_T1_AFreq_Rep | T1 | T1 vs C | O1_AFreq | by Reputation |  | interaction |  | Table D1 | In Task 1, T1 versus C1 on Weekly answer frequency, for by Reputation | p. 17 ✓ “Similar results are observed when we consider the reputation of the users. The corresponding results are in Table D1 of the appendix.” |
| Est_T1_AFreq_High | T1 | T1 vs C | O1_AFreq | High-Quality Answers |  | ai_vs_no_ai |  | Table 7 | In Task 1, T1 versus C1 on Weekly answer frequency, for High-Quality Answers | p. 17 ✓ “The results in Table 7 show that the decline in answer frequency following the ChatGPT restriction is statistically similar across both high-quality and low-quality answers.” |
| Est_T1_AFreq_Low | T1 | T1 vs C | O1_AFreq | Low-Quality Answers |  | ai_vs_no_ai |  | Table 7 | In Task 1, T1 versus C1 on Weekly answer frequency, for Low-Quality Answers | p. 17 ✓ “The results in Table 7 show that the decline in answer frequency following the ChatGPT restriction is statistically similar across both high-quality and low-quality answers.” |
| Est_T1_NewQ | T1 | T1 vs C | O1_NewQ | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task 1, T1 versus C1 on Number of first-time question contributors, for Full sample | p. 19 ✓ “The results of this analysis are in Table 9.” |
| Est_T1_NewA | T1 | T1 vs C | O1_NewA | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task 1, T1 versus C1 on Number of first-time answer contributors, for Full sample | p. 19 ✓ “The results of this analysis are in Table 9.” |
| Est_T2_QWords | T2 | T2 vs C2 | O1_QWords | Full sample |  | ai_vs_no_ai |  | Table D2 | In Task 2, T2 versus C2 on Number of words in questions, for Full sample | p. 21 ✓ “The results of the robustness analysis using ChatGPT restriction in Italy are reported in the appendix Tables D2, D3, and D4.” |
| Est_T2_AWords | T2 | T2 vs C2 | O1_AWords | Full sample |  | ai_vs_no_ai |  | Table D2 | In Task 2, T2 versus C2 on Number of words in answers, for Full sample | p. 21 ✓ “The results of the robustness analysis using ChatGPT restriction in Italy are reported in the appendix Tables D2, D3, and D4.” |
| Est_T2_QPositivity | T2 | T2 vs C2 | O1_QPositivity | Full sample |  | ai_vs_no_ai |  | Table D2 | In Task 2, T2 versus C2 on Positivity of questions, for Full sample | p. 21 ✓ “The results of the robustness analysis using ChatGPT restriction in Italy are reported in the appendix Tables D2, D3, and D4.” |
| Est_T2_APositivity | T2 | T2 vs C2 | O1_APositivity | Full sample |  | ai_vs_no_ai |  | Table D2 | In Task 2, T2 versus C2 on Positivity of answers, for Full sample | p. 21 ✓ “The results of the robustness analysis using ChatGPT restriction in Italy are reported in the appendix Tables D2, D3, and D4.” |
| Est_T2_QComplexity | T2 | T2 vs C2 | O1_QComplexity | Full sample |  | ai_vs_no_ai |  | Table D3 | In Task 2, T2 versus C2 on Linguistic complexity of questions, for Full sample | p. 21 ✓ “The results of the robustness analysis using ChatGPT restriction in Italy are reported in the appendix Tables D2, D3, and D4.” |
| Est_T2_AComplexity | T2 | T2 vs C2 | O1_AComplexity | Full sample |  | ai_vs_no_ai |  | Table D3 | In Task 2, T2 versus C2 on Linguistic complexity of answers, for Full sample | p. 21 ✓ “The results of the robustness analysis using ChatGPT restriction in Italy are reported in the appendix Tables D2, D3, and D4.” |
| Est_T2_AVotes | T2 | T2 vs C2 | O1_AVotes | Full sample |  | ai_vs_no_ai |  | Table D3 | In Task 2, T2 versus C2 on Net votes received by answers, for Full sample | p. 21 ✓ “The results of the robustness analysis using ChatGPT restriction in Italy are reported in the appendix Tables D2, D3, and D4.” |
| Est_T2_QFreq | T2 | T2 vs C2 | O1_QFreq | Full sample |  | ai_vs_no_ai |  | Table D4 | In Task 2, T2 versus C2 on Weekly question frequency, for Full sample | p. 21 ✓ “The results of the robustness analysis using ChatGPT restriction in Italy are reported in the appendix Tables D2, D3, and D4.” |
| Est_T2_AFreq | T2 | T2 vs C2 | O1_AFreq | Full sample |  | ai_vs_no_ai |  | Table D4 | In Task 2, T2 versus C2 on Weekly answer frequency, for Full sample | p. 21 ✓ “The results of the robustness analysis using ChatGPT restriction in Italy are reported in the appendix Tables D2, D3, and D4.” |
| Est_T3_Effort_Full | T3 | T3 vs C3 | O3_Effort | Full sample |  | ai_vs_no_ai |  | Table E1 | In Task 3, T3 versus C3 on Self-reported effort, for Full sample | p. 35 ✓ “The results, presented in Table E1, show that across both scenarios, participants reported they would invest more effort” |
| Est_T3_Effort_Plat | T3 | T3 vs C3 | O3_Effort | Platform Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Task 3, T3 versus C3 on Self-reported effort, for Platform Restriction Scenario | p. 35 ✓ “We further tested whether the two scenarios, which mirror the two natural experiments, produce similar results ... The results are presented in Table E2” |
| Est_T3_Effort_Nat | T3 | T3 vs C3 | O3_Effort | Full/Nationwide Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Task 3, T3 versus C3 on Self-reported effort, for Full/Nationwide Restriction Scenario | p. 35 ✓ “We further tested whether the two scenarios, which mirror the two natural experiments, produce similar results ... The results are presented in Table E2” |
| Est_T3_Effort_Int | T3 | T3 vs C3 | O3_Effort | Platform vs Nationwide Restriction |  | interaction |  | Table E2 | In Task 3, T3 versus C3 on Self-reported effort, for Platform vs Nationwide Restriction | p. 35 ✓ “We further tested whether the two scenarios, which mirror the two natural experiments, produce similar results ... The results are presented in Table E2” |
| Est_T3_Friend_Full | T3 | T3 vs C3 | O3_Friendliness | Full sample |  | ai_vs_no_ai |  | Table E1 | In Task 3, T3 versus C3 on Self-reported friendliness, for Full sample | p. 35 ✓ “The results, presented in Table E1, show that across both scenarios, participants reported they would invest more effort” |
| Est_T3_Friend_Plat | T3 | T3 vs C3 | O3_Friendliness | Platform Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Task 3, T3 versus C3 on Self-reported friendliness, for Platform Restriction Scenario | p. 35 ✓ “We further tested whether the two scenarios, which mirror the two natural experiments, produce similar results ... The results are presented in Table E2” |
| Est_T3_Friend_Nat | T3 | T3 vs C3 | O3_Friendliness | Full/Nationwide Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Task 3, T3 versus C3 on Self-reported friendliness, for Full/Nationwide Restriction Scenario | p. 35 ✓ “We further tested whether the two scenarios, which mirror the two natural experiments, produce similar results ... The results are presented in Table E2” |
| Est_T3_Friend_Int | T3 | T3 vs C3 | O3_Friendliness | Platform vs Nationwide Restriction |  | interaction |  | Table E2 | In Task 3, T3 versus C3 on Self-reported friendliness, for Platform vs Nationwide Restriction | p. 35 ✓ “We further tested whether the two scenarios, which mirror the two natural experiments, produce similar results ... The results are presented in Table E2” |
| Est_T3_Depth_Full | T3 | T3 vs C3 | O3_Depth | Full sample |  | ai_vs_no_ai |  | Table E1 | In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Full sample | p. 35 ✓ “The results, presented in Table E1, show that across both scenarios, participants reported they would invest more effort” |
| Est_T3_Depth_Plat | T3 | T3 vs C3 | O3_Depth | Platform Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Platform Restriction Scenario | p. 35 ✓ “We further tested whether the two scenarios, which mirror the two natural experiments, produce similar results ... The results are presented in Table E2” |
| Est_T3_Depth_Nat | T3 | T3 vs C3 | O3_Depth | Full/Nationwide Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Full/Nationwide Restriction Scenario | p. 35 ✓ “We further tested whether the two scenarios, which mirror the two natural experiments, produce similar results ... The results are presented in Table E2” |
| Est_T3_Depth_Int | T3 | T3 vs C3 | O3_Depth | Platform vs Nationwide Restriction |  | interaction |  | Table E2 | In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Platform vs Nationwide Restriction | p. 35 ✓ “We further tested whether the two scenarios, which mirror the two natural experiments, produce similar results ... The results are presented in Table E2” |

## b. The exhibits as printed

### Table 1 (p. 10) — Table 1: Descriptive Statistics

Cells found on the page: 35/35 (table_cells).

| Variable | Obs | Mean | Std. dev. | Min | Max |
|---|---|---|---|---|---|
| Q Words | 691,394 | 212.194 | 252.930 | 0 | 8354 |
| A Words | 541,897 | 121.276 | 151.573 | 1 | 6500 |
| Q Positivity | 691,394 | 0.079 | 0.058 | 0 | 0.842 |
| A Positivity | 541,897 | 0.079 | 0.075 | 0 | 1 |
| Q Complexity | 691,394 | 3.069 | 3.036 | 0 | 100 |
| A Complexity | 541,897 | 2.53 | 2.31 | 0 | 100 |
| A Votes | 541,897 | 0.727 | 1.620 | -11 | 224 |

### Table 2 (p. 13) — Table 2: Test for Parallel Trends Assumption

Cells found on the page: 60/60 (table_cells).

|  | Q Words | A Words | Q Positivity | A Positivity | Q Complexity | AComplexity | AVotes |
|---|---|---|---|---|---|---|---|
| Pre16 | 16.14 (20.1) | -2.009 (10.91) | 0.03 (0.027) | 0.019 (0.037) | -25.17 (23.17) | -0.745 (4.299) | 0.252 (0.676) |
| Pre15 | 48.36 (42.75) | -19.8 (21.09) | -0.04 (0.06) | -0.003 (0.05) | 28.43 (30.91) | -7.221 (8.259) | 0.956 (0.756) |
| Pre14 | -9.422 (19.05) | -4.906 (16.18) | 0.05 (0.053) | 0.04 (0.047) | -31.21 (25.84) | -1.403 (6.321) | 0.478 (0.704) |
| Pre13 | 42.32 (56.14) | -26.02 (17.18) | -0.09 (0.067) | 0.058 (0.041) | -8.406 (27.35) | -9.841 (6.736) | 0.205 (0.872) |
| Pre12 | -51.09 (75.43) | -9.959 (14.07) | 0.07 (0.067) | 0.007 (0.049) | -61.94 (44.72) | -3.11 (5.569) | 0.866 (0.835) |
| Pre11 | -7.454 (25.48) | 13.35 (19.67) | 0.006 (0.047) | 0.012 (0.043) | -61.27 (35.34) | -11.9 (7.673) | -0.288 (1.135) |
| Pre10 | -6.497 (22.24) | -5.011 (13.79) | -0.084 (0.052) | -0.014 (0.051) | -3.787 (26.98) | -1.43 (5.337) | 0.814 (0.81) |
| Pre9 | 32.09 (57.6) | -16.3 (15.99) | 0.057 (0.076) | 0.038 (0.042) | 3.171 (35.14) | -6.37 (6.201) | 0.726 (0.967) |
| Pre8 | -75.83 (70.05) | 23.98 (14.63) | -0.104 (0.065) | 0.048 (0.058) | -51.29 (36.90) | 8.647 (5.748) | 0.768 (1.068) |
| Pre7 | -20.23 (25.39) | -12.67 (14.52) | 0.026 (0.041) | -0.015 (0.054) | -12.10 (28.97) | -4.966 (5.687) | 0.615 (0.809) |
| Pre6 | 54.76 (33.79) | -6.771 (15.65) | 0.03 (0.044) | 0.049 (0.052) | -9.21 (29.46) | -2.314 (6.139) | 0.443 (0.981) |
| Pre5 | 7.216 (12.56) | -9.739 (14.17) | -0.092 (0.088) | 0.053 (0.044) | -36.76 (23.89) | -3.724 (5.586) | -0.147 (1.147) |
| Pre4 | -11.46 (35.9) | -12.02 (16.63) | -0.037 (0.06) | 0.023 (0.054) | -32.95 (22.26) | -4.71 (6.489) | 1.089 (0.899) |
| Pre3 | 20.17 (16.06) | 14.18 (13.5) | -0.023 (0.019) | 0.023 (0.043) | -43.21 (26.45) | 4.298 (5.312) | 0.474 (0.789) |
| Pre2 | -51.31 (55.09) | 4.815 (14.85) | -0.02 (0.045) | 0.027 (0.046) | -43.19 (33.59) | 2.269 (5.897) | 0.952 (0.738) |
| Pre1 | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline | Baseline |
| Fixed-Effects: |  |  |  |  |  |  |  |
| Individual | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Day | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 691,394 | 541,897 | 691,394 | 541,897 | 691,394 | 541,897 | 541,897 |
| R2 | 0.67 | 0.37 | 0.62 | 0.3 | 0.68325 | 0.37 | 0.4 |

*Notes:* * p <0.10, **p <0.05, ***p <0.01. Robust and clustered standard errors in parentheses.

### Table 3 (p. 14) — Table 3: Impact of ChatGPT Restriction on Linguistic Characteristics and Quality

Cells found on the page: 29/29 (table_cells).

|  | Q Words | A Words | Q Positivity | A Positivity | Q Complexity | A Complexity | A Votes |
|---|---|---|---|---|---|---|---|
| Treatment | 7.159 | 6.363** | 0.017 | 0.013** | 0.082 | 0.0914** | 0.398** |
| Treatment (SE) | (11.32) | (2.707) | (0.019) | (0.006) | (0.136) | (0.042) | (0.177) |
| Fixed-Effects: |  |  |  |  |  |  |  |
| Individual | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Day | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 691,394 | 541,897 | 691,394 | 541,897 | 691,394 | 541,897 | 541,897 |
| R2 | 0.66557 | 0.37010 | 0.6139 | 0.2993 | 0.6833 | 0.3698 | 0.3971 |

*Notes:* * p <0.10, **p <0.05, ***p <0.01. Robust and clustered standard errors in parentheses.

### Table 4 (p. 16) — Table 4: Impact of User Experience on Linguistic Characteristics and Quality (Triple DID)

Cells found on the page: 43/43 (table_cells).

|  | Q Words | A Words | Q Positivity | APositivity | Q Complexity | AComplexity | AVotes |
|---|---|---|---|---|---|---|---|
| Treatment | -7.262 | 6.408** | 0.0882 | 0.0138** | -0.098 | 0.094** | 0.3909** |
| Treatment (SE) | (51.57) | (3.014) | (0.0915) | (0.0056) | (0.621) | (0.046) | (0.1832) |
| Experience*Treatment | -0.0649 | 0.1272 | -0.0003 | -0.0006 | -0.001 | 0.001 | 0.0023 |
| Experience*Treatment (SE) | (0.7048) | (0.4468) | (0.0004) | (0.0004) | (0.009) | (0.007) | (0.0044) |
| Fixed-Effects: |  |  |  |  |  |  |  |
| Individual | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Day | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 665,151 | 519,908 | 665,151 | 519,908 | 665,151 | 519,908 | 519,908 |
| R2 | 0.66718 | 0.37174 | 0.6151 | 0.3002 | 0.68471 | 0.37147 | 0.38280 |

*Notes:* *p <0.10, **p <0.05, ***p <0.01. Robust and clustered standard errors in parentheses.

### Table 5 (p. 17) — Table 5: Impact of User Credibility on Linguistic Characteristics and Quality (Triple DID)

Cells found on the page: 43/43 (table_cells).

|  | Q Words | A Words | Q Positivity | APositivity | Q Complexity | AComplexity | AVotes |
|---|---|---|---|---|---|---|---|
| Treatment | -4.533 | 6.449** | 0.0873 | 0.0117** | -0.070 | 0.093** | 0.3936** |
| Treatment (SE) | (51.58) | (2.798) | (0.0915) | (0.0055) | (0.621) | (0.043) | (0.1828) |
| Credibility*Treatment | -2.469** | 0.0537 | 0.0003 | 4.54e-5 | -0.027* | 0.001 | 0.0006 |
| Credibility*Treatment (SE) | (1.240) | (0.0513) | (0.0008) | (3.72e-5) | (0.015) | (0.001) | (0.0007) |
| Fixed-Effects: |  |  |  |  |  |  |  |
| Individual | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Day | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Observations | 665,151 | 519,908 | 665,151 | 519,908 | 665,151 | 519,908 | 519,908 |
| R2 | 0.6672 | 0.3717 | 0.6151 | 0.3002 | 0.6847 | 0.3715 | 0.3828 |

*Notes:* *p <0.10, **p <0.05, ***p <0.01. Robust and clustered standard errors in parentheses.

### Table 6 (p. 17) — Table 6: Impact of User Experience on Weekly Frequency

Cells found on the page: 13/13 (table_cells).

|  | Weekly Question Frequency | Weekly Answer Frequency |
|---|---|---|
| Treatment | -0.008*** | -0.0741* |
| Treatment (SE) | (0.0025) | (0.0436) |
| Experience*Treatment | 0.0001 | -0.0112** |
| Experience*Treatment (SE) | (0.0004) | (0.0055) |
| Fixed-Effects: |  |  |
| Individual | Yes | Yes |
| Week | Yes | Yes |
| Observations | 15,298,473 | 11,957,631 |
| R2 | 0.2608 | 0.7167 |

*Notes:* * p < 0.10, ** p < 0.05, *** p < 0.01. Robust and clustered standard errors in parentheses.

### Table 7 (p. 18) — Table 7: Impact of Treatment on Weekly Answer Frequency by Perceived Quality

Cells found on the page: 9/9 (table_cells).

|  | High-Quality Answer Frequency | Low-Quality Answer Frequency |
|---|---|---|
| Treatment | -0.0853** | -0.0946*** |
| Treatment (SE) | (0.0393) | (0.0184) |
| Fixed-Effects: |  |  |
| Individual | Yes | Yes |
| Week | Yes | Yes |
| Observations | 1,955,437 | 1,601,237 |
| R2 | 0.7118 | 0.6576 |

*Notes:* * p < 0.10, ** p < 0.05, *** p < 0.01. Robust and clustered standard errors in parentheses.

### Table 8 (p. 18) — Table 8: Effect of Length on Weekly Frequency

Cells found on the page: 9/9 (table_cells).

|  | Weekly Question Frequency | Weekly Answer Frequency |
|---|---|---|
| Treatment | -0.0144* (0.0080) | -1.155*** (0.4056) |
| Avg Number of Words | 0.0025*** (4.11e-5) | 0.0133*** (0.0008) |
| Fixed Effects |  |  |
| Individual | Yes | Yes |
| Week | Yes | Yes |
| Observations | 15,902,062 | 12,463,631 |
| R2 | 0.4434 | 0.7697 |

*Notes:* * p < 0.10, ** p < 0.05, *** p < 0.01. Robust and clustered standard errors in parentheses.

### Table 9 (p. 19) — Table 9: Impact of ChatGPT Restriction on New Contributors

Cells found on the page: 12/12 (table_cells).

|  | Questions | Answers |
|---|---|---|
|  | ARMAX(2,3) | ARMAX(4,3) |
| Treatment Dummy | -688.68*** | -210.78* |
| Treatment Dummy (SE) | (131.51) | (26.05) |
| Constant | 2909.78*** | 934.64** |
| Constant (SE) | (107.62) | (20.14) |
| Observations | 400,934 | 130,386 |

*Notes:* * p < 0.10, ** p < 0.05, *** p < 0.01.

### Table D1 (p. 33) — Table D1: Impact of User Credibility on Weekly Frequency

Cells found on the page: 13/13 (table_cells).

|  | Weekly Question Frequency | Weekly Answer Frequency |
|---|---|---|
| Treatment | -0.0072** | -0.0822** |
| Treatment (SE) | (0.0029) | (0.0406) |
| Reputation*Treatment | -0.0007 | -0.0053*** |
| Reputation*Treatment (SE) | (0.0017) | (0.0010) |
| Fixed-Effects: |  |  |
| Individual | Yes | Yes |
| Week | Yes | Yes |
| Observations | 15,298,473 | 11,957,631 |
| R2 | 0.2608 | 0.7172 |

*Notes:* * p < 0.10, ** p < 0.05, *** p < 0.01. Robust and clustered standard errors in parentheses.

### Table D2 (p. 33) — Table D2: Robustness Results: Impact on Linguistic Characteristics 1

Cells found on the page: 17/17 (table_cells).

|  | Q Words | A Words | Q Positivity | A Positivity |
|---|---|---|---|---|
| Treatment | 29.1955 | 0.3675*** | 0.0339 | 0.0266*** |
| Treatment (SE) | (44.4681) | (0.1191) | (0.0931) | (0.0067) |
| Fixed-Effects: |  |  |  |  |
| Individual | Yes | Yes | Yes | Yes |
| Day | Yes | Yes | Yes | Yes |
| Observations | 2,068 | 877,220 | 2,068 | 877,220 |
| R 2 | 0.6418 | 0.0618 | 0.4667 | 0.0912 |

*Notes:* * p < 0.10 , ** p < 0.05 , *** p < 0.01 . Robust and clustered standard errors in parentheses.

### Table D3 (p. 33) — Table D3: Robustness Results: Impact on Linguistic Characteristics 2

Cells found on the page: 13/13 (table_cells).

|  | Q Complexity | A Complexity | A Votes |
|---|---|---|---|
| Treatment | -1.2853 | 0.2362** | 0.8073*** |
| Treatment (SE) | (0.7826) | (0.1146) | (0.2299) |
| Fixed-Effects: |  |  |  |
| Individual | Yes | Yes | Yes |
| Day | Yes | Yes | Yes |
| Observations | 2,068 | 877,220 | 877,220 |
| R 2 | 0.5463 | 0.0534 | 0.0756 |

*Notes:* * p < 0.10 , ** p < 0.05 , *** p < 0.01 . Robust and clustered standard errors in parentheses.

### Table D4 (p. 34) — Table D4: Robustness Results - Impact on Weekly Frequency

Cells found on the page: 9/9 (table_cells).

|  | Weekly Questions | Weekly Answers |
|---|---|---|
| Treatment | -0.1066 | -1.1999*** |
| Treatment (SE) | (0.1057) | (0.1811) |
| Fixed-Effects: |  |  |
| Individual | Yes | Yes |
| Week | Yes | Yes |
| Observations | 4,255 | 143,463 |
| R2 | 0.7081 | 0.6636 |

*Notes:* * p < 0.10, ** p < 0.05, *** p < 0.01. Robust and clustered standard errors in parentheses.

### Table D5 (p. 34) — Table D5: Effect of Code Presence on Complexity and Votes

Cells found on the page: 8/8 (table_cells).

|  | A Votes | A Votes (Control) |
|---|---|---|
| Treatment | 0.398** (0.177) | 0.398** (0.177) |
| Code Presence | 0.019*** (0.005) |  |
| Fixed-Effects: |  |  |
| Individual | Yes | Yes |
| Day | Yes | Yes |
| Observations | 541,897 | 541,897 |
| R 2 | 0.4 | 0.4 |

*Notes:* * p < 0.10 , ** p < 0.05 , *** p < 0.01 . Robust and clustered standard errors in parentheses.

### Table E1 (p. 35) — Table E1: Scenario Experiment Results: Participant Responses to Generative AI Forum Restrictions

Cells found on the page: 12/12 (table_cells).

| Variable | Mean | Std | t-statistic | p-value |
|---|---|---|---|---|
| A Words | 0.62 | 0.801 | 16.249 | <0.001 |
| A Positivity | 0.38 | 0.748 | 10.585 | <0.001 |
| A Complexity | 0.11 | 0.870 | 2.577 | 0.005 |

### Table E2 (p. 36) — Table E2: Comparison of Experiment Results Across Restriction Scenarios

Cells found on the page: 18/18 (table_cells).

| Variable | Scenario | Mean | Std | t-statistic | p-value | Effect |
|---|---|---|---|---|---|---|
| A Words | Platform Restriction Scenario | 0.53 | 0.724 | 2.333 | 0.020 | magnitude |
|  | Full/Nationwide Restriction Scenario | 0.71 | 0.864 |  |  |  |
| A Positivity | Platform Restriction Scenario | 0.35 | 0.655 | 0.765 | 0.222 | none |
|  | Full/Nationwide Restriction Scenario | 0.40 | 0.830 |  |  |  |
| A Complexity | Platform Restriction Scenario | 0.10 | 0.737 | 0.274 | 0.392 | none |
|  | Full/Nationwide Restriction Scenario | 0.12 | 0.986 |  |  |  |

### Figure A1 (p. 30) — Figure A1: Screenshots of Stack Overflow (Left) and AskProgramming (Right)



### Figure A2 (p. 30) — Figure A2: AskProgramming Submission Rules



### Figure B3 (p. 31) — Figure B3: Parallel Trends Across Outcome Variables



### Figure C4 (p. 32) — Figure C4: Model-Free Evidence for Treated and Control Groups Across Different Measures



### Numbers stated in the text

- p. 8 ✓ “In June 2023, the platform had 24 million questions by 21 million users and 5.5 million daily visits.” — Stack Overflow platform usage statistics.
- p. 9 ✓ “In June 2023, the subreddit had reached 100,000 members.” — AskProgramming subreddit membership size.
- p. 20 ✓ “We chose 1,000 answers that were previously scored by automated text analysis on Linguistic Complexity.” — Sample size of answers chosen for human validation.
- p. 20 ✓ “Out of those answers, 500 were the lowest scored in complexity and another 500 were the highest scored in” — Breakdown of answers into low and high complexity.
- p. 21 ✓ “Next, 1,049 participants (M age = 41.1, 48% female) took part in the validation study in exchange for compensation.” — Number and demographics of participants in validation study.
- p. 21 ✓ “The results indicated a statistically significant difference between low- and high-complexity answers in terms of human-rated perceived knowledge (Mhigh = 4.66, SD = 1.76 vs. Mlow= 3.95, SD = 1.65, t(1037) = 6.67, p < .001) and perceived expertise (Mhigh = 4.66, SD = 1.77 vs. Mlow= 3.87, SD = 1.68, t(1040) = 7.40, p < .001).” — Test statistics for differences in perceived knowledge and expertise.
- p. 21 ✓ “The results showed a significant positive relationship between the linguistic complexity calculated using automated text analysis and ratings of knowledge (β= 6.83, p < . 001, R2 = .035) and expertise (β= 7.08, p < . 001, R2 = .039), indicating that human raters judged answers higher in linguistic complexity to be indicative of higher perceived knowledge and expertise of the answer writers.” — Regression results linking linguistic complexity to knowledge and expertise.
- p. 23 ✓ “To further examine the behavioral mechanism underlying our findings, we conducted a scenario-based experiment with 440 participants.” — Number of participants in the scenario-based experiment.
- p. 35 ✓ “We collected responses from 440 participants on Prolific.” — Sample size for the scenario-based experiment.
- p. 36 ✓ “First, consistent with the knowledge signaling prediction, users reported investing more time to produce thoughtful, carefully researched answers (160 respondents or 36.4%).” — Participants reporting increased time investment.
- p. 36 ✓ “Second, respondents described making deliberate efforts to be kind, encouraging, and supportive, a tendency they noted as particularly salient in a human-only space (137 respondents or 31.1%).” — Participants reporting efforts to be kind.
- p. 36 ✓ “Third, providing direct evidence of AI identity threat, respondents asserted that their expertise is tool-independent, distancing their professional identity from AI (83 respondents or 18.9%).” — Participants asserting tool-independent expertise.

## c. The estimates mapped to the estimands

### Est_T1_QWords_Full — In Task 1, T1 versus C1 on Number of words in questions, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QWords_Full_T3 | main | Table 3, col Q Words, row Treatment | Two-way fixed effects DID |  |  |  |  |  |  | 691394 | 7.159 | 7.159 | difference_in_differences | words | 11.32 |  |  |  |  | individual | p. 14 ✓ “Treatment \| 7.159 \| 6.363** \| 0.017 \| 0.013** \| 0.082 \| 0.0914** \| 0.398**” |  |

*Why est_T1_QWords_Full_T3 is the main estimate:* Main table for linguistic characteristics stated in text

### Est_T1_QWords_Exp — In Task 1, T1 versus C1 on Number of words in questions, for by Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QWords_Exp_T4 | main | Table 4, col Q Words, row Experience*Treatment | Triple DID with user experience |  |  |  |  |  |  | 665151 | -0.0649 | -0.0649 | interaction | words | 0.7048 |  |  |  |  | individual | p. 16 ✓ “Experience*Treatment \| -0.0649 \| 0.1272 \| -0.0003 \| -0.0006 \| -0.001 \| 0.001 \| 0.0023” |  |

*Why est_T1_QWords_Exp_T4 is the main estimate:* Main table for user experience heterogeneity

### Est_T1_QWords_Cred — In Task 1, T1 versus C1 on Number of words in questions, for by Credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QWords_Cred_T5 | main | Table 5, col Q Words, row Credibility*Treatment | Triple DID with user credibility |  |  |  |  |  |  | 665151 | -2.469** | -2.469 | interaction | words | 1.24 |  |  | ** |  | individual | p. 17 ✓ “Credibility*Treatment \| -2.469** \| 0.0537 \| 0.0003 \| 4.54e-5 \| -0.027* \| 0.001 \| 0.0006” |  |

*Why est_T1_QWords_Cred_T5 is the main estimate:* Main table for user credibility heterogeneity

### Est_T1_AWords_Full — In Task 1, T1 versus C1 on Number of words in answers, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AWords_Full_T3 | main | Table 3, col A Words, row Treatment | Two-way fixed effects DID |  |  |  |  |  |  | 541897 | 6.363** | 6.363 | difference_in_differences | words | 2.707 |  |  | ** |  | individual | p. 14 ✓ “Treatment \| 7.159 \| 6.363** \| 0.017 \| 0.013** \| 0.082 \| 0.0914** \| 0.398**” |  |

*Why est_T1_AWords_Full_T3 is the main estimate:* Main table for linguistic characteristics stated in text

### Est_T1_AWords_Exp — In Task 1, T1 versus C1 on Number of words in answers, for by Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AWords_Exp_T4 | main | Table 4, col A Words, row Experience*Treatment | Triple DID with user experience |  |  |  |  |  |  | 519908 | 0.1272 | 0.1272 | interaction | words | 0.4468 |  |  |  |  | individual | p. 16 ✓ “Experience*Treatment \| -0.0649 \| 0.1272 \| -0.0003 \| -0.0006 \| -0.001 \| 0.001 \| 0.0023” |  |

*Why est_T1_AWords_Exp_T4 is the main estimate:* Main table for user experience heterogeneity

### Est_T1_AWords_Cred — In Task 1, T1 versus C1 on Number of words in answers, for by Credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AWords_Cred_T5 | main | Table 5, col A Words, row Credibility*Treatment | Triple DID with user credibility |  |  |  |  |  |  | 519908 | 0.0537 | 0.0537 | interaction | words | 0.0513 |  |  |  |  | individual | p. 17 ✓ “Credibility*Treatment \| -2.469** \| 0.0537 \| 0.0003 \| 4.54e-5 \| -0.027* \| 0.001 \| 0.0006” |  |

*Why est_T1_AWords_Cred_T5 is the main estimate:* Main table for user credibility heterogeneity

### Est_T1_QPositivity_Full — In Task 1, T1 versus C1 on Positivity of questions, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QPositivity_Full_T3 | main | Table 3, col Q Positivity, row Treatment | Two-way fixed effects DID |  |  |  |  |  |  | 691394 | 0.017 | 0.017 | difference_in_differences | score (0 to 1) | 0.019 |  |  |  |  | individual | p. 14 ✓ “Treatment \| 7.159 \| 6.363** \| 0.017 \| 0.013** \| 0.082 \| 0.0914** \| 0.398**” |  |

*Why est_T1_QPositivity_Full_T3 is the main estimate:* Main table for linguistic characteristics stated in text

### Est_T1_QPositivity_Exp — In Task 1, T1 versus C1 on Positivity of questions, for by Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QPositivity_Exp_T4 | main | Table 4, col Q Positivity, row Experience*Treatment | Triple DID with user experience |  |  |  |  |  |  | 665151 | -0.0003 | -0.0003 | interaction | score (0 to 1) | 0.0004 |  |  |  |  | individual | p. 16 ✓ “Experience*Treatment \| -0.0649 \| 0.1272 \| -0.0003 \| -0.0006 \| -0.001 \| 0.001 \| 0.0023” |  |

*Why est_T1_QPositivity_Exp_T4 is the main estimate:* Main table for user experience heterogeneity

### Est_T1_QPositivity_Cred — In Task 1, T1 versus C1 on Positivity of questions, for by Credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QPositivity_Cred_T5 | main | Table 5, col Q Positivity, row Credibility*Treatment | Triple DID with user credibility |  |  |  |  |  |  | 665151 | 0.0003 | 0.0003 | interaction | score (0 to 1) | 0.0008 |  |  |  |  | individual | p. 17 ✓ “Credibility*Treatment \| -2.469** \| 0.0537 \| 0.0003 \| 4.54e-5 \| -0.027* \| 0.001 \| 0.0006” |  |

*Why est_T1_QPositivity_Cred_T5 is the main estimate:* Main table for user credibility heterogeneity

### Est_T1_APositivity_Full — In Task 1, T1 versus C1 on Positivity of answers, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_APositivity_Full_T3 | main | Table 3, col A Positivity, row Treatment | Two-way fixed effects DID |  |  |  |  |  |  | 541897 | 0.013** | 0.013 | difference_in_differences | score (0 to 1) | 0.006 |  |  | ** |  | individual | p. 14 ✓ “Treatment \| 7.159 \| 6.363** \| 0.017 \| 0.013** \| 0.082 \| 0.0914** \| 0.398**” |  |

*Why est_T1_APositivity_Full_T3 is the main estimate:* Main table for linguistic characteristics stated in text

### Est_T1_APositivity_Exp — In Task 1, T1 versus C1 on Positivity of answers, for by Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_APositivity_Exp_T4 | main | Table 4, col APositivity, row Experience*Treatment | Triple DID with user experience |  |  |  |  |  |  | 519908 | -0.0006 | -0.0006 | interaction | score (0 to 1) | 0.0004 |  |  |  |  | individual | p. 16 ✓ “Experience*Treatment \| -0.0649 \| 0.1272 \| -0.0003 \| -0.0006 \| -0.001 \| 0.001 \| 0.0023” |  |

*Why est_T1_APositivity_Exp_T4 is the main estimate:* Main table for user experience heterogeneity

### Est_T1_APositivity_Cred — In Task 1, T1 versus C1 on Positivity of answers, for by Credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_APositivity_Cred_T5 | main | Table 5, col APositivity, row Credibility*Treatment | Triple DID with user credibility |  |  |  |  |  |  | 519908 | 4.54e-5 | 4.54e-05 | interaction | score (0 to 1) | 3.72e-05 |  |  |  |  | individual | p. 17 ✓ “Credibility*Treatment \| -2.469** \| 0.0537 \| 0.0003 \| 4.54e-5 \| -0.027* \| 0.001 \| 0.0006” |  |

*Why est_T1_APositivity_Cred_T5 is the main estimate:* Main table for user credibility heterogeneity

### Est_T1_QComplexity_Full — In Task 1, T1 versus C1 on Linguistic complexity of questions, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QComplexity_Full_T3 | main | Table 3, col Q Complexity, row Treatment | Two-way fixed effects DID |  |  |  |  |  |  | 691394 | 0.082 | 0.082 | difference_in_differences | Flesch-Kincaid score (0 to 100) | 0.136 |  |  |  |  | individual | p. 14 ✓ “Treatment \| 7.159 \| 6.363** \| 0.017 \| 0.013** \| 0.082 \| 0.0914** \| 0.398**” |  |

*Why est_T1_QComplexity_Full_T3 is the main estimate:* Main table for linguistic characteristics stated in text

### Est_T1_QComplexity_Exp — In Task 1, T1 versus C1 on Linguistic complexity of questions, for by Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QComplexity_Exp_T4 | main | Table 4, col Q Complexity, row Experience*Treatment | Triple DID with user experience |  |  |  |  |  |  | 665151 | -0.001 | -0.001 | interaction | Flesch-Kincaid score (0 to 100) | 0.009 |  |  |  |  | individual | p. 16 ✓ “Experience*Treatment \| -0.0649 \| 0.1272 \| -0.0003 \| -0.0006 \| -0.001 \| 0.001 \| 0.0023” |  |

*Why est_T1_QComplexity_Exp_T4 is the main estimate:* Main table for user experience heterogeneity

### Est_T1_QComplexity_Cred — In Task 1, T1 versus C1 on Linguistic complexity of questions, for by Credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QComplexity_Cred_T5 | main | Table 5, col Q Complexity, row Credibility*Treatment | Triple DID with user credibility |  |  |  |  |  |  | 665151 | -0.027* | -0.027 | interaction | Flesch-Kincaid score (0 to 100) | 0.015 |  |  | * |  | individual | p. 17 ✓ “Credibility*Treatment \| -2.469** \| 0.0537 \| 0.0003 \| 4.54e-5 \| -0.027* \| 0.001 \| 0.0006” |  |

*Why est_T1_QComplexity_Cred_T5 is the main estimate:* Main table for user credibility heterogeneity

### Est_T1_AComplexity_Full — In Task 1, T1 versus C1 on Linguistic complexity of answers, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AComplexity_Full_T3 | main | Table 3, col A Complexity, row Treatment | Two-way fixed effects DID |  |  |  |  |  |  | 541897 | 0.0914** | 0.0914 | difference_in_differences | Flesch-Kincaid score (0 to 100) | 0.042 |  |  | ** |  | individual | p. 14 ✓ “Treatment \| 7.159 \| 6.363** \| 0.017 \| 0.013** \| 0.082 \| 0.0914** \| 0.398**” |  |

*Why est_T1_AComplexity_Full_T3 is the main estimate:* Main table for linguistic characteristics stated in text

### Est_T1_AComplexity_Exp — In Task 1, T1 versus C1 on Linguistic complexity of answers, for by Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AComplexity_Exp_T4 | main | Table 4, col AComplexity, row Experience*Treatment | Triple DID with user experience |  |  |  |  |  |  | 519908 | 0.001 | 0.001 | interaction | Flesch-Kincaid score (0 to 100) | 0.007 |  |  |  |  | individual | p. 16 ✓ “Experience*Treatment \| -0.0649 \| 0.1272 \| -0.0003 \| -0.0006 \| -0.001 \| 0.001 \| 0.0023” |  |

*Why est_T1_AComplexity_Exp_T4 is the main estimate:* Main table for user experience heterogeneity

### Est_T1_AComplexity_Cred — In Task 1, T1 versus C1 on Linguistic complexity of answers, for by Credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AComplexity_Cred_T5 | main | Table 5, col AComplexity, row Credibility*Treatment | Triple DID with user credibility |  |  |  |  |  |  | 519908 | 0.001 | 0.001 | interaction | Flesch-Kincaid score (0 to 100) | 0.001 |  |  |  |  | individual | p. 17 ✓ “Credibility*Treatment \| -2.469** \| 0.0537 \| 0.0003 \| 4.54e-5 \| -0.027* \| 0.001 \| 0.0006” |  |

*Why est_T1_AComplexity_Cred_T5 is the main estimate:* Main table for user credibility heterogeneity

### Est_T1_AVotes_Full — In Task 1, T1 versus C1 on Net votes received by answers, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AVotes_Full_T3 | main | Table 3, col A Votes, row Treatment | Two-way fixed effects DID |  |  |  |  |  |  | 541897 | 0.398** | 0.398 | difference_in_differences | votes | 0.177 |  |  | ** |  | individual | p. 14 ✓ “Treatment \| 7.159 \| 6.363** \| 0.017 \| 0.013** \| 0.082 \| 0.0914** \| 0.398**” |  |
| est_T1_AVotes_Full_TD5_1 | robustness | Table D5, col A Votes, row Treatment | Two-way fixed effects DID controlling for code presence |  |  |  |  |  |  | 541897 | 0.398** | 0.398 | difference_in_differences | votes | 0.177 |  |  | ** |  | individual | p. 34 ✓ “Treatment \| 0.398** (0.177) \| 0.398** (0.177)” |  |
| est_T1_AVotes_Full_TD5_2 | robustness | Table D5, col A Votes (Control), row Treatment | Two-way fixed effects DID |  |  |  |  |  |  | 541897 | 0.398** | 0.398 | difference_in_differences | votes | 0.177 |  |  | ** |  | individual | p. 34 ✓ “Treatment \| 0.398** (0.177) \| 0.398** (0.177)” |  |

*Why est_T1_AVotes_Full_T3 is the main estimate:* Main table for linguistic characteristics stated in text

### Est_T1_AVotes_Exp — In Task 1, T1 versus C1 on Net votes received by answers, for by Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AVotes_Exp_T4 | main | Table 4, col AVotes, row Experience*Treatment | Triple DID with user experience |  |  |  |  |  |  | 519908 | 0.0023 | 0.0023 | interaction | votes | 0.0044 |  |  |  |  | individual | p. 16 ✓ “Experience*Treatment \| -0.0649 \| 0.1272 \| -0.0003 \| -0.0006 \| -0.001 \| 0.001 \| 0.0023” |  |

*Why est_T1_AVotes_Exp_T4 is the main estimate:* Main table for user experience heterogeneity

### Est_T1_AVotes_Cred — In Task 1, T1 versus C1 on Net votes received by answers, for by Credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AVotes_Cred_T5 | main | Table 5, col AVotes, row Credibility*Treatment | Triple DID with user credibility |  |  |  |  |  |  | 519908 | 0.0006 | 0.0006 | interaction | votes | 0.0007 |  |  |  |  | individual | p. 17 ✓ “Credibility*Treatment \| -2.469** \| 0.0537 \| 0.0003 \| 4.54e-5 \| -0.027* \| 0.001 \| 0.0006” |  |

*Why est_T1_AVotes_Cred_T5 is the main estimate:* Main table for user credibility heterogeneity

### Est_T1_QFreq_Full — In Task 1, T1 versus C1 on Weekly question frequency, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QFreq_Full_T8 | main | Table 8, col Weekly Question Frequency, row Treatment | Two-way fixed effects DID controlling for length |  |  |  |  |  |  | 15902062 | -0.0144* | -0.0144 | difference_in_differences | questions per week | 0.008 |  |  | * |  | individual | p. 18 ✓ “Treatment \| -0.0144* (0.0080) \| -1.155*** (0.4056)” |  |
| est_T1_QFreq_Full_T6 | supporting | Table 6, col Weekly Question Frequency, row Treatment | Main effect in Triple DID with user experience |  |  |  |  |  |  | 15298473 | -0.008*** | -0.008 | difference_in_differences | questions per week | 0.0025 |  |  | *** |  | individual | p. 17 ✓ “Treatment \| -0.008*** \| -0.0741*” | p. 16 ✓ “The results in Columns 1 and 2 show that the frequency of questions and answers went down for Stack Overflow after restricting ChatGPT.” |
| est_T1_QFreq_Full_TD1 | robustness | Table D1, col Weekly Question Frequency, row Treatment | Main effect in Triple DID with user credibility |  |  |  |  |  |  | 15298473 | -0.0072** | -0.0072 | difference_in_differences | questions per week | 0.0029 |  |  | ** |  | individual | p. 33 ✓ “Treatment \| -0.0072** \| -0.0822**” |  |

*Why est_T1_QFreq_Full_T8 is the main estimate:* Mapped in pass a as the primary exhibit for this estimand

### Est_T1_QFreq_Exp — In Task 1, T1 versus C1 on Weekly question frequency, for by Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QFreq_Exp_T6 | main | Table 6, col Weekly Question Frequency, row Experience*Treatment | Triple DID with user experience |  |  |  |  |  |  | 15298473 | 0.0001 | 0.0001 | interaction | questions per week | 0.0004 |  |  |  |  | individual | p. 17 ✓ “Experience*Treatment \| 0.0001 \| -0.0112**” |  |

*Why est_T1_QFreq_Exp_T6 is the main estimate:* Main table for user experience heterogeneity on frequency

### Est_T1_QFreq_Rep — In Task 1, T1 versus C1 on Weekly question frequency, for by Reputation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_QFreq_Rep_TD1 | main | Table D1, col Weekly Question Frequency, row Reputation*Treatment | Triple DID with user credibility |  |  |  |  |  |  | 15298473 | -0.0007 | -0.0007 | interaction | questions per week | 0.0017 |  |  |  |  | individual | p. 33 ✓ “Reputation*Treatment \| -0.0007 \| -0.0053***” |  |

*Why est_T1_QFreq_Rep_TD1 is the main estimate:* Main table for user reputation heterogeneity on frequency

### Est_T1_AFreq_Full — In Task 1, T1 versus C1 on Weekly answer frequency, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AFreq_Full_T8 | main | Table 8, col Weekly Answer Frequency, row Treatment | Two-way fixed effects DID controlling for length |  |  |  |  |  |  | 12463631 | -1.155*** | -1.155 | difference_in_differences | answers per week | 0.4056 |  |  | *** |  | individual | p. 18 ✓ “Treatment \| -0.0144* (0.0080) \| -1.155*** (0.4056)” |  |
| est_T1_AFreq_Full_T6 | supporting | Table 6, col Weekly Answer Frequency, row Treatment | Main effect in Triple DID with user experience |  |  |  |  |  |  | 11957631 | -0.0741* | -0.0741 | difference_in_differences | answers per week | 0.0436 |  |  | * |  | individual | p. 17 ✓ “Treatment \| -0.008*** \| -0.0741*” | p. 16 ✓ “The results in Columns 1 and 2 show that the frequency of questions and answers went down for Stack Overflow after restricting ChatGPT.” |
| est_T1_AFreq_Full_TD1 | robustness | Table D1, col Weekly Answer Frequency, row Treatment | Main effect in Triple DID with user credibility |  |  |  |  |  |  | 11957631 | -0.0822** | -0.0822 | difference_in_differences | answers per week | 0.0406 |  |  | ** |  | individual | p. 33 ✓ “Treatment \| -0.0072** \| -0.0822**” |  |

*Why est_T1_AFreq_Full_T8 is the main estimate:* Mapped in pass a as the primary exhibit for this estimand

### Est_T1_AFreq_Exp — In Task 1, T1 versus C1 on Weekly answer frequency, for by Experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AFreq_Exp_T6 | main | Table 6, col Weekly Answer Frequency, row Experience*Treatment | Triple DID with user experience |  |  |  |  |  |  | 11957631 | -0.0112** | -0.0112 | interaction | answers per week | 0.0055 |  |  | ** |  | individual | p. 17 ✓ “Experience*Treatment \| 0.0001 \| -0.0112**” |  |

*Why est_T1_AFreq_Exp_T6 is the main estimate:* Main table for user experience heterogeneity on frequency

### Est_T1_AFreq_Rep — In Task 1, T1 versus C1 on Weekly answer frequency, for by Reputation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AFreq_Rep_TD1 | main | Table D1, col Weekly Answer Frequency, row Reputation*Treatment | Triple DID with user credibility |  |  |  |  |  |  | 11957631 | -0.0053*** | -0.0053 | interaction | answers per week | 0.001 |  |  | *** |  | individual | p. 33 ✓ “Reputation*Treatment \| -0.0007 \| -0.0053***” |  |

*Why est_T1_AFreq_Rep_TD1 is the main estimate:* Main table for user reputation heterogeneity on frequency

### Est_T1_AFreq_High — In Task 1, T1 versus C1 on Weekly answer frequency, for High-Quality Answers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AFreq_High_T7 | main | Table 7, col High-Quality Answer Frequency, row Treatment | Two-way fixed effects DID for quality subgroups |  |  |  |  |  |  | 1955437 | -0.0853** | -0.0853 | difference_in_differences | answers per week | 0.0393 |  |  | ** |  | individual | p. 18 ✓ “Treatment \| -0.0853** \| -0.0946***” |  |

*Why est_T1_AFreq_High_T7 is the main estimate:* Main table for high-quality answers subgroup

### Est_T1_AFreq_Low — In Task 1, T1 versus C1 on Weekly answer frequency, for Low-Quality Answers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_AFreq_Low_T7 | main | Table 7, col Low-Quality Answer Frequency, row Treatment | Two-way fixed effects DID for quality subgroups |  |  |  |  |  |  | 1601237 | -0.0946*** | -0.0946 | difference_in_differences | answers per week | 0.0184 |  |  | *** |  | individual | p. 18 ✓ “Treatment \| -0.0853** \| -0.0946***” |  |

*Why est_T1_AFreq_Low_T7 is the main estimate:* Main table for low-quality answers subgroup

### Est_T1_NewQ — In Task 1, T1 versus C1 on Number of first-time question contributors, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_NewQ_T9 | main | Table 9, col Questions, row Treatment Dummy | ARMAX interrupted time series |  |  |  |  |  |  | 400934 | -688.68*** | -688.68 | regression_coefficient | users | 131.51 |  |  | *** |  |  | p. 19 ✓ “Treatment Dummy \| -688.68*** \| -210.78*” |  |

*Why est_T1_NewQ_T9 is the main estimate:* Main table for new contributors mechanism analysis

### Est_T1_NewA — In Task 1, T1 versus C1 on Number of first-time answer contributors, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_NewA_T9 | main | Table 9, col Answers, row Treatment Dummy | ARMAX interrupted time series |  |  |  |  |  |  | 130386 | -210.78* | -210.78 | regression_coefficient | users | 26.05 |  |  | * |  |  | p. 19 ✓ “Treatment Dummy \| -688.68*** \| -210.78*” |  |

*Why est_T1_NewA_T9 is the main estimate:* Main table for new contributors mechanism analysis

### Est_T2_QWords — In Task 2, T2 versus C2 on Number of words in questions, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_QWords_TD2 | main | Table D2, col Q Words, row Treatment | Two-way fixed effects DID (Italy sample) |  |  |  |  |  |  | 2068 | 29.1955 | 29.1955 | difference_in_differences | words | 44.4681 |  |  |  |  | individual | p. 33 ✓ “Treatment \| 29.1955 \| 0.3675*** \| 0.0339 \| 0.0266***” |  |

*Why est_T2_QWords_TD2 is the main estimate:* Only estimate provided for the Italy natural experiment

### Est_T2_AWords — In Task 2, T2 versus C2 on Number of words in answers, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_AWords_TD2 | main | Table D2, col A Words, row Treatment | Two-way fixed effects DID (Italy sample) |  |  |  |  |  |  | 877220 | 0.3675*** | 0.3675 | difference_in_differences | words | 0.1191 |  |  | *** |  | individual | p. 33 ✓ “Treatment \| 29.1955 \| 0.3675*** \| 0.0339 \| 0.0266***” |  |

*Why est_T2_AWords_TD2 is the main estimate:* Only estimate provided for the Italy natural experiment

### Est_T2_QPositivity — In Task 2, T2 versus C2 on Positivity of questions, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_QPositivity_TD2 | main | Table D2, col Q Positivity, row Treatment | Two-way fixed effects DID (Italy sample) |  |  |  |  |  |  | 2068 | 0.0339 | 0.0339 | difference_in_differences | score (0 to 1) | 0.0931 |  |  |  |  | individual | p. 33 ✓ “Treatment \| 29.1955 \| 0.3675*** \| 0.0339 \| 0.0266***” |  |

*Why est_T2_QPositivity_TD2 is the main estimate:* Only estimate provided for the Italy natural experiment

### Est_T2_APositivity — In Task 2, T2 versus C2 on Positivity of answers, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_APositivity_TD2 | main | Table D2, col A Positivity, row Treatment | Two-way fixed effects DID (Italy sample) |  |  |  |  |  |  | 877220 | 0.0266*** | 0.0266 | difference_in_differences | score (0 to 1) | 0.0067 |  |  | *** |  | individual | p. 33 ✓ “Treatment \| 29.1955 \| 0.3675*** \| 0.0339 \| 0.0266***” |  |

*Why est_T2_APositivity_TD2 is the main estimate:* Only estimate provided for the Italy natural experiment

### Est_T2_QComplexity — In Task 2, T2 versus C2 on Linguistic complexity of questions, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_QComplexity_TD3 | main | Table D3, col Q Complexity, row Treatment | Two-way fixed effects DID (Italy sample) |  |  |  |  |  |  | 2068 | -1.2853 | -1.2853 | difference_in_differences | Flesch-Kincaid score (0 to 100) | 0.7826 |  |  |  |  | individual | p. 33 ✓ “Treatment \| -1.2853 \| 0.2362** \| 0.8073***” |  |

*Why est_T2_QComplexity_TD3 is the main estimate:* Only estimate provided for the Italy natural experiment

### Est_T2_AComplexity — In Task 2, T2 versus C2 on Linguistic complexity of answers, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_AComplexity_TD3 | main | Table D3, col A Complexity, row Treatment | Two-way fixed effects DID (Italy sample) |  |  |  |  |  |  | 877220 | 0.2362** | 0.2362 | difference_in_differences | Flesch-Kincaid score (0 to 100) | 0.1146 |  |  | ** |  | individual | p. 33 ✓ “Treatment \| -1.2853 \| 0.2362** \| 0.8073***” |  |

*Why est_T2_AComplexity_TD3 is the main estimate:* Only estimate provided for the Italy natural experiment

### Est_T2_AVotes — In Task 2, T2 versus C2 on Net votes received by answers, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_AVotes_TD3 | main | Table D3, col A Votes, row Treatment | Two-way fixed effects DID (Italy sample) |  |  |  |  |  |  | 877220 | 0.8073*** | 0.8073 | difference_in_differences | votes | 0.2299 |  |  | *** |  | individual | p. 33 ✓ “Treatment \| -1.2853 \| 0.2362** \| 0.8073***” |  |

*Why est_T2_AVotes_TD3 is the main estimate:* Only estimate provided for the Italy natural experiment

### Est_T2_QFreq — In Task 2, T2 versus C2 on Weekly question frequency, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_QFreq_TD4 | main | Table D4, col Weekly Questions, row Treatment | Two-way fixed effects DID (Italy sample) |  |  |  |  |  |  | 4255 | -0.1066 | -0.1066 | difference_in_differences | questions per week | 0.1057 |  |  |  |  | individual | p. 34 ✓ “Treatment \| -0.1066 \| -1.1999***” |  |

*Why est_T2_QFreq_TD4 is the main estimate:* Only estimate provided for the Italy natural experiment

### Est_T2_AFreq — In Task 2, T2 versus C2 on Weekly answer frequency, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_AFreq_TD4 | main | Table D4, col Weekly Answers, row Treatment | Two-way fixed effects DID (Italy sample) |  |  |  |  |  |  | 143463 | -1.1999*** | -1.1999 | difference_in_differences | answers per week | 0.1811 |  |  | *** |  | individual | p. 34 ✓ “Treatment \| -0.1066 \| -1.1999***” |  |

*Why est_T2_AFreq_TD4 is the main estimate:* Only estimate provided for the Italy natural experiment

### Est_T3_Effort_Full — In Task 3, T3 versus C3 on Self-reported effort, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Effort_Full_TE1 | main | Table E1, col Mean, row A Words | One-sample t-test of self-reported change |  |  |  |  |  |  |  | 0.62 | 0.62 | mean_difference | 5-point scale (-2 to 2) |  |  |  | <0.001 | 16.249 |  | p. 35 ✓ “A Words \| 0.62 \| 0.801 \| 16.249 \| <0.001” |  |

*Why est_T3_Effort_Full_TE1 is the main estimate:* Main table for scenario experiment full sample

### Est_T3_Effort_Plat — In Task 3, T3 versus C3 on Self-reported effort, for Platform Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Effort_Plat_TE2 | main | Table E2, col Mean, row Platform Restriction Scenario | Two-sample t-test comparing scenarios |  |  |  |  |  |  |  | 0.53 | 0.53 | mean_difference | 5-point scale (-2 to 2) |  |  |  |  |  |  | p. 36 ✓ “A Words \| Platform Restriction Scenario \| 0.53 \| 0.724 \| 2.333 \| 0.020 \| magnitude \|” |  |

*Why est_T3_Effort_Plat_TE2 is the main estimate:* Main table for platform restriction scenario

### Est_T3_Effort_Nat — In Task 3, T3 versus C3 on Self-reported effort, for Full/Nationwide Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Effort_Nat_TE2 | main | Table E2, col Mean, row Full/Nationwide Restriction Scenario | Two-sample t-test comparing scenarios |  |  |  |  |  |  |  | 0.71 | 0.71 | mean_difference | 5-point scale (-2 to 2) |  |  |  |  |  |  | p. 36 ✓ “\| Full/Nationwide Restriction Scenario \| 0.71 \| 0.864 \| \| \| \|” |  |

*Why est_T3_Effort_Nat_TE2 is the main estimate:* Main table for nationwide restriction scenario

### Est_T3_Effort_Int — In Task 3, T3 versus C3 on Self-reported effort, for Platform vs Nationwide Restriction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Effort_Int_TE2 | main | Table E2, col t-statistic, row Platform Restriction Scenario | Two-sample t-test comparing scenarios |  |  |  |  |  |  |  |  |  | interaction | 5-point scale (-2 to 2) |  |  | 0.02 | 0.020 | 2.333 |  | p. 36 ✓ “A Words \| Platform Restriction Scenario \| 0.53 \| 0.724 \| 2.333 \| 0.020 \| magnitude \|” |  |

*Why est_T3_Effort_Int_TE2 is the main estimate:* Statistic tests difference between scenarios printed on the same row

### Est_T3_Friend_Full — In Task 3, T3 versus C3 on Self-reported friendliness, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Friend_Full_TE1 | main | Table E1, col Mean, row A Positivity | One-sample t-test of self-reported change |  |  |  |  |  |  |  | 0.38 | 0.38 | mean_difference | 5-point scale (-2 to 2) |  |  |  | <0.001 | 10.585 |  | p. 35 ✓ “A Positivity \| 0.38 \| 0.748 \| 10.585 \| <0.001” |  |

*Why est_T3_Friend_Full_TE1 is the main estimate:* Main table for scenario experiment full sample

### Est_T3_Friend_Plat — In Task 3, T3 versus C3 on Self-reported friendliness, for Platform Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Friend_Plat_TE2 | main | Table E2, col Mean, row Platform Restriction Scenario | Two-sample t-test comparing scenarios |  |  |  |  |  |  |  | 0.35 | 0.35 | mean_difference | 5-point scale (-2 to 2) |  |  |  |  |  |  | p. 36 ✓ “A Positivity \| Platform Restriction Scenario \| 0.35 \| 0.655 \| 0.765 \| 0.222 \| none \|” |  |

*Why est_T3_Friend_Plat_TE2 is the main estimate:* Main table for platform restriction scenario

### Est_T3_Friend_Nat — In Task 3, T3 versus C3 on Self-reported friendliness, for Full/Nationwide Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Friend_Nat_TE2 | main | Table E2, col Mean, row Full/Nationwide Restriction Scenario | Two-sample t-test comparing scenarios |  |  |  |  |  |  |  | 0.40 | 0.4 | mean_difference | 5-point scale (-2 to 2) |  |  |  |  |  |  | p. 36 ✓ “\| Full/Nationwide Restriction Scenario \| 0.40 \| 0.830 \| \| \| \|” |  |

*Why est_T3_Friend_Nat_TE2 is the main estimate:* Main table for nationwide restriction scenario

### Est_T3_Friend_Int — In Task 3, T3 versus C3 on Self-reported friendliness, for Platform vs Nationwide Restriction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Friend_Int_TE2 | main | Table E2, col t-statistic, row Platform Restriction Scenario | Two-sample t-test comparing scenarios |  |  |  |  |  |  |  |  |  | interaction | 5-point scale (-2 to 2) |  |  | 0.222 | 0.222 | 0.765 |  | p. 36 ✓ “A Positivity \| Platform Restriction Scenario \| 0.35 \| 0.655 \| 0.765 \| 0.222 \| none \|” |  |

*Why est_T3_Friend_Int_TE2 is the main estimate:* Statistic tests difference between scenarios printed on the same row

### Est_T3_Depth_Full — In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Depth_Full_TE1 | main | Table E1, col Mean, row A Complexity | One-sample t-test of self-reported change |  |  |  |  |  |  |  | 0.11 | 0.11 | mean_difference | 5-point scale (-2 to 2) |  |  | 0.005 | 0.005 | 2.577 |  | p. 35 ✓ “A Complexity \| 0.11 \| 0.870 \| 2.577 \| 0.005” |  |

*Why est_T3_Depth_Full_TE1 is the main estimate:* Main table for scenario experiment full sample

### Est_T3_Depth_Plat — In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Platform Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Depth_Plat_TE2 | main | Table E2, col Mean, row Platform Restriction Scenario | Two-sample t-test comparing scenarios |  |  |  |  |  |  |  | 0.10 | 0.1 | mean_difference | 5-point scale (-2 to 2) |  |  |  |  |  |  | p. 36 ✓ “A Complexity \| Platform Restriction Scenario \| 0.10 \| 0.737 \| 0.274 \| 0.392 \| none \|” |  |

*Why est_T3_Depth_Plat_TE2 is the main estimate:* Main table for platform restriction scenario

### Est_T3_Depth_Nat — In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Full/Nationwide Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Depth_Nat_TE2 | main | Table E2, col Mean, row Full/Nationwide Restriction Scenario | Two-sample t-test comparing scenarios |  |  |  |  |  |  |  | 0.12 | 0.12 | mean_difference | 5-point scale (-2 to 2) |  |  |  |  |  |  | p. 36 ✓ “\| Full/Nationwide Restriction Scenario \| 0.12 \| 0.986 \| \| \| \|” |  |

*Why est_T3_Depth_Nat_TE2 is the main estimate:* Main table for nationwide restriction scenario

### Est_T3_Depth_Int — In Task 3, T3 versus C3 on Self-reported depth of knowledge, for Platform vs Nationwide Restriction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Depth_Int_TE2 | main | Table E2, col t-statistic, row Platform Restriction Scenario | Two-sample t-test comparing scenarios |  |  |  |  |  |  |  |  |  | interaction | 5-point scale (-2 to 2) |  |  | 0.392 | 0.392 | 0.274 |  | p. 36 ✓ “A Complexity \| Platform Restriction Scenario \| 0.10 \| 0.737 \| 0.274 \| 0.392 \| none \|” |  |

*Why est_T3_Depth_Int_TE2 is the main estimate:* Statistic tests difference between scenarios printed on the same row

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 10 ✓) |
| research_design | "natural_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 2 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 11 ✓) |
| data_source | ["online_platform_data"] (p. 2 ✓) |
| period_start_year | 2022 (p. 2 ✓) |
| period_start_month | 10 |
| period_end_year | 2023 (p. 2 ✓) |
| period_end_month | 3 |
| sample_size | -1 (p. 17 ✓) |
| preregistered | "not_stated" (p. 1 ✓) |
| incentivized | "not_stated" (p. 1 ✓) |
| focus_topic | "other" [proposed: user-generated content quality and volume] (p. 2 ✓) |
| focus_topic_secondary | [] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The exact number of unique users is not explicitly stated in the paper; total user-week observations are provided instead." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Posting programming questions and answers" |
| task_label | "programming" (p. 8 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Task involves posting questions and answers on Stack Overflow and AskProgramming subreddit." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Stack Overflow (AI restricted)" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 2 ✓) |
| sample_population | "programmers and developers" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "ChatGPT use was restricted/banned on the platform." (p. 2 ✓) |
| arm_notes | "The control group represents the same platform (Stack Overflow) but during the period when AI use was banned/restricted." |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AskProgramming (AI allowed)" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "AskProgramming community on Reddit" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "No restriction on ChatGPT use." (p. 2 ✓) |
| arm_notes | "Represents users on Reddit where there was no restriction on ChatGPT use." |
| ai_model | "ChatGPT" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Posting and commenting on national subreddits" |
| task_label | "writing" (p. 22 ✓) |
| soc_major_group | "not_applicable" (p. 22 ✓) |
| task_structure | "open_ended" (p. 22 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | "Comparing r/Italy with r/France around the ChatGPT ban." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "r/Italy (AI restricted)" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 20 ✓) |
| sample_population | "Italian users" (p. 22 ✓) |
| sample_population_type | "general_population" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["Italy"] (p. 21 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Nationwide restriction on ChatGPT in Italy." (p. 20 ✓) |
| arm_notes | "The control group represents r/Italy where users faced a nationwide ChatGPT ban." |
| ai_model | null (p. 21 ✓) |
| ai_role | "none" (p. 21 ✓) |
| is_agentic | null (p. 21 ✓) |
| ai_measure | null (p. 21 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "r/France (AI allowed)" |
| is_baseline | false |
| control_type | null (p. 21 ✓) |
| sample_population | "French users" (p. 22 ✓) |
| sample_population_type | "general_population" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["France"] (p. 22 ✓) |
| n_arm | null (p. 21 ✓) |
| arm_description | "No restriction on ChatGPT use." (p. 21 ✓) |
| arm_notes | "Represents the subreddit for France where no restriction applied." |
| ai_model | "ChatGPT" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "adoption" (p. 22 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Answering a question on a Q&A forum in a scenario" |
| task_label | "writing" (p. 35 ✓) |
| soc_major_group | "not_applicable" (p. 35 ✓) |
| task_structure | "open_ended" (p. 35 ✓) |
| task_embodiment | "remote" (p. 35 ✓) |
| task_notes | "Scenario-based experiment asking about behavioral intentions." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "AI restricted scenario" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 22 ✓) |
| sample_population | "participants on Prolific" (p. 35 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 35 ✓) |
| sample_expertise | "novice" (p. 35 ✓) |
| sample_representativeness | "non_representative_sample" (p. 35 ✓) |
| countries | ["online, unspecified"] (p. 35 ✓) |
| n_arm | 440 (p. 4 ✓) |
| arm_description | "Forum prohibits the use of generative AI." (p. 22 ✓) |
| arm_notes | "Participants imagined a scenario where AI use was restricted on the forum." |
| ai_model | null (p. 35 ✓) |
| ai_role | "none" (p. 35 ✓) |
| is_agentic | null (p. 35 ✓) |
| ai_measure | null (p. 35 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI allowed scenario" |
| is_baseline | false |
| control_type | null (p. 34 ✓) |
| sample_population | "participants on Prolific" (p. 35 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 35 ✓) |
| sample_expertise | "novice" (p. 35 ✓) |
| sample_representativeness | "non_representative_sample" (p. 35 ✓) |
| countries | ["online, unspecified"] (p. 35 ✓) |
| n_arm | 440 (p. 4 ✓) |
| arm_description | "Forum allows the use of generative AI." (p. 34 ✓) |
| arm_notes | "Participants imagined a scenario where AI use was allowed." |
| ai_model | "generative AI" (p. 35 ✓) |
| ai_role | "open_ended_assistance" (p. 35 ✓) |
| is_agentic | false (p. 35 ✓) |
| ai_measure | "experimental_access" (p. 35 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 110 result row(s) (52 reference-arm rows, 104 marked main). Quotes found: 278/278.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Number of words in questions | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Q Words, row Treatment |
| T1 | T1 | C | Number of words in questions | Full sample |  | main | ✓ |  |  |  | 7.159 | 11.32 |  | Table 3, col Q Words, row Treatment |
| T1 | C |  | Number of words in questions | by Experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Q Words, row Experience*Treatment |
| T1 | T1 | C | Number of words in questions | by Experience |  | main | ✓ |  |  |  | -0.0649 | 0.7048 |  | Table 4, col Q Words, row Experience*Treatment |
| T1 | C |  | Number of words in questions | by Credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Q Words, row Credibility*Treatment |
| T1 | T1 | C | Number of words in questions | by Credibility |  | main | ✓ |  |  |  | -2.469** | 1.24 | ** | Table 5, col Q Words, row Credibility*Treatment |
| T1 | C |  | Number of words in answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col A Words, row Treatment |
| T1 | T1 | C | Number of words in answers | Full sample |  | main | ✓ |  |  |  | 6.363** | 2.707 | ** | Table 3, col A Words, row Treatment |
| T1 | C |  | Number of words in answers | by Experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col A Words, row Experience*Treatment |
| T1 | T1 | C | Number of words in answers | by Experience |  | main | ✓ |  |  |  | 0.1272 | 0.4468 |  | Table 4, col A Words, row Experience*Treatment |
| T1 | C |  | Number of words in answers | by Credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col A Words, row Credibility*Treatment |
| T1 | T1 | C | Number of words in answers | by Credibility |  | main | ✓ |  |  |  | 0.0537 | 0.0513 |  | Table 5, col A Words, row Credibility*Treatment |
| T1 | C |  | Positivity of questions | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Q Positivity, row Treatment |
| T1 | T1 | C | Positivity of questions | Full sample |  | main | ✓ |  |  |  | 0.017 | 0.019 |  | Table 3, col Q Positivity, row Treatment |
| T1 | C |  | Positivity of questions | by Experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Q Positivity, row Experience*Treatment |
| T1 | T1 | C | Positivity of questions | by Experience |  | main | ✓ |  |  |  | -0.0003 | 0.0004 |  | Table 4, col Q Positivity, row Experience*Treatment |
| T1 | C |  | Positivity of questions | by Credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Q Positivity, row Credibility*Treatment |
| T1 | T1 | C | Positivity of questions | by Credibility |  | main | ✓ |  |  |  | 0.0003 | 0.0008 |  | Table 5, col Q Positivity, row Credibility*Treatment |
| T1 | C |  | Positivity of answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col A Positivity, row Treatment |
| T1 | T1 | C | Positivity of answers | Full sample |  | main | ✓ |  |  |  | 0.013** | 0.006 | ** | Table 3, col A Positivity, row Treatment |
| T1 | C |  | Positivity of answers | by Experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col APositivity, row Experience*Treatment |
| T1 | T1 | C | Positivity of answers | by Experience |  | main | ✓ |  |  |  | -0.0006 | 0.0004 |  | Table 4, col APositivity, row Experience*Treatment |
| T1 | C |  | Positivity of answers | by Credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col APositivity, row Credibility*Treatment |
| T1 | T1 | C | Positivity of answers | by Credibility |  | main | ✓ |  |  |  | 4.54e-5 | 3.72e-05 |  | Table 5, col APositivity, row Credibility*Treatment |
| T1 | C |  | Linguistic complexity of questions | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Q Complexity, row Treatment |
| T1 | T1 | C | Linguistic complexity of questions | Full sample |  | main | ✓ |  |  |  | 0.082 | 0.136 |  | Table 3, col Q Complexity, row Treatment |
| T1 | C |  | Linguistic complexity of questions | by Experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Q Complexity, row Experience*Treatment |
| T1 | T1 | C | Linguistic complexity of questions | by Experience |  | main | ✓ |  |  |  | -0.001 | 0.009 |  | Table 4, col Q Complexity, row Experience*Treatment |
| T1 | C |  | Linguistic complexity of questions | by Credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Q Complexity, row Credibility*Treatment |
| T1 | T1 | C | Linguistic complexity of questions | by Credibility |  | main | ✓ |  |  |  | -0.027* | 0.015 | * | Table 5, col Q Complexity, row Credibility*Treatment |
| T1 | C |  | Linguistic complexity of answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col A Complexity, row Treatment |
| T1 | T1 | C | Linguistic complexity of answers | Full sample |  | main | ✓ |  |  |  | 0.0914** | 0.042 | ** | Table 3, col A Complexity, row Treatment |
| T1 | C |  | Linguistic complexity of answers | by Experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col AComplexity, row Experience*Treatment |
| T1 | T1 | C | Linguistic complexity of answers | by Experience |  | main | ✓ |  |  |  | 0.001 | 0.007 |  | Table 4, col AComplexity, row Experience*Treatment |
| T1 | C |  | Linguistic complexity of answers | by Credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col AComplexity, row Credibility*Treatment |
| T1 | T1 | C | Linguistic complexity of answers | by Credibility |  | main | ✓ |  |  |  | 0.001 | 0.001 |  | Table 5, col AComplexity, row Credibility*Treatment |
| T1 | C |  | Net votes received by answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col A Votes, row Treatment |
| T1 | T1 | C | Net votes received by answers | Full sample |  | main | ✓ |  |  |  | 0.398** | 0.177 | ** | Table 3, col A Votes, row Treatment |
| T1 | T1 | C | Net votes received by answers | Full sample |  | robustness |  |  |  |  | 0.398** | 0.177 | ** | Table D5, col A Votes, row Treatment |
| T1 | T1 | C | Net votes received by answers | Full sample |  | robustness |  |  |  |  | 0.398** | 0.177 | ** | Table D5, col A Votes (Control), row Treatment |
| T1 | C |  | Net votes received by answers | by Experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col AVotes, row Experience*Treatment |
| T1 | T1 | C | Net votes received by answers | by Experience |  | main | ✓ |  |  |  | 0.0023 | 0.0044 |  | Table 4, col AVotes, row Experience*Treatment |
| T1 | C |  | Net votes received by answers | by Credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col AVotes, row Credibility*Treatment |
| T1 | T1 | C | Net votes received by answers | by Credibility |  | main | ✓ |  |  |  | 0.0006 | 0.0007 |  | Table 5, col AVotes, row Credibility*Treatment |
| T1 | C |  | Weekly question frequency | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Weekly Question Frequency, row Treatment |
| T1 | T1 | C | Weekly question frequency | Full sample |  | main | ✓ |  |  |  | -0.0144* | 0.008 | * | Table 8, col Weekly Question Frequency, row Treatment |
| T1 | T1 | C | Weekly question frequency | Full sample |  | supporting |  |  |  |  | -0.008*** | 0.0025 | *** | Table 6, col Weekly Question Frequency, row Treatment |
| T1 | T1 | C | Weekly question frequency | Full sample |  | robustness |  |  |  |  | -0.0072** | 0.0029 | ** | Table D1, col Weekly Question Frequency, row Treatment |
| T1 | C |  | Weekly question frequency | by Experience |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Weekly Question Frequency, row Experience*Treatment |
| T1 | T1 | C | Weekly question frequency | by Experience |  | main | ✓ |  |  |  | 0.0001 | 0.0004 |  | Table 6, col Weekly Question Frequency, row Experience*Treatment |
| T1 | C |  | Weekly question frequency | by Reputation |  | reference | ✓ |  |  |  |  |  |  | Table D1, col Weekly Question Frequency, row Reputation*Treatment |
| T1 | T1 | C | Weekly question frequency | by Reputation |  | main | ✓ |  |  |  | -0.0007 | 0.0017 |  | Table D1, col Weekly Question Frequency, row Reputation*Treatment |
| T1 | C |  | Weekly answer frequency | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Weekly Answer Frequency, row Treatment |
| T1 | T1 | C | Weekly answer frequency | Full sample |  | main | ✓ |  |  |  | -1.155*** | 0.4056 | *** | Table 8, col Weekly Answer Frequency, row Treatment |
| T1 | T1 | C | Weekly answer frequency | Full sample |  | supporting |  |  |  |  | -0.0741* | 0.0436 | * | Table 6, col Weekly Answer Frequency, row Treatment |
| T1 | T1 | C | Weekly answer frequency | Full sample |  | robustness |  |  |  |  | -0.0822** | 0.0406 | ** | Table D1, col Weekly Answer Frequency, row Treatment |
| T1 | C |  | Weekly answer frequency | by Experience |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Weekly Answer Frequency, row Experience*Treatment |
| T1 | T1 | C | Weekly answer frequency | by Experience |  | main | ✓ |  |  |  | -0.0112** | 0.0055 | ** | Table 6, col Weekly Answer Frequency, row Experience*Treatment |
| T1 | C |  | Weekly answer frequency | by Reputation |  | reference | ✓ |  |  |  |  |  |  | Table D1, col Weekly Answer Frequency, row Reputation*Treatment |
| T1 | T1 | C | Weekly answer frequency | by Reputation |  | main | ✓ |  |  |  | -0.0053*** | 0.001 | *** | Table D1, col Weekly Answer Frequency, row Reputation*Treatment |
| T1 | C |  | Weekly answer frequency | High-Quality Answers |  | reference | ✓ |  |  |  |  |  |  | Table 7, col High-Quality Answer Frequency, row Treatment |
| T1 | T1 | C | Weekly answer frequency | High-Quality Answers |  | main | ✓ |  |  |  | -0.0853** | 0.0393 | ** | Table 7, col High-Quality Answer Frequency, row Treatment |
| T1 | C |  | Weekly answer frequency | Low-Quality Answers |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Low-Quality Answer Frequency, row Treatment |
| T1 | T1 | C | Weekly answer frequency | Low-Quality Answers |  | main | ✓ |  |  |  | -0.0946*** | 0.0184 | *** | Table 7, col Low-Quality Answer Frequency, row Treatment |
| T1 | C |  | Number of first-time question contributors | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Questions, row Treatment Dummy |
| T1 | T1 | C | Number of first-time question contributors | Full sample |  | main | ✓ |  |  |  | -688.68*** | 131.51 | *** | Table 9, col Questions, row Treatment Dummy |
| T1 | C |  | Number of first-time answer contributors | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Answers, row Treatment Dummy |
| T1 | T1 | C | Number of first-time answer contributors | Full sample |  | main | ✓ |  |  |  | -210.78* | 26.05 | * | Table 9, col Answers, row Treatment Dummy |
| T2 | C2 |  | Number of words in questions | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table D2, col Q Words, row Treatment |
| T2 | T2 | C2 | Number of words in questions | Full sample |  | main | ✓ |  |  |  | 29.1955 | 44.4681 |  | Table D2, col Q Words, row Treatment |
| T2 | C2 |  | Number of words in answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table D2, col A Words, row Treatment |
| T2 | T2 | C2 | Number of words in answers | Full sample |  | main | ✓ |  |  |  | 0.3675*** | 0.1191 | *** | Table D2, col A Words, row Treatment |
| T2 | C2 |  | Positivity of questions | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table D2, col Q Positivity, row Treatment |
| T2 | T2 | C2 | Positivity of questions | Full sample |  | main | ✓ |  |  |  | 0.0339 | 0.0931 |  | Table D2, col Q Positivity, row Treatment |
| T2 | C2 |  | Positivity of answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table D2, col A Positivity, row Treatment |
| T2 | T2 | C2 | Positivity of answers | Full sample |  | main | ✓ |  |  |  | 0.0266*** | 0.0067 | *** | Table D2, col A Positivity, row Treatment |
| T2 | C2 |  | Linguistic complexity of questions | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table D3, col Q Complexity, row Treatment |
| T2 | T2 | C2 | Linguistic complexity of questions | Full sample |  | main | ✓ |  |  |  | -1.2853 | 0.7826 |  | Table D3, col Q Complexity, row Treatment |
| T2 | C2 |  | Linguistic complexity of answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table D3, col A Complexity, row Treatment |
| T2 | T2 | C2 | Linguistic complexity of answers | Full sample |  | main | ✓ |  |  |  | 0.2362** | 0.1146 | ** | Table D3, col A Complexity, row Treatment |
| T2 | C2 |  | Net votes received by answers | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table D3, col A Votes, row Treatment |
| T2 | T2 | C2 | Net votes received by answers | Full sample |  | main | ✓ |  |  |  | 0.8073*** | 0.2299 | *** | Table D3, col A Votes, row Treatment |
| T2 | C2 |  | Weekly question frequency | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table D4, col Weekly Questions, row Treatment |
| T2 | T2 | C2 | Weekly question frequency | Full sample |  | main | ✓ |  |  |  | -0.1066 | 0.1057 |  | Table D4, col Weekly Questions, row Treatment |
| T2 | C2 |  | Weekly answer frequency | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table D4, col Weekly Answers, row Treatment |
| T2 | T2 | C2 | Weekly answer frequency | Full sample |  | main | ✓ |  |  |  | -1.1999*** | 0.1811 | *** | Table D4, col Weekly Answers, row Treatment |
| T3 | C3 |  | Self-reported effort | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table E1, col Mean, row A Words |
| T3 | T3 | C3 | Self-reported effort | Full sample |  | main | ✓ |  |  |  | 0.62 |  | <0.001 | Table E1, col Mean, row A Words |
| T3 | C3 |  | Self-reported effort | Platform Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row Platform Restriction Scenario |
| T3 | T3 | C3 | Self-reported effort | Platform Restriction Scenario |  | main | ✓ |  |  |  | 0.53 |  |  | Table E2, col Mean, row Platform Restriction Scenario |
| T3 | C3 |  | Self-reported effort | Full/Nationwide Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row Full/Nationwide Restriction Scenario |
| T3 | T3 | C3 | Self-reported effort | Full/Nationwide Restriction Scenario |  | main | ✓ |  |  |  | 0.71 |  |  | Table E2, col Mean, row Full/Nationwide Restriction Scenario |
| T3 | C3 |  | Self-reported effort | Platform vs Nationwide Restriction |  | reference | ✓ |  |  |  |  |  |  | Table E2, col t-statistic, row Platform Restriction Scenario |
| T3 | T3 | C3 | Self-reported effort | Platform vs Nationwide Restriction |  | main | ✓ |  |  |  |  |  | 0.02 | Table E2, col t-statistic, row Platform Restriction Scenario |
| T3 | C3 |  | Self-reported friendliness | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table E1, col Mean, row A Positivity |
| T3 | T3 | C3 | Self-reported friendliness | Full sample |  | main | ✓ |  |  |  | 0.38 |  | <0.001 | Table E1, col Mean, row A Positivity |
| T3 | C3 |  | Self-reported friendliness | Platform Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row Platform Restriction Scenario |
| T3 | T3 | C3 | Self-reported friendliness | Platform Restriction Scenario |  | main | ✓ |  |  |  | 0.35 |  |  | Table E2, col Mean, row Platform Restriction Scenario |
| T3 | C3 |  | Self-reported friendliness | Full/Nationwide Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row Full/Nationwide Restriction Scenario |
| T3 | T3 | C3 | Self-reported friendliness | Full/Nationwide Restriction Scenario |  | main | ✓ |  |  |  | 0.40 |  |  | Table E2, col Mean, row Full/Nationwide Restriction Scenario |
| T3 | C3 |  | Self-reported friendliness | Platform vs Nationwide Restriction |  | reference | ✓ |  |  |  |  |  |  | Table E2, col t-statistic, row Platform Restriction Scenario |
| T3 | T3 | C3 | Self-reported friendliness | Platform vs Nationwide Restriction |  | main | ✓ |  |  |  |  |  | 0.222 | Table E2, col t-statistic, row Platform Restriction Scenario |
| T3 | C3 |  | Self-reported depth of knowledge | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table E1, col Mean, row A Complexity |
| T3 | T3 | C3 | Self-reported depth of knowledge | Full sample |  | main | ✓ |  |  |  | 0.11 |  | 0.005 | Table E1, col Mean, row A Complexity |
| T3 | C3 |  | Self-reported depth of knowledge | Platform Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row Platform Restriction Scenario |
| T3 | T3 | C3 | Self-reported depth of knowledge | Platform Restriction Scenario |  | main | ✓ |  |  |  | 0.10 |  |  | Table E2, col Mean, row Platform Restriction Scenario |
| T3 | C3 |  | Self-reported depth of knowledge | Full/Nationwide Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row Full/Nationwide Restriction Scenario |
| T3 | T3 | C3 | Self-reported depth of knowledge | Full/Nationwide Restriction Scenario |  | main | ✓ |  |  |  | 0.12 |  |  | Table E2, col Mean, row Full/Nationwide Restriction Scenario |
| T3 | C3 |  | Self-reported depth of knowledge | Platform vs Nationwide Restriction |  | reference | ✓ |  |  |  |  |  |  | Table E2, col t-statistic, row Platform Restriction Scenario |
| T3 | T3 | C3 | Self-reported depth of knowledge | Platform vs Nationwide Restriction |  | main | ✓ |  |  |  |  |  | 0.392 | Table E2, col t-statistic, row Platform Restriction Scenario |

### Checks: 4 failing, 110 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `tasks[0].results[23].effect:effect_value` number_not_in_quote: effect_value = -4.54e-05 does not appear in its quote
- **fail** `estimates[est_T1_APositivity_Cred_T5]` source_cell_mismatch: effect 4.54e-05 is not printed in the cited cell “4.54e-5” (Table 5, row “Credibility*Treatment”, column “APositivity”)
- **fail** `estimates[est_T1_APositivity_Cred_T5]` effect_reported_mismatch: effect_value 4.54e-05 is not in effect_reported “4.54e-5”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 691394 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 11.32 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.7048 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 1.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 2.707 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.4468 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.0513 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 691394 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.0004 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.0004 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 3.72e-05 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 691394 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.136 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.042 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.177 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.0044 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 15902062 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 15298473 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.0025 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 15298473 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.0029 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 15298473 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.0004 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 15298473 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.0017 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 12463631 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 11957631 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.0436 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 11957631 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.0406 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 11957631 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.0055 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 11957631 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 1955437 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 6 of 6; outcomes 14 of 14
- estimands: 52 in both runs, 0 only here, 0 only in r2
- estimates: 58 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 11/12, arms 48/48
- design cells over 0 runs and the primary: 69 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('online_platform_data',) by 2 of 3 readings; also ('experimental_data', 'online_platform_data') (1)
- `study.incentivized`: 'no' by 2 of 3 readings; also not_stated (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[0].task_label`: 'programming' by 2 of 3 readings; also problem_solving_reasoning (1)
- `tasks[2].task_label`: 'writing' by 2 of 3 readings; also other (1)
