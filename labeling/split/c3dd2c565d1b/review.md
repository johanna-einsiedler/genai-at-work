# Split extraction, a trial — Generative artificial intelligence produces differential academic outcomes across socioeconomic, linguistic, and disability contexts (c3dd2c565d1b)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 92,836 input and 74,176 output tokens, about $1.08. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Academic writing tasks | Participants completed two academic writing tasks per session focused on education policy under counterbalanced conditions (with and without ChatGPT). Includes an error detection assessment during the AI condition and a delayed post-test without AI to measure learning transfer. | 240 university students from eight countries | p. 7 ✓ “In each session, participants completed two academic writing tasks focused on education policy topics such as standardized testing, school choice, technology in education, and higher education funding.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Without AI | Standard word-processing software with basic spell-check tools but without access to generative AI. | 240 university students | 240 | p. 5 ✓ “A total of 240 students participated in the study” | p. 7 ✓ “In the no-AI condition, participants wrote essays using standard word-processing software with basic spell-check tools but without access to generative AI systems.” |
| T1 | T1 |  |  | With ChatGPT-4 | Unrestricted access to ChatGPT-4 for idea generation, drafting, editing, or grammar checking. | 240 university students | 240 | p. 5 ✓ “A total of 240 students participated in the study” | p. 7 ✓ “In the AI condition, participants had unrestricted access to ChatGPT-4 (GPT-4 model, version as of October 2024) through a custom interface that logged all prompts and responses.” |
| C2 | T1 | yes | none | Descriptive (No comparison) | No comparison condition; metrics recorded only within the AI condition. | 240 university students | 240 | p. 5 ✓ “A total of 240 students participated in the study” | p. 9 ✓ “Error detection was assessed during the AI condition by introducing controlled grammatical and factual errors in AI-generated text” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Writing quality | points | up | performance | rating | productivity_quality | output | scored on a validated rubric assessing argumentation, organization, evidence use, and mechanics using a 10-point scale | p. 8 ✓ “Writing quality was evaluated by two independent expert raters who were blind to participant characteristics and experimental conditions.” |
| O2 | Time on task | minutes | down | performance | duration | productivity_time | worker | total time taken from task presentation to final submission, recorded automatically | p. 9 ✓ “Time on task measured the total time taken from task presentation to final submission, recorded automatically by the experimental software.” |
| O3 | Self-efficacy | score | up | subjective |  | secondary_outcome | worker | three 7-point Likert scale items assessing participants' confidence | p. 9 ✓ “Self-efficacy was measured using three 7-point Likert scale items assessing participants’ confidence in their writing, organization of ideas, and grammatical accuracy.” |
| O4 | Error detection rate | percentage | up | performance | pass_rate | productivity_quality | worker | percentage of seeded errors corrected by participants in their final submission | p. 9 ✓ “Error detection rate was calculated as the percentage of seeded errors corrected by participants in their final submission.” |
| O5 | Uncorrected errors | count | down | performance | error_count | productivity_quality | output | number of uncorrected errors in final submissions | p. 13 ✓ “The number of uncorrected errors in final submissions followed a similar pattern” |
| O6 | Accessibility barriers | score | down | subjective |  | other | worker | 5-item scale developed for this study measuring perceived barriers | p. 9 ✓ “Accessibility barriers were assessed using a 5-item scale developed for this study measuring perceived barriers in using the AI interface.” |
| O7 | Acceptance of AI suggestions without modification | percentage | neutral | behaviour |  | adoption_usage | worker | percentage of time AI suggestions were accepted without modification | p. 17 ✗ “They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers) and asked few follow-up questions.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In Task 1, With ChatGPT-4 versus Without AI on Writing quality for the full sample. | p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality” |
| E2 | T1 | T1 vs C | O1 | Low-SES |  | ai_vs_no_ai |  | Fig. 1 | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Low-SES. | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0)” |
| E3 | T1 | T1 vs C | O1 | Middle-SES |  | ai_vs_no_ai |  | Fig. 1 | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Middle-SES. | p. 12 ✓ “followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1)” |
| E4 | T1 | T1 vs C | O1 | High-SES |  | ai_vs_no_ai |  | Fig. 1 | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for High-SES. | p. 12 ✓ “while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |
| E5 | T1 | T1 vs C | O1 | low-SES vs high-SES |  | interaction |  |  | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for low-SES vs high-SES. | p. 12 ✓ “accounting for 56% of the differential gain between low- and high-SES students.” |
| E6 | T1 | T1 vs C | O1 | Non-native developing |  | ai_vs_no_ai |  | Fig. 2 | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Non-native developing. | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5)” |
| E7 | T1 | T1 vs C | O1 | Non-native proficient |  | ai_vs_no_ai |  | Fig. 2 | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Non-native proficient. | p. 13 ✓ “followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4)” |
| E8 | T1 | T1 vs C | O1 | Native English |  | ai_vs_no_ai |  | Fig. 2 | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Native English. | p. 13 ✓ “while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |
| E9 | T1 | T1 vs C | O1 | non-native developing vs native English |  | interaction |  |  | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for non-native developing vs native English. | p. 13 ✓ “With AI access, non-native developing speakers nearly closed the gap with native speakers” |
| E10 | T1 | T1 vs C | O1 | With disability |  | ai_vs_no_ai |  | Fig. 3 | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for With disability. | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2)” |
| E11 | T1 | T1 vs C | O1 | Without disability |  | ai_vs_no_ai |  | Fig. 3 | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Without disability. | p. 13 ✓ “than students without disabilities (+ 2.0 points, from 6.4 to 8.4)” |
| E12 | T1 | T1 vs C | O1 | with disability vs without disability |  | interaction |  |  | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for with disability vs without disability. | p. 13 ✓ “students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities” |
| E13 | T1 | T1 vs C | O1 | low-SES with below-median digital literacy |  | ai_vs_no_ai |  |  | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for low-SES with below-median digital literacy. | p. 12 ✓ “whereas those with below-median digital literacy gained only + 2.1 points.” |
| E14 | T1 | T1 vs C | O1 | low-SES with above-median digital literacy |  | ai_vs_no_ai |  |  | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for low-SES with above-median digital literacy. | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points” |
| E15 | T1 | T1 vs C | O1 | multiple disadvantaged statuses |  | ai_vs_no_ai |  | Fig. 5 | In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for multiple disadvantaged statuses. | p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains” |
| E16 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In Task 1, With ChatGPT-4 versus Without AI on Time on task for the full sample. | p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” |
| E17 | T1 | T1 vs C | O2 | With disability |  | ai_vs_no_ai |  | Fig. 3 | In Task 1, With ChatGPT-4 versus Without AI on Time on task, for With disability. | p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” |
| E18 | T1 | T1 vs C | O2 | Without disability |  | ai_vs_no_ai |  | Fig. 3 | In Task 1, With ChatGPT-4 versus Without AI on Time on task, for Without disability. | p. 14 ✓ “students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12).” |
| E19 | T1 | T1 vs C | O2 | with disability vs without disability |  | interaction |  |  | In Task 1, With ChatGPT-4 versus Without AI on Time on task, for with disability vs without disability. | p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 18.4, p < 0.001, η² = 0.07, 95% CI [0.04, 0.10]).” |
| E20 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy for the full sample. | p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” |
| E21 | T1 | T1 vs C | O3 | With disability |  | ai_vs_no_ai |  | Fig. 3 | In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for With disability. | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9)” |
| E22 | T1 | T1 vs C | O3 | Without disability |  | ai_vs_no_ai |  | Fig. 3 | In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for Without disability. | p. 14 ✓ “than students without disabilities (+ 0.9, from 5.2 to 6.1).” |
| E23 | T1 | T1 vs C | O3 | with disability vs without disability |  | interaction |  |  | In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for with disability vs without disability. | p. 14 ✓ “The condition × disability status interaction was significant (F(1,238) = 24.6, p < 0.001, η² = 0.09, 95% CI [0.05, 0.13]).” |
| E24 | T1 | T1 vs C | O3 | Dyslexia |  | ai_vs_no_ai |  |  | In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for Dyslexia. | p. 14 ✓ “This effect was particularly pronounced for students with dyslexia (+ 2.4)” |
| E25 | T1 | T1 vs C | O3 | ADHD |  | ai_vs_no_ai |  |  | In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for ADHD. | p. 14 ✓ “and ADHD (+ 2.2),” |
| E26 | T1 | T1 vs C | O3 | Autism spectrum disorder |  | ai_vs_no_ai |  |  | In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for Autism spectrum disorder. | p. 14 ✓ “and somewhat smaller for students with autism spectrum disorder (+ 1.4).” |
| E27 | T1 | T1 vs C2 | O4 | Native English |  | other |  | Fig. 2 | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for Native English. | p. 13 ✓ “Native speakers detected 78% (SD = 14%) of seeded errors” |
| E28 | T1 | T1 vs C2 | O4 | Non-native proficient |  | other |  | Fig. 2 | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for Non-native proficient. | p. 13 ✓ “non-native proficient speakers detected 62% (SD = 18%);” |
| E29 | T1 | T1 vs C2 | O4 | Non-native developing |  | other |  | Fig. 2 | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for Non-native developing. | p. 13 ✓ “and non-native developing speakers detected only 41% (SD = 16%).” |
| E30 | T1 | T1 vs C2 | O4 | native English vs non-native proficient |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for native English vs non-native proficient. | p. 13 ✓ “native speakers detected 78% (SD = 14%) of seeded errors; non-native proficient speakers detected 62%” |
| E31 | T1 | T1 vs C2 | O4 | native English vs non-native developing |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for native English vs non-native developing. | p. 13 ✓ “native speakers left 0.7 errors (SD = 0.8), non-native proficient speakers left 1.1 errors (SD = 1.0), and non-native developing speakers left 2.3 errors” |
| E32 | T1 | T1 vs C2 | O4 | non-native proficient vs non-native developing |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for non-native proficient vs non-native developing. | p. 13 ✓ “non-native proficient speakers detected 62% (SD = 18%); and non-native developing speakers detected only 41%” |
| E33 | T1 | T1 vs C2 | O4 | multiple disadvantaged statuses |  | other |  | Fig. 5 | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for multiple disadvantaged statuses. | p. 15 ✓ “their error detection rates were lowest (32%,” |
| E34 | T1 | T1 vs C2 | O4 | no disadvantaged statuses |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for no disadvantaged statuses. | p. 15 ✓ “compared to 68% for students with no disadvantaged statuses)” |
| E35 | T1 | T1 vs C2 | O5 | Native English |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Uncorrected errors, for Native English. | p. 13 ✓ “native speakers left 0.7 errors (SD = 0.8)” |
| E36 | T1 | T1 vs C2 | O5 | Non-native proficient |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Uncorrected errors, for Non-native proficient. | p. 13 ✓ “non-native proficient speakers left 1.1 errors (SD = 1.0)” |
| E37 | T1 | T1 vs C2 | O5 | Non-native developing |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Uncorrected errors, for Non-native developing. | p. 13 ✓ “and non-native developing speakers left 2.3 errors (SD = 1.2)” |
| E38 | T1 | T1 vs C2 | O5 | multiple disadvantaged statuses |  | other |  | Fig. 5 | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Uncorrected errors, for multiple disadvantaged statuses. | p. 15 ✓ “their uncorrected errors highest (3.1,” |
| E39 | T1 | T1 vs C2 | O5 | no disadvantaged statuses |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Uncorrected errors, for no disadvantaged statuses. | p. 15 ✓ “compared to 0.6)” |
| E40 | T1 | T1 vs C2 | O6 | with disability vs without disability |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Accessibility barriers, for with disability vs without disability. | p. 10 ✓ “Path a (Disability status → Accessibility barriers): β = 1.35, p < 0.001” |
| E41 | T1 | T1 vs C2 | O7 | Non-native developing |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Acceptance of AI suggestions without modification, for Non-native developing. | p. 17 ✗ “They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers) and asked few follow-up questions.” |
| E42 | T1 | T1 vs C2 | O7 | Native English |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Acceptance of AI suggestions without modification, for Native English. | p. 17 ✓ “31% for native speakers” |
| E43 | T1 | T1 vs C2 | O7 | non-native developing vs native English |  | other |  |  | In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Acceptance of AI suggestions without modification, for non-native developing vs native English. | p. 17 ✗ “accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)” |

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

