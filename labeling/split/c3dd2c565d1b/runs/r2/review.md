# Split extraction, a trial — Generative artificial intelligence produces differential academic outcomes across socioeconomic, linguistic, and disability contexts (c3dd2c565d1b)

Four passes run 2026-11-17 05:55 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 106,465 input and 80,915 output tokens, about $1.18. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Academic writing | Participants completed academic writing tasks focused on education policy topics under two experimental conditions (with and without AI access, counterbalanced). A delayed post-test without AI was conducted one week later to measure learning transfer. | 240 university students from eight countries | p. 5 ✓ “Participants completed academic writing tasks under two experimental conditions: with ChatGPT access and without AI assistance.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | Without AI assistance | Standard word-processing software with basic spell-check tools | University students from eight countries | 240 | p. 5 ✓ “A total of 240 students participated in the study” | p. 7 ✓ “In the no-AI condition, participants wrote essays using standard word-processing software with basic spell-check tools but without access to generative AI systems.” |
| C2 | T1 | yes | none | Single arm (descriptive) | No comparison condition (descriptive baseline for AI-only measures) | University students from eight countries |  |  | p. 7 ✓ “The system recorded all user prompts, AI responses, timestamps, and revision actions.” |
| T1 | T1 |  |  | ChatGPT access | Unrestricted access to ChatGPT-4 through a custom interface | University students from eight countries | 240 | p. 5 ✓ “A total of 240 students participated in the study” | p. 7 ✓ “In the AI condition, participants had unrestricted access to ChatGPT-4 (GPT-4 model, version as of October 2024) through a custom interface that logged all prompts and responses.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Writing quality | points (10-point scale) | up | performance | rating | productivity_quality | output | Graded by independent expert raters on a validated rubric | p. 8 ✓ “Writing quality was evaluated by two independent expert raters who were blind to participant characteristics and experimental conditions. Essays were scored on a validated rubric...” |
| O2 | Time on task | minutes | down | performance | duration | productivity_time | worker | Recorded automatically by the experimental software | p. 9 ✓ “Time on task measured the total time taken from task presentation to final submission, recorded automatically by the experimental software.” |
| O3 | Self-efficacy | points (7-point Likert scale) | up | subjective |  | secondary_outcome | worker | Self-reported via three Likert scale items | p. 9 ✓ “Self-efficacy was measured using three 7-point Likert scale items assessing participants’ confidence in their writing, organization of ideas, and grammatical accuracy.” |
| O4 | Error detection rate | percentage | up | performance | pass_rate | productivity_quality | worker | Percentage of 10 seeded grammatical and factual errors corrected | p. 9 ✓ “Error detection rate was calculated as the percentage of seeded errors corrected by participants in their final submission.” |
| O5 | Uncorrected errors | count | down | performance | error_count | productivity_quality | worker | Number of seeded errors left uncorrected in the final submission | p. 13 ✓ “The number of uncorrected errors in final submissions followed a similar pattern: native speakers left 0.7 errors (SD = 0.8)...” |
| O6 | Accessibility barriers | points (7-point Likert scale) | down | subjective |  | secondary_outcome | worker | Self-reported on a 5-item scale | p. 9 ✓ “Accessibility barriers were assessed using a 5-item scale developed for this study measuring perceived barriers in using the AI interface.” |
| O7 | Uncritical acceptance of AI suggestions | percentage | down | behaviour |  | adoption_usage | worker | Percentage of times AI suggestions were accepted without modification | p. 17 ✓ “without modification 67% of the time (vs. 31% for native speakers) and asked few follow-up questions.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for full sample. | p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” |
| E2 | T1 | T1 vs C | O1 | Low-SES |  | ai_vs_no_ai |  | Fig. 1 | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Low-SES. | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students...” |
| E3 | T1 | T1 vs C | O1 | Middle-SES |  | ai_vs_no_ai |  | Fig. 1 | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Middle-SES. | p. 12 ✓ “...followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least...” |
| E4 | T1 | T1 vs C | O1 | High-SES |  | ai_vs_no_ai |  | Fig. 1 | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for High-SES. | p. 12 ✓ “...while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |
| E5 | T1 | T1 vs C | O1 | Low-SES vs High-SES |  | interaction |  |  | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Low-SES vs High-SES. | p. 12 ✓ “When digital literacy was entered as a covariate, the condition × SES interaction was substantially reduced but remained significant (p = 0.03)...” |
| E6 | T1 | T1 vs C | O1 | Low-SES with above-median digital literacy |  | ai_vs_no_ai |  |  | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Low-SES with above-median digital literacy. | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average...” |
| E7 | T1 | T1 vs C | O1 | Low-SES with below-median digital literacy |  | ai_vs_no_ai |  |  | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Low-SES with below-median digital literacy. | p. 12 ✓ “...whereas those with below-median digital literacy gained only + 2.1 points.” |
| E8 | T1 | T1 vs C | O1 | Non-native developing speakers |  | ai_vs_no_ai |  | Fig. 2 | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Non-native developing speakers. | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5)...” |
| E9 | T1 | T1 vs C | O1 | Non-native proficient speakers |  | ai_vs_no_ai |  | Fig. 2 | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Non-native proficient speakers. | p. 13 ✓ “...followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4)...” |
| E10 | T1 | T1 vs C | O1 | Native speakers |  | ai_vs_no_ai |  | Fig. 2 | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Native speakers. | p. 13 ✓ “...while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |
| E11 | T1 | T1 vs C | O1 | Language status |  | interaction |  | Fig. 2 | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Language status. | p. 13 ✓ “The condition × language status interaction was significant (F(2237) = 12.4, p < 0.001, η² = 0.09, 95% CI [0.05, 0.13]).” |
| E12 | T1 | T1 vs C | O1 | Students with disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Students with disabilities. | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2)...” |
| E13 | T1 | T1 vs C | O1 | Students without disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Students without disabilities. | p. 13 ✓ “...than students without disabilities (+ 2.0 points, from 6.4 to 8.4)...” |
| E14 | T1 | T1 vs C | O1 | Students with vs without disabilities |  | interaction |  | Fig. 3 | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Students with vs without disabilities. | p. 13 ✓ “...but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04]).” |
| E15 | T1 | T1 vs C | O1 | Students with multiple disadvantaged statuses |  | ai_vs_no_ai |  | Fig. 5 | In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Students with multiple disadvantaged statuses. | p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4)...” |
| E16 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In Academic writing, ChatGPT access versus Without AI assistance on Time on task, for full sample. | p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” |
| E17 | T1 | T1 vs C | O2 | Students with disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing, ChatGPT access versus Without AI assistance on Time on task, for Students with disabilities. | p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” |
| E18 | T1 | T1 vs C | O2 | Students without disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing, ChatGPT access versus Without AI assistance on Time on task, for Students without disabilities. | p. 14 ✓ “In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12).” |
| E19 | T1 | T1 vs C | O2 | Students with vs without disabilities |  | interaction |  | Fig. 3 | In Academic writing, ChatGPT access versus Without AI assistance on Time on task, for Students with vs without disabilities. | p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 18.4, p < 0.001, η² = 0.07, 95% CI [0.04, 0.10]).” |
| E20 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for full sample. | p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” |
| E21 | T1 | T1 vs C | O3 | Students with disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for Students with disabilities. | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9)...” |
| E22 | T1 | T1 vs C | O3 | Students without disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for Students without disabilities. | p. 14 ✓ “...than students without disabilities (+ 0.9, from 5.2 to 6.1).” |
| E23 | T1 | T1 vs C | O3 | Students with vs without disabilities |  | interaction |  | Fig. 3 | In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for Students with vs without disabilities. | p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 24.6, p < 0.001, η² = 0.09, 95% CI [0.05, 0.13]).” |
| E24 | T1 | T1 vs C2 | O4 | Native speakers |  | other |  | Fig. 2 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Native speakers. | p. 13 ✓ “Native speakers detected 78% (SD = 14%) of seeded errors;” |
| E25 | T1 | T1 vs C2 | O4 | Non-native proficient speakers |  | other |  | Fig. 2 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Non-native proficient speakers. | p. 13 ✓ “...non-native proficient speakers detected 62% (SD = 18%);” |
| E26 | T1 | T1 vs C2 | O4 | Non-native developing speakers |  | other |  | Fig. 2 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Non-native developing speakers. | p. 13 ✓ “...and non-native developing speakers detected only 41% (SD = 16%).” |
| E27 | T1 | T1 vs C2 | O4 | Language status |  | other |  | Fig. 2 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Language status. | p. 13 ✓ “Error detection rates differed significantly by language status (F(2,237) = 18.2, p < 0.001, η² = 0.13, 95% CI [0.08, 0.18]).” |
| E28 | T1 | T1 vs C2 | O4 | Students with multiple disadvantaged statuses |  | other |  | Fig. 5 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Students with multiple disadvantaged statuses. | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses)...” |
| E29 | T1 | T1 vs C2 | O4 | Students with no disadvantaged statuses |  | other |  | Fig. 5 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Students with no disadvantaged statuses. | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses)...” |
| E30 | T1 | T1 vs C2 | O5 | Native speakers |  | other |  | Fig. 2 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Native speakers. | p. 13 ✓ “The number of uncorrected errors in final submissions followed a similar pattern: native speakers left 0.7 errors (SD = 0.8)...” |
| E31 | T1 | T1 vs C2 | O5 | Non-native proficient speakers |  | other |  | Fig. 2 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Non-native proficient speakers. | p. 13 ✓ “...non-native proficient speakers left 1.1 errors (SD = 1.0)...” |
| E32 | T1 | T1 vs C2 | O5 | Non-native developing speakers |  | other |  | Fig. 2 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Non-native developing speakers. | p. 13 ✓ “...and non-native developing speakers left 2.3 errors (SD = 1.2)...” |
| E33 | T1 | T1 vs C2 | O5 | Language status |  | other |  | Fig. 2 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Language status. | p. 13 ✓ “...and non-native developing speakers left 2.3 errors (SD = 1.2), F(2,237) = 15.8, p < 0.001, η² = 0.12, 95% CI [0.07, 0.17].” |
| E34 | T1 | T1 vs C2 | O5 | Students with multiple disadvantaged statuses |  | other |  | Fig. 5 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Students with multiple disadvantaged statuses. | p. 15 ✓ “...their uncorrected errors highest (3.1, compared to 0.6)...” |
| E35 | T1 | T1 vs C2 | O5 | Students with no disadvantaged statuses |  | other |  | Fig. 5 | In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Students with no disadvantaged statuses. | p. 15 ✓ “...their uncorrected errors highest (3.1, compared to 0.6)...” |
| E36 | T1 | T1 vs C2 | O6 | Disability status |  | other |  |  | In Academic writing, ChatGPT access versus Single arm (descriptive) on Accessibility barriers, for Disability status. | p. 10 ✓ “Path a (Disability status → Accessibility barriers): β = 1.35, p < 0.001” |
| E37 | T1 | T1 vs C2 | O4 | SES x Language status x Disability status |  | interaction |  |  | In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for SES x Language status x Disability status. | p. 15 ✓ “A three-way ANOVA examining interactions among all three equity dimensions revealed a significant three-way interaction for error detection (F(4224) = 3.8, p = 0.005)...” |
| E38 | T1 | T1 vs C | O3 | Dyslexia |  | ai_vs_no_ai |  |  | In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for Dyslexia. | p. 14 ✓ “This effect was particularly pronounced for students with dyslexia (+ 2.4)...” |
| E39 | T1 | T1 vs C | O3 | ADHD |  | ai_vs_no_ai |  |  | In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for ADHD. | p. 14 ✓ “...and ADHD (+ 2.2)...” |
| E40 | T1 | T1 vs C | O3 | Autism spectrum disorder |  | ai_vs_no_ai |  |  | In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for Autism spectrum disorder. | p. 14 ✓ “...and somewhat smaller for students with autism spectrum disorder (+ 1.4).” |
| E41 | T1 | T1 vs C2 | O7 | Non-native developing speakers |  | other |  |  | In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncritical acceptance of AI suggestions, for Non-native developing speakers. | p. 17 ✓ “without modification 67% of the time (vs. 31% for native speakers) and asked few follow-up questions.” |
| E42 | T1 | T1 vs C2 | O7 | Native speakers |  | other |  |  | In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncritical acceptance of AI suggestions, for Native speakers. | p. 17 ✓ “without modification 67% of the time (vs. 31% for native speakers) and asked few follow-up questions.” |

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

