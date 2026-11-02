# Split extraction, a trial — Whose voice counts? The role of large language models in public commenting (fe119dffd2eb)

Four passes run 2026-11-02 07:03 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 101,274 input and 66,026 output tokens, about $0.99. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Reading policy and writing mock comment | Participants read the executive summary of the 2019 Repeal of the Clean Power Plan and wrote a mock comment in response to a federal agency. These comments were subsequently evaluated both by human graders and by ChatGPT. | 386 online participants recruited from Prolific | p. 4 ✓ “In the first part of the study, 386 participants engaged with a real policy submitted for public comment in 2019, with half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | without access to AI tools | online participants from Prolific | 193 | p. 4 ✓ “the other half (N = 193) completing the same task without access to AI tools.” | p. 4 ✓ “the other half (N = 193) completing the same task without access to AI tools.” |
| T1 | T1 |  |  | Treatment group | access to ChatGPT to support reading and writing | online participants from Prolific | 193 | p. 4 ✓ “half of the participants (N = 193) having access to ChatGPT,” | p. 4 ✓ “half of the participants (N = 193) having access to ChatGPT,” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Self-reported understanding of the policy document | 1-5 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported survey question | p. 5 ✓ “we asked how well they understood the policy document, what they identified as the main policies being proposed” |
| O2 | Self-reported ease of writing a comment | 1-5 Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported survey question | p. 5 ✓ “what challenges they faced in reading the policy and writing the comment, and the ease with which they wrote the comment.” |
| O3 | Inability to accurately summarize the main policies proposed | percentage of participants | down | performance | error_count | productivity_quality | output | Coding of open-ended survey responses | p. 8 ✓ “We coded responses that were confused (“idk”), vague (“clean power plan” or “policy draft”) or incorrect” |
| O4 | Overall quality of the comments | 1-4 Likert scale | up | performance | rating | productivity_quality | output | Human evaluator ratings based on a standard rubric | p. 6 ✓ “We asked our “elite” participants to rate the overall quality of the comments on a 1–4 scale.” |
| O5 | Quality of comment components (introduction, argumentation, evidence, trade-offs, conclusion) | 1-5 Likert scale | up | performance | rating | productivity_quality | output | Human evaluator ratings based on a standard rubric | p. 6 ✓ “These questions asked participants to what degree they agreed or disagreed that the comment’s introduction, argumentation, reasoning based on evidence, acknowledgment of trade-offs, and conclusion met the rubrics standard of a “strong” comment.” |
| O6 | Overall quality of the comments as evaluated by ChatGPT | 1-4 Likert scale | up | performance | rating | productivity_quality | output | ChatGPT evaluation using the same rubric as human evaluators | p. 6 ✓ “By way of comparison, we also tasked ChatGPT with reviewing the comments, giving it the same rubric that we had given the human evaluators.” |
| O7 | Frequency of reported comprehension challenges | percentage of comments | down | subjective |  | secondary_outcome | worker | Coding of open-ended survey responses to classify themes | p. 8 ✓ “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| O8 | Frequency of reported writing challenges | percentage of comments | down | subjective |  | secondary_outcome | worker | Coding of open-ended survey responses to classify themes | p. 8 ✓ “answers to the question “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Figure 1 | In Task 1, T1 versus C1 on self-reported understanding of the policy document for the full sample. | p. 6 ✓ “While the treatment group reported slightly higher levels of understanding compared to the control group, this difference was not statistically significant; a Wilcoxon rank-sum test revealed a p-value of 0.092.” |
| E2 | T1 | T1 vs C | O1 | high-educated participants |  | ai_vs_no_ai | itt | Figure 1 | In Task 1, T1 versus C1 on self-reported understanding of the policy document for high-educated participants. | p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT” |
| E3 | T1 | T1 vs C | O1 | low-educated participants |  | ai_vs_no_ai | itt | Figure 1 | In Task 1, T1 versus C1 on self-reported understanding of the policy document for low-educated participants. | p. 6 ✓ “Similarly, low-educated participants with access to ChatGPT also saw marginal increases in reported comprehension scores” |
| E4 | T1 | T1 vs C | O1 | full sample |  | interaction | itt |  | In Task 1, T1 versus C1 on self-reported understanding of the policy document, interaction with education for the full sample. | p. 7 ✓ “While these descriptive findings suggest that AI access may have assisted comprehension for both experimental groups, there was no statistically significant interaction between education and ChatGPT access.” |
| E5 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Figure 1 | In Task 1, T1 versus C1 on self-reported ease of writing a comment for the full sample. | p. 7 ✓ “A bivariate linear regression with self-reported ease of writing a comment as the dependent variable and treatmentgroup assignment as the independent variable generated a coefficient of 0.53” |
| E6 | T1 | T1 vs C | O2 | high-educated participants |  | ai_vs_no_ai | itt | Figure 1 | In Task 1, T1 versus C1 on self-reported ease of writing a comment for high-educated participants. | p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI,” |
| E7 | T1 | T1 vs C | O2 | low-educated participants |  | ai_vs_no_ai | itt | Figure 1 | In Task 1, T1 versus C1 on self-reported ease of writing a comment for low-educated participants. | p. 7 ✓ “while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” |
| E8 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt |  | In Task 1, T1 versus C1 on inability to accurately summarize the main policies proposed for the full sample. | p. 8 ✓ “finding that 31.6% of comments submitted by the control group ( N = 61) and 21.2% of those submitted by participants in the treatment group ( N = 41) could not accurately summarize the proposed policy they had read.” |
| E9 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Figure 2 | In Task 1, T1 versus C1 on overall quality of the comments for the full sample. | p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” |
| E10 | T1 | T1 vs C | O4 | participants with more than a high school education |  | ai_vs_no_ai | itt | Figure 2 | In Task 1, T1 versus C1 on overall quality of the comments for participants with more than a high school education. | p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored significantly higher at 2.88 (SD = 1.08, N = 53).” |
| E11 | T1 | T1 vs C | O4 | participants with less than a high school education |  | ai_vs_no_ai | itt | Figure 2 | In Task 1, T1 versus C1 on overall quality of the comments for participants with less than a high school education. | p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69 (SD = 1.12, N = 69).” |
| E12 | T1 | T1 vs C | O4 | full sample |  | interaction | itt |  | In Task 1, T1 versus C1 on overall quality of the comments, interaction with educational attainment for the full sample. | p. 9 ✓ “We also tested this relationship by interacting the educational attainment and treatment variables, finding that the effect of access to ChatGPT does not vary based on educational attainment” |
| E13 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt |  | In Task 1, T1 versus C1 on quality of comment components for the full sample. | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units” |
| E14 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt |  | In Task 1, T1 versus C1 on overall quality of the comments as evaluated by ChatGPT for the full sample. | p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an average of 2.83 (SD = 0.65, N = 122).” |
| E15 | T1 | T1 vs C | O6 | full sample |  | interaction | itt |  | In Task 1, T1 versus C1 on overall quality of the comments as evaluated by ChatGPT, interaction with education for the full sample. | p. 10 ✓ “interacting our treatment variable with an ordinal measure of commenter education yielded a coefficient of −0.304” |
| E16 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Task 1, T1 versus C1 on frequency of reported comprehension challenges for the full sample. | p. 8 ✓ “What challenges, if any, did you face while reading the policy?, ” classifying responses by theme and counting them as shown in Table 1.” |
| E17 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 2 | In Task 1, T1 versus C1 on frequency of reported writing challenges for the full sample. | p. 8 ✓ “What challenges, if any, did you face while writing your comment? ” also revealed common themes and patterns, as illustrated in Table 2.” |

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

