# Split extraction, a trial — Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality (43d60f4bf29e)

Four passes run 2026-11-30 23:27 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 51,274 input and 14,539 output tokens, about $0.28. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Inside the frontier | Participants conceptualized a footwear idea for niche markets and delineated every step involved, spanning creativity, analytical thinking, writing proficiency, and persuasiveness tasks. | 385 BCG consultants | p. 8 ✓ “participants were tasked with conceptualizing a footwear idea for niche markets and delineating every step involved” |
| T2 | Outside the frontier | Participants analyzed a company's brand performance using insights from interviews and financial data to provide strategic recommendations. | 373 BCG consultants | p. 13 ✓ “analyze the company’s brand performance. Similarly to the assessment task, participants used insights from interviews and financial data to provide recommendations” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Baseline Assessment (Inside) | Baseline task without AI | BCG consultants | 385 | p. 10 ✓ “Observations \| 385” | p. 6 ✗ “Initially, participants undertook a task without the aid of AI, establishing a baseline for performance” |
| C2 | T1 | yes | no_ai_concurrent | Control (Inside) | Proceeded without AI support | BCG consultants | 130 | p. 6 ✓ “Control N \| 130” | p. 7 ✓ “The first group (a control condition) proceeded without AI support.” |
| T1 | T1 |  |  | GPT only (Inside) | Assistance of an AI tool based on GPT-4 | BCG consultants | 129 | p. 6 ✓ “GPT only N \| 129” | p. 7 ✓ “The second group (“GPT only”) had the assistance of an AI tool based on GPT-4.” |
| T2 | T1 |  |  | GPT + overview (Inside) | Same AI tool but also received a supplementary prompt engineering overview | BCG consultants | 126 | p. 6 ✓ “GPT + overview N \| 126” | p. 7 ✓ “The third group (“GPT + overview”) utilized the same AI tool but also received a supplementary prompt engineering overview” |
| T3 | T1 |  |  | AI-treated pooled (Inside) | Either GPT only or GPT + overview | BCG consultants assigned to AI conditions |  |  | p. 11 ✓ “segmenting subjects exposed to one of the two AI conditions into two distinct categories” |
| C3 | T2 | yes | no_ai_concurrent | Control (Outside) | Proceeded without AI support | BCG consultants | 129 | p. 6 ✓ “Control N \| 129” | p. 7 ✓ “The first group (a control condition) proceeded without AI support.” |
| T4 | T2 |  |  | GPT only (Outside) | Assistance of an AI tool based on GPT-4 | BCG consultants | 119 | p. 6 ✓ “GPT only N \| 119” | p. 7 ✓ “The second group (“GPT only”) had the assistance of an AI tool based on GPT-4.” |
| T5 | T2 |  |  | GPT + overview (Outside) | Same AI tool but also received a supplementary prompt engineering overview | BCG consultants | 125 | p. 6 ✓ “GPT + overview N \| 125” | p. 7 ✓ “The third group (“GPT + overview”) utilized the same AI tool but also received a supplementary prompt engineering overview” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Quality (Human Graded) | 1-10 scale | up | performance | rating | productivity_quality | output | Rated by MBA graders on creativity, analytical thinking, writing proficiency, or persuasiveness | p. 9 ✓ “Each subject’s responses were rated by MBA graders on creativity, analytical thinking, writing proficiency, or persuasiveness depending on the specific question.” |
| O2 | Quality (GPT Graded) | Score | up | performance | rating | productivity_quality | output | Independently scored by GPT-4 | p. 8 ✓ “As an additional assessment, we utilized GPT-4 to independently score subjects’ responses.” |
| O3 | Percentage Completion | Percentage | up | performance | completion_share | productivity_time | worker | Percentage of 18 subtasks successfully completed | p. 11 ✓ “The dependent variable across all columns is the percentage of subtasks (of 18) that subjects successfully completed.” |
| O4 | Timing (Inside the frontier) | Seconds | down | performance | duration | productivity_time | worker | Total number of seconds taken to reach the final question | p. 12 ✓ “The dependent variable represents the total number of seconds that subjects took to reach the final question” |
| O5 | Correctness | Binary indicator (0/1) | up | performance | pass_rate | productivity_quality | output | Whether the subject provided an accurate recommendation | p. 13 ✓ “our primary evaluation metric is “correctness,” which is represented as a binary variable, where a value of one indicates that subjects provided an accurate recommendation” |
| O6 | Timing (Outside the frontier) | Seconds | down | performance | duration | productivity_time | worker | How long subjects spent on the task before submission | p. 13 ✓ “Timing, which represents how long subjects spent on the task calculated in seconds.” |
| O7 | Subjective Coherence Quality | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by graders based on how well arguments were structured and supported | p. 14 ✓ “Subjective coherence quality, captures how well arguments were structured and supported as assessed on a 1–10 scale.” |
| O8 | Quality (Individual Ideas) | 1-10 scale | up | performance | rating | productivity_quality | output | Creativity of each individual shoe design idea rated by student evaluators | p. 15 ✓ “Graders were instructed to rate the creativity of each idea on a scale from 1 to 10” |
| O9 | Quality (Design Experts) | 1-10 scale | up | performance | rating | productivity_quality | output | Each question graded by two of three independent shoe design experts | p. 16 ✓ “each question for every participant was graded by two of the three experts.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 4, Table 10, Figure 3, Figure 7 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (Human Graded). | p. 9 ✓ “with GPT only producing a 1.31 (or 29.9%) increase.” |
| E2 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 4, Table 10, Figure 3, Figure 7 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (Human Graded). | p. 9 ✓ “GPT + overview leads to a 1.48 increase in scores over the control mean” |
| E3 | T1 | T2 vs T1 | O1 | full sample |  | ai_vs_ai |  | Table 2, Table 4 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (Human Graded). | p. 10 ✓ “The bottom of Table 4 displays a p-value that tests whether the effects of receiving GPT + overview were equivalent to those of being assigned to GPT only” |
| E4 | T1 | T3 vs C | O1 | Bottom-half skills |  | pre_vs_post |  | Figure 4 | In Inside the frontier, AI-treated pooled (Inside) versus Baseline Assessment (Inside) on Quality (Human Graded), for Bottom-half skills. | p. 11 ✓ “we observed performance enhancements in the experimental task for both groups when leveraging GPT-4.” |
| E5 | T1 | T3 vs C | O1 | Top-half skills |  | pre_vs_post |  | Figure 4 | In Inside the frontier, AI-treated pooled (Inside) versus Baseline Assessment (Inside) on Quality (Human Graded), for Top-half skills. | p. 11 ✓ “Note that the top-half-skill performers also received a significant boost” |
| E6 | T1 | T3 vs C | O1 | Bottom-half skills vs Top-half skills |  | interaction |  | Figure 4 | In Inside the frontier, AI-treated pooled (Inside) versus Baseline Assessment (Inside) on Quality (Human Graded), for Bottom-half skills vs Top-half skills. | p. 11 ✓ “although not as much as the bottom-half-skill performers.” |
| E7 | T1 | T1 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 4 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (GPT Graded). | p. 9 ✓ “1.22 above the control group for the GPT-only treatment” |
| E8 | T1 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 4 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (GPT Graded). | p. 9 ✓ “coefficients of 1.35 above the control group for the GPT + overview treatment” |
| E9 | T1 | T2 vs T1 | O2 | full sample |  | ai_vs_ai |  | Table 4 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (GPT Graded). | p. 10 ✓ “column (4) utilizes the GPT-evaluated metric. ... The bottom of the table displays p-values from an F-test” |
| E10 | T1 | T1 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5, Table 10, Figure 7 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Percentage Completion. | p. 11 ✓ “those in the GPT-only group completed about 91%.” |
| E11 | T1 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5, Table 10, Figure 7 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Percentage Completion. | p. 11 ✓ “those in the GPT + overview group completed about 93%” |
| E12 | T1 | T2 vs T1 | O3 | full sample |  | ai_vs_ai |  | Table 2, Table 5 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Percentage Completion. | p. 11 ✓ “directly comparing the two AI treatments reveals that the difference in their impacts is not statistically significant.” |
| E13 | T1 | T1 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 2, Table 6, Table 10, Figure 7 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Timing (Inside the frontier). | p. 12 ✓ “the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds” |
| E14 | T1 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 2, Table 6, Table 10, Figure 7 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Timing (Inside the frontier). | p. 12 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds” |
| E15 | T1 | T2 vs T1 | O4 | full sample |  | ai_vs_ai |  | Table 2, Table 6 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Timing (Inside the frontier). | p. 12 ✓ “Table 6 uses this Timing variable as the dependent variable. ... The bottom of the table displays p-values from an F-test comparing” |
| E16 | T2 | T4 vs C3 | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table 7, Table 10, Figure 5, Figure 7 | In Outside the frontier, GPT only (Outside) versus Control (Outside) on Correctness. | p. 13 ✓ “GPT only—show a significant negative impact” |
| E17 | T2 | T5 vs C3 | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table 7, Table 10, Figure 5, Figure 7 | In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Correctness. | p. 13 ✓ “with the GPT + overview group recording a more pronounced decrease” |
| E18 | T2 | T5 vs T4 | O5 | full sample |  | ai_vs_ai |  | Table 2, Table 7 | In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Correctness. | p. 13 ✓ “When directly comparing the two treatments, the difference in their impacts is statistically significant at the 10% level” |
| E19 | T2 | T4 vs C3 | O6 | full sample |  | ai_vs_no_ai |  | Table 2, Table 8, Table 10, Figure 7 | In Outside the frontier, GPT only (Outside) versus Control (Outside) on Timing (Outside the frontier). | p. 13 ✓ “and more than 6 minutes less for GPT only” |
| E20 | T2 | T5 vs C3 | O6 | full sample |  | ai_vs_no_ai |  | Table 2, Table 8, Table 10, Figure 7 | In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Timing (Outside the frontier). | p. 13 ✓ “more than 11 minutes less for GPT + overview” |
| E21 | T2 | T5 vs T4 | O6 | full sample |  | ai_vs_ai |  | Table 2, Table 8 | In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Timing (Outside the frontier). | p. 13 ✓ “Comparing the two coefficients reveals that GPT + overview recorded a more substantial—and statistically significant—decrease in time” |
| E22 | T2 | T4 vs C3 | O7 | full sample |  | ai_vs_no_ai |  | Table 2, Table 9, Table 10, Figure 7 | In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality. | p. 14 ✓ “with GPT only increasing the score by 1.05 points” |
| E23 | T2 | T5 vs C3 | O7 | full sample |  | ai_vs_no_ai |  | Table 2, Table 9, Table 10, Figure 7 | In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality. | p. 14 ✓ “the treatment GPT + overview leads to a 1.47-point-greater score” |
| E24 | T2 | T5 vs T4 | O7 | full sample |  | ai_vs_ai |  | Table 2, Table 9 | In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality. | p. 15 ✓ “This table examines the effects of introducing GPT-4 on the subjective coherence quality of the recommendations provided in the experimental task outside the frontier.” |
| E25 | T2 | T4 vs C3 | O7 | Incorrect |  | ai_vs_no_ai |  | Table 9, Figure 6 | In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for Incorrect. | p. 14 ✓ “Table 9 repeats the specification in column (2) in Table 9 for the subset of participants with incorrect answers” |
| E26 | T2 | T5 vs C3 | O7 | Incorrect |  | ai_vs_no_ai |  | Table 9, Figure 6 | In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for Incorrect. | p. 14 ✓ “In both instances, the effects of using AI are positive.” |
| E27 | T2 | T5 vs T4 | O7 | Incorrect |  | ai_vs_ai |  | Table 9 | In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for Incorrect. | p. 15 ✓ “Column (3) takes into account only subjects who provided an incorrect response to the experimental task.” |
| E28 | T2 | T4 vs C3 | O7 | Correct |  | ai_vs_no_ai |  | Table 9, Figure 6 | In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for Correct. | p. 14 ✓ “and column (4) in Table 9 does the same for those with correct answers.” |
| E29 | T2 | T5 vs C3 | O7 | Correct |  | ai_vs_no_ai |  | Table 9, Figure 6 | In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for Correct. | p. 15 ✓ “Column (4) takes into account only those who provided a correct response.” |
| E30 | T2 | T5 vs T4 | O7 | Correct |  | ai_vs_ai |  | Table 9 | In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for Correct. | p. 14 ✓ “Figure 6 illustrates subjective coherence quality conditional on whether participants ultimately solved the problem correctly.” |
| E31 | T1 | T1 vs C2 | O8 | full sample |  | ai_vs_no_ai |  | Table 11 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (Individual Ideas). | p. 17 ✓ “In column (1) in Table 11 , the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively” |
| E32 | T1 | T2 vs C2 | O8 | full sample |  | ai_vs_no_ai |  | Table 11 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (Individual Ideas). | p. 17 ✓ “As expected, both treatments—GPT + overview and GPT only—demonstrate positive effects across all specifications.” |
| E33 | T1 | T2 vs T1 | O8 | full sample |  | ai_vs_ai |  | Table 11 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (Individual Ideas). | p. 17 ✓ “although this difference is not statistically significant in any of the specifications.” |
| E34 | T1 | T1 vs C2 | O9 | full sample |  | ai_vs_no_ai |  | Table 12 | In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (Design Experts). | p. 18 ✓ “both the GPT + overview and GPT-only treatments show a significant and substantial improvement in the quality of work produced” |
| E35 | T1 | T2 vs C2 | O9 | full sample |  | ai_vs_no_ai |  | Table 12 | In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (Design Experts). | p. 18 ✓ “The effect sizes are larger than those observed in the main analysis, reinforcing our conclusion that AI assistance enhances the quality” |
| E36 | T1 | T2 vs T1 | O9 | full sample |  | ai_vs_ai |  | Table 12 | In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (Design Experts). | p. 15 ✓ “The findings are entirely consistent with the results reported in the main paper and in fact, demonstrate even stronger positive Table 10. Test Statistics and Effect” |

