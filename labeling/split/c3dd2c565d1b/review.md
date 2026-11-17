# Split extraction, a trial — Generative artificial intelligence produces differential academic outcomes across socioeconomic, linguistic, and disability contexts (c3dd2c565d1b)

Four passes run 2026-11-18 00:46 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 107,529 input and 76,218 output tokens, about $1.13. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Academic writing task | Participants completed academic writing tasks on education policy topics under two conditions (with and without AI) in counterbalanced order. A delayed post-test without AI was conducted one week later to measure learning transfer and retention, which is not listed as a separate outcome here. | 240 university students from eight countries | p. 5 ✓ “Participants completed academic writing tasks under two experimental conditions: with ChatGPT access and without AI assistance.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Without AI | wrote essays using standard word-processing software with basic spell-check tools but without access to generative AI systems | 240 university students | 240 | p. 5 ✓ “A total of 240 students participated in the study” | p. 7 ✓ “In the no-AI condition, participants wrote essays using standard word-processing software with basic spell-check tools but without access to generative AI systems.” |
| C2 | T1 | yes | none | No comparison (AI-only descriptive) | N/A | 240 university students |  |  | p. 5 ✓ “interaction logs captured how participants used AI during the AI-enabled condition.” |
| T1 | T1 |  |  | With ChatGPT access | unrestricted access to ChatGPT-4 (GPT-4 model, version as of October 2024) through a custom interface | 240 university students | 240 | p. 5 ✓ “A total of 240 students participated in the study” | p. 7 ✓ “In the AI condition, participants had unrestricted access to ChatGPT-4 (GPT-4 model, version as of October 2024) through a custom interface” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_WritingQuality | Writing quality | points | up | performance | rating | productivity_quality | output | evaluated by two independent expert raters on a validated rubric (10-point scale) | p. 8 ✓ “Writing quality was evaluated by two independent expert raters who were blind to participant characteristics and experimental conditions.” |
| O_Time | Time on task | minutes | down | performance | duration | productivity_time | worker | measured the total time taken from task presentation to final submission, recorded automatically by the experimental software | p. 9 ✓ “Time on task measured the total time taken from task presentation to final submission, recorded automatically by the experimental software.” |
| O_SelfEfficacy | Self-efficacy | points | up | subjective |  | secondary_outcome | worker | measured using three 7-point Likert scale items assessing participants' confidence | p. 9 ✓ “Self-efficacy was measured using three 7-point Likert scale items assessing participants’ confidence in their writing, organization of ideas, and grammatical accuracy.” |
| O_ErrorDetection | Error detection rate | percentage | up | performance | pass_rate | productivity_quality | output | percentage of seeded errors corrected by participants in their final submission | p. 9 ✓ “Error detection rate was calculated as the percentage of seeded errors corrected by participants in their final submission.” |
| O_UncorrectedErrors | Uncorrected errors in final submissions | errors | down | performance | error_count | productivity_quality | output | number of uncorrected errors in final submissions | p. 13 ✓ “The number of uncorrected errors in final submissions followed a similar pattern: native speakers left 0.7 errors” |
| O_Accessibility | Accessibility barriers | points | down | subjective |  | other | worker | assessed using a 5-item scale developed for this study measuring perceived barriers in using the AI interface | p. 9 ✓ “Accessibility barriers were assessed using a 5-item scale developed for this study measuring perceived barriers in using the AI interface.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_WritingQuality | full sample |  | ai_vs_no_ai |  |  | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for full sample | p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” |
| E2 | T1 | T1 vs C | O_WritingQuality | low-SES students |  | ai_vs_no_ai |  | Fig. 1 | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for low-SES students | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students” |
| E3 | T1 | T1 vs C | O_WritingQuality | middle-SES students |  | ai_vs_no_ai |  | Fig. 1 | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for middle-SES students | p. 12 ✓ “followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least” |
| E4 | T1 | T1 vs C | O_WritingQuality | high-SES students |  | ai_vs_no_ai |  | Fig. 1 | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for high-SES students | p. 12 ✓ “while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |
| E5 | T1 | T1 vs C | O_WritingQuality | SES |  | interaction |  |  | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for SES | p. 12 ✓ “When digital literacy was entered as a covariate, the condition × SES interaction was substantially reduced but remained significant” |
| E6 | T1 | T1 vs C | O_WritingQuality | non-native developing speakers |  | ai_vs_no_ai |  | Fig. 2 | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for non-native developing speakers | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5)” |
| E7 | T1 | T1 vs C | O_WritingQuality | non-native proficient speakers |  | ai_vs_no_ai |  | Fig. 2 | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for non-native proficient speakers | p. 13 ✓ “followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4)” |
| E8 | T1 | T1 vs C | O_WritingQuality | native speakers |  | ai_vs_no_ai |  | Fig. 2 | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for native speakers | p. 13 ✓ “while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |
| E9 | T1 | T1 vs C | O_WritingQuality | language status |  | interaction |  |  | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for language status | p. 13 ✓ “The condition × language status interaction was significant (F(2237) = 12.4, p < 0.001, η² = 0.09, 95% CI [0.05, 0.13]).” |
| E10 | T1 | T1 vs C | O_WritingQuality | students with disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for students with disabilities | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities” |
| E11 | T1 | T1 vs C | O_WritingQuality | students without disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for students without disabilities | p. 13 ✓ “than students without disabilities (+ 2.0 points, from 6.4 to 8.4), but this difference was not statistically significant” |
| E12 | T1 | T1 vs C | O_WritingQuality | disability status |  | interaction |  |  | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for disability status | p. 13 ✓ “but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04]).” |
| E13 | T1 | T1 vs C | O_WritingQuality | low-SES students with above-median digital literacy |  | ai_vs_no_ai |  |  | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for low-SES students with above-median digital literacy | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average” |
| E14 | T1 | T1 vs C | O_WritingQuality | low-SES students with below-median digital literacy |  | ai_vs_no_ai |  |  | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for low-SES students with below-median digital literacy | p. 12 ✓ “whereas those with below-median digital literacy gained only + 2.1 points.” |
| E15 | T1 | T1 vs C | O_WritingQuality | students with multiple disadvantaged statuses |  | ai_vs_no_ai |  | Fig. 5 | In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for students with multiple disadvantaged statuses | p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains” |
| E16 | T1 | T1 vs C | O_Time | full sample |  | ai_vs_no_ai |  |  | In Academic writing task, With ChatGPT access versus Without AI on Time on task, for full sample | p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” |
| E17 | T1 | T1 vs C | O_Time | students with disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing task, With ChatGPT access versus Without AI on Time on task, for students with disabilities | p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI” |
| E18 | T1 | T1 vs C | O_Time | students without disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing task, With ChatGPT access versus Without AI on Time on task, for students without disabilities | p. 14 ✓ “In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without” |
| E19 | T1 | T1 vs C | O_Time | disability status |  | interaction |  |  | In Academic writing task, With ChatGPT access versus Without AI on Time on task, for disability status | p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 18.4, p < 0.001, η² = 0.07, 95% CI [0.04, 0.10]).” |
| E20 | T1 | T1 vs C | O_SelfEfficacy | full sample |  | ai_vs_no_ai |  |  | In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for full sample | p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” |
| E21 | T1 | T1 vs C | O_SelfEfficacy | students with disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for students with disabilities | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities” |
| E22 | T1 | T1 vs C | O_SelfEfficacy | students without disabilities |  | ai_vs_no_ai |  | Fig. 3 | In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for students without disabilities | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1).” |
| E23 | T1 | T1 vs C | O_SelfEfficacy | disability status |  | interaction |  |  | In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for disability status | p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 24.6, p < 0.001, η² = 0.09, 95% CI [0.05, 0.13]).” |
| E24 | T1 | T1 vs C | O_SelfEfficacy | students with dyslexia |  | ai_vs_no_ai |  |  | In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for students with dyslexia | p. 14 ✓ “This effect was particularly pronounced for students with dyslexia (+ 2.4) and ADHD (+ 2.2)” |
| E25 | T1 | T1 vs C | O_SelfEfficacy | students with ADHD |  | ai_vs_no_ai |  |  | In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for students with ADHD | p. 14 ✓ “This effect was particularly pronounced for students with dyslexia (+ 2.4) and ADHD (+ 2.2)” |
| E26 | T1 | T1 vs C | O_SelfEfficacy | students with autism spectrum disorder |  | ai_vs_no_ai |  |  | In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for students with autism spectrum disorder | p. 14 ✓ “and somewhat smaller for students with autism spectrum disorder (+ 1.4).” |
| E27 | T1 | T1 vs C2 | O_ErrorDetection | native speakers |  | other |  | Fig. 2 | In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for native speakers | p. 13 ✓ “Native speakers detected 78% (SD = 14%) of seeded errors; non-native proficient speakers detected 62%” |
| E28 | T1 | T1 vs C2 | O_ErrorDetection | non-native proficient speakers |  | other |  | Fig. 2 | In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for non-native proficient speakers | p. 13 ✓ “non-native proficient speakers detected 62% (SD = 18%); and non-native developing speakers detected only 41%” |
| E29 | T1 | T1 vs C2 | O_ErrorDetection | non-native developing speakers |  | other |  | Fig. 2 | In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for non-native developing speakers | p. 13 ✓ “non-native proficient speakers detected 62% (SD = 18%); and non-native developing speakers detected only 41% (SD = 16%).” |
| E30 | T1 | T1 vs C2 | O_ErrorDetection | language status |  | other |  |  | In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for language status | p. 13 ✓ “Error detection rates differed significantly by language status (F(2,237) = 18.2, p < 0.001, η² = 0.13, 95% CI [0.08, 0.18]).” |
| E31 | T1 | T1 vs C2 | O_ErrorDetection | students with multiple disadvantaged statuses |  | other |  | Fig. 5 | In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for students with multiple disadvantaged statuses | p. 15 ✓ “their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses)” |
| E32 | T1 | T1 vs C2 | O_ErrorDetection | students with no disadvantaged statuses |  | other |  | Fig. 5 | In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for students with no disadvantaged statuses | p. 15 ✓ “their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses)” |
| E33 | T1 | T1 vs C2 | O_ErrorDetection | equity dimensions |  | other |  |  | In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for equity dimensions | p. 15 ✓ “A three-way ANOVA examining interactions among all three equity dimensions revealed a significant three-way interaction for error detection” |
| E34 | T1 | T1 vs C2 | O_UncorrectedErrors | native speakers |  | other |  | Fig. 2 | In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for native speakers | p. 13 ✓ “native speakers left 0.7 errors (SD = 0.8), non-native proficient speakers left 1.1 errors” |
| E35 | T1 | T1 vs C2 | O_UncorrectedErrors | non-native proficient speakers |  | other |  | Fig. 2 | In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for non-native proficient speakers | p. 13 ✓ “non-native proficient speakers left 1.1 errors (SD = 1.0), and non-native developing speakers left 2.3 errors” |
| E36 | T1 | T1 vs C2 | O_UncorrectedErrors | non-native developing speakers |  | other |  | Fig. 2 | In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for non-native developing speakers | p. 13 ✓ “and non-native developing speakers left 2.3 errors (SD = 1.2), F(2,237) = 15.8, p < 0.001” |
| E37 | T1 | T1 vs C2 | O_UncorrectedErrors | language status |  | other |  |  | In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for language status | p. 13 ✓ “The number of uncorrected errors in final submissions followed a similar pattern: native speakers left 0.7 errors” |
| E38 | T1 | T1 vs C2 | O_UncorrectedErrors | students with multiple disadvantaged statuses |  | other |  | Fig. 5 | In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for students with multiple disadvantaged statuses | p. 15 ✓ “their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” |
| E39 | T1 | T1 vs C2 | O_UncorrectedErrors | students with no disadvantaged statuses |  | other |  | Fig. 5 | In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for students with no disadvantaged statuses | p. 15 ✓ “their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” |
| E40 | T1 | T1 vs C2 | O_Accessibility | disability status |  | other |  |  | In Academic writing task, With ChatGPT access versus No comparison on Accessibility barriers, for disability status | p. 10 ✓ “Path a (Disability status → Accessibility barriers): β = 1.35, p < 0.001” |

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

