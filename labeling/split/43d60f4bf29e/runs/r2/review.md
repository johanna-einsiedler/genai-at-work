# Split extraction, a trial — Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality (43d60f4bf29e)

Four passes run 2026-11-04 01:13 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 53,107 input and 13,000 output tokens, about $0.26. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Inside the frontier | Conceptualize and develop new products including beverage concepts and a comprehensive footwear idea. | BCG consultants | p. 5 ✓ “Approximately half of the participants (385 subjects) tackled a series of tasks that prompted them to conceptualize and develop new products, focusing on aspects such as creativity, analytical skills, persuasiveness, and writing.” |
| T2 | Outside the frontier | Business problem-solving tasks using quantitative data and interviews to analyze distribution channels and brand performance. | BCG consultants | p. 5 ✓ “The other half (373 subjects) engaged in business problem-solving tasks using quantitative data, customer and company interviews, and a persuasive writing component.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (Inside) | proceeded without AI support | BCG consultants | 130 | p. 6 ✓ “Control N 130” | p. 6 ✓ “The first group (a control condition) proceeded without AI support.” |
| T1 | T1 |  |  | GPT only (Inside) | assistance of an AI tool based on GPT-4 | BCG consultants | 129 | p. 6 ✓ “GPT only N 129” | p. 6 ✓ “The second group (“GPT only”) had the assistance of an AI tool based on GPT-4.” |
| T2 | T1 |  |  | GPT + overview (Inside) | utilized the same AI tool but also received a supplementary prompt engineering overview | BCG consultants | 126 | p. 6 ✓ “GPT + overview N 126” | p. 6 ✓ “The third group (“GPT + overview”) utilized the same AI tool but also received a supplementary prompt engineering overview, which increased their familiarity with the AI tool.” |
| T3 | T2 | yes | no_ai_concurrent | Control (Outside) | proceeded without AI support | BCG consultants | 129 | p. 6 ✓ “Control N 129” | p. 6 ✓ “The first group (a control condition) proceeded without AI support.” |
| T4 | T2 |  |  | GPT only (Outside) | assistance of an AI tool based on GPT-4 | BCG consultants | 119 | p. 6 ✓ “GPT only N 119” | p. 6 ✓ “The second group (“GPT only”) had the assistance of an AI tool based on GPT-4.” |
| T5 | T2 |  |  | GPT + overview (Outside) | utilized the same AI tool but also received a supplementary prompt engineering overview | BCG consultants | 125 | p. 6 ✓ “GPT + overview N 125” | p. 6 ✓ “The third group (“GPT + overview”) utilized the same AI tool but also received a supplementary prompt engineering overview, which increased their familiarity with the AI tool.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1_quality | Quality | Score (1-10) | up | performance | rating | productivity_quality | output | Independently evaluated by three human graders on creativity, analytical thinking, writing proficiency, and persuasiveness. | p. 7 ✓ “We subsequently averaged these scores across all questions to derive a composite “quality” score for use in our main analyses.” |
| O1_quality_gpt | Quality (GPT) | Score | up | performance | rating | productivity_quality | output | Evaluated independently by GPT-4. | p. 7 ✓ “As an additional assessment, we utilized GPT-4 to independently score subjects’ responses.” |
| O1_completion | Completion | Percentage | up | performance | completion_share | productivity_time | worker | Percentage of tasks completed by subjects. | p. 9 ✓ “Table 5 presents the results related to the percentage of tasks completed by subjects, this analysis’s dependent variable.” |
| O1_timing | Timing | Seconds | down | performance | duration | productivity_time | worker | Time taken to reach the last question. | p. 11 ✓ “Table 6 uses this Timing variable as the dependent variable. The GPT + overview treatment reduces time spent on the first 17 questions” |
| O2_correctness | Correctness | Binary indicator | up | performance | pass_rate | productivity_quality | output | Binary variable indicating accurate strategic recommendation. | p. 12 ✓ “For this task outside the frontier, our primary evaluation metric is “correctness,” which is represented as a binary variable, where a value of one indicates that subjects provided an accurate recommendation” |
| O2_timing | Timing | Seconds | down | performance | duration | productivity_time | worker | Time spent on the task. | p. 12 ✓ “The dependent variable here is Timing, which represents how long subjects spent on the task calculated in seconds.” |
| O2_coherence | Subjective Coherence Quality | Score (1-10) | up | performance | rating | productivity_quality | output | Assessed by two sets of independent graders on a 1-10 scale based on how well arguments were structured and supported. | p. 13 ✓ “The dependent variable, Subjective coherence quality, captures how well arguments were structured and supported as assessed on a 1–10 scale.” |
| O1_quality_ideas | Quality (Individual Ideas) | Score (1-10) | up | performance | rating | productivity_quality | output | Graders rated the creativity of each individual shoe design idea on a 1 to 10 scale. | p. 14 ✓ “Graders were instructed to rate the creativity of each idea on a scale from 1 to 10, disregarding grammatical and spelling issues.” |
| O1_quality_experts | Quality (Design Experts) | Score (1-10) | up | performance | rating | productivity_quality | output | Graded by independent shoe design experts across all 18 questions. | p. 15 ✓ “We worked with three independent shoe design experts among those who evaluated ideas in Section 5.1 to evaluate responses for all 18 questions.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_quality_gpto_vs_c | T1 | T2 vs C | O1_quality | full sample | experimental task | ai_vs_no_ai | itt | Table 4, Table 10 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality, for full sample, at experimental task | p. 8 ✓ “In column (1) in Table 4 , GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase” |
| E_T1_quality_gpt_vs_c | T1 | T1 vs C | O1_quality | full sample | experimental task | ai_vs_no_ai | itt | Table 4, Table 10 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality, for full sample, at experimental task | p. 8 ✓ “In column (1) in Table 4 , GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase, with GPT only producing a 1.31 (or 29.9%) increase.” |
| E_T1_quality_gpto_vs_gpt | T1 | T2 vs T1 | O1_quality | full sample | experimental task | ai_vs_ai | itt | Table 4 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality, for full sample, at experimental task | p. 9 ✓ “The bottom of Table 4 displays a p-value that tests whether the effects of receiving GPT + overview were equivalent to those of being assigned to GPT only” |
| E_T1_quality_gpt_gpto_vs_c | T1 | T2 vs C | O1_quality_gpt | full sample | experimental task | ai_vs_no_ai | itt | Table 4 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (GPT), for full sample, at experimental task | p. 8 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment” |
| E_T1_quality_gpt_gpt_vs_c | T1 | T1 vs C | O1_quality_gpt | full sample | experimental task | ai_vs_no_ai | itt | Table 4 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (GPT), for full sample, at experimental task | p. 8 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment and 1.22 above the control group for the GPT-only treatment” |
| E_T1_quality_gpt_gpto_vs_gpt | T1 | T2 vs T1 | O1_quality_gpt | full sample | experimental task | ai_vs_ai | itt | Table 4 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (GPT), for full sample, at experimental task | p. 9 ✓ “The bottom of Table 4 displays a p-value that tests whether the effects of receiving GPT + overview were equivalent to those of being assigned to GPT only” |
| E_T1_comp_gpto_vs_c | T1 | T2 vs C | O1_completion | full sample | experimental task | ai_vs_no_ai | itt | Table 5, Table 10 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Completion, for full sample, at experimental task | p. 9 ✓ “Across columns (1), (2), and (3) in Table 5 , the two treatment conditions (GPT + overview and GPT) only demonstrate a positive effect on task completion.” |
| E_T1_comp_gpt_vs_c | T1 | T1 vs C | O1_completion | full sample | experimental task | ai_vs_no_ai | itt | Table 5, Table 10 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Completion, for full sample, at experimental task | p. 9 ✓ “Across columns (1), (2), and (3) in Table 5 , the two treatment conditions (GPT + overview and GPT) only demonstrate a positive effect on task completion.” |
| E_T1_comp_gpto_vs_gpt | T1 | T2 vs T1 | O1_completion | full sample | experimental task | ai_vs_ai | itt | Table 5 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Completion, for full sample, at experimental task | p. 9 ✓ “Notably, directly comparing the two AI treatments reveals that the difference in their impacts is not statistically significant.” |
| E_T1_time_gpto_vs_c | T1 | T2 vs C | O1_timing | full sample | experimental task | ai_vs_no_ai | itt | Table 6, Table 10 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Timing, for full sample, at experimental task | p. 11 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds (18.8 minutes or 22.5% faster than the control)” |
| E_T1_time_gpt_vs_c | T1 | T1 vs C | O1_timing | full sample | experimental task | ai_vs_no_ai | itt | Table 6, Table 10 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Timing, for full sample, at experimental task | p. 11 ✓ “and the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds (23.1 minutes or 27.6% faster than the control).” |
| E_T1_time_gpto_vs_gpt | T1 | T2 vs T1 | O1_timing | full sample | experimental task | ai_vs_ai | itt | Table 6 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Timing, for full sample, at experimental task | p. 11 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E_T2_corr_gpto_vs_c | T2 | T5 vs T3 | O2_correctness | full sample | experimental task | ai_vs_no_ai | itt | Table 7, Table 10 | In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Correctness, for full sample, at experimental task | p. 12 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease” |
| E_T2_corr_gpt_vs_c | T2 | T4 vs T3 | O2_correctness | full sample | experimental task | ai_vs_no_ai | itt | Table 7, Table 10 | In Outside the frontier, GPT only (Outside) versus Control (Outside) on Correctness, for full sample, at experimental task | p. 12 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease” |
| E_T2_corr_gpto_vs_gpt | T2 | T5 vs T4 | O2_correctness | full sample | experimental task | ai_vs_ai | itt | Table 7 | In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Correctness, for full sample, at experimental task | p. 12 ✓ “When directly comparing the two treatments, the difference in their impacts is statistically significant at the 10% level across specifications.” |
| E_T2_time_gpto_vs_c | T2 | T5 vs T3 | O2_timing | full sample | experimental task | ai_vs_no_ai | itt | Table 8, Table 10 | In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Timing, for full sample, at experimental task | p. 12 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent: more than 11 minutes less for GPT + overview” |
| E_T2_time_gpt_vs_c | T2 | T4 vs T3 | O2_timing | full sample | experimental task | ai_vs_no_ai | itt | Table 8, Table 10 | In Outside the frontier, GPT only (Outside) versus Control (Outside) on Timing, for full sample, at experimental task | p. 12 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent: more than 11 minutes less for GPT + overview... and more than 6 minutes less for GPT only” |
| E_T2_time_gpto_vs_gpt | T2 | T5 vs T4 | O2_timing | full sample | experimental task | ai_vs_ai | itt | Table 8 | In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Timing, for full sample, at experimental task | p. 13 ✓ “coefficients reveals that GPT + overview recorded a more substantial—and statistically significant—decrease in time spent compared with the GPT-only group” |
| E_T2_coh_gpto_vs_c | T2 | T5 vs T3 | O2_coherence | full sample | experimental task | ai_vs_no_ai | itt | Table 9, Table 10 | In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for full sample, at experimental task | p. 13 ✓ “Column (1) in Table 9 shows that the treatment GPT + overview leads to a 1.47-point-greater score (a 25.1% increase over the control mean)” |
| E_T2_coh_gpt_vs_c | T2 | T4 vs T3 | O2_coherence | full sample | experimental task | ai_vs_no_ai | itt | Table 9, Table 10 | In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for full sample, at experimental task | p. 13 ✓ “Column (1) in Table 9 shows that the treatment GPT + overview leads to a 1.47-point-greater score... with GPT only increasing the score by 1.05 points” |
| E_T2_coh_gpto_vs_gpt | T2 | T5 vs T4 | O2_coherence | full sample | experimental task | ai_vs_ai | itt | Table 9 | In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for full sample, at experimental task | p. 14 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E_T2_coh_inc_gpto_vs_c | T2 | T5 vs T3 | O2_coherence | incorrect answers | experimental task | ai_vs_no_ai | itt | Table 9 | In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for incorrect answers, at experimental task | p. 13 ✓ “Column (3) in Table 9 repeats the specification in column (2) in Table 9 for the subset of participants with incorrect answers” |
| E_T2_coh_inc_gpt_vs_c | T2 | T4 vs T3 | O2_coherence | incorrect answers | experimental task | ai_vs_no_ai | itt | Table 9 | In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for incorrect answers, at experimental task | p. 13 ✓ “Column (3) in Table 9 repeats the specification in column (2) in Table 9 for the subset of participants with incorrect answers” |
| E_T2_coh_inc_gpto_vs_gpt | T2 | T5 vs T4 | O2_coherence | incorrect answers | experimental task | ai_vs_ai | itt | Table 9 | In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for incorrect answers, at experimental task | p. 14 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E_T2_coh_cor_gpto_vs_c | T2 | T5 vs T3 | O2_coherence | correct answers | experimental task | ai_vs_no_ai | itt | Table 9 | In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for correct answers, at experimental task | p. 13 ✓ “and column (4) in Table 9 does the same for those with correct answers. In both instances, the effects of using AI are positive.” |
| E_T2_coh_cor_gpt_vs_c | T2 | T4 vs T3 | O2_coherence | correct answers | experimental task | ai_vs_no_ai | itt | Table 9 | In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for correct answers, at experimental task | p. 13 ✓ “and column (4) in Table 9 does the same for those with correct answers. In both instances, the effects of using AI are positive.” |
| E_T2_coh_cor_gpto_vs_gpt | T2 | T5 vs T4 | O2_coherence | correct answers | experimental task | ai_vs_ai | itt | Table 9 | In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for correct answers, at experimental task | p. 14 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E_T1_ideas_gpto_vs_c | T1 | T2 vs C | O1_quality_ideas | full sample | experimental task | ai_vs_no_ai | itt | Table 11 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (Individual Ideas), for full sample, at experimental task | p. 15 ✓ “In column (1) in Table 11 , the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively” |
| E_T1_ideas_gpt_vs_c | T1 | T1 vs C | O1_quality_ideas | full sample | experimental task | ai_vs_no_ai | itt | Table 11 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (Individual Ideas), for full sample, at experimental task | p. 15 ✓ “In column (1) in Table 11 , the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively” |
| E_T1_ideas_gpto_vs_gpt | T1 | T2 vs T1 | O1_quality_ideas | full sample | experimental task | ai_vs_ai | itt | Table 11 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (Individual Ideas), for full sample, at experimental task | p. 15 ✓ “As with the original analysis, the GPT + overview treatment exhibits a more pronounced positive effect than GPT only, although this difference is not statistically significant” |
| E_T1_exp_gpto_vs_c | T1 | T2 vs C | O1_quality_experts | full sample | experimental task | ai_vs_no_ai | itt | Table 12 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (Design Experts), for full sample, at experimental task | p. 16 ✓ “Across all specifications, both the GPT + overview and GPT-only treatments show a significant and substantial improvement in the quality of work produced by participants.” |
| E_T1_exp_gpt_vs_c | T1 | T1 vs C | O1_quality_experts | full sample | experimental task | ai_vs_no_ai | itt | Table 12 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (Design Experts), for full sample, at experimental task | p. 16 ✓ “Across all specifications, both the GPT + overview and GPT-only treatments show a significant and substantial improvement in the quality of work produced by participants.” |
| E_T1_exp_gpto_vs_gpt | T1 | T2 vs T1 | O1_quality_experts | full sample | experimental task | ai_vs_ai | itt | Table 12 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (Design Experts), for full sample, at experimental task | p. 16 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |

## b. The exhibits as printed

### Table 1 (p. 6) — Summary Statistics by Demographics and Experimental Conditions

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Inside the frontier**

**Panel A: Inside the frontier**
| Variable | GPT + overview N | GPT + overview Mean | GPT + overview SD | GPT only N | GPT only Mean | GPT only SD | Control N | Control Mean | Control SD | p-values (A  B, A  C, B  C) |
|---|---|---|---|---|---|---|---|---|---|---|
| Female | 126 | 0.27 | 0.45 | 129 | 0.34 | 0.48 | 130 | 0.34 | 0.48 | 0.22, 0.23, 0.96 |
| English | 126 | 0.57 | 0.50 | 129 | 0.57 | 0.50 | 130 | 0.58 | 0.49 | 0.93, 0.83, 0.76 |
| Tenure | 126 | 0.56 | 0.50 | 129 | 0.53 | 0.50 | 130 | 0.52 | 0.50 | 0.56, 0.44, 0.85 |
| Location | 126 | 0.33 | 0.47 | 129 | 0.32 | 0.47 | 130 | 0.32 | 0.47 | 0.90, 0.86, 0.97 |
| Tech Openness | 126 | 0.59 | 0.49 | 129 | 0.65 | 0.48 | 130 | 0.61 | 0.49 | 0.30, 0.74, 0.47 |

**Panel Panel B: Outside the frontier**

**Panel B: Outside the frontier**
| Variable | GPT + overview N | GPT + overview Mean | GPT + overview SD | GPT only N | GPT only Mean | GPT only SD | Control N | Control Mean | Control SD | p-values (A  B, A  C, B  C) |
|---|---|---|---|---|---|---|---|---|---|---|
| Female | 125 | 0.35 | 0.48 | 118 | 0.33 | 0.47 | 129 | 0.32 | 0.47 | 0.73, 0.57, 0.83 |
| English | 125 | 0.57 | 0.50 | 118 | 0.59 | 0.49 | 129 | 0.54 | 0.50 | 0.69, 0.69, 0.42 |
| Tenure | 125 | 0.56 | 0.50 | 118 | 0.50 | 0.50 | 129 | 0.55 | 0.50 | 0.35, 0.88, 0.43 |
| Location | 125 | 0.29 | 0.45 | 118 | 0.31 | 0.46 | 129 | 0.33 | 0.47 | 0.77, 0.52, 0.73 |
| Tech Openness | 125 | 0.57 | 0.50 | 118 | 0.64 | 0.48 | 129 | 0.63 | 0.49 | 0.28, 0.33, 0.90 |

**Panel Panel C: Inside  outside; p-values**

**Panel C: Inside  outside; p-values**
| Variable | p-value 1 | p-value 2 | p-value 3 |
|---|---|---|---|
| Female | 0.16 | 0.86 | 0.72 |
| English | 0.96 | 0.67 | 0.50 |
| Tenure | 0.96 | 0.67 | 0.57 |
| Location | 0.52 | 0.83 | 0.86 |
| Tech Openness | 0.76 | 0.80 | 0.74 |

*Notes:* This table provides a breakdown of demographic characteristics for subjects across conditions. For each category, we report total sample size (N), mean values, and standard deviations (SDs) to detail the distribution and variability of the data. All p-values are from two-sided t-tests of equality of means. None are significant at the 5% level.

### Table 2 (p. 6) — Summary Statistics—Performance

Cells found on the page: 54/54 (table_cells).

**Panel Inside the frontier: Performance**

**Inside the frontier: Performance**
| Variable | GPT + overview N | GPT + overview Mean | GPT + overview SD | GPT only N | GPT only Mean | GPT only SD | Control N | Control Mean | Control SD |
|---|---|---|---|---|---|---|---|---|---|
| Quality | 126 | 5.86 | 0.52 | 129 | 5.68 | 0.61 | 130 | 4.38 | 0.45 |
| Completion | 126 | 0.93 | 0.15 | 129 | 0.91 | 0.16 | 130 | 0.82 | 0.17 |
| Timing | 126 | 3,894 | 1,281 | 129 | 3,635 | 1,494 | 130 | 5,023 | 827 |

**Panel Outside the frontier: Performance**

**Outside the frontier: Performance**
| Variable | GPT + overview N | GPT + overview Mean | GPT + overview SD | GPT only N | GPT only Mean | GPT only SD | Control N | Control Mean | Control SD |
|---|---|---|---|---|---|---|---|---|---|
| Correctness | 125 | 0.60 | 0.49 | 119 | 0.71 | 0.46 | 129 | 0.84 | 0.36 |
| Timing | 125 | 1,571 | 920 | 119 | 1,853 | 995 | 129 | 2,260 | 917 |
| Subjective coherence quality | 125 | 7.33 | 1.62 | 118 | 6.90 | 2.34 | 129 | 5.86 | 2.20 |

*Notes:* This table provides a breakdown of experimental performance metrics for subjects across conditions. For each category, we report total sample size (N), mean values, and standard deviations (SDs) to detail the distribution and variability of the data.

### Table 3 (p. 7) — Most Frequently Reported Majors—Bachelor’s Degree

Cells found on the page: 28/28 (table_cells).

| Major | Count | Subjects, % |
|---|---|---|
| Economics | 104 | 14.10 |
| Finance | 42 | 5.70 |
| Mechanical engineering | 41 | 5.60 |
| Business administration | 41 | 5.60 |
| Chemical engineering | 31 | 4.20 |
| Business | 23 | 3.10 |
| Engineering | 17 | 2.30 |
| Industrial engineering | 17 | 2.30 |
| Civil engineering | 15 | 2.00 |
| Political science | 14 | 1.90 |
| Computer science | 12 | 1.60 |
| Politics | 11 | 1.50 |
| Chemistry | 11 | 1.50 |
| Mathematics | 10 | 1.40 |

*Notes:* This table presents the distribution of the most frequently reported majors among our subjects’ bachelor’s degrees. The majors are listed in descending order of prevalence, with the count and percentage of subjects for each major provided. The percentages reflect the proportions of subjects within our study sample who reported each major as their field of study during their undergraduate education.

### Table 4 (p. 9) — Inside the Frontier—Quality

Cells found on the page: 60/60 (table_cells).

| Variable | (1) Quality | (2) Quality | (3) Quality | (4) Quality (GPT) |
|---|---|---|---|---|
| GPT + overview | 1.482*** | 1.490*** | 1.506*** | 1.349*** |
| GPT + overview (SE) | (0.061) | (0.057) | (0.061) | (0.058) |
| GPT only | 1.307*** | 1.329*** | 1.337*** | 1.216*** |
| GPT only (SE) | (0.067) | (0.065) | (0.065) | (0.059) |
| Assessment |  | 0.174*** | 0.171*** |  |
| Assessment (SE) |  | (0.058) | (0.060) |  |
| Assessment (GPT) |  |  |  | 0.167** |
| Assessment (GPT) (SE) |  |  |  | (0.070) |
| Female |  | 0.153*** | 0.156*** | 0.042 |
| Female (SE) |  | (0.057) | (0.057) | (0.049) |
| English Native |  | 0.066 | 0.070 | 0.097* |
| English Native (SE) |  | (0.061) | (0.063) | (0.055) |
| Low Tenure |  | 0.045 | 0.045 | 0.018 |
| Low Tenure (SE) |  | (0.052) | (0.054) | (0.048) |
| Location |  | 0.029 | 0.029 | 0.050 |
| Location (SE) |  | (0.067) | (0.069) | (0.061) |
| Tech Openness |  | 0.068 | 0.067 | 0.065 |
| Tech Openness (SE) |  | (0.056) | (0.063) | (0.058) |
| AI-exposure controls |  |  | Yes | Yes |
| R2 | 0.610 | 0.642 | 0.646 | 0.639 |
| GPT  GPT + overview | 0.014 | 0.025 | 0.021 | 0.049 |
| Control mean | 4.375 | 4.375 | 4.375 | 7.098 |
| Observations | 385 | 385 | 385 | 385 |

*Notes:* This table examines the effects of introducing GPT-4 on the quality of the responses for the experimental task inside the frontier. Each column displays the results of a distinct linear regression model. Columns (1)–(3) have the average response quality as their dependent variable; each response was independently graded by three human evaluators. In contrast, column (4) uses the average response quality in the experimental task as determined by GPT. Columns (2) and (3) incorporate the average response quality from the assessment task as graded by human evaluators, whereas column (4) utilizes the GPT-evaluated metric. Columns (3) and (4) add seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:1 0; **p < 0:0 5; ***p < 0:01.

### Table 5 (p. 10) — Inside the Frontier—Completion

Cells found on the page: 51/51 (table_cells).

| Variable | (1) Percentage Completion | (2) Percentage Completion | (3) Percentage Completion |
|---|---|---|---|
| GPT + overview | 0.111*** | 0.109*** | 0.105*** |
| GPT + overview (SE) | (0.020) | (0.020) | (0.020) |
| GPT only | 0.090*** | 0.088*** | 0.082*** |
| GPT only (SE) | (0.021) | (0.021) | (0.018) |
| Assessment |  | 0.007 | 0.006 |
| Assessment (SE) |  | (0.013) | (0.011) |
| Female |  | 0.001 | 0.014 |
| Female (SE) |  | (0.018) | (0.016) |
| English Native |  | 0.014 | 0.003 |
| English Native (SE) |  | (0.020) | (0.019) |
| Low Tenure |  | 0.025 | 0.025* |
| Low Tenure (SE) |  | (0.017) | (0.015) |
| Location |  | 0.021 | 0.004 |
| Location (SE) |  | (0.020) | (0.018) |
| Tech Openness |  | 0.017 | 0.009 |
| Tech Openness (SE) |  | (0.017) | (0.017) |
| Percentage Completion (Assess) |  |  | 0.367*** |
| Percentage Completion (Assess) (SE) |  |  | (0.052) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.083 | 0.100 | 0.303 |
| GPT  GPT + overview | 0.282 | 0.265 | 0.216 |
| Control mean | 0.824 | 0.824 | 0.824 |
| Observations | 385 | 385 | 385 |

*Notes:* This table examines the effects of introducing GPT-4 on the subject’s task completion for the experimental task inside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is the percentage of subtasks (of 18) that subjects successfully completed. Columns (2) and (3) use the average response quality in the assessment task as evaluated by two human graders as a control. Column (3) additionally includes the percentage of completed questions in the assessment task and seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:10; ***p < 0:01.

### Table 6 (p. 11) — Inside the Frontier—Timing

Cells found on the page: 51/51 (table_cells).

| Variable | (1) Timing | (2) Timing | (3) Timing |
|---|---|---|---|
| GPT + overview | 1,129.143*** | 1,105.622*** | 1,094.640*** |
| GPT + overview (SE) | (135.181) | (136.614) | (129.681) |
| GPT only | 1,388.415*** | 1,356.364*** | 1,351.998*** |
| GPT only (SE) | (150.204) | (152.252) | (138.056) |
| Assessment |  | 159.955* | 0.376 |
| Assessment (SE) |  | (88.270) | (81.973) |
| Female |  | 53.466 | 4.081 |
| Female (SE) |  | (141.422) | (134.884) |
| English Native |  | 70.594 | 144.690 |
| English Native (SE) |  | (147.939) | (143.001) |
| Low Tenure |  | 89.041 | 18.741 |
| Low Tenure (SE) |  | (128.835) | (117.147) |
| Location |  | 45.125 | 12.766 |
| Location (SE) |  | (151.060) | (144.315) |
| Tech Openness |  | 45.955 | 96.996 |
| Tech Openness (SE) |  | (132.155) | (132.153) |
| Timing (Assessment) |  |  | 1.474*** |
| Timing (Assessment) (SE) |  |  | (0.183) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.196 | 0.206 | 0.345 |
| GPT  GPT + overview | 0.137 | 0.155 | 0.124 |
| Control mean | 5,023 | 5,023 | 5,023 |
| Observations | 385 | 385 | 385 |

*Notes:* This table examines the effects of introducing GPT-4 on timing the experimental task inside the frontier. The dependent variable represents the total number of seconds that subjects took to reach the final question (question 18). Each column displays the results of a distinct linear regression model. Columns (2) and (3) use the average response quality in the assessment task as evaluated by two human graders as a control. Column (3) additionally includes the timing necessary to reach the last question in the assessment task as well as seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:1 0; ***p < 0:0 1.

