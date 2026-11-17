# Split extraction, a trial — Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality (43d60f4bf29e)

Four passes run 2026-11-17 05:29 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 170,933 input and 109,004 output tokens, about $1.65. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Inside the frontier: creative product innovation and development | Participants brainstormed beverage concepts in an assessment task, then conceptualized a footwear idea for niche markets across 18 subtasks covering creativity, analytical thinking, writing proficiency, and persuasiveness. | BCG management consultants | p. 6 ✓ “Approximately half of the participants (385 subjects) tackled a series of tasks that prompted them to conceptualize and develop new products” |
| T2 | Outside the frontier: business problem-solving | Participants analyzed distribution channels in an assessment task, then transitioned to brand analysis using spreadsheet data and interviews to provide actionable strategic recommendations to a CEO. | BCG management consultants | p. 6 ✓ “The other half (373 subjects) engaged in business problem-solving tasks using quantitative data, customer and company interviews, and a persuasive writing component.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (Inside) | No AI support. | BCG management consultants | 130 | p. 6 ✓ “GPT + overview (A) N 126 \| GPT only (B) N 129 \| Control (C) N 130” | p. 7 ✓ “The first group (a control condition) proceeded without AI support.” |
| T1 | T1 |  |  | GPT only (Inside) | Access to an AI tool based on GPT-4. | BCG management consultants | 129 | p. 6 ✓ “GPT + overview (A) N 126 \| GPT only (B) N 129 \| Control (C) N 130” | p. 7 ✓ “The second group (“GPT only”) had the assistance of an AI tool based on GPT-4.” |
| T2 | T1 |  |  | GPT + overview (Inside) | Access to GPT-4 plus a supplementary prompt engineering overview including instructional videos and documents. | BCG management consultants | 126 | p. 6 ✓ “GPT + overview (A) N 126 \| GPT only (B) N 129 \| Control (C) N 130” | p. 7 ✓ “The third group (“GPT + overview”) utilized the same AI tool but also received a supplementary prompt engineering overview” |
| C2 | T2 | yes | no_ai_concurrent | Control (Outside) | No AI support. | BCG management consultants | 129 | p. 6 ✓ “GPT + overview N 125 \| GPT only N 119 \| Control N 129” | p. 7 ✓ “The first group (a control condition) proceeded without AI support.” |
| T3 | T2 |  |  | GPT only (Outside) | Access to an AI tool based on GPT-4. | BCG management consultants | 119 | p. 6 ✓ “GPT + overview N 125 \| GPT only N 119 \| Control N 129” | p. 7 ✓ “The second group (“GPT only”) had the assistance of an AI tool based on GPT-4.” |
| T4 | T2 |  |  | GPT + overview (Outside) | Access to GPT-4 plus a supplementary prompt engineering overview. | BCG management consultants | 125 | p. 6 ✓ “GPT + overview N 125 \| GPT only N 119 \| Control N 129” | p. 7 ✓ “The third group (“GPT + overview”) utilized the same AI tool but also received a supplementary prompt engineering overview” |
| C3 | T1 | yes | no_ai_prior | Assessment task (no AI baseline) | Assessment task completed without AI assistance. | AI-treated BCG consultants |  |  | p. 6 ✗ “Initially, participants undertook a task without the aid of AI, establishing a baseline for performance” |
| T5 | T1 |  |  | GPT-4 (pooled AI treatments) | Access to GPT-4 (combining GPT only and GPT + overview arms). | AI-treated BCG consultants |  |  | p. 10 ✓ “By segmenting subjects exposed to one of the two AI conditions into two distinct categories” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_qual | Quality | 1-10 scale | up | performance | rating | productivity_quality | output | Composite quality score averaged across human grader ratings on 18 subtasks. | p. 8 ✓ “The primary outcome variable in the experiment is the quality of the subjects’ responses. To quantify this quality, we employed a set of human graders” |
| out_qual_gpt | Quality (GPT) | 1-10 scale | up | performance | rating | productivity_quality | output | Composite quality score independently evaluated by GPT-4 across 18 subtasks. | p. 8 ✓ “As an additional assessment, we utilized GPT-4 to independently score subjects’ responses... a composite “quality (GPT)” score.” |
| out_comp | Percentage Completion | Percentage | up | performance | completion_share | productivity_time | worker | The percentage of the 18 subtasks that subjects successfully completed. | p. 10 ✓ “Table 5 presents the results related to the percentage of tasks completed by subjects, this analysis’s dependent variable.” |
| out_time_in | Timing | Seconds | down | performance | duration | productivity_time | worker | The total number of seconds that subjects took to reach the final question. | p. 12 ✓ “we nevertheless tracked the amount of time that they took to reach this last question... Table 6 uses this Timing variable as the dependent variable.” |
| out_qual_cat_creat | Creativity Quality | 1-10 scale | up | performance | rating | productivity_quality | output | Human grader rating on questions specifically testing creativity. | p. 9 ✓ “As a robustness check, we isolated the quality of responses within each category (creativity, analytical thinking, writing proficiency, and persuasiveness)” |
| out_qual_cat_analyt | Analytical Thinking Quality | 1-10 scale | up | performance | rating | productivity_quality | output | Human grader rating on questions specifically testing analytical thinking. | p. 9 ✓ “As a robustness check, we isolated the quality of responses within each category (creativity, analytical thinking, writing proficiency, and persuasiveness)” |
| out_qual_cat_writ | Writing Proficiency Quality | 1-10 scale | up | performance | rating | productivity_quality | output | Human grader rating on questions specifically testing writing proficiency. | p. 9 ✓ “As a robustness check, we isolated the quality of responses within each category (creativity, analytical thinking, writing proficiency, and persuasiveness)” |
| out_qual_cat_persu | Persuasiveness Quality | 1-10 scale | up | performance | rating | productivity_quality | output | Human grader rating on questions specifically testing persuasiveness. | p. 9 ✓ “As a robustness check, we isolated the quality of responses within each category (creativity, analytical thinking, writing proficiency, and persuasiveness)” |
| out_qual_ind_ideas | Quality (Individual Ideas) | 1-10 scale | up | performance | rating | productivity_quality | output | Creativity of individual shoe design ideas from the first question rated by artist evaluators. | p. 14 ✓ “we replicate our analysis on a new set of grading data. Specifically, we carry out this replication using the grades that artist evaluators assigned to shoe design ideas” |
| out_qual_des | Quality (Design Experts) | 1-10 scale | up | performance | rating | productivity_quality | output | Average quality scores across all 18 questions assessed by independent shoe design experts. | p. 16 ✓ “we expanded our robustness checks with the shoe design experts. Although the earlier analysis focused on the creativity of ideas from the first question, this expanded analysis covers all 18 questions” |
| out_qual_des_creat | Creativity Quality (Design Experts) | 1-10 scale | up | performance | rating | productivity_quality | output | Creativity scores evaluated by design experts. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| out_qual_des_analyt | Analytical Thinking Quality (Design Experts) | 1-10 scale | up | performance | rating | productivity_quality | output | Analytical thinking scores evaluated by design experts. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| out_qual_des_writ | Writing Proficiency Quality (Design Experts) | 1-10 scale | up | performance | rating | productivity_quality | output | Writing proficiency scores evaluated by design experts. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| out_qual_des_persu | Persuasiveness Quality (Design Experts) | 1-10 scale | up | performance | rating | productivity_quality | output | Persuasiveness scores evaluated by design experts. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| out_corr | Correctness | Binary indicator | up | performance | pass_rate | productivity_quality | output | Binary variable where one indicates an accurate strategic recommendation and zero signifies otherwise. | p. 13 ✓ “For this task outside the frontier, our primary evaluation metric is “correctness,” which is represented as a binary variable” |
| out_time_out | Timing | Seconds | down | performance | duration | productivity_time | worker | The number of seconds subjects spent on the task before submission. | p. 13 ✓ “Table 8 examines the influence of the AI treatments on the time taken by participants to complete tasks... The dependent variable here is Timing” |
| out_coh | Subjective Coherence Quality | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by independent sets of graders blind to the correct strategic solution based on the clarity, persuasiveness, and coherence of reasoning. | p. 14 ✓ “The dependent variable, Subjective coherence quality, captures how well arguments were structured and supported as assessed on a 1–10 scale.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_t2_vs_c | T1 | T2 vs C | out_qual | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 3, Figure 7, Table 10 | In task_in, GPT + overview (Inside) versus Control (Inside) on Quality, for Full sample. | p. 8 ✓ “Across all specifications, both treatments—GPT + overview and GPT only—demonstrate positive effects.” |
| est_qual_t1_vs_c | T1 | T1 vs C | out_qual | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 3, Figure 7, Table 10 | In task_in, GPT only (Inside) versus Control (Inside) on Quality, for Full sample. | p. 8 ✓ “Across all specifications, both treatments—GPT + overview and GPT only—demonstrate positive effects.” |
| est_qual_t2_vs_t1 | T1 | T2 vs T1 | out_qual | Full sample |  | ai_vs_ai |  | Table 4 | In task_in, GPT + overview (Inside) versus GPT only (Inside) on Quality, for Full sample. | p. 10 ✓ “The bottom of Table 4 displays a p-value that tests whether the effects of receiving GPT + overview were equivalent to those of being assigned to GPT only” |
| est_qual_gpt_t2_vs_c | T1 | T2 vs C | out_qual_gpt | Full sample |  | ai_vs_no_ai |  | Table 4 | In task_in, GPT + overview (Inside) versus Control (Inside) on Quality (GPT), for Full sample. | p. 9 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment” |
| est_qual_gpt_t1_vs_c | T1 | T1 vs C | out_qual_gpt | Full sample |  | ai_vs_no_ai |  | Table 4 | In task_in, GPT only (Inside) versus Control (Inside) on Quality (GPT), for Full sample. | p. 9 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients... and 1.22 above the control group for the GPT-only treatment” |
| est_qual_gpt_t2_vs_t1 | T1 | T2 vs T1 | out_qual_gpt | Full sample |  | ai_vs_ai |  | Table 4 | In task_in, GPT + overview (Inside) versus GPT only (Inside) on Quality (GPT), for Full sample. | p. 10 ✓ “The bottom of Table 4 displays a p-value that tests whether the effects of receiving GPT + overview were equivalent to those of being assigned to GPT only” |
| est_comp_t2_vs_c | T1 | T2 vs C | out_comp | Full sample |  | ai_vs_no_ai |  | Table 5, Figure 7, Table 10 | In task_in, GPT + overview (Inside) versus Control (Inside) on Percentage Completion, for Full sample. | p. 10 ✓ “Across columns (1), (2), and (3) in Table 5, the two treatment conditions (GPT + overview and GPT) only demonstrate a positive effect on task completion.” |
| est_comp_t1_vs_c | T1 | T1 vs C | out_comp | Full sample |  | ai_vs_no_ai |  | Table 5, Figure 7, Table 10 | In task_in, GPT only (Inside) versus Control (Inside) on Percentage Completion, for Full sample. | p. 10 ✓ “Across columns (1), (2), and (3) in Table 5, the two treatment conditions (GPT + overview and GPT) only demonstrate a positive effect on task completion.” |
| est_comp_t2_vs_t1 | T1 | T2 vs T1 | out_comp | Full sample |  | ai_vs_ai |  | Table 5 | In task_in, GPT + overview (Inside) versus GPT only (Inside) on Percentage Completion, for Full sample. | p. 10 ✓ “directly comparing the two AI treatments reveals that the difference in their impacts is not statistically significant.” |
| est_time_in_t2_vs_c | T1 | T2 vs C | out_time_in | Full sample |  | ai_vs_no_ai |  | Table 6, Figure 7, Table 10 | In task_in, GPT + overview (Inside) versus Control (Inside) on Timing, for Full sample. | p. 12 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions” |
| est_time_in_t1_vs_c | T1 | T1 vs C | out_time_in | Full sample |  | ai_vs_no_ai |  | Table 6, Figure 7, Table 10 | In task_in, GPT only (Inside) versus Control (Inside) on Timing, for Full sample. | p. 12 ✓ “and the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds” |
| est_time_in_t2_vs_t1 | T1 | T2 vs T1 | out_time_in | Full sample |  | ai_vs_ai |  | Table 6 | In task_in, GPT + overview (Inside) versus GPT only (Inside) on Timing, for Full sample. | p. 12 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| est_cat_creat_t2_vs_c | T1 | T2 vs C | out_qual_cat_creat | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT + overview (Inside) versus Control (Inside) on Creativity Quality, for Full sample. | p. 9 ✓ “Each of the regressions demonstrates a significant effect of introducing AI on knowledge workers’ performance, with very sizable results for all question categories.” |
| est_cat_creat_t1_vs_c | T1 | T1 vs C | out_qual_cat_creat | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT only (Inside) versus Control (Inside) on Creativity Quality, for Full sample. | p. 9 ✓ “Each of the regressions demonstrates a significant effect of introducing AI on knowledge workers’ performance, with very sizable results for all question categories.” |
| est_cat_analyt_t2_vs_c | T1 | T2 vs C | out_qual_cat_analyt | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT + overview (Inside) versus Control (Inside) on Analytical Thinking Quality, for Full sample. | p. 9 ✓ “Each of the regressions demonstrates a significant effect of introducing AI on knowledge workers’ performance, with very sizable results for all question categories.” |
| est_cat_analyt_t1_vs_c | T1 | T1 vs C | out_qual_cat_analyt | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT only (Inside) versus Control (Inside) on Analytical Thinking Quality, for Full sample. | p. 9 ✓ “Each of the regressions demonstrates a significant effect of introducing AI on knowledge workers’ performance, with very sizable results for all question categories.” |
| est_cat_writ_t2_vs_c | T1 | T2 vs C | out_qual_cat_writ | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT + overview (Inside) versus Control (Inside) on Writing Proficiency Quality, for Full sample. | p. 9 ✓ “Each of the regressions demonstrates a significant effect of introducing AI on knowledge workers’ performance, with very sizable results for all question categories.” |
| est_cat_writ_t1_vs_c | T1 | T1 vs C | out_qual_cat_writ | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT only (Inside) versus Control (Inside) on Writing Proficiency Quality, for Full sample. | p. 9 ✓ “Each of the regressions demonstrates a significant effect of introducing AI on knowledge workers’ performance, with very sizable results for all question categories.” |
| est_cat_persu_t2_vs_c | T1 | T2 vs C | out_qual_cat_persu | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT + overview (Inside) versus Control (Inside) on Persuasiveness Quality, for Full sample. | p. 9 ✓ “Each of the regressions demonstrates a significant effect of introducing AI on knowledge workers’ performance, with very sizable results for all question categories.” |
| est_cat_persu_t1_vs_c | T1 | T1 vs C | out_qual_cat_persu | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT only (Inside) versus Control (Inside) on Persuasiveness Quality, for Full sample. | p. 9 ✓ “Each of the regressions demonstrates a significant effect of introducing AI on knowledge workers’ performance, with very sizable results for all question categories.” |
| est_qual_prepost_bottom | T1 | T5 vs C3 | out_qual | Bottom-half skills |  | pre_vs_post |  | Figure 4 | In task_in, GPT-4 (pooled AI treatments) versus Assessment task (no AI baseline) on Quality, for Bottom-half skills. | p. 10 ✓ “By segmenting subjects exposed to one of the two AI conditions into two distinct categories... we observed performance enhancements in the experimental task for both groups” |
| est_qual_prepost_top | T1 | T5 vs C3 | out_qual | Top-half skills |  | pre_vs_post |  | Figure 4 | In task_in, GPT-4 (pooled AI treatments) versus Assessment task (no AI baseline) on Quality, for Top-half skills. | p. 10 ✓ “By segmenting subjects exposed to one of the two AI conditions into two distinct categories... we observed performance enhancements in the experimental task for both groups” |
| est_qual_prepost_interact | T1 | T5 vs C3 | out_qual | Bottom-half vs top-half skills |  | interaction |  | Figure 4 | In task_in, GPT-4 (pooled AI treatments) versus Assessment task (no AI baseline) on Quality, for Bottom-half vs top-half skills. | p. 10 ✓ “Note that the top-half-skill performers also received a significant boost, although not as much as the bottom-half-skill performers.” |
| est_qual_ind_t2_vs_c | T1 | T2 vs C | out_qual_ind_ideas | Full sample |  | ai_vs_no_ai |  | Table 11 | In task_in, GPT + overview (Inside) versus Control (Inside) on Quality (Individual Ideas), for Full sample. | p. 16 ✓ “both treatments—GPT + overview and GPT only—demonstrate positive effects across all specifications.” |
| est_qual_ind_t1_vs_c | T1 | T1 vs C | out_qual_ind_ideas | Full sample |  | ai_vs_no_ai |  | Table 11 | In task_in, GPT only (Inside) versus Control (Inside) on Quality (Individual Ideas), for Full sample. | p. 16 ✓ “both treatments—GPT + overview and GPT only—demonstrate positive effects across all specifications.” |
| est_qual_ind_t2_vs_t1 | T1 | T2 vs T1 | out_qual_ind_ideas | Full sample |  | ai_vs_ai |  | Table 11 | In task_in, GPT + overview (Inside) versus GPT only (Inside) on Quality (Individual Ideas), for Full sample. | p. 16 ✓ “As with the original analysis, the GPT + overview treatment exhibits a more pronounced positive effect than GPT only, although this difference is not statistically significant” |
| est_qual_des_t2_vs_c | T1 | T2 vs C | out_qual_des | Full sample |  | ai_vs_no_ai |  | Table 12 | In task_in, GPT + overview (Inside) versus Control (Inside) on Quality (Design Experts), for Full sample. | p. 17 ✓ “Across all specifications, both the GPT + overview and GPT-only treatments show a significant and substantial improvement in the quality of work produced by participants.” |
| est_qual_des_t1_vs_c | T1 | T1 vs C | out_qual_des | Full sample |  | ai_vs_no_ai |  | Table 12 | In task_in, GPT only (Inside) versus Control (Inside) on Quality (Design Experts), for Full sample. | p. 17 ✓ “Across all specifications, both the GPT + overview and GPT-only treatments show a significant and substantial improvement in the quality of work produced by participants.” |
| est_qual_des_t2_vs_t1 | T1 | T2 vs T1 | out_qual_des | Full sample |  | ai_vs_ai |  | Table 12 | In task_in, GPT + overview (Inside) versus GPT only (Inside) on Quality (Design Experts), for Full sample. | p. 17 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| est_qual_des_creat_t2_vs_c | T1 | T2 vs C | out_qual_des_creat | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT + overview (Inside) versus Control (Inside) on Creativity Quality (Design Experts), for Full sample. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| est_qual_des_creat_t1_vs_c | T1 | T1 vs C | out_qual_des_creat | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT only (Inside) versus Control (Inside) on Creativity Quality (Design Experts), for Full sample. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| est_qual_des_analyt_t2_vs_c | T1 | T2 vs C | out_qual_des_analyt | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT + overview (Inside) versus Control (Inside) on Analytical Thinking Quality (Design Experts), for Full sample. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| est_qual_des_analyt_t1_vs_c | T1 | T1 vs C | out_qual_des_analyt | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT only (Inside) versus Control (Inside) on Analytical Thinking Quality (Design Experts), for Full sample. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| est_qual_des_writ_t2_vs_c | T1 | T2 vs C | out_qual_des_writ | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT + overview (Inside) versus Control (Inside) on Writing Proficiency Quality (Design Experts), for Full sample. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| est_qual_des_writ_t1_vs_c | T1 | T1 vs C | out_qual_des_writ | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT only (Inside) versus Control (Inside) on Writing Proficiency Quality (Design Experts), for Full sample. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| est_qual_des_persu_t2_vs_c | T1 | T2 vs C | out_qual_des_persu | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT + overview (Inside) versus Control (Inside) on Persuasiveness Quality (Design Experts), for Full sample. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| est_qual_des_persu_t1_vs_c | T1 | T1 vs C | out_qual_des_persu | Full sample |  | ai_vs_no_ai |  |  | In task_in, GPT only (Inside) versus Control (Inside) on Persuasiveness Quality (Design Experts), for Full sample. | p. 17 ✓ “These positive effects remain statistically significant when the analysis is disaggregated by question type (creativity, analytical thinking, writing proficiency, and persuasiveness).” |
| est_corr_t2_vs_c | T2 | T4 vs C2 | out_corr | Full sample |  | ai_vs_no_ai |  | Table 7, Figure 5, Figure 7, Table 10 | In task_out, GPT + overview (Outside) versus Control (Outside) on Correctness, for Full sample. | p. 13 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact” |
| est_corr_t1_vs_c | T2 | T3 vs C2 | out_corr | Full sample |  | ai_vs_no_ai |  | Table 7, Figure 5, Figure 7, Table 10 | In task_out, GPT only (Outside) versus Control (Outside) on Correctness, for Full sample. | p. 13 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact” |
| est_corr_t2_vs_t1 | T2 | T4 vs T3 | out_corr | Full sample |  | ai_vs_ai |  | Table 7 | In task_out, GPT + overview (Outside) versus GPT only (Outside) on Correctness, for Full sample. | p. 13 ✓ “When directly comparing the two treatments, the difference in their impacts is statistically significant at the 10% level across specifications.” |
| est_time_out_t2_vs_c | T2 | T4 vs C2 | out_time_out | Full sample |  | ai_vs_no_ai |  | Table 8, Figure 7, Table 10 | In task_out, GPT + overview (Outside) versus Control (Outside) on Timing, for Full sample. | p. 13 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent” |
| est_time_out_t1_vs_c | T2 | T3 vs C2 | out_time_out | Full sample |  | ai_vs_no_ai |  | Table 8, Figure 7, Table 10 | In task_out, GPT only (Outside) versus Control (Outside) on Timing, for Full sample. | p. 13 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent” |
| est_time_out_t2_vs_t1 | T2 | T4 vs T3 | out_time_out | Full sample |  | ai_vs_ai |  | Table 8 | In task_out, GPT + overview (Outside) versus GPT only (Outside) on Timing, for Full sample. | p. 13 ✓ “coefficients reveals that GPT + overview recorded a more substantial—and statistically significant—decrease in time spent compared with the GPT-only group” |
| est_coh_t2_vs_c | T2 | T4 vs C2 | out_coh | Full sample |  | ai_vs_no_ai |  | Table 9, Figure 7, Table 10 | In task_out, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for Full sample. | p. 14 ✓ “Across all specifications, subjects using AI (whether GPT + overview or GPT only) consistently outperformed those not using AI in terms of subjective coherence quality” |
| est_coh_t1_vs_c | T2 | T3 vs C2 | out_coh | Full sample |  | ai_vs_no_ai |  | Table 9, Figure 7, Table 10 | In task_out, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for Full sample. | p. 14 ✓ “Across all specifications, subjects using AI (whether GPT + overview or GPT only) consistently outperformed those not using AI in terms of subjective coherence quality” |
| est_coh_t2_vs_t1 | T2 | T4 vs T3 | out_coh | Full sample |  | ai_vs_ai |  | Table 9 | In task_out, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for Full sample. | p. 15 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| est_coh_inc_t2_vs_c | T2 | T4 vs C2 | out_coh | Incorrect response |  | ai_vs_no_ai |  | Table 9, Figure 6 | In task_out, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for Incorrect response. | p. 14 ✓ “Column (3) in Table 9 repeats the specification in column (2) in Table 9 for the subset of participants with incorrect answers” |
| est_coh_inc_t1_vs_c | T2 | T3 vs C2 | out_coh | Incorrect response |  | ai_vs_no_ai |  | Table 9, Figure 6 | In task_out, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for Incorrect response. | p. 14 ✓ “Column (3) in Table 9 repeats the specification in column (2) in Table 9 for the subset of participants with incorrect answers” |
| est_coh_inc_t2_vs_t1 | T2 | T4 vs T3 | out_coh | Incorrect response |  | ai_vs_ai |  | Table 9 | In task_out, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for Incorrect response. | p. 15 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |
| est_coh_cor_t2_vs_c | T2 | T4 vs C2 | out_coh | Correct response |  | ai_vs_no_ai |  | Table 9, Figure 6 | In task_out, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for Correct response. | p. 14 ✓ “and column (4) in Table 9 does the same for those with correct answers.” |
| est_coh_cor_t1_vs_c | T2 | T3 vs C2 | out_coh | Correct response |  | ai_vs_no_ai |  | Table 9, Figure 6 | In task_out, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for Correct response. | p. 14 ✓ “and column (4) in Table 9 does the same for those with correct answers.” |
| est_coh_cor_t2_vs_t1 | T2 | T4 vs T3 | out_coh | Correct response |  | ai_vs_ai |  | Table 9 | In task_out, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for Correct response. | p. 15 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |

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
| Variable | GPT + overview (A) N | GPT + overview (A) Mean | GPT + overview (A) SD | GPT only (B) N | GPT only (B) Mean | GPT only (B) SD | Control (C) N | Control (C) Mean | Control (C) SD | p-values (A  B, A  C, B  C) |
|---|---|---|---|---|---|---|---|---|---|---|
| Female |  |  |  |  |  |  |  |  |  | 0.16, 0.86, 0.72 |
| English |  |  |  |  |  |  |  |  |  | 0.96, 0.67, 0.50 |
| Tenure |  |  |  |  |  |  |  |  |  | 0.96, 0.67, 0.57 |
| Location |  |  |  |  |  |  |  |  |  | 0.52, 0.83, 0.86 |
| Tech Openness |  |  |  |  |  |  |  |  |  | 0.76, 0.80, 0.74 |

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
| Female |  | - 0.153*** | - 0.156*** | - 0.042 |
| Female (SE) |  | (0.057) | (0.057) | (0.049) |
| English Native |  | 0.066 | 0.070 | 0.097* |
| English Native (SE) |  | (0.061) | (0.063) | (0.055) |
| Low Tenure |  | 0.045 | 0.045 | 0.018 |
| Low Tenure (SE) |  | (0.052) | (0.054) | (0.048) |
| Location |  | - 0.029 | - 0.029 | 0.050 |
| Location (SE) |  | (0.067) | (0.069) | (0.061) |
| Tech Openness |  | 0.068 | 0.067 | 0.065 |
| Tech Openness (SE) |  | (0.056) | (0.063) | (0.058) |
| AI-exposure controls |  |  | Yes | Yes |
| R2 | 0.610 | 0.642 | 0.646 | 0.639 |
| GPT  GPT + overview | 0.014 | 0.025 | 0.021 | 0.049 |
| Control mean | 4.375 | 4.375 | 4.375 | 7.098 |
| Observations | 385 | 385 | 385 | 385 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the quality of the responses for the experimental task inside the frontier. Each column displays the results of a distinct linear regression model. Columns (1)–(3) have the average response quality as their dependent variable; each response was independently graded by three human evaluators. In contrast, column (4) uses the average response quality in the experimental task as determined by GPT. Columns (2) and (3) incorporate the average response quality from the assessment task as graded by human evaluators, whereas column (4) utilizes the GPT-evaluated metric. Columns (3) and (4) add seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:1 0; **p < 0:0 5; ***p < 0:01.

