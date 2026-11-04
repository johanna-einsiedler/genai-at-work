# Split extraction, a trial — Generative artificial intelligence produces differential academic outcomes across socioeconomic, linguistic, and disability contexts (c3dd2c565d1b)

Four passes run 2026-11-04 05:47 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 40,842 input and 8,019 output tokens, about $0.18. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Academic writing tasks | Academic writing tasks focused on education policy topics, completed under two experimental conditions (with and without AI) and a delayed post-test without AI. | 240 university students from eight countries | p. 7 ✓ “Participants completed two experimental sessions... In each session, participants completed two academic writing tasks focused on education policy topics” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Without AI | Standard word-processing software with basic spell-check tools but without access to generative AI systems. | University students | 240 | p. 5 ✓ “A total of 240 students participated in the study” | p. 7 ✓ “In the no-AI condition, participants wrote essays using standard word-processing software with basic spell-check tools but without access to generative AI systems.” |
| T1 | T1 |  |  | With ChatGPT access | Unrestricted access to ChatGPT-4 (GPT-4 model) through a custom interface that logged all prompts and responses. | University students | 240 | p. 5 ✓ “A total of 240 students participated in the study” | p. 7 ✓ “In the AI condition, participants had unrestricted access to ChatGPT-4 (GPT-4 model, version as of October 2024) through a custom interface that logged all prompts and responses.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| writing_quality | Writing quality | Points on a 10-point scale | up | performance | rating | productivity_quality | output | Evaluated by two independent expert raters who were blind to participant characteristics and experimental conditions, scored on a validated rubric | p. 8 ✓ “Writing quality was evaluated by two independent expert raters who were blind to participant characteristics and experimental conditions. Essays were scored on a validated rubric... using a 10-point scale.” |
| time_on_task | Time on task | Minutes | down | performance | duration | productivity_time | worker | Total time taken from task presentation to final submission, recorded automatically by the experimental software | p. 9 ✓ “Time on task measured the total time taken from task presentation to final submission, recorded automatically by the experimental software.” |
| self_efficacy | Self-efficacy | Composite score | up | subjective |  | secondary_outcome | worker | Measured using three 7-point Likert scale items assessing participants' confidence in their writing, organization of ideas, and grammatical accuracy | p. 9 ✓ “Self-efficacy was measured using three 7-point Likert scale items assessing participants’ confidence in their writing, organization of ideas, and grammatical accuracy.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1_overall_quality | T1 | T1 vs C | writing_quality | full sample |  | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample. | p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” |
| e2_overall_time | T1 | T1 vs C | time_on_task | full sample |  | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Time on task, for full sample. | p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” |
| e3_overall_self_efficacy | T1 | T1 vs C | self_efficacy | full sample |  | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Self-efficacy, for full sample. | p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” |
| e4_quality_low_ses | T1 | T1 vs C | writing_quality | Low-SES |  | ai_vs_no_ai | itt | Fig 1 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Low-SES. | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0)...” |
| e5_quality_mid_ses | T1 | T1 vs C | writing_quality | Middle-SES |  | ai_vs_no_ai | itt | Fig 1 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Middle-SES. | p. 12 ✓ “...followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1)...” |
| e6_quality_high_ses | T1 | T1 vs C | writing_quality | High-SES |  | ai_vs_no_ai | itt | Fig 1 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for High-SES. | p. 12 ✓ “...while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |
| e7_quality_ses_interaction | T1 | T1 vs C | writing_quality | full sample |  | interaction | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample. | p. 12 ✓ “Mediation analysis revealed that digital literacy significantly mediated the SES × condition interaction.” |
| e34_quality_low_ses_high_dl | T1 | T1 vs C | writing_quality | Low-SES with above-median digital literacy |  | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Low-SES with above-median digital literacy. | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average...” |
| e35_quality_low_ses_low_dl | T1 | T1 vs C | writing_quality | Low-SES with below-median digital literacy |  | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Low-SES with below-median digital literacy. | p. 12 ✓ “...whereas those with below-median digital literacy gained only + 2.1 points.” |
| e8_quality_nnd | T1 | T1 vs C | writing_quality | Non-native developing |  | ai_vs_no_ai | itt | Fig 2 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Non-native developing. | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5)...” |
| e9_quality_nnp | T1 | T1 vs C | writing_quality | Non-native proficient |  | ai_vs_no_ai | itt | Fig 2 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Non-native proficient. | p. 13 ✓ “...followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4)...” |
| e10_quality_native | T1 | T1 vs C | writing_quality | Native English |  | ai_vs_no_ai | itt | Fig 2 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Native English. | p. 13 ✓ “...while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |
| e11_quality_lang_interaction | T1 | T1 vs C | writing_quality | full sample |  | interaction | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample. | p. 13 ✓ “The condition × language status interaction was significant (F(2237) = 12.4, p < 0.001, η² = 0.09, 95% CI [0.05, 0.13]).” |
| e12_quality_disability | T1 | T1 vs C | writing_quality | With disability |  | ai_vs_no_ai | itt | Fig 3 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for With disability. | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2)...” |
| e13_quality_no_disability | T1 | T1 vs C | writing_quality | Without disability |  | ai_vs_no_ai | itt | Fig 3 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Without disability. | p. 13 ✓ “...than students without disabilities (+ 2.0 points, from 6.4 to 8.4)...” |
| e14_quality_disability_interaction | T1 | T1 vs C | writing_quality | full sample |  | interaction | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample. | p. 13 ✓ “...but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04]).” |
| e15_self_eff_disability | T1 | T1 vs C | self_efficacy | With disability |  | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Self-efficacy, for With disability. | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9)...” |
| e16_self_eff_no_disability | T1 | T1 vs C | self_efficacy | Without disability |  | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Self-efficacy, for Without disability. | p. 14 ✓ “...than students without disabilities (+ 0.9, from 5.2 to 6.1).” |
| e17_self_eff_interaction | T1 | T1 vs C | self_efficacy | full sample |  | interaction | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Self-efficacy, for full sample. | p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 24.6, p < 0.001, η² = 0.09, 95% CI [0.05, 0.13]).” |
| e18_time_disability | T1 | T1 vs C | time_on_task | With disability |  | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Time on task, for With disability. | p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” |
| e19_time_no_disability | T1 | T1 vs C | time_on_task | Without disability |  | ai_vs_no_ai | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Time on task, for Without disability. | p. 14 ✓ “In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12).” |
| e20_time_interaction | T1 | T1 vs C | time_on_task | full sample |  | interaction | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Time on task, for full sample. | p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 18.4, p < 0.001, η² = 0.07, 95% CI [0.04, 0.10]).” |
| e21_transfer_low_ses | T1 | T1 vs C | writing_quality | Low-SES | delayed post-test | pre_vs_post | itt | Fig 4 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Low-SES, at delayed post-test. | p. 14 ✓ “Low-SES students retained 57% of their AI-assisted gain when writing without AI at post-test (gain of + 2.8 with AI, retained + 1.6 at post-test).” |
| e22_transfer_mid_ses | T1 | T1 vs C | writing_quality | Middle-SES | delayed post-test | pre_vs_post | itt | Fig 4 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Middle-SES, at delayed post-test. | p. 14 ✓ “Middle-SES students retained 59% (+ 1.7 gain, retained + 1.0).” |
| e23_transfer_high_ses | T1 | T1 vs C | writing_quality | High-SES | delayed post-test | pre_vs_post | itt | Fig 4 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for High-SES, at delayed post-test. | p. 14 ✓ “High-SES students retained only 42% of their gain (+ 1.2 gain, retained + 0.5).” |
| e24_transfer_ses_interaction | T1 | T1 vs C | writing_quality | full sample | delayed post-test | interaction | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample, at delayed post-test. | p. 14 ✓ “The SES difference in retention was significant (F(2237) = 4.2, p = 0.02, η² = 0.03, 95% CI [0.01, 0.06]).” |
| e25_transfer_nnd | T1 | T1 vs C | writing_quality | Non-native developing | delayed post-test | pre_vs_post | itt | Fig 4 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Non-native developing, at delayed post-test. | p. 14 ✓ “Non-native developing speakers retained only 38% of their AI-assisted gain (+ 3.4 gain, retained + 1.3).” |
| e26_transfer_nnp | T1 | T1 vs C | writing_quality | Non-native proficient | delayed post-test | pre_vs_post | itt | Fig 4 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Non-native proficient, at delayed post-test. | p. 14 ✓ “Non-native proficient speakers retained 55% (+ 2.0 gain, retained + 1.1).” |
| e27_transfer_native | T1 | T1 vs C | writing_quality | Native English | delayed post-test | pre_vs_post | itt | Fig 4 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Native English, at delayed post-test. | p. 14 ✗ “Native speakers retained 57% (+ 1.4 gain, retained + 0.8).” |
| e28_transfer_lang_interaction | T1 | T1 vs C | writing_quality | full sample | delayed post-test | interaction | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample, at delayed post-test. | p. 15 ✓ “The language status difference in retention was significant (F(2237) = 6.8, p = 0.001, η2 = 0.05, 95% CI [0.02, 0.09]).” |
| e29_transfer_disability | T1 | T1 vs C | writing_quality | With disability | delayed post-test | pre_vs_post | itt | Fig 4 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for With disability, at delayed post-test. | p. 15 ✓ “Students with disabilities retained 54% of their gain (+ 2.4 gain, retained + 1.3)...” |
| e30_transfer_no_disability | T1 | T1 vs C | writing_quality | Without disability | delayed post-test | pre_vs_post | itt | Fig 4 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Without disability, at delayed post-test. | p. 15 ✓ “...compared to 60% retention for students without disabilities (+ 2.0 gain, retained + 1.2).” |
| e31_transfer_disability_interaction | T1 | T1 vs C | writing_quality | full sample | delayed post-test | interaction | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample, at delayed post-test. | p. 15 ✓ “This difference was not significant (F(1238) = 1.8, p = 0.18, η² = 0.01, 95% CI [0.00, 0.03]).” |
| e32_quality_multiple_disadvantage | T1 | T1 vs C | writing_quality | Students with multiple disadvantaged statuses |  | ai_vs_no_ai | itt | Fig 5 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Students with multiple disadvantaged statuses. | p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4)...” |
| e36_transfer_multiple_disadvantage | T1 | T1 vs C | writing_quality | Students with multiple disadvantaged statuses | delayed post-test | pre_vs_post | itt | Fig 5 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Students with multiple disadvantaged statuses, at delayed post-test. | p. 15 ✓ “Their error detection rates were lowest... and their learning retention lowest (31%, compared to 61%).” |
| e37_transfer_no_disadvantage | T1 | T1 vs C | writing_quality | Students with no disadvantaged statuses | delayed post-test | pre_vs_post | itt | Fig 5 | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Students with no disadvantaged statuses, at delayed post-test. | p. 15 ✓ “Their error detection rates were lowest... and their learning retention lowest (31%, compared to 61% for students with no disadvantaged statuses).” |
| e33_transfer_intersectional_interaction | T1 | T1 vs C | writing_quality | full sample | delayed post-test | interaction | itt |  | In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample, at delayed post-test. | p. 15 ✓ “A three-way ANOVA examining interactions among all three equity dimensions revealed a significant three-way interaction for error detection (F(4224) = 3.8, p = 0.005) and learning retention (F(4224) = 4.2, p = 0.003).” |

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

