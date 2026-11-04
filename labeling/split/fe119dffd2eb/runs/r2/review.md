# Split extraction, a trial — Whose voice counts? The role of large language models in public commenting (fe119dffd2eb)

Four passes run 2026-11-04 05:55 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 38,957 input and 6,148 output tokens, about $0.15. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Mock public comment drafting | Participants read a proposed environmental rule and wrote a mock comment in response. | 386 online participants | p. 2 ✓ “We developed a survey experiment that tasked participants from a range of educational backgrounds to read about a proposed environmental rule and write a mock comment in response.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Read the policy and drafted a comment without the aid of LLMs. | Online participants | 193 | p. 4 ✓ “with half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” | p. 2 ✓ “while the other half completed the same task without the aid of LLMs.” |
| T1 | T1 |  |  | Treatment group | Instructed to use ChatGPT to summarize the document, ask follow-up questions, and help draft a comment. | Online participants | 193 | p. 4 ✓ “with half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” | p. 2 ✓ “Half of our sample used an LLM to understand the policy and write a comment in response” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_comprehension | Self-reported understanding of the policy document | 1-5 Likert scale | up | subjective |  | secondary_outcome | worker | Survey question | p. 6 ✓ “In this sample, we compared responses to the question 'How well did you understand the policy document you read?'” |
| out_ease | Self-reported ease of writing a comment | 1-5 Likert scale | up | subjective |  | secondary_outcome | worker | Survey question | p. 7 ✓ “We also compared responses to the question, 'How easy was it for you to write a comment in response to the policy document?'” |
| out_inaccurate | Inability to accurately summarize the proposed policy | Percentage of comments | down | performance | error_count | productivity_quality | worker | Coding of open-ended responses about main policies | p. 8 ✓ “We coded responses that were confused ('idk'), vague ('clean power plan' or 'policy draft') or incorrect... finding that 31.6% of comments submitted by the control group... could not accurately summarize the proposed policy” |
| out_comp_chal_acronyms | Comprehension challenge: Too many/unclear acronyms/abbreviations | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| out_comp_chal_length | Comprehension challenge: Length of policy | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| out_comp_chal_unfamiliar | Comprehension challenge: Unfamiliarity of topic | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| out_comp_chal_jargon | Comprehension challenge: Jargon/legalese/verbiage | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| out_comp_chal_formatting | Comprehension challenge: Formatting | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| out_comp_chal_none | Comprehension challenge: No challenge | Percentage of comments | up | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| out_write_chal_uninformed | Writing challenge: Not understanding original policy/uninformed | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “When it came to writing the mock comments, answers to the question 'What challenges, if any, did you face while writing your comment?' also revealed common themes and patterns, as illustrated in Table 2.” |
| out_write_chal_opinion_decide | Writing challenge: Trouble deciding opinion | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “When it came to writing the mock comments, answers to the question 'What challenges, if any, did you face while writing your comment?' also revealed common themes and patterns, as illustrated in Table 2.” |
| out_write_chal_opinion_formulate | Writing challenge: Trouble formulating opinion | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “When it came to writing the mock comments, answers to the question 'What challenges, if any, did you face while writing your comment?' also revealed common themes and patterns, as illustrated in Table 2.” |
| out_write_chal_evidence | Writing challenge: Finding evidence | Percentage of comments | down | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “When it came to writing the mock comments, answers to the question 'What challenges, if any, did you face while writing your comment?' also revealed common themes and patterns, as illustrated in Table 2.” |
| out_write_chal_none | Writing challenge: No challenges | Percentage of comments | up | subjective |  | secondary_outcome | worker | Thematic coding of open-ended survey responses | p. 8 ✓ “When it came to writing the mock comments, answers to the question 'What challenges, if any, did you face while writing your comment?' also revealed common themes and patterns, as illustrated in Table 2.” |
| out_quality_human | Overall comment quality (human evaluation) | 1-4 Likert scale | up | performance | rating | productivity_quality | output | Human evaluators rated overall quality using a standard rubric | p. 6 ✓ “Using the same rubric that was provided to comment-writers in Study 1, we asked our 'elite' participants to rate the overall quality of the comments on a 1–4 scale.” |
| out_intro_human | Quality of the comment's introduction (human evaluation) | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Human evaluators rated quality using a standard rubric | p. 6 ✓ “These questions asked participants to what degree they agreed or disagreed that the comment’s introduction, argumentation, reasoning based on evidence, acknowledgment of trade-offs, and conclusion met the rubrics standard of a 'strong' comment.” |
| out_arg_human | Quality of argumentation (human evaluation) | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Human evaluators rated quality using a standard rubric | p. 6 ✓ “These questions asked participants to what degree they agreed or disagreed that the comment’s introduction, argumentation, reasoning based on evidence, acknowledgment of trade-offs, and conclusion met the rubrics standard of a 'strong' comment.” |
| out_evidence_human | Reasoning based on evidence (human evaluation) | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Human evaluators rated quality using a standard rubric | p. 6 ✓ “These questions asked participants to what degree they agreed or disagreed that the comment’s introduction, argumentation, reasoning based on evidence, acknowledgment of trade-offs, and conclusion met the rubrics standard of a 'strong' comment.” |
| out_tradeoffs_human | Acknowledgment of trade-offs (human evaluation) | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Human evaluators rated quality using a standard rubric | p. 6 ✓ “These questions asked participants to what degree they agreed or disagreed that the comment’s introduction, argumentation, reasoning based on evidence, acknowledgment of trade-offs, and conclusion met the rubrics standard of a 'strong' comment.” |
| out_conclusion_human | Quality of the conclusion (human evaluation) | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Human evaluators rated quality using a standard rubric | p. 6 ✓ “These questions asked participants to what degree they agreed or disagreed that the comment’s introduction, argumentation, reasoning based on evidence, acknowledgment of trade-offs, and conclusion met the rubrics standard of a 'strong' comment.” |
| out_quality_ai | Overall comment quality (AI evaluation) | 1-4 Likert scale | up | performance | rating | productivity_quality | output | ChatGPT evaluated overall quality using the same rubric as human reviewers | p. 6 ✓ “By way of comparison, we also tasked ChatGPT with reviewing the comments, giving it the same rubric that we had given the human evaluators.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_comp_full | T1 | T1 vs C | out_comprehension | Full sample |  | ai_vs_no_ai | itt |  | In task 1, Treatment group versus Control group on Self-reported understanding of the policy document, for Full sample. | p. 6 ✓ “Both groups felt that they understood the policy 'slightly well,' with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61... compared to 2.46” |
| est_comp_high_ed | T1 | T1 vs C | out_comprehension | High-educated participants |  | ai_vs_no_ai | itt | Figure 1 | In task 1, Treatment group versus Control group on Self-reported understanding of the policy document, for High-educated participants. | p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT” |
| est_comp_low_ed | T1 | T1 vs C | out_comprehension | Low-educated participants |  | ai_vs_no_ai | itt | Figure 1 | In task 1, Treatment group versus Control group on Self-reported understanding of the policy document, for Low-educated participants. | p. 6 ✓ “Similarly, low-educated participants with access to ChatGPT also saw marginal increases in reported comprehension scores compared to participants without access” |
| est_comp_interaction | T1 | T1 vs C | out_comprehension | Interaction: Educational attainment |  | interaction | itt |  | In task 1, Treatment group versus Control group on Self-reported understanding of the policy document, for Interaction: Educational attainment. | p. 7 ✓ “While these descriptive findings suggest that AI access may have assisted comprehension for both experimental groups, there was no statistically significant interaction between education and ChatGPT access.” |
| est_ease_full | T1 | T1 vs C | out_ease | Full sample |  | ai_vs_no_ai | itt |  | In task 1, Treatment group versus Control group on Self-reported ease of writing a comment, for Full sample. | p. 7 ✓ “Participants in the treatment group reported an average response of 3.13 (SD= 1.3, N = 193) compared to 2.60 (SD= 1.16, N = 193) in the control group” |
| est_ease_high_ed | T1 | T1 vs C | out_ease | High-educated participants |  | ai_vs_no_ai | itt | Figure 1 | In task 1, Treatment group versus Control group on Self-reported ease of writing a comment, for High-educated participants. | p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI” |
| est_ease_low_ed | T1 | T1 vs C | out_ease | Low-educated participants |  | ai_vs_no_ai | itt | Figure 1 | In task 1, Treatment group versus Control group on Self-reported ease of writing a comment, for Low-educated participants. | p. 7 ✓ “low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” |
| est_inacc_full | T1 | T1 vs C | out_inaccurate | Full sample |  | ai_vs_no_ai | itt |  | In task 1, Treatment group versus Control group on Inability to accurately summarize the proposed policy, for Full sample. | p. 8 ✓ “finding that 31.6% of comments submitted by the control group (N = 61) and 21.2% of those submitted by participants in the treatment group (N = 41) could not accurately summarize the proposed policy” |
| est_cchal_acronyms | T1 | T1 vs C | out_comp_chal_acronyms | Full sample |  | ai_vs_no_ai | itt | Table 1 | In task 1, Treatment group versus Control group on Comprehension challenge: Too many/unclear acronyms/abbreviations, for Full sample. | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| est_cchal_length | T1 | T1 vs C | out_comp_chal_length | Full sample |  | ai_vs_no_ai | itt | Table 1 | In task 1, Treatment group versus Control group on Comprehension challenge: Length of policy, for Full sample. | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| est_cchal_unfamiliar | T1 | T1 vs C | out_comp_chal_unfamiliar | Full sample |  | ai_vs_no_ai | itt | Table 1 | In task 1, Treatment group versus Control group on Comprehension challenge: Unfamiliarity of topic, for Full sample. | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| est_cchal_jargon | T1 | T1 vs C | out_comp_chal_jargon | Full sample |  | ai_vs_no_ai | itt | Table 1 | In task 1, Treatment group versus Control group on Comprehension challenge: Jargon/legalese/verbiage, for Full sample. | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| est_cchal_formatting | T1 | T1 vs C | out_comp_chal_formatting | Full sample |  | ai_vs_no_ai | itt | Table 1 | In task 1, Treatment group versus Control group on Comprehension challenge: Formatting, for Full sample. | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| est_cchal_none | T1 | T1 vs C | out_comp_chal_none | Full sample |  | ai_vs_no_ai | itt | Table 1 | In task 1, Treatment group versus Control group on Comprehension challenge: No challenge, for Full sample. | p. 8 ✓ “Next, we asked participants, 'What challenges, if any, did you face while reading the policy?,' classifying responses by theme and counting them as shown in Table 1.” |
| est_wchal_uninformed | T1 | T1 vs C | out_write_chal_uninformed | Full sample |  | ai_vs_no_ai | itt | Table 2 | In task 1, Treatment group versus Control group on Writing challenge: Not understanding original policy/uninformed, for Full sample. | p. 8 ✓ “When it came to writing the mock comments, answers to the question 'What challenges, if any, did you face while writing your comment?' also revealed common themes and patterns, as illustrated in Table 2.” |
| est_wchal_decide | T1 | T1 vs C | out_write_chal_opinion_decide | Full sample |  | ai_vs_no_ai | itt | Table 2 | In task 1, Treatment group versus Control group on Writing challenge: Trouble deciding opinion, for Full sample. | p. 8 ✓ “When it came to writing the mock comments, answers to the question 'What challenges, if any, did you face while writing your comment?' also revealed common themes and patterns, as illustrated in Table 2.” |
| est_wchal_formulate | T1 | T1 vs C | out_write_chal_opinion_formulate | Full sample |  | ai_vs_no_ai | itt | Table 2 | In task 1, Treatment group versus Control group on Writing challenge: Trouble formulating opinion, for Full sample. | p. 8 ✓ “When it came to writing the mock comments, answers to the question 'What challenges, if any, did you face while writing your comment?' also revealed common themes and patterns, as illustrated in Table 2.” |
| est_wchal_evidence | T1 | T1 vs C | out_write_chal_evidence | Full sample |  | ai_vs_no_ai | itt | Table 2 | In task 1, Treatment group versus Control group on Writing challenge: Finding evidence, for Full sample. | p. 8 ✓ “When it came to writing the mock comments, answers to the question 'What challenges, if any, did you face while writing your comment?' also revealed common themes and patterns, as illustrated in Table 2.” |
| est_wchal_none | T1 | T1 vs C | out_write_chal_none | Full sample |  | ai_vs_no_ai | itt | Table 2 | In task 1, Treatment group versus Control group on Writing challenge: No challenges, for Full sample. | p. 8 ✓ “When it came to writing the mock comments, answers to the question 'What challenges, if any, did you face while writing your comment?' also revealed common themes and patterns, as illustrated in Table 2.” |
| est_q_human_full | T1 | T1 vs C | out_quality_human | Full sample |  | ai_vs_no_ai | itt |  | In task 1, Treatment group versus Control group on Overall comment quality (human evaluation), for Full sample. | p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” |
| est_q_human_high_ed | T1 | T1 vs C | out_quality_human | High-educated participants |  | ai_vs_no_ai | itt | Figure 2 | In task 1, Treatment group versus Control group on Overall comment quality (human evaluation), for High-educated participants. | p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00... while those who did use ChatGPT scored significantly higher at 2.88” |
| est_q_human_low_ed | T1 | T1 vs C | out_quality_human | Low-educated participants |  | ai_vs_no_ai | itt | Figure 2 | In task 1, Treatment group versus Control group on Overall comment quality (human evaluation), for Low-educated participants. | p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90... whereas those who did scored 2.69” |
| est_q_human_interaction | T1 | T1 vs C | out_quality_human | Interaction: Educational attainment |  | interaction | itt |  | In task 1, Treatment group versus Control group on Overall comment quality (human evaluation), for Interaction: Educational attainment. | p. 9 ✓ “We also tested this relationship by interacting the educational attainment and treatment variables, finding that the effect of access to ChatGPT does not vary based on educational attainment” |
| est_intro_human_full | T1 | T1 vs C | out_intro_human | Full sample |  | ai_vs_no_ai | itt |  | In task 1, Treatment group versus Control group on Quality of the comment's introduction (human evaluation), for Full sample. | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions” |
| est_arg_human_full | T1 | T1 vs C | out_arg_human | Full sample |  | ai_vs_no_ai | itt |  | In task 1, Treatment group versus Control group on Quality of argumentation (human evaluation), for Full sample. | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions” |
| est_evidence_human_full | T1 | T1 vs C | out_evidence_human | Full sample |  | ai_vs_no_ai | itt |  | In task 1, Treatment group versus Control group on Reasoning based on evidence (human evaluation), for Full sample. | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions” |
| est_tradeoffs_human_full | T1 | T1 vs C | out_tradeoffs_human | Full sample |  | ai_vs_no_ai | itt |  | In task 1, Treatment group versus Control group on Acknowledgment of trade-offs (human evaluation), for Full sample. | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions” |
| est_conclusion_human_full | T1 | T1 vs C | out_conclusion_human | Full sample |  | ai_vs_no_ai | itt |  | In task 1, Treatment group versus Control group on Quality of the conclusion (human evaluation), for Full sample. | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions” |
| est_q_ai_full | T1 | T1 vs C | out_quality_ai | Full sample |  | ai_vs_no_ai | itt |  | In task 1, Treatment group versus Control group on Overall comment quality (AI evaluation), for Full sample. | p. 10 ✓ “Comments written without AI assistance received an average score of 2.40... while those written with ChatGPT scored an average of 2.83” |
| est_q_ai_interaction | T1 | T1 vs C | out_quality_ai | Interaction: Educational attainment |  | interaction | itt |  | In task 1, Treatment group versus Control group on Overall comment quality (AI evaluation), for Interaction: Educational attainment. | p. 10 ✓ “interacting our treatment variable with an ordinal measure of commenter education yielded a coef ﬁcient of −0.304 ( p = 0.018*), suggesting that the positive effect of ChatGPT access on comment quality is signi ﬁcantly larger for Figure 2. Impact of AI on evaluator ratings. Note” |

