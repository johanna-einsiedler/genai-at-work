# Split extraction, a trial — Whose voice counts? The role of large language models in public commenting (fe119dffd2eb)

Four passes run 2026-11-18 00:49 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 99,589 input and 75,732 output tokens, about $1.11. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Mock public comment drafting | Participants read an executive summary of a proposed environmental rule and wrote a mock public comment in response. Their output and experience were evaluated through self-reports, human graders, and an AI grader. | 386 participants recruited online via Prolific | p. 4 ✓ “In the ﬁrst part of the study, 386 participants engaged with a real policy submitted for public comment in 2019...” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Completed the reading and writing process without the aid of LLMs | Participants recruited online via Prolific | 193 | p. 4 ✓ “half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” | p. 4 ✓ “the other half (N = 193) completing the same task without access to AI tools.” |
| T1 | T1 |  |  | Treatment group | Instructed to use ChatGPT to support the reading and writing process | Participants recruited online via Prolific | 193 | p. 4 ✓ “half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” | p. 4 ✓ “half of the participants (N = 193) having access to ChatGPT” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Self-reported comprehension of the policy document | 1-5 Likert scale | up | subjective |  | secondary_outcome | worker | Survey question | p. 6 ✓ “We compared responses to the question “How well did you understand the policy document you read? ”” |
| O2 | Self-reported ease of writing a comment | 1-5 Likert scale | up | subjective |  | secondary_outcome | worker | Survey question | p. 7 ✓ “We also compared responses to the question, “How easy was it for you to write a comment in response to the policy document? ”” |
| O3 | Inability to accurately summarize the proposed policy | Share of participants | down | performance | error_count | productivity_quality | worker | Coding of open-ended responses | p. 8 ✓ “We coded responses that were confused ( “idk”), vague ( “clean power plan ” or “policy draft”) or incorrect” |
| O4 | Comprehension challenges: Too many/unclear acronyms/abbreviations | Frequency (% of comments) | down | subjective |  | secondary_outcome | worker | Coding of open-ended survey question | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme” |
| O5 | Comprehension challenges: Length of policy | Frequency (% of comments) | down | subjective |  | secondary_outcome | worker | Coding of open-ended survey question | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme” |
| O6 | Comprehension challenges: Unfamiliarity of topic | Frequency (% of comments) | down | subjective |  | secondary_outcome | worker | Coding of open-ended survey question | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme” |
| O7 | Comprehension challenges: Jargon/legalese/verbiage | Frequency (% of comments) | down | subjective |  | secondary_outcome | worker | Coding of open-ended survey question | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme” |
| O8 | Comprehension challenges: Formatting | Frequency (% of comments) | down | subjective |  | secondary_outcome | worker | Coding of open-ended survey question | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme” |
| O9 | Comprehension challenges: No challenge | Frequency (% of comments) | up | subjective |  | secondary_outcome | worker | Coding of open-ended survey question | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme” |
| O10 | Writing challenges: Not understanding original policy/ uninformed | Frequency (% of comments) | down | subjective |  | secondary_outcome | worker | Coding of open-ended survey question | p. 8 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes” |
| O11 | Writing challenges: Trouble deciding opinion | Frequency (% of comments) | down | subjective |  | secondary_outcome | worker | Coding of open-ended survey question | p. 8 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes” |
| O12 | Writing challenges: Trouble formulating opinion | Frequency (% of comments) | down | subjective |  | secondary_outcome | worker | Coding of open-ended survey question | p. 8 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes” |
| O13 | Writing challenges: Finding evidence | Frequency (% of comments) | down | subjective |  | secondary_outcome | worker | Coding of open-ended survey question | p. 8 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes” |
| O14 | Writing challenges: No challenges | Frequency (% of comments) | up | subjective |  | secondary_outcome | worker | Coding of open-ended survey question | p. 8 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes” |
| O15 | Overall comment quality (Human evaluators) | 1-4 scale | up | performance | rating | productivity_quality | output | Rated by human evaluators on a standard rubric | p. 6 ✓ “we asked our “elite” participants to rate the overall quality of the comments on a 1 –4 scale.” |
| O16 | Comment introduction score | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Rated by human evaluators | p. 6 ✓ “Participants were also asked to score each comment on ﬁve qualities of a strong comment... Using a Likert scale from 1 to 5” |
| O17 | Comment argumentation score | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Rated by human evaluators | p. 6 ✓ “Participants were also asked to score each comment on ﬁve qualities of a strong comment... Using a Likert scale from 1 to 5” |
| O18 | Comment use of evidence score | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Rated by human evaluators | p. 6 ✓ “Participants were also asked to score each comment on ﬁve qualities of a strong comment... Using a Likert scale from 1 to 5” |
| O19 | Comment assessment of trade-offs score | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Rated by human evaluators | p. 6 ✓ “Participants were also asked to score each comment on ﬁve qualities of a strong comment... Using a Likert scale from 1 to 5” |
| O20 | Comment conclusions score | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Rated by human evaluators | p. 6 ✓ “Participants were also asked to score each comment on ﬁve qualities of a strong comment... Using a Likert scale from 1 to 5” |
| O21 | Overall comment quality (AI evaluator) | 1-4 scale | up | performance | rating | productivity_quality | output | Rated by ChatGPT | p. 6 ✓ “By way of comparison, we also tasked ChatGPT with reviewing the comments, giving it the same rubric” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment group versus Control group on Self-reported comprehension of the policy document, for full sample | p. 6 ✓ “participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61 (SD = 1.01, N = 193), compared to 2.46 (SD = 1.02, N = 193) for those in the control group” |
| E2 | T1 | T1 vs C | O1 | High-educated |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment group versus Control group on Self-reported comprehension of the policy document, for High-educated | p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT” |
| E3 | T1 | T1 vs C | O1 | Low-educated |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment group versus Control group on Self-reported comprehension of the policy document, for Low-educated | p. 6 ✓ “Similarly, low-educated participants with access to ChatGPT also saw marginal increases in reported comprehension scores compared to participants without access” |
| E4 | T1 | T1 vs C | O1 | interaction between education and ChatGPT access |  | interaction |  |  | In Mock public comment drafting, Treatment group versus Control group on Self-reported comprehension of the policy document, for interaction between education and ChatGPT access | p. 7 ✓ “While these descriptive ﬁndings suggest that AI access may have assisted comprehension for both experimental groups, there was no statistically signiﬁcant interaction between education and ChatGPT access.” |
| E5 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment group versus Control group on Self-reported ease of writing a comment, for full sample | p. 7 ✓ “Participants in the treatment group reported an average response of 3.13 (SD= 1.3, N = 193) compared to 2.60 (SD= 1.16, N = 193) in the control group” |
| E6 | T1 | T1 vs C | O2 | High-educated |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment group versus Control group on Self-reported ease of writing a comment, for High-educated | p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI” |
| E7 | T1 | T1 vs C | O2 | Low-educated |  | ai_vs_no_ai |  | Figure 1 | In Mock public comment drafting, Treatment group versus Control group on Self-reported ease of writing a comment, for Low-educated | p. 7 ✓ “while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” |
| E8 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment group versus Control group on Inability to accurately summarize the proposed policy, for full sample | p. 8 ✓ “ﬁnding that 31.6% of comments submitted by the control group ( N = 61) and 21.2% of those submitted by participants in the treatment group ( N = 41) could not accurately summarize” |
| E9 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: Too many/unclear acronyms/abbreviations, for full sample | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| E10 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: Length of policy, for full sample | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| E11 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: Unfamiliarity of topic, for full sample | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| E12 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: Jargon/legalese/verbiage, for full sample | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| E13 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: Formatting, for full sample | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| E14 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 1 | In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: No challenge, for full sample | p. 8 ✓ “Next, we asked participants, “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| E15 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 2 | In Mock public comment drafting, Treatment group versus Control group on Writing challenges: Not understanding original policy/ uninformed, for full sample | p. 8 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |
| E16 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 2 | In Mock public comment drafting, Treatment group versus Control group on Writing challenges: Trouble deciding opinion, for full sample | p. 8 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |
| E17 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 2 | In Mock public comment drafting, Treatment group versus Control group on Writing challenges: Trouble formulating opinion, for full sample | p. 8 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |
| E18 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 2 | In Mock public comment drafting, Treatment group versus Control group on Writing challenges: Finding evidence, for full sample | p. 8 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |
| E19 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 2 | In Mock public comment drafting, Treatment group versus Control group on Writing challenges: No challenges, for full sample | p. 8 ✓ “When it came to writing the mock comments, answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |
| E20 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (Human evaluators), for full sample | p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT ’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” |
| E21 | T1 | T1 vs C | O15 | more than a high school education |  | ai_vs_no_ai |  | Figure 2 | In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (Human evaluators), for more than a high school education | p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored signi ﬁcantly higher at 2.88” |
| E22 | T1 | T1 vs C | O15 | less than a high school education |  | ai_vs_no_ai |  | Figure 2 | In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (Human evaluators), for less than a high school education | p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69” |
| E23 | T1 | T1 vs C | O15 | interaction between educational attainment and treatment |  | interaction |  |  | In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (Human evaluators), for interaction between educational attainment and treatment | p. 9 ✓ “We also tested this relationship by interacting the educational attainment and treatment variables, ﬁnding that the effect of access to ChatGPT does not vary based on educational attainment” |
| E24 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment group versus Control group on Comment introduction score, for full sample | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |
| E25 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment group versus Control group on Comment argumentation score, for full sample | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |
| E26 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment group versus Control group on Comment use of evidence score, for full sample | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |
| E27 | T1 | T1 vs C | O19 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment group versus Control group on Comment assessment of trade-offs score, for full sample | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |
| E28 | T1 | T1 vs C | O20 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment group versus Control group on Comment conclusions score, for full sample | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |
| E29 | T1 | T1 vs C | O21 | full sample |  | ai_vs_no_ai |  |  | In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (AI evaluator), for full sample | p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an average of 2.83 (SD = 0.65, N = 122).” |
| E30 | T1 | T1 vs C | O21 | interaction between commenter education and treatment |  | interaction |  |  | In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (AI evaluator), for interaction between commenter education and treatment | p. 10 ✓ “Additionally, interacting our treatment variable with an ordinal measure of commenter education yielded a coef ﬁcient of −0.304 ( p = 0.018*), suggesting that the positive effect of ChatGPT access on comment quality is signi ﬁcantly larger” |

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