### Fig 1 (p. 11) — Fig. 1 Differential effects by socio-economic status. Source: Author’s analysis of experimental data from 240 participants across eight countries

A chart showing the differential outcomes by SES

### Fig 2 (p. 12) — Fig. 2 Differential effects by language status. Source: Author’s analysis of experimental writing quality and error detection data

A chart displaying outcomes based on language background

### Fig 3 (p. 13) — Fig. 3 Differential effects by disability status. Source: Author’s analysis of experimental data on disability status and AI outcomes

A chart showcasing the effects of AI usage among students with and without disabilities

### Fig 4 (p. 14) — Fig. 4 Learning transfer (post-test without AI). Source: Author’s analysis of post-test learning transfer data from 240 participants

A chart indicating the proportion of retained learning across subgroups

### Fig 5 (p. 15) — Fig. 5 Intersectional effects across socioeconomic, linguistic and disability dimensions. Source: Author’s analysis of intersectional effects across multiple disadvantaged student subgroups

A chart visualizing compounded effects across multiple equity-relevant dimensions

### Numbers stated in the text

- p. 1 ✓ “A multigroup field experiment was conducted with 240 university students from eight countries.” — Total sample size and number of countries.
- p. 5 ✓ “A total of 240 students participated in the study (120 female and 120 male) from universities across eight countries: South Africa, Mexico, Norway, India, Qatar, the United States, the United Kingdom, and Australia.” — Total participant demographics and country breakdown.
- p. 5 ✓ “Low-SES students ( n = 80) were typically first-generation university students with below-median household income for their country and limited educational resources, such as fewer books at home, limited access to tutoring, and shared technological devices.” — Sample size and characteristics of low-SES students.
- p. 5 ✓ “Middle-SES students (n = 80) generally had parents with some college education, median household income, and moderate educational resources, including personal digital devices and occasional tutoring.” — Sample size and characteristics of middle-SES students.
- p. 5 ✓ “High-SES students (n = 80) had college-educated parents, above-median household income, and extensive educational resources such as private tutoring, large home libraries, and multiple personal devices.” — Sample size and characteristics of high-SES students.
- p. 7 ✓ “Native English speakers ( n = 80) had English as their first language and were educated in English-medium institutions from primary school.” — Sample size and characteristics of native English speakers.
- p. 7 ✓ “Non-native proficient speakers (n = 80) used English as an additional language but demonstrated advanced proficiency (TOEFL iBT ≥ 90 or IELTS ≥ 7.0).” — Sample size and proficiency scores for non-native proficient speakers.
- p. 7 ✓ “Non-native developing speakers (n = 80) had moderate English proficiency (TOEFL iBT 60–80 or IELTS 5.5–6.5) and typically received language support services at their institutions.” — Sample size and proficiency scores for non-native developing speakers.
- p. 7 ✓ “Regarding disability status, 80 participants had diagnosed learning or communication disabilities, while 160 participants reported no diagnosed disabilities.” — Sample size distribution by disability status.
- p. 7 ✓ “Diagnosed conditions included dyslexia (n = 38), attention deficit hyperactivity disorder (n = 24), autism spectrum disorder (n = 12), and language processing disorders (n = 6).” — Sample size breakdown by specific disability conditions.
- p. 7 ✓ “Response rates varied by site, ranging from 32 to 58%, with an overall response rate of 41%.” — Study response rates across recruitment sites.
- p. 7 ✓ “Attrition across the two sessions was 4.2% ( n = 10), with no significant differences in attrition by subgroup.” — Participant attrition rate between the two study sessions.
- p. 7 ✓ “The mean participant age was 21.8 years (SD = 2.4), with ages ranging from 18 to 29.” — Age distribution of study participants.
- p. 7 ✓ “Participants completed two experimental sessions, each lasting approximately 90 min, scheduled one week apart.” — Duration and timing of the experimental sessions.
- p. 7 ✓ “A separate sample of 40 students (not included in the main study) completed the writing tasks without AI to establish baseline topic equivalence.” — Sample size for the pilot testing of writing tasks.
- p. 8 ✓ “One week after completing both sessions, participants returned for a post-test session lasting approximately 30 min.” — Timing and duration of the post-test session.
- p. 8 ✓ “Semi-structured interviews were conducted with a stratified subsample of 48 participants to explore their experiences, strategies, and perceptions of AI use in academic writing.” — Sample size for the qualitative interviews.
- p. 8 ✓ “Coding was conducted by two independent coders, with inter-coder reliability of 84%, and disagreements resolved through discussion.” — Number of coders and inter-coder reliability for qualitative analysis.
- p. 9 ✓ “Inter-rater reliability for the full dataset was high (ICC = 0.91, 95% CI [0.88, 0.93]).” — Inter-rater reliability score for writing quality evaluation.
- p. 9 ✓ “Specifically, 10 errors were seeded in each AI-generated essay draft: 5 grammatical errors (e.g., subject-verb agreement, tense inconsistencies, article errors) and 5 factual errors (e.g., incorrect dates, misattributed quotes, inaccurate statistics).” — Number and types of errors seeded for the error detection task.
- p. 11 ✓ “Missing data (4.2%) were handled using multiple imputation (mice package in R) with 20 imputations and Rubin’s rules for combining estimates.” — Percentage of missing data and number of imputations used.
- p. 11 ✓ “A priori power analysis indicated that a sample of 240 would provide 80% power to detect small-to-medium interaction effects (f = 0.20) with α = 0.05, assuming correlations among repeated measures of 0.5.” — Sample size and power analysis assumptions.
- p. 11 ✓ “A post-hoc sensitivity analysis indicated that the study had 80% power to detect three-way interaction effects of f = 0.30, but only 50% power to detect f = 0.20 effects.” — Statistical power estimates from the post-hoc sensitivity analysis.
- p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” — Overall improvement in writing quality due to ChatGPT access.
- p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” — Overall change in time spent on task due to AI access.
- p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” — Overall increase in student self-efficacy scores.
- p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” — Writing quality improvements stratified by socioeconomic status.
- p. 12 ✓ “With AI, low-SES students (8.0) still remained below high-SES students (8.8), representing a gap of 0.8 points compared to the without-AI gap of 2.4 points.” — Comparison of achievement gaps between low and high SES students with and without AI.
- p. 12 ✓ “Low-SES participants had significantly lower digital literacy scores (mean = 4.8, SD = 1.2) than middle-SES (mean = 6.1, SD = 1.1) and high-SES participants (mean = 7.2, SD = 1.0), F(2,237) = 42.3, p < 0.001, η2 = 0.26, 95% CI [0.18, 0.34].” — Digital literacy score differences across SES categories.
- p. 12 ✓ “The indirect effect (through digital literacy) was 0.9 points (95% CI [0.4, 1.5]), accounting for 56% of the differential gain between low- and high-SES students.” — Effect size of digital literacy mediating the gains between SES groups.
- p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average, whereas those with below-median digital literacy gained only + 2.1 points.” — Writing quality gains within the low-SES group stratified by digital literacy.
- p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” — Writing quality improvements stratified by language status.
- p. 13 ✓ “With AI access, non-native developing speakers nearly closed the gap with native speakers (8.5 vs. 8.6, p = 0.48), compared to a without-AI gap of 2.1 points.” — Achievement gap closure between non-native developing and native speakers using AI.
- p. 13 ✓ “Native speakers detected 78% (SD = 14%) of seeded errors; non-native proficient speakers detected 62% (SD = 18%); and non-native developing speakers detected only 41% (SD = 16%).” — Error detection rates across different language proficiency groups.
- p. 13 ✓ “The number of uncorrected errors in final submissions followed a similar pattern: native speakers left 0.7 errors (SD = 0.8), non-native proficient speakers left 1.1 errors (SD = 1.0), and non-native developing speakers left 2.3 errors (SD = 1.2), F(2,237) = 15.8, p < 0.001, η² = 0.12, 95% CI [0.07, 0.17].” — Uncorrected error counts in final essays by language status.
- p. 13 ✓ “Error detection rate correlated strongly with writing quality gain across all participants (r = 0.58, p < 0.001).” — Correlation between error detection ability and writing quality improvement.
- p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4), but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04]).” — Writing quality improvements comparing students with and without disabilities.
- p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1).” — Self-efficacy score improvements for students with and without disabilities.
- p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” — Task completion times for students with disabilities, with and without AI.
- p. 14 ✓ “In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12).” — Task completion times for students without disabilities, with and without AI.
- p. 14 ✓ “With AI, students with disabilities took 28% longer than students without disabilities (58 vs. 42 min, p < 0.001).” — Comparison of AI task completion times between students with and without disabilities.
- p. 14 ✓ “Low-SES students retained 57% of their AI-assisted gain when writing without AI at post-test (gain of + 2.8 with AI, retained + 1.6 at post-test).” — Post-test learning retention rates for low-SES students.
- p. 14 ✓ “High-SES students retained only 42% of their gain (+ 1.2 gain, retained + 0.5).” — Post-test learning retention rates for high-SES students.
- p. 14 ✓ “Non-native developing speakers retained only 38% of their AI-assisted gain (+ 3.4 gain, retained + 1.3).” — Post-test learning retention rates for non-native developing speakers.
- p. 14 ✓ “Non-native proficient speakers retained 55% (+ 2.0 gain, retained + 1.1).” — Post-test learning retention rates for non-native proficient speakers.
- p. 15 ✓ “Students with disabilities retained 54% of their gain (+ 2.4 gain, retained + 1.3), compared to 60% retention for students without disabilities (+ 2.0 gain, retained + 1.2).” — Post-test learning retention rates comparing students with and without disabilities.
- p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4) but also faced the greatest risks.” — Immediate writing quality gains for students with multiple disadvantaged statuses.
- p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” — Risks and lower performance metrics for multiply disadvantaged students.
- p. 15 ✓ “A three-way ANOV A examining interactions among all three equity dimensions revealed a significant three-way interaction for error detection (F(4224) = 3.8, p = 0.005) and learning retention (F(4224) = 4.2, p = 0.003).” — Statistical significance of three-way interactions for error detection and retention.
- p. 15 ✓ “The average cell size for the 18 subgroups (3 × 3 × 2) is approximately 13 participants, which limits statistical power for three-way interactions.” — Average sample size per subgroup and implications for statistical power.
- p. 16 ✓ “Low-SES students gained most in writing quality (+ 2.8 points vs. +1.2 for high-SES), narrowing but not closing the achievement gap.” — Comparison of writing quality gains between low and high SES students.
- p. 16 ✓ “Low-SES students with below-median digital literacy gained only + 2.1 points, while those with above-median digital literacy gained + 3.2 points—a difference of more than 50%.” — Difference in gains within the low-SES group based on digital literacy.
- p. 16 ✓ “Non-native developing speakers gained most in quality (+ 3.4 points), nearly closing the gap with native speakers when AI was available.” — Writing quality gains for non-native developing speakers using AI.
- p. 17 ✓ “Digital literacy mediated 56% of the SES × condition interaction, confirming that the “second-level digital divide”—differences in skills to use technology effectively—operates for generative AI just as it has for previous technologies [ 2, 16].” — Mediation effect of digital literacy on SES-based disparities.
- p. 17 ✓ “Students with disabilities gained most in self-efficacy (+ 2.1 vs. +0.9) and showed comparable quality gains to students without disabilities.” — Self-efficacy and quality gains for students with disabilities compared to those without.
- p. 17 ✓ “However, they required 28% longer to complete tasks with AI, suggesting that accessibility barriers partially offset AI’s potential efficiency benefits.” — Increased task completion time with AI for students with disabilities.
- p. 17 ✓ “Students with multiple disadvantaged statuses showed the largest immediate gains (+ 3.6 points) but also the lowest error detection (32%), the most uncorrected errors (3.1), and the poorest learning retention (31%).” — Summary of immediate gains and associated risks for multiply disadvantaged students.
- p. 18 ✓ “Error detection capacity mediated 47% of the language status × condition interaction.” — Mediation effect of error detection capacity on language status disparities.
- p. 18 ✓ “The strong correlation between error detection and gain ( r = 0.58) suggests that gains without detection may be superficial—students appear to improve because AI fixes their errors, but they do not develop the capacity to avoid those errors independently.” — Correlation between error detection and writing quality gain.
- p. 18 ✓ “Interface accessibility mediated 38% of the disability status × condition interaction for time on task.” — Mediation effect of accessibility barriers on task time for students with disabilities.
- p. 20 ✓ “Low-SES students gained most in writing quality (+ 2.8 points vs. +1.2 for high-SES), but this advantage was mediated by digital literacy, which accounted for 56% of the differential effect.” — Summary of writing quality gains and mediation by digital literacy for low-SES students.
- p. 20 ✓ “Non-native developing English speakers gained most in quality (+ 3.4 points), nearly closing the gap with native speakers when AI was available.” — Summary of writing quality gains for non-native developing speakers.
- p. 20 ✓ “However, they detected only 41% of seeded errors (vs. 78% for native speakers), left significantly more errors uncorrected, and retained only 38% of their gains when AI was removed (vs. 57% for native speakers).” — Summary of error detection and retention risks for non-native developing speakers.
- p. 20 ✓ “Students with disabilities gained most in self-efficacy (+ 2.1 vs. +0.9) and showed comparable quality gains to students without disabilities.” — Summary of self-efficacy and quality gains for students with disabilities.
- p. 20 ✓ “However, they required 28% longer to complete tasks with AI, and two-thirds reported at least one accessibility barrier.” — Summary of increased task time and accessibility barriers for students with disabilities.
- p. 20 ✓ “Intersectional analysis revealed that these effects compound multiplicatively: students with multiple disadvantaged statuses showed the largest immediate gains (+ 3.6 points) but also the greatest risks—lowest error detection (32%), most uncorrected errors (3.1), and poorest learning retention (31%).” — Summary of compounded gains and risks for multiply disadvantaged students.