## b. The exhibits as printed

### Table 1 (p. 8) — Table 1. Comprehension challenges reported by treatment and control group participants.

Cells found on the page: 12/12 (table_cells).

| Theme | Control group Frequency (% of comments) | Treatment group Frequency (% of comments) |
|---|---|---|
| Too many/unclear acronyms/ abbreviations | 28 (14.5%) | 21 (10.8%) |
| Length of policy | 53 (27.4%) | 54 (27.9%) |
| Unfamiliarity of topic | 19 (9.8%) | 13 (6.7%) |
| Jargon/legalese/verbiage | 65 (33.6%) | 57 (29.5%) |
| Formatting | 19 (9.8%) | 15 (7.7%) |
| No challenge | 29 (15.02%) | 36 (18.6%) |

### Table 2 (p. 8) — Table 2. Writing challenges reported by treatment and control group participants.

Cells found on the page: 10/10 (table_cells).

| Theme | Control group Frequency (% of comments) | Treatment group Frequency (% of comments) |
|---|---|---|
| Not understanding original policy/ uninformed | 59 (30.5%) | 34 (17.6%) |
| Trouble deciding opinion | 20 (10.3%) | 13 (6.7%) |
| Trouble formulating opinion | 44 (22.7%) | 32 (16.5%) |
| Finding evidence | 7 (3.6%) | 3 (1.5%) |
| No challenges | 53 (27.4%) | 83 (43%) |