### Table 7 (p. 12) — Outside the Frontier—Correctness

Cells found on the page: 49/49 (table_cells).

| Variable | (1) Correctness | (2) Correctness | (3) Correctness |
|---|---|---|---|
| GPT + overview | 0.245*** | 0.245*** | 0.248*** |
| GPT + overview (SE) | (0.054) | (0.054) | (0.054) |
| GPT only | 0.139*** | 0.145*** | 0.145*** |
| GPT only (SE) | (0.053) | (0.052) | (0.053) |
| Assessment |  | 0.109** | 0.117** |
| Assessment (SE) |  | (0.046) | (0.047) |
| Female |  | 0.063 | 0.073 |
| Female (SE) |  | (0.050) | (0.053) |
| English Native |  | 0.096** | 0.097** |
| English Native (SE) |  | (0.046) | (0.048) |
| Low Tenure |  | 0.118*** | 0.118** |
| Low Tenure (SE) |  | (0.045) | (0.046) |
| Location |  | 0.098* | 0.104* |
| Location (SE) |  | (0.052) | (0.053) |
| Tech Openness |  | 0.012 | 0.016 |
| Tech Openness (SE) |  | (0.050) | (0.052) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.051 | 0.099 | 0.109 |
| GPT  GPT + overview | 0.082 | 0.095 | 0.088 |
| Control mean | 0.844 | 0.844 | 0.844 |
| Observations | 373 | 373 | 373 |

*Notes:* This table examines the effects of introducing GPT-4 on the correctness of the responses for the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is a binary indicator for whether the subject provided the correct strategic recommendation (1  correct, 0  incorrect). Columns (2) and (3) include a binary correctness metric from the assessment task as graded by human evaluators and a set of controls. Column (3) additionally includes seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:1 0; **p < 0:0 5; ***p < 0:01.

### Table 8 (p. 13) — Outside the Frontier—Timing

Cells found on the page: 49/49 (table_cells).

| Variable | (1) Timing | (2) Timing | (3) Timing |
|---|---|---|---|
| GPT + overview | 689.191*** | 671.526*** | 677.139*** |
| GPT + overview (SE) | (115.266) | (94.987) | (96.131) |
| GPT only | 407.329*** | 279.837*** | 287.775*** |
| GPT only (SE) | (121.833) | (95.751) | (97.945) |
| Assessment Timing |  | 0.681*** | 0.681*** |
| Assessment Timing (SE) |  | (0.046) | (0.046) |
| Female |  | 18.777 | 5.163 |
| Female (SE) |  | (87.671) | (90.485) |
| English Native |  | 114.277 | 118.673 |
| English Native (SE) |  | (85.932) | (90.779) |
| Low Tenure |  | 82.151 | 86.135 |
| Low Tenure (SE) |  | (81.736) | (83.910) |
| Location |  | 57.024 | 48.935 |
| Location (SE) |  | (95.524) | (97.050) |
| Tech Openness |  | 34.603 | 65.572 |
| Tech Openness (SE) |  | (85.090) | (89.744) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.085 | 0.407 | 0.414 |
| GPT  GPT + overview | 0.022 | 0.000 | 0.000 |
| Control mean | 2,260 | 2,260 | 2,260 |
| Observations | 373 | 373 | 373 |

*Notes:* This table examines the effects of introducing GPT-4 on the time that subjects spent completing the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is Timing, which is defined as the number of seconds that subjects spent on the task before submission. Columns (2) and (3) include the timing of the assessment task and a set of controls. Column (3) additionally includes seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. ***p < 0:0 1.

### Table 9 (p. 14) — Outside the Frontier—Subjective Coherence Quality

Cells found on the page: 60/60 (table_cells).

| Variable | (1) Subjective Coherence Quality | (2) Subjective Coherence Quality | (3) Subjective Coherence Quality | (4) Subjective Coherence Quality |
|---|---|---|---|---|
| GPT + overview | 1.475*** | 1.330*** | 1.448** | 1.493*** |
| GPT + overview (SE) | (0.242) | (0.229) | (0.718) | (0.248) |
| GPT only | 1.046*** | 0.926*** | 1.777** | 0.724** |
| GPT only (SE) | (0.289) | (0.263) | (0.805) | (0.285) |
| Assessment—Subjective Coherence Quality |  | 0.370*** | 0.337*** | 0.401*** |
| Assessment—Subjective Coherence Quality (SE) |  | (0.053) | (0.125) | (0.056) |
| Female |  | 0.437* | 0.884 | 0.224 |
| Female (SE) |  | (0.238) | (0.569) | (0.255) |
| English Native |  | 0.102 | 0.655 | 0.223 |
| English Native (SE) |  | (0.218) | (0.534) | (0.238) |
| Low Tenure |  | 0.038 | 0.610 | 0.229 |
| Low Tenure (SE) |  | (0.211) | (0.556) | (0.218) |
| Location |  | 0.297 | 0.009 | 0.465* |
| Location (SE) |  | (0.231) | (0.515) | (0.245) |
| Tech Openness |  | 0.219 | 0.150 | 0.344 |
| Tech Openness (SE) |  | (0.220) | (0.508) | (0.229) |
| AI-exposure controls |  | Yes | Yes | Yes |
| R2 | 0.085 | 0.246 | 0.222 | 0.328 |
| GPT  GPT + overview | 0.098 | 0.103 | 0.531 | 0.007 |
| Control mean | 5.856 | 5.856 | 5.325 | 5.954 |
| Observations | 372 | 372 | 105 | 267 |

*Notes:* This table examines the effects of introducing GPT-4 on the subjective coherence quality of the recommendations provided in the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is Subjective Coherence Quality, which is measured on a 1–10 scale. Column (2) includes the Subjective Coherence Quality of the assessment task, a set of controls, and seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. Columns (3) and (4) run the same regression as column (2) using different samples. Column (3) takes into account only subjects who provided an incorrect response to the experimental task. Column (4) takes into account only those who provided a correct response. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:1 0; **p < 0:05; ***p < 0:01.

### Table 10 (p. 15) — Test Statistics and Effect Sizes—Treatments vs. Control

Cells found on the page: 48/48 (table_cells).

**Panel Panel A: GPT only vs. control group**

**Panel A: GPT only vs. control group**
| Variable | Treatment effect | Test statistic Name | Test statistic Value | p-value | Effect size Name | Effect size Value |
|---|---|---|---|---|---|---|
| Inside the frontier |  |  |  |  |  |  |
| Quality | 1.307 | MWU | 15,674 | <0.000 | Rank biserial | 0.869 |
| Completion | 0.090 | t-test | 4.349 | <0.000 | Cohen d | 0.528 |
| Timing | 1,388.415 | t-test | 9.244 | <0.000 | Cohen d | 1.679 |
| Outside the frontier |  |  |  |  |  |  |
| Correctness | 0.139 | Chi squared | 9.481 | 0.002 | Cohen h | 0.337 |
| Timing | 407.329 | t-test | 3.343 | 0.001 | Cohen d | 0.444 |
| Subjective Coherence Quality | 1.046 | MWU | 10,021 | <0.000 | Rank biserial | 0.317 |

**Panel Panel B: GPT + overview vs. control group**

**Panel B: GPT + overview vs. control group**
| Variable | Treatment effect | Test statistic Name | Test statistic Value | p-value | Effect size Name | Effect size Value |
|---|---|---|---|---|---|---|
| Inside the frontier |  |  |  |  |  |  |
| Quality | 1.483 | MWU | 16,079 | <0.000 | Rank biserial | 0.963 |
| Completion | 0.111 | t-test | 5.583 | <0.000 | Cohen d | 0.651 |
| Timing | 1,129.143 | t-test | 8.352 | <0.000 | Cohen d | 1.365 |
| Outside the frontier |  |  |  |  |  |  |
| Correctness | 0.245 | Chi squared | 17.874 | <0.000 | Cohen h | 0.560 |
| Timing | 689.191 | t-test | 5.980 | <0.000 | Cohen d | 0.752 |
| Subjective Coherence Quality | 1.475 | MWU | 11,400 | <0.000 | Rank biserial | 0.414 |

*Notes:* This table shows test statistics and effect sizes for the treated conditions with respect to the control group. For rows with an ordinal outcome variable, a Mann–Whitney U test (MWU) is used for the test statistic, and rank biserial is used for the effect size. For rows with a binary outcome variable, a chi-squared test is used for the test statistic, and Cohen h is used for the effect size. All other rows use t-tests and Cohen d.

### Table 11 (p. 16) — Inside the Frontier—Quality (Individual Ideas)

Cells found on the page: 49/49 (table_cells).

| Variable | (1) Quality | (2) Quality | (3) Quality |
|---|---|---|---|
| GPT + overview | 0.566*** | 0.584*** | 0.581*** |
| GPT + overview (SE) | (0.143) | (0.138) | (0.131) |
| GPT only | 0.471*** | 0.491*** | 0.483*** |
| GPT only (SE) | (0.077) | (0.073) | (0.073) |
| Assessment |  | 0.075*** | 0.081*** |
| Assessment (SE) |  | (0.024) | (0.023) |
| Female |  | 0.002 | 0.020 |
| Female (SE) |  | (0.067) | (0.069) |
| English Native |  | 0.007 | 0.007 |
| English Native (SE) |  | (0.058) | (0.060) |
| Low Tenure |  | 0.175*** | 0.177*** |
| Low Tenure (SE) |  | (0.036) | (0.036) |
| Location |  | 0.049 | 0.042 |
| Location (SE) |  | (0.065) | (0.065) |
| Tech Openness |  | 0.073** | 0.001 |
| Tech Openness (SE) |  | (0.031) | (0.037) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.015 | 0.018 | 0.019 |
| GPT  GPT + overview | 0.290 | 0.302 | 0.216 |
| Control mean | 4.043 | 4.043 | 4.043 |
| Observations | 15,404 | 15,404 | 15,404 |

*Notes:* This table reports results for the inside-the-frontier quality outcome using only responses to question 1. The dependent variable is overall quality of the idea measured on a standardized scale and evaluated by human graders. Each column displays the results of a distinct linear regression model. Columns (2) and (3) incorporate the average response quality from the assessment task and a set of controls. Column (3) includes seven presurvey AI-exposure controls. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. **p < 0:05; ***p < 0:01.

### Table 12 (p. 16) — Inside the Frontier—Quality (Design Experts)

Cells found on the page: 49/49 (table_cells).

| Variable | (1) Quality | (2) Quality | (3) Quality |
|---|---|---|---|
| GPT + overview | 1.748*** | 1.753*** | 1.775*** |
| GPT + overview (SE) | (0.067) | (0.063) | (0.066) |
| GPT only | 1.613*** | 1.616*** | 1.629*** |
| GPT only (SE) | (0.072) | (0.071) | (0.071) |
| Assessment |  | 0.182** | 0.175** |
| Assessment (SE) |  | (0.079) | (0.081) |
| Female |  | 0.121* | 0.130** |
| Female (SE) |  | (0.063) | (0.064) |
| English Native |  | 0.103 | 0.113 |
| English Native (SE) |  | (0.068) | (0.071) |
| Low Tenure |  | 0.039 | 0.038 |
| Low Tenure (SE) |  | (0.057) | (0.058) |
| Location |  | 0.054 | 0.050 |
| Location (SE) |  | (0.073) | (0.075) |
| Tech Openness |  | 0.078 | 0.074 |
| Tech Openness (SE) |  | (0.060) | (0.067) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.663 | 0.685 | 0.690 |
| GPT  GPT + overview | 0.070 | 0.060 | 0.049 |
| Control mean | 4.498 | 4.498 | 4.498 |
| Observations | 385 | 385 | 385 |

*Notes:* This table replicates the inside-the-frontier quality analysis using evaluations provided by a new set of design expert graders. The dependent variable is overall quality measured on a standardized scale. The specifications parallel those in the main inside-the-frontier quality analysis. Robust standard errors are reported in parentheses. *p < 0:1 0; **p < 0:0 5; ***p < 0:01.

### Figure 1 (p. 3) — The Jagged AI Frontier

A stylized conceptual representation of the jagged technological frontier of AI, distinguishing tasks that AI performs well from those it struggles with based on perceived difficulty.

### Figure 2 (p. 8) — Experimental Structure

An illustration of the experimental design, detailing the baseline task flow leading into random assignment across control and two treatment conditions for tasks inside and outside the AI capability frontier.

### Figure 3 (p. 9) — Inside the Frontier—Performance Distribution

Density curves depicting the full distribution of subjective performance scores evaluated by human graders across the three experimental groups inside the frontier task.

### Figure 4 (p. 10) — Inside the Frontier—Bottom-Half Skills and Top-Half Skills

Bar charts displaying comparative performance improvements between the assessment and experimental tasks for subjects categorized by skill tiers.

### Figure 5 (p. 12) — Outside the Frontier—Performance

A visualization capturing correctness percentages across the control and both AI treatment groups for tasks situated outside the frontier.

### Figure 6 (p. 15) — Outside the Frontier—Subjective Coherence Quality

Bar charts reflecting average subjective coherence scores, separated by correct versus incorrect solutions on the outside-the-frontier problem for treatment and control conditions.

### Figure 7 (p. 17) — Summary—Effect Sizes

Scatter plots illustrating the percentage change treatment effect magnitudes for varying outcome metrics mapped inside and outside the capability frontier.

### Numbers stated in the text