### Table 5 (p. 10) — Inside the Frontier—Completion

Cells found on the page: 51/51 (table_cells).

| Variable | (1) Percentage Completion | (2) Percentage Completion | (3) Percentage Completion |
|---|---|---|---|
| GPT + overview | 0.111*** | 0.109*** | 0.105*** |
| GPT + overview (SE) | (0.020) | (0.020) | (0.020) |
| GPT only | 0.090*** | 0.088*** | 0.082*** |
| GPT only (SE) | (0.021) | (0.021) | (0.018) |
| Assessment |  | - 0.007 | 0.006 |
| Assessment (SE) |  | (0.013) | (0.011) |
| Female |  | - 0.001 | 0.014 |
| Female (SE) |  | (0.018) | (0.016) |
| English Native |  | 0.014 | - 0.003 |
| English Native (SE) |  | (0.020) | (0.019) |
| Low Tenure |  | 0.025 | 0.025* |
| Low Tenure (SE) |  | (0.017) | (0.015) |
| Location |  | - 0.021 | - 0.004 |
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

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the subject’s task completion for the experimental task inside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is the percentage of subtasks (of 18) that subjects successfully completed. Columns (2) and (3) use the average response quality in the assessment task as evaluated by two human graders as a control. Column (3) additionally includes the percentage of completed questions in the assessment task and seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:10; ***p < 0:01.

