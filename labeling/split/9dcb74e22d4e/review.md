# Split extraction, a trial — Unraveling the Impact: An Empirical Investigation of ChatGPT’s Exclusion from Stack Overflow (9dcb74e22d4e)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 108,824 input and 83,552 output tokens, about $1.22. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Stack Overflow ChatGPT Restriction | Users on Stack Overflow (ChatGPT restricted) compared to AskProgramming subreddit (ChatGPT allowed) regarding linguistic characteristics, perceived quality, and posting frequency. | Users of Stack Overflow and AskProgramming subreddit. | p. 2 ✓ “We collect data from Stack Overflow and the AskProgramming community on Reddit, a comparable platform that has not implemented such a restriction, from October 1, 2022, to March 5, 2023.” |
| T2 | Italy ChatGPT Ban | Users on r/Italy (ChatGPT restricted) compared to r/France (ChatGPT allowed) regarding linguistic characteristics and frequency of posts and comments. | Users of r/Italy and r/France subreddits for the calendar year 2023. | p. 4 ✓ “We compare r/Italy (treatment group) activity with that on r/France (control group), two national subreddits.” |
| T3 | Scenario-based Experiment | Participants imagined answering a question on a forum where generative AI is either allowed or prohibited, and indicated how it would affect their effort, friendliness, and depth of knowledge. | 440 participants on Prolific. | p. 4 ✓ “we conducted a scenario-based experiment with 440 participants to provide direct evidence that contributors genuinely increase their effort, positivity, and knowledge depth when AI-generated content is restricted” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_after | Stack Overflow | Restriction on the use of ChatGPT. | Stack Overflow users. |  |  | p. 2 ✓ “Stack Overflow, one of the most popular online Q&A platforms, announced the restriction on the use of ChatGPT on its platform on December 5, 2022.” |
| T1 | T1 |  |  | AskProgramming | Allowed to use ChatGPT. | AskProgramming subreddit users. |  |  | p. 2 ✓ “the AskProgramming community on Reddit, a comparable platform that has not implemented such a restriction” |
| C2 | T2 | yes | no_ai_after | r/Italy | Nationwide restriction on ChatGPT. | r/Italy users. |  |  | p. 21 ✓ “On March 31, 2023, Italy implemented a nationwide restriction on ChatGPT, citing concerns over data privacy and user consent.” |
| T2 | T2 |  |  | r/France | Allowed to access ChatGPT. | r/France users. |  |  | p. 22 ✓ “Italian users were officially restricted from accessing ChatGPT, while no such restriction existed in other comparable European contexts such as France.” |
| C3 | T3 | yes | no_ai_after | Prohibited from using AI | Scenario where use of generative AI is prohibited. | Prolific participants. | 440 | p. 4 ✓ “we conducted a scenario-based experiment with 440 participants” | p. 36 ✓ “after the forum prohibits the use of generative AI” |
| T3 | T3 |  |  | Allowed to use AI | Scenario where use of generative AI is allowed. | Prolific participants. | 440 | p. 4 ✓ “we conducted a scenario-based experiment with 440 participants” | p. 36 ✓ “Consider the same forum in both situations: 1) when the use of generative AI is allowed and 2) when it is not.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Number of words in questions | words | neutral | performance | other | productivity_time | worker | Count of words in the question, excluding embedded code. | p. 9 ✓ “We define Q_Words_ikt and A_Words_ikt to measure the number of words in the questions and answers, respectively” |
| O2 | Number of words in answers | words | neutral | performance | other | productivity_time | worker | Count of words in the answer, excluding embedded code. | p. 9 ✓ “These measures are computed after excluding any embedded code, focusing solely on the explanatory and descriptive language” |
| O3 | Positivity of questions | score | up | performance | rating | productivity_quality | output | Polarity measured by the TextBlob sentiment analysis tool. | p. 10 ✓ “polarity of the content using the TextBlob package and rescaled to [0,1] for ease of interpretation” |
| O4 | Positivity of answers | score | up | performance | rating | productivity_quality | output | Polarity measured by the TextBlob sentiment analysis tool. | p. 10 ✓ “Variables Q_Positivity_ikt and A_Positivity_ikt measure the polarity of questions or answers k” |
| O5 | Lexical complexity of questions | Flesch-Kincaid score | up | performance | rating | productivity_quality | output | Calculated using the Flesch-Kincaid readability formula. | p. 10 ✓ “use the Flesch-Kincaid score to quantify the lexical complexity of the text, where a higher score indicates a more complex text.” |
| O6 | Lexical complexity of answers | Flesch-Kincaid score | up | performance | rating | productivity_quality | output | Calculated using the Flesch-Kincaid readability formula. | p. 10 ✓ “We define Q_Complexity_ikt and A_Complexity_ikt for questions and answers, respectively, where i is the individual” |
| O7 | Net votes received by answers | votes | up | performance | rating | productivity_quality | output | The net difference between upvotes and downvotes given by users. | p. 10 ✓ “express their evaluation of the usefulness of answers by upvoting or downvoting them. We use this voting score to define A_Votes_ikt” |
| O8 | Weekly question frequency | posts per week | neutral | performance | output_count | productivity_time | worker | Count of questions posted by a given user per week. | p. 16 ✓ “weekly question or answer frequency calculated by counting the number of questions or answers created by contributor i in week t.” |
| O9 | Weekly answer frequency | posts per week | neutral | performance | output_count | productivity_time | worker | Count of answers posted by a given user per week. | p. 16 ✓ “number of questions or answers created by contributor i in week t.” |
| O10 | High-quality answer frequency | posts per week | up | performance | output_count | productivity_time | worker | Count of answers in the top 10% of the vote distribution posted by a user per week. | p. 18 ✓ “classified answers into high-quality and low-quality bins, defined as the top 10% and bottom 10% of the vote distribution, respectively.” |
| O11 | Low-quality answer frequency | posts per week | down | performance | output_count | productivity_time | worker | Count of answers in the bottom 10% of the vote distribution posted by a user per week. | p. 18 ✓ “bottom 10% of the vote distribution, respectively. We then repeated our DID analysis of answer frequency separately for these two groups.” |
| O12 | First-time question contributors | users | neutral | behaviour |  | adoption_usage | worker | Count of users who post a question on the platform for the first time. | p. 19 ✓ “each observation is the number of users who post questions or answers for the first time.” |
| O13 | First-time answer contributors | users | neutral | behaviour |  | adoption_usage | worker | Count of users who post an answer on the platform for the first time. | p. 19 ✓ “time-series dataset where each observation is the number of users who post questions or answers for the first time.” |
| O14 | Effort invested (answer length) | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported change in effort on a scale from -2 to +2. | p. 36 ✓ “indicate how it would affect the effort they invest, the level of friendliness of their response, and the depth of knowledge” |
| O15 | Friendliness (positive tone) | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported change in friendliness on a scale from -2 to +2. | p. 36 ✓ “friendliness as a proxy for positive tone, and depth of knowledge as a proxy for answer complexity” |
| O16 | Depth of knowledge (answer complexity) | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported change in depth of knowledge on a scale from -2 to +2. | p. 36 ✓ “depth of knowledge as a proxy for answer complexity, as these constructs more naturally reflect how participants would describe” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in questions | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in answers | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of questions | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of answers | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 3 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of questions | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of answers | p. 13 ✓ “The results of regression Equation 1 are in Table 3.” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 3, Table D5 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Net votes received by answers | p. 23 ✓ “We re-estimate our main model for answer votes with and without this additional control. The results are reported in Table D5” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 8 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly question frequency | p. 18 ✓ “The results, reported in Table 8, show that the coefficient on the number of words is positive, indicating that users who write longer posts also tend to post more frequently” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 8 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly answer frequency | p. 18 ✓ “The results, reported in Table 8, show that the coefficient on the number of words is positive, indicating that users who write longer posts also tend to post more frequently” |
| E10 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 7 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on High-quality answer frequency | p. 17 ✓ “The results in Table 7 show that the decline in answer frequency following the ChatGPT restriction is statistically similar across both high-quality and low-quality answers.” |
| E11 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 7 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Low-quality answer frequency | p. 17 ✓ “The results in Table 7 show that the decline in answer frequency following the ChatGPT restriction is statistically similar across both high-quality and low-quality answers.” |
| E12 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 9 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on First-time question contributors | p. 19 ✓ “The results of this analysis are in Table 9. The coefficients for Treatment Dummy in Columns 1 and 2 show that the restriction of ChatGPT on Stack Overflow resulted in lowering” |
| E13 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 9 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on First-time answer contributors | p. 19 ✓ “The results of this analysis are in Table 9. The coefficients for Treatment Dummy in Columns 1 and 2 show that the restriction of ChatGPT on Stack Overflow resulted in lowering” |
| E14 | T1 | T1 vs C | O1 | higher platform experience vs lower platform experience |  | interaction |  | Table 4 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in questions, for higher platform experience vs lower platform experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| E15 | T1 | T1 vs C | O2 | higher platform experience vs lower platform experience |  | interaction |  | Table 4 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in answers, for higher platform experience vs lower platform experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| E16 | T1 | T1 vs C | O3 | higher platform experience vs lower platform experience |  | interaction |  | Table 4 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of questions, for higher platform experience vs lower platform experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| E17 | T1 | T1 vs C | O4 | higher platform experience vs lower platform experience |  | interaction |  | Table 4 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of answers, for higher platform experience vs lower platform experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| E18 | T1 | T1 vs C | O5 | higher platform experience vs lower platform experience |  | interaction |  | Table 4 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of questions, for higher platform experience vs lower platform experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| E19 | T1 | T1 vs C | O6 | higher platform experience vs lower platform experience |  | interaction |  | Table 4 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of answers, for higher platform experience vs lower platform experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| E20 | T1 | T1 vs C | O7 | higher platform experience vs lower platform experience |  | interaction |  | Table 4 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Net votes received by answers, for higher platform experience vs lower platform experience | p. 15 ✓ “The outcomes of Equation 3 pertaining to users’ platform experience can be found in Table 4.” |
| E21 | T1 | T1 vs C | O8 | higher platform experience vs lower platform experience |  | interaction |  | Table 6 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly question frequency, for higher platform experience vs lower platform experience | p. 16 ✓ “The results of Equation 4 corresponding to the user experience are in Table 6.” |
| E22 | T1 | T1 vs C | O9 | higher platform experience vs lower platform experience |  | interaction |  | Table 6 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly answer frequency, for higher platform experience vs lower platform experience | p. 16 ✓ “The results of Equation 4 corresponding to the user experience are in Table 6.” |
| E23 | T1 | T1 vs C | O1 | higher credibility vs lower credibility |  | interaction |  | Table 5 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in questions, for higher credibility vs lower credibility | p. 15 ✓ “The findings pertaining to the heterogeneous treatment effects resulting from variations in user credibility are presented in Table 5.” |
| E24 | T1 | T1 vs C | O2 | higher credibility vs lower credibility |  | interaction |  | Table 5 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in answers, for higher credibility vs lower credibility | p. 15 ✓ “The findings pertaining to the heterogeneous treatment effects resulting from variations in user credibility are presented in Table 5.” |
| E25 | T1 | T1 vs C | O3 | higher credibility vs lower credibility |  | interaction |  | Table 5 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of questions, for higher credibility vs lower credibility | p. 15 ✓ “The findings pertaining to the heterogeneous treatment effects resulting from variations in user credibility are presented in Table 5.” |
| E26 | T1 | T1 vs C | O4 | higher credibility vs lower credibility |  | interaction |  | Table 5 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of answers, for higher credibility vs lower credibility | p. 15 ✓ “The findings pertaining to the heterogeneous treatment effects resulting from variations in user credibility are presented in Table 5.” |
| E27 | T1 | T1 vs C | O5 | higher credibility vs lower credibility |  | interaction |  | Table 5 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of questions, for higher credibility vs lower credibility | p. 15 ✓ “The findings pertaining to the heterogeneous treatment effects resulting from variations in user credibility are presented in Table 5.” |
| E28 | T1 | T1 vs C | O6 | higher credibility vs lower credibility |  | interaction |  | Table 5 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of answers, for higher credibility vs lower credibility | p. 15 ✓ “The findings pertaining to the heterogeneous treatment effects resulting from variations in user credibility are presented in Table 5.” |
| E29 | T1 | T1 vs C | O7 | higher credibility vs lower credibility |  | interaction |  | Table 5 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Net votes received by answers, for higher credibility vs lower credibility | p. 15 ✓ “The findings pertaining to the heterogeneous treatment effects resulting from variations in user credibility are presented in Table 5.” |
| E30 | T1 | T1 vs C | O8 | higher credibility vs lower credibility |  | interaction |  | Table D1 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly question frequency, for higher credibility vs lower credibility | p. 17 ✓ “Similar results are observed when we consider the reputation of the users. The corresponding results are in Table D1 of the appendix.” |
| E31 | T1 | T1 vs C | O9 | higher credibility vs lower credibility |  | interaction |  | Table D1 | In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly answer frequency, for higher credibility vs lower credibility | p. 17 ✓ “Similar results are observed when we consider the reputation of the users. The corresponding results are in Table D1 of the appendix.” |
| E32 | T2 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table D2 | In Italy ChatGPT Ban, r/France versus r/Italy on Number of words in questions | p. 21 ✓ “Table D2 shows that, consistent with our main findings, users wrote longer answers following the restriction” |
| E33 | T2 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table D2 | In Italy ChatGPT Ban, r/France versus r/Italy on Number of words in answers | p. 21 ✓ “Table D2 shows that, consistent with our main findings, users wrote longer answers following the restriction” |
| E34 | T2 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table D2 | In Italy ChatGPT Ban, r/France versus r/Italy on Positivity of questions | p. 21 ✓ “Table D2 shows that, consistent with our main findings, users wrote longer answers following the restriction (Column 2), and the sentiment of those answers became more positive” |
| E35 | T2 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table D2 | In Italy ChatGPT Ban, r/France versus r/Italy on Positivity of answers | p. 21 ✓ “Table D2 shows that, consistent with our main findings, users wrote longer answers following the restriction (Column 2), and the sentiment of those answers became more positive” |
| E36 | T2 | T2 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Table D3 | In Italy ChatGPT Ban, r/France versus r/Italy on Lexical complexity of questions | p. 22 ✓ “In Table D3, we find that the linguistic complexity of answers posted in r/Italy increased relative to those in r/France after the restriction” |
| E37 | T2 | T2 vs C2 | O6 | full sample |  | ai_vs_no_ai |  | Table D3 | In Italy ChatGPT Ban, r/France versus r/Italy on Lexical complexity of answers | p. 22 ✓ “In Table D3, we find that the linguistic complexity of answers posted in r/Italy increased relative to those in r/France after the restriction” |
| E38 | T2 | T2 vs C2 | O7 | full sample |  | ai_vs_no_ai |  | Table D3 | In Italy ChatGPT Ban, r/France versus r/Italy on Net votes received by answers | p. 22 ✓ “Also, the net votes of answers increased post-restriction (Column 3), again consistent with the main analysis.” |
| E39 | T2 | T2 vs C2 | O8 | full sample |  | ai_vs_no_ai |  | Table D4 | In Italy ChatGPT Ban, r/France versus r/Italy on Weekly question frequency | p. 22 ✓ “Table D4 reports the impact on posting frequency.” |
| E40 | T2 | T2 vs C2 | O9 | full sample |  | ai_vs_no_ai |  | Table D4 | In Italy ChatGPT Ban, r/France versus r/Italy on Weekly answer frequency | p. 22 ✓ “Table D4 reports the impact on posting frequency.” |
| E41 | T3 | T3 vs C3 | O14 | full sample |  | ai_vs_no_ai |  | Table E1 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Effort invested (answer length) | p. 35 ✓ “The results, presented in Table E1, show that across both scenarios, participants reported they would invest more effort in their responses” |
| E42 | T3 | T3 vs C3 | O15 | full sample |  | ai_vs_no_ai |  | Table E1 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Friendliness (positive tone) | p. 35 ✓ “The results, presented in Table E1, show that across both scenarios, participants reported they would invest more effort in their responses, write answers that are more positive in tone” |
| E43 | T3 | T3 vs C3 | O16 | full sample |  | ai_vs_no_ai |  | Table E1 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Depth of knowledge (answer complexity) | p. 35 ✓ “The results, presented in Table E1, show that across both scenarios, participants reported they would invest more effort in their responses, write answers that are more positive in tone and demonstrate greater depth of knowledge” |
| E44 | T3 | T3 vs C3 | O14 | Platform Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Effort invested (answer length), for Platform Restriction Scenario | p. 35 ✓ “The results are presented in Table E2 in which the ”Effect” column summarizes whether the two restriction scenarios produce differences only in effect size (”Magnitude”)” |
| E45 | T3 | T3 vs C3 | O15 | Platform Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Friendliness (positive tone), for Platform Restriction Scenario | p. 35 ✓ “The results are presented in Table E2 in which the ”Effect” column summarizes whether the two restriction scenarios produce differences only in effect size (”Magnitude”)” |
| E46 | T3 | T3 vs C3 | O16 | Platform Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Depth of knowledge (answer complexity), for Platform Restriction Scenario | p. 35 ✓ “The results are presented in Table E2 in which the ”Effect” column summarizes whether the two restriction scenarios produce differences only in effect size (”Magnitude”)” |
| E47 | T3 | T3 vs C3 | O14 | Full/Nationwide Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Effort invested (answer length), for Full/Nationwide Restriction Scenario | p. 35 ✓ “The results are presented in Table E2 in which the ”Effect” column summarizes whether the two restriction scenarios produce differences only in effect size (”Magnitude”)” |
| E48 | T3 | T3 vs C3 | O15 | Full/Nationwide Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Friendliness (positive tone), for Full/Nationwide Restriction Scenario | p. 35 ✓ “The results are presented in Table E2 in which the ”Effect” column summarizes whether the two restriction scenarios produce differences only in effect size (”Magnitude”)” |
| E49 | T3 | T3 vs C3 | O16 | Full/Nationwide Restriction Scenario |  | ai_vs_no_ai |  | Table E2 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Depth of knowledge (answer complexity), for Full/Nationwide Restriction Scenario | p. 35 ✓ “The results are presented in Table E2 in which the ”Effect” column summarizes whether the two restriction scenarios produce differences only in effect size (”Magnitude”)” |
| E50 | T3 | T3 vs C3 | O14 | Platform Restriction Scenario vs Full/Nationwide Restriction Scenario |  | interaction |  | Table E2 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Effort invested (answer length), for Platform Restriction Scenario vs Full/Nationwide Restriction Scenario | p. 35 ✓ “The results are presented in Table E2 in which the ”Effect” column summarizes whether the two restriction scenarios produce differences only in effect size (”Magnitude”)” |
| E51 | T3 | T3 vs C3 | O15 | Platform Restriction Scenario vs Full/Nationwide Restriction Scenario |  | interaction |  | Table E2 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Friendliness (positive tone), for Platform Restriction Scenario vs Full/Nationwide Restriction Scenario | p. 35 ✓ “The results are presented in Table E2 in which the ”Effect” column summarizes whether the two restriction scenarios produce differences only in effect size (”Magnitude”)” |
| E52 | T3 | T3 vs C3 | O16 | Platform Restriction Scenario vs Full/Nationwide Restriction Scenario |  | interaction |  | Table E2 | In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Depth of knowledge (answer complexity), for Platform Restriction Scenario vs Full/Nationwide Restriction Scenario | p. 35 ✓ “The results are presented in Table E2 in which the ”Effect” column summarizes whether the two restriction scenarios produce differences only in effect size (”Magnitude”)” |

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

