# Split extraction, a trial — Generative artificial intelligence produces differential academic outcomes across socioeconomic, linguistic, and disability contexts (c3dd2c565d1b)

Four passes run 2026-11-04 05:35 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 113,303 input and 74,104 output tokens, about $1.12. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Academic writing tasks | Participants completed academic writing tasks focused on education policy topics. | 240 university students from eight countries | p. 7 ✓ “In each session, participants completed two academic writing tasks focused on education policy topics such as standardized testing, school choice, technology in education, and higher education funding.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Without AI assistance | Wrote essays using standard word-processing software with basic spell-check tools but without access to generative AI systems. | University students from eight countries | 240 | p. 5 ✓ “A total of 240 students participated in the study (120 female and 120 male) from universities across eight countries” | p. 7 ✓ “In the no-AI condition, participants wrote essays using standard word-processing software with basic spell-check tools but without access to generative AI systems.” |
| T1 | T1 |  |  | With ChatGPT access | Unrestricted access to ChatGPT-4 through a custom interface. | University students from eight countries | 240 | p. 5 ✓ “A total of 240 students participated in the study (120 female and 120 male) from universities across eight countries” | p. 7 ✓ “In the AI condition, participants had unrestricted access to ChatGPT-4 (GPT-4 model, version as of October 2024) through a custom interface that logged all prompts and responses.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Writing quality | 10-point scale | up | performance | rating | productivity_quality | output | Evaluated by two independent expert raters on a validated rubric assessing argumentation, organization, evidence use, and mechanics. | p. 8 ✓ “Writing quality was evaluated by two independent expert raters who were blind to participant characteristics and experimental conditions. Essays were scored on a validated rubric... using a 10-point scale.” |
| O2 | Time on task | Minutes | down | performance | duration | productivity_time | worker | Total time taken from task presentation to final submission, recorded automatically. | p. 9 ✓ “Time on task measured the total time taken from task presentation to final submission, recorded automatically by the experimental software.” |
| O3 | Self-efficacy | 7-point Likert scale | up | subjective |  | secondary_outcome | worker | Three 7-point Likert scale items assessing confidence, averaged to produce a composite score. | p. 9 ✓ “Self-efficacy was measured using three 7-point Likert scale items assessing participants’ confidence in their writing, organization of ideas, and grammatical accuracy.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for full sample, at experimental session. | p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality” |
| E2 | T1 | T1 vs C | O2 | full sample | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Time on task, for full sample, at experimental session. | p. 11 ✓ “Time on task decreased slightly but significantly” |
| E3 | T1 | T1 vs C | O3 | full sample | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for full sample, at experimental session. | p. 11 ✓ “Self-efficacy increased from pre- to post-task” |
| E4 | T1 | T1 vs C | O1 | low-SES students | experimental session | ai_vs_no_ai | itt | Fig. 1 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for low-SES students, at experimental session. | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0)” |
| E5 | T1 | T1 vs C | O1 | middle-SES students | experimental session | ai_vs_no_ai | itt | Fig. 1 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for middle-SES students, at experimental session. | p. 12 ✓ “followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1)” |
| E6 | T1 | T1 vs C | O1 | high-SES students | experimental session | ai_vs_no_ai | itt | Fig. 1 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for high-SES students, at experimental session. | p. 12 ✓ “while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |
| E7 | T1 | T1 vs C | O1 | low-SES students with above-median digital literacy | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for low-SES students with above-median digital literacy, at experimental session. | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average” |
| E8 | T1 | T1 vs C | O1 | low-SES students with below-median digital literacy | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for low-SES students with below-median digital literacy, at experimental session. | p. 12 ✓ “whereas those with below-median digital literacy gained only + 2.1 points.” |
| E9 | T1 | T1 vs C | O1 | native speakers | experimental session | ai_vs_no_ai | itt | Fig. 2 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for native speakers, at experimental session. | p. 13 ✓ “while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |
| E10 | T1 | T1 vs C | O1 | non-native proficient speakers | experimental session | ai_vs_no_ai | itt | Fig. 2 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for non-native proficient speakers, at experimental session. | p. 13 ✓ “followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4)” |
| E11 | T1 | T1 vs C | O1 | non-native developing speakers | experimental session | ai_vs_no_ai | itt | Fig. 2 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for non-native developing speakers, at experimental session. | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5)” |
| E12 | T1 | T1 vs C | O1 | students with disabilities | experimental session | ai_vs_no_ai | itt | Fig. 3 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students with disabilities, at experimental session. | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2)” |
| E13 | T1 | T1 vs C | O1 | students without disabilities | experimental session | ai_vs_no_ai | itt | Fig. 3 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students without disabilities, at experimental session. | p. 13 ✓ “than students without disabilities (+ 2.0 points, from 6.4 to 8.4)” |
| E14 | T1 | T1 vs C | O3 | students with disabilities | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for students with disabilities, at experimental session. | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9)” |
| E15 | T1 | T1 vs C | O3 | students without disabilities | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for students without disabilities, at experimental session. | p. 14 ✓ “than students without disabilities (+ 0.9, from 5.2 to 6.1).” |
| E16 | T1 | T1 vs C | O3 | students with dyslexia | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for students with dyslexia, at experimental session. | p. 14 ✓ “This effect was particularly pronounced for students with dyslexia (+ 2.4)” |
| E17 | T1 | T1 vs C | O3 | students with ADHD | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for students with ADHD, at experimental session. | p. 14 ✓ “and ADHD (+ 2.2)” |
| E18 | T1 | T1 vs C | O3 | students with autism spectrum disorder | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for students with autism spectrum disorder, at experimental session. | p. 14 ✓ “and somewhat smaller for students with autism spectrum disorder (+ 1.4).” |
| E19 | T1 | T1 vs C | O2 | students with disabilities | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Time on task, for students with disabilities, at experimental session. | p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” |
| E20 | T1 | T1 vs C | O2 | students without disabilities | experimental session | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Time on task, for students without disabilities, at experimental session. | p. 14 ✓ “In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12).” |
| E21 | T1 | T1 vs C | O1 | low-SES students | delayed post-test | pre_vs_post | itt | Fig. 4 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for low-SES students, at delayed post-test. | p. 14 ✓ “Low-SES students retained 57% of their AI-assisted gain when writing without AI at post-test (gain of + 2.8 with AI, retained + 1.6 at post-test).” |
| E22 | T1 | T1 vs C | O1 | middle-SES students | delayed post-test | pre_vs_post | itt | Fig. 4 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for middle-SES students, at delayed post-test. | p. 14 ✓ “Middle-SES students retained 59% (+ 1.7 gain, retained + 1.0).” |
| E23 | T1 | T1 vs C | O1 | high-SES students | delayed post-test | pre_vs_post | itt | Fig. 4 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for high-SES students, at delayed post-test. | p. 14 ✓ “High-SES students retained only 42% of their gain (+ 1.2 gain, retained + 0.5).” |
| E24 | T1 | T1 vs C | O1 | non-native developing speakers | delayed post-test | pre_vs_post | itt | Fig. 4 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for non-native developing speakers, at delayed post-test. | p. 14 ✓ “Non-native developing speakers retained only 38% of their AI-assisted gain (+ 3.4 gain, retained + 1.3).” |
| E25 | T1 | T1 vs C | O1 | non-native proficient speakers | delayed post-test | pre_vs_post | itt | Fig. 4 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for non-native proficient speakers, at delayed post-test. | p. 14 ✓ “Non-native proficient speakers retained 55% (+ 2.0 gain, retained + 1.1).” |
| E26 | T1 | T1 vs C | O1 | native speakers | delayed post-test | pre_vs_post | itt | Fig. 4 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for native speakers, at delayed post-test. | p. 14 ✗ “Native speakers retained 57% (+ 1.4 gain, retained + 0.8).” |
| E27 | T1 | T1 vs C | O1 | students with disabilities | delayed post-test | pre_vs_post | itt | Fig. 4 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students with disabilities, at delayed post-test. | p. 15 ✓ “Students with disabilities retained 54% of their gain (+ 2.4 gain, retained + 1.3)” |
| E28 | T1 | T1 vs C | O1 | students without disabilities | delayed post-test | pre_vs_post | itt | Fig. 4 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students without disabilities, at delayed post-test. | p. 15 ✓ “compared to 60% retention for students without disabilities (+ 2.0 gain, retained + 1.2).” |
| E29 | T1 | T1 vs C | O1 | students with multiple disadvantaged statuses | experimental session | ai_vs_no_ai | itt | Fig. 5 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students with multiple disadvantaged statuses, at experimental session. | p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4)” |
| E30 | T1 | T1 vs C | O1 | students with multiple disadvantaged statuses | delayed post-test | pre_vs_post | itt | Fig. 5 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students with multiple disadvantaged statuses, at delayed post-test. | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” |
| E31 | T1 | T1 vs C | O1 | students with no disadvantaged statuses | delayed post-test | pre_vs_post | itt | Fig. 5 | In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students with no disadvantaged statuses, at delayed post-test. | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” |