### Figure 2 (p. 10) — Impact of AI on evaluator ratings.

Note. Based on Likert scale: 1 = Poor, 2 = Fair, 3 = Good, and 4 = Excellent.

### Numbers stated in the text

- p. 4 ✓ “In the ﬁrst part of the study, 386 participants engaged with a real policy submitted for public comment in 2019, with half of the participants (N = 193) having access to ChatGPT, and the other half (N = 193) completing the same task without access to AI tools.” — Study 1 participant assignment
- p. 5 ✓ “Our sample had a nearly 50/50 split in terms of participants who had completed a high school education or less (i.e. no formal education, secondary education, N = 201 or 52%) and those who had completed additional schooling beyond high school (i.e. technical/community college, undergraduate degree, graduate degree, and PhD or equivalent, N = 185 or 48%).” — Sample educational background
- p. 5 ✓ “Of the 386 participants in Study 1, 185 identi ﬁed as women (47.9%), 188 as men (48.7%), 11 as nonbinary or third gender (2.9%), and 2 preferred not to indicate their gender (0.5%).” — Sample gender demographics
- p. 5 ✓ “Participants ’ ages also varied; 118 (30.5%) were 18–29 years old, 173 (44.8%) were 30 –44 years old, 73 (18.9%) were 45 –60 years old, and 16 (4.14%) were 61 years or older.” — Sample age demographics
- p. 5 ✓ “Sixty-four participants (16.5%) reported not having used LLMs before, 317 (82.1%) had previously used these tools, and 5 (1.29%) reported not knowing.” — Sample prior LLM experience
- p. 5 ✓ “Among the 317 participants with previous experience working with LLMs, 304 answered a follow-up question about whether they had used these models for reading comprehension or writing.” — Sample follow-up response count
- p. 5 ✓ “In total, 213 (70.1%) reported having used LLMs for these purposes, while 91 (29.9%) did not.” — Sample prior LLM use for reading/writing
- p. 6 ✓ “For the second study, we recruited 43 evaluators from a top 20 Northeast US university to serve as proxies for the policymakers responsible for reading and evaluating public comments.” — Study 2 evaluator sample size
- p. 6 ✓ “In terms of educational attainment of the evaluators, 5 participants (11.6%) are currently enrolled in an undergraduate program, 15 (34.9%) have completed an undergraduate degree, 16 (37.2%) had completed some type of graduate degree (e.g. MA, MSc, MPhil, MBA), and 5 (11.6%) had received a doctoral degree.” — Evaluator educational background
- p. 6 ✓ “Individuals were randomly assigned to a set of six comments submitted by participants in the previous phase of the study—three written with the aid of ChatGPT and three written without AI.” — Random assignment of comments
- p. 6 ✓ “First, we compare the results of individuals who read and responded to the policy proposal with ChatGPT ( N = 193) and without the aid of LLMs ( N = 193).” — Sample sizes for experimental groups
- p. 6 ✓ “Both groups felt that they understood the policy “slightly well, ” with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61 (SD = 1.01, N = 193), compared to 2.46 (SD = 1.02, N = 193) for those in the control group (without ChatGPT).” — Self-reported understanding scores
- p. 6 ✓ “While the treatment group reported slightly higher levels of understanding compared to the control group, this difference was not statistically signi ﬁcant; a Wilcoxon rank-sum test revealed a p-value of 0.092.” — P-value for understanding difference
- p. 6 ✓ “Similarly, a bivariate regression model assessing the relationship between LLM access and self-reported understanding produced a coef ﬁcient of 0.155 (p = 0.135), further indicating that the treatment had no statistically signi ﬁcant effect on participants ’ self-reported comprehension.” — Regression coefficient for LLM access on understanding
- p. 6 ✓ “When education was included as a control, it had a measurable and positive effect on participants ’ reported comprehension (p = 0.0134*), indicating that participants with higher levels of education were more likely to report a better ability to understand the document.” — Effect of education on comprehension
- p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT, with average comprehension scores of 2.79 (SD = 0.97, N = 92) and 2.51 (SD = 0.97, N = 93) out of 5, respectively.” — Comprehension scores for high-educated participants
- p. 7 ✓ “Participants in the treatment group reported an average response of 3.13 (SD= 1.3, N = 193) compared to 2.60 (SD= 1.16, N = 193) in the control group, and a Wilcoxon rank-sum test yielded a p-value of 4.77 × 10−5***.” — Self-reported ease of writing scores
- p. 7 ✓ “A bivariate linear regression with self-reported ease of writing a comment as the dependent variable and treatmentgroup assignment as the independent variable generated a coef ﬁcient of 0.53 ( p = 2.79× 10−5***), further demonstrating that ChatGPT access had a highly signiﬁcant positive effect on participants’ perceived ability to write comments.” — Effect of ChatGPT access on perceived writing ease
- p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI, while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” — Perceived ease of writing by education level
- p. 7 ✓ “Adding educational achievement as a control yielded a coef ﬁcient of 0.53 (p-value = 2.3 × 10 −5***) for the treatment variable and a coefﬁcient of 0.049 ( p = 0.153) for education, indicating that while LLM access strongly in ﬂuenced participants ’ self-reported ease of writing, educational attainment did not have a signi ﬁcant effect.” — Regression coefficients for writing ease
- p. 7 ✓ “The treatment effect remains highly statistically signi ﬁcant ( p < 0.001) when education, gender, race, income, and political ideology were included as control variables in the model, and these results were consistent when education was measured as a binary variable.” — Robustness of treatment effect on writing ease
- p. 8 ✓ “We coded responses that were confused ( “idk”), vague ( “clean power plan ” or “policy draft”) or incorrect ( “Air Heater and Duct Leakage Control”), ﬁnding that 31.6% of comments submitted by the control group ( N = 61) and 21.2% of those submitted by participants in the treatment group ( N = 41) could not accurately summarize the proposed policy they had read.” — Percentage of inaccurate policy summaries
- p. 8 ✓ “Approximately 10% more participants in the control group provided inaccurate responses compared to the treatment group, suggesting that access to LLMs may have enhanced participant understanding or, at the very least, increased conﬁdence in comprehending the assigned policy.” — Difference in inaccurate response rates
- p. 8 ✓ “The average response to the question, “How helpful was ChatGPT 3.5 in understanding the policy document? ” was 4.09 (SD = 1.04, N = 193) out of 5.0, indicating that most participants found ChatGPT to be “very helpful. ”” — Perceived helpfulness of ChatGPT for understanding
- p. 9 ✓ “In general, however, participants reported that ChatGPT was helpful in the writing process, with the question, “How helpful was ChatGPT 3.5 in drafting the comment(s)?), ” receiving an average score of 4.15 (SD = 1.18, N = 193) out of 5.0, with 5 indicating “extremely helpful. ”” — Perceived helpfulness of ChatGPT for writing
- p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT ’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” — Impact of ChatGPT on overall comment quality
- p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” — Score increases across specific comment criteria
- p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored signi ﬁcantly higher at 2.88 (SD = 1.08, N = 53).” — Evaluator scores for high-educated participants
- p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69 (SD = 1.12, N = 69).” — Evaluator scores for low-educated participants
- p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an average of 2.83 (SD = 0.65, N = 122).” — AI-evaluated scores for comment quality
- p. 10 ✓ “As with the human evaluations, access to ChatGPT was a signi ﬁcant predictor of overall quality ( p = 2.53 × 10 −7***) whereas participant education had no signiﬁcant effect.” — Predictors of AI-evaluated overall quality

