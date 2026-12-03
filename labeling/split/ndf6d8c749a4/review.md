# Split extraction, a trial — Does AI Cheapen Talk? Theory and Evidence from Global Entrepreneurship and Hiring (ndf6d8c749a4)

Four passes run 2026-12-03 06:09 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 343,207 input and 190,542 output tokens, about $2.97. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Data science recruitment context | Senders writing cover letters for a data science role and receivers evaluating them. | Job candidates and hiring screeners | p. 18 ✓ “In the hiring context, we recruit candidates with prior work experience in exactly one of two possible expertise domains (industries): a) data science” |
| T2 | Management consulting recruitment context | Senders writing cover letters for a management consulting role and receivers evaluating them. | Job candidates and hiring screeners | p. 18 ✓ “or b) management consulting. Although each sender has prior expertise in only one domain, they must write a pitch for both roles separately.” |
| T3 | Retail startup context | Senders writing startup pitches for a retail business and receivers evaluating them. | Entrepreneurs and investors | p. 19 ✓ “Our entrepreneurship setup has a parallel structure to the hiring one... prior experience in only one of two potential sectors: a) retail” |
| T4 | Education startup context | Senders writing startup pitches for an education business and receivers evaluating them. | Entrepreneurs and investors | p. 19 ✓ “or b) education. We then ask the entrepreneurs to write a pitch for a new business idea” |
| T5 | Hiring context pooled | pooled over T1 and T2. | Job candidates and hiring screeners | p. 18 ✓ “In the hiring context, job candidates (senders) wrote cover letters to persuade employers (receivers) to hire them.” |
| T6 | Entrepreneurship context pooled | pooled over T3 and T4. | Entrepreneurs and investors | p. 18 ✓ “In the entrepreneurship context, entrepreneurs (senders) wrote pitches to investors (receivers) to get funding for their venture idea.” |
| T7 | All contexts pooled | pooled over T1, T2, T3, and T4. | Job candidates, entrepreneurs, hiring screeners, and investors | p. 24 ✓ “We pool observations across entrepreneurship and hiring in our main paper and test for heterogeneous effects in Appendix D.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6, T7 | yes | no_ai_prior | Pitches written without ChatGPT | developed a pitch without using ChatGPT | senders | 3170 | p. 30 ✓ “No ChatGPT 3,170” | p. 18 ✓ “Within each domain, each sender first developed a pitch without using ChatGPT.” |
| T1 | T1, T2, T3, T4, T5, T6, T7 |  |  | Pitches written with ChatGPT | received instructions that they could use ChatGPT to rewrite or improve the pitch | senders | 3270 | p. 30 ✓ “ChatGPT 3,270” | p. 18 ✓ “After writing a pitch without ChatGPT assistance, every sender received instructions that they could use ChatGPT to rewrite or improve the pitch.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Receiver's belief about sender expertise | probability | neutral | subjective |  | secondary_outcome | recipient | probability buckets from 0 to 100 | p. 25 ✓ “We ask receivers to choose a probability bucket representing how likely a sender is to be an expert.” |
| O2 | Variance of receiver's belief about sender expertise | variance | down | performance | dispersion | performance_dispersion | recipient | p*(1-p) where p is the probability bucket midpoint | p. 26 ✓ “Because receivers’ beliefs are probabilities p that the sender is an expert, the variance of this belief is p·(1−p).” |
| O3 | Squared error of receiver's belief | squared error | down | performance | other | productivity_quality | recipient | squared difference between actual expertise and probabilistic prediction | p. 26 ✓ “we study accuracy by taking the square difference between the actual expertise of senders e_n and the receiver’s probabilistic prediction” |
| O4 | Pitch quality rating | 1-5 scale | up | performance | rating | productivity_quality | output | rated by receivers on a 1-5 scale | p. 26 ✓ “We ask receivers to rate the pitch directly using a five point scale.” |
| O5 | Pitch quality NLP rating | Flesch-Kinkaid based score | up | performance | rating | productivity_quality | output | 100 minus the raw Flesch-Kinkaid Score | p. 26 ✓ “We also obtain a more “objective” measure of the pitch quality using natural language processing (NLP), and specifically, the Flesch-Kinkaid Reading Score” |
| O6 | Variance of receiver rating | variance | neutral | performance | dispersion | performance_dispersion | output | squared deviation from condition mean | p. 26 ✓ “We then subtract each rating s* from the mean within its condition and square it. The average of these values thus has the interpretation of a variance” |
| O7 | Variance of NLP rating | variance | neutral | performance | dispersion | performance_dispersion | output | squared deviation from condition mean | p. 27 ✓ “We do the same for the NLP rating:(s NLP∗ − ¯sNLP∗ G )2” |
| O8 | Willingness to pay for costlier signal | dollars | neutral | behaviour |  | other | recipient | self-reported dollar value from $0 to $100 | p. 27 ✓ “we measure evaluators’ demand for a signal that is costlier than text... by asking subjects to choose from a range of dollar values ranging from $0 to $100.” |
| O9 | Willingness to pay for costlier signal rating | 1-5 scale | neutral | behaviour |  | other | recipient | 1-5 rating | p. 28 ✓ “Receiver Willingness to Pay (1-5 Rating)” |
| O10 | Log variance of receiver belief | log variance | down | performance | dispersion | performance_dispersion | recipient | log of p*(1-p) | p. 28 ✓ “Log(Variance of Receiver Belief)” |
| O11 | Log of squared error | log squared error | down | performance | other | productivity_quality | recipient | log of squared difference | p. 28 ✓ “Log(Squared Error)” |
| O12 | Log of pitch quality rating | log rating | up | performance | rating | productivity_quality | output | log of 1-5 rating | p. 28 ✓ “Log(Level of Signal, Rating)” |
| O13 | Log of NLP rating | log score | up | performance | rating | productivity_quality | output | log of 100 minus Flesch-Kinkaid Score | p. 28 ✓ “Log(NLP Rating)” |
| O14 | Log of variance of rating | log variance | neutral | performance | dispersion | performance_dispersion | output | log of squared deviation from condition mean | p. 28 ✓ “Log(Variance of Rating)” |
| O15 | Log of variance of NLP rating | log variance | neutral | performance | dispersion | performance_dispersion | output | log of squared deviation | p. 28 ✓ “Log(Variance of NLP Rating)” |
| O16 | Log of willingness to pay | log dollars | neutral | behaviour |  | other | recipient | log of dollar value | p. 28 ✓ “Log(Receiver Willingness to Pay)” |
| O17 | Mention of LDA Topic: General Business Experience | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 84 ✓ “ChatGPT's effect on topics in the consulting recruitment context” |
| O18 | Mention of LDA Topic: Strategic Consulting Client Management | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 84 ✓ “ChatGPT's effect on topics in the consulting recruitment context” |
| O19 | Mention of LDA Topic: Project Role Research | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 84 ✓ “ChatGPT's effect on topics in the consulting recruitment context” |
| O20 | Mention of LDA Topic: Data Science | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 84 ✓ “ChatGPT's effect on topics in the consulting recruitment context” |
| O21 | Mention of LDA Topic: Business Analysis | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 84 ✓ “ChatGPT's effect on topics in the consulting recruitment context” |
| O22 | Mention of LDA Topic: Data Science Analytical | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 85 ✓ “ChatGPT's effect on topics in the data scientist recruitment context” |
| O23 | Mention of LDA Topic: Client-Oriented Roles | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 85 ✓ “ChatGPT's effect on topics in the data scientist recruitment context” |
| O24 | Mention of LDA Topic: Technical Management | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 85 ✓ “ChatGPT's effect on topics in the data scientist recruitment context” |
| O25 | Mention of LDA Topic: Science Teamwork | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 85 ✓ “ChatGPT's effect on topics in the data scientist recruitment context” |
| O26 | Mention of LDA Topic: Strategic Projects | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 85 ✓ “ChatGPT's effect on topics in the data scientist recruitment context” |
| O27 | Mention of LDA Topic: Retail Training | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 85 ✓ “ChatGPT's effect on topics in the retail startup context” |
| O28 | Mention of LDA Topic: Retail Customer Exp. | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 85 ✓ “ChatGPT's effect on topics in the retail startup context” |
| O29 | Mention of LDA Topic: Fashion Product-Focused | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 85 ✓ “ChatGPT's effect on topics in the retail startup context” |
| O30 | Mention of LDA Topic: Education Workforce | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 85 ✓ “ChatGPT's effect on topics in the retail startup context” |
| O31 | Mention of LDA Topic: Retail Challenges | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 85 ✓ “ChatGPT's effect on topics in the retail startup context” |
| O32 | Mention of LDA Topic: Small Business | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 86 ✓ “ChatGPT's effect on topics in the education startup context” |
| O33 | Mention of LDA Topic: Customer Experience | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 86 ✓ “ChatGPT's effect on topics in the education startup context” |
| O34 | Mention of LDA Topic: Business Challenges | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 86 ✓ “ChatGPT's effect on topics in the education startup context” |
| O35 | Mention of LDA Topic: Education Skill | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 86 ✓ “ChatGPT's effect on topics in the education startup context” |
| O36 | Mention of LDA Topic: Specialized Training | binary indicator | neutral | performance | other | other | output | LDA topic categorization | p. 86 ✓ “ChatGPT's effect on topics in the education startup context” |
| O37 | Percentile of Signal Level | percentile | up | performance | rating | productivity_quality | output | percentile rank | p. 38 ✓ “percentile of ratings using ChatGPT and expertise.” |
| O38 | Percentile of P(Expertise) | percentile | neutral | subjective |  | secondary_outcome | recipient | percentile rank | p. 38 ✓ “percentile of predicted expertise (p) on ChatGPT and expertise.” |
| O39 | Absolute Error | absolute probability difference | down | performance | other | productivity_quality | recipient | absolute difference between predicted and actual | p. 79 ✓ “Absolute Error Contingency Table” |
| O41 | Log of willingness to pay rating | log rating | neutral | behaviour |  | other | recipient | log of 1-5 rating | p. 36 ✓ “Log WTP, 1-5 Scale” |
| O42 | Prediction Error | probability difference | down | performance | other | productivity_quality | recipient | midpoint of predicted bin minus actual | p. 80 ✓ “Error = Predicted - Actual Expertise” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T7 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table D7 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Receiver's belief about sender expertise. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E2 | T7 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver's belief about sender expertise. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E3 | T7 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2, Table 4, Table 5 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Squared error of receiver's belief. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E4 | T7 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2, Table 7 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality rating. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E5 | T7 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table 7 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality NLP rating. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E6 | T7 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2, Table 8 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver rating. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E7 | T7 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2, Table 8 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of NLP rating. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E8 | T7 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 2, Table 9 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E9 | T7 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 2, Table 9 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal rating. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E10 | T7 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver belief. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E11 | T7 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E12 | T7 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 2, Table 7 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E13 | T7 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 2, Table 7 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E14 | T7 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 2, Table 8 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E15 | T7 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table 2, Table 8 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E16 | T7 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table 2, Table 9 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay. | p. 28 ✓ “Table 2: Summary Statistics by ChatGPT Availability” |
| E17 | T7 | T1 vs C | O37 | full sample |  | ai_vs_no_ai |  | Table D19 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Percentile of Signal Level. | p. 38 ✓ “Effects of ChatGPT & Expertise on Ratings Percentile” |
| E18 | T7 | T1 vs C | O38 | full sample |  | ai_vs_no_ai |  | Table D20 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Percentile of P(Expertise). | p. 38 ✓ “Effects of ChatGPT & Expertise on P(Expertise) Percentile” |
| E19 | T7 | T1 vs C | O39 | full sample |  | ai_vs_no_ai |  | Table D3 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Absolute Error. | p. 79 ✓ “Absolute Error Contingency Table” |
| E20 | T7 | T1 vs C | O41 | full sample |  | ai_vs_no_ai |  | Table 9 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay rating. | p. 36 ✓ “Log WTP, 1-5 Scale” |
| E21 | T7 | T1 vs C | O42 | full sample |  | ai_vs_no_ai |  | Table D4 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Prediction Error. | p. 80 ✓ “Accuracy Contingency Table (Raw Error)” |
| E22 | T7 | T1 vs C | O11 | Non-English-speaking vs English-speaking senders |  | interaction |  | Table 10 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error, for Non-English-speaking vs English-speaking senders. | p. 38 ✓ “Table 10: ChatGPT and Non-English-Speaking Sender Contexts” |
| E23 | T7 | T1 vs C | O10 | Non-English-speaking vs English-speaking senders |  | interaction |  | Table 10 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver belief, for Non-English-speaking vs English-speaking senders. | p. 38 ✓ “Table 10: ChatGPT and Non-English-Speaking Sender Contexts” |
| E24 | T7 | T1 vs C | O12 | Non-English-speaking vs English-speaking senders |  | interaction |  | Table 10 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating, for Non-English-speaking vs English-speaking senders. | p. 38 ✓ “Table 10: ChatGPT and Non-English-Speaking Sender Contexts” |
| E25 | T7 | T1 vs C | O13 | Non-English-speaking vs English-speaking senders |  | interaction |  | Table 10 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating, for Non-English-speaking vs English-speaking senders. | p. 38 ✓ “Table 10: ChatGPT and Non-English-Speaking Sender Contexts” |
| E26 | T7 | T1 vs C | O14 | Non-English-speaking vs English-speaking senders |  | interaction |  | Table 10 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating, for Non-English-speaking vs English-speaking senders. | p. 38 ✓ “Table 10: ChatGPT and Non-English-Speaking Sender Contexts” |
| E27 | T7 | T1 vs C | O15 | Non-English-speaking vs English-speaking senders |  | interaction |  | Table 10 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating, for Non-English-speaking vs English-speaking senders. | p. 38 ✓ “Table 10: ChatGPT and Non-English-Speaking Sender Contexts” |
| E28 | T7 | T1 vs C | O16 | Non-English-speaking vs English-speaking senders |  | interaction |  | Table 10 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay, for Non-English-speaking vs English-speaking senders. | p. 38 ✓ “Table 10: ChatGPT and Non-English-Speaking Sender Contexts” |
| E29 | T7 | T1 vs C | O3 | Startup vs Hiring setting |  | interaction |  | Table D2 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Squared error of receiver's belief, for Startup vs Hiring setting. | p. 79 ✓ “differences by whether the task is in the entrepreneurship (Startup=1) or hiring (Startup=0) settings.” |
| E30 | T7 | T1 vs C | O2 | Startup vs Hiring setting |  | interaction |  | Table D2 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver's belief about sender expertise, for Startup vs Hiring setting. | p. 79 ✓ “differences by whether the task is in the entrepreneurship (Startup=1) or hiring (Startup=0) settings.” |
| E31 | T7 | T1 vs C | O4 | Startup vs Hiring setting |  | interaction |  | Table D2 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality rating, for Startup vs Hiring setting. | p. 79 ✓ “differences by whether the task is in the entrepreneurship (Startup=1) or hiring (Startup=0) settings.” |
| E32 | T7 | T1 vs C | O5 | Startup vs Hiring setting |  | interaction |  | Table D2 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality NLP rating, for Startup vs Hiring setting. | p. 79 ✓ “differences by whether the task is in the entrepreneurship (Startup=1) or hiring (Startup=0) settings.” |
| E33 | T7 | T1 vs C | O6 | Startup vs Hiring setting |  | interaction |  | Table D2 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver rating, for Startup vs Hiring setting. | p. 79 ✓ “differences by whether the task is in the entrepreneurship (Startup=1) or hiring (Startup=0) settings.” |
| E34 | T7 | T1 vs C | O7 | Startup vs Hiring setting |  | interaction |  | Table D2 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of NLP rating, for Startup vs Hiring setting. | p. 79 ✓ “differences by whether the task is in the entrepreneurship (Startup=1) or hiring (Startup=0) settings.” |
| E35 | T7 | T1 vs C | O1 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Receiver's belief about sender expertise, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E36 | T7 | T1 vs C | O2 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D22 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver's belief about sender expertise, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E37 | T7 | T1 vs C | O3 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D22 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Squared error of receiver's belief, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E38 | T7 | T1 vs C | O4 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D23 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality rating, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E39 | T7 | T1 vs C | O5 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D23 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality NLP rating, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E40 | T7 | T1 vs C | O6 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D24 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver rating, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E41 | T7 | T1 vs C | O7 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D24 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of NLP rating, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E42 | T7 | T1 vs C | O8 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D25 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E43 | T7 | T1 vs C | O9 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D25 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal rating, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E44 | T7 | T1 vs C | O10 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D22 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver belief, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E45 | T7 | T1 vs C | O11 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D22 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E46 | T7 | T1 vs C | O12 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D23 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E47 | T7 | T1 vs C | O13 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D23 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E48 | T7 | T1 vs C | O14 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D24 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E49 | T7 | T1 vs C | O15 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D24 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E50 | T7 | T1 vs C | O16 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D21, Table D25 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E51 | T7 | T1 vs C | O41 | Between-receiver variation sample |  | ai_vs_no_ai |  | Table D25 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay rating, for Between-receiver variation sample. | p. 92 ✓ “a subset of our data that includes i) each receiver’s initial evaluation, and ii) any subsequent evaluations that similarly can use (or not use) GAI before the receiver is given an opposite-GAI pitch” |
| E52 | T7 | T1 vs C | O11 | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | interaction |  | Table D26 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error, for Non-English-speaking vs English-speaking senders (between-receiver variation sample). | p. 95 ✓ “results from regressing the main dependent variables on ChatGPT and the interaction between ChatGPT and whether the sender is from a non-English-speaking country... between subjects only” |
| E53 | T7 | T1 vs C | O10 | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | interaction |  | Table D26 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver belief, for Non-English-speaking vs English-speaking senders (between-receiver variation sample). | p. 95 ✓ “results from regressing the main dependent variables on ChatGPT and the interaction between ChatGPT and whether the sender is from a non-English-speaking country... between subjects only” |
| E54 | T7 | T1 vs C | O12 | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | interaction |  | Table D26 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample). | p. 95 ✓ “results from regressing the main dependent variables on ChatGPT and the interaction between ChatGPT and whether the sender is from a non-English-speaking country... between subjects only” |
| E55 | T7 | T1 vs C | O13 | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | interaction |  | Table D26 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample). | p. 95 ✓ “results from regressing the main dependent variables on ChatGPT and the interaction between ChatGPT and whether the sender is from a non-English-speaking country... between subjects only” |
| E56 | T7 | T1 vs C | O14 | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | interaction |  | Table D26 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample). | p. 95 ✓ “results from regressing the main dependent variables on ChatGPT and the interaction between ChatGPT and whether the sender is from a non-English-speaking country... between subjects only” |
| E57 | T7 | T1 vs C | O15 | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | interaction |  | Table D26 | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample). | p. 95 ✓ “results from regressing the main dependent variables on ChatGPT and the interaction between ChatGPT and whether the sender is from a non-English-speaking country... between subjects only” |
| E58 | T2 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Table D12 | In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: General Business Experience. | p. 84 ✓ “ChatGPT's effect on topics in the consulting recruitment context” |
| E59 | T2 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Table D12 | In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Strategic Consulting Client Management. | p. 84 ✓ “ChatGPT's effect on topics in the consulting recruitment context” |
| E60 | T2 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  | Table D12 | In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Project Role Research. | p. 84 ✓ “ChatGPT's effect on topics in the consulting recruitment context” |
| E61 | T2 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  | Table D12 | In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Data Science. | p. 84 ✓ “ChatGPT's effect on topics in the consulting recruitment context” |
| E62 | T2 | T1 vs C | O21 | full sample |  | ai_vs_no_ai |  | Table D12 | In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Business Analysis. | p. 84 ✓ “ChatGPT's effect on topics in the consulting recruitment context” |
| E63 | T1 | T1 vs C | O22 | full sample |  | ai_vs_no_ai |  | Table D13 | In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Data Science Analytical. | p. 85 ✓ “ChatGPT's effect on topics in the data scientist recruitment context” |
| E64 | T1 | T1 vs C | O23 | full sample |  | ai_vs_no_ai |  | Table D13 | In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Client-Oriented Roles. | p. 85 ✓ “ChatGPT's effect on topics in the data scientist recruitment context” |
| E65 | T1 | T1 vs C | O24 | full sample |  | ai_vs_no_ai |  | Table D13 | In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Technical Management. | p. 85 ✓ “ChatGPT's effect on topics in the data scientist recruitment context” |
| E66 | T1 | T1 vs C | O25 | full sample |  | ai_vs_no_ai |  | Table D13 | In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Science Teamwork. | p. 85 ✓ “ChatGPT's effect on topics in the data scientist recruitment context” |
| E67 | T1 | T1 vs C | O26 | full sample |  | ai_vs_no_ai |  | Table D13 | In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Strategic Projects. | p. 85 ✓ “ChatGPT's effect on topics in the data scientist recruitment context” |
| E68 | T3 | T1 vs C | O27 | full sample |  | ai_vs_no_ai |  | Table D14 | In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Retail Training. | p. 85 ✓ “ChatGPT's effect on topics in the retail startup context” |
| E69 | T3 | T1 vs C | O28 | full sample |  | ai_vs_no_ai |  | Table D14 | In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Retail Customer Exp.. | p. 85 ✓ “ChatGPT's effect on topics in the retail startup context” |
| E70 | T3 | T1 vs C | O29 | full sample |  | ai_vs_no_ai |  | Table D14 | In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Fashion Product-Focused. | p. 85 ✓ “ChatGPT's effect on topics in the retail startup context” |
| E71 | T3 | T1 vs C | O30 | full sample |  | ai_vs_no_ai |  | Table D14 | In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Education Workforce. | p. 85 ✓ “ChatGPT's effect on topics in the retail startup context” |
| E72 | T3 | T1 vs C | O31 | full sample |  | ai_vs_no_ai |  | Table D14 | In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Retail Challenges. | p. 85 ✓ “ChatGPT's effect on topics in the retail startup context” |
| E73 | T4 | T1 vs C | O32 | full sample |  | ai_vs_no_ai |  | Table D15 | In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Small Business. | p. 86 ✓ “ChatGPT's effect on topics in the education startup context” |
| E74 | T4 | T1 vs C | O33 | full sample |  | ai_vs_no_ai |  | Table D15 | In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Customer Experience. | p. 86 ✓ “ChatGPT's effect on topics in the education startup context” |
| E75 | T4 | T1 vs C | O34 | full sample |  | ai_vs_no_ai |  | Table D15 | In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Business Challenges. | p. 86 ✓ “ChatGPT's effect on topics in the education startup context” |
| E76 | T4 | T1 vs C | O35 | full sample |  | ai_vs_no_ai |  | Table D15 | In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Education Skill. | p. 86 ✓ “ChatGPT's effect on topics in the education startup context” |
| E77 | T4 | T1 vs C | O36 | full sample |  | ai_vs_no_ai |  | Table D15 | In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Specialized Training. | p. 86 ✓ “ChatGPT's effect on topics in the education startup context” |