## c. The estimates mapped to the estimands

### e1_overall_quality — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | text | Overall difference |  |  |  |  |  |  |  | + 1.8 | 1.8 | mean_difference | points |  | [1.5, 2.1] |  | < 0.001 | Cohen’s d = 1.2 |  | p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” |  |

*Why est_1 is the main estimate:* Main overall effect estimate stated in the text.

### e2_overall_time — In Academic writing tasks, With ChatGPT access versus Without AI on Time on task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | text | Overall difference |  |  |  |  |  |  |  | − 3.2 | -3.2 | mean_difference | minutes |  | [-6.1, -0.3] | 0.04 |  |  |  | p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” |  |

*Why est_2 is the main estimate:* Main overall effect estimate for time stated in the text.

### e3_overall_self_efficacy — In Academic writing tasks, With ChatGPT access versus Without AI on Self-efficacy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | text | Overall difference |  |  |  |  |  |  |  | + 1.1 | 1.1 | mean_difference | composite score |  | [0.9, 1.3] |  | < 0.001 |  |  | p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” |  |

*Why est_3 is the main estimate:* Main overall effect estimate for self-efficacy stated in the text.

### e4_quality_low_ses — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Low-SES.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | Subgroup analysis |  | 5.2 |  |  | 8.0 |  |  | + 2.8 | 2.8 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |  |