## b. The exhibits as printed

### Table 1 (p. 6) — Participant distribution across subgroups

Cells found on the page: 60/60 (table_cells).

| Country | Low-SES | Middle-SES | High-SES | Native English | Non-native proficient | Non-native developing | With disability | Without disability | Total |
|---|---|---|---|---|---|---|---|---|---|
| South Africa | 10 | 10 | 10 | 3 | 12 | 15 | 10 | 20 | 30 |
| Mexico | 10 | 10 | 10 | 0 | 10 | 20 | 11 | 19 | 30 |
| Norway | 10 | 10 | 10 | 10 | 10 | 10 | 8 | 22 | 30 |
| India | 10 | 10 | 10 | 5 | 10 | 15 | 12 | 18 | 30 |
| Qatar | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 20 | 30 |
| United States | 10 | 10 | 10 | 22 | 8 | 0 | 9 | 21 | 30 |
| United Kingdom | 10 | 10 | 10 | 20 | 8 | 2 | 10 | 20 | 30 |
| Australia | 10 | 10 | 10 | 10 | 12 | 8 | 10 | 20 | 30 |
| Total | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 160 | 240 |

*Notes:* SES categories were adjusted by country based on national income distributions. Language status categories sum to 240 across all countries (80 per category). Disability status: 80 with diagnosed disabilities, 160 without

### Fig. 1 (p. 11) — Differential effects by socio-economic status. Source: Author’s analysis of experimental data from 240 participants across eight countries

Shows differential effects by socioeconomic status.

| label | value |
|---|---|
| participants | 240 |

Numbers found on the page: 1/1.

