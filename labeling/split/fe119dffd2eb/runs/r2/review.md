# Split extraction, a trial — Whose voice counts? The role of large language models in public commenting (fe119dffd2eb)

Four passes run 2026-11-17 06:25 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 99,553 input and 78,420 output tokens, about $1.14. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Public commenting on a proposed policy | Participants read about a proposed environmental rule (the 2019 Repeal of the Clean Power Plan) and wrote a mock comment in response. Evaluators later rated the submitted comments. | 386 participants recruited online using Prolific, varying in educational backgrounds. | p. 2 ✓ “We developed a survey experiment that tasked participants from a range of educational backgrounds to read about a proposed environmental rule and write a mock comment in response.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Read the policy document and submit a mock comment without the aid of LLMs. | Participants assigned to complete the task without access to AI tools. | 193 | p. 4 ✓ “half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” | p. 4 ✓ “the control group was asked to submit a comment without the help of generative AI.” |
| T1 | T1 |  |  | Treatment group | Access to ChatGPT to support the reading and writing process. | Participants assigned to use ChatGPT to summarize the document and draft a comment. | 193 | p. 4 ✓ “half of the participants (N = 193) having access to ChatGPT” | p. 4 ✓ “Participants in the treatment group were instructed to use ChatGPT, a popular and publicly available LLM developed by OpenAI, to support the reading and writing process” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Self-reported comprehension | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | Self-reported response to survey question about how well they understood the policy | p. 6 ✓ “In this sample, we compared responses to the question "How well did you understand the policy document you read?"” |
| O2 | Self-reported ease of writing | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | Self-reported response to survey question about how easy it was to write a comment | p. 7 ✓ “We also compared responses to the question, "How easy was it for you to write a comment in response to the policy document?"” |
| O3 | Inaccurate summary of proposed policy | Percentage of participants | down | performance | pass_rate | productivity_quality | worker | Human coding of open-ended responses for confused, vague, or incorrect summaries | p. 8 ✓ “We coded responses that were confused... vague... or incorrect... finding that 31.6% of comments... could not accurately summarize” |
| O4 | Comprehension challenge: Too many/unclear acronyms/abbreviations | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme” |
| O5 | Comprehension challenge: Length of policy | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme” |
| O6 | Comprehension challenge: Unfamiliarity of topic | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme” |
| O7 | Comprehension challenge: Jargon/legalese/verbiage | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme” |
| O8 | Comprehension challenge: Formatting | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme” |
| O9 | Comprehension challenge: No challenge | Percentage of comments | up | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme” |
| O10 | Writing challenge: Not understanding original policy/uninformed | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “answers to the question "What challenges, if any, did you face while writing your comment?" also revealed common themes” |
| O11 | Writing challenge: Trouble deciding opinion | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “answers to the question "What challenges, if any, did you face while writing your comment?" also revealed common themes” |
| O12 | Writing challenge: Trouble formulating opinion | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “answers to the question "What challenges, if any, did you face while writing your comment?" also revealed common themes” |
| O13 | Writing challenge: Finding evidence | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “answers to the question "What challenges, if any, did you face while writing your comment?" also revealed common themes” |
| O14 | Writing challenge: No challenges | Percentage of comments | up | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “answers to the question "What challenges, if any, did you face while writing your comment?" also revealed common themes” |
| O15 | Evaluator rating: Overall quality | 1 to 4 scale | up | performance | rating | productivity_quality | output | Scored by independent human evaluators based on a standard rubric | p. 6 ✓ “we asked our "elite" participants to rate the overall quality of the comments on a 1-4 scale.” |
| O16 | Evaluator rating: Introduction | 1 to 5 scale | up | performance | rating | productivity_quality | output | Scored by independent human evaluators based on a standard rubric | p. 6 ✓ “these questions asked participants to what degree they agreed or disagreed that the comment's introduction... met the rubrics standard” |
| O17 | Evaluator rating: Argumentation | 1 to 5 scale | up | performance | rating | productivity_quality | output | Scored by independent human evaluators based on a standard rubric | p. 6 ✓ “these questions asked participants to what degree they agreed or disagreed that the comment's introduction, argumentation... met the rubrics standard” |
| O18 | Evaluator rating: Reasoning based on evidence | 1 to 5 scale | up | performance | rating | productivity_quality | output | Scored by independent human evaluators based on a standard rubric | p. 6 ✓ “these questions asked participants to what degree they agreed or disagreed that the comment's... reasoning based on evidence... met the rubrics standard” |
| O19 | Evaluator rating: Acknowledgment of trade-offs | 1 to 5 scale | up | performance | rating | productivity_quality | output | Scored by independent human evaluators based on a standard rubric | p. 6 ✓ “these questions asked participants to what degree they agreed or disagreed that the comment's... acknowledgment of trade-offs... met the rubrics standard” |
| O20 | Evaluator rating: Conclusion | 1 to 5 scale | up | performance | rating | productivity_quality | output | Scored by independent human evaluators based on a standard rubric | p. 6 ✓ “these questions asked participants to what degree they agreed or disagreed that the comment's... conclusion met the rubrics standard” |
| O21 | AI evaluation: Overall quality | 1 to 4 scale | up | performance | rating | productivity_quality | output | Scored by ChatGPT based on the same rubric provided to human evaluators | p. 6 ✓ “we also tasked ChatGPT with reviewing the comments, giving it the same rubric that we had given the human evaluators.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Figure 1 | In T1, Treatment group versus Control group on Self-reported comprehension, for Full sample. | p. 6 ✓ “Both groups felt that they understood the policy "slightly well," with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61... compared to 2.46” |
| E2 | T1 | T1 vs C | O1 | High-educated |  | ai_vs_no_ai |  | Figure 1 | In T1, Treatment group versus Control group on Self-reported comprehension, for High-educated. | p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT” |
| E3 | T1 | T1 vs C | O1 | Low-educated |  | ai_vs_no_ai |  | Figure 1 | In T1, Treatment group versus Control group on Self-reported comprehension, for Low-educated. | p. 6 ✓ “low-educated participants with access to ChatGPT also saw marginal increases in reported comprehension scores compared to participants without access” |
| E4 | T1 | T1 vs C | O1 | High-educated versus Low-educated |  | interaction |  |  | In T1, Treatment group versus Control group on Self-reported comprehension, for High-educated versus Low-educated. | p. 7 ✓ “there was no statistically significant interaction between education and ChatGPT access.” |
| E5 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Figure 1 | In T1, Treatment group versus Control group on Self-reported ease of writing, for Full sample. | p. 7 ✓ “Participants in the treatment group reported an average response of 3.13... compared to 2.60... in the control group” |
| E6 | T1 | T1 vs C | O2 | High-educated |  | ai_vs_no_ai |  | Figure 1 | In T1, Treatment group versus Control group on Self-reported ease of writing, for High-educated. | p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25” |
| E7 | T1 | T1 vs C | O2 | Low-educated |  | ai_vs_no_ai |  | Figure 1 | In T1, Treatment group versus Control group on Self-reported ease of writing, for Low-educated. | p. 7 ✓ “while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to” |
| E8 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  |  | In T1, Treatment group versus Control group on Inaccurate summary of proposed policy, for Full sample. | p. 8 ✓ “finding that 31.6% of comments submitted by the control group... and 21.2% of those submitted by participants in the treatment group... could not accurately summarize the proposed policy” |
| E9 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 1 | In T1, Treatment group versus Control group on Comprehension challenge: Too many/unclear acronyms/abbreviations, for Full sample. | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme and counting them as shown in Table 1.” |
| E10 | T1 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 1 | In T1, Treatment group versus Control group on Comprehension challenge: Length of policy, for Full sample. | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme and counting them as shown in Table 1.” |
| E11 | T1 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 1 | In T1, Treatment group versus Control group on Comprehension challenge: Unfamiliarity of topic, for Full sample. | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme and counting them as shown in Table 1.” |
| E12 | T1 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 1 | In T1, Treatment group versus Control group on Comprehension challenge: Jargon/legalese/verbiage, for Full sample. | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme and counting them as shown in Table 1.” |
| E13 | T1 | T1 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Table 1 | In T1, Treatment group versus Control group on Comprehension challenge: Formatting, for Full sample. | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme and counting them as shown in Table 1.” |
| E14 | T1 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Table 1 | In T1, Treatment group versus Control group on Comprehension challenge: No challenge, for Full sample. | p. 8 ✓ “we asked participants, "What challenges, if any, did you face while reading the policy?," classifying responses by theme and counting them as shown in Table 1.” |
| E15 | T1 | T1 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 2 | In T1, Treatment group versus Control group on Writing challenge: Not understanding original policy/uninformed, for Full sample. | p. 8 ✓ “answers to the question "What challenges, if any, did you face while writing your comment?" also revealed common themes and patterns, as illustrated in Table 2.” |
| E16 | T1 | T1 vs C | O11 | Full sample |  | ai_vs_no_ai |  | Table 2 | In T1, Treatment group versus Control group on Writing challenge: Trouble deciding opinion, for Full sample. | p. 8 ✓ “answers to the question "What challenges, if any, did you face while writing your comment?" also revealed common themes and patterns, as illustrated in Table 2.” |
| E17 | T1 | T1 vs C | O12 | Full sample |  | ai_vs_no_ai |  | Table 2 | In T1, Treatment group versus Control group on Writing challenge: Trouble formulating opinion, for Full sample. | p. 8 ✓ “answers to the question "What challenges, if any, did you face while writing your comment?" also revealed common themes and patterns, as illustrated in Table 2.” |
| E18 | T1 | T1 vs C | O13 | Full sample |  | ai_vs_no_ai |  | Table 2 | In T1, Treatment group versus Control group on Writing challenge: Finding evidence, for Full sample. | p. 8 ✓ “answers to the question "What challenges, if any, did you face while writing your comment?" also revealed common themes and patterns, as illustrated in Table 2.” |
| E19 | T1 | T1 vs C | O14 | Full sample |  | ai_vs_no_ai |  | Table 2 | In T1, Treatment group versus Control group on Writing challenge: No challenges, for Full sample. | p. 8 ✓ “answers to the question "What challenges, if any, did you face while writing your comment?" also revealed common themes and patterns, as illustrated in Table 2.” |
| E20 | T1 | T1 vs C | O15 | Full sample |  | ai_vs_no_ai |  | Figure 2 | In T1, Treatment group versus Control group on Evaluator rating: Overall quality, for Full sample. | p. 9 ✓ “showing that access to the tool increases overall comment quality scores by approximately 1.37 units” |
| E21 | T1 | T1 vs C | O15 | High-educated |  | ai_vs_no_ai |  | Figure 2 | In T1, Treatment group versus Control group on Evaluator rating: Overall quality, for High-educated. | p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00... while those who did use ChatGPT scored significantly higher at 2.88” |
| E22 | T1 | T1 vs C | O15 | Low-educated |  | ai_vs_no_ai |  | Figure 2 | In T1, Treatment group versus Control group on Evaluator rating: Overall quality, for Low-educated. | p. 9 ✓ “participants with less than a high school education without access to ChatGPT scored an average of 1.90... whereas those who did scored 2.69.” |
| E23 | T1 | T1 vs C | O15 | High-educated versus Low-educated |  | interaction |  |  | In T1, Treatment group versus Control group on Evaluator rating: Overall quality, for High-educated versus Low-educated. | p. 9 ✓ “We also tested this relationship by interacting the educational attainment and treatment variables, finding that the effect of access to ChatGPT does not vary based on educational attainment” |
| E24 | T1 | T1 vs C | O16 | Full sample |  | ai_vs_no_ai |  |  | In T1, Treatment group versus Control group on Evaluator rating: Introduction, for Full sample. | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments' introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units” |
| E25 | T1 | T1 vs C | O17 | Full sample |  | ai_vs_no_ai |  |  | In T1, Treatment group versus Control group on Evaluator rating: Argumentation, for Full sample. | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments' introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units” |
| E26 | T1 | T1 vs C | O18 | Full sample |  | ai_vs_no_ai |  |  | In T1, Treatment group versus Control group on Evaluator rating: Reasoning based on evidence, for Full sample. | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments' introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units” |
| E27 | T1 | T1 vs C | O19 | Full sample |  | ai_vs_no_ai |  |  | In T1, Treatment group versus Control group on Evaluator rating: Acknowledgment of trade-offs, for Full sample. | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments' introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units” |
| E28 | T1 | T1 vs C | O20 | Full sample |  | ai_vs_no_ai |  |  | In T1, Treatment group versus Control group on Evaluator rating: Conclusion, for Full sample. | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments' introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units” |
| E29 | T1 | T1 vs C | O21 | Full sample |  | ai_vs_no_ai |  |  | In T1, Treatment group versus Control group on AI evaluation: Overall quality, for Full sample. | p. 10 ✓ “Comments written without AI assistance received an average score of 2.40... while those written with ChatGPT scored an average of 2.83.” |
| E30 | T1 | T1 vs C | O21 | By education level |  | interaction |  |  | In T1, Treatment group versus Control group on AI evaluation: Overall quality, for By education level. | p. 10 ✓ “interacting our treatment variable with an ordinal measure of commenter education yielded a coefficient of -0.304” |

