# Split extraction, a trial — Human-AI Interaction in Creative Tasks: an Experimental Investigation (221ab826bf01)

Four passes run 2026-11-18 00:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 206,170 input and 147,434 output tokens, about $2.18. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Creative writing task | An open-ended creative writing task where participants wrote a short text (approximately 150 words in 15 minutes). Compositions were evaluated on creativity by independent raters on Prolific. Participants also completed a post-experiment questionnaire including the Divergent Association Test (DAT), which served as a baseline ability measure. | 360 participants, primarily students in economics-related programs | p. 4 ✓ “The task consists of writing a short composition based on the question: "If you had the talent to create something simply with your thoughts, what would you create?"” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No AI | No access to generative AI | students in economics-related programs | 148 | p. 13 ✓ “Column (4) uses the No-AI sample (AI=0)” | p. 2 ✓ “participants are randomly assigned to either receive access to a large language model (ChatGPT-4.2) or not.” |
| T1 | T1 |  |  | AI access | Access to a generative AI assistant (ChatGPT-4.2 API) | students in economics-related programs | 212 | p. 13 ✓ “Column (5) uses the AI sample (AI=1)” | p. 6 ✓ “In AI treatments, participants had access to a generative AI assistant implemented via the ChatGPT-4.2 API” |
| T2 | T1 |  |  | AI (active use) | Access to ChatGPT-4.2 API and actively submitted at least one query | students in economics-related programs |  |  | p. 2 ✓ “participants with access who do not submit queries perform no better than those without AI... the gain is entirely driven by active use” |
| T3 | T1 |  |  | AI (no use) | Access to ChatGPT-4.2 API but did not submit any queries | students in economics-related programs |  |  | p. 2 ✓ “participants with access who do not submit queries perform no better than those without AI” |
| C2 | T1 | yes | other | Lottery incentive | Lottery payment scheme: one random participant per group receives 15 euros | students in economics-related programs |  |  | p. 7 ✓ “Lottery (L): Within each group of four, one participant is randomly selected to receive 15 euros, independently of performance.” |
| T4 | T1 |  |  | Tournament incentive | Tournament payment scheme: winner receives 2.4 euros per point | students in economics-related programs |  |  | p. 7 ✓ “Tournament (T): Participants are randomly grouped in fours... The group member with the highest average score receives 2.4 euros per point” |
| T5 | T1 |  |  | Piece rate incentive | Piece-rate payment scheme: 0.6 euros per point | students in economics-related programs |  |  | p. 7 ✓ “Piece-Rate (PR): Earnings equal 0.6 times the average creativity score assigned by four external evaluators” |
| C3 | T1 | yes | other | Lottery incentive with AI | Lottery payment scheme with AI access | students in economics-related programs | 62 | p. 11 ✓ “L&AI (6) ... Obs. 62” | p. 7 ✓ “Lottery (L): Within each group of four, one participant is randomly selected to receive 15 euros, independently of performance.” |
| T6 | T1 |  |  | Tournament incentive with AI | Tournament payment scheme with AI access | students in economics-related programs | 88 | p. 14 ✓ “T&AI (4) ... Obs. 88” | p. 7 ✓ “Tournament (T): Participants are randomly grouped in fours... The group member with the highest average score receives 2.4 euros per point” |
| T7 | T1 |  |  | Piece rate incentive with AI | Piece-rate payment scheme with AI access | students in economics-related programs | 62 | p. 11 ✓ “PR&AI (5) ... Obs. 62” | p. 7 ✓ “Piece-Rate (PR): Earnings equal 0.6 times the average creativity score assigned by four external evaluators” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| score | Average creativity score | 1 to 10 scale | up | performance | rating | productivity_quality | output | rated by four independent external evaluators | p. 2 ✓ “Creative performance is measured by the average score assigned by independent evaluators recruited through the Prolific platform” |
| chars | Writing length | characters | neutral | performance | output_count | productivity_time | output | counted on the final text | p. 11 ✓ “Number of characters is the length of the text measured in characters.” |
| ai_use | Active AI use | probability | neutral | behaviour |  | adoption_usage | worker | dummy extracted from interaction logs | p. 11 ✓ “AI (use) is a dummy equal to 1 if the participant sent at least one query to the AI” |
| queries | Interaction intensity | count | neutral | behaviour |  | adoption_usage | worker | counted from interaction logs | p. 11 ✓ “Number of queries filled is the number of such queries.” |
| similarity | Reliance on AI-generated content | cosine similarity index (0 to 1) | neutral | behaviour |  | other | output | computational text analysis (TF-IDF vector representations) | p. 11 ✓ “Similarity is the TF-IDF cosine similarity between the concatenated AI-generated texts and the participant’s final writing.” |
| idea_request | Ideation request dummy | probability | neutral | behaviour |  | adoption_usage | worker | evaluated using Claude 4.6 Sonnet API classifier | p. 11 ✓ “Idea request is a LLM-based classification dummy equal to 1 if the participant’s queries contain at least one request for ideas” |
| idea_request_index | Ideation request index | score (0 to 1) | neutral | behaviour |  | adoption_usage | worker | continuous ideation score generated by API classifier | p. 11 ✓ “Idea request index is the maximum cosine similarity score between submitted queries and a reference ideation prompt, ranging from 0 to 1.” |
| ai_first_keywords | AI-first keywords | count | neutral | behaviour |  | adoption_usage | output | textual analysis | p. 22 ✓ “AI-first keywords... measure of AI-assisted idea generation that considers the number of keywords first introduced by AI that are part of the final creative output” |
| user_first_keywords | User-first keywords | count | neutral | behaviour |  | adoption_usage | output | textual analysis | p. 22 ✓ “versus the number of keywords first introduced by a human participant” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | score | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In task1, ai versus no_ai on score, for full sample | p. 14 ✓ “Column (1) shows that allowing participants to access AI improves performance. The coefficient on AI access is positive and statistically significant” |
| E2 | T1 | T2 vs C | score | full sample |  | ai_vs_no_ai |  | Table 2 | In task1, ai_use versus no_ai on score, for full sample | p. 12 ✓ “Participants who used the AI obtain significantly higher scores” |
| E3 | T1 | T3 vs C | score | full sample |  | ai_vs_no_ai |  | Table 2 | In task1, ai_no_use versus no_ai on score, for full sample | p. 12 ✓ “participants who had access to AI but did not submit any queries show no performance advantage relative to the no-AI group.” |
| E4 | T1 | T1 vs T1 | score | interaction intensity |  | dose |  | Table 2 | In task1, ai versus ai on score, for interaction intensity | p. 12 ✓ “Column (3) further examines how the intensity of AI interaction relates to performance, using Number of queries filled as a measure of usage intensity.” |
| E5 | T1 | T1 vs T1 | similarity | Idea request |  | association |  | Table 3 | In task1, ai versus ai on similarity, for Idea request | p. 14 ✓ “Focusing on the extended specification with the binary idea request measure, AI-supported ideation significantly increases reliance on AI-generated content.” |
| E6 | T1 | T1 vs T1 | similarity | Idea request index |  | association |  | Table 3 | In task1, ai versus ai on similarity, for Idea request index | p. 16 ✓ “When AI-supported ideation is measured using the continuous variable Idea Request Index, the results are consistent with those reported above.” |
| E7 | T1 | T1 vs T1 | score | Similarity |  | association |  | Table 3 | In task1, ai versus ai on score, for Similarity | p. 16 ✓ “In the extended specification, Similarity has a positive and statistically significant effect on performance, and confirms our Prediction 3.” |
| E8 | T1 | T1 vs T1 | score | Idea request |  | association |  | Table 3 | In task1, ai versus ai on score, for Idea request | p. 16 ✓ “Once Similarity is taken into account, the direct effect of requesting ideas from AI on performance vanishes.” |
| E9 | T1 | T1 vs T1 | score | Idea request index |  | association |  | Table 3 | In task1, ai versus ai on score, for Idea request index | p. 16 ✓ “As in the binary specification, there is no direct effect of ideation intensity on performance.” |
| E10 | T1 | T1 vs T1 | similarity | Residualized number of queries |  | association |  | Table 3 | In task1, ai versus ai on similarity, for Residualized number of queries | p. 14 ✓ “The residualized number of queries, which captures AI interaction intensity orthogonal to the ideation decision, has a positive and statistically significant effect on Similarity” |
| E11 | T1 | T1 vs T1 | score | Residualized number of queries |  | association |  | Table 3 | In task1, ai versus ai on score, for Residualized number of queries | p. 16 ✓ “The residualized number of queries has a positive effect on creativity scores, while its squared term is negative and statistically significant.” |
| E12 | T1 | T1 vs T1 | ai_use | Individual characteristics |  | association |  | Table 4 | In task1, ai versus ai on ai_use, for Individual characteristics | p. 17 ✓ “Table 4 examines how participants’ characteristics predict several dimensions of AI interaction during the task.” |
| E13 | T1 | T1 vs T1 | queries | Individual characteristics |  | association |  | Table 4 | In task1, ai versus ai on queries, for Individual characteristics | p. 17 ✓ “Table 4 examines how participants’ characteristics predict several dimensions of AI interaction during the task.” |
| E14 | T1 | T1 vs T1 | similarity | Individual characteristics |  | association |  | Table 4 | In task1, ai versus ai on similarity, for Individual characteristics | p. 17 ✓ “Table 4 examines how participants’ characteristics predict several dimensions of AI interaction during the task.” |
| E15 | T1 | T1 vs T1 | idea_request | Individual characteristics |  | association |  | Table 4 | In task1, ai versus ai on idea_request, for Individual characteristics | p. 17 ✓ “Table 4 examines how participants’ characteristics predict several dimensions of AI interaction during the task.” |
| E16 | T1 | T1 vs T1 | idea_request_index | Individual characteristics |  | association |  | Table 4 | In task1, ai versus ai on idea_request_index, for Individual characteristics | p. 17 ✓ “Table 4 examines how participants’ characteristics predict several dimensions of AI interaction during the task.” |
| E17 | T1 | T4 vs C2 | score | full sample |  | other |  | Table 5 | In task1, tournament versus lottery on score, for full sample | p. 19 ✓ “In particular, neither the tournament nor the piece-rate scheme is associated with changes in the final score assigned to the text (column 1)” |
| E18 | T1 | T5 vs C2 | score | full sample |  | other |  | Table 5 | In task1, piece_rate versus lottery on score, for full sample | p. 19 ✓ “In particular, neither the tournament nor the piece-rate scheme is associated with changes in the final score assigned to the text (column 1)” |
| E19 | T1 | T4 vs C2 | chars | full sample |  | other |  | Table 5 | In task1, tournament versus lottery on chars, for full sample | p. 19 ✓ “Similarly, the amount of text produced, measured by the number of characters (column 2), does not vary across incentive schemes.” |
| E20 | T1 | T5 vs C2 | chars | full sample |  | other |  | Table 5 | In task1, piece_rate versus lottery on chars, for full sample | p. 19 ✓ “Similarly, the amount of text produced, measured by the number of characters (column 2), does not vary across incentive schemes.” |
| E22 | T1 | T1 vs C | chars | full sample |  | ai_vs_no_ai |  | Table 5 | In task1, ai versus no_ai on chars, for full sample | p. 19 ✓ “The table reports regressions where the baseline category is the lottery scheme... amount of text produced, measured by the number of characters (column 2)” |
| E23 | T1 | T6 vs C3 | ai_use | full sample |  | other |  | Table 5 | In task1, ai_tournament versus ai_lottery on ai_use, for full sample | p. 19 ✓ “Columns (4)–(8) show that the probability of using AI... do not substantially vary across the incentive schemes introduced in our experiment.” |
| E24 | T1 | T7 vs C3 | ai_use | full sample |  | other |  | Table 5 | In task1, ai_piece_rate versus ai_lottery on ai_use, for full sample | p. 19 ✓ “Columns (4)–(8) show that the probability of using AI... do not substantially vary across the incentive schemes introduced in our experiment.” |
| E25 | T1 | T6 vs C3 | queries | full sample |  | other |  | Table 5 | In task1, ai_tournament versus ai_lottery on queries, for full sample | p. 19 ✓ “Columns (4)–(8) show that the... number of queries filled... do not substantially vary across the incentive schemes introduced in our experiment.” |
| E26 | T1 | T7 vs C3 | queries | full sample |  | other |  | Table 5 | In task1, ai_piece_rate versus ai_lottery on queries, for full sample | p. 19 ✓ “Columns (4)–(8) show that the... number of queries filled... do not substantially vary across the incentive schemes introduced in our experiment.” |
| E27 | T1 | T6 vs C3 | similarity | full sample |  | other |  | Table 5 | In task1, ai_tournament versus ai_lottery on similarity, for full sample | p. 19 ✓ “Columns (4)–(8) show that the... similarity between AI-generated content and the final text... do not substantially vary across the incentive schemes” |
| E28 | T1 | T7 vs C3 | similarity | full sample |  | other |  | Table 5 | In task1, ai_piece_rate versus ai_lottery on similarity, for full sample | p. 19 ✓ “Columns (4)–(8) show that the... similarity between AI-generated content and the final text... do not substantially vary across the incentive schemes” |
| E29 | T1 | T6 vs C3 | idea_request | full sample |  | other |  | Table 5 | In task1, ai_tournament versus ai_lottery on idea_request, for full sample | p. 19 ✓ “Columns (4)–(8) show that the... likelihood of requesting ideas from AI do not substantially vary across the incentive schemes introduced in our experiment.” |
| E30 | T1 | T7 vs C3 | idea_request | full sample |  | other |  | Table 5 | In task1, ai_piece_rate versus ai_lottery on idea_request, for full sample | p. 19 ✓ “Columns (4)–(8) show that the... likelihood of requesting ideas from AI do not substantially vary across the incentive schemes introduced in our experiment.” |
| E31 | T1 | T6 vs C3 | idea_request_index | full sample |  | other |  | Table 5 | In task1, ai_tournament versus ai_lottery on idea_request_index, for full sample | p. 19 ✓ “Columns (4)–(8) show that the... likelihood of requesting ideas from AI do not substantially vary across the incentive schemes introduced in our experiment.” |
| E32 | T1 | T7 vs C3 | idea_request_index | full sample |  | other |  | Table 5 | In task1, ai_piece_rate versus ai_lottery on idea_request_index, for full sample | p. 19 ✓ “Columns (4)–(8) show that the... likelihood of requesting ideas from AI do not substantially vary across the incentive schemes introduced in our experiment.” |
| E33 | T1 | T1 vs T1 | similarity | AI-first keywords |  | association |  | Table 1 (p. 53) | In task1, ai versus ai on similarity, for AI-first keywords | p. 53 ✓ “This table replicates the econometric approach of Table 3 in the main paper using the behavioral indicators of AI reliance AI-first keywords and User-first keywords” |
| E34 | T1 | T1 vs T1 | similarity | User-first keywords |  | association |  | Table 1 (p. 53) | In task1, ai versus ai on similarity, for User-first keywords | p. 53 ✓ “This table replicates the econometric approach of Table 3 in the main paper using the behavioral indicators of AI reliance AI-first keywords and User-first keywords” |
| E35 | T1 | T1 vs T1 | score | AI-first keywords |  | association |  | Table 1 (p. 53) | In task1, ai versus ai on score, for AI-first keywords | p. 53 ✓ “This table replicates the econometric approach of Table 3 in the main paper using the behavioral indicators of AI reliance AI-first keywords and User-first keywords” |
| E36 | T1 | T1 vs T1 | score | User-first keywords |  | association |  | Table 1 (p. 53) | In task1, ai versus ai on score, for User-first keywords | p. 53 ✓ “This table replicates the econometric approach of Table 3 in the main paper using the behavioral indicators of AI reliance AI-first keywords and User-first keywords” |
| E37 | T1 | C vs C | score | Number of characters |  | association |  | Table 2 | In task1, no_ai versus no_ai on score, for Number of characters | p. 12 ✓ “Columns (4) and (5) estimate the same specification separately for the no-AI and AI samples... positive effect of writing length on performance” |
| E38 | T1 | T1 vs T1 | score | Number of characters |  | association |  | Table 2 | In task1, ai versus ai on score, for Number of characters | p. 12 ✓ “Columns (4) and (5) estimate the same specification separately for the no-AI and AI samples... positive effect of writing length on performance disappears when AI is available.” |
| E39 | T1 | C vs C | score | DAT score |  | association |  | Table 2 | In task1, no_ai versus no_ai on score, for DAT score | p. 12 ✓ “only in the no-AI sample we do observe a significant inverted-U relationship between performance and baseline creative potential, measured by the DAT score.” |
| E40 | T1 | T1 vs T1 | score | DAT score |  | association |  | Table 2 | In task1, ai versus ai on score, for DAT score | p. 13 ✓ “AI assistance attenuates the relationship between individual baseline creative potential and creative performance.” |