### Fig. 2 (p. 12) — Differential effects by language status. Source: Author’s analysis of experimental writing quality and error detection data

Shows differential effects by language status.

### Fig. 3 (p. 13) — Differential effects by disability status. Source: Author’s analysis of experimental data on disability status and AI outcomes

Shows differential effects by disability status.

### Fig. 4 (p. 14) — Learning transfer (post-test without AI). Source: Author’s analysis of post-test learning transfer data from 240 participants

Shows learning transfer by condition.

| label | value |
|---|---|
| participants | 240 |

Numbers found on the page: 1/1.

### Fig. 5 (p. 15) — Intersectional effects across socioeconomic, linguistic and disability dimensions. Source: Author’s analysis of intersectional effects across multiple disadvantaged student subgroups

Shows intersectional effects of AI use.

### Numbers stated in the text

- p. 1 ✓ “A multigroup field experiment was conducted with 240 university students from eight countries.” — sample size
- p. 5 ✓ “A total of 240 students participated in the study (120 female and 120 male) from universities across eight countries: South Africa, Mexico, Norway, India, Qatar, the United States, the United Kingdom, and Australia.” — sample size and demographics
- p. 5 ✓ “Low-SES students ( n = 80) were typically first-generation university students with below-median household income for their country and limited educational resources, such as fewer books at home, limited access to tutoring, and shared technological devices.” — low-SES arm size
- p. 5 ✓ “Middle-SES students (n = 80) generally had parents with some college education, median household income, and moderate educational resources, including personal digital devices and occasional tutoring.” — middle-SES arm size
- p. 5 ✓ “High-SES students (n = 80) had college-educated parents, above-median household income, and extensive educational resources such as private tutoring, large home libraries, and multiple personal devices.” — high-SES arm size
- p. 7 ✓ “Native English speakers ( n = 80) had English as their first language and were educated in English-medium institutions from primary school.” — native English speaker arm size
- p. 7 ✓ “Non-native proficient speakers (n = 80) used English as an additional language but demonstrated advanced proficiency (TOEFL iBT ≥ 90 or IELTS ≥ 7.0).” — non-native proficient arm size
- p. 7 ✓ “Non-native developing speakers (n = 80) had moderate English proficiency (TOEFL iBT 60–80 or IELTS 5.5–6.5) and typically received language support services at their institutions.” — non-native developing arm size
- p. 7 ✓ “Regarding disability status, 80 participants had diagnosed learning or communication disabilities, while 160 participants reported no diagnosed disabilities.” — disability status arm sizes
- p. 7 ✓ “Diagnosed conditions included dyslexia (n = 38), attention deficit hyperactivity disorder (n = 24), autism spectrum disorder (n = 12), and language processing disorders (n = 6).” — specific disability arm sizes
- p. 7 ✓ “Response rates varied by site, ranging from 32 to 58%, with an overall response rate of 41%.” — recruitment response rate
- p. 7 ✓ “Attrition across the two sessions was 4.2% ( n = 10), with no significant differences in attrition by subgroup.” — study attrition rate
- p. 7 ✓ “The mean participant age was 21.8 years (SD = 2.4), with ages ranging from 18 to 29.” — participant age demographics
- p. 7 ✓ “A separate sample of 40 students (not included in the main study) completed the writing tasks without AI to establish baseline topic equivalence.” — pilot test sample size
- p. 7 ✓ “Topics were selected based on comparable mean scores and standard deviations, with no significant differences in writing quality across topics (F(3,36) = 0.82, p = 0.49).” — baseline topic equivalence test
- p. 8 ✓ “Semi-structured interviews were conducted with a stratified subsample of 48 participants to explore their experiences, strategies, and perceptions of AI use in academic writing.” — interview subsample size
- p. 8 ✓ “Coding was conducted by two independent coders, with inter-coder reliability of 84%, and disagreements resolved through discussion.” — inter-coder reliability
- p. 9 ✗ “Raters underwent training using a set of 20 calibration essays, achieving inter-rater agreement of 0.85 before independent scoring began.” — inter-rater agreement
- p. 9 ✓ “Inter-rater reliability for the full dataset was high (ICC = 0.91, 95% CI [0.88, 0.93]).” — inter-rater reliability for the dataset
- p. 9 ✓ “Specifically, 10 errors were seeded in each AI-generated essay draft: 5 grammatical errors (e.g., subject-verb agreement, tense inconsistencies, article errors) and 5 factual errors (e.g., incorrect dates, misattributed quotes, inaccurate statistics).” — seeded errors in experimental task
- p. 11 ✓ “A priori power analysis indicated that a sample of 240 would provide 80% power to detect small-to-medium interaction effects (f = 0.20) with α = 0.05, assuming correlations among repeated measures of 0.5.” — power analysis and sample size
- p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” — overall writing quality improvement
- p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” — overall time on task change
- p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” — overall self-efficacy change
- p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” — writing quality gains by SES
- p. 12 ✓ “However, the without-AI baseline was substantially lower for low-SES students (5.2) than for high-SES students (7.6), indicating that AI narrowed but did not eliminate the achievement gap.” — baseline differences by SES
- p. 12 ✓ “With AI, low-SES students (8.0) still remained below high-SES students (8.8), representing a gap of 0.8 points compared to the without-AI gap of 2.4 points.” — post-AI achievement gap by SES
- p. 12 ✓ “Low-SES participants had significantly lower digital literacy scores (mean = 4.8, SD = 1.2) than middle-SES (mean = 6.1, SD = 1.1) and high-SES participants (mean = 7.2, SD = 1.0), F(2,237) = 42.3, p < 0.001, η2 = 0.26, 95% CI [0.18, 0.34].” — digital literacy scores by SES
- p. 12 ✓ “The indirect effect (through digital literacy) was 0.9 points (95% CI [0.4, 1.5]), accounting for 56% of the differential gain between low- and high-SES students.” — digital literacy mediation effect
- p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average, whereas those with below-median digital literacy gained only + 2.1 points.” — gains by digital literacy within low-SES
- p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” — writing quality gains by language status
- p. 13 ✓ “The condition × language status interaction was significant (F(2237) = 12.4, p < 0.001, η² = 0.09, 95% CI [0.05, 0.13]).” — interaction of condition and language status
- p. 13 ✓ “With AI access, non-native developing speakers nearly closed the gap with native speakers (8.5 vs. 8.6, p = 0.48), compared to a without-AI gap of 2.1 points.” — post-AI achievement gap by language status
- p. 13 ✓ “Error detection rates differed significantly by language status (F(2,237) = 18.2, p < 0.001, η² = 0.13, 95% CI [0.08, 0.18]).” — error detection rates by language status
- p. 13 ✓ “Native speakers detected 78% (SD = 14%) of seeded errors; non-native proficient speakers detected 62% (SD = 18%); and non-native developing speakers detected only 41% (SD = 16%).” — specific error detection rates by language status
- p. 13 ✓ “The number of uncorrected errors in final submissions followed a similar pattern: native speakers left 0.7 errors (SD = 0.8), non-native proficient speakers left 1.1 errors (SD = 1.0), and non-native developing speakers left 2.3 errors (SD = 1.2), F(2,237) = 15.8, p < 0.001, η² = 0.12, 95% CI [0.07, 0.17].” — uncorrected errors by language status
- p. 13 ✓ “Error detection rate correlated strongly with writing quality gain across all participants (r = 0.58, p < 0.001).” — correlation of error detection and quality gain
- p. 13 ✓ “For native speakers, the correlation was moderate ( r = 0.44, p = 0.001).” — correlation of error detection for native speakers
- p. 13 ✓ “For non-native developing speakers, it was substantially stronger ( r = 0.71, p < 0.001), suggesting that gains for this group were particularly dependent on detecting and correcting AI-generated errors.” — correlation of error detection for non-native developing speakers
- p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4), but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04]).” — writing quality gains by disability status
- p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1).” — self-efficacy gains by disability status
- p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 24.6, p < 0.001, η² = 0.09, 95% CI [0.05, 0.13]).” — interaction of condition and disability status on self-efficacy
- p. 14 ✓ “This effect was particularly pronounced for students with dyslexia (+ 2.4) and ADHD (+ 2.2), and somewhat smaller for students with autism spectrum disorder (+ 1.4).” — self-efficacy gains by specific disabilities
- p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” — time on task for students with disabilities
- p. 14 ✓ “In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12).” — time on task for students without disabilities
- p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 18.4, p < 0.001, η² = 0.07, 95% CI [0.04, 0.10]).” — interaction of condition and disability status on time on task
- p. 14 ✓ “With AI, students with disabilities took 28% longer than students without disabilities (58 vs. 42 min, p < 0.001).” — time on task comparison by disability status
- p. 14 ✓ “Low-SES students retained 57% of their AI-assisted gain when writing without AI at post-test (gain of + 2.8 with AI, retained + 1.6 at post-test).” — learning retention for low-SES students
- p. 14 ✓ “High-SES students retained only 42% of their gain (+ 1.2 gain, retained + 0.5).” — learning retention for high-SES students
- p. 14 ✓ “The SES difference in retention was significant (F(2237) = 4.2, p = 0.02, η² = 0.03, 95% CI [0.01, 0.06]).” — significance of SES difference in retention
- p. 14 ✓ “Non-native developing speakers retained only 38% of their AI-assisted gain (+ 3.4 gain, retained + 1.3).” — learning retention for non-native developing speakers
- p. 14 ✓ “Non-native proficient speakers retained 55% (+ 2.0 gain, retained + 1.1).” — learning retention for non-native proficient speakers
- p. 15 ✓ “The language status difference in retention was significant (F(2237) = 6.8, p = 0.001, η2 = 0.05, 95% CI [0.02, 0.09]).” — significance of language status difference in retention
- p. 15 ✓ “Students with disabilities retained 54% of their gain (+ 2.4 gain, retained + 1.3), compared to 60% retention for students without disabilities (+ 2.0 gain, retained + 1.2).” — learning retention by disability status
- p. 15 ✓ “This difference was not significant (F(1238) = 1.8, p = 0.18, η² = 0.01, 95% CI [0.00, 0.03]).” — significance of disability status difference in retention
- p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4) but also faced the greatest risks.” — gains for multiple disadvantaged statuses
- p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” — risks for multiple disadvantaged statuses
- p. 15 ✓ “A three-way ANOV A examining interactions among all three equity dimensions revealed a significant three-way interaction for error detection (F(4224) = 3.8, p = 0.005) and learning retention (F(4224) = 4.2, p = 0.003).” — three-way interactions on outcomes
- p. 16 ✓ “Low-SES students gained most in writing quality (+ 2.8 points vs. +1.2 for high-SES), narrowing but not closing the achievement gap.” — achievement gap narrowing for low-SES students
- p. 16 ✓ “Low-SES students with below-median digital literacy gained only + 2.1 points, while those with above-median digital literacy gained + 3.2 points—a difference of more than 50%.” — gains by digital literacy within low-SES
- p. 16 ✓ “Non-native developing speakers gained most in quality (+ 3.4 points), nearly closing the gap with native speakers when AI was available.” — quality gains for non-native developing speakers
- p. 16 ✓ “However, they detected only 41% of errors (vs. 78% for native speakers) and retained only 38% of their gains when AI was removed (vs. 57% for native speakers).” — error detection and retention for non-native developing speakers
- p. 17 ✓ “Students with disabilities gained most in self-efficacy (+ 2.1 vs. +0.9) and showed comparable quality gains to students without disabilities.” — self-efficacy and quality gains for students with disabilities
- p. 17 ✓ “However, they required 28% longer to complete tasks with AI, suggesting that accessibility barriers partially offset AI’s potential efficiency benefits.” — task completion time for students with disabilities
- p. 17 ✓ “Students with multiple disadvantaged statuses showed the largest immediate gains (+ 3.6 points) but also the lowest error detection (32%), the most uncorrected errors (3.1), and the poorest learning retention (31%).” — multiple disadvantaged statuses outcomes
- p. 17 ✓ “Digital literacy mediated 56% of the SES × condition interaction, confirming that the “second-level digital divide”—differences in skills to use technology effectively—operates for generative AI just as it has for previous technologies [ 2, 16].” — digital literacy mediation of SES effects
- p. 18 ✓ “Error detection capacity mediated 47% of the language status × condition interaction.” — error detection mediation of language effects
- p. 18 ✓ “The strong correlation between error detection and gain ( r = 0.58) suggests that gains without detection may be superficial—students appear to improve because AI fixes their errors, but they do not develop the capacity to avoid those errors independently.” — correlation of error detection and gain
- p. 18 ✓ “Interface accessibility mediated 38% of the disability status × condition interaction for time on task.” — accessibility mediation of disability effects
- p. 20 ✓ “This multigroup experiment with 240 students across 8 countries revealed substantial differential effects of ChatGPT access across three equity-relevant dimensions.” — experimental sample size
- p. 20 ✓ “Low-SES students gained most in writing quality (+ 2.8 points vs. +1.2 for high-SES), but this advantage was mediated by digital literacy, which accounted for 56% of the differential effect.” — SES gains and digital literacy mediation
- p. 20 ✓ “Non-native developing English speakers gained most in quality (+ 3.4 points), nearly closing the gap with native speakers when AI was available.” — quality gains for non-native developing speakers
- p. 20 ✓ “However, they detected only 41% of seeded errors (vs. 78% for native speakers), left significantly more errors uncorrected, and retained only 38% of their gains when AI was removed (vs. 57% for native speakers).” — error detection and retention for non-native developing speakers
- p. 20 ✓ “Students with disabilities gained most in self-efficacy (+ 2.1 vs. +0.9) and showed comparable quality gains to students without disabilities.” — self-efficacy gains for students with disabilities
- p. 20 ✓ “However, they required 28% longer to complete tasks with AI, and two-thirds reported at least one accessibility barrier.” — time and accessibility barriers for students with disabilities
- p. 20 ✓ “Intersectional analysis revealed that these effects compound multiplicatively: students with multiple disadvantaged statuses showed the largest immediate gains (+ 3.6 points) but also the greatest risks—lowest error detection (32%), most uncorrected errors (3.1), and poorest learning retention (31%).” — compounding effects for multiple disadvantaged statuses

