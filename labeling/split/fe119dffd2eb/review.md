# Split extraction, a trial — Whose voice counts? The role of large language models in public commenting (fe119dffd2eb)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 87,002 input and 72,312 output tokens, about $1.04. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Mock public comment drafting | Participants read the 2019 Repeal of the Clean Power Plan and drafted a mock public comment, which was subsequently evaluated by human judges and ChatGPT. | Participants recruited online via Prolific | p. 2 ✓ “We developed a survey experiment that tasked participants from a range of educational backgrounds to read about a proposed environmental rule and write a mock comment in response.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (without AI) | Completed the reading and writing task without access to generative AI tools. | Participants recruited online via Prolific | 193 | p. 4 ✓ “In the ﬁrst part of the study, 386 participants engaged with a real policy submitted for public comment in 2019, with half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” | p. 4 ✓ “...and the other half (N = 193) completing the same task without access to AI tools.” |
| T1 | T1 |  |  | Treatment (ChatGPT) | Provided access to ChatGPT to support reading the policy and writing the comment. | Participants recruited online via Prolific | 193 | p. 4 ✓ “In the ﬁrst part of the study, 386 participants engaged with a real policy submitted for public comment in 2019, with half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” | p. 4 ✓ “Participants in the treatment group were instructed to use ChatGPT, a popular and publicly available LLM developed by OpenAI, to support the reading and writing process...” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Self-reported understanding of the policy document | 1-5 Likert scale | up | subjective |  | secondary_outcome | worker | Participants self-reported how well they understood the policy document on a scale from 1 (Not well at all) to 5 (Extremely well). | p. 6 ✓ “In this sample, we compared responses to the question “How well did you understand the policy document you read? ”” |
| O2 | Self-reported ease of writing a comment | 1-5 Likert scale | up | subjective |  | secondary_outcome | worker | Participants self-reported how easy it was to write a comment on a scale from 1 to 5. | p. 7 ✓ “We also compared responses to the question, “How easy was it for you to write a comment in response to the policy document? ”” |
| O3 | Inaccurate or vague policy summary | Percentage of participants | down | performance | error_count | productivity_quality | output | Coded open-ended responses summarizing the main policies; classified as confused, vague, or incorrect. | p. 8 ✓ “We coded responses that were confused ( “idk”), vague ( “clean power plan ” or “policy draft”) or incorrect ( “Air Heater and Duct Leakage Control”)...” |
| O4_1 | Reported comprehension challenge: Too many/unclear acronyms/abbreviations | Percentage of comments | down | subjective |  | secondary_outcome | worker | Coded open-ended responses about challenges faced while reading the policy into categories. | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| O4_2 | Reported comprehension challenge: Length of policy | Percentage of comments | down | subjective |  | secondary_outcome | worker | Coded open-ended responses about challenges faced while reading the policy into categories. | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| O4_3 | Reported comprehension challenge: Unfamiliarity of topic | Percentage of comments | down | subjective |  | secondary_outcome | worker | Coded open-ended responses about challenges faced while reading the policy into categories. | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| O4_4 | Reported comprehension challenge: Jargon/legalese/verbiage | Percentage of comments | down | subjective |  | secondary_outcome | worker | Coded open-ended responses about challenges faced while reading the policy into categories. | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| O4_5 | Reported comprehension challenge: Formatting | Percentage of comments | down | subjective |  | secondary_outcome | worker | Coded open-ended responses about challenges faced while reading the policy into categories. | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| O4_6 | Reported comprehension challenge: No challenge | Percentage of comments | up | subjective |  | secondary_outcome | worker | Coded open-ended responses about challenges faced while reading the policy into categories. | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| O5_1 | Reported writing challenge: Not understanding original policy/uninformed | Percentage of comments | down | subjective |  | secondary_outcome | worker | Coded open-ended responses about challenges faced while writing the comment into categories. | p. 9 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |
| O5_2 | Reported writing challenge: Trouble deciding opinion | Percentage of comments | down | subjective |  | secondary_outcome | worker | Coded open-ended responses about challenges faced while writing the comment into categories. | p. 9 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |
| O5_3 | Reported writing challenge: Trouble formulating opinion | Percentage of comments | down | subjective |  | secondary_outcome | worker | Coded open-ended responses about challenges faced while writing the comment into categories. | p. 9 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |
| O5_4 | Reported writing challenge: Finding evidence | Percentage of comments | down | subjective |  | secondary_outcome | worker | Coded open-ended responses about challenges faced while writing the comment into categories. | p. 9 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |
| O5_5 | Reported writing challenge: No challenges | Percentage of comments | up | subjective |  | secondary_outcome | worker | Coded open-ended responses about challenges faced while writing the comment into categories. | p. 9 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |
| O6 | Overall quality of comments (Human evaluated) | 1-4 Likert scale | up | performance | rating | productivity_quality | output | Independent human evaluators rated the overall quality of comments using a rubric on a 1-4 scale. | p. 6 ✓ “Using the same rubric that was provided to comment-writers in Study 1, we asked our “elite” participants to rate the overall quality of the comments on a 1 –4 scale.” |
| O7_1 | Comment quality: Introduction (Human evaluated) | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Human evaluators rated whether the comment's introduction met the rubric's standard on a 1-5 scale. | p. 6 ✓ “Using a Likert scale from 1 to 5, these questions asked participants to what degree they agreed or disagreed that the comment ’s introduction, argumentation, reasoning based on evidence, acknowledgment of trade-offs, and conclusion met the rubrics standard of a “strong” comment.” |
| O7_2 | Comment quality: Argumentation (Human evaluated) | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Human evaluators rated whether the comment's argumentation met the rubric's standard on a 1-5 scale. | p. 6 ✓ “Using a Likert scale from 1 to 5, these questions asked participants to what degree they agreed or disagreed that the comment ’s introduction, argumentation, reasoning based on evidence, acknowledgment of trade-offs, and conclusion met the rubrics standard of a “strong” comment.” |
| O7_3 | Comment quality: Reasoning based on evidence (Human evaluated) | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Human evaluators rated whether the comment's reasoning based on evidence met the rubric's standard on a 1-5 scale. | p. 6 ✓ “Using a Likert scale from 1 to 5, these questions asked participants to what degree they agreed or disagreed that the comment ’s introduction, argumentation, reasoning based on evidence, acknowledgment of trade-offs, and conclusion met the rubrics standard of a “strong” comment.” |
| O7_4 | Comment quality: Acknowledgment of trade-offs (Human evaluated) | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Human evaluators rated whether the comment's acknowledgment of trade-offs met the rubric's standard on a 1-5 scale. | p. 6 ✓ “Using a Likert scale from 1 to 5, these questions asked participants to what degree they agreed or disagreed that the comment ’s introduction, argumentation, reasoning based on evidence, acknowledgment of trade-offs, and conclusion met the rubrics standard of a “strong” comment.” |
| O7_5 | Comment quality: Conclusion (Human evaluated) | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Human evaluators rated whether the comment's conclusion met the rubric's standard on a 1-5 scale. | p. 6 ✓ “Using a Likert scale from 1 to 5, these questions asked participants to what degree they agreed or disagreed that the comment ’s introduction, argumentation, reasoning based on evidence, acknowledgment of trade-offs, and conclusion met the rubrics standard of a “strong” comment.” |
| O8 | Overall quality of comments (AI evaluated) | 1-4 Likert scale | up | performance | rating | productivity_quality | output | ChatGPT evaluated the overall quality of comments using the same rubric provided to human reviewers. | p. 6 ✓ “By way of comparison, we also tasked ChatGPT with reviewing the comments, giving it the same rubric that we had given the human evaluators.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported understanding of the policy document. | p. 6 ✓ “Both groups felt that they understood the policy “slightly well, ” with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61” |
| E2 | T1 | T1 vs C | O1 | low education |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported understanding of the policy document, for low education. | p. 6 ✓ “Similarly, low-educated participants with access to ChatGPT also saw marginal increases in reported comprehension scores compared to participants without access, from 2.41” |
| E3 | T1 | T1 vs C | O1 | high education |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported understanding of the policy document, for high education. | p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT” |
| E4 | T1 | T1 vs C | O1 | low education vs high education |  | interaction |  |  | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported understanding of the policy document, for low education vs high education. | p. 7 ✓ “While these descriptive ﬁndings suggest that AI access may have assisted comprehension for both experimental groups, there was no statistically signiﬁcant interaction between education and ChatGPT access.” |
| E5 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported ease of writing a comment. | p. 7 ✓ “A bivariate linear regression with self-reported ease of writing a comment as the dependent variable and treatment group assignment as the independent variable generated a coefﬁcient of 0.53” |
| E6 | T1 | T1 vs C | O2 | low education |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported ease of writing a comment, for low education. | p. 7 ✓ “...while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” |
| E7 | T1 | T1 vs C | O2 | high education |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported ease of writing a comment, for high education. | p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI” |
| E8 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Inaccurate or vague policy summary. | p. 8 ✓ “...ﬁnding that 31.6% of comments submitted by the control group ( N = 61) and 21.2% of those submitted by participants in the treatment group ( N = 41) could not accurately summarize the proposed policy they had read.” |
| E9 | T1 | T1 vs C | O4_1 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: Too many/unclear acronyms/abbreviations. | p. 8 ✓ “Table 1. Comprehension challenges reported by treatment and control group participants.” |
| E10 | T1 | T1 vs C | O4_2 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: Length of policy. | p. 8 ✓ “Table 1. Comprehension challenges reported by treatment and control group participants.” |
| E11 | T1 | T1 vs C | O4_3 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: Unfamiliarity of topic. | p. 8 ✓ “Table 1. Comprehension challenges reported by treatment and control group participants.” |
| E12 | T1 | T1 vs C | O4_4 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: Jargon/legalese/verbiage. | p. 8 ✓ “Table 1. Comprehension challenges reported by treatment and control group participants.” |
| E13 | T1 | T1 vs C | O4_5 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: Formatting. | p. 8 ✓ “Table 1. Comprehension challenges reported by treatment and control group participants.” |
| E14 | T1 | T1 vs C | O4_6 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: No challenge. | p. 8 ✓ “Table 1. Comprehension challenges reported by treatment and control group participants.” |
| E15 | T1 | T1 vs C | O5_1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported writing challenge: Not understanding original policy/uninformed. | p. 9 ✓ “Table 2. Writing challenges reported by treatment and control group participants.” |
| E16 | T1 | T1 vs C | O5_2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported writing challenge: Trouble deciding opinion. | p. 9 ✓ “Table 2. Writing challenges reported by treatment and control group participants.” |
| E17 | T1 | T1 vs C | O5_3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported writing challenge: Trouble formulating opinion. | p. 9 ✓ “Table 2. Writing challenges reported by treatment and control group participants.” |
| E18 | T1 | T1 vs C | O5_4 | full sample |  | ai_vs_no_ai |  | Table 2 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported writing challenge: Finding evidence. | p. 9 ✓ “Table 2. Writing challenges reported by treatment and control group participants.” |
| E19 | T1 | T1 vs C | O5_5 | full sample |  | ai_vs_no_ai |  | Table 2 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported writing challenge: No challenges. | p. 9 ✓ “Table 2. Writing challenges reported by treatment and control group participants.” |
| E20 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (Human evaluated). | p. 9 ✓ “...this model provides a more precise estimate of ChatGPT’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” |
| E21 | T1 | T1 vs C | O6 | low education |  | ai_vs_no_ai |  | Figure 2 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (Human evaluated), for low education. | p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69 (SD = 1.12, N = 69).” |
| E22 | T1 | T1 vs C | O6 | high education |  | ai_vs_no_ai |  | Figure 2 | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (Human evaluated), for high education. | p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored signiﬁcantly higher at 2.88 (SD = 1.08, N = 53).” |
| E23 | T1 | T1 vs C | O6 | low education vs high education |  | interaction |  |  | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (Human evaluated), for low education vs high education. | p. 9 ✓ “We also tested this relationship by interacting the educational attainment and treatment variables, ﬁnding that the effect of access to ChatGPT does not vary based on educational attainment” |
| E24 | T1 | T1 vs C | O7_1 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Comment quality: Introduction (Human evaluated). | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions” |
| E25 | T1 | T1 vs C | O7_2 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Comment quality: Argumentation (Human evaluated). | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions” |
| E26 | T1 | T1 vs C | O7_3 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Comment quality: Reasoning based on evidence (Human evaluated). | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions” |
| E27 | T1 | T1 vs C | O7_4 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Comment quality: Acknowledgment of trade-offs (Human evaluated). | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions” |
| E28 | T1 | T1 vs C | O7_5 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Comment quality: Conclusion (Human evaluated). | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions” |
| E29 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (AI evaluated). | p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an average of 2.83 (SD = 0.65, N = 122).” |
| E30 | T1 | T1 vs C | O8 | low education vs high education |  | interaction |  |  | In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (AI evaluated), for low education vs high education. | p. 10 ✓ “Additionally, interacting our treatment variable with an ordinal measure of commenter education yielded a coefﬁcient of −0.304” |

