# Split extraction, a trial — Human-AI Interaction in Creative Tasks: an Experimental Investigation (221ab826bf01)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 180,893 input and 98,316 output tokens, about $1.54. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Creative Writing Task | Participants completed an open-ended creative writing task under different incentive schemes, with or without access to a generative AI assistant, evaluated by independent external raters. | 360 participants, primarily students in economics-related programs | p. 3 ✓ “Participants in the laboratory experiment completed a creative writing task based on the question: "If you had the talent to create something simply with your thoughts, what would you create?"” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No AI | Participants complete the writing task without AI access. | Students | 148 | p. 16 ✓ “148” | p. 3 ✓ “participants are randomly assigned to either receive access to a large language model (ChatGPT-4.2) or not.” |
| T1 | T1 |  |  | AI Access | Participants had access to a generative AI assistant implemented via the ChatGPT-4.2 API. | Students | 212 | p. 14 ✓ “212” | p. 4 ✓ “In AI treatments, participants had access to a generative AI assistant implemented via the ChatGPT-4.2 API and embedded in the experimental interface.” |
| C2 | T1 | yes | other | Lottery | Within each group of four, one participant is randomly selected to receive 15 euros, independently of performance. | Students |  |  | p. 4 ✓ “Lottery (L): Within each group of four, one participant is randomly selected to receive 15 euros, independently of performance.” |
| T2 | T1 |  |  | Tournament | The group member with the highest average score receives 2.4 euros per point, while others receive zero. | Students |  |  | p. 4 ✓ “Tournament (T): Participants are randomly grouped in fours... The group member with the highest average score receives 2.4 euros per point” |
| T3 | T1 |  |  | Piece-Rate | Earnings equal 0.6 times the average creativity score assigned by four external evaluators. | Students |  |  | p. 4 ✓ “Piece-Rate (PR): Earnings equal 0.6 times the average creativity score assigned by four external evaluators” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_score | Average creativity score | 1 to 10 scale | up | performance | rating | productivity_quality | output | Average of the four creativity evaluations assigned to each text by external raters. | p. 6 ✓ “Creativity was measured on a 1 to 10 scale. The main outcome variable is the average of the four evaluations assigned to each text.” |
| out_length | Number of characters | characters | neutral | performance | other | productivity_time | output | The length of the final text measured in characters. | p. 11 ✓ “Number of characters is the length of the text measured in characters.” |
| out_dat | DAT score | 0 to 100 scale | up | subjective |  | secondary_outcome | worker | Computed as the average semantic distance between the words provided by the participant. | p. 11 ✓ “DAT score is the Divergent Association Test (Olson et al., 2021), computed as the average semantic distance (ranging from 0 to 100) between the words provided by the participant” |
| out_ai_use | AI (use) | dummy | up | behaviour |  | adoption_usage | worker | A binary indicator equaling 1 if the participant sent at least one query to the AI. | p. 11 ✓ “AI (use) is a dummy equal to 1 if the participant sent at least one query to the AI” |
| out_queries | Number of queries filled | count | up | behaviour |  | adoption_usage | worker | The number of queries sent to the AI by the participant. | p. 11 ✓ “Number of queries filled is the number of such queries.” |
| out_similarity | Similarity | 0 to 1 scale | up | behaviour |  | adoption_usage | output | TF-IDF cosine similarity between the concatenated AI-generated texts and the final composition. | p. 11 ✓ “Similarity is the TF-IDF cosine similarity between the concatenated AI-generated texts and the participant’s final writing.” |
| out_idea_req | Idea request | dummy | up | behaviour |  | adoption_usage | worker | Binary indicator based on LLM classification identifying if queries contain idea requests. | p. 11 ✓ “Idea request is a LLM-based classification dummy equal to 1 if the participant’s queries contain at least one request for ideas to the AI.” |
| out_idea_req_idx | Idea request index | 0 to 1 scale | up | behaviour |  | adoption_usage | worker | Maximum continuous ideation score from 0 to 1 reflecting the strength of the idea-request signal. | p. 11 ✓ “Idea request index is the maximum cosine similarity score between submitted queries and a reference ideation prompt, ranging from 0 to 1.” |
| out_ai_first | AI-first keywords | count | up | behaviour |  | adoption_usage | output | The number of keywords first introduced by AI that appear in the final creative output. | p. 22 ✓ “measure of AI-assisted idea generation that considers the number of keywords first introduced by AI that are part of the final creative output” |
| out_user_first | User-first keywords | count | up | behaviour |  | adoption_usage | output | The number of keywords first introduced by a human participant. | p. 22 ✓ “versus the number of keywords first introduced by a human participant” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_ai_vs_noai_score | T1 | T1 vs C | out_score | full sample |  | ai_vs_no_ai |  | Table 2 | In Creative Writing Task, AI Access versus No AI on Average creativity score. | p. 11 ✓ “Column (1) shows that allowing participants to access AI improves performance.” |
| est_ai_use_vs_noai_score | T1 | T1 vs C | out_score | Active AI users |  | ai_vs_no_ai |  | Table 2 | In Creative Writing Task, AI Access versus No AI on Average creativity score, for Active AI users. | p. 12 ✓ “Participants who used the AI obtain significantly higher scores” |
| est_ai_nouse_vs_noai_score | T1 | T1 vs C | out_score | AI non-users |  | ai_vs_no_ai |  | Table 2 | In Creative Writing Task, AI Access versus No AI on Average creativity score, for AI non-users. | p. 12 ✓ “participants who had access to AI but did not submit any queries show no performance advantage relative to the no-AI group.” |
| est_queries_score | T1 | T1 vs C | out_score | full sample |  | ai_vs_no_ai |  | Table 2 | In Creative Writing Task, AI Access versus No AI on Average creativity score. | p. 12 ✓ “Column (3) further examines how the intensity of AI interaction relates to performance, using Number of queries filled as a measure of usage intensity.” |
| est_tourn_vs_lottery_score | T1 | T2 vs C2 | out_score | full sample |  | other |  | Table 5 | In Creative Writing Task, Tournament versus Lottery on Average creativity score. | p. 19 ✓ “neither the tournament nor the piece-rate scheme is associated with changes in the final score assigned to the text (column 1)” |
| est_piece_vs_lottery_score | T1 | T3 vs C2 | out_score | full sample |  | other |  | Table 5 | In Creative Writing Task, Piece-Rate versus Lottery on Average creativity score. | p. 19 ✓ “The table reports regressions where the baseline category is the lottery scheme” |
| est_tourn_vs_lottery_length | T1 | T2 vs C2 | out_length | full sample |  | other |  | Table 5 | In Creative Writing Task, Tournament versus Lottery on Number of characters. | p. 19 ✓ “amount of text produced, measured by the number of characters (column 2), does not vary across incentive schemes.” |
| est_piece_vs_lottery_length | T1 | T3 vs C2 | out_length | full sample |  | other |  | Table 5 | In Creative Writing Task, Piece-Rate versus Lottery on Number of characters. | p. 19 ✓ “Table 5 examines whether the incentive structure under which participants perform the creative task affects creative outcomes” |
| est_tourn_vs_lottery_dat | T1 | T2 vs C2 | out_dat | full sample |  | other |  | Table 5 | In Creative Writing Task, Tournament versus Lottery on DAT score. | p. 19 ✓ “neither the tournament nor the piece-rate scheme is associated with changes in the final score assigned to the text (column 1) or the DAT creativity score (column 3).” |
| est_piece_vs_lottery_dat | T1 | T3 vs C2 | out_dat | full sample |  | other |  | Table 5 | In Creative Writing Task, Piece-Rate versus Lottery on DAT score. | p. 19 ✓ “coefficients associated with the tournament and piece-rate schemes capture deviations from a condition in which remuneration is independent of performance.” |
| est_tourn_vs_lottery_ai_use | T1 | T2 vs C2 | out_ai_use | full sample |  | other |  | Table 5 | In Creative Writing Task, Tournament versus Lottery on AI (use). | p. 19 ✓ “Columns (4)–(8) show that the probability of using AI... do not substantially vary across the incentive schemes” |
| est_piece_vs_lottery_ai_use | T1 | T3 vs C2 | out_ai_use | full sample |  | other |  | Table 5 | In Creative Writing Task, Piece-Rate versus Lottery on AI (use). | p. 19 ✓ “find little evidence that incentive schemes systematically affect how participants interact with AI.” |
| est_tourn_vs_lottery_queries | T1 | T2 vs C2 | out_queries | full sample |  | other |  | Table 5 | In Creative Writing Task, Tournament versus Lottery on Number of queries filled. | p. 19 ✓ “the number of queries filled... do not substantially vary across the incentive schemes introduced in our experiment.” |
| est_piece_vs_lottery_queries | T1 | T3 vs C2 | out_queries | full sample |  | other |  | Table 5 | In Creative Writing Task, Piece-Rate versus Lottery on Number of queries filled. | p. 19 ✓ “decision to rely on AI support is largely driven by individual strategies or task-related considerations rather than by the external incentive environment.” |
| est_tourn_vs_lottery_similarity | T1 | T2 vs C2 | out_similarity | full sample |  | other |  | Table 5 | In Creative Writing Task, Tournament versus Lottery on Similarity. | p. 19 ✓ “the similarity between AI-generated content and the final text... do not substantially vary across the incentive schemes” |
| est_piece_vs_lottery_similarity | T1 | T3 vs C2 | out_similarity | full sample |  | other |  | Table 5 | In Creative Writing Task, Piece-Rate versus Lottery on Similarity. | p. 19 ✓ “participants do not appear to substitute AI support for effort more aggressively when facing stronger incentives” |
| est_tourn_vs_lottery_idea_req | T1 | T2 vs C2 | out_idea_req | full sample |  | other |  | Table 5 | In Creative Writing Task, Tournament versus Lottery on Idea request. | p. 19 ✓ “likelihood of requesting ideas from AI do not substantially vary across the incentive schemes introduced in our experiment.” |
| est_piece_vs_lottery_idea_req | T1 | T3 vs C2 | out_idea_req | full sample |  | other |  | Table 5 | In Creative Writing Task, Piece-Rate versus Lottery on Idea request. | p. 19 ✓ “nor do they increase AI use to gain a competitive advantage.” |
| est_tourn_vs_lottery_idea_req_idx | T1 | T2 vs C2 | out_idea_req_idx | full sample |  | other |  | Table 5 | In Creative Writing Task, Tournament versus Lottery on Idea request index. | p. 20 ✓ “Effects of the incentive scheme: outcomes, writing behavior, and AI-related measures” |
| est_piece_vs_lottery_idea_req_idx | T1 | T3 vs C2 | out_idea_req_idx | full sample |  | other |  | Table 5 | In Creative Writing Task, Piece-Rate versus Lottery on Idea request index. | p. 20 ✓ “The omitted baseline incentive scheme category is Lottery.” |
| est_idea_req_similarity | T1 | T1 vs C | out_similarity | full sample |  | association |  | Table 3, Figure 2 | In Creative Writing Task, AI Access versus No AI on Similarity. | p. 14 ✓ “AI-supported ideation significantly increases reliance on AI-generated content.” |
| est_idea_req_idx_similarity | T1 | T1 vs C | out_similarity | full sample |  | association |  | Table 3 | In Creative Writing Task, AI Access versus No AI on Similarity. | p. 16 ✓ “higher ideation intensity significantly increases Similarity” |
| est_resid_queries_similarity | T1 | T1 vs C | out_similarity | full sample |  | ai_vs_no_ai |  | Table 3 | In Creative Writing Task, AI Access versus No AI on Similarity. | p. 14 ✓ “The residualized number of queries, which captures AI interaction intensity orthogonal to the ideation decision, has a positive and statistically significant effect on Similarity” |
| est_similarity_score | T1 | T1 vs C | out_score | full sample |  | ai_vs_no_ai |  | Table 3, Figure 2 | In Creative Writing Task, AI Access versus No AI on Average creativity score. | p. 16 ✓ “Similarity has a positive and statistically significant effect on performance” |
| est_idea_req_score | T1 | T1 vs C | out_score | full sample |  | association |  | Table 3, Figure 2 | In Creative Writing Task, AI Access versus No AI on Average creativity score. | p. 16 ✓ “the direct effect of requesting ideas from AI on performance vanishes.” |
| est_idea_req_idx_score | T1 | T1 vs C | out_score | full sample |  | association |  | Table 3 | In Creative Writing Task, AI Access versus No AI on Average creativity score. | p. 16 ✓ “As in the binary specification, there is no direct effect of ideation intensity on performance.” |
| est_resid_queries_score | T1 | T1 vs C | out_score | full sample |  | ai_vs_no_ai |  | Table 3 | In Creative Writing Task, AI Access versus No AI on Average creativity score. | p. 16 ✓ “The residualized number of queries has a positive effect on creativity scores” |
| est_ai_first_similarity | T1 | T1 vs C | out_similarity | full sample |  | association |  | Table 1 | In Creative Writing Task, AI Access versus No AI on Similarity. | p. 53 ✓ “Table 1 (p. 53): SEMs: ideation and execution... Panel A: Mediator equation (Similarity)... AI-first keywords” |
| est_user_first_similarity | T1 | T1 vs C | out_similarity | full sample |  | association |  | Table 1 | In Creative Writing Task, AI Access versus No AI on Similarity. | p. 53 ✓ “User-first keywords” |
| est_ai_first_score | T1 | T1 vs C | out_score | full sample |  | association |  | Table 1 | In Creative Writing Task, AI Access versus No AI on Average creativity score. | p. 53 ✓ “Table 1 (p. 53): SEMs: ideation and execution... Panel B: Outcome equation (Average score)... AI-first keywords” |
| est_user_first_score | T1 | T1 vs C | out_score | full sample |  | association |  | Table 1 | In Creative Writing Task, AI Access versus No AI on Average creativity score. | p. 53 ✓ “User-first keywords” |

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