### Fig. 1 (p. 11) — Differential effects by socioeconomic status. Source: Author’s analysis of experimental data from 240 participants across eight countries

Figure visualizing outcomes by socioeconomic status, no printed numbers available in text layer.

### Fig. 2 (p. 12) — Differential effects by language status. Source: Author’s analysis of experimental writing quality and error detection data

Figure visualizing outcomes by language status, no printed numbers available in text layer.

### Fig. 3 (p. 13) — Differential effects by disability status. Source: Author’s analysis of experimental data on disability status and AI outcomes

Figure visualizing outcomes by disability status, no printed numbers available in text layer.

### Fig. 4 (p. 14) — Learning transfer (post-test without AI). Source: Author’s analysis of post-test learning transfer data from 240 participants

Figure visualizing post-test learning transfer across groups, no printed numbers available in text layer.

### Fig. 5 (p. 15) — Intersectional effects across socioeconomic, linguistic and disability dimensions. Source: Author’s analysis of intersectional effects across multiple disadvantaged student subgroups

Figure visualizing intersectional effects, no printed numbers available in text layer.

### Numbers stated in the text

- p. 5 ✓ “A total of 240 students participated in the study (120 female and 120 male) from universities across eight countries: South Africa, Mexico, Norway, India, Qatar, the United States, the United Kingdom, and Australia.” — Sample size and demographics.
- p. 5 ✓ “Low-SES students (n = 80) were typically first-generation university students with below-median household income for their country and limited educational resources, such as fewer books at home, limited access to tutoring, and shared technological devices.” — Low-SES subsample size and characteristics.
- p. 5 ✓ “Middle-SES students (n = 80) generally had parents with some college education, median household income, and moderate educational resources, including personal digital devices and occasional tutoring.” — Middle-SES subsample size and characteristics.
- p. 5 ✓ “High-SES students (n = 80) had college-educated parents, above-median household income, and extensive educational resources such as private tutoring, large home libraries, and multiple personal devices.” — High-SES subsample size and characteristics.
- p. 7 ✓ “Native English speakers (n = 80) had English as their first language and were educated in English-medium institutions from primary school.” — Native English speakers subsample size.
- p. 7 ✓ “Non-native proficient speakers (n = 80) used English as an additional language but demonstrated advanced proficiency (TOEFL iBT ≥ 90 or IELTS ≥ 7.0).” — Non-native proficient speakers subsample size.
- p. 7 ✓ “Non-native developing speakers (n = 80) had moderate English proficiency (TOEFL iBT 60–80 or IELTS 5.5–6.5) and typically received language support services at their institutions.” — Non-native developing speakers subsample size.
- p. 7 ✓ “Regarding disability status, 80 participants had diagnosed learning or communication disabilities, while 160 participants reported no diagnosed disabilities.” — Disability status sample split.
- p. 7 ✓ “Diagnosed conditions included dyslexia (n = 38), attention deficit hyperactivity disorder (n = 24), autism spectrum disorder (n = 12), and language processing disorders (n = 6).” — Specific disability diagnoses counts.
- p. 7 ✓ “Response rates varied by site, ranging from 32 to 58%, with an overall response rate of 41%.” — Study response rates.
- p. 7 ✓ “Attrition across the two sessions was 4.2% (n = 10), with no significant differences in attrition by subgroup.” — Participant attrition rate.
- p. 7 ✓ “The mean participant age was 21.8 years (SD = 2.4), with ages ranging from 18 to 29.” — Participant age descriptive statistics.
- p. 7 ✓ “A separate sample of 40 students (not included in the main study) completed the writing tasks without AI to establish baseline topic equivalence.” — Pilot sample size.
- p. 8 ✓ “Semi-structured interviews were conducted with a stratified subsample of 48 participants to explore their experiences, strategies, and perceptions of AI use in academic writing.” — Interview subsample size.
- p. 8 ✓ “Coding was conducted by two independent coders, with inter-coder reliability of 84%, and disagreements resolved through discussion.” — Inter-coder reliability.
- p. 9 ✓ “Inter-rater reliability for the full dataset was high (ICC = 0.91, 95% CI [0.88, 0.93]).” — Inter-rater reliability.
- p. 11 ✓ “A priori power analysis indicated that a sample of 240 would provide 80% power to detect small-to-medium interaction effects (f = 0.20) with α = 0.05, assuming correlations among repeated measures of 0.5.” — Power analysis criteria.
- p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” — Overall effect of ChatGPT access on writing quality.
- p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” — Overall effect on time on task.
- p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” — Overall effect on self-efficacy.
- p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” — Writing quality gains by SES group.
- p. 12 ✓ “With AI, low-SES students (8.0) still remained below high-SES students (8.8), representing a gap of 0.8 points compared to the without-AI gap of 2.4 points.” — Gap reduction between low and high SES students.
- p. 12 ✓ “Low-SES participants had significantly lower digital literacy scores (mean = 4.8, SD = 1.2) than middle-SES (mean = 6.1, SD = 1.1) and high-SES participants (mean = 7.2, SD = 1.0), F(2,237) = 42.3, p < 0.001, η2 = 0.26, 95% CI [0.18, 0.34].” — Digital literacy scores by SES.
- p. 12 ✓ “The indirect effect (through digital literacy) was 0.9 points (95% CI [0.4, 1.5]), accounting for 56% of the differential gain between low- and high-SES students.” — Indirect effect of digital literacy mediation.
- p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average, whereas those with below-median digital literacy gained only + 2.1 points.” — Gains for low-SES students split by digital literacy.
- p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” — Writing quality gains by language status.
- p. 13 ✓ “With AI access, non-native developing speakers nearly closed the gap with native speakers (8.5 vs. 8.6, p = 0.48), compared to a without-AI gap of 2.1 points.” — Gap reduction for non-native developing speakers.
- p. 13 ✓ “Native speakers detected 78% (SD = 14%) of seeded errors; non-native proficient speakers detected 62% (SD = 18%); and non-native developing speakers detected only 41% (SD = 16%).” — Error detection rates by language status.
- p. 13 ✓ “The number of uncorrected errors in final submissions followed a similar pattern: native speakers left 0.7 errors (SD = 0.8), non-native proficient speakers left 1.1 errors (SD = 1.0), and non-native developing speakers left 2.3 errors (SD = 1.2), F(2,237) = 15.8, p < 0.001, η² = 0.12, 95% CI [0.07, 0.17].” — Uncorrected errors by language status.
- p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4), but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04]).” — Writing quality gains by disability status.
- p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1).” — Self-efficacy gains by disability status.
- p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” — Task completion time for students with disabilities.
- p. 14 ✓ “In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12).” — Task completion time for students without disabilities.
- p. 14 ✓ “With AI, students with disabilities took 28% longer than students without disabilities (58 vs. 42 min, p < 0.001).” — Comparison of task completion times with AI.
- p. 14 ✓ “Low-SES students retained 57% of their AI-assisted gain when writing without AI at post-test (gain of + 2.8 with AI, retained + 1.6 at post-test).” — Learning transfer retention for low-SES students.
- p. 14 ✓ “High-SES students retained only 42% of their gain (+ 1.2 gain, retained + 0.5).” — Learning transfer retention for high-SES students.
- p. 14 ✓ “Non-native developing speakers retained only 38% of their AI-assisted gain (+ 3.4 gain, retained + 1.3).” — Learning transfer retention for non-native developing speakers.
- p. 15 ✓ “Students with disabilities retained 54% of their gain (+ 2.4 gain, retained + 1.3), compared to 60% retention for students without disabilities (+ 2.0 gain, retained + 1.2).” — Learning transfer retention by disability status.
- p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4) but also faced the greatest risks.” — Immediate quality gains for multiply disadvantaged students.
- p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61%).” — Risks faced by multiply disadvantaged students.
- p. 17 ✗ “They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers) and asked few follow-up questions.” — Uncritical acceptance of AI suggestions by non-native developing speakers.