## b. The exhibits as printed

### Table 1 (p. 8) — Comprehension challenges reported by treatment and control group participants.

Cells found on the page: 12/12 (table_cells).

| Theme | Control group Frequency (% of comments) | Treatment group Frequency (% of comments) |
|---|---|---|
| Too many/unclear acronyms/ abbreviations | 28 (14.5%) | 21 (10.8%) |
| Length of policy | 53 (27.4%) | 54 (27.9%) |
| Unfamiliarity of topic | 19 (9.8%) | 13 (6.7%) |
| Jargon/legalese/verbiage | 65 (33.6%) | 57 (29.5%) |
| Formatting | 19 (9.8%) | 15 (7.7%) |
| No challenge | 29 (15.02%) | 36 (18.6%) |

### Table 2 (p. 9) — Writing challenges reported by treatment and control group participants.

Cells found on the page: 10/10 (table_cells).

| Theme | Control group Frequency (% of comments) | Treatment group Frequency (% of comments) |
|---|---|---|
| Not understanding original policy/ uninformed | 59 (30.5%) | 34 (17.6%) |
| Trouble deciding opinion | 20 (10.3%) | 13 (6.7%) |
| Trouble formulating opinion | 44 (22.7%) | 32 (16.5%) |
| Finding evidence | 7 (3.6%) | 3 (1.5%) |
| No challenges | 53 (27.4%) | 83 (43%) |

