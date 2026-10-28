# Split extraction, a trial — Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality (43d60f4bf29e)

Four passes run 2026-10-28 00:09 with gemini-3.1-pro-preview, prompt version e70d3eb723+fefeff93b1; 168,592 input and 133,243 output tokens, about $1.94. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Inside the frontier experimental task | Conceptualizing a footwear idea for niche markets and delineating every step involved from prototype description to market segmentation to entering the market. | BCG consultants | p. 8 ✓ “In this experimental task, participants were tasked with conceptualizing a footwear idea for niche markets and delineating every step involved from prototype description to market segmentation to entering the market.” |
| T2 | Outside the frontier experimental task | Analyzing brand performance using insights from interviews and financial data to provide strategic recommendations. | BCG consultants | p. 13 ✓ “The focus transitioned from the examination of the company’s distribution channels to brand analysis, with subjects having to analyze the company’s brand performance.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (Inside) | No AI support | BCG consultants | 130 | p. 7 ✗ “GPT + overview N \| GPT + overview Mean \| GPT + overview SD \| GPT only N \| GPT only Mean \| GPT only SD \| Control N” | p. 7 ✓ “The first group (a control condition) proceeded without AI support.” |
| T1 | T1 |  |  | GPT only (Inside) | Access to an AI tool based on GPT-4 | BCG consultants | 129 | p. 7 ✗ “GPT + overview N \| GPT + overview Mean \| GPT + overview SD \| GPT only N \| GPT only Mean \| GPT only SD \| Control N” | p. 7 ✓ “The second group (“GPT only”) had the assistance of an AI tool based on GPT-4.” |
| T2 | T1 |  |  | GPT + overview (Inside) | Access to GPT-4 tool and supplementary prompt engineering overview | BCG consultants | 126 | p. 7 ✗ “GPT + overview N \| GPT + overview Mean \| GPT + overview SD \| GPT only N \| GPT only Mean \| GPT only SD \| Control N” | p. 7 ✓ “The third group (“GPT + overview”) utilized the same AI tool but also received a supplementary prompt engineering overview, which increased their familiarity with the AI tool.” |
| T3 | T1 |  |  | AI treated combined (Inside) | Access to GPT-4 tool (with or without overview) | BCG consultants |  |  | p. 11 ✓ “By segmenting subjects exposed to one of the two AI conditions into two distinct categories—top-half-skill performers (those ranking in the top 50% on the assessment task) and bottom-half-skill performers (those in the bottom 50%)—we observed performance enhancements in the experimental task for both groups when leveraging GPT-4.” |
| T4 | T2 | yes | no_ai_concurrent | Control (Outside) | No AI support | BCG consultants | 129 | p. 7 ✗ “GPT + overview N \| GPT + overview Mean \| GPT + overview SD \| GPT only N \| GPT only Mean \| GPT only SD \| Control N” | p. 7 ✓ “The first group (a control condition) proceeded without AI support.” |
| T5 | T2 |  |  | GPT only (Outside) | Access to an AI tool based on GPT-4 | BCG consultants | 119 | p. 7 ✗ “GPT + overview N \| GPT + overview Mean \| GPT + overview SD \| GPT only N \| GPT only Mean \| GPT only SD \| Control N” | p. 7 ✓ “The second group (“GPT only”) had the assistance of an AI tool based on GPT-4.” |
| T6 | T2 |  |  | GPT + overview (Outside) | Access to GPT-4 tool and supplementary prompt engineering overview | BCG consultants | 125 | p. 7 ✗ “GPT + overview N \| GPT + overview Mean \| GPT + overview SD \| GPT only N \| GPT only Mean \| GPT only SD \| Control N” | p. 7 ✓ “The third group (“GPT + overview”) utilized the same AI tool but also received a supplementary prompt engineering overview, which increased their familiarity with the AI tool.” |
| T7 | T2 |  |  | AI treated combined (Outside) | Access to GPT-4 tool (with or without overview) | BCG consultants |  |  | p. 13 ✓ “Subjects in the control group were correct about this exercise about 84.5% of the time, but the AI conditions scored at 60% and 70.6% (an average decrease of 19 percentage points when combining the AI treatment conditions and comparing them with the control condition).” |

### Outcomes

| id | measure | unit | better | finding type | class | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|
| O_quality_human | Response quality (human graders) | 1-10 scale | up | productivity_quality | performance | output | independently evaluated by three human graders | p. 8 ✓ “Each response was independently evaluated by three human graders. We then calculated the mean grade assigned by humans to each response.” |
| O_quality_gpt | Response quality (GPT) | 1-10 scale | up | productivity_quality | performance | output | independently scored by GPT-4 | p. 8 ✓ “As an additional assessment, we utilized GPT-4 to independently score subjects’ responses.” |
| O_completion | Percentage Completion | percentage | up | productivity_volume | performance | worker | percentage of subtasks (of 18) that subjects successfully completed | p. 11 ✓ “The dependent variable across all columns is the percentage of subtasks (of 18) that subjects successfully completed.” |
| O_timing_inside | Timing | seconds | down | productivity_time | performance | worker | total number of seconds that subjects took to reach the final question | p. 12 ✓ “The dependent variable represents the total number of seconds that subjects took to reach the final question (question 18).” |
| O_quality_individual | Creativity of individual ideas | 1-10 scale | up | productivity_quality | performance | output | rated by artist evaluators on a scale from 1 to 10 | p. 15 ✓ “Graders were instructed to rate the creativity of each idea on a scale from 1 to 10, disregarding grammatical and spelling issues.” |
| O_quality_design | Overall quality (design experts) | standardized scale | up | productivity_quality | performance | output | evaluated by independent shoe design experts | p. 17 ✓ “The dependent variable is overall quality measured on a standardized scale.” |
| O_correctness | Correctness | indicator | up | productivity_quality | performance | worker | binary indicator for whether the subject provided the correct strategic recommendation | p. 13 ✓ “The dependent variable across all columns is a binary indicator for whether the subject provided the correct strategic recommendation (1 = correct, 0 = incorrect).” |
| O_timing_outside | Timing | seconds | down | productivity_time | performance | worker | number of seconds that subjects spent on the task before submission | p. 14 ✓ “The dependent variable across all columns is Timing, which is defined as the number of seconds that subjects spent on the task before submission.” |
| O_coherence | Subjective coherence quality | 1-10 scale | up | productivity_quality | performance | output | assessed on a 1–10 scale by independent graders | p. 14 ✓ “The dependent variable, Subjective coherence quality, captures how well arguments were structured and supported as assessed on a 1–10 scale.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_quality_human | full sample |  | ai_vs_no_ai | itt | Table 4, Table 10, Figure 3, Figure 7 | In task_inside, T1_inside versus C_inside on O_quality_human, for full sample | p. 8 ✓ “Across all specifications, both treatments—GPT + overview and GPT only—demonstrate positive effects.” |
| E2 | T1 | T2 vs C | O_quality_human | full sample |  | ai_vs_no_ai | itt | Table 4, Table 10, Figure 3, Figure 7 | In task_inside, T2_inside versus C_inside on O_quality_human, for full sample | p. 8 ✓ “Across all specifications, both treatments—GPT + overview and GPT only—demonstrate positive effects.” |
| E3 | T1 | T2 vs T1 | O_quality_human | full sample |  | ai_vs_ai | itt | Table 4 | In task_inside, T2_inside versus T1_inside on O_quality_human, for full sample | p. 11 ✓ “The bottom of Table 4 displays a p-value that tests whether the effects of receiving GPT + overview were equivalent to those of being assigned to GPT only, showing this value to be below or around the conventional 5% threshold in all specifications.” |
| E4 | T1 | T3 vs C | O_quality_human | bottom-half-skill performers |  | ai_vs_no_ai | itt | Figure 4 | In task_inside, T3_inside versus C_inside on O_quality_human, for bottom-half-skill performers | p. 11 ✓ “By segmenting subjects exposed to one of the two AI conditions into two distinct categories—top-half-skill performers (those ranking in the top 50% on the assessment task) and bottom-half-skill performers (those in the bottom 50%)—we observed performance enhancements in the experimental task for both groups when leveraging GPT-4.” |
| E5 | T1 | T3 vs C | O_quality_human | top-half-skill performers |  | ai_vs_no_ai | itt | Figure 4 | In task_inside, T3_inside versus C_inside on O_quality_human, for top-half-skill performers | p. 11 ✓ “By segmenting subjects exposed to one of the two AI conditions into two distinct categories—top-half-skill performers (those ranking in the top 50% on the assessment task) and bottom-half-skill performers (those in the bottom 50%)—we observed performance enhancements in the experimental task for both groups when leveraging GPT-4.” |
| E6 | T1 | T1 vs C | O_quality_gpt | full sample |  | ai_vs_no_ai | itt | Table 4 | In task_inside, T1_inside versus C_inside on O_quality_gpt, for full sample | p. 11 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment and 1.22 above the control group for the GPT-only treatment, corresponding to 19% and 17.1% improvements in performance, respectively.” |
| E7 | T1 | T2 vs C | O_quality_gpt | full sample |  | ai_vs_no_ai | itt | Table 4 | In task_inside, T2_inside versus C_inside on O_quality_gpt, for full sample | p. 11 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment and 1.22 above the control group for the GPT-only treatment, corresponding to 19% and 17.1% improvements in performance, respectively.” |
| E8 | T1 | T2 vs T1 | O_quality_gpt | full sample |  | ai_vs_ai | itt | Table 4 | In task_inside, T2_inside versus T1_inside on O_quality_gpt, for full sample | p. 10 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E9 | T1 | T1 vs C | O_completion | full sample |  | ai_vs_no_ai | itt | Table 5, Table 10, Figure 7 | In task_inside, T1_inside versus C_inside on O_completion, for full sample | p. 11 ✓ “Across columns (1), (2), and (3) in Table 5 , the two treatment conditions (GPT + overview and GPT) only demonstrate a positive effect on task completion.” |
| E10 | T1 | T2 vs C | O_completion | full sample |  | ai_vs_no_ai | itt | Table 5, Table 10, Figure 7 | In task_inside, T2_inside versus C_inside on O_completion, for full sample | p. 11 ✓ “Across columns (1), (2), and (3) in Table 5 , the two treatment conditions (GPT + overview and GPT) only demonstrate a positive effect on task completion.” |
| E11 | T1 | T2 vs T1 | O_completion | full sample |  | ai_vs_ai | itt | Table 5 | In task_inside, T2_inside versus T1_inside on O_completion, for full sample | p. 11 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E12 | T1 | T1 vs C | O_timing_inside | full sample |  | ai_vs_no_ai | itt | Table 6, Table 10, Figure 7 | In task_inside, T1_inside versus C_inside on O_timing_inside, for full sample | p. 12 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds (18.8 minutes or 22.5% faster than the control), and the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds (23.1 minutes or 27.6% faster than the control).” |
| E13 | T1 | T2 vs C | O_timing_inside | full sample |  | ai_vs_no_ai | itt | Table 6, Table 10, Figure 7 | In task_inside, T2_inside versus C_inside on O_timing_inside, for full sample | p. 12 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds (18.8 minutes or 22.5% faster than the control), and the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds (23.1 minutes or 27.6% faster than the control).” |
| E14 | T1 | T2 vs T1 | O_timing_inside | full sample |  | ai_vs_ai | itt | Table 6 | In task_inside, T2_inside versus T1_inside on O_timing_inside, for full sample | p. 12 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E15 | T1 | T1 vs C | O_quality_individual | full sample |  | ai_vs_no_ai | itt | Table 11 | In task_inside, T1_inside versus C_inside on O_quality_individual, for full sample | p. 17 ✓ “As expected, both treatments—GPT + overview and GPT only—demonstrate positive effects across all specifications.” |
| E16 | T1 | T2 vs C | O_quality_individual | full sample |  | ai_vs_no_ai | itt | Table 11 | In task_inside, T2_inside versus C_inside on O_quality_individual, for full sample | p. 17 ✓ “As expected, both treatments—GPT + overview and GPT only—demonstrate positive effects across all specifications.” |
| E17 | T1 | T2 vs T1 | O_quality_individual | full sample |  | ai_vs_ai | itt | Table 11 | In task_inside, T2_inside versus T1_inside on O_quality_individual, for full sample | p. 17 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E18 | T1 | T1 vs C | O_quality_design | full sample |  | ai_vs_no_ai | itt | Table 12 | In task_inside, T1_inside versus C_inside on O_quality_design, for full sample | p. 18 ✓ “Across all specifications, both the GPT + overview and GPT-only treatments show a significant and substantial improvement in the quality of work produced by participants.” |
| E19 | T1 | T2 vs C | O_quality_design | full sample |  | ai_vs_no_ai | itt | Table 12 | In task_inside, T2_inside versus C_inside on O_quality_design, for full sample | p. 18 ✓ “Across all specifications, both the GPT + overview and GPT-only treatments show a significant and substantial improvement in the quality of work produced by participants.” |
| E20 | T1 | T2 vs T1 | O_quality_design | full sample |  | ai_vs_ai | itt | Table 12 | In task_inside, T2_inside versus T1_inside on O_quality_design, for full sample | p. 17 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E21 | T2 | T5 vs T4 | O_correctness | full sample |  | ai_vs_no_ai | itt | Table 7, Table 10, Figure 5, Figure 7 | In task_outside, T1_outside versus C_outside on O_correctness, for full sample | p. 13 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease.” |
| E22 | T2 | T6 vs T4 | O_correctness | full sample |  | ai_vs_no_ai | itt | Table 7, Table 10, Figure 5, Figure 7 | In task_outside, T2_outside versus C_outside on O_correctness, for full sample | p. 13 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease.” |
| E23 | T2 | T6 vs T5 | O_correctness | full sample |  | ai_vs_ai | itt | Table 7 | In task_outside, T2_outside versus T1_outside on O_correctness, for full sample | p. 13 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E24 | T2 | T7 vs T4 | O_correctness | full sample |  | ai_vs_no_ai | itt |  | In task_outside, T3_outside versus C_outside on O_correctness, for full sample | p. 13 ✓ “Subjects in the control group were correct about this exercise about 84.5% of the time, but the AI conditions scored at 60% and 70.6% (an average decrease of 19 percentage points when combining the AI treatment conditions and comparing them with the control condition).” |
| E25 | T2 | T5 vs T4 | O_timing_outside | full sample |  | ai_vs_no_ai | itt | Table 8, Table 10, Figure 7 | In task_outside, T1_outside versus C_outside on O_timing_outside, for full sample | p. 13 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent” |
| E26 | T2 | T6 vs T4 | O_timing_outside | full sample |  | ai_vs_no_ai | itt | Table 8, Table 10, Figure 7 | In task_outside, T2_outside versus C_outside on O_timing_outside, for full sample | p. 13 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent” |
| E27 | T2 | T6 vs T5 | O_timing_outside | full sample |  | ai_vs_ai | itt | Table 8 | In task_outside, T2_outside versus T1_outside on O_timing_outside, for full sample | p. 14 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E28 | T2 | T5 vs T4 | O_coherence | full sample |  | ai_vs_no_ai | itt | Table 9, Table 10, Figure 7 | In task_outside, T1_outside versus C_outside on O_coherence, for full sample | p. 14 ✓ “Across all specifications, subjects using AI (whether GPT + overview or GPT only) consistently outperformed those not using AI in terms of subjective coherence quality, regardless of the correctness of their answer.” |
| E29 | T2 | T6 vs T4 | O_coherence | full sample |  | ai_vs_no_ai | itt | Table 9, Table 10, Figure 7 | In task_outside, T2_outside versus C_outside on O_coherence, for full sample | p. 14 ✓ “Across all specifications, subjects using AI (whether GPT + overview or GPT only) consistently outperformed those not using AI in terms of subjective coherence quality, regardless of the correctness of their answer.” |
| E30 | T2 | T6 vs T5 | O_coherence | full sample |  | ai_vs_ai | itt | Table 9 | In task_outside, T2_outside versus T1_outside on O_coherence, for full sample | p. 15 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E31 | T2 | T5 vs T4 | O_coherence | incorrect response |  | ai_vs_no_ai | itt | Table 9, Figure 6 | In task_outside, T1_outside versus C_outside on O_coherence, for incorrect response | p. 14 ✓ “Column (3) in Table 9 repeats the specification in column (2) in Table 9 for the subset of participants with incorrect answers, and column (4) in Table 9 does the same for those with correct answers.” |
| E32 | T2 | T6 vs T4 | O_coherence | incorrect response |  | ai_vs_no_ai | itt | Table 9, Figure 6 | In task_outside, T2_outside versus C_outside on O_coherence, for incorrect response | p. 14 ✓ “Column (3) in Table 9 repeats the specification in column (2) in Table 9 for the subset of participants with incorrect answers, and column (4) in Table 9 does the same for those with correct answers.” |
| E33 | T2 | T6 vs T5 | O_coherence | incorrect response |  | ai_vs_ai | itt | Table 9 | In task_outside, T2_outside versus T1_outside on O_coherence, for incorrect response | p. 15 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| E34 | T2 | T5 vs T4 | O_coherence | correct response |  | ai_vs_no_ai | itt | Table 9, Figure 6 | In task_outside, T1_outside versus C_outside on O_coherence, for correct response | p. 14 ✓ “Column (3) in Table 9 repeats the specification in column (2) in Table 9 for the subset of participants with incorrect answers, and column (4) in Table 9 does the same for those with correct answers.” |
| E35 | T2 | T6 vs T4 | O_coherence | correct response |  | ai_vs_no_ai | itt | Table 9, Figure 6 | In task_outside, T2_outside versus C_outside on O_coherence, for correct response | p. 14 ✓ “Column (3) in Table 9 repeats the specification in column (2) in Table 9 for the subset of participants with incorrect answers, and column (4) in Table 9 does the same for those with correct answers.” |
| E36 | T2 | T6 vs T5 | O_coherence | correct response |  | ai_vs_ai | itt | Table 9 | In task_outside, T2_outside versus T1_outside on O_coherence, for correct response | p. 15 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |

## b. The exhibits as printed

### Table 1 (p. 6) — Summary Statistics by Demographics and Experimental Conditions

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Inside the frontier**

**Panel A: Inside the frontier**
| Variable | GPT + overview (A) N | GPT + overview (A) Mean | GPT + overview (A) SD | GPT only (B) N | GPT only (B) Mean | GPT only (B) SD | Control (C) N | Control (C) Mean | Control (C) SD | p-values (A = B, A = C, B = C) |
|---|---|---|---|---|---|---|---|---|---|---|
| Female | 126 | 0.27 | 0.45 | 129 | 0.34 | 0.48 | 130 | 0.34 | 0.48 | 0.22, 0.23, 0.96 |
| English | 126 | 0.57 | 0.50 | 129 | 0.57 | 0.50 | 130 | 0.58 | 0.49 | 0.93, 0.83, 0.76 |
| Tenure | 126 | 0.56 | 0.50 | 129 | 0.53 | 0.50 | 130 | 0.52 | 0.50 | 0.56, 0.44, 0.85 |
| Location | 126 | 0.33 | 0.47 | 129 | 0.32 | 0.47 | 130 | 0.32 | 0.47 | 0.90, 0.86, 0.97 |
| Tech Openness | 126 | 0.59 | 0.49 | 129 | 0.65 | 0.48 | 130 | 0.61 | 0.49 | 0.30, 0.74, 0.47 |

**Panel Panel B: Outside the frontier**

**Panel B: Outside the frontier**
| Variable | GPT + overview (A) N | GPT + overview (A) Mean | GPT + overview (A) SD | GPT only (B) N | GPT only (B) Mean | GPT only (B) SD | Control (C) N | Control (C) Mean | Control (C) SD | p-values (A = B, A = C, B = C) |
|---|---|---|---|---|---|---|---|---|---|---|
| Female | 125 | 0.35 | 0.48 | 118 | 0.33 | 0.47 | 129 | 0.32 | 0.47 | 0.73, 0.57, 0.83 |
| English | 125 | 0.57 | 0.50 | 118 | 0.59 | 0.49 | 129 | 0.54 | 0.50 | 0.69, 0.69, 0.42 |
| Tenure | 125 | 0.56 | 0.50 | 118 | 0.50 | 0.50 | 129 | 0.55 | 0.50 | 0.35, 0.88, 0.43 |
| Location | 125 | 0.29 | 0.45 | 118 | 0.31 | 0.46 | 129 | 0.33 | 0.47 | 0.77, 0.52, 0.73 |
| Tech Openness | 125 | 0.57 | 0.50 | 118 | 0.64 | 0.48 | 129 | 0.63 | 0.49 | 0.28, 0.33, 0.90 |

**Panel Panel C: Inside - outside; p-values**

**Panel C: Inside - outside; p-values**
| Variable | GPT + overview (A) | GPT only (B) | Control (C) |
|---|---|---|---|
| Female | 0.16 | 0.86 | 0.72 |
| English | 0.96 | 0.67 | 0.50 |
| Tenure | 0.96 | 0.67 | 0.57 |
| Location | 0.52 | 0.83 | 0.86 |
| Tech Openness | 0.76 | 0.80 | 0.74 |

*Notes:* Notes. This table provides a breakdown of demographic characteristics for subjects across conditions. For each category, we report total sample size (N), mean values, and standard deviations (SDs) to detail the distribution and variability of the data. All p-values are from two-sided t-tests of equality of means. None are significant at the 5% level.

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

*Notes:* Notes. This table provides a breakdown of experimental performance metrics for subjects across conditions. For each category, we report total sample size (N), mean values, and standard deviations (SDs) to detail the distribution and variability of the data.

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

*Notes:* Notes. This table presents the distribution of the most frequently reported majors among our subjects’ bachelor’s degrees. The majors are listed in descending order of prevalence, with the count and percentage of subjects for each major provided. The percentages reflect the proportions of subjects within our study sample who reported each major as their field of study during their undergraduate education.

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
| Female |  | -0.153*** | -0.156*** | -0.042 |
| Female (SE) |  | (0.057) | (0.057) | (0.049) |
| English Native |  | 0.066 | 0.070 | 0.097* |
| English Native (SE) |  | (0.061) | (0.063) | (0.055) |
| Low Tenure |  | 0.045 | 0.045 | 0.018 |
| Low Tenure (SE) |  | (0.052) | (0.054) | (0.048) |
| Location |  | -0.029 | -0.029 | 0.050 |
| Location (SE) |  | (0.067) | (0.069) | (0.061) |
| Tech Openness |  | 0.068 | 0.067 | 0.065 |
| Tech Openness (SE) |  | (0.056) | (0.063) | (0.058) |
| AI-exposure controls |  |  | Yes | Yes |
| R2 | 0.610 | 0.642 | 0.646 | 0.639 |
| GPT = GPT + overview | 0.014 | 0.025 | 0.021 | 0.049 |
| Control mean | 4.375 | 4.375 | 4.375 | 7.098 |
| Observations | 385 | 385 | 385 | 385 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the quality of the responses for the experimental task inside the frontier. Each column displays the results of a distinct linear regression model. Columns (1)–(3) have the average response quality as their dependent variable; each response was independently graded by three human evaluators. In contrast, column (4) uses the average response quality in the experimental task as determined by GPT. Columns (2) and (3) incorporate the average response quality from the assessment task as graded by human evaluators, whereas column (4) utilizes the GPT-evaluated metric. Columns (3) and (4) add seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0.10; **p < 0.05; ***p < 0.01.

### Table 5 (p. 10) — Inside the Frontier—Completion

Cells found on the page: 51/51 (table_cells).

| Variable | (1) Percentage Completion | (2) Percentage Completion | (3) Percentage Completion |
|---|---|---|---|
| GPT + overview | 0.111*** | 0.109*** | 0.105*** |
| GPT + overview (SE) | (0.020) | (0.020) | (0.020) |
| GPT only | 0.090*** | 0.088*** | 0.082*** |
| GPT only (SE) | (0.021) | (0.021) | (0.018) |
| Assessment |  | -0.007 | 0.006 |
| Assessment (SE) |  | (0.013) | (0.011) |
| Female |  | -0.001 | 0.014 |
| Female (SE) |  | (0.018) | (0.016) |
| English Native |  | 0.014 | -0.003 |
| English Native (SE) |  | (0.020) | (0.019) |
| Low Tenure |  | 0.025 | 0.025* |
| Low Tenure (SE) |  | (0.017) | (0.015) |
| Location |  | -0.021 | -0.004 |
| Location (SE) |  | (0.020) | (0.018) |
| Tech Openness |  | 0.017 | 0.009 |
| Tech Openness (SE) |  | (0.017) | (0.017) |
| Percentage Completion (Assess) |  |  | 0.367*** |
| Percentage Completion (Assess) (SE) |  |  | (0.052) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.083 | 0.100 | 0.303 |
| GPT = GPT + overview | 0.282 | 0.265 | 0.216 |
| Control mean | 0.824 | 0.824 | 0.824 |
| Observations | 385 | 385 | 385 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the subject’s task completion for the experimental task inside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is the percentage of subtasks (of 18) that subjects successfully completed. Columns (2) and (3) use the average response quality in the assessment task as evaluated by two human graders as a control. Column (3) additionally includes the percentage of completed questions in the assessment task and seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0.10; ***p < 0.01.

### Table 6 (p. 11) — Inside the Frontier—Timing

Cells found on the page: 51/51 (table_cells).

| Variable | (1) Timing | (2) Timing | (3) Timing |
|---|---|---|---|
| GPT + overview | -1,129.143*** | -1,105.622*** | -1,094.640*** |
| GPT + overview (SE) | (135.181) | (136.614) | (129.681) |
| GPT only | -1,388.415*** | -1,356.364*** | -1,351.998*** |
| GPT only (SE) | (150.204) | (152.252) | (138.056) |
| Assessment |  | 159.955* | -0.376 |
| Assessment (SE) |  | (88.270) | (81.973) |
| Female |  | 53.466 | -4.081 |
| Female (SE) |  | (141.422) | (134.884) |
| English Native |  | -70.594 | 144.690 |
| English Native (SE) |  | (147.939) | (143.001) |
| Low Tenure |  | -89.041 | -18.741 |
| Low Tenure (SE) |  | (128.835) | (117.147) |
| Location |  | 45.125 | 12.766 |
| Location (SE) |  | (151.060) | (144.315) |
| Tech Openness |  | -45.955 | -96.996 |
| Tech Openness (SE) |  | (132.155) | (132.153) |
| Timing (Assessment) |  |  | 1.474*** |
| Timing (Assessment) (SE) |  |  | (0.183) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.196 | 0.206 | 0.345 |
| GPT = GPT + overview | 0.137 | 0.155 | 0.124 |
| Control mean | 5,023 | 5,023 | 5,023 |
| Observations | 385 | 385 | 385 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on timing the experimental task inside the frontier. The dependent variable represents the total number of seconds that subjects took to reach the final question (question 18). Each column displays the results of a distinct linear regression model. Columns (2) and (3) use the average response quality in the assessment task as evaluated by two human graders as a control. Column (3) additionally includes the timing necessary to reach the last question in the assessment task as well as seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0.10; ***p < 0.01.