## b. The exhibits as printed

### Table 1 (p. 11) — Descriptive statistics on creative performance and AI usage, by treatment

Cells found on the page: 60/60 (table_cells).

**Panel Performance and Subjective Variables**

**Performance and Subjective Variables**
|  | T (1) | PR (2) | L (3) | T&AI (4) | PR&AI (5) | L&AI (6) |
|---|---|---|---|---|---|---|
| Average score | 5.615 | 5.681 | 5.816 | 6.281 | 6.000 | 5.972 |
| Average score (SE) | (1.317) | (1.089) | (1.311) | (1.363) | (1.363) | (1.329) |
| Number of characters | 890.192 | 936.638 | 886.429 | 1000.227 | 976.839 | 982.968 |
| Number of characters (SE) | (259.377) | (386.247) | (298.735) | (272.121) | (280.282) | (245.820) |
| Male | 0.500 | 0.362 | 0.367 | 0.500 | 0.387 | 0.339 |
| Male (SE) | (0.505) | (0.486) | (0.487) | (0.503) | (0.491) | (0.477) |
| DAT score | 83.705 | 82.582 | 84.233 | 83.518 | 83.535 | 83.323 |
| DAT score (SE) | (6.323) | (5.231) | (5.198) | (4.834) | (5.070) | (4.832) |
| Books owned | 3.000 | 2.979 | 3.082 | 2.909 | 3.097 | 2.855 |
| Books owned (SE) | (1.066) | (1.093) | (0.975) | (1.002) | (0.936) | (1.143) |
| AI exposure | 3.577 | 3.277 | 3.429 | 3.773 | 3.484 | 3.532 |
| AI exposure (SE) | (1.334) | (1.410) | (1.443) | (1.239) | (1.446) | (1.264) |

**Panel Human-AI Interaction Variables**

**Human-AI Interaction Variables**
|  | T (1) | PR (2) | L (3) | T&AI (4) | PR&AI (5) | L&AI (6) |
|---|---|---|---|---|---|---|
| AI (use) |  |  |  | 0.818 | 0.677 | 0.790 |
| AI (use) (SE) |  |  |  | (0.388) | (0.471) | (0.410) |
| Number of queries filled |  |  |  | 2.625 | 3.113 | 3.290 |
| Number of queries filled (SE) |  |  |  | (2.641) | (3.694) | (3.600) |
| Similarity |  |  |  | 0.442 | 0.375 | 0.460 |
| Similarity (SE) |  |  |  | (0.297) | (0.309) | (0.299) |
| Idea request |  |  |  | 0.386 | 0.435 | 0.484 |
| Idea request (SE) |  |  |  | (0.490) | (0.500) | (0.504) |
| Idea request index |  |  |  | 0.415 | 0.432 | 0.465 |
| Idea request index (SE) |  |  |  | (0.403) | (0.439) | (0.419) |
| Obs. | 52 | 47 | 49 | 88 | 62 | 62 |

*Notes:* Notes. This table reports descriptive statistics (standard deviations in parentheses) by treatment. Average score is the mean of the four scores assigned to each writing in the survey experiment. Number of characters is the length of the text measured in characters. DAT score, Books owned, and AI exposure are collected through the post-experimental questionnaire. Specifically, the DAT score is the Divergent Association Test (Olson et al., 2021), computed as the average semantic distance (ranging from 0 to 100) between the words provided by the participant, with higher values indicating greater divergent thinking ability. Books owned indicates the number of books owned by the participant at home (either in physical or electronic form) and is measured on a categorical scale: 0 = No books; 1 = Between 1 and 10 books; 2 = Between 11 and 50 books; 3 = Between 51 and 100 books; 4 = More than 100 books. AI exposure indicates how often the participant used AI tools in the last 12 months and is measured on a categorical scale: 0 = Never; 1 = Less than once per month; 2 = Once per month; 3 = Once per week; 4 = More than once per week; 5 = More than once per day. The human-AI interaction variables are constructed only for the AI treatments. AI (use) is a dummy equal to 1 if the participant sent at least one query to the AI, and Number of queries filled is the number of such queries. Similarity is the TF-IDF cosine similarity between the concatenated AI-generated texts and the participant’s final writing. Idea request is a LLM-based classification dummy equal to 1 if the participant’s queries contain at least one request for ideas to the AI. Idea request index is the maximum cosine similarity score between submitted queries and a reference ideation prompt, ranging from 0 to 1.

### Table 2 (p. 13) — AI use, writing characteristics, and creative performance

Cells found on the page: 60/60 (table_cells).

|  | AI=0 (1) | AI=0 (2) | AI=0 (3) | AI=1 (4) | AI=1 (5) |
|---|---|---|---|---|---|
| Number of characters | 9.16×10 −4** | 9.54×10 −4** | 9.46×10 −4** | 1.36×10 −3** | 4.78×10 −4 |
| Number of characters (SE) | (3.05×10−4) | (2.97×10 −4) | (2.94×10 −4) | (3.98×10 −4) | (3.82×10 −4) |
| AI | 0.299* |  |  |  | -0.163 |
| AI (SE) | (0.131) |  |  |  | (0.181) |
| AI (use) |  | 0.411** |  |  |  |
| AI (use) (SE) |  | (0.138) |  |  |  |
| AI (no use) |  | -0.082 |  |  |  |
| AI (no use) (SE) |  | (0.231) |  |  |  |
| Number of queries filled |  |  | 0.269*** |  | 0.267*** |
| Number of queries filled (SE) |  |  | (0.063) |  | (0.062) |
| Number of queries filled2 |  |  | -0.017*** |  | -0.017*** |
| Number of queries filled2 (SE) |  |  | (0.004) |  | (0.004) |
| Male | 0.086 | 0.069 | 0.065 | -0.008 | 0.118 |
| Male (SE) | (0.138) | (0.137) | (0.134) | (0.182) | (0.188) |
| DAT score | 0.606** | 0.578** | 0.597** | 0.805*** | -0.067 |
| DAT score (SE) | (0.190) | (0.204) | (0.194) | (0.110) | (0.477) |
| DAT score2 | -0.004** | -0.003** | -0.004** | -0.005*** | 0.000 |
| DAT score2 (SE) | (0.001) | (0.001) | (0.001) | (0.001) | (0.003) |
| Constant | -20.049* | -18.933* | -19.710* | -28.237*** | 7.421 |
| Constant (SE) | (7.825) | (8.416) | (8.003) | (4.274) | (19.779) |
| F | 5.10 | 5.02 | 6.55 | 18.10 | 3.80 |
| p>F | 0.000 | 0.000 | 0.000 | 0.000 | 0.001 |
| Obs. | 360 | 360 | 360 | 148 | 212 |

*Notes:* Notes. This table reports OLS estimates (robust standard errors in parentheses). The dependent variable is the mean of the four scores assigned to the participant’s writing by the external evaluators in the survey experiment. Column (4) uses the No-AI sample (AI=0), while Column (5) uses the AI sample (AI=1). Number of queries filled 2 and DAT score2 denote the squared terms of the corresponding variables. AI (no use) is a dummy that takes the value 1 if the participant belongs to an AI treatment but does not send any query to the AI. The other remarks of Table 1 apply. Significance levels: ∗∗∗ p<0.001, ∗∗ p<0.01, ∗ p<0.05.

### Table 3 (p. 15) — SEMs: ideation and execution (restricted to participants in the AI treatments)

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Mediator equation (Similarity)**

**Panel A: Mediator equation (Similarity)**
|  | Parsimonious Direct (1) | Parsimonious Indirect (2) | Parsimonious Total (3) | Extended Direct (4) | Extended Indirect (5) | Extended Total (6) | Parsimonious Direct (7) | Parsimonious Indirect (8) | Parsimonious Total (9) | Extended Direct (10) | Extended Indirect (11) | Extended Total (12) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Idea request | 0.308*** |  |  | 0.303*** |  |  |  |  |  |  |  |  |
| Idea request (SE) | (0.027) |  |  | (0.028) |  |  |  |  |  |  |  |  |
| Idea request index |  |  |  |  |  |  | 0.451*** |  |  | 0.446*** |  |  |
| Idea request index (SE) |  |  |  |  |  |  | (0.033) |  |  | (0.034) |  |  |
| Residualized number of queries | 0.089*** |  |  | 0.089*** |  |  | 0.078*** |  |  | 0.078*** |  |  |
| Residualized number of queries (SE) | (0.007) |  |  | (0.007) |  |  | (0.008) |  |  | (0.007) |  |  |
| Residualized number of queries2 | -0.007*** |  |  | -0.007*** |  |  | -0.006*** |  |  | -0.006*** |  |  |
| Residualized number of queries2 (SE) | (0.001) |  |  | (0.001) |  |  | (0.001) |  |  | (0.001) |  |  |
| Number of characters |  |  |  | 5.88×10 −5 |  |  |  |  |  | 5.59×10 −5 |  |  |
| Number of characters (SE) |  |  |  | (6.44×10 −5) |  |  |  |  |  | (6.50×10 −5) |  |  |
| Male |  |  |  | 0.018 |  |  |  |  |  | 0.013 |  |  |
| Male (SE) |  |  |  | (0.029) |  |  |  |  |  | (0.029) |  |  |
| DAT score |  |  |  | 0.045 |  |  |  |  |  | 0.031 |  |  |
| DAT score (SE) |  |  |  | (0.072) |  |  |  |  |  | (0.073) |  |  |
| DAT score2 |  |  |  | −2.91×10 −4 |  |  |  |  |  | −2.05×10 −4 |  |  |
| DAT score2 (SE) |  |  |  | (4.40×10 −4) |  |  |  |  |  | (4.48×10 −4) |  |  |
| Constant | 0.354*** |  |  | -1.430 |  |  | 0.280*** |  |  | -0.962 |  |  |
| Constant (SE) | (0.022) |  |  | (2.954) |  |  | (0.023) |  |  | (3.002) |  |  |

**Panel Panel B: Outcome equation (Average score)**