## b. The exhibits as printed

### Table 1 (p. 8) — Table 1. Comprehension challenges reported by treatment and control group participants.

Cells found on the page: 12/12 (table_cells).

| Theme | Control group Frequency (% of comments) | Treatment group Frequency (% of comments) |
|---|---|---|
| Too many/unclear acronyms/abbreviations | 28 (14.5%) | 21 (10.8%) |
| Length of policy | 53 (27.4%) | 54 (27.9%) |
| Unfamiliarity of topic | 19 (9.8%) | 13 (6.7%) |
| Jargon/legalese/verbiage | 65 (33.6%) | 57 (29.5%) |
| Formatting | 19 (9.8%) | 15 (7.7%) |
| No challenge | 29 (15.02%) | 36 (18.6%) |

### Table 2 (p. 9) — Table 2. Writing challenges reported by treatment and control group participants.

Cells found on the page: 10/10 (table_cells).

| Theme | Control group Frequency (% of comments) | Treatment group Frequency (% of comments) |
|---|---|---|
| Not understanding original policy/uninformed | 59 (30.5%) | 34 (17.6%) |
| Trouble deciding opinion | 20 (10.3%) | 13 (6.7%) |
| Trouble formulating opinion | 44 (22.7%) | 32 (16.5%) |
| Finding evidence | 7 (3.6%) | 3 (1.5%) |
| No challenges | 53 (27.4%) | 83 (43%) |