### Table 7 (p. 12) — Outside the Frontier—Correctness

Cells found on the page: 49/49 (table_cells).

| Variable | (1) Correctness | (2) Correctness | (3) Correctness |
|---|---|---|---|
| GPT + overview | -0.245*** | -0.245*** | -0.248*** |
| GPT + overview (SE) | (0.054) | (0.054) | (0.054) |
| GPT only | -0.139*** | -0.145*** | -0.145*** |
| GPT only (SE) | (0.053) | (0.052) | (0.053) |
| Assessment |  | 0.109** | 0.117** |
| Assessment (SE) |  | (0.046) | (0.047) |
| Female |  | -0.063 | -0.073 |
| Female (SE) |  | (0.050) | (0.053) |
| English Native |  | -0.096** | -0.097** |
| English Native (SE) |  | (0.046) | (0.048) |
| Low Tenure |  | -0.118*** | -0.118** |
| Low Tenure (SE) |  | (0.045) | (0.046) |
| Location |  | -0.098* | -0.104* |
| Location (SE) |  | (0.052) | (0.053) |
| Tech Openness |  | 0.012 | 0.016 |
| Tech Openness (SE) |  | (0.050) | (0.052) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.051 | 0.099 | 0.109 |
| GPT = GPT + overview | 0.082 | 0.095 | 0.088 |
| Control mean | 0.844 | 0.844 | 0.844 |
| Observations | 373 | 373 | 373 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the correctness of the responses for the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is a binary indicator for whether the subject provided the correct strategic recommendation (1 = correct, 0 = incorrect). Columns (2) and (3) include a binary correctness metric from the assessment task as graded by human evaluators and a set of controls. Column (3) additionally includes seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0.10; **p < 0.05; ***p < 0.01.

### Table 8 (p. 13) — Outside the Frontier—Timing

Cells found on the page: 49/49 (table_cells).

| Variable | (1) Timing | (2) Timing | (3) Timing |
|---|---|---|---|
| GPT + overview | -689.191*** | -671.526*** | -677.139*** |
| GPT + overview (SE) | (115.266) | (94.987) | (96.131) |
| GPT only | -407.329*** | -279.837*** | -287.775*** |
| GPT only (SE) | (121.833) | (95.751) | (97.945) |
| Assessment Timing |  | 0.681*** | 0.681*** |
| Assessment Timing (SE) |  | (0.046) | (0.046) |
| Female |  | 18.777 | 5.163 |
| Female (SE) |  | (87.671) | (90.485) |
| English Native |  | -114.277 | -118.673 |
| English Native (SE) |  | (85.932) | (90.779) |
| Low Tenure |  | 82.151 | 86.135 |
| Low Tenure (SE) |  | (81.736) | (83.910) |
| Location |  | 57.024 | 48.935 |
| Location (SE) |  | (95.524) | (97.050) |
| Tech Openness |  | 34.603 | 65.572 |
| Tech Openness (SE) |  | (85.090) | (89.744) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.085 | 0.407 | 0.414 |
| GPT = GPT + overview | 0.022 | 0.000 | 0.000 |
| Control mean | 2,260 | 2,260 | 2,260 |
| Observations | 373 | 373 | 373 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the time that subjects spent completing the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is Timing, which is defined as the number of seconds that subjects spent on the task before submission. Columns (2) and (3) include the timing of the assessment task and a set of controls. Column (3) additionally includes seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. ***p < 0.01.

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
| Female |  | -0.437* | -0.884 | -0.224 |
| Female (SE) |  | (0.238) | (0.569) | (0.255) |
| English Native |  | -0.102 | -0.655 | 0.223 |
| English Native (SE) |  | (0.218) | (0.534) | (0.238) |
| Low Tenure |  | -0.038 | -0.610 | 0.229 |
| Low Tenure (SE) |  | (0.211) | (0.556) | (0.218) |
| Location |  | 0.297 | -0.009 | 0.465* |
| Location (SE) |  | (0.231) | (0.515) | (0.245) |
| Tech Openness |  | 0.219 | -0.150 | 0.344 |
| Tech Openness (SE) |  | (0.220) | (0.508) | (0.229) |
| AI-exposure controls |  | Yes | Yes | Yes |
| R2 | 0.085 | 0.246 | 0.222 | 0.328 |
| GPT = GPT + overview | 0.098 | 0.103 | 0.531 | 0.007 |
| Control mean | 5.856 | 5.856 | 5.325 | 5.954 |
| Observations | 372 | 372 | 105 | 267 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the subjective coherence quality of the recommendations provided in the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is Subjective Coherence Quality, which is measured on a 1–10 scale. Column (2) includes the Subjective Coherence Quality of the assessment task, a set of controls, and seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. Columns (3) and (4) run the same regression as column (2) using different samples. Column (3) takes into account only subjects who provided an incorrect response to the experimental task. Column (4) takes into account only those who provided a correct response. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0.10; **p < 0.05; ***p < 0.01.

### Table 10 (p. 15) — Test Statistics and Effect Sizes—Treatments vs. Control

Cells found on the page: 48/48 (table_cells).

**Panel Panel A: GPT only vs. control group**

**Panel A: GPT only vs. control group**
| Variable | Treatment effect | Test statistic Name | Test statistic Value | p-value | Effect size Name | Effect size Value |
|---|---|---|---|---|---|---|
| Inside the frontier |  |  |  |  |  |  |
| Quality | 1.307 | MWU | 15,674 | <0.000 | Rank biserial | 0.869 |
| Completion | 0.090 | t-test | 4.349 | <0.000 | Cohen d | 0.528 |
| Timing | -1,388.415 | t-test | -9.244 | <0.000 | Cohen d | -1.679 |
| Outside the frontier |  |  |  |  |  |  |
| Correctness | -0.139 | Chi squared | 9.481 | 0.002 | Cohen h | -0.337 |
| Timing | -407.329 | t-test | -3.343 | 0.001 | Cohen d | -0.444 |
| Subjective Coherence Quality | 1.046 | MWU | 10,021 | <0.000 | Rank biserial | 0.317 |

**Panel Panel B: GPT + overview vs. control group**

**Panel B: GPT + overview vs. control group**
| Variable | Treatment effect | Test statistic Name | Test statistic Value | p-value | Effect size Name | Effect size Value |
|---|---|---|---|---|---|---|
| Inside the frontier |  |  |  |  |  |  |
| Quality | 1.483 | MWU | 16,079 | <0.000 | Rank biserial | 0.963 |
| Completion | 0.111 | t-test | 5.583 | <0.000 | Cohen d | 0.651 |
| Timing | -1,129.143 | t-test | -8.352 | <0.000 | Cohen d | -1.365 |
| Outside the frontier |  |  |  |  |  |  |
| Correctness | -0.245 | Chi squared | 17.874 | <0.000 | Cohen h | -0.560 |
| Timing | -689.191 | t-test | -5.980 | <0.000 | Cohen d | -0.752 |
| Subjective Coherence Quality | 1.475 | MWU | 11,400 | <0.000 | Rank biserial | 0.414 |

*Notes:* Notes. This table shows test statistics and effect sizes for the treated conditions with respect to the control group. For rows with an ordinal outcome variable, a Mann–Whitney U test (MWU) is used for the test statistic, and rank biserial is used for the effect size. For rows with a binary outcome variable, a chi-squared test is used for the test statistic, and Cohen h is used for the effect size. All other rows use t-tests and Cohen d.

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
| Female |  | -0.002 | -0.020 |
| Female (SE) |  | (0.067) | (0.069) |
| English Native |  | -0.007 | -0.007 |
| English Native (SE) |  | (0.058) | (0.060) |
| Low Tenure |  | -0.175*** | -0.177*** |
| Low Tenure (SE) |  | (0.036) | (0.036) |
| Location |  | 0.049 | 0.042 |
| Location (SE) |  | (0.065) | (0.065) |
| Tech Openness |  | -0.073** | -0.001 |
| Tech Openness (SE) |  | (0.031) | (0.037) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.015 | 0.018 | 0.019 |
| GPT = GPT + overview | 0.290 | 0.302 | 0.216 |
| Control mean | 4.043 | 4.043 | 4.043 |
| Observations | 15,404 | 15,404 | 15,404 |

*Notes:* Notes. This table reports results for the inside-the-frontier quality outcome using only responses to question 1. The dependent variable is overall quality of the idea measured on a standardized scale and evaluated by human graders. Each column displays the results of a distinct linear regression model. Columns (2) and (3) incorporate the average response quality from the assessment task and a set of controls. Column (3) includes seven presurvey AI-exposure controls. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. **p < 0.05; ***p < 0.01.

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
| Female |  | -0.121* | -0.130** |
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
| GPT = GPT + overview | 0.070 | 0.060 | 0.049 |
| Control mean | 4.498 | 4.498 | 4.498 |
| Observations | 385 | 385 | 385 |

*Notes:* Notes. This table replicates the inside-the-frontier quality analysis using evaluations provided by a new set of design expert graders. The dependent variable is overall quality measured on a standardized scale. The specifications parallel those in the main inside-the-frontier quality analysis. Robust standard errors are reported in parentheses. *p < 0.10; **p < 0.05; ***p < 0.01.

### Figure 1 (p. 3) — The Jagged AI Frontier

This figure provides a conceptual illustration of the jagged technological frontier of AI. The dashed line represents tasks of roughly equal perceived difficulty to human knowledge workers. Tasks that appear similar in difficulty to humans may fall on opposite sides of the frontier such that AI assistance improves performance for some tasks while degrading it for others. The figure is stylized and not intended to depict specific tasks or empirical effect sizes. ChatGPT produced this image starting from the authors’ prompts.

### Figure 2 (p. 8) — Experimental Structure

This figure illustrates the experimental setup utilized in our study.

### Figure 3 (p. 9) — Inside the Frontier—Performance Distribution

This figure displays the full distribution of performance in the experimental task inside the frontier for subjects in the three experimental groups (red for subjects in the GPT + overview condition, green for subjects in the GPT-only condition, and blue for subjects in the control condition). Each subject’s responses were rated by MBA graders on creativity, analytical thinking, writing proficiency, or persuasiveness depending on the specific question. Graders used a 1–10 scale, where higher scores indicate stronger performance. The x axis thus represents the average of these ratings across all applicable tasks for each subject, and the y axis shows the kernel density estimate of that distribution.

### Figure 4 (p. 10) — Inside the Frontier—Bottom-Half Skills and Top-Half Skills

This figure shows the performance of AI-treated subjects, comparing those in the bottom half with those in the top half of the assessment task performance. Assessment task results are in green, and experimental task results are in blue.

### Figure 5 (p. 12) — Outside the Frontier—Performance

This figure displays average performance for the task outside the frontier. It reports the percentage of subjects in each experimental group providing a correct response in the experimental task.

### Figure 6 (p. 15) — Outside the Frontier—Subjective Coherence Quality

This figure displays the average performance of subjects who were correct in the experimental task outside the frontier (on the left) and those who were incorrect on that task (on the right). The green bars represent the subjective coherence quality of the control group, whereas the blue bars indicate the average subjective coherence quality of the treatment groups. The y axis denotes the average scores, ranging from 1 to 10.

### Figure 7 (p. 17) — Summary—Effect Sizes

The figure displays the treatment effect size (in percentage change) for several metrics in two experimental conditions: GPT only (green dots) and GPT + overview (red dots). Subj. Coh., subjective coherence.

### Numbers stated in the text