## c. The estimates mapped to the estimands

### E1 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | text | Difference in means |  |  |  |  |  |  |  | + 1.8 | 1.8 | mean_difference | points |  | [1.5, 2.1] |  | < 0.001 | Cohen’s d = 1.2 |  | p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001” |  |

*Why est_E1_1 is the main estimate:* Primary estimate reported in the text.

### E2 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for low-SES students

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | text | Difference in means |  | 5.2 |  |  | 8.0 |  |  | + 2.8 | 2.8 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8” |  |

*Why est_E2_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E3 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for middle-SES students

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | text | Difference in means |  | 6.4 |  |  | 8.1 |  |  | + 1.7 | 1.7 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8” |  |

*Why est_E3_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E4 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for high-SES students

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | text | Difference in means |  | 7.6 |  |  | 8.8 |  |  | + 1.2 | 1.2 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8” |  |

*Why est_E4_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E5 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for SES

*No estimate mapped.*

### E6 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for non-native developing speakers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | text | Difference in means |  | 5.1 |  |  | 8.5 |  |  | + 3.4 | 3.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6” |  |

*Why est_E6_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E7 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for non-native proficient speakers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | text | Difference in means |  | 6.4 |  |  | 8.4 |  |  | + 2.0 | 2.0 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6” |  |