## c. The estimates mapped to the estimands

### E1 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for full sample, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | text | Overall main effect. |  |  |  |  |  |  |  | + 1.8 | 1.8 | mean_difference | points |  | [1.5, 2.1] |  | < 0.001 | d = 1.2 |  | p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” |  |

*Why est_1 is the main estimate:* This is the primary result summarizing the overall effect on writing quality.

### E2 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Time on task, for full sample, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | text | Overall main effect. |  |  |  |  |  |  |  | − 3.2 | -3.2 | mean_difference | min |  | [-6.1, -0.3] | 0.04 |  |  |  | p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” |  |

*Why est_2 is the main estimate:* This is the primary result summarizing the overall effect on time on task.

### E3 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for full sample, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | text | Overall main effect. |  |  |  |  |  |  |  | + 1.1 | 1.1 | mean_difference | points |  | [0.9, 1.3] |  | < 0.001 |  |  | p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” |  |

*Why est_3 is the main estimate:* This is the primary result summarizing the overall effect on self-efficacy.

### E4 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for low-SES students, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | Low-SES students subgroup. |  | 5.2 |  |  | 8.0 |  |  | + 2.8 | 2.8 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |  |

*Why est_4 is the main estimate:* Only estimate of this subgroup effect reported.

### E5 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for middle-SES students, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | text | Middle-SES students subgroup. |  | 6.4 |  |  | 8.1 |  |  | + 1.7 | 1.7 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |  |