### E1 — In Mock public comment drafting, Treatment group versus Control group on Self-reported comprehension of the policy document, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | text | Comparison of raw means | 193 | 2.46 | 1.02 | 193 | 2.61 | 1.01 |  |  |  | mean_difference |  |  |  | 0.092 | 0.092 |  |  | p. 6 ✓ “Both groups felt that they understood the policy “slightly well, ” with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61 (SD = 1.01, N = 193), compared to 2.46 (SD = 1.02, N = 193) for those in the control group (without ChatGPT). While the treatment group reported slightly higher” |  |
| est_E1_2 | supporting | text | Bivariate regression model |  |  |  |  |  |  |  | 0.155 | 0.155 | regression_coefficient |  |  |  | 0.135 | 0.135 |  |  | p. 6 ✓ “Similarly, a bivariate regression model assessing the relationship between LLM access and self-reported understanding produced a coef ﬁcient of 0.155 (p = 0.135), further indicating that the treatment had no statistically signi ﬁcant effect on participants ’ self-reported comprehension.” |  |

*Why est_E1_1 is the main estimate:* It is the primary unadjusted group comparison reported first.

### E2 — In Mock public comment drafting, Treatment group versus Control group on Self-reported comprehension of the policy document, for High-educated

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | text | Comparison of raw means | 93 | 2.51 | 0.97 | 92 | 2.79 | 0.97 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT, with average comprehension scores of 2.79 (SD = 0.97, N = 92) and 2.51 (SD = 0.97, N = 93) out of 5, respectively.” |  |