### Figure 1 (p. 7) — Figure 1. Impact of AI on self-reported comprehension and ease of writing. Note. Based on Likert scale: 1 = Not well at all, 2 = Slightly well, 3 = Moderately well, 4 = Very well, 5 = Extremely well..

The figure presents the impact of AI on self-reported comprehension and ease of writing.

### Figure 2 (p. 10) — Figure 2. Impact of AI on evaluator ratings. Note. Based on Likert scale: 1 = Poor, 2 = Fair, 3 = Good, and 4 = Excellent.

The figure presents the impact of AI on evaluator ratings.

### Numbers stated in the text

- p. 4 ✓ “In the ﬁrst part of the study, 386 participants engaged with a real policy submitted for public comment in 2019, with half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” — Study 1 sample size and arm allocation
- p. 5 ✓ “Our sample had a nearly 50/50 split in terms of participants who had completed a high school education or less (i.e. no for-mal education, secondary education, N = 201 or 52%) and those who had completed additional schooling beyond high school (i.e. technical/community college, undergraduate de-gree, graduate degree, and PhD or equivalent, N = 185 or 48%).” — Educational background demographics of the sample
- p. 5 ✓ “Of the 386 participants in Study 1, 185 identi ﬁed as wo-men (47.9%), 188 as men (48.7%), 11 as nonbinary or third gender (2.9%), and 2 preferred not to indicate their gender (0.5%).” — Gender demographics of the sample
- p. 5 ✓ “Participants ’ ages also varied; 118 (30.5%) were 18–29 years old, 173 (44.8%) were 30 –44 years old, 73 (18.9%) were 45 –60 years old, and 16 (4.14%) were 61 years or older.” — Age demographics of the sample
- p. 5 ✓ “Sixty-four participants (16.5%) reported not having used LLMs before, 317 (82.1%) had previously used these tools, and 5 (1.29%) reported not knowing.” — Participants' prior experience using LLMs
- p. 5 ✓ “Among the 317 participants with previous experience work-ing with LLMs, 304 answered a follow-up question about whether they had used these models for reading comprehen-sion or writing.” — Follow-up question on previous LLM usage
- p. 5 ✓ “In total, 213 (70.1%) reported having used LLMs for these purposes, while 91 (29.9%) did not.” — Prior usage of LLMs for reading and writing
- p. 6 ✓ “For the second study, we recruited 43 evaluators from a top 20 Northeast US university to serve as proxies for the pol-icymakers responsible for reading and evaluating public comments.” — Sample size for Study 2
- p. 6 ✓ “In terms of educational attainment of the evaluators, 5 participants (11.6%) are currently enrolled in an undergraduate pro-gram, 15 (34.9%) have completed an undergraduate degree, 16 (37.2%) had completed some type of graduate degree (e.g. MA, MSc, MPhil, MBA), and 5 (11.6%) had received a doctoral degree.” — Educational background of the evaluators
- p. 6 ✓ “Both groups felt that they understood the policy “slightly well, ” with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61 (SD = 1.01, N = 193), compared to 2.46 (SD = 1.02, N = 193) for those in the control group (without ChatGPT).” — Self-reported understanding scores by group
- p. 6 ✓ “While the treat-ment group reported slightly higher levels of understanding compared to the control group, this difference was not stat-istically signi ﬁcant; a Wilcoxon rank-sum test revealed a p-value of 0.092.” — P-value of the difference in understanding scores
- p. 6 ✓ “Similarly, a bivariate regression model assessing the relationship between LLM access and self-reported understanding produced a coef ﬁcient of 0.155 (p = 0.135), further indicating that the treatment had no stat-istically signi ﬁcant effect on participants ’ self-reported comprehension.” — Regression coefficient for LLM access and comprehension
- p. 6 ✓ “When education was included as a control, it had a measurable and positive effect on participants ’ reported comprehension (p = 0.0134*), indicating that participants with higher levels of education were more likely to report a better ability to understand the document.” — Effect of education control on comprehension
- p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have ac-cess to ChatGPT, with average comprehension scores of 2.79 (SD = 0.97, N = 92) and 2.51 (SD = 0.97, N = 93) out of 5, respectively.” — Comprehension scores for high-educated participants
- p. 7 ✓ “Similarly, low-educated participants with access to ChatGPT also saw marginal increases in re-ported comprehension scores compared to participants without access, from 2.41 (SD = 1.06, N = 100) to 2.45 (SD = 1.03, N = 101).” — Comprehension scores for low-educated participants
- p. 7 ✓ “Participants in the treatment group reported an average response of 3.13 (SD= 1.3, N = 193) compared to 2.60 (SD= 1.16, N = 193) in the control group, and a Wilcoxon rank-sum test yielded a p-value of 4.77 × 10−5***.” — Self-reported ease of writing scores by group
- p. 7 ✓ “A bivariate linear regression with self-reported ease of writing a comment as the dependent variable and treatmentgroup assignment as the inde-pendent variable generated a coef ﬁcient of 0.53 ( p = 2.79× 10−5***), further demonstrating that ChatGPT access had a highly signiﬁcant positive effect on participants’ perceived abil-ity to write comments.” — Regression coefficient for ease of writing and treatment
- p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI, while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” — Ease of writing scores broken down by education
- p. 7 ✓ “Adding educational achievement as a control yielded a coef ﬁcient of 0.53 (p-value = 2.3 × 10−5***) for the treatment variable and a coefﬁcient of 0.049 ( p = 0.153) for education, indicating that while LLM access strongly in ﬂuenced participants ’ self-reported ease of writing, educational attainment did not have a signi ﬁcant effect.” — Regression results for ease of writing with education control
- p. 8 ✓ “We coded responses that were confused ( “idk”), vague ( “clean power plan ” or “policy draft”) or incorrect ( “Air Heater and Duct Leakage Control”), ﬁnding that 31.6% of comments submitted by the control group ( N = 61) and 21.2% of those submitted by participants in the treatment group ( N = 41) could not ac-curately summarize the proposed policy they had read.” — Percentage of inaccurate summary responses by group
- p. 8 ✓ “Approximately 10% more participants in the control group provided inaccurate responses compared to the treatment group, suggesting that access to LLMs may have enhanced participant understanding or, at the very least, increased conﬁdence in comprehending the assigned policy.” — Difference in inaccurate responses between groups
- p. 8 ✓ “The average response to the question, “How helpful was ChatGPT 3.5 in understanding the policy document? ” was 4.09 (SD = 1.04, N = 193) out of 5.0, indicating that most participants found ChatGPT to be “very helpful. ”” — Average helpfulness score for understanding the document
- p. 9 ✓ “In general, how-ever, participants reported that ChatGPT was helpful in the writing process, with the question, “How helpful was ChatGPT 3.5 in drafting the comment(s)?), ” receiving an average score of 4.15 (SD = 1.18, N = 193) out of 5.0, with 5 indicating “extremely helpful. ”” — Average helpfulness score for drafting comments
- p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT ’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” — Estimated increase in overall comment quality score
- p. 9 ✓ “On aver-age, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” — Average score increase for specific comment qualities
- p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored signi ﬁ-cantly higher at 2.88 (SD = 1.08, N = 53).” — Comment quality scores for high-educated participants
- p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69 (SD = 1.12, N = 69).” — Comment quality scores for low-educated participants
- p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an aver-age of 2.83 (SD = 0.65, N = 122).” — Average ChatGPT evaluation scores of comments
- p. 10 ✓ “As with the human eva-luations, access to ChatGPT was a signi ﬁcant predictor of overall quality ( p = 2.53 × 10−7***) whereas participant education had no signiﬁcant effect.” — P-value for ChatGPT evaluation of overall quality
- p. 10 ✓ “Additionally, interacting our treatment variable with an ordinal measure of commenter education yielded a coef ﬁcient of −0.304 ( p = 0.018*), suggesting that the positive effect of ChatGPT access on comment quality is signi ﬁcantly larger for Figure 2. Impact of AI on evaluator ratings. Note” — Interaction coefficient of treatment and education on comment quality