### Table 6 (p. 11) — Inside the Frontier—Timing

Cells found on the page: 51/51 (table_cells).

| Variable | (1) Timing | (2) Timing | (3) Timing |
|---|---|---|---|
| GPT + overview | - 1,129.143*** | - 1,105.622*** | - 1,094.640*** |
| GPT + overview (SE) | (135.181) | (136.614) | (129.681) |
| GPT only | - 1,388.415*** | - 1,356.364*** | - 1,351.998*** |
| GPT only (SE) | (150.204) | (152.252) | (138.056) |
| Assessment |  | 159.955* | - 0.376 |
| Assessment (SE) |  | (88.270) | (81.973) |
| Female |  | 53.466 | - 4.081 |
| Female (SE) |  | (141.422) | (134.884) |
| English Native |  | - 70.594 | 144.690 |
| English Native (SE) |  | (147.939) | (143.001) |
| Low Tenure |  | - 89.041 | - 18.741 |
| Low Tenure (SE) |  | (128.835) | (117.147) |
| Location |  | 45.125 | 12.766 |
| Location (SE) |  | (151.060) | (144.315) |
| Tech Openness |  | - 45.955 | - 96.996 |
| Tech Openness (SE) |  | (132.155) | (132.153) |
| Timing (Assessment) |  |  | 1.474*** |
| Timing (Assessment) (SE) |  |  | (0.183) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.196 | 0.206 | 0.345 |
| GPT  GPT + overview | 0.137 | 0.155 | 0.124 |
| Control mean | 5,023 | 5,023 | 5,023 |
| Observations | 385 | 385 | 385 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on timing the experimental task inside the frontier. The dependent variable represents the total number of seconds that subjects took to reach the final question (question 18). Each column displays the results of a distinct linear regression model. Columns (2) and (3) use the average response quality in the assessment task as evaluated by two human graders as a control. Column (3) additionally includes the timing necessary to reach the last question in the assessment task as well as seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:1 0; ***p < 0:0 1.

### Table 7 (p. 12) — Outside the Frontier—Correctness

Cells found on the page: 49/49 (table_cells).

| Variable | (1) Correctness | (2) Correctness | (3) Correctness |
|---|---|---|---|
| GPT + overview | - 0.245*** | - 0.245*** | - 0.248*** |
| GPT + overview (SE) | (0.054) | (0.054) | (0.054) |
| GPT only | - 0.139*** | - 0.145*** | - 0.145*** |
| GPT only (SE) | (0.053) | (0.052) | (0.053) |
| Assessment |  | 0.109** | 0.117** |
| Assessment (SE) |  | (0.046) | (0.047) |
| Female |  | - 0.063 | - 0.073 |
| Female (SE) |  | (0.050) | (0.053) |
| English Native |  | - 0.096** | - 0.097** |
| English Native (SE) |  | (0.046) | (0.048) |
| Low Tenure |  | - 0.118*** | - 0.118** |
| Low Tenure (SE) |  | (0.045) | (0.046) |
| Location |  | - 0.098* | - 0.104* |
| Location (SE) |  | (0.052) | (0.053) |
| Tech Openness |  | 0.012 | 0.016 |
| Tech Openness (SE) |  | (0.050) | (0.052) |
| AI-exposure controls |  |  | Yes |
| R2 | 0.051 | 0.099 | 0.109 |
| GPT  GPT + overview | 0.082 | 0.095 | 0.088 |
| Control mean | 0.844 | 0.844 | 0.844 |
| Observations | 373 | 373 | 373 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the correctness of the responses for the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is a binary indicator for whether the subject provided the correct strategic recommendation (1  correct, 0  incorrect). Columns (2) and (3) include a binary correctness metric from the assessment task as graded by human evaluators and a set of controls. Column (3) additionally includes seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:1 0; **p < 0:0 5; ***p < 0:01.

### Table 8 (p. 13) — Outside the Frontier—Timing

Cells found on the page: 49/49 (table_cells).