### E1 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in questions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 3, col Q Words, row Treatment | Difference-in-differences regression with individual and day fixed effects |  | 212.194 |  |  |  |  | 691394 | 7.159 | 7.159 | difference_in_differences | words | 11.32 |  |  |  |  | individual | p. 14 ✓ “7.159” |  |

*Why E1_main is the main estimate:* This is the main specification for the textual characteristics presented in the results section.

### E2 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in answers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 3, col A Words, row Treatment | Difference-in-differences regression with individual and day fixed effects |  | 121.276 |  |  |  |  | 541897 | 6.363** | 6.363 | difference_in_differences | words | 2.707 |  |  |  |  | individual | p. 14 ✓ “6.363**” |  |

*Why E2_main is the main estimate:* This is the main specification for the textual characteristics presented in the results section.

### E3 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of questions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 3, col Q Positivity, row Treatment | Difference-in-differences regression with individual and day fixed effects |  | 0.079 |  |  |  |  | 691394 | 0.017 | 0.017 | difference_in_differences | score | 0.019 |  |  |  |  | individual | p. 14 ✓ “0.017” |  |

*Why E3_main is the main estimate:* This is the main specification for the textual characteristics presented in the results section.

### E4 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of answers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 3, col A Positivity, row Treatment | Difference-in-differences regression with individual and day fixed effects |  | 0.079 |  |  |  |  | 541897 | 0.013** | 0.013 | difference_in_differences | score | 0.006 |  |  |  |  | individual | p. 14 ✓ “0.013**” |  |