## c. The estimates mapped to the estimands

### E1 — In T1, Treatment group versus Control group on Self-reported comprehension, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | Difference in means | 193 | 2.46 | 1.02 | 193 | 2.61 | 1.01 |  |  |  | mean_difference |  |  |  | 0.092 |  |  |  | p. 6 ✓ “Both groups felt that they understood the policy “slightly well, ” with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61 (SD = 1.01, N = 193), compared to 2.46 (SD = 1.02, N = 193) for those in the control group (without ChatGPT).” |  |
| E1_2 | supporting | text | Bivariate regression model |  |  |  |  |  |  |  | 0.155 | 0.155 | regression_coefficient |  |  |  | 0.135 |  |  |  | p. 6 ✓ “Similarly, a bivariate regression model assessing the relationship between LLM access and self-reported understanding produced a coef ﬁcient of 0.155 (p = 0.135)...” |  |

*Why E1_1 is the main estimate:* The primary estimate of the raw difference in comprehension.

### E2 — In T1, Treatment group versus Control group on Self-reported comprehension, for High-educated.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | Difference in means for high-educated participants | 93 | 2.51 | 0.97 | 92 | 2.79 | 0.97 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have ac-cess to ChatGPT, with average comprehension scores of 2.79 (SD = 0.97, N = 92) and 2.51 (SD = 0.97, N = 93) out of 5, respectively.” |  |