### E1 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | text | Raw difference |  |  |  |  |  |  | 240 | + 1.8 | 1.8 | mean_difference | points |  | [1.5, 2.1] |  | < 0.001 |  |  | p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” |  |
| est_E1_2 | supporting | text | Standardized difference |  |  |  |  |  |  | 240 | 1.2 | 1.2 | standardized_difference | SDs |  |  |  |  |  |  | p. 11 ✓ “Across all participants, ChatGPT access significantly improved writing quality (mean difference = + 1.8 points, 95% CI [1.5, 2.1], Cohen’s d = 1.2, p < 0.001).” |  |

*Why est_E1_1 is the main estimate:* Reports the overall main effect of ChatGPT access on writing quality.

### E2 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Low-SES.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | text | Raw difference |  | 5.2 |  |  | 8.0 |  |  | + 2.8 | 2.8 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |  |

*Why est_E2_1 is the main estimate:* Reports the subgroup effect for Low-SES.

### E3 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Middle-SES.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | text | Raw difference |  | 6.4 |  |  | 8.1 |  |  | + 1.7 | 1.7 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |  |

*Why est_E3_1 is the main estimate:* Reports the subgroup effect for Middle-SES.

### E4 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for High-SES.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | text | Raw difference |  | 7.6 |  |  | 8.8 |  |  | + 1.2 | 1.2 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students gained the most from AI access (+ 2.8 points, from 5.2 to 8.0), followed by middle-SES students (+ 1.7 points, from 6.4 to 8.1), while high-SES students gained the least (+ 1.2 points, from 7.6 to 8.8).” |  |