| Variable | (1) Timing | (2) Timing | (3) Timing |
|---|---|---|---|
| GPT + overview | - 689.191*** | - 671.526*** | - 677.139*** |
| GPT + overview (SE) | (115.266) | (94.987) | (96.131) |
| GPT only | - 407.329*** | - 279.837*** | - 287.775*** |
| GPT only (SE) | (121.833) | (95.751) | (97.945) |
| Assessment Timing |  | 0.681*** | 0.681*** |
| Assessment Timing (SE) |  | (0.046) | (0.046) |
| Female |  | 18.777 | 5.163 |
| Female (SE) |  | (87.671) | (90.485) |
| English Native |  | - 114.277 | - 118.673 |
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

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the time that subjects spent completing the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is Timing, which is defined as the number of seconds that subjects spent on the task before submission. Columns (2) and (3) include the timing of the assessment task and a set of controls. Column (3) additionally includes seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. ***p < 0:0 1.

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
| Female |  | - 0.437* | - 0.884 | - 0.224 |
| Female (SE) |  | (0.238) | (0.569) | (0.255) |
| English Native |  | - 0.102 | - 0.655 | 0.223 |
| English Native (SE) |  | (0.218) | (0.534) | (0.238) |
| Low Tenure |  | - 0.038 | - 0.610 | 0.229 |
| Low Tenure (SE) |  | (0.211) | (0.556) | (0.218) |
| Location |  | 0.297 | - 0.009 | 0.465* |
| Location (SE) |  | (0.231) | (0.515) | (0.245) |
| Tech Openness |  | 0.219 | - 0.150 | 0.344 |
| Tech Openness (SE) |  | (0.220) | (0.508) | (0.229) |
| AI-exposure controls |  | Yes | Yes | Yes |
| R2 | 0.085 | 0.246 | 0.222 | 0.328 |
| GPT  GPT + overview | 0.098 | 0.103 | 0.531 | 0.007 |
| Control mean | 5.856 | 5.856 | 5.325 | 5.954 |
| Observations | 372 | 372 | 105 | 267 |

*Notes:* Notes. This table examines the effects of introducing GPT-4 on the subjective coherence quality of the recommendations provided in the experimental task outside the frontier. Each column displays the results of a distinct linear regression model. The dependent variable across all columns is Subjective Coherence Quality, which is measured on a 1–10 scale. Column (2) includes the Subjective Coherence Quality of the assessment task, a set of controls, and seven presurvey AI-exposure controls: perceived current task automation (0%–100%); belief that one’s job could be automated; Likert-scale items on familiarity with text-generation tools, image-generation tools, prompt engineering, and large language model mechanics; and a five-point measure of prior ChatGPT usage frequency (never to daily). Higher scores on all seven variables indicate greater AI familiarity or usage. Columns (3) and (4) run the same regression as column (2) using different samples. Column (3) takes into account only subjects who provided an incorrect response to the experimental task. Column (4) takes into account only those who provided a correct response. The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment. All regressions include robust standard errors. *p < 0:1 0; **p < 0:05; ***p < 0:01.

### Table 10 (p. 15) — Test Statistics and Effect Sizes—Treatments vs. Control

Cells found on the page: 48/48 (table_cells).

**Panel Panel A: GPT only vs. control group**

**Panel A: GPT only vs. control group**
| Variable | Treatment effect | Test statistic Name | Test statistic Value | p-value | Effect size Name | Effect size Value |
|---|---|---|---|---|---|---|
| Inside the frontier |  |  |  |  |  |  |
| Quality | 1.307 | MWU | 15,674 | <0.000 | Rank biserial | 0.869 |
| Completion | 0.090 | t-test | 4.349 | <0.000 | Cohen d | 0.528 |
| Timing | - 1,388.415 | t-test | - 9.244 | <0.000 | Cohen d | - 1.679 |
| Outside the frontier |  |  |  |  |  |  |
| Correctness | - 0.139 | Chi squared | 9.481 | 0.002 | Cohen h | - 0.337 |
| Timing | - 407.329 | t-test | - 3.343 | 0.001 | Cohen d | - 0.444 |
| Subjective Coherence Quality | 1.046 | MWU | 10,021 | <0.000 | Rank biserial | 0.317 |

**Panel Panel B: GPT + overview vs. control group**

**Panel B: GPT + overview vs. control group**
| Variable | Treatment effect | Test statistic Name | Test statistic Value | p-value | Effect size Name | Effect size Value |
|---|---|---|---|---|---|---|
| Inside the frontier |  |  |  |  |  |  |
| Quality | 1.483 | MWU | 16,079 | <0.000 | Rank biserial | 0.963 |
| Completion | 0.111 | t-test | 5.583 | <0.000 | Cohen d | 0.651 |
| Timing | - 1,129.143 | t-test | - 8.352 | <0.000 | Cohen d | - 1.365 |
| Outside the frontier |  |  |  |  |  |  |
| Correctness | - 0.245 | Chi squared | 17.874 | <0.000 | Cohen h | - 0.560 |
| Timing | - 689.191 | t-test | - 5.980 | <0.000 | Cohen d | - 0.752 |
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
| Female |  | - 0.002 | - 0.020 |
| Female (SE) |  | (0.067) | (0.069) |
| English Native |  | - 0.007 | - 0.007 |
| English Native (SE) |  | (0.058) | (0.060) |
| Low Tenure |  | - 0.175*** | - 0.177*** |
| Low Tenure (SE) |  | (0.036) | (0.036) |
| Location |  | 0.049 | 0.042 |
| Location (SE) |  | (0.065) | (0.065) |
| Tech Openness |  | - 0.073** | - 0.001 |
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
| Female |  | - 0.121* | - 0.130** |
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

- p. 4 ✓ “a survey of 11 managing directors and partners at BCG, among the most senior executives at the firm, to confirm that the underlying competencies assessed by our experimental tasks are critical for recruiting, job performance, and career pro gression at BCG” — Surveyed sample of BCG managing directors and partners
- p. 5 ✓ “To validate the real-world importance of these tasks beyond our immediate author team, we surveyed 11 managing directors and partners at BCG.” — Surveyed sample of BCG managing directors and partners
- p. 6 ✓ “The study included 758 BCG consultants (~7% of their individual-contributor consulting workforce) performing knowledge work.” — Total sample size of consultants in the study
- p. 6 ✓ “Approximately half of the participants (385 subjects) tackled a series of tasks that prompted them to conceptualize and develop new products, focusing on aspects such as creativity, analytical skills, persuasiveness, and writing.” — Sample size for the inside the frontier task arm
- p. 6 ✓ “The other half (373 subjects) engaged in business problem-solving tasks using quantitative data, customer and company interviews, and a persuasive writing component.” — Sample size for the outside the frontier task arm
- p. 7 ✓ “The bottom 5% of performers forfeited this recognition, whereas the top 20% received additional acknowledgment to their supervisors noting their exceptional performance, potentially further impacting bonus calculations and advancement prospects.” — Performance incentive threshold percentages for participants
- p. 8 ✓ “Participants responded to a total of 18 tasks (or as many as they could within the given time).” — Total number of tasks inside the frontier
- p. 9 ✓ “In column (1) in Table 4, GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase, with GPT only producing a 1.31 (or 29.9%) increase.” — Increase in quality scores for inside the frontier tasks
- p. 9 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment and 1.22 above the control group for the GPT-only treatment, corresponding to 19% and 17.1% improvements in performance, respectively.” — Improvement in GPT-evaluated performance scores
- p. 10 ✓ “On average, these coefficients indicate a 12.2% increase in completion rates.” — Average increase in task completion rates
- p. 10 ✓ “The control group completed on average 82% of their tasks; those in the GPT + overview group completed about 93%; and those in the GPT-only group completed about 91%.” — Task completion rates across the three conditions
- p. 10 ✓ “By segmenting subjects exposed to one of the two AI conditions into two distinct categories—top-half-skill performers (those ranking in the top 50% on the assessment task) and bottom-half-skill performers (those in the bottom 50%)—we observed performance enhancements in the experimental task for both groups when leveraging GPT-4.” — Sample splitting based on assessment task performance percentiles
- p. 11 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds (18.8 minutes or 22.5% faster than the control), and the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds (23.1 minutes or 27.6% faster than the control).” — Reduction in time spent on tasks inside the frontier
- p. 11 ✓ “Not only did using AI increase the number of subtasks completed by more than 12%, it also enhanced the quality of the responses by an average of 32%.” — Overall performance enhancements inside the frontier
- p. 12 ✓ “Subjects in the control group were correct about this exercise about 84.5% of the time, but the AI conditions scored at 60% and 70.6% (an average decrease of 19 percentage points when combining the AI treatment conditions and comparing them with the control condition).” — Correctness rates for tasks outside the frontier
- p. 12 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease (24.5% versus 13.9%).” — Decrease in correct outcomes for outside the frontier tasks
- p. 13 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent: more than 11 minutes less for GPT + overview (a 30% decrease in time spent compared with the control mean) and more than 6 minutes less for GPT only (a decrease of 18% in time spent compared with the control mean).” — Reduction in time spent for tasks outside the frontier
- p. 13 ✓ “Column (1) in Table 9 shows that the treatment GPT + overview leads to a 1.47-point-greater score (a 25.1% increase over the control mean), with GPT only increasing the score by 1.05 points (a 17.9% increase over the control mean).” — Increase in subjective coherence quality scores
- p. 16 ✓ “In column (1) in Table 11, the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively, as compared with 33.9% and 29.9% in the main analysis, respectively.” — Increase in creativity scores from independent design experts
- p. 17 ✓ “Across 18 realistic business tasks—ranging from creative to analytical tasks—AI significantly improved performance and quality for every model specification, increasing speed by more than 25%, performance by more than 30%, and task completion by more than 12%.” — Summary of overall performance and productivity improvements inside the frontier
- p. 17 ✓ “However, for a task outside the frontier, subjects using AI were 19 percentage points less likely to produce correct solutions.” — Summary of performance decrease for task outside the frontier

## c. The estimates mapped to the estimands

### est_qual_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_t2_vs_c_t4_c1 | main | Table 4, col (1) Quality, row GPT + overview | Linear regression without controls |  | 4.375 |  |  |  |  | 385 | 1.482*** | 1.482 | mean_difference |  | 0.061 |  |  | *** |  | robust | p. 9 ✓ “GPT + overview \| 1.482*** \| 1.490*** \| 1.506*** \| 1.349***” | p. 9 ✓ “In column (1) in Table 4, GPT + overview leads to a 1.48 increase in scores over the control mean of 4.37, representing a 33.9% increase” |
| est_qual_t2_vs_c_t4_c2 | supporting | Table 4, col (2) Quality, row GPT + overview | Linear regression with assessment score and demographics |  | 4.375 |  |  |  |  | 385 | 1.490*** | 1.49 | regression_coefficient |  | 0.057 |  |  | *** |  | robust | p. 9 ✓ “GPT + overview \| 1.482*** \| 1.490*** \| 1.506*** \| 1.349***” |  |
| est_qual_t2_vs_c_t4_c3 | supporting | Table 4, col (3) Quality, row GPT + overview | Linear regression with full controls |  | 4.375 |  |  |  |  | 385 | 1.506*** | 1.506 | regression_coefficient |  | 0.061 |  |  | *** |  | robust | p. 9 ✓ “GPT + overview \| 1.482*** \| 1.490*** \| 1.506*** \| 1.349***” |  |
| est_qual_t2_vs_c_t10 | supporting | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Quality | Mann-Whitney U test |  |  |  |  |  |  |  | 1.483 | 1.483 | mean_difference |  |  |  |  | <0.000 | 16,079 |  | p. 15 ✓ “Quality \| 1.483 \| MWU \| 16,079 \| <0.000 \| Rank biserial \| 0.963” |  |
| est_qual_t2_vs_c_t2 | supporting | Table 2, panel Inside the frontier: Performance, col GPT + overview, Control, row Quality | Unadjusted sample means and standard deviations | 130 | 4.38 | 0.45 | 126 | 5.86 | 0.52 | 256 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Quality \| 126 \| 5.86 \| 0.52 \| 129 \| 5.68 \| 0.61 \| 130 \| 4.38 \| 0.45” |  |