*Why E4_main is the main estimate:* This is the main specification for the textual characteristics presented in the results section.

### E5 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of questions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 3, col Q Complexity, row Treatment | Difference-in-differences regression with individual and day fixed effects |  | 3.069 |  |  |  |  | 691394 | 0.082 | 0.082 | difference_in_differences | Flesch-Kincaid score | 0.136 |  |  |  |  | individual | p. 14 ✓ “0.082” |  |

*Why E5_main is the main estimate:* This is the main specification for the textual characteristics presented in the results section.

### E6 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of answers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 3, col A Complexity, row Treatment | Difference-in-differences regression with individual and day fixed effects |  | 2.53 |  |  |  |  | 541897 | 0.0914** | 0.0914 | difference_in_differences | Flesch-Kincaid score | 0.042 |  |  |  |  | individual | p. 14 ✓ “0.0914**” |  |

*Why E6_main is the main estimate:* This is the main specification for the textual characteristics presented in the results section.

### E7 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Net votes received by answers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 3, col A Votes, row Treatment | Difference-in-differences regression with individual and day fixed effects |  | 0.727 |  |  |  |  | 541897 | 0.398** | 0.398 | difference_in_differences | votes | 0.177 |  |  |  |  | individual | p. 14 ✓ “0.398**” |  |
| E7_robustness_1 | robustness | Table D5, col A Votes (Control), row Treatment | Difference-in-differences regression without Code Presence |  | 0.727 |  |  |  |  | 541897 | 0.398** | 0.398 | difference_in_differences | votes | 0.177 |  |  |  |  | individual | p. 34 ✓ “0.398**” |  |
| E7_robustness_2 | robustness | Table D5, col A Votes, row Treatment | Difference-in-differences regression with Code Presence |  | 0.727 |  |  |  |  | 541897 | 0.398** | 0.398 | difference_in_differences | votes | 0.177 |  |  |  |  | individual | p. 34 ✓ “0.398**” |  |

*Why E7_main is the main estimate:* This is the main specification for the textual characteristics presented in the results section.

### E8 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly question frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 8, col Weekly Question Frequency, row Treatment | Difference-in-differences regression with individual and week fixed effects, controlling for length |  |  |  |  |  |  | 15902062 | -0.0144* | -0.0144 | difference_in_differences | posts per week | 0.008 |  |  |  |  | individual | p. 19 ✓ “-0.0144*” |  |

*Why E8_main is the main estimate:* The only table presenting the unconditional main effect for full sample weekly frequencies is Table 8.

### E9 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly answer frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 8, col Weekly Answer Frequency, row Treatment | Difference-in-differences regression with individual and week fixed effects, controlling for length |  |  |  |  |  |  | 12463631 | -1.155*** | -1.155 | difference_in_differences | posts per week | 0.4056 |  |  |  |  | individual | p. 19 ✓ “-1.155***” |  |

*Why E9_main is the main estimate:* The only table presenting the unconditional main effect for full sample weekly frequencies is Table 8.

### E10 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on High-quality answer frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 7, col High-Quality Answer Frequency, row Treatment | Difference-in-differences regression with individual and week fixed effects |  |  |  |  |  |  | 1955437 | -0.0853** | -0.0853 | difference_in_differences | posts per week | 0.0393 |  |  |  |  | individual | p. 19 ✓ “-0.0853**” |  |

*Why E10_main is the main estimate:* Results for mechanism exploration by separating answers into high- and low-quality groups.

### E11 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Low-quality answer frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 7, col Low-Quality Answer Frequency, row Treatment | Difference-in-differences regression with individual and week fixed effects |  |  |  |  |  |  | 1601237 | -0.0946*** | -0.0946 | difference_in_differences | posts per week | 0.0184 |  |  |  |  | individual | p. 19 ✓ “-0.0946***” |  |

*Why E11_main is the main estimate:* Results for mechanism exploration by separating answers into high- and low-quality groups.