*Why est_E7_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E8 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for native speakers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | text | Difference in means |  | 7.2 |  |  | 8.6 |  |  | + 1.4 | 1.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6” |  |

*Why est_E8_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E9 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for language status

*No estimate mapped.*

### E10 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for students with disabilities

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | text | Difference in means |  | 5.8 |  |  | 8.2 |  |  | + 2.4 | 2.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4), but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04” |  |

*Why est_E10_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E11 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for students without disabilities

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | text | Difference in means |  | 6.4 |  |  | 8.4 |  |  | + 2.0 | 2.0 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4), but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04” |  |

*Why est_E11_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E12 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for disability status

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | text | Difference in differences |  |  |  |  |  |  |  | 0.01 | 0.01 | other |  |  | [0.0, 0.04] | 0.08 |  | F(1,238) = 3.2 |  | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4), but this difference was not statistically significant (F(1,238) = 3.2, p = 0.08, η² = 0.01, 95% CI [0.00, 0.04” |  |

*Why est_E12_1 is the main estimate:* Primary interaction test reported in the text.

### E13 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for low-SES students with above-median digital literacy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | text | Difference in means |  |  |  |  |  |  |  | + 3.2 | 3.2 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average, whereas those with below-median digital literacy gained only + 2.1 points” |  |

*Why est_E13_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E14 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for low-SES students with below-median digital literacy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | text | Difference in means |  |  |  |  |  |  |  | + 2.1 | 2.1 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average, whereas those with below-median digital literacy gained only + 2.1 points” |  |

*Why est_E14_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E15 — In Academic writing task, With ChatGPT access versus Without AI on Writing quality, for students with multiple disadvantaged statuses

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | text | Difference in means |  | 4.8 |  |  | 8.4 |  |  | + 3.6 | 3.6 | mean_difference | points |  |  |  |  |  |  | p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4) but also faced the greatest risks” |  |

*Why est_E15_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E16 — In Academic writing task, With ChatGPT access versus Without AI on Time on task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_1 | main | text | Difference in means |  |  |  |  |  |  |  | − 3.2 | -3.2 | mean_difference | min |  | [-6.1, -0.3] | 0.04 |  |  |  | p. 11 ✓ “p < 0.001). Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04” |  |