## c. The estimates mapped to the estimands

### E1 — In Task 1, T1 versus C1 on self-reported understanding of the policy document for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | Comparison of means and Wilcoxon rank-sum test | 193 | 2.46 | 1.02 | 193 | 2.61 | 1.01 |  |  |  | mean_difference | score |  |  | 0.092 | 0.092 |  |  | p. 6 ✓ “Both groups felt that they understood the policy “slightly well, ” with participants in the treatment group (with access to ChatGPT) reporting an average score of 2.61 (SD = 1.01, N = 193), compared to 2.46 (SD = 1.02, N = 193) for those in the control group (without ChatGPT).” |  |
| E1_2 | supporting | text | Bivariate regression model |  |  |  |  |  |  |  | 0.155 | 0.155 | regression_coefficient | score |  |  | 0.135 | 0.135 |  |  | p. 6 ✓ “Similarly, a bivariate regression model assessing the relationship between LLM access and self-reported understanding produced a coef ﬁcient of 0.155 (p = 0.135), further indicating that the treatment had no statistically signi ﬁcant effect on participants ’ self-reported comprehension.” |  |

*Why E1_1 is the main estimate:* The authors lead with the Wilcoxon rank-sum test and comparison of means in the text to answer the primary research question regarding comprehension.

### E2 — In Task 1, T1 versus C1 on self-reported understanding of the policy document for high-educated participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | Comparison of means for high-educated participants | 93 | 2.51 | 0.97 | 92 | 2.79 | 0.97 |  |  |  | mean_difference | score |  |  |  |  |  |  | p. 6 ✓ “High-educated participants who used AI reported slightly higher comprehension scores relative to those with the same educational background who did not have access to ChatGPT, with average comprehension scores of 2.79 (SD = 0.97, N = 92) and 2.51 (SD = 0.97, N = 93) out of 5, respectively.” |  |