*Why est_E2_1 is the main estimate:* Only estimate reported for this subgroup.

### E3 — In Mock public comment drafting, Treatment group versus Control group on Self-reported comprehension of the policy document, for Low-educated

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | text | Comparison of raw means | 100 | 2.41 | 1.06 | 101 | 2.45 | 1.03 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “Similarly, low-educated participants with access to ChatGPT also saw marginal increases in reported comprehension scores compared to participants without access, from 2.41 (SD = 1.06, N = 100) to 2.45 (SD = 1.03, N = 101).” |  |

*Why est_E3_1 is the main estimate:* Only estimate reported for this subgroup.

### E4 — In Mock public comment drafting, Treatment group versus Control group on Self-reported comprehension of the policy document, for interaction between education and ChatGPT access

*No estimate mapped.*

### E5 — In Mock public comment drafting, Treatment group versus Control group on Self-reported ease of writing a comment, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | text | Comparison of raw means with Wilcoxon test | 193 | 2.6 | 1.16 | 193 | 3.13 | 1.3 |  |  |  | mean_difference |  |  |  |  | 4.77 × 10−5*** |  |  | p. 7 ✓ “Participants in the treatment group reported an average response of 3.13 (SD= 1.3, N = 193) compared to 2.60 (SD= 1.16, N = 193) in the control group, and a Wilcoxon rank-sum test yielded a p-value of 4.77 × 10−5***.” |  |
| est_E5_2 | supporting | text | Bivariate linear regression |  |  |  |  |  |  |  | 0.53 | 0.53 | regression_coefficient |  |  |  |  | 2.79× 10−5*** |  |  | p. 7 ✓ “A bivariate linear regression with self-reported ease of writing a comment as the dependent variable and treatmentgroup assignment as the independent variable generated a coef ﬁcient of 0.53 ( p = 2.79× 10−5***), further demonstrating that ChatGPT access had a highly signiﬁcant positive effect on participants’ perceived ability to write comments.” |  |
| est_E5_3 | robustness | text | Regression controlling for education |  |  |  |  |  |  |  | 0.53 | 0.53 | regression_coefficient |  |  |  |  | 2.3 × 10−5*** |  |  | p. 7 ✓ “Adding educational achievement as a control yielded a coef ﬁcient of 0.53 (p-value = 2.3 × 10−5***) for the treatment variable...” |  |