### Figure 1 (p. 7) — Impact of AI on self-reported comprehension and ease of writing.

Note. Based on Likert scale: 1 = Not well at all, 2 = Slightly well, 3 = Moderately well, 4 = Very well, 5 = Extremely well..

| label | value |
|---|---|
| Not well at all | 1 |
| Slightly well | 2 |
| Moderately well | 3 |
| Very well | 4 |
| Extremely well. | 5 |

Numbers found on the page: 5/5.

### Figure 2 (p. 10) — Impact of AI on evaluator ratings.

Note. Based on Likert scale: 1 = Poor, 2 = Fair, 3 = Good, and 4 = Excellent.

| label | value |
|---|---|
| Poor | 1 |
| Fair | 2 |
| Good | 3 |
| Excellent. | 4 |

Numbers found on the page: 4/4.

### Numbers stated in the text

- p. 1 ✓ “The United States ’ Administrative Procedure Act (APA) of 1946 requires federal agencies to solicit public feedback on proposed regulations through the submission of written comments.” — Year of APA
- p. 4 ✓ “In the ﬁrst part of the study, 386 participants engaged with a real policy submitted for public comment in 2019, with half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” — Study 1 sample size and treatment split
- p. 4 ✓ “Indeed, recent surveys suggest that ChatGPT accounts for roughly 70% of consumer use of LLMs (Muhammad, 2025).” — Consumer use of ChatGPT among LLMs
- p. 5 ✓ “Our sample had a nearly 50/50 split in terms of participants who had completed a high school education or less (i.e. no formal education, secondary education, N = 201 or 52%) and those who had completed additional schooling beyond high school (i.e. technical/community college, undergraduate degree, graduate degree, and PhD or equivalent, N = 185 or 48%).” — Educational distribution of sample
- p. 5 ✓ “Of the 386 participants in Study 1, 185 identi ﬁed as women (47.9%), 188 as men (48.7%), 11 as nonbinary or third gender (2.9%), and 2 preferred not to indicate their gender (0.5%).” — Gender distribution of participants
- p. 5 ✓ “Participants ’ ages also varied; 118 (30.5%) were 18–29 years old, 173 (44.8%) were 30 –44 years old, 73 (18.9%) were 45 –60 years old, and 16 (4.14%) were 61 years or older.” — Age distribution of participants
- p. 5 ✓ “Sixty-four participants (16.5%) reported not having used LLMs before, 317 (82.1%) had previously used these tools, and 5 (1.29%) reported not knowing.” — Prior experience with LLMs among participants
- p. 5 ✓ “Among the 317 participants with previous experience working with LLMs, 304 answered a follow-up question about whether they had used these models for reading comprehension or writing.” — Users answering follow-up on LLM use
- p. 5 ✓ “In total, 213 (70.1%) reported having used LLMs for these purposes, while 91 (29.9%) did not.” — Prior use of LLMs for reading/writing among experienced users
- p. 5 ✓ “The original proposal was 302 pages long and even the Executive Summary was 16 single-spaced pages (United States Environmental Protection Agency, 2015).” — Length of the original 2015 proposal
- p. 5 ✓ “By contrast, the repeal proposal was just 64 pages and the Executive Summary was one page (United States Environmental Protection Agency, 2019).” — Length of the repeal proposal and its summary
- p. 6 ✓ “For the second study, we recruited 43 evaluators from a top 20 Northeast US university to serve as proxies for the policymakers responsible for reading and evaluating public comments.” — Number of evaluators recruited for Study 2
- p. 6 ✓ “In terms of educational attainment of the evaluators, 5 participants (11.6%) are currently enrolled in an undergraduate program, 15 (34.9%) have completed an undergraduate degree, 16 (37.2%) had completed some type of graduate degree (e.g. MA, MSc, MPhil, MBA), and 5 (11.6%) had received a doctoral degree.” — Educational attainment of evaluators
- p. 6 ✓ “Individuals were randomly assigned to a set of six comments submitted by participants in the previous phase of the study—three written with the aid of ChatGPT and three written without AI.” — Number of mock comments assigned per evaluator
- p. 6 ✓ “Both groups felt that they understood the policy “slightly well, ” with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61 (SD = 1.01, N = 193), compared to 2.46 (SD = 1.02, N = 193) for those in the control group (without ChatGPT).” — Average self-reported comprehension scores by group
- p. 6 ✓ “While the treatment group reported slightly higher levels of understanding compared to the control group, this difference was not statistically signi ﬁcant; a Wilcoxon rank-sum test revealed a p-value of 0.092.” — Statistical significance of comprehension difference between groups
- p. 6 ✓ “Similarly, a bivariate regression model assessing the relationship between LLM access and self-reported understanding produced a coef ﬁcient of 0.155 (p = 0.135), further indicating that the treatment had no statistically signi ﬁcant effect on participants ’ self-reported comprehension.” — Regression results for LLM access effect on comprehension
- p. 6 ✓ “When education was included as a control, it had a measurable and positive effect on participants ’ reported comprehension (p = 0.0134*), indicating that participants with higher levels of education were more likely to report a better ability to understand the document.” — Effect of education on self-reported comprehension
- p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT, with average comprehension scores of 2.79 (SD = 0.97, N = 92) and 2.51 (SD = 0.97, N = 93) out of 5, respectively.” — Comprehension scores for high-educated participants by treatment
- p. 6 ✓ “Similarly, low-educated participants with access to ChatGPT also saw marginal increases in reported comprehension scores compared to participants without access, from 2.41 (SD = 1.06, N = 100) to 2.45 (SD = 1.03, N = 101).” — Comprehension scores for low-educated participants by treatment
- p. 7 ✓ “Participants in the treatment group reported an average response of 3.13 (SD= 1.3, N = 193) compared to 2.60 (SD= 1.16, N = 193) in the control group, and a Wilcoxon rank-sum test yielded a p-value of 4.77 × 10−5***.” — Self-reported ease of writing scores by group
- p. 7 ✓ “A bivariate linear regression with self-reported ease of writing a comment as the dependent variable and treatmentgroup assignment as the independent variable generated a coef ﬁcient of 0.53 ( p = 2.79× 10−5***), further demonstrating that ChatGPT access had a highly signiﬁcant positive effect on participants’ perceived ability to write comments.” — Regression results for LLM effect on writing ease
- p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI, while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” — Ease of writing scores by education and treatment
- p. 7 ✓ “Adding educational achievement as a control yielded a coef ﬁcient of 0.53 (p-value = 2.3 × 10−5***) for the treatment variable and a coefﬁcient of 0.049 ( p = 0.153) for education, indicating that while LLM access strongly in ﬂuenced participants ’ self-reported ease of writing, educational attainment did not have a signi ﬁcant effect.” — Regression results for treatment and education on writing ease
- p. 8 ✓ “We coded responses that were confused ( “idk”), vague ( “clean power plan ” or “policy draft”) or incorrect ( “Air Heater and Duct Leakage Control”), ﬁnding that 31.6% of comments submitted by the control group ( N = 61) and 21.2% of those submitted by participants in the treatment group ( N = 41) could not accurately summarize the proposed policy they had read.” — Percentage of inaccurate policy summaries by group
- p. 8 ✓ “Approximately 10% more participants in the control group provided inaccurate responses compared to the treatment group, suggesting that access to LLMs may have enhanced participant understanding or, at the very least, increased conﬁdence in comprehending the assigned policy.” — Difference in inaccurate responses between groups
- p. 8 ✓ “The average response to the question, “How helpful was ChatGPT 3.5 in understanding the policy document? ” was 4.09 (SD = 1.04, N = 193) out of 5.0, indicating that most participants found ChatGPT to be “very helpful. ”” — Self-reported helpfulness of ChatGPT for understanding
- p. 9 ✓ “In general, however, participants reported that ChatGPT was helpful in the writing process, with the question, “How helpful was ChatGPT 3.5 in drafting the comment(s)?), ” receiving an average score of 4.15 (SD = 1.18, N = 193) out of 5.0, with 5 indicating “extremely helpful. ”” — Self-reported helpfulness of ChatGPT for drafting
- p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT ’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” — Estimated impact of ChatGPT on overall comment quality
- p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” — Increases in specific quality dimension scores for ChatGPT users
- p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored signi ﬁcantly higher at 2.88 (SD = 1.08, N = 53).” — Evaluator scores for high-educated participants by treatment
- p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69 (SD = 1.12, N = 69).” — Evaluator scores for low-educated participants by treatment
- p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an average of 2.83 (SD = 0.65, N = 122).” — ChatGPT evaluator scores for comments by treatment group
- p. 10 ✓ “As with the human evaluations, access to ChatGPT was a signi ﬁcant predictor of overall quality ( p = 2.53 × 10−7***) whereas participant education had no signiﬁcant effect.” — Statistical significance of ChatGPT effect on AI-evaluated quality