### Figure 1 (p. 7) — Figure 1. Impact of AI on self-reported comprehension and ease of writing. Note. Based on Likert scale: 1 = Not well at all, 2 = Slightly well, 3 = Moderately well, 4 = Very well, 5 = Extremely well..

Bar charts displaying self-reported comprehension and ease of writing scores for AI versus No AI groups across high and low education levels.

### Figure 2 (p. 10) — Figure 2. Impact of AI on evaluator ratings. Note. Based on Likert scale: 1 = Poor, 2 = Fair, 3 = Good, and 4 = Excellent.

Bar chart displaying human evaluator ratings of overall comment quality by AI access and education level.

### Numbers stated in the text

- p. 4 ✓ “In the first part of the study, 386 participants engaged with a real policy submitted for public comment in 2019, with half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” — Sample size and treatment assignment for Study 1.
- p. 5 ✓ “Our sample had a nearly 50/50 split in terms of participants who had completed a high school education or less (i.e. no formal education, secondary education, N = 201 or 52%) and those who had completed additional schooling beyond high school (i.e. technical/community college, undergraduate degree, graduate degree, and PhD or equivalent, N = 185 or 48%).” — Education breakdown of the participant sample.
- p. 5 ✓ “Of the 386 participants in Study 1, 185 identified as women (47.9%), 188 as men (48.7%), 11 as nonbinary or third gender (2.9%), and 2 preferred not to indicate their gender (0.5%).” — Gender distribution of Study 1 participants.
- p. 5 ✓ “Participants’ ages also varied; 118 (30.5%) were 18–29 years old, 173 (44.8%) were 30–44 years old, 73 (18.9%) were 45–60 years old, and 16 (4.14%) were 61 years or older.” — Age distribution of Study 1 participants.
- p. 5 ✓ “Sixty-four participants (16.5%) reported not having used LLMs before, 317 (82.1%) had previously used these tools, and 5 (1.29%) reported not knowing.” — Participants' prior experience with LLMs.
- p. 5 ✓ “In total, 213 (70.1%) reported having used LLMs for these purposes, while 91 (29.9%) did not.” — Participants' prior use of LLMs for reading and writing.
- p. 6 ✓ “For the second study, we recruited 43 evaluators from a top 20 Northeast US university to serve as proxies for the policymakers responsible for reading and evaluating public comments.” — Sample size of evaluators in Study 2.
- p. 6 ✓ “In terms of educational attainment of the evaluators, 5 participants (11.6%) are currently enrolled in an undergraduate program, 15 (34.9%) have completed an undergraduate degree, 16 (37.2%) had completed some type of graduate degree (e.g. MA, MSc, MPhil, MBA), and 5 (11.6%) had received a doctoral degree.” — Educational background of the evaluators in Study 2.
- p. 6 ✓ “Both groups felt that they understood the policy "slightly well," with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61 (SD = 1.01, N = 193), compared to 2.46 (SD = 1.02, N = 193) for those in the control group (without ChatGPT).” — Self-reported policy comprehension scores for treatment and control groups.
- p. 6 ✓ “Similarly, a bivariate regression model assessing the relationship between LLM access and self-reported understanding produced a coefficient of 0.155 (p = 0.135), further indicating that the treatment had no statistically significant effect on participants’ self-reported comprehension.” — Regression result for LLM access on self-reported understanding.
- p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT, with average comprehension scores of 2.79 (SD = 0.97, N = 92) and 2.51 (SD = 0.97, N = 93) out of 5, respectively.” — Self-reported comprehension scores for high-educated participants by treatment.
- p. 7 ✓ “Participants in the treatment group reported an average response of 3.13 (SD= 1.3, N = 193) compared to 2.60 (SD= 1.16, N = 193) in the control group, and a Wilcoxon rank-sum test yielded a p-value of 4.77 × 10−5***.” — Self-reported ease of writing comments for treatment and control groups.
- p. 7 ✓ “A bivariate linear regression with self-reported ease of writing a comment as the dependent variable and treatmentgroup assignment as the independent variable generated a coefficient of 0.53 ( p = 2.79× 10−5***), further demonstrating that ChatGPT access had a highly significant positive effect on participants’ perceived ability to write comments.” — Regression result for treatment effect on self-reported ease of writing.
- p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI, while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” — Self-reported ease of writing by education level and AI access.
- p. 7 ✓ “Adding educational achievement as a control yielded a coefficient of 0.53 (p-value = 2.3 × 10−5***) for the treatment variable and a coefficient of 0.049 ( p = 0.153) for education, indicating that while LLM access strongly influenced participants’ self-reported ease of writing, educational attainment did not have a significant effect.” — Regression results for treatment and education on ease of writing.
- p. 8 ✓ “We coded responses that were confused (“idk”), vague (“clean power plan” or “policy draft”) or incorrect (“Air Heater and Duct Leakage Control”), finding that 31.6% of comments submitted by the control group (N = 61) and 21.2% of those submitted by participants in the treatment group (N = 41) could not accurately summarize the proposed policy they had read.” — Percentage of participants unable to accurately summarize the policy.
- p. 8 ✓ “The average response to the question, “How helpful was ChatGPT 3.5 in understanding the policy document?” was 4.09 (SD = 1.04, N = 193) out of 5.0, indicating that most participants found ChatGPT to be “very helpful.”” — Participants' self-reported helpfulness of ChatGPT for understanding the policy.
- p. 9 ✓ “In general, however, participants reported that ChatGPT was helpful in the writing process, with the question, “How helpful was ChatGPT 3.5 in drafting the comment(s)?),” receiving an average score of 4.15 (SD = 1.18, N = 193) out of 5.0, with 5 indicating “extremely helpful.”” — Participants' self-reported helpfulness of ChatGPT for drafting comments.
- p. 9 ✓ “...this model provides a more precise estimate of ChatGPT’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” — Effect of ChatGPT access on overall comment quality scores.
- p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” — Improvement in specific comment quality metrics due to ChatGPT access.
- p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored significantly higher at 2.88 (SD = 1.08, N = 53).” — Comment quality scores for higher-educated participants by ChatGPT access.
- p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69 (SD = 1.12, N = 69).” — Comment quality scores for lower-educated participants by ChatGPT access.
- p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an average of 2.83 (SD = 0.65, N = 122).” — AI-evaluated quality scores for comments written with and without AI.
- p. 10 ✓ “As with the human evaluations, access to ChatGPT was a significant predictor of overall quality ( p = 2.53 × 10−7***) whereas participant education had no significant effect.” — Regression result for ChatGPT access and education on AI-evaluated quality.
- p. 10 ✓ “Additionally, interacting our treatment variable with an ordinal measure of commenter education yielded a coef ﬁcient of −0.304 ( p = 0.018*), suggesting that the positive effect of ChatGPT access on comment quality is signi ﬁcantly larger for Figure 2. Impact of AI on evaluator ratings. Note” — Interaction effect of ChatGPT access and education on AI-evaluated quality.