*Why est_E4_1 is the main estimate:* Reports the subgroup effect for High-SES.

### E5 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for low-SES vs high-SES.

*No estimate mapped.*

### E6 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Non-native developing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | text | Raw difference |  | 5.1 |  |  | 8.5 |  |  | + 3.4 | 3.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |  |

*Why est_E6_1 is the main estimate:* Reports the subgroup effect for Non-native developing speakers.

### E7 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Non-native proficient.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | text | Raw difference |  | 6.4 |  |  | 8.4 |  |  | + 2.0 | 2.0 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |  |

*Why est_E7_1 is the main estimate:* Reports the subgroup effect for Non-native proficient speakers.

### E8 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Native English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | text | Raw difference |  | 7.2 |  |  | 8.6 |  |  | + 1.4 | 1.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Non-native developing speakers gained the most in writing quality (+ 3.4 points, from 5.1 to 8.5), followed by non-native proficient speakers (+ 2.0 points, from 6.4 to 8.4), while native speakers gained the least (+ 1.4 points, from 7.2 to 8.6).” |  |

*Why est_E8_1 is the main estimate:* Reports the subgroup effect for Native English speakers.

### E9 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for non-native developing vs native English.

*No estimate mapped.*

### E10 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for With disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | text | Raw difference |  | 5.8 |  |  | 8.2 |  |  | + 2.4 | 2.4 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4)...” |  |