### Fig. 1 (p. 11) — Fig. 1 Differential effects by socio- economic status. Source: Author’s analysis of experimental data from 240 participants across eight countries

Shows differential writing quality effects of AI access by socioeconomic status.

| label | value |
|---|---|
| participants | 240 |
| countries | eight |

Numbers found on the page: 1/1.

### Fig. 2 (p. 12) — Fig. 2 Differential effects by language status. Source: Author’s analysis of experimental writing quality and error detection data

Shows differential effects of AI on writing quality and error detection across language statuses.

### Fig. 3 (p. 13) — Fig. 3 Differential effects by disability status. Source: Author’s analysis of experimental data on disability status and AI outcomes

Shows differential effects of AI by student disability status.

### Fig. 4 (p. 14) — Fig. 4 Learning transfer (post-test without AI). Source: Author’s analysis of post-test learning transfer data from 240 participants

Shows post-test learning transfer outcomes when AI is removed.

| label | value |
|---|---|
| participants | 240 |

Numbers found on the page: 1/1.

### Fig. 5 (p. 15) — Fig. 5 Intersectional effects across socioeconomic, linguistic and disability dimensions. Source: Author’s analysis of intersectional effects across multiple disadvantaged student subgroups

Shows the intersectional effects across socioeconomic, linguistic, and disability dimensions on outcomes.