## c. The estimates mapped to the estimands

### est_comp_full — In task 1, Treatment group versus Control group on Self-reported understanding of the policy document, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_comp_full_means | supporting | text | Raw difference in means | 193 | 2.46 | 1.02 | 193 | 2.61 | 1.01 | 386 |  |  | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “Both groups felt that they understood the policy "slightly well," with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61 (SD = 1.01, N = 193), compared to 2.46 (SD = 1.02, N = 193) for those in the control group (without ChatGPT).” |  |
| est_comp_full_reg | main | text | Bivariate regression model |  |  |  |  |  |  |  | 0.155 | 0.155 | regression_coefficient |  |  |  | 0.135 |  |  |  | p. 6 ✓ “Similarly, a bivariate regression model assessing the relationship between LLM access and self-reported understanding produced a coefficient of 0.155 (p = 0.135), further indicating that the treatment had no statistically significant effect on participants’ self-reported comprehension.” |  |

*Why est_comp_full_reg is the main estimate:* This is the primary statistical test the authors use to demonstrate that the treatment had no statistically significant effect on comprehension.

### est_comp_high_ed — In task 1, Treatment group versus Control group on Self-reported understanding of the policy document, for High-educated participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_comp_high_ed_means | main | text | Raw difference in means among high-educated participants | 93 | 2.51 | 0.97 | 92 | 2.79 | 0.97 | 185 |  |  | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT, with average comprehension scores of 2.79 (SD = 0.97, N = 92) and 2.51 (SD = 0.97, N = 93) out of 5, respectively.” |  |