## c. The estimates mapped to the estimands

### E1 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported understanding of the policy document.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | supporting | text | Descriptive difference in means and Wilcoxon rank-sum test. | 193 | 2.46 | 1.02 | 193 | 2.61 | 1.01 |  |  |  |  |  |  |  | 0.092 | 0.092 |  |  | p. 6 ✓ “Both groups felt that they understood the policy “slightly well, ” with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61 (SD = 1.01, N = 193), compared to 2.46 (SD = 1.02, N = 193) for those in the control group (without ChatGPT). While the treatment group reported slightly higher levels of understanding compared to the control group, this difference was not statistically signi ﬁcant; a Wilcoxon rank-sum test revealed a p-value of 0.092.” |  |
| E1_est2 | main | text | Bivariate regression assessing the relationship between LLM access and comprehension. |  | 2.46 |  |  |  |  |  | 0.155 | 0.155 | regression_coefficient | points |  |  | 0.135 | 0.135 |  |  | p. 6 ✓ “Similarly, a bivariate regression model assessing the relationship between LLM access and self-reported understanding produced a coef ﬁcient of 0.155 (p = 0.135), further indicating that the treatment had no statistically signi ﬁcant effect on participants ’ self-reported comprehension.” |  |

*Why E1_est2 is the main estimate:* The text explicitly presents this regression coefficient to assess the treatment effect.