## b. The exhibits as printed

### Table 1 (p. 9) — Glossary of Notation

Cells found on the page: 10/10 (table_cells).

| Symbol | Meaning / Definition | Support / Type |
|---|---|---|
| en | Sender’s true expertise (receiver ultimately values this). | R |
| eg | Sender-specific GAI “boost” to the signal when GAI is available. | R |
| F | Joint distribution of(e n,e g)(bivariate normal) with means( ¯en, ¯eg), variances(σ 2 n,σ 2 g ), covarianceσ ng. | distribution |
| ¯en, ¯eg | Means of expertise and GAI-boost types. | R |
| σ2 n,σ 2 g | Variances ofe n ande g. | R ≥0 |
| σng | Covariance between expertise and GAI boost (key parameter). | R |
| a | Sender’s signaling effort; costa 2/2. | R |
| s | Signal (pitch quality). | R |
| s=a+e n +Ge g +ϵ | Signal technology (Eq. 1). | equation |
| G | Indicator for GAI availability. | {0,1} |
| ϵ | Noise in the signal;ϵ∼ N(0,σ 2 ϵ ). | R |
| σ2 ϵ | Variance of noiseϵ. | R ≥0 |
| E[en|s,G] | Receiver’s posterior mean belief about expertise. | R |
| P(s,G) = r·E[e n|s,G] | Payment to sender. | R |
| r | Sender’s revenue share. | R >0 |

*Notes:* Notes.This table summarizes notation in the setup of our model. Table A1 in the Appendix expands this table for use in our proofs.

### Table 2 (p. 28) — Summary Statistics by ChatGPT Availability

Cells found on the page: 56/56 (table_cells).

|  | With ChatGPT | No ChatGPT | Difference |
|---|---|---|---|
| Sender’s True Expertise (0/1) | 0.49 | 0.50 | -.0011 |
| Receiver’s Belief Sender is an Expert (p) | 0.45 | 0.45 | .0037 |
| Variance of Receiver Belief,p·(1−p) | 0.18 | 0.17 | .0064*** |
| Log(Variance of Receiver Belief) | -1.82 | -1.86 | .043*** |
| Squared Error: [True Expertise - Receiver Belief]2 | 0.31 | 0.30 | .003 |
| Log(Squared Error) | -1.90 | -1.99 | .092** |
| Level of Signal (Rating 1-5 by Receiver) | 2.91 | 2.83 | .084*** |
| Log(Level of Signal, Rating) | 0.96 | 0.92 | .044*** |
| Level of Signal (Natural Language Processing, NLP) | 69.95 | 53.04 | 17*** |
| Log(NLP Rating) | 4.23 | 3.92 | .32*** |
| Variance of Rating | 1.45 | 1.58 | -.14*** |
| Log(Variance of Rating) | -1.07 | -0.53 | -.54*** |
| Variance of NLP Rating | 134.31 | 304.95 | -171*** |
| Log(Variance of NLP Rating) | 3.51 | 4.38 | -.87*** |
| Receiver Willingness to Pay ($) | 39.37 | 37.27 | 2.1*** |
| Receiver Willingness to Pay (1-5 Rating) | 2.47 | 2.36 | .1*** |
| Log(Receiver Willingness to Pay) | 3.39 | 3.31 | .079*** |

*Notes:* Notes: This table contains summary statistics for ChatGPT and non-ChatGPT messages. N=6, 438 total sender×receiver pairs. In 3, 270(50.78%)observations, the sender had ChatGPT available to develop their pitch. The stars are given by the p-values of the t-test of a difference in means with zero. +p<0.1, *p<0.05, **p<0.01, ***p<0.001.

### Table 3 (p. 29) — Confusion Matrix (Full Experiment)

Cells found on the page: 19/19 (table_cells).

| Predicted Expertise | [0, 0.2] | (0.2, 0.4] | (0.4, 0.6] | (0.6, 0.8] | (0.8, 1] | Total |
|---|---|---|---|---|---|---|
| Actual Expert | 721 | 597 | 707 | 766 | 394 | 3, 185 |
| Actual Non-Expert | 926 | 648 | 651 | 688 | 340 | 3, 253 |
| Total | 1, 647 | 1, 245 | 1, 358 | 1, 454 | 734 | 6, 438 |
| Pearsonχ 2(4) =37.3575,p<0.001 |  |  |  |  |  |  |

*Notes:* Notes: This table shows a confusion matrix for all predictions made by receivers/screeners in the data. The null hypothesis in theχ 2 test is that the distribution of predicted expertise is statistically independent of the rater’s forecasts.

### Table 4 (p. 30) — Squared Error Contingency Table

Cells found on the page: 19/19 (table_cells).

| Error2 = (Predicted - Actual Expertise)2 | .01 | .09 | .25 | .49 | .81 | Total |
|---|---|---|---|---|---|---|
| No ChatGPT | 703 | 679 | 643 | 599 | 546 | 3,170 |
| ChatGPT | 617 | 735 | 715 | 686 | 517 | 3,270 |
| Total | 1,320 | 1,414 | 1,358 | 1,285 | 1,063 | 6,440 |
| Pearsonχ 2(4) =16.7709,p=0.002 |  |  |  |  |  |  |

*Notes:* Notes: This is a contingency table expressing raw counts of observations in all categories. We calculate predicted expertise by using the midpoint of all five probability bins [0-.2], [0.2-.4], [.4-.6], [.6-.8] and [.8-1]. The null hypothesis of theχ 2 test is: The distribution of the errors is identical whether ChatGPT is available or not.

### Table 5 (p. 30) — ChatGPT Increases Screening Errors

Cells found on the page: 41/41 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) |
|---|---|---|---|---|---|---|---|---|
| ChatGPT | .0064*** | .0059*** | .043*** | .041*** | .003 | .0011 | .092** | .077* |
| ChatGPT (SE) | (.0018) | (.0019) | (.012) | (.012) | (.0067) | (.0074) | (.039) | (.041) |
| FEs | - | All | - | All | - | All | - | All |
| R2 | .0023 | .26 | .0024 | .26 | .000029 | .2 | .0009 | .22 |
| DV Mean | .17 | .17 | -1.8 | -1.8 | .31 | .31 | -1.9 | -1.9 |
| Observations | 6,438 | 6,438 | 6,438 | 6,438 | 6,438 | 6,438 | 6,438 | 6,438 |

*Notes:* Notes: The table shows results from our regression approach in Equation 3 to study how ChatGPT affects screening errors. As the outcome variable, we use measures of screening errors and regress them on ChatGPT. The columns using all fixed effects are outlined in Equation 3 and include sender, receiver, domain, and order fixed effects. Robust standard errors (in parentheses) are clustered at the receiver level. +p<0.1, *p<0.05, **p<0.01, ***p<0.001.

### Table 6 (p. 32) — Expert Signal Quality is Higher

Cells found on the page: 16/16 (table_cells).

|  | (1) | (2) | (3) |
|---|---|---|---|
| Expertise | .16*** | .13*** | .18*** |
| Expertise (SE) | (.031) | (.045) | (.046) |
| FEs | All | All | All |
| Senders’ sample | All | ChatGPT | No ChatGPT |
| R2 | .37 | .51 | .55 |
| DV Mean | 2.9 | 2.9 | 2.8 |
| Observations | 6,438 | 3,239 | 3,135 |

*Notes:* Notes: In this table, we predict the level of the signal using whether senders are experts. Column 1 shows the full sample. Column 2 shows pitches that can use ChatGPT. Column 3 shows pitches that cannot use ChatGPT. Robust standard errors (in parentheses) are clustered at the receiver level. +p<0.1, *p<0.05, **p<0.01, ***p<0.001.

### Table 7 (p. 34) — ChatGPT Increases the Level of the Signal

Cells found on the page: 41/41 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) |
|---|---|---|---|---|---|---|---|---|
| ChatGPT | .084** | .12*** | .044*** | .056*** | 17*** | 17*** | .31*** | .32*** |
| ChatGPT (SE) | (.034) | (.031) | (.014) | (.014) | (.41) | (.34) | (.0075) | (.0065) |
| FEs | - | Full | - | Full | - | Full | - | Full |
| R2 | .0012 | .37 | .0018 | .37 | .25 | .7 | .26 | .7 |
| DV Mean | 2.9 | 2.9 | .94 | .94 | 62 | 62 | 4.1 | 4.1 |
| Observations | 6,438 | 6,438 | 6,438 | 6,438 | 6,440 | 6,440 | 6,440 | 6,440 |

*Notes:* Notes: The table shows results from our regression approach in Equation 3 to study how ChatGPT affects the level of the signal. As the outcome variable, we use the level of the signal (as measured by evaluators’ ratings and NLP) and regress it on ChatGPT. The columns using all fixed effects are outlined in Equation 3 and include sender, receiver, domain, and order fixed effects. Robust standard errors (in parentheses) are clustered at the receiver level. +p<0.1, *p<0.05, **p<0.01, ***p<0.001.

### Table 8 (p. 35) — ChatGPT Lowers Dispersion of Signals

Cells found on the page: 41/41 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) |
|---|---|---|---|---|---|---|---|---|
| ChatGPT | -.14*** | -.13*** | -.54*** | -.56*** | -171*** | -186*** | -.87*** | -.92*** |
| ChatGPT (SE) | (.041) | (.043) | (.057) | (.062) | (16) | (16) | (.054) | (.053) |
| FEs | - | All | - | All | - | All | - | All |
| R2 | .002 | .27 | .015 | .23 | .019 | .51 | .036 | .48 |
| DV Mean | 1.5 | 1.5 | -.8 | -.8 | 218 | 218 | 3.9 | 3.9 |
| Observations | 6,438 | 6,438 | 6,438 | 6,438 | 6,440 | 6,440 | 6,440 | 6,440 |

*Notes:* Notes: The table shows results from our regression approach in Equation 3 to study the dispersion of signals. As the outcome variable, we use the variance of the signal as measured by evaluators’ ratings and NLP and regress it on ChatGPT. The columns using all fixed effects are outlined in Equation 3 and include sender, receiver, domain, and order fixed effects. Robust standard errors (in parentheses) are clustered at the receiver level. +p<0.1, *p<0.05, **p<0.01, ***p<0.001.

### Table 9 (p. 36) — ChatGPT Increases Demand for Costlier Signals

Cells found on the page: 41/41 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) |
|---|---|---|---|---|---|---|---|---|
| ChatGPT | 2.1*** | 2.4*** | .079*** | .089*** | .1*** | .12*** | .055*** | .061*** |
| ChatGPT (SE) | (.73) | (.62) | (.022) | (.019) | (.036) | (.031) | (.016) | (.014) |
| FEs | - | All | - | All | - | All | - | All |
| R2 | .0016 | .47 | .0023 | .46 | .0016 | .47 | .0022 | .47 |
| DV Mean | 38 | 38 | 3.3 | 3.3 | 2.4 | 2.4 | .72 | .72 |
| Observations | 6,438 | 6,438 | 6,438 | 6,438 | 6,438 | 6,438 | 6,438 | 6,438 |

*Notes:* Notes: The table shows results from our regression approach in Equation 3 to study the demand for costlier signals. As the outcome variable, we use receivers’ willingness to pay for costlier signals, which we regress on ChatGPT. The columns using all fixed effects are outlined in Equation 3 and include sender, receiver, domain, and order fixed effects. Robust standard errors (in parentheses) are clustered at the receiver level. +p<0.1, *p<0.05, **p<0.01, ***p<0.001.

### Table 10 (p. 40) — ChatGPT and Non-English-Speaking Sender Contexts

Cells found on the page: 50/50 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) |
|---|---|---|---|---|---|---|---|
| ChatGPT | .17*** | .051*** | .069*** | .34*** | -.6*** | -.96*** | .1*** |
| ChatGPT (SE) | (.049) | (.014) | (.015) | (.0075) | (.07) | (.062) | (.022) |
| ChatGPT×Non-English | -.34*** | -.038 | -.048* | -.092*** | .15 | .14 | -.048 |
| ChatGPT×Non-English (SE) | (.096) | (.027) | (.028) | (.012) | (.13) | (.12) | (.04) |
| FEs | All | All | All | All | All | All | All |
| R2 | .22 | .26 | .37 | .7 | .23 | .48 | .46 |
| DV Mean | -1.9 | -1.8 | .94 | 4.1 | -.8 | 3.9 | 3.3 |
| Observations | 6,438 | 6,438 | 6,438 | 6,440 | 6,438 | 6,440 | 6,438 |

*Notes:* Notes: The table shows results from our regression approach in Equation 3, adding an interaction between Non-English-speaking subjects and ChatGPT. We study all of the main dependent variables. The columns using all fixed effects are outlined in Equation 3 and include sender, receiver, domain, and order fixed effects. Robust standard errors (in parentheses) are clustered at the receiver level. +p<0.1, *p<0.05, **p<0.01, ***p<0.001.

### Table A1 (p. 55) — Expanded Glossary of Notation used in Results/Proofs

Cells found on the page: 11/11 (table_cells).

| Symbol | Meaning / Definition | Support / Type |
|---|---|---|
| E[en|s,G] | Receiver’s posterior mean belief about expertise. | R |
| π(G) | Weight on the signal in Bayesian updating. | [0,1] |
| P(s,G) =r·E[e n|s,G] | Payment to sender. | R |
| r | Sender’s revenue share. | R >0 |
| us =P− a2 2 | Sender’s utility. | R |
| fB(b;x,G) | PDF of receiver beliefsbgiven true expertisex. | density |
| L(x,G) | Squared-error loss(x−b) 2 averaged over beliefs. | R ≥0 |
| ρ(G) | Correlation betweene n and signal underG. | [-1,1] |
| Ex[L(x,G)] | Average loss(1−ρ(G) 2)σ2 n. | R ≥0 |
| σ−,σ + | Cutoffs: accuracy improves ifσ ng /∈(σ−,σ +). | constants |
| σS | Cutoff for mean signal increase (σS <0). | constant |
| Var(s|G) | Variance of signals in population. | R ≥0 |
| Dispersion cond. | Var(s|1)>Var(s|0)⇐ ⇒σ ng/σ2 g ≥ −1/2. | condition |

*Notes:* Notes.This table summarizes notation in the setup of our model. Table 1 in the main text is a similar table about the basic setup.

### Table D1 (p. 78) — Summary Statistics by Setting

Cells found on the page: 56/56 (table_cells).

|  | Startup | Hiring | Difference |
|---|---|---|---|
| Sender’s True Expertise (0/1) | 0.49 | 0.50 | -.0074 |
| Receiver’s Belief Sender is an Expert (p) | 0.43 | 0.47 | -.033*** |
| Variance of Receiver Belief,p·(1−p) | 0.17 | 0.17 | .00034 |
| Log(Variance of Receiver Belief) | -1.84 | -1.84 | .00091 |
| Squared Error: [True Expertise - Receiver Belief] 2 | 0.30 | 0.31 | -.01 |
| Log(Squared Error) | -1.97 | -1.92 | -.049 |
| Level of Signal (Rating 1-5 by Receiver) | 2.78 | 2.96 | -.19*** |
| Log(Level of Signal, Rating) | 0.90 | 0.98 | -.082*** |
| Level of Signal (NLP) | 59.76 | 63.52 | -3.8*** |
| Log(NLP Rating) | 4.03 | 4.12 | -.089*** |
| Variance of Rating | 1.55 | 1.48 | .07* |
| Log(Variance of Rating) | -0.75 | -0.85 | .098* |
| Variance of NLP Rating | 248.48 | 187.63 | 61*** |
| Log(Variance of NLP Rating) | 4.05 | 3.82 | .23*** |
| Receiver WTP | 38.60 | 38.07 | .53 |
| Receiver WTP (1-5 Rating) | 2.43 | 2.40 | .027 |
| Log(Receiver WTP) | 3.36 | 3.34 | .014 |

*Notes:* Notes: This table contains summary statistics for our hiring and entrepreneurship settings. The average dependent variables are similar across the two settings. +p<0.1, *p<0.05, **p<0.01, ***p<0.001

### Table D2 (p. 79) — Effect Differences by Setting

Cells found on the page: 43/43 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| ChatGPT | -.0087 | .003 | .086* | 12*** | -.12* | -165*** |
| ChatGPT (SE) | (.01) | (.0028) | (.045) | (.36) | (.063) | (16) |
| ChatGPT×Startup | .019 | .0058 | .06 | 9.2*** | -.019 | -42 |
| ChatGPT×Startup (SE) | (.015) | (.0037) | (.063) | (.59) | (.085) | (31) |
| FEs | All | All | All | All | All | All |
| R2 | .2 | .26 | .37 | .72 | .27 | .51 |
| DV Mean | .31 | .17 | 2.9 | 62 | 1.5 | 218 |
| Observations | 6,438 | 6,438 | 6,438 | 6,440 | 6,438 | 6,440 |

*Notes:* Notes: This table shows differences in the main dependent variables by whether the task is in the entrepreneurship (Startup=1) or hiring (Startup=0) settings. The columns include sender, receiver, domain, and order fixed effects. Robust standard errors (in parentheses) are clustered at the receiver level. +p<0.1, *p<0.05, **p<0.01, ***p<0.001