### E12 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on First-time question contributors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 9, col Questions, row Treatment Dummy | ARMAX model on time series data |  |  |  |  |  |  | 400934 | -688.68*** | -688.68 | other | users | 131.51 |  |  |  |  |  | p. 20 ✓ “-688.68***” |  |

*Why E12_main is the main estimate:* Main table testing impact on new contributors.

### E13 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on First-time answer contributors

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 9, col Answers, row Treatment Dummy | ARMAX model on time series data |  |  |  |  |  |  | 130386 | -210.78* | -210.78 | other | users | 26.05 |  |  |  |  |  | p. 20 ✓ “-210.78*” |  |

*Why E13_main is the main estimate:* Main table testing impact on new contributors.

### E14 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in questions, for higher platform experience vs lower platform experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 4, col Q Words, row Experience*Treatment | Triple difference-in-differences regression interacting treatment with user experience |  |  |  |  |  |  | 665151 | -0.0649 | -0.0649 | interaction | words | 0.7048 |  |  |  |  | individual | p. 16 ✓ “-0.0649” |  |

*Why E14_main is the main estimate:* Main triple DID table for user experience heterogeneity.

### E15 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in answers, for higher platform experience vs lower platform experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 4, col A Words, row Experience*Treatment | Triple difference-in-differences regression interacting treatment with user experience |  |  |  |  |  |  | 519908 | 0.1272 | 0.1272 | interaction | words | 0.4468 |  |  |  |  | individual | p. 16 ✓ “0.1272” |  |

*Why E15_main is the main estimate:* Main triple DID table for user experience heterogeneity.

### E16 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of questions, for higher platform experience vs lower platform experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 4, col Q Positivity, row Experience*Treatment | Triple difference-in-differences regression interacting treatment with user experience |  |  |  |  |  |  | 665151 | -0.0003 | -0.0003 | interaction | score | 0.0004 |  |  |  |  | individual | p. 16 ✓ “-0.0003” |  |

*Why E16_main is the main estimate:* Main triple DID table for user experience heterogeneity.

### E17 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of answers, for higher platform experience vs lower platform experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table 4, col APositivity, row Experience*Treatment | Triple difference-in-differences regression interacting treatment with user experience |  |  |  |  |  |  | 519908 | -0.0006 | -0.0006 | interaction | score | 0.0004 |  |  |  |  | individual | p. 16 ✓ “-0.0006” |  |

*Why E17_main is the main estimate:* Main triple DID table for user experience heterogeneity.

### E18 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of questions, for higher platform experience vs lower platform experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table 4, col Q Complexity, row Experience*Treatment | Triple difference-in-differences regression interacting treatment with user experience |  |  |  |  |  |  | 665151 | -0.001 | -0.001 | interaction | Flesch-Kincaid score | 0.009 |  |  |  |  | individual | p. 16 ✓ “-0.001” |  |

*Why E18_main is the main estimate:* Main triple DID table for user experience heterogeneity.

### E19 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of answers, for higher platform experience vs lower platform experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table 4, col AComplexity, row Experience*Treatment | Triple difference-in-differences regression interacting treatment with user experience |  |  |  |  |  |  | 519908 | 0.001 | 0.001 | interaction | Flesch-Kincaid score | 0.007 |  |  |  |  | individual | p. 16 ✓ “0.001” |  |

*Why E19_main is the main estimate:* Main triple DID table for user experience heterogeneity.

### E20 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Net votes received by answers, for higher platform experience vs lower platform experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 4, col AVotes, row Experience*Treatment | Triple difference-in-differences regression interacting treatment with user experience |  |  |  |  |  |  | 519908 | 0.0023 | 0.0023 | interaction | votes | 0.0044 |  |  |  |  | individual | p. 16 ✓ “0.0023” |  |

*Why E20_main is the main estimate:* Main triple DID table for user experience heterogeneity.

### E21 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly question frequency, for higher platform experience vs lower platform experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table 6, col Weekly Question Frequency, row Experience*Treatment | Triple difference-in-differences regression interacting treatment with user experience |  |  |  |  |  |  | 15298473 | 0.0001 | 0.0001 | interaction | posts per week | 0.0004 |  |  |  |  | individual | p. 18 ✓ “0.0001” |  |

*Why E21_main is the main estimate:* Main triple DID table for user experience on weekly frequency.

### E22 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly answer frequency, for higher platform experience vs lower platform experience

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table 6, col Weekly Answer Frequency, row Experience*Treatment | Triple difference-in-differences regression interacting treatment with user experience |  |  |  |  |  |  | 11957631 | -0.0112** | -0.0112 | interaction | posts per week | 0.0055 |  |  |  |  | individual | p. 18 ✓ “-0.0112**” |  |

*Why E22_main is the main estimate:* Main triple DID table for user experience on weekly frequency.

### E23 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in questions, for higher credibility vs lower credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 5, col Q Words, row Credibility*Treatment | Triple difference-in-differences regression interacting treatment with user credibility |  |  |  |  |  |  | 665151 | -2.469** | -2.469 | interaction | words | 1.24 |  |  |  |  | individual | p. 17 ✓ “-2.469**” |  |

*Why E23_main is the main estimate:* Main triple DID table for user credibility heterogeneity.

### E24 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Number of words in answers, for higher credibility vs lower credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table 5, col A Words, row Credibility*Treatment | Triple difference-in-differences regression interacting treatment with user credibility |  |  |  |  |  |  | 519908 | 0.0537 | 0.0537 | interaction | words | 0.0513 |  |  |  |  | individual | p. 17 ✓ “0.0537” |  |

*Why E24_main is the main estimate:* Main triple DID table for user credibility heterogeneity.

### E25 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of questions, for higher credibility vs lower credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table 5, col Q Positivity, row Credibility*Treatment | Triple difference-in-differences regression interacting treatment with user credibility |  |  |  |  |  |  | 665151 | 0.0003 | 0.0003 | interaction | score | 0.0008 |  |  |  |  | individual | p. 17 ✓ “0.0003” |  |

*Why E25_main is the main estimate:* Main triple DID table for user credibility heterogeneity.

### E26 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Positivity of answers, for higher credibility vs lower credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table 5, col APositivity, row Credibility*Treatment | Triple difference-in-differences regression interacting treatment with user credibility |  |  |  |  |  |  | 519908 | 4.54e-5 | 4.54e-05 | interaction | score | 3.72e-05 |  |  |  |  | individual | p. 17 ✓ “4.54e-5” |  |

*Why E26_main is the main estimate:* Main triple DID table for user credibility heterogeneity.

### E27 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of questions, for higher credibility vs lower credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table 5, col Q Complexity, row Credibility*Treatment | Triple difference-in-differences regression interacting treatment with user credibility |  |  |  |  |  |  | 665151 | -0.027* | -0.027 | interaction | Flesch-Kincaid score | 0.015 |  |  |  |  | individual | p. 17 ✓ “-0.027*” |  |

*Why E27_main is the main estimate:* Main triple DID table for user credibility heterogeneity.

### E28 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Lexical complexity of answers, for higher credibility vs lower credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table 5, col AComplexity, row Credibility*Treatment | Triple difference-in-differences regression interacting treatment with user credibility |  |  |  |  |  |  | 519908 | 0.001 | 0.001 | interaction | Flesch-Kincaid score | 0.001 |  |  |  |  | individual | p. 17 ✓ “0.001” |  |

*Why E28_main is the main estimate:* Main triple DID table for user credibility heterogeneity.

### E29 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Net votes received by answers, for higher credibility vs lower credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table 5, col AVotes, row Credibility*Treatment | Triple difference-in-differences regression interacting treatment with user credibility |  |  |  |  |  |  | 519908 | 0.0006 | 0.0006 | interaction | votes | 0.0007 |  |  |  |  | individual | p. 17 ✓ “0.0006” |  |

*Why E29_main is the main estimate:* Main triple DID table for user credibility heterogeneity.

### E30 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly question frequency, for higher credibility vs lower credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table D1, col Weekly Question Frequency, row Reputation*Treatment | Triple difference-in-differences regression interacting treatment with user credibility |  |  |  |  |  |  | 15298473 | -0.0007 | -0.0007 | interaction | posts per week | 0.0017 |  |  |  |  | individual | p. 33 ✓ “-0.0007” |  |

*Why E30_main is the main estimate:* Main triple DID table for user credibility on weekly frequency.