### E2 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported understanding of the policy document, for low education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_est1 | main | text | Descriptive comparison of means for low-educated participants. | 100 | 2.41 | 1.06 | 101 | 2.45 | 1.03 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Similarly, low-educated participants with access to ChatGPT also saw marginal increases in reported comprehension scores compared to participants without access, from 2.41 (SD = 1.06, N = 100) to 2.45 (SD = 1.03, N = 101).” |  |

*Why E2_est1 is the main estimate:* Sole descriptive estimate for the low education subgroup on this outcome.

### E3 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported understanding of the policy document, for high education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_est1 | main | text | Descriptive comparison of means for high-educated participants. | 93 | 2.51 | 0.97 | 92 | 2.79 | 0.97 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT, with average comprehension scores of 2.79 (SD = 0.97, N = 92) and 2.51 (SD = 0.97, N = 93) out of 5, respectively.” |  |

*Why E3_est1 is the main estimate:* Sole descriptive estimate for the high education subgroup on this outcome.

### E4 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported understanding of the policy document, for low education vs high education.

*No estimate mapped.*

### E5 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported ease of writing a comment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | supporting | text | Descriptive difference in means and Wilcoxon rank-sum test. | 193 | 2.6 | 1.16 | 193 | 3.13 | 1.3 |  |  |  |  |  |  |  | 4.77e-05 | 4.77 × 10−5*** |  |  | p. 7 ✓ “Participants in the treatment group reported an average response of 3.13 (SD= 1.3, N = 193) compared to 2.60 (SD= 1.16, N = 193) in the control group, and a Wilcoxon rank-sum test yielded a p-value of 4.77 × 10−5***.” |  |
| E5_est2 | main | text | Bivariate linear regression of ease of writing on treatment group assignment. |  | 2.6 |  |  |  |  |  | 0.53 | 0.53 | regression_coefficient | points |  |  | 2.79e-05 | 2.79× 10−5*** |  |  | p. 7 ✓ “A bivariate linear regression with self-reported ease of writing a comment as the dependent variable and treatmentgroup assignment as the independent variable generated a coef ﬁcient of 0.53 ( p = 2.79× 10−5***), further demonstrating that ChatGPT access had a highly signiﬁcant positive effect on participants’ perceived ability to write comments.” |  |
| E5_est3 | robustness | text | Linear regression adding educational achievement as a control. |  | 2.6 |  |  |  |  |  | 0.53 | 0.53 | regression_coefficient | points |  |  | 2.3e-05 | 2.3 × 10−5*** |  |  | p. 7 ✓ “Adding educational achievement as a control yielded a coef ﬁcient of 0.53 (p-value = 2.3 × 10−5***) for the treatment variable and a coefﬁcient of 0.049 ( p = 0.153) for education, indicating that while LLM access strongly in ﬂuenced participants ’ self-reported ease of writing, educational attainment did not have a signi ﬁcant effect.” |  |

*Why E5_est2 is the main estimate:* The text explicitly presents this bivariate linear regression coefficient for the effect.

### E6 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported ease of writing a comment, for low education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | main | text | Descriptive comparison of means for low-educated participants. | 100 | 2.58 | 1.21 | 101 | 3.02 | 1.33 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI, while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” |  |

*Why E6_est1 is the main estimate:* Sole descriptive estimate for the low education subgroup.

### E7 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Self-reported ease of writing a comment, for high education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_est1 | main | text | Descriptive comparison of means for high-educated participants. | 93 | 2.62 | 1.11 | 92 | 3.25 | 1.27 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI, while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” |  |

*Why E7_est1 is the main estimate:* Sole descriptive estimate for the high education subgroup.

### E8 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Inaccurate or vague policy summary.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_est1 | main | text | Descriptive percentages for inaccurate or vague policy summary. |  | 31.6 |  |  | 21.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “We coded responses that were confused ( “idk”), vague ( “clean power plan ” or “policy draft”) or incorrect ( “Air Heater and Duct Leakage Control”), ﬁnding that 31.6% of comments submitted by the control group ( N = 61) and 21.2% of those submitted by participants in the treatment group ( N = 41) could not accurately summarize the proposed policy they had read.” |  |

*Why E8_est1 is the main estimate:* Sole descriptive estimate reporting the percentage of inaccurate summaries.

### E9 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: Too many/unclear acronyms/abbreviations.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_est1 | main | Table 1, row Too many/unclear acronyms/ abbreviations | Raw percentage of comments by group. |  | 14.5 |  |  | 10.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Too many/unclear acronyms/ abbreviations \| 28 (14.5%) \| 21 (10.8%)” |  |