*Why E2_1 is the main estimate:* The single text statement describing the result for high-educated participants.

### E3 — In Task 1, T1 versus C1 on self-reported understanding of the policy document for low-educated participants.

*No estimate mapped.*

### E4 — In Task 1, T1 versus C1 on self-reported understanding of the policy document, interaction with education for the full sample.

*No estimate mapped.*

### E5 — In Task 1, T1 versus C1 on self-reported ease of writing a comment for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | text | Comparison of means and Wilcoxon rank-sum test | 193 | 2.6 | 1.16 | 193 | 3.13 | 1.3 |  |  |  | mean_difference | score |  |  | 4.77e-05 | 4.77 × 10−5*** |  |  | p. 7 ✓ “Participants in the treatment group reported an average response of 3.13 (SD= 1.3, N = 193) compared to 2.60 (SD= 1.16, N = 193) in the control group, and a Wilcoxon rank-sum test yielded a p-value of 4.77 × 10−5***.” |  |
| E5_2 | supporting | text | Bivariate linear regression |  |  |  |  |  |  |  | 0.53 | 0.53 | regression_coefficient | score |  |  |  | 2.79× 10−5*** |  |  | p. 7 ✓ “A bivariate linear regression with self-reported ease of writing a comment as the dependent variable and treatmentgroup assignment as the independent variable generated a coef ﬁcient of 0.53 ( p = 2.79× 10−5***), further demonstrating that ChatGPT access had a highly signiﬁcant positive effect on participants’ perceived ability to write comments.” |  |
| E5_3 | robustness | text | Linear regression with educational achievement as a control |  |  |  |  |  |  |  | 0.53 | 0.53 | regression_coefficient | score |  |  |  | 2.3 × 10 −5*** |  |  | p. 7 ✓ “Adding educational achievement as a control yielded a coef ﬁcient of 0.53 (p-value = 2.3 × 10 −5***) for the treatment variable...” |  |
| E5_4 | robustness | text | Linear regression with demographic control variables |  |  |  |  |  |  |  |  |  | regression_coefficient |  |  |  |  | < 0.001 |  |  | p. 7 ✓ “The treatment effect remains highly statistically signi ﬁcant ( p < 0.001) when education, gender, race, income, and political ideology were included as control variables in the model...” |  |

*Why E5_1 is the main estimate:* The authors lead with the Wilcoxon rank-sum test and comparison of means to present this result.

### E6 — In Task 1, T1 versus C1 on self-reported ease of writing a comment for high-educated participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | text | Comparison of means for high-educated participants | 93 | 2.62 | 1.11 | 92 | 3.25 | 1.27 |  |  |  | mean_difference | score |  |  |  |  |  |  | p. 7 ✓ “Broken down by education, we found that high-educated participants’ self-ranked ease of writing increased from 2.62 (SD = 1.11, N = 93) to 3.25 (SD = 1.27, N = 92) with AI...” |  |

*Why E6_1 is the main estimate:* The single text statement describing the result for high-educated participants.

### E7 — In Task 1, T1 versus C1 on self-reported ease of writing a comment for low-educated participants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | Comparison of means for low-educated participants | 100 | 2.58 | 1.21 | 101 | 3.02 | 1.33 |  |  |  | mean_difference | score |  |  |  |  |  |  | p. 7 ✓ “...while low-educated participants also experienced a notable boost from 2.58 (SD = 1.21, N = 100) to 3.02 (SD = 1.33, N = 101).” |  |

*Why E7_1 is the main estimate:* The single text statement describing the result for low-educated participants.

### E8 — In Task 1, T1 versus C1 on inability to accurately summarize the main policies proposed for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | Comparison of percentages |  | 31.6 |  |  | 21.2 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 8 ✓ “We coded responses that were confused ( “idk”), vague ( “clean power plan ” or “policy draft”) or incorrect ( “Air Heater and Duct Leakage Control”), ﬁnding that 31.6% of comments submitted by the control group ( N = 61) and 21.2% of those submitted by participants in the treatment group ( N = 41) could not accurately summarize the proposed policy they had read.” |  |
| E8_2 | supporting | text | Difference in proportions |  |  |  |  |  |  |  | ~10% | -10 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 8 ✓ “Approximately 10% more participants in the control group provided inaccurate responses compared to the treatment group, suggesting that access to LLMs may have enhanced participant understanding...” |  |