*Why est_E10_1 is the main estimate:* Reports the subgroup effect for students with disabilities.

### E11 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for Without disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | text | Raw difference |  | 6.4 |  |  | 8.4 |  |  | + 2.0 | 2.0 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Students with disabilities gained slightly more in writing quality (+ 2.4 points, from 5.8 to 8.2) than students without disabilities (+ 2.0 points, from 6.4 to 8.4)...” |  |

*Why est_E11_1 is the main estimate:* Reports the subgroup effect for students without disabilities.

### E12 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for with disability vs without disability.

*No estimate mapped.*

### E13 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for low-SES with below-median digital literacy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | text | Raw difference |  |  |  |  |  |  |  | + 2.1 | 2.1 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average, whereas those with below-median digital literacy gained only + 2.1 points.” |  |

*Why est_E13_1 is the main estimate:* Reports the subgroup effect for Low-SES students with below-median digital literacy.

### E14 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for low-SES with above-median digital literacy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | text | Raw difference |  |  |  |  |  |  |  | + 3.2 | 3.2 | mean_difference | points |  |  |  |  |  |  | p. 12 ✓ “Low-SES students with above-median digital literacy gained + 3.2 points, comparable to the overall group average, whereas those with below-median digital literacy gained only + 2.1 points.” |  |

*Why est_E14_1 is the main estimate:* Reports the subgroup effect for Low-SES students with above-median digital literacy.