*Why est_5 is the main estimate:* Only estimate of this subgroup effect reported.

### E6 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for high-SES students, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | text | High-SES students subgroup. |  | 7.6 |  |  | 8.8 |  |  | + 1.2 | 1.2 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |  |

*Why est_6 is the main estimate:* Only estimate of this subgroup effect reported.

### E7 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for low-SES students with above-median digital literacy, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | text | Low-SES students with above-median digital literacy subgroup. |  |  |  |  |  |  |  | + 3.2 | 3.2 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average, whereas those with below-median digital literacy gained only + 2.1 points.” |  |

*Why est_7 is the main estimate:* Only estimate of this subgroup effect reported.

### E8 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for low-SES students with below-median digital literacy, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | text | Low-SES students with below-median digital literacy subgroup. |  |  |  |  |  |  |  | + 2.1 | 2.1 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average, whereas those with below-median digital literacy gained only + 2.1 points.” |  |

*Why est_8 is the main estimate:* Only estimate of this subgroup effect reported.

### E9 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for native speakers, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | text | Native speakers subgroup. |  | 7.2 |  |  | 8.6 |  |  | + 1.4 | 1.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |  |

*Why est_9 is the main estimate:* Only estimate of this subgroup effect reported.

### E10 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for non-native proficient speakers, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | text | Non-native proficient speakers subgroup. |  | 6.4 |  |  | 8.4 |  |  | + 2.0 | 2.0 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |  |