### est_ai_vs_noai_score — In Creative Writing Task, AI Access versus No AI on Average creativity score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ai_vs_noai_score_main | main | Table 2, col AI=0 (1), row AI | OLS with robust standard errors |  |  |  |  |  |  | 360 | 0.299* | 0.299 | regression_coefficient | outcome_units | 0.131 |  |  |  |  |  | p. 14 ✓ “Column (1) shows that allowing participants to access AI improves performance. The coefficient on AI access is positive and statistically significant” |  |
| est_ai_vs_noai_score_rob | robustness | Table 5, col Score (OLS) (1), row AI | OLS with robust standard errors, controlling for incentive scheme |  |  |  |  |  |  | 360 | 0.398** | 0.398 | regression_coefficient | outcome_units | 0.139 |  |  |  |  |  | p. 23 ✓ “AI \| 0.398**” |  |

*Why est_ai_vs_noai_score_main is the main estimate:* This is the primary specification in the main results table establishing the overall effect of AI access.

### est_ai_use_vs_noai_score — In Creative Writing Task, AI Access versus No AI on Average creativity score, for Active AI users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ai_use_vs_noai_score_main | main | Table 2, col AI=0 (2), row AI (use) | OLS with robust standard errors |  |  |  |  |  |  | 360 | 0.411** | 0.411 | regression_coefficient | outcome_units | 0.138 |  |  |  |  |  | p. 13 ✓ “AI (use) \|  \| 0.411** \|  \|  \|  \|” |  |

*Why est_ai_use_vs_noai_score_main is the main estimate:* The only specification provided for the effect on active users vs no AI.

### est_ai_nouse_vs_noai_score — In Creative Writing Task, AI Access versus No AI on Average creativity score, for AI non-users.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ai_nouse_vs_noai_score_main | main | Table 2, col AI=0 (2), row AI (no use) | OLS with robust standard errors |  |  |  |  |  |  | 360 | -0.082 | -0.082 | regression_coefficient | outcome_units | 0.231 |  |  |  |  |  | p. 13 ✓ “AI (no use) \| -0.082” |  |