## b. The exhibits as printed

### Table 1 (p. 6) — Summary Statistics by Demographics and Experimental Conditions

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Inside the frontier**

**Panel A: Inside the frontier**
| Variable | GPT + overview (A) N | GPT + overview (A) Mean | GPT + overview (A) SD | GPT only (B) N | GPT only (B) Mean | GPT only (B) SD | Control (C) N | Control (C) Mean | Control (C) SD | p-values (A  B, A  C, B  C) |
|---|---|---|---|---|---|---|---|---|---|---|
| Female | 126 | 0.27 | 0.45 | 129 | 0.34 | 0.48 | 130 | 0.34 | 0.48 | 0.22, 0.23, 0.96 |
| English | 126 | 0.57 | 0.50 | 129 | 0.57 | 0.50 | 130 | 0.58 | 0.49 | 0.93, 0.83, 0.76 |
| Tenure | 126 | 0.56 | 0.50 | 129 | 0.53 | 0.50 | 130 | 0.52 | 0.50 | 0.56, 0.44, 0.85 |
| Location | 126 | 0.33 | 0.47 | 129 | 0.32 | 0.47 | 130 | 0.32 | 0.47 | 0.90, 0.86, 0.97 |
| Tech Openness | 126 | 0.59 | 0.49 | 129 | 0.65 | 0.48 | 130 | 0.61 | 0.49 | 0.30, 0.74, 0.47 |

**Panel Panel B: Outside the frontier**

**Panel B: Outside the frontier**
| Variable | GPT + overview (A) N | GPT + overview (A) Mean | GPT + overview (A) SD | GPT only (B) N | GPT only (B) Mean | GPT only (B) SD | Control (C) N | Control (C) Mean | Control (C) SD | p-values (A  B, A  C, B  C) |
|---|---|---|---|---|---|---|---|---|---|---|
| Female | 125 | 0.35 | 0.48 | 118 | 0.33 | 0.47 | 129 | 0.32 | 0.47 | 0.73, 0.57, 0.83 |
| English | 125 | 0.57 | 0.50 | 118 | 0.59 | 0.49 | 129 | 0.54 | 0.50 | 0.69, 0.69, 0.42 |
| Tenure | 125 | 0.56 | 0.50 | 118 | 0.50 | 0.50 | 129 | 0.55 | 0.50 | 0.35, 0.88, 0.43 |
| Location | 125 | 0.29 | 0.45 | 118 | 0.31 | 0.46 | 129 | 0.33 | 0.47 | 0.77, 0.52, 0.73 |
| Tech Openness | 125 | 0.57 | 0.50 | 118 | 0.64 | 0.48 | 129 | 0.63 | 0.49 | 0.28, 0.33, 0.90 |

**Panel Panel C: Inside  outside; p-values**

**Panel C: Inside  outside; p-values**
| Variable | GPT + overview (A) | GPT only (B) | Control (C) |
|---|---|---|---|
| Female | 0.16 | 0.86 | 0.72 |
| English | 0.96 | 0.67 | 0.50 |
| Tenure | 0.96 | 0.67 | 0.57 |
| Location | 0.52 | 0.83 | 0.86 |
| Tech Openness | 0.76 | 0.80 | 0.74 |

*Notes:* Notes. This table provides a breakdown of demographic characteristics for subjects across conditions. For each category, we report total sample size (N), mean values, and standard deviations (SDs) to detail the distribution and variability of the data. All p-values are from two-sided t-tests of equality of means. None are significant at the 5% level.

### Table 2 (p. 7) — Summary Statistics—Performance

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
| Female | 0.153*** | 0.156*** | 0.042 |  |
| Female (SE) | (0.057) | (0.057) | (0.049) |  |
| English Native | 0.066 | 0.070 | 0.097* |  |
| English Native (SE) | (0.061) | (0.063) | (0.055) |  |
| Low Tenure | 0.045 | 0.045 | 0.018 |  |
| Low Tenure (SE) | (0.052) | (0.054) | (0.048) |  |
| Location | 0.029 | 0.029 | 0.050 |  |
| Location (SE) | (0.067) | (0.069) | (0.061) |  |
| Tech Openness | 0.068 | 0.067 | 0.065 |  |
| Tech Openness (SE) | (0.056) | (0.063) | (0.058) |  |
| AI-exposure controls |  |  | Yes | Yes |
| R2 | 0.610 | 0.642 | 0.646 | 0.639 |
| GPT  GPT + overview | 0.014 | 0.025 | 0.021 | 0.049 |
| Control mean | 4.375 | 4.375 | 4.375 | 7.098 |
| Observations | 385 | 385 | 385 | 385 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the quality of the responses for the experimental task inside the frontier. Each column displays the results of a distinct linear regression model. Columns (1)–(3) have the average response quality as their dependent variable; each response was independently graded by three human evaluators. In contrast, column (4) uses the average response quality in the experimental task as determined by GPT. Columns (2) and (3) incorporate the average response quality from the assessment task as graded by human evaluators, whereas column (4) utilizes the GPT- evaluated metric. Columns (3) and (4) add seven presurvey AI- exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:1 0; **p < 0:0 5; ***p < 0:01.

### Table 5 (p. 10) — Inside the Frontier—Completion

Cells found on the page: 41/41 (table_cells).

| Variable | (1) Percentage Completion | (2) Percentage Completion | (3) Percentage Completion |
|---|---|---|---|
| GPT + overview | 0.111*** | 0.109*** | 0.105*** |
| GPT + overview (SE) | (0.020) | (0.020) | (0.020) |
| GPT only | 0.090*** | 0.088*** | 0.082*** |
| GPT only (SE) | (0.021) | (0.021) | (0.018) |
| Assessment |  | 0.007 | 0.006 |
| Assessment (SE) |  | (0.013) | (0.011) |
| Female |  |  | 0.001 |
| Female (SE) |  |  | (0.018) |
| English Native |  |  | 0.014 |
| English Native (SE) |  |  | (0.020) |
| Low Tenure |  |  | 0.025 |
| Low Tenure (SE) |  |  | (0.017) |
| Location |  |  | 0.021 |
| Location (SE) |  |  | (0.020) |
| Tech Openness |  |  | 0.017 |
| Tech Openness (SE) |  |  | (0.017) |
| Percentage Completion (Assess) |  |  | 0.367*** |
| Percentage Completion (Assess) (SE) |  |  | (0.052) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.083 | 0.100 | 0.303 |
| GPT  GPT + overview | 0.282 | 0.265 | 0.216 |
| Control mean | 0.824 | 0.824 | 0.824 |
| Observations | 385 | 385 | 385 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the subject’s task completion for the experimental task inside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is the percentage of subtasks (of 18) that subjects successfully completed. Columns (2) and (3) use the average response quality in the assessment task as evaluated by two human graders as a control. Column (3) additionally includes the percentage of completed questions in the assessment task and seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five- point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:10; ***p < 0:01.