- p. 4 ✓ “Online Appendix G uses a survey of 11 managing directors and partners at BCG, among the most senior executives at the firm, to confirm that the underlying competencies assessed by our experimental tasks are critical for recruiting, job performance, and career progression at BCG.” — Number of surveyed executives
- p. 5 ✓ “BCG is a premier global management consulting firm, admitting only around 1% of applicants (Vlamis et al. 2024).” — Applicant admission rate
- p. 6 ✓ “The study included 758 BCG consultants (~7% of their individual-contributor consulting workforce) performing knowledge work.” — Total sample size
- p. 6 ✓ “Approximately half of the participants (385 subjects) tackled a series of tasks that prompted them to conceptualize and develop new products, focusing on aspects such as creativity, analytical skills, persuasiveness, and writing.” — Sample size for product development task
- p. 6 ✓ “The other half (373 subjects) engaged in business problem-solving tasks using quantitative data, customer and company interviews, and a persuasive writing component.” — Sample size for business problem-solving task
- p. 7 ✓ “The bottom 5% of performers forfeited this recognition, whereas the top 20% received additional acknowledgment to their supervisors noting their exceptional performance, potentially further impacting bonus calculations and advancement prospects.” — Performance bounds for incentive rewards
- p. 7 ✓ “Participants responded to a total of 18 tasks (or as many as they could within the given time).” — Number of tasks inside the frontier
- p. 8 ✓ “In column (1) in Table 4 , GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase, with GPT only producing a 1.31 (or 29.9%) increase.” — Effect size on quality scores
- p. 9 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment and 1.22 above the control group for the GPT-only treatment, corresponding to 19% and 17.1% improvements in performance, respectively.” — GPT-scored quality improvements
- p. 10 ✓ “On average, these coefficients indicate a 12.2% increase in completion rates.” — Average increase in completion rates
- p. 10 ✓ “The control group completed on average 82% of their tasks; those in the GPT + overview group completed about 93%; and those in the GPT-only group completed about 91%.” — Task completion rates by group
- p. 11 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds (18.8 minutes or 22.5% faster than the control), and the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds (23.1 minutes or 27.6% faster than the control).” — Reduction in time spent
- p. 11 ✓ “Not only did using AI increase the number of subtasks completed by more than 12%, it also enhanced the quality of the responses by an average of 32%.” — Increase in subtasks completed and response quality
- p. 12 ✓ “Subjects in the control group were correct about this exercise about 84.5% of the time, but the AI conditions scored at 60% and 70.6% (an average decrease of 19 percentage points when combining the AI treatment conditions and comparing them with the control condition).” — Correctness rates outside the frontier
- p. 12 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease (24.5% versus 13.9%).” — Negative impact percentages on correctness
- p. 13 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent: more than 11 minutes less for GPT + overview (a 30% decrease in time spent compared with the control mean) and more than 6 minutes less for GPT only (a decrease of 18% in time spent compared with the control mean).” — Reduction in time spent outside the frontier
- p. 14 ✓ “Column (1) in Table 9 shows that the treatment GPT + overview leads to a 1.47-point-greater score (a 25.1% increase over the control mean), with GPT only increasing the score by 1.05 points (a 17.9% increase over the control mean).” — Increase in subjective coherence quality score
- p. 14 ✓ “To account for this constraint, each of these two graders was assigned a mutually exclusive, randomly selected subset comprising 50% of the data set.” — Assignment constraint for graders
- p. 16 ✓ “In column (1) in Table 11 , the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively, as compared with 33.9% and 29.9% in the main analysis, respectively.” — Creativity score improvements
- p. 17 ✓ “Across 18 realistic business tasks—ranging from creative to analytical tasks—AI significantly improved performance and quality for every model specification, increasing speed by more than 25%, performance by more than 30%, and task completion by more than 12%.” — Summary of AI improvements on speed, performance, and completion
- p. 17 ✓ “However, for a task outside the frontier, subjects using AI were 19 percentage points less likely to produce correct solutions.” — Decrease in correctness outside the frontier

## c. The estimates mapped to the estimands

### E1 — In task_inside, T1_inside versus C_inside on O_quality_human, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_t4c1 | main | Table 4, col (1) Quality, row GPT only | Linear regression, no controls |  | 4.375 |  |  |  |  | 385 | 1.307*** | 1.307 | regression_coefficient | points | 0.067 |  |  | *** |  |  | p. 9 ✓ “GPT only \| 1.307*** GPT only (SE) \| (0.067) Control mean \| 4.375 Observations \| 385” | p. 8 ✓ “In column (1) in Table 4 , GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase, with GPT only producing a 1.31 (or 29.9%) increase.” |
| E1_t4c2 | supporting | Table 4, col (2) Quality, row GPT only | Linear regression with assessment control |  | 4.375 |  |  |  |  | 385 | 1.329*** | 1.329 | regression_coefficient | points | 0.065 |  |  | *** |  |  | p. 9 ✓ “GPT only \| 1.329*** GPT only (SE) \| (0.065) Control mean \| 4.375 Observations \| 385” |  |
| E1_t4c3 | robustness | Table 4, col (3) Quality, row GPT only | Linear regression with assessment, demographic, and AI-exposure controls |  | 4.375 |  |  |  |  | 385 | 1.337*** | 1.337 | regression_coefficient | points | 0.065 |  |  | *** |  |  | p. 9 ✓ “GPT only \| 1.337*** GPT only (SE) \| (0.065) Control mean \| 4.375 Observations \| 385” |  |
| E1_t10 | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Quality | Mann-Whitney U test |  |  |  |  |  |  |  | 1.307 | 1.307 | mean_difference | points |  |  | 0.0 | <0.000 | MWU = 15,674 |  | p. 15 ✓ “Quality \| 1.307 \| MWU \| 15,674 \| <0.000 \| Rank biserial \| 0.869” |  |

*Why E1_t4c1 is the main estimate:* The text highlights the estimates from column 1 when presenting the primary effect on quality.

### E2 — In task_inside, T2_inside versus C_inside on O_quality_human, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_t4c1 | main | Table 4, col (1) Quality, row GPT + overview | Linear regression, no controls |  | 4.375 |  |  |  |  | 385 | 1.482*** | 1.482 | regression_coefficient | points | 0.061 |  |  | *** |  |  | p. 9 ✓ “GPT + overview \| 1.482*** GPT + overview (SE) \| (0.061) Control mean \| 4.375 Observations \| 385” | p. 8 ✓ “In column (1) in Table 4 , GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase” |
| E2_t4c2 | supporting | Table 4, col (2) Quality, row GPT + overview | Linear regression with assessment control |  | 4.375 |  |  |  |  | 385 | 1.490*** | 1.49 | regression_coefficient | points | 0.057 |  |  | *** |  |  | p. 9 ✓ “GPT + overview \| 1.490*** GPT + overview (SE) \| (0.057) Control mean \| 4.375 Observations \| 385” |  |
| E2_t4c3 | robustness | Table 4, col (3) Quality, row GPT + overview | Linear regression with assessment, demographic, and AI-exposure controls |  | 4.375 |  |  |  |  | 385 | 1.506*** | 1.506 | regression_coefficient | points | 0.061 |  |  | *** |  |  | p. 9 ✓ “GPT + overview \| 1.506*** GPT + overview (SE) \| (0.061) Control mean \| 4.375 Observations \| 385” |  |
| E2_t10 | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Quality | Mann-Whitney U test |  |  |  |  |  |  |  | 1.483 | 1.483 | mean_difference | points |  |  | 0.0 | <0.000 | MWU = 16,079 |  | p. 15 ✓ “Quality \| 1.483 \| MWU \| 16,079 \| <0.000 \| Rank biserial \| 0.963” |  |

*Why E2_t4c1 is the main estimate:* The text highlights the estimates from column 1 when presenting the primary effect on quality.

### E3 — In task_inside, T2_inside versus T1_inside on O_quality_human, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_t4c1 | main | Table 4, col (1) Quality, row GPT = GPT + overview | F-test for equality of coefficients, no controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.014 | 0.014 |  |  | p. 9 ✓ “GPT = GPT + overview \| 0.014” |  |
| E3_t4c2 | supporting | Table 4, col (2) Quality, row GPT = GPT + overview | F-test for equality of coefficients, with assessment control |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.025 | 0.025 |  |  | p. 9 ✓ “GPT = GPT + overview \| 0.025” |  |
| E3_t4c3 | supporting | Table 4, col (3) Quality, row GPT = GPT + overview | F-test for equality of coefficients, with assessment and demographic/AI controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.021 | 0.021 |  |  | p. 9 ✓ “GPT = GPT + overview \| 0.021” |  |

*Why E3_t4c1 is the main estimate:* It is the direct test of difference between the two AI arms for the main specification.

### E4 — In task_inside, T3_inside versus C_inside on O_quality_human, for bottom-half-skill performers

*No estimate mapped.*

### E5 — In task_inside, T3_inside versus C_inside on O_quality_human, for top-half-skill performers

*No estimate mapped.*

### E6 — In task_inside, T1_inside versus C_inside on O_quality_gpt, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_t4c4 | main | Table 4, col (4) Quality (GPT), row GPT only | Linear regression with assessment (GPT) and controls |  | 7.098 |  |  |  |  | 385 | 1.216*** | 1.216 | regression_coefficient | points | 0.059 |  |  | *** |  |  | p. 9 ✓ “GPT only \| 1.216*** GPT only (SE) \| (0.059) Control mean \| 7.098 Observations \| 385” | p. 9 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment and 1.22 above the control group for the GPT-only treatment” |

*Why E6_t4c4 is the main estimate:* This is the only estimate presented in the exhibits for this GPT-scored outcome.

### E7 — In task_inside, T2_inside versus C_inside on O_quality_gpt, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_t4c4 | main | Table 4, col (4) Quality (GPT), row GPT + overview | Linear regression with assessment (GPT) and controls |  | 7.098 |  |  |  |  | 385 | 1.349*** | 1.349 | regression_coefficient | points | 0.058 |  |  | *** |  |  | p. 9 ✓ “GPT + overview \| 1.349*** GPT + overview (SE) \| (0.058) Control mean \| 7.098 Observations \| 385” | p. 9 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment and 1.22 above the control group for the GPT-only treatment” |

*Why E7_t4c4 is the main estimate:* This is the only estimate presented in the exhibits for this GPT-scored outcome.

### E8 — In task_inside, T2_inside versus T1_inside on O_quality_gpt, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_t4c4 | main | Table 4, col (4) Quality (GPT), row GPT = GPT + overview | F-test for equality of coefficients, with assessment and controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.049 | 0.049 |  |  | p. 9 ✓ “GPT = GPT + overview \| 0.049” |  |

*Why E8_t4c4 is the main estimate:* This is the only estimate evaluating the difference between the two AI arms for this outcome.

### E9 — In task_inside, T1_inside versus C_inside on O_completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_t5c1 | main | Table 5, col (1) Percentage Completion, row GPT only | Linear regression, no controls |  | 0.824 |  |  |  |  | 385 | 0.090*** | 0.09 | regression_coefficient | proportion | 0.021 |  |  | *** |  |  | p. 10 ✓ “GPT only \| 0.090*** GPT only (SE) \| (0.021) Control mean \| 0.824 Observations \| 385” | p. 10 ✓ “The control group completed on average 82% of their tasks; those in the GPT + overview group completed about 93%; and those in the GPT-only group completed about 91%.” |
| E9_t5c2 | supporting | Table 5, col (2) Percentage Completion, row GPT only | Linear regression with assessment control |  | 0.824 |  |  |  |  | 385 | 0.088*** | 0.088 | regression_coefficient | proportion | 0.021 |  |  | *** |  |  | p. 10 ✓ “GPT only \| 0.088***” |  |
| E9_t5c3 | supporting | Table 5, col (3) Percentage Completion, row GPT only | Linear regression with assessment and demographic/AI controls |  | 0.824 |  |  |  |  | 385 | 0.082*** | 0.082 | regression_coefficient | proportion | 0.018 |  |  | *** |  |  | p. 10 ✓ “GPT only \| 0.082***” |  |
| E9_t10 | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Completion | t-test |  |  |  |  |  |  |  | 0.090 | 0.09 | mean_difference | proportion |  |  | 0.0 | <0.000 | t-test = 4.349 |  | p. 15 ✓ “Completion \| 0.090 \| t-test \| 4.349 \| <0.000 \| Cohen d \| 0.528” |  |

*Why E9_t5c1 is the main estimate:* The text references this specification implicitly when giving the percentage completed.

### E10 — In task_inside, T2_inside versus C_inside on O_completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_t5c1 | main | Table 5, col (1) Percentage Completion, row GPT + overview | Linear regression, no controls |  | 0.824 |  |  |  |  | 385 | 0.111*** | 0.111 | regression_coefficient | proportion | 0.02 |  |  | *** |  |  | p. 10 ✓ “GPT + overview \| 0.111*** GPT + overview (SE) \| (0.020) Control mean \| 0.824 Observations \| 385” | p. 10 ✓ “The control group completed on average 82% of their tasks; those in the GPT + overview group completed about 93%; and those in the GPT-only group completed about 91%.” |
| E10_t5c2 | supporting | Table 5, col (2) Percentage Completion, row GPT + overview | Linear regression with assessment control |  | 0.824 |  |  |  |  | 385 | 0.109*** | 0.109 | regression_coefficient | proportion | 0.02 |  |  | *** |  |  | p. 10 ✓ “GPT + overview \| 0.109***” |  |
| E10_t5c3 | supporting | Table 5, col (3) Percentage Completion, row GPT + overview | Linear regression with assessment and demographic/AI controls |  | 0.824 |  |  |  |  | 385 | 0.105*** | 0.105 | regression_coefficient | proportion | 0.02 |  |  | *** |  |  | p. 10 ✓ “GPT + overview \| 0.105***” |  |
| E10_t10 | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Completion | t-test |  |  |  |  |  |  |  | 0.111 | 0.111 | mean_difference | proportion |  |  | 0.0 | <0.000 | t-test = 5.583 |  | p. 15 ✓ “Completion \| 0.111 \| t-test \| 5.583 \| <0.000 \| Cohen d \| 0.651” |  |