### Table D3 (p. 79) — Absolute Error Contingency Table

Cells found on the page: 19/19 (table_cells).

| Abs(Error) =|Predicted - Actual Expertise| | .1 | .3 | .5 | .7 | .9 | Total |
|---|---|---|---|---|---|---|
| No ChatGPT | 703 | 679 | 643 | 599 | 546 | 3,170 |
| ChatGPT | 617 | 735 | 715 | 686 | 515 | 3,268 |
| Total | 1,320 | 1,414 | 1,358 | 1,285 | 1,061 | 6,438 |
| Pearsonχ 2(4) =16.9464,p=0.002 |  |  |  |  |  |  |

*Notes:* Notes: This is a contingency table expressing raw counts of observations in all categories. We examine ChatGPT×squared error. We calculate predicted expertise by using the midpoint of all five probability bins [0-.2], [0.2-.4], [.4-.6], [.6-.8] and [.8-1]. The null hypothesis of theχ 2 test is: The distribution of the error categories is the same whether ChatGPT=0 or ChatGPT=1 (in other words, ChatGPT is statistically independent of error).

### Figure 1 (p. 13) — Information Loss Under GAI

This figure plots the expected squared error loss under GAI (derived in Lemma A2) as a function of different covariance parametersσ ng. GAI makes receivers’ inferences more accurate when the covariance between expertise and GAI is extreme. To visualize a specific relationship in this plot, we set variances equal to one, except the variance of GAI boost, which is set to two.

### Figure 2 (p. 39) — Covariance Estimates

This figure shows 90% and 95% confidence intervals for our covariance estimates across the three populations we study.

### Figure A1 (p. 60) — Loss for different covariance values between expertise and GAI boost.

Loss for different covariance values between expertise and GAI boost. All other noise parameters are normalized to one, and the mean expertise is set to 0.5. For example, when the covariance between expertise and GAI boost is negative (set to−0.9 in the figure), the loss of screening extreme types is larger than when the covariance is positive (0.9); but the loss is smaller when screening intermediate types. Another observation is that GAI does not necessarily make screening less accurate. For example, GAI dominates no GAI when the covariance between GAI boost and expertise is positive.

### Figure A2 (p. 68) — Accuracy Loss and Covariance, 1,319 randomly drawn distributions



### Figure A3 (p. 69) — Accuracy Loss and Covariance, 128,401 randomly drawn distributions



### Figure C4 (p. 73) — Experiment layout



### Figure C5 (p. 73) — Receiver Pitch Randomization: First 4 Assignments

Notes: This figure shows how receivers are assigned their eight different senders’ pitches to review. This diagram shows the first four assignments, and the remaining four continue the binary tree pattern above, with ap=1/2 split between ChatGPT and No-ChatGPT after each assignment to a sender.

### Numbers stated in the text

- p. 3 ✓ “On average, candidates’ access to GAI causes information losses equivalent to a 4-9% increase in screening errors (the difference between predicted and actual expertise).” — Information loss from GAI on screening errors.
- p. 3 ✓ “We find that when candidates can use GAI for their pitch text, evaluators increase their demand for other signals to evaluate candidates (e.g., background investigations or market research) that are costlier than text by about 6-9%.” — Increase in demand for costlier signals.
- p. 3 ✓ “Over the whole population, we find the covariance between the candidate’s signal boost and expertise to be slightly negative (−0.012,p=0.072), implying that GAI helps low-quality candidates in our setting slightly more than high-quality ones, on average.” — Covariance between candidate's signal boost and expertise.
- p. 13 ✓ “The program then had 3,000 subjects blindly evaluate the professional’s and novice’s artwork, both with and without GAI.” — Number of subjects evaluating artwork.
- p. 18 ✓ “Each receiver evaluated eight randomly assigned pitches, each with a 50 percent probability of being written with access to ChatGPT.” — Receiver pitch evaluation design.
- p. 22 ✓ “Both senders and receivers get about $12/hour for completing the tasks.” — Compensation for subjects.
- p. 23 ✓ “In total, we have 343 unique senders and 801 unique receivers, about half of each in the entrepreneurship and hiring contexts.” — Sample size of senders and receivers.
- p. 23 ✓ “Four receivers bridged the entrepreneurship and hiring domain, so they completed two sets of evaluations. This leaves our final dataset with 6,440 evaluations.” — Total number of evaluations.
- p. 23 ✓ “Of our total observations, 3,192 come from the recruitment context, and 3,248 come from the entrepreneurship context.” — Observations split by context.
- p. 27 ✓ “When senders can use ChatGPT, screening accuracy is lower by 4-9%.” — Decrease in screening accuracy with ChatGPT.
- p. 27 ✓ “The level of the signal (pitch quality) increases by 4% with ChatGPT when measured as the ratings by receivers.” — Increase in signal level with ChatGPT.
- p. 27 ✓ “Table 2 shows that ChatGPT lowers the dispersion of the signal by 54% when using the ratings by receivers and 87% when using the NLP score.” — Decrease in signal dispersion with ChatGPT.
- p. 28 ✓ “Finally, we find that receivers are willing to pay 8% more on average for additional information in the ChatGPT condition than in the control.” — Increase in willingness to pay for additional information.
- p. 31 ✓ “Specifically, when senders can use ChatGPT, on average, receivers think the senders have a 45% chance of being an expert.” — Receiver's belief of sender expertise under ChatGPT.
- p. 31 ✓ “In both conditions, exactly 50% of senders are “experts.” Errors increase under ChatGPT because the receivers label expertise incorrectly (within the same overall amount of expertise).” — True proportion of experts.
- p. 33 ✓ “The results show that ChatGPT increases the level of the signal by 4-6% when using the evaluators’ rating as the measure of level (columns 1–4).” — Increase in signal level using evaluator ratings.
- p. 33 ✓ “When using the NLP-created measure (columns 5–8), we find larger percentage effects of around +32%.” — Increase in signal level using NLP measure.
- p. 33 ✓ “The base rate in the non-ChatGPT control group is 53 (a Flesch-Kinkaid Score of 47), which corresponds to the reading level of a high-school senior.” — Base rate of NLP signal level.
- p. 35 ✓ “Using the receivers’ rating of signals, the variance decreases by about 9%.” — Decrease in signal variance using receiver ratings.
- p. 36 ✓ “We find that receivers increase their willingness to pay by about 6-9% when senders can use ChatGPT regardless of the specification.” — Increase in demand for costlier signals.
- p. 36 ✓ “For example, from columns 1 and 2, this translates into an additional $2.10–$2.40 per pitch.” — Additional willingness to pay per pitch.
- p. 37 ✓ “Applying our strategy for estimatingσ ng, as outlined in Appendix B, reveals a negative covariance—with a point estimate of−0.012 and a bootstrapped standard error of 0.0066.” — Estimate of covariance between expertise and GAI boost.
- p. 38 ✓ “We find that for senders from non-English-speaking countries, 26 σng was +0.056 (positive), with a bootstrapped standard error of 0.013 and ap-value below 0.001 when tested against zero.” — Covariance estimate for senders from non-English-speaking countries.
- p. 38 ✓ “By contrast, for senders whodocome from English-speaking countries, we find a more strongly negative estimate ofσ ng: a point estimate of -0.034 with a bootstrapped standard error of 0.0075 and ap-value below 0.001 when tested against zero.” — Covariance estimate for senders from English-speaking countries.
- p. 40 ✓ “We also find that expertise increases the ranking of the level of the sender’s signal by 2.8-3.5 percentiles.” — Effect of expertise on signal ranking.
- p. 40 ✓ “Experts also have 4.0-4.8 percentiles higher perceived expertise. However, ChatGPT increases the sender’s ranking by only about 2 percentiles and has no effect on perceived expertise.” — Percentile changes due to expertise and ChatGPT.
- p. 41 ✓ “When we implement this design empirically, we can quantify both the degree of information loss (of 4-9%) and the magnitude of the parameters generating that change (a negativeσ ng =−0.012).” — Degree of information loss and covariance estimate.
- p. 89 ✓ “On average, 9 percent of the pitches exhibit a subject change with ChatGPT.” — Percent of pitches changing subject with ChatGPT.

## c. The estimates mapped to the estimands

### E1 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Receiver's belief about sender expertise.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | supporting | Table 2, col Difference, row Receiver’s Belief Sender is an Expert (p) | Difference in means |  | 0.45 |  |  | 0.45 |  | 6438 | .0037 | 0.0037 | mean_difference | probability |  |  |  |  |  |  | p. 28 ✓ “Receiver’s Belief Sender is an Expert (p) \| 0.45 \| 0.45 \| .0037” |  |
| E1_2 | robustness | Table D7, col (1), row ChatGPT | Regression with no fixed effects |  | 0.45 |  |  |  |  | 6438 | .0037 | 0.0037 | regression_coefficient | probability | 0.0075 |  |  |  |  | receiver | p. 81 ✓ “ChatGPT \| .0037 \| .0076” |  |
| E1_3 | main | Table D7, col (2), row ChatGPT | Regression with all fixed effects |  | 0.45 |  |  |  |  | 6438 | .0076 | 0.0076 | regression_coefficient | probability | 0.0073 |  |  |  |  | receiver | p. 81 ✓ “ChatGPT \| .0037 \| .0076” |  |

*Why E1_3 is the main estimate:* Appendix table with the preferred full set of fixed effects.

### E2 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver's belief about sender expertise.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | supporting | Table 2, col Difference, row Variance of Receiver Belief,p·(1−p) | Difference in means |  | 0.17 |  |  | 0.18 |  | 6438 | .0064*** | 0.0064 | mean_difference | variance |  |  |  | *** |  |  | p. 28 ✓ “Variance of Receiver Belief,p·(1−p) \| 0.18 \| 0.17 \| .0064***” |  |
| E2_2 | supporting | Table 5, col (1), row ChatGPT | Regression with no fixed effects |  | 0.17 |  |  |  |  | 6438 | .0064*** | 0.0064 | regression_coefficient | variance | 0.0018 |  |  | *** |  | receiver | p. 30 ✓ “ChatGPT \| .0064*** \| .0059***” |  |
| E2_3 | main | Table 5, col (2), row ChatGPT | Regression with all fixed effects |  | 0.17 |  |  |  |  | 6438 | .0059*** | 0.0059 | regression_coefficient | variance | 0.0019 |  |  | *** |  | receiver | p. 30 ✓ “ChatGPT \| .0064*** \| .0059***” |  |

*Why E2_3 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E3 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Squared error of receiver's belief.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | supporting | Table 2, col Difference, row Squared Error: [True Expertise - Receiver Belief]2 | Difference in means |  | 0.3 |  |  | 0.31 |  | 6438 | .003 | 0.003 | mean_difference | squared error |  |  |  |  |  |  | p. 28 ✓ “Squared Error: [True Expertise - Receiver Belief]2 \| 0.31 \| 0.30 \| .003” |  |
| E3_2 | main | Table 5, col (6), row ChatGPT | Regression with all fixed effects |  | 0.3 |  |  |  |  | 6438 | .0011 | 0.0011 | regression_coefficient | squared error | 0.0074 |  |  |  |  | receiver | p. 30 ✓ “ChatGPT \| .003 \| .0011” |  |

*Why E3_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E4 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | supporting | Table 2, col Difference, row Level of Signal (Rating 1-5 by Receiver) | Difference in means |  | 2.83 |  |  | 2.91 |  | 6438 | .084*** | 0.084 | mean_difference | rating |  |  |  | *** |  |  | p. 28 ✓ “Level of Signal (Rating 1-5 by Receiver) \| 2.91 \| 2.83 \| .084***” |  |
| E4_2 | main | Table 7, col (2), row ChatGPT | Regression with all fixed effects |  | 2.83 |  |  |  |  | 6438 | .12*** | 0.12 | regression_coefficient | rating | 0.031 |  |  | *** |  | receiver | p. 34 ✓ “ChatGPT \| .084** \| .12***” |  |

*Why E4_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E5 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality NLP rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | supporting | Table 2, col Difference, row Level of Signal (Natural Language Processing, NLP) | Difference in means |  | 53.04 |  |  | 69.95 |  | 6440 | 17*** | 17.0 | mean_difference | score |  |  |  | *** |  |  | p. 28 ✓ “Level of Signal (Natural Language Processing, NLP) \| 69.95 \| 53.04 \| 17***” |  |
| E5_2 | main | Table 7, col (6), row ChatGPT | Regression with all fixed effects |  | 53.04 |  |  |  |  | 6440 | 17*** | 17.0 | regression_coefficient | score | 0.34 |  |  | *** |  | receiver | p. 34 ✓ “ChatGPT \| 17*** \| 17***” |  |

*Why E5_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E6 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | supporting | Table 2, col Difference, row Variance of Rating | Difference in means |  | 1.58 |  |  | 1.45 |  | 6438 | -.14*** | -0.14 | mean_difference | variance |  |  |  | *** |  |  | p. 28 ✓ “Variance of Rating \| 1.45 \| 1.58 \| -.14***” |  |
| E6_2 | main | Table 8, col (2), row ChatGPT | Regression with all fixed effects |  | 1.58 |  |  |  |  | 6438 | -.13*** | -0.13 | regression_coefficient | variance | 0.043 |  |  | *** |  | receiver | p. 35 ✓ “ChatGPT \| -.14*** \| -.13***” |  |

*Why E6_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E7 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of NLP rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | supporting | Table 2, col Difference, row Variance of NLP Rating | Difference in means |  | 304.95 |  |  | 134.31 |  | 6440 | -171*** | -171.0 | mean_difference | variance |  |  |  | *** |  |  | p. 28 ✓ “Variance of NLP Rating \| 134.31 \| 304.95 \| -171***” |  |
| E7_2 | main | Table 8, col (6), row ChatGPT | Regression with all fixed effects |  | 304.95 |  |  |  |  | 6440 | -186*** | -186.0 | regression_coefficient | variance | 16.0 |  |  | *** |  | receiver | p. 35 ✓ “ChatGPT \| -171*** \| -186***” |  |

*Why E7_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E8 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | supporting | Table 2, col Difference, row Receiver Willingness to Pay ($) | Difference in means |  | 37.27 |  |  | 39.37 |  | 6438 | 2.1*** | 2.1 | mean_difference | dollars |  |  |  | *** |  |  | p. 28 ✓ “Receiver Willingness to Pay ($) \| 39.37 \| 37.27 \| 2.1***” | p. 36 ✓ “For example, from columns 1 and 2, this translates into an additional $2.10–$2.40 per pitch.” |
| E8_2 | main | Table 9, col (2), row ChatGPT | Regression with all fixed effects |  | 37.27 |  |  |  |  | 6438 | 2.4*** | 2.4 | regression_coefficient | dollars | 0.62 |  |  | *** |  | receiver | p. 36 ✓ “ChatGPT \| 2.1*** \| 2.4***” | p. 36 ✓ “For example, from columns 1 and 2, this translates into an additional $2.10–$2.40 per pitch.” |

*Why E8_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E9 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | supporting | Table 2, col Difference, row Receiver Willingness to Pay (1-5 Rating) | Difference in means |  | 2.36 |  |  | 2.47 |  | 6438 | .1*** | 0.1 | mean_difference | rating |  |  |  | *** |  |  | p. 28 ✓ “Receiver Willingness to Pay (1-5 Rating) \| 2.47 \| 2.36 \| .1***” |  |
| E9_2 | main | Table 9, col (6), row ChatGPT | Regression with all fixed effects |  | 2.36 |  |  |  |  | 6438 | .12*** | 0.12 | regression_coefficient | rating | 0.031 |  |  | *** |  | receiver | p. 36 ✓ “ChatGPT \| .1*** \| .12***” |  |

*Why E9_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E10 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver belief.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | supporting | Table 2, col Difference, row Log(Variance of Receiver Belief) | Difference in means |  | -1.86 |  |  | -1.82 |  | 6438 | .043*** | 0.043 | mean_difference | variance |  |  |  | *** |  |  | p. 28 ✓ “Log(Variance of Receiver Belief) \| -1.82 \| -1.86 \| .043***” |  |
| E10_2 | main | Table 5, col (4), row ChatGPT | Regression with all fixed effects |  | -1.86 |  |  |  |  | 6438 | .041*** | 0.041 | regression_coefficient | variance | 0.012 |  |  | *** |  | receiver | p. 30 ✓ “ChatGPT \| .043*** \| .041***” | p. 27 ✓ “When senders can use ChatGPT, screening accuracy is lower by 4-9%.” |

*Why E10_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E11 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | supporting | Table 2, col Difference, row Log(Squared Error) | Difference in means |  | -1.99 |  |  | -1.9 |  | 6438 | .092** | 0.092 | mean_difference | squared error |  |  |  | ** |  |  | p. 28 ✓ “Log(Squared Error) \| -1.90 \| -1.99 \| .092**” |  |
| E11_2 | main | Table 5, col (8), row ChatGPT | Regression with all fixed effects |  | -1.99 |  |  |  |  | 6438 | .077* | 0.077 | regression_coefficient | squared error | 0.041 |  |  | * |  | receiver | p. 30 ✓ “ChatGPT \| .092** \| .077*” | p. 27 ✓ “When senders can use ChatGPT, screening accuracy is lower by 4-9%.” |

*Why E11_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E12 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | supporting | Table 2, col Difference, row Log(Level of Signal, Rating) | Difference in means |  | 0.92 |  |  | 0.96 |  | 6438 | .044*** | 0.044 | mean_difference | rating |  |  |  | *** |  |  | p. 28 ✓ “Log(Level of Signal, Rating) \| 0.96 \| 0.92 \| .044***” |  |
| E12_2 | main | Table 7, col (4), row ChatGPT | Regression with all fixed effects |  | 0.92 |  |  |  |  | 6438 | .056*** | 0.056 | regression_coefficient | rating | 0.014 |  |  | *** |  | receiver | p. 34 ✓ “ChatGPT \| .044*** \| .056***” | p. 33 ✓ “The results show that ChatGPT increases the level of the signal by 4-6% when using the evaluators’ rating as the measure of level (columns 1–4).” |

*Why E12_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E13 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | supporting | Table 2, col Difference, row Log(NLP Rating) | Difference in means |  | 3.92 |  |  | 4.23 |  | 6440 | .32*** | 0.32 | mean_difference | score |  |  |  | *** |  |  | p. 28 ✓ “Log(NLP Rating) \| 4.23 \| 3.92 \| .32***” |  |
| E13_2 | main | Table 7, col (8), row ChatGPT | Regression with all fixed effects |  | 3.92 |  |  |  |  | 6440 | .32*** | 0.32 | regression_coefficient | score | 0.0065 |  |  | *** |  | receiver | p. 34 ✓ “ChatGPT \| .31*** \| .32***” | p. 33 ✓ “When using the NLP-created measure (columns 5–8), we find larger percentage effects of around +32%.” |

*Why E13_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects, specifically quoted in text.

### E14 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 2, col Difference, row Log(Variance of Rating) | Difference in means |  | -0.53 |  |  | -1.07 |  | 6438 | -.54*** | -0.54 | mean_difference | variance |  |  |  | *** |  |  | p. 28 ✓ “Log(Variance of Rating) \| -1.07 \| -0.53 \| -.54***” | p. 27 ✓ “Table 2 shows that ChatGPT lowers the dispersion of the signal by 54% when using the ratings by receivers...” |
| E14_2 | supporting | Table 8, col (4), row ChatGPT | Regression with all fixed effects |  | -0.53 |  |  |  |  | 6438 | -.56*** | -0.56 | regression_coefficient | variance | 0.062 |  |  | *** |  | receiver | p. 35 ✓ “ChatGPT \| -.54*** \| -.56***” |  |

*Why E14_1 is the main estimate:* Specifically quoted in text as 54% decrease.