### Table 6 (p. 11) — Inside the Frontier—Timing

Cells found on the page: 41/41 (table_cells).

| Variable | (1) Timing | (2) Timing | (3) Timing |
|---|---|---|---|
| GPT + overview | 1,129.143*** | 1,105.622*** | 1,094.640*** |
| GPT + overview (SE) | (135.181) | (136.614) | (129.681) |
| GPT only | 1,388.415*** | 1,356.364*** | 1,351.998*** |
| GPT only (SE) | (150.204) | (152.252) | (138.056) |
| Assessment |  | 159.955* | 0.376 |
| Assessment (SE) |  | (88.270) | (81.973) |
| Female |  |  | 53.466 |
| Female (SE) |  |  | (141.422) |
| English Native |  |  | 70.594 |
| English Native (SE) |  |  | (147.939) |
| Low Tenure |  |  | 89.041 |
| Low Tenure (SE) |  |  | (128.835) |
| Location |  |  | 45.125 |
| Location (SE) |  |  | (151.060) |
| Tech Openness |  |  | 45.955 |
| Tech Openness (SE) |  |  | (132.155) |
| Timing (Assessment) |  |  | 1.474*** |
| Timing (Assessment) (SE) |  |  | (0.183) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.196 | 0.206 | 0.345 |
| GPT  GPT + overview | 0.137 | 0.155 | 0.124 |
| Control mean | 5,023 | 5,023 | 5,023 |
| Observations | 385 | 385 | 385 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on timing the experimental task inside the frontier. The dependent variable represents the total number of seconds that subjects took to reach the final question (question 18). Each column displays the results of a distinct linear regression model. Columns (2) and (3) use the average response quality in the assessment task as evaluated by two human graders as a control. Column (3) additionally includes the timing necessary to reach the last question in the assessment task as well as seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image- generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:1 0; ***p < 0:0 1.

### Table 7 (p. 12) — Outside the Frontier—Correctness

Cells found on the page: 39/39 (table_cells).

| Variable | (1) Correctness | (2) Correctness | (3) Correctness |
|---|---|---|---|
| GPT + overview | 0.245*** | 0.245*** | 0.248*** |
| GPT + overview (SE) | (0.054) | (0.054) | (0.054) |
| GPT only | 0.139*** | 0.145*** | 0.145*** |
| GPT only (SE) | (0.053) | (0.052) | (0.053) |
| Assessment |  | 0.109** | 0.117** |
| Assessment (SE) |  | (0.046) | (0.047) |
| Female |  |  | 0.063 |
| Female (SE) |  |  | (0.050) |
| English Native |  |  | 0.096** |
| English Native (SE) |  |  | (0.046) |
| Low Tenure |  |  | 0.118*** |
| Low Tenure (SE) |  |  | (0.045) |
| Location |  |  | 0.098* |
| Location (SE) |  |  | (0.052) |
| Tech Openness |  |  | 0.012 |
| Tech Openness (SE) |  |  | (0.050) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.051 | 0.099 | 0.109 |
| GPT  GPT + overview | 0.082 | 0.095 | 0.088 |
| Control mean | 0.844 | 0.844 | 0.844 |
| Observations | 373 | 373 | 373 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the correctness of the responses for the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is a binary indicator for whether the subject provided the correct strategic recommendation (1  correct, 0  incorrect). Columns (2) and (3) include a binary correctness metric from the assessment task as graded by human evaluators and a set of controls. Column (3) additionally includes seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text- generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:1 0; **p < 0:0 5; ***p < 0:01.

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

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the time that subjects spent completing the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is Timing, which is defined as the number of seconds that subjects spent on the task before submission. Columns (2) and (3) include the timing of the assessment task and a set of controls. Column (3) additionally includes seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image- generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. ***p < 0:0 1.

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

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the subjective coherence quality of the recommendations provided in the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is Subjective Coherence Quality, which is measured on a 1–10 scale. Column (2) includes the Subjective Coherence Quality of the assessment task, a set of controls, and seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. Columns (3) and (4) run the same regression as column (2) using different samples. Column (3) takes into account only subjects who provided an incorrect response to the experimental task. Column (4) takes into account only those who provided a correct response. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT- only treatment. All regressions include robust standard errors. *p < 0:1 0; **p < 0:05; ***p < 0:01.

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

*Notes:* Notes. This table reports results for the inside-the-frontier quality outcome using only responses to question 1. The dependent variable is overall quality of the idea measured on a standardized scale and evaluated by human graders. Each column displays the results of a distinct linear regression model. Columns (2) and (3) incorporate the average response quality from the assessment task and a set of controls. Column (3) includes seven presurvey AI-exposure controls. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. **p < 0:05; ***p < 0:01.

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

*Notes:* Notes. This table replicates the inside-the-frontier quality analysis using evaluations provided by a new set of design expert graders. The dependent variable is overall quality measured on a standardized scale. The specifications parallel those in the main inside-the-frontier quality analysis. Robust standard errors are reported in parentheses. *p < 0:1 0; **p < 0:0 5; ***p < 0:01.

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

- p. 4 ✓ “The study included 758 BCG consultants (~7% of their individual-contributor consulting workforce) performing knowledge work.” — Sample size of consultants
- p. 4 ✓ “Approximately half of the participants (385 subjects) tackled a series of tasks that prompted them to conceptualize and develop new products, focusing on aspects such as creativity, analytical skills, persuasiveness, and writing.” — Sample size assigned to inside-the-frontier tasks
- p. 4 ✓ “The other half (373 subjects) engaged in business problem-solving tasks using quantitative data, customer and company interviews, and a persuasive writing component.” — Sample size assigned to outside-the-frontier tasks
- p. 7 ✓ “Participants responded to a total of 18 tasks (or as many as they could within the given time).” — Number of subtasks inside the frontier
- p. 8 ✓ “In column (1) in Table 4 , GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase, with GPT only producing a 1.31 (or 29.9%) increase.” — Effect of AI on score quality
- p. 8 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment and 1.22 above the control group for the GPT-only treatment, corresponding to 19% and 17.1% improvements in performance, respectively.” — Effect of AI on GPT-graded score quality
- p. 10 ✓ “On average, these coefficients indicate a 12.2% increase in completion rates.” — Effect of AI on task completion rate
- p. 10 ✓ “The control group completed on average 82% of their tasks; those in the GPT + overview group completed about 93%; and those in the GPT-only group completed about 91%.” — Task completion rates by experimental group
- p. 11 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds (18.8 minutes or 22.5% faster than the control), and the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds (23.1 minutes or 27.6% faster than the control).” — Effect of AI on task completion time
- p. 11 ✓ “Not only did using AI increase the number of subtasks completed by more than 12%, it also enhanced the quality of the responses by an average of 32%.” — Overall effect of AI on task completion and quality
- p. 12 ✓ “Subjects in the control group were correct about this exercise about 84.5% of the time, but the AI conditions scored at 60% and 70.6% (an average decrease of 19 percentage points when combining the AI treatment conditions and comparing them with the control condition).” — Correctness rates outside the frontier
- p. 12 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease (24.5% versus 13.9%).” — Effect of AI treatments on correctness outside the frontier
- p. 12 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent: more than 11 minutes less for GPT + overview (a 30% decrease in time spent compared with the control mean) and more than 6 minutes less for GPT only (a decrease of 18% in time spent compared with the control mean).” — Effect of AI treatments on time spent outside the frontier
- p. 13 ✓ “Column (1) in Table 9 shows that the treatment GPT + overview leads to a 1.47-point-greater score (a 25.1% increase over the control mean), with GPT only increasing the score by 1.05 points (a 17.9% increase over the control mean).” — Effect of AI on subjective coherence quality
- p. 15 ✓ “In column (1) in Table 11 , the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively, as compared with 33.9% and 29.9% in the main analysis, respectively.” — Effect of AI on individual shoe idea creativity scores
- p. 17 ✓ “Across 18 realistic business tasks—ranging from creative to analytical tasks—AI significantly improved performance and quality for every model specification, increasing speed by more than 25%, performance by more than 30%, and task completion by more than 12%.” — Summary of positive AI effects on inside-the-frontier tasks
- p. 17 ✓ “However, for a task outside the frontier, subjects using AI were 19 percentage points less likely to produce correct solutions.” — Summary of negative AI effects on outside-the-frontier tasks

## c. The estimates mapped to the estimands