**Panel B: Outcome equation (Average score)**
|  | Parsimonious Direct (1) | Parsimonious Indirect (2) | Parsimonious Total (3) | Extended Direct (4) | Extended Indirect (5) | Extended Total (6) | Parsimonious Direct (7) | Parsimonious Indirect (8) | Parsimonious Total (9) | Extended Direct (10) | Extended Indirect (11) | Extended Total (12) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Similarity | 0.870* |  | 0.870* | 0.848* |  | 0.848* | 0.955* |  | 0.955* | 0.933* |  | 0.933* |
| Similarity (SE) | (0.423) |  | (0.423) | (0.431) |  | (0.431) | (0.428) |  | (0.428) | (0.437) |  | (0.437) |
| Idea request | 0.163 | 0.268* | 0.431* | 0.188 | 0.257 | 0.444* |  |  |  |  |  |  |
| Idea request (SE) | (0.236) | (0.134) | (0.192) | (0.237) | (0.134) | (0.193) |  |  |  |  |  |  |
| Idea request index |  |  |  |  |  |  | 0.278 | 0.431* | 0.709** | 0.301 | 0.416* | 0.718** |
| Idea request index (SE) |  |  |  |  |  |  | (0.310) | (0.197) | (0.238) | (0.310) | (0.199) | (0.240) |
| Residualized number of queries | 0.123* | 0.078* | 0.201*** | 0.122* | 0.076 | 0.198*** | 0.109* | 0.074* | 0.183*** | 0.107* | 0.073* | 0.180*** |
| Residualized number of queries (SE) | (0.057) | (0.038) | (0.045) | (0.056) | (0.039) | (0.045) | (0.054) | (0.034) | (0.044) | (0.054) | (0.034) | (0.044) |
| Residualized number of queries2 | -0.020** | -0.006 | -0.025*** | -0.020** | -0.006 | -0.025*** | -0.020** | -0.006* | -0.026*** | -0.020** | -0.006* | -0.026*** |
| Residualized number of queries2 (SE) | (0.006) | (0.003) | (0.006) | (0.006) | (0.003) | (0.006) | (0.006) | (0.003) | (0.006) | (0.007) | (0.003) | (0.006) |
| Number of characters |  |  |  | 3.55×10 −4 | 4.99×10 −5 | 4.05×10 −4 |  |  |  | 3.42×10 −4 | 5.21×10 −5 | 3.94×10 −4 |
| Number of characters (SE) |  |  |  | (3.69×10 −4) | (6.04×10 −5) | (3.80×10 −4) |  |  |  | (3.70×10 −4) | (6.48×10 −5) | (3.82×10 −4) |
| Male |  |  |  | 0.147 | 0.015 | 0.162 |  |  |  | 0.153 | 0.012 | 0.165 |
| Male (SE) |  |  |  | (0.189) | (0.026) | (0.190) |  |  |  | (0.190) | (0.028) | (0.193) |
| DAT score |  |  |  | -0.108 | 0.038 | -0.070 |  |  |  | -0.124 | 0.029 | -0.095 |
| DAT score (SE) |  |  |  | (0.499) | (0.063) | (0.499) |  |  |  | (0.499) | (0.069) | (0.499) |
| DAT score2 |  |  |  | 7.24×10 −4 | −2.47×10 −4 | 4.77×10 −4 |  |  |  | 8.23×10 −4 | −1.92×10 −4 | 6.32×10 −4 |
| DAT score2 (SE) |  |  |  | (0.003) | (3.84×10 −4) | (0.003) |  |  |  | (0.003) | (4.19×10 −4) | (0.003) |
| Constant | 5.842*** |  | 5.842*** | 9.390 |  | 9.390 | 5.742*** |  | 5.742*** | 9.943 |  | 9.943 |
| Constant (SE) | (0.193) |  | (0.193) | (20.730) |  | (20.730) | (0.181) |  | (0.181) | (20.690) |  | (20.690) |
| Obs. | 212 |  |  | 212 |  |  | 212 |  |  | 212 |  |  |

*Notes:* Notes. This table reports results of structural equation models restricted to treatments in which participants have access to AI (AI=1). SEMs are estimated via maximum likelihood with bootstrap standard errors based on 2,000 replications. The mediator is Similarity. Columns report direct, indirect (through the mediator), and total effects. For mediator equations, indirect effects are not defined; total effects therefore coincide with direct effects. To account for the fact that ideation support mechanically increases the number of queries, the number of filled queries is first residualized with respect to the relevant ideation measure. The residualized component and its square are then included in the SEM, so as to capture variation in query intensity orthogonal to ideation support. The other remarks of Table 1 apply. Significance levels: ∗∗∗ p<0.001, ∗∗ p<0.01, ∗ p<0.05.

### Table 4 (p. 18) — Individual characteristics, idea ownership, and AI-related behaviors (restricted to participants in the AI treatments)

Cells found on the page: 60/60 (table_cells).

|  | AI (use) (Probit AME) (1) | Number of queries filled (Oprobit) (2) | Similarity (OLS) (3) | Idea request (Probit AME) (4) | Idea request index (OLS) (5) |
|---|---|---|---|---|---|
| Male | 0.028 | 0.084 | 0.006 | 0.037 | 0.054 |
| Male (SE) | (0.060) | (0.152) | (0.040) | (0.068) | (0.059) |
| DAT score | 0.218 | 0.250 | 0.068 | 0.335* | 0.252 |
| DAT score (SE) | (0.127) | (0.470) | (0.120) | (0.154) | (0.128) |
| DAT score2 | -0.001 | -0.002 | -0.000 | -0.002* | -0.002* |
| DAT score2 (SE) | (0.001) | (0.003) | (0.001) | (0.001) | (0.001) |
| Number of books owned | -0.069* | -0.151* | -0.052** | -0.066* | -0.060* |
| Number of books owned (SE) | (0.028) | (0.074) | (0.019) | (0.033) | (0.030) |
| AI exposure | 0.045* | 0.202*** | 0.063*** | 0.045 | 0.044* |
| AI exposure (SE) | (0.020) | (0.054) | (0.014) | (0.025) | (0.020) |
| Constant |  | -2.421 |  | -9.639 |  |
| Constant (SE) |  | (5.000) |  | (5.294) |  |
| χ2, F | 16.31 | 21.60 | 7.59 | 16.70 | 4.77 |
| p>χ2, p>F | 0.006 | 0.001 | 0.000 | 0.005 | 0.000 |
| Obs. | 212 | 212 | 212 | 212 | 212 |

*Notes:* Notes: Sample restricted to participants with access to AI (AI=1). Columns (1) and (4) report average marginal effects from Probit models (robust standard errors). Column (2) reports coefficients from an Ordered Probit model (robust standard errors). Columns (3) and (5) report OLS estimates with robust standard errors. The other remarks of Table 1 apply. Significance levels: ∗∗∗ p<0.001, ∗∗ p<0.01, ∗ p<0.05.

### Table 5 (p. 20) — Effects of the incentive scheme: outcomes, writing behavior, and AI-related measures

Cells found on the page: 60/60 (table_cells).

|  | Score (OLS) (1) | Number of characters (OLS) (2) | DAT score (OLS) (3) | AI (use) (Probit AME) (4) | Number of queries filled (OLS) (5) | Similarity (OLS) (6) | Idea request (Probit AME) (7) | Idea request index (OLS) (8) |
|---|---|---|---|---|---|---|---|---|
| AI | 0.398** | 84.268** | -0.064 |  |  |  |  |  |
| AI (SE) | (0.139) | (31.587) | (0.577) |  |  |  |  |  |
| Tournament | 0.103 | 13.106 | -0.133 | 0.028 | -0.665 | -0.018 | -0.098 | -0.049 |
| Tournament (SE) | (0.170) | (33.999) | (0.664) | (0.066) | (0.537) | (0.049) | (0.082) | (0.068) |
| Piece Rate | -0.045 | 18.290 | -0.600 | -0.113 | -0.177 | -0.085 | -0.048 | -0.033 |
| Piece Rate (SE) | (0.173) | (40.661) | (0.684) | (0.079) | (0.654) | (0.055) | (0.090) | (0.077) |
| Constant | 5.681*** | 893.283*** | 83.760*** |  | 3.290*** | 0.460*** |  | 0.465*** |
| Constant (SE) | (0.147) | (32.489) | (0.583) |  | (0.457) | (0.038) |  | (0.053) |
| χ2, F | 3.26 | 2.54 | 0.28 | 4.13 | 0.94 | 1.36 | 1.42 | 0.26 |
| p>χ2, p>F | 0.022 | 0.056 | 0.839 | 0.127 | 0.394 | 0.259 | 0.493 | 0.770 |
| Obs. | 360 | 360 | 360 | 212 | 212 | 212 | 212 | 212 |

*Notes:* Notes: Robust standard errors in parentheses. Columns (1)–(3) use the full sample. Columns (4)–(8) restrict the sample to participants with access to AI (AI=1). Columns (4) and (7) report average marginal effects (discrete changes) from Probit models estimated with robust standard errors. Tournament takes the value 1 in treatments based on the tournament incentive scheme. Piece Rate takes the value 1 in treatments based on the piece rate incentive scheme. The omitted baseline incentive scheme category is Lottery. The other remarks of Table 1 apply. Significance levels: ∗∗∗ p<0.001, ∗∗ p<0.01, ∗ p<0.05.

### Table 1 (p. 53) — SEMs: ideation and execution (restricted to participants in the AI treatments) – AI-first and User-first keywords

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Mediator equation (Similarity)**

**Panel A: Mediator equation (Similarity)**
|  | Parsimonious Direct (1) | Parsimonious Indirect (2) | Parsimonious Total (3) | Extended Direct (4) | Extended Indirect (5) | Extended Total (6) |
|---|---|---|---|---|---|---|
| AI-first keywords | 0.133*** |  |  | 0.134*** |  |  |
| AI-first keywords (SE) | (0.005) |  |  | (0.005) |  |  |
| User-first keywords | 0.116*** |  |  | 0.116*** |  |  |
| User-first keywords (SE) | (0.008) |  |  | (0.008) |  |  |
| Residualized number of queries | 0.012 |  |  | 0.012 |  |  |
| Residualized number of queries (SE) | (0.007) |  |  | (0.007) |  |  |
| Residualized number of queries2 | -0.001 |  |  | -0.001 |  |  |
| Residualized number of queries2 (SE) | (0.001) |  |  | (0.001) |  |  |
| Number of characters |  |  |  | 1.84×10 −5 |  |  |
| Number of characters (SE) |  |  |  | (3.31×10 −5) |  |  |
| Male |  |  |  | -0.003 |  |  |
| Male (SE) |  |  |  | (0.019) |  |  |
| DAT score |  |  |  | 0.020 |  |  |
| DAT score (SE) |  |  |  | (0.039) |  |  |
| DAT score2 |  |  |  | −1.18×10 −4 |  |  |
| DAT score2 (SE) |  |  |  | (2.40×10 −4) |  |  |
| Constant | 0.105*** |  |  | -0.755 |  |  |
| Constant (SE) | (0.014) |  |  | (1.603) |  |  |

**Panel Panel B: Outcome equation (Average score)**

**Panel B: Outcome equation (Average score)**
|  | Parsimonious Direct (1) | Parsimonious Indirect (2) | Parsimonious Total (3) | Extended Direct (4) | Extended Indirect (5) | Extended Total (6) |
|---|---|---|---|---|---|---|
| Similarity | 1.513* |  | 1.513* | 1.468* |  | 1.468* |
| Similarity (SE) | (0.605) |  | (0.605) | (0.606) |  | (0.606) |
| AI-first keywords | 0.065 | 0.202* | 0.267*** | 0.074 | 0.196* | 0.270*** |
| AI-first keywords (SE) | (0.098) | (0.081) | (0.067) | (0.097) | (0.082) | (0.066) |
| User-first keywords | -0.118 | 0.176* | 0.058 | -0.111 | 0.170* | 0.059 |
| User-first keywords (SE) | (0.095) | (0.073) | (0.067) | (0.094) | (0.073) | (0.066) |
| Residualized number of queries | 0.028 | 0.018 | 0.046 | 0.028 | 0.018 | 0.046 |
| Residualized number of queries (SE) | (0.051) | (0.011) | (0.056) | (0.053) | (0.011) | (0.056) |
| Residualized number of queries2 | -0.017* | -0.001 | -0.018* | -0.017* | -0.001 | -0.019* |
| Residualized number of queries2 (SE) | (0.008) | (0.001) | (0.009) | (0.008) | (0.001) | (0.009) |
| Number of characters |  |  |  | 3.14×10 −4 | 2.70×10 −5 | 3.41×10 −4 |
| Number of characters (SE) |  |  |  | (3.65×10 −4) | (4.85×10 −5) | (3.77×10 −4) |
| Male |  |  |  | 0.058 | -0.004 | 0.055 |
| Male (SE) |  |  |  | (0.193) | (0.029) | (0.195) |
| DAT score |  |  |  | -0.051 | 0.029 | -0.022 |
| DAT score (SE) |  |  |  | (0.557) | (0.057) | (0.570) |
| DAT score2 |  |  |  | 4.34×10 −4 | −1.73×10 −4 | 2.61×10 −4 |
| DAT score2 (SE) |  |  |  | (0.003) | (3.50×10 −4) | (0.003) |
| Constant | 5.578*** |  | 5.578*** | 6.476 |  | 6.476 |
| Constant (SE) | (0.166) |  | (0.166) | (23.184) |  | (23.184) |
| Obs. | 212 |  |  | 212 |  |  |