*Why est_comp_high_ed_means is the main estimate:* This is the only estimate of the effect on comprehension provided for the high-educated subgroup.

### est_comp_low_ed — In task 1, Treatment group versus Control group on Self-reported understanding of the policy document, for Low-educated participants.

*No estimate mapped.*

### est_comp_interaction — In task 1, Treatment group versus Control group on Self-reported understanding of the policy document, for Interaction: Educational attainment.

*No estimate mapped.*

### est_ease_full — In task 1, Treatment group versus Control group on Self-reported ease of writing a comment, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ease_full_means | supporting | text | Raw difference in means (Wilcoxon rank-sum test) | 193 | 2.6 | 1.16 | 193 | 3.13 | 1.3 | 386 |  |  | mean_difference |  |  |  |  | 4.77 × 10−5*** |  |  | p. 7 ✓ “Participants in the treatment group reported an average response of 3.13 (SD= 1.3, N = 193) compared to 2.60 (SD= 1.16, N = 193) in the control group, and a Wilcoxon rank-sum test yielded a p-value of 4.77 × 10−5***.” |  |
| est_ease_full_reg | main | text | Bivariate linear regression |  |  |  |  |  |  |  | 0.53 | 0.53 | regression_coefficient |  |  |  |  | 2.79× 10−5*** |  |  | p. 7 ✓ “A bivariate linear regression with self-reported ease of writing a comment as the dependent variable and treatmentgroup assignment as the independent variable generated a coefficient of 0.53 ( p = 2.79× 10−5***), further demonstrating that ChatGPT access had a highly significant positive effect on participants’ perceived ability to write comments.” |  |
| est_ease_full_reg_edu | robustness | text | Linear regression with educational achievement control |  |  |  |  |  |  |  | 0.53 | 0.53 | regression_coefficient |  |  |  |  | 2.3 × 10−5*** |  |  | p. 7 ✓ “Adding educational achievement as a control yielded a coefficient of 0.53 (p-value = 2.3 × 10−5***) for the treatment variable and a coefficient of 0.049 ( p = 0.153) for education, indicating that while LLM access strongly influenced participants’ self-reported ease of writing, educational attainment did not have a significant effect.” |  |

*Why est_ease_full_reg is the main estimate:* This bivariate regression is presented as the primary formal test that further demonstrates ChatGPT access had a highly significant positive effect.

### est_ease_high_ed — In task 1, Treatment group versus Control group on Self-reported ease of writing a comment, for High-educated participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ease_high_ed | main | text | Raw difference in means among high-educated participants | 93 | 2.62 | 1.11 | 92 | 3.25 | 1.27 | 185 |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI...” |  |

*Why est_ease_high_ed is the main estimate:* This is the only estimate provided for ease of writing in the high-educated subgroup.

### est_ease_low_ed — In task 1, Treatment group versus Control group on Self-reported ease of writing a comment, for Low-educated participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ease_low_ed | main | text | Raw difference in means among low-educated participants | 100 | 2.58 | 1.21 | 101 | 3.02 | 1.33 | 201 |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “...while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” |  |

*Why est_ease_low_ed is the main estimate:* This is the only estimate provided for ease of writing in the low-educated subgroup.

### est_inacc_full — In task 1, Treatment group versus Control group on Inability to accurately summarize the proposed policy, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inacc_full | main | text | Difference in percentages |  | 31.6 |  |  | 21.2 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “We coded responses that were confused (“idk”), vague (“clean power plan” or “policy draft”) or incorrect (“Air Heater and Duct Leakage Control”), finding that 31.6% of comments submitted by the control group (N = 61) and 21.2% of those submitted by participants in the treatment group (N = 41) could not accurately summarize the proposed policy they had read.” |  |

*Why est_inacc_full is the main estimate:* This is the sole point estimate measuring the inability to summarize accurately.

### est_cchal_acronyms — In task 1, Treatment group versus Control group on Comprehension challenge: Too many/unclear acronyms/abbreviations, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cchal_acronyms | main | Table 1, col Treatment group Frequency (% of comments), row Too many/unclear acronyms/ abbreviations | Percentage of comments coded for this theme |  | 14.5 |  |  | 10.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Too many/unclear acronyms/ abbreviations \| 28 (14.5%) \| 21 (10.8%)” |  |

*Why est_cchal_acronyms is the main estimate:* Sole estimate for this specific comprehension challenge.

### est_cchal_length — In task 1, Treatment group versus Control group on Comprehension challenge: Length of policy, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cchal_length | main | Table 1, col Treatment group Frequency (% of comments), row Length of policy | Percentage of comments coded for this theme |  | 27.4 |  |  | 27.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Length of policy \| 53 (27.4%) \| 54 (27.9%)” |  |