### Numbers stated in the text

- p. 5 ✓ “A total of 240 students participated in the study (120 female and 120 male) from universities across eight countries: South Africa, Mexico, Norway, India, Qatar, the United States, the United Kingdom, and Australia.” — Total sample size and demographic breakdown by gender and countries.
- p. 5 ✓ “Low-SES students ( n = 80) were typically first-generation university students with below-median household income for their country and limited educational resources, such as fewer books at home, limited access to tutoring, and shared technological devices.” — Sample size and characteristics of the low socioeconomic status subgroup.
- p. 7 ✓ “Native English speakers ( n = 80) had English as their first language and were educated in English-medium institutions from primary school.” — Sample size and characteristics of the Native English speakers subgroup.
- p. 7 ✓ “Regarding disability status, 80 participants had diagnosed learning or communication disabilities, while 160 participants reported no diagnosed disabilities.” — Sample sizes for the subgroups with and without diagnosed disabilities.
- p. 7 ✓ “Diagnosed conditions included dyslexia (n = 38), attention deficit hyperactivity disorder (n = 24), autism spectrum disorder (n = 12), and language processing disorders (n = 6).” — Specific sample sizes for each diagnosed disability type.
- p. 7 ✓ “The mean participant age was 21.8 years (SD = 2.4), with ages ranging from 18 to 29.” — Descriptive statistics for the age of study participants.
- p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” — Overall mean effect size and significance of AI access on writing quality.
- p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” — Overall mean effect size and significance of AI access on time on task.
- p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” — Overall mean effect size and significance of AI access on self-efficacy.
- p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” — Differential writing quality score gains across socioeconomic status subgroups.
- p. 12 ✓ “With AI, low-SES students (8.0) still remained below high-SES students (8.8), representing a gap of 0.8 points compared to the without-AI gap of 2.4 points.” — The narrowed achievement gap between low-SES and high-SES students using AI.
- p. 12 ✓ “Low-SES participants had significantly lower digital literacy scores (mean = 4.8, SD = 1.2) than middle-SES (mean = 6.1, SD = 1.1) and high-SES participants (mean = 7.2, SD = 1.0), F(2,237) = 42.3, p < 0.001, η2 = 0.26, 95% CI [0.18, 0.34].” — Comparison of digital literacy baseline scores by socioeconomic status.
- p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” — Differential writing quality score gains across language status subgroups.
- p. 13 ✓ “Native speakers detected 78% (SD = 14%) of seeded errors; non-native proficient speakers detected 62% (SD = 18%); and non-native developing speakers detected only 41% (SD = 16%).” — Error detection rates of AI output by language status subgroup.
- p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4), but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04]).” — Comparison of writing quality gains between students with and without disabilities.
- p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1).” — Comparison of self-efficacy gains between students with and without disabilities.
- p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” — Time on task outcomes for students with disabilities under both conditions.
- p. 14 ✓ “With AI, students with disabilities took 28% longer than students without disabilities (58 vs. 42 min, p < 0.001).” — Comparison of time on task using AI between students with and without disabilities.
- p. 14 ✓ “Low-SES students retained 57% of their AI-assisted gain when writing without AI at post-test (gain of + 2.8 with AI, retained + 1.6 at post-test).” — Learning transfer and retention rate for low socioeconomic status students.
- p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4) but also faced the greatest risks.” — Immediate writing quality gains for students with multiple disadvantaged statuses.
- p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” — Compounded risks for students with multiple disadvantaged statuses in AI interaction.