*Notes:* Notes. This table replicates the econometric approach of Table 3 in the main paper using the behavioral indicators of AI reliance AI-first keywords and User-first keywords introduced by Zhu and Zou (2026). SEMs are estimated via maximum likelihood with bootstrap standard errors based on 2,000 replications. The mediator is Similarity. Columns report direct, indirect (through the mediator), and total effects. For mediator equations, indirect effects are not defined; total effects therefore coincide with direct effects. The number of queries is residualized with respect to AI-first and User-first keywords and included in the model together with its squared term in order to capture interaction intensity orthogonal to the keyword-based measures of AI reliance. The other remarks of Table 3 apply. Significance levels: ∗∗∗ p<0.001, ∗∗ p<0.01, ∗ p<0.05.

### Figure 1 (p. 4) — FIGURE 1. Time flow of the experimental study

Flow chart detailing the timeline of the experimental study, with no numbers directly depicting experimental estimates.

### Figure 2 (p. 8) — FIGURE 2. Mediation model: Similarity mediates the effect of Idea Request on Creative Performance.

Path diagram illustrating the mediation model.

### Numbers stated in the text

- p. 4 ✓ “The experiment follows a 2 × 3 between-subjects design that varies: (i) the availability of generative AI assistance (AI vs. No AI) and (ii) the incentive scheme.” — experimental arms
- p. 4 ✓ “Participants were encouraged to spend no more than 15 minutes on the task and to produce a text of approximately 150 words.” — task duration and length
- p. 4 ✓ “Piece-Rate (PR): Earnings equal 0.6 times the average creativity score assigned by four external evaluators;” — arm payment
- p. 4 ✓ “Tournament (T): Participants are randomly grouped in fours (two males and two females).” — arm design
- p. 4 ✓ “The group member with the highest average score receives 2.4 euros per point (i.e., 4 times higher than the Piece rate payment scheme) while others receive zero.” — arm payment
- p. 4 ✓ “Lottery (L): Within each group of four, one participant is randomly selected to receive 15 euros, independently of performance.” — arm payment
- p. 4 ✓ “The fixed prize of 15 euros was chosen to match, in expected value, the average payments participants could receive under the Piece-Rate and Tournament schemes, assuming an average creativity rating of 6.” — prize choice rationale
- p. 5 ✓ “Participants report their expected score in stage 1 and their expected rank when matched in gender balanced groups, independently of their choice of incentive scheme in Stage 2. Each correct guess is rewarded with 2 euros.” — belief elicitation reward
- p. 5 ✓ “The experiment was conducted at VERALabEx (Ca’ Foscari University of Venice) with 360 participants, primarily students in economics-related programs.” — sample size
- p. 5 ✓ “Sessions included up to 20 participants and lasted about 50 minutes.” — session size and duration
- p. 5 ✓ “Average earnings were 8.01 Euro, including a show-up fee of 3 Euro.” — participant earnings
- p. 6 ✓ “Each evaluator was asked to assess the creativity of four randomly assigned texts and received a payment of 3 Euro for a task lasting approximately five minutes.” — evaluator task and payment
- p. 6 ✓ “Creativity was measured on a 1 to 10 scale. The main outcome variable is the average of the four evaluations assigned to each text.” — primary outcome measure
- p. 10 ✓ “Although many participants in the AI treatments (i.e., between 67.7 and 81.8 percent) choose to interact with the AI during the task, the intensity of use varies widely: the relatively large standard deviations of Number of queries filled indicate that while some participants rely on the AI to formulate multiple queries and generate ideas, others make little or no use of the tool.” — AI usage rate
- p. 12 ✓ “According to a nonlinear test based on the coefficients of the two terms, the implied maximum occurs at approximately eight queries.” — optimal number of AI queries
- p. 14 ✓ “All models are estimated using SEM techniques by maximum likelihood. Because indirect effects are products of coefficients and may not follow a normal sampling distribution, statistical inference is based on nonparametric bootstrap standard errors computed from 2,000 replications.” — bootstrap replications

## c. The estimates mapped to the estimands

### E1 — In task1, ai versus no_ai on score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | Table 2, col (1), row AI | OLS, full sample |  |  |  |  |  |  | 360 | 0.299* | 0.299 | mean_difference | points | 0.131 |  |  |  |  |  | p. 13 ✗ “AI 0.299*” | p. 15 ✓ “IN CREATIVE TASKS access is positive and statistically significant, indicating that participants assigned to AI treatments receive higher creativity scores than those in the no-AI conditions” |
| est_E1_2 | robustness | Table 5, col Score (OLS) (1), row AI | OLS, full sample, controlling for incentive schemes |  |  |  |  |  |  | 360 | 0.398** | 0.398 | mean_difference | points | 0.139 |  |  |  |  |  | p. 20 ✗ “AI 0.398**” |  |

*Why est_E1_1 is the main estimate:* Column (1) shows that allowing participants to access AI improves performance.

### E2 — In task1, ai_use versus no_ai on score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table 2, col (2), row AI (use) | OLS, full sample, active AI use dummy |  |  |  |  |  |  | 360 | 0.411** | 0.411 | mean_difference | points | 0.138 |  |  |  |  |  | p. 13 ✓ “AI (use) 0.411**” | p. 12 ✓ “Participants who used the AI obtain significantly higher scores” |

*Why est_E2_1 is the main estimate:* The improvement in performance is entirely driven by active use.

### E3 — In task1, ai_no_use versus no_ai on score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | Table 2, col (2), row AI (no use) | OLS, full sample, inactive AI use dummy |  |  |  |  |  |  | 360 | -0.082 | -0.082 | mean_difference | points | 0.231 |  |  |  |  |  | p. 13 ✓ “AI (no use) -0.082” | p. 12 ✓ “whereas participants who had access to AI but did not submit any queries show no performance advantage relative to the no-AI group.” |

*Why est_E3_1 is the main estimate:* Participants who had access to AI but did not submit any queries show no performance advantage.

### E4 — In task1, ai versus ai on score, for interaction intensity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table 2, col (3), row Number of queries filled | OLS, full sample |  |  |  |  |  |  | 360 | 0.269*** | 0.269 | regression_coefficient | points per query | 0.063 |  |  |  |  |  | p. 13 ✓ “Number of queries filled 0.269***” | p. 12 ✓ “The positive coefficient on the linear term and negative coefficient on its squared term, both highly significant, reveal a concave relationship between interaction intensity and creative performance” |
| est_E4_2 | robustness | Table 2, col (5), row Number of queries filled | OLS, AI sample only |  |  |  |  |  |  | 212 | 0.267*** | 0.267 | regression_coefficient | points per query | 0.062 |  |  |  |  |  | p. 13 ✓ “of queries filledindicate” |  |

*Why est_E4_1 is the main estimate:* Examines how the intensity of AI interaction relates to performance.

### E5 — In task1, ai versus ai on similarity, for Idea request

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row Idea request | SEM mediator equation, Extended Direct |  |  |  |  |  |  | 212 | 0.303*** | 0.303 | regression_coefficient | index | 0.028 |  |  |  |  |  | p. 18 ✓ “Idea request 0.303***” | p. 14 ✓ “Focusing on the extended specification with the binary idea request measure, AI-supported ideation significantly increases reliance on AI-generated content.” |

*Why est_E5_1 is the main estimate:* The extended specification with the binary idea request measure is highlighted in the text.

### E6 — In task1, ai versus ai on similarity, for Idea request index

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (10), row Idea request index | SEM mediator equation, Extended Direct |  |  |  |  |  |  | 212 | 0.446*** | 0.446 | regression_coefficient | index | 0.034 |  |  |  |  |  | p. 10 ✓ “Idea request index” | p. 16 ✓ “In the extended specification, higher ideation intensity significantly increases Similarity” |

*Why est_E6_1 is the main estimate:* Extended specification highlighted in the text for continuous ideation support.

### E7 — In task1, ai versus ai on score, for Similarity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Similarity | SEM outcome equation, Extended Direct |  |  |  |  |  |  | 212 | 0.848* | 0.848 | regression_coefficient | points | 0.431 |  |  |  |  |  | p. 18 ✓ “Similarity 0.848*” | p. 16 ✓ “In the extended specification, Similarity has a positive and statistically significant effect on performance” |

*Why est_E7_1 is the main estimate:* In the extended specification, Similarity has a positive and statistically significant effect on performance.

### E8 — In task1, ai versus ai on score, for Idea request

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Idea request | SEM outcome equation, Extended Direct |  |  |  |  |  |  | 212 | 0.188 | 0.188 | regression_coefficient | points | 0.237 |  |  |  |  |  | p. 16 ✓ “Idea request 0.188” | p. 16 ✓ “Once Similarity is taken into account, the direct effect of requesting ideas from AI on performance vanishes.” |
| est_E8_2 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row Idea request | SEM outcome equation, Extended Indirect |  |  |  |  |  |  | 212 | 0.257 | 0.257 | regression_coefficient | points | 0.134 |  |  |  |  |  | p. 18 ✓ “Idea request 0.257” | p. 16 ✓ “By contrast, the indirect effect operating through Similarity is positive and statistically significant” |

*Why est_E8_1 is the main estimate:* The direct effect vanishes once Similarity is accounted for.

### E9 — In task1, ai versus ai on score, for Idea request index

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_col7 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (7), row Idea request index | Parsimonious Direct |  |  |  |  |  |  | 212 | 0.278 | 0.278 | regression_coefficient |  | 0.31 |  |  |  |  |  | p. 15 ✓ “Idea request index \| \| \| \| \| \| \| 0.278 \| 0.431* \| 0.709** \| 0.301 \| 0.416* \| 0.718**” |  |
| E9_col8 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (8), row Idea request index | Parsimonious Indirect |  |  |  |  |  |  | 212 | 0.431* | 0.431 | regression_coefficient |  | 0.197 |  |  | * |  |  | p. 15 ✓ “Idea request index \| \| \| \| \| \| \| 0.278 \| 0.431* \| 0.709** \| 0.301 \| 0.416* \| 0.718**” |  |
| E9_col9 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (9), row Idea request index | Parsimonious Total |  |  |  |  |  |  | 212 | 0.709** | 0.709 | regression_coefficient |  | 0.238 |  |  | ** |  |  | p. 15 ✓ “Idea request index \| \| \| \| \| \| \| 0.278 \| 0.431* \| 0.709** \| 0.301 \| 0.416* \| 0.718**” |  |
| E9_col10 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (10), row Idea request index | Extended Direct |  |  |  |  |  |  | 212 | 0.301 | 0.301 | regression_coefficient |  | 0.31 |  |  |  |  |  | p. 15 ✓ “Idea request index \| \| \| \| \| \| \| 0.278 \| 0.431* \| 0.709** \| 0.301 \| 0.416* \| 0.718**” | p. 16 ✓ “As in the binary specification, there is no direct effect of ideation intensity on performance.” |
| E9_col11 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (11), row Idea request index | Extended Indirect |  |  |  |  |  |  | 212 | 0.416* | 0.416 | regression_coefficient |  | 0.199 |  |  | * |  |  | p. 15 ✓ “Idea request index \| \| \| \| \| \| \| 0.278 \| 0.431* \| 0.709** \| 0.301 \| 0.416* \| 0.718**” | p. 16 ✓ “In the extended specification, higher ideation intensity significantly increases Similarity, and the indirect effect on performance through AI-generated content remains positive and statistically significant.” |
| E9_col12 | main | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (12), row Idea request index | Extended Total |  |  |  |  |  |  | 212 | 0.718** | 0.718 | regression_coefficient |  | 0.24 |  |  | ** |  |  | p. 15 ✓ “Idea request index \| \| \| \| \| \| \| 0.278 \| 0.431* \| 0.709** \| 0.301 \| 0.416* \| 0.718**” | p. 16 ✓ “When AI-supported ideation is measured using the continuous variable Idea Request Index, the results are consistent with those reported above.” |

*Why E9_col12 is the main estimate:* Preferred extended specification total effect

### E10 — In task1, ai versus ai on similarity, for Residualized number of queries

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_col1 | supporting | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row Residualized number of queries | Parsimonious Direct with Idea request |  |  |  |  |  |  | 212 | 0.089*** | 0.089 | regression_coefficient |  | 0.007 |  |  | *** |  |  | p. 15 ✓ “Residualized number of queries \| 0.089*** \| \| \| 0.089*** \| \| \| 0.078*** \| \| \| 0.078*** \| \|” |  |
| E10_col4 | main | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row Residualized number of queries | Extended Direct with Idea request |  |  |  |  |  |  | 212 | 0.089*** | 0.089 | regression_coefficient |  | 0.007 |  |  | *** |  |  | p. 15 ✓ “Residualized number of queries \| 0.089*** \| \| \| 0.089*** \| \| \| 0.078*** \| \| \| 0.078*** \| \|” | p. 14 ✓ “The residualized number of queries, which captures AI interaction intensity orthogonal to the ideation decision, has a positive and statistically significant effect on Similarity” |
| E10_col7 | supporting | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (7), row Residualized number of queries | Parsimonious Direct with Idea request index |  |  |  |  |  |  | 212 | 0.078*** | 0.078 | regression_coefficient |  | 0.008 |  |  | *** |  |  | p. 15 ✓ “Residualized number of queries \| 0.089*** \| \| \| 0.089*** \| \| \| 0.078*** \| \| \| 0.078*** \| \|” |  |
| E10_col10 | supporting | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (10), row Residualized number of queries | Extended Direct with Idea request index |  |  |  |  |  |  | 212 | 0.078*** | 0.078 | regression_coefficient |  | 0.007 |  |  | *** |  |  | p. 15 ✓ “Residualized number of queries \| 0.089*** \| \| \| 0.089*** \| \| \| 0.078*** \| \| \| 0.078*** \| \|” |  |

*Why E10_col4 is the main estimate:* Preferred extended specification direct effect, explicitly discussed in text