*Why est_4 is the main estimate:* Main estimate for Low-SES subgroup stated in the text.

### e5_quality_mid_ses — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Middle-SES.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | text | Subgroup analysis |  | 6.4 |  |  | 8.1 |  |  | + 1.7 | 1.7 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |  |

*Why est_5 is the main estimate:* Main estimate for Middle-SES subgroup stated in the text.

### e6_quality_high_ses — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for High-SES.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | text | Subgroup analysis |  | 7.6 |  |  | 8.8 |  |  | + 1.2 | 1.2 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |  |

*Why est_6 is the main estimate:* Main estimate for High-SES subgroup stated in the text.

### e7_quality_ses_interaction — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample.

*No estimate mapped.*

### e34_quality_low_ses_high_dl — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Low-SES with above-median digital literacy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | text | Subgroup analysis based on digital literacy |  |  |  |  |  |  |  | + 3.2 | 3.2 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average, whereas those with below-median digital literacy gained only + 2.1 points.” |  |

*Why est_7 is the main estimate:* Main estimate for Low-SES students with above-median digital literacy stated in the text.

### e35_quality_low_ses_low_dl — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Low-SES with below-median digital literacy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | text | Subgroup analysis based on digital literacy |  |  |  |  |  |  |  | + 2.1 | 2.1 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average, whereas those with below-median digital literacy gained only + 2.1 points.” |  |