## c. The estimates mapped to the estimands

### E1 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | text | Overall sample |  |  |  |  |  |  | 240 | + 1.8 | 1.8 | mean_difference | points |  | [1.5, 2.1] |  | < 0.001 |  |  | p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” |  |

*Why est_E1 is the main estimate:* Primary overall treatment effect reported in the text.

### E2 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Low-SES.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | text | Low-SES subgroup |  | 5.2 |  |  | 8.0 |  | 80 | + 2.8 | 2.8 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0)” |  |

*Why est_E2 is the main estimate:* Main effect for low-SES subgroup reported in text.

### E3 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Middle-SES.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | text | Middle-SES subgroup |  | 6.4 |  |  | 8.1 |  | 80 | + 1.7 | 1.7 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1)” |  |

*Why est_E3 is the main estimate:* Main effect for middle-SES subgroup reported in text.

### E4 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for High-SES.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | text | High-SES subgroup |  | 7.6 |  |  | 8.8 |  | 80 | + 1.2 | 1.2 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |  |

*Why est_E4 is the main estimate:* Main effect for high-SES subgroup reported in text.

### E5 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Low-SES vs High-SES.

*No estimate mapped.*

### E6 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Low-SES with above-median digital literacy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | text | Low-SES with above-median digital literacy |  |  |  |  |  |  |  | + 3.2 | 3.2 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points” |  |

*Why est_E6 is the main estimate:* Main effect for low-SES subset reported in text.

### E7 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Low-SES with below-median digital literacy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | text | Low-SES with below-median digital literacy |  |  |  |  |  |  |  | + 2.1 | 2.1 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “whereas those with below-median digital literacy gained only + 2.1 points.” |  |

*Why est_E7 is the main estimate:* Main effect for low-SES subset reported in text.

### E8 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Non-native developing speakers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | text | Non-native developing speakers |  | 5.1 |  |  | 8.5 |  | 80 | + 3.4 | 3.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5)” |  |

*Why est_E8 is the main estimate:* Main effect for non-native developing speakers reported in text.

### E9 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Non-native proficient speakers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | text | Non-native proficient speakers |  | 6.4 |  |  | 8.4 |  | 80 | + 2.0 | 2.0 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4)” |  |

*Why est_E9 is the main estimate:* Main effect for non-native proficient speakers reported in text.

### E10 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Native speakers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Native speakers |  | 7.2 |  |  | 8.6 |  | 80 | + 1.4 | 1.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |  |