*Why est_cchal_length is the main estimate:* Sole estimate for this specific comprehension challenge.

### est_cchal_unfamiliar — In task 1, Treatment group versus Control group on Comprehension challenge: Unfamiliarity of topic, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cchal_unfamiliar | main | Table 1, col Treatment group Frequency (% of comments), row Unfamiliarity of topic | Percentage of comments coded for this theme |  | 9.8 |  |  | 6.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Unfamiliarity of topic \| 19 (9.8%) \| 13 (6.7%)” |  |

*Why est_cchal_unfamiliar is the main estimate:* Sole estimate for this specific comprehension challenge.

### est_cchal_jargon — In task 1, Treatment group versus Control group on Comprehension challenge: Jargon/legalese/verbiage, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cchal_jargon | main | Table 1, col Treatment group Frequency (% of comments), row Jargon/legalese/verbiage | Percentage of comments coded for this theme |  | 33.6 |  |  | 29.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Jargon/legalese/verbiage \| 65 (33.6%) \| 57 (29.5%)” |  |

*Why est_cchal_jargon is the main estimate:* Sole estimate for this specific comprehension challenge.

### est_cchal_formatting — In task 1, Treatment group versus Control group on Comprehension challenge: Formatting, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cchal_formatting | main | Table 1, col Treatment group Frequency (% of comments), row Formatting | Percentage of comments coded for this theme |  | 9.8 |  |  | 7.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Formatting \| 19 (9.8%) \| 15 (7.7%)” |  |

*Why est_cchal_formatting is the main estimate:* Sole estimate for this specific comprehension challenge.

### est_cchal_none — In task 1, Treatment group versus Control group on Comprehension challenge: No challenge, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cchal_none | main | Table 1, col Treatment group Frequency (% of comments), row No challenge | Percentage of comments coded for this theme |  | 15.02 |  |  | 18.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “No challenge \| 29 (15.02%) \| 36 (18.6%)” |  |

*Why est_cchal_none is the main estimate:* Sole estimate for this specific comprehension challenge.

### est_wchal_uninformed — In task 1, Treatment group versus Control group on Writing challenge: Not understanding original policy/uninformed, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wchal_uninformed | main | Table 2, col Treatment group Frequency (% of comments), row Not understanding original policy/ uninformed | Percentage of comments coded for this theme |  | 30.5 |  |  | 17.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Not understanding original policy/ uninformed \| 59 (30.5%) \| 34 (17.6%)” |  |

*Why est_wchal_uninformed is the main estimate:* Sole estimate for this specific writing challenge.

### est_wchal_decide — In task 1, Treatment group versus Control group on Writing challenge: Trouble deciding opinion, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wchal_decide | main | Table 2, col Treatment group Frequency (% of comments), row Trouble deciding opinion | Percentage of comments coded for this theme |  | 10.3 |  |  | 6.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Trouble deciding opinion \| 20 (10.3%) \| 13 (6.7%)” |  |

*Why est_wchal_decide is the main estimate:* Sole estimate for this specific writing challenge.

### est_wchal_formulate — In task 1, Treatment group versus Control group on Writing challenge: Trouble formulating opinion, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wchal_formulate | main | Table 2, col Treatment group Frequency (% of comments), row Trouble formulating opinion | Percentage of comments coded for this theme |  | 22.7 |  |  | 16.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Trouble formulating opinion \| 44 (22.7%) \| 32 (16.5%)” |  |

*Why est_wchal_formulate is the main estimate:* Sole estimate for this specific writing challenge.

### est_wchal_evidence — In task 1, Treatment group versus Control group on Writing challenge: Finding evidence, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wchal_evidence | main | Table 2, col Treatment group Frequency (% of comments), row Finding evidence | Percentage of comments coded for this theme |  | 3.6 |  |  | 1.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Finding evidence \| 7 (3.6%) \| 3 (1.5%)” |  |

*Why est_wchal_evidence is the main estimate:* Sole estimate for this specific writing challenge.

### est_wchal_none — In task 1, Treatment group versus Control group on Writing challenge: No challenges, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wchal_none | main | Table 2, col Treatment group Frequency (% of comments), row No challenges | Percentage of comments coded for this theme |  | 27.4 |  |  | 43.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “No challenges \| 53 (27.4%) \| 83 (43%)” |  |

*Why est_wchal_none is the main estimate:* Sole estimate for this specific writing challenge.

### est_q_human_full — In task 1, Treatment group versus Control group on Overall comment quality (human evaluation), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_human_full_reg | main | text | Mixed-effects regression model |  |  |  |  |  |  |  | 1.37 | 1.37 | mean_difference | units |  |  |  |  |  |  | p. 9 ✓ “...this model provides a more precise estimate of ChatGPT’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” |  |

*Why est_q_human_full_reg is the main estimate:* This mixed-effects model provides the authors' precise estimate of ChatGPT's impact on human evaluations.

### est_q_human_high_ed — In task 1, Treatment group versus Control group on Overall comment quality (human evaluation), for High-educated participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_human_high_ed | main | text | Raw difference in means among high-educated participants | 53 | 2.0 | 1.17 | 53 | 2.88 | 1.08 | 106 |  |  | mean_difference |  |  |  |  |  |  |  | p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored significantly higher at 2.88 (SD = 1.08, N = 53).” |  |

*Why est_q_human_high_ed is the main estimate:* This is the primary estimate for comment quality among higher-educated participants.

### est_q_human_low_ed — In task 1, Treatment group versus Control group on Overall comment quality (human evaluation), for Low-educated participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_human_low_ed | main | text | Raw difference in means among low-educated participants | 66 | 1.9 | 1.09 | 69 | 2.69 | 1.12 | 135 |  |  | mean_difference |  |  |  |  |  |  |  | p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69 (SD = 1.12, N = 69).” |  |

*Why est_q_human_low_ed is the main estimate:* This is the primary estimate for comment quality among lower-educated participants.

### est_q_human_interaction — In task 1, Treatment group versus Control group on Overall comment quality (human evaluation), for Interaction: Educational attainment.

*No estimate mapped.*