*Why E2_1 is the main estimate:* The only estimate for this subgroup.

### E3 — In T1, Treatment group versus Control group on Self-reported comprehension, for Low-educated.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | Difference in means for low-educated participants | 100 | 2.41 | 1.06 | 101 | 2.45 | 1.03 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Similarly, low-educated participants with access to ChatGPT also saw marginal increases in re-ported comprehension scores compared to participants without access, from 2.41 (SD = 1.06, N = 100) to 2.45 (SD = 1.03, N = 101).” |  |

*Why E3_1 is the main estimate:* The only estimate for this subgroup.

### E4 — In T1, Treatment group versus Control group on Self-reported comprehension, for High-educated versus Low-educated.

*No estimate mapped.*

### E5 — In T1, Treatment group versus Control group on Self-reported ease of writing, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | text | Difference in means | 193 | 2.6 | 1.16 | 193 | 3.13 | 1.3 |  |  |  | mean_difference |  |  |  |  | 4.77 × 10−5*** |  |  | p. 7 ✓ “Participants in the treatment group reported an average response of 3.13 (SD= 1.3, N = 193) compared to 2.60 (SD= 1.16, N = 193) in the control group, and a Wilcoxon rank-sum test yielded a p-value of 4.77 × 10−5***.” |  |
| E5_2 | supporting | text | Bivariate linear regression |  |  |  |  |  |  |  | 0.53 | 0.53 | regression_coefficient |  |  |  |  | 2.79× 10−5*** |  |  | p. 7 ✓ “A bivariate linear regression with self-reported ease of writing a comment as the dependent variable and treatmentgroup assignment as the inde-pendent variable generated a coef ﬁcient of 0.53 ( p = 2.79× 10−5***)...” |  |
| E5_3 | robustness | text | Linear regression with education control |  |  |  |  |  |  |  | 0.53 | 0.53 | regression_coefficient |  |  |  |  | 2.3 × 10−5*** |  |  | p. 7 ✓ “Adding educational achievement as a control yielded a coef ﬁcient of 0.53 (p-value = 2.3 × 10−5***) for the treatment variable...” |  |

*Why E5_1 is the main estimate:* The primary estimate of the raw difference in ease of writing.

### E6 — In T1, Treatment group versus Control group on Self-reported ease of writing, for High-educated.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | text | Difference in means for high-educated participants | 93 | 2.62 | 1.11 | 92 | 3.25 | 1.27 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI...” |  |

*Why E6_1 is the main estimate:* The only estimate for this subgroup.

### E7 — In T1, Treatment group versus Control group on Self-reported ease of writing, for Low-educated.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | Difference in means for low-educated participants | 100 | 2.58 | 1.21 | 101 | 3.02 | 1.33 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “...while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” |  |

*Why E7_1 is the main estimate:* The only estimate for this subgroup.

### E8 — In T1, Treatment group versus Control group on Inaccurate summary of proposed policy, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | Difference in percentages | 61 | 31.6 |  | 41 | 21.2 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “We coded responses that were confused ( “idk”), vague ( “clean power plan ” or “policy draft”) or incorrect ( “Air Heater and Duct Leakage Control”), ﬁnding that 31.6% of comments submitted by the control group ( N = 61) and 21.2% of those submitted by participants in the treatment group ( N = 41) could not ac-curately summarize the proposed policy they had read.” |  |
| E8_2 | supporting | text | Raw difference in percentages |  |  |  |  |  |  |  | 10 | 10 | other |  |  |  |  |  |  |  | p. 8 ✓ “Approximately 10% more participants in the control group provided inaccurate responses compared to the treatment group...” |  |

*Why E8_1 is the main estimate:* The primary estimate for this outcome.

### E9 — In T1, Treatment group versus Control group on Comprehension challenge: Too many/unclear acronyms/abbreviations, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 1, col Treatment group Frequency (% of comments), row Too many/unclear acronyms/abbreviations | Unadjusted percentages |  | 14.5 |  |  | 10.8 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “28 (14.5%) \| 21 (10.8%)” |  |

*Why E9_1 is the main estimate:* Reported in the main text table.

### E10 — In T1, Treatment group versus Control group on Comprehension challenge: Length of policy, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 1, col Treatment group Frequency (% of comments), row Length of policy | Unadjusted percentages |  | 27.4 |  |  | 27.9 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “53 (27.4%) \| 54 (27.9%)” |  |

*Why E10_1 is the main estimate:* Reported in the main text table.