### E15 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 2, col Difference, row Log(Variance of NLP Rating) | Difference in means |  | 4.38 |  |  | 3.51 |  | 6440 | -.87*** | -0.87 | mean_difference | variance |  |  |  | *** |  |  | p. 28 ✓ “Log(Variance of NLP Rating) \| 3.51 \| 4.38 \| -.87***” | p. 27 ✓ “... and 87% when using the NLP score.” |
| E15_2 | supporting | Table 8, col (8), row ChatGPT | Regression with all fixed effects |  | 4.38 |  |  |  |  | 6440 | -.92*** | -0.92 | regression_coefficient | variance | 0.053 |  |  | *** |  | receiver | p. 35 ✓ “ChatGPT \| -.87*** \| -.92***” |  |

*Why E15_1 is the main estimate:* Specifically quoted in text as 87% decrease.

### E16 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | supporting | Table 2, col Difference, row Log(Receiver Willingness to Pay) | Difference in means |  | 3.31 |  |  | 3.39 |  | 6438 | .079*** | 0.079 | mean_difference | dollars |  |  |  | *** |  |  | p. 28 ✓ “Log(Receiver Willingness to Pay) \| 3.39 \| 3.31 \| .079***” |  |
| E16_2 | main | Table 9, col (4), row ChatGPT | Regression with all fixed effects |  | 3.31 |  |  |  |  | 6438 | .089*** | 0.089 | regression_coefficient | dollars | 0.019 |  |  | *** |  | receiver | p. 36 ✓ “ChatGPT \| .079*** \| .089***” | p. 36 ✓ “We find that receivers increase their willingness to pay by about 6-9% when senders can use ChatGPT regardless of the specification.” |

*Why E16_2 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E17 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Percentile of Signal Level.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table D19, col (2), row ChatGPT | Regression with all fixed effects |  | 0.5 |  |  |  |  | 6440 | .023*** | 0.023 | regression_coefficient | percentile | 0.0074 |  |  | *** |  | receiver | p. 92 ✓ “ChatGPT \| .019** \| .023***” |  |

*Why E17_1 is the main estimate:* First column of the table that carries the preferred fixed effects.

### E18 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Percentile of P(Expertise).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table D20, col (2), row ChatGPT | Regression with all fixed effects |  | 0.5 |  |  |  |  | 6440 | .01 | 0.01 | regression_coefficient | percentile | 0.0076 |  |  |  |  | receiver | p. 92 ✓ “ChatGPT \| .0057 \| .01” |  |

*Why E18_1 is the main estimate:* First column of the table that carries the preferred fixed effects.

### E19 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Absolute Error.

*No estimate mapped.*

### E20 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay rating.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 9, col (8), row ChatGPT | Regression with all fixed effects |  | 0.72 |  |  |  |  | 6438 | .061*** | 0.061 | regression_coefficient | rating | 0.014 |  |  | *** |  | receiver | p. 36 ✓ “ChatGPT \| .055*** \| .061***” |  |

*Why E20_1 is the main estimate:* First column of the main-text table that carries the preferred fixed effects.

### E21 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Prediction Error.

*No estimate mapped.*

### E22 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error, for Non-English-speaking vs English-speaking senders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table 10, col (1), row ChatGPT×Non-English | Regression with all fixed effects |  | -1.9 |  |  |  |  | 6438 | -.34*** | -0.34 | regression_coefficient | squared error | 0.096 |  |  | *** |  | receiver | p. 40 ✓ “ChatGPT×Non-English \| -.34*** \| -.038” |  |

*Why E22_1 is the main estimate:* The only specification reported for this interaction.

### E23 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver belief, for Non-English-speaking vs English-speaking senders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table 10, col (2), row ChatGPT×Non-English | Regression with all fixed effects |  | -1.8 |  |  |  |  | 6438 | -.038 | -0.038 | regression_coefficient | variance | 0.027 |  |  |  |  | receiver | p. 40 ✓ “ChatGPT×Non-English \| -.34*** \| -.038” |  |

*Why E23_1 is the main estimate:* The only specification reported for this interaction.

### E24 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating, for Non-English-speaking vs English-speaking senders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table 10, col (3), row ChatGPT×Non-English | Regression with all fixed effects |  | 0.94 |  |  |  |  | 6438 | -.048* | -0.048 | regression_coefficient | rating | 0.028 |  |  | * |  | receiver | p. 40 ✓ “ChatGPT×Non-English \| -.048* \| -.092***” |  |

*Why E24_1 is the main estimate:* The only specification reported for this interaction.

### E25 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating, for Non-English-speaking vs English-speaking senders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table 10, col (4), row ChatGPT×Non-English | Regression with all fixed effects |  | 4.1 |  |  |  |  | 6440 | -.092*** | -0.092 | regression_coefficient | score | 0.012 |  |  | *** |  | receiver | p. 40 ✓ “ChatGPT×Non-English \| -.048* \| -.092***” |  |

*Why E25_1 is the main estimate:* The only specification reported for this interaction.

### E26 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating, for Non-English-speaking vs English-speaking senders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table 10, col (5), row ChatGPT×Non-English | Regression with all fixed effects |  | -0.8 |  |  |  |  | 6438 | .15 | 0.15 | regression_coefficient | variance | 0.13 |  |  |  |  | receiver | p. 40 ✓ “ChatGPT×Non-English -.34” |  |

*Why E26_1 is the main estimate:* The only specification reported for this interaction.

### E27 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating, for Non-English-speaking vs English-speaking senders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table 10, col (6), row ChatGPT×Non-English | Regression with all fixed effects |  | 3.9 |  |  |  |  | 6440 | .14 | 0.14 | regression_coefficient | variance | 0.12 |  |  |  |  | receiver | p. 40 ✓ “ChatGPT×Non-English -.34” |  |

*Why E27_1 is the main estimate:* The only specification reported for this interaction.

### E28 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay, for Non-English-speaking vs English-speaking senders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table 10, col (7), row ChatGPT×Non-English | Regression with all fixed effects |  | 3.3 |  |  |  |  | 6438 | -.048 | -0.048 | regression_coefficient | dollars | 0.04 |  |  |  |  | receiver | p. 40 ✓ “ChatGPT×Non-English -.34*** -.038 -.048” |  |

*Why E28_1 is the main estimate:* The only specification reported for this interaction.

### E29 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Squared error of receiver's belief, for Startup vs Hiring setting.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table D2, col (1), row ChatGPT×Startup | Regression with all fixed effects |  | 0.31 |  |  |  |  | 6438 | .019 | 0.019 | regression_coefficient | squared error | 0.015 |  |  |  |  | receiver | p. 79 ✓ “ChatGPT×Startup \| .019 \| .0058” |  |

*Why E29_1 is the main estimate:* The only specification reported for this interaction.

### E30 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver's belief about sender expertise, for Startup vs Hiring setting.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table D2, col (2), row ChatGPT×Startup | Regression with all fixed effects |  | 0.17 |  |  |  |  | 6438 | .0058 | 0.0058 | regression_coefficient | variance | 0.0037 |  |  |  |  | receiver | p. 79 ✓ “ChatGPT×Startup \| .019 \| .0058” |  |

*Why E30_1 is the main estimate:* The only specification reported for this interaction.

### E31 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality rating, for Startup vs Hiring setting.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table D2, col (3), row ChatGPT×Startup | Regression with all fixed effects |  | 2.9 |  |  |  |  | 6438 | .06 | 0.06 | regression_coefficient | rating | 0.063 |  |  |  |  | receiver | p. 79 ✓ “ChatGPT×Startup \| .06 \| 9.2***” |  |

*Why E31_1 is the main estimate:* The only specification reported for this interaction.

### E32 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality NLP rating, for Startup vs Hiring setting.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table D2, col (4), row ChatGPT×Startup | Regression with all fixed effects |  | 62.0 |  |  |  |  | 6440 | 9.2*** | 9.2 | regression_coefficient | score | 0.59 |  |  | *** |  | receiver | p. 79 ✓ “ChatGPT×Startup \| .06 \| 9.2***” |  |

*Why E32_1 is the main estimate:* The only specification reported for this interaction.

### E33 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver rating, for Startup vs Hiring setting.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table D2, col (5), row ChatGPT×Startup | Regression with all fixed effects |  | 1.5 |  |  |  |  | 6438 | -.019 | -0.019 | regression_coefficient | variance | 0.085 |  |  |  |  | receiver | p. 79 ✓ “ChatGPT×Startup \| -.019 \| -42” |  |

*Why E33_1 is the main estimate:* The only specification reported for this interaction.

### E34 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of NLP rating, for Startup vs Hiring setting.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table D2, col (6), row ChatGPT×Startup | Regression with all fixed effects |  | 218.0 |  |  |  |  | 6440 | -42 | -42.0 | regression_coefficient | variance | 31.0 |  |  |  |  | receiver | p. 79 ✓ “ChatGPT×Startup \| -.019 \| -42” |  |

*Why E34_1 is the main estimate:* The only specification reported for this interaction.

### E35 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Receiver's belief about sender expertise, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table D21, col Difference, row Receiver’s Belief Sender is an Expert (p) | Difference in means |  | 0.43 |  |  | 0.45 |  | 1636 | .02 | 0.02 | mean_difference | probability |  |  |  |  |  |  | p. 93 ✓ “Receiver’s Belief Sender is an Expert (p) \| 0.45 \| 0.43 \| .02” |  |

*Why E35_1 is the main estimate:* Difference in descriptive table for this sample.

### E36 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver's belief about sender expertise, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_est1 | robustness | Table D21, col Difference, row Variance of Receiver Belief,p·(1−p) | Difference in means |  | 0.17 |  |  | 0.18 |  | 1636 | .011*** | 0.011 | mean_difference | variance |  |  |  | <0.001 |  |  | p. 39 ✓ “Variance of Receiver Belief,p·(1−p) 0.18 0.17 .011***” |  |
| E36_est2 | robustness | Table D22, col (1), row ChatGPT | Regression with sender and domain fixed effects |  | 0.17 |  |  |  |  | 1636 | .011*** | 0.011 | regression_coefficient | variance | 0.0037 |  |  | <0.001 |  | receiver | p. 40 ✓ “ChatGPT .011*** .011** .073*** .076** -.016 .0029 .053 .15” |  |
| E36_est3 | main | Table D22, col (2), row ChatGPT | Regression with all fixed effects |  | 0.17 |  |  |  |  | 1636 | .011** | 0.011 | regression_coefficient | variance | 0.0049 |  |  | <0.01 |  | receiver | p. 40 ✓ “ChatGPT .011*** .011** .073*** .076** -.016 .0029 .053 .15” |  |

*Why E36_est3 is the main estimate:* first column with preferred controls for this estimand

### E37 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Squared error of receiver's belief, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_est1 | robustness | Table D21, col Difference, row Squared Error: [True Expertise - Receiver Belief]2 | Difference in means |  | 0.32 |  |  | 0.3 |  | 1636 | -.016 | -0.016 | mean_difference | squared error |  |  |  |  |  |  | p. 39 ✓ “Squared Error: [True Expertise - Receiver Belief]2 0.30 0.32 -.016” |  |
| E37_est2 | robustness | Table D22, col (5), row ChatGPT | Regression with sender and domain fixed effects |  | 0.31 |  |  |  |  | 1636 | -.016 | -0.016 | regression_coefficient | squared error | 0.014 |  |  |  |  | receiver | p. 40 ✓ “ChatGPT .011*** .011** .073*** .076** -.016 .0029 .053 .15” |  |
| E37_est3 | main | Table D22, col (6), row ChatGPT | Regression with all fixed effects |  | 0.31 |  |  |  |  | 1636 | .0029 | 0.0029 | regression_coefficient | squared error | 0.019 |  |  |  |  | receiver | p. 40 ✓ “ChatGPT .011*** .011** .073*** .076** -.016 .0029 .053 .15” |  |

*Why E37_est3 is the main estimate:* first column with preferred controls for this estimand

### E38 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality rating, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_est1 | robustness | Table D21, col Difference, row Level of Signal (Rating 1-5 by Receiver) | Difference in means |  | 2.73 |  |  | 2.84 |  | 1636 | .11* | 0.11 | mean_difference | points |  |  |  | <0.05 |  |  | p. 39 ✓ “Level of Signal (Rating 1-5 by Receiver) 2.84 2.73 .11*” |  |
| E38_est2 | robustness | Table D23, col (1), row ChatGPT | Regression with sender and domain fixed effects |  | 2.8 |  |  |  |  | 1636 | .11 | 0.11 | regression_coefficient | points | 0.072 |  |  |  |  | receiver | p. 40 ✓ “ChatGPT .11 -.041 .064** .0075 17*** 17*** .31*** .31***” |  |
| E38_est3 | main | Table D23, col (2), row ChatGPT | Regression with all fixed effects |  | 2.8 |  |  |  |  | 1636 | -.041 | -0.041 | regression_coefficient | points | 0.09 |  |  |  |  | receiver | p. 40 ✓ “ChatGPT .11 -.041 .064** .0075 17*** 17*** .31*** .31***” |  |

*Why E38_est3 is the main estimate:* first column with preferred controls for this estimand

### E39 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality NLP rating, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_est1 | robustness | Table D21, col Difference, row Level of Signal (NLP) | Difference in means |  | 52.68 |  |  | 69.27 |  | 1636 | 17*** | 17.0 | mean_difference | score |  |  |  | <0.001 |  |  | p. 39 ✓ “Level of Signal (NLP) 69.27 52.68 17***” |  |
| E39_est2 | robustness | Table D23, col (5), row ChatGPT | Regression with sender and domain fixed effects |  | 62.0 |  |  |  |  | 1638 | 17*** | 17.0 | regression_coefficient | score | 0.75 |  |  | <0.001 |  | receiver | p. 40 ✓ “ChatGPT .11 -.041 .064** .0075 17*** 17*** .31*** .31***” |  |
| E39_est3 | main | Table D23, col (6), row ChatGPT | Regression with all fixed effects |  | 62.0 |  |  |  |  | 1638 | 17*** | 17.0 | regression_coefficient | score | 0.8 |  |  | <0.001 |  | receiver | p. 40 ✓ “ChatGPT .11 -.041 .064** .0075 17*** 17*** .31*** .31***” |  |

*Why E39_est3 is the main estimate:* first column with preferred controls for this estimand

### E40 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver rating, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_est1 | robustness | Table D21, col Difference, row Variance of Rating | Difference in means |  | 1.57 |  |  | 1.35 |  | 1636 | -.22*** | -0.22 | mean_difference | variance |  |  |  | <0.001 |  |  | p. 39 ✓ “Variance of Rating 1.35 1.57 -.22***” |  |
| E40_est2 | robustness | Table D24, col (1), row ChatGPT | Regression with sender and domain fixed effects |  | 1.4 |  |  |  |  | 1634 | -.22** | -0.22 | regression_coefficient | variance | 0.09 |  |  | <0.01 |  | receiver | p. 41 ✓ “ChatGPT -.22** -.3** -.58*** -.71*** -161*** -121*** -.99*** -.9***” |  |
| E40_est3 | main | Table D24, col (2), row ChatGPT | Regression with all fixed effects |  | 1.4 |  |  |  |  | 1634 | -.3** | -0.3 | regression_coefficient | variance | 0.12 |  |  | <0.01 |  | receiver | p. 41 ✓ “ChatGPT -.22** -.3** -.58*** -.71*** -161*** -121*** -.99*** -.9***” |  |

*Why E40_est3 is the main estimate:* first column with preferred controls for this estimand

### E41 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of NLP rating, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_est1 | robustness | Table D21, col Difference, row Variance of NLP Rating | Difference in means |  | 287.81 |  |  | 125.61 |  | 1636 | -162*** | -162.0 | mean_difference | variance |  |  |  | <0.001 |  |  | p. 39 ✓ “Variance of NLP Rating 125.61 287.81 -162***” |  |
| E41_est2 | robustness | Table D24, col (5), row ChatGPT | Regression with sender and domain fixed effects |  | 198.0 |  |  |  |  | 1636 | -161*** | -161.0 | regression_coefficient | variance | 31.0 |  |  | <0.001 |  | receiver | p. 41 ✓ “ChatGPT -.22** -.3** -.58*** -.71*** -161*** -121*** -.99*** -.9***” |  |
| E41_est3 | main | Table D24, col (6), row ChatGPT | Regression with all fixed effects |  | 198.0 |  |  |  |  | 1636 | -121*** | -121.0 | regression_coefficient | variance | 36.0 |  |  | <0.001 |  | receiver | p. 41 ✓ “ChatGPT -.22** -.3** -.58*** -.71*** -161*** -121*** -.99*** -.9***” |  |

*Why E41_est3 is the main estimate:* first column with preferred controls for this estimand

### E42 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_2 | main | Table D25, col (2), row ChatGPT | Regression with all fixed effects |  | 36.15 |  |  |  |  | 1636 | .58 | 0.58 | regression_coefficient | dollars | 2.4 |  |  |  |  | receiver | p. 95 ✓ “ChatGPT \| 1.9 \| .58” |  |

*Why E42_2 is the main estimate:* First column of the regression table that carries the preferred fixed effects for this sample.

### E43 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal rating, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_est1 | robustness | Table D21, col Difference, row Receiver WTP (1-5 Rating) | Difference in means |  | 2.31 |  |  | 2.4 |  | 1636 | .094 | 0.094 | mean_difference | points |  |  |  |  |  |  | p. 39 ✓ “Receiver WTP (1-5 Rating) 2.40 2.31 .094” |  |
| E43_est2 | robustness | Table D25, col (5), row ChatGPT | Regression with sender and domain fixed effects |  | 2.4 |  |  |  |  | 1636 | .094 | 0.094 | regression_coefficient | points | 0.093 |  |  |  |  | receiver | p. 41 ✓ “ChatGPT 1.9 .58 .089 .059 .094 .029 .058 .036” |  |
| E43_est3 | main | Table D25, col (6), row ChatGPT | Regression with all fixed effects |  | 2.4 |  |  |  |  | 1636 | .029 | 0.029 | regression_coefficient | points | 0.12 |  |  |  |  | receiver | p. 41 ✓ “ChatGPT 1.9 .58 .089 .059 .094 .029 .058 .036” |  |

*Why E43_est3 is the main estimate:* first column with preferred controls for this estimand

### E44 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver belief, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_est1 | robustness | Table D21, col Difference, row Log(Variance of Receiver Belief) | Difference in means |  | -1.89 |  |  | -1.81 |  | 1636 | .073*** | 0.073 | mean_difference | log points |  |  |  | <0.001 |  |  | p. 39 ✓ “Log(Variance of Receiver Belief) -1.81 -1.89 .073***” |  |
| E44_est2 | robustness | Table D22, col (3), row ChatGPT | Regression with sender and domain fixed effects |  | -1.8 |  |  |  |  | 1636 | .073*** | 0.073 | regression_coefficient | log points | 0.025 |  |  | <0.001 |  | receiver | p. 40 ✓ “ChatGPT .011*** .011** .073*** .076** -.016 .0029 .053 .15” |  |
| E44_est3 | main | Table D22, col (4), row ChatGPT | Regression with all fixed effects |  | -1.8 |  |  |  |  | 1636 | .076** | 0.076 | regression_coefficient | log points | 0.032 |  |  | <0.01 |  | receiver | p. 40 ✓ “ChatGPT .011*** .011** .073*** .076** -.016 .0029 .053 .15” |  |

*Why E44_est3 is the main estimate:* first column with preferred controls for this estimand

### E45 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_est1 | robustness | Table D21, col Difference, row Log(Squared Error) | Difference in means |  | -1.96 |  |  | -1.91 |  | 1636 | .053 | 0.053 | mean_difference | log points |  |  |  |  |  |  | p. 39 ✓ “Log(Squared Error) -1.91 -1.96 .053” |  |
| E45_est2 | robustness | Table D22, col (7), row ChatGPT | Regression with sender and domain fixed effects |  | -1.9 |  |  |  |  | 1636 | .053 | 0.053 | regression_coefficient | log points | 0.08 |  |  |  |  | receiver | p. 40 ✓ “ChatGPT .011*** .011** .073*** .076** -.016 .0029 .053 .15” |  |
| E45_est3 | main | Table D22, col (8), row ChatGPT | Regression with all fixed effects |  | -1.9 |  |  |  |  | 1636 | .15 | 0.15 | regression_coefficient | log points | 0.11 |  |  |  |  | receiver | p. 40 ✓ “ChatGPT .011*** .011** .073*** .076** -.016 .0029 .053 .15” |  |