*Why est_E10 is the main estimate:* Main effect for native speakers reported in text.

### E11 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Language status.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | text | Condition × language status interaction |  |  |  |  |  |  |  | 0.09 | 0.09 | other |  |  | [0.05, 0.13] |  | < 0.001 | F(2237) = 12.4 |  | p. 13 ✓ “The condition × language status interaction was significant (F(2237) = 12.4, p < 0.001, η² = 0.09, 95% CI [0.05, 0.13]).” |  |

*Why est_E11 is the main estimate:* Interaction effect for language status reported in text.

### E12 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Students with disabilities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | text | Students with disabilities |  | 5.8 |  |  | 8.2 |  | 80 | + 2.4 | 2.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2)” |  |

*Why est_E12 is the main estimate:* Main effect for students with disabilities reported in text.

### E13 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Students without disabilities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | text | Students without disabilities |  | 6.4 |  |  | 8.4 |  | 160 | + 2.0 | 2.0 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “than students without disabilities (+ 2.0 points, from 6.4 to 8.4)” |  |

*Why est_E13 is the main estimate:* Main effect for students without disabilities reported in text.

### E14 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Students with vs without disabilities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | text | Condition × disability status interaction |  |  |  |  |  |  |  | 0.01 | 0.01 | other |  |  | [0.0, 0.04] | 0.08 |  | F(1,238) = 3.2 |  | p. 13 ✓ “but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04]).” |  |

*Why est_E14 is the main estimate:* Interaction effect for disability status reported in text.

### E15 — In Academic writing, ChatGPT access versus Without AI assistance on Writing quality, for Students with multiple disadvantaged statuses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | text | Students with multiple disadvantaged statuses |  | 4.8 |  |  | 8.4 |  |  | + 3.6 | 3.6 | mean_difference | points |  |  |  |  |  |  | p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4)” |  |

*Why est_E15 is the main estimate:* Main effect for students with multiple disadvantaged statuses reported in text.

### E16 — In Academic writing, ChatGPT access versus Without AI assistance on Time on task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | text | Overall sample |  |  |  |  |  |  | 240 | − 3.2 | -3.2 | mean_difference | min |  | [-6.1, -0.3] | 0.04 |  |  |  | p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” |  |

*Why est_E16 is the main estimate:* Primary main effect on time on task reported in text.

### E17 — In Academic writing, ChatGPT access versus Without AI assistance on Time on task, for Students with disabilities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | text | Students with disabilities |  | 52.0 | 12.0 |  | 58.0 | 14.0 | 80 |  |  |  | min |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” |  |

*Why est_E17 is the main estimate:* Effect for students with disabilities on time on task reported in text.

### E18 — In Academic writing, ChatGPT access versus Without AI assistance on Time on task, for Students without disabilities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | text | Students without disabilities |  | 45.0 | 12.0 |  | 42.0 | 11.0 | 160 |  |  |  | min |  |  |  |  |  |  | p. 14 ✓ “In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12).” |  |

*Why est_E18 is the main estimate:* Effect for students without disabilities on time on task reported in text.

### E19 — In Academic writing, ChatGPT access versus Without AI assistance on Time on task, for Students with vs without disabilities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | text | Condition × disability status interaction |  |  |  |  |  |  |  | 0.07 | 0.07 | other |  |  | [0.04, 0.1] |  | < 0.001 | F(1,238) = 18.4 |  | p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 18.4, p < 0.001, η² = 0.07, 95% CI [0.04, 0.10]).” |  |

*Why est_E19 is the main estimate:* Interaction effect for disability status on time on task reported in text.

### E20 — In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | text | Overall sample |  |  |  |  |  |  | 240 | + 1.1 | 1.1 | mean_difference | points |  | [0.9, 1.3] |  | < 0.001 |  |  | p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” |  |

*Why est_E20 is the main estimate:* Primary main effect on self-efficacy reported in text.

### E21 — In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for Students with disabilities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | text | Students with disabilities |  | 3.8 |  |  | 5.9 |  | 80 | + 2.1 | 2.1 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9)” |  |

*Why est_E21 is the main estimate:* Effect for students with disabilities on self-efficacy reported in text.

### E22 — In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for Students without disabilities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | text | Students without disabilities |  | 5.2 |  |  | 6.1 |  | 160 | + 0.9 | 0.9 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “than students without disabilities (+ 0.9, from 5.2 to 6.1).” |  |

*Why est_E22 is the main estimate:* Effect for students without disabilities on self-efficacy reported in text.

### E23 — In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for Students with vs without disabilities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | text | Condition × disability status interaction |  |  |  |  |  |  |  | 0.09 | 0.09 | other |  |  | [0.05, 0.13] |  | < 0.001 | F(1,238) = 24.6 |  | p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 24.6, p < 0.001, η² = 0.09, 95% CI [0.05, 0.13]).” |  |

*Why est_E23 is the main estimate:* Interaction effect for disability status on self-efficacy reported in text.