### E31 — In Stack Overflow ChatGPT Restriction, AskProgramming versus Stack Overflow on Weekly answer frequency, for higher credibility vs lower credibility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table D1, col Weekly Answer Frequency, row Reputation*Treatment | Triple difference-in-differences regression interacting treatment with user credibility |  |  |  |  |  |  | 11957631 | -0.0053*** | -0.0053 | interaction | posts per week | 0.001 |  |  |  |  | individual | p. 33 ✓ “-0.0053***” |  |

*Why E31_main is the main estimate:* Main triple DID table for user credibility on weekly frequency.

### E32 — In Italy ChatGPT Ban, r/France versus r/Italy on Number of words in questions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Table D2, col Q Words, row Treatment | Difference-in-differences regression comparing r/Italy and r/France |  |  |  |  |  |  | 2068 | 29.1955 | 29.1955 | difference_in_differences | words | 44.4681 |  |  |  |  | individual | p. 33 ✓ “29.1955” |  |

*Why E32_main is the main estimate:* This is the main specification for the robustness analysis using the ChatGPT ban in Italy.

### E33 — In Italy ChatGPT Ban, r/France versus r/Italy on Number of words in answers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Table D2, col A Words, row Treatment | Difference-in-differences regression comparing r/Italy and r/France |  |  |  |  |  |  | 877220 | 0.3675*** | 0.3675 | difference_in_differences | words | 0.1191 |  |  |  |  | individual | p. 33 ✓ “0.3675***” |  |

*Why E33_main is the main estimate:* This is the main specification for the robustness analysis using the ChatGPT ban in Italy.

### E34 — In Italy ChatGPT Ban, r/France versus r/Italy on Positivity of questions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Table D2, col Q Positivity, row Treatment | Difference-in-differences regression comparing r/Italy and r/France |  |  |  |  |  |  | 2068 | 0.0339 | 0.0339 | difference_in_differences | score | 0.0931 |  |  |  |  | individual | p. 33 ✓ “0.0339” |  |

*Why E34_main is the main estimate:* This is the main specification for the robustness analysis using the ChatGPT ban in Italy.

### E35 — In Italy ChatGPT Ban, r/France versus r/Italy on Positivity of answers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Table D2, col A Positivity, row Treatment | Difference-in-differences regression comparing r/Italy and r/France |  |  |  |  |  |  | 877220 | 0.0266*** | 0.0266 | difference_in_differences | score | 0.0067 |  |  |  |  | individual | p. 33 ✓ “0.0266***” |  |

*Why E35_main is the main estimate:* This is the main specification for the robustness analysis using the ChatGPT ban in Italy.

### E36 — In Italy ChatGPT Ban, r/France versus r/Italy on Lexical complexity of questions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Table D3, col Q Complexity, row Treatment | Difference-in-differences regression comparing r/Italy and r/France |  |  |  |  |  |  | 2068 | -1.2853 | -1.2853 | difference_in_differences | Flesch-Kincaid score | 0.7826 |  |  |  |  | individual | p. 33 ✓ “-1.2853” |  |

*Why E36_main is the main estimate:* This is the main specification for the robustness analysis using the ChatGPT ban in Italy.

### E37 — In Italy ChatGPT Ban, r/France versus r/Italy on Lexical complexity of answers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | Table D3, col A Complexity, row Treatment | Difference-in-differences regression comparing r/Italy and r/France |  |  |  |  |  |  | 877220 | 0.2362** | 0.2362 | difference_in_differences | Flesch-Kincaid score | 0.1146 |  |  |  |  | individual | p. 33 ✓ “0.2362**” |  |

*Why E37_main is the main estimate:* This is the main specification for the robustness analysis using the ChatGPT ban in Italy.

### E38 — In Italy ChatGPT Ban, r/France versus r/Italy on Net votes received by answers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | Table D3, col A Votes, row Treatment | Difference-in-differences regression comparing r/Italy and r/France |  |  |  |  |  |  | 877220 | 0.8073*** | 0.8073 | difference_in_differences | votes | 0.2299 |  |  |  |  | individual | p. 33 ✓ “0.8073***” |  |

*Why E38_main is the main estimate:* This is the main specification for the robustness analysis using the ChatGPT ban in Italy.

### E39 — In Italy ChatGPT Ban, r/France versus r/Italy on Weekly question frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | Table D4, col Weekly Questions, row Treatment | Difference-in-differences regression comparing r/Italy and r/France |  |  |  |  |  |  | 4255 | -0.1066 | -0.1066 | difference_in_differences | posts per week | 0.1057 |  |  |  |  | individual | p. 34 ✓ “-0.1066” |  |

*Why E39_main is the main estimate:* This is the main specification for the robustness analysis using the ChatGPT ban in Italy.

### E40 — In Italy ChatGPT Ban, r/France versus r/Italy on Weekly answer frequency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | Table D4, col Weekly Answers, row Treatment | Difference-in-differences regression comparing r/Italy and r/France |  |  |  |  |  |  | 143463 | -1.1999*** | -1.1999 | difference_in_differences | posts per week | 0.1811 |  |  |  |  | individual | p. 34 ✓ “-1.1999***” |  |

*Why E40_main is the main estimate:* This is the main specification for the robustness analysis using the ChatGPT ban in Italy.

### E41 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Effort invested (answer length)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_main | main | Table E1, col Mean, row A Words | One-sample t-test testing self-reported change in effort |  |  |  |  |  |  | 440 | 0.62 | 0.62 | mean_difference | 5-point Likert scale |  |  |  | <0.001 | 16.249 |  | p. 35 ✓ “0.62” |  |

*Why E41_main is the main estimate:* Main table for the scenario experiment results pooling both scenarios.

### E42 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Friendliness (positive tone)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_main | main | Table E1, col Mean, row A Positivity | One-sample t-test testing self-reported change in friendliness |  |  |  |  |  |  | 440 | 0.38 | 0.38 | mean_difference | 5-point Likert scale |  |  |  | <0.001 | 10.585 |  | p. 35 ✓ “0.38” |  |

*Why E42_main is the main estimate:* Main table for the scenario experiment results pooling both scenarios.

### E43 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Depth of knowledge (answer complexity)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_main | main | Table E1, col Mean, row A Complexity | One-sample t-test testing self-reported change in depth of knowledge |  |  |  |  |  |  | 440 | 0.11 | 0.11 | mean_difference | 5-point Likert scale |  |  | 0.005 | 0.005 | 2.577 |  | p. 35 ✓ “0.11” |  |

*Why E43_main is the main estimate:* Main table for the scenario experiment results pooling both scenarios.

### E44 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Effort invested (answer length), for Platform Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_main | main | Table E2, col Mean, row A Words | Mean reported change for Platform Restriction Scenario |  |  |  |  |  |  | 220 | 0.53 | 0.53 | mean_difference | 5-point Likert scale |  |  |  |  |  |  | p. 36 ✓ “0.53” |  |

*Why E44_main is the main estimate:* Main table comparing experiment results across restriction scenarios.

### E45 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Friendliness (positive tone), for Platform Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_main | main | Table E2, col Mean, row A Positivity | Mean reported change for Platform Restriction Scenario |  |  |  |  |  |  | 220 | 0.35 | 0.35 | mean_difference | 5-point Likert scale |  |  |  |  |  |  | p. 36 ✓ “0.35” |  |

*Why E45_main is the main estimate:* Main table comparing experiment results across restriction scenarios.

### E46 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Depth of knowledge (answer complexity), for Platform Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_main | main | Table E2, col Mean, row A Complexity | Mean reported change for Platform Restriction Scenario |  |  |  |  |  |  | 220 | 0.10 | 0.1 | mean_difference | 5-point Likert scale |  |  |  |  |  |  | p. 36 ✓ “0.10” |  |

*Why E46_main is the main estimate:* Main table comparing experiment results across restriction scenarios.

### E47 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Effort invested (answer length), for Full/Nationwide Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_main | main | Table E2, col Mean, row A Words | Mean reported change for Full/Nationwide Restriction Scenario |  |  |  |  |  |  | 220 | 0.71 | 0.71 | mean_difference | 5-point Likert scale |  |  |  |  |  |  | p. 36 ✓ “0.71” |  |

*Why E47_main is the main estimate:* Main table comparing experiment results across restriction scenarios.