*Why E10_t5c1 is the main estimate:* The text references this specification implicitly when giving the percentage completed.

### E11 — In task_inside, T2_inside versus T1_inside on O_completion, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_t5c1 | main | Table 5, col (1) Percentage Completion, row GPT = GPT + overview | F-test for equality of coefficients, no controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.282 | 0.282 |  |  | p. 10 ✓ “GPT = GPT + overview \| 0.282” |  |
| E11_t5c2 | supporting | Table 5, col (2) Percentage Completion, row GPT = GPT + overview | F-test for equality of coefficients, with assessment control |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.265 | 0.265 |  |  | p. 10 ✓ “GPT = GPT + overview \| 0.265” |  |
| E11_t5c3 | supporting | Table 5, col (3) Percentage Completion, row GPT = GPT + overview | F-test for equality of coefficients, with assessment and demographic/AI controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.216 | 0.216 |  |  | p. 10 ✓ “GPT = GPT + overview \| 0.216” |  |

*Why E11_t5c1 is the main estimate:* Direct test of difference between the two AI arms for the main specification.

### E12 — In task_inside, T1_inside versus C_inside on O_timing_inside, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_t6c1 | main | Table 6, col (1) Timing, row GPT only | Linear regression, no controls |  | 5023 |  |  |  |  | 385 | -1,388.415*** | -1388.415 | regression_coefficient | seconds | 150.204 |  |  | *** |  |  | p. 11 ✓ “GPT only \| -1,388.415*** GPT only (SE) \| (150.204) Control mean \| 5,023 Observations \| 385” | p. 11 ✓ “and the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds (23.1 minutes or 27.6% faster than the control).” |
| E12_t6c2 | supporting | Table 6, col (2) Timing, row GPT only | Linear regression with assessment control |  | 5023 |  |  |  |  | 385 | -1,356.364*** | -1356.364 | regression_coefficient | seconds | 152.252 |  |  | *** |  |  | p. 11 ✓ “GPT only \| -1,356.364***” |  |
| E12_t6c3 | supporting | Table 6, col (3) Timing, row GPT only | Linear regression with assessment and demographic/AI controls |  | 5023 |  |  |  |  | 385 | -1,351.998*** | -1351.998 | regression_coefficient | seconds | 138.056 |  |  | *** |  |  | p. 11 ✓ “GPT only \| -1,351.998***” |  |
| E12_t10 | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Timing | t-test |  |  |  |  |  |  |  | -1,388.415 | -1388.415 | mean_difference | seconds |  |  | 0.0 | <0.000 | t-test = -9.244 |  | p. 15 ✓ “Timing \| -1,388.415 \| t-test \| -9.244 \| <0.000 \| Cohen d \| -1.679” |  |

*Why E12_t6c1 is the main estimate:* The text directly quotes this estimate as the main timing finding.

### E13 — In task_inside, T2_inside versus C_inside on O_timing_inside, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_t6c1 | main | Table 6, col (1) Timing, row GPT + overview | Linear regression, no controls |  | 5023 |  |  |  |  | 385 | -1,129.143*** | -1129.143 | regression_coefficient | seconds | 135.181 |  |  | *** |  |  | p. 11 ✓ “GPT + overview \| -1,129.143*** GPT + overview (SE) \| (135.181) Control mean \| 5,023 Observations \| 385” | p. 11 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds (18.8 minutes or 22.5% faster than the control)” |
| E13_t6c2 | supporting | Table 6, col (2) Timing, row GPT + overview | Linear regression with assessment control |  | 5023 |  |  |  |  | 385 | -1,105.622*** | -1105.622 | regression_coefficient | seconds | 136.614 |  |  | *** |  |  | p. 11 ✓ “GPT + overview \| -1,105.622***” |  |
| E13_t6c3 | supporting | Table 6, col (3) Timing, row GPT + overview | Linear regression with assessment and demographic/AI controls |  | 5023 |  |  |  |  | 385 | -1,094.640*** | -1094.64 | regression_coefficient | seconds | 129.681 |  |  | *** |  |  | p. 11 ✓ “GPT + overview \| -1,094.640***” |  |
| E13_t10 | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing | t-test |  |  |  |  |  |  |  | -1,129.143 | -1129.143 | mean_difference | seconds |  |  | 0.0 | <0.000 | t-test = -8.352 |  | p. 15 ✓ “Timing \| -1,129.143 \| t-test \| -8.352 \| <0.000 \| Cohen d \| -1.365” |  |

*Why E13_t6c1 is the main estimate:* The text directly quotes this estimate as the main timing finding.

### E14 — In task_inside, T2_inside versus T1_inside on O_timing_inside, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_t6c1 | main | Table 6, col (1) Timing, row GPT = GPT + overview | F-test for equality of coefficients, no controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.137 | 0.137 |  |  | p. 11 ✓ “GPT = GPT + overview \| 0.137” |  |
| E14_t6c2 | supporting | Table 6, col (2) Timing, row GPT = GPT + overview | F-test for equality of coefficients, with assessment control |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.155 | 0.155 |  |  | p. 11 ✓ “GPT = GPT + overview \| 0.155” |  |
| E14_t6c3 | supporting | Table 6, col (3) Timing, row GPT = GPT + overview | F-test for equality of coefficients, with assessment and demographic/AI controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.124 | 0.124 |  |  | p. 11 ✓ “GPT = GPT + overview \| 0.124” |  |

*Why E14_t6c1 is the main estimate:* Direct test of difference between the two AI arms for the main specification.

### E15 — In task_inside, T1_inside versus C_inside on O_quality_individual, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_t11c1 | main | Table 11, col (1) Quality, row GPT only | Linear regression, no controls |  | 4.043 |  |  |  |  | 15404 | 0.471*** | 0.471 | regression_coefficient | points | 0.077 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 0.471*** GPT only (SE) \| (0.077) Control mean \| 4.043 Observations \| 15,404” | p. 16 ✓ “In column (1) in Table 11 , the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively, as compared with 33.9% and 29.9% in the main analysis, respectively.” |
| E15_t11c2 | supporting | Table 11, col (2) Quality, row GPT only | Linear regression with assessment control |  | 4.043 |  |  |  |  | 15404 | 0.491*** | 0.491 | regression_coefficient | points | 0.073 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 0.491***” |  |
| E15_t11c3 | supporting | Table 11, col (3) Quality, row GPT only | Linear regression with assessment and demographic/AI controls |  | 4.043 |  |  |  |  | 15404 | 0.483*** | 0.483 | regression_coefficient | points | 0.073 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 0.483***” |  |

*Why E15_t11c1 is the main estimate:* The text directly references column 1 for the main results on creativity of individual ideas.

### E16 — In task_inside, T2_inside versus C_inside on O_quality_individual, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_t11c1 | main | Table 11, col (1) Quality, row GPT + overview | Linear regression, no controls |  | 4.043 |  |  |  |  | 15404 | 0.566*** | 0.566 | regression_coefficient | points | 0.143 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 0.566*** GPT + overview (SE) \| (0.143) Control mean \| 4.043 Observations \| 15,404” | p. 16 ✓ “In column (1) in Table 11 , the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively” |
| E16_t11c2 | supporting | Table 11, col (2) Quality, row GPT + overview | Linear regression with assessment control |  | 4.043 |  |  |  |  | 15404 | 0.584*** | 0.584 | regression_coefficient | points | 0.138 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 0.584***” |  |
| E16_t11c3 | supporting | Table 11, col (3) Quality, row GPT + overview | Linear regression with assessment and demographic/AI controls |  | 4.043 |  |  |  |  | 15404 | 0.581*** | 0.581 | regression_coefficient | points | 0.131 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 0.581***” |  |

*Why E16_t11c1 is the main estimate:* The text directly references column 1 for the main results on creativity of individual ideas.

### E17 — In task_inside, T2_inside versus T1_inside on O_quality_individual, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_t11c1 | main | Table 11, col (1) Quality, row GPT = GPT + overview | F-test for equality of coefficients, no controls |  |  |  |  |  |  | 15404 |  |  |  |  |  |  | 0.29 | 0.290 |  |  | p. 16 ✓ “GPT = GPT + overview \| 0.290” |  |
| E17_t11c2 | supporting | Table 11, col (2) Quality, row GPT = GPT + overview | F-test for equality of coefficients, with assessment control |  |  |  |  |  |  | 15404 |  |  |  |  |  |  | 0.302 | 0.302 |  |  | p. 16 ✓ “GPT = GPT + overview \| 0.302” |  |
| E17_t11c3 | supporting | Table 11, col (3) Quality, row GPT = GPT + overview | F-test for equality of coefficients, with assessment and demographic/AI controls |  |  |  |  |  |  | 15404 |  |  |  |  |  |  | 0.216 | 0.216 |  |  | p. 16 ✓ “GPT = GPT + overview \| 0.216” |  |

*Why E17_t11c1 is the main estimate:* Direct test of difference between the two AI arms for the main specification.

### E18 — In task_inside, T1_inside versus C_inside on O_quality_design, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_t12c1 | main | Table 12, col (1) Quality, row GPT only | Linear regression, no controls |  | 4.498 |  |  |  |  | 385 | 1.613*** | 1.613 | regression_coefficient | points | 0.072 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 1.613*** GPT only (SE) \| (0.072) Control mean \| 4.498 Observations \| 385” |  |
| E18_t12c2 | supporting | Table 12, col (2) Quality, row GPT only | Linear regression with assessment control |  | 4.498 |  |  |  |  | 385 | 1.616*** | 1.616 | regression_coefficient | points | 0.071 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 1.616***” |  |
| E18_t12c3 | supporting | Table 12, col (3) Quality, row GPT only | Linear regression with assessment and demographic/AI controls |  | 4.498 |  |  |  |  | 385 | 1.629*** | 1.629 | regression_coefficient | points | 0.071 |  |  | *** |  |  | p. 16 ✓ “GPT only \| 1.629***” |  |

*Why E18_t12c1 is the main estimate:* This column presents the unadjusted effect for the overall quality graded by independent design experts.

### E19 — In task_inside, T2_inside versus C_inside on O_quality_design, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_t12c1 | main | Table 12, col (1) Quality, row GPT + overview | Linear regression, no controls |  | 4.498 |  |  |  |  | 385 | 1.748*** | 1.748 | regression_coefficient | points | 0.067 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 1.748*** GPT + overview (SE) \| (0.067) Control mean \| 4.498 Observations \| 385” |  |
| E19_t12c2 | supporting | Table 12, col (2) Quality, row GPT + overview | Linear regression with assessment control |  | 4.498 |  |  |  |  | 385 | 1.753*** | 1.753 | regression_coefficient | points | 0.063 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 1.753***” |  |
| E19_t12c3 | supporting | Table 12, col (3) Quality, row GPT + overview | Linear regression with assessment and demographic/AI controls |  | 4.498 |  |  |  |  | 385 | 1.775*** | 1.775 | regression_coefficient | points | 0.066 |  |  | *** |  |  | p. 16 ✓ “GPT + overview \| 1.775***” |  |

*Why E19_t12c1 is the main estimate:* This column presents the unadjusted effect for the overall quality graded by independent design experts.

### E20 — In task_inside, T2_inside versus T1_inside on O_quality_design, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_t12c1 | main | Table 12, col (1) Quality, row GPT = GPT + overview | F-test for equality of coefficients, no controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.07 | 0.070 |  |  | p. 16 ✓ “GPT = GPT + overview \| 0.070” |  |
| E20_t12c2 | supporting | Table 12, col (2) Quality, row GPT = GPT + overview | F-test for equality of coefficients, with assessment control |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.06 | 0.060 |  |  | p. 16 ✓ “GPT = GPT + overview \| 0.060” |  |
| E20_t12c3 | supporting | Table 12, col (3) Quality, row GPT = GPT + overview | F-test for equality of coefficients, with assessment and demographic/AI controls |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.049 | 0.049 |  |  | p. 16 ✓ “GPT = GPT + overview \| 0.049” |  |

*Why E20_t12c1 is the main estimate:* Direct test of difference between the two AI arms for the main specification.

### E21 — In task_outside, T1_outside versus C_outside on O_correctness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_t7c1 | main | Table 7, col (1) Correctness, row GPT only | Linear regression, no controls |  | 0.844 |  |  |  |  | 373 | -0.139*** | -0.139 | regression_coefficient | proportion | 0.053 |  |  | *** |  |  | p. 12 ✓ “GPT only \| -0.139*** GPT only (SE) \| (0.053) Control mean \| 0.844 Observations \| 373” | p. 12 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease (24.5% versus 13.9%).” |
| E21_t7c2 | supporting | Table 7, col (2) Correctness, row GPT only | Linear regression with assessment control |  | 0.844 |  |  |  |  | 373 | -0.145*** | -0.145 | regression_coefficient | proportion | 0.052 |  |  | *** |  |  | p. 12 ✓ “GPT only \| -0.145***” |  |
| E21_t7c3 | supporting | Table 7, col (3) Correctness, row GPT only | Linear regression with assessment and demographic/AI controls |  | 0.844 |  |  |  |  | 373 | -0.145*** | -0.145 | regression_coefficient | proportion | 0.053 |  |  | *** |  |  | p. 12 ✓ “GPT only \| -0.145***” |  |
| E21_t10 | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Correctness | Chi-squared test |  |  |  |  |  |  |  | -0.139 | -0.139 | mean_difference | proportion |  |  | 0.002 | 0.002 | Chi squared = 9.481 |  | p. 15 ✓ “Correctness \| -0.139 \| Chi squared \| 9.481 \| 0.002 \| Cohen h \| -0.337” |  |