*Why est_E5_1 is the main estimate:* Primary comparison of raw means reported first.

### E6 — In Mock public comment drafting, Treatment group versus Control group on Self-reported ease of writing a comment, for High-educated

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | text | Comparison of raw means | 93 | 2.62 | 1.11 | 92 | 3.25 | 1.27 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI” |  |

*Why est_E6_1 is the main estimate:* Only estimate reported for this subgroup.

### E7 — In Mock public comment drafting, Treatment group versus Control group on Self-reported ease of writing a comment, for Low-educated

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | text | Comparison of raw means | 100 | 2.58 | 1.21 | 101 | 3.02 | 1.33 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” |  |

*Why est_E7_1 is the main estimate:* Only estimate reported for this subgroup.

### E8 — In Mock public comment drafting, Treatment group versus Control group on Inability to accurately summarize the proposed policy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | text | Comparison of group percentages |  | 31.6 |  |  | 21.2 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “We coded responses that were confused ( “idk”), vague ( “clean power plan ” or “policy draft”) or incorrect ( “Air Heater and Duct Leakage Control”), ﬁnding that 31.6% of comments submitted by the control group ( N = 61) and 21.2% of those submitted by participants in the treatment group ( N = 41) could not accurately summarize the proposed policy they had read.” |  |

*Why est_E8_1 is the main estimate:* Only estimate reported for this outcome.

### E9 — In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: Too many/unclear acronyms/abbreviations, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_1 | main | Table 1, col Treatment group Frequency (% of comments), row Too many/unclear acronyms/ abbreviations | Group percentages |  | 14.5 |  |  | 10.8 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “Too many/unclear acronyms/ abbreviations \| 28 (14.5%) \| 21 (10.8%)” |  |

*Why est_E9_1 is the main estimate:* Only estimate reported for this outcome in the table.

### E10 — In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: Length of policy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | Table 1, col Treatment group Frequency (% of comments), row Length of policy | Group percentages |  | 27.4 |  |  | 27.9 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “Length of policy \| 53 (27.4%) \| 54 (27.9%)” |  |

*Why est_E10_1 is the main estimate:* Only estimate reported for this outcome in the table.

### E11 — In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: Unfamiliarity of topic, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | Table 1, col Treatment group Frequency (% of comments), row Unfamiliarity of topic | Group percentages |  | 9.8 |  |  | 6.7 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “Unfamiliarity of topic \| 19 (9.8%) \| 13 (6.7%)” |  |

*Why est_E11_1 is the main estimate:* Only estimate reported for this outcome in the table.

### E12 — In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: Jargon/legalese/verbiage, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 1, col Treatment group Frequency (% of comments), row Jargon/legalese/verbiage | Group percentages |  | 33.6 |  |  | 29.5 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “Jargon/legalese/verbiage \| 65 (33.6%) \| 57 (29.5%)” |  |