### E1 — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (Human Graded).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T2 | supporting | Table 2, panel Inside the frontier: Performance, row Quality | Raw means. | 130 | 4.38 | 0.45 | 129 | 5.68 | 0.61 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✗ “Quality” |  |
| E1_T4_c1 | main | Table 4, col (1) Quality, row GPT only | Linear regression without covariates. |  | 4.375 |  |  |  |  | 385 | 1.307*** | 1.307 | regression_coefficient | points | 0.067 |  |  |  |  | robust | p. 9 ✓ “GPT only \| 1.307*** \| 1.329*** \| 1.337*** \| 1.216*** \|” | p. 8 ✓ “In column (1) in Table 4 , GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase, with GPT only producing a 1.31 (or 29.9%) increase.” |
| E1_T4_c3 | supporting | Table 4, col (3) Quality, row GPT only | Linear regression with full AI-exposure controls. |  | 4.375 |  |  |  |  | 385 | 1.337*** | 1.337 | regression_coefficient | points | 0.065 |  |  |  |  | robust | p. 9 ✓ “GPT only \| 1.307*** \| 1.329*** \| 1.337*** \| 1.216*** \|” |  |
| E1_T10_raw | supporting | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Quality | Mann-Whitney U test. |  | 4.38 |  |  |  |  |  | 1.307 | 1.307 | mean_difference | points |  |  |  | <0.000 | 15,674 |  | p. 15 ✓ “Quality \| 1.307 \| MWU \| 15,674 \| <0.000 \| Rank biserial \| 0.869 \|” |  |
| E1_T10_std | supporting | Table 10, panel Panel A: GPT only vs. control group, col Effect size Value, row Quality | Rank biserial correlation. |  | 4.38 |  |  |  |  |  | 0.869 | 0.869 | standardized_difference | Rank biserial |  |  |  |  |  |  | p. 15 ✓ “Quality \| 1.307 \| MWU \| 15,674 \| <0.000 \| Rank biserial \| 0.869 \|” |  |
| E1_text_29 | supporting | text | Percentage change. |  | 4.37 |  |  |  |  |  | 29.9% | 29.9 | percent_change | percent |  |  |  |  |  |  | p. 8 ✓ “with GPT only producing a 1.31 (or 29.9%) increase.” |  |

*Why E1_T4_c1 is the main estimate:* The text quotes the first column as the main result for this table.

### E2 — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (Human Graded).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T4_c1 | main | Table 4, col (1) Quality, row GPT + overview | Linear regression without covariates. |  | 4.375 |  |  |  |  | 385 | 1.482*** | 1.482 | regression_coefficient | points | 0.061 |  |  |  |  | robust | p. 9 ✓ “GPT + overview \| 1.482*** \| 1.490*** \| 1.506*** \| 1.349*** \|” | p. 8 ✓ “In column (1) in Table 4 , GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase” |

*Why E2_T4_c1 is the main estimate:* The text quotes the first column as the main result.

### E3 — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (Human Graded).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T4_c1 | main | Table 4, col (1) Quality, row GPT GPT + overview | F-test comparing GPT-only and GPT+overview in model without covariates. |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.014 | 0.014 |  | robust | p. 9 ✓ “GPT  GPT + overview \| 0.014 \| 0.025 \| 0.021 \| 0.049 \|” |  |

*Why E3_T4_c1 is the main estimate:* F-test between treatments matching the main specification.

### E4 — In Inside the frontier, AI-treated pooled (Inside) versus Baseline Assessment (Inside) on Quality (Human Graded), for Bottom-half skills.

*No estimate mapped.*

### E5 — In Inside the frontier, AI-treated pooled (Inside) versus Baseline Assessment (Inside) on Quality (Human Graded), for Top-half skills.

*No estimate mapped.*

### E6 — In Inside the frontier, AI-treated pooled (Inside) versus Baseline Assessment (Inside) on Quality (Human Graded), for Bottom-half skills vs Top-half skills.

*No estimate mapped.*

### E7 — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (GPT Graded).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_T4_c4 | main | Table 4, col (4) Quality (GPT), row GPT only | Linear regression with AI-exposure controls for GPT graded scores. |  | 7.098 |  |  |  |  | 385 | 1.216*** | 1.216 | regression_coefficient | points | 0.059 |  |  |  |  | robust | p. 9 ✓ “GPT only \| 1.307*** \| 1.329*** \| 1.337*** \| 1.216*** \|” | p. 8 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment and 1.22 above the control group for the GPT-only treatment, corresponding to 19% and 17.1% improvements in performance, respectively.” |

*Why E7_T4_c4 is the main estimate:* Only specification for this outcome.

### E8 — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (GPT Graded).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 4, col (4) Quality (GPT), row GPT + overview | Regression without extra controls |  | 7.098 |  |  |  |  | 385 | 1.349*** | 1.349 | regression_coefficient | points | 0.058 |  |  |  |  | robust | p. 9 ✓ “GPT + overview \| 1.482*** \| 1.490*** \| 1.506*** \| 1.349***” | p. 8 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment...” |

*Why E8_1 is the main estimate:* Main specification in the text and table.

### E9 — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (GPT Graded).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 4, col (4) Quality (GPT), row GPT  GPT + overview | F-test of coefficient equality |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.049 | 0.049 |  | robust | p. 9 ✓ “GPT  GPT + overview \| 0.014 \| 0.025 \| 0.021 \| 0.049” |  |

*Why E9_1 is the main estimate:* The table reports the F-test p-value for the equality of the two treatments.

### E10 — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Percentage Completion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_T5_c1 | main | Table 5, col (1) Percentage Completion, row GPT only | Linear regression without covariates. |  | 0.824 |  |  |  |  | 385 | 0.090*** | 0.09 | regression_coefficient | proportion | 0.021 |  |  |  |  | robust | p. 10 ✓ “GPT only \| 0.090*** \| 0.088*** \| 0.082*** \|” |  |
| E10_T2 | supporting | Table 2, panel Inside the frontier: Performance, row Completion | Raw means. | 130 | 0.82 | 0.17 | 129 | 0.91 | 0.16 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Completion” | p. 10 ✓ “The control group completed on average 82% of their tasks; those in the GPT + overview group completed about 93%; and those in the GPT-only group completed about 91%.” |

*Why E10_T5_c1 is the main estimate:* First column of the main table.

### E11 — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Percentage Completion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 5, col (1) Percentage Completion, row GPT + overview | Regression without extra controls |  | 0.824 |  |  |  |  | 385 | 0.111*** | 0.111 | regression_coefficient | proportion | 0.02 |  |  |  |  | robust | p. 10 ✓ “GPT + overview \| 0.111*** \| 0.109*** \| 0.105***” | p. 10 ✓ “On average, these coefficients indicate a 12.2% increase in completion rates.” |
| E11_2 | supporting | Table 5, col (2) Percentage Completion, row GPT + overview | Regression with basic controls |  | 0.824 |  |  |  |  | 385 | 0.109*** | 0.109 | regression_coefficient | proportion | 0.02 |  |  |  |  | robust | p. 10 ✓ “GPT + overview \| 0.111*** \| 0.109*** \| 0.105***” |  |
| E11_3 | robustness | Table 5, col (3) Percentage Completion, row GPT + overview | Regression with full controls |  | 0.824 |  |  |  |  | 385 | 0.105*** | 0.105 | regression_coefficient | proportion | 0.02 |  |  |  |  | robust | p. 10 ✓ “GPT + overview \| 0.111*** \| 0.109*** \| 0.105***” |  |
| E11_4 | supporting | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Completion | Difference in means |  |  |  |  |  |  |  | 0.111 | 0.111 | mean_difference | proportion |  |  |  | <0.000 | 5.583 |  | p. 15 ✓ “Completion \| 0.111 \| t-test \| 5.583 \| <0.000 \| Cohen d \| 0.651” |  |
| E11_5 | supporting | Table 10, panel Panel B: GPT + overview vs. control group, col Effect size Value, row Completion | Standardized mean difference |  |  |  |  |  |  |  | 0.651 | 0.651 | standardized_difference | SDs |  |  |  |  |  |  | p. 15 ✓ “Completion \| 0.111 \| t-test \| 5.583 \| <0.000 \| Cohen d \| 0.651” |  |

*Why E11_1 is the main estimate:* First column of the main-text table.

### E12 — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Percentage Completion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 5, col (1) Percentage Completion, row GPT  GPT + overview | F-test of coefficient equality |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.282 | 0.282 |  | robust | p. 10 ✓ “GPT  GPT + overview \| 0.282 \| 0.265 \| 0.216” |  |
| E12_2 | supporting | Table 2, panel Inside the frontier: Performance, col GPT + overview Mean, row Completion | Descriptive statistics | 129 | 0.91 | 0.16 | 126 | 0.93 | 0.15 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Completion \| 126 \| 0.93 \| 0.15 \| 129 \| 0.91 \| 0.16 \| 130 \| 0.82 \| 0.17” |  |

*Why E12_1 is the main estimate:* F-test for equality of AI treatments in the main table.

### E13 — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Timing (Inside the frontier).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_T6_c1 | main | Table 6, col (1) Timing, row GPT only | Linear regression without covariates. |  | 5023.0 |  |  |  |  | 385 | 1,388.415*** | 1388.415 | regression_coefficient | seconds | 150.204 |  |  |  |  | robust | p. 11 ✓ “GPT only \|  1,388.415*** \|  1,356.364*** \|  1,351.998*** \|” |  |

*Why E13_T6_c1 is the main estimate:* First column of the main table.

### E14 — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Timing (Inside the frontier).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 6, col (1) Timing, row GPT + overview | Regression without extra controls |  | 5023 |  |  |  |  | 385 | −1,129.143*** | -1129.143 | regression_coefficient | seconds | 135.181 |  |  |  |  | robust | p. 11 ✓ “GPT + overview \| −1,129.143*** \| −1,105.622*** \| −1,094.640***” | p. 10 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds (18.8 minutes or 22.5% faster than the control)...” |
| E14_2 | supporting | Table 6, col (2) Timing, row GPT + overview | Regression with basic controls |  | 5023 |  |  |  |  | 385 | −1,105.622*** | -1105.622 | regression_coefficient | seconds | 136.614 |  |  |  |  | robust | p. 11 ✓ “GPT + overview \| −1,129.143*** \| −1,105.622*** \| −1,094.640***” |  |
| E14_3 | robustness | Table 6, col (3) Timing, row GPT + overview | Regression with full controls |  | 5023 |  |  |  |  | 385 | −1,094.640*** | -1094.64 | regression_coefficient | seconds | 129.681 |  |  |  |  | robust | p. 11 ✓ “GPT + overview \| −1,129.143*** \| −1,105.622*** \| −1,094.640***” |  |
| E14_4 | supporting | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing | Difference in means |  |  |  |  |  |  |  | 1,129.143 | 1129.143 | mean_difference | seconds |  |  |  | <0.000 | 8.352 |  | p. 15 ✓ “Timing \| 1,129.143 \| t-test \| 8.352 \| <0.000 \| Cohen d \| 1.365” |  |
| E14_5 | supporting | Table 10, panel Panel B: GPT + overview vs. control group, col Effect size Value, row Timing | Standardized mean difference |  |  |  |  |  |  |  | 1.365 | 1.365 | standardized_difference | SDs |  |  |  |  |  |  | p. 15 ✓ “Timing \| 1,129.143 \| t-test \| 8.352 \| <0.000 \| Cohen d \| 1.365” |  |