*Why est_10 is the main estimate:* Only estimate of this subgroup effect reported.

### E11 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for non-native developing speakers, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | text | Non-native developing speakers subgroup. |  | 5.1 |  |  | 8.5 |  |  | + 3.4 | 3.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |  |

*Why est_11 is the main estimate:* Only estimate of this subgroup effect reported.

### E12 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students with disabilities, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | text | Students with disabilities subgroup. |  | 5.8 |  |  | 8.2 |  |  | + 2.4 | 2.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4)...” |  |

*Why est_12 is the main estimate:* Only estimate of this subgroup effect reported.

### E13 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students without disabilities, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | text | Students without disabilities subgroup. |  | 6.4 |  |  | 8.4 |  |  | + 2.0 | 2.0 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4)...” |  |

*Why est_13 is the main estimate:* Only estimate of this subgroup effect reported.

### E14 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for students with disabilities, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | text | Students with disabilities subgroup effect on self-efficacy. |  | 3.8 |  |  | 5.9 |  |  | + 2.1 | 2.1 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1).” |  |

*Why est_14 is the main estimate:* Only estimate of this subgroup effect reported.

### E15 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for students without disabilities, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | text | Students without disabilities subgroup effect on self-efficacy. |  | 5.2 |  |  | 6.1 |  |  | + 0.9 | 0.9 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1).” |  |

*Why est_15 is the main estimate:* Only estimate of this subgroup effect reported.

### E16 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for students with dyslexia, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | text | Students with dyslexia subgroup effect on self-efficacy. |  |  |  |  |  |  |  | + 2.4 | 2.4 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “This effect was particularly pronounced for students with dyslexia (+ 2.4) and ADHD (+ 2.2), and somewhat smaller for students with autism spectrum disorder (+ 1.4).” |  |

*Why est_16 is the main estimate:* Only estimate of this subgroup effect reported.

### E17 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for students with ADHD, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | text | Students with ADHD subgroup effect on self-efficacy. |  |  |  |  |  |  |  | + 2.2 | 2.2 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “This effect was particularly pronounced for students with dyslexia (+ 2.4) and ADHD (+ 2.2), and somewhat smaller for students with autism spectrum disorder (+ 1.4).” |  |

*Why est_17 is the main estimate:* Only estimate of this subgroup effect reported.

### E18 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Self-efficacy, for students with autism spectrum disorder, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | text | Students with autism spectrum disorder subgroup effect on self-efficacy. |  |  |  |  |  |  |  | + 1.4 | 1.4 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “This effect was particularly pronounced for students with dyslexia (+ 2.4) and ADHD (+ 2.2), and somewhat smaller for students with autism spectrum disorder (+ 1.4).” |  |

*Why est_18 is the main estimate:* Only estimate of this subgroup effect reported.

### E19 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Time on task, for students with disabilities, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | text | Students with disabilities subgroup effect on time on task. |  | 52.0 | 12.0 |  | 58.0 | 14.0 |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” |  |

*Why est_19 is the main estimate:* Only estimate of this subgroup effect reported.

### E20 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Time on task, for students without disabilities, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | text | Students without disabilities subgroup effect on time on task. |  | 45.0 | 12.0 |  | 42.0 | 11.0 |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12).” |  |

*Why est_20 is the main estimate:* Only estimate of this subgroup effect reported.

### E21 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for low-SES students, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | text | Low-SES students retention of gain. |  |  |  |  |  |  |  | + 1.6 | 1.6 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Low-SES students retained 57% of their AI-assisted gain when writing without AI at post-test (gain of + 2.8 with AI, retained + 1.6 at post-test).” |  |

*Why est_21 is the main estimate:* Only estimate of this subgroup effect reported.

### E22 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for middle-SES students, at delayed post-test.

*No estimate mapped.*

### E23 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for high-SES students, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | text | High-SES students retention of gain. |  |  |  |  |  |  |  | + 0.5 | 0.5 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “High-SES students retained only 42% of their gain (+ 1.2 gain, retained + 0.5).” |  |

*Why est_23 is the main estimate:* Only estimate of this subgroup effect reported.