*Why E45_est3 is the main estimate:* first column with preferred controls for this estimand

### E46 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_est1 | robustness | Table D21, col Difference, row Log(Level of Signal, Rating) | Difference in means |  | 0.88 |  |  | 0.94 |  | 1636 | .064** | 0.064 | mean_difference | log points |  |  |  | <0.01 |  |  | p. 39 ✓ “Log(Level of Signal, Rating) 0.94 0.88 .064**” |  |
| E46_est2 | robustness | Table D23, col (3), row ChatGPT | Regression with sender and domain fixed effects |  | 0.91 |  |  |  |  | 1636 | .064** | 0.064 | regression_coefficient | log points | 0.03 |  |  | <0.01 |  | receiver | p. 40 ✓ “ChatGPT .11 -.041 .064** .0075 17*** 17*** .31*** .31***” |  |
| E46_est3 | main | Table D23, col (4), row ChatGPT | Regression with all fixed effects |  | 0.91 |  |  |  |  | 1636 | .0075 | 0.0075 | regression_coefficient | log points | 0.038 |  |  |  |  | receiver | p. 40 ✓ “ChatGPT .11 -.041 .064** .0075 17*** 17*** .31*** .31***” |  |

*Why E46_est3 is the main estimate:* first column with preferred controls for this estimand

### E47 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_est1 | robustness | Table D21, col Difference, row Log(NLP Rating) | Difference in means |  | 3.91 |  |  | 4.22 |  | 1636 | .31*** | 0.31 | mean_difference | log points |  |  |  | <0.001 |  |  | p. 39 ✓ “Log(NLP Rating) 4.22 3.91 .31***” |  |
| E47_est2 | robustness | Table D23, col (7), row ChatGPT | Regression with sender and domain fixed effects |  | 4.1 |  |  |  |  | 1638 | .31*** | 0.31 | regression_coefficient | log points | 0.015 |  |  | <0.001 |  | receiver | p. 40 ✓ “ChatGPT .11 -.041 .064** .0075 17*** 17*** .31*** .31***” |  |
| E47_est3 | main | Table D23, col (8), row ChatGPT | Regression with all fixed effects |  | 4.1 |  |  |  |  | 1638 | .31*** | 0.31 | regression_coefficient | log points | 0.015 |  |  | <0.001 |  | receiver | p. 40 ✓ “ChatGPT .11 -.041 .064** .0075 17*** 17*** .31*** .31***” |  |

*Why E47_est3 is the main estimate:* first column with preferred controls for this estimand

### E48 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_est1 | robustness | Table D21, col Difference, row Log(Variance of Rating) | Difference in means |  | -0.57 |  |  | -1.15 |  | 1636 | -.58*** | -0.58 | mean_difference | log points |  |  |  | <0.001 |  |  | p. 39 ✓ “Log(Variance of Rating) -1.15 -0.57 -.58***” |  |
| E48_est2 | robustness | Table D24, col (3), row ChatGPT | Regression with sender and domain fixed effects |  | -0.89 |  |  |  |  | 1634 | -.58*** | -0.58 | regression_coefficient | log points | 0.11 |  |  | <0.001 |  | receiver | p. 41 ✓ “ChatGPT -.22** -.3** -.58*** -.71*** -161*** -121*** -.99*** -.9***” |  |
| E48_est3 | main | Table D24, col (4), row ChatGPT | Regression with all fixed effects |  | -0.89 |  |  |  |  | 1634 | -.71*** | -0.71 | regression_coefficient | log points | 0.16 |  |  | <0.001 |  | receiver | p. 41 ✓ “ChatGPT -.22** -.3** -.58*** -.71*** -161*** -121*** -.99*** -.9***” |  |

*Why E48_est3 is the main estimate:* first column with preferred controls for this estimand

### E49 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_est1 | robustness | Table D21, col Difference, row Log(Variance of NLP Rating) | Difference in means |  | 4.51 |  |  | 3.51 |  | 1636 | -1*** | -1.0 | mean_difference | log points |  |  |  | <0.001 |  |  | p. 39 ✓ “Log(Variance of NLP Rating) 3.51 4.51 -1***” |  |
| E49_est2 | robustness | Table D24, col (7), row ChatGPT | Regression with sender and domain fixed effects |  | 4.0 |  |  |  |  | 1636 | -.99*** | -0.99 | regression_coefficient | log points | 0.098 |  |  | <0.001 |  | receiver | p. 41 ✓ “ChatGPT -.22** -.3** -.58*** -.71*** -161*** -121*** -.99*** -.9***” |  |
| E49_est3 | main | Table D24, col (8), row ChatGPT | Regression with all fixed effects |  | 4.0 |  |  |  |  | 1636 | -.9*** | -0.9 | regression_coefficient | log points | 0.14 |  |  | <0.001 |  | receiver | p. 41 ✓ “ChatGPT -.22** -.3** -.58*** -.71*** -161*** -121*** -.99*** -.9***” |  |

*Why E49_est3 is the main estimate:* first column with preferred controls for this estimand

### E50 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_est1 | robustness | Table D21, col Difference, row Log(Receiver WTP) | Difference in means |  | 3.26 |  |  | 3.35 |  | 1636 | .089** | 0.089 | mean_difference | log points |  |  |  | <0.01 |  |  | p. 39 ✓ “Log(Receiver WTP) 3.35 3.26 .089**” |  |
| E50_est2 | robustness | Table D25, col (3), row ChatGPT | Regression with sender and domain fixed effects |  | 3.3 |  |  |  |  | 1636 | .089 | 0.089 | regression_coefficient | log points | 0.055 |  |  |  |  | receiver | p. 41 ✓ “ChatGPT 1.9 .58 .089 .059 .094 .029 .058 .036” |  |
| E50_est3 | main | Table D25, col (4), row ChatGPT | Regression with all fixed effects |  | 3.3 |  |  |  |  | 1636 | .059 | 0.059 | regression_coefficient | log points | 0.069 |  |  |  |  | receiver | p. 41 ✓ “ChatGPT 1.9 .58 .089 .059 .094 .029 .058 .036” |  |

*Why E50_est3 is the main estimate:* first column with preferred controls for this estimand

### E51 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay rating, for Between-receiver variation sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_est1 | robustness | Table D25, col (7), row ChatGPT | Regression with sender and domain fixed effects |  | 0.69 |  |  |  |  | 1636 | .058 | 0.058 | regression_coefficient | log points | 0.039 |  |  |  |  | receiver | p. 41 ✓ “ChatGPT 1.9 .58 .089 .059 .094 .029 .058 .036” |  |
| E51_est2 | main | Table D25, col (8), row ChatGPT | Regression with all fixed effects |  | 0.69 |  |  |  |  | 1636 | .036 | 0.036 | regression_coefficient | log points | 0.05 |  |  |  |  | receiver | p. 41 ✓ “ChatGPT 1.9 .58 .089 .059 .094 .029 .058 .036” |  |

*Why E51_est2 is the main estimate:* first column with preferred controls for this estimand

### E52 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error, for Non-English-speaking vs English-speaking senders (between-receiver variation sample).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Table D26, col (1), row ChatGPT×Non-English | Regression with all fixed effects |  | -1.9 |  |  |  |  | 1636 | -.4 | -0.4 | regression_coefficient | squared error | 0.25 |  |  |  |  | receiver | p. 96 ✓ “ChatGPT×Non-English \| -.4 \| -.06” |  |

*Why E52_1 is the main estimate:* The only specification reported for this interaction.

### E53 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver belief, for Non-English-speaking vs English-speaking senders (between-receiver variation sample).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_est1 | main | Table D26, col (2), row ChatGPT×Non-English | Regression with all fixed effects and interaction |  | -1.8 |  |  |  |  | 1636 | -.06 | -0.06 | regression_coefficient | log points | 0.068 |  |  |  |  | receiver | p. 42 ✓ “ChatGPT×Non-English -.4 -.06 .059 -.12*** -.22 -.68**” |  |

*Why E53_est1 is the main estimate:* single main estimate

### E54 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_est1 | main | Table D26, col (3), row ChatGPT×Non-English | Regression with all fixed effects and interaction |  | 0.91 |  |  |  |  | 1636 | .059 | 0.059 | regression_coefficient | log points | 0.079 |  |  |  |  | receiver | p. 42 ✓ “ChatGPT×Non-English -.4 -.06 .059 -.12*** -.22 -.68**” |  |

*Why E54_est1 is the main estimate:* single main estimate

### E55 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_est1 | main | Table D26, col (4), row ChatGPT×Non-English | Regression with all fixed effects and interaction |  | 4.1 |  |  |  |  | 1638 | -.12*** | -0.12 | regression_coefficient | log points | 0.034 |  |  | <0.001 |  | receiver | p. 42 ✓ “ChatGPT×Non-English -.4 -.06 .059 -.12*** -.22 -.68**” |  |

*Why E55_est1 is the main estimate:* single main estimate

### E56 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_est1 | main | Table D26, col (5), row ChatGPT×Non-English | Regression with all fixed effects and interaction |  | -0.89 |  |  |  |  | 1636 | -.22 | -0.22 | regression_coefficient | log points | 0.34 |  |  |  |  | receiver | p. 42 ✓ “ChatGPT×Non-English -.4 -.06 .059 -.12*** -.22 -.68**” |  |

*Why E56_est1 is the main estimate:* single main estimate

### E57 — In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_est1 | main | Table D26, col (6), row ChatGPT×Non-English | Regression with all fixed effects and interaction |  | 4.0 |  |  |  |  | 1638 | -.68** | -0.68 | regression_coefficient | log points | 0.28 |  |  | <0.01 |  | receiver | p. 42 ✓ “ChatGPT×Non-English -.4 -.06 .059 -.12*** -.22 -.68**” |  |

*Why E57_est1 is the main estimate:* single main estimate

### E58 — In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: General Business Experience.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_1 | main | Table D12, col (1), row ChatGPT | Regression with all fixed effects |  | 0.454 |  |  |  |  | 2372 | -0.007 | -0.007 | regression_coefficient | binary indicator | 0.022 |  |  |  |  | evaluator | p. 85 ✓ “ChatGPT \| -0.007 \| -0.035+” |  |

*Why E58_1 is the main estimate:* The only specification reported for this outcome.

### E59 — In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Strategic Consulting Client Management.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_est1 | main | Table D12, col Strategic Consulting Client Management, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 2372 | -.035+ | -0.035 | regression_coefficient | proportion | 0.018 |  |  | <0.1 |  | evaluator | p. 31 ✓ “ChatGPT -0.007 -0.035 + 0.009 -0.045 ∗ -0.088∗∗∗” |  |

*Why E59_est1 is the main estimate:* single main estimate

### E60 — In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Project Role Research.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_est1 | main | Table D12, col Project Role Research, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 2372 | 0.009 | 0.009 | regression_coefficient | proportion | 0.013 |  |  |  |  | evaluator | p. 31 ✓ “ChatGPT -0.007 -0.035 + 0.009 -0.045 ∗ -0.088∗∗∗” |  |

*Why E60_est1 is the main estimate:* single main estimate

### E61 — In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Data Science.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_est1 | main | Table D12, col Data Science, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 2372 | -.045* | -0.045 | regression_coefficient | proportion | 0.018 |  |  | <0.05 |  | evaluator | p. 31 ✓ “ChatGPT -0.007 -0.035 + 0.009 -0.045 ∗ -0.088∗∗∗” |  |

*Why E61_est1 is the main estimate:* single main estimate

### E62 — In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Business Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_est1 | main | Table D12, col Business Analysis, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 2372 | -.088*** | -0.088 | regression_coefficient | proportion | 0.022 |  |  | <0.001 |  | evaluator | p. 31 ✓ “ChatGPT -0.007 -0.035 + 0.009 -0.045 ∗ -0.088∗∗∗” |  |

*Why E62_est1 is the main estimate:* single main estimate

### E63 — In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Data Science Analytical.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_1 | main | Table D13, col (1), row ChatGPT | Regression with all fixed effects |  | 0.469 |  |  |  |  | 1563 | 0.015 | 0.015 | regression_coefficient | binary indicator | 0.026 |  |  |  |  | evaluator | p. 86 ✓ “ChatGPT \| 0.015 \| -0.005” |  |

*Why E63_1 is the main estimate:* The only specification reported for this outcome.

### E64 — In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Client-Oriented Roles.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_est1 | main | Table D13, col Client-Oriented Roles, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 1563 | -0.005 | -0.005 | regression_coefficient | proportion | 0.029 |  |  |  |  | evaluator | p. 32 ✓ “ChatGPT 0.015 -0.005 -0.002 0.004 0.012” |  |

*Why E64_est1 is the main estimate:* single main estimate

### E65 — In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Technical Management.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_est1 | main | Table D13, col Technical Management, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 1563 | -0.002 | -0.002 | regression_coefficient | proportion | 0.021 |  |  |  |  | evaluator | p. 32 ✓ “ChatGPT 0.015 -0.005 -0.002 0.004 0.012” |  |

*Why E65_est1 is the main estimate:* single main estimate

### E66 — In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Science Teamwork.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_est1 | main | Table D13, col Science Teamwork, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 1563 | 0.004 | 0.004 | regression_coefficient | proportion | 0.019 |  |  |  |  | evaluator | p. 32 ✓ “ChatGPT 0.015 -0.005 -0.002 0.004 0.012” |  |

*Why E66_est1 is the main estimate:* single main estimate

### E67 — In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Strategic Projects.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_est1 | main | Table D13, col Strategic Projects, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 1563 | 0.012 | 0.012 | regression_coefficient | proportion | 0.016 |  |  |  |  | evaluator | p. 32 ✓ “ChatGPT 0.015 -0.005 -0.002 0.004 0.012” |  |

*Why E67_est1 is the main estimate:* single main estimate

### E68 — In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Retail Training.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_1 | main | Table D14, col (1), row ChatGPT | Regression with all fixed effects |  | 0.325 |  |  |  |  | 1637 | -0.009 | -0.009 | regression_coefficient | binary indicator | 0.024 |  |  |  |  | evaluator | p. 86 ✓ “ChatGPT \| -0.009 \| 0.062*” |  |

*Why E68_1 is the main estimate:* The only specification reported for this outcome.

### E69 — In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Retail Customer Exp..

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_est1 | main | Table D14, col Retail Customer Exp., row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 1637 | 0.062* | 0.062 | regression_coefficient | proportion | 0.026 |  |  | <0.05 |  | evaluator | p. 32 ✓ “ChatGPT -0.009 0.062 ∗ 0.016 -0.026 -0.020” |  |

*Why E69_est1 is the main estimate:* single main estimate

### E70 — In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Fashion Product-Focused.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_est1 | main | Table D14, col Fashion Product-Focused, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 1637 | 0.016 | 0.016 | regression_coefficient | proportion | 0.024 |  |  |  |  | evaluator | p. 32 ✓ “ChatGPT -0.009 0.062 ∗ 0.016 -0.026 -0.020” |  |

*Why E70_est1 is the main estimate:* single main estimate

### E71 — In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Education Workforce.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_est1 | main | Table D14, col Education Workforce, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 1637 | -0.026 | -0.026 | regression_coefficient | proportion | 0.02 |  |  |  |  | evaluator | p. 32 ✓ “ChatGPT -0.009 0.062 ∗ 0.016 -0.026 -0.020” |  |

*Why E71_est1 is the main estimate:* single main estimate

### E72 — In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Retail Challenges.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_est1 | main | Table D14, col Retail Challenges, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 1637 | -0.020 | -0.02 | regression_coefficient | proportion | 0.023 |  |  |  |  | evaluator | p. 32 ✓ “ChatGPT -0.009 0.062 ∗ 0.016 -0.026 -0.020” |  |

*Why E72_est1 is the main estimate:* single main estimate

### E73 — In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Small Business.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_1 | main | Table D15, col (1), row ChatGPT | Regression with all fixed effects |  | 0.226 |  |  |  |  | 2363 | 0.025 | 0.025 | regression_coefficient | binary indicator | 0.019 |  |  |  |  | evaluator | p. 87 ✓ “ChatGPT \| 0.025 \| 0.033” |  |

*Why E73_1 is the main estimate:* The only specification reported for this outcome.

### E74 — In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Customer Experience.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E74_est1 | main | Table D15, col Customer Experience, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 2363 | 0.033 | 0.033 | regression_coefficient | proportion | 0.021 |  |  |  |  | evaluator | p. 33 ✓ “ChatGPT 0.025 0.033 0.000 -0.115 ∗∗∗ -0.059 ∗∗” |  |

*Why E74_est1 is the main estimate:* single main estimate

### E75 — In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Business Challenges.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_est1 | main | Table D15, col Business Challenges, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 2363 | 0.000 | 0.0 | regression_coefficient | proportion | 0.021 |  |  |  |  | evaluator | p. 33 ✓ “ChatGPT 0.025 0.033 0.000 -0.115 ∗∗∗ -0.059 ∗∗” |  |

*Why E75_est1 is the main estimate:* single main estimate

### E76 — In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Education Skill.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E76_est1 | main | Table D15, col Education Skill, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 2363 | -0.115*** | -0.115 | regression_coefficient | proportion | 0.021 |  |  | <0.001 |  | evaluator | p. 33 ✓ “ChatGPT 0.025 0.033 0.000 -0.115 ∗∗∗ -0.059 ∗∗” |  |

*Why E76_est1 is the main estimate:* single main estimate

### E77 — In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Specialized Training.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E77_est1 | main | Table D15, col Specialized Training, row ChatGPT | Regression with all fixed effects |  |  |  |  |  |  | 2363 | -0.059** | -0.059 | regression_coefficient | proportion | 0.018 |  |  | <0.01 |  | evaluator | p. 33 ✓ “ChatGPT 0.025 0.033 0.000 -0.115 ∗∗∗ -0.059 ∗∗” |  |

*Why E77_est1 is the main estimate:* single main estimate

### Estimands without a number

- E19: Table D3 is a contingency table that only reports counts and a chi-squared statistic, not an effect size for the difference.
- E21: Table D4 is a contingency table that only reports counts and a chi-squared statistic, not an effect size for the difference.