*Why E9_est1 is the main estimate:* Sole percentage comparison for this category in Table 1.

### E10 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: Length of policy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_est1 | main | Table 1, row Length of policy | Raw percentage of comments by group. |  | 27.4 |  |  | 27.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Length of policy \| 53 (27.4%) \| 54 (27.9%)” |  |

*Why E10_est1 is the main estimate:* Sole percentage comparison for this category in Table 1.

### E11 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: Unfamiliarity of topic.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_est1 | main | Table 1, row Unfamiliarity of topic | Raw percentage of comments by group. |  | 9.8 |  |  | 6.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Unfamiliarity of topic \| 19 (9.8%) \| 13 (6.7%)” |  |

*Why E11_est1 is the main estimate:* Sole percentage comparison for this category in Table 1.

### E12 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: Jargon/legalese/verbiage.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_est1 | main | Table 1, row Jargon/legalese/verbiage | Raw percentage of comments by group. |  | 33.6 |  |  | 29.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Jargon/legalese/verbiage \| 65 (33.6%) \| 57 (29.5%)” |  |

*Why E12_est1 is the main estimate:* Sole percentage comparison for this category in Table 1.

### E13 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: Formatting.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_est1 | main | Table 1, row Formatting | Raw percentage of comments by group. |  | 9.8 |  |  | 7.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Formatting \| 19 (9.8%) \| 15 (7.7%)” |  |

*Why E13_est1 is the main estimate:* Sole percentage comparison for this category in Table 1.

### E14 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported comprehension challenge: No challenge.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_est1 | main | Table 1, row No challenge | Raw percentage of comments by group. |  | 15.02 |  |  | 18.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “No challenge \| 29 (15.02%) \| 36 (18.6%)” |  |

*Why E14_est1 is the main estimate:* Sole percentage comparison for this category in Table 1.

### E15 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported writing challenge: Not understanding original policy/uninformed.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_est1 | main | Table 2, row Not understanding original policy/ uninformed | Raw percentage of comments by group. |  | 30.5 |  |  | 17.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Not understanding original policy/ uninformed \| 59 (30.5%) \| 34 (17.6%)” |  |

*Why E15_est1 is the main estimate:* Sole percentage comparison for this category in Table 2.

### E16 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported writing challenge: Trouble deciding opinion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_est1 | main | Table 2, row Trouble deciding opinion | Raw percentage of comments by group. |  | 10.3 |  |  | 6.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Trouble deciding opinion \| 20 (10.3%) \| 13 (6.7%)” |  |

*Why E16_est1 is the main estimate:* Sole percentage comparison for this category in Table 2.

### E17 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported writing challenge: Trouble formulating opinion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_est1 | main | Table 2, row Trouble formulating opinion | Raw percentage of comments by group. |  | 22.7 |  |  | 16.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Trouble formulating opinion \| 44 (22.7%) \| 32 (16.5%)” |  |

*Why E17_est1 is the main estimate:* Sole percentage comparison for this category in Table 2.

### E18 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported writing challenge: Finding evidence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_est1 | main | Table 2, row Finding evidence | Raw percentage of comments by group. |  | 3.6 |  |  | 1.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Finding evidence \| 7 (3.6%) \| 3 (1.5%)” |  |

*Why E18_est1 is the main estimate:* Sole percentage comparison for this category in Table 2.

### E19 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Reported writing challenge: No challenges.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_est1 | main | Table 2, row No challenges | Raw percentage of comments by group. |  | 27.4 |  |  | 43 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “No challenges \| 53 (27.4%) \| 83 (43%)” |  |

*Why E19_est1 is the main estimate:* Sole percentage comparison for this category in Table 2.

### E20 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (Human evaluated).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_est1 | main | text | Mixed model providing a precise estimate of impact on overall comment quality. |  |  |  |  |  |  |  | 1.37 | 1.37 | regression_coefficient | units |  |  |  |  |  |  | p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT ’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” |  |

*Why E20_est1 is the main estimate:* The text explicitly states this model provides a precise estimate of impact on quality.

### E21 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (Human evaluated), for low education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_est1 | main | text | Descriptive comparison of means for low-educated participants. | 66 | 1.9 | 1.09 | 69 | 2.69 | 1.12 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69 (SD = 1.12, N = 69).” |  |

*Why E21_est1 is the main estimate:* Sole descriptive estimate for the low education subgroup.

### E22 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (Human evaluated), for high education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_est1 | main | text | Descriptive comparison of means for high-educated participants. | 53 | 2.0 | 1.17 | 53 | 2.88 | 1.08 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored signi ﬁcantly higher at 2.88 (SD = 1.08, N = 53).” |  |

*Why E22_est1 is the main estimate:* Sole descriptive estimate for the high education subgroup.

### E23 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (Human evaluated), for low education vs high education.

*No estimate mapped.*

### E24 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Comment quality: Introduction (Human evaluated).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_est1 | main | text | Regression coefficient for the effect on Introduction quality. |  |  |  |  |  |  |  | 1.12 | 1.12 | regression_coefficient | units |  |  | 0.001 | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why E24_est1 is the main estimate:* Sole estimate for this specific quality sub-dimension.

### E25 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Comment quality: Argumentation (Human evaluated).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_est1 | main | text | Regression coefficient for the effect on Argumentation quality. |  |  |  |  |  |  |  | 1.25 | 1.25 | regression_coefficient | units |  |  | 0.001 | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why E25_est1 is the main estimate:* Sole estimate for this specific quality sub-dimension.

### E26 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Comment quality: Reasoning based on evidence (Human evaluated).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_est1 | main | text | Regression coefficient for the effect on Reasoning based on evidence quality. |  |  |  |  |  |  |  | 1.21 | 1.21 | regression_coefficient | units |  |  | 0.001 | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why E26_est1 is the main estimate:* Sole estimate for this specific quality sub-dimension.