### E11 — In task1, ai versus ai on score, for Residualized number of queries

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_col1 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row Residualized number of queries | Parsimonious Direct with Idea request |  |  |  |  |  |  | 212 | 0.123* | 0.123 | regression_coefficient |  | 0.057 |  |  | * |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” |  |
| E11_col2 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row Residualized number of queries | Parsimonious Indirect with Idea request |  |  |  |  |  |  | 212 | 0.078* | 0.078 | regression_coefficient |  | 0.038 |  |  | * |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” |  |
| E11_col3 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row Residualized number of queries | Parsimonious Total with Idea request |  |  |  |  |  |  | 212 | 0.201*** | 0.201 | regression_coefficient |  | 0.045 |  |  | *** |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” |  |
| E11_col4 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Residualized number of queries | Extended Direct with Idea request |  |  |  |  |  |  | 212 | 0.122* | 0.122 | regression_coefficient |  | 0.056 |  |  | * |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” |  |
| E11_col5 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row Residualized number of queries | Extended Indirect with Idea request |  |  |  |  |  |  | 212 | 0.076 | 0.076 | regression_coefficient |  | 0.039 |  |  |  |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” |  |
| E11_col6 | main | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (6), row Residualized number of queries | Extended Total with Idea request |  |  |  |  |  |  | 212 | 0.198*** | 0.198 | regression_coefficient |  | 0.045 |  |  | *** |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” | p. 16 ✓ “The residualized number of queries has a positive effect on creativity scores” |
| E11_col7 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (7), row Residualized number of queries | Parsimonious Direct with Idea request index |  |  |  |  |  |  | 212 | 0.109* | 0.109 | regression_coefficient |  | 0.054 |  |  | * |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” |  |
| E11_col8 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (8), row Residualized number of queries | Parsimonious Indirect with Idea request index |  |  |  |  |  |  | 212 | 0.074* | 0.074 | regression_coefficient |  | 0.034 |  |  | * |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” |  |
| E11_col9 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (9), row Residualized number of queries | Parsimonious Total with Idea request index |  |  |  |  |  |  | 212 | 0.183*** | 0.183 | regression_coefficient |  | 0.044 |  |  | *** |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” |  |
| E11_col10 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (10), row Residualized number of queries | Extended Direct with Idea request index |  |  |  |  |  |  | 212 | 0.107* | 0.107 | regression_coefficient |  | 0.054 |  |  | * |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” |  |
| E11_col11 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (11), row Residualized number of queries | Extended Indirect with Idea request index |  |  |  |  |  |  | 212 | 0.073* | 0.073 | regression_coefficient |  | 0.034 |  |  | * |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” |  |
| E11_col12 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (12), row Residualized number of queries | Extended Total with Idea request index |  |  |  |  |  |  | 212 | 0.180*** | 0.18 | regression_coefficient |  | 0.044 |  |  | *** |  |  | p. 15 ✓ “Residualized number of queries \| 0.123* \| 0.078* \| 0.201*** \| 0.122* \| 0.076 \| 0.198*** \| 0.109* \| 0.074* \| 0.183*** \| 0.107* \| 0.073* \| 0.180***” |  |

*Why E11_col6 is the main estimate:* Preferred extended specification total effect, discussed in text

### E12 — In task1, ai versus ai on ai_use, for Individual characteristics

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 4, col AI (use) (Probit AME) (1), row Number of books owned | Probit AME |  |  |  |  |  |  | 212 | -0.069* | -0.069 | regression_coefficient | probability | 0.028 |  |  |  |  |  | p. 18 ✓ “Number of books owned -0.069*” | p. 2 ✓ “cultural capital (proxied by books owned) predicts lower AI use” |
| est_E12_2 | supporting | Table 4, col AI (use) (Probit AME) (1), row AI exposure | Probit AME |  |  |  |  |  |  | 212 | 0.045* | 0.045 | regression_coefficient | probability | 0.02 |  |  |  |  |  | p. 18 ✓ “AI exposure 0.045*” | p. 2 ✓ “while prior AI exposure predicts higher use” |

*Why est_E12_1 is the main estimate:* Cultural capital predicts lower AI use.

### E13 — In task1, ai versus ai on queries, for Individual characteristics

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_male | supporting | Table 4, col Number of queries filled (Oprobit) (2), row Male | Male |  |  |  |  |  |  | 212 | 0.084 | 0.084 | regression_coefficient |  | 0.152 |  |  |  |  |  | p. 18 ✓ “Male \| 0.028 \| 0.084 \| 0.006 \| 0.037 \| 0.054” |  |
| E13_dat | supporting | Table 4, col Number of queries filled (Oprobit) (2), row DAT score | DAT score |  |  |  |  |  |  | 212 | 0.250 | 0.25 | regression_coefficient |  | 0.47 |  |  |  |  |  | p. 18 ✓ “DAT score \| 0.218 \| 0.250 \| 0.068 \| 0.335* \| 0.252” |  |
| E13_books | main | Table 4, col Number of queries filled (Oprobit) (2), row Number of books owned | Number of books owned |  |  |  |  |  |  | 212 | -0.151* | -0.151 | regression_coefficient |  | 0.074 |  |  | * |  |  | p. 18 ✓ “Number of books owned \| -0.069* \| -0.151* \| -0.052** \| -0.066* \| -0.060*” | p. 2 ✓ “cultural capital (proxied by books owned) predicts lower AI use” |
| E13_ai_exp | supporting | Table 4, col Number of queries filled (Oprobit) (2), row AI exposure | AI exposure |  |  |  |  |  |  | 212 | 0.202*** | 0.202 | regression_coefficient |  | 0.054 |  |  | *** |  |  | p. 18 ✓ “AI exposure \| 0.045* \| 0.202*** \| 0.063*** \| 0.045 \| 0.044*” | p. 2 ✓ “while prior AI exposure predicts higher use” |

*Why E13_books is the main estimate:* Explicitly highlighted in the text

### E14 — In task1, ai versus ai on similarity, for Individual characteristics

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_male | supporting | Table 4, col Similarity (OLS) (3), row Male | Male |  |  |  |  |  |  | 212 | 0.006 | 0.006 | regression_coefficient |  | 0.04 |  |  |  |  |  | p. 18 ✓ “Male \| 0.028 \| 0.084 \| 0.006 \| 0.037 \| 0.054” |  |
| E14_dat | supporting | Table 4, col Similarity (OLS) (3), row DAT score | DAT score |  |  |  |  |  |  | 212 | 0.068 | 0.068 | regression_coefficient |  | 0.12 |  |  |  |  |  | p. 18 ✓ “DAT score \| 0.218 \| 0.250 \| 0.068 \| 0.335* \| 0.252” |  |
| E14_books | main | Table 4, col Similarity (OLS) (3), row Number of books owned | Number of books owned |  |  |  |  |  |  | 212 | -0.052** | -0.052 | regression_coefficient |  | 0.019 |  |  | ** |  |  | p. 18 ✓ “Number of books owned \| -0.069* \| -0.151* \| -0.052** \| -0.066* \| -0.060*” | p. 18 ✓ “cultural capital... is negatively associated with all measures of AI use” |
| E14_ai_exp | supporting | Table 4, col Similarity (OLS) (3), row AI exposure | AI exposure |  |  |  |  |  |  | 212 | 0.063*** | 0.063 | regression_coefficient |  | 0.014 |  |  | *** |  |  | p. 18 ✓ “AI exposure \| 0.045* \| 0.202*** \| 0.063*** \| 0.045 \| 0.044*” | p. 18 ✓ “prior exposure to AI technologies... is positively associated with all dimensions of AI use” |

*Why E14_books is the main estimate:* Explicitly highlighted in the text

### E15 — In task1, ai versus ai on idea_request, for Individual characteristics

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_male | supporting | Table 4, col Idea request (Probit AME) (4), row Male | Male |  |  |  |  |  |  | 212 | 0.037 | 0.037 | regression_coefficient |  | 0.068 |  |  |  |  |  | p. 18 ✓ “Male \| 0.028 \| 0.084 \| 0.006 \| 0.037 \| 0.054” |  |
| E15_dat | supporting | Table 4, col Idea request (Probit AME) (4), row DAT score | DAT score |  |  |  |  |  |  | 212 | 0.335* | 0.335 | regression_coefficient |  | 0.154 |  |  | * |  |  | p. 18 ✓ “DAT score \| 0.218 \| 0.250 \| 0.068 \| 0.335* \| 0.252” |  |
| E15_books | main | Table 4, col Idea request (Probit AME) (4), row Number of books owned | Number of books owned |  |  |  |  |  |  | 212 | -0.066* | -0.066 | regression_coefficient |  | 0.033 |  |  | * |  |  | p. 18 ✓ “Number of books owned \| -0.069* \| -0.151* \| -0.052** \| -0.066* \| -0.060*” | p. 18 ✓ “cultural capital... is negatively associated with all measures of AI use” |
| E15_ai_exp | supporting | Table 4, col Idea request (Probit AME) (4), row AI exposure | AI exposure |  |  |  |  |  |  | 212 | 0.045 | 0.045 | regression_coefficient |  | 0.025 |  |  |  |  |  | p. 18 ✓ “AI exposure \| 0.045* \| 0.202*** \| 0.063*** \| 0.045 \| 0.044*” | p. 18 ✓ “prior exposure to AI technologies... is positively associated with all dimensions of AI use” |

*Why E15_books is the main estimate:* Explicitly highlighted in the text

### E16 — In task1, ai versus ai on idea_request_index, for Individual characteristics

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_male | supporting | Table 4, col Idea request index (OLS) (5), row Male | Male |  |  |  |  |  |  | 212 | 0.054 | 0.054 | regression_coefficient |  | 0.059 |  |  |  |  |  | p. 18 ✓ “Male \| 0.028 \| 0.084 \| 0.006 \| 0.037 \| 0.054” |  |
| E16_dat | supporting | Table 4, col Idea request index (OLS) (5), row DAT score | DAT score |  |  |  |  |  |  | 212 | 0.252 | 0.252 | regression_coefficient |  | 0.128 |  |  |  |  |  | p. 18 ✓ “DAT score \| 0.218 \| 0.250 \| 0.068 \| 0.335* \| 0.252” |  |
| E16_books | main | Table 4, col Idea request index (OLS) (5), row Number of books owned | Number of books owned |  |  |  |  |  |  | 212 | -0.060* | -0.06 | regression_coefficient |  | 0.03 |  |  | * |  |  | p. 18 ✓ “Number of books owned \| -0.069* \| -0.151* \| -0.052** \| -0.066* \| -0.060*” | p. 18 ✓ “cultural capital... is negatively associated with all measures of AI use” |
| E16_ai_exp | supporting | Table 4, col Idea request index (OLS) (5), row AI exposure | AI exposure |  |  |  |  |  |  | 212 | 0.044* | 0.044 | regression_coefficient |  | 0.02 |  |  | * |  |  | p. 18 ✓ “AI exposure \| 0.045* \| 0.202*** \| 0.063*** \| 0.045 \| 0.044*” | p. 18 ✓ “prior exposure to AI technologies... is positively associated with all dimensions of AI use” |

*Why E16_books is the main estimate:* Explicitly highlighted in the text

### E17 — In task1, tournament versus lottery on score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | Table 5, col Score (OLS) (1), row Tournament | OLS, relative to Lottery baseline |  |  |  |  |  |  | 360 | 0.103 | 0.103 | mean_difference | points | 0.17 |  |  |  |  |  | p. 20 ✓ “Tournament 0.103” | p. 19 ✓ “neither the tournament nor the piece-rate scheme is associated with changes in the final score” |
| est_E17_2 | robustness | Table 1, panel Performance and Subjective Variables, col T (1), row Average score | Descriptive means | 49 | 5.816 | 1.311 | 52 | 5.615 | 1.317 | 101 |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “Average score 5.615” |  |

*Why est_E17_1 is the main estimate:* Neither tournament nor piece-rate is associated with changes in the final score.

### E18 — In task1, piece_rate versus lottery on score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | Table 5, col Score (OLS) (1), row Piece Rate | OLS, relative to Lottery baseline |  |  |  |  |  |  | 360 | -0.045 | -0.045 | mean_difference | points | 0.173 |  |  |  |  |  | p. 20 ✓ “Piece Rate -0.045” |  |

*Why est_E18_1 is the main estimate:* Piece-rate scheme is not associated with changes in score.

### E19 — In task1, tournament versus lottery on chars, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table 5, col Number of characters (OLS) (2), row Tournament | Tournament dummy OLS |  |  |  |  |  |  | 360 | 13.106 | 13.106 | regression_coefficient |  | 33.999 |  |  |  |  |  | p. 20 ✓ “Tournament \| 0.103 \| 13.106 \| -0.133 \| 0.028 \| -0.665 \| -0.018 \| -0.098 \| -0.049” | p. 19 ✓ “the amount of text produced, measured by the number of characters (column 2), does not vary across incentive schemes.” |

*Why E19_main is the main estimate:* Only estimate for this effect

### E20 — In task1, piece_rate versus lottery on chars, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 5, col Number of characters (OLS) (2), row Piece Rate | Piece rate dummy OLS |  |  |  |  |  |  | 360 | 18.290 | 18.29 | regression_coefficient |  | 40.661 |  |  |  |  |  | p. 20 ✓ “Piece Rate \| -0.045 \| 18.290 \| -0.600 \| -0.113 \| -0.177 \| -0.085 \| -0.048 \| -0.033” | p. 19 ✓ “the amount of text produced, measured by the number of characters (column 2), does not vary across incentive schemes.” |

*Why E20_main is the main estimate:* Only estimate for this effect