- p. 4 ✓ “BCG is a premier global management consulting firm, admitting only around 1% of applicants (Vlamis et al. 2024 ).” — acceptance rate of BCG
- p. 5 ✓ “The study included 758 BCG consultants (~7% of their individual-contributor consulting workforce) performing knowledge work.” — study sample size
- p. 5 ✓ “Approximately half of the participants (385 subjects) tackled a series of tasks that prompted them to conceptualize and develop new products, focusing on aspects such as creativity, analytical skills, persuasiveness, and writing.” — sample size for inside the frontier task
- p. 5 ✓ “The other half (373 subjects) engaged in business problem-solving tasks using quantitative data, customer and company interviews, and a persuasive writing component.” — sample size for outside the frontier task
- p. 7 ✓ “The bottom 5% of performers forfeited this recognition, whereas the top 20% received additional acknowledgment to their supervisors noting their exceptional performance, potentially further impacting bonus calculations and advancement prospects.” — performance-based incentives
- p. 7 ✓ “Participants responded to a total of 18 tasks (or as many as they could within the given time).” — number of tasks in the inside the frontier experiment
- p. 7 ✓ “This gave us 18 dependent variables (one per question).” — number of dependent variables for response quality
- p. 7 ✓ “Each response was independently evaluated by three human graders.” — number of human evaluations per response
- p. 8 ✓ “In column (1) in Table 4 , GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase, with GPT only producing a 1.31 (or 29.9%) increase.” — quality score increase for AI treatments
- p. 8 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment and 1.22 above the control group for the GPT-only treatment, corresponding to 19% and 17.1% improvements in performance, respectively.” — GPT-evaluated quality score improvements
- p. 9 ✓ “On average, these coefficients indicate a 12.2% increase in completion rates.” — average increase in task completion rates
- p. 9 ✓ “The control group completed on average 82% of their tasks; those in the GPT + overview group completed about 93%; and those in the GPT-only group completed about 91%.” — task completion percentages by group
- p. 11 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds (18.8 minutes or 22.5% faster than the control), and the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds (23.1 minutes or 27.6% faster than the control).” — time reduction for completing the first 17 questions
- p. 11 ✓ “Not only did using AI increase the number of subtasks completed by more than 12%, it also enhanced the quality of the responses by an average of 32%.” — overall task completion and quality improvements from AI
- p. 12 ✓ “Subjects in the control group were correct about this exercise about 84.5% of the time, but the AI conditions scored at 60% and 70.6% (an average decrease of 19 percentage points when combining the AI treatment conditions and comparing them with the control condition).” — correctness percentages for the outside the frontier task
- p. 12 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease (24.5% versus 13.9%).” — correctness decrease for AI treatments
- p. 12 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent: more than 11 minutes less for GPT + overview (a 30% decrease in time spent compared with the control mean) and more than 6 minutes less for GPT only (a decrease of 18% in time spent compared with the control mean).” — time spent reduction on the outside the frontier task
- p. 13 ✓ “Column (1) in Table 9 shows that the treatment GPT + overview leads to a 1.47-point-greater score (a 25.1% increase over the control mean), with GPT only increasing the score by 1.05 points (a 17.9% increase over the control mean).” — subjective coherence quality score improvements
- p. 14 ✓ “In total, every shoe design idea received four different evaluations by four graders.” — number of evaluations per shoe design idea
- p. 14 ✓ “First, instead of distributing 18 grades across 18 different questions as in the original “inside-the-frontier” analysis, this approach leverages at least 10 independent grades on just 1 question, thereby limiting the analysis’s scope but preserving its robustness.” — differences in the new grading data
- p. 15 ✓ “In column (1) in Table 11 , the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively, as compared with 33.9% and 29.9% in the main analysis, respectively.” — creativity score improvements compared to main analysis
- p. 16 ✓ “A small number of responses (20 in total or 0.3% of all answers) were graded by only one expert rather than two.” — number of responses evaluated by only one expert
- p. 17 ✓ “Across 18 realistic business tasks—ranging from creative to analytical tasks—AI significantly improved performance and quality for every model specification, increasing speed by more than 25%, performance by more than 30%, and task completion by more than 12%.” — overall performance improvements across inside the frontier tasks
- p. 17 ✓ “However, for a task outside the frontier, subjects using AI were 19 percentage points less likely to produce correct solutions.” — correctness decrease for outside the frontier task

## c. The estimates mapped to the estimands

### E_T1_quality_gpto_vs_c — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_quality_gpto_vs_c_main | main | Table 4, col (1) Quality, row GPT + overview | Linear regression without controls |  | 4.375 |  |  |  |  | 385 | 1.482*** | 1.482 | regression_coefficient | score | 0.061 |  |  | *** |  |  | p. 9 ✓ “GPT + overview \| 1.482*** \| 1.490*** \| 1.506*** \| 1.349***” | p. 8 ✓ “In column (1) in Table 4 , GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase, with GPT only producing a 1.31 (or 29.9%) increase.” |
| E_T1_quality_gpto_vs_c_sup1 | supporting | Table 4, col (2) Quality, row GPT + overview | Linear regression with assessment score and demographic controls |  | 4.375 |  |  |  |  | 385 | 1.490*** | 1.49 | regression_coefficient | score | 0.057 |  |  | *** |  |  | p. 9 ✓ “GPT + overview \| 1.482*** \| 1.490*** \| 1.506*** \| 1.349***” |  |
| E_T1_quality_gpto_vs_c_sup2 | supporting | Table 4, col (3) Quality, row GPT + overview | Linear regression with assessment, demographic, and AI-exposure controls |  | 4.375 |  |  |  |  | 385 | 1.506*** | 1.506 | regression_coefficient | score | 0.061 |  |  | *** |  |  | p. 9 ✓ “GPT + overview \| 1.482*** \| 1.490*** \| 1.506*** \| 1.349***” |  |
| E_T1_quality_gpto_vs_c_rob | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Quality | Mann-Whitney U test |  |  |  |  |  |  |  | 1.483 | 1.483 | mean_difference | score |  |  | 0.0 | <0.000 | MWU = 16,079 |  | p. 15 ✓ “Quality \| 1.483 \| MWU \| 16,079 \| <0.000 \| Rank biserial \| 0.963 \|” |  |

*Why E_T1_quality_gpto_vs_c_main is the main estimate:* Column (1) is explicitly quoted in the text as the primary result for this outcome.

### E_T1_quality_gpt_vs_c — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_quality_gpt_vs_c_main | main | Table 4, col (1) Quality, row GPT only | Linear regression without controls |  | 4.375 |  |  |  |  | 385 | 1.307*** | 1.307 | regression_coefficient | score | 0.067 |  |  | *** |  |  | p. 9 ✓ “GPT only \| 1.307*** \| 1.329*** \| 1.337*** \| 1.216***” | p. 8 ✓ “with GPT only producing a 1.31 (or 29.9%) increase.” |
| E_T1_quality_gpt_vs_c_sup1 | supporting | Table 4, col (2) Quality, row GPT only | Linear regression with assessment score and demographic controls |  | 4.375 |  |  |  |  | 385 | 1.329*** | 1.329 | regression_coefficient | score | 0.065 |  |  | *** |  |  | p. 9 ✓ “GPT only \| 1.307*** \| 1.329*** \| 1.337*** \| 1.216***” |  |
| E_T1_quality_gpt_vs_c_sup2 | supporting | Table 4, col (3) Quality, row GPT only | Linear regression with assessment, demographic, and AI-exposure controls |  | 4.375 |  |  |  |  | 385 | 1.337*** | 1.337 | regression_coefficient | score | 0.065 |  |  | *** |  |  | p. 9 ✓ “GPT only \| 1.307*** \| 1.329*** \| 1.337*** \| 1.216***” |  |
| E_T1_quality_gpt_vs_c_rob | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Quality | Mann-Whitney U test |  |  |  |  |  |  |  | 1.307 | 1.307 | mean_difference | score |  |  | 0.0 | <0.000 | MWU = 15,674 |  | p. 15 ✓ “Quality \| 1.307 \| MWU \| 15,674 \| <0.000 \| Rank biserial \| 0.869 \|” |  |

*Why E_T1_quality_gpt_vs_c_main is the main estimate:* Column (1) is explicitly quoted in the text as the primary result for this outcome.

### E_T1_quality_gpto_vs_gpt — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_quality_gpto_vs_gpt_main | main | Table 4, col (1) Quality, row GPT  GPT + overview | F-test on linear regression without controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.014 | 0.014 |  |  | p. 9 ✓ “GPT  GPT + overview \| 0.014 \| 0.025 \| 0.021 \| 0.049 \|” |  |
| E_T1_quality_gpto_vs_gpt_sup1 | supporting | Table 4, col (2) Quality, row GPT  GPT + overview | F-test on linear regression with assessment and demographics |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.025 | 0.025 |  |  | p. 9 ✓ “GPT  GPT + overview \| 0.014 \| 0.025 \| 0.021 \| 0.049 \|” |  |
| E_T1_quality_gpto_vs_gpt_sup2 | supporting | Table 4, col (3) Quality, row GPT  GPT + overview | F-test on linear regression with full controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.021 | 0.021 |  |  | p. 9 ✓ “GPT  GPT + overview \| 0.014 \| 0.025 \| 0.021 \| 0.049 \|” |  |

*Why E_T1_quality_gpto_vs_gpt_main is the main estimate:* Primary comparison F-test for the baseline specification quoted as statistically significant.

### E_T1_quality_gpt_gpto_vs_c — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (GPT), for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_quality_gpt_gpto_vs_c_main | main | Table 4, col (4) Quality (GPT), row GPT + overview | Linear regression with full controls on GPT evaluated scores |  | 7.098 |  |  |  |  | 385 | 1.349*** | 1.349 | regression_coefficient | score | 0.058 |  |  | *** |  |  | p. 9 ✓ “GPT + overview \| 1.482*** \| 1.490*** \| 1.506*** \| 1.349***” | p. 8 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment...” |

*Why E_T1_quality_gpt_gpto_vs_c_main is the main estimate:* Quoted directly in the text to present alternative automated evaluations.

### E_T1_quality_gpt_gpt_vs_c — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (GPT), for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_quality_gpt_gpt_vs_c_main | main | Table 4, col (4) Quality (GPT), row GPT only | Linear regression with full controls on GPT evaluated scores |  | 7.098 |  |  |  |  | 385 | 1.216*** | 1.216 | regression_coefficient | score | 0.059 |  |  | *** |  |  | p. 9 ✓ “GPT only \| 1.307*** \| 1.329*** \| 1.337*** \| 1.216***” | p. 8 ✓ “...and 1.22 above the control group for the GPT-only treatment...” |

*Why E_T1_quality_gpt_gpt_vs_c_main is the main estimate:* Quoted directly in the text alongside the GPT+overview treatment.

### E_T1_quality_gpt_gpto_vs_gpt — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (GPT), for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_quality_gpt_gpto_vs_gpt_main | main | Table 4, col (4) Quality (GPT), row GPT  GPT + overview | F-test on linear regression for GPT evaluated scores |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.049 | 0.049 |  |  | p. 9 ✓ “GPT  GPT + overview \| 0.014 \| 0.025 \| 0.021 \| 0.049 \|” |  |

*Why E_T1_quality_gpt_gpto_vs_gpt_main is the main estimate:* Main F-test for the automated GPT evaluation scores.

### E_T1_comp_gpto_vs_c — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Completion, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_comp_gpto_vs_c_main | main | Table 5, col (1) Percentage Completion, row GPT + overview | Linear regression without controls |  | 0.824 |  |  |  |  | 385 | 0.111*** | 0.111 | regression_coefficient | proportion | 0.02 |  |  | *** |  |  | p. 10 ✓ “GPT + overview \| 0.111*** \| 0.109*** \| 0.105***” |  |
| E_T1_comp_gpto_vs_c_sup1 | supporting | Table 5, col (2) Percentage Completion, row GPT + overview | Linear regression with assessment and demographic controls |  | 0.824 |  |  |  |  | 385 | 0.109*** | 0.109 | regression_coefficient | proportion | 0.02 |  |  | *** |  |  | p. 10 ✓ “GPT + overview \| 0.111*** \| 0.109*** \| 0.105***” |  |
| E_T1_comp_gpto_vs_c_sup2 | supporting | Table 5, col (3) Percentage Completion, row GPT + overview | Linear regression with full controls |  | 0.824 |  |  |  |  | 385 | 0.105*** | 0.105 | regression_coefficient | proportion | 0.02 |  |  | *** |  |  | p. 10 ✓ “GPT + overview \| 0.111*** \| 0.109*** \| 0.105***” |  |
| E_T1_comp_gpto_vs_c_rob | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Completion | t-test |  |  |  |  |  |  |  | 0.111 | 0.111 | mean_difference | proportion |  |  | 0.0 | <0.000 | t-test = 5.583 |  | p. 15 ✓ “Completion \| 0.111 \| t-test \| 5.583 \| <0.000 \| Cohen d \| 0.651 \|” |  |

*Why E_T1_comp_gpto_vs_c_main is the main estimate:* The baseline specification without controls is the primary result.

### E_T1_comp_gpt_vs_c — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Completion, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_comp_gpt_vs_c_main | main | Table 5, col (1) Percentage Completion, row GPT only | Linear regression without controls |  | 0.824 |  |  |  |  | 385 | 0.090*** | 0.09 | regression_coefficient | proportion | 0.021 |  |  | *** |  |  | p. 10 ✓ “GPT only \| 0.090*** \| 0.088*** \| 0.082***” |  |
| E_T1_comp_gpt_vs_c_sup1 | supporting | Table 5, col (2) Percentage Completion, row GPT only | Linear regression with assessment and demographic controls |  | 0.824 |  |  |  |  | 385 | 0.088*** | 0.088 | regression_coefficient | proportion | 0.021 |  |  | *** |  |  | p. 10 ✓ “GPT only \| 0.090*** \| 0.088*** \| 0.082***” |  |
| E_T1_comp_gpt_vs_c_sup2 | supporting | Table 5, col (3) Percentage Completion, row GPT only | Linear regression with full controls |  | 0.824 |  |  |  |  | 385 | 0.082*** | 0.082 | regression_coefficient | proportion | 0.018 |  |  | *** |  |  | p. 10 ✓ “GPT only \| 0.090*** \| 0.088*** \| 0.082***” |  |
| E_T1_comp_gpt_vs_c_rob | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Completion | t-test |  |  |  |  |  |  |  | 0.090 | 0.09 | mean_difference | proportion |  |  | 0.0 | <0.000 | t-test = 4.349 |  | p. 15 ✓ “Completion \| 0.090 \| t-test \| 4.349 \| <0.000 \| Cohen d \| 0.528 \|” |  |