### E11 — In T1, Treatment group versus Control group on Comprehension challenge: Unfamiliarity of topic, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 1, col Treatment group Frequency (% of comments), row Unfamiliarity of topic | Unadjusted percentages |  | 9.8 |  |  | 6.7 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “19 (9.8%) \| 13 (6.7%)” |  |

*Why E11_1 is the main estimate:* Reported in the main text table.

### E12 — In T1, Treatment group versus Control group on Comprehension challenge: Jargon/legalese/verbiage, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 1, col Treatment group Frequency (% of comments), row Jargon/legalese/verbiage | Unadjusted percentages |  | 33.6 |  |  | 29.5 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “65 (33.6%) \| 57 (29.5%)” |  |

*Why E12_1 is the main estimate:* Reported in the main text table.

### E13 — In T1, Treatment group versus Control group on Comprehension challenge: Formatting, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 1, col Treatment group Frequency (% of comments), row Formatting | Unadjusted percentages |  | 9.8 |  |  | 7.7 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “19 (9.8%) \| 15 (7.7%)” |  |

*Why E13_1 is the main estimate:* Reported in the main text table.

### E14 — In T1, Treatment group versus Control group on Comprehension challenge: No challenge, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 1, col Treatment group Frequency (% of comments), row No challenge | Unadjusted percentages |  | 15.02 |  |  | 18.6 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “29 (15.02%) \| 36 (18.6%)” |  |

*Why E14_1 is the main estimate:* Reported in the main text table.

### E15 — In T1, Treatment group versus Control group on Writing challenge: Not understanding original policy/uninformed, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 2, col Treatment group Frequency (% of comments), row Not understanding original policy/uninformed | Unadjusted percentages |  | 30.5 |  |  | 17.6 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 9 ✓ “59 (30.5%) \| 34 (17.6%)” |  |

*Why E15_1 is the main estimate:* Reported in the main text table.

### E16 — In T1, Treatment group versus Control group on Writing challenge: Trouble deciding opinion, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 2, col Treatment group Frequency (% of comments), row Trouble deciding opinion | Unadjusted percentages |  | 10.3 |  |  | 6.7 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 9 ✓ “20 (10.3%) \| 13 (6.7%)” |  |

*Why E16_1 is the main estimate:* Reported in the main text table.

### E17 — In T1, Treatment group versus Control group on Writing challenge: Trouble formulating opinion, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 2, col Treatment group Frequency (% of comments), row Trouble formulating opinion | Unadjusted percentages |  | 22.7 |  |  | 16.5 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 9 ✓ “44 (22.7%) \| 32 (16.5%)” |  |

*Why E17_1 is the main estimate:* Reported in the main text table.

### E18 — In T1, Treatment group versus Control group on Writing challenge: Finding evidence, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 2, col Treatment group Frequency (% of comments), row Finding evidence | Unadjusted percentages |  | 3.6 |  |  | 1.5 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 9 ✗ “7 (3.6%) \| 3 (1.5%)” |  |

*Why E18_1 is the main estimate:* Reported in the main text table.

### E19 — In T1, Treatment group versus Control group on Writing challenge: No challenges, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table 2, col Treatment group Frequency (% of comments), row No challenges | Unadjusted percentages |  | 27.4 |  |  | 43.0 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 9 ✓ “53 (27.4%) \| 83 (43%)” |  |

*Why E19_1 is the main estimate:* Reported in the main text table.

### E20 — In T1, Treatment group versus Control group on Evaluator rating: Overall quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | text | Bivariate cumulative link mixed model |  |  |  |  |  |  |  | 1.37 | 1.37 | mean_difference |  |  |  |  |  |  |  | p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT ’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” |  |
| E20_2 | supporting | text | Bivariate cumulative link mixed model |  |  |  |  |  |  |  | 45.83 | 45.83 | percent_change |  |  |  |  |  |  |  | p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT ’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” |  |

*Why E20_1 is the main estimate:* The primary estimate for overall quality impact.

### E21 — In T1, Treatment group versus Control group on Evaluator rating: Overall quality, for High-educated.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | text | Difference in means for high-educated participants | 53 | 2.0 | 1.17 | 53 | 2.88 | 1.08 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored signi ﬁ-cantly higher at 2.88 (SD = 1.08, N = 53).” |  |

*Why E21_1 is the main estimate:* The only estimate for this subgroup.

### E22 — In T1, Treatment group versus Control group on Evaluator rating: Overall quality, for Low-educated.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | text | Difference in means for low-educated participants | 66 | 1.9 | 1.09 | 69 | 2.69 | 1.12 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69 (SD = 1.12, N = 69).” |  |

*Why E22_1 is the main estimate:* The only estimate for this subgroup.

### E23 — In T1, Treatment group versus Control group on Evaluator rating: Overall quality, for High-educated versus Low-educated.

*No estimate mapped.*

### E24 — In T1, Treatment group versus Control group on Evaluator rating: Introduction, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | text | Difference in means |  |  |  |  |  |  |  | 1.12 | 1.12 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 9 ✓ “On aver-age, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why E24_1 is the main estimate:* The only estimate for this outcome.

### E25 — In T1, Treatment group versus Control group on Evaluator rating: Argumentation, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | text | Difference in means |  |  |  |  |  |  |  | 1.25 | 1.25 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 9 ✓ “On aver-age, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why E25_1 is the main estimate:* The only estimate for this outcome.

### E26 — In T1, Treatment group versus Control group on Evaluator rating: Reasoning based on evidence, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | text | Difference in means |  |  |  |  |  |  |  | 1.21 | 1.21 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 9 ✓ “On aver-age, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why E26_1 is the main estimate:* The only estimate for this outcome.