*Why est_E12_1 is the main estimate:* Only estimate reported for this outcome in the table.

### E13 — In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: Formatting, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | Table 1, col Treatment group Frequency (% of comments), row Formatting | Group percentages |  | 9.8 |  |  | 7.7 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “Formatting \| 19 (9.8%) \| 15 (7.7%)” |  |

*Why est_E13_1 is the main estimate:* Only estimate reported for this outcome in the table.

### E14 — In Mock public comment drafting, Treatment group versus Control group on Comprehension challenges: No challenge, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | Table 1, col Treatment group Frequency (% of comments), row No challenge | Group percentages |  | 15.02 |  |  | 18.6 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “No challenge \| 29 (15.02%) \| 36 (18.6%)” |  |

*Why est_E14_1 is the main estimate:* Only estimate reported for this outcome in the table.

### E15 — In Mock public comment drafting, Treatment group versus Control group on Writing challenges: Not understanding original policy/ uninformed, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | Table 2, col Treatment group Frequency (% of comments), row Not understanding original policy/ uninformed | Group percentages |  | 30.5 |  |  | 17.6 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “Not understanding original policy/ uninformed \| 59 (30.5%) \| 34 (17.6%)” |  |

*Why est_E15_1 is the main estimate:* Only estimate reported for this outcome in the table.

### E16 — In Mock public comment drafting, Treatment group versus Control group on Writing challenges: Trouble deciding opinion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_1 | main | Table 2, col Treatment group Frequency (% of comments), row Trouble deciding opinion | Group percentages |  | 10.3 |  |  | 6.7 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “Trouble deciding opinion \| 20 (10.3%) \| 13 (6.7%)” |  |

*Why est_E16_1 is the main estimate:* Only estimate reported for this outcome in the table.

### E17 — In Mock public comment drafting, Treatment group versus Control group on Writing challenges: Trouble formulating opinion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | Table 2, col Treatment group Frequency (% of comments), row Trouble formulating opinion | Group percentages |  | 22.7 |  |  | 16.5 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “Trouble formulating opinion \| 44 (22.7%) \| 32 (16.5%)” |  |

*Why est_E17_1 is the main estimate:* Only estimate reported for this outcome in the table.

### E18 — In Mock public comment drafting, Treatment group versus Control group on Writing challenges: Finding evidence, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | Table 2, col Treatment group Frequency (% of comments), row Finding evidence | Group percentages |  | 3.6 |  |  | 1.5 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “Finding evidence \| 7 (3.6%) \| 3 (1.5%)” |  |

*Why est_E18_1 is the main estimate:* Only estimate reported for this outcome in the table.

### E19 — In Mock public comment drafting, Treatment group versus Control group on Writing challenges: No challenges, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | Table 2, col Treatment group Frequency (% of comments), row No challenges | Group percentages |  | 27.4 |  |  | 43 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “No challenges \| 53 (27.4%) \| 83 (43%)” |  |

*Why est_E19_1 is the main estimate:* Only estimate reported for this outcome in the table.

### E20 — In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (Human evaluators), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | text | Bivariate cumulative link mixed model |  |  |  |  |  |  |  | 1.37 | 1.37 | regression_coefficient |  |  |  |  |  |  |  | p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT ’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” |  |

*Why est_E20_1 is the main estimate:* The primary effect estimate from the mixed model reported in the text.

### E21 — In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (Human evaluators), for more than a high school education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | text | Comparison of raw means | 53 | 2.0 | 1.17 | 53 | 2.88 | 1.08 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored signi ﬁcantly higher at 2.88 (SD = 1.08, N = 53).” |  |

*Why est_E21_1 is the main estimate:* Only estimate reported for this subgroup.

### E22 — In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (Human evaluators), for less than a high school education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | text | Comparison of raw means | 66 | 1.9 | 1.09 | 69 | 2.69 | 1.12 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69 (SD = 1.12, N = 69).” |  |

*Why est_E22_1 is the main estimate:* Only estimate reported for this subgroup.

### E23 — In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (Human evaluators), for interaction between educational attainment and treatment

*No estimate mapped.*

### E24 — In Mock public comment drafting, Treatment group versus Control group on Comment introduction score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_1 | main | text | Mixed model regression |  |  |  |  |  |  |  | 1.12 | 1.12 | regression_coefficient |  |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why est_E24_1 is the main estimate:* Only estimate reported for this specific comment quality.