*Why E_T1_comp_gpt_vs_c_main is the main estimate:* The baseline specification without controls.

### E_T1_comp_gpto_vs_gpt — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Completion, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_comp_gpto_vs_gpt_main | main | Table 5, col (1) Percentage Completion, row GPT  GPT + overview | F-test on linear regression without controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.282 | 0.282 |  |  | p. 10 ✓ “GPT  GPT + overview \| 0.282 \| 0.265 \| 0.216 \|” |  |
| E_T1_comp_gpto_vs_gpt_sup1 | supporting | Table 5, col (2) Percentage Completion, row GPT  GPT + overview | F-test on linear regression with assessment and demographics |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.265 | 0.265 |  |  | p. 10 ✓ “GPT  GPT + overview \| 0.282 \| 0.265 \| 0.216 \|” |  |
| E_T1_comp_gpto_vs_gpt_sup2 | supporting | Table 5, col (3) Percentage Completion, row GPT  GPT + overview | F-test on linear regression with full controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.216 | 0.216 |  |  | p. 10 ✓ “GPT  GPT + overview \| 0.282 \| 0.265 \| 0.216 \|” |  |

*Why E_T1_comp_gpto_vs_gpt_main is the main estimate:* Primary comparison F-test for the baseline specification.

### E_T1_time_gpto_vs_c — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Timing, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_time_gpto_vs_c_main | main | Table 6, col (1) Timing, row GPT + overview | Linear regression without controls |  | 5023.0 |  |  |  |  | 385 | 1,129.143*** | 1129.143 | regression_coefficient | seconds | 135.181 |  |  | *** |  |  | p. 11 ✓ “GPT + overview \| 1,129.143*** \| 1,105.622*** \| 1,094.640***” | p. 11 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds (18.8 minutes or 22.5% faster than the control)...” |
| E_T1_time_gpto_vs_c_sup1 | supporting | Table 6, col (2) Timing, row GPT + overview | Linear regression with assessment and demographic controls |  | 5023.0 |  |  |  |  | 385 | 1,105.622*** | 1105.622 | regression_coefficient | seconds | 136.614 |  |  | *** |  |  | p. 11 ✓ “GPT + overview \| 1,129.143*** \| 1,105.622*** \| 1,094.640***” |  |
| E_T1_time_gpto_vs_c_sup2 | supporting | Table 6, col (3) Timing, row GPT + overview | Linear regression with full controls |  | 5023.0 |  |  |  |  | 385 | 1,094.640*** | 1094.64 | regression_coefficient | seconds | 129.681 |  |  | *** |  |  | p. 11 ✓ “GPT + overview \| 1,129.143*** \| 1,105.622*** \| 1,094.640***” |  |
| E_T1_time_gpto_vs_c_rob | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing | t-test |  |  |  |  |  |  |  | 1,129.143 | 1129.143 | mean_difference | seconds |  |  | 0.0 | <0.000 | t-test = 8.352 |  | p. 15 ✓ “Timing \| 1,129.143 \| t-test \| 8.352 \| <0.000 \| Cohen d \| 1.365 \|” |  |

*Why E_T1_time_gpto_vs_c_main is the main estimate:* Column (1) is explicitly quoted in the text as the main estimate of the time reduction.

### E_T1_time_gpt_vs_c — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Timing, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_time_gpt_vs_c_main | main | Table 6, col (1) Timing, row GPT only | Linear regression without controls |  | 5023.0 |  |  |  |  | 385 | 1,388.415*** | 1388.415 | regression_coefficient | seconds | 150.204 |  |  | *** |  |  | p. 11 ✓ “GPT only \| 1,388.415*** \| 1,356.364*** \| 1,351.998***” | p. 11 ✓ “...and the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds (23.1 minutes or 27.6% faster than the control).” |
| E_T1_time_gpt_vs_c_sup1 | supporting | Table 6, col (2) Timing, row GPT only | Linear regression with assessment and demographic controls |  | 5023.0 |  |  |  |  | 385 | 1,356.364*** | 1356.364 | regression_coefficient | seconds | 152.252 |  |  | *** |  |  | p. 11 ✓ “GPT only \| 1,388.415*** \| 1,356.364*** \| 1,351.998***” |  |
| E_T1_time_gpt_vs_c_sup2 | supporting | Table 6, col (3) Timing, row GPT only | Linear regression with full controls |  | 5023.0 |  |  |  |  | 385 | 1,351.998*** | 1351.998 | regression_coefficient | seconds | 138.056 |  |  | *** |  |  | p. 11 ✓ “GPT only \| 1,388.415*** \| 1,356.364*** \| 1,351.998***” |  |
| E_T1_time_gpt_vs_c_rob | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Timing | t-test |  |  |  |  |  |  |  | 1,388.415 | 1388.415 | mean_difference | seconds |  |  | 0.0 | <0.000 | t-test = 9.244 |  | p. 15 ✓ “Timing \| 1,388.415 \| t-test \| 9.244 \| <0.000 \| Cohen d \| 1.679 \|” |  |

*Why E_T1_time_gpt_vs_c_main is the main estimate:* Column (1) is explicitly quoted in the text for the time reduction of the GPT only group.

### E_T1_time_gpto_vs_gpt — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Timing, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_time_gpto_vs_gpt_main | main | Table 6, col (1) Timing, row GPT  GPT + overview | F-test on linear regression without controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.137 | 0.137 |  |  | p. 11 ✓ “GPT  GPT + overview \| 0.137 \| 0.155 \| 0.124 \|” |  |
| E_T1_time_gpto_vs_gpt_sup1 | supporting | Table 6, col (2) Timing, row GPT  GPT + overview | F-test on linear regression with assessment and demographics |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.155 | 0.155 |  |  | p. 11 ✓ “GPT  GPT + overview \| 0.137 \| 0.155 \| 0.124 \|” |  |
| E_T1_time_gpto_vs_gpt_sup2 | supporting | Table 6, col (3) Timing, row GPT  GPT + overview | F-test on linear regression with full controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.124 | 0.124 |  |  | p. 11 ✓ “GPT  GPT + overview \| 0.137 \| 0.155 \| 0.124 \|” |  |

*Why E_T1_time_gpto_vs_gpt_main is the main estimate:* Primary comparison F-test for the baseline specification.

### E_T2_corr_gpto_vs_c — In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Correctness, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_corr_gpto_vs_c_main | main | Table 7, col (1) Correctness, row GPT + overview | Linear regression without controls |  | 0.844 |  |  |  |  | 373 | 0.245*** | 0.245 | regression_coefficient | indicator | 0.054 |  |  | *** |  |  | p. 12 ✓ “GPT + overview \| 0.245*** \| 0.245*** \| 0.248***” | p. 12 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease (24.5% versus 13.9%).” |
| E_T2_corr_gpto_vs_c_sup1 | supporting | Table 7, col (2) Correctness, row GPT + overview | Linear regression with assessment and demographic controls |  | 0.844 |  |  |  |  | 373 | 0.245*** | 0.245 | regression_coefficient | indicator | 0.054 |  |  | *** |  |  | p. 12 ✓ “GPT + overview \| 0.245*** \| 0.245*** \| 0.248***” |  |
| E_T2_corr_gpto_vs_c_sup2 | supporting | Table 7, col (3) Correctness, row GPT + overview | Linear regression with full controls |  | 0.844 |  |  |  |  | 373 | 0.248*** | 0.248 | regression_coefficient | indicator | 0.054 |  |  | *** |  |  | p. 12 ✓ “GPT + overview \| 0.245*** \| 0.245*** \| 0.248***” |  |
| E_T2_corr_gpto_vs_c_rob | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Correctness | Chi squared test |  |  |  |  |  |  |  | 0.245 | 0.245 | mean_difference | indicator |  |  | 0.0 | <0.000 | Chi squared = 17.874 |  | p. 15 ✓ “Correctness \| 0.245 \| Chi squared \| 17.874 \| <0.000 \| Cohen h \| 0.560 \|” |  |

*Why E_T2_corr_gpto_vs_c_main is the main estimate:* Column (1) is explicitly quoted in the text discussing the negative impact.

### E_T2_corr_gpt_vs_c — In Outside the frontier, GPT only (Outside) versus Control (Outside) on Correctness, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_corr_gpt_vs_c_main | main | Table 7, col (1) Correctness, row GPT only | Linear regression without controls |  | 0.844 |  |  |  |  | 373 | 0.139*** | 0.139 | regression_coefficient | indicator | 0.053 |  |  | *** |  |  | p. 12 ✓ “GPT only \| 0.139*** \| 0.145*** \| 0.145***” | p. 12 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease (24.5% versus 13.9%).” |
| E_T2_corr_gpt_vs_c_sup1 | supporting | Table 7, col (2) Correctness, row GPT only | Linear regression with assessment and demographic controls |  | 0.844 |  |  |  |  | 373 | 0.145*** | 0.145 | regression_coefficient | indicator | 0.052 |  |  | *** |  |  | p. 12 ✓ “GPT only \| 0.139*** \| 0.145*** \| 0.145***” |  |
| E_T2_corr_gpt_vs_c_sup2 | supporting | Table 7, col (3) Correctness, row GPT only | Linear regression with full controls |  | 0.844 |  |  |  |  | 373 | 0.145*** | 0.145 | regression_coefficient | indicator | 0.053 |  |  | *** |  |  | p. 12 ✓ “GPT only \| 0.139*** \| 0.145*** \| 0.145***” |  |
| E_T2_corr_gpt_vs_c_rob | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Correctness | Chi squared test |  |  |  |  |  |  |  | 0.139 | 0.139 | mean_difference | indicator |  |  | 0.002 | 0.002 | Chi squared = 9.481 |  | p. 15 ✓ “Correctness \| 0.139 \| Chi squared \| 9.481 \| 0.002 \| Cohen h \| 0.337 \|” |  |

*Why E_T2_corr_gpt_vs_c_main is the main estimate:* Column (1) is explicitly quoted in the text discussing the negative impact.

### E_T2_corr_gpto_vs_gpt — In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Correctness, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_corr_gpto_vs_gpt_main | main | Table 7, col (1) Correctness, row GPT  GPT + overview | F-test on linear regression without controls |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.082 | 0.082 |  |  | p. 12 ✓ “GPT  GPT + overview \| 0.082 \| 0.095 \| 0.088 \|” |  |
| E_T2_corr_gpto_vs_gpt_sup1 | supporting | Table 7, col (2) Correctness, row GPT  GPT + overview | F-test on linear regression with assessment and demographics |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.095 | 0.095 |  |  | p. 12 ✓ “GPT  GPT + overview \| 0.082 \| 0.095 \| 0.088 \|” |  |
| E_T2_corr_gpto_vs_gpt_sup2 | supporting | Table 7, col (3) Correctness, row GPT  GPT + overview | F-test on linear regression with full controls |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.088 | 0.088 |  |  | p. 12 ✓ “GPT  GPT + overview \| 0.082 \| 0.095 \| 0.088 \|” |  |

*Why E_T2_corr_gpto_vs_gpt_main is the main estimate:* Primary comparison F-test for the baseline specification.

### E_T2_time_gpto_vs_c — In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Timing, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_time_gpto_vs_c_main | main | Table 8, col (1) Timing, row GPT + overview | Linear regression without controls |  | 2260.0 |  |  |  |  | 373 | 689.191*** | 689.191 | regression_coefficient | seconds | 115.266 |  |  | *** |  |  | p. 13 ✓ “GPT + overview \| 689.191*** \| 671.526*** \| 677.139***” | p. 12 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent: more than 11 minutes less for GPT + overview (a 30% decrease in time spent compared with the control mean)...” |
| E_T2_time_gpto_vs_c_sup1 | supporting | Table 8, col (2) Timing, row GPT + overview | Linear regression with assessment and demographic controls |  | 2260.0 |  |  |  |  | 373 | 671.526*** | 671.526 | regression_coefficient | seconds | 94.987 |  |  | *** |  |  | p. 13 ✓ “GPT + overview \| 689.191*** \| 671.526*** \| 677.139***” |  |
| E_T2_time_gpto_vs_c_sup2 | supporting | Table 8, col (3) Timing, row GPT + overview | Linear regression with full controls |  | 2260.0 |  |  |  |  | 373 | 677.139*** | 677.139 | regression_coefficient | seconds | 96.131 |  |  | *** |  |  | p. 13 ✓ “GPT + overview \| 689.191*** \| 671.526*** \| 677.139***” |  |
| E_T2_time_gpto_vs_c_rob | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing | t-test |  |  |  |  |  |  |  | 689.191 | 689.191 | mean_difference | seconds |  |  | 0.0 | <0.000 | t-test = 5.980 |  | p. 15 ✓ “Timing \| 689.191 \| t-test \| 5.980 \| <0.000 \| Cohen d \| 0.752 \|” |  |

*Why E_T2_time_gpto_vs_c_main is the main estimate:* Column (1) is explicitly quoted in the text for the time reduction on the outside the frontier task.