*Pass c was asked in 2 request(s) of 77, 36 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "quasi_experiment" (p. 18 ✓) |
| identification_strategy | "regression_adjustment" (p. 23 ✓) |
| experimental_design | "within_person" (p. 17 ✓) |
| unit_of_analysis | "individual" [proposed: sender-receiver evaluation] (p. 23 ✓) |
| data_source | ["experimental_data"] (p. 17 ✓) |
| period_start_year | 2023 (p. 17 ✓) |
| period_start_month | null |
| period_end_year | 2023 (p. 17 ✓) |
| period_end_month | null |
| sample_size | 1144 (p. 23 ✓) |
| preregistered | "yes" (p. 17 ✓) |
| preregistration_id | null (p. 17 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 23 ✓) |
| focus_topic | "other" [proposed: screening accuracy] (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 4 ✓) |
| focus_dimension | ["supply", "demand"] (p. 2 ✗) |
| study_notes | "Sample size is 1144 participants in total (343 senders and 801 receivers). The 3170 and 3270 'n' mentioned in the prompts refer to sender-receiver evaluations (observations)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Data science recruitment context" |
| task_label | "writing_editing" (p. 19 ✓) |
| soc_major_group | "15" (p. 18 ✓) |
| task_structure | "open_ended" (p. 21 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Senders wrote cover letters for a data science role; evaluated by receivers with hiring experience in data science." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pitches written without ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 18 ✓) |
| sample_population | "job candidates (senders) ... employers (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3170 (p. 30 ✓) |
| arm_description | "developed a pitch without using ChatGPT" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Pitches written with ChatGPT" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "job candidates (senders) ... employers (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3270 (p. 30 ✓) |
| arm_description | "received instructions that they could use ChatGPT to rewrite or improve the pitch" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Management consulting recruitment context" |
| task_label | "writing_editing" (p. 19 ✓) |
| soc_major_group | "13" (p. 18 ✓) |
| task_structure | "open_ended" (p. 21 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Senders wrote cover letters for a management consulting role; evaluated by receivers with hiring experience in consulting." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pitches written without ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 18 ✓) |
| sample_population | "job candidates (senders) ... employers (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3170 (p. 30 ✓) |
| arm_description | "developed a pitch without using ChatGPT" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Pitches written with ChatGPT" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "job candidates (senders) ... employers (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3270 (p. 30 ✓) |
| arm_description | "received instructions that they could use ChatGPT to rewrite or improve the pitch" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Retail startup context" |
| task_label | "writing_editing" (p. 19 ✓) |
| soc_major_group | "11" (p. 19 ✓) |
| task_structure | "open_ended" (p. 21 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Senders wrote startup pitches for a retail business; evaluated by receivers with investing experience in retail." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pitches written without ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 18 ✓) |
| sample_population | "entrepreneurs (senders) ... investors (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3170 (p. 30 ✓) |
| arm_description | "developed a pitch without using ChatGPT" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Pitches written with ChatGPT" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "entrepreneurs (senders) ... investors (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3270 (p. 30 ✓) |
| arm_description | "received instructions that they could use ChatGPT to rewrite or improve the pitch" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Education startup context" |
| task_label | "writing_editing" (p. 19 ✓) |
| soc_major_group | "11" (p. 19 ✓) |
| task_structure | "open_ended" (p. 21 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Senders wrote startup pitches for an education business; evaluated by receivers with investing experience in education." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pitches written without ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 18 ✓) |
| sample_population | "entrepreneurs (senders) ... investors (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3170 (p. 30 ✓) |
| arm_description | "developed a pitch without using ChatGPT" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Pitches written with ChatGPT" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "entrepreneurs (senders) ... investors (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3270 (p. 30 ✓) |
| arm_description | "received instructions that they could use ChatGPT to rewrite or improve the pitch" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Hiring context pooled" |
| task_label | null (p. 23 ✓) |
| soc_major_group | null (p. 23 ✓) |
| task_structure | null (p. 23 ✓) |
| task_embodiment | null (p. 23 ✓) |
| task_notes | "Pooled over T1 and T2." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pitches written without ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 18 ✓) |
| sample_population | "job candidates (senders) ... employers (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3170 (p. 30 ✓) |
| arm_description | "developed a pitch without using ChatGPT" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Pitches written with ChatGPT" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "job candidates (senders) ... employers (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3270 (p. 30 ✓) |
| arm_description | "received instructions that they could use ChatGPT to rewrite or improve the pitch" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Entrepreneurship context pooled" |
| task_label | null (p. 23 ✓) |
| soc_major_group | null (p. 23 ✓) |
| task_structure | null (p. 23 ✓) |
| task_embodiment | null (p. 23 ✓) |
| task_notes | "Pooled over T3 and T4." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pitches written without ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 18 ✓) |
| sample_population | "entrepreneurs (senders) ... investors (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3170 (p. 30 ✓) |
| arm_description | "developed a pitch without using ChatGPT" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Pitches written with ChatGPT" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "entrepreneurs (senders) ... investors (receivers)" (p. 17 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3270 (p. 30 ✓) |
| arm_description | "received instructions that they could use ChatGPT to rewrite or improve the pitch" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "All contexts pooled" |
| task_label | null (p. 23 ✓) |
| soc_major_group | null (p. 23 ✓) |
| task_structure | null (p. 23 ✓) |
| task_embodiment | null (p. 23 ✓) |
| task_notes | "Pooled over T1, T2, T3, and T4." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pitches written without ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 18 ✓) |
| sample_population | "job candidates and entrepreneurs ... employers and investors" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3170 (p. 30 ✓) |
| arm_description | "developed a pitch without using ChatGPT" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Pitches written with ChatGPT" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "job candidates and entrepreneurs ... employers and investors" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 17 ✓) |
| sample_expertise | "mixed" (p. 19 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["Australia", "Canada", "South Africa", "U.K.", "U.S.", "France", "Mexico", "Poland", "South Korea"] (p. 23 ✓) |
| n_arm | 3270 (p. 30 ✓) |
| arm_description | "received instructions that they could use ChatGPT to rewrite or improve the pitch" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 22 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| ai_use_required | "optional" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 19 ✓) |

## The assembled record and its checks

7 task(s), 14 arm(s), 197 result row(s) (75 reference-arm rows, 121 marked main). Quotes found: 543/544.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Mention of LDA Topic: Data Science Analytical | full sample |  | reference | ✓ |  | 0.469 |  |  |  |  | Table D13, col (1), row ChatGPT |
| T1 | T1 | C | Mention of LDA Topic: Data Science Analytical | full sample |  | main | ✓ |  |  |  | 0.015 | 0.026 |  | Table D13, col (1), row ChatGPT |
| T1 | C |  | Mention of LDA Topic: Client-Oriented Roles | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D13, col Client-Oriented Roles, row ChatGPT |
| T1 | T1 | C | Mention of LDA Topic: Client-Oriented Roles | full sample |  | main | ✓ |  |  |  | -0.005 | 0.029 |  | Table D13, col Client-Oriented Roles, row ChatGPT |
| T1 | C |  | Mention of LDA Topic: Technical Management | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D13, col Technical Management, row ChatGPT |
| T1 | T1 | C | Mention of LDA Topic: Technical Management | full sample |  | main | ✓ |  |  |  | -0.002 | 0.021 |  | Table D13, col Technical Management, row ChatGPT |
| T1 | C |  | Mention of LDA Topic: Science Teamwork | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D13, col Science Teamwork, row ChatGPT |
| T1 | T1 | C | Mention of LDA Topic: Science Teamwork | full sample |  | main | ✓ |  |  |  | 0.004 | 0.019 |  | Table D13, col Science Teamwork, row ChatGPT |
| T1 | C |  | Mention of LDA Topic: Strategic Projects | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D13, col Strategic Projects, row ChatGPT |
| T1 | T1 | C | Mention of LDA Topic: Strategic Projects | full sample |  | main | ✓ |  |  |  | 0.012 | 0.016 |  | Table D13, col Strategic Projects, row ChatGPT |
| T2 | C |  | Mention of LDA Topic: General Business Experience | full sample |  | reference | ✓ |  | 0.454 |  |  |  |  | Table D12, col (1), row ChatGPT |
| T2 | T1 | C | Mention of LDA Topic: General Business Experience | full sample |  | main | ✓ |  |  |  | -0.007 | 0.022 |  | Table D12, col (1), row ChatGPT |
| T2 | C |  | Mention of LDA Topic: Strategic Consulting Client Management | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D12, col Strategic Consulting Client Management, row ChatGPT |
| T2 | T1 | C | Mention of LDA Topic: Strategic Consulting Client Management | full sample |  | main | ✓ |  |  |  | -.035+ | 0.018 | <0.1 | Table D12, col Strategic Consulting Client Management, row ChatGPT |
| T2 | C |  | Mention of LDA Topic: Project Role Research | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D12, col Project Role Research, row ChatGPT |
| T2 | T1 | C | Mention of LDA Topic: Project Role Research | full sample |  | main | ✓ |  |  |  | 0.009 | 0.013 |  | Table D12, col Project Role Research, row ChatGPT |
| T2 | C |  | Mention of LDA Topic: Data Science | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D12, col Data Science, row ChatGPT |
| T2 | T1 | C | Mention of LDA Topic: Data Science | full sample |  | main | ✓ |  |  |  | -.045* | 0.018 | <0.05 | Table D12, col Data Science, row ChatGPT |
| T2 | C |  | Mention of LDA Topic: Business Analysis | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D12, col Business Analysis, row ChatGPT |
| T2 | T1 | C | Mention of LDA Topic: Business Analysis | full sample |  | main | ✓ |  |  |  | -.088*** | 0.022 | <0.001 | Table D12, col Business Analysis, row ChatGPT |
| T3 | C |  | Mention of LDA Topic: Retail Training | full sample |  | reference | ✓ |  | 0.325 |  |  |  |  | Table D14, col (1), row ChatGPT |
| T3 | T1 | C | Mention of LDA Topic: Retail Training | full sample |  | main | ✓ |  |  |  | -0.009 | 0.024 |  | Table D14, col (1), row ChatGPT |
| T3 | C |  | Mention of LDA Topic: Retail Customer Exp. | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D14, col Retail Customer Exp., row ChatGPT |
| T3 | T1 | C | Mention of LDA Topic: Retail Customer Exp. | full sample |  | main | ✓ |  |  |  | 0.062* | 0.026 | <0.05 | Table D14, col Retail Customer Exp., row ChatGPT |
| T3 | C |  | Mention of LDA Topic: Fashion Product-Focused | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D14, col Fashion Product-Focused, row ChatGPT |
| T3 | T1 | C | Mention of LDA Topic: Fashion Product-Focused | full sample |  | main | ✓ |  |  |  | 0.016 | 0.024 |  | Table D14, col Fashion Product-Focused, row ChatGPT |
| T3 | C |  | Mention of LDA Topic: Education Workforce | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D14, col Education Workforce, row ChatGPT |
| T3 | T1 | C | Mention of LDA Topic: Education Workforce | full sample |  | main | ✓ |  |  |  | -0.026 | 0.02 |  | Table D14, col Education Workforce, row ChatGPT |
| T3 | C |  | Mention of LDA Topic: Retail Challenges | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D14, col Retail Challenges, row ChatGPT |
| T3 | T1 | C | Mention of LDA Topic: Retail Challenges | full sample |  | main | ✓ |  |  |  | -0.020 | 0.023 |  | Table D14, col Retail Challenges, row ChatGPT |
| T4 | C |  | Mention of LDA Topic: Small Business | full sample |  | reference | ✓ |  | 0.226 |  |  |  |  | Table D15, col (1), row ChatGPT |
| T4 | T1 | C | Mention of LDA Topic: Small Business | full sample |  | main | ✓ |  |  |  | 0.025 | 0.019 |  | Table D15, col (1), row ChatGPT |
| T4 | C |  | Mention of LDA Topic: Customer Experience | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D15, col Customer Experience, row ChatGPT |
| T4 | T1 | C | Mention of LDA Topic: Customer Experience | full sample |  | main | ✓ |  |  |  | 0.033 | 0.021 |  | Table D15, col Customer Experience, row ChatGPT |
| T4 | C |  | Mention of LDA Topic: Business Challenges | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D15, col Business Challenges, row ChatGPT |
| T4 | T1 | C | Mention of LDA Topic: Business Challenges | full sample |  | main | ✓ |  |  |  | 0.000 | 0.021 |  | Table D15, col Business Challenges, row ChatGPT |
| T4 | C |  | Mention of LDA Topic: Education Skill | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D15, col Education Skill, row ChatGPT |
| T4 | T1 | C | Mention of LDA Topic: Education Skill | full sample |  | main | ✓ |  |  |  | -0.115*** | 0.021 | <0.001 | Table D15, col Education Skill, row ChatGPT |
| T4 | C |  | Mention of LDA Topic: Specialized Training | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D15, col Specialized Training, row ChatGPT |
| T4 | T1 | C | Mention of LDA Topic: Specialized Training | full sample |  | main | ✓ |  |  |  | -0.059** | 0.018 | <0.01 | Table D15, col Specialized Training, row ChatGPT |
| T7 | C |  | Receiver's belief about sender expertise | full sample |  | reference |  |  | 0.45 |  |  |  |  | Table 2, col Difference, row Receiver’s Belief Sender is an Expert (p) |
| T7 | T1 | C | Receiver's belief about sender expertise | full sample |  | supporting |  |  | 0.45 |  | .0037 |  |  | Table 2, col Difference, row Receiver’s Belief Sender is an Expert (p) |
| T7 | T1 | C | Receiver's belief about sender expertise | full sample |  | robustness |  |  |  |  | .0037 | 0.0075 |  | Table D7, col (1), row ChatGPT |
| T7 | T1 | C | Receiver's belief about sender expertise | full sample |  | main | ✓ |  |  |  | .0076 | 0.0073 |  | Table D7, col (2), row ChatGPT |
| T7 | C |  | Variance of receiver's belief about sender expertise | full sample |  | reference |  |  | 0.17 |  |  |  |  | Table 2, col Difference, row Variance of Receiver Belief,p·(1−p) |
| T7 | T1 | C | Variance of receiver's belief about sender expertise | full sample |  | supporting |  |  | 0.18 |  | .0064*** |  | *** | Table 2, col Difference, row Variance of Receiver Belief,p·(1−p) |
| T7 | T1 | C | Variance of receiver's belief about sender expertise | full sample |  | supporting |  |  |  |  | .0064*** | 0.0018 | *** | Table 5, col (1), row ChatGPT |
| T7 | T1 | C | Variance of receiver's belief about sender expertise | full sample |  | main | ✓ |  |  |  | .0059*** | 0.0019 | *** | Table 5, col (2), row ChatGPT |
| T7 | C |  | Squared error of receiver's belief | full sample |  | reference |  |  | 0.3 |  |  |  |  | Table 2, col Difference, row Squared Error: [True Expertise - Receiver Belief]2 |
| T7 | T1 | C | Squared error of receiver's belief | full sample |  | supporting |  |  | 0.31 |  | .003 |  |  | Table 2, col Difference, row Squared Error: [True Expertise - Receiver Belief]2 |
| T7 | T1 | C | Squared error of receiver's belief | full sample |  | main | ✓ |  |  |  | .0011 | 0.0074 |  | Table 5, col (6), row ChatGPT |
| T7 | C |  | Pitch quality rating | full sample |  | reference |  |  | 2.83 |  |  |  |  | Table 2, col Difference, row Level of Signal (Rating 1-5 by Receiver) |
| T7 | T1 | C | Pitch quality rating | full sample |  | supporting |  |  | 2.91 |  | .084*** |  | *** | Table 2, col Difference, row Level of Signal (Rating 1-5 by Receiver) |
| T7 | T1 | C | Pitch quality rating | full sample |  | main | ✓ |  |  |  | .12*** | 0.031 | *** | Table 7, col (2), row ChatGPT |
| T7 | C |  | Pitch quality NLP rating | full sample |  | reference |  |  | 53.04 |  |  |  |  | Table 2, col Difference, row Level of Signal (Natural Language Processing, NLP) |
| T7 | T1 | C | Pitch quality NLP rating | full sample |  | supporting |  |  | 69.95 |  | 17*** |  | *** | Table 2, col Difference, row Level of Signal (Natural Language Processing, NLP) |
| T7 | T1 | C | Pitch quality NLP rating | full sample |  | main | ✓ |  |  |  | 17*** | 0.34 | *** | Table 7, col (6), row ChatGPT |
| T7 | C |  | Variance of receiver rating | full sample |  | reference |  |  | 1.58 |  |  |  |  | Table 2, col Difference, row Variance of Rating |
| T7 | T1 | C | Variance of receiver rating | full sample |  | supporting |  |  | 1.45 |  | -.14*** |  | *** | Table 2, col Difference, row Variance of Rating |
| T7 | T1 | C | Variance of receiver rating | full sample |  | main | ✓ |  |  |  | -.13*** | 0.043 | *** | Table 8, col (2), row ChatGPT |
| T7 | C |  | Variance of NLP rating | full sample |  | reference |  |  | 304.95 |  |  |  |  | Table 2, col Difference, row Variance of NLP Rating |
| T7 | T1 | C | Variance of NLP rating | full sample |  | supporting |  |  | 134.31 |  | -171*** |  | *** | Table 2, col Difference, row Variance of NLP Rating |
| T7 | T1 | C | Variance of NLP rating | full sample |  | main | ✓ |  |  |  | -186*** | 16.0 | *** | Table 8, col (6), row ChatGPT |
| T7 | C |  | Willingness to pay for costlier signal | full sample |  | reference |  |  | 37.27 |  |  |  |  | Table 2, col Difference, row Receiver Willingness to Pay ($) |
| T7 | T1 | C | Willingness to pay for costlier signal | full sample |  | supporting |  |  | 39.37 |  | 2.1*** |  | *** | Table 2, col Difference, row Receiver Willingness to Pay ($) |
| T7 | T1 | C | Willingness to pay for costlier signal | full sample |  | main | ✓ |  |  |  | 2.4*** | 0.62 | *** | Table 9, col (2), row ChatGPT |
| T7 | C |  | Willingness to pay for costlier signal rating | full sample |  | reference |  |  | 2.36 |  |  |  |  | Table 2, col Difference, row Receiver Willingness to Pay (1-5 Rating) |
| T7 | T1 | C | Willingness to pay for costlier signal rating | full sample |  | supporting |  |  | 2.47 |  | .1*** |  | *** | Table 2, col Difference, row Receiver Willingness to Pay (1-5 Rating) |
| T7 | T1 | C | Willingness to pay for costlier signal rating | full sample |  | main | ✓ |  |  |  | .12*** | 0.031 | *** | Table 9, col (6), row ChatGPT |
| T7 | C |  | Log variance of receiver belief | full sample |  | reference |  |  | -1.86 |  |  |  |  | Table 2, col Difference, row Log(Variance of Receiver Belief) |
| T7 | T1 | C | Log variance of receiver belief | full sample |  | supporting |  |  | -1.82 |  | .043*** |  | *** | Table 2, col Difference, row Log(Variance of Receiver Belief) |
| T7 | T1 | C | Log variance of receiver belief | full sample |  | main | ✓ |  |  |  | .041*** | 0.012 | *** | Table 5, col (4), row ChatGPT |
| T7 | C |  | Log of squared error | full sample |  | reference |  |  | -1.99 |  |  |  |  | Table 2, col Difference, row Log(Squared Error) |
| T7 | T1 | C | Log of squared error | full sample |  | supporting |  |  | -1.9 |  | .092** |  | ** | Table 2, col Difference, row Log(Squared Error) |
| T7 | T1 | C | Log of squared error | full sample |  | main | ✓ |  |  |  | .077* | 0.041 | * | Table 5, col (8), row ChatGPT |
| T7 | C |  | Log of pitch quality rating | full sample |  | reference |  |  | 0.92 |  |  |  |  | Table 2, col Difference, row Log(Level of Signal, Rating) |
| T7 | T1 | C | Log of pitch quality rating | full sample |  | supporting |  |  | 0.96 |  | .044*** |  | *** | Table 2, col Difference, row Log(Level of Signal, Rating) |
| T7 | T1 | C | Log of pitch quality rating | full sample |  | main | ✓ |  |  |  | .056*** | 0.014 | *** | Table 7, col (4), row ChatGPT |
| T7 | C |  | Log of NLP rating | full sample |  | reference |  |  | 3.92 |  |  |  |  | Table 2, col Difference, row Log(NLP Rating) |
| T7 | T1 | C | Log of NLP rating | full sample |  | supporting |  |  | 4.23 |  | .32*** |  | *** | Table 2, col Difference, row Log(NLP Rating) |
| T7 | T1 | C | Log of NLP rating | full sample |  | main | ✓ |  |  |  | .32*** | 0.0065 | *** | Table 7, col (8), row ChatGPT |
| T7 | C |  | Log of variance of rating | full sample |  | reference | ✓ |  | -0.53 |  |  |  |  | Table 2, col Difference, row Log(Variance of Rating) |
| T7 | T1 | C | Log of variance of rating | full sample |  | main | ✓ |  | -1.07 |  | -.54*** |  | *** | Table 2, col Difference, row Log(Variance of Rating) |
| T7 | T1 | C | Log of variance of rating | full sample |  | supporting |  |  |  |  | -.56*** | 0.062 | *** | Table 8, col (4), row ChatGPT |
| T7 | C |  | Log of variance of NLP rating | full sample |  | reference | ✓ |  | 4.38 |  |  |  |  | Table 2, col Difference, row Log(Variance of NLP Rating) |
| T7 | T1 | C | Log of variance of NLP rating | full sample |  | main | ✓ |  | 3.51 |  | -.87*** |  | *** | Table 2, col Difference, row Log(Variance of NLP Rating) |
| T7 | T1 | C | Log of variance of NLP rating | full sample |  | supporting |  |  |  |  | -.92*** | 0.053 | *** | Table 8, col (8), row ChatGPT |
| T7 | C |  | Log of willingness to pay | full sample |  | reference |  |  | 3.31 |  |  |  |  | Table 2, col Difference, row Log(Receiver Willingness to Pay) |
| T7 | T1 | C | Log of willingness to pay | full sample |  | supporting |  |  | 3.39 |  | .079*** |  | *** | Table 2, col Difference, row Log(Receiver Willingness to Pay) |
| T7 | T1 | C | Log of willingness to pay | full sample |  | main | ✓ |  |  |  | .089*** | 0.019 | *** | Table 9, col (4), row ChatGPT |
| T7 | C |  | Percentile of Signal Level | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D19, col (2), row ChatGPT |
| T7 | T1 | C | Percentile of Signal Level | full sample |  | main | ✓ |  |  |  | .023*** | 0.0074 | *** | Table D19, col (2), row ChatGPT |
| T7 | C |  | Percentile of P(Expertise) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D20, col (2), row ChatGPT |
| T7 | T1 | C | Percentile of P(Expertise) | full sample |  | main | ✓ |  |  |  | .01 | 0.0076 |  | Table D20, col (2), row ChatGPT |
| T7 | C |  | Log of willingness to pay rating | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (8), row ChatGPT |
| T7 | T1 | C | Log of willingness to pay rating | full sample |  | main | ✓ |  |  |  | .061*** | 0.014 | *** | Table 9, col (8), row ChatGPT |
| T7 | C |  | Log of squared error | Non-English-speaking vs English-speaking senders |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (1), row ChatGPT×Non-English |
| T7 | T1 | C | Log of squared error | Non-English-speaking vs English-speaking senders |  | main | ✓ |  |  |  | -.34*** | 0.096 | *** | Table 10, col (1), row ChatGPT×Non-English |
| T7 | C |  | Log variance of receiver belief | Non-English-speaking vs English-speaking senders |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (2), row ChatGPT×Non-English |
| T7 | T1 | C | Log variance of receiver belief | Non-English-speaking vs English-speaking senders |  | main | ✓ |  |  |  | -.038 | 0.027 |  | Table 10, col (2), row ChatGPT×Non-English |
| T7 | C |  | Log of pitch quality rating | Non-English-speaking vs English-speaking senders |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (3), row ChatGPT×Non-English |
| T7 | T1 | C | Log of pitch quality rating | Non-English-speaking vs English-speaking senders |  | main | ✓ |  |  |  | -.048* | 0.028 | * | Table 10, col (3), row ChatGPT×Non-English |
| T7 | C |  | Log of NLP rating | Non-English-speaking vs English-speaking senders |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (4), row ChatGPT×Non-English |
| T7 | T1 | C | Log of NLP rating | Non-English-speaking vs English-speaking senders |  | main | ✓ |  |  |  | -.092*** | 0.012 | *** | Table 10, col (4), row ChatGPT×Non-English |
| T7 | C |  | Log of variance of rating | Non-English-speaking vs English-speaking senders |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (5), row ChatGPT×Non-English |
| T7 | T1 | C | Log of variance of rating | Non-English-speaking vs English-speaking senders |  | main | ✓ |  |  |  | .15 | 0.13 |  | Table 10, col (5), row ChatGPT×Non-English |
| T7 | C |  | Log of variance of NLP rating | Non-English-speaking vs English-speaking senders |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (6), row ChatGPT×Non-English |
| T7 | T1 | C | Log of variance of NLP rating | Non-English-speaking vs English-speaking senders |  | main | ✓ |  |  |  | .14 | 0.12 |  | Table 10, col (6), row ChatGPT×Non-English |
| T7 | C |  | Log of willingness to pay | Non-English-speaking vs English-speaking senders |  | reference | ✓ |  |  |  |  |  |  | Table 10, col (7), row ChatGPT×Non-English |
| T7 | T1 | C | Log of willingness to pay | Non-English-speaking vs English-speaking senders |  | main | ✓ |  |  |  | -.048 | 0.04 |  | Table 10, col (7), row ChatGPT×Non-English |
| T7 | C |  | Squared error of receiver's belief | Startup vs Hiring setting |  | reference | ✓ |  |  |  |  |  |  | Table D2, col (1), row ChatGPT×Startup |
| T7 | T1 | C | Squared error of receiver's belief | Startup vs Hiring setting |  | main | ✓ |  |  |  | .019 | 0.015 |  | Table D2, col (1), row ChatGPT×Startup |
| T7 | C |  | Variance of receiver's belief about sender expertise | Startup vs Hiring setting |  | reference | ✓ |  |  |  |  |  |  | Table D2, col (2), row ChatGPT×Startup |
| T7 | T1 | C | Variance of receiver's belief about sender expertise | Startup vs Hiring setting |  | main | ✓ |  |  |  | .0058 | 0.0037 |  | Table D2, col (2), row ChatGPT×Startup |
| T7 | C |  | Pitch quality rating | Startup vs Hiring setting |  | reference | ✓ |  |  |  |  |  |  | Table D2, col (3), row ChatGPT×Startup |
| T7 | T1 | C | Pitch quality rating | Startup vs Hiring setting |  | main | ✓ |  |  |  | .06 | 0.063 |  | Table D2, col (3), row ChatGPT×Startup |
| T7 | C |  | Pitch quality NLP rating | Startup vs Hiring setting |  | reference | ✓ |  |  |  |  |  |  | Table D2, col (4), row ChatGPT×Startup |
| T7 | T1 | C | Pitch quality NLP rating | Startup vs Hiring setting |  | main | ✓ |  |  |  | 9.2*** | 0.59 | *** | Table D2, col (4), row ChatGPT×Startup |
| T7 | C |  | Variance of receiver rating | Startup vs Hiring setting |  | reference | ✓ |  |  |  |  |  |  | Table D2, col (5), row ChatGPT×Startup |
| T7 | T1 | C | Variance of receiver rating | Startup vs Hiring setting |  | main | ✓ |  |  |  | -.019 | 0.085 |  | Table D2, col (5), row ChatGPT×Startup |
| T7 | C |  | Variance of NLP rating | Startup vs Hiring setting |  | reference | ✓ |  |  |  |  |  |  | Table D2, col (6), row ChatGPT×Startup |
| T7 | T1 | C | Variance of NLP rating | Startup vs Hiring setting |  | main | ✓ |  |  |  | -42 | 31.0 |  | Table D2, col (6), row ChatGPT×Startup |
| T7 | C |  | Receiver's belief about sender expertise | Between-receiver variation sample |  | reference | ✓ |  | 0.43 |  |  |  |  | Table D21, col Difference, row Receiver’s Belief Sender is an Expert (p) |
| T7 | T1 | C | Receiver's belief about sender expertise | Between-receiver variation sample |  | main | ✓ |  | 0.45 |  | .02 |  |  | Table D21, col Difference, row Receiver’s Belief Sender is an Expert (p) |
| T7 | C |  | Willingness to pay for costlier signal | Between-receiver variation sample |  | reference | ✓ |  | 36.15 |  |  |  |  | Table D25, col (2), row ChatGPT |
| T7 | T1 | C | Willingness to pay for costlier signal | Between-receiver variation sample |  | main | ✓ |  |  |  | .58 | 2.4 |  | Table D25, col (2), row ChatGPT |
| T7 | C |  | Log of squared error | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | reference | ✓ |  |  |  |  |  |  | Table D26, col (1), row ChatGPT×Non-English |
| T7 | T1 | C | Log of squared error | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | main | ✓ |  |  |  | -.4 | 0.25 |  | Table D26, col (1), row ChatGPT×Non-English |
| T7 | C |  | Variance of receiver's belief about sender expertise | Between-receiver variation sample |  | reference |  |  | 0.17 |  |  |  |  | Table D21, col Difference, row Variance of Receiver Belief,p·(1−p) |
| T7 | T1 | C | Variance of receiver's belief about sender expertise | Between-receiver variation sample |  | robustness |  |  | 0.18 |  | .011*** |  | <0.001 | Table D21, col Difference, row Variance of Receiver Belief,p·(1−p) |
| T7 | T1 | C | Variance of receiver's belief about sender expertise | Between-receiver variation sample |  | robustness |  |  |  |  | .011*** | 0.0037 | <0.001 | Table D22, col (1), row ChatGPT |
| T7 | T1 | C | Variance of receiver's belief about sender expertise | Between-receiver variation sample |  | main | ✓ |  |  |  | .011** | 0.0049 | <0.01 | Table D22, col (2), row ChatGPT |
| T7 | C |  | Squared error of receiver's belief | Between-receiver variation sample |  | reference |  |  | 0.32 |  |  |  |  | Table D21, col Difference, row Squared Error: [True Expertise - Receiver Belief]2 |
| T7 | T1 | C | Squared error of receiver's belief | Between-receiver variation sample |  | robustness |  |  | 0.3 |  | -.016 |  |  | Table D21, col Difference, row Squared Error: [True Expertise - Receiver Belief]2 |
| T7 | T1 | C | Squared error of receiver's belief | Between-receiver variation sample |  | robustness |  |  |  |  | -.016 | 0.014 |  | Table D22, col (5), row ChatGPT |
| T7 | T1 | C | Squared error of receiver's belief | Between-receiver variation sample |  | main | ✓ |  |  |  | .0029 | 0.019 |  | Table D22, col (6), row ChatGPT |
| T7 | C |  | Pitch quality rating | Between-receiver variation sample |  | reference |  |  | 2.73 |  |  |  |  | Table D21, col Difference, row Level of Signal (Rating 1-5 by Receiver) |
| T7 | T1 | C | Pitch quality rating | Between-receiver variation sample |  | robustness |  |  | 2.84 |  | .11* |  | <0.05 | Table D21, col Difference, row Level of Signal (Rating 1-5 by Receiver) |
| T7 | T1 | C | Pitch quality rating | Between-receiver variation sample |  | robustness |  |  |  |  | .11 | 0.072 |  | Table D23, col (1), row ChatGPT |
| T7 | T1 | C | Pitch quality rating | Between-receiver variation sample |  | main | ✓ |  |  |  | -.041 | 0.09 |  | Table D23, col (2), row ChatGPT |
| T7 | C |  | Pitch quality NLP rating | Between-receiver variation sample |  | reference |  |  | 52.68 |  |  |  |  | Table D21, col Difference, row Level of Signal (NLP) |
| T7 | T1 | C | Pitch quality NLP rating | Between-receiver variation sample |  | robustness |  |  | 69.27 |  | 17*** |  | <0.001 | Table D21, col Difference, row Level of Signal (NLP) |
| T7 | T1 | C | Pitch quality NLP rating | Between-receiver variation sample |  | robustness |  |  |  |  | 17*** | 0.75 | <0.001 | Table D23, col (5), row ChatGPT |
| T7 | T1 | C | Pitch quality NLP rating | Between-receiver variation sample |  | main | ✓ |  |  |  | 17*** | 0.8 | <0.001 | Table D23, col (6), row ChatGPT |
| T7 | C |  | Variance of receiver rating | Between-receiver variation sample |  | reference |  |  | 1.57 |  |  |  |  | Table D21, col Difference, row Variance of Rating |
| T7 | T1 | C | Variance of receiver rating | Between-receiver variation sample |  | robustness |  |  | 1.35 |  | -.22*** |  | <0.001 | Table D21, col Difference, row Variance of Rating |
| T7 | T1 | C | Variance of receiver rating | Between-receiver variation sample |  | robustness |  |  |  |  | -.22** | 0.09 | <0.01 | Table D24, col (1), row ChatGPT |
| T7 | T1 | C | Variance of receiver rating | Between-receiver variation sample |  | main | ✓ |  |  |  | -.3** | 0.12 | <0.01 | Table D24, col (2), row ChatGPT |
| T7 | C |  | Variance of NLP rating | Between-receiver variation sample |  | reference |  |  | 287.81 |  |  |  |  | Table D21, col Difference, row Variance of NLP Rating |
| T7 | T1 | C | Variance of NLP rating | Between-receiver variation sample |  | robustness |  |  | 125.61 |  | -162*** |  | <0.001 | Table D21, col Difference, row Variance of NLP Rating |
| T7 | T1 | C | Variance of NLP rating | Between-receiver variation sample |  | robustness |  |  |  |  | -161*** | 31.0 | <0.001 | Table D24, col (5), row ChatGPT |
| T7 | T1 | C | Variance of NLP rating | Between-receiver variation sample |  | main | ✓ |  |  |  | -121*** | 36.0 | <0.001 | Table D24, col (6), row ChatGPT |
| T7 | C |  | Willingness to pay for costlier signal rating | Between-receiver variation sample |  | reference |  |  | 2.31 |  |  |  |  | Table D21, col Difference, row Receiver WTP (1-5 Rating) |
| T7 | T1 | C | Willingness to pay for costlier signal rating | Between-receiver variation sample |  | robustness |  |  | 2.4 |  | .094 |  |  | Table D21, col Difference, row Receiver WTP (1-5 Rating) |
| T7 | T1 | C | Willingness to pay for costlier signal rating | Between-receiver variation sample |  | robustness |  |  |  |  | .094 | 0.093 |  | Table D25, col (5), row ChatGPT |
| T7 | T1 | C | Willingness to pay for costlier signal rating | Between-receiver variation sample |  | main | ✓ |  |  |  | .029 | 0.12 |  | Table D25, col (6), row ChatGPT |
| T7 | C |  | Log variance of receiver belief | Between-receiver variation sample |  | reference |  |  | -1.89 |  |  |  |  | Table D21, col Difference, row Log(Variance of Receiver Belief) |
| T7 | T1 | C | Log variance of receiver belief | Between-receiver variation sample |  | robustness |  |  | -1.81 |  | .073*** |  | <0.001 | Table D21, col Difference, row Log(Variance of Receiver Belief) |
| T7 | T1 | C | Log variance of receiver belief | Between-receiver variation sample |  | robustness |  |  |  |  | .073*** | 0.025 | <0.001 | Table D22, col (3), row ChatGPT |
| T7 | T1 | C | Log variance of receiver belief | Between-receiver variation sample |  | main | ✓ |  |  |  | .076** | 0.032 | <0.01 | Table D22, col (4), row ChatGPT |
| T7 | C |  | Log of squared error | Between-receiver variation sample |  | reference |  |  | -1.96 |  |  |  |  | Table D21, col Difference, row Log(Squared Error) |
| T7 | T1 | C | Log of squared error | Between-receiver variation sample |  | robustness |  |  | -1.91 |  | .053 |  |  | Table D21, col Difference, row Log(Squared Error) |
| T7 | T1 | C | Log of squared error | Between-receiver variation sample |  | robustness |  |  |  |  | .053 | 0.08 |  | Table D22, col (7), row ChatGPT |
| T7 | T1 | C | Log of squared error | Between-receiver variation sample |  | main | ✓ |  |  |  | .15 | 0.11 |  | Table D22, col (8), row ChatGPT |
| T7 | C |  | Log of pitch quality rating | Between-receiver variation sample |  | reference |  |  | 0.88 |  |  |  |  | Table D21, col Difference, row Log(Level of Signal, Rating) |
| T7 | T1 | C | Log of pitch quality rating | Between-receiver variation sample |  | robustness |  |  | 0.94 |  | .064** |  | <0.01 | Table D21, col Difference, row Log(Level of Signal, Rating) |
| T7 | T1 | C | Log of pitch quality rating | Between-receiver variation sample |  | robustness |  |  |  |  | .064** | 0.03 | <0.01 | Table D23, col (3), row ChatGPT |
| T7 | T1 | C | Log of pitch quality rating | Between-receiver variation sample |  | main | ✓ |  |  |  | .0075 | 0.038 |  | Table D23, col (4), row ChatGPT |
| T7 | C |  | Log of NLP rating | Between-receiver variation sample |  | reference |  |  | 3.91 |  |  |  |  | Table D21, col Difference, row Log(NLP Rating) |
| T7 | T1 | C | Log of NLP rating | Between-receiver variation sample |  | robustness |  |  | 4.22 |  | .31*** |  | <0.001 | Table D21, col Difference, row Log(NLP Rating) |
| T7 | T1 | C | Log of NLP rating | Between-receiver variation sample |  | robustness |  |  |  |  | .31*** | 0.015 | <0.001 | Table D23, col (7), row ChatGPT |
| T7 | T1 | C | Log of NLP rating | Between-receiver variation sample |  | main | ✓ |  |  |  | .31*** | 0.015 | <0.001 | Table D23, col (8), row ChatGPT |
| T7 | C |  | Log of variance of rating | Between-receiver variation sample |  | reference |  |  | -0.57 |  |  |  |  | Table D21, col Difference, row Log(Variance of Rating) |
| T7 | T1 | C | Log of variance of rating | Between-receiver variation sample |  | robustness |  |  | -1.15 |  | -.58*** |  | <0.001 | Table D21, col Difference, row Log(Variance of Rating) |
| T7 | T1 | C | Log of variance of rating | Between-receiver variation sample |  | robustness |  |  |  |  | -.58*** | 0.11 | <0.001 | Table D24, col (3), row ChatGPT |
| T7 | T1 | C | Log of variance of rating | Between-receiver variation sample |  | main | ✓ |  |  |  | -.71*** | 0.16 | <0.001 | Table D24, col (4), row ChatGPT |
| T7 | C |  | Log of variance of NLP rating | Between-receiver variation sample |  | reference |  |  | 4.51 |  |  |  |  | Table D21, col Difference, row Log(Variance of NLP Rating) |
| T7 | T1 | C | Log of variance of NLP rating | Between-receiver variation sample |  | robustness |  |  | 3.51 |  | -1*** |  | <0.001 | Table D21, col Difference, row Log(Variance of NLP Rating) |
| T7 | T1 | C | Log of variance of NLP rating | Between-receiver variation sample |  | robustness |  |  |  |  | -.99*** | 0.098 | <0.001 | Table D24, col (7), row ChatGPT |
| T7 | T1 | C | Log of variance of NLP rating | Between-receiver variation sample |  | main | ✓ |  |  |  | -.9*** | 0.14 | <0.001 | Table D24, col (8), row ChatGPT |
| T7 | C |  | Log of willingness to pay | Between-receiver variation sample |  | reference |  |  | 3.26 |  |  |  |  | Table D21, col Difference, row Log(Receiver WTP) |
| T7 | T1 | C | Log of willingness to pay | Between-receiver variation sample |  | robustness |  |  | 3.35 |  | .089** |  | <0.01 | Table D21, col Difference, row Log(Receiver WTP) |
| T7 | T1 | C | Log of willingness to pay | Between-receiver variation sample |  | robustness |  |  |  |  | .089 | 0.055 |  | Table D25, col (3), row ChatGPT |
| T7 | T1 | C | Log of willingness to pay | Between-receiver variation sample |  | main | ✓ |  |  |  | .059 | 0.069 |  | Table D25, col (4), row ChatGPT |
| T7 | C |  | Log of willingness to pay rating | Between-receiver variation sample |  | reference |  |  | 0.69 |  |  |  |  | Table D25, col (7), row ChatGPT |
| T7 | T1 | C | Log of willingness to pay rating | Between-receiver variation sample |  | robustness |  |  |  |  | .058 | 0.039 |  | Table D25, col (7), row ChatGPT |
| T7 | T1 | C | Log of willingness to pay rating | Between-receiver variation sample |  | main | ✓ |  |  |  | .036 | 0.05 |  | Table D25, col (8), row ChatGPT |
| T7 | C |  | Log variance of receiver belief | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | reference | ✓ |  | -1.8 |  |  |  |  | Table D26, col (2), row ChatGPT×Non-English |
| T7 | T1 | C | Log variance of receiver belief | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | main | ✓ |  |  |  | -.06 | 0.068 |  | Table D26, col (2), row ChatGPT×Non-English |
| T7 | C |  | Log of pitch quality rating | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | reference | ✓ |  | 0.91 |  |  |  |  | Table D26, col (3), row ChatGPT×Non-English |
| T7 | T1 | C | Log of pitch quality rating | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | main | ✓ |  |  |  | .059 | 0.079 |  | Table D26, col (3), row ChatGPT×Non-English |
| T7 | C |  | Log of NLP rating | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | reference | ✓ |  | 4.1 |  |  |  |  | Table D26, col (4), row ChatGPT×Non-English |
| T7 | T1 | C | Log of NLP rating | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | main | ✓ |  |  |  | -.12*** | 0.034 | <0.001 | Table D26, col (4), row ChatGPT×Non-English |
| T7 | C |  | Log of variance of rating | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | reference | ✓ |  | -0.89 |  |  |  |  | Table D26, col (5), row ChatGPT×Non-English |
| T7 | T1 | C | Log of variance of rating | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | main | ✓ |  |  |  | -.22 | 0.34 |  | Table D26, col (5), row ChatGPT×Non-English |
| T7 | C |  | Log of variance of NLP rating | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | reference | ✓ |  | 4.0 |  |  |  |  | Table D26, col (6), row ChatGPT×Non-English |
| T7 | T1 | C | Log of variance of NLP rating | Non-English-speaking vs English-speaking senders (between-receiver variation sample) |  | main | ✓ |  |  |  | -.68** | 0.28 | <0.01 | Table D26, col (6), row ChatGPT×Non-English |

### Checks: 108 failing, 552 warnings

- **fail** `study.focus_dimension` quote_not_found: quote not found in the PDF text (p. 2): "job candidates and entrepreneurs write “pitches,” with and without accessing GAI, to convince employers and investors"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 1144 does not appear in its quote
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.469 does not appear in its quote
- **fail** `tasks[0].results[5].effect:se` number_not_in_quote: se = 0.021 does not appear in its quote
- **fail** `tasks[0].results[7].effect:se` number_not_in_quote: se = 0.019 does not appear in its quote
- **fail** `tasks[0].results[9].effect:se` number_not_in_quote: se = 0.016 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.454 does not appear in its quote
- **fail** `tasks[1].results[5].effect:se` number_not_in_quote: se = 0.013 does not appear in its quote
- **fail** `tasks[1].results[9].effect:se` number_not_in_quote: se = 0.022 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 0.325 does not appear in its quote
- **fail** `tasks[2].results[5].effect:se` number_not_in_quote: se = 0.024 does not appear in its quote
- **fail** `tasks[2].results[9].effect:se` number_not_in_quote: se = 0.023 does not appear in its quote
- **fail** `tasks[3].results[0].stats:mean` number_not_in_quote: mean = 0.226 does not appear in its quote
- **fail** `tasks[3].results[3].effect:se` number_not_in_quote: se = 0.021 does not appear in its quote
- **fail** `tasks[3].results[5].effect:se` number_not_in_quote: se = 0.021 does not appear in its quote
- **fail** `tasks[3].results[7].effect:se` number_not_in_quote: se = 0.021 does not appear in its quote
- **fail** `tasks[3].results[9].effect:se` number_not_in_quote: se = 0.018 does not appear in its quote
- **fail** `tasks[6].results[65].effect:effect_value` number_not_in_quote: effect_value = 0.15 does not appear in its quote
- **fail** `tasks[6].results[67].effect:effect_value` number_not_in_quote: effect_value = 0.14 does not appear in its quote
- **fail** `tasks[6].results[91].effect:se` number_not_in_quote: se = 0.0049 does not appear in its quote
- **fail** `tasks[6].results[98].effect:se` number_not_in_quote: se = 0.072 does not appear in its quote
- **fail** `tasks[6].results[110].effect:se` number_not_in_quote: se = 31.0 does not appear in its quote
- **fail** `tasks[6].results[111].effect:se` number_not_in_quote: se = 36.0 does not appear in its quote
- **fail** `tasks[6].results[114].effect:se` number_not_in_quote: se = 0.093 does not appear in its quote
- **fail** `tasks[6].results[118].effect:se` number_not_in_quote: se = 0.025 does not appear in its quote
- **fail** `tasks[6].results[119].effect:se` number_not_in_quote: se = 0.032 does not appear in its quote
- **fail** `tasks[6].results[123].effect:se` number_not_in_quote: se = 0.11 does not appear in its quote
- **fail** `tasks[6].results[134].effect:se` number_not_in_quote: se = 0.11 does not appear in its quote
- **fail** `tasks[6].results[135].effect:se` number_not_in_quote: se = 0.16 does not appear in its quote
- **fail** `tasks[6].results[138].effect:se` number_not_in_quote: se = 0.098 does not appear in its quote
- **fail** `tasks[6].results[142].effect:se` number_not_in_quote: se = 0.055 does not appear in its quote
- **fail** `tasks[6].results[144].stats:mean` number_not_in_quote: mean = 0.69 does not appear in its quote
- **fail** `tasks[6].results[147].stats:mean` number_not_in_quote: mean = -1.8 does not appear in its quote
- **fail** `tasks[6].results[148].effect:se` number_not_in_quote: se = 0.068 does not appear in its quote
- **fail** `tasks[6].results[149].stats:mean` number_not_in_quote: mean = 0.91 does not appear in its quote
- **fail** `tasks[6].results[150].effect:se` number_not_in_quote: se = 0.079 does not appear in its quote
- **fail** `tasks[6].results[151].stats:mean` number_not_in_quote: mean = 4.1 does not appear in its quote
- **fail** `tasks[6].results[152].effect:se` number_not_in_quote: se = 0.034 does not appear in its quote
- **fail** `tasks[6].results[153].stats:mean` number_not_in_quote: mean = -0.89 does not appear in its quote
- **fail** `tasks[6].results[154].effect:se` number_not_in_quote: se = 0.34 does not appear in its quote
- **fail** `tasks[6].results[155].stats:mean` number_not_in_quote: mean = 4.0 does not appear in its quote
- **fail** `tasks[6].results[156].effect:se` number_not_in_quote: se = 0.28 does not appear in its quote
- **fail** `estimates[E1_2]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table D7', 'panel': None, 'column': '(1)', 'row': 'ChatGPT', 'page': 81}
- **fail** `estimates[E1_3]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table D7', 'panel': None, 'column': '(2)', 'row': 'ChatGPT', 'page': 81}
- **fail** `estimates[E18_1]` source_cell_mismatch: effect 0.01 is not printed in the cited cell “.003” (Table D20, row “ChatGPT”, column “(2)”)
- **fail** `estimates[E42_2]` source_cell_mismatch: effect 0.58 is not printed in the cited cell “.003” (Table D25, row “ChatGPT”, column “(2)”)
- **fail** `estimates[E52_1]` source_cell_mismatch: effect -0.4 is not printed in the cited cell “-.0087” (Table D26, row “ChatGPT”, column “(1)”)
- **fail** `estimates[E36_est2]` source_cell_mismatch: effect 0.011 is not printed in the cited cell “-.0087” (Table D22, row “ChatGPT”, column “(1)”)
- **fail** `estimates[E36_est3]` source_cell_mismatch: effect 0.011 is not printed in the cited cell “.003” (Table D22, row “ChatGPT”, column “(2)”)
- **fail** `estimates[E37_est2]` source_cell_mismatch: effect -0.016 is not printed in the cited cell “-.12*” (Table D22, row “ChatGPT”, column “(5)”)
- **fail** `estimates[E37_est3]` source_cell_mismatch: effect 0.0029 is not printed in the cited cell “-165***” (Table D22, row “ChatGPT”, column “(6)”)
- **fail** `estimates[E38_est2]` source_cell_mismatch: effect 0.11 is not printed in the cited cell “-.0087” (Table D23, row “ChatGPT”, column “(1)”)
- **fail** `estimates[E38_est3]` source_cell_mismatch: effect -0.041 is not printed in the cited cell “.003” (Table D23, row “ChatGPT”, column “(2)”)
- **fail** `estimates[E39_est2]` source_cell_mismatch: effect 17.0 is not printed in the cited cell “-.12*” (Table D23, row “ChatGPT”, column “(5)”)
- **fail** `estimates[E39_est3]` source_cell_mismatch: effect 17.0 is not printed in the cited cell “-165***” (Table D23, row “ChatGPT”, column “(6)”)
- **fail** `estimates[E40_est2]` source_cell_mismatch: effect -0.22 is not printed in the cited cell “-.0087” (Table D24, row “ChatGPT”, column “(1)”)
- **fail** `estimates[E41_est2]` source_cell_mismatch: effect -161.0 is not printed in the cited cell “-.12*” (Table D24, row “ChatGPT”, column “(5)”)
- **fail** `estimates[E41_est3]` source_cell_mismatch: effect -121.0 is not printed in the cited cell “-165***” (Table D24, row “ChatGPT”, column “(6)”)
- **fail** `estimates[E43_est2]` source_cell_mismatch: effect 0.094 is not printed in the cited cell “-.12*” (Table D25, row “ChatGPT”, column “(5)”)
- **fail** `estimates[E43_est3]` source_cell_mismatch: effect 0.029 is not printed in the cited cell “-165***” (Table D25, row “ChatGPT”, column “(6)”)
- **fail** `estimates[E44_est2]` source_cell_mismatch: effect 0.073 is not printed in the cited cell “.086*” (Table D22, row “ChatGPT”, column “(3)”)
- **fail** `estimates[E44_est3]` source_cell_mismatch: effect 0.076 is not printed in the cited cell “12***” (Table D22, row “ChatGPT”, column “(4)”)
- **fail** `estimates[E46_est2]` source_cell_mismatch: effect 0.064 is not printed in the cited cell “.086*” (Table D23, row “ChatGPT”, column “(3)”)
- **fail** `estimates[E46_est3]` source_cell_mismatch: effect 0.0075 is not printed in the cited cell “12***” (Table D23, row “ChatGPT”, column “(4)”)
- **fail** `estimates[E48_est2]` source_cell_mismatch: effect -0.58 is not printed in the cited cell “.086*” (Table D24, row “ChatGPT”, column “(3)”)
- **fail** `estimates[E48_est3]` source_cell_mismatch: effect -0.71 is not printed in the cited cell “12***” (Table D24, row “ChatGPT”, column “(4)”)
- **fail** `estimates[E50_est2]` source_cell_mismatch: effect 0.089 is not printed in the cited cell “.086*” (Table D25, row “ChatGPT”, column “(3)”)
- **fail** `estimates[E50_est3]` source_cell_mismatch: effect 0.059 is not printed in the cited cell “12***” (Table D25, row “ChatGPT”, column “(4)”)
- **fail** `estimates[E53_est1]` source_cell_mismatch: effect -0.06 is not printed in the cited cell “.003” (Table D26, row “ChatGPT”, column “(2)”)
- **fail** `estimates[E54_est1]` source_cell_mismatch: effect 0.059 is not printed in the cited cell “.086*” (Table D26, row “ChatGPT”, column “(3)”)
- **fail** `estimates[E56_est1]` source_cell_mismatch: effect -0.22 is not printed in the cited cell “-.12*” (Table D26, row “ChatGPT”, column “(5)”)
- **fail** `estimates[E57_est1]` source_cell_mismatch: effect -0.68 is not printed in the cited cell “-165***” (Table D26, row “ChatGPT”, column “(6)”)
- **fail** `estimates[E18_1]` duplicate_source_cell: 6 estimates cite the same cell (Table D2, row 0, column 2): E18_1, E42_2, E36_est3, E38_est3, E40_est3, E53_est1
- **fail** `estimates[E52_1]` duplicate_source_cell: 4 estimates cite the same cell (Table D2, row 0, column 1): E52_1, E36_est2, E38_est2, E40_est2
- **fail** `estimates[E37_est2]` duplicate_source_cell: 5 estimates cite the same cell (Table D2, row 0, column 5): E37_est2, E39_est2, E41_est2, E43_est2, E56_est1
- **fail** `estimates[E37_est3]` duplicate_source_cell: 5 estimates cite the same cell (Table D2, row 0, column 6): E37_est3, E39_est3, E41_est3, E43_est3, E57_est1
- **fail** `estimates[E44_est2]` duplicate_source_cell: 5 estimates cite the same cell (Table D2, row 0, column 3): E44_est2, E46_est2, E48_est2, E50_est2, E54_est1
- **fail** `estimates[E44_est3]` duplicate_source_cell: 5 estimates cite the same cell (Table D2, row 0, column 4): E44_est3, E46_est3, E48_est3, E50_est3, E55_est1
- **fail** `estimates[E18_1]` se_differs_from_table: se 0.0076 but the table prints “(.0028)”
- **fail** `estimates[E42_2]` se_differs_from_table: se 2.4 but the table prints “(.0028)”
- **fail** `estimates[E52_1]` se_differs_from_table: se 0.25 but the table prints “(.01)”
- **fail** `estimates[E36_est2]` se_differs_from_table: se 0.0037 but the table prints “(.01)”
- **fail** `estimates[E36_est3]` se_differs_from_table: se 0.0049 but the table prints “(.0028)”
- **fail** `estimates[E37_est2]` se_differs_from_table: se 0.014 but the table prints “(.063)”
- **fail** `estimates[E37_est3]` se_differs_from_table: se 0.019 but the table prints “(16)”
- **fail** `estimates[E38_est2]` se_differs_from_table: se 0.072 but the table prints “(.01)”
- **fail** `estimates[E38_est3]` se_differs_from_table: se 0.09 but the table prints “(.0028)”
- **fail** `estimates[E39_est2]` se_differs_from_table: se 0.75 but the table prints “(.063)”
- **fail** `estimates[E39_est3]` se_differs_from_table: se 0.8 but the table prints “(16)”
- **fail** `estimates[E40_est2]` se_differs_from_table: se 0.09 but the table prints “(.01)”
- **fail** `estimates[E40_est3]` se_differs_from_table: se 0.12 but the table prints “(.0028)”
- **fail** `estimates[E41_est2]` se_differs_from_table: se 31.0 but the table prints “(.063)”
- **fail** `estimates[E41_est3]` se_differs_from_table: se 36.0 but the table prints “(16)”
- **fail** `estimates[E43_est2]` se_differs_from_table: se 0.093 but the table prints “(.063)”
- **fail** `estimates[E43_est3]` se_differs_from_table: se 0.12 but the table prints “(16)”
- **fail** `estimates[E44_est2]` se_differs_from_table: se 0.025 but the table prints “(.045)”
- **fail** `estimates[E44_est3]` se_differs_from_table: se 0.032 but the table prints “(.36)”
- **fail** `estimates[E46_est2]` se_differs_from_table: se 0.03 but the table prints “(.045)”
- **fail** `estimates[E46_est3]` se_differs_from_table: se 0.038 but the table prints “(.36)”
- **fail** `estimates[E48_est2]` se_differs_from_table: se 0.11 but the table prints “(.045)”
- **fail** `estimates[E48_est3]` se_differs_from_table: se 0.16 but the table prints “(.36)”
- **fail** `estimates[E50_est2]` se_differs_from_table: se 0.055 but the table prints “(.045)”
- **fail** `estimates[E50_est3]` se_differs_from_table: se 0.069 but the table prints “(.36)”
- **fail** `estimates[E53_est1]` se_differs_from_table: se 0.068 but the table prints “(.0028)”
- **fail** `estimates[E54_est1]` se_differs_from_table: se 0.079 but the table prints “(.045)”
- **fail** `estimates[E55_est1]` se_differs_from_table: se 0.034 but the table prints “(.36)”
- **fail** `estimates[E56_est1]` se_differs_from_table: se 0.34 but the table prints “(.063)”
- **fail** `estimates[E57_est1]` se_differs_from_table: se 0.28 but the table prints “(16)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1563 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 1563 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.029 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 1563 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 1563 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 1563 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 2372 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.022 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` n_not_in_quote: n_obs = 2372 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` n_not_in_quote: n_obs = 2372 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[7].effect:n_obs` n_not_in_quote: n_obs = 2372 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` n_not_in_quote: n_obs = 2372 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1637 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:se` number_on_page_not_in_quote: se = 0.024 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:n_obs` n_not_in_quote: n_obs = 1637 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[5].effect:n_obs` n_not_in_quote: n_obs = 1637 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[7].effect:n_obs` n_not_in_quote: n_obs = 1637 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[9].effect:n_obs` n_not_in_quote: n_obs = 1637 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[3].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 2363 is on the cited page but not in the quote
- **warn** `tasks[3].results[1].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[3].results[3].effect:n_obs` n_not_in_quote: n_obs = 2363 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[3].results[5].effect:n_obs` n_not_in_quote: n_obs = 2363 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[3].results[7].effect:n_obs` n_not_in_quote: n_obs = 2363 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[3].results[9].effect:n_obs` n_not_in_quote: n_obs = 2363 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[6].results[1].effect:n_obs` n_not_in_quote: n_obs = 6438 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[6].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 6438 is on the cited page but not in the quote
- **warn** `tasks[6].results[2].effect:se` number_on_page_not_in_quote: se = 0.0075 is on the cited page but not in the quote
- **warn** `tasks[6].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 6438 is on the cited page but not in the quote
- **warn** `tasks[6].results[3].effect:se` number_on_page_not_in_quote: se = 0.0073 is on the cited page but not in the quote
- **warn** `tasks[6].results[5].effect:n_obs` n_not_in_quote: n_obs = 6438 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[6].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 6438 is on the cited page but not in the quote
- **warn** `tasks[6].results[6].effect:se` number_on_page_not_in_quote: se = 0.0018 is on the cited page but not in the quote
- **warn** `tasks[6].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 6438 is on the cited page but not in the quote
- **warn** `tasks[6].results[7].effect:se` number_on_page_not_in_quote: se = 0.0019 is on the cited page but not in the quote
- **warn** `tasks[6].results[9].effect:n_obs` n_not_in_quote: n_obs = 6438 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[6].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 6438 is on the cited page but not in the quote
- **warn** `tasks[6].results[10].effect:se` number_on_page_not_in_quote: se = 0.0074 is on the cited page but not in the quote
- **warn** `tasks[6].results[12].effect:n_obs` n_not_in_quote: n_obs = 6438 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[6].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 6438 is on the cited page but not in the quote
- **warn** `tasks[6].results[13].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[6].results[15].effect:n_obs` n_not_in_quote: n_obs = 6440 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[6].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 6440 is on the cited page but not in the quote
- **warn** `tasks[6].results[16].effect:se` number_on_page_not_in_quote: se = 0.34 is on the cited page but not in the quote
- **warn** `tasks[6].results[18].effect:n_obs` n_not_in_quote: n_obs = 6438 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[6].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 6438 is on the cited page but not in the quote
- **warn** `tasks[6].results[19].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- **warn** `tasks[6].results[21].effect:n_obs` n_not_in_quote: n_obs = 6440 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[6].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 6440 is on the cited page but not in the quote
- **warn** `tasks[6].results[22].effect:se` number_on_page_not_in_quote: se = 16.0 is on the cited page but not in the quote
- **warn** `tasks[6].results[24].effect:n_obs` n_not_in_quote: n_obs = 6438 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[6].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 6438 is on the cited page but not in the quote
- **warn** `tasks[6].results[25].effect:se` number_on_page_not_in_quote: se = 0.62 is on the cited page but not in the quote
- **warn** `tasks[6].results[27].effect:n_obs` n_not_in_quote: n_obs = 6438 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[6].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 6438 is on the cited page but not in the quote
- **warn** `tasks[6].results[28].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[6].results[30].effect:n_obs` n_not_in_quote: n_obs = 6438 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[6].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 6438 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 7 of 7 aligned (7 in r2); arms 2 of 2; outcomes 41 of 41
- estimands: 77 in both runs, 0 only here, 0 only in r2
- estimates: 122 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 28/28, arms 112/112
- design cells over 0 runs and the primary: 147 agree, 6 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'quasi_experiment' by 2 of 3 readings; also online_rct (1)
- `study.identification_strategy`: 3 readings, no majority: regression_adjustment (1), pre_post (1), random_assignment (1)
- `study.unit_of_analysis`: 'other' by 2 of 3 readings; also individual (1)
- `study.incentivized`: 'yes' by 2 of 3 readings; also no (1)
- `tasks[4].soc_major_group`: None by 2 of 3 readings; also not_applicable (1)
- `tasks[5].soc_major_group`: None by 2 of 3 readings; also not_applicable (1)
- `tasks[6].soc_major_group`: None by 2 of 3 readings; also not_applicable (1)