*Why E21_t7c1 is the main estimate:* The text references this unadjusted linear probability model specification directly.

### E22 — In task_outside, T2_outside versus C_outside on O_correctness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_t7c1 | main | Table 7, col (1) Correctness, row GPT + overview | Linear regression, no controls |  | 0.844 |  |  |  |  | 373 | -0.245*** | -0.245 | regression_coefficient | proportion | 0.054 |  |  | *** |  |  | p. 12 ✓ “GPT + overview \| -0.245*** GPT + overview (SE) \| (0.054) Control mean \| 0.844 Observations \| 373” | p. 12 ✓ “with the GPT + overview group recording a more pronounced decrease (24.5% versus 13.9%).” |
| E22_t7c2 | supporting | Table 7, col (2) Correctness, row GPT + overview | Linear regression with assessment control |  | 0.844 |  |  |  |  | 373 | -0.245*** | -0.245 | regression_coefficient | proportion | 0.054 |  |  | *** |  |  | p. 12 ✓ “GPT + overview \| -0.245***” |  |
| E22_t7c3 | supporting | Table 7, col (3) Correctness, row GPT + overview | Linear regression with assessment and demographic/AI controls |  | 0.844 |  |  |  |  | 373 | -0.248*** | -0.248 | regression_coefficient | proportion | 0.054 |  |  | *** |  |  | p. 12 ✓ “GPT + overview \| -0.248***” |  |
| E22_t10 | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Correctness | Chi-squared test |  |  |  |  |  |  |  | -0.245 | -0.245 | mean_difference | proportion |  |  | 0.0 | <0.000 | Chi squared = 17.874 |  | p. 15 ✓ “Correctness \| -0.245 \| Chi squared \| 17.874 \| <0.000 \| Cohen h \| -0.560” |  |

*Why E22_t7c1 is the main estimate:* The text references this unadjusted linear probability model specification directly.

### E23 — In task_outside, T2_outside versus T1_outside on O_correctness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_t7c1 | main | Table 7, col (1) Correctness, row GPT = GPT + overview | F-test for equality of coefficients, no controls |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.082 | 0.082 |  |  | p. 12 ✓ “GPT = GPT + overview \| 0.082” |  |
| E23_t7c2 | supporting | Table 7, col (2) Correctness, row GPT = GPT + overview | F-test for equality of coefficients, with assessment control |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.095 | 0.095 |  |  | p. 12 ✓ “GPT = GPT + overview \| 0.095” |  |
| E23_t7c3 | supporting | Table 7, col (3) Correctness, row GPT = GPT + overview | F-test for equality of coefficients, with assessment and demographic/AI controls |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.088 | 0.088 |  |  | p. 12 ✓ “GPT = GPT + overview \| 0.088” |  |

*Why E23_t7c1 is the main estimate:* Direct test of difference between the two AI arms for the main specification.

### E24 — In task_outside, T3_outside versus C_outside on O_correctness, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_text | main | text | Difference in means |  | 0.845 |  |  |  |  |  | decrease of 19 percentage points | -0.19 | mean_difference | percentage points |  |  |  |  |  |  | p. 12 ✓ “Subjects in the control group were correct about this exercise about 84.5% of the time, but the AI conditions scored at 60% and 70.6% (an average decrease of 19 percentage points when combining the AI treatment conditions and comparing them with the control condition).” |  |

*Why E24_text is the main estimate:* This is the only estimate of the combined AI treatment effect on correctness outside the frontier.

### E25 — In task_outside, T1_outside versus C_outside on O_timing_outside, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_t8c1 | main | Table 8, col (1) Timing, row GPT only | Linear regression, no controls |  | 2260 |  |  |  |  | 373 | -407.329*** | -407.329 | regression_coefficient | seconds | 121.833 |  |  | *** |  |  | p. 13 ✓ “GPT only \| -407.329*** GPT only (SE) \| (121.833) Control mean \| 2,260 Observations \| 373” | p. 13 ✓ “and more than 6 minutes less for GPT only (a decrease of 18% in time spent compared with the control mean)” |
| E25_t8c2 | supporting | Table 8, col (2) Timing, row GPT only | Linear regression with assessment control |  | 2260 |  |  |  |  | 373 | -279.837*** | -279.837 | regression_coefficient | seconds | 95.751 |  |  | *** |  |  | p. 13 ✓ “GPT only \| -279.837***” |  |
| E25_t8c3 | supporting | Table 8, col (3) Timing, row GPT only | Linear regression with assessment and demographic/AI controls |  | 2260 |  |  |  |  | 373 | -287.775*** | -287.775 | regression_coefficient | seconds | 97.945 |  |  | *** |  |  | p. 13 ✓ “GPT only \| -287.775***” |  |
| E25_t10 | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Timing | t-test |  |  |  |  |  |  |  | -407.329 | -407.329 | mean_difference | seconds |  |  | 0.001 | 0.001 | t-test = -3.343 |  | p. 15 ✓ “Timing \| -407.329 \| t-test \| -3.343 \| 0.001 \| Cohen d \| -0.444” |  |

*Why E25_t8c1 is the main estimate:* The text directly quotes this estimate as the main timing finding outside the frontier.

### E26 — In task_outside, T2_outside versus C_outside on O_timing_outside, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_t8c1 | main | Table 8, col (1) Timing, row GPT + overview | Linear regression, no controls |  | 2260 |  |  |  |  | 373 | -689.191*** | -689.191 | regression_coefficient | seconds | 115.266 |  |  | *** |  |  | p. 13 ✓ “GPT + overview \| -689.191*** GPT + overview (SE) \| (115.266) Control mean \| 2,260 Observations \| 373” | p. 13 ✓ “more than 11 minutes less for GPT + overview (a 30% decrease in time spent compared with the control mean)” |
| E26_t8c2 | supporting | Table 8, col (2) Timing, row GPT + overview | Linear regression with assessment control |  | 2260 |  |  |  |  | 373 | -671.526*** | -671.526 | regression_coefficient | seconds | 94.987 |  |  | *** |  |  | p. 13 ✓ “GPT + overview \| -671.526***” |  |
| E26_t8c3 | supporting | Table 8, col (3) Timing, row GPT + overview | Linear regression with assessment and demographic/AI controls |  | 2260 |  |  |  |  | 373 | -677.139*** | -677.139 | regression_coefficient | seconds | 96.131 |  |  | *** |  |  | p. 13 ✓ “GPT + overview \| -677.139***” |  |
| E26_t10 | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing | t-test |  |  |  |  |  |  |  | -689.191 | -689.191 | mean_difference | seconds |  |  | 0.0 | <0.000 | t-test = -5.980 |  | p. 15 ✓ “Timing \| -689.191 \| t-test \| -5.980 \| <0.000 \| Cohen d \| -0.752” |  |

*Why E26_t8c1 is the main estimate:* The text directly quotes this estimate as the main timing finding outside the frontier.

### E27 — In task_outside, T2_outside versus T1_outside on O_timing_outside, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_t8c1 | main | Table 8, col (1) Timing, row GPT = GPT + overview | F-test for equality of coefficients, no controls |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.022 | 0.022 |  |  | p. 13 ✓ “GPT = GPT + overview \| 0.022” |  |
| E27_t8c2 | supporting | Table 8, col (2) Timing, row GPT = GPT + overview | F-test for equality of coefficients, with assessment control |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.0 | 0.000 |  |  | p. 13 ✓ “GPT = GPT + overview \| 0.000” |  |
| E27_t8c3 | supporting | Table 8, col (3) Timing, row GPT = GPT + overview | F-test for equality of coefficients, with assessment and demographic/AI controls |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.0 | 0.000 |  |  | p. 13 ✓ “GPT = GPT + overview \| 0.000” |  |

*Why E27_t8c1 is the main estimate:* Direct test of difference between the two AI arms for the main specification.

### E28 — In task_outside, T1_outside versus C_outside on O_coherence, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_t9c1 | main | Table 9, col (1) Subjective Coherence Quality, row GPT only | Linear regression, no controls |  | 5.856 |  |  |  |  | 372 | 1.046*** | 1.046 | regression_coefficient | points | 0.289 |  |  | *** |  |  | p. 14 ✓ “GPT only \| 1.046*** GPT only (SE) \| (0.289) Control mean \| 5.856 Observations \| 372” | p. 14 ✓ “with GPT only increasing the score by 1.05 points (a 17.9% increase over the control mean)” |
| E28_t9c2 | supporting | Table 9, col (2) Subjective Coherence Quality, row GPT only | Linear regression with assessment control and demographic controls |  | 5.856 |  |  |  |  | 372 | 0.926*** | 0.926 | regression_coefficient | points | 0.263 |  |  | *** |  |  | p. 14 ✓ “GPT only \| 0.926***” |  |
| E28_t10 | robustness | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Subjective Coherence Quality | MWU test |  |  |  |  |  |  |  | 1.046 | 1.046 | mean_difference | points |  |  | 0.0 | <0.000 | MWU = 10,021 |  | p. 15 ✓ “Subjective Coherence Quality \| 1.046 \| MWU \| 10,021 \| <0.000 \| Rank biserial \| 0.317” |  |

*Why E28_t9c1 is the main estimate:* The text highlights the estimates from column 1 when presenting the primary effect on coherence quality.

### E29 — In task_outside, T2_outside versus C_outside on O_coherence, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_t9c1 | main | Table 9, col (1) Subjective Coherence Quality, row GPT + overview | Linear regression, no controls |  | 5.856 |  |  |  |  | 372 | 1.475*** | 1.475 | regression_coefficient | points | 0.242 |  |  | *** |  |  | p. 14 ✓ “GPT + overview \| 1.475*** GPT + overview (SE) \| (0.242) Control mean \| 5.856 Observations \| 372” | p. 14 ✓ “Column (1) in Table 9 shows that the treatment GPT + overview leads to a 1.47-point-greater score (a 25.1% increase over the control mean)” |
| E29_t9c2 | supporting | Table 9, col (2) Subjective Coherence Quality, row GPT + overview | Linear regression with assessment control and demographic controls |  | 5.856 |  |  |  |  | 372 | 1.330*** | 1.33 | regression_coefficient | points | 0.229 |  |  | *** |  |  | p. 14 ✓ “GPT + overview \| 1.330***” |  |
| E29_t10 | robustness | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Subjective Coherence Quality | MWU test |  |  |  |  |  |  |  | 1.475 | 1.475 | mean_difference | points |  |  | 0.0 | <0.000 | MWU = 11,400 |  | p. 15 ✓ “Subjective Coherence Quality \| 1.475 \| MWU \| 11,400 \| <0.000 \| Rank biserial \| 0.414” |  |

*Why E29_t9c1 is the main estimate:* The text highlights the estimates from column 1 when presenting the primary effect on coherence quality.

### E30 — In task_outside, T2_outside versus T1_outside on O_coherence, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_t9c1 | main | Table 9, col (1) Subjective Coherence Quality, row GPT = GPT + overview | F-test for equality of coefficients, no controls |  |  |  |  |  |  | 372 |  |  |  |  |  |  | 0.098 | 0.098 |  |  | p. 14 ✓ “GPT = GPT + overview \| 0.098” |  |
| E30_t9c2 | supporting | Table 9, col (2) Subjective Coherence Quality, row GPT = GPT + overview | F-test for equality of coefficients, with assessment control and demographic controls |  |  |  |  |  |  | 372 |  |  |  |  |  |  | 0.103 | 0.103 |  |  | p. 14 ✓ “GPT = GPT + overview \| 0.103” |  |

*Why E30_t9c1 is the main estimate:* Direct test of difference between the two AI arms for the main specification.

### E31 — In task_outside, T1_outside versus C_outside on O_coherence, for incorrect response

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_t9c3 | main | Table 9, col (3) Subjective Coherence Quality, row GPT only | Linear regression with assessment and demographic controls, restricted to incorrect responses |  | 5.325 |  |  |  |  | 105 | 1.777** | 1.777 | regression_coefficient | points | 0.805 |  |  | ** |  |  | p. 14 ✓ “GPT only \| 1.777** GPT only (SE) \| (0.805) Control mean \| 5.325 Observations \| 105” |  |

*Why E31_t9c3 is the main estimate:* This is the only estimate presented for the incorrect subgroup in the exhibits.

### E32 — In task_outside, T2_outside versus C_outside on O_coherence, for incorrect response

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_t9c3 | main | Table 9, col (3) Subjective Coherence Quality, row GPT + overview | Linear regression with assessment and demographic controls, restricted to incorrect responses |  | 5.325 |  |  |  |  | 105 | 1.448** | 1.448 | regression_coefficient | points | 0.718 |  |  | ** |  |  | p. 14 ✓ “GPT + overview \| 1.448** GPT + overview (SE) \| (0.718) Control mean \| 5.325 Observations \| 105” |  |

*Why E32_t9c3 is the main estimate:* This is the only estimate presented for the incorrect subgroup in the exhibits.