### E27 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Comment quality: Acknowledgment of trade-offs (Human evaluated).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_est1 | main | text | Regression coefficient for the effect on Acknowledgment of trade-offs quality. |  |  |  |  |  |  |  | 1.44 | 1.44 | regression_coefficient | units |  |  | 0.001 | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why E27_est1 is the main estimate:* Sole estimate for this specific quality sub-dimension.

### E28 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Comment quality: Conclusion (Human evaluated).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_est1 | main | text | Regression coefficient for the effect on Conclusion quality. |  |  |  |  |  |  |  | 1.34 | 1.34 | regression_coefficient | units |  |  | 0.001 | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why E28_est1 is the main estimate:* Sole estimate for this specific quality sub-dimension.

### E29 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (AI evaluated).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_est1 | main | text | Descriptive comparison of means and test for significant predictor. | 119 | 2.4 | 0.48 | 122 | 2.83 | 0.65 |  |  |  |  |  |  |  | 2.53e-07 | 2.53 × 10−7*** |  |  | p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an average of 2.83 (SD = 0.65, N = 122). As with the human evaluations, access to ChatGPT was a signi ﬁcant predictor of overall quality ( p = 2.53 × 10−7***)” |  |

*Why E29_est1 is the main estimate:* Sole descriptive estimate for AI evaluated overall quality.

### E30 — In Mock public comment drafting, Treatment (ChatGPT) versus Control (without AI) on Overall quality of comments (AI evaluated), for low education vs high education.

*No estimate mapped.*

### Estimands without a number