*Why est_8 is the main estimate:* Main estimate for Low-SES students with below-median digital literacy stated in the text.

### e8_quality_nnd — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Non-native developing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | text | Subgroup analysis |  | 5.1 |  |  | 8.5 |  |  | + 3.4 | 3.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |  |

*Why est_9 is the main estimate:* Main estimate for Non-native developing speakers stated in the text.

### e9_quality_nnp — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Non-native proficient.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | text | Subgroup analysis |  | 6.4 |  |  | 8.4 |  |  | + 2.0 | 2.0 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |  |

*Why est_10 is the main estimate:* Main estimate for Non-native proficient speakers stated in the text.

### e10_quality_native — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Native English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | text | Subgroup analysis |  | 7.2 |  |  | 8.6 |  |  | + 1.4 | 1.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |  |

*Why est_11 is the main estimate:* Main estimate for Native English speakers stated in the text.

### e11_quality_lang_interaction — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample.

*No estimate mapped.*

### e12_quality_disability — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for With disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | text | Subgroup analysis |  | 5.8 |  |  | 8.2 |  |  | + 2.4 | 2.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4), but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04]).” |  |

*Why est_12 is the main estimate:* Main estimate for students with disabilities stated in the text.

### e13_quality_no_disability — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Without disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | text | Subgroup analysis |  | 6.4 |  |  | 8.4 |  |  | + 2.0 | 2.0 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4), but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04]).” |  |