*Why E14_1 is the main estimate:* First column of the main-text table.

### E15 — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Timing (Inside the frontier).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 6, col (1) Timing, row GPT  GPT + overview | F-test of coefficient equality |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.137 | 0.137 |  | robust | p. 11 ✓ “GPT  GPT + overview \| 0.137 \| 0.155 \| 0.124” |  |
| E15_2 | supporting | Table 2, panel Inside the frontier: Performance, col GPT + overview Mean, row Timing | Descriptive statistics | 129 | 3635 | 1494 | 126 | 3894 | 1281 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Timing \| 126 \| 3,894 \| 1,281 \| 129 \| 3,635 \| 1,494 \| 130 \| 5,023 \| 827” |  |

*Why E15_1 is the main estimate:* F-test for equality of AI treatments in the main table.

### E16 — In Outside the frontier, GPT only (Outside) versus Control (Outside) on Correctness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_T7_c1 | main | Table 7, col (1) Correctness, row GPT only | Linear regression without covariates. |  | 0.844 |  |  |  |  | 373 | 0.139*** | 0.139 | regression_coefficient | indicator | 0.053 |  |  |  |  | robust | p. 12 ✓ “GPT only \|  0.139*** \|  0.145*** \|  0.145*** \|” |  |

*Why E16_T7_c1 is the main estimate:* First column of the main table.

### E17 — In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Correctness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 7, col (1) Correctness, row GPT + overview | Regression without extra controls |  | 0.844 |  |  |  |  | 373 | −0.245*** | -0.245 | regression_coefficient | proportion | 0.054 |  |  |  |  | robust | p. 12 ✓ “GPT + overview \| −0.245*** \| −0.245*** \| −0.248***” | p. 11 ✓ “...with the GPT + overview group recording a more pronounced decrease (24.5% versus 13.9%).” |
| E17_2 | supporting | Table 7, col (2) Correctness, row GPT + overview | Regression with basic controls |  | 0.844 |  |  |  |  | 373 | −0.245*** | -0.245 | regression_coefficient | proportion | 0.054 |  |  |  |  | robust | p. 12 ✓ “GPT + overview \| −0.245*** \| −0.245*** \| −0.248***” |  |
| E17_3 | robustness | Table 7, col (3) Correctness, row GPT + overview | Regression with full controls |  | 0.844 |  |  |  |  | 373 | −0.248*** | -0.248 | regression_coefficient | proportion | 0.054 |  |  |  |  | robust | p. 12 ✓ “GPT + overview \| −0.245*** \| −0.245*** \| −0.248***” |  |
| E17_4 | supporting | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Correctness | Difference in means |  |  |  |  |  |  |  | −0.245 | -0.245 | mean_difference | proportion |  |  |  | <0.000 | 17.874 |  | p. 15 ✓ “Correctness \| 0.245 \| Chi squared \| 17.874 \| <0.000 \| Cohen h \| 0.560” |  |
| E17_5 | supporting | Table 10, panel Panel B: GPT + overview vs. control group, col Effect size Value, row Correctness | Standardized mean difference |  |  |  |  |  |  |  | 0.560 | 0.56 | standardized_difference | SDs |  |  |  |  |  |  | p. 15 ✓ “Correctness \| 0.245 \| Chi squared \| 17.874 \| <0.000 \| Cohen h \| 0.560” |  |

*Why E17_1 is the main estimate:* First column of the main-text table.

### E18 — In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Correctness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 7, col (1) Correctness, row GPT  GPT + overview | F-test of coefficient equality |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.082 | 0.082 |  | robust | p. 12 ✓ “GPT  GPT + overview \| 0.082 \| 0.095 \| 0.088” |  |
| E18_2 | supporting | Table 2, panel Outside the frontier: Performance, col GPT + overview Mean, row Correctness | Descriptive statistics | 119 | 0.71 | 0.46 | 125 | 0.6 | 0.49 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Correctness \| 125 \| 0.60 \| 0.49 \| 119 \| 0.71 \| 0.46 \| 129 \| 0.84 \| 0.36” |  |

*Why E18_1 is the main estimate:* F-test for equality of AI treatments in the main table.

### E19 — In Outside the frontier, GPT only (Outside) versus Control (Outside) on Timing (Outside the frontier).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_T8_c1 | main | Table 8, col (1) Timing, row GPT only | Linear regression without covariates. |  | 2260.0 |  |  |  |  | 373 | 407.329*** | 407.329 | regression_coefficient | seconds | 121.833 |  |  |  |  | robust | p. 13 ✓ “GPT only \|  407.329*** \|  279.837*** \|  287.775*** \|” |  |

*Why E19_T8_c1 is the main estimate:* First column of the main table.

### E20 — In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Timing (Outside the frontier).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 8, col (1) Timing, row GPT + overview | Regression without extra controls |  | 2260 |  |  |  |  | 373 | −689.191*** | -689.191 | regression_coefficient | seconds | 115.266 |  |  |  |  | robust | p. 13 ✓ “GPT + overview \| −689.191*** \| −671.526*** \| −677.139***” |  |
| E20_2 | supporting | Table 8, col (2) Timing, row GPT + overview | Regression with basic controls |  | 2260 |  |  |  |  | 373 | −671.526*** | -671.526 | regression_coefficient | seconds | 94.987 |  |  |  |  | robust | p. 13 ✓ “GPT + overview \| −689.191*** \| −671.526*** \| −677.139***” |  |
| E20_3 | robustness | Table 8, col (3) Timing, row GPT + overview | Regression with full controls |  | 2260 |  |  |  |  | 373 | −677.139*** | -677.139 | regression_coefficient | seconds | 96.131 |  |  |  |  | robust | p. 13 ✓ “GPT + overview \| −689.191*** \| −671.526*** \| −677.139***” |  |
| E20_4 | supporting | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing | Difference in means |  |  |  |  |  |  |  | −689.191 | -689.191 | mean_difference | seconds |  |  |  | <0.000 | 5.980 |  | p. 15 ✓ “Timing \| 689.191 \| t-test \| 5.980 \| <0.000 \| Cohen d \| 0.752” |  |
| E20_5 | supporting | Table 10, panel Panel B: GPT + overview vs. control group, col Effect size Value, row Timing | Standardized mean difference |  |  |  |  |  |  |  | 0.752 | 0.752 | standardized_difference | SDs |  |  |  |  |  |  | p. 15 ✓ “Timing \| 689.191 \| t-test \| 5.980 \| <0.000 \| Cohen d \| 0.752” |  |

*Why E20_1 is the main estimate:* First column of the main-text table.

### E21 — In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Timing (Outside the frontier).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table 8, col (1) Timing, row GPT  GPT + overview | F-test of coefficient equality |  |  |  |  |  |  | 373 |  |  |  |  |  |  | 0.022 | 0.022 |  | robust | p. 13 ✓ “GPT  GPT + overview \| 0.022 \| 0.000 \| 0.000” |  |
| E21_2 | supporting | Table 2, panel Outside the frontier: Performance, col GPT + overview Mean, row Timing | Descriptive statistics | 119 | 1853 | 995 | 125 | 1571 | 920 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Timing \| 125 \| 1,571 \| 920 \| 119 \| 1,853 \| 995 \| 129 \| 2,260 \| 917” |  |

*Why E21_1 is the main estimate:* F-test for equality of AI treatments in the main table.

### E22 — In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_T9_c1 | main | Table 9, col (1) Subjective Coherence Quality, row GPT only | Linear regression without covariates. |  | 5.856 |  |  |  |  | 372 | 1.046*** | 1.046 | regression_coefficient | points | 0.289 |  |  |  |  | robust | p. 14 ✓ “GPT only \| 1.046*** \| 0.926*** \| 1.777** \| 0.724** \|” | p. 13 ✓ “Column (1) in Table 9 shows that the treatment GPT + overview leads to a 1.47-point-greater score (a 25.1% increase over the control mean), with GPT only increasing the score by 1.05 points (a 17.9% increase over the control mean).” |

*Why E22_T9_c1 is the main estimate:* The text quotes the first column as the main result.

### E23 — In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table 9, col (1) Subjective Coherence Quality, row GPT + overview | Regression without extra controls |  | 5.856 |  |  |  |  | 372 | 1.475*** | 1.475 | regression_coefficient | points | 0.242 |  |  |  |  | robust | p. 14 ✓ “GPT + overview \| 1.475*** \| 1.330*** \| 1.448** \| 1.493***” | p. 13 ✓ “Column (1) in Table 9 shows that the treatment GPT + overview leads to a 1.47-point-greater score...” |
| E23_2 | supporting | Table 9, col (2) Subjective Coherence Quality, row GPT + overview | Regression with controls |  | 5.856 |  |  |  |  | 372 | 1.330*** | 1.33 | regression_coefficient | points | 0.229 |  |  |  |  | robust | p. 14 ✓ “GPT + overview \| 1.475*** \| 1.330*** \| 1.448** \| 1.493***” |  |
| E23_3 | supporting | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Subjective Coherence Quality | Difference in means |  |  |  |  |  |  |  | 1.475 | 1.475 | mean_difference | points |  |  |  | <0.000 | 11,400 |  | p. 15 ✓ “Subjective Coherence Quality \| 1.475 \| MWU \| 11,400 \| <0.000 \| Rank biserial \| 0.414” |  |
| E23_4 | supporting | Table 10, panel Panel B: GPT + overview vs. control group, col Effect size Value, row Subjective Coherence Quality | Standardized mean difference |  |  |  |  |  |  |  | 0.414 | 0.414 | standardized_difference | SDs |  |  |  |  |  |  | p. 15 ✓ “Subjective Coherence Quality \| 1.475 \| MWU \| 11,400 \| <0.000 \| Rank biserial \| 0.414” |  |

*Why E23_1 is the main estimate:* First column of the main-text table.