*Why E8_1 is the main estimate:* Comparison of proportions reported in the text.

### E9 — In Task 1, T1 versus C1 on overall quality of the comments for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | text | Cumulative link mixed model |  |  |  |  |  |  |  | 1.37 | 1.37 | regression_coefficient | units |  |  |  |  |  |  | p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT ’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” |  |
| E9_2 | supporting | text | Cumulative link mixed model (percentage change) |  |  |  |  |  |  |  | 45.83 | 45.83 | percent_change | percent |  |  |  |  |  |  | p. 9 ✓ “Unlike a simple comparison of averages, this model provides a more precise estimate of ChatGPT ’s impact, showing that access to the tool increases overall comment quality scores by approximately 1.37 units or 45.83% on average.” |  |

*Why E9_1 is the main estimate:* The cumulative link mixed model provides a more precise estimate and is emphasized by the authors as the main finding.

### E10 — In Task 1, T1 versus C1 on overall quality of the comments for participants with more than a high school education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | text | Comparison of means for participants with more than high school education | 53 | 2.0 | 1.17 | 53 | 2.88 | 1.08 |  |  |  | mean_difference | score |  |  |  |  |  |  | p. 9 ✓ “Participants with more than a high school education who did not use ChatGPT received an average score of 2.00 (SD = 1.17, N = 53), while those who did use ChatGPT scored signi ﬁcantly higher at 2.88 (SD = 1.08, N = 53).” |  |

*Why E10_1 is the main estimate:* The single text statement describing the result for high-educated participants.

### E11 — In Task 1, T1 versus C1 on overall quality of the comments for participants with less than a high school education.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | text | Comparison of means for participants with less than high school education | 66 | 1.9 | 1.09 | 69 | 2.69 | 1.12 |  |  |  | mean_difference | score |  |  |  |  |  |  | p. 9 ✓ “Similarly, participants with less than a high school education without access to ChatGPT scored an average of 1.90 (SD = 1.09, N = 66), whereas those who did scored 2.69 (SD = 1.12, N = 69).” |  |

*Why E11_1 is the main estimate:* The single text statement describing the result for low-educated participants.

### E12 — In Task 1, T1 versus C1 on overall quality of the comments, interaction with educational attainment for the full sample.

*No estimate mapped.*

### E13 — In Task 1, T1 versus C1 on quality of comment components for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | text | Cumulative link mixed model for comment introduction component |  |  |  |  |  |  |  | 1.12 | 1.12 | regression_coefficient | units |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |
| E13_2 | supporting | text | Cumulative link mixed model for comment argumentation component |  |  |  |  |  |  |  | 1.25 | 1.25 | regression_coefficient | units |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |
| E13_3 | supporting | text | Cumulative link mixed model for comment use of evidence component |  |  |  |  |  |  |  | 1.21 | 1.21 | regression_coefficient | units |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |
| E13_4 | supporting | text | Cumulative link mixed model for comment assessment of trade-offs component |  |  |  |  |  |  |  | 1.44 | 1.44 | regression_coefficient | units |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |
| E13_5 | supporting | text | Cumulative link mixed model for comment conclusions component |  |  |  |  |  |  |  | 1.34 | 1.34 | regression_coefficient | units |  |  |  | < 0.001 |  |  | p. 9 ✓ “On average, participants with access to ChatGPT received higher scores for their comments ’ introduction, argumentation, use of evidence, assessment of trade-offs, and conclusions by approximately 1.12, 1.25, 1.21, 1.44, and 1.34 units (p < 0.001), respectively.” |  |

*Why E13_1 is the main estimate:* First component in a sequence measuring specific elements of the overall outcome.

### E14 — In Task 1, T1 versus C1 on overall quality of the comments as evaluated by ChatGPT for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | text | Comparison of means for overall quality evaluated by ChatGPT | 119 | 2.4 | 0.48 | 122 | 2.83 | 0.65 |  |  |  | mean_difference | score |  |  |  |  |  |  | p. 10 ✓ “Comments written without AI assistance received an average score of 2.40 (SD = 0.48, N = 119) while those written with ChatGPT scored an average of 2.83 (SD = 0.65, N = 122).” |  |
| E14_2 | supporting | text | Regression model for overall quality evaluated by ChatGPT |  |  |  |  |  |  |  |  |  | regression_coefficient |  |  |  |  | 2.53 × 10 −7*** |  |  | p. 10 ✓ “As with the human evaluations, access to ChatGPT was a signi ﬁcant predictor of overall quality ( p = 2.53 × 10 −7***) whereas participant education had no signiﬁcant effect.” |  |

*Why E14_1 is the main estimate:* Comparison of raw means is commonly presented first in text.

### E15 — In Task 1, T1 versus C1 on overall quality of the comments as evaluated by ChatGPT, interaction with education for the full sample.

*No estimate mapped.*