### E22 — In task1, ai versus no_ai on chars, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | Table 5, col Number of characters (OLS) (2), row AI | OLS, full sample |  |  |  |  |  |  | 360 | 84.268** | 84.268 | mean_difference | characters | 31.587 |  |  |  |  |  | p. 20 ✗ “AI 84.268**” |  |

*Why est_E22_1 is the main estimate:* Table 5 estimates the AI dummy on text length.

### E23 — In task1, ai_tournament versus ai_lottery on ai_use, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 5, col AI (use) (Probit AME) (4), row Tournament | Tournament dummy Probit AME |  |  |  |  |  |  | 212 | 0.028 | 0.028 | regression_coefficient |  | 0.066 |  |  |  |  |  | p. 20 ✓ “Tournament \| 0.103 \| 13.106 \| -0.133 \| 0.028 \| -0.665 \| -0.018 \| -0.098 \| -0.049” | p. 19 ✓ “Columns (4)–(8) show that the probability of using AI... do not substantially vary across the incentive schemes” |

*Why E23_main is the main estimate:* Only estimate for this effect

### E24 — In task1, ai_piece_rate versus ai_lottery on ai_use, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table 5, col AI (use) (Probit AME) (4), row Piece Rate | Piece rate dummy Probit AME |  |  |  |  |  |  | 212 | -0.113 | -0.113 | regression_coefficient |  | 0.079 |  |  |  |  |  | p. 20 ✓ “Piece Rate \| -0.045 \| 18.290 \| -0.600 \| -0.113 \| -0.177 \| -0.085 \| -0.048 \| -0.033” | p. 19 ✓ “Columns (4)–(8) show that the probability of using AI... do not substantially vary across the incentive schemes” |

*Why E24_main is the main estimate:* Only estimate for this effect

### E25 — In task1, ai_tournament versus ai_lottery on queries, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table 5, col Number of queries filled (OLS) (5), row Tournament | Tournament dummy OLS |  |  |  |  |  |  | 212 | -0.665 | -0.665 | regression_coefficient |  | 0.537 |  |  |  |  |  | p. 20 ✓ “Tournament \| 0.103 \| 13.106 \| -0.133 \| 0.028 \| -0.665 \| -0.018 \| -0.098 \| -0.049” |  |

*Why E25_main is the main estimate:* Only estimate for this effect

### E26 — In task1, ai_piece_rate versus ai_lottery on queries, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table 5, col Number of queries filled (OLS) (5), row Piece Rate | Piece rate dummy OLS |  |  |  |  |  |  | 212 | -0.177 | -0.177 | regression_coefficient |  | 0.654 |  |  |  |  |  | p. 20 ✓ “Piece Rate \| -0.045 \| 18.290 \| -0.600 \| -0.113 \| -0.177 \| -0.085 \| -0.048 \| -0.033” |  |

*Why E26_main is the main estimate:* Only estimate for this effect

### E27 — In task1, ai_tournament versus ai_lottery on similarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table 5, col Similarity (OLS) (6), row Tournament | Tournament dummy OLS |  |  |  |  |  |  | 212 | -0.018 | -0.018 | regression_coefficient |  | 0.049 |  |  |  |  |  | p. 20 ✓ “Tournament \| 0.103 \| 13.106 \| -0.133 \| 0.028 \| -0.665 \| -0.018 \| -0.098 \| -0.049” |  |

*Why E27_main is the main estimate:* Only estimate for this effect

### E28 — In task1, ai_piece_rate versus ai_lottery on similarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table 5, col Similarity (OLS) (6), row Piece Rate | Piece rate dummy OLS |  |  |  |  |  |  | 212 | -0.085 | -0.085 | regression_coefficient |  | 0.055 |  |  |  |  |  | p. 20 ✓ “Piece Rate \| -0.045 \| 18.290 \| -0.600 \| -0.113 \| -0.177 \| -0.085 \| -0.048 \| -0.033” |  |

*Why E28_main is the main estimate:* Only estimate for this effect

### E29 — In task1, ai_tournament versus ai_lottery on idea_request, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table 5, col Idea request (Probit AME) (7), row Tournament | Tournament dummy Probit AME |  |  |  |  |  |  | 212 | -0.098 | -0.098 | regression_coefficient |  | 0.082 |  |  |  |  |  | p. 20 ✓ “Tournament \| 0.103 \| 13.106 \| -0.133 \| 0.028 \| -0.665 \| -0.018 \| -0.098 \| -0.049” |  |

*Why E29_main is the main estimate:* Only estimate for this effect

### E30 — In task1, ai_piece_rate versus ai_lottery on idea_request, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table 5, col Idea request (Probit AME) (7), row Piece Rate | Piece rate dummy Probit AME |  |  |  |  |  |  | 212 | -0.048 | -0.048 | regression_coefficient |  | 0.09 |  |  |  |  |  | p. 20 ✓ “Piece Rate \| -0.045 \| 18.290 \| -0.600 \| -0.113 \| -0.177 \| -0.085 \| -0.048 \| -0.033” |  |

*Why E30_main is the main estimate:* Only estimate for this effect

### E31 — In task1, ai_tournament versus ai_lottery on idea_request_index, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table 5, col Idea request index (OLS) (8), row Tournament | Tournament dummy OLS |  |  |  |  |  |  | 212 | -0.049 | -0.049 | regression_coefficient |  | 0.068 |  |  |  |  |  | p. 20 ✓ “Tournament \| 0.103 \| 13.106 \| -0.133 \| 0.028 \| -0.665 \| -0.018 \| -0.098 \| -0.049” |  |

*Why E31_main is the main estimate:* Only estimate for this effect

### E32 — In task1, ai_piece_rate versus ai_lottery on idea_request_index, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Table 5, col Idea request index (OLS) (8), row Piece Rate | Piece rate dummy OLS |  |  |  |  |  |  | 212 | -0.033 | -0.033 | regression_coefficient |  | 0.077 |  |  |  |  |  | p. 20 ✓ “Piece Rate \| -0.045 \| 18.290 \| -0.600 \| -0.113 \| -0.177 \| -0.085 \| -0.048 \| -0.033” |  |

*Why E32_main is the main estimate:* Only estimate for this effect

### E33 — In task1, ai versus ai on similarity, for AI-first keywords

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_col1 | supporting | Table 1 (p. 53), panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row AI-first keywords | Parsimonious Direct |  |  |  |  |  |  | 212 | 0.133*** | 0.133 | regression_coefficient |  | 0.005 |  |  | *** |  |  | p. 53 ✓ “AI-first keywords \| 0.133*** \| \| \| 0.134*** \| \|” |  |
| E33_col4 | main | Table 1 (p. 53), panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row AI-first keywords | Extended Direct |  |  |  |  |  |  | 212 | 0.134*** | 0.134 | regression_coefficient |  | 0.005 |  |  | *** |  |  | p. 53 ✓ “AI-first keywords \| 0.133*** \| \| \| 0.134*** \| \|” |  |

*Why E33_col4 is the main estimate:* Extended specification

### E34 — In task1, ai versus ai on similarity, for User-first keywords

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_col1 | supporting | Table 1 (p. 53), panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row User-first keywords | Parsimonious Direct |  |  |  |  |  |  | 212 | 0.116*** | 0.116 | regression_coefficient |  | 0.008 |  |  | *** |  |  | p. 53 ✓ “User-first keywords \| 0.116*** \| \| \| 0.116*** \| \|” |  |
| E34_col4 | main | Table 1 (p. 53), panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row User-first keywords | Extended Direct |  |  |  |  |  |  | 212 | 0.116*** | 0.116 | regression_coefficient |  | 0.008 |  |  | *** |  |  | p. 53 ✓ “User-first keywords \| 0.116*** \| \| \| 0.116*** \| \|” |  |

*Why E34_col4 is the main estimate:* Extended specification

### E35 — In task1, ai versus ai on score, for AI-first keywords

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_col1 | supporting | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row AI-first keywords | Parsimonious Direct |  |  |  |  |  |  | 212 | 0.065 | 0.065 | regression_coefficient |  | 0.098 |  |  |  |  |  | p. 53 ✓ “AI-first keywords \| 0.065 \| 0.202* \| 0.267*** \| 0.074 \| 0.196* \| 0.270***” |  |
| E35_col2 | supporting | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row AI-first keywords | Parsimonious Indirect |  |  |  |  |  |  | 212 | 0.202* | 0.202 | regression_coefficient |  | 0.081 |  |  | * |  |  | p. 53 ✓ “AI-first keywords \| 0.065 \| 0.202* \| 0.267*** \| 0.074 \| 0.196* \| 0.270***” |  |
| E35_col3 | supporting | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row AI-first keywords | Parsimonious Total |  |  |  |  |  |  | 212 | 0.267*** | 0.267 | regression_coefficient |  | 0.067 |  |  | *** |  |  | p. 53 ✓ “AI-first keywords \| 0.065 \| 0.202* \| 0.267*** \| 0.074 \| 0.196* \| 0.270***” |  |
| E35_col4 | supporting | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Direct (4), row AI-first keywords | Extended Direct |  |  |  |  |  |  | 212 | 0.074 | 0.074 | regression_coefficient |  | 0.097 |  |  |  |  |  | p. 53 ✓ “AI-first keywords \| 0.065 \| 0.202* \| 0.267*** \| 0.074 \| 0.196* \| 0.270***” |  |
| E35_col5 | supporting | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row AI-first keywords | Extended Indirect |  |  |  |  |  |  | 212 | 0.196* | 0.196 | regression_coefficient |  | 0.082 |  |  | * |  |  | p. 53 ✓ “AI-first keywords \| 0.065 \| 0.202* \| 0.267*** \| 0.074 \| 0.196* \| 0.270***” |  |
| E35_col6 | main | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Total (6), row AI-first keywords | Extended Total |  |  |  |  |  |  | 212 | 0.270*** | 0.27 | regression_coefficient |  | 0.066 |  |  | *** |  |  | p. 53 ✓ “AI-first keywords \| 0.065 \| 0.202* \| 0.267*** \| 0.074 \| 0.196* \| 0.270***” | p. 22 ✓ “our results on the positive effects of AI-assisted ideation on creative performance continue to hold” |

*Why E35_col6 is the main estimate:* Extended specification total effect