### E33 — In task_outside, T2_outside versus T1_outside on O_coherence, for incorrect response

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_t9c3 | main | Table 9, col (3) Subjective Coherence Quality, row GPT = GPT + overview | F-test for equality of coefficients, restricted to incorrect responses |  |  |  |  |  |  | 105 |  |  |  |  |  |  | 0.531 | 0.531 |  |  | p. 14 ✓ “GPT = GPT + overview \| 0.531” |  |

*Why E33_t9c3 is the main estimate:* Direct test of difference between the two AI arms for this subgroup.

### E34 — In task_outside, T1_outside versus C_outside on O_coherence, for correct response

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_t9c4 | main | Table 9, col (4) Subjective Coherence Quality, row GPT only | Linear regression with assessment and demographic controls, restricted to correct responses |  | 5.954 |  |  |  |  | 267 | 0.724** | 0.724 | regression_coefficient | points | 0.285 |  |  | ** |  |  | p. 14 ✓ “GPT only \| 0.724** GPT only (SE) \| (0.285) Control mean \| 5.954 Observations \| 267” |  |

*Why E34_t9c4 is the main estimate:* This is the only estimate presented for the correct subgroup in the exhibits.

### E35 — In task_outside, T2_outside versus C_outside on O_coherence, for correct response

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_t9c4 | main | Table 9, col (4) Subjective Coherence Quality, row GPT + overview | Linear regression with assessment and demographic controls, restricted to correct responses |  | 5.954 |  |  |  |  | 267 | 1.493*** | 1.493 | regression_coefficient | points | 0.248 |  |  | *** |  |  | p. 14 ✓ “GPT + overview \| 1.493*** GPT + overview (SE) \| (0.248) Control mean \| 5.954 Observations \| 267” |  |

*Why E35_t9c4 is the main estimate:* This is the only estimate presented for the correct subgroup in the exhibits.

### E36 — In task_outside, T2_outside versus T1_outside on O_coherence, for correct response

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_t9c4 | main | Table 9, col (4) Subjective Coherence Quality, row GPT = GPT + overview | F-test for equality of coefficients, restricted to correct responses |  |  |  |  |  |  | 267 |  |  |  |  |  |  | 0.007 | 0.007 |  |  | p. 14 ✓ “GPT = GPT + overview \| 0.007” |  |

*Why E36_t9c4 is the main estimate:* Direct test of difference between the two AI arms for this subgroup.

### Estimands without a number

- E4: Figure 4 shows a bar chart of the results for bottom-half-skill performers but does not report numerical effect estimates, and the text does not state the numbers.
- E5: Figure 4 shows a bar chart of the results for top-half-skill performers but does not report numerical effect estimates, and the text does not state the numbers.

### Effect estimates in the exhibits that belong to no estimand