### E24 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for non-native developing speakers, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | text | Non-native developing speakers retention of gain. |  |  |  |  |  |  |  | + 1.3 | 1.3 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Non-native developing speakers retained only 38% of their AI-assisted gain (+ 3.4 gain, retained + 1.3).” |  |

*Why est_24 is the main estimate:* Only estimate of this subgroup effect reported.

### E25 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for non-native proficient speakers, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | text | Non-native proficient speakers retention of gain. |  |  |  |  |  |  |  | + 1.1 | 1.1 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Non-native proficient speakers retained 55% (+ 2.0 gain, retained + 1.1).” |  |

*Why est_25 is the main estimate:* Only estimate of this subgroup effect reported.

### E26 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for native speakers, at delayed post-test.

*No estimate mapped.*

### E27 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students with disabilities, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | text | Students with disabilities retention of gain. |  |  |  |  |  |  |  | + 1.3 | 1.3 | mean_difference | points |  |  |  |  |  |  | p. 15 ✓ “Students with disabilities retained 54% of their gain (+ 2.4 gain, retained + 1.3), compared to 60% retention for students without disabilities (+ 2.0 gain, retained + 1.2).” |  |

*Why est_27 is the main estimate:* Only estimate of this subgroup effect reported.

### E28 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students without disabilities, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | text | Students without disabilities retention of gain. |  |  |  |  |  |  |  | + 1.2 | 1.2 | mean_difference | points |  |  |  |  |  |  | p. 15 ✓ “Students with disabilities retained 54% of their gain (+ 2.4 gain, retained + 1.3), compared to 60% retention for students without disabilities (+ 2.0 gain, retained + 1.2).” |  |

*Why est_28 is the main estimate:* Only estimate of this subgroup effect reported.

### E29 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students with multiple disadvantaged statuses, at experimental session.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | text | Students with multiple disadvantaged statuses immediate gain. |  | 4.8 |  |  | 8.4 |  |  | + 3.6 | 3.6 | mean_difference | points |  |  |  |  |  |  | p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4) but also faced the greatest risks.” |  |

*Why est_29 is the main estimate:* Only estimate of this subgroup effect reported.

### E30 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students with multiple disadvantaged statuses, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | text | Students with multiple disadvantaged statuses retention of gain. |  |  |  |  |  |  |  | 31% | 31 | other | percent |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” |  |

*Why est_30 is the main estimate:* Only estimate of this subgroup effect reported.

### E31 — In Academic writing tasks, With ChatGPT access versus Without AI assistance on Writing quality, for students with no disadvantaged statuses, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | text | Students with no disadvantaged statuses retention of gain. |  |  |  |  |  |  |  | 61% | 61 | other | percent |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” |  |

*Why est_31 is the main estimate:* Only estimate of this subgroup effect reported.

### Estimands without a number