*Why est_ai_nouse_vs_noai_score_main is the main estimate:* The only specification provided for the effect of having AI access but not using it.

### est_queries_score — In Creative Writing Task, AI Access versus No AI on Average creativity score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_queries_score_main | main | Table 2, col AI=0 (3), row Number of queries filled | OLS with quadratic term, full sample |  |  |  |  |  |  | 360 | 0.269*** | 0.269 | regression_coefficient | outcome_units | 0.063 |  |  |  |  |  | p. 13 ✓ “Number of queries filled \| 0.269***” |  |
| est_queries_score_supp | supporting | Table 2, col AI=1 (5), row Number of queries filled | OLS with quadratic term, AI sample only |  |  |  |  |  |  | 212 | 0.267*** | 0.267 | regression_coefficient | outcome_units | 0.062 |  |  |  |  |  | p. 13 ✓ “Number of queries filled \| 0.267***” |  |

*Why est_queries_score_main is the main estimate:* The full sample regression estimating the association between queries and score.

### est_tourn_vs_lottery_score — In Creative Writing Task, Tournament versus Lottery on Average creativity score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tourn_vs_lottery_score_main | main | Table 5, col Score (OLS) (1), row Tournament | OLS with robust standard errors |  | 5.681 |  |  |  |  | 360 | 0.103 | 0.103 | regression_coefficient | outcome_units | 0.17 |  |  |  |  |  | p. 20 ✓ “Tournament \| 0.103” |  |

*Why est_tourn_vs_lottery_score_main is the main estimate:* The primary regression for comparing the incentive scheme effect on scores.

### est_piece_vs_lottery_score — In Creative Writing Task, Piece-Rate versus Lottery on Average creativity score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_piece_vs_lottery_score_main | main | Table 5, col Score (OLS) (1), row Piece Rate | OLS with robust standard errors |  | 5.681 |  |  |  |  | 360 | -0.045 | -0.045 | regression_coefficient | outcome_units | 0.173 |  |  |  |  |  | p. 20 ✓ “Piece Rate \| -0.045” |  |

*Why est_piece_vs_lottery_score_main is the main estimate:* The primary regression for comparing the incentive scheme effect on scores.

### est_tourn_vs_lottery_length — In Creative Writing Task, Tournament versus Lottery on Number of characters.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tourn_vs_lottery_length_main | main | Table 5, col Number of characters (OLS) (2), row Tournament | OLS with robust standard errors |  | 893.283 |  |  |  |  | 360 | 13.106 | 13.106 | regression_coefficient | outcome_units | 33.999 |  |  |  |  |  | p. 23 ✓ “Tournament \| 13.106” |  |

*Why est_tourn_vs_lottery_length_main is the main estimate:* The primary regression for comparing the incentive scheme effect on length.

### est_piece_vs_lottery_length — In Creative Writing Task, Piece-Rate versus Lottery on Number of characters.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_piece_vs_lottery_length_main | main | Table 5, col Number of characters (OLS) (2), row Piece Rate | OLS with robust standard errors |  | 893.283 |  |  |  |  | 360 | 18.290 | 18.29 | regression_coefficient | outcome_units | 40.661 |  |  |  |  |  | p. 23 ✓ “Piece Rate \| 18.290” |  |

*Why est_piece_vs_lottery_length_main is the main estimate:* The primary regression for comparing the incentive scheme effect on length.

### est_tourn_vs_lottery_dat — In Creative Writing Task, Tournament versus Lottery on DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tourn_vs_lottery_dat_main | main | Table 5, col DAT score (OLS) (3), row Tournament | OLS with robust standard errors |  | 83.76 |  |  |  |  | 360 | -0.133 | -0.133 | regression_coefficient | outcome_units | 0.664 |  |  |  |  |  | p. 23 ✓ “Tournament \| -0.133” |  |

*Why est_tourn_vs_lottery_dat_main is the main estimate:* The primary regression for comparing the incentive scheme effect on DAT.

### est_piece_vs_lottery_dat — In Creative Writing Task, Piece-Rate versus Lottery on DAT score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_piece_vs_lottery_dat_main | main | Table 5, col DAT score (OLS) (3), row Piece Rate | OLS with robust standard errors |  | 83.76 |  |  |  |  | 360 | -0.600 | -0.6 | regression_coefficient | outcome_units | 0.684 |  |  |  |  |  | p. 23 ✓ “Piece Rate \| -0.600” |  |

*Why est_piece_vs_lottery_dat_main is the main estimate:* The primary regression for comparing the incentive scheme effect on DAT.

### est_tourn_vs_lottery_ai_use — In Creative Writing Task, Tournament versus Lottery on AI (use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tourn_vs_lottery_ai_use_main | main | Table 5, col AI (use) (Probit AME) (4), row Tournament | Probit AME with robust standard errors |  |  |  |  |  |  | 212 | 0.028 | 0.028 | regression_coefficient | outcome_units | 0.066 |  |  |  |  |  | p. 23 ✓ “Tournament \| 0.028” |  |

*Why est_tourn_vs_lottery_ai_use_main is the main estimate:* The primary regression estimating the effect of incentive scheme on AI use.

### est_piece_vs_lottery_ai_use — In Creative Writing Task, Piece-Rate versus Lottery on AI (use).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_piece_vs_lottery_ai_use_main | main | Table 5, col AI (use) (Probit AME) (4), row Piece Rate | Probit AME with robust standard errors |  |  |  |  |  |  | 212 | -0.113 | -0.113 | regression_coefficient | outcome_units | 0.079 |  |  |  |  |  | p. 23 ✓ “Piece Rate \| -0.113” |  |

*Why est_piece_vs_lottery_ai_use_main is the main estimate:* The primary regression estimating the effect of incentive scheme on AI use.

### est_tourn_vs_lottery_queries — In Creative Writing Task, Tournament versus Lottery on Number of queries filled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tourn_vs_lottery_queries_main | main | Table 5, col Number of queries filled (OLS) (5), row Tournament | OLS with robust standard errors |  | 3.29 |  |  |  |  | 212 | -0.665 | -0.665 | regression_coefficient | outcome_units | 0.537 |  |  |  |  |  | p. 23 ✓ “Tournament \| -0.665” |  |

*Why est_tourn_vs_lottery_queries_main is the main estimate:* The primary regression estimating the effect of incentive scheme on queries.

### est_piece_vs_lottery_queries — In Creative Writing Task, Piece-Rate versus Lottery on Number of queries filled.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_piece_vs_lottery_queries_main | main | Table 5, col Number of queries filled (OLS) (5), row Piece Rate | OLS with robust standard errors |  | 3.29 |  |  |  |  | 212 | -0.177 | -0.177 | regression_coefficient | outcome_units | 0.654 |  |  |  |  |  | p. 23 ✓ “Piece Rate \| -0.177” |  |

*Why est_piece_vs_lottery_queries_main is the main estimate:* The primary regression estimating the effect of incentive scheme on queries.

### est_tourn_vs_lottery_similarity — In Creative Writing Task, Tournament versus Lottery on Similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tourn_vs_lottery_similarity_main | main | Table 5, col Similarity (OLS) (6), row Tournament | OLS with robust standard errors |  | 0.46 |  |  |  |  | 212 | -0.018 | -0.018 | regression_coefficient | outcome_units | 0.049 |  |  |  |  |  | p. 23 ✓ “Tournament \| -0.018” |  |

*Why est_tourn_vs_lottery_similarity_main is the main estimate:* The primary regression estimating the effect of incentive scheme on similarity.

### est_piece_vs_lottery_similarity — In Creative Writing Task, Piece-Rate versus Lottery on Similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_piece_vs_lottery_similarity_main | main | Table 5, col Similarity (OLS) (6), row Piece Rate | OLS with robust standard errors |  | 0.46 |  |  |  |  | 212 | -0.085 | -0.085 | regression_coefficient | outcome_units | 0.055 |  |  |  |  |  | p. 23 ✓ “Piece Rate \| -0.085” |  |