### E48 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Friendliness (positive tone), for Full/Nationwide Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_main | main | Table E2, col Mean, row A Positivity | Mean reported change for Full/Nationwide Restriction Scenario |  |  |  |  |  |  | 220 | 0.40 | 0.4 | mean_difference | 5-point Likert scale |  |  |  |  |  |  | p. 36 ✓ “0.40” |  |

*Why E48_main is the main estimate:* Main table comparing experiment results across restriction scenarios.

### E49 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Depth of knowledge (answer complexity), for Full/Nationwide Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_main | main | Table E2, col Mean, row A Complexity | Mean reported change for Full/Nationwide Restriction Scenario |  |  |  |  |  |  | 220 | 0.12 | 0.12 | mean_difference | 5-point Likert scale |  |  |  |  |  |  | p. 36 ✓ “0.12” |  |

*Why E49_main is the main estimate:* Main table comparing experiment results across restriction scenarios.

### E50 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Effort invested (answer length), for Platform Restriction Scenario vs Full/Nationwide Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_main | main | Table E2, col t-statistic, row A Words | Independent sample t-test comparing reported changes between scenarios |  |  |  |  |  |  | 440 |  |  | interaction | 5-point Likert scale |  |  | 0.02 | 0.020 | 2.333 |  | p. 36 ✓ “2.333” |  |

*Why E50_main is the main estimate:* Main table testing difference between scenarios.

### E51 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Friendliness (positive tone), for Platform Restriction Scenario vs Full/Nationwide Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_main | main | Table E2, col t-statistic, row A Positivity | Independent sample t-test comparing reported changes between scenarios |  |  |  |  |  |  | 440 |  |  | interaction | 5-point Likert scale |  |  | 0.222 | 0.222 | 0.765 |  | p. 36 ✓ “0.765” |  |

*Why E51_main is the main estimate:* Main table testing difference between scenarios.

### E52 — In Scenario-based Experiment, Allowed to use AI versus Prohibited from using AI on Depth of knowledge (answer complexity), for Platform Restriction Scenario vs Full/Nationwide Restriction Scenario

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_main | main | Table E2, col t-statistic, row A Complexity | Independent sample t-test comparing reported changes between scenarios |  |  |  |  |  |  | 440 |  |  | interaction | 5-point Likert scale |  |  | 0.392 | 0.392 | 0.274 |  | p. 36 ✓ “0.274” |  |

*Why E52_main is the main estimate:* Main table testing difference between scenarios.

### Effect estimates in the exhibits that belong to no estimand