- Table 4, Row 'Assessment', Columns '(2) Quality' and '(3) Quality': The association between performance on the assessment task and human-graded performance on the experimental task
- Table 5, Row 'Percentage Completion (Assess)', Column '(3) Percentage Completion': The association between task completion on the assessment task and task completion on the experimental task
- Table 7, Row 'Female', Column '(2) Correctness': The association between identifying as female and providing the correct strategic recommendation outside the frontier

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "lab_rct" (p. 2 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2023 (p. 5 ✓) |
| period_start_month | null |
| period_end_year | 2023 (p. 5 ✓) |
| period_end_month | null |
| sample_size | 758 (p. 5 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "yes" (p. 7 ✓) |
| focus_topic | ["productivity"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study focuses on the heterogeneous effects of generative AI (GPT-4) on different types of knowledge work tasks within management consulting." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "conceptualizing a footwear idea" |
| task_label | "ideation" (p. 7 ✓) |
| soc_major_group | "13" (p. 3 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Inside)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 130 (p. 7 ✗) |
| arm_description | "No AI support" (p. 7 ✓) |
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
| control_type | null (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 129 (p. 7 ✗) |
| arm_description | "Access to an AI tool based on GPT-4" (p. 7 ✓) |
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
| control_type | null (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 126 (p. 7 ✗) |
| arm_description | "Access to GPT-4 tool and supplementary prompt engineering overview" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI treated combined (Inside)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Access to GPT-4 tool (with or without overview)" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "brand analysis" |
| task_label | "problem_solving_reasoning" (p. 12 ✗) |
| soc_major_group | "13" (p. 3 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Control (Outside)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 129 (p. 7 ✗) |
| arm_description | "No AI support" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "GPT only (Outside)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 119 (p. 7 ✗) |
| arm_description | "Access to an AI tool based on GPT-4" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "GPT + overview (Outside)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 125 (p. 7 ✗) |
| arm_description | "Access to GPT-4 tool and supplementary prompt engineering overview" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "AI treated combined (Outside)" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Access to GPT-4 tool (with or without overview)" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

2 task(s), 8 arm(s), 113 result row(s) (22 reference-arm rows, 56 marked main). Quotes found: 320/328.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Response quality (human graders) | full sample |  | reference | ✓ |  | 4.375 |  |  |  |  | Table 4, col (1) Quality, row GPT only |
| T1 | T1 | C | Response quality (human graders) | full sample |  | main | ✓ |  |  |  | 1.307*** | 0.067 | *** | Table 4, col (1) Quality, row GPT only |
| T1 | T1 | C | Response quality (human graders) | full sample |  | supporting |  |  |  |  | 1.329*** | 0.065 | *** | Table 4, col (2) Quality, row GPT only |
| T1 | T1 | C | Response quality (human graders) | full sample |  | robustness |  |  |  |  | 1.337*** | 0.065 | *** | Table 4, col (3) Quality, row GPT only |
| T1 | T1 | C | Response quality (human graders) | full sample |  | robustness |  |  |  |  | 1.307 |  | <0.000 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Quality |
| T1 | T2 | C | Response quality (human graders) | full sample |  | main | ✓ |  |  |  | 1.482*** | 0.061 | *** | Table 4, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Response quality (human graders) | full sample |  | supporting |  |  |  |  | 1.490*** | 0.057 | *** | Table 4, col (2) Quality, row GPT + overview |
| T1 | T2 | C | Response quality (human graders) | full sample |  | robustness |  |  |  |  | 1.506*** | 0.061 | *** | Table 4, col (3) Quality, row GPT + overview |
| T1 | T2 | C | Response quality (human graders) | full sample |  | robustness |  |  |  |  | 1.483 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Quality |
| T1 | T1 |  | Response quality (human graders) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) Quality, row GPT = GPT + overview |
| T1 | T2 | T1 | Response quality (human graders) | full sample |  | main | ✓ |  |  |  |  |  | 0.014 | Table 4, col (1) Quality, row GPT = GPT + overview |
| T1 | T2 | T1 | Response quality (human graders) | full sample |  | supporting |  |  |  |  |  |  | 0.025 | Table 4, col (2) Quality, row GPT = GPT + overview |
| T1 | T2 | T1 | Response quality (human graders) | full sample |  | supporting |  |  |  |  |  |  | 0.021 | Table 4, col (3) Quality, row GPT = GPT + overview |
| T1 | C |  | Response quality (GPT) | full sample |  | reference | ✓ |  | 7.098 |  |  |  |  | Table 4, col (4) Quality (GPT), row GPT only |
| T1 | T1 | C | Response quality (GPT) | full sample |  | main | ✓ |  |  |  | 1.216*** | 0.059 | *** | Table 4, col (4) Quality (GPT), row GPT only |
| T1 | T2 | C | Response quality (GPT) | full sample |  | main | ✓ |  |  |  | 1.349*** | 0.058 | *** | Table 4, col (4) Quality (GPT), row GPT + overview |
| T1 | T1 |  | Response quality (GPT) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (4) Quality (GPT), row GPT = GPT + overview |
| T1 | T2 | T1 | Response quality (GPT) | full sample |  | main | ✓ |  |  |  |  |  | 0.049 | Table 4, col (4) Quality (GPT), row GPT = GPT + overview |
| T1 | C |  | Percentage Completion | full sample |  | reference | ✓ |  | 0.824 |  |  |  |  | Table 5, col (1) Percentage Completion, row GPT only |
| T1 | T1 | C | Percentage Completion | full sample |  | main | ✓ |  |  |  | 0.090*** | 0.021 | *** | Table 5, col (1) Percentage Completion, row GPT only |
| T1 | T1 | C | Percentage Completion | full sample |  | supporting |  |  |  |  | 0.088*** | 0.021 | *** | Table 5, col (2) Percentage Completion, row GPT only |
| T1 | T1 | C | Percentage Completion | full sample |  | supporting |  |  |  |  | 0.082*** | 0.018 | *** | Table 5, col (3) Percentage Completion, row GPT only |
| T1 | T1 | C | Percentage Completion | full sample |  | robustness |  |  |  |  | 0.090 |  | <0.000 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Completion |
| T1 | T2 | C | Percentage Completion | full sample |  | main | ✓ |  |  |  | 0.111*** | 0.02 | *** | Table 5, col (1) Percentage Completion, row GPT + overview |
| T1 | T2 | C | Percentage Completion | full sample |  | supporting |  |  |  |  | 0.109*** | 0.02 | *** | Table 5, col (2) Percentage Completion, row GPT + overview |
| T1 | T2 | C | Percentage Completion | full sample |  | supporting |  |  |  |  | 0.105*** | 0.02 | *** | Table 5, col (3) Percentage Completion, row GPT + overview |
| T1 | T2 | C | Percentage Completion | full sample |  | robustness |  |  |  |  | 0.111 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Completion |
| T1 | T1 |  | Percentage Completion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Percentage Completion, row GPT = GPT + overview |
| T1 | T2 | T1 | Percentage Completion | full sample |  | main | ✓ |  |  |  |  |  | 0.282 | Table 5, col (1) Percentage Completion, row GPT = GPT + overview |
| T1 | T2 | T1 | Percentage Completion | full sample |  | supporting |  |  |  |  |  |  | 0.265 | Table 5, col (2) Percentage Completion, row GPT = GPT + overview |
| T1 | T2 | T1 | Percentage Completion | full sample |  | supporting |  |  |  |  |  |  | 0.216 | Table 5, col (3) Percentage Completion, row GPT = GPT + overview |
| T1 | C |  | Timing | full sample |  | reference | ✓ |  | 5023 |  |  |  |  | Table 6, col (1) Timing, row GPT only |
| T1 | T1 | C | Timing | full sample |  | main | ✓ |  |  |  | -1,388.415*** | 150.204 | *** | Table 6, col (1) Timing, row GPT only |
| T1 | T1 | C | Timing | full sample |  | supporting |  |  |  |  | -1,356.364*** | 152.252 | *** | Table 6, col (2) Timing, row GPT only |
| T1 | T1 | C | Timing | full sample |  | supporting |  |  |  |  | -1,351.998*** | 138.056 | *** | Table 6, col (3) Timing, row GPT only |
| T1 | T1 | C | Timing | full sample |  | robustness |  |  |  |  | -1,388.415 |  | <0.000 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Timing |
| T1 | T2 | C | Timing | full sample |  | main | ✓ |  |  |  | -1,129.143*** | 135.181 | *** | Table 6, col (1) Timing, row GPT + overview |
| T1 | T2 | C | Timing | full sample |  | supporting |  |  |  |  | -1,105.622*** | 136.614 | *** | Table 6, col (2) Timing, row GPT + overview |
| T1 | T2 | C | Timing | full sample |  | supporting |  |  |  |  | -1,094.640*** | 129.681 | *** | Table 6, col (3) Timing, row GPT + overview |
| T1 | T2 | C | Timing | full sample |  | robustness |  |  |  |  | -1,129.143 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing |
| T1 | T1 |  | Timing | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) Timing, row GPT = GPT + overview |
| T1 | T2 | T1 | Timing | full sample |  | main | ✓ |  |  |  |  |  | 0.137 | Table 6, col (1) Timing, row GPT = GPT + overview |
| T1 | T2 | T1 | Timing | full sample |  | supporting |  |  |  |  |  |  | 0.155 | Table 6, col (2) Timing, row GPT = GPT + overview |
| T1 | T2 | T1 | Timing | full sample |  | supporting |  |  |  |  |  |  | 0.124 | Table 6, col (3) Timing, row GPT = GPT + overview |
| T1 | C |  | Creativity of individual ideas | full sample |  | reference | ✓ |  | 4.043 |  |  |  |  | Table 11, col (1) Quality, row GPT only |
| T1 | T1 | C | Creativity of individual ideas | full sample |  | main | ✓ |  |  |  | 0.471*** | 0.077 | *** | Table 11, col (1) Quality, row GPT only |
| T1 | T1 | C | Creativity of individual ideas | full sample |  | supporting |  |  |  |  | 0.491*** | 0.073 | *** | Table 11, col (2) Quality, row GPT only |
| T1 | T1 | C | Creativity of individual ideas | full sample |  | supporting |  |  |  |  | 0.483*** | 0.073 | *** | Table 11, col (3) Quality, row GPT only |
| T1 | T2 | C | Creativity of individual ideas | full sample |  | main | ✓ |  |  |  | 0.566*** | 0.143 | *** | Table 11, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Creativity of individual ideas | full sample |  | supporting |  |  |  |  | 0.584*** | 0.138 | *** | Table 11, col (2) Quality, row GPT + overview |
| T1 | T2 | C | Creativity of individual ideas | full sample |  | supporting |  |  |  |  | 0.581*** | 0.131 | *** | Table 11, col (3) Quality, row GPT + overview |
| T1 | T1 |  | Creativity of individual ideas | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (1) Quality, row GPT = GPT + overview |
| T1 | T2 | T1 | Creativity of individual ideas | full sample |  | main | ✓ |  |  |  |  |  | 0.29 | Table 11, col (1) Quality, row GPT = GPT + overview |
| T1 | T2 | T1 | Creativity of individual ideas | full sample |  | supporting |  |  |  |  |  |  | 0.302 | Table 11, col (2) Quality, row GPT = GPT + overview |
| T1 | T2 | T1 | Creativity of individual ideas | full sample |  | supporting |  |  |  |  |  |  | 0.216 | Table 11, col (3) Quality, row GPT = GPT + overview |
| T1 | C |  | Overall quality (design experts) | full sample |  | reference | ✓ |  | 4.498 |  |  |  |  | Table 12, col (1) Quality, row GPT only |
| T1 | T1 | C | Overall quality (design experts) | full sample |  | main | ✓ |  |  |  | 1.613*** | 0.072 | *** | Table 12, col (1) Quality, row GPT only |
| T1 | T1 | C | Overall quality (design experts) | full sample |  | supporting |  |  |  |  | 1.616*** | 0.071 | *** | Table 12, col (2) Quality, row GPT only |
| T1 | T1 | C | Overall quality (design experts) | full sample |  | supporting |  |  |  |  | 1.629*** | 0.071 | *** | Table 12, col (3) Quality, row GPT only |
| T1 | T2 | C | Overall quality (design experts) | full sample |  | main | ✓ |  |  |  | 1.748*** | 0.067 | *** | Table 12, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Overall quality (design experts) | full sample |  | supporting |  |  |  |  | 1.753*** | 0.063 | *** | Table 12, col (2) Quality, row GPT + overview |
| T1 | T2 | C | Overall quality (design experts) | full sample |  | supporting |  |  |  |  | 1.775*** | 0.066 | *** | Table 12, col (3) Quality, row GPT + overview |
| T1 | T1 |  | Overall quality (design experts) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (1) Quality, row GPT = GPT + overview |
| T1 | T2 | T1 | Overall quality (design experts) | full sample |  | main | ✓ |  |  |  |  |  | 0.07 | Table 12, col (1) Quality, row GPT = GPT + overview |
| T1 | T2 | T1 | Overall quality (design experts) | full sample |  | supporting |  |  |  |  |  |  | 0.06 | Table 12, col (2) Quality, row GPT = GPT + overview |
| T1 | T2 | T1 | Overall quality (design experts) | full sample |  | supporting |  |  |  |  |  |  | 0.049 | Table 12, col (3) Quality, row GPT = GPT + overview |
| T2 | T4 |  | Correctness | full sample |  | reference | ✓ |  | 0.844 |  |  |  |  | Table 7, col (1) Correctness, row GPT only |
| T2 | T5 | T4 | Correctness | full sample |  | main | ✓ |  |  |  | -0.139*** | 0.053 | *** | Table 7, col (1) Correctness, row GPT only |
| T2 | T5 | T4 | Correctness | full sample |  | supporting |  |  |  |  | -0.145*** | 0.052 | *** | Table 7, col (2) Correctness, row GPT only |
| T2 | T5 | T4 | Correctness | full sample |  | supporting |  |  |  |  | -0.145*** | 0.053 | *** | Table 7, col (3) Correctness, row GPT only |
| T2 | T5 | T4 | Correctness | full sample |  | robustness |  |  |  |  | -0.139 |  | 0.002 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Correctness |
| T2 | T6 | T4 | Correctness | full sample |  | main | ✓ |  |  |  | -0.245*** | 0.054 | *** | Table 7, col (1) Correctness, row GPT + overview |
| T2 | T6 | T4 | Correctness | full sample |  | supporting |  |  |  |  | -0.245*** | 0.054 | *** | Table 7, col (2) Correctness, row GPT + overview |
| T2 | T6 | T4 | Correctness | full sample |  | supporting |  |  |  |  | -0.248*** | 0.054 | *** | Table 7, col (3) Correctness, row GPT + overview |
| T2 | T6 | T4 | Correctness | full sample |  | robustness |  |  |  |  | -0.245 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Correctness |
| T2 | T5 |  | Correctness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Correctness, row GPT = GPT + overview |
| T2 | T6 | T5 | Correctness | full sample |  | main | ✓ |  |  |  |  |  | 0.082 | Table 7, col (1) Correctness, row GPT = GPT + overview |
| T2 | T6 | T5 | Correctness | full sample |  | supporting |  |  |  |  |  |  | 0.095 | Table 7, col (2) Correctness, row GPT = GPT + overview |
| T2 | T6 | T5 | Correctness | full sample |  | supporting |  |  |  |  |  |  | 0.088 | Table 7, col (3) Correctness, row GPT = GPT + overview |
| T2 | T7 | T4 | Correctness | full sample |  | main | ✓ |  |  |  | decrease of 19 percentage points |  |  | text |
| T2 | T4 |  | Timing | full sample |  | reference | ✓ |  | 2260 |  |  |  |  | Table 8, col (1) Timing, row GPT only |
| T2 | T5 | T4 | Timing | full sample |  | main | ✓ |  |  |  | -407.329*** | 121.833 | *** | Table 8, col (1) Timing, row GPT only |
| T2 | T5 | T4 | Timing | full sample |  | supporting |  |  |  |  | -279.837*** | 95.751 | *** | Table 8, col (2) Timing, row GPT only |
| T2 | T5 | T4 | Timing | full sample |  | supporting |  |  |  |  | -287.775*** | 97.945 | *** | Table 8, col (3) Timing, row GPT only |
| T2 | T5 | T4 | Timing | full sample |  | robustness |  |  |  |  | -407.329 |  | 0.001 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Timing |
| T2 | T6 | T4 | Timing | full sample |  | main | ✓ |  |  |  | -689.191*** | 115.266 | *** | Table 8, col (1) Timing, row GPT + overview |
| T2 | T6 | T4 | Timing | full sample |  | supporting |  |  |  |  | -671.526*** | 94.987 | *** | Table 8, col (2) Timing, row GPT + overview |
| T2 | T6 | T4 | Timing | full sample |  | supporting |  |  |  |  | -677.139*** | 96.131 | *** | Table 8, col (3) Timing, row GPT + overview |
| T2 | T6 | T4 | Timing | full sample |  | robustness |  |  |  |  | -689.191 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing |
| T2 | T5 |  | Timing | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1) Timing, row GPT = GPT + overview |
| T2 | T6 | T5 | Timing | full sample |  | main | ✓ |  |  |  |  |  | 0.022 | Table 8, col (1) Timing, row GPT = GPT + overview |
| T2 | T6 | T5 | Timing | full sample |  | supporting |  |  |  |  |  |  | 0.0 | Table 8, col (2) Timing, row GPT = GPT + overview |
| T2 | T6 | T5 | Timing | full sample |  | supporting |  |  |  |  |  |  | 0.0 | Table 8, col (3) Timing, row GPT = GPT + overview |
| T2 | T4 |  | Subjective coherence quality | full sample |  | reference | ✓ |  | 5.856 |  |  |  |  | Table 9, col (1) Subjective Coherence Quality, row GPT only |
| T2 | T5 | T4 | Subjective coherence quality | full sample |  | main | ✓ |  |  |  | 1.046*** | 0.289 | *** | Table 9, col (1) Subjective Coherence Quality, row GPT only |
| T2 | T5 | T4 | Subjective coherence quality | full sample |  | supporting |  |  |  |  | 0.926*** | 0.263 | *** | Table 9, col (2) Subjective Coherence Quality, row GPT only |
| T2 | T5 | T4 | Subjective coherence quality | full sample |  | robustness |  |  |  |  | 1.046 |  | <0.000 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Subjective Coherence Quality |
| T2 | T6 | T4 | Subjective coherence quality | full sample |  | main | ✓ |  |  |  | 1.475*** | 0.242 | *** | Table 9, col (1) Subjective Coherence Quality, row GPT + overview |
| T2 | T6 | T4 | Subjective coherence quality | full sample |  | supporting |  |  |  |  | 1.330*** | 0.229 | *** | Table 9, col (2) Subjective Coherence Quality, row GPT + overview |
| T2 | T6 | T4 | Subjective coherence quality | full sample |  | robustness |  |  |  |  | 1.475 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Subjective Coherence Quality |
| T2 | T5 |  | Subjective coherence quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (1) Subjective Coherence Quality, row GPT = GPT + overview |
| T2 | T6 | T5 | Subjective coherence quality | full sample |  | main | ✓ |  |  |  |  |  | 0.098 | Table 9, col (1) Subjective Coherence Quality, row GPT = GPT + overview |
| T2 | T6 | T5 | Subjective coherence quality | full sample |  | supporting |  |  |  |  |  |  | 0.103 | Table 9, col (2) Subjective Coherence Quality, row GPT = GPT + overview |
| T2 | T4 |  | Subjective coherence quality | incorrect response |  | reference | ✓ |  | 5.325 |  |  |  |  | Table 9, col (3) Subjective Coherence Quality, row GPT only |
| T2 | T5 | T4 | Subjective coherence quality | incorrect response |  | main | ✓ |  |  |  | 1.777** | 0.805 | ** | Table 9, col (3) Subjective Coherence Quality, row GPT only |
| T2 | T6 | T4 | Subjective coherence quality | incorrect response |  | main | ✓ |  |  |  | 1.448** | 0.718 | ** | Table 9, col (3) Subjective Coherence Quality, row GPT + overview |
| T2 | T5 |  | Subjective coherence quality | incorrect response |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (3) Subjective Coherence Quality, row GPT = GPT + overview |
| T2 | T6 | T5 | Subjective coherence quality | incorrect response |  | main | ✓ |  |  |  |  |  | 0.531 | Table 9, col (3) Subjective Coherence Quality, row GPT = GPT + overview |
| T2 | T4 |  | Subjective coherence quality | correct response |  | reference | ✓ |  | 5.954 |  |  |  |  | Table 9, col (4) Subjective Coherence Quality, row GPT only |
| T2 | T5 | T4 | Subjective coherence quality | correct response |  | main | ✓ |  |  |  | 0.724** | 0.285 | ** | Table 9, col (4) Subjective Coherence Quality, row GPT only |
| T2 | T6 | T4 | Subjective coherence quality | correct response |  | main | ✓ |  |  |  | 1.493*** | 0.248 | *** | Table 9, col (4) Subjective Coherence Quality, row GPT + overview |
| T2 | T5 |  | Subjective coherence quality | correct response |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (4) Subjective Coherence Quality, row GPT = GPT + overview |
| T2 | T6 | T5 | Subjective coherence quality | correct response |  | main | ✓ |  |  |  |  |  | 0.007 | Table 9, col (4) Subjective Coherence Quality, row GPT = GPT + overview |

### Checks: 14 failing, 78 warnings

- **fail** `tasks[0].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 7): "GPT + overview N | GPT + overview Mean | GPT + overview SD | GPT only N | GPT only Mean | GPT only SD | Control N"
- **fail** `tasks[0].arms[1].n_arm` quote_not_found: quote not found in the PDF text (p. 7): "GPT + overview N | GPT + overview Mean | GPT + overview SD | GPT only N | GPT only Mean | GPT only SD | Control N"
- **fail** `tasks[0].arms[2].n_arm` quote_not_found: quote not found in the PDF text (p. 7): "GPT + overview N | GPT + overview Mean | GPT + overview SD | GPT only N | GPT only Mean | GPT only SD | Control N"
- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 12): "analyzing brand performance using insights from interviews and financial data to provide strategic recommendations."
- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 12): "analyze the company’s brand performance... use insights from interviews and financial data to provide recommendations to"
- **fail** `tasks[1].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 7): "GPT + overview N | GPT + overview Mean | GPT + overview SD | GPT only N | GPT only Mean | GPT only SD | Control N"
- **fail** `tasks[1].arms[1].n_arm` quote_not_found: quote not found in the PDF text (p. 7): "GPT + overview N | GPT + overview Mean | GPT + overview SD | GPT only N | GPT only Mean | GPT only SD | Control N"
- **fail** `tasks[1].arms[2].n_arm` quote_not_found: quote not found in the PDF text (p. 7): "GPT + overview N | GPT + overview Mean | GPT + overview SD | GPT only N | GPT only Mean | GPT only SD | Control N"
- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 130 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 129 does not appear in its quote
- **fail** `tasks[0].arms[2].n_arm` number_not_in_quote: n_arm = 126 does not appear in its quote
- **fail** `tasks[1].arms[0].n_arm` number_not_in_quote: n_arm = 129 does not appear in its quote
- **fail** `tasks[1].arms[1].n_arm` number_not_in_quote: n_arm = 119 does not appear in its quote
- **fail** `tasks[1].arms[2].n_arm` number_not_in_quote: n_arm = 125 does not appear in its quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 152.252 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 138.056 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 136.614 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 129.681 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.073 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.073 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.138 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 0.131 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.071 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 0.071 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 0.052 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.053 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- …