*Why est_piece_vs_lottery_similarity_main is the main estimate:* The primary regression estimating the effect of incentive scheme on similarity.

### est_tourn_vs_lottery_idea_req — In Creative Writing Task, Tournament versus Lottery on Idea request.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tourn_vs_lottery_idea_req_main | main | Table 5, col Idea request (Probit AME) (7), row Tournament | Probit AME with robust standard errors |  |  |  |  |  |  | 212 | -0.098 | -0.098 | regression_coefficient | outcome_units | 0.082 |  |  |  |  |  | p. 23 ✓ “Tournament \| -0.098” |  |

*Why est_tourn_vs_lottery_idea_req_main is the main estimate:* The primary regression estimating the effect of incentive scheme on idea requests.

### est_piece_vs_lottery_idea_req — In Creative Writing Task, Piece-Rate versus Lottery on Idea request.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_piece_vs_lottery_idea_req_main | main | Table 5, col Idea request (Probit AME) (7), row Piece Rate | Probit AME with robust standard errors |  |  |  |  |  |  | 212 | -0.048 | -0.048 | regression_coefficient | outcome_units | 0.09 |  |  |  |  |  | p. 23 ✓ “Piece Rate \| -0.048” |  |

*Why est_piece_vs_lottery_idea_req_main is the main estimate:* The primary regression estimating the effect of incentive scheme on idea requests.

### est_tourn_vs_lottery_idea_req_idx — In Creative Writing Task, Tournament versus Lottery on Idea request index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tourn_vs_lottery_idea_req_idx_main | main | Table 5, col Idea request index (OLS) (8), row Tournament | OLS with robust standard errors |  | 0.465 |  |  |  |  | 212 | -0.049 | -0.049 | regression_coefficient | outcome_units | 0.068 |  |  |  |  |  | p. 23 ✓ “Tournament \| -0.049” |  |

*Why est_tourn_vs_lottery_idea_req_idx_main is the main estimate:* The primary regression estimating the effect of incentive scheme on idea request index.

### est_piece_vs_lottery_idea_req_idx — In Creative Writing Task, Piece-Rate versus Lottery on Idea request index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_piece_vs_lottery_idea_req_idx_main | main | Table 5, col Idea request index (OLS) (8), row Piece Rate | OLS with robust standard errors |  | 0.465 |  |  |  |  | 212 | -0.033 | -0.033 | regression_coefficient | outcome_units | 0.077 |  |  |  |  |  | p. 23 ✓ “Piece Rate \| -0.033” |  |

*Why est_piece_vs_lottery_idea_req_idx_main is the main estimate:* The primary regression estimating the effect of incentive scheme on idea request index.

### est_idea_req_similarity — In Creative Writing Task, AI Access versus No AI on Similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idea_req_similarity_main | main | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row Idea request | SEM maximum likelihood with bootstrap SEs, extended model |  |  |  |  |  |  | 212 | 0.303*** | 0.303 | regression_coefficient | outcome_units | 0.028 |  |  |  |  |  | p. 18 ✓ “Idea request \| 0.303***” |  |
| est_idea_req_similarity_supp | supporting | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row Idea request | SEM maximum likelihood with bootstrap SEs, parsimonious model |  | 0.354 |  |  |  |  | 212 | 0.308*** | 0.308 | regression_coefficient | outcome_units | 0.027 |  |  |  |  |  | p. 15 ✓ “Idea request \| 0.308***” |  |

*Why est_idea_req_similarity_main is the main estimate:* The extended direct specification of the SEM mediator equation controlling for covariates.

### est_idea_req_idx_similarity — In Creative Writing Task, AI Access versus No AI on Similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idea_req_idx_similarity_main | main | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (10), row Idea request index | SEM maximum likelihood with bootstrap SEs, extended model |  |  |  |  |  |  | 212 | 0.446*** | 0.446 | regression_coefficient | outcome_units | 0.034 |  |  |  |  |  | p. 15 ✓ “Idea request index \| 0.446***” |  |
| est_idea_req_idx_similarity_supp | supporting | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (7), row Idea request index | SEM maximum likelihood with bootstrap SEs, parsimonious model |  | 0.28 |  |  |  |  | 212 | 0.451*** | 0.451 | regression_coefficient | outcome_units | 0.033 |  |  |  |  |  | p. 15 ✓ “Idea request index \| 0.451***” |  |

*Why est_idea_req_idx_similarity_main is the main estimate:* The extended direct specification of the SEM mediator equation controlling for covariates.

### est_resid_queries_similarity — In Creative Writing Task, AI Access versus No AI on Similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_resid_queries_similarity_main | main | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row Residualized number of queries | SEM maximum likelihood with bootstrap SEs, extended model |  |  |  |  |  |  | 212 | 0.089*** | 0.089 | regression_coefficient | outcome_units | 0.007 |  |  |  |  |  | p. 15 ✓ “Residualized number of queries \| 0.089***” |  |
| est_resid_queries_similarity_supp1 | supporting | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row Residualized number of queries | SEM maximum likelihood with bootstrap SEs, parsimonious model |  |  |  |  |  |  | 212 | 0.089*** | 0.089 | regression_coefficient | outcome_units | 0.007 |  |  |  |  |  | p. 15 ✓ “Residualized number of queries \| 0.089***” |  |
| est_resid_queries_similarity_supp2 | supporting | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (10), row Residualized number of queries | SEM maximum likelihood with bootstrap SEs, extended model |  |  |  |  |  |  | 212 | 0.078*** | 0.078 | regression_coefficient | outcome_units | 0.007 |  |  |  |  |  | p. 15 ✓ “Residualized number of queries \| 0.078***” |  |
| est_resid_queries_similarity_supp3 | supporting | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (7), row Residualized number of queries | SEM maximum likelihood with bootstrap SEs, parsimonious model |  |  |  |  |  |  | 212 | 0.078*** | 0.078 | regression_coefficient | outcome_units | 0.008 |  |  |  |  |  | p. 15 ✓ “Residualized number of queries \| 0.078***” |  |

*Why est_resid_queries_similarity_main is the main estimate:* The extended specification capturing interaction intensity orthogonal to the idea request measure.

### est_similarity_score — In Creative Writing Task, AI Access versus No AI on Average creativity score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_similarity_score_main | main | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Similarity | SEM maximum likelihood with bootstrap SEs, extended model |  |  |  |  |  |  | 212 | 0.848* | 0.848 | regression_coefficient | outcome_units | 0.431 |  |  |  |  |  | p. 18 ✓ “Similarity \| 0.848*” |  |
| est_similarity_score_supp1 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row Similarity | SEM maximum likelihood with bootstrap SEs, parsimonious model |  |  |  |  |  |  | 212 | 0.870* | 0.87 | regression_coefficient | outcome_units | 0.423 |  |  |  |  |  | p. 15 ✓ “Similarity \| 0.870*” |  |
| est_similarity_score_supp2 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (10), row Similarity | SEM maximum likelihood with bootstrap SEs, extended model |  |  |  |  |  |  | 212 | 0.933* | 0.933 | regression_coefficient | outcome_units | 0.437 |  |  |  |  |  | p. 18 ✓ “Similarity \| 0.933*” |  |
| est_similarity_score_supp3 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (7), row Similarity | SEM maximum likelihood with bootstrap SEs, parsimonious model |  |  |  |  |  |  | 212 | 0.955* | 0.955 | regression_coefficient | outcome_units | 0.428 |  |  |  |  |  | p. 18 ✓ “Similarity \| 0.955*” |  |

*Why est_similarity_score_main is the main estimate:* The extended specification of the SEM outcome equation showing the effect of similarity on score.