### E15 — In Task 1, With ChatGPT-4 versus Without AI on Writing quality, for multiple disadvantaged statuses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | text | Raw difference |  | 4.8 |  |  | 8.4 |  |  | + 3.6 | 3.6 | mean_difference | points |  |  |  |  |  |  | p. 15 ✓ “Students with multiple disadvantaged statuses (e.g., low-SES, non-native developing, with disability) showed the largest immediate gains (+ 3.6 points, from 4.8 to 8.4)...” |  |

*Why est_E15_1 is the main estimate:* Reports the intersectional subgroup effect for multiple disadvantaged statuses.

### E16 — In Task 1, With ChatGPT-4 versus Without AI on Time on task for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_1 | main | text | Raw difference |  |  |  |  |  |  |  | - 3.2 | -3.2 | mean_difference | minutes |  | [-6.1, -0.3] | 0.04 |  |  |  | p. 11 ✓ “Time on task decreased slightly but significantly (− 3.2 min, 95% CI [− 6.1, − 0.3], p = 0.04).” |  |

*Why est_E16_1 is the main estimate:* Reports the overall main effect on time on task.

### E17 — In Task 1, With ChatGPT-4 versus Without AI on Time on task, for With disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | text | Subgroup means |  | 52 | 12 |  | 58 | 14 |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities required significantly more time to complete tasks with AI (58 min, SD = 14) than without AI (52 min, SD = 12).” |  |

*Why est_E17_1 is the main estimate:* Reports the subgroup means for students with disabilities on time on task.

### E18 — In Task 1, With ChatGPT-4 versus Without AI on Time on task, for Without disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | text | Subgroup means |  | 45 | 12 |  | 42 | 11 |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “In contrast, students without disabilities completed tasks slightly faster with AI (42 min, SD = 11) than without (45 min, SD = 12).” |  |

*Why est_E18_1 is the main estimate:* Reports the subgroup means for students without disabilities on time on task.

### E19 — In Task 1, With ChatGPT-4 versus Without AI on Time on task, for with disability vs without disability.

*No estimate mapped.*

### E20 — In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | text | Raw difference |  |  |  |  |  |  |  | + 1.1 | 1.1 | mean_difference | points |  | [0.9, 1.3] |  | < 0.001 |  |  | p. 11 ✓ “Self-efficacy increased from pre- to post-task (mean = + 1.1, 95% CI [0.9, 1.3], p < 0.001).” |  |

*Why est_E20_1 is the main estimate:* Reports the overall main effect on self-efficacy.

### E21 — In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for With disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | text | Raw difference |  | 3.8 |  |  | 5.9 |  |  | + 2.1 | 2.1 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1).” |  |

*Why est_E21_1 is the main estimate:* Reports the subgroup effect for students with disabilities on self-efficacy.

### E22 — In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for Without disability.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | text | Raw difference |  | 5.2 |  |  | 6.1 |  |  | + 0.9 | 0.9 | mean_difference | points |  |  |  |  |  |  | p. 14 ✓ “Students with disabilities showed substantially larger self-efficacy gains (+ 2.1, from 3.8 to 5.9) than students without disabilities (+ 0.9, from 5.2 to 6.1).” |  |

*Why est_E22_1 is the main estimate:* Reports the subgroup effect for students without disabilities on self-efficacy.

### E23 — In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for with disability vs without disability.

*No estimate mapped.*

### E24 — In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for Dyslexia.

*No estimate mapped.*

### E25 — In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for ADHD.

*No estimate mapped.*

### E26 — In Task 1, With ChatGPT-4 versus Without AI on Self-efficacy, for Autism spectrum disorder.

*No estimate mapped.*

### E27 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for Native English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_1 | main | text | Descriptive mean |  |  |  |  | 78 | 14 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Native speakers detected 78% (SD = 14%) of seeded errors;” |  |

*Why est_E27_1 is the main estimate:* Reports the descriptive mean for the Native English subgroup on error detection.

### E28 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for Non-native proficient.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_1 | main | text | Descriptive mean |  |  |  |  | 62 | 18 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “non-native proficient speakers detected 62% (SD = 18%);” |  |

*Why est_E28_1 is the main estimate:* Reports the descriptive mean for the Non-native proficient subgroup on error detection.

### E29 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for Non-native developing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_1 | main | text | Descriptive mean |  |  |  |  | 41 | 16 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “and non-native developing speakers detected only 41% (SD = 16%).” |  |