### E27 — In T1, Treatment group versus Control group on Evaluator rating: Acknowledgment of trade-offs, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | text | Difference in means |  |  |  |  |  |  |  | 1.44 | 1.44 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 9 ✓ “On aver-age, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why E27_1 is the main estimate:* The only estimate for this outcome.

### E28 — In T1, Treatment group versus Control group on Evaluator rating: Conclusion, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | text | Difference in means |  |  |  |  |  |  |  | 1.34 | 1.34 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 9 ✓ “On aver-age, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why E28_1 is the main estimate:* The only estimate for this outcome.

### E29 — In T1, Treatment group versus Control group on AI evaluation: Overall quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | text | Difference in means | 119 | 2.4 | 0.48 | 122 | 2.83 | 0.65 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an aver-age of 2.83 (SD = 0.65, N = 122).” |  |
| E29_2 | supporting | text | Regression or test for overall quality |  |  |  |  |  |  |  |  |  | other |  |  |  |  | 2.53 × 10−7*** |  |  | p. 10 ✓ “As with the human eva-luations, access to ChatGPT was a signi ﬁcant predictor of overall quality ( p = 2.53 × 10−7***) whereas participant education had no signiﬁcant effect.” |  |

*Why E29_1 is the main estimate:* The primary estimate for AI evaluation overall quality.

### E30 — In T1, Treatment group versus Control group on AI evaluation: Overall quality, for By education level.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | text | Interaction term in regression |  |  |  |  |  |  |  | -0.304 | -0.304 | interaction |  |  |  |  | 0.018* |  |  | p. 10 ✓ “Additionally, interacting our treatment variable with an ordinal measure of commenter education yielded a coef ﬁcient of −0.304 ( p = 0.018*)...” |  |

*Why E30_1 is the main estimate:* The only estimate for this interaction.

### Estimands without a number