### est_idea_req_score — In Creative Writing Task, AI Access versus No AI on Average creativity score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idea_req_score_main | main | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (6), row Idea request | SEM maximum likelihood with bootstrap SEs, extended model, total effect |  |  |  |  |  |  | 212 | 0.444* | 0.444 | regression_coefficient | outcome_units | 0.193 |  |  |  |  |  | p. 18 ✓ “Idea request \| 0.444*” |  |
| est_idea_req_score_supp1 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Idea request | SEM maximum likelihood with bootstrap SEs, extended model, direct effect |  |  |  |  |  |  | 212 | 0.188 | 0.188 | regression_coefficient | outcome_units | 0.237 |  |  |  |  |  | p. 16 ✓ “Idea request \| 0.188” |  |
| est_idea_req_score_supp2 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row Idea request | SEM maximum likelihood with bootstrap SEs, extended model, indirect effect |  |  |  |  |  |  | 212 | 0.257 | 0.257 | regression_coefficient | outcome_units | 0.134 |  |  |  |  |  | p. 18 ✓ “Idea request \| 0.257” |  |
| est_idea_req_score_supp3 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row Idea request | SEM maximum likelihood with bootstrap SEs, parsimonious model, total effect |  |  |  |  |  |  | 212 | 0.431* | 0.431 | regression_coefficient | outcome_units | 0.192 |  |  |  |  |  | p. 18 ✓ “Idea request \| 0.431*” |  |
| est_idea_req_score_supp4 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row Idea request | SEM maximum likelihood with bootstrap SEs, parsimonious model, direct effect |  |  |  |  |  |  | 212 | 0.163 | 0.163 | regression_coefficient | outcome_units | 0.236 |  |  |  |  |  | p. 15 ✓ “Idea request \| 0.163” |  |
| est_idea_req_score_supp5 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row Idea request | SEM maximum likelihood with bootstrap SEs, parsimonious model, indirect effect |  |  |  |  |  |  | 212 | 0.268* | 0.268 | regression_coefficient | outcome_units | 0.134 |  |  |  |  |  | p. 18 ✓ “Idea request \| 0.268*” |  |

*Why est_idea_req_score_main is the main estimate:* The total effect of the extended SEM model, establishing the overall impact of idea requests.

### est_idea_req_idx_score — In Creative Writing Task, AI Access versus No AI on Average creativity score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_idea_req_idx_score_main | main | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (12), row Idea request index | SEM maximum likelihood with bootstrap SEs, extended model, total effect |  |  |  |  |  |  | 212 | 0.718** | 0.718 | regression_coefficient | outcome_units | 0.24 |  |  |  |  |  | p. 15 ✓ “Idea request index \| 0.718**” |  |
| est_idea_req_idx_score_supp1 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (10), row Idea request index | SEM maximum likelihood with bootstrap SEs, extended model, direct effect |  |  |  |  |  |  | 212 | 0.301 | 0.301 | regression_coefficient | outcome_units | 0.31 |  |  |  |  |  | p. 10 ✓ “Idea request index” |  |
| est_idea_req_idx_score_supp2 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (11), row Idea request index | SEM maximum likelihood with bootstrap SEs, extended model, indirect effect |  |  |  |  |  |  | 212 | 0.416* | 0.416 | regression_coefficient | outcome_units | 0.199 |  |  |  |  |  | p. 15 ✓ “Idea request index \| 0.416*” |  |
| est_idea_req_idx_score_supp3 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (9), row Idea request index | SEM maximum likelihood with bootstrap SEs, parsimonious model, total effect |  |  |  |  |  |  | 212 | 0.709** | 0.709 | regression_coefficient | outcome_units | 0.238 |  |  |  |  |  | p. 10 ✓ “Idea request index” |  |
| est_idea_req_idx_score_supp4 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (7), row Idea request index | SEM maximum likelihood with bootstrap SEs, parsimonious model, direct effect |  |  |  |  |  |  | 212 | 0.278 | 0.278 | regression_coefficient | outcome_units | 0.31 |  |  |  |  |  | p. 15 ✓ “Idea request index \| 0.278” |  |
| est_idea_req_idx_score_supp5 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (8), row Idea request index | SEM maximum likelihood with bootstrap SEs, parsimonious model, indirect effect |  |  |  |  |  |  | 212 | 0.431* | 0.431 | regression_coefficient | outcome_units | 0.197 |  |  |  |  |  | p. 10 ✓ “Idea request index” |  |

*Why est_idea_req_idx_score_main is the main estimate:* The total effect of the extended SEM model using the idea request index.

### est_resid_queries_score — In Creative Writing Task, AI Access versus No AI on Average creativity score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_resid_queries_score_1 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row Residualized number of queries | SEM, Parsimonious Direct effect, residualized number of queries on score |  |  |  |  |  |  | 212 | 0.123* | 0.123 | regression_coefficient | outcome_units | 0.057 |  |  | * |  |  | p. 18 ✓ “0.123*” |  |
| est_resid_queries_score_2 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row Residualized number of queries | SEM, Parsimonious Indirect effect, residualized number of queries on score |  |  |  |  |  |  | 212 | 0.078* | 0.078 | regression_coefficient | outcome_units | 0.038 |  |  | * |  |  | p. 18 ✓ “0.078*” |  |
| est_resid_queries_score_3 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row Residualized number of queries | SEM, Parsimonious Total effect, residualized number of queries on score |  |  |  |  |  |  | 212 | 0.201*** | 0.201 | regression_coefficient | outcome_units | 0.045 |  |  | *** |  |  | p. 18 ✓ “0.201***” |  |
| est_resid_queries_score_4 | main | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Residualized number of queries | SEM, Extended Direct effect, residualized number of queries on score |  |  |  |  |  |  | 212 | 0.122* | 0.122 | regression_coefficient | outcome_units | 0.056 |  |  | * |  |  | p. 18 ✓ “0.122*” | p. 16 ✓ “The residualized number of queries has a positive effect on creativity scores, while its squared term is negative and statistically significant.” |
| est_resid_queries_score_5 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row Residualized number of queries | SEM, Extended Indirect effect, residualized number of queries on score |  |  |  |  |  |  | 212 | 0.076 | 0.076 | regression_coefficient | outcome_units | 0.039 |  |  |  |  |  | p. 18 ✓ “0.076” |  |
| est_resid_queries_score_6 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (6), row Residualized number of queries | SEM, Extended Total effect, residualized number of queries on score |  |  |  |  |  |  | 212 | 0.198*** | 0.198 | regression_coefficient | outcome_units | 0.045 |  |  | *** |  |  | p. 18 ✓ “0.198***” |  |
| est_resid_queries_score_7 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (7), row Residualized number of queries | SEM, Parsimonious Direct effect, residualized number of queries on score, using Idea request index |  |  |  |  |  |  | 212 | 0.109* | 0.109 | regression_coefficient | outcome_units | 0.054 |  |  | * |  |  | p. 18 ✓ “0.109*” |  |
| est_resid_queries_score_8 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (8), row Residualized number of queries | SEM, Parsimonious Indirect effect, residualized number of queries on score, using Idea request index |  |  |  |  |  |  | 212 | 0.074* | 0.074 | regression_coefficient | outcome_units | 0.034 |  |  | * |  |  | p. 18 ✓ “0.074*” |  |
| est_resid_queries_score_9 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (9), row Residualized number of queries | SEM, Parsimonious Total effect, residualized number of queries on score, using Idea request index |  |  |  |  |  |  | 212 | 0.183*** | 0.183 | regression_coefficient | outcome_units | 0.044 |  |  | *** |  |  | p. 18 ✓ “0.183***” |  |
| est_resid_queries_score_10 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (10), row Residualized number of queries | SEM, Extended Direct effect, residualized number of queries on score, using Idea request index |  |  |  |  |  |  | 212 | 0.107* | 0.107 | regression_coefficient | outcome_units | 0.054 |  |  | * |  |  | p. 18 ✓ “0.107*” |  |
| est_resid_queries_score_11 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (11), row Residualized number of queries | SEM, Extended Indirect effect, residualized number of queries on score, using Idea request index |  |  |  |  |  |  | 212 | 0.073* | 0.073 | regression_coefficient | outcome_units | 0.034 |  |  | * |  |  | p. 18 ✓ “0.073*” |  |
| est_resid_queries_score_12 | supporting | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (12), row Residualized number of queries | SEM, Extended Total effect, residualized number of queries on score, using Idea request index |  |  |  |  |  |  | 212 | 0.180*** | 0.18 | regression_coefficient | outcome_units | 0.044 |  |  | *** |  |  | p. 18 ✓ “0.180***” |  |