- E22: The text quotes supplied in Pass B do not include the specific numerical estimate for middle-SES students at the delayed post-test horizon.
- E26: The text quotes supplied in Pass B do not include the specific numerical estimate for native speakers at the delayed post-test horizon.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 8 ✓) |
| identification_strategy | "random_assignment" (p. 7 ✓) |
| experimental_design | "within_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 1 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 9 |
| period_end_year | 2025 (p. 7 ✓) |
| period_end_month | 2 |
| sample_size | 240 (p. 5 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "not_stated" (p. 7 ✓) |
| focus_topic | "inequality" (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "academic writing tasks" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "A counterbalanced within-subjects design where participants completed writing tasks both with and without AI." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI assistance" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "university students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 240 (p. 5 ✓) |
| arm_description | "Wrote essays using standard word-processing software with basic spell-check tools but without access to generative AI systems." (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With ChatGPT access" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "university students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 240 (p. 5 ✓) |
| arm_description | "Unrestricted access to ChatGPT-4 through a custom interface." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4 (GPT-4 model, version as of October 2024)" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 58 result row(s) (29 reference-arm rows, 58 marked main). Quotes found: 133/133.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Writing quality | full sample | experimental session | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | full sample | experimental session | main | ✓ |  |  |  | + 1.8 |  | < 0.001 | text |
| T1 | C |  | Time on task | full sample | experimental session | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time on task | full sample | experimental session | main | ✓ |  |  |  | − 3.2 |  | 0.04 | text |
| T1 | C |  | Self-efficacy | full sample | experimental session | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | full sample | experimental session | main | ✓ |  |  |  | + 1.1 |  | < 0.001 | text |
| T1 | C |  | Writing quality | low-SES students | experimental session | reference | ✓ |  | 5.2 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | low-SES students | experimental session | main | ✓ |  | 8.0 |  | + 2.8 |  |  | text |
| T1 | C |  | Writing quality | middle-SES students | experimental session | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | middle-SES students | experimental session | main | ✓ |  | 8.1 |  | + 1.7 |  |  | text |
| T1 | C |  | Writing quality | high-SES students | experimental session | reference | ✓ |  | 7.6 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | high-SES students | experimental session | main | ✓ |  | 8.8 |  | + 1.2 |  |  | text |
| T1 | C |  | Writing quality | low-SES students with above-median digital literacy | experimental session | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | low-SES students with above-median digital literacy | experimental session | main | ✓ |  |  |  | + 3.2 |  |  | text |
| T1 | C |  | Writing quality | low-SES students with below-median digital literacy | experimental session | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | low-SES students with below-median digital literacy | experimental session | main | ✓ |  |  |  | + 2.1 |  |  | text |
| T1 | C |  | Writing quality | native speakers | experimental session | reference | ✓ |  | 7.2 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | native speakers | experimental session | main | ✓ |  | 8.6 |  | + 1.4 |  |  | text |
| T1 | C |  | Writing quality | non-native proficient speakers | experimental session | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | non-native proficient speakers | experimental session | main | ✓ |  | 8.4 |  | + 2.0 |  |  | text |
| T1 | C |  | Writing quality | non-native developing speakers | experimental session | reference | ✓ |  | 5.1 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | non-native developing speakers | experimental session | main | ✓ |  | 8.5 |  | + 3.4 |  |  | text |
| T1 | C |  | Writing quality | students with disabilities | experimental session | reference | ✓ |  | 5.8 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | students with disabilities | experimental session | main | ✓ |  | 8.2 |  | + 2.4 |  |  | text |
| T1 | C |  | Writing quality | students without disabilities | experimental session | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | students without disabilities | experimental session | main | ✓ |  | 8.4 |  | + 2.0 |  |  | text |
| T1 | C |  | Self-efficacy | students with disabilities | experimental session | reference | ✓ |  | 3.8 |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | students with disabilities | experimental session | main | ✓ |  | 5.9 |  | + 2.1 |  |  | text |
| T1 | C |  | Self-efficacy | students without disabilities | experimental session | reference | ✓ |  | 5.2 |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | students without disabilities | experimental session | main | ✓ |  | 6.1 |  | + 0.9 |  |  | text |
| T1 | C |  | Self-efficacy | students with dyslexia | experimental session | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | students with dyslexia | experimental session | main | ✓ |  |  |  | + 2.4 |  |  | text |
| T1 | C |  | Self-efficacy | students with ADHD | experimental session | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | students with ADHD | experimental session | main | ✓ |  |  |  | + 2.2 |  |  | text |
| T1 | C |  | Self-efficacy | students with autism spectrum disorder | experimental session | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | students with autism spectrum disorder | experimental session | main | ✓ |  |  |  | + 1.4 |  |  | text |
| T1 | C |  | Time on task | students with disabilities | experimental session | reference | ✓ |  | 52.0 | 12.0 |  |  |  | text |
| T1 | T1 | C | Time on task | students with disabilities | experimental session | main | ✓ |  | 58.0 | 14.0 |  |  |  | text |
| T1 | C |  | Time on task | students without disabilities | experimental session | reference | ✓ |  | 45.0 | 12.0 |  |  |  | text |
| T1 | T1 | C | Time on task | students without disabilities | experimental session | main | ✓ |  | 42.0 | 11.0 |  |  |  | text |
| T1 | C |  | Writing quality | low-SES students | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | low-SES students | delayed post-test | main | ✓ |  |  |  | + 1.6 |  |  | text |
| T1 | C |  | Writing quality | high-SES students | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | high-SES students | delayed post-test | main | ✓ |  |  |  | + 0.5 |  |  | text |
| T1 | C |  | Writing quality | non-native developing speakers | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | non-native developing speakers | delayed post-test | main | ✓ |  |  |  | + 1.3 |  |  | text |
| T1 | C |  | Writing quality | non-native proficient speakers | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | non-native proficient speakers | delayed post-test | main | ✓ |  |  |  | + 1.1 |  |  | text |
| T1 | C |  | Writing quality | students with disabilities | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | students with disabilities | delayed post-test | main | ✓ |  |  |  | + 1.3 |  |  | text |
| T1 | C |  | Writing quality | students without disabilities | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | students without disabilities | delayed post-test | main | ✓ |  |  |  | + 1.2 |  |  | text |
| T1 | C |  | Writing quality | students with multiple disadvantaged statuses | experimental session | reference | ✓ |  | 4.8 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | students with multiple disadvantaged statuses | experimental session | main | ✓ |  | 8.4 |  | + 3.6 |  |  | text |
| T1 | C |  | Writing quality | students with multiple disadvantaged statuses | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | students with multiple disadvantaged statuses | delayed post-test | main | ✓ |  |  |  | 31% |  |  | text |
| T1 | C |  | Writing quality | students with no disadvantaged statuses | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | students with no disadvantaged statuses | delayed post-test | main | ✓ |  |  |  | 61% |  |  | text |

### Checks: 0 failing, 10 warnings

- **warn** `tasks[0].results[41]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[43]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[45]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[47]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[49]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[51]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[55]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[57]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[55].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[57].effect_type` other_without_term: effect_type is other without a proposed term

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 3 of 3
- estimands: 24 in both runs, 7 only here, 13 only in r2
- estimates: 22 stable, 4 with a differing field, 3 without a counterpart in r2, 0 extra in r2 (5 matched by their cell under another estimand)
- design cells equal: study 13/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 33 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[37]`: estimate est_19: run r2 gives mean_ref=52, sd_ref=12, mean_treat=58, sd_treat=14
- `tasks[0].results[39]`: estimate est_20: run r2 gives mean_ref=45, sd_ref=12, mean_treat=42, sd_treat=11
- `tasks[0].results[55]`: estimate est_30: run r2 gives effect_value=31.0
- `tasks[0].results[57]`: estimate est_31: run r2 gives effect_value=61.0
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