### E25 — In Mock public comment drafting, Treatment group versus Control group on Comment argumentation score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_1 | main | text | Mixed model regression |  |  |  |  |  |  |  | 1.25 | 1.25 | regression_coefficient |  |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why est_E25_1 is the main estimate:* Only estimate reported for this specific comment quality.

### E26 — In Mock public comment drafting, Treatment group versus Control group on Comment use of evidence score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26_1 | main | text | Mixed model regression |  |  |  |  |  |  |  | 1.21 | 1.21 | regression_coefficient |  |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why est_E26_1 is the main estimate:* Only estimate reported for this specific comment quality.

### E27 — In Mock public comment drafting, Treatment group versus Control group on Comment assessment of trade-offs score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_1 | main | text | Mixed model regression |  |  |  |  |  |  |  | 1.44 | 1.44 | regression_coefficient |  |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why est_E27_1 is the main estimate:* Only estimate reported for this specific comment quality.

### E28 — In Mock public comment drafting, Treatment group versus Control group on Comment conclusions score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_1 | main | text | Mixed model regression |  |  |  |  |  |  |  | 1.34 | 1.34 | regression_coefficient |  |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why est_E28_1 is the main estimate:* Only estimate reported for this specific comment quality.

### E29 — In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (AI evaluator), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_1 | main | text | Comparison of raw means | 119 | 2.4 | 0.48 | 122 | 2.83 | 0.65 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an average of 2.83 (SD = 0.65, N = 122).” |  |
| est_E29_2 | supporting | text | Regression model |  |  |  |  |  |  |  |  |  | regression_coefficient |  |  |  |  | 2.53 × 10−7*** |  |  | p. 10 ✓ “As with the human evaluations, access to ChatGPT was a signi ﬁcant predictor of overall quality ( p = 2.53 × 10−7***) whereas participant education had no signiﬁcant effect.” |  |

*Why est_E29_1 is the main estimate:* The primary comparison of raw means for the AI evaluator.

### E30 — In Mock public comment drafting, Treatment group versus Control group on Overall comment quality (AI evaluator), for interaction between commenter education and treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_1 | main | text | Interaction model |  |  |  |  |  |  |  | −0.304 | -0.304 | interaction |  |  |  |  | 0.018* |  |  | p. 10 ✓ “Additionally, interacting our treatment variable with an ordinal measure of commenter education yielded a coef ﬁcient of −0.304 ( p = 0.018*), suggesting that the positive effect of ChatGPT access on comment quality is signi ﬁcantly larger for Figure 2. Impact of AI on evaluator ratings. Note” |  |

*Why est_E30_1 is the main estimate:* Only estimate reported for this interaction.

### Estimands without a number