### E24 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Native speakers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | text | Native speakers |  |  |  |  | 78.0 | 14.0 | 80 |  |  |  | % |  |  |  |  |  |  | p. 13 ✓ “Native speakers detected 78% (SD = 14%) of seeded errors;” |  |

*Why est_E24 is the main estimate:* Descriptive statistic for native speakers on error detection.

### E25 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Non-native proficient speakers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | text | Non-native proficient speakers |  |  |  |  | 62.0 | 18.0 | 80 |  |  |  | % |  |  |  |  |  |  | p. 13 ✓ “non-native proficient speakers detected 62% (SD = 18%);” |  |

*Why est_E25 is the main estimate:* Descriptive statistic for non-native proficient speakers on error detection.

### E26 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Non-native developing speakers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | text | Non-native developing speakers |  |  |  |  | 41.0 | 16.0 | 80 |  |  |  | % |  |  |  |  |  |  | p. 13 ✓ “and non-native developing speakers detected only 41% (SD = 16%).” |  |

*Why est_E26 is the main estimate:* Descriptive statistic for non-native developing speakers on error detection.

### E27 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Language status.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | text | Language status differences |  |  |  |  |  |  |  | 0.13 | 0.13 | other |  |  | [0.08, 0.18] |  | < 0.001 | F(2,237) = 18.2 |  | p. 13 ✓ “Error detection rates differed significantly by language status (F(2,237) = 18.2, p < 0.001, η² = 0.13, 95% CI [0.08, 0.18]).” |  |

*Why est_E27 is the main estimate:* Main effect of language status on error detection rate.

### E28 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Students with multiple disadvantaged statuses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | text | Students with multiple disadvantaged statuses |  |  |  |  | 32.0 |  |  |  |  |  | % |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses),” |  |

*Why est_E28 is the main estimate:* Descriptive statistic for students with multiple disadvantaged statuses.

### E29 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for Students with no disadvantaged statuses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29 | main | text | Students with no disadvantaged statuses |  |  |  |  | 68.0 |  |  |  |  |  | % |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses),” |  |

*Why est_E29 is the main estimate:* Descriptive statistic for students with no disadvantaged statuses.

### E30 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Native speakers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30 | main | text | Native speakers |  |  |  |  | 0.7 | 0.8 | 80 |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “native speakers left 0.7 errors (SD = 0.8),” |  |

*Why est_E30 is the main estimate:* Descriptive statistic for native speakers on uncorrected errors.

### E31 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Non-native proficient speakers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31 | main | text | Non-native proficient speakers |  |  |  |  | 1.1 | 1.0 | 80 |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “non-native proficient speakers left 1.1 errors (SD = 1.0),” |  |

*Why est_E31 is the main estimate:* Descriptive statistic for non-native proficient speakers on uncorrected errors.

### E32 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Non-native developing speakers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32 | main | text | Non-native developing speakers |  |  |  |  | 2.3 | 1.2 | 80 |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “and non-native developing speakers left 2.3 errors (SD = 1.2),” |  |

*Why est_E32 is the main estimate:* Descriptive statistic for non-native developing speakers on uncorrected errors.

### E33 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Language status.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33 | main | text | Language status differences |  |  |  |  |  |  |  | 0.12 | 0.12 | other |  |  | [0.07, 0.17] |  | < 0.001 | F(2,237) = 15.8 |  | p. 13 ✓ “F(2,237) = 15.8, p < 0.001, η² = 0.12, 95% CI [0.07, 0.17].” |  |

*Why est_E33 is the main estimate:* Main effect of language status on uncorrected errors.

### E34 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Students with multiple disadvantaged statuses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34 | main | text | Students with multiple disadvantaged statuses |  |  |  |  | 3.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “their uncorrected errors highest (3.1, compared to 0.6),” |  |

*Why est_E34 is the main estimate:* Descriptive statistic for students with multiple disadvantaged statuses.

### E35 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncorrected errors, for Students with no disadvantaged statuses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35 | main | text | Students with no disadvantaged statuses |  |  |  |  | 0.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “their uncorrected errors highest (3.1, compared to 0.6),” |  |

*Why est_E35 is the main estimate:* Descriptive statistic for students with no disadvantaged statuses.

### E36 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Accessibility barriers, for Disability status.

*No estimate mapped.*

### E37 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Error detection rate, for SES x Language status x Disability status.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37 | main | text | Three-way interaction |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.005 |  | F(4224) = 3.8 |  | p. 15 ✓ “A three-way ANOVA examining interactions among all three equity dimensions revealed a significant three-way interaction for error detection (F(4224) = 3.8, p = 0.005)” |  |

*Why est_E37 is the main estimate:* Three-way interaction reported in text.

### E38 — In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for Dyslexia.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38 | main | text | Students with dyslexia |  |  |  |  |  |  | 38 | + 2.4 | 2.4 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “This effect was particularly pronounced for students with dyslexia (+ 2.4)” |  |

*Why est_E38 is the main estimate:* Effect for students with dyslexia on self-efficacy reported in text.