### E36 — In task1, ai versus ai on score, for User-first keywords

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_col1 | supporting | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row User-first keywords | Parsimonious Direct |  |  |  |  |  |  | 212 | -0.118 | -0.118 | regression_coefficient |  | 0.095 |  |  |  |  |  | p. 53 ✓ “User-first keywords \| -0.118 \| 0.176* \| 0.058 \| -0.111 \| 0.170* \| 0.059” |  |
| E36_col2 | supporting | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row User-first keywords | Parsimonious Indirect |  |  |  |  |  |  | 212 | 0.176* | 0.176 | regression_coefficient |  | 0.073 |  |  | * |  |  | p. 53 ✓ “User-first keywords \| -0.118 \| 0.176* \| 0.058 \| -0.111 \| 0.170* \| 0.059” |  |
| E36_col3 | supporting | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row User-first keywords | Parsimonious Total |  |  |  |  |  |  | 212 | 0.058 | 0.058 | regression_coefficient |  | 0.067 |  |  |  |  |  | p. 53 ✓ “User-first keywords \| -0.118 \| 0.176* \| 0.058 \| -0.111 \| 0.170* \| 0.059” |  |
| E36_col4 | supporting | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Direct (4), row User-first keywords | Extended Direct |  |  |  |  |  |  | 212 | -0.111 | -0.111 | regression_coefficient |  | 0.094 |  |  |  |  |  | p. 53 ✓ “User-first keywords 0.116*** 0.116*** (0.008” |  |
| E36_col5 | supporting | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row User-first keywords | Extended Indirect |  |  |  |  |  |  | 212 | 0.170* | 0.17 | regression_coefficient |  | 0.073 |  |  | * |  |  | p. 53 ✓ “User-first keywords \| -0.118 \| 0.176* \| 0.058 \| -0.111 \| 0.170* \| 0.059” |  |
| E36_col6 | main | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Total (6), row User-first keywords | Extended Total |  |  |  |  |  |  | 212 | 0.059 | 0.059 | regression_coefficient |  | 0.066 |  |  |  |  |  | p. 53 ✓ “User-first keywords \| -0.118 \| 0.176* \| 0.058 \| -0.111 \| 0.170* \| 0.059” |  |

*Why E36_col6 is the main estimate:* Extended specification total effect

### E37 — In task1, no_ai versus no_ai on score, for Number of characters

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_1 | main | Table 2, col AI=0 (4), row Number of characters | OLS, No-AI sample |  |  |  |  |  |  | 148 | 1.36x10-3** | 0.00136 | regression_coefficient | points per character | 0.000398 |  |  |  |  |  | p. 13 ✓ “Number of characters” | p. 12 ✓ “Only in the no-AI sample, Number of characters is strongly associated with higher scores.” |

*Why est_E37_1 is the main estimate:* Number of characters is strongly associated with higher scores in the No-AI sample.

### E38 — In task1, ai versus ai on score, for Number of characters

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_1 | main | Table 2, col AI=1 (5), row Number of characters | OLS, AI sample |  |  |  |  |  |  | 212 | 4.78x10-4 | 0.000478 | regression_coefficient | points per character | 0.000382 |  |  |  |  |  | p. 13 ✓ “Number of characters” | p. 12 ✓ “This suggests that, with AI support, writing length becomes less informative about the quality of the final output.” |

*Why est_E38_1 is the main estimate:* The positive effect of writing length on performance disappears when AI is available.

### E39 — In task1, no_ai versus no_ai on score, for DAT score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_dat | main | Table 2, col AI=0 (4), row DAT score | Linear term of DAT score on score, AI=0 sample |  |  |  |  |  |  | 148 | 0.805*** | 0.805 | regression_coefficient |  | 0.11 |  |  | *** |  |  | p. 13 ✓ “DAT score \| 0.606** \| 0.578** \| 0.597** \| 0.805*** \| -0.067” | p. 12 ✓ “only in the no-AI sample we do observe a significant inverted-U relationship between performance and baseline creative potential, measured by the DAT score.” |
| E39_dat2 | supporting | Table 2, col AI=0 (4), row DAT score2 | Squared term of DAT score on score, AI=0 sample |  |  |  |  |  |  | 148 | -0.005*** | -0.005 | regression_coefficient |  | 0.001 |  |  | *** |  |  | p. 13 ✓ “DAT score2 \| -0.004** \| -0.003** \| -0.004** \| -0.005*** \| 0.000” | p. 12 ✓ “only in the no-AI sample we do observe a significant inverted-U relationship between performance and baseline creative potential, measured by the DAT score.” |

*Why E39_dat is the main estimate:* Explicitly discussed in text

### E40 — In task1, ai versus ai on score, for DAT score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_dat | main | Table 2, col AI=1 (5), row DAT score | Linear term of DAT score on score, AI=1 sample |  |  |  |  |  |  | 212 | -0.067 | -0.067 | regression_coefficient |  | 0.477 |  |  |  |  |  | p. 13 ✓ “DAT score \| 0.606** \| 0.578** \| 0.597** \| 0.805*** \| -0.067” | p. 16 ✓ “levels: ∗∗∗ p<0.001, ∗∗ p<0.01, ∗ p<0.05. terms are highly significant only in Column (4), suggesting that AI assistance attenuates the relationship between individual baseline creative potential and creative performance” |
| E40_dat2 | supporting | Table 2, col AI=1 (5), row DAT score2 | Squared term of DAT score on score, AI=1 sample |  |  |  |  |  |  | 212 | 0.000 | 0.0 | regression_coefficient |  | 0.003 |  |  |  |  |  | p. 13 ✓ “DAT score2 \| -0.004** \| -0.003** \| -0.004** \| -0.005*** \| 0.000” | p. 16 ✓ “levels: ∗∗∗ p<0.001, ∗∗ p<0.01, ∗ p<0.05. terms are highly significant only in Column (4), suggesting that AI assistance attenuates the relationship between individual baseline creative potential and creative performance” |

*Why E40_dat is the main estimate:* Discussed in text as comparison to AI=0 sample

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Columns 1, 2, 3: Effect of Number of characters, Male, DAT score, DAT score2 on score as covariates in the full sample regressions
- Table 2, Columns 3, 5: Quadratic effect of Number of queries filled on score
- Table 2, Columns 1, 2, 3, 4, 5: Quadratic effect of DAT score on score
- Table 3, Panel A & B: Effect of covariates (Number of characters, Male, DAT score, DAT score2, Residualized number of queries2) on similarity and score
- Table 4, Columns 1 to 5: Effect of covariates (Male, DAT score, DAT score2) on AI usage measures
- Table 1 (p. 53), Panel A & B: Effect of covariates on similarity and score in the keyword models

*Pass c was asked in 2 request(s) of 39, 25 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 360 (p. 8 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 7 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Creative writing task" |
| task_label | "writing" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Participants were randomly assigned to different incentive schemes (Lottery, Tournament, Piece-rate) and AI availability conditions." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | 148 (p. 13 ✓) |
| arm_description | "No access to generative AI" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI access" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | 212 (p. 13 ✓) |
| arm_description | "Access to a generative AI assistant (ChatGPT-4.2 API)" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4.2 API" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI (active use)" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Access to ChatGPT-4.2 API and actively submitted at least one query" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4.2 API" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI (no use)" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Access to ChatGPT-4.2 API but did not submit any queries" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4.2 API" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Lottery incentive" |
| is_baseline | true |
| control_type | "other" (p. 7 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Lottery payment scheme: one random participant per group receives 15 euros" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Tournament incentive" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Tournament payment scheme: winner receives 2.4 euros per point" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Piece rate incentive" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Piece-rate payment scheme: 0.6 euros per point" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Lottery incentive with AI" |
| is_baseline | true |
| control_type | "other" (p. 7 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | 62 (p. 11 ✓) |
| arm_description | "Lottery payment scheme with AI access" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4.2 API" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Tournament incentive with AI" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | 88 (p. 14 ✓) |
| arm_description | "Tournament payment scheme with AI access" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4.2 API" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Piece rate incentive with AI" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | 62 (p. 11 ✓) |
| arm_description | "Piece-rate payment scheme with AI access" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4.2 API" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 10 arm(s), 119 result row(s) (30 reference-arm rows, 69 marked main). Quotes found: 330/330.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Average creativity score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1), row AI |
| T1 | T1 | C | Average creativity score | full sample |  | main | ✓ |  |  |  | 0.299* | 0.131 |  | Table 2, col (1), row AI |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | 0.398** | 0.139 |  | Table 5, col Score (OLS) (1), row AI |
| T1 | T2 | C | Average creativity score | full sample |  | main | ✓ |  |  |  | 0.411** | 0.138 |  | Table 2, col (2), row AI (use) |
| T1 | T3 | C | Average creativity score | full sample |  | main | ✓ |  |  |  | -0.082 | 0.231 |  | Table 2, col (2), row AI (no use) |
| T1 | T1 |  | Average creativity score | interaction intensity |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (3), row Number of queries filled |
| T1 | T1 | T1 | Average creativity score | interaction intensity |  | main | ✓ |  |  |  | 0.269*** | 0.063 |  | Table 2, col (3), row Number of queries filled |
| T1 | T1 | T1 | Average creativity score | interaction intensity |  | robustness |  |  |  |  | 0.267*** | 0.062 |  | Table 2, col (5), row Number of queries filled |
| T1 | T1 |  | Reliance on AI-generated content | Idea request |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row Idea request |
| T1 | T1 | T1 | Reliance on AI-generated content | Idea request |  | main | ✓ |  |  |  | 0.303*** | 0.028 |  | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row Idea request |
| T1 | T1 |  | Reliance on AI-generated content | Idea request index |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (10), row Idea request index |
| T1 | T1 | T1 | Reliance on AI-generated content | Idea request index |  | main | ✓ |  |  |  | 0.446*** | 0.034 |  | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (10), row Idea request index |
| T1 | T1 |  | Average creativity score | Similarity |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Similarity |
| T1 | T1 | T1 | Average creativity score | Similarity |  | main | ✓ |  |  |  | 0.848* | 0.431 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Similarity |
| T1 | T1 |  | Average creativity score | Idea request |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Idea request |
| T1 | T1 | T1 | Average creativity score | Idea request |  | main | ✓ |  |  |  | 0.188 | 0.237 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Idea request |
| T1 | T1 | T1 | Average creativity score | Idea request |  | supporting |  |  |  |  | 0.257 | 0.134 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row Idea request |
| T1 | T1 |  | Active AI use | Individual characteristics |  | reference | ✓ |  |  |  |  |  |  | Table 4, col AI (use) (Probit AME) (1), row Number of books owned |
| T1 | T1 | T1 | Active AI use | Individual characteristics |  | main | ✓ |  |  |  | -0.069* | 0.028 |  | Table 4, col AI (use) (Probit AME) (1), row Number of books owned |
| T1 | T1 | T1 | Active AI use | Individual characteristics |  | supporting |  |  |  |  | 0.045* | 0.02 |  | Table 4, col AI (use) (Probit AME) (1), row AI exposure |
| T1 | C2 |  | Average creativity score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Score (OLS) (1), row Tournament |
| T1 | T4 | C2 | Average creativity score | full sample |  | main | ✓ |  |  |  | 0.103 | 0.17 |  | Table 5, col Score (OLS) (1), row Tournament |
| T1 | T4 | C2 | Average creativity score | full sample |  | robustness |  | 52 | 5.615 | 1.317 |  |  |  | Table 1, panel Performance and Subjective Variables, col T (1), row Average score |
| T1 | T5 | C2 | Average creativity score | full sample |  | main | ✓ |  |  |  | -0.045 | 0.173 |  | Table 5, col Score (OLS) (1), row Piece Rate |
| T1 | C |  | Writing length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Number of characters (OLS) (2), row AI |
| T1 | T1 | C | Writing length | full sample |  | main | ✓ |  |  |  | 84.268** | 31.587 |  | Table 5, col Number of characters (OLS) (2), row AI |
| T1 | C |  | Average creativity score | Number of characters |  | reference | ✓ |  |  |  |  |  |  | Table 2, col AI=0 (4), row Number of characters |
| T1 | C | C | Average creativity score | Number of characters |  | main | ✓ |  |  |  | 1.36x10-3** | 0.000398 |  | Table 2, col AI=0 (4), row Number of characters |
| T1 | T1 |  | Average creativity score | Number of characters |  | reference | ✓ |  |  |  |  |  |  | Table 2, col AI=1 (5), row Number of characters |
| T1 | T1 | T1 | Average creativity score | Number of characters |  | main | ✓ |  |  |  | 4.78x10-4 | 0.000382 |  | Table 2, col AI=1 (5), row Number of characters |
| T1 | T1 | T1 | Average creativity score | Idea request index |  | supporting |  |  |  |  | 0.278 | 0.31 |  | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (7), row Idea request index |
| T1 | T1 | T1 | Average creativity score | Idea request index |  | supporting |  |  |  |  | 0.431* | 0.197 | * | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (8), row Idea request index |
| T1 | T1 | T1 | Average creativity score | Idea request index |  | supporting |  |  |  |  | 0.709** | 0.238 | ** | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (9), row Idea request index |
| T1 | T1 | T1 | Average creativity score | Idea request index |  | supporting |  |  |  |  | 0.301 | 0.31 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (10), row Idea request index |
| T1 | T1 | T1 | Average creativity score | Idea request index |  | supporting |  |  |  |  | 0.416* | 0.199 | * | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (11), row Idea request index |
| T1 | T1 |  | Average creativity score | Idea request index |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (12), row Idea request index |
| T1 | T1 | T1 | Average creativity score | Idea request index |  | main | ✓ |  |  |  | 0.718** | 0.24 | ** | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (12), row Idea request index |
| T1 | T1 | T1 | Reliance on AI-generated content | Residualized number of queries |  | supporting |  |  |  |  | 0.089*** | 0.007 | *** | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row Residualized number of queries |
| T1 | T1 |  | Reliance on AI-generated content | Residualized number of queries |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row Residualized number of queries |
| T1 | T1 | T1 | Reliance on AI-generated content | Residualized number of queries |  | main | ✓ |  |  |  | 0.089*** | 0.007 | *** | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row Residualized number of queries |
| T1 | T1 | T1 | Reliance on AI-generated content | Residualized number of queries |  | supporting |  |  |  |  | 0.078*** | 0.008 | *** | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (7), row Residualized number of queries |
| T1 | T1 | T1 | Reliance on AI-generated content | Residualized number of queries |  | supporting |  |  |  |  | 0.078*** | 0.007 | *** | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (10), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | supporting |  |  |  |  | 0.123* | 0.057 | * | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | supporting |  |  |  |  | 0.078* | 0.038 | * | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | supporting |  |  |  |  | 0.201*** | 0.045 | *** | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | supporting |  |  |  |  | 0.122* | 0.056 | * | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | supporting |  |  |  |  | 0.076 | 0.039 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row Residualized number of queries |
| T1 | T1 |  | Average creativity score | Residualized number of queries |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (6), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | main | ✓ |  |  |  | 0.198*** | 0.045 | *** | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (6), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | supporting |  |  |  |  | 0.109* | 0.054 | * | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (7), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | supporting |  |  |  |  | 0.074* | 0.034 | * | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (8), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | supporting |  |  |  |  | 0.183*** | 0.044 | *** | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (9), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | supporting |  |  |  |  | 0.107* | 0.054 | * | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (10), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | supporting |  |  |  |  | 0.073* | 0.034 | * | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (11), row Residualized number of queries |
| T1 | T1 | T1 | Average creativity score | Residualized number of queries |  | supporting |  |  |  |  | 0.180*** | 0.044 | *** | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (12), row Residualized number of queries |
| T1 | T1 | T1 | Interaction intensity | Individual characteristics |  | supporting |  |  |  |  | 0.084 | 0.152 |  | Table 4, col Number of queries filled (Oprobit) (2), row Male |
| T1 | T1 | T1 | Interaction intensity | Individual characteristics |  | supporting |  |  |  |  | 0.250 | 0.47 |  | Table 4, col Number of queries filled (Oprobit) (2), row DAT score |
| T1 | T1 |  | Interaction intensity | Individual characteristics |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Number of queries filled (Oprobit) (2), row Number of books owned |
| T1 | T1 | T1 | Interaction intensity | Individual characteristics |  | main | ✓ |  |  |  | -0.151* | 0.074 | * | Table 4, col Number of queries filled (Oprobit) (2), row Number of books owned |
| T1 | T1 | T1 | Interaction intensity | Individual characteristics |  | supporting |  |  |  |  | 0.202*** | 0.054 | *** | Table 4, col Number of queries filled (Oprobit) (2), row AI exposure |
| T1 | T1 | T1 | Reliance on AI-generated content | Individual characteristics |  | supporting |  |  |  |  | 0.006 | 0.04 |  | Table 4, col Similarity (OLS) (3), row Male |
| T1 | T1 | T1 | Reliance on AI-generated content | Individual characteristics |  | supporting |  |  |  |  | 0.068 | 0.12 |  | Table 4, col Similarity (OLS) (3), row DAT score |
| T1 | T1 |  | Reliance on AI-generated content | Individual characteristics |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Similarity (OLS) (3), row Number of books owned |
| T1 | T1 | T1 | Reliance on AI-generated content | Individual characteristics |  | main | ✓ |  |  |  | -0.052** | 0.019 | ** | Table 4, col Similarity (OLS) (3), row Number of books owned |
| T1 | T1 | T1 | Reliance on AI-generated content | Individual characteristics |  | supporting |  |  |  |  | 0.063*** | 0.014 | *** | Table 4, col Similarity (OLS) (3), row AI exposure |
| T1 | T1 | T1 | Ideation request dummy | Individual characteristics |  | supporting |  |  |  |  | 0.037 | 0.068 |  | Table 4, col Idea request (Probit AME) (4), row Male |
| T1 | T1 | T1 | Ideation request dummy | Individual characteristics |  | supporting |  |  |  |  | 0.335* | 0.154 | * | Table 4, col Idea request (Probit AME) (4), row DAT score |
| T1 | T1 |  | Ideation request dummy | Individual characteristics |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Idea request (Probit AME) (4), row Number of books owned |
| T1 | T1 | T1 | Ideation request dummy | Individual characteristics |  | main | ✓ |  |  |  | -0.066* | 0.033 | * | Table 4, col Idea request (Probit AME) (4), row Number of books owned |
| T1 | T1 | T1 | Ideation request dummy | Individual characteristics |  | supporting |  |  |  |  | 0.045 | 0.025 |  | Table 4, col Idea request (Probit AME) (4), row AI exposure |
| T1 | T1 | T1 | Ideation request index | Individual characteristics |  | supporting |  |  |  |  | 0.054 | 0.059 |  | Table 4, col Idea request index (OLS) (5), row Male |
| T1 | T1 | T1 | Ideation request index | Individual characteristics |  | supporting |  |  |  |  | 0.252 | 0.128 |  | Table 4, col Idea request index (OLS) (5), row DAT score |
| T1 | T1 |  | Ideation request index | Individual characteristics |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Idea request index (OLS) (5), row Number of books owned |
| T1 | T1 | T1 | Ideation request index | Individual characteristics |  | main | ✓ |  |  |  | -0.060* | 0.03 | * | Table 4, col Idea request index (OLS) (5), row Number of books owned |
| T1 | T1 | T1 | Ideation request index | Individual characteristics |  | supporting |  |  |  |  | 0.044* | 0.02 | * | Table 4, col Idea request index (OLS) (5), row AI exposure |
| T1 | C2 |  | Writing length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Number of characters (OLS) (2), row Tournament |
| T1 | T4 | C2 | Writing length | full sample |  | main | ✓ |  |  |  | 13.106 | 33.999 |  | Table 5, col Number of characters (OLS) (2), row Tournament |
| T1 | T5 | C2 | Writing length | full sample |  | main | ✓ |  |  |  | 18.290 | 40.661 |  | Table 5, col Number of characters (OLS) (2), row Piece Rate |
| T1 | C3 |  | Active AI use | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col AI (use) (Probit AME) (4), row Tournament |
| T1 | T6 | C3 | Active AI use | full sample |  | main | ✓ |  |  |  | 0.028 | 0.066 |  | Table 5, col AI (use) (Probit AME) (4), row Tournament |
| T1 | T7 | C3 | Active AI use | full sample |  | main | ✓ |  |  |  | -0.113 | 0.079 |  | Table 5, col AI (use) (Probit AME) (4), row Piece Rate |
| T1 | C3 |  | Interaction intensity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Number of queries filled (OLS) (5), row Tournament |
| T1 | T6 | C3 | Interaction intensity | full sample |  | main | ✓ |  |  |  | -0.665 | 0.537 |  | Table 5, col Number of queries filled (OLS) (5), row Tournament |
| T1 | T7 | C3 | Interaction intensity | full sample |  | main | ✓ |  |  |  | -0.177 | 0.654 |  | Table 5, col Number of queries filled (OLS) (5), row Piece Rate |
| T1 | C3 |  | Reliance on AI-generated content | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Similarity (OLS) (6), row Tournament |
| T1 | T6 | C3 | Reliance on AI-generated content | full sample |  | main | ✓ |  |  |  | -0.018 | 0.049 |  | Table 5, col Similarity (OLS) (6), row Tournament |
| T1 | T7 | C3 | Reliance on AI-generated content | full sample |  | main | ✓ |  |  |  | -0.085 | 0.055 |  | Table 5, col Similarity (OLS) (6), row Piece Rate |
| T1 | C3 |  | Ideation request dummy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Idea request (Probit AME) (7), row Tournament |
| T1 | T6 | C3 | Ideation request dummy | full sample |  | main | ✓ |  |  |  | -0.098 | 0.082 |  | Table 5, col Idea request (Probit AME) (7), row Tournament |
| T1 | T7 | C3 | Ideation request dummy | full sample |  | main | ✓ |  |  |  | -0.048 | 0.09 |  | Table 5, col Idea request (Probit AME) (7), row Piece Rate |
| T1 | C3 |  | Ideation request index | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Idea request index (OLS) (8), row Tournament |
| T1 | T6 | C3 | Ideation request index | full sample |  | main | ✓ |  |  |  | -0.049 | 0.068 |  | Table 5, col Idea request index (OLS) (8), row Tournament |
| T1 | T7 | C3 | Ideation request index | full sample |  | main | ✓ |  |  |  | -0.033 | 0.077 |  | Table 5, col Idea request index (OLS) (8), row Piece Rate |
| T1 | T1 | T1 | Reliance on AI-generated content | AI-first keywords |  | supporting |  |  |  |  | 0.133*** | 0.005 | *** | Table 1 (p. 53), panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row AI-first keywords |
| T1 | T1 |  | Reliance on AI-generated content | AI-first keywords |  | reference | ✓ |  |  |  |  |  |  | Table 1 (p. 53), panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row AI-first keywords |
| T1 | T1 | T1 | Reliance on AI-generated content | AI-first keywords |  | main | ✓ |  |  |  | 0.134*** | 0.005 | *** | Table 1 (p. 53), panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row AI-first keywords |
| T1 | T1 | T1 | Reliance on AI-generated content | User-first keywords |  | supporting |  |  |  |  | 0.116*** | 0.008 | *** | Table 1 (p. 53), panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row User-first keywords |
| T1 | T1 |  | Reliance on AI-generated content | User-first keywords |  | reference | ✓ |  |  |  |  |  |  | Table 1 (p. 53), panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row User-first keywords |
| T1 | T1 | T1 | Reliance on AI-generated content | User-first keywords |  | main | ✓ |  |  |  | 0.116*** | 0.008 | *** | Table 1 (p. 53), panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row User-first keywords |
| T1 | T1 | T1 | Average creativity score | AI-first keywords |  | supporting |  |  |  |  | 0.065 | 0.098 |  | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row AI-first keywords |
| T1 | T1 | T1 | Average creativity score | AI-first keywords |  | supporting |  |  |  |  | 0.202* | 0.081 | * | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row AI-first keywords |
| T1 | T1 | T1 | Average creativity score | AI-first keywords |  | supporting |  |  |  |  | 0.267*** | 0.067 | *** | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row AI-first keywords |
| T1 | T1 | T1 | Average creativity score | AI-first keywords |  | supporting |  |  |  |  | 0.074 | 0.097 |  | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Direct (4), row AI-first keywords |
| T1 | T1 | T1 | Average creativity score | AI-first keywords |  | supporting |  |  |  |  | 0.196* | 0.082 | * | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row AI-first keywords |
| T1 | T1 |  | Average creativity score | AI-first keywords |  | reference | ✓ |  |  |  |  |  |  | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Total (6), row AI-first keywords |
| T1 | T1 | T1 | Average creativity score | AI-first keywords |  | main | ✓ |  |  |  | 0.270*** | 0.066 | *** | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Total (6), row AI-first keywords |
| T1 | T1 | T1 | Average creativity score | User-first keywords |  | supporting |  |  |  |  | -0.118 | 0.095 |  | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row User-first keywords |
| T1 | T1 | T1 | Average creativity score | User-first keywords |  | supporting |  |  |  |  | 0.176* | 0.073 | * | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row User-first keywords |
| T1 | T1 | T1 | Average creativity score | User-first keywords |  | supporting |  |  |  |  | 0.058 | 0.067 |  | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row User-first keywords |
| T1 | T1 | T1 | Average creativity score | User-first keywords |  | supporting |  |  |  |  | -0.111 | 0.094 |  | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Direct (4), row User-first keywords |
| T1 | T1 | T1 | Average creativity score | User-first keywords |  | supporting |  |  |  |  | 0.170* | 0.073 | * | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row User-first keywords |
| T1 | T1 |  | Average creativity score | User-first keywords |  | reference | ✓ |  |  |  |  |  |  | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Total (6), row User-first keywords |
| T1 | T1 | T1 | Average creativity score | User-first keywords |  | main | ✓ |  |  |  | 0.059 | 0.066 |  | Table 1 (p. 53), panel Panel B: Outcome equation (Average score), col Extended Total (6), row User-first keywords |
| T1 | C |  | Average creativity score | DAT score |  | reference | ✓ |  |  |  |  |  |  | Table 2, col AI=0 (4), row DAT score |
| T1 | C | C | Average creativity score | DAT score |  | main | ✓ |  |  |  | 0.805*** | 0.11 | *** | Table 2, col AI=0 (4), row DAT score |
| T1 | C | C | Average creativity score | DAT score |  | supporting |  |  |  |  | -0.005*** | 0.001 | *** | Table 2, col AI=0 (4), row DAT score2 |
| T1 | T1 |  | Average creativity score | DAT score |  | reference | ✓ |  |  |  |  |  |  | Table 2, col AI=1 (5), row DAT score |
| T1 | T1 | T1 | Average creativity score | DAT score |  | main | ✓ |  |  |  | -0.067 | 0.477 |  | Table 2, col AI=1 (5), row DAT score |
| T1 | T1 | T1 | Average creativity score | DAT score |  | supporting |  |  |  |  | 0.000 | 0.003 |  | Table 2, col AI=1 (5), row DAT score2 |

### Checks: 83 failing, 401 warnings

- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 148 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 212 does not appear in its quote
- **fail** `tasks[0].results[7].effect:effect_value` number_not_in_quote: effect_value = 0.267 does not appear in its quote
- **fail** `tasks[0].results[11].effect:effect_value` number_not_in_quote: effect_value = 0.446 does not appear in its quote
- **fail** `tasks[0].results[22].stats:sd` number_not_in_quote: sd = 1.317 does not appear in its quote
- **fail** `tasks[0].results[27].effect:effect_value` number_not_in_quote: effect_value = 0.00136 does not appear in its quote
- **fail** `tasks[0].results[29].effect:effect_value` number_not_in_quote: effect_value = 0.000478 does not appear in its quote
- **fail** `tasks[0].results[76].effect:se` number_not_in_quote: se = 33.999 does not appear in its quote
- **fail** `tasks[0].results[77].effect:se` number_not_in_quote: se = 40.661 does not appear in its quote
- **fail** `tasks[0].results[109].effect:effect_value` number_not_in_quote: effect_value = -0.111 does not appear in its quote
- **fail** `tasks[0].results[6]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[7]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[9]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[11]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[13]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[15]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[16]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[18]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[19]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[27]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[29]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[30]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[31]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[32]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[33]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[34]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[36]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[37]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[39]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[40]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[41]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[42]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[43]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[44]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[45]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[46]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[48]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[49]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[50]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[51]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[52]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[53]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[54]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[55]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[56]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[58]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[59]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[60]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[61]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[63]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[64]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[65]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[66]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[68]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[69]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[70]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[71]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[73]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[74]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[93]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[95]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[96]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[98]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[99]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[100]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[101]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[102]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[103]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[105]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[106]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[107]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[108]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[109]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[110]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[112]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[114]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[115]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[117]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[118]` vs_self: vs_arm equals arm
- **fail** `estimates[est_E37_1]` source_cell_mismatch: effect 0.00136 is not printed in the cited cell “1.36×10 −3**” (Table 2, row “Number of characters”, column “AI=0 (4)”)
- **fail** `estimates[est_E38_1]` source_cell_mismatch: effect 0.000478 is not printed in the cited cell “4.78×10 −4” (Table 2, row “Number of characters”, column “AI=1 (5)”)
- **fail** `estimates[est_E37_1]` effect_reported_mismatch: effect_value 0.00136 is not in effect_reported “1.36x10-3**”
- **fail** `estimates[est_E38_1]` effect_reported_mismatch: effect_value 0.000478 is not in effect_reported “4.78x10-4”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 360 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.131 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 360 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.139 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 360 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.138 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 360 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.231 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 360 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.034 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.431 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.237 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.134 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 360 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` n_not_in_quote: n = 52 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].effect:n_obs` n_not_in_quote: n_obs = 101 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:n_obs` n_not_in_quote: n_obs = 360 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.173 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 360 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 31.587 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 148 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.000398 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.000382 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.31 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.197 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.238 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.31 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.199 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.057 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 10 of 10; outcomes 9 of 9
- estimands: 39 in both runs, 0 only here, 0 only in r2
- estimates: 89 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 70/80
- design cells over 0 runs and the primary: 86 agree, 12 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[0].arms[3].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[3].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[0].arms[4].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[5].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[6].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[7].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[8].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[9].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