*Why est_qual_t2_vs_c_t4_c1 is the main estimate:* Primary specification quoted in the text to describe the main effect.

### est_qual_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_t1_vs_c_t4_c1 | main | Table 4, col (1) Quality, row GPT only | Linear regression without controls |  | 4.375 |  |  |  |  | 385 | 1.307*** | 1.307 | mean_difference |  | 0.067 |  |  | *** |  | robust | p. 9 ✓ “GPT only \| 1.307*** \| 1.329*** \| 1.337*** \| 1.216***” | p. 9 ✓ “with GPT only producing a 1.31 (or 29.9%) increase.” |
| est_qual_t1_vs_c_t10 | supporting | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Quality | Mann-Whitney U test |  |  |  |  |  |  |  | 1.307 | 1.307 | mean_difference |  |  |  |  | <0.000 | 15,674 |  | p. 15 ✓ “Quality \| 1.307 \| MWU \| 15,674 \| <0.000 \| Rank biserial \| 0.869” |  |
| est_qual_t1_vs_c_t2 | supporting | Table 2, panel Inside the frontier: Performance, col GPT only, Control, row Quality | Unadjusted sample means and standard deviations | 130 | 4.38 | 0.45 | 129 | 5.68 | 0.61 | 259 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Quality \| 126 \| 5.86 \| 0.52 \| 129 \| 5.68 \| 0.61 \| 130 \| 4.38 \| 0.45” |  |

*Why est_qual_t1_vs_c_t4_c1 is the main estimate:* Primary specification quoted in the text to describe the main effect.

### est_qual_t2_vs_t1 — In task_in, GPT + overview (Inside) versus GPT only (Inside) on Quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_t2_vs_t1_t4_c1 | main | Table 4, col (1) Quality, row GPT  GPT + overview | F-test of equality between AI arms in the main model |  |  |  |  |  |  | 385 | 0.014 |  | other |  |  |  | 0.014 | 0.014 |  | robust | p. 9 ✓ “GPT  GPT + overview \| 0.014 \| 0.025 \| 0.021 \| 0.049” | p. 9 ✓ “The bottom of the table displays p-values from an F-test comparing the effects of receiving the GPT + overview treatment vs. the GPT-only treatment.” |

*Why est_qual_t2_vs_t1_t4_c1 is the main estimate:* Only estimate reported for this estimand in the main specification.

### est_qual_gpt_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Quality (GPT), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_gpt_t2_vs_c_t4_c4 | main | Table 4, col (4) Quality (GPT), row GPT + overview | Linear regression with full controls |  | 7.098 |  |  |  |  | 385 | 1.349*** | 1.349 | regression_coefficient |  | 0.058 |  |  | *** |  | robust | p. 9 ✓ “GPT + overview \| 1.482*** \| 1.490*** \| 1.506*** \| 1.349***” | p. 9 ✓ “Column (4) in Table 4 uses GPT scores as the dependent variable and shows coefficients of 1.35 above the control group for the GPT + overview treatment” |

*Why est_qual_gpt_t2_vs_c_t4_c4 is the main estimate:* Primary and only specification for GPT-graded quality outcome.

### est_qual_gpt_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Quality (GPT), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_gpt_t1_vs_c_t4_c4 | main | Table 4, col (4) Quality (GPT), row GPT only | Linear regression with full controls |  | 7.098 |  |  |  |  | 385 | 1.216*** | 1.216 | regression_coefficient |  | 0.059 |  |  | *** |  | robust | p. 9 ✓ “GPT only \| 1.307*** \| 1.329*** \| 1.337*** \| 1.216***” | p. 9 ✓ “and 1.22 above the control group for the GPT-only treatment, corresponding to 19% and 17.1% improvements in performance, respectively.” |

*Why est_qual_gpt_t1_vs_c_t4_c4 is the main estimate:* Primary and only specification for GPT-graded quality outcome.

### est_qual_gpt_t2_vs_t1 — In task_in, GPT + overview (Inside) versus GPT only (Inside) on Quality (GPT), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_gpt_t2_vs_t1_t4_c4 | main | Table 4, col (4) Quality (GPT), row GPT  GPT + overview | F-test of equality between AI arms |  |  |  |  |  |  | 385 | 0.049 |  | other |  |  |  | 0.049 | 0.049 |  | robust | p. 9 ✓ “GPT  GPT + overview \| 0.014 \| 0.025 \| 0.021 \| 0.049” |  |

*Why est_qual_gpt_t2_vs_t1_t4_c4 is the main estimate:* Only estimate reported for this estimand.

### est_comp_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Percentage Completion, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_comp_t2_vs_c_t5_c1 | main | Table 5, col (1) Percentage Completion, row GPT + overview | Linear regression without controls |  | 0.824 |  |  |  |  | 385 | 0.111*** | 0.111 | mean_difference |  | 0.02 |  |  | *** |  | robust | p. 10 ✓ “GPT + overview \| 0.111*** \| 0.109*** \| 0.105***” |  |
| est_comp_t2_vs_c_t2 | supporting | Table 2, panel Inside the frontier: Performance, col GPT + overview, Control, row Completion | Unadjusted sample means and standard deviations | 130 | 0.82 | 0.17 | 126 | 0.93 | 0.15 | 256 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Completion \| 126 \| 0.93 \| 0.15 \| 129 \| 0.91 \| 0.16 \| 130 \| 0.82 \| 0.17” | p. 10 ✓ “The control group completed on average 82% of their tasks; those in the GPT + overview group completed about 93%” |

*Why est_comp_t2_vs_c_t5_c1 is the main estimate:* Primary specification without controls.

### est_comp_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Percentage Completion, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_comp_t1_vs_c_t5_c1 | main | Table 5, col (1) Percentage Completion, row GPT only | Linear regression without controls |  | 0.824 |  |  |  |  | 385 | 0.090*** | 0.09 | mean_difference |  | 0.021 |  |  | *** |  | robust | p. 10 ✓ “GPT only \| 0.090*** \| 0.088*** \| 0.082***” |  |
| est_comp_t1_vs_c_t2 | supporting | Table 2, panel Inside the frontier: Performance, col GPT only, Control, row Completion | Unadjusted sample means and standard deviations | 130 | 0.82 | 0.17 | 129 | 0.91 | 0.16 | 259 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Completion \| 126 \| 0.93 \| 0.15 \| 129 \| 0.91 \| 0.16 \| 130 \| 0.82 \| 0.17” | p. 10 ✓ “and those in the GPT-only group completed about 91%.” |

*Why est_comp_t1_vs_c_t5_c1 is the main estimate:* Primary specification without controls.

### est_comp_t2_vs_t1 — In task_in, GPT + overview (Inside) versus GPT only (Inside) on Percentage Completion, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_comp_t2_vs_t1_t5_c1 | main | Table 5, col (1) Percentage Completion, row GPT  GPT + overview | F-test of equality between AI arms in the main model |  |  |  |  |  |  | 385 | 0.282 |  | other |  |  |  | 0.282 | 0.282 |  | robust | p. 10 ✓ “GPT  GPT + overview \| 0.282 \| 0.265 \| 0.216” | p. 10 ✓ “Notably, directly comparing the two AI treatments reveals that the difference in their impacts is not statistically significant.” |

*Why est_comp_t2_vs_t1_t5_c1 is the main estimate:* Only estimate reported for this estimand in the main specification.

### est_time_in_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Timing, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_in_t2_vs_c_t6_c1 | main | Table 6, col (1) Timing, row GPT + overview | Linear regression without controls |  | 5023 |  |  |  |  | 385 | - 1,129.143*** | -1129.143 | mean_difference |  | 135.181 |  |  | *** |  | robust | p. 11 ✓ “GPT + overview \| - 1,129.143*** \| - 1,105.622*** \| - 1,094.640***” | p. 11 ✓ “The GPT + overview treatment reduces time spent on the first 17 questions by 1,129 seconds (18.8 minutes or 22.5% faster than the control)” |

*Why est_time_in_t2_vs_c_t6_c1 is the main estimate:* Primary specification without controls.

### est_time_in_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Timing, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_in_t1_vs_c_t6_c1 | main | Table 6, col (1) Timing, row GPT only | Linear regression without controls |  | 5023 |  |  |  |  | 385 | - 1,388.415*** | -1388.415 | mean_difference |  | 150.204 |  |  | *** |  | robust | p. 11 ✓ “GPT only \| - 1,388.415*** \| - 1,356.364*** \| - 1,351.998***” | p. 11 ✓ “and the GPT-only treatment reduces time spent on the first 17 questions by 1,388 seconds (23.1 minutes or 27.6% faster than the control).” |

*Why est_time_in_t1_vs_c_t6_c1 is the main estimate:* Primary specification without controls.

### est_time_in_t2_vs_t1 — In task_in, GPT + overview (Inside) versus GPT only (Inside) on Timing, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_in_t2_vs_t1_t6_c1 | main | Table 6, col (1) Timing, row GPT  GPT + overview | F-test of equality between AI arms in the main model |  |  |  |  |  |  | 385 | 0.137 |  | other |  |  |  | 0.137 | 0.137 |  | robust | p. 11 ✓ “GPT  GPT + overview \| 0.137 \| 0.155 \| 0.124” |  |

*Why est_time_in_t2_vs_t1_t6_c1 is the main estimate:* Only estimate reported for this estimand in the main specification.

### est_cat_creat_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Creativity Quality, for Full sample.

*No estimate mapped.*

### est_cat_creat_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Creativity Quality, for Full sample.

*No estimate mapped.*

### est_cat_analyt_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Analytical Thinking Quality, for Full sample.

*No estimate mapped.*

### est_cat_analyt_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Analytical Thinking Quality, for Full sample.

*No estimate mapped.*

### est_cat_writ_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Writing Proficiency Quality, for Full sample.

*No estimate mapped.*

### est_cat_writ_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Writing Proficiency Quality, for Full sample.

*No estimate mapped.*

### est_cat_persu_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Persuasiveness Quality, for Full sample.

*No estimate mapped.*