*Why est_E16_1 is the main estimate:* Primary overall effect estimate reported in the text.

### E17 — In Academic writing task, With ChatGPT access versus Without AI on Time on task, for students with disabilities

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | text | Difference in means |  | 52.0 | 12.0 |  | 58.0 | 14.0 |  |  |  | mean_difference | min |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12” |  |

*Why est_E17_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E18 — In Academic writing task, With ChatGPT access versus Without AI on Time on task, for students without disabilities

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | text | Difference in means |  | 45.0 | 12.0 |  | 42.0 | 11.0 |  |  |  | mean_difference | min |  |  |  |  |  |  | p. 14 ✓ “12). In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12” |  |

*Why est_E18_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E19 — In Academic writing task, With ChatGPT access versus Without AI on Time on task, for disability status

*No estimate mapped.*

### E20 — In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | text | Difference in means |  |  |  |  |  |  |  | + 1.1 | 1.1 | mean_difference | points |  | [0.9, 1.3] |  | < 0.001 |  |  | p. 11 ✓ “p = 0.04). Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001” |  |

*Why est_E20_1 is the main estimate:* Primary overall effect estimate reported in the text.

### E21 — In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for students with disabilities

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | text | Difference in means |  | 3.8 |  |  | 5.9 |  |  | + 2.1 | 2.1 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1” |  |

*Why est_E21_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E22 — In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for students without disabilities

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | text | Difference in means |  | 5.2 |  |  | 6.1 |  |  | + 0.9 | 0.9 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1” |  |

*Why est_E22_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E23 — In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for disability status

*No estimate mapped.*

### E24 — In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for students with dyslexia

*No estimate mapped.*

### E25 — In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for students with ADHD

*No estimate mapped.*

### E26 — In Academic writing task, With ChatGPT access versus Without AI on Self-efficacy, for students with autism spectrum disorder

*No estimate mapped.*

### E27 — In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for native speakers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_1 | main | text | Mean in AI condition |  |  |  |  | 78.0 | 14.0 |  |  |  | other | percent |  |  |  |  |  |  | p. 13 ✓ “18]). Native speakers detected 78% (SD = 14%) of seeded errors; non-native proficient speakers detected 62% (SD = 18%); and non-native developing speakers detected only 41% (SD = 16” |  |