### est_intro_human_full — In task 1, Treatment group versus Control group on Quality of the comment's introduction (human evaluation), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_intro_human_full | main | text | Mixed-effects regression model |  |  |  |  |  |  |  | 1.12 | 1.12 | mean_difference | units |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why est_intro_human_full is the main estimate:* Sole reported estimate for the introduction quality outcome.

### est_arg_human_full — In task 1, Treatment group versus Control group on Quality of argumentation (human evaluation), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_arg_human_full | main | text | Mixed-effects regression model |  |  |  |  |  |  |  | 1.25 | 1.25 | mean_difference | units |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why est_arg_human_full is the main estimate:* Sole reported estimate for the argumentation quality outcome.

### est_evidence_human_full — In task 1, Treatment group versus Control group on Reasoning based on evidence (human evaluation), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_evidence_human_full | main | text | Mixed-effects regression model |  |  |  |  |  |  |  | 1.21 | 1.21 | mean_difference | units |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why est_evidence_human_full is the main estimate:* Sole reported estimate for the reasoning based on evidence outcome.

### est_tradeoffs_human_full — In task 1, Treatment group versus Control group on Acknowledgment of trade-offs (human evaluation), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tradeoffs_human_full | main | text | Mixed-effects regression model |  |  |  |  |  |  |  | 1.44 | 1.44 | mean_difference | units |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why est_tradeoffs_human_full is the main estimate:* Sole reported estimate for the acknowledgment of trade-offs outcome.

### est_conclusion_human_full — In task 1, Treatment group versus Control group on Quality of the conclusion (human evaluation), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_conclusion_human_full | main | text | Mixed-effects regression model |  |  |  |  |  |  |  | 1.34 | 1.34 | mean_difference | units |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why est_conclusion_human_full is the main estimate:* Sole reported estimate for the conclusion quality outcome.

### est_q_ai_full — In task 1, Treatment group versus Control group on Overall comment quality (AI evaluation), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_ai_full_means | supporting | text | Raw difference in means | 119 | 2.4 | 0.48 | 122 | 2.83 | 0.65 | 241 |  |  | mean_difference |  |  |  |  |  |  |  | p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an average of 2.83 (SD = 0.65, N = 122).” |  |
| est_q_ai_full_reg | main | text | Regression model controlling for participant education |  |  |  |  |  |  |  |  |  | regression_coefficient |  |  |  |  | 2.53 × 10−7*** |  |  | p. 10 ✓ “As with the human evaluations, access to ChatGPT was a significant predictor of overall quality ( p = 2.53 × 10−7***) whereas participant education had no significant effect.” |  |

*Why est_q_ai_full_reg is the main estimate:* The formal regression result that supports the statistical significance of AI access on AI-evaluated comment quality.

### est_q_ai_interaction — In task 1, Treatment group versus Control group on Overall comment quality (AI evaluation), for Interaction: Educational attainment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_q_ai_interaction | main | text | Interaction between treatment variable and ordinal measure of education |  |  |  |  |  |  |  | -0.304 | -0.304 | interaction |  |  |  |  | 0.018* |  |  | p. 10 ✓ “Additionally, interacting our treatment variable with an ordinal measure of commenter education yielded a coef ﬁcient of −0.304 ( p = 0.018*), suggesting that the positive effect of ChatGPT access on comment quality is signi ﬁcantly larger for Figure 2. Impact of AI on evaluator ratings. Note” |  |

*Why est_q_ai_interaction is the main estimate:* This is the only estimate of the interaction effect for AI-evaluated comment quality.

### Estimands without a number