### E16 — In Task 1, T1 versus C1 on frequency of reported comprehension challenges for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 1, col Frequency (% of comments), row Too many/unclear acronyms/ abbreviations | Percentage of participants citing acronyms/abbreviations as challenge |  | 14.5 |  |  | 10.8 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “Too many/unclear acronyms/ abbreviations \| 28 (14.5%) \| 21 (10.8%)” |  |
| E16_2 | supporting | Table 1, col Frequency (% of comments), row Length of policy | Percentage of participants citing length of policy as challenge |  | 27.4 |  |  | 27.9 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “Length of policy \| 53 (27.4%) \| 54 (27.9%)” |  |
| E16_3 | supporting | Table 1, col Frequency (% of comments), row Unfamiliarity of topic | Percentage of participants citing unfamiliarity as challenge |  | 9.8 |  |  | 6.7 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “Unfamiliarity of topic \| 19 (9.8%) \| 13 (6.7%)” |  |
| E16_4 | supporting | Table 1, col Frequency (% of comments), row Jargon/legalese/verbiage | Percentage of participants citing jargon/legalese as challenge |  | 33.6 |  |  | 29.5 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “Jargon/legalese/verbiage \| 65 (33.6%) \| 57 (29.5%)” |  |
| E16_5 | supporting | Table 1, col Frequency (% of comments), row Formatting | Percentage of participants citing formatting as challenge |  | 9.8 |  |  | 7.7 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “Formatting \| 19 (9.8%) \| 15 (7.7%)” |  |
| E16_6 | supporting | Table 1, col Frequency (% of comments), row No challenge | Percentage of participants citing no challenge |  | 15.02 |  |  | 18.6 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “No challenge \| 29 (15.02%) \| 36 (18.6%)” |  |

*Why E16_1 is the main estimate:* The first outcome in the category list for comprehension challenges.

### E17 — In Task 1, T1 versus C1 on frequency of reported writing challenges for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 2, col Frequency (% of comments), row Not understanding original policy/ uninformed | Percentage of participants citing not understanding as writing challenge |  | 30.5 |  |  | 17.6 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “Not understanding original policy/ uninformed \| 59 (30.5%) \| 34 (17.6%)” |  |
| E17_2 | supporting | Table 2, col Frequency (% of comments), row Trouble deciding opinion | Percentage of participants citing trouble deciding opinion as challenge |  | 10.3 |  |  | 6.7 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “Trouble deciding opinion \| 20 (10.3%) \| 13 (6.7%)” |  |
| E17_3 | supporting | Table 2, col Frequency (% of comments), row Trouble formulating opinion | Percentage of participants citing trouble formulating opinion as challenge |  | 22.7 |  |  | 16.5 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “Trouble formulating opinion \| 44 (22.7%) \| 32 (16.5%)” |  |
| E17_4 | supporting | Table 2, col Frequency (% of comments), row Finding evidence | Percentage of participants citing finding evidence as challenge |  | 3.6 |  |  | 1.5 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “Finding evidence \| 7 (3.6%) \| 3 (1.5%)” |  |
| E17_5 | supporting | Table 2, col Frequency (% of comments), row No challenges | Percentage of participants citing no challenges |  | 27.4 |  |  | 43 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “No challenges \| 53 (27.4%) \| 83 (43%)” |  |

*Why E17_1 is the main estimate:* The first outcome in the category list for writing challenges.

### Estimands without a number

- E3: The precise scores and figures for low-educated participants on understanding were provided in the paper body, but were completely absent in the Pass b textual extractions (exhibits and quotes provided).
- E4: No specific numerical values were presented for the interaction effect with education on self-reported understanding; the paper text mentions lack of statistical significance but does not provide numbers.
- E12: No numerical estimates for the interaction between treatment and educational attainment on the overall quality evaluated by humans were presented in Pass b.
- E15: The exact coefficient of the interaction effect for education in the ChatGPT evaluation (-0.304) is discussed in Pass c but was not extracted in any of the Pass b quotes.

### Effect estimates in the exhibits that belong to no estimand