- E4: Interaction reported as not significant without providing the test statistic or coefficient.
- E23: Interaction reported as not significant without providing the coefficient.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 386 (p. 4 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "inequality" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study consists of two phases: Study 1 measures participants writing comments, and Study 2 measures elite evaluators rating those comments. The main unit of analysis for AI treatment is Study 1." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Public commenting on a proposed policy" |
| task_label | "persuasion_negotiation" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Study 2 evaluates the comments generated in Study 1 using a different set of 43 human evaluators (acting as proxies for policymakers) as well as ChatGPT." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "participants from a range of educational backgrounds" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 193 (p. 4 ✓) |
| arm_description | "Read the policy document and submit a mock comment without the aid of LLMs." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "participants from a range of educational backgrounds" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 193 (p. 4 ✓) |
| arm_description | "Access to ChatGPT to support the reading and writing process." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 62 result row(s) (28 reference-arm rows, 56 marked main). Quotes found: 134/134.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Self-reported comprehension | Full sample |  | reference | ✓ | 193 | 2.46 | 1.02 |  |  |  | text |
| T1 | T1 | C | Self-reported comprehension | Full sample |  | main | ✓ | 193 | 2.61 | 1.01 |  |  | 0.092 | text |
| T1 | T1 | C | Self-reported comprehension | Full sample |  | supporting |  |  |  |  | 0.155 |  | 0.135 | text |
| T1 | C |  | Self-reported comprehension | High-educated |  | reference | ✓ | 93 | 2.51 | 0.97 |  |  |  | text |
| T1 | T1 | C | Self-reported comprehension | High-educated |  | main | ✓ | 92 | 2.79 | 0.97 |  |  |  | text |
| T1 | C |  | Self-reported comprehension | Low-educated |  | reference | ✓ | 100 | 2.41 | 1.06 |  |  |  | text |
| T1 | T1 | C | Self-reported comprehension | Low-educated |  | main | ✓ | 101 | 2.45 | 1.03 |  |  |  | text |
| T1 | C |  | Self-reported ease of writing | Full sample |  | reference | ✓ | 193 | 2.6 | 1.16 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing | Full sample |  | main | ✓ | 193 | 3.13 | 1.3 |  |  | 4.77 × 10−5*** | text |
| T1 | T1 | C | Self-reported ease of writing | Full sample |  | supporting |  |  |  |  | 0.53 |  | 2.79× 10−5*** | text |
| T1 | T1 | C | Self-reported ease of writing | Full sample |  | robustness |  |  |  |  | 0.53 |  | 2.3 × 10−5*** | text |
| T1 | C |  | Self-reported ease of writing | High-educated |  | reference | ✓ | 93 | 2.62 | 1.11 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing | High-educated |  | main | ✓ | 92 | 3.25 | 1.27 |  |  |  | text |
| T1 | C |  | Self-reported ease of writing | Low-educated |  | reference | ✓ | 100 | 2.58 | 1.21 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing | Low-educated |  | main | ✓ | 101 | 3.02 | 1.33 |  |  |  | text |
| T1 | C |  | Inaccurate summary of proposed policy | Full sample |  | reference | ✓ | 61 | 31.6 |  |  |  |  | text |
| T1 | T1 | C | Inaccurate summary of proposed policy | Full sample |  | main | ✓ | 41 | 21.2 |  |  |  |  | text |
| T1 | T1 | C | Inaccurate summary of proposed policy | Full sample |  | supporting |  |  |  |  | 10 |  |  | text |
| T1 | C |  | Comprehension challenge: Too many/unclear acronyms/abbreviations | Full sample |  | reference | ✓ |  | 14.5 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Too many/unclear acronyms/abbreviations |
| T1 | T1 | C | Comprehension challenge: Too many/unclear acronyms/abbreviations | Full sample |  | main | ✓ |  | 10.8 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Too many/unclear acronyms/abbreviations |
| T1 | C |  | Comprehension challenge: Length of policy | Full sample |  | reference | ✓ |  | 27.4 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Length of policy |
| T1 | T1 | C | Comprehension challenge: Length of policy | Full sample |  | main | ✓ |  | 27.9 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Length of policy |
| T1 | C |  | Comprehension challenge: Unfamiliarity of topic | Full sample |  | reference | ✓ |  | 9.8 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Unfamiliarity of topic |
| T1 | T1 | C | Comprehension challenge: Unfamiliarity of topic | Full sample |  | main | ✓ |  | 6.7 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Unfamiliarity of topic |
| T1 | C |  | Comprehension challenge: Jargon/legalese/verbiage | Full sample |  | reference | ✓ |  | 33.6 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Jargon/legalese/verbiage |
| T1 | T1 | C | Comprehension challenge: Jargon/legalese/verbiage | Full sample |  | main | ✓ |  | 29.5 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Jargon/legalese/verbiage |
| T1 | C |  | Comprehension challenge: Formatting | Full sample |  | reference | ✓ |  | 9.8 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Formatting |
| T1 | T1 | C | Comprehension challenge: Formatting | Full sample |  | main | ✓ |  | 7.7 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Formatting |
| T1 | C |  | Comprehension challenge: No challenge | Full sample |  | reference | ✓ |  | 15.02 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row No challenge |
| T1 | T1 | C | Comprehension challenge: No challenge | Full sample |  | main | ✓ |  | 18.6 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row No challenge |
| T1 | C |  | Writing challenge: Not understanding original policy/uninformed | Full sample |  | reference | ✓ |  | 30.5 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Not understanding original policy/uninformed |
| T1 | T1 | C | Writing challenge: Not understanding original policy/uninformed | Full sample |  | main | ✓ |  | 17.6 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Not understanding original policy/uninformed |
| T1 | C |  | Writing challenge: Trouble deciding opinion | Full sample |  | reference | ✓ |  | 10.3 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble deciding opinion |
| T1 | T1 | C | Writing challenge: Trouble deciding opinion | Full sample |  | main | ✓ |  | 6.7 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble deciding opinion |
| T1 | C |  | Writing challenge: Trouble formulating opinion | Full sample |  | reference | ✓ |  | 22.7 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble formulating opinion |
| T1 | T1 | C | Writing challenge: Trouble formulating opinion | Full sample |  | main | ✓ |  | 16.5 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble formulating opinion |
| T1 | C |  | Writing challenge: Finding evidence | Full sample |  | reference | ✓ |  | 3.6 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Finding evidence |
| T1 | T1 | C | Writing challenge: Finding evidence | Full sample |  | main | ✓ |  | 1.5 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Finding evidence |
| T1 | C |  | Writing challenge: No challenges | Full sample |  | reference | ✓ |  | 27.4 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row No challenges |
| T1 | T1 | C | Writing challenge: No challenges | Full sample |  | main | ✓ |  | 43.0 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row No challenges |
| T1 | C |  | Evaluator rating: Overall quality | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Evaluator rating: Overall quality | Full sample |  | main | ✓ |  |  |  | 1.37 |  |  | text |
| T1 | T1 | C | Evaluator rating: Overall quality | Full sample |  | supporting |  |  |  |  | 45.83 |  |  | text |
| T1 | C |  | Evaluator rating: Overall quality | High-educated |  | reference | ✓ | 53 | 2.0 | 1.17 |  |  |  | text |
| T1 | T1 | C | Evaluator rating: Overall quality | High-educated |  | main | ✓ | 53 | 2.88 | 1.08 |  |  |  | text |
| T1 | C |  | Evaluator rating: Overall quality | Low-educated |  | reference | ✓ | 66 | 1.9 | 1.09 |  |  |  | text |
| T1 | T1 | C | Evaluator rating: Overall quality | Low-educated |  | main | ✓ | 69 | 2.69 | 1.12 |  |  |  | text |
| T1 | C |  | Evaluator rating: Introduction | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Evaluator rating: Introduction | Full sample |  | main | ✓ |  |  |  | 1.12 |  | < 0.001 | text |
| T1 | C |  | Evaluator rating: Argumentation | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Evaluator rating: Argumentation | Full sample |  | main | ✓ |  |  |  | 1.25 |  | < 0.001 | text |
| T1 | C |  | Evaluator rating: Reasoning based on evidence | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Evaluator rating: Reasoning based on evidence | Full sample |  | main | ✓ |  |  |  | 1.21 |  | < 0.001 | text |
| T1 | C |  | Evaluator rating: Acknowledgment of trade-offs | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Evaluator rating: Acknowledgment of trade-offs | Full sample |  | main | ✓ |  |  |  | 1.44 |  | < 0.001 | text |
| T1 | C |  | Evaluator rating: Conclusion | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Evaluator rating: Conclusion | Full sample |  | main | ✓ |  |  |  | 1.34 |  | < 0.001 | text |
| T1 | C |  | AI evaluation: Overall quality | Full sample |  | reference | ✓ | 119 | 2.4 | 0.48 |  |  |  | text |
| T1 | T1 | C | AI evaluation: Overall quality | Full sample |  | main | ✓ | 122 | 2.83 | 0.65 |  |  |  | text |
| T1 | T1 | C | AI evaluation: Overall quality | Full sample |  | supporting |  |  |  |  |  |  | 2.53 × 10−7*** | text |
| T1 | C |  | AI evaluation: Overall quality | By education level |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | AI evaluation: Overall quality | By education level |  | main | ✓ |  |  |  | -0.304 |  | 0.018* | text |

### Checks: 0 failing, 4 warnings

- **warn** `tasks[0].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 0.092 is on the cited page but not in the quote
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “Control group Frequency (% of comments)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Control group Frequency (% of comments)” of Table 2 is never cited although the panel is in use
- **warn** `estimates[E5_3]` duplicate_estimate: same numbers as E5_2 under estimand E5