*Why est_13 is the main estimate:* Main estimate for students without disabilities stated in the text.

### e14_quality_disability_interaction — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | text | Interaction analysis |  |  |  |  |  |  |  | 0.01 | 0.01 | other | eta-squared |  | [0.0, 0.04] | 0.08 |  | F(1,238) = 3.2 |  | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4), but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04]).” |  |

*Why est_14 is the main estimate:* Main interaction effect estimate for disability status stated in the text.

### e15_self_eff_disability — In Academic writing tasks, With ChatGPT access versus Without AI on Self-efficacy, for With disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | text | Subgroup analysis |  | 3.8 |  |  | 5.9 |  |  | + 2.1 | 2.1 | mean_difference | composite score |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1).” |  |

*Why est_15 is the main estimate:* Main self-efficacy estimate for students with disabilities stated in the text.

### e16_self_eff_no_disability — In Academic writing tasks, With ChatGPT access versus Without AI on Self-efficacy, for Without disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | text | Subgroup analysis |  | 5.2 |  |  | 6.1 |  |  | + 0.9 | 0.9 | mean_difference | composite score |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1).” |  |

*Why est_16 is the main estimate:* Main self-efficacy estimate for students without disabilities stated in the text.

### e17_self_eff_interaction — In Academic writing tasks, With ChatGPT access versus Without AI on Self-efficacy, for full sample.

*No estimate mapped.*

### e18_time_disability — In Academic writing tasks, With ChatGPT access versus Without AI on Time on task, for With disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | text | Subgroup analysis |  | 52 | 12 |  | 58 | 14 |  |  |  |  | min |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” |  |

*Why est_17 is the main estimate:* Main time-on-task estimate for students with disabilities stated in the text.

### e19_time_no_disability — In Academic writing tasks, With ChatGPT access versus Without AI on Time on task, for Without disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | text | Subgroup analysis |  | 45 | 12 |  | 42 | 11 |  |  |  |  | min |  |  |  |  |  |  | p. 14 ✓ “In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12).” |  |

*Why est_18 is the main estimate:* Main time-on-task estimate for students without disabilities stated in the text.

### e20_time_interaction — In Academic writing tasks, With ChatGPT access versus Without AI on Time on task, for full sample.

*No estimate mapped.*

### e21_transfer_low_ses — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Low-SES, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | text | Subgroup analysis at delayed post-test |  |  |  |  |  |  |  | + 1.6 | 1.6 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Low-SES students retained 57% of their AI-assisted gain when writing without AI at post-test (gain of + 2.8 with AI, retained + 1.6 at post-test).” |  |

*Why est_19 is the main estimate:* Main retention estimate for Low-SES subgroup stated in the text.

### e22_transfer_mid_ses — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Middle-SES, at delayed post-test.

*No estimate mapped.*

### e23_transfer_high_ses — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for High-SES, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | text | Subgroup analysis at delayed post-test |  |  |  |  |  |  |  | + 0.5 | 0.5 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “High-SES students retained only 42% of their gain (+ 1.2 gain, retained + 0.5).” |  |

*Why est_20 is the main estimate:* Main retention estimate for High-SES subgroup stated in the text.

### e24_transfer_ses_interaction — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample, at delayed post-test.

*No estimate mapped.*

### e25_transfer_nnd — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Non-native developing, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | text | Subgroup analysis at delayed post-test |  |  |  |  |  |  |  | + 1.3 | 1.3 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Non-native developing speakers retained only 38% of their AI-assisted gain (+ 3.4 gain, retained + 1.3).” |  |

*Why est_21 is the main estimate:* Main retention estimate for Non-native developing subgroup stated in the text.

### e26_transfer_nnp — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Non-native proficient, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | text | Subgroup analysis at delayed post-test |  |  |  |  |  |  |  | + 1.1 | 1.1 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Non-native proficient speakers retained 55% (+ 2.0 gain, retained + 1.1).” |  |

*Why est_22 is the main estimate:* Main retention estimate for Non-native proficient subgroup stated in the text.

### e27_transfer_native — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Native English, at delayed post-test.

*No estimate mapped.*

### e28_transfer_lang_interaction — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample, at delayed post-test.

*No estimate mapped.*