- Table 4, Row Treatment: The main effect of ChatGPT restriction for users with 0 experience
- Table 5, Row Treatment: The main effect of ChatGPT restriction for users with 0 credibility
- Table 6, Row Treatment: The main effect of ChatGPT restriction on posting frequency for users with 0 experience
- Table D1, Row Treatment: The main effect of ChatGPT restriction on posting frequency for users with 0 credibility
- Table 8, Row Avg Number of Words: The effect of answer length on weekly posting frequency

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 11 ✓) |
| research_design | "natural_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 2 ✓) |
| experimental_design | "within_person" (p. 13 ✓) |
| unit_of_analysis | "individual" (p. 11 ✓) |
| data_source | ["online_platform_data", "experimental_data"] (p. 2 ✓) |
| period_start_year | 2022 (p. 9 ✓) |
| period_start_month | 10 |
| period_end_year | 2023 (p. 9 ✓) |
| period_end_month | 3 |
| sample_size | -1 (p. 17 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: user content generation behavior] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The exact number of individual human users analyzed in the main study is not stated, only total platform user counts and post-level observation counts are provided, so sample_size is set to -1." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "asking and answering programming questions on Q&A platforms" |
| task_label | "analytical_problem_solving" (p. 8 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Stack Overflow restricted ChatGPT, whereas the AskProgramming subreddit did not." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Stack Overflow" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 2 ✓) |
| sample_population | "users of Stack Overflow" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Restriction on the use of ChatGPT." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AskProgramming" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "AskProgramming community on Reddit" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Allowed to use ChatGPT." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "optional" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "adoption" (p. 9 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "posting and commenting on national subreddits" |
| task_label | null (p. 22 ✓) |
| soc_major_group | "not_applicable" (p. 22 ✓) |
| task_structure | "open_ended" (p. 22 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | "A general discussion setting rather than a specialized Q&A task, used as an alternative natural experiment for robustness." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "r/Italy" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 21 ✓) |
| sample_population | "Italian users" (p. 22 ✓) |
| sample_population_type | "general_population" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["Italy"] (p. 22 ✓) |
| n_arm | null (p. 21 ✓) |
| arm_description | "Nationwide restriction on ChatGPT." (p. 21 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 21 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "r/France" |
| is_baseline | false |
| control_type | null (p. 22 ✓) |
| sample_population | "r/France users" (p. 22 ✗) |
| sample_population_type | "general_population" (p. 22 ✓) |
| sample_expertise | "novice" (p. 22 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["France"] (p. 22 ✓) |
| n_arm | null (p. 22 ✓) |
| arm_description | "Allowed to access ChatGPT." (p. 22 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "adoption" (p. 22 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "scenario-based experiment on Q&A forum behavior" |
| task_label | null (p. 34 ✓) |
| soc_major_group | "not_applicable" (p. 35 ✓) |
| task_structure | null (p. 35 ✓) |
| task_embodiment | null (p. 35 ✓) |
| task_notes | "Participants imagined answering a question under allowed vs prohibited AI scenarios; no actual work product was generated." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Prohibited from using AI" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 36 ✓) |
| sample_population | "participants on Prolific" (p. 35 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 35 ✓) |
| sample_expertise | "novice" (p. 35 ✓) |
| sample_representativeness | "non_representative_sample" (p. 35 ✓) |
| countries | ["online, unspecified"] (p. 35 ✓) |
| n_arm | 440 (p. 4 ✓) |
| arm_description | "Scenario where use of generative AI is prohibited." (p. 36 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 35 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Allowed to use AI" |
| is_baseline | false |
| control_type | null (p. 36 ✓) |
| sample_population | "participants on Prolific" (p. 35 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 35 ✓) |
| sample_expertise | "novice" (p. 35 ✓) |
| sample_representativeness | "non_representative_sample" (p. 35 ✓) |
| countries | ["online, unspecified"] (p. 35 ✓) |
| n_arm | 440 (p. 4 ✓) |
| arm_description | "Scenario where use of generative AI is allowed." (p. 36 ✓) |
| arm_notes | null |
| ai_model | "generative AI" (p. 35 ✓) |
| ai_role | "open_ended_assistance" (p. 35 ✓) |
| ai_use_required | "optional" (p. 35 ✓) |
| is_agentic | false (p. 35 ✓) |
| ai_measure | "experimental_access" (p. 35 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 106 result row(s) (52 reference-arm rows, 104 marked main). Quotes found: 260/261.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Number of words in questions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Q Words, row Treatment |
| T1 | T1 | C | Number of words in questions | full sample |  | main | ✓ |  |  |  | 7.159 | 11.32 |  | Table 3, col Q Words, row Treatment |
| T1 | C |  | Number of words in answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col A Words, row Treatment |
| T1 | T1 | C | Number of words in answers | full sample |  | main | ✓ |  |  |  | 6.363** | 2.707 |  | Table 3, col A Words, row Treatment |
| T1 | C |  | Positivity of questions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Q Positivity, row Treatment |
| T1 | T1 | C | Positivity of questions | full sample |  | main | ✓ |  |  |  | 0.017 | 0.019 |  | Table 3, col Q Positivity, row Treatment |
| T1 | C |  | Positivity of answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col A Positivity, row Treatment |
| T1 | T1 | C | Positivity of answers | full sample |  | main | ✓ |  |  |  | 0.013** | 0.006 |  | Table 3, col A Positivity, row Treatment |
| T1 | C |  | Lexical complexity of questions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Q Complexity, row Treatment |
| T1 | T1 | C | Lexical complexity of questions | full sample |  | main | ✓ |  |  |  | 0.082 | 0.136 |  | Table 3, col Q Complexity, row Treatment |
| T1 | C |  | Lexical complexity of answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col A Complexity, row Treatment |
| T1 | T1 | C | Lexical complexity of answers | full sample |  | main | ✓ |  |  |  | 0.0914** | 0.042 |  | Table 3, col A Complexity, row Treatment |
| T1 | C |  | Net votes received by answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col A Votes, row Treatment |
| T1 | T1 | C | Net votes received by answers | full sample |  | main | ✓ |  |  |  | 0.398** | 0.177 |  | Table 3, col A Votes, row Treatment |
| T1 | T1 | C | Net votes received by answers | full sample |  | robustness |  |  |  |  | 0.398** | 0.177 |  | Table D5, col A Votes (Control), row Treatment |
| T1 | T1 | C | Net votes received by answers | full sample |  | robustness |  |  |  |  | 0.398** | 0.177 |  | Table D5, col A Votes, row Treatment |
| T1 | C |  | Weekly question frequency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Weekly Question Frequency, row Treatment |
| T1 | T1 | C | Weekly question frequency | full sample |  | main | ✓ |  |  |  | -0.0144* | 0.008 |  | Table 8, col Weekly Question Frequency, row Treatment |
| T1 | C |  | Weekly answer frequency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Weekly Answer Frequency, row Treatment |
| T1 | T1 | C | Weekly answer frequency | full sample |  | main | ✓ |  |  |  | -1.155*** | 0.4056 |  | Table 8, col Weekly Answer Frequency, row Treatment |
| T1 | C |  | High-quality answer frequency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col High-Quality Answer Frequency, row Treatment |
| T1 | T1 | C | High-quality answer frequency | full sample |  | main | ✓ |  |  |  | -0.0853** | 0.0393 |  | Table 7, col High-Quality Answer Frequency, row Treatment |
| T1 | C |  | Low-quality answer frequency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Low-Quality Answer Frequency, row Treatment |
| T1 | T1 | C | Low-quality answer frequency | full sample |  | main | ✓ |  |  |  | -0.0946*** | 0.0184 |  | Table 7, col Low-Quality Answer Frequency, row Treatment |
| T1 | C |  | First-time question contributors | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Questions, row Treatment Dummy |
| T1 | T1 | C | First-time question contributors | full sample |  | main | ✓ |  |  |  | -688.68*** | 131.51 |  | Table 9, col Questions, row Treatment Dummy |
| T1 | C |  | First-time answer contributors | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Answers, row Treatment Dummy |
| T1 | T1 | C | First-time answer contributors | full sample |  | main | ✓ |  |  |  | -210.78* | 26.05 |  | Table 9, col Answers, row Treatment Dummy |
| T1 | C |  | Number of words in questions | higher platform experience vs lower platform experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Q Words, row Experience*Treatment |
| T1 | T1 | C | Number of words in questions | higher platform experience vs lower platform experience |  | main | ✓ |  |  |  | -0.0649 | 0.7048 |  | Table 4, col Q Words, row Experience*Treatment |
| T1 | C |  | Number of words in answers | higher platform experience vs lower platform experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col A Words, row Experience*Treatment |
| T1 | T1 | C | Number of words in answers | higher platform experience vs lower platform experience |  | main | ✓ |  |  |  | 0.1272 | 0.4468 |  | Table 4, col A Words, row Experience*Treatment |
| T1 | C |  | Positivity of questions | higher platform experience vs lower platform experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Q Positivity, row Experience*Treatment |
| T1 | T1 | C | Positivity of questions | higher platform experience vs lower platform experience |  | main | ✓ |  |  |  | -0.0003 | 0.0004 |  | Table 4, col Q Positivity, row Experience*Treatment |
| T1 | C |  | Positivity of answers | higher platform experience vs lower platform experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col APositivity, row Experience*Treatment |
| T1 | T1 | C | Positivity of answers | higher platform experience vs lower platform experience |  | main | ✓ |  |  |  | -0.0006 | 0.0004 |  | Table 4, col APositivity, row Experience*Treatment |
| T1 | C |  | Lexical complexity of questions | higher platform experience vs lower platform experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Q Complexity, row Experience*Treatment |
| T1 | T1 | C | Lexical complexity of questions | higher platform experience vs lower platform experience |  | main | ✓ |  |  |  | -0.001 | 0.009 |  | Table 4, col Q Complexity, row Experience*Treatment |
| T1 | C |  | Lexical complexity of answers | higher platform experience vs lower platform experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col AComplexity, row Experience*Treatment |
| T1 | T1 | C | Lexical complexity of answers | higher platform experience vs lower platform experience |  | main | ✓ |  |  |  | 0.001 | 0.007 |  | Table 4, col AComplexity, row Experience*Treatment |
| T1 | C |  | Net votes received by answers | higher platform experience vs lower platform experience |  | reference | ✓ |  |  |  |  |  |  | Table 4, col AVotes, row Experience*Treatment |
| T1 | T1 | C | Net votes received by answers | higher platform experience vs lower platform experience |  | main | ✓ |  |  |  | 0.0023 | 0.0044 |  | Table 4, col AVotes, row Experience*Treatment |
| T1 | C |  | Weekly question frequency | higher platform experience vs lower platform experience |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Weekly Question Frequency, row Experience*Treatment |
| T1 | T1 | C | Weekly question frequency | higher platform experience vs lower platform experience |  | main | ✓ |  |  |  | 0.0001 | 0.0004 |  | Table 6, col Weekly Question Frequency, row Experience*Treatment |
| T1 | C |  | Weekly answer frequency | higher platform experience vs lower platform experience |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Weekly Answer Frequency, row Experience*Treatment |
| T1 | T1 | C | Weekly answer frequency | higher platform experience vs lower platform experience |  | main | ✓ |  |  |  | -0.0112** | 0.0055 |  | Table 6, col Weekly Answer Frequency, row Experience*Treatment |
| T1 | C |  | Number of words in questions | higher credibility vs lower credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Q Words, row Credibility*Treatment |
| T1 | T1 | C | Number of words in questions | higher credibility vs lower credibility |  | main | ✓ |  |  |  | -2.469** | 1.24 |  | Table 5, col Q Words, row Credibility*Treatment |
| T1 | C |  | Number of words in answers | higher credibility vs lower credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col A Words, row Credibility*Treatment |
| T1 | T1 | C | Number of words in answers | higher credibility vs lower credibility |  | main | ✓ |  |  |  | 0.0537 | 0.0513 |  | Table 5, col A Words, row Credibility*Treatment |
| T1 | C |  | Positivity of questions | higher credibility vs lower credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Q Positivity, row Credibility*Treatment |
| T1 | T1 | C | Positivity of questions | higher credibility vs lower credibility |  | main | ✓ |  |  |  | 0.0003 | 0.0008 |  | Table 5, col Q Positivity, row Credibility*Treatment |
| T1 | C |  | Positivity of answers | higher credibility vs lower credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col APositivity, row Credibility*Treatment |
| T1 | T1 | C | Positivity of answers | higher credibility vs lower credibility |  | main | ✓ |  |  |  | 4.54e-5 | 3.72e-05 |  | Table 5, col APositivity, row Credibility*Treatment |
| T1 | C |  | Lexical complexity of questions | higher credibility vs lower credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Q Complexity, row Credibility*Treatment |
| T1 | T1 | C | Lexical complexity of questions | higher credibility vs lower credibility |  | main | ✓ |  |  |  | -0.027* | 0.015 |  | Table 5, col Q Complexity, row Credibility*Treatment |
| T1 | C |  | Lexical complexity of answers | higher credibility vs lower credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col AComplexity, row Credibility*Treatment |
| T1 | T1 | C | Lexical complexity of answers | higher credibility vs lower credibility |  | main | ✓ |  |  |  | 0.001 | 0.001 |  | Table 5, col AComplexity, row Credibility*Treatment |
| T1 | C |  | Net votes received by answers | higher credibility vs lower credibility |  | reference | ✓ |  |  |  |  |  |  | Table 5, col AVotes, row Credibility*Treatment |
| T1 | T1 | C | Net votes received by answers | higher credibility vs lower credibility |  | main | ✓ |  |  |  | 0.0006 | 0.0007 |  | Table 5, col AVotes, row Credibility*Treatment |
| T1 | C |  | Weekly question frequency | higher credibility vs lower credibility |  | reference | ✓ |  |  |  |  |  |  | Table D1, col Weekly Question Frequency, row Reputation*Treatment |
| T1 | T1 | C | Weekly question frequency | higher credibility vs lower credibility |  | main | ✓ |  |  |  | -0.0007 | 0.0017 |  | Table D1, col Weekly Question Frequency, row Reputation*Treatment |
| T1 | C |  | Weekly answer frequency | higher credibility vs lower credibility |  | reference | ✓ |  |  |  |  |  |  | Table D1, col Weekly Answer Frequency, row Reputation*Treatment |
| T1 | T1 | C | Weekly answer frequency | higher credibility vs lower credibility |  | main | ✓ |  |  |  | -0.0053*** | 0.001 |  | Table D1, col Weekly Answer Frequency, row Reputation*Treatment |
| T2 | C2 |  | Number of words in questions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D2, col Q Words, row Treatment |
| T2 | T2 | C2 | Number of words in questions | full sample |  | main | ✓ |  |  |  | 29.1955 | 44.4681 |  | Table D2, col Q Words, row Treatment |
| T2 | C2 |  | Number of words in answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D2, col A Words, row Treatment |
| T2 | T2 | C2 | Number of words in answers | full sample |  | main | ✓ |  |  |  | 0.3675*** | 0.1191 |  | Table D2, col A Words, row Treatment |
| T2 | C2 |  | Positivity of questions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D2, col Q Positivity, row Treatment |
| T2 | T2 | C2 | Positivity of questions | full sample |  | main | ✓ |  |  |  | 0.0339 | 0.0931 |  | Table D2, col Q Positivity, row Treatment |
| T2 | C2 |  | Positivity of answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D2, col A Positivity, row Treatment |
| T2 | T2 | C2 | Positivity of answers | full sample |  | main | ✓ |  |  |  | 0.0266*** | 0.0067 |  | Table D2, col A Positivity, row Treatment |
| T2 | C2 |  | Lexical complexity of questions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D3, col Q Complexity, row Treatment |
| T2 | T2 | C2 | Lexical complexity of questions | full sample |  | main | ✓ |  |  |  | -1.2853 | 0.7826 |  | Table D3, col Q Complexity, row Treatment |
| T2 | C2 |  | Lexical complexity of answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D3, col A Complexity, row Treatment |
| T2 | T2 | C2 | Lexical complexity of answers | full sample |  | main | ✓ |  |  |  | 0.2362** | 0.1146 |  | Table D3, col A Complexity, row Treatment |
| T2 | C2 |  | Net votes received by answers | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D3, col A Votes, row Treatment |
| T2 | T2 | C2 | Net votes received by answers | full sample |  | main | ✓ |  |  |  | 0.8073*** | 0.2299 |  | Table D3, col A Votes, row Treatment |
| T2 | C2 |  | Weekly question frequency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D4, col Weekly Questions, row Treatment |
| T2 | T2 | C2 | Weekly question frequency | full sample |  | main | ✓ |  |  |  | -0.1066 | 0.1057 |  | Table D4, col Weekly Questions, row Treatment |
| T2 | C2 |  | Weekly answer frequency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D4, col Weekly Answers, row Treatment |
| T2 | T2 | C2 | Weekly answer frequency | full sample |  | main | ✓ |  |  |  | -1.1999*** | 0.1811 |  | Table D4, col Weekly Answers, row Treatment |
| T3 | C3 |  | Effort invested (answer length) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E1, col Mean, row A Words |
| T3 | T3 | C3 | Effort invested (answer length) | full sample |  | main | ✓ |  |  |  | 0.62 |  | <0.001 | Table E1, col Mean, row A Words |
| T3 | C3 |  | Friendliness (positive tone) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E1, col Mean, row A Positivity |
| T3 | T3 | C3 | Friendliness (positive tone) | full sample |  | main | ✓ |  |  |  | 0.38 |  | <0.001 | Table E1, col Mean, row A Positivity |
| T3 | C3 |  | Depth of knowledge (answer complexity) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table E1, col Mean, row A Complexity |
| T3 | T3 | C3 | Depth of knowledge (answer complexity) | full sample |  | main | ✓ |  |  |  | 0.11 |  | 0.005 | Table E1, col Mean, row A Complexity |
| T3 | C3 |  | Effort invested (answer length) | Platform Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row A Words |
| T3 | T3 | C3 | Effort invested (answer length) | Platform Restriction Scenario |  | main | ✓ |  |  |  | 0.53 |  |  | Table E2, col Mean, row A Words |
| T3 | C3 |  | Friendliness (positive tone) | Platform Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row A Positivity |
| T3 | T3 | C3 | Friendliness (positive tone) | Platform Restriction Scenario |  | main | ✓ |  |  |  | 0.35 |  |  | Table E2, col Mean, row A Positivity |
| T3 | C3 |  | Depth of knowledge (answer complexity) | Platform Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row A Complexity |
| T3 | T3 | C3 | Depth of knowledge (answer complexity) | Platform Restriction Scenario |  | main | ✓ |  |  |  | 0.10 |  |  | Table E2, col Mean, row A Complexity |
| T3 | C3 |  | Effort invested (answer length) | Full/Nationwide Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row A Words |
| T3 | T3 | C3 | Effort invested (answer length) | Full/Nationwide Restriction Scenario |  | main | ✓ |  |  |  | 0.71 |  |  | Table E2, col Mean, row A Words |
| T3 | C3 |  | Friendliness (positive tone) | Full/Nationwide Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row A Positivity |
| T3 | T3 | C3 | Friendliness (positive tone) | Full/Nationwide Restriction Scenario |  | main | ✓ |  |  |  | 0.40 |  |  | Table E2, col Mean, row A Positivity |
| T3 | C3 |  | Depth of knowledge (answer complexity) | Full/Nationwide Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col Mean, row A Complexity |
| T3 | T3 | C3 | Depth of knowledge (answer complexity) | Full/Nationwide Restriction Scenario |  | main | ✓ |  |  |  | 0.12 |  |  | Table E2, col Mean, row A Complexity |
| T3 | C3 |  | Effort invested (answer length) | Platform Restriction Scenario vs Full/Nationwide Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col t-statistic, row A Words |
| T3 | T3 | C3 | Effort invested (answer length) | Platform Restriction Scenario vs Full/Nationwide Restriction Scenario |  | main | ✓ |  |  |  |  |  | 0.02 | Table E2, col t-statistic, row A Words |
| T3 | C3 |  | Friendliness (positive tone) | Platform Restriction Scenario vs Full/Nationwide Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col t-statistic, row A Positivity |
| T3 | T3 | C3 | Friendliness (positive tone) | Platform Restriction Scenario vs Full/Nationwide Restriction Scenario |  | main | ✓ |  |  |  |  |  | 0.222 | Table E2, col t-statistic, row A Positivity |
| T3 | C3 |  | Depth of knowledge (answer complexity) | Platform Restriction Scenario vs Full/Nationwide Restriction Scenario |  | reference | ✓ |  |  |  |  |  |  | Table E2, col t-statistic, row A Complexity |
| T3 | T3 | C3 | Depth of knowledge (answer complexity) | Platform Restriction Scenario vs Full/Nationwide Restriction Scenario |  | main | ✓ |  |  |  |  |  | 0.392 | Table E2, col t-statistic, row A Complexity |

### Checks: 6 failing, 165 warnings

- **fail** `tasks[1].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 22): "r/France"
- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `tasks[0].results[53].effect:effect_value` number_not_in_quote: effect_value = -4.54e-05 does not appear in its quote
- **fail** `tasks[0].results[53].effect:se` number_not_in_quote: se = 3.72e-05 does not appear in its quote
- **fail** `estimates[E26_main]` source_cell_mismatch: effect 4.54e-05 is not printed in the cited cell “4.54e-5” (Table 5, row “Credibility*Treatment”, column “APositivity”)
- **fail** `estimates[E26_main]` effect_reported_mismatch: effect_value 4.54e-05 is not in effect_reported “4.54e-5”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 691394 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 11.32 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 2.707 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 691394 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 691394 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.136 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.042 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.177 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.177 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 541897 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.177 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 15902062 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 12463631 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.4056 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1955437 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.0393 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1601237 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.0184 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 400934 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 131.51 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 130386 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 26.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.7048 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.4468 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.0004 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.0004 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.0044 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 15298473 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.0004 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 11957631 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.0055 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 1.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.0513 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.0008 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 665151 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 519908 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.0007 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 6 of 6; outcomes 16 of 16
- estimands: 52 in both runs, 0 only here, 0 only in r2
- estimates: 54 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 11/12, arms 47/48
- design cells over 0 runs and the primary: 68 agree, 6 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `study.data_source`: ('experimental_data', 'online_platform_data') by 2 of 3 readings; also ('online_platform_data',) (1)
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also substitute_complement (1)
- `tasks[1].task_label`: None by 2 of 3 readings; also writing_editing (1)
- `tasks[2].task_embodiment`: None by 2 of 3 readings; also remote (1)