*Why est_E29_1 is the main estimate:* Reports the descriptive mean for the Non-native developing subgroup on error detection.

### E30 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for native English vs non-native proficient.

*No estimate mapped.*

### E31 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for native English vs non-native developing.

*No estimate mapped.*

### E32 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for non-native proficient vs non-native developing.

*No estimate mapped.*

### E33 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for multiple disadvantaged statuses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_1 | main | text | Descriptive mean |  |  |  |  | 32 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses)” |  |

*Why est_E33_1 is the main estimate:* Reports the descriptive mean for students with multiple disadvantaged statuses.

### E34 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Error detection rate, for no disadvantaged statuses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_1 | main | text | Descriptive mean |  |  |  |  | 68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Their error detection rates were lowest (32%, compared to 68% for students with no disadvantaged statuses)” |  |

*Why est_E34_1 is the main estimate:* Reports the descriptive mean for students with no disadvantaged statuses.

### E35 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Uncorrected errors, for Native English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_1 | main | text | Descriptive mean |  |  |  |  | 0.7 | 0.8 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “native speakers left 0.7 errors (SD = 0.8),” |  |

*Why est_E35_1 is the main estimate:* Reports the descriptive mean for the Native English subgroup on uncorrected errors.

### E36 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Uncorrected errors, for Non-native proficient.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_1 | main | text | Descriptive mean |  |  |  |  | 1.1 | 1.0 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “non-native proficient speakers left 1.1 errors (SD = 1.0),” |  |

*Why est_E36_1 is the main estimate:* Reports the descriptive mean for the Non-native proficient subgroup on uncorrected errors.

### E37 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Uncorrected errors, for Non-native developing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_1 | main | text | Descriptive mean |  |  |  |  | 2.3 | 1.2 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “and non-native developing speakers left 2.3 errors (SD = 1.2),” |  |

*Why est_E37_1 is the main estimate:* Reports the descriptive mean for the Non-native developing subgroup on uncorrected errors.

### E38 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Uncorrected errors, for multiple disadvantaged statuses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_1 | main | text | Descriptive mean |  |  |  |  | 3.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “their uncorrected errors highest (3.1, compared to 0.6),” |  |

*Why est_E38_1 is the main estimate:* Reports the descriptive mean for students with multiple disadvantaged statuses on uncorrected errors.

### E39 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Uncorrected errors, for no disadvantaged statuses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_1 | main | text | Descriptive mean |  |  |  |  | 0.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “their uncorrected errors highest (3.1, compared to 0.6),” |  |

*Why est_E39_1 is the main estimate:* Reports the descriptive mean for students with no disadvantaged statuses on uncorrected errors.

### E40 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Accessibility barriers, for with disability vs without disability.

*No estimate mapped.*

### E41 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Acceptance of AI suggestions without modification, for Non-native developing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_1 | main | text | Descriptive mean |  |  |  |  | 67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✗ “They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)” |  |

*Why est_E41_1 is the main estimate:* Reports the descriptive mean for the Non-native developing subgroup on acceptance of AI suggestions.

### E42 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Acceptance of AI suggestions without modification, for Native English.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_1 | main | text | Descriptive mean |  |  |  |  | 31 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✗ “They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)” |  |

*Why est_E42_1 is the main estimate:* Reports the descriptive mean for the Native English subgroup on acceptance of AI suggestions.

### E43 — In Task 1, With ChatGPT-4 versus Descriptive (No comparison) on Acceptance of AI suggestions without modification, for non-native developing vs native English.

*No estimate mapped.*

### Estimands without a number