### e29_transfer_disability — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for With disability, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | text | Subgroup analysis at delayed post-test |  |  |  |  |  |  |  | + 1.3 | 1.3 | mean_difference | points |  |  |  |  |  |  | p. 15 ✓ “Students with disabilities retained 54% of their gain (+ 2.4 gain, retained + 1.3), compared to 60% retention for students without disabilities (+ 2.0 gain, retained + 1.2).” |  |

*Why est_23 is the main estimate:* Main retention estimate for students with disabilities stated in the text.

### e30_transfer_no_disability — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Without disability, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | text | Subgroup analysis at delayed post-test |  |  |  |  |  |  |  | + 1.2 | 1.2 | mean_difference | points |  |  |  |  |  |  | p. 15 ✓ “Students with disabilities retained 54% of their gain (+ 2.4 gain, retained + 1.3), compared to 60% retention for students without disabilities (+ 2.0 gain, retained + 1.2).” |  |

*Why est_24 is the main estimate:* Main retention estimate for students without disabilities stated in the text.

### e31_transfer_disability_interaction — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample, at delayed post-test.

*No estimate mapped.*

### e32_quality_multiple_disadvantage — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Students with multiple disadvantaged statuses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | text | Intersectional subgroup analysis |  | 4.8 |  |  | 8.4 |  |  | + 3.6 | 3.6 | mean_difference | points |  |  |  |  |  |  | p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4) but also faced the greatest risks.” |  |

*Why est_25 is the main estimate:* Main estimate for students with multiple disadvantaged statuses stated in the text.

### e36_transfer_multiple_disadvantage — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Students with multiple disadvantaged statuses, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | text | Intersectional subgroup analysis at delayed post-test |  |  |  |  |  |  |  | 31 | 31.0 | other (retention rate) | percent |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” |  |

*Why est_26 is the main estimate:* Main retention estimate for students with multiple disadvantaged statuses stated in the text.

### e37_transfer_no_disadvantage — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for Students with no disadvantaged statuses, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | text | Intersectional subgroup analysis at delayed post-test |  |  |  |  |  |  |  | 61 | 61.0 | other (retention rate) | percent |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” |  |

*Why est_27 is the main estimate:* Main retention estimate for students with no disadvantaged statuses stated in the text.

### e33_transfer_intersectional_interaction — In Academic writing tasks, With ChatGPT access versus Without AI on Writing quality, for full sample, at delayed post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | text | Three-way ANOVA interaction analysis |  |  |  |  |  |  |  |  |  | other |  |  |  | 0.003 |  | F(4224) = 4.2 |  | p. 15 ✓ “A three-way ANOV A examining interactions among all three equity dimensions revealed a significant three-way interaction for error detection (F(4224) = 3.8, p = 0.005) and learning retention (F(4224) = 4.2, p = 0.003).” |  |

*Why est_28 is the main estimate:* Main estimate for the three-way interaction on learning retention stated in the text.

### Estimands without a number

- e7_quality_ses_interaction: No interaction effect estimate in pass b text for writing quality by SES.
- e11_quality_lang_interaction: No interaction effect estimate in pass b text for writing quality by language status.
- e17_self_eff_interaction: No interaction effect estimate in pass b text for self-efficacy.
- e20_time_interaction: No interaction effect estimate in pass b text for time on task.
- e22_transfer_mid_ses: Middle-SES retention is not stated in pass b text quotes.
- e24_transfer_ses_interaction: No interaction effect estimate in pass b text.
- e27_transfer_native: Native speakers retention in points is not stated in pass b text quotes.
- e28_transfer_lang_interaction: No interaction effect estimate in pass b text.
- e31_transfer_disability_interaction: No interaction effect estimate in pass b text.

### Effect estimates in the exhibits that belong to no estimand