### E_T2_time_gpt_vs_c — In Outside the frontier, GPT only (Outside) versus Control (Outside) on Timing, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_time_gpt_vs_c_main | main | Table 8, col (1) Timing, row GPT only | Linear regression without controls |  | 2260.0 |  |  |  |  | 373 | 407.329*** | 407.329 | regression_coefficient | seconds | 121.833 |  |  | *** |  |  | p. 13 ✓ “GPT only \| 407.329*** \| 279.837*** \| 287.775***” | p. 12 ✓ “...and more than 6 minutes less for GPT only (a decrease of 18% in time spent compared with the control mean).” |
| E_T2_time_gpt_vs_c_sup1 | supporting | Table 8, col (2) Timing, row GPT only | Linear regression with assessment and demographic controls |  | 2260.0 |  |  |  |  | 373 | 279.837*** | 279.837 | regression_coefficient | seconds | 95.751 |  |  | *** |  |  | p. 13 ✓ “GPT only \| 407.329*** \| 279.837*** \| 287.775***” |  |
| E_T2_time_gpt_vs_c_sup2 | supporting | Table 8, col (3) Timing, row GPT only | Linear regression with full controls |  | 2260.0 |  |  |  |  | 373 | 287.775*** | 287.775 | regression_coefficient | seconds | 97.945 |  |  | *** |  |  | p. 13 ✓ “GPT only \| 407.329*** \| 279.837*** \| 287.775***” |  |
| E_T2_time_gpt_vs_c_rob | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Timing | t-test |  |  |  |  |  |  |  | 407.329 | 407.329 | mean_difference | seconds |  |  | 0.001 | 0.001 | t-test = 3.343 |  | p. 15 ✓ “Timing \| 407.329 \| t-test \| 3.343 \| 0.001 \| Cohen d \| 0.444 \|” |  |

*Why E_T2_time_gpt_vs_c_main is the main estimate:* Column (1) is explicitly quoted in the text for the time reduction.

### E_T2_time_gpto_vs_gpt — In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Timing, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_time_gpto_vs_gpt_main | main | Table 8, col (1) Timing, row GPT  GPT + overview | F-test on linear regression without controls |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.022 | 0.022 |  |  | p. 13 ✓ “GPT  GPT + overview \| 0.022 \| 0.000 \| 0.000 \|” |  |
| E_T2_time_gpto_vs_gpt_sup1 | supporting | Table 8, col (2) Timing, row GPT  GPT + overview | F-test on linear regression with assessment and demographics |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.0 | 0.000 |  |  | p. 13 ✓ “GPT  GPT + overview \| 0.022 \| 0.000 \| 0.000 \|” |  |
| E_T2_time_gpto_vs_gpt_sup2 | supporting | Table 8, col (3) Timing, row GPT  GPT + overview | F-test on linear regression with full controls |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.0 | 0.000 |  |  | p. 13 ✓ “GPT  GPT + overview \| 0.022 \| 0.000 \| 0.000 \|” |  |

*Why E_T2_time_gpto_vs_gpt_main is the main estimate:* Primary comparison F-test for the baseline specification.

### E_T2_coh_gpto_vs_c — In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_coh_gpto_vs_c_main | main | Table 9, col (1) Subjective Coherence Quality, row GPT + overview | Linear regression without controls |  | 5.856 |  |  |  |  | 372 | 1.475*** | 1.475 | regression_coefficient | score | 0.242 |  |  | *** |  |  | p. 14 ✓ “GPT + overview \| 1.475*** \| 1.330*** \| 1.448** \| 1.493***” | p. 13 ✓ “Column (1) in Table 9 shows that the treatment GPT + overview leads to a 1.47-point-greater score (a 25.1% increase over the control mean)...” |
| E_T2_coh_gpto_vs_c_sup1 | supporting | Table 9, col (2) Subjective Coherence Quality, row GPT + overview | Linear regression with full controls |  | 5.856 |  |  |  |  | 372 | 1.330*** | 1.33 | regression_coefficient | score | 0.229 |  |  | *** |  |  | p. 14 ✓ “GPT + overview \| 1.475*** \| 1.330*** \| 1.448** \| 1.493***” |  |
| E_T2_coh_gpto_vs_c_rob | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Subjective Coherence Quality | Mann-Whitney U test |  |  |  |  |  |  |  | 1.475 | 1.475 | mean_difference | score |  |  | 0.0 | <0.000 | MWU = 11,400 |  | p. 15 ✓ “Subjective Coherence Quality \| 1.475 \| MWU \| 11,400 \| <0.000 \| Rank biserial \| 0.414 \|” |  |

*Why E_T2_coh_gpto_vs_c_main is the main estimate:* Column (1) is explicitly quoted in the text as the primary result for coherence.

### E_T2_coh_gpt_vs_c — In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_coh_gpt_vs_c_main | main | Table 9, col (1) Subjective Coherence Quality, row GPT only | Linear regression without controls |  | 5.856 |  |  |  |  | 372 | 1.046*** | 1.046 | regression_coefficient | score | 0.289 |  |  | *** |  |  | p. 14 ✓ “GPT only \| 1.046*** \| 0.926*** \| 1.777** \| 0.724**” | p. 13 ✓ “...with GPT only increasing the score by 1.05 points (a 17.9% increase over the control mean).” |
| E_T2_coh_gpt_vs_c_sup1 | supporting | Table 9, col (2) Subjective Coherence Quality, row GPT only | Linear regression with full controls |  | 5.856 |  |  |  |  | 372 | 0.926*** | 0.926 | regression_coefficient | score | 0.263 |  |  | *** |  |  | p. 14 ✓ “GPT only \| 1.046*** \| 0.926*** \| 1.777** \| 0.724**” |  |
| E_T2_coh_gpt_vs_c_rob | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Subjective Coherence Quality | Mann-Whitney U test |  |  |  |  |  |  |  | 1.046 | 1.046 | mean_difference | score |  |  | 0.0 | <0.000 | MWU = 10,021 |  | p. 15 ✓ “Subjective Coherence Quality \| 1.046 \| MWU \| 10,021 \| <0.000 \| Rank biserial \| 0.317 \|” |  |

*Why E_T2_coh_gpt_vs_c_main is the main estimate:* Column (1) is explicitly quoted in the text for the GPT only effect.

### E_T2_coh_gpto_vs_gpt — In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_coh_gpto_vs_gpt_main | main | Table 9, col (1) Subjective Coherence Quality, row GPT  GPT + overview | F-test on linear regression without controls |  |  |  |  |  |  | 372 |  |  |  |  |  |  | 0.098 | 0.098 |  |  | p. 14 ✓ “GPT  GPT + overview \| 0.098 \| 0.103 \| 0.531 \| 0.007 \|” |  |
| E_T2_coh_gpto_vs_gpt_sup1 | supporting | Table 9, col (2) Subjective Coherence Quality, row GPT  GPT + overview | F-test on linear regression with full controls |  |  |  |  |  |  | 372 |  |  |  |  |  |  | 0.103 | 0.103 |  |  | p. 14 ✓ “GPT  GPT + overview \| 0.098 \| 0.103 \| 0.531 \| 0.007 \|” |  |

*Why E_T2_coh_gpto_vs_gpt_main is the main estimate:* Primary comparison F-test for the baseline specification.

### E_T2_coh_inc_gpto_vs_c — In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for incorrect answers, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_coh_inc_gpto_vs_c_main | main | Table 9, col (3) Subjective Coherence Quality, row GPT + overview | Linear regression with full controls on subgroup with incorrect answers |  | 5.325 |  |  |  |  | 105 | 1.448** | 1.448 | regression_coefficient | score | 0.718 |  |  | ** |  |  | p. 14 ✓ “GPT + overview \| 1.475*** \| 1.330*** \| 1.448** \| 1.493***” |  |

*Why E_T2_coh_inc_gpto_vs_c_main is the main estimate:* Primary specification for the subgroup analysis of incorrect answers.

### E_T2_coh_inc_gpt_vs_c — In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for incorrect answers, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_coh_inc_gpt_vs_c_main | main | Table 9, col (3) Subjective Coherence Quality, row GPT only | Linear regression with full controls on subgroup with incorrect answers |  | 5.325 |  |  |  |  | 105 | 1.777** | 1.777 | regression_coefficient | score | 0.805 |  |  | ** |  |  | p. 14 ✓ “GPT only \| 1.046*** \| 0.926*** \| 1.777** \| 0.724**” |  |

*Why E_T2_coh_inc_gpt_vs_c_main is the main estimate:* Primary specification for the subgroup analysis of incorrect answers.

### E_T2_coh_inc_gpto_vs_gpt — In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for incorrect answers, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_coh_inc_gpto_vs_gpt_main | main | Table 9, col (3) Subjective Coherence Quality, row GPT  GPT + overview | F-test on linear regression for incorrect answers subgroup |  |  |  |  |  |  | 105 |  |  |  |  |  |  | 0.531 | 0.531 |  |  | p. 14 ✓ “GPT  GPT + overview \| 0.098 \| 0.103 \| 0.531 \| 0.007 \|” |  |

*Why E_T2_coh_inc_gpto_vs_gpt_main is the main estimate:* F-test for the subgroup of incorrect answers.

### E_T2_coh_cor_gpto_vs_c — In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for correct answers, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_coh_cor_gpto_vs_c_main | main | Table 9, col (4) Subjective Coherence Quality, row GPT + overview | Linear regression with full controls on subgroup with correct answers |  | 5.954 |  |  |  |  | 267 | 1.493*** | 1.493 | regression_coefficient | score | 0.248 |  |  | *** |  |  | p. 14 ✓ “GPT + overview \| 1.475*** \| 1.330*** \| 1.448** \| 1.493***” |  |

*Why E_T2_coh_cor_gpto_vs_c_main is the main estimate:* Primary specification for the subgroup analysis of correct answers.

### E_T2_coh_cor_gpt_vs_c — In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for correct answers, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_coh_cor_gpt_vs_c_main | main | Table 9, col (4) Subjective Coherence Quality, row GPT only | Linear regression with full controls on subgroup with correct answers |  | 5.954 |  |  |  |  | 267 | 0.724** | 0.724 | regression_coefficient | score | 0.285 |  |  | ** |  |  | p. 14 ✓ “GPT only \| 1.046*** \| 0.926*** \| 1.777** \| 0.724**” |  |

*Why E_T2_coh_cor_gpt_vs_c_main is the main estimate:* Primary specification for the subgroup analysis of correct answers.

### E_T2_coh_cor_gpto_vs_gpt — In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for correct answers, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_coh_cor_gpto_vs_gpt_main | main | Table 9, col (4) Subjective Coherence Quality, row GPT  GPT + overview | F-test on linear regression for correct answers subgroup |  |  |  |  |  |  | 267 |  |  |  |  |  |  | 0.007 | 0.007 |  |  | p. 14 ✓ “GPT  GPT + overview \| 0.098 \| 0.103 \| 0.531 \| 0.007 \|” |  |

*Why E_T2_coh_cor_gpto_vs_gpt_main is the main estimate:* F-test for the subgroup of correct answers.

### E_T1_ideas_gpto_vs_c — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (Individual Ideas), for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_ideas_gpto_vs_c_main | main | Table 11, col (1) Quality, row GPT + overview | Linear regression without controls |  | 4.043 |  |  |  |  | 15404 | 0.566*** | 0.566 | regression_coefficient | score | 0.143 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 0.566*** \| 0.584*** \| 0.581***” | p. 15 ✓ “In column (1) in Table 11 , the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively...” |
| E_T1_ideas_gpto_vs_c_sup1 | supporting | Table 11, col (2) Quality, row GPT + overview | Linear regression with assessment and demographic controls |  | 4.043 |  |  |  |  | 15404 | 0.584*** | 0.584 | regression_coefficient | score | 0.138 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 0.566*** \| 0.584*** \| 0.581***” |  |
| E_T1_ideas_gpto_vs_c_sup2 | supporting | Table 11, col (3) Quality, row GPT + overview | Linear regression with full AI-exposure controls |  | 4.043 |  |  |  |  | 15404 | 0.581*** | 0.581 | regression_coefficient | score | 0.131 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 0.566*** \| 0.584*** \| 0.581***” |  |

*Why E_T1_ideas_gpto_vs_c_main is the main estimate:* Column (1) is explicitly referenced in the text to summarize the creativity score improvement.

### E_T1_ideas_gpt_vs_c — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (Individual Ideas), for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_ideas_gpt_vs_c_main | main | Table 11, col (1) Quality, row GPT only | Linear regression without controls |  | 4.043 |  |  |  |  | 15404 | 0.471*** | 0.471 | regression_coefficient | score | 0.077 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 0.471*** \| 0.491*** \| 0.483***” | p. 15 ✓ “In column (1) in Table 11 , the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively...” |
| E_T1_ideas_gpt_vs_c_sup1 | supporting | Table 11, col (2) Quality, row GPT only | Linear regression with assessment and demographic controls |  | 4.043 |  |  |  |  | 15404 | 0.491*** | 0.491 | regression_coefficient | score | 0.073 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 0.471*** \| 0.491*** \| 0.483***” |  |
| E_T1_ideas_gpt_vs_c_sup2 | supporting | Table 11, col (3) Quality, row GPT only | Linear regression with full AI-exposure controls |  | 4.043 |  |  |  |  | 15404 | 0.483*** | 0.483 | regression_coefficient | score | 0.073 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 0.471*** \| 0.491*** \| 0.483***” |  |

*Why E_T1_ideas_gpt_vs_c_main is the main estimate:* Column (1) is explicitly referenced in the text to summarize the creativity score improvement.