### E39 — In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for ADHD.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39 | main | text | Students with ADHD |  |  |  |  |  |  | 24 | + 2.2 | 2.2 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “and ADHD (+ 2.2)” |  |

*Why est_E39 is the main estimate:* Effect for students with ADHD on self-efficacy reported in text.

### E40 — In Academic writing, ChatGPT access versus Without AI assistance on Self-efficacy, for Autism spectrum disorder.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40 | main | text | Students with autism spectrum disorder |  |  |  |  |  |  | 12 | + 1.4 | 1.4 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “and somewhat smaller for students with autism spectrum disorder (+ 1.4).” |  |

*Why est_E40 is the main estimate:* Effect for students with autism spectrum disorder on self-efficacy reported in text.

### E41 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncritical acceptance of AI suggestions, for Non-native developing speakers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41 | main | text | Non-native developing speakers |  |  |  |  | 67.0 |  | 80 |  |  |  | % |  |  |  |  |  |  | p. 17 ✗ “They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)” |  |

*Why est_E41 is the main estimate:* Descriptive statistic for non-native developing speakers on uncritical acceptance.

### E42 — In Academic writing, ChatGPT access versus Single arm (descriptive) on Uncritical acceptance of AI suggestions, for Native speakers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42 | main | text | Native speakers |  |  |  |  | 31.0 |  | 80 |  |  |  | % |  |  |  |  |  |  | p. 17 ✗ “They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)” |  |

*Why est_E42 is the main estimate:* Descriptive statistic for native speakers on uncritical acceptance.

### Estimands without a number