### est_cat_persu_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Persuasiveness Quality, for Full sample.

*No estimate mapped.*

### est_qual_prepost_bottom — In task_in, GPT-4 (pooled AI treatments) versus Assessment task (no AI baseline) on Quality, for Bottom-half skills.

*No estimate mapped.*

### est_qual_prepost_top — In task_in, GPT-4 (pooled AI treatments) versus Assessment task (no AI baseline) on Quality, for Top-half skills.

*No estimate mapped.*

### est_qual_prepost_interact — In task_in, GPT-4 (pooled AI treatments) versus Assessment task (no AI baseline) on Quality, for Bottom-half vs top-half skills.

*No estimate mapped.*

### est_qual_ind_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Quality (Individual Ideas), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_ind_t2_vs_c_t11_c1 | main | Table 11, col (1) Quality, row GPT + overview | Linear regression without controls on individual ideas |  | 4.043 |  |  |  |  | 15404 | 0.566*** | 0.566 | mean_difference |  | 0.143 |  |  | *** |  | robust | p. 16 ✓ “GPT + overview \| 0.566*** \| 0.584*** \| 0.581***” | p. 16 ✓ “In column (1) in Table 11, the GPT + overview and GPT-only treatment groups had creativity scores that were 14% and 11.7% higher than the control group, respectively” |

*Why est_qual_ind_t2_vs_c_t11_c1 is the main estimate:* Primary specification without controls, quoted in text.

### est_qual_ind_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Quality (Individual Ideas), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_ind_t1_vs_c_t11_c1 | main | Table 11, col (1) Quality, row GPT only | Linear regression without controls on individual ideas |  | 4.043 |  |  |  |  | 15404 | 0.471*** | 0.471 | mean_difference |  | 0.077 |  |  | *** |  | robust | p. 16 ✓ “GPT only \| 0.471*** \| 0.491*** \| 0.483***” |  |

*Why est_qual_ind_t1_vs_c_t11_c1 is the main estimate:* Primary specification without controls, quoted in text.

### est_qual_ind_t2_vs_t1 — In task_in, GPT + overview (Inside) versus GPT only (Inside) on Quality (Individual Ideas), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_ind_t2_vs_t1_t11_c1 | main | Table 11, col (1) Quality, row GPT  GPT + overview | F-test of equality between AI arms on individual ideas |  |  |  |  |  |  | 15404 | 0.290 |  | other |  |  |  | 0.29 | 0.290 |  | robust | p. 16 ✓ “GPT  GPT + overview \| 0.290 \| 0.302 \| 0.216” |  |

*Why est_qual_ind_t2_vs_t1_t11_c1 is the main estimate:* Only estimate reported for this estimand in the main specification.

### est_qual_des_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Quality (Design Experts), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_des_t2_vs_c_t12_c1 | main | Table 12, col (1) Quality, row GPT + overview | Linear regression without controls graded by design experts |  | 4.498 |  |  |  |  | 385 | 1.748*** | 1.748 | mean_difference |  | 0.067 |  |  | *** |  | robust | p. 16 ✓ “GPT + overview \| 1.748*** \| 1.753*** \| 1.775***” |  |

*Why est_qual_des_t2_vs_c_t12_c1 is the main estimate:* Primary specification without controls.

### est_qual_des_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Quality (Design Experts), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_des_t1_vs_c_t12_c1 | main | Table 12, col (1) Quality, row GPT only | Linear regression without controls graded by design experts |  | 4.498 |  |  |  |  | 385 | 1.613*** | 1.613 | mean_difference |  | 0.072 |  |  | *** |  | robust | p. 16 ✓ “GPT only \| 1.613*** \| 1.616*** \| 1.629***” |  |

*Why est_qual_des_t1_vs_c_t12_c1 is the main estimate:* Primary specification without controls.

### est_qual_des_t2_vs_t1 — In task_in, GPT + overview (Inside) versus GPT only (Inside) on Quality (Design Experts), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_des_t2_vs_t1_t12_c1 | main | Table 12, col (1) Quality, row GPT  GPT + overview | F-test of equality between AI arms graded by design experts |  |  |  |  |  |  | 385 | 0.070 |  | other |  |  |  | 0.07 | 0.070 |  | robust | p. 16 ✓ “GPT  GPT + overview \| 0.070 \| 0.060 \| 0.049” |  |

*Why est_qual_des_t2_vs_t1_t12_c1 is the main estimate:* Only estimate reported for this estimand in the main specification.

### est_qual_des_creat_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Creativity Quality (Design Experts), for Full sample.

*No estimate mapped.*

### est_qual_des_creat_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Creativity Quality (Design Experts), for Full sample.

*No estimate mapped.*

### est_qual_des_analyt_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Analytical Thinking Quality (Design Experts), for Full sample.

*No estimate mapped.*

### est_qual_des_analyt_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Analytical Thinking Quality (Design Experts), for Full sample.

*No estimate mapped.*

### est_qual_des_writ_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Writing Proficiency Quality (Design Experts), for Full sample.

*No estimate mapped.*

### est_qual_des_writ_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Writing Proficiency Quality (Design Experts), for Full sample.

*No estimate mapped.*

### est_qual_des_persu_t2_vs_c — In task_in, GPT + overview (Inside) versus Control (Inside) on Persuasiveness Quality (Design Experts), for Full sample.

*No estimate mapped.*

### est_qual_des_persu_t1_vs_c — In task_in, GPT only (Inside) versus Control (Inside) on Persuasiveness Quality (Design Experts), for Full sample.

*No estimate mapped.*

### est_corr_t2_vs_c — In task_out, GPT + overview (Outside) versus Control (Outside) on Correctness, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_corr_t2_vs_c_t7_c1 | main | Table 7, col (1) Correctness, row GPT + overview | Linear regression without controls |  | 0.844 |  |  |  |  | 373 | - 0.245*** | -0.245 | mean_difference |  | 0.054 |  |  | *** |  | robust | p. 12 ✓ “GPT + overview \| - 0.245*** \| - 0.245*** \| - 0.248***” | p. 12 ✓ “Both AI treatments—GPT + overview and GPT only—show a significant negative impact, with the GPT + overview group recording a more pronounced decrease (24.5% versus 13.9%).” |

*Why est_corr_t2_vs_c_t7_c1 is the main estimate:* Primary specification without controls.

### est_corr_t1_vs_c — In task_out, GPT only (Outside) versus Control (Outside) on Correctness, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_corr_t1_vs_c_t7_c1 | main | Table 7, col (1) Correctness, row GPT only | Linear regression without controls |  | 0.844 |  |  |  |  | 373 | - 0.139*** | -0.139 | mean_difference |  | 0.053 |  |  | *** |  | robust | p. 12 ✓ “GPT only \| - 0.139*** \| - 0.145*** \| - 0.145***” | p. 12 ✓ “with the GPT + overview group recording a more pronounced decrease (24.5% versus 13.9%).” |

*Why est_corr_t1_vs_c_t7_c1 is the main estimate:* Primary specification without controls.

### est_corr_t2_vs_t1 — In task_out, GPT + overview (Outside) versus GPT only (Outside) on Correctness, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_corr_t2_vs_t1_t7_c1 | main | Table 7, col (1) Correctness, row GPT  GPT + overview | F-test of equality between AI arms in the main model |  |  |  |  |  |  | 373 | 0.082 |  | other |  |  |  | 0.082 | 0.082 |  | robust | p. 12 ✓ “GPT  GPT + overview \| 0.082 \| 0.095 \| 0.088” | p. 13 ✓ “When directly comparing the two treatments, the difference in their impacts is statistically significant at the 10% level across specifications.” |

*Why est_corr_t2_vs_t1_t7_c1 is the main estimate:* Only estimate reported for this estimand in the main specification.

### est_time_out_t2_vs_c — In task_out, GPT + overview (Outside) versus Control (Outside) on Timing, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_out_t2_vs_c_t8_c1 | main | Table 8, col (1) Timing, row GPT + overview | Linear regression without controls |  | 2260 |  |  |  |  | 373 | - 689.191*** | -689.191 | mean_difference |  | 115.266 |  |  | *** |  | robust | p. 13 ✓ “GPT + overview \| - 689.191*** \| - 671.526*** \| - 677.139***” | p. 13 ✓ “The findings for both AI treatments—GPT + overview and GPT only—document a reduction in the time spent: more than 11 minutes less for GPT + overview” |

*Why est_time_out_t2_vs_c_t8_c1 is the main estimate:* Primary specification without controls.

### est_time_out_t1_vs_c — In task_out, GPT only (Outside) versus Control (Outside) on Timing, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_out_t1_vs_c_t8_c1 | main | Table 8, col (1) Timing, row GPT only | Linear regression without controls |  | 2260 |  |  |  |  | 373 | - 407.329*** | -407.329 | mean_difference |  | 121.833 |  |  | *** |  | robust | p. 13 ✓ “GPT only \| - 407.329*** \| - 279.837*** \| - 287.775***” | p. 13 ✓ “and more than 6 minutes less for GPT only (a decrease of 18% in time spent compared with the control mean).” |

*Why est_time_out_t1_vs_c_t8_c1 is the main estimate:* Primary specification without controls.

### est_time_out_t2_vs_t1 — In task_out, GPT + overview (Outside) versus GPT only (Outside) on Timing, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_out_t2_vs_t1_t8_c1 | main | Table 8, col (1) Timing, row GPT  GPT + overview | F-test of equality between AI arms in the main model |  |  |  |  |  |  | 373 | 0.022 |  | other |  |  |  | 0.022 | 0.022 |  | robust | p. 13 ✓ “GPT  GPT + overview \| 0.022 \| 0.000 \| 0.000” | p. 13 ✓ “coefficients reveals that GPT + overview recorded a more substantial—and statistically significant—decrease in time spent compared with the GPT-only group” |

*Why est_time_out_t2_vs_t1_t8_c1 is the main estimate:* Only estimate reported for this estimand in the main specification.

### est_coh_t2_vs_c — In task_out, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coh_t2_vs_c_t9_c1 | main | Table 9, col (1) Subjective Coherence Quality, row GPT + overview | Linear regression without controls |  | 5.856 |  |  |  |  | 372 | 1.475*** | 1.475 | mean_difference |  | 0.242 |  |  | *** |  | robust | p. 14 ✓ “GPT + overview \| 1.475*** \| 1.330*** \| 1.448** \| 1.493***” | p. 13 ✓ “Column (1) in Table 9 shows that the treatment GPT + overview leads to a 1.47-point-greater score (a 25.1% increase over the control mean)” |

*Why est_coh_t2_vs_c_t9_c1 is the main estimate:* Primary specification without controls.

### est_coh_t1_vs_c — In task_out, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coh_t1_vs_c_t9_c1 | main | Table 9, col (1) Subjective Coherence Quality, row GPT only | Linear regression without controls |  | 5.856 |  |  |  |  | 372 | 1.046*** | 1.046 | mean_difference |  | 0.289 |  |  | *** |  | robust | p. 14 ✓ “GPT only \| 1.046*** \| 0.926*** \| 1.777** \| 0.724**” | p. 13 ✓ “with GPT only increasing the score by 1.05 points (a 17.9% increase over the control mean).” |