- text, “The average response to the question, 'How helpful was ChatGPT 3.5 in understanding the policy document? ' was 4.09 (SD = 1.04, N = 193)”: Self-reported helpfulness of ChatGPT for understanding the policy (Descriptive for Treatment group only)
- text, “with the question, 'How helpful was ChatGPT 3.5 in drafting the comment(s)?), ' receiving an average score of 4.15 (SD = 1.18, N = 193)”: Self-reported helpfulness of ChatGPT for writing comments (Descriptive for Treatment group only)
- text, “When education was included as a control, it had a measurable and positive effect on participants ’ reported comprehension (p = 0.0134*)...”: Effect of education on self-reported comprehension
- text, “and a coefﬁcient of 0.049 ( p = 0.153) for education, indicating that while LLM access strongly in ﬂuenced participants ’ self-reported ease of writing, educational attainment did not have a signi ﬁcant effect.”: Effect of education on self-reported ease of writing

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null (p. 2 ✓) |
| period_start_month | null |
| period_end_year | null (p. 2 ✓) |
| period_end_month | null |
| sample_size | 386 (p. 4 ✓) |
| preregistered | "not_stated" (p. 2 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | ["inequality", "other"] [proposed: civic participation] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper uses a survey experiment on Prolific to test whether ChatGPT helps participants from diverse educational backgrounds understand and draft a comment in response to a policy proposal." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Reading policy and writing mock comment" |
| task_label | "writing" (p. 5 ✗) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants read the executive summary of the 2019 Repeal of the Clean Power Plan and drafted a mock comment." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "participants online, using Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 193 (p. 4 ✓) |
| arm_description | "without access to AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "participants online, using Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 193 (p. 4 ✓) |
| arm_description | "access to ChatGPT to support reading and writing" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 46 result row(s) (13 reference-arm rows, 26 marked main). Quotes found: 122/123.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Self-reported understanding of the policy document | full sample |  | reference | ✓ | 193 | 2.46 | 1.02 |  |  |  | text |
| T1 | T1 | C | Self-reported understanding of the policy document | full sample |  | main | ✓ | 193 | 2.61 | 1.01 |  |  | 0.092 | text |
| T1 | T1 | C | Self-reported understanding of the policy document | full sample |  | supporting |  |  |  |  | 0.155 |  | 0.135 | text |
| T1 | C |  | Self-reported understanding of the policy document | high-educated participants |  | reference | ✓ | 93 | 2.51 | 0.97 |  |  |  | text |
| T1 | T1 | C | Self-reported understanding of the policy document | high-educated participants |  | main | ✓ | 92 | 2.79 | 0.97 |  |  |  | text |
| T1 | C |  | Self-reported ease of writing a comment | full sample |  | reference | ✓ | 193 | 2.6 | 1.16 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | full sample |  | main | ✓ | 193 | 3.13 | 1.3 |  |  | 4.77 × 10−5*** | text |
| T1 | T1 | C | Self-reported ease of writing a comment | full sample |  | supporting |  |  |  |  | 0.53 |  | 2.79× 10−5*** | text |
| T1 | T1 | C | Self-reported ease of writing a comment | full sample |  | robustness |  |  |  |  | 0.53 |  | 2.3 × 10 −5*** | text |
| T1 | T1 | C | Self-reported ease of writing a comment | full sample |  | robustness |  |  |  |  |  |  | < 0.001 | text |
| T1 | C |  | Self-reported ease of writing a comment | high-educated participants |  | reference | ✓ | 93 | 2.62 | 1.11 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | high-educated participants |  | main | ✓ | 92 | 3.25 | 1.27 |  |  |  | text |
| T1 | C |  | Self-reported ease of writing a comment | low-educated participants |  | reference | ✓ | 100 | 2.58 | 1.21 |  |  |  | text |
| T1 | T1 | C | Self-reported ease of writing a comment | low-educated participants |  | main | ✓ | 101 | 3.02 | 1.33 |  |  |  | text |
| T1 | C |  | Inability to accurately summarize the main policies proposed | full sample |  | reference | ✓ |  | 31.6 |  |  |  |  | text |
| T1 | T1 | C | Inability to accurately summarize the main policies proposed | full sample |  | main | ✓ |  | 21.2 |  |  |  |  | text |
| T1 | T1 | C | Inability to accurately summarize the main policies proposed | full sample |  | supporting |  |  |  |  | ~10% |  |  | text |
| T1 | C |  | Overall quality of the comments | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Overall quality of the comments | full sample |  | main | ✓ |  |  |  | 1.37 |  |  | text |
| T1 | T1 | C | Overall quality of the comments | full sample |  | supporting |  |  |  |  | 45.83 |  |  | text |
| T1 | C |  | Overall quality of the comments | participants with more than a high school education |  | reference | ✓ | 53 | 2.0 | 1.17 |  |  |  | text |
| T1 | T1 | C | Overall quality of the comments | participants with more than a high school education |  | main | ✓ | 53 | 2.88 | 1.08 |  |  |  | text |
| T1 | C |  | Overall quality of the comments | participants with less than a high school education |  | reference | ✓ | 66 | 1.9 | 1.09 |  |  |  | text |
| T1 | T1 | C | Overall quality of the comments | participants with less than a high school education |  | main | ✓ | 69 | 2.69 | 1.12 |  |  |  | text |
| T1 | C |  | Quality of comment components (introduction, argumentation, evidence, trade-offs, conclusion) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Quality of comment components (introduction, argumentation, evidence, trade-offs, conclusion) | full sample |  | main | ✓ |  |  |  | 1.12 |  | < 0.001 | text |
| T1 | T1 | C | Quality of comment components (introduction, argumentation, evidence, trade-offs, conclusion) | full sample |  | supporting |  |  |  |  | 1.25 |  | < 0.001 | text |
| T1 | T1 | C | Quality of comment components (introduction, argumentation, evidence, trade-offs, conclusion) | full sample |  | supporting |  |  |  |  | 1.21 |  | < 0.001 | text |
| T1 | T1 | C | Quality of comment components (introduction, argumentation, evidence, trade-offs, conclusion) | full sample |  | supporting |  |  |  |  | 1.44 |  | < 0.001 | text |
| T1 | T1 | C | Quality of comment components (introduction, argumentation, evidence, trade-offs, conclusion) | full sample |  | supporting |  |  |  |  | 1.34 |  | < 0.001 | text |
| T1 | C |  | Overall quality of the comments as evaluated by ChatGPT | full sample |  | reference | ✓ | 119 | 2.4 | 0.48 |  |  |  | text |
| T1 | T1 | C | Overall quality of the comments as evaluated by ChatGPT | full sample |  | main | ✓ | 122 | 2.83 | 0.65 |  |  |  | text |
| T1 | T1 | C | Overall quality of the comments as evaluated by ChatGPT | full sample |  | supporting |  |  |  |  |  |  | 2.53 × 10 −7*** | text |
| T1 | C |  | Frequency of reported comprehension challenges | full sample |  | reference | ✓ |  | 14.5 |  |  |  |  | Table 1, col Frequency (% of comments), row Too many/unclear acronyms/ abbreviations |
| T1 | T1 | C | Frequency of reported comprehension challenges | full sample |  | main | ✓ |  | 10.8 |  |  |  |  | Table 1, col Frequency (% of comments), row Too many/unclear acronyms/ abbreviations |
| T1 | T1 | C | Frequency of reported comprehension challenges | full sample |  | supporting |  |  | 27.9 |  |  |  |  | Table 1, col Frequency (% of comments), row Length of policy |
| T1 | T1 | C | Frequency of reported comprehension challenges | full sample |  | supporting |  |  | 6.7 |  |  |  |  | Table 1, col Frequency (% of comments), row Unfamiliarity of topic |
| T1 | T1 | C | Frequency of reported comprehension challenges | full sample |  | supporting |  |  | 29.5 |  |  |  |  | Table 1, col Frequency (% of comments), row Jargon/legalese/verbiage |
| T1 | T1 | C | Frequency of reported comprehension challenges | full sample |  | supporting |  |  | 7.7 |  |  |  |  | Table 1, col Frequency (% of comments), row Formatting |
| T1 | T1 | C | Frequency of reported comprehension challenges | full sample |  | supporting |  |  | 18.6 |  |  |  |  | Table 1, col Frequency (% of comments), row No challenge |
| T1 | C |  | Frequency of reported writing challenges | full sample |  | reference | ✓ |  | 30.5 |  |  |  |  | Table 2, col Frequency (% of comments), row Not understanding original policy/ uninformed |
| T1 | T1 | C | Frequency of reported writing challenges | full sample |  | main | ✓ |  | 17.6 |  |  |  |  | Table 2, col Frequency (% of comments), row Not understanding original policy/ uninformed |
| T1 | T1 | C | Frequency of reported writing challenges | full sample |  | supporting |  |  | 6.7 |  |  |  |  | Table 2, col Frequency (% of comments), row Trouble deciding opinion |
| T1 | T1 | C | Frequency of reported writing challenges | full sample |  | supporting |  |  | 16.5 |  |  |  |  | Table 2, col Frequency (% of comments), row Trouble formulating opinion |
| T1 | T1 | C | Frequency of reported writing challenges | full sample |  | supporting |  |  | 1.5 |  |  |  |  | Table 2, col Frequency (% of comments), row Finding evidence |
| T1 | T1 | C | Frequency of reported writing challenges | full sample |  | supporting |  |  | 43 |  |  |  |  | Table 2, col Frequency (% of comments), row No challenges |

### Checks: 1 failing, 4 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 5): "write a mock comment in response to a federal agency"
- **warn** `tasks[0].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 0.092 is on the cited page but not in the quote
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Treatment group Frequency (% of comments)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “Treatment group Frequency (% of comments)” of Table 2 is never cited although the panel is in use
- **warn** `estimates[E5_3]` duplicate_estimate: same numbers as E5_2 under estimand E5

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 8 of 8
- estimands: 14 in both runs, 3 only here, 16 only in r2
- estimates: 3 stable, 15 with a differing field, 15 without a counterpart in r2, 1 extra in r2 (3 matched by their cell under another estimand)
- design cells equal: study 11/12, tasks 4/4, arms 16/16

Disagreements:

- `study.focus_topic`: the runs give ('inequality', 'other') and ('inequality',)
- `tasks[0].results[1]`: estimate E1_1: run r2 gives n_obs=386, p_value=None, role=supporting
- `tasks[0].results[2]`: estimate E1_2: run r2 gives role=main
- `tasks[0].results[4]`: estimate E2_1: run r2 gives n_obs=185
- `tasks[0].results[6]`: estimate E5_1: run r2 gives n_obs=386, p_value=None, role=supporting
- `tasks[0].results[7]`: estimate E5_2: run r2 gives role=main
- `tasks[0].results[11]`: estimate E6_1: run r2 gives n_obs=185
- `tasks[0].results[13]`: estimate E7_1: run r2 gives n_obs=201
- `tasks[0].results[18]`: estimate E9_1: run r2 gives effect_value=1.34
- `tasks[0].results[26]`: estimate E13_2: run r2 gives role=main
- `tasks[0].results[27]`: estimate E13_3: run r2 gives role=main
- `tasks[0].results[28]`: estimate E13_4: run r2 gives role=main
- `tasks[0].results[31]`: estimate E14_1: run r2 gives n_obs=241, role=supporting
- `tasks[0].results[32]`: estimate E14_2: run r2 gives role=main
- `tasks[0].results[38]`: estimate E16_5: run r2 gives role=main
- `tasks[0].results[45]`: estimate E17_5: run r2 gives mean_treat=43.0, role=main