- E4: The text describes an interaction between education and ChatGPT access but prints no specific numbers.
- E23: The text states the interaction effect was tested and found not to vary by education, but reports no number.
- E30: The text on page 10 prints the interaction coefficient (-0.304) and p-value, but it was missed in the transcribed Pass B exhibits.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 386 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "inequality" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper includes a second study where the comments were evaluated by humans acting as proxies for policymakers, which supports the outcome measures of the task." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Mock public comment drafting" |
| task_label | "writing_editing" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (without AI)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "participants recruited online, using Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 193 (p. 4 ✓) |
| arm_description | "Completed the reading and writing task without access to generative AI tools." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (ChatGPT)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "participants recruited online, using Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 193 (p. 4 ✓) |
| arm_description | "Provided access to ChatGPT to support reading the policy and writing the comment." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 57 result row(s) (27 reference-arm rows, 52 marked main). Quotes found: 126/126.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Self-reported understanding of the policy document | full sample |  | reference |  | 193 | 2.46 | 1.02 |  |  |  | text |
| T1 | T1 | C | Self-reported understanding of the policy document | full sample |  | supporting |  | 193 | 2.61 | 1.01 |  |  | 0.092 | text |
| T1 | T1 | C | Self-reported understanding of the policy document | full sample |  | main | ✓ |  |  |  | 0.155 |  | 0.135 | text |
| T1 | C |  | Self-reported understanding of the policy document | low education |  | reference | ✓ | 100 | 2.41 | 1.06 |  |  |  | text |
| T1 | T1 | C | Self-reported understanding of the policy document | low education |  | main | ✓ | 101 | 2.45 | 1.03 |  |  |  | text |
| T1 | C |  | Self-reported understanding of the policy document | high education |  | reference | ✓ | 93 | 2.51 | 0.97 |  |  |  | text |
| T1 | T1 | C | Self-reported understanding of the policy document | high education |  | main | ✓ | 92 | 2.79 | 0.97 |  |  |  | text |
| T1 | C |  | Self-reported ease of writing a comment | full sample |  | reference |  | 193 | 2.6 | 1.16 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | full sample |  | supporting |  | 193 | 3.13 | 1.3 |  |  | 4.77 × 10−5*** | text |
| T1 | T1 | C | Self-reported ease of writing a comment | full sample |  | main | ✓ |  |  |  | 0.53 |  | 2.79× 10−5*** | text |
| T1 | T1 | C | Self-reported ease of writing a comment | full sample |  | robustness |  |  |  |  | 0.53 |  | 2.3 × 10−5*** | text |
| T1 | C |  | Self-reported ease of writing a comment | low education |  | reference | ✓ | 100 | 2.58 | 1.21 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | low education |  | main | ✓ | 101 | 3.02 | 1.33 |  |  |  | text |
| T1 | C |  | Self-reported ease of writing a comment | high education |  | reference | ✓ | 93 | 2.62 | 1.11 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | high education |  | main | ✓ | 92 | 3.25 | 1.27 |  |  |  | text |
| T1 | C |  | Inaccurate or vague policy summary | full sample |  | reference | ✓ |  | 31.6 |  |  |  |  | text |
| T1 | T1 | C | Inaccurate or vague policy summary | full sample |  | main | ✓ |  | 21.2 |  |  |  |  | text |
| T1 | C |  | Reported comprehension challenge: Too many/unclear acronyms/abbreviations | full sample |  | reference | ✓ |  | 14.5 |  |  |  |  | Table 1, row Too many/unclear acronyms/ abbreviations |
| T1 | T1 | C | Reported comprehension challenge: Too many/unclear acronyms/abbreviations | full sample |  | main | ✓ |  | 10.8 |  |  |  |  | Table 1, row Too many/unclear acronyms/ abbreviations |
| T1 | C |  | Reported comprehension challenge: Length of policy | full sample |  | reference | ✓ |  | 27.4 |  |  |  |  | Table 1, row Length of policy |
| T1 | T1 | C | Reported comprehension challenge: Length of policy | full sample |  | main | ✓ |  | 27.9 |  |  |  |  | Table 1, row Length of policy |
| T1 | C |  | Reported comprehension challenge: Unfamiliarity of topic | full sample |  | reference | ✓ |  | 9.8 |  |  |  |  | Table 1, row Unfamiliarity of topic |
| T1 | T1 | C | Reported comprehension challenge: Unfamiliarity of topic | full sample |  | main | ✓ |  | 6.7 |  |  |  |  | Table 1, row Unfamiliarity of topic |
| T1 | C |  | Reported comprehension challenge: Jargon/legalese/verbiage | full sample |  | reference | ✓ |  | 33.6 |  |  |  |  | Table 1, row Jargon/legalese/verbiage |
| T1 | T1 | C | Reported comprehension challenge: Jargon/legalese/verbiage | full sample |  | main | ✓ |  | 29.5 |  |  |  |  | Table 1, row Jargon/legalese/verbiage |
| T1 | C |  | Reported comprehension challenge: Formatting | full sample |  | reference | ✓ |  | 9.8 |  |  |  |  | Table 1, row Formatting |
| T1 | T1 | C | Reported comprehension challenge: Formatting | full sample |  | main | ✓ |  | 7.7 |  |  |  |  | Table 1, row Formatting |
| T1 | C |  | Reported comprehension challenge: No challenge | full sample |  | reference | ✓ |  | 15.02 |  |  |  |  | Table 1, row No challenge |
| T1 | T1 | C | Reported comprehension challenge: No challenge | full sample |  | main | ✓ |  | 18.6 |  |  |  |  | Table 1, row No challenge |
| T1 | C |  | Reported writing challenge: Not understanding original policy/uninformed | full sample |  | reference | ✓ |  | 30.5 |  |  |  |  | Table 2, row Not understanding original policy/ uninformed |
| T1 | T1 | C | Reported writing challenge: Not understanding original policy/uninformed | full sample |  | main | ✓ |  | 17.6 |  |  |  |  | Table 2, row Not understanding original policy/ uninformed |
| T1 | C |  | Reported writing challenge: Trouble deciding opinion | full sample |  | reference | ✓ |  | 10.3 |  |  |  |  | Table 2, row Trouble deciding opinion |
| T1 | T1 | C | Reported writing challenge: Trouble deciding opinion | full sample |  | main | ✓ |  | 6.7 |  |  |  |  | Table 2, row Trouble deciding opinion |
| T1 | C |  | Reported writing challenge: Trouble formulating opinion | full sample |  | reference | ✓ |  | 22.7 |  |  |  |  | Table 2, row Trouble formulating opinion |
| T1 | T1 | C | Reported writing challenge: Trouble formulating opinion | full sample |  | main | ✓ |  | 16.5 |  |  |  |  | Table 2, row Trouble formulating opinion |
| T1 | C |  | Reported writing challenge: Finding evidence | full sample |  | reference | ✓ |  | 3.6 |  |  |  |  | Table 2, row Finding evidence |
| T1 | T1 | C | Reported writing challenge: Finding evidence | full sample |  | main | ✓ |  | 1.5 |  |  |  |  | Table 2, row Finding evidence |
| T1 | C |  | Reported writing challenge: No challenges | full sample |  | reference | ✓ |  | 27.4 |  |  |  |  | Table 2, row No challenges |
| T1 | T1 | C | Reported writing challenge: No challenges | full sample |  | main | ✓ |  | 43 |  |  |  |  | Table 2, row No challenges |
| T1 | C |  | Overall quality of comments (Human evaluated) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Overall quality of comments (Human evaluated) | full sample |  | main | ✓ |  |  |  | 1.37 |  |  | text |
| T1 | C |  | Overall quality of comments (Human evaluated) | low education |  | reference | ✓ | 66 | 1.9 | 1.09 |  |  |  | text |
| T1 | T1 | C | Overall quality of comments (Human evaluated) | low education |  | main | ✓ | 69 | 2.69 | 1.12 |  |  |  | text |
| T1 | C |  | Overall quality of comments (Human evaluated) | high education |  | reference | ✓ | 53 | 2.0 | 1.17 |  |  |  | text |
| T1 | T1 | C | Overall quality of comments (Human evaluated) | high education |  | main | ✓ | 53 | 2.88 | 1.08 |  |  |  | text |
| T1 | C |  | Comment quality: Introduction (Human evaluated) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Comment quality: Introduction (Human evaluated) | full sample |  | main | ✓ |  |  |  | 1.12 |  | < 0.001 | text |
| T1 | C |  | Comment quality: Argumentation (Human evaluated) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Comment quality: Argumentation (Human evaluated) | full sample |  | main | ✓ |  |  |  | 1.25 |  | < 0.001 | text |
| T1 | C |  | Comment quality: Reasoning based on evidence (Human evaluated) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Comment quality: Reasoning based on evidence (Human evaluated) | full sample |  | main | ✓ |  |  |  | 1.21 |  | < 0.001 | text |
| T1 | C |  | Comment quality: Acknowledgment of trade-offs (Human evaluated) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Comment quality: Acknowledgment of trade-offs (Human evaluated) | full sample |  | main | ✓ |  |  |  | 1.44 |  | < 0.001 | text |
| T1 | C |  | Comment quality: Conclusion (Human evaluated) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Comment quality: Conclusion (Human evaluated) | full sample |  | main | ✓ |  |  |  | 1.34 |  | < 0.001 | text |
| T1 | C |  | Overall quality of comments (AI evaluated) | full sample |  | reference | ✓ | 119 | 2.4 | 0.48 |  |  |  | text |
| T1 | T1 | C | Overall quality of comments (AI evaluated) | full sample |  | main | ✓ | 122 | 2.83 | 0.65 |  |  | 2.53 × 10−7*** | text |

### Checks: 0 failing, 10 warnings

- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “Control group Frequency (% of comments)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Treatment group Frequency (% of comments)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Control group Frequency (% of comments)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “Treatment group Frequency (% of comments)” of Table 2 is never cited although the panel is in use
- **info** `estimates[E20_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E24_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E25_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E26_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E27_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E28_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 21 of 21
- estimands: 30 in both runs, 0 only here, 0 only in r2
- estimates: 30 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 34 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