*Why est_coh_t1_vs_c_t9_c1 is the main estimate:* Primary specification without controls.

### est_coh_t2_vs_t1 — In task_out, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coh_t2_vs_t1_t9_c1 | main | Table 9, col (1) Subjective Coherence Quality, row GPT  GPT + overview | F-test of equality between AI arms in the main model |  |  |  |  |  |  | 372 | 0.098 |  | other |  |  |  | 0.098 | 0.098 |  | robust | p. 14 ✓ “GPT  GPT + overview \| 0.098 \| 0.103 \| 0.531 \| 0.007” |  |

*Why est_coh_t2_vs_t1_t9_c1 is the main estimate:* Only estimate reported for this estimand in the main specification.

### est_coh_inc_t2_vs_c — In task_out, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for Incorrect response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coh_inc_t2_vs_c_t9_c3 | main | Table 9, col (3) Subjective Coherence Quality, row GPT + overview | Linear regression with full controls for incorrect subgroup |  | 5.325 |  |  |  |  | 105 | 1.448** | 1.448 | regression_coefficient |  | 0.718 |  |  | ** |  | robust | p. 14 ✓ “GPT + overview \| 1.475*** \| 1.330*** \| 1.448** \| 1.493***” | p. 13 ✓ “Column (3) in Table 9 repeats the specification in column (2) in Table 9 for the subset of participants with incorrect answers” |

*Why est_coh_inc_t2_vs_c_t9_c3 is the main estimate:* Only specification provided for this subgroup.

### est_coh_inc_t1_vs_c — In task_out, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for Incorrect response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coh_inc_t1_vs_c_t9_c3 | main | Table 9, col (3) Subjective Coherence Quality, row GPT only | Linear regression with full controls for incorrect subgroup |  | 5.325 |  |  |  |  | 105 | 1.777** | 1.777 | regression_coefficient |  | 0.805 |  |  | ** |  | robust | p. 14 ✓ “GPT only \| 1.046*** \| 0.926*** \| 1.777** \| 0.724**” |  |

*Why est_coh_inc_t1_vs_c_t9_c3 is the main estimate:* Only specification provided for this subgroup.

### est_coh_inc_t2_vs_t1 — In task_out, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for Incorrect response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coh_inc_t2_vs_t1_t9_c3 | main | Table 9, col (3) Subjective Coherence Quality, row GPT  GPT + overview | F-test of equality between AI arms for incorrect subgroup |  |  |  |  |  |  | 105 | 0.531 |  | other |  |  |  | 0.531 | 0.531 |  | robust | p. 14 ✓ “GPT  GPT + overview \| 0.098 \| 0.103 \| 0.531 \| 0.007” |  |

*Why est_coh_inc_t2_vs_t1_t9_c3 is the main estimate:* Only estimate reported for this subgroup estimand.

### est_coh_cor_t2_vs_c — In task_out, GPT + overview (Outside) versus Control (Outside) on Subjective Coherence Quality, for Correct response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coh_cor_t2_vs_c_t9_c4 | main | Table 9, col (4) Subjective Coherence Quality, row GPT + overview | Linear regression with full controls for correct subgroup |  | 5.954 |  |  |  |  | 267 | 1.493*** | 1.493 | regression_coefficient |  | 0.248 |  |  | *** |  | robust | p. 14 ✓ “GPT + overview \| 1.475*** \| 1.330*** \| 1.448** \| 1.493***” |  |

*Why est_coh_cor_t2_vs_c_t9_c4 is the main estimate:* Only specification provided for this subgroup.

### est_coh_cor_t1_vs_c — In task_out, GPT only (Outside) versus Control (Outside) on Subjective Coherence Quality, for Correct response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coh_cor_t1_vs_c_t9_c4 | main | Table 9, col (4) Subjective Coherence Quality, row GPT only | Linear regression with full controls for correct subgroup |  | 5.954 |  |  |  |  | 267 | 0.724** | 0.724 | regression_coefficient |  | 0.285 |  |  | ** |  | robust | p. 14 ✓ “GPT only \| 1.046*** \| 0.926*** \| 1.777** \| 0.724**” |  |

*Why est_coh_cor_t1_vs_c_t9_c4 is the main estimate:* Only specification provided for this subgroup.

### est_coh_cor_t2_vs_t1 — In task_out, GPT + overview (Outside) versus GPT only (Outside) on Subjective Coherence Quality, for Correct response.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_coh_cor_t2_vs_t1_t9_c4 | main | Table 9, col (4) Subjective Coherence Quality, row GPT  GPT + overview | F-test of equality between AI arms for correct subgroup |  |  |  |  |  |  | 267 | 0.007 |  | other |  |  |  | 0.007 | 0.007 |  | robust | p. 14 ✓ “GPT  GPT + overview \| 0.098 \| 0.103 \| 0.531 \| 0.007” |  |

*Why est_coh_cor_t2_vs_t1_t9_c4 is the main estimate:* Only estimate reported for this subgroup estimand.

### Estimands without a number