*Why est_resid_queries_score_4 is the main estimate:* The text discusses the independent role of interaction intensity specifically referencing the direct effect in the extended model.

### est_ai_first_similarity — In Creative Writing Task, AI Access versus No AI on Similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ai_first_similarity_1 | robustness | Table 1, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row AI-first keywords | SEM, Parsimonious Direct effect, AI-first keywords on similarity |  |  |  |  |  |  | 212 | 0.133*** | 0.133 | regression_coefficient | outcome_units | 0.005 |  |  | *** |  |  | p. 53 ✓ “0.133***” |  |
| est_ai_first_similarity_2 | main | Table 1, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row AI-first keywords | SEM, Extended Direct effect, AI-first keywords on similarity |  |  |  |  |  |  | 212 | 0.134*** | 0.134 | regression_coefficient | outcome_units | 0.005 |  |  | *** |  |  | p. 53 ✓ “0.134***” |  |

*Why est_ai_first_similarity_2 is the main estimate:* Main estimate for this estimand, using the preferred extended specification.

### est_user_first_similarity — In Creative Writing Task, AI Access versus No AI on Similarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_user_first_similarity_1 | robustness | Table 1, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row User-first keywords | SEM, Parsimonious Direct effect, User-first keywords on similarity |  |  |  |  |  |  | 212 | 0.116*** | 0.116 | regression_coefficient | outcome_units | 0.008 |  |  | *** |  |  | p. 53 ✓ “0.116***” |  |
| est_user_first_similarity_2 | main | Table 1, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row User-first keywords | SEM, Extended Direct effect, User-first keywords on similarity |  |  |  |  |  |  | 212 | 0.116*** | 0.116 | regression_coefficient | outcome_units | 0.008 |  |  | *** |  |  | p. 53 ✓ “0.116***” |  |

*Why est_user_first_similarity_2 is the main estimate:* Main estimate for this estimand, using the preferred extended specification.

### est_ai_first_score — In Creative Writing Task, AI Access versus No AI on Average creativity score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ai_first_score_1 | robustness | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row AI-first keywords | SEM, Parsimonious Direct effect, AI-first keywords on score |  |  |  |  |  |  | 212 | 0.065 | 0.065 | regression_coefficient | outcome_units | 0.098 |  |  |  |  |  | p. 53 ✓ “0.065” |  |
| est_ai_first_score_2 | robustness | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row AI-first keywords | SEM, Parsimonious Indirect effect, AI-first keywords on score |  |  |  |  |  |  | 212 | 0.202* | 0.202 | regression_coefficient | outcome_units | 0.081 |  |  | * |  |  | p. 53 ✓ “0.202*” |  |
| est_ai_first_score_3 | robustness | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row AI-first keywords | SEM, Parsimonious Total effect, AI-first keywords on score |  |  |  |  |  |  | 212 | 0.267*** | 0.267 | regression_coefficient | outcome_units | 0.067 |  |  | *** |  |  | p. 53 ✓ “0.267***” |  |
| est_ai_first_score_4 | main | Table 1, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row AI-first keywords | SEM, Extended Direct effect, AI-first keywords on score |  |  |  |  |  |  | 212 | 0.074 | 0.074 | regression_coefficient | outcome_units | 0.097 |  |  |  |  |  | p. 53 ✓ “0.074” |  |
| est_ai_first_score_5 | robustness | Table 1, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row AI-first keywords | SEM, Extended Indirect effect, AI-first keywords on score |  |  |  |  |  |  | 212 | 0.196* | 0.196 | regression_coefficient | outcome_units | 0.082 |  |  | * |  |  | p. 53 ✓ “0.196*” |  |
| est_ai_first_score_6 | robustness | Table 1, panel Panel B: Outcome equation (Average score), col Extended Total (6), row AI-first keywords | SEM, Extended Total effect, AI-first keywords on score |  |  |  |  |  |  | 212 | 0.270*** | 0.27 | regression_coefficient | outcome_units | 0.066 |  |  | *** |  |  | p. 53 ✓ “0.270***” |  |

*Why est_ai_first_score_4 is the main estimate:* Main estimate for this estimand, using the preferred extended specification.

### est_user_first_score — In Creative Writing Task, AI Access versus No AI on Average creativity score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_user_first_score_1 | robustness | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row User-first keywords | SEM, Parsimonious Direct effect, User-first keywords on score |  |  |  |  |  |  | 212 | -0.118 | -0.118 | regression_coefficient | outcome_units | 0.095 |  |  |  |  |  | p. 53 ✓ “-0.118” |  |
| est_user_first_score_2 | robustness | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row User-first keywords | SEM, Parsimonious Indirect effect, User-first keywords on score |  |  |  |  |  |  | 212 | 0.176* | 0.176 | regression_coefficient | outcome_units | 0.073 |  |  | * |  |  | p. 53 ✓ “0.176*” |  |
| est_user_first_score_3 | robustness | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row User-first keywords | SEM, Parsimonious Total effect, User-first keywords on score |  |  |  |  |  |  | 212 | 0.058 | 0.058 | regression_coefficient | outcome_units | 0.067 |  |  |  |  |  | p. 53 ✓ “0.058” |  |
| est_user_first_score_4 | main | Table 1, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row User-first keywords | SEM, Extended Direct effect, User-first keywords on score |  |  |  |  |  |  | 212 | -0.111 | -0.111 | regression_coefficient | outcome_units | 0.094 |  |  |  |  |  | p. 53 ✓ “-0.111” |  |
| est_user_first_score_5 | robustness | Table 1, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row User-first keywords | SEM, Extended Indirect effect, User-first keywords on score |  |  |  |  |  |  | 212 | 0.170* | 0.17 | regression_coefficient | outcome_units | 0.073 |  |  | * |  |  | p. 53 ✓ “0.170*” |  |
| est_user_first_score_6 | robustness | Table 1, panel Panel B: Outcome equation (Average score), col Extended Total (6), row User-first keywords | SEM, Extended Total effect, User-first keywords on score |  |  |  |  |  |  | 212 | 0.059 | 0.059 | regression_coefficient | outcome_units | 0.066 |  |  |  |  |  | p. 53 ✓ “0.059” |  |

*Why est_user_first_score_4 is the main estimate:* Main estimate for this estimand, using the preferred extended specification.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Col 4: The association between baseline covariates and score in the No AI sample.
- Table 2, Col 5: The association between baseline covariates and score in the AI sample.
- Table 3, Panel A and B covariate rows: The association between covariates (characters, Male, DAT) and Similarity/Score.
- Table 3, Panel A and B, Residualized number of queries squared: The quadratic effect of queries intensity.
- Table 4, All rows: The individual determinants of AI usage (association with Male, DAT score, Books, AI exposure).
- Table 5, Col 2, AI row: The effect of AI access on writing length.
- Table 5, Col 3, AI row: The effect of AI access on DAT score.