### E_T1_ideas_gpto_vs_gpt — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (Individual Ideas), for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_ideas_gpto_vs_gpt_main | main | Table 11, col (1) Quality, row GPT  GPT + overview | F-test on linear regression without controls |  |  |  |  |  |  | 15404 |  |  |  |  |  |  | 0.29 | 0.290 |  |  | p. 16 ✓ “GPT  GPT + overview \| 0.290 \| 0.302 \| 0.216 \|” |  |
| E_T1_ideas_gpto_vs_gpt_sup1 | supporting | Table 11, col (2) Quality, row GPT  GPT + overview | F-test on linear regression with assessment and demographics |  |  |  |  |  |  | 15404 |  |  |  |  |  |  | 0.302 | 0.302 |  |  | p. 16 ✓ “GPT  GPT + overview \| 0.290 \| 0.302 \| 0.216 \|” |  |
| E_T1_ideas_gpto_vs_gpt_sup2 | supporting | Table 11, col (3) Quality, row GPT  GPT + overview | F-test on linear regression with full controls |  |  |  |  |  |  | 15404 |  |  |  |  |  |  | 0.216 | 0.216 |  |  | p. 16 ✓ “GPT  GPT + overview \| 0.290 \| 0.302 \| 0.216 \|” |  |

*Why E_T1_ideas_gpto_vs_gpt_main is the main estimate:* Primary comparison F-test for the baseline specification.

### E_T1_exp_gpto_vs_c — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (Design Experts), for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_exp_gpto_vs_c_main | main | Table 12, col (1) Quality, row GPT + overview | Linear regression without controls |  | 4.498 |  |  |  |  | 385 | 1.748*** | 1.748 | regression_coefficient | score | 0.067 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 1.748*** \| 1.753*** \| 1.775***” |  |
| E_T1_exp_gpto_vs_c_sup1 | supporting | Table 12, col (2) Quality, row GPT + overview | Linear regression with assessment and demographic controls |  | 4.498 |  |  |  |  | 385 | 1.753*** | 1.753 | regression_coefficient | score | 0.063 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 1.748*** \| 1.753*** \| 1.775***” |  |
| E_T1_exp_gpto_vs_c_sup2 | supporting | Table 12, col (3) Quality, row GPT + overview | Linear regression with full AI-exposure controls |  | 4.498 |  |  |  |  | 385 | 1.775*** | 1.775 | regression_coefficient | score | 0.066 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 1.748*** \| 1.753*** \| 1.775***” |  |

*Why E_T1_exp_gpto_vs_c_main is the main estimate:* The text states the findings are consistent with the main analysis, implying column (1) is the main specification.

### E_T1_exp_gpt_vs_c — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (Design Experts), for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_exp_gpt_vs_c_main | main | Table 12, col (1) Quality, row GPT only | Linear regression without controls |  | 4.498 |  |  |  |  | 385 | 1.613*** | 1.613 | regression_coefficient | score | 0.072 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 1.613*** \| 1.616*** \| 1.629***” |  |
| E_T1_exp_gpt_vs_c_sup1 | supporting | Table 12, col (2) Quality, row GPT only | Linear regression with assessment and demographic controls |  | 4.498 |  |  |  |  | 385 | 1.616*** | 1.616 | regression_coefficient | score | 0.071 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 1.613*** \| 1.616*** \| 1.629***” |  |
| E_T1_exp_gpt_vs_c_sup2 | supporting | Table 12, col (3) Quality, row GPT only | Linear regression with full AI-exposure controls |  | 4.498 |  |  |  |  | 385 | 1.629*** | 1.629 | regression_coefficient | score | 0.071 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 1.613*** \| 1.616*** \| 1.629***” |  |

*Why E_T1_exp_gpt_vs_c_main is the main estimate:* The text states the findings are consistent with the main analysis, implying column (1) is the main specification.

### E_T1_exp_gpto_vs_gpt — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (Design Experts), for full sample, at experimental task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_exp_gpto_vs_gpt_main | main | Table 12, col (1) Quality, row GPT  GPT + overview | F-test on linear regression without controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.07 | 0.070 |  |  | p. 16 ✓ “GPT  GPT + overview \| 0.070 \| 0.060 \| 0.049 \|” |  |
| E_T1_exp_gpto_vs_gpt_sup1 | supporting | Table 12, col (2) Quality, row GPT  GPT + overview | F-test on linear regression with assessment and demographics |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.06 | 0.060 |  |  | p. 16 ✓ “GPT  GPT + overview \| 0.070 \| 0.060 \| 0.049 \|” |  |
| E_T1_exp_gpto_vs_gpt_sup2 | supporting | Table 12, col (3) Quality, row GPT  GPT + overview | F-test on linear regression with full controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.049 | 0.049 |  |  | p. 16 ✓ “GPT  GPT + overview \| 0.070 \| 0.060 \| 0.049 \|” |  |