- E4: The text mentions there was no statistically significant interaction but does not print the number.
- E23: The text states the effect does not vary based on educational attainment but prints no number for the interaction.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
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
| incentivized | "not_stated" |
| focus_topic | "inequality" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Study 2 evaluates comments generated from Study 1 using both human evaluators ('policy elites') and an AI grader." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Mock public comment drafting" |
| task_label | "persuasion_negotiation" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Study 2 then had a separate sample of 43 'policy elite' evaluators (students/staff from a top 20 NE university) grade a subset of these comments. A sample of comments was also graded by ChatGPT." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "Participants recruited online via Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 193 (p. 4 ✓) |
| arm_description | "Completed the reading and writing process without the aid of LLMs" (p. 4 ✓) |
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
| sample_population | "Participants recruited online via Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 193 (p. 4 ✓) |
| arm_description | "Instructed to use ChatGPT to support the reading and writing process" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 60 result row(s) (28 reference-arm rows, 56 marked main). Quotes found: 130/130.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Self-reported comprehension of the policy document | full sample |  | reference | ✓ | 193 | 2.46 | 1.02 |  |  |  | text |
| T1 | T1 | C | Self-reported comprehension of the policy document | full sample |  | main | ✓ | 193 | 2.61 | 1.01 |  |  | 0.092 | text |
| T1 | T1 | C | Self-reported comprehension of the policy document | full sample |  | supporting |  |  |  |  | 0.155 |  | 0.135 | text |
| T1 | C |  | Self-reported comprehension of the policy document | High-educated |  | reference | ✓ | 93 | 2.51 | 0.97 |  |  |  | text |
| T1 | T1 | C | Self-reported comprehension of the policy document | High-educated |  | main | ✓ | 92 | 2.79 | 0.97 |  |  |  | text |
| T1 | C |  | Self-reported comprehension of the policy document | Low-educated |  | reference | ✓ | 100 | 2.41 | 1.06 |  |  |  | text |
| T1 | T1 | C | Self-reported comprehension of the policy document | Low-educated |  | main | ✓ | 101 | 2.45 | 1.03 |  |  |  | text |
| T1 | C |  | Self-reported ease of writing a comment | full sample |  | reference | ✓ | 193 | 2.6 | 1.16 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | full sample |  | main | ✓ | 193 | 3.13 | 1.3 |  |  | 4.77 × 10−5*** | text |
| T1 | T1 | C | Self-reported ease of writing a comment | full sample |  | supporting |  |  |  |  | 0.53 |  | 2.79× 10−5*** | text |
| T1 | T1 | C | Self-reported ease of writing a comment | full sample |  | robustness |  |  |  |  | 0.53 |  | 2.3 × 10−5*** | text |
| T1 | C |  | Self-reported ease of writing a comment | High-educated |  | reference | ✓ | 93 | 2.62 | 1.11 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | High-educated |  | main | ✓ | 92 | 3.25 | 1.27 |  |  |  | text |
| T1 | C |  | Self-reported ease of writing a comment | Low-educated |  | reference | ✓ | 100 | 2.58 | 1.21 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | Low-educated |  | main | ✓ | 101 | 3.02 | 1.33 |  |  |  | text |
| T1 | C |  | Inability to accurately summarize the proposed policy | full sample |  | reference | ✓ |  | 31.6 |  |  |  |  | text |
| T1 | T1 | C | Inability to accurately summarize the proposed policy | full sample |  | main | ✓ |  | 21.2 |  |  |  |  | text |
| T1 | C |  | Comprehension challenges: Too many/unclear acronyms/abbreviations | full sample |  | reference | ✓ |  | 14.5 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Too many/unclear acronyms/ abbreviations |
| T1 | T1 | C | Comprehension challenges: Too many/unclear acronyms/abbreviations | full sample |  | main | ✓ |  | 10.8 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Too many/unclear acronyms/ abbreviations |
| T1 | C |  | Comprehension challenges: Length of policy | full sample |  | reference | ✓ |  | 27.4 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Length of policy |
| T1 | T1 | C | Comprehension challenges: Length of policy | full sample |  | main | ✓ |  | 27.9 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Length of policy |
| T1 | C |  | Comprehension challenges: Unfamiliarity of topic | full sample |  | reference | ✓ |  | 9.8 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Unfamiliarity of topic |
| T1 | T1 | C | Comprehension challenges: Unfamiliarity of topic | full sample |  | main | ✓ |  | 6.7 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Unfamiliarity of topic |
| T1 | C |  | Comprehension challenges: Jargon/legalese/verbiage | full sample |  | reference | ✓ |  | 33.6 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Jargon/legalese/verbiage |
| T1 | T1 | C | Comprehension challenges: Jargon/legalese/verbiage | full sample |  | main | ✓ |  | 29.5 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Jargon/legalese/verbiage |
| T1 | C |  | Comprehension challenges: Formatting | full sample |  | reference | ✓ |  | 9.8 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Formatting |
| T1 | T1 | C | Comprehension challenges: Formatting | full sample |  | main | ✓ |  | 7.7 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row Formatting |
| T1 | C |  | Comprehension challenges: No challenge | full sample |  | reference | ✓ |  | 15.02 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row No challenge |
| T1 | T1 | C | Comprehension challenges: No challenge | full sample |  | main | ✓ |  | 18.6 |  |  |  |  | Table 1, col Treatment group Frequency (% of comments), row No challenge |
| T1 | C |  | Writing challenges: Not understanding original policy/ uninformed | full sample |  | reference | ✓ |  | 30.5 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Not understanding original policy/ uninformed |
| T1 | T1 | C | Writing challenges: Not understanding original policy/ uninformed | full sample |  | main | ✓ |  | 17.6 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Not understanding original policy/ uninformed |
| T1 | C |  | Writing challenges: Trouble deciding opinion | full sample |  | reference | ✓ |  | 10.3 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble deciding opinion |
| T1 | T1 | C | Writing challenges: Trouble deciding opinion | full sample |  | main | ✓ |  | 6.7 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble deciding opinion |
| T1 | C |  | Writing challenges: Trouble formulating opinion | full sample |  | reference | ✓ |  | 22.7 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble formulating opinion |
| T1 | T1 | C | Writing challenges: Trouble formulating opinion | full sample |  | main | ✓ |  | 16.5 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Trouble formulating opinion |
| T1 | C |  | Writing challenges: Finding evidence | full sample |  | reference | ✓ |  | 3.6 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Finding evidence |
| T1 | T1 | C | Writing challenges: Finding evidence | full sample |  | main | ✓ |  | 1.5 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row Finding evidence |
| T1 | C |  | Writing challenges: No challenges | full sample |  | reference | ✓ |  | 27.4 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row No challenges |
| T1 | T1 | C | Writing challenges: No challenges | full sample |  | main | ✓ |  | 43 |  |  |  |  | Table 2, col Treatment group Frequency (% of comments), row No challenges |
| T1 | C |  | Overall comment quality (Human evaluators) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Overall comment quality (Human evaluators) | full sample |  | main | ✓ |  |  |  | 1.37 |  |  | text |
| T1 | C |  | Overall comment quality (Human evaluators) | more than a high school education |  | reference | ✓ | 53 | 2.0 | 1.17 |  |  |  | text |
| T1 | T1 | C | Overall comment quality (Human evaluators) | more than a high school education |  | main | ✓ | 53 | 2.88 | 1.08 |  |  |  | text |
| T1 | C |  | Overall comment quality (Human evaluators) | less than a high school education |  | reference | ✓ | 66 | 1.9 | 1.09 |  |  |  | text |
| T1 | T1 | C | Overall comment quality (Human evaluators) | less than a high school education |  | main | ✓ | 69 | 2.69 | 1.12 |  |  |  | text |
| T1 | C |  | Comment introduction score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Comment introduction score | full sample |  | main | ✓ |  |  |  | 1.12 |  | < 0.001 | text |
| T1 | C |  | Comment argumentation score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Comment argumentation score | full sample |  | main | ✓ |  |  |  | 1.25 |  | < 0.001 | text |
| T1 | C |  | Comment use of evidence score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Comment use of evidence score | full sample |  | main | ✓ |  |  |  | 1.21 |  | < 0.001 | text |
| T1 | C |  | Comment assessment of trade-offs score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Comment assessment of trade-offs score | full sample |  | main | ✓ |  |  |  | 1.44 |  | < 0.001 | text |
| T1 | C |  | Comment conclusions score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Comment conclusions score | full sample |  | main | ✓ |  |  |  | 1.34 |  | < 0.001 | text |
| T1 | C |  | Overall comment quality (AI evaluator) | full sample |  | reference | ✓ | 119 | 2.4 | 0.48 |  |  |  | text |
| T1 | T1 | C | Overall comment quality (AI evaluator) | full sample |  | main | ✓ | 122 | 2.83 | 0.65 |  |  |  | text |
| T1 | T1 | C | Overall comment quality (AI evaluator) | full sample |  | supporting |  |  |  |  |  |  | 2.53 × 10−7*** | text |
| T1 | C |  | Overall comment quality (AI evaluator) | interaction between commenter education and treatment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Overall comment quality (AI evaluator) | interaction between commenter education and treatment |  | main | ✓ |  |  |  | −0.304 |  | 0.018* | text |

### Checks: 0 failing, 4 warnings

- **warn** `tasks[0].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 0.092 is on the cited page but not in the quote
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “Control group Frequency (% of comments)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Control group Frequency (% of comments)” of Table 2 is never cited although the panel is in use
- **warn** `estimates[est_E5_3]` duplicate_estimate: same numbers as est_E5_2 under estimand E5

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 21 of 21
- estimands: 30 in both runs, 0 only here, 0 only in r2
- estimates: 27 stable, 2 with a differing field, 3 without a counterpart in r2, 5 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 33 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[16]`: estimate est_E8_1: run r2 gives n_ref=61, n_treat=41
- `tasks[0].results[38]`: estimate est_E19_1: run r2 gives mean_treat=43.0
- `tasks[0].task_label`: 'persuasion_negotiation' by 2 of 3 readings; also writing (1)