- E5: The text states the reduction in the achievement gap but does not explicitly report a calculated interaction difference-in-differences.
- E9: The text describes non-native developing speakers nearly closing the gap and gives an omnibus F-test but no explicit interaction term effect size.
- E12: The text states the difference was not statistically significant and provides an F-test but does not print the interaction estimate.
- E19: The text reports an omnibus F-test for the interaction but no explicit coefficient.
- E23: The text reports an omnibus F-test for the interaction but no explicit coefficient.
- E24: The text contains a printed number (+ 2.4) for students with dyslexia but this was omitted from the explicit numbers listed in the pass b transcribed bullets.
- E25: The text contains a printed number (+ 2.2) for students with ADHD but this was omitted from the pass b transcribed bullets.
- E26: The text contains a printed number (+ 1.4) for students with autism spectrum disorder but this was omitted from the pass b transcribed bullets.
- E30: Group differences in error detection were reported with omnibus F-tests and pairwise significance flags but explicit difference numbers were not stated.
- E31: Group differences in error detection were reported with omnibus F-tests and pairwise significance flags but explicit difference numbers were not stated.
- E32: Group differences in error detection were reported with omnibus F-tests and pairwise significance flags but explicit difference numbers were not stated.
- E40: The paper states that two-thirds of students with disabilities reported accessibility barriers but no formal mean score or comparative estimate was reported.
- E43: Differences between non-native developing and native English speakers in accepting AI suggestions were described conceptually using the two group percentages without a specific interaction term or difference estimate calculated.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 8 ✓) |
| identification_strategy | "random_assignment" (p. 7 ✓) |
| experimental_design | "within_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 9 |
| period_end_year | 2025 (p. 7 ✓) |
| period_end_month | 2 |
| sample_size | 240 (p. 5 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| preregistration_id | "https://osf.io/q7km3/" (p. 5 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 7 ✓) |
| focus_topic | "inequality" (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Online within-subjects experiment with university students." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Academic writing tasks" |
| task_label | "writing_editing" (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Participants completed two academic writing tasks per session." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "university students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 240 (p. 5 ✓) |
| arm_description | "Standard word-processing software with basic spell-check tools but without access to generative AI." (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With ChatGPT-4" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "university students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 240 (p. 5 ✓) |
| arm_description | "Unrestricted access to ChatGPT-4 for idea generation, drafting, editing, or grammar checking." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4 (GPT-4 model, version as of October 2024)" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Descriptive (No comparison)" |
| is_baseline | true |
| control_type | "none" (p. 9 ✓) |
| sample_population | "university students" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Africa", "Mexico", "Norway", "India", "Qatar", "United States", "United Kingdom", "Australia"] (p. 5 ✓) |
| n_arm | 240 (p. 5 ✓) |
| arm_description | "No comparison condition; metrics recorded only within the AI condition." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT-4 (GPT-4 model, version as of October 2024)" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 61 result row(s) (30 reference-arm rows, 60 marked main). Quotes found: 146/150.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Writing quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | full sample |  | main | ✓ |  |  |  | + 1.8 |  | < 0.001 | text |
| T1 | T1 | C | Writing quality | full sample |  | supporting |  |  |  |  | 1.2 |  |  | text |
| T1 | C |  | Writing quality | Low-SES |  | reference | ✓ |  | 5.2 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Low-SES |  | main | ✓ |  | 8.0 |  | + 2.8 |  |  | text |
| T1 | C |  | Writing quality | Middle-SES |  | reference | ✓ |  | 6.4 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | Middle-SES |  | main | ✓ |  | 8.1 |  | + 1.7 |  |  | text |
| T1 | C |  | Writing quality | High-SES |  | reference | ✓ |  | 7.6 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | High-SES |  | main | ✓ |  | 8.8 |  | + 1.2 |  |  | text |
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
| T1 | C |  | Writing quality | low-SES with below-median digital literacy |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | low-SES with below-median digital literacy |  | main | ✓ |  |  |  | + 2.1 |  |  | text |
| T1 | C |  | Writing quality | low-SES with above-median digital literacy |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Writing quality | low-SES with above-median digital literacy |  | main | ✓ |  |  |  | + 3.2 |  |  | text |
| T1 | C |  | Writing quality | multiple disadvantaged statuses |  | reference | ✓ |  | 4.8 |  |  |  |  | text |
| T1 | T1 | C | Writing quality | multiple disadvantaged statuses |  | main | ✓ |  | 8.4 |  | + 3.6 |  |  | text |
| T1 | C |  | Time on task | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time on task | full sample |  | main | ✓ |  |  |  | - 3.2 |  | 0.04 | text |
| T1 | C |  | Time on task | With disability |  | reference | ✓ |  | 52 | 12 |  |  |  | text |
| T1 | T1 | C | Time on task | With disability |  | main | ✓ |  | 58 | 14 |  |  |  | text |
| T1 | C |  | Time on task | Without disability |  | reference | ✓ |  | 45 | 12 |  |  |  | text |
| T1 | T1 | C | Time on task | Without disability |  | main | ✓ |  | 42 | 11 |  |  |  | text |
| T1 | C |  | Self-efficacy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | full sample |  | main | ✓ |  |  |  | + 1.1 |  | < 0.001 | text |
| T1 | C |  | Self-efficacy | With disability |  | reference | ✓ |  | 3.8 |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | With disability |  | main | ✓ |  | 5.9 |  | + 2.1 |  |  | text |
| T1 | C |  | Self-efficacy | Without disability |  | reference | ✓ |  | 5.2 |  |  |  |  | text |
| T1 | T1 | C | Self-efficacy | Without disability |  | main | ✓ |  | 6.1 |  | + 0.9 |  |  | text |
| T1 | C2 |  | Error detection rate | Native English |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | Native English |  | main | ✓ |  | 78 | 14 |  |  |  | text |
| T1 | C2 |  | Error detection rate | Non-native proficient |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | Non-native proficient |  | main | ✓ |  | 62 | 18 |  |  |  | text |
| T1 | C2 |  | Error detection rate | Non-native developing |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | Non-native developing |  | main | ✓ |  | 41 | 16 |  |  |  | text |
| T1 | C2 |  | Error detection rate | multiple disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | multiple disadvantaged statuses |  | main | ✓ |  | 32 |  |  |  |  | text |
| T1 | C2 |  | Error detection rate | no disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Error detection rate | no disadvantaged statuses |  | main | ✓ |  | 68 |  |  |  |  | text |
| T1 | C2 |  | Uncorrected errors | Native English |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors | Native English |  | main | ✓ |  | 0.7 | 0.8 |  |  |  | text |
| T1 | C2 |  | Uncorrected errors | Non-native proficient |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors | Non-native proficient |  | main | ✓ |  | 1.1 | 1.0 |  |  |  | text |
| T1 | C2 |  | Uncorrected errors | Non-native developing |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors | Non-native developing |  | main | ✓ |  | 2.3 | 1.2 |  |  |  | text |
| T1 | C2 |  | Uncorrected errors | multiple disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors | multiple disadvantaged statuses |  | main | ✓ |  | 3.1 |  |  |  |  | text |
| T1 | C2 |  | Uncorrected errors | no disadvantaged statuses |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Uncorrected errors | no disadvantaged statuses |  | main | ✓ |  | 0.6 |  |  |  |  | text |
| T1 | C2 |  | Acceptance of AI suggestions without modification | Non-native developing |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Acceptance of AI suggestions without modification | Non-native developing |  | main | ✓ |  | 67 |  |  |  |  | text |
| T1 | C2 |  | Acceptance of AI suggestions without modification | Native English |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Acceptance of AI suggestions without modification | Native English |  | main | ✓ |  | 31 |  |  |  |  | text |

### Checks: 4 failing, 43 warnings

- **fail** `tasks[0].results[58].stats` quote_not_found: quote not found in the PDF text (p. 17): "They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)"
- **fail** `tasks[0].results[58].effect` quote_not_found: quote not found in the PDF text (p. 17): "They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)"
- **fail** `tasks[0].results[60].stats` quote_not_found: quote not found in the PDF text (p. 17): "They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)"
- **fail** `tasks[0].results[60].effect` quote_not_found: quote not found in the PDF text (p. 17): "They accepted AI suggestions without modification 67% of the time (vs. 31% for native speakers)"
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 240 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 240 is on the cited page but not in the quote
- **warn** `tasks[0].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **warn** `estimates[est_E7_1]` duplicate_numbers_across_estimands: the same numbers (effect_value = 2, mean_treat = 8.4, mean_ref = 6.4) under estimands E11, E7: est_E7_1, est_E11_1
- **info** `estimates[est_E1_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E2_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E3_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E4_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E6_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E7_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E8_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E10_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E11_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E13_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E13_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E14_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E14_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E15_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E16_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E17_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E18_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E20_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E21_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E22_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E27_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E28_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E29_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E33_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E34_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E35_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E36_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E37_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E38_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E39_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E41_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E42_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 7 of 7
- estimands: 43 in both runs, 0 only here, 0 only in r2
- estimates: 31 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 20/24
- design cells over 0 runs and the primary: 33 agree, 8 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also () (1)
- `tasks[0].arms[0].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[1].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[2].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[2].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[0].arms[2].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