- text, page 12: Gap in writing quality between low and high SES students, with and without AI.
- text, page 12: Digital literacy differences across SES groups.
- text, page 12: Mediation of digital literacy on SES gap.
- text, page 13: Gap in writing quality between language groups.
- text, page 13: Error detection rates across language groups.
- text, page 13: Uncorrected errors by language status.
- text, page 13: Correlation between error detection and quality gain.
- text, page 14: Cross-group comparison of time on task with AI.
- text, page 15: Interaction effect on error detection.
- text, page 17: Mediation effect of digital literacy.
- text, page 18: Mediation effect of error detection capacity.
- text, page 18: Mediation effect of interface accessibility.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "online_rct" (p. 8 ✓) |
| identification_strategy | "random_assignment" (p. 7 ✓) |
| experimental_design | "within_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 9 |
| period_end_year | 2025 (p. 7 ✓) |
| period_end_month | 2 |
| sample_size | 240 (p. 5 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "no" (p. 7 ✓) |
| focus_topic | "inequality" (p. 4 ✓) |
| focus_topic_secondary | ["productivity"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 7 ✓) |
| study_notes | "The study investigates differential effects across SES, language status, and disability status in a counterbalanced within-subjects design." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Academic writing tasks focused on education policy topics" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Students wrote essays on education policy topics under two conditions (with and without AI) in a counterbalanced order." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "University students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 240 (p. 5 ✓) |
| arm_description | "Standard word-processing software with basic spell-check tools but without access to generative AI systems." (p. 7 ✓) |
| arm_notes | "Within-subjects design, all 240 participants completed both conditions." |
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
| sample_population | "University students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 240 (p. 5 ✓) |
| arm_description | "Unrestricted access to ChatGPT-4 (GPT-4 model) through a custom interface that logged all prompts and responses." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4 (GPT-4 model, version as of October 2024)" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 55 result row(s) (27 reference-arm rows, 55 marked main). Quotes found: 129/129.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Writing quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | full sample |  | main | ✓ |  |  |  | + 1.8 |  | < 0.001 | text |
| T1 | C |  | Time on task | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time on task | full sample |  | main | ✓ |  |  |  | − 3.2 |  | 0.04 | text |
| T1 | C |  | Self-efficacy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | full sample |  | main | ✓ |  |  |  | + 1.1 |  | < 0.001 | text |
| T1 | C |  | Writing quality | Low-SES |  | reference | ✓ |  | 5.2 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Low-SES |  | main | ✓ |  | 8.0 |  | + 2.8 |  |  | text |
| T1 | C |  | Writing quality | Middle-SES |  | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Middle-SES |  | main | ✓ |  | 8.1 |  | + 1.7 |  |  | text |
| T1 | C |  | Writing quality | High-SES |  | reference | ✓ |  | 7.6 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | High-SES |  | main | ✓ |  | 8.8 |  | + 1.2 |  |  | text |
| T1 | C |  | Writing quality | Low-SES with above-median digital literacy |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Low-SES with above-median digital literacy |  | main | ✓ |  |  |  | + 3.2 |  |  | text |
| T1 | C |  | Writing quality | Low-SES with below-median digital literacy |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Low-SES with below-median digital literacy |  | main | ✓ |  |  |  | + 2.1 |  |  | text |
| T1 | C |  | Writing quality | Non-native developing |  | reference | ✓ |  | 5.1 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Non-native developing |  | main | ✓ |  | 8.5 |  | + 3.4 |  |  | text |
| T1 | C |  | Writing quality | Non-native proficient |  | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Non-native proficient |  | main | ✓ |  | 8.4 |  | + 2.0 |  |  | text |
| T1 | C |  | Writing quality | Native English |  | reference | ✓ |  | 7.2 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Native English |  | main | ✓ |  | 8.6 |  | + 1.4 |  |  | text |
| T1 | C |  | Writing quality | With disability |  | reference | ✓ |  | 5.8 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | With disability |  | main | ✓ |  | 8.2 |  | + 2.4 |  |  | text |
| T1 | C |  | Writing quality | Without disability |  | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Without disability |  | main | ✓ |  | 8.4 |  | + 2.0 |  |  | text |
| T1 | T1 | C | Writing quality | full sample |  | main | ✓ |  |  |  | 0.01 |  | 0.08 | text |
| T1 | C |  | Self-efficacy | With disability |  | reference | ✓ |  | 3.8 |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | With disability |  | main | ✓ |  | 5.9 |  | + 2.1 |  |  | text |
| T1 | C |  | Self-efficacy | Without disability |  | reference | ✓ |  | 5.2 |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | Without disability |  | main | ✓ |  | 6.1 |  | + 0.9 |  |  | text |
| T1 | C |  | Time on task | With disability |  | reference | ✓ |  | 52 | 12 |  |  |  | text |
| T1 | T1 | C | Time on task | With disability |  | main | ✓ |  | 58 | 14 |  |  |  | text |
| T1 | C |  | Time on task | Without disability |  | reference | ✓ |  | 45 | 12 |  |  |  | text |
| T1 | T1 | C | Time on task | Without disability |  | main | ✓ |  | 42 | 11 |  |  |  | text |
| T1 | C |  | Writing quality | Low-SES | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Low-SES | delayed post-test | main | ✓ |  |  |  | + 1.6 |  |  | text |
| T1 | C |  | Writing quality | High-SES | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | High-SES | delayed post-test | main | ✓ |  |  |  | + 0.5 |  |  | text |
| T1 | C |  | Writing quality | Non-native developing | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Non-native developing | delayed post-test | main | ✓ |  |  |  | + 1.3 |  |  | text |
| T1 | C |  | Writing quality | Non-native proficient | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Non-native proficient | delayed post-test | main | ✓ |  |  |  | + 1.1 |  |  | text |
| T1 | C |  | Writing quality | With disability | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | With disability | delayed post-test | main | ✓ |  |  |  | + 1.3 |  |  | text |
| T1 | C |  | Writing quality | Without disability | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Without disability | delayed post-test | main | ✓ |  |  |  | + 1.2 |  |  | text |
| T1 | C |  | Writing quality | Students with multiple disadvantaged statuses |  | reference | ✓ |  | 4.8 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Students with multiple disadvantaged statuses |  | main | ✓ |  | 8.4 |  | + 3.6 |  |  | text |
| T1 | C |  | Writing quality | Students with multiple disadvantaged statuses | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Students with multiple disadvantaged statuses | delayed post-test | main | ✓ |  |  |  | 31 |  |  | text |
| T1 | C |  | Writing quality | Students with no disadvantaged statuses | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Students with no disadvantaged statuses | delayed post-test | main | ✓ |  |  |  | 61 |  |  | text |
| T1 | C |  | Writing quality | full sample | delayed post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | full sample | delayed post-test | main | ✓ |  |  |  |  |  | 0.003 | text |

### Checks: 3 failing, 10 warnings

- **fail** `tasks[0].results[26]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[50].effect_type` not_in_options: 'other (retention rate)' is not a category of effect_type
- **fail** `tasks[0].results[52].effect_type` not_in_options: 'other (retention rate)' is not a category of effect_type
- **warn** `tasks[0].results[36]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'placebo_tool'
- **warn** `tasks[0].results[38]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'placebo_tool'
- **warn** `tasks[0].results[40]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'placebo_tool'
- **warn** `tasks[0].results[42]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'placebo_tool'
- **warn** `tasks[0].results[44]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'placebo_tool'
- **warn** `tasks[0].results[46]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'placebo_tool'
- **warn** `tasks[0].results[50]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'placebo_tool'
- **warn** `tasks[0].results[52]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'placebo_tool'
- **warn** `tasks[0].results[26].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[54].effect_type` other_without_term: effect_type is other without a proposed term