### E24 — In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table 9, col (1) Subjective Coherence Quality, row GPT  GPT + overview | F-test of coefficient equality |  |  |  |  |  |  | 372 |  |  |  |  |  |  | 0.098 | 0.098 |  | robust | p. 14 ✓ “GPT  GPT + overview \| 0.098 \| 0.103 \| 0.531 \| 0.007” |  |
| E24_2 | supporting | Table 2, panel Outside the frontier: Performance, col GPT + overview Mean, row Subjective coherence quality | Descriptive statistics | 118 | 6.9 | 2.34 | 125 | 7.33 | 1.62 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Subjective coherence quality \| 125 \| 7.33 \| 1.62 \| 118 \| 6.90 \| 2.34 \| 129 \| 5.86 \| 2.20” |  |

*Why E24_1 is the main estimate:* F-test for equality of AI treatments in the main table.

### E25 — In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for Incorrect.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_T9_c3 | main | Table 9, col (3) Subjective Coherence Quality, row GPT only | Linear regression for the incorrect subgroup with full controls. |  | 5.325 |  |  |  |  | 105 | 1.777** | 1.777 | regression_coefficient | points | 0.805 |  |  |  |  | robust | p. 14 ✓ “GPT only \| 1.046*** \| 0.926*** \| 1.777** \| 0.724** \|” |  |

*Why E25_T9_c3 is the main estimate:* First available column for this subgroup.

### E26 — In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for Incorrect.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table 9, col (3) Subjective Coherence Quality, row GPT + overview | Regression on subsample with incorrect responses |  | 5.325 |  |  |  |  | 105 | 1.448** | 1.448 | regression_coefficient | points | 0.718 |  |  |  |  | robust | p. 14 ✓ “GPT + overview \| 1.475*** \| 1.330*** \| 1.448** \| 1.493***” |  |

*Why E26_1 is the main estimate:* Only column estimating this subgroup.

### E27 — In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for Incorrect.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table 9, col (3) Subjective Coherence Quality, row GPT  GPT + overview | F-test of coefficient equality on subsample |  |  |  |  |  |  | 105 |  |  |  |  |  |  | 0.531 | 0.531 |  | robust | p. 14 ✓ “GPT  GPT + overview \| 0.098 \| 0.103 \| 0.531 \| 0.007” |  |

*Why E27_1 is the main estimate:* F-test for equality of AI treatments in the subgroup table.

### E28 — In Outside the frontier, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for Correct.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_T9_c4 | main | Table 9, col (4) Subjective Coherence Quality, row GPT only | Linear regression for the correct subgroup with full controls. |  | 5.954 |  |  |  |  | 267 | 0.724** | 0.724 | regression_coefficient | points | 0.285 |  |  |  |  | robust | p. 14 ✓ “GPT only \| 1.046*** \| 0.926*** \| 1.777** \| 0.724** \|” |  |

*Why E28_T9_c4 is the main estimate:* First available column for this subgroup.

### E29 — In Outside the frontier, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for Correct.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table 9, col (4) Subjective Coherence Quality, row GPT + overview | Regression on subsample with correct responses |  | 5.954 |  |  |  |  | 267 | 1.493*** | 1.493 | regression_coefficient | points | 0.248 |  |  |  |  | robust | p. 14 ✓ “GPT + overview \| 1.475*** \| 1.330*** \| 1.448** \| 1.493***” |  |

*Why E29_1 is the main estimate:* Only column estimating this subgroup.

### E30 — In Outside the frontier, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for Correct.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table 9, col (4) Subjective Coherence Quality, row GPT  GPT + overview | F-test of coefficient equality on subsample |  |  |  |  |  |  | 267 |  |  |  |  |  |  | 0.007 | 0.007 |  | robust | p. 14 ✓ “GPT  GPT + overview \| 0.098 \| 0.103 \| 0.531 \| 0.007” |  |

*Why E30_1 is the main estimate:* F-test for equality of AI treatments in the subgroup table.

### E31 — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (Individual Ideas).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_T11_c1 | main | Table 11, col (1) Quality, row GPT only | Linear regression without covariates. |  | 4.043 |  |  |  |  | 15404 | 0.471*** | 0.471 | regression_coefficient | points | 0.077 |  |  |  |  | grader identification and participant identification | p. 16 ✓ “GPT only \| 0.471*** \| 0.491*** \| 0.483*** \|” | p. 15 ✓ “In column (1) in Table 11 , the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively” |

*Why E31_T11_c1 is the main estimate:* The text quotes the first column as the main result.

### E32 — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (Individual Ideas).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table 11, col (1) Quality, row GPT + overview | Regression without extra controls |  | 4.043 |  |  |  |  | 15404 | 0.566*** | 0.566 | regression_coefficient | points | 0.143 |  |  |  |  | robust | p. 16 ✓ “GPT + overview \| 0.566*** \| 0.584*** \| 0.581***” | p. 14 ✓ “...the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively...” |
| E32_2 | supporting | Table 11, col (2) Quality, row GPT + overview | Regression with basic controls |  | 4.043 |  |  |  |  | 15404 | 0.584*** | 0.584 | regression_coefficient | points | 0.138 |  |  |  |  | robust | p. 16 ✓ “GPT + overview \| 0.566*** \| 0.584*** \| 0.581***” |  |
| E32_3 | robustness | Table 11, col (3) Quality, row GPT + overview | Regression with full controls |  | 4.043 |  |  |  |  | 15404 | 0.581*** | 0.581 | regression_coefficient | points | 0.131 |  |  |  |  | robust | p. 16 ✓ “GPT + overview \| 0.566*** \| 0.584*** \| 0.581***” |  |

*Why E32_1 is the main estimate:* First column of the robustness table and text quotes it.

### E33 — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (Individual Ideas).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table 11, col (1) Quality, row GPT  GPT + overview | F-test of coefficient equality |  |  |  |  |  |  | 15404 |  |  |  |  |  |  | 0.29 | 0.290 |  | robust | p. 16 ✓ “GPT  GPT + overview \| 0.290 \| 0.302 \| 0.216” |  |

*Why E33_1 is the main estimate:* F-test for equality of AI treatments in the table.

### E34 — In Inside the frontier, GPT only (Inside) versus Control (Inside) on Quality (Design Experts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_T12_c1 | main | Table 12, col (1) Quality, row GPT only | Linear regression without covariates. |  | 4.498 |  |  |  |  | 385 | 1.613*** | 1.613 | regression_coefficient | points | 0.072 |  |  |  |  | robust | p. 16 ✓ “GPT only \| 1.613*** \| 1.616*** \| 1.629*** \|” |  |

*Why E34_T12_c1 is the main estimate:* First column of the main table.

### E35 — In Inside the frontier, GPT + overview (Inside) versus Control (Inside) on Quality (Design Experts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table 12, col (1) Quality, row GPT + overview | Regression without extra controls |  | 4.498 |  |  |  |  | 385 | 1.748*** | 1.748 | regression_coefficient | points | 0.067 |  |  |  |  | robust | p. 16 ✓ “GPT + overview \| 1.748*** \| 1.753*** \| 1.775***” |  |
| E35_2 | supporting | Table 12, col (2) Quality, row GPT + overview | Regression with basic controls |  | 4.498 |  |  |  |  | 385 | 1.753*** | 1.753 | regression_coefficient | points | 0.063 |  |  |  |  | robust | p. 16 ✓ “GPT + overview \| 1.748*** \| 1.753*** \| 1.775***” |  |
| E35_3 | robustness | Table 12, col (3) Quality, row GPT + overview | Regression with full controls |  | 4.498 |  |  |  |  | 385 | 1.775*** | 1.775 | regression_coefficient | points | 0.066 |  |  |  |  | robust | p. 16 ✓ “GPT + overview \| 1.748*** \| 1.753*** \| 1.775***” |  |

*Why E35_1 is the main estimate:* First column of the robustness table.

### E36 — In Inside the frontier, GPT + overview (Inside) versus GPT only (Inside) on Quality (Design Experts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table 12, col (1) Quality, row GPT  GPT + overview | F-test of coefficient equality |  |  |  |  |  |  | 385 |  |  |  |  |  |  | 0.07 | 0.070 |  | robust | p. 16 ✓ “GPT  GPT + overview \| 0.070 \| 0.060 \| 0.049” |  |

*Why E36_1 is the main estimate:* F-test for equality of AI treatments in the table.

### Estimands without a number

- E4: Figure 4 shows the performance by Bottom-half skills subgroup, but prints no numbers.
- E5: Figure 4 shows the performance by Top-half skills subgroup, but prints no numbers.
- E6: Figure 4 shows the interaction visually, but prints no numbers.

### Effect estimates in the exhibits that belong to no estimand

- text, On average, these coefficients indicate a 12.2% increase in completion rates.: Pooled effect of AI on task completion rate
- text, increasing speed by more than 25%, performance by more than 30%, and task completion by more than 12%.: Pooled summary effects for inside the frontier tasks
- text, AI conditions scored at 60% and 70.6% (an average decrease of 19 percentage points when combining the AI treatment conditions and comparing them with the control condition).: Pooled effect of AI on Correctness outside the frontier