*Why E_T1_exp_gpto_vs_gpt_main is the main estimate:* Primary comparison F-test for the baseline specification.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | 2023 (p. 6 ✓) |
| period_start_month | 4 |
| period_end_year | 2023 (p. 6 ✓) |
| period_end_month | 4 |
| sample_size | 758 (p. 5 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "yes" (p. 7 ✓) |
| focus_topic | ["productivity", "inequality"] (p. 10 ✓) |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Conceptualize and develop new products" |
| task_label | "ideation" (p. 7 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Inside)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 130 (p. 6 ✓) |
| arm_description | "proceeded without AI support" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT only (Inside)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 129 (p. 6 ✓) |
| arm_description | "assistance of an AI tool based on GPT-4" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "GPT + overview (Inside)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 126 (p. 6 ✓) |
| arm_description | "utilized the same AI tool but also received a supplementary prompt engineering overview" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Business problem-solving analyzing distribution channels and brand performance" |
| task_label | "problem_solving_reasoning" (p. 5 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Control (Outside)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 129 (p. 6 ✓) |
| arm_description | "proceeded without AI support" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "GPT only (Outside)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 119 (p. 6 ✓) |
| arm_description | "assistance of an AI tool based on GPT-4" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "GPT + overview (Outside)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 125 (p. 6 ✓) |
| arm_description | "utilized the same AI tool but also received a supplementary prompt engineering overview" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

2 task(s), 6 arm(s), 112 result row(s) (22 reference-arm rows, 55 marked main). Quotes found: 295/303.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Quality | full sample | experimental task | reference | ✓ |  | 4.375 |  |  |  |  | Table 4, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Quality | full sample | experimental task | main | ✓ |  |  |  | 1.482*** | 0.061 | *** | Table 4, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Quality | full sample | experimental task | supporting |  |  |  |  | 1.490*** | 0.057 | *** | Table 4, col (2) Quality, row GPT + overview |
| T1 | T2 | C | Quality | full sample | experimental task | supporting |  |  |  |  | 1.506*** | 0.061 | *** | Table 4, col (3) Quality, row GPT + overview |
| T1 | T2 | C | Quality | full sample | experimental task | robustness |  |  |  |  | 1.483 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Quality |
| T1 | T1 | C | Quality | full sample | experimental task | main | ✓ |  |  |  | 1.307*** | 0.067 | *** | Table 4, col (1) Quality, row GPT only |
| T1 | T1 | C | Quality | full sample | experimental task | supporting |  |  |  |  | 1.329*** | 0.065 | *** | Table 4, col (2) Quality, row GPT only |
| T1 | T1 | C | Quality | full sample | experimental task | supporting |  |  |  |  | 1.337*** | 0.065 | *** | Table 4, col (3) Quality, row GPT only |
| T1 | T1 | C | Quality | full sample | experimental task | robustness |  |  |  |  | 1.307 |  | <0.000 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Quality |
| T1 | T1 |  | Quality | full sample | experimental task | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality | full sample | experimental task | main | ✓ |  |  |  |  |  | 0.014 | Table 4, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality | full sample | experimental task | supporting |  |  |  |  |  |  | 0.025 | Table 4, col (2) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality | full sample | experimental task | supporting |  |  |  |  |  |  | 0.021 | Table 4, col (3) Quality, row GPT  GPT + overview |
| T1 | C |  | Quality (GPT) | full sample | experimental task | reference | ✓ |  | 7.098 |  |  |  |  | Table 4, col (4) Quality (GPT), row GPT + overview |
| T1 | T2 | C | Quality (GPT) | full sample | experimental task | main | ✓ |  |  |  | 1.349*** | 0.058 | *** | Table 4, col (4) Quality (GPT), row GPT + overview |
| T1 | T1 | C | Quality (GPT) | full sample | experimental task | main | ✓ |  |  |  | 1.216*** | 0.059 | *** | Table 4, col (4) Quality (GPT), row GPT only |
| T1 | T1 |  | Quality (GPT) | full sample | experimental task | reference | ✓ |  |  |  |  |  |  | Table 4, col (4) Quality (GPT), row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (GPT) | full sample | experimental task | main | ✓ |  |  |  |  |  | 0.049 | Table 4, col (4) Quality (GPT), row GPT  GPT + overview |
| T1 | C |  | Completion | full sample | experimental task | reference | ✓ |  | 0.824 |  |  |  |  | Table 5, col (1) Percentage Completion, row GPT + overview |
| T1 | T2 | C | Completion | full sample | experimental task | main | ✓ |  |  |  | 0.111*** | 0.02 | *** | Table 5, col (1) Percentage Completion, row GPT + overview |
| T1 | T2 | C | Completion | full sample | experimental task | supporting |  |  |  |  | 0.109*** | 0.02 | *** | Table 5, col (2) Percentage Completion, row GPT + overview |
| T1 | T2 | C | Completion | full sample | experimental task | supporting |  |  |  |  | 0.105*** | 0.02 | *** | Table 5, col (3) Percentage Completion, row GPT + overview |
| T1 | T2 | C | Completion | full sample | experimental task | robustness |  |  |  |  | 0.111 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Completion |
| T1 | T1 | C | Completion | full sample | experimental task | main | ✓ |  |  |  | 0.090*** | 0.021 | *** | Table 5, col (1) Percentage Completion, row GPT only |
| T1 | T1 | C | Completion | full sample | experimental task | supporting |  |  |  |  | 0.088*** | 0.021 | *** | Table 5, col (2) Percentage Completion, row GPT only |
| T1 | T1 | C | Completion | full sample | experimental task | supporting |  |  |  |  | 0.082*** | 0.018 | *** | Table 5, col (3) Percentage Completion, row GPT only |
| T1 | T1 | C | Completion | full sample | experimental task | robustness |  |  |  |  | 0.090 |  | <0.000 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Completion |
| T1 | T1 |  | Completion | full sample | experimental task | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Percentage Completion, row GPT  GPT + overview |
| T1 | T2 | T1 | Completion | full sample | experimental task | main | ✓ |  |  |  |  |  | 0.282 | Table 5, col (1) Percentage Completion, row GPT  GPT + overview |
| T1 | T2 | T1 | Completion | full sample | experimental task | supporting |  |  |  |  |  |  | 0.265 | Table 5, col (2) Percentage Completion, row GPT  GPT + overview |
| T1 | T2 | T1 | Completion | full sample | experimental task | supporting |  |  |  |  |  |  | 0.216 | Table 5, col (3) Percentage Completion, row GPT  GPT + overview |
| T1 | C |  | Timing | full sample | experimental task | reference | ✓ |  | 5023.0 |  |  |  |  | Table 6, col (1) Timing, row GPT + overview |
| T1 | T2 | C | Timing | full sample | experimental task | main | ✓ |  |  |  | 1,129.143*** | 135.181 | *** | Table 6, col (1) Timing, row GPT + overview |
| T1 | T2 | C | Timing | full sample | experimental task | supporting |  |  |  |  | 1,105.622*** | 136.614 | *** | Table 6, col (2) Timing, row GPT + overview |
| T1 | T2 | C | Timing | full sample | experimental task | supporting |  |  |  |  | 1,094.640*** | 129.681 | *** | Table 6, col (3) Timing, row GPT + overview |
| T1 | T2 | C | Timing | full sample | experimental task | robustness |  |  |  |  | 1,129.143 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing |
| T1 | T1 | C | Timing | full sample | experimental task | main | ✓ |  |  |  | 1,388.415*** | 150.204 | *** | Table 6, col (1) Timing, row GPT only |
| T1 | T1 | C | Timing | full sample | experimental task | supporting |  |  |  |  | 1,356.364*** | 152.252 | *** | Table 6, col (2) Timing, row GPT only |
| T1 | T1 | C | Timing | full sample | experimental task | supporting |  |  |  |  | 1,351.998*** | 138.056 | *** | Table 6, col (3) Timing, row GPT only |
| T1 | T1 | C | Timing | full sample | experimental task | robustness |  |  |  |  | 1,388.415 |  | <0.000 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Timing |
| T1 | T1 |  | Timing | full sample | experimental task | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) Timing, row GPT  GPT + overview |
| T1 | T2 | T1 | Timing | full sample | experimental task | main | ✓ |  |  |  |  |  | 0.137 | Table 6, col (1) Timing, row GPT  GPT + overview |
| T1 | T2 | T1 | Timing | full sample | experimental task | supporting |  |  |  |  |  |  | 0.155 | Table 6, col (2) Timing, row GPT  GPT + overview |
| T1 | T2 | T1 | Timing | full sample | experimental task | supporting |  |  |  |  |  |  | 0.124 | Table 6, col (3) Timing, row GPT  GPT + overview |
| T1 | C |  | Quality (Individual Ideas) | full sample | experimental task | reference | ✓ |  | 4.043 |  |  |  |  | Table 11, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Quality (Individual Ideas) | full sample | experimental task | main | ✓ |  |  |  | 0.566*** | 0.143 | *** | Table 11, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Quality (Individual Ideas) | full sample | experimental task | supporting |  |  |  |  | 0.584*** | 0.138 | *** | Table 11, col (2) Quality, row GPT + overview |
| T1 | T2 | C | Quality (Individual Ideas) | full sample | experimental task | supporting |  |  |  |  | 0.581*** | 0.131 | *** | Table 11, col (3) Quality, row GPT + overview |
| T1 | T1 | C | Quality (Individual Ideas) | full sample | experimental task | main | ✓ |  |  |  | 0.471*** | 0.077 | *** | Table 11, col (1) Quality, row GPT only |
| T1 | T1 | C | Quality (Individual Ideas) | full sample | experimental task | supporting |  |  |  |  | 0.491*** | 0.073 | *** | Table 11, col (2) Quality, row GPT only |
| T1 | T1 | C | Quality (Individual Ideas) | full sample | experimental task | supporting |  |  |  |  | 0.483*** | 0.073 | *** | Table 11, col (3) Quality, row GPT only |
| T1 | T1 |  | Quality (Individual Ideas) | full sample | experimental task | reference | ✓ |  |  |  |  |  |  | Table 11, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (Individual Ideas) | full sample | experimental task | main | ✓ |  |  |  |  |  | 0.29 | Table 11, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (Individual Ideas) | full sample | experimental task | supporting |  |  |  |  |  |  | 0.302 | Table 11, col (2) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (Individual Ideas) | full sample | experimental task | supporting |  |  |  |  |  |  | 0.216 | Table 11, col (3) Quality, row GPT  GPT + overview |
| T1 | C |  | Quality (Design Experts) | full sample | experimental task | reference | ✓ |  | 4.498 |  |  |  |  | Table 12, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Quality (Design Experts) | full sample | experimental task | main | ✓ |  |  |  | 1.748*** | 0.067 | *** | Table 12, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Quality (Design Experts) | full sample | experimental task | supporting |  |  |  |  | 1.753*** | 0.063 | *** | Table 12, col (2) Quality, row GPT + overview |
| T1 | T2 | C | Quality (Design Experts) | full sample | experimental task | supporting |  |  |  |  | 1.775*** | 0.066 | *** | Table 12, col (3) Quality, row GPT + overview |
| T1 | T1 | C | Quality (Design Experts) | full sample | experimental task | main | ✓ |  |  |  | 1.613*** | 0.072 | *** | Table 12, col (1) Quality, row GPT only |
| T1 | T1 | C | Quality (Design Experts) | full sample | experimental task | supporting |  |  |  |  | 1.616*** | 0.071 | *** | Table 12, col (2) Quality, row GPT only |
| T1 | T1 | C | Quality (Design Experts) | full sample | experimental task | supporting |  |  |  |  | 1.629*** | 0.071 | *** | Table 12, col (3) Quality, row GPT only |
| T1 | T1 |  | Quality (Design Experts) | full sample | experimental task | reference | ✓ |  |  |  |  |  |  | Table 12, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (Design Experts) | full sample | experimental task | main | ✓ |  |  |  |  |  | 0.07 | Table 12, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (Design Experts) | full sample | experimental task | supporting |  |  |  |  |  |  | 0.06 | Table 12, col (2) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (Design Experts) | full sample | experimental task | supporting |  |  |  |  |  |  | 0.049 | Table 12, col (3) Quality, row GPT  GPT + overview |
| T2 | T3 |  | Correctness | full sample | experimental task | reference | ✓ |  | 0.844 |  |  |  |  | Table 7, col (1) Correctness, row GPT + overview |
| T2 | T5 | T3 | Correctness | full sample | experimental task | main | ✓ |  |  |  | 0.245*** | 0.054 | *** | Table 7, col (1) Correctness, row GPT + overview |
| T2 | T5 | T3 | Correctness | full sample | experimental task | supporting |  |  |  |  | 0.245*** | 0.054 | *** | Table 7, col (2) Correctness, row GPT + overview |
| T2 | T5 | T3 | Correctness | full sample | experimental task | supporting |  |  |  |  | 0.248*** | 0.054 | *** | Table 7, col (3) Correctness, row GPT + overview |
| T2 | T5 | T3 | Correctness | full sample | experimental task | robustness |  |  |  |  | 0.245 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Correctness |
| T2 | T4 | T3 | Correctness | full sample | experimental task | main | ✓ |  |  |  | 0.139*** | 0.053 | *** | Table 7, col (1) Correctness, row GPT only |
| T2 | T4 | T3 | Correctness | full sample | experimental task | supporting |  |  |  |  | 0.145*** | 0.052 | *** | Table 7, col (2) Correctness, row GPT only |
| T2 | T4 | T3 | Correctness | full sample | experimental task | supporting |  |  |  |  | 0.145*** | 0.053 | *** | Table 7, col (3) Correctness, row GPT only |
| T2 | T4 | T3 | Correctness | full sample | experimental task | robustness |  |  |  |  | 0.139 |  | 0.002 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Correctness |
| T2 | T4 |  | Correctness | full sample | experimental task | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Correctness, row GPT  GPT + overview |
| T2 | T5 | T4 | Correctness | full sample | experimental task | main | ✓ |  |  |  |  |  | 0.082 | Table 7, col (1) Correctness, row GPT  GPT + overview |
| T2 | T5 | T4 | Correctness | full sample | experimental task | supporting |  |  |  |  |  |  | 0.095 | Table 7, col (2) Correctness, row GPT  GPT + overview |
| T2 | T5 | T4 | Correctness | full sample | experimental task | supporting |  |  |  |  |  |  | 0.088 | Table 7, col (3) Correctness, row GPT  GPT + overview |
| T2 | T3 |  | Timing | full sample | experimental task | reference | ✓ |  | 2260.0 |  |  |  |  | Table 8, col (1) Timing, row GPT + overview |
| T2 | T5 | T3 | Timing | full sample | experimental task | main | ✓ |  |  |  | 689.191*** | 115.266 | *** | Table 8, col (1) Timing, row GPT + overview |
| T2 | T5 | T3 | Timing | full sample | experimental task | supporting |  |  |  |  | 671.526*** | 94.987 | *** | Table 8, col (2) Timing, row GPT + overview |
| T2 | T5 | T3 | Timing | full sample | experimental task | supporting |  |  |  |  | 677.139*** | 96.131 | *** | Table 8, col (3) Timing, row GPT + overview |
| T2 | T5 | T3 | Timing | full sample | experimental task | robustness |  |  |  |  | 689.191 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing |
| T2 | T4 | T3 | Timing | full sample | experimental task | main | ✓ |  |  |  | 407.329*** | 121.833 | *** | Table 8, col (1) Timing, row GPT only |
| T2 | T4 | T3 | Timing | full sample | experimental task | supporting |  |  |  |  | 279.837*** | 95.751 | *** | Table 8, col (2) Timing, row GPT only |
| T2 | T4 | T3 | Timing | full sample | experimental task | supporting |  |  |  |  | 287.775*** | 97.945 | *** | Table 8, col (3) Timing, row GPT only |
| T2 | T4 | T3 | Timing | full sample | experimental task | robustness |  |  |  |  | 407.329 |  | 0.001 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Timing |
| T2 | T4 |  | Timing | full sample | experimental task | reference | ✓ |  |  |  |  |  |  | Table 8, col (1) Timing, row GPT  GPT + overview |
| T2 | T5 | T4 | Timing | full sample | experimental task | main | ✓ |  |  |  |  |  | 0.022 | Table 8, col (1) Timing, row GPT  GPT + overview |
| T2 | T5 | T4 | Timing | full sample | experimental task | supporting |  |  |  |  |  |  | 0.0 | Table 8, col (2) Timing, row GPT  GPT + overview |
| T2 | T5 | T4 | Timing | full sample | experimental task | supporting |  |  |  |  |  |  | 0.0 | Table 8, col (3) Timing, row GPT  GPT + overview |
| T2 | T3 |  | Subjective Coherence Quality | full sample | experimental task | reference | ✓ |  | 5.856 |  |  |  |  | Table 9, col (1) Subjective Coherence Quality, row GPT + overview |
| T2 | T5 | T3 | Subjective Coherence Quality | full sample | experimental task | main | ✓ |  |  |  | 1.475*** | 0.242 | *** | Table 9, col (1) Subjective Coherence Quality, row GPT + overview |
| T2 | T5 | T3 | Subjective Coherence Quality | full sample | experimental task | supporting |  |  |  |  | 1.330*** | 0.229 | *** | Table 9, col (2) Subjective Coherence Quality, row GPT + overview |
| T2 | T5 | T3 | Subjective Coherence Quality | full sample | experimental task | robustness |  |  |  |  | 1.475 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Subjective Coherence Quality |
| T2 | T4 | T3 | Subjective Coherence Quality | full sample | experimental task | main | ✓ |  |  |  | 1.046*** | 0.289 | *** | Table 9, col (1) Subjective Coherence Quality, row GPT only |
| T2 | T4 | T3 | Subjective Coherence Quality | full sample | experimental task | supporting |  |  |  |  | 0.926*** | 0.263 | *** | Table 9, col (2) Subjective Coherence Quality, row GPT only |
| T2 | T4 | T3 | Subjective Coherence Quality | full sample | experimental task | robustness |  |  |  |  | 1.046 |  | <0.000 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Subjective Coherence Quality |
| T2 | T4 |  | Subjective Coherence Quality | full sample | experimental task | reference | ✓ |  |  |  |  |  |  | Table 9, col (1) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T5 | T4 | Subjective Coherence Quality | full sample | experimental task | main | ✓ |  |  |  |  |  | 0.098 | Table 9, col (1) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T5 | T4 | Subjective Coherence Quality | full sample | experimental task | supporting |  |  |  |  |  |  | 0.103 | Table 9, col (2) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T3 |  | Subjective Coherence Quality | incorrect answers | experimental task | reference | ✓ |  | 5.325 |  |  |  |  | Table 9, col (3) Subjective Coherence Quality, row GPT + overview |
| T2 | T5 | T3 | Subjective Coherence Quality | incorrect answers | experimental task | main | ✓ |  |  |  | 1.448** | 0.718 | ** | Table 9, col (3) Subjective Coherence Quality, row GPT + overview |
| T2 | T4 | T3 | Subjective Coherence Quality | incorrect answers | experimental task | main | ✓ |  |  |  | 1.777** | 0.805 | ** | Table 9, col (3) Subjective Coherence Quality, row GPT only |
| T2 | T4 |  | Subjective Coherence Quality | incorrect answers | experimental task | reference | ✓ |  |  |  |  |  |  | Table 9, col (3) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T5 | T4 | Subjective Coherence Quality | incorrect answers | experimental task | main | ✓ |  |  |  |  |  | 0.531 | Table 9, col (3) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T3 |  | Subjective Coherence Quality | correct answers | experimental task | reference | ✓ |  | 5.954 |  |  |  |  | Table 9, col (4) Subjective Coherence Quality, row GPT + overview |
| T2 | T5 | T3 | Subjective Coherence Quality | correct answers | experimental task | main | ✓ |  |  |  | 1.493*** | 0.248 | *** | Table 9, col (4) Subjective Coherence Quality, row GPT + overview |
| T2 | T4 | T3 | Subjective Coherence Quality | correct answers | experimental task | main | ✓ |  |  |  | 0.724** | 0.285 | ** | Table 9, col (4) Subjective Coherence Quality, row GPT only |
| T2 | T4 |  | Subjective Coherence Quality | correct answers | experimental task | reference | ✓ |  |  |  |  |  |  | Table 9, col (4) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T5 | T4 | Subjective Coherence Quality | correct answers | experimental task | main | ✓ |  |  |  |  |  | 0.007 | Table 9, col (4) Subjective Coherence Quality, row GPT  GPT + overview |

### Checks: 23 failing, 244 warnings

- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 7): "MBA-level business strategy and marketing knowledge to segment markets and draft press releases."
- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "Generate ideas for a new product and devise a comprehensive plan for its market debut. Path is open with no single corre"
- **fail** `tasks[0].interdependence` quote_not_found: quote not found in the PDF text (p. 7): "18 subtasks spanning creativity, analytical thinking, writing proficiency, and persuasiveness. Sequential steps in produ"
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 7): "Background knowledge of business concepts, no specific data files provided for the shoe design task beyond the instructi"
- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 12): "Business analysis, ability to synthesize quantitative data and qualitative interview notes."
- **fail** `tasks[1].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 12): "Pinpoint which brand held the most potential for growth based on data and interviews. There is a single correct answer."
- **fail** `tasks[1].interdependence` quote_not_found: quote not found in the PDF text (p. 11): "Analyzing data and interviews simultaneously. Missing the subtle cue in the interview leads to the wrong conclusion."
- **fail** `tasks[1].resources_context` quote_not_found: quote not found in the PDF text (p. 11): "Provided with a spreadsheet of quantitative data and a file of interview notes."
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 4.375 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 7.098 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 0.824 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 5023.0 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 4.043 does not appear in its quote
- **fail** `tasks[0].results[55].stats:mean` number_not_in_quote: mean = 4.498 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.844 does not appear in its quote
- **fail** `tasks[1].results[13].stats:mean` number_not_in_quote: mean = 2260.0 does not appear in its quote
- **fail** `tasks[1].results[26].stats:mean` number_not_in_quote: mean = 5.856 does not appear in its quote
- **fail** `tasks[1].results[36].stats:mean` number_not_in_quote: mean = 5.325 does not appear in its quote
- **fail** `tasks[1].results[41].stats:mean` number_not_in_quote: mean = 5.954 does not appear in its quote
- **fail** `estimates[E_T2_time_gpto_vs_c_rob]` source_cell_mismatch: effect 689.191 is not printed in the cited cell “ 1,129.143” (Table 10, row “Timing”, column “Treatment effect”)
- **fail** `estimates[E_T2_time_gpt_vs_c_rob]` source_cell_mismatch: effect 407.329 is not printed in the cited cell “ 1,388.415” (Table 10, row “Timing”, column “Treatment effect”)
- **fail** `estimates[E_T1_time_gpto_vs_c_rob]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 3, column 1): E_T1_time_gpto_vs_c_rob, E_T2_time_gpto_vs_c_rob
- **fail** `estimates[E_T1_time_gpt_vs_c_rob]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 3, column 1): E_T1_time_gpt_vs_c_rob, E_T2_time_gpt_vs_c_rob
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.061 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.057 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.061 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.067 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.059 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 135.181 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 136.614 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 129.681 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 150.204 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 152.252 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 138.056 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.143 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.138 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.131 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 0.077 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.073 is on the cited page but not in the quote
- …