*Pass c was asked in 2 request(s) of 26, 5 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 33 ✓) |
| data_source | ["experimental_data"] (p. 8 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 360 (p. 8 ✓) |
| preregistered | null |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 7 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The experiment uses a 2x3 between-subjects design (AI vs. No AI) x (Piece-Rate, Tournament, Lottery)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Creative Writing Task" |
| task_label | "writing_editing" (p. 4 ✓) |
| soc_major_group | "27" (p. 4 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | 148 (p. 16 ✓) |
| arm_description | "Participants complete the writing task without AI access." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Access" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | 212 (p. 14 ✓) |
| arm_description | "Participants had access to a generative AI assistant implemented via the ChatGPT-4.2 API." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4.2" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Lottery" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Within each group of four, one participant is randomly selected to receive 15 euros, independently of performance." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | null |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Tournament" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "The group member with the highest average score receives 2.4 euros per point, while others receive zero." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | null |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Piece-Rate" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "primarily students in economics-related programs" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Earnings equal 0.6 times the average creativity score assigned by four external evaluators." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | null |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 5 arm(s), 86 result row(s) (12 reference-arm rows, 43 marked main). Quotes found: 224/224.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Average creativity score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col AI=0 (1), row AI |
| T1 | T1 | C | Average creativity score | full sample |  | main | ✓ |  |  |  | 0.299* | 0.131 |  | Table 2, col AI=0 (1), row AI |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | 0.398** | 0.139 |  | Table 5, col Score (OLS) (1), row AI |
| T1 | C |  | Average creativity score | Active AI users |  | reference | ✓ |  |  |  |  |  |  | Table 2, col AI=0 (2), row AI (use) |
| T1 | T1 | C | Average creativity score | Active AI users |  | main | ✓ |  |  |  | 0.411** | 0.138 |  | Table 2, col AI=0 (2), row AI (use) |
| T1 | C |  | Average creativity score | AI non-users |  | reference | ✓ |  |  |  |  |  |  | Table 2, col AI=0 (2), row AI (no use) |
| T1 | T1 | C | Average creativity score | AI non-users |  | main | ✓ |  |  |  | -0.082 | 0.231 |  | Table 2, col AI=0 (2), row AI (no use) |
| T1 | T1 | C | Average creativity score | full sample |  | main | ✓ |  |  |  | 0.269*** | 0.063 |  | Table 2, col AI=0 (3), row Number of queries filled |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.267*** | 0.062 |  | Table 2, col AI=1 (5), row Number of queries filled |
| T1 | C2 |  | Average creativity score | full sample |  | reference | ✓ |  | 5.681 |  |  |  |  | Table 5, col Score (OLS) (1), row Tournament |
| T1 | T2 | C2 | Average creativity score | full sample |  | main | ✓ |  |  |  | 0.103 | 0.17 |  | Table 5, col Score (OLS) (1), row Tournament |
| T1 | T3 | C2 | Average creativity score | full sample |  | main | ✓ |  |  |  | -0.045 | 0.173 |  | Table 5, col Score (OLS) (1), row Piece Rate |
| T1 | C2 |  | Number of characters | full sample |  | reference | ✓ |  | 893.283 |  |  |  |  | Table 5, col Number of characters (OLS) (2), row Tournament |
| T1 | T2 | C2 | Number of characters | full sample |  | main | ✓ |  |  |  | 13.106 | 33.999 |  | Table 5, col Number of characters (OLS) (2), row Tournament |
| T1 | T3 | C2 | Number of characters | full sample |  | main | ✓ |  |  |  | 18.290 | 40.661 |  | Table 5, col Number of characters (OLS) (2), row Piece Rate |
| T1 | C2 |  | DAT score | full sample |  | reference | ✓ |  | 83.76 |  |  |  |  | Table 5, col DAT score (OLS) (3), row Tournament |
| T1 | T2 | C2 | DAT score | full sample |  | main | ✓ |  |  |  | -0.133 | 0.664 |  | Table 5, col DAT score (OLS) (3), row Tournament |
| T1 | T3 | C2 | DAT score | full sample |  | main | ✓ |  |  |  | -0.600 | 0.684 |  | Table 5, col DAT score (OLS) (3), row Piece Rate |
| T1 | C2 |  | AI (use) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col AI (use) (Probit AME) (4), row Tournament |
| T1 | T2 | C2 | AI (use) | full sample |  | main | ✓ |  |  |  | 0.028 | 0.066 |  | Table 5, col AI (use) (Probit AME) (4), row Tournament |
| T1 | T3 | C2 | AI (use) | full sample |  | main | ✓ |  |  |  | -0.113 | 0.079 |  | Table 5, col AI (use) (Probit AME) (4), row Piece Rate |
| T1 | C2 |  | Number of queries filled | full sample |  | reference | ✓ |  | 3.29 |  |  |  |  | Table 5, col Number of queries filled (OLS) (5), row Tournament |
| T1 | T2 | C2 | Number of queries filled | full sample |  | main | ✓ |  |  |  | -0.665 | 0.537 |  | Table 5, col Number of queries filled (OLS) (5), row Tournament |
| T1 | T3 | C2 | Number of queries filled | full sample |  | main | ✓ |  |  |  | -0.177 | 0.654 |  | Table 5, col Number of queries filled (OLS) (5), row Piece Rate |
| T1 | C2 |  | Similarity | full sample |  | reference | ✓ |  | 0.46 |  |  |  |  | Table 5, col Similarity (OLS) (6), row Tournament |
| T1 | T2 | C2 | Similarity | full sample |  | main | ✓ |  |  |  | -0.018 | 0.049 |  | Table 5, col Similarity (OLS) (6), row Tournament |
| T1 | T3 | C2 | Similarity | full sample |  | main | ✓ |  |  |  | -0.085 | 0.055 |  | Table 5, col Similarity (OLS) (6), row Piece Rate |
| T1 | C2 |  | Idea request | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Idea request (Probit AME) (7), row Tournament |
| T1 | T2 | C2 | Idea request | full sample |  | main | ✓ |  |  |  | -0.098 | 0.082 |  | Table 5, col Idea request (Probit AME) (7), row Tournament |
| T1 | T3 | C2 | Idea request | full sample |  | main | ✓ |  |  |  | -0.048 | 0.09 |  | Table 5, col Idea request (Probit AME) (7), row Piece Rate |
| T1 | C2 |  | Idea request index | full sample |  | reference | ✓ |  | 0.465 |  |  |  |  | Table 5, col Idea request index (OLS) (8), row Tournament |
| T1 | T2 | C2 | Idea request index | full sample |  | main | ✓ |  |  |  | -0.049 | 0.068 |  | Table 5, col Idea request index (OLS) (8), row Tournament |
| T1 | T3 | C2 | Idea request index | full sample |  | main | ✓ |  |  |  | -0.033 | 0.077 |  | Table 5, col Idea request index (OLS) (8), row Piece Rate |
| T1 | C |  | Similarity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row Idea request |
| T1 | T1 | C | Similarity | full sample |  | main | ✓ |  |  |  | 0.303*** | 0.028 |  | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row Idea request |
| T1 | T1 | C | Similarity | full sample |  | supporting |  |  |  |  | 0.308*** | 0.027 |  | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row Idea request |
| T1 | T1 | C | Similarity | full sample |  | main | ✓ |  |  |  | 0.446*** | 0.034 |  | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (10), row Idea request index |
| T1 | T1 | C | Similarity | full sample |  | supporting |  |  |  |  | 0.451*** | 0.033 |  | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (7), row Idea request index |
| T1 | T1 | C | Similarity | full sample |  | main | ✓ |  |  |  | 0.089*** | 0.007 |  | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row Residualized number of queries |
| T1 | T1 | C | Similarity | full sample |  | supporting |  |  |  |  | 0.089*** | 0.007 |  | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row Residualized number of queries |
| T1 | T1 | C | Similarity | full sample |  | supporting |  |  |  |  | 0.078*** | 0.007 |  | Table 3, panel Panel A: Mediator equation (Similarity), col Extended Direct (10), row Residualized number of queries |
| T1 | T1 | C | Similarity | full sample |  | supporting |  |  |  |  | 0.078*** | 0.008 |  | Table 3, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (7), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | main | ✓ |  |  |  | 0.848* | 0.431 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Similarity |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.870* | 0.423 |  | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row Similarity |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.933* | 0.437 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (10), row Similarity |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.955* | 0.428 |  | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (7), row Similarity |
| T1 | T1 | C | Average creativity score | full sample |  | main | ✓ |  |  |  | 0.444* | 0.193 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (6), row Idea request |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.188 | 0.237 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Idea request |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.257 | 0.134 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row Idea request |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.431* | 0.192 |  | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row Idea request |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.163 | 0.236 |  | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row Idea request |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.268* | 0.134 |  | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row Idea request |
| T1 | T1 | C | Average creativity score | full sample |  | main | ✓ |  |  |  | 0.718** | 0.24 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (12), row Idea request index |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.301 | 0.31 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (10), row Idea request index |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.416* | 0.199 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (11), row Idea request index |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.709** | 0.238 |  | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (9), row Idea request index |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.278 | 0.31 |  | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (7), row Idea request index |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.431* | 0.197 |  | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (8), row Idea request index |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.123* | 0.057 | * | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.078* | 0.038 | * | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.201*** | 0.045 | *** | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | main | ✓ |  |  |  | 0.122* | 0.056 | * | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.076 | 0.039 |  | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.198*** | 0.045 | *** | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (6), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.109* | 0.054 | * | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (7), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.074* | 0.034 | * | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (8), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.183*** | 0.044 | *** | Table 3, panel Panel B: Outcome equation (Average score), col Parsimonious Total (9), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.107* | 0.054 | * | Table 3, panel Panel B: Outcome equation (Average score), col Extended Direct (10), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.073* | 0.034 | * | Table 3, panel Panel B: Outcome equation (Average score), col Extended Indirect (11), row Residualized number of queries |
| T1 | T1 | C | Average creativity score | full sample |  | supporting |  |  |  |  | 0.180*** | 0.044 | *** | Table 3, panel Panel B: Outcome equation (Average score), col Extended Total (12), row Residualized number of queries |
| T1 | T1 | C | Similarity | full sample |  | robustness |  |  |  |  | 0.133*** | 0.005 | *** | Table 1, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row AI-first keywords |
| T1 | T1 | C | Similarity | full sample |  | main | ✓ |  |  |  | 0.134*** | 0.005 | *** | Table 1, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row AI-first keywords |
| T1 | T1 | C | Similarity | full sample |  | robustness |  |  |  |  | 0.116*** | 0.008 | *** | Table 1, panel Panel A: Mediator equation (Similarity), col Parsimonious Direct (1), row User-first keywords |
| T1 | T1 | C | Similarity | full sample |  | main | ✓ |  |  |  | 0.116*** | 0.008 | *** | Table 1, panel Panel A: Mediator equation (Similarity), col Extended Direct (4), row User-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | 0.065 | 0.098 |  | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row AI-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | 0.202* | 0.081 | * | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row AI-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | 0.267*** | 0.067 | *** | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row AI-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | main | ✓ |  |  |  | 0.074 | 0.097 |  | Table 1, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row AI-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | 0.196* | 0.082 | * | Table 1, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row AI-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | 0.270*** | 0.066 | *** | Table 1, panel Panel B: Outcome equation (Average score), col Extended Total (6), row AI-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | -0.118 | 0.095 |  | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Direct (1), row User-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | 0.176* | 0.073 | * | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Indirect (2), row User-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | 0.058 | 0.067 |  | Table 1, panel Panel B: Outcome equation (Average score), col Parsimonious Total (3), row User-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | main | ✓ |  |  |  | -0.111 | 0.094 |  | Table 1, panel Panel B: Outcome equation (Average score), col Extended Direct (4), row User-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | 0.170* | 0.073 | * | Table 1, panel Panel B: Outcome equation (Average score), col Extended Indirect (5), row User-first keywords |
| T1 | T1 | C | Average creativity score | full sample |  | robustness |  |  |  |  | 0.059 | 0.066 |  | Table 1, panel Panel B: Outcome equation (Average score), col Extended Total (6), row User-first keywords |

### Checks: 42 failing, 296 warnings

- **fail** `tasks[0].results[1].effect:effect_value` number_not_in_quote: effect_value = 0.299 does not appear in its quote
- **fail** `tasks[0].results[1].effect:se` number_not_in_quote: se = 0.131 does not appear in its quote
- **fail** `tasks[0].results[4].effect:se` number_not_in_quote: se = 0.138 does not appear in its quote
- **fail** `tasks[0].results[6].effect:se` number_not_in_quote: se = 0.231 does not appear in its quote
- **fail** `tasks[0].results[7].effect:se` number_not_in_quote: se = 0.063 does not appear in its quote
- **fail** `tasks[0].results[8].effect:se` number_not_in_quote: se = 0.062 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 5.681 does not appear in its quote
- **fail** `tasks[0].results[11].effect:se` number_not_in_quote: se = 0.173 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 893.283 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 83.76 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 3.29 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 0.46 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 0.465 does not appear in its quote
- **fail** `tasks[0].results[35].effect:se` number_not_in_quote: se = 0.027 does not appear in its quote
- **fail** `tasks[0].results[36].effect:se` number_not_in_quote: se = 0.034 does not appear in its quote
- **fail** `tasks[0].results[37].effect:se` number_not_in_quote: se = 0.033 does not appear in its quote
- **fail** `tasks[0].results[38].effect:se` number_not_in_quote: se = 0.007 does not appear in its quote
- **fail** `tasks[0].results[39].effect:se` number_not_in_quote: se = 0.007 does not appear in its quote
- **fail** `tasks[0].results[40].effect:se` number_not_in_quote: se = 0.007 does not appear in its quote
- **fail** `tasks[0].results[43].effect:se` number_not_in_quote: se = 0.423 does not appear in its quote
- **fail** `tasks[0].results[47].effect:se` number_not_in_quote: se = 0.237 does not appear in its quote
- **fail** `tasks[0].results[50].effect:se` number_not_in_quote: se = 0.236 does not appear in its quote
- **fail** `tasks[0].results[52].effect:se` number_not_in_quote: se = 0.24 does not appear in its quote
- **fail** `tasks[0].results[53].effect:effect_value` number_not_in_quote: effect_value = 0.301 does not appear in its quote
- **fail** `tasks[0].results[53].effect:se` number_not_in_quote: se = 0.31 does not appear in its quote
- **fail** `tasks[0].results[54].effect:se` number_not_in_quote: se = 0.199 does not appear in its quote
- **fail** `tasks[0].results[55].effect:effect_value` number_not_in_quote: effect_value = 0.709 does not appear in its quote
- **fail** `tasks[0].results[55].effect:se` number_not_in_quote: se = 0.238 does not appear in its quote
- **fail** `tasks[0].results[56].effect:se` number_not_in_quote: se = 0.31 does not appear in its quote
- **fail** `tasks[0].results[57].effect:effect_value` number_not_in_quote: effect_value = 0.431 does not appear in its quote
- **fail** `tasks[0].results[57].effect:se` number_not_in_quote: se = 0.197 does not appear in its quote
- **fail** `tasks[0].results[7]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[36]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[38]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[42]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[46]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[52]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[61]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[71]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[73]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[77]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[83]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 360 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 360 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.139 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 360 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 360 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 360 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].effect:n_obs` n_not_in_quote: n_obs = 212 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].effect:n_obs` n_not_in_quote: n_obs = 360 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 360 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 360 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 33.999 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 360 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 40.661 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 360 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.664 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 360 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.684 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.079 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.537 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.654 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.049 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.055 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.082 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.09 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.068 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.077 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.431 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.437 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.428 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.193 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 0.134 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 5 of 5; outcomes 10 of 10
- estimands: 31 in both runs, 0 only here, 0 only in r2
- estimates: 74 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 2/4, arms 31/40
- design cells over 0 runs and the primary: 46 agree, 9 settled by a majority (uncertainty marker), 3 unsettled (for a coder)

Disagreements:

- `study.preregistered`: 'not_stated' by 2 of 3 readings; also None (1)
- `study.focus_topic_secondary`: ('substitute_complement',) by 2 of 3 readings; also () (1)
- `tasks[0].task_label`: 'writing_editing' by 2 of 3 readings; also thinking_creatively (1)
- `tasks[0].soc_major_group`: '27' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].ai_role`: 3 readings, no majority: None (1), none (1), other (1)
- `tasks[0].arms[3].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[3].ai_role`: 3 readings, no majority: None (1), none (1), other (1)
- `tasks[0].arms[4].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[4].ai_role`: 3 readings, no majority: None (1), none (1), other (1)