*Pass c was asked in 2 request(s) of 36, 20 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "other" [proposed: laboratory-in-the-field experiment] (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | 2023 (p. 6 ✓) |
| period_start_month | 4 |
| period_end_year | 2023 (p. 6 ✓) |
| period_end_month | null |
| sample_size | 758 (p. 5 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| preregistration_id | null (p. 19 ✓) |
| also_reported_in | "The first working paper of this study was released on September 18, 2023." (p. 19 ✓) |
| incentivized | "yes" (p. 7 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study consists of two main experiments involving management consultants: one inside the AI frontier (creative product innovation tasks) and one outside (business problem-solving task)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "conceptualizing a footwear idea for niche markets" |
| task_label | null (p. 7 ✓) |
| soc_major_group | "13" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "A bundle of 18 tasks evaluating creativity, writing, and analytical thinking." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Baseline Assessment (Inside)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✗) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 385 (p. 10 ✓) |
| arm_description | "Baseline task without AI" (p. 6 ✗) |
| arm_notes | null |
| ai_model | null (p. 5 ✗) |
| ai_role | "none" (p. 5 ✗) |
| ai_use_required | null (p. 5 ✗) |
| is_agentic | null (p. 5 ✗) |
| ai_measure | null (p. 5 ✗) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control (Inside)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 130 (p. 6 ✓) |
| arm_description | "Proceeded without AI support" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null (p. 6 ✓) |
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
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 129 (p. 6 ✓) |
| arm_description | "Assistance of an AI tool based on GPT-4" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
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
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 126 (p. 6 ✓) |
| arm_description | "Same AI tool but also received a supplementary prompt engineering overview" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI-treated pooled (Inside)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Either GPT only or GPT + overview" (p. 11 ✓) |
| arm_notes | "Represents the pooled set of all AI treatment subjects used in subgroup analyses." |
| ai_model | "GPT-4" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "analyzing a company's brand performance" |
| task_label | "analytical_problem_solving" (p. 12 ✓) |
| soc_major_group | "13" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Outside the frontier task where AI alone reaches the wrong answer due to nuances in the interview texts vs. purely financial data." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Control (Outside)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 129 (p. 6 ✓) |
| arm_description | "Proceeded without AI support" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "GPT only (Outside)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 119 (p. 6 ✓) |
| arm_description | "Assistance of an AI tool based on GPT-4" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "GPT + overview (Outside)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 125 (p. 6 ✓) |
| arm_description | "Same AI tool but also received a supplementary prompt engineering overview" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 20 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

2 task(s), 8 arm(s), 89 result row(s) (22 reference-arm rows, 54 marked main). Quotes found: 282/292.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | Quality (Human Graded) | full sample |  | reference |  | 130 | 4.38 | 0.45 |  |  |  | Table 2, panel Inside the frontier: Performance, row Quality |
| T1 | T1 | C2 | Quality (Human Graded) | full sample |  | supporting |  | 129 | 5.68 | 0.61 |  |  |  | Table 2, panel Inside the frontier: Performance, row Quality |
| T1 | T1 | C2 | Quality (Human Graded) | full sample |  | main | ✓ |  |  |  | 1.307*** | 0.067 |  | Table 4, col (1) Quality, row GPT only |
| T1 | T1 | C2 | Quality (Human Graded) | full sample |  | supporting |  |  |  |  | 1.337*** | 0.065 |  | Table 4, col (3) Quality, row GPT only |
| T1 | T1 | C2 | Quality (Human Graded) | full sample |  | supporting |  |  |  |  | 1.307 |  | <0.000 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Quality |
| T1 | T1 | C2 | Quality (Human Graded) | full sample |  | supporting |  |  |  |  | 0.869 |  |  | Table 10, panel Panel A: GPT only vs. control group, col Effect size Value, row Quality |
| T1 | T1 | C2 | Quality (Human Graded) | full sample |  | supporting |  |  |  |  | 29.9% |  |  | text |
| T1 | T2 | C2 | Quality (Human Graded) | full sample |  | main | ✓ |  |  |  | 1.482*** | 0.061 |  | Table 4, col (1) Quality, row GPT + overview |
| T1 | T1 |  | Quality (Human Graded) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) Quality, row GPT GPT + overview |
| T1 | T2 | T1 | Quality (Human Graded) | full sample |  | main | ✓ |  |  |  |  |  | 0.014 | Table 4, col (1) Quality, row GPT GPT + overview |
| T1 | C2 |  | Quality (GPT Graded) | full sample |  | reference | ✓ |  | 7.098 |  |  |  |  | Table 4, col (4) Quality (GPT), row GPT only |
| T1 | T1 | C2 | Quality (GPT Graded) | full sample |  | main | ✓ |  |  |  | 1.216*** | 0.059 |  | Table 4, col (4) Quality (GPT), row GPT only |
| T1 | C2 |  | Percentage Completion | full sample |  | reference | ✓ |  | 0.824 |  |  |  |  | Table 5, col (1) Percentage Completion, row GPT only |
| T1 | T1 | C2 | Percentage Completion | full sample |  | main | ✓ |  |  |  | 0.090*** | 0.021 |  | Table 5, col (1) Percentage Completion, row GPT only |
| T1 | T1 | C2 | Percentage Completion | full sample |  | supporting |  | 129 | 0.91 | 0.16 |  |  |  | Table 2, panel Inside the frontier: Performance, row Completion |
| T1 | C2 |  | Timing (Inside the frontier) | full sample |  | reference | ✓ |  | 5023.0 |  |  |  |  | Table 6, col (1) Timing, row GPT only |
| T1 | T1 | C2 | Timing (Inside the frontier) | full sample |  | main | ✓ |  |  |  | 1,388.415*** | 150.204 |  | Table 6, col (1) Timing, row GPT only |
| T1 | C2 |  | Quality (Individual Ideas) | full sample |  | reference | ✓ |  | 4.043 |  |  |  |  | Table 11, col (1) Quality, row GPT only |
| T1 | T1 | C2 | Quality (Individual Ideas) | full sample |  | main | ✓ |  |  |  | 0.471*** | 0.077 |  | Table 11, col (1) Quality, row GPT only |
| T1 | C2 |  | Quality (Design Experts) | full sample |  | reference | ✓ |  | 4.498 |  |  |  |  | Table 12, col (1) Quality, row GPT only |
| T1 | T1 | C2 | Quality (Design Experts) | full sample |  | main | ✓ |  |  |  | 1.613*** | 0.072 |  | Table 12, col (1) Quality, row GPT only |
| T1 | T2 | C2 | Quality (GPT Graded) | full sample |  | main | ✓ |  |  |  | 1.349*** | 0.058 |  | Table 4, col (4) Quality (GPT), row GPT + overview |
| T1 | T1 |  | Quality (GPT Graded) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (4) Quality (GPT), row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (GPT Graded) | full sample |  | main | ✓ |  |  |  |  |  | 0.049 | Table 4, col (4) Quality (GPT), row GPT  GPT + overview |
| T1 | T2 | C2 | Percentage Completion | full sample |  | main | ✓ |  |  |  | 0.111*** | 0.02 |  | Table 5, col (1) Percentage Completion, row GPT + overview |
| T1 | T2 | C2 | Percentage Completion | full sample |  | supporting |  |  |  |  | 0.109*** | 0.02 |  | Table 5, col (2) Percentage Completion, row GPT + overview |
| T1 | T2 | C2 | Percentage Completion | full sample |  | robustness |  |  |  |  | 0.105*** | 0.02 |  | Table 5, col (3) Percentage Completion, row GPT + overview |
| T1 | T2 | C2 | Percentage Completion | full sample |  | supporting |  |  |  |  | 0.111 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Completion |
| T1 | T2 | C2 | Percentage Completion | full sample |  | supporting |  |  |  |  | 0.651 |  |  | Table 10, panel Panel B: GPT + overview vs. control group, col Effect size Value, row Completion |
| T1 | T1 |  | Percentage Completion | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Percentage Completion, row GPT  GPT + overview |
| T1 | T2 | T1 | Percentage Completion | full sample |  | main | ✓ |  |  |  |  |  | 0.282 | Table 5, col (1) Percentage Completion, row GPT  GPT + overview |
| T1 | T2 | T1 | Percentage Completion | full sample |  | supporting |  | 126 | 0.93 | 0.15 |  |  |  | Table 2, panel Inside the frontier: Performance, col GPT + overview Mean, row Completion |
| T1 | T2 | C2 | Timing (Inside the frontier) | full sample |  | main | ✓ |  |  |  | −1,129.143*** | 135.181 |  | Table 6, col (1) Timing, row GPT + overview |
| T1 | T2 | C2 | Timing (Inside the frontier) | full sample |  | supporting |  |  |  |  | −1,105.622*** | 136.614 |  | Table 6, col (2) Timing, row GPT + overview |
| T1 | T2 | C2 | Timing (Inside the frontier) | full sample |  | robustness |  |  |  |  | −1,094.640*** | 129.681 |  | Table 6, col (3) Timing, row GPT + overview |
| T1 | T2 | C2 | Timing (Inside the frontier) | full sample |  | supporting |  |  |  |  | 1,129.143 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing |
| T1 | T2 | C2 | Timing (Inside the frontier) | full sample |  | supporting |  |  |  |  | 1.365 |  |  | Table 10, panel Panel B: GPT + overview vs. control group, col Effect size Value, row Timing |
| T1 | T1 |  | Timing (Inside the frontier) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) Timing, row GPT  GPT + overview |
| T1 | T2 | T1 | Timing (Inside the frontier) | full sample |  | main | ✓ |  |  |  |  |  | 0.137 | Table 6, col (1) Timing, row GPT  GPT + overview |
| T1 | T2 | T1 | Timing (Inside the frontier) | full sample |  | supporting |  | 126 | 3894 | 1281 |  |  |  | Table 2, panel Inside the frontier: Performance, col GPT + overview Mean, row Timing |
| T1 | T2 | C2 | Quality (Individual Ideas) | full sample |  | main | ✓ |  |  |  | 0.566*** | 0.143 |  | Table 11, col (1) Quality, row GPT + overview |
| T1 | T2 | C2 | Quality (Individual Ideas) | full sample |  | supporting |  |  |  |  | 0.584*** | 0.138 |  | Table 11, col (2) Quality, row GPT + overview |
| T1 | T2 | C2 | Quality (Individual Ideas) | full sample |  | robustness |  |  |  |  | 0.581*** | 0.131 |  | Table 11, col (3) Quality, row GPT + overview |
| T1 | T1 |  | Quality (Individual Ideas) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (Individual Ideas) | full sample |  | main | ✓ |  |  |  |  |  | 0.29 | Table 11, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | C2 | Quality (Design Experts) | full sample |  | main | ✓ |  |  |  | 1.748*** | 0.067 |  | Table 12, col (1) Quality, row GPT + overview |
| T1 | T2 | C2 | Quality (Design Experts) | full sample |  | supporting |  |  |  |  | 1.753*** | 0.063 |  | Table 12, col (2) Quality, row GPT + overview |
| T1 | T2 | C2 | Quality (Design Experts) | full sample |  | robustness |  |  |  |  | 1.775*** | 0.066 |  | Table 12, col (3) Quality, row GPT + overview |
| T1 | T1 |  | Quality (Design Experts) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (Design Experts) | full sample |  | main | ✓ |  |  |  |  |  | 0.07 | Table 12, col (1) Quality, row GPT  GPT + overview |
| T2 | C3 |  | Correctness | full sample |  | reference | ✓ |  | 0.844 |  |  |  |  | Table 7, col (1) Correctness, row GPT only |
| T2 | T4 | C3 | Correctness | full sample |  | main | ✓ |  |  |  | 0.139*** | 0.053 |  | Table 7, col (1) Correctness, row GPT only |
| T2 | C3 |  | Timing (Outside the frontier) | full sample |  | reference | ✓ |  | 2260.0 |  |  |  |  | Table 8, col (1) Timing, row GPT only |
| T2 | T4 | C3 | Timing (Outside the frontier) | full sample |  | main | ✓ |  |  |  | 407.329*** | 121.833 |  | Table 8, col (1) Timing, row GPT only |
| T2 | C3 |  | Subjective Coherence Quality | full sample |  | reference | ✓ |  | 5.856 |  |  |  |  | Table 9, col (1) Subjective Coherence Quality, row GPT only |
| T2 | T4 | C3 | Subjective Coherence Quality | full sample |  | main | ✓ |  |  |  | 1.046*** | 0.289 |  | Table 9, col (1) Subjective Coherence Quality, row GPT only |
| T2 | C3 |  | Subjective Coherence Quality | Incorrect |  | reference | ✓ |  | 5.325 |  |  |  |  | Table 9, col (3) Subjective Coherence Quality, row GPT only |
| T2 | T4 | C3 | Subjective Coherence Quality | Incorrect |  | main | ✓ |  |  |  | 1.777** | 0.805 |  | Table 9, col (3) Subjective Coherence Quality, row GPT only |
| T2 | C3 |  | Subjective Coherence Quality | Correct |  | reference | ✓ |  | 5.954 |  |  |  |  | Table 9, col (4) Subjective Coherence Quality, row GPT only |
| T2 | T4 | C3 | Subjective Coherence Quality | Correct |  | main | ✓ |  |  |  | 0.724** | 0.285 |  | Table 9, col (4) Subjective Coherence Quality, row GPT only |
| T2 | T5 | C3 | Correctness | full sample |  | main | ✓ |  |  |  | −0.245*** | 0.054 |  | Table 7, col (1) Correctness, row GPT + overview |
| T2 | T5 | C3 | Correctness | full sample |  | supporting |  |  |  |  | −0.245*** | 0.054 |  | Table 7, col (2) Correctness, row GPT + overview |
| T2 | T5 | C3 | Correctness | full sample |  | robustness |  |  |  |  | −0.248*** | 0.054 |  | Table 7, col (3) Correctness, row GPT + overview |
| T2 | T5 | C3 | Correctness | full sample |  | supporting |  |  |  |  | −0.245 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Correctness |
| T2 | T5 | C3 | Correctness | full sample |  | supporting |  |  |  |  | 0.560 |  |  | Table 10, panel Panel B: GPT + overview vs. control group, col Effect size Value, row Correctness |
| T2 | T4 |  | Correctness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Correctness, row GPT  GPT + overview |
| T2 | T5 | T4 | Correctness | full sample |  | main | ✓ |  |  |  |  |  | 0.082 | Table 7, col (1) Correctness, row GPT  GPT + overview |
| T2 | T5 | T4 | Correctness | full sample |  | supporting |  | 125 | 0.6 | 0.49 |  |  |  | Table 2, panel Outside the frontier: Performance, col GPT + overview Mean, row Correctness |
| T2 | T5 | C3 | Timing (Outside the frontier) | full sample |  | main | ✓ |  |  |  | −689.191*** | 115.266 |  | Table 8, col (1) Timing, row GPT + overview |
| T2 | T5 | C3 | Timing (Outside the frontier) | full sample |  | supporting |  |  |  |  | −671.526*** | 94.987 |  | Table 8, col (2) Timing, row GPT + overview |
| T2 | T5 | C3 | Timing (Outside the frontier) | full sample |  | robustness |  |  |  |  | −677.139*** | 96.131 |  | Table 8, col (3) Timing, row GPT + overview |
| T2 | T5 | C3 | Timing (Outside the frontier) | full sample |  | supporting |  |  |  |  | −689.191 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Timing |
| T2 | T5 | C3 | Timing (Outside the frontier) | full sample |  | supporting |  |  |  |  | 0.752 |  |  | Table 10, panel Panel B: GPT + overview vs. control group, col Effect size Value, row Timing |
| T2 | T4 |  | Timing (Outside the frontier) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1) Timing, row GPT  GPT + overview |
| T2 | T5 | T4 | Timing (Outside the frontier) | full sample |  | main | ✓ |  |  |  |  |  | 0.022 | Table 8, col (1) Timing, row GPT  GPT + overview |
| T2 | T5 | T4 | Timing (Outside the frontier) | full sample |  | supporting |  | 125 | 1571 | 920 |  |  |  | Table 2, panel Outside the frontier: Performance, col GPT + overview Mean, row Timing |
| T2 | T5 | C3 | Subjective Coherence Quality | full sample |  | main | ✓ |  |  |  | 1.475*** | 0.242 |  | Table 9, col (1) Subjective Coherence Quality, row GPT + overview |
| T2 | T5 | C3 | Subjective Coherence Quality | full sample |  | supporting |  |  |  |  | 1.330*** | 0.229 |  | Table 9, col (2) Subjective Coherence Quality, row GPT + overview |
| T2 | T5 | C3 | Subjective Coherence Quality | full sample |  | supporting |  |  |  |  | 1.475 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Subjective Coherence Quality |
| T2 | T5 | C3 | Subjective Coherence Quality | full sample |  | supporting |  |  |  |  | 0.414 |  |  | Table 10, panel Panel B: GPT + overview vs. control group, col Effect size Value, row Subjective Coherence Quality |
| T2 | T4 |  | Subjective Coherence Quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (1) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T5 | T4 | Subjective Coherence Quality | full sample |  | main | ✓ |  |  |  |  |  | 0.098 | Table 9, col (1) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T5 | T4 | Subjective Coherence Quality | full sample |  | supporting |  | 125 | 7.33 | 1.62 |  |  |  | Table 2, panel Outside the frontier: Performance, col GPT + overview Mean, row Subjective coherence quality |
| T2 | T5 | C3 | Subjective Coherence Quality | Incorrect |  | main | ✓ |  |  |  | 1.448** | 0.718 |  | Table 9, col (3) Subjective Coherence Quality, row GPT + overview |
| T2 | T4 |  | Subjective Coherence Quality | Incorrect |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (3) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T5 | T4 | Subjective Coherence Quality | Incorrect |  | main | ✓ |  |  |  |  |  | 0.531 | Table 9, col (3) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T5 | C3 | Subjective Coherence Quality | Correct |  | main | ✓ |  |  |  | 1.493*** | 0.248 |  | Table 9, col (4) Subjective Coherence Quality, row GPT + overview |
| T2 | T4 |  | Subjective Coherence Quality | Correct |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (4) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T5 | T4 | Subjective Coherence Quality | Correct |  | main | ✓ |  |  |  |  |  | 0.007 | Table 9, col (4) Subjective Coherence Quality, row GPT  GPT + overview |