- est_comp_low_ed: The values for the low-educated participants' self-reported comprehension are presented visually in Figure 1, but no explicit numbers for this subgroup are stated anywhere in the exhibits as transcribed.
- est_comp_interaction: The text discusses the interaction between education and AI access on comprehension qualitatively, but no numbers or test statistics are reported in the exhibits.
- est_q_human_interaction: The text asserts there was no significant interaction effect based on educational attainment when evaluating human comment quality, but does not provide the quantitative estimates.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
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
| study_notes | "Study 1 is the main experimental task where participants drafted a public comment with or without ChatGPT. Study 2 involved external evaluators grading the comments generated in Study 1." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Mock public comment drafting" |
| task_label | "writing" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants read the executive summary of the 2019 Repeal of the Clean Power Plan and wrote comments." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "participants from a range of educational backgrounds" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 193 (p. 4 ✓) |
| arm_description | "Read the policy and drafted a comment without the aid of LLMs." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "participants from a range of educational backgrounds" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 193 (p. 4 ✓) |
| arm_description | "Instructed to use ChatGPT to summarize the document, ask follow-up questions, and help draft a comment." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 58 result row(s) (27 reference-arm rows, 51 marked main). Quotes found: 125/127.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Self-reported understanding of the policy document | Full sample |  | reference |  | 193 | 2.46 | 1.02 |  |  |  | text |
| T1 | T1 | C | Self-reported understanding of the policy document | Full sample |  | supporting |  | 193 | 2.61 | 1.01 |  |  |  | text |
| T1 | T1 | C | Self-reported understanding of the policy document | Full sample |  | main | ✓ |  |  |  | 0.155 |  | 0.135 | text |
| T1 | C |  | Self-reported understanding of the policy document | High-educated participants |  | reference | ✓ | 93 | 2.51 | 0.97 |  |  |  | text |
| T1 | T1 | C | Self-reported understanding of the policy document | High-educated participants |  | main | ✓ | 92 | 2.79 | 0.97 |  |  |  | text |
| T1 | C |  | Self-reported ease of writing a comment | Full sample |  | reference |  | 193 | 2.6 | 1.16 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | Full sample |  | supporting |  | 193 | 3.13 | 1.3 |  |  | 4.77 × 10−5*** | text |
| T1 | T1 | C | Self-reported ease of writing a comment | Full sample |  | main | ✓ |  |  |  | 0.53 |  | 2.79× 10−5*** | text |
| T1 | T1 | C | Self-reported ease of writing a comment | Full sample |  | robustness |  |  |  |  | 0.53 |  | 2.3 × 10−5*** | text |
| T1 | C |  | Self-reported ease of writing a comment | High-educated participants |  | reference | ✓ | 93 | 2.62 | 1.11 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | High-educated participants |  | main | ✓ | 92 | 3.25 | 1.27 |  |  |  | text |
| T1 | C |  | Self-reported ease of writing a comment | Low-educated participants |  | reference | ✓ | 100 | 2.58 | 1.21 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | Low-educated participants |  | main | ✓ | 101 | 3.02 | 1.33 |  |  |  | text |
| T1 | C |  | Inability to accurately summarize the proposed policy | Full sample |  | reference | ✓ |  | 31.6 |  |  |  |  | text |
| T1 | T1 | C | Inability to accurately summarize the proposed policy | Full sample |  | main | ✓ |  | 21.2 |  |  |  |  | text |
| T1 | C |  | Comprehension challenge: Too many/unclear acronyms/abbreviations | Full sample |  | reference | ✓ |  | 14.5 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Too many/unclear acronyms/ abbreviations |
| T1 | T1 | C | Comprehension challenge: Too many/unclear acronyms/abbreviations | Full sample |  | main | ✓ |  | 10.8 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Too many/unclear acronyms/ abbreviations |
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
| T1 | C |  | Writing challenge: Not understanding original policy/uninformed | Full sample |  | reference | ✓ |  | 30.5 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Not understanding original policy/ uninformed |
| T1 | T1 | C | Writing challenge: Not understanding original policy/uninformed | Full sample |  | main | ✓ |  | 17.6 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Not understanding original policy/ uninformed |
| T1 | C |  | Writing challenge: Trouble deciding opinion | Full sample |  | reference | ✓ |  | 10.3 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble deciding opinion |
| T1 | T1 | C | Writing challenge: Trouble deciding opinion | Full sample |  | main | ✓ |  | 6.7 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble deciding opinion |
| T1 | C |  | Writing challenge: Trouble formulating opinion | Full sample |  | reference | ✓ |  | 22.7 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble formulating opinion |
| T1 | T1 | C | Writing challenge: Trouble formulating opinion | Full sample |  | main | ✓ |  | 16.5 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble formulating opinion |
| T1 | C |  | Writing challenge: Finding evidence | Full sample |  | reference | ✓ |  | 3.6 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Finding evidence |
| T1 | T1 | C | Writing challenge: Finding evidence | Full sample |  | main | ✓ |  | 1.5 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Finding evidence |
| T1 | C |  | Writing challenge: No challenges | Full sample |  | reference | ✓ |  | 27.4 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row No challenges |
| T1 | T1 | C | Writing challenge: No challenges | Full sample |  | main | ✓ |  | 43.0 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row No challenges |
| T1 | C |  | Overall comment quality (human evaluation) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Overall comment quality (human evaluation) | Full sample |  | main | ✓ |  |  |  | 1.37 |  |  | text |
| T1 | C |  | Overall comment quality (human evaluation) | High-educated participants |  | reference | ✓ | 53 | 2.0 | 1.17 |  |  |  | text |
| T1 | T1 | C | Overall comment quality (human evaluation) | High-educated participants |  | main | ✓ | 53 | 2.88 | 1.08 |  |  |  | text |
| T1 | C |  | Overall comment quality (human evaluation) | Low-educated participants |  | reference | ✓ | 66 | 1.9 | 1.09 |  |  |  | text |
| T1 | T1 | C | Overall comment quality (human evaluation) | Low-educated participants |  | main | ✓ | 69 | 2.69 | 1.12 |  |  |  | text |
| T1 | C |  | Quality of the comment's introduction (human evaluation) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Quality of the comment's introduction (human evaluation) | Full sample |  | main | ✓ |  |  |  | 1.12 |  | < 0.001 | text |
| T1 | C |  | Quality of argumentation (human evaluation) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Quality of argumentation (human evaluation) | Full sample |  | main | ✓ |  |  |  | 1.25 |  | < 0.001 | text |
| T1 | C |  | Reasoning based on evidence (human evaluation) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Reasoning based on evidence (human evaluation) | Full sample |  | main | ✓ |  |  |  | 1.21 |  | < 0.001 | text |
| T1 | C |  | Acknowledgment of trade-offs (human evaluation) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Acknowledgment of trade-offs (human evaluation) | Full sample |  | main | ✓ |  |  |  | 1.44 |  | < 0.001 | text |
| T1 | C |  | Quality of the conclusion (human evaluation) | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Quality of the conclusion (human evaluation) | Full sample |  | main | ✓ |  |  |  | 1.34 |  | < 0.001 | text |
| T1 | C |  | Overall comment quality (AI evaluation) | Full sample |  | reference |  | 119 | 2.4 | 0.48 |  |  |  | text |
| T1 | T1 | C | Overall comment quality (AI evaluation) | Full sample |  | supporting |  | 122 | 2.83 | 0.65 |  |  |  | text |
| T1 | T1 | C | Overall comment quality (AI evaluation) | Full sample |  | main | ✓ |  |  |  |  |  | 2.53 × 10−7*** | text |
| T1 | C |  | Overall comment quality (AI evaluation) | Interaction: Educational attainment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Overall comment quality (AI evaluation) | Interaction: Educational attainment |  | main | ✓ |  |  |  | -0.304 |  | 0.018* | text |

### Checks: 2 failing, 11 warnings

- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 5): "drafting a comment in response... the EPA then proposed repealing that plan... Executive Summary was one page"
- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 5): "strong comments are “concise, logically sound, constructive... have an introduction... constructive argumentation... jus"
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 386 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 185 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 386 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].effect:n_obs` n_not_in_quote: n_obs = 185 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 201 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[40].effect:n_obs` n_not_in_quote: n_obs = 106 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[42].effect:n_obs` n_not_in_quote: n_obs = 135 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[54].effect:n_obs` n_not_in_quote: n_obs = 241 is not in the quote (counts are often stated elsewhere)
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “Control group Frequency (% of comments)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Control group Frequency (% of comments)” of Table 2 is never cited although the panel is in use
- **warn** `estimates[est_ease_full_reg_edu]` duplicate_estimate: same numbers as est_ease_full_reg under estimand est_ease_full