- E5: The text describes a gap reduction but does not explicitly estimate the interaction or difference-in-differences effect as a standalone number.
- E36: The text states 'Two-thirds reported at least one accessibility barrier' but does not provide a scale score for the specific outcome.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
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
| focus_topic | "inequality" (p. 4 ✓) |
| focus_topic_secondary | ["productivity"] (p. 11 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study uses a counterbalanced within-subjects design where participants completed writing tasks with and without AI. It also has a delayed post-test without AI to measure learning transfer." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Academic writing" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI assistance" |
| is_baseline | true |
| control_type | "other" (p. 7 ✓) |
| sample_population | "university students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 240 (p. 5 ✓) |
| arm_description | "Standard word-processing software with basic spell-check tools" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Single arm (descriptive)" |
| is_baseline | true |
| control_type | "none" (p. 7 ✓) |
| sample_population | "university students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "No comparison condition (descriptive baseline for AI-only measures)" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT access" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "university students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 240 (p. 5 ✓) |
| arm_description | "Unrestricted access to ChatGPT-4 through a custom interface" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 80 result row(s) (40 reference-arm rows, 80 marked main). Quotes found: 167/171.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Writing quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | full sample |  | main | ✓ |  |  |  | + 1.8 |  | < 0.001 | text |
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
| T1 | C |  | Writing quality | Non-native developing speakers |  | reference | ✓ |  | 5.1 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Non-native developing speakers |  | main | ✓ |  | 8.5 |  | + 3.4 |  |  | text |
| T1 | C |  | Writing quality | Non-native proficient speakers |  | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Non-native proficient speakers |  | main | ✓ |  | 8.4 |  | + 2.0 |  |  | text |
| T1 | C |  | Writing quality | Native speakers |  | reference | ✓ |  | 7.2 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Native speakers |  | main | ✓ |  | 8.6 |  | + 1.4 |  |  | text |
| T1 | C |  | Writing quality | Language status |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Language status |  | main | ✓ |  |  |  | 0.09 |  | < 0.001 | text |
| T1 | C |  | Writing quality | Students with disabilities |  | reference | ✓ |  | 5.8 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Students with disabilities |  | main | ✓ |  | 8.2 |  | + 2.4 |  |  | text |
| T1 | C |  | Writing quality | Students without disabilities |  | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Students without disabilities |  | main | ✓ |  | 8.4 |  | + 2.0 |  |  | text |
| T1 | C |  | Writing quality | Students with vs without disabilities |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Students with vs without disabilities |  | main | ✓ |  |  |  | 0.01 |  | 0.08 | text |
| T1 | C |  | Writing quality | Students with multiple disadvantaged statuses |  | reference | ✓ |  | 4.8 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Students with multiple disadvantaged statuses |  | main | ✓ |  | 8.4 |  | + 3.6 |  |  | text |
| T1 | C |  | Time on task | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time on task | full sample |  | main | ✓ |  |  |  | − 3.2 |  | 0.04 | text |
| T1 | C |  | Time on task | Students with disabilities |  | reference | ✓ |  | 52.0 | 12.0 |  |  |  | text |
| T1 | T1 | C | Time on task | Students with disabilities |  | main | ✓ |  | 58.0 | 14.0 |  |  |  | text |
| T1 | C |  | Time on task | Students without disabilities |  | reference | ✓ |  | 45.0 | 12.0 |  |  |  | text |
| T1 | T1 | C | Time on task | Students without disabilities |  | main | ✓ |  | 42.0 | 11.0 |  |  |  | text |
| T1 | C |  | Time on task | Students with vs without disabilities |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time on task | Students with vs without disabilities |  | main | ✓ |  |  |  | 0.07 |  | < 0.001 | text |
| T1 | C |  | Self-efficacy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | full sample |  | main | ✓ |  |  |  | + 1.1 |  | < 0.001 | text |
| T1 | C |  | Self-efficacy | Students with disabilities |  | reference | ✓ |  | 3.8 |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | Students with disabilities |  | main | ✓ |  | 5.9 |  | + 2.1 |  |  | text |
| T1 | C |  | Self-efficacy | Students without disabilities |  | reference | ✓ |  | 5.2 |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | Students without disabilities |  | main | ✓ |  | 6.1 |  | + 0.9 |  |  | text |
| T1 | C |  | Self-efficacy | Students with vs without disabilities |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | Students with vs without disabilities |  | main | ✓ |  |  |  | 0.09 |  | < 0.001 | text |
| T1 | C2 |  | Error detection rate | Native speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | Native speakers |  | main | ✓ |  | 78.0 | 14.0 |  |  |  | text |
| T1 | C2 |  | Error detection rate | Non-native proficient speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | Non-native proficient speakers |  | main | ✓ |  | 62.0 | 18.0 |  |  |  | text |
| T1 | C2 |  | Error detection rate | Non-native developing speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | Non-native developing speakers |  | main | ✓ |  | 41.0 | 16.0 |  |  |  | text |
| T1 | C2 |  | Error detection rate | Language status |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | Language status |  | main | ✓ |  |  |  | 0.13 |  | < 0.001 | text |
| T1 | C2 |  | Error detection rate | Students with multiple disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | Students with multiple disadvantaged statuses |  | main | ✓ |  | 32.0 |  |  |  |  | text |
| T1 | C2 |  | Error detection rate | Students with no disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | Students with no disadvantaged statuses |  | main | ✓ |  | 68.0 |  |  |  |  | text |
| T1 | C2 |  | Uncorrected errors | Native speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors | Native speakers |  | main | ✓ |  | 0.7 | 0.8 |  |  |  | text |
| T1 | C2 |  | Uncorrected errors | Non-native proficient speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors | Non-native proficient speakers |  | main | ✓ |  | 1.1 | 1.0 |  |  |  | text |
| T1 | C2 |  | Uncorrected errors | Non-native developing speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors | Non-native developing speakers |  | main | ✓ |  | 2.3 | 1.2 |  |  |  | text |
| T1 | C2 |  | Uncorrected errors | Language status |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors | Language status |  | main | ✓ |  |  |  | 0.12 |  | < 0.001 | text |
| T1 | C2 |  | Uncorrected errors | Students with multiple disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors | Students with multiple disadvantaged statuses |  | main | ✓ |  | 3.1 |  |  |  |  | text |
| T1 | C2 |  | Uncorrected errors | Students with no disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors | Students with no disadvantaged statuses |  | main | ✓ |  | 0.6 |  |  |  |  | text |
| T1 | C2 |  | Error detection rate | SES x Language status x Disability status |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | SES x Language status x Disability status |  | main | ✓ |  |  |  |  |  | 0.005 | text |
| T1 | C |  | Self-efficacy | Dyslexia |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | Dyslexia |  | main | ✓ |  |  |  | + 2.4 |  |  | text |
| T1 | C |  | Self-efficacy | ADHD |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | ADHD |  | main | ✓ |  |  |  | + 2.2 |  |  | text |
| T1 | C |  | Self-efficacy | Autism spectrum disorder |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | Autism spectrum disorder |  | main | ✓ |  |  |  | + 1.4 |  |  | text |
| T1 | C2 |  | Uncritical acceptance of AI suggestions | Non-native developing speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncritical acceptance of AI suggestions | Non-native developing speakers |  | main | ✓ |  | 67.0 |  |  |  |  | text |
| T1 | C2 |  | Uncritical acceptance of AI suggestions | Native speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncritical acceptance of AI suggestions | Native speakers |  | main | ✓ |  | 31.0 |  |  |  |  | text |

### Checks: 4 failing, 33 warnings

- **fail** `tasks[0].results[77].stats` quote_not_found: quote not found in the PDF text (p. 17): "They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)"
- **fail** `tasks[0].results[77].effect` quote_not_found: quote not found in the PDF text (p. 17): "They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)"
- **fail** `tasks[0].results[79].stats` quote_not_found: quote not found in the PDF text (p. 17): "They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)"
- **fail** `tasks[0].results[79].effect` quote_not_found: quote not found in the PDF text (p. 17): "They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)"
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 240 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 240 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 240 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 160 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 38 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:n_obs` number_on_page_not_in_quote: n_obs = 24 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:n_obs` number_on_page_not_in_quote: n_obs = 12 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].effect:n_obs` n_not_in_quote: n_obs = 80 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[79].effect:n_obs` n_not_in_quote: n_obs = 80 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