### Checks: 29 failing, 236 warnings

- **fail** `tasks[0].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 6): "Initially, participants undertook a task without the aid of AI, establishing a baseline for performance"
- **fail** `tasks[0].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 6): "Initially, participants undertook a task without the aid of AI, establishing a baseline for performance"
- **fail** `tasks[0].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 5): "Initially, participants undertook a task without the aid of AI, establishing a baseline for performance"
- **fail** `tasks[0].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 5): "Initially, participants undertook a task without the aid of AI, establishing a baseline for performance"
- **fail** `tasks[0].arms[0].ai_use_required` quote_not_found: quote not found in the PDF text (p. 5): "Initially, participants undertook a task without the aid of AI, establishing a baseline for performance"
- **fail** `tasks[0].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 5): "Initially, participants undertook a task without the aid of AI, establishing a baseline for performance"
- **fail** `tasks[0].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 5): "Initially, participants undertook a task without the aid of AI, establishing a baseline for performance"
- **fail** `tasks[0].results[0].stats` quote_not_found: quote not found in the PDF text (p. 7): "Quality"
- **fail** `tasks[0].results[1].stats` quote_not_found: quote not found in the PDF text (p. 7): "Quality"
- **fail** `tasks[0].results[1].effect` quote_not_found: quote not found in the PDF text (p. 7): "Quality"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 4.38 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 0.45 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 5.68 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 0.61 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 7.098 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 0.824 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 0.16 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 5023.0 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 4.043 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 4.498 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.844 does not appear in its quote
- **fail** `tasks[1].results[2].stats:mean` number_not_in_quote: mean = 2260.0 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = 5.856 does not appear in its quote
- **fail** `tasks[1].results[6].stats:mean` number_not_in_quote: mean = 5.325 does not appear in its quote
- **fail** `tasks[1].results[8].stats:mean` number_not_in_quote: mean = 5.954 does not appear in its quote
- **fail** `estimates[E20_4]` source_cell_mismatch: effect -689.191 is not printed in the cited cell “ 1,129.143” (Table 10, row “Timing”, column “Treatment effect”)
- **fail** `estimates[E20_5]` source_cell_mismatch: effect 0.752 is not printed in the cited cell “ 1.365” (Table 10, row “Timing”, column “Effect size Value”)
- **fail** `estimates[E14_4]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 3, column 1): E14_4, E20_4
- **fail** `estimates[E14_5]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 3, column 6): E14_5, E20_5
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 130 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 129 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.067 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.061 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.059 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 129 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 150.204 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.077 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.072 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 135.181 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 136.614 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 129.681 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.143 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.138 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.131 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.067 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.053 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 121.833 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 372 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.289 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 105 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.805 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 267 is on the cited page but not in the quote
- …