- est_cat_creat_t2_vs_c: The text discusses disaggregating by categories but provides no numerical estimates.
- est_cat_creat_t1_vs_c: The text discusses disaggregating by categories but provides no numerical estimates.
- est_cat_analyt_t2_vs_c: The text discusses disaggregating by categories but provides no numerical estimates.
- est_cat_analyt_t1_vs_c: The text discusses disaggregating by categories but provides no numerical estimates.
- est_cat_writ_t2_vs_c: The text discusses disaggregating by categories but provides no numerical estimates.
- est_cat_writ_t1_vs_c: The text discusses disaggregating by categories but provides no numerical estimates.
- est_cat_persu_t2_vs_c: The text discusses disaggregating by categories but provides no numerical estimates.
- est_cat_persu_t1_vs_c: The text discusses disaggregating by categories but provides no numerical estimates.
- est_qual_prepost_bottom: Figure 4 shows bar charts without printed labels for the means or effects.
- est_qual_prepost_top: Figure 4 shows bar charts without printed labels for the means or effects.
- est_qual_prepost_interact: Figure 4 shows bar charts without printed labels for the means or effects.
- est_qual_des_creat_t2_vs_c: The text mentions design expert scores disaggregated by question type remain significant but prints no numbers.
- est_qual_des_creat_t1_vs_c: The text mentions design expert scores disaggregated by question type remain significant but prints no numbers.
- est_qual_des_analyt_t2_vs_c: The text mentions design expert scores disaggregated by question type remain significant but prints no numbers.
- est_qual_des_analyt_t1_vs_c: The text mentions design expert scores disaggregated by question type remain significant but prints no numbers.
- est_qual_des_writ_t2_vs_c: The text mentions design expert scores disaggregated by question type remain significant but prints no numbers.
- est_qual_des_writ_t1_vs_c: The text mentions design expert scores disaggregated by question type remain significant but prints no numbers.
- est_qual_des_persu_t2_vs_c: The text mentions design expert scores disaggregated by question type remain significant but prints no numbers.
- est_qual_des_persu_t1_vs_c: The text mentions design expert scores disaggregated by question type remain significant but prints no numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "field_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | 2023 (p. 6 ✓) |
| period_start_month | null |
| period_end_year | 2023 (p. 6 ✓) |
| period_end_month | null |
| sample_size | 758 (p. 5 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "yes" (p. 7 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | ["inequality"] (p. 10 ✓) |
| focus_dimension | ["supply"] (p. 18 ✓) |
| study_notes | "The study was conducted with highly skilled management consultants at BCG. The intervention used a custom-built API interface accessing GPT-4." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "creative product innovation and development" |
| task_label | "ideation" (p. 7 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "This 'inside the frontier' task involved participants brainstorming and developing a footwear idea over 18 subtasks evaluated on quality." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Inside)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 130 (p. 6 ✓) |
| arm_description | "No AI support." (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT only (Inside)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 129 (p. 6 ✓) |
| arm_description | "Access to an AI tool based on GPT-4." (p. 7 ✓) |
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
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 126 (p. 6 ✓) |
| arm_description | "Access to GPT-4 plus a supplementary prompt engineering overview including instructional videos and documents." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Assessment task (no AI baseline)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✗) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 6 ✗) |
| arm_description | "Assessment task completed without AI assistance." (p. 6 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "GPT-4 (pooled AI treatments)" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "Access to GPT-4 (combining GPT only and GPT + overview arms)." (p. 10 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "business problem-solving" |
| task_label | "problem_solving_reasoning" (p. 12 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "This 'outside the frontier' task involved participants uncovering a hidden truth from a business case dataset to make a correct recommendation." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control (Outside)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 129 (p. 6 ✓) |
| arm_description | "No AI support." (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "GPT only (Outside)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 119 (p. 6 ✓) |
| arm_description | "Access to an AI tool based on GPT-4." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "GPT + overview (Outside)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "BCG consultants" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 125 (p. 6 ✓) |
| arm_description | "Access to GPT-4 plus a supplementary prompt engineering overview." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

2 task(s), 8 arm(s), 63 result row(s) (22 reference-arm rows, 55 marked main). Quotes found: 218/221.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Quality | Full sample |  | reference | ✓ |  | 4.375 |  |  |  |  | Table 4, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Quality | Full sample |  | main | ✓ |  |  |  | 1.482*** | 0.061 | *** | Table 4, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Quality | Full sample |  | supporting |  |  |  |  | 1.490*** | 0.057 | *** | Table 4, col (2) Quality, row GPT + overview |
| T1 | T2 | C | Quality | Full sample |  | supporting |  |  |  |  | 1.506*** | 0.061 | *** | Table 4, col (3) Quality, row GPT + overview |
| T1 | T2 | C | Quality | Full sample |  | supporting |  |  |  |  | 1.483 |  | <0.000 | Table 10, panel Panel B: GPT + overview vs. control group, col Treatment effect, row Quality |
| T1 | T2 | C | Quality | Full sample |  | supporting |  | 126 | 5.86 | 0.52 |  |  |  | Table 2, panel Inside the frontier: Performance, col GPT + overview, Control, row Quality |
| T1 | T1 | C | Quality | Full sample |  | main | ✓ |  |  |  | 1.307*** | 0.067 | *** | Table 4, col (1) Quality, row GPT only |
| T1 | T1 | C | Quality | Full sample |  | supporting |  |  |  |  | 1.307 |  | <0.000 | Table 10, panel Panel A: GPT only vs. control group, col Treatment effect, row Quality |
| T1 | T1 | C | Quality | Full sample |  | supporting |  | 129 | 5.68 | 0.61 |  |  |  | Table 2, panel Inside the frontier: Performance, col GPT only, Control, row Quality |
| T1 | T1 |  | Quality | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality | Full sample |  | main | ✓ |  |  |  | 0.014 |  | 0.014 | Table 4, col (1) Quality, row GPT  GPT + overview |
| T1 | C |  | Quality (GPT) | Full sample |  | reference | ✓ |  | 7.098 |  |  |  |  | Table 4, col (4) Quality (GPT), row GPT + overview |
| T1 | T2 | C | Quality (GPT) | Full sample |  | main | ✓ |  |  |  | 1.349*** | 0.058 | *** | Table 4, col (4) Quality (GPT), row GPT + overview |
| T1 | T1 | C | Quality (GPT) | Full sample |  | main | ✓ |  |  |  | 1.216*** | 0.059 | *** | Table 4, col (4) Quality (GPT), row GPT only |
| T1 | T1 |  | Quality (GPT) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (4) Quality (GPT), row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (GPT) | Full sample |  | main | ✓ |  |  |  | 0.049 |  | 0.049 | Table 4, col (4) Quality (GPT), row GPT  GPT + overview |
| T1 | C |  | Percentage Completion | Full sample |  | reference | ✓ |  | 0.824 |  |  |  |  | Table 5, col (1) Percentage Completion, row GPT + overview |
| T1 | T2 | C | Percentage Completion | Full sample |  | main | ✓ |  |  |  | 0.111*** | 0.02 | *** | Table 5, col (1) Percentage Completion, row GPT + overview |
| T1 | T2 | C | Percentage Completion | Full sample |  | supporting |  | 126 | 0.93 | 0.15 |  |  |  | Table 2, panel Inside the frontier: Performance, col GPT + overview, Control, row Completion |
| T1 | T1 | C | Percentage Completion | Full sample |  | main | ✓ |  |  |  | 0.090*** | 0.021 | *** | Table 5, col (1) Percentage Completion, row GPT only |
| T1 | T1 | C | Percentage Completion | Full sample |  | supporting |  | 129 | 0.91 | 0.16 |  |  |  | Table 2, panel Inside the frontier: Performance, col GPT only, Control, row Completion |
| T1 | T1 |  | Percentage Completion | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Percentage Completion, row GPT  GPT + overview |
| T1 | T2 | T1 | Percentage Completion | Full sample |  | main | ✓ |  |  |  | 0.282 |  | 0.282 | Table 5, col (1) Percentage Completion, row GPT  GPT + overview |
| T1 | C |  | Timing | Full sample |  | reference | ✓ |  | 5023 |  |  |  |  | Table 6, col (1) Timing, row GPT + overview |
| T1 | T2 | C | Timing | Full sample |  | main | ✓ |  |  |  | - 1,129.143*** | 135.181 | *** | Table 6, col (1) Timing, row GPT + overview |
| T1 | T1 | C | Timing | Full sample |  | main | ✓ |  |  |  | - 1,388.415*** | 150.204 | *** | Table 6, col (1) Timing, row GPT only |
| T1 | T1 |  | Timing | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) Timing, row GPT  GPT + overview |
| T1 | T2 | T1 | Timing | Full sample |  | main | ✓ |  |  |  | 0.137 |  | 0.137 | Table 6, col (1) Timing, row GPT  GPT + overview |
| T1 | C |  | Quality (Individual Ideas) | Full sample |  | reference | ✓ |  | 4.043 |  |  |  |  | Table 11, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Quality (Individual Ideas) | Full sample |  | main | ✓ |  |  |  | 0.566*** | 0.143 | *** | Table 11, col (1) Quality, row GPT + overview |
| T1 | T1 | C | Quality (Individual Ideas) | Full sample |  | main | ✓ |  |  |  | 0.471*** | 0.077 | *** | Table 11, col (1) Quality, row GPT only |
| T1 | T1 |  | Quality (Individual Ideas) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (Individual Ideas) | Full sample |  | main | ✓ |  |  |  | 0.290 |  | 0.29 | Table 11, col (1) Quality, row GPT  GPT + overview |
| T1 | C |  | Quality (Design Experts) | Full sample |  | reference | ✓ |  | 4.498 |  |  |  |  | Table 12, col (1) Quality, row GPT + overview |
| T1 | T2 | C | Quality (Design Experts) | Full sample |  | main | ✓ |  |  |  | 1.748*** | 0.067 | *** | Table 12, col (1) Quality, row GPT + overview |
| T1 | T1 | C | Quality (Design Experts) | Full sample |  | main | ✓ |  |  |  | 1.613*** | 0.072 | *** | Table 12, col (1) Quality, row GPT only |
| T1 | T1 |  | Quality (Design Experts) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (1) Quality, row GPT  GPT + overview |
| T1 | T2 | T1 | Quality (Design Experts) | Full sample |  | main | ✓ |  |  |  | 0.070 |  | 0.07 | Table 12, col (1) Quality, row GPT  GPT + overview |
| T2 | C2 |  | Correctness | Full sample |  | reference | ✓ |  | 0.844 |  |  |  |  | Table 7, col (1) Correctness, row GPT + overview |
| T2 | T4 | C2 | Correctness | Full sample |  | main | ✓ |  |  |  | - 0.245*** | 0.054 | *** | Table 7, col (1) Correctness, row GPT + overview |
| T2 | T3 | C2 | Correctness | Full sample |  | main | ✓ |  |  |  | - 0.139*** | 0.053 | *** | Table 7, col (1) Correctness, row GPT only |
| T2 | T3 |  | Correctness | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Correctness, row GPT  GPT + overview |
| T2 | T4 | T3 | Correctness | Full sample |  | main | ✓ |  |  |  | 0.082 |  | 0.082 | Table 7, col (1) Correctness, row GPT  GPT + overview |
| T2 | C2 |  | Timing | Full sample |  | reference | ✓ |  | 2260 |  |  |  |  | Table 8, col (1) Timing, row GPT + overview |
| T2 | T4 | C2 | Timing | Full sample |  | main | ✓ |  |  |  | - 689.191*** | 115.266 | *** | Table 8, col (1) Timing, row GPT + overview |
| T2 | T3 | C2 | Timing | Full sample |  | main | ✓ |  |  |  | - 407.329*** | 121.833 | *** | Table 8, col (1) Timing, row GPT only |
| T2 | T3 |  | Timing | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1) Timing, row GPT  GPT + overview |
| T2 | T4 | T3 | Timing | Full sample |  | main | ✓ |  |  |  | 0.022 |  | 0.022 | Table 8, col (1) Timing, row GPT  GPT + overview |
| T2 | C2 |  | Subjective Coherence Quality | Full sample |  | reference | ✓ |  | 5.856 |  |  |  |  | Table 9, col (1) Subjective Coherence Quality, row GPT + overview |
| T2 | T4 | C2 | Subjective Coherence Quality | Full sample |  | main | ✓ |  |  |  | 1.475*** | 0.242 | *** | Table 9, col (1) Subjective Coherence Quality, row GPT + overview |
| T2 | T3 | C2 | Subjective Coherence Quality | Full sample |  | main | ✓ |  |  |  | 1.046*** | 0.289 | *** | Table 9, col (1) Subjective Coherence Quality, row GPT only |
| T2 | T3 |  | Subjective Coherence Quality | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (1) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T4 | T3 | Subjective Coherence Quality | Full sample |  | main | ✓ |  |  |  | 0.098 |  | 0.098 | Table 9, col (1) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | C2 |  | Subjective Coherence Quality | Incorrect response |  | reference | ✓ |  | 5.325 |  |  |  |  | Table 9, col (3) Subjective Coherence Quality, row GPT + overview |
| T2 | T4 | C2 | Subjective Coherence Quality | Incorrect response |  | main | ✓ |  |  |  | 1.448** | 0.718 | ** | Table 9, col (3) Subjective Coherence Quality, row GPT + overview |
| T2 | T3 | C2 | Subjective Coherence Quality | Incorrect response |  | main | ✓ |  |  |  | 1.777** | 0.805 | ** | Table 9, col (3) Subjective Coherence Quality, row GPT only |
| T2 | T3 |  | Subjective Coherence Quality | Incorrect response |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (3) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T4 | T3 | Subjective Coherence Quality | Incorrect response |  | main | ✓ |  |  |  | 0.531 |  | 0.531 | Table 9, col (3) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | C2 |  | Subjective Coherence Quality | Correct response |  | reference | ✓ |  | 5.954 |  |  |  |  | Table 9, col (4) Subjective Coherence Quality, row GPT + overview |
| T2 | T4 | C2 | Subjective Coherence Quality | Correct response |  | main | ✓ |  |  |  | 1.493*** | 0.248 | *** | Table 9, col (4) Subjective Coherence Quality, row GPT + overview |
| T2 | T3 | C2 | Subjective Coherence Quality | Correct response |  | main | ✓ |  |  |  | 0.724** | 0.285 | ** | Table 9, col (4) Subjective Coherence Quality, row GPT only |
| T2 | T3 |  | Subjective Coherence Quality | Correct response |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (4) Subjective Coherence Quality, row GPT  GPT + overview |
| T2 | T4 | T3 | Subjective Coherence Quality | Correct response |  | main | ✓ |  |  |  | 0.007 |  | 0.007 | Table 9, col (4) Subjective Coherence Quality, row GPT  GPT + overview |

### Checks: 14 failing, 233 warnings

- **fail** `tasks[0].arms[3].control_type` quote_not_found: quote not found in the PDF text (p. 6): "Initially, participants undertook a task without the aid of AI, establishing a baseline for performance"
- **fail** `tasks[0].arms[3].n_arm` quote_not_found: quote not found in the PDF text (p. 6): "Initially, participants undertook a task without the aid of AI, establishing a baseline for performance"
- **fail** `tasks[0].arms[3].arm_description` quote_not_found: quote not found in the PDF text (p. 6): "Initially, participants undertook a task without the aid of AI, establishing a baseline for performance"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 4.375 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 7.098 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 0.824 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 5023 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 4.043 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 4.498 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.844 does not appear in its quote
- **fail** `tasks[1].results[5].stats:mean` number_not_in_quote: mean = 2260 does not appear in its quote
- **fail** `tasks[1].results[10].stats:mean` number_not_in_quote: mean = 5.856 does not appear in its quote
- **fail** `tasks[1].results[15].stats:mean` number_not_in_quote: mean = 5.325 does not appear in its quote
- **fail** `tasks[1].results[20].stats:mean` number_not_in_quote: mean = 5.954 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.061 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.057 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.061 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 256 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.067 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` n_not_in_quote: n_obs = 259 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.059 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 256 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` n_not_in_quote: n_obs = 259 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 135.181 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 150.204 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.143 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.077 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 15404 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.067 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.072 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 385 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 0.053 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:se` number_on_page_not_in_quote: se = 115.266 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 121.833 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 373 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 372 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:se` number_on_page_not_in_quote: se = 0.242 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 372 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:se` number_on_page_not_in_quote: se = 0.289 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 372 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 105 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:se` number_on_page_not_in_quote: se = 0.718 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 105 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:se` number_on_page_not_in_quote: se = 0.805 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 105 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 267 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:se` number_on_page_not_in_quote: se = 0.248 is on the cited page but not in the quote
- …