*Why est_E27_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E28 — In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for non-native proficient speakers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_1 | main | text | Mean in AI condition |  |  |  |  | 62.0 | 18.0 |  |  |  | other | percent |  |  |  |  |  |  | p. 13 ✓ “18]). Native speakers detected 78% (SD = 14%) of seeded errors; non-native proficient speakers detected 62% (SD = 18%); and non-native developing speakers detected only 41% (SD = 16” |  |

*Why est_E28_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E29 — In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for non-native developing speakers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_1 | main | text | Mean in AI condition |  |  |  |  | 41.0 | 16.0 |  |  |  | other | percent |  |  |  |  |  |  | p. 13 ✓ “18]). Native speakers detected 78% (SD = 14%) of seeded errors; non-native proficient speakers detected 62% (SD = 18%); and non-native developing speakers detected only 41% (SD = 16” |  |

*Why est_E29_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E30 — In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for language status

*No estimate mapped.*

### E31 — In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for students with multiple disadvantaged statuses

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_1 | main | text | Mean in AI condition |  |  |  |  | 32.0 |  |  |  |  | other | percent |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61” |  |

*Why est_E31_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E32 — In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for students with no disadvantaged statuses

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32_1 | main | text | Mean in AI condition |  |  |  |  | 68.0 |  |  |  |  | other | percent |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61” |  |

*Why est_E32_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E33 — In Academic writing task, With ChatGPT access versus No comparison on Error detection rate, for equity dimensions

*No estimate mapped.*

### E34 — In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for native speakers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_1 | main | text | Mean in AI condition |  |  |  |  | 0.7 | 0.8 |  |  |  | other | errors |  |  |  |  |  |  | p. 13 ✓ “p < 0.001). The number of uncorrected errors in final submissions followed a similar pattern: native speakers left 0.7 errors (SD = 0.8), non-native proficient speakers left 1.1 errors (SD = 1.0), and non-native developing speakers left 2.3 errors (SD = 1.2), F(2,237) = 15.8, p < 0.001, η² = 0.12, 95% CI [0.07, 0.17” |  |

*Why est_E34_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E35 — In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for non-native proficient speakers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_1 | main | text | Mean in AI condition |  |  |  |  | 1.1 | 1.0 |  |  |  | other | errors |  |  |  |  |  |  | p. 13 ✓ “p < 0.001). The number of uncorrected errors in final submissions followed a similar pattern: native speakers left 0.7 errors (SD = 0.8), non-native proficient speakers left 1.1 errors (SD = 1.0), and non-native developing speakers left 2.3 errors (SD = 1.2), F(2,237) = 15.8, p < 0.001, η² = 0.12, 95% CI [0.07, 0.17” |  |

*Why est_E35_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E36 — In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for non-native developing speakers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_1 | main | text | Mean in AI condition |  |  |  |  | 2.3 | 1.2 |  |  |  | other | errors |  |  |  |  |  |  | p. 13 ✓ “p < 0.001). The number of uncorrected errors in final submissions followed a similar pattern: native speakers left 0.7 errors (SD = 0.8), non-native proficient speakers left 1.1 errors (SD = 1.0), and non-native developing speakers left 2.3 errors (SD = 1.2), F(2,237) = 15.8, p < 0.001, η² = 0.12, 95% CI [0.07, 0.17” |  |

*Why est_E36_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E37 — In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for language status

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_1 | main | text | Difference test across groups |  |  |  |  |  |  |  | 0.12 | 0.12 | other |  |  | [0.07, 0.17] |  | < 0.001 | F(2,237) = 15.8 |  | p. 13 ✓ “p < 0.001). The number of uncorrected errors in final submissions followed a similar pattern: native speakers left 0.7 errors (SD = 0.8), non-native proficient speakers left 1.1 errors (SD = 1.0), and non-native developing speakers left 2.3 errors (SD = 1.2), F(2,237) = 15.8, p < 0.001, η² = 0.12, 95% CI [0.07, 0.17” |  |

*Why est_E37_1 is the main estimate:* Primary difference test reported in the text.

### E38 — In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for students with multiple disadvantaged statuses

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_1 | main | text | Mean in AI condition |  |  |  |  | 3.1 |  |  |  |  | other | errors |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61” |  |

*Why est_E38_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E39 — In Academic writing task, With ChatGPT access versus No comparison on Uncorrected errors in final submissions, for students with no disadvantaged statuses

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_1 | main | text | Mean in AI condition |  |  |  |  | 0.6 |  |  |  |  | other | errors |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses), their uncorrected errors highest (3.1, compared to 0.6), and their learning retention lowest (31%, compared to 61” |  |

*Why est_E39_1 is the main estimate:* Primary estimate reported in the text for this subgroup.

### E40 — In Academic writing task, With ChatGPT access versus No comparison on Accessibility barriers, for disability status

*No estimate mapped.*

### Estimands without a number

- E5: The interaction effect value is not explicitly printed as a single number in the given text quotes.
- E9: The interaction effect value is not explicitly printed as a single number in the given text quotes.
- E19: The interaction effect value is not explicitly printed as a single number in the given text quotes.
- E23: The interaction effect value is not explicitly printed as a single number in the given text quotes.
- E24: The self-efficacy gain for students with dyslexia is mentioned in the full text but is missing from the compiled list of numbers stated in the text.
- E25: The self-efficacy gain for students with ADHD is mentioned in the full text but is missing from the compiled list of numbers stated in the text.
- E26: The self-efficacy gain for students with ASD is mentioned in the full text but is missing from the compiled list of numbers stated in the text.
- E30: No explicit difference number or significance test for language status on error detection is given in the text quotes.
- E33: No explicit difference number or significance test for equity dimensions on error detection is given in the text quotes.
- E40: No explicit number for accessibility barriers by disability status is given in the text quotes.

### Effect estimates in the exhibits that belong to no estimand

- text, page 12: Digital literacy scores by SES
- text, page 12: Indirect effect of digital literacy on AI gain for low-SES students
- text, page 12: Gap reduction between low and high SES students
- text, page 13: Gap reduction for non-native developing speakers
- text, page 14: Comparison of task completion times with AI
- text, page 14: Learning transfer retention for low-SES students
- text, page 14: Learning transfer retention for high-SES students
- text, page 14: Learning transfer retention for non-native developing speakers
- text, page 15: Learning transfer retention by disability status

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
| incentivized | "no" (p. 7 ✓) |
| focus_topic | "inequality" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper employs a counterbalanced within-subjects design to estimate causal effects of AI on academic writing." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Academic writing task" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "The writing tasks were focused on education policy topics." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "university students" (p. 1 ✓) |
| sample_population_type | "students" (p. 1 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 240 (p. 5 ✓) |
| arm_description | "wrote essays using standard word-processing software with basic spell-check tools but without access to generative AI systems" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "No comparison (AI-only descriptive)" |
| is_baseline | true |
| control_type | "none" (p. 5 ✓) |
| sample_population | "university students" (p. 1 ✓) |
| sample_population_type | "students" (p. 1 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "N/A" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With ChatGPT access" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "university students" (p. 1 ✓) |
| sample_population_type | "students" (p. 1 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 240 (p. 5 ✓) |
| arm_description | "unrestricted access to ChatGPT-4 (GPT-4 model, version as of October 2024) through a custom interface" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4 (GPT-4 model, version as of October 2024)" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 60 result row(s) (30 reference-arm rows, 60 marked main). Quotes found: 141/141.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Writing quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | full sample |  | main | ✓ |  |  |  | + 1.8 |  | < 0.001 | text |
| T1 | C |  | Writing quality | low-SES students |  | reference | ✓ |  | 5.2 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | low-SES students |  | main | ✓ |  | 8.0 |  | + 2.8 |  |  | text |
| T1 | C |  | Writing quality | middle-SES students |  | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | middle-SES students |  | main | ✓ |  | 8.1 |  | + 1.7 |  |  | text |
| T1 | C |  | Writing quality | high-SES students |  | reference | ✓ |  | 7.6 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | high-SES students |  | main | ✓ |  | 8.8 |  | + 1.2 |  |  | text |
| T1 | C |  | Writing quality | non-native developing speakers |  | reference | ✓ |  | 5.1 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | non-native developing speakers |  | main | ✓ |  | 8.5 |  | + 3.4 |  |  | text |
| T1 | C |  | Writing quality | non-native proficient speakers |  | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | non-native proficient speakers |  | main | ✓ |  | 8.4 |  | + 2.0 |  |  | text |
| T1 | C |  | Writing quality | native speakers |  | reference | ✓ |  | 7.2 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | native speakers |  | main | ✓ |  | 8.6 |  | + 1.4 |  |  | text |
| T1 | C |  | Writing quality | students with disabilities |  | reference | ✓ |  | 5.8 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | students with disabilities |  | main | ✓ |  | 8.2 |  | + 2.4 |  |  | text |
| T1 | C |  | Writing quality | students without disabilities |  | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | students without disabilities |  | main | ✓ |  | 8.4 |  | + 2.0 |  |  | text |
| T1 | C |  | Writing quality | disability status |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | disability status |  | main | ✓ |  |  |  | 0.01 |  | 0.08 | text |
| T1 | C |  | Writing quality | low-SES students with above-median digital literacy |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | low-SES students with above-median digital literacy |  | main | ✓ |  |  |  | + 3.2 |  |  | text |
| T1 | C |  | Writing quality | low-SES students with below-median digital literacy |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | low-SES students with below-median digital literacy |  | main | ✓ |  |  |  | + 2.1 |  |  | text |
| T1 | C |  | Writing quality | students with multiple disadvantaged statuses |  | reference | ✓ |  | 4.8 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | students with multiple disadvantaged statuses |  | main | ✓ |  | 8.4 |  | + 3.6 |  |  | text |
| T1 | C |  | Time on task | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time on task | full sample |  | main | ✓ |  |  |  | − 3.2 |  | 0.04 | text |
| T1 | C |  | Time on task | students with disabilities |  | reference | ✓ |  | 52.0 | 12.0 |  |  |  | text |
| T1 | T1 | C | Time on task | students with disabilities |  | main | ✓ |  | 58.0 | 14.0 |  |  |  | text |
| T1 | C |  | Time on task | students without disabilities |  | reference | ✓ |  | 45.0 | 12.0 |  |  |  | text |
| T1 | T1 | C | Time on task | students without disabilities |  | main | ✓ |  | 42.0 | 11.0 |  |  |  | text |
| T1 | C |  | Self-efficacy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | full sample |  | main | ✓ |  |  |  | + 1.1 |  | < 0.001 | text |
| T1 | C |  | Self-efficacy | students with disabilities |  | reference | ✓ |  | 3.8 |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | students with disabilities |  | main | ✓ |  | 5.9 |  | + 2.1 |  |  | text |
| T1 | C |  | Self-efficacy | students without disabilities |  | reference | ✓ |  | 5.2 |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | students without disabilities |  | main | ✓ |  | 6.1 |  | + 0.9 |  |  | text |
| T1 | C2 |  | Error detection rate | native speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | native speakers |  | main | ✓ |  | 78.0 | 14.0 |  |  |  | text |
| T1 | C2 |  | Error detection rate | non-native proficient speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | non-native proficient speakers |  | main | ✓ |  | 62.0 | 18.0 |  |  |  | text |
| T1 | C2 |  | Error detection rate | non-native developing speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | non-native developing speakers |  | main | ✓ |  | 41.0 | 16.0 |  |  |  | text |
| T1 | C2 |  | Error detection rate | students with multiple disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | students with multiple disadvantaged statuses |  | main | ✓ |  | 32.0 |  |  |  |  | text |
| T1 | C2 |  | Error detection rate | students with no disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | students with no disadvantaged statuses |  | main | ✓ |  | 68.0 |  |  |  |  | text |
| T1 | C2 |  | Uncorrected errors in final submissions | native speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors in final submissions | native speakers |  | main | ✓ |  | 0.7 | 0.8 |  |  |  | text |
| T1 | C2 |  | Uncorrected errors in final submissions | non-native proficient speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors in final submissions | non-native proficient speakers |  | main | ✓ |  | 1.1 | 1.0 |  |  |  | text |
| T1 | C2 |  | Uncorrected errors in final submissions | non-native developing speakers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors in final submissions | non-native developing speakers |  | main | ✓ |  | 2.3 | 1.2 |  |  |  | text |
| T1 | C2 |  | Uncorrected errors in final submissions | language status |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors in final submissions | language status |  | main | ✓ |  |  |  | 0.12 |  | < 0.001 | text |
| T1 | C2 |  | Uncorrected errors in final submissions | students with multiple disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors in final submissions | students with multiple disadvantaged statuses |  | main | ✓ |  | 3.1 |  |  |  |  | text |
| T1 | C2 |  | Uncorrected errors in final submissions | students with no disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors in final submissions | students with no disadvantaged statuses |  | main | ✓ |  | 0.6 |  |  |  |  | text |

### Checks: 1 failing, 7 warnings

- **fail** `tasks[0].arms[1].confidence.arm` low_confidence: Descriptive arm required by prompt format but absent as independent group in experimental design.
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_UncorrectedErrors
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Accessibility
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_ErrorDetection
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_SelfEfficacy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_Time
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_WritingQuality
- **warn** `estimates[est_E7_1]` duplicate_numbers_across_estimands: the same numbers (effect_value = 2, mean_treat = 8.4, mean_ref = 6.4) under estimands E11, E7: est_E7_1, est_E11_1

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 6 of 6
- estimands: 40 in both runs, 0 only here, 2 only in r2
- estimates: 9 stable, 21 with a differing field, 0 without a counterpart in r2, 8 extra in r2 (1 matched by their cell under another estimand)
- design cells equal: study 12/14, tasks 4/4, arms 22/24
- design cells over 0 runs and the primary: 36 agree, 6 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_E1_1: run r2 gives n_obs=240
- `tasks[0].results[3]`: estimate est_E2_1: run r2 gives n_obs=80
- `tasks[0].results[5]`: estimate est_E3_1: run r2 gives n_obs=80
- `tasks[0].results[7]`: estimate est_E4_1: run r2 gives n_obs=80
- `tasks[0].results[9]`: estimate est_E6_1: run r2 gives n_obs=80
- `tasks[0].results[11]`: estimate est_E7_1: run r2 gives n_obs=80
- `tasks[0].results[13]`: estimate est_E8_1: run r2 gives n_obs=80
- `tasks[0].results[15]`: estimate est_E10_1: run r2 gives n_obs=80
- `tasks[0].results[17]`: estimate est_E11_1: run r2 gives n_obs=160
- `tasks[0].results[27]`: estimate est_E16_1: run r2 gives n_obs=240
- `tasks[0].results[29]`: estimate est_E17_1: run r2 gives n_obs=80
- `tasks[0].results[31]`: estimate est_E18_1: run r2 gives n_obs=160
- `tasks[0].results[33]`: estimate est_E20_1: run r2 gives n_obs=240
- `tasks[0].results[35]`: estimate est_E21_1: run r2 gives n_obs=80
- `tasks[0].results[37]`: estimate est_E22_1: run r2 gives n_obs=160
- `tasks[0].results[39]`: estimate est_E27_1: run r2 gives n_obs=80
- `tasks[0].results[41]`: estimate est_E28_1: run r2 gives n_obs=80
- `tasks[0].results[43]`: estimate est_E29_1: run r2 gives n_obs=80
- `tasks[0].results[49]`: estimate est_E34_1: run r2 gives n_obs=80
- `tasks[0].results[51]`: estimate est_E35_1: run r2 gives n_obs=80
- `tasks[0].results[53]`: estimate est_E36_1: run r2 gives n_obs=80
- `study.incentivized`: 'no' by 2 of 3 readings; also not_stated (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].arms[0].control_type`: 'no_ai_concurrent' by 2 of 3 readings; also other (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also intermediate (1)
