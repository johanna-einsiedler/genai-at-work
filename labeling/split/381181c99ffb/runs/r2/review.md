# Split extraction, a trial — AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice (381181c99ffb)

Four passes run 2026-11-04 01:12 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 54,628 input and 30,535 output tokens, about $0.48. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Draft client email | Draft an email for a client explaining legal precedents in plain language. | Law students from the University of Minnesota and the University of Michigan | p. 7 ✓ “Task One: Draft an email for a client (60-min time limit).” |
| T2 | Draft legal memo | Draft a legal memo for a partner involving a complex contract-interpretation issue. | Law students from the University of Minnesota and the University of Michigan | p. 7 ✓ “Task Two: Draft a legal memo for a partner (240-min time limit).” |
| T3 | Analysis of complaint | Analyze a complaint and draft a written analysis evaluating elements of the claim. | Law students from the University of Minnesota and the University of Michigan | p. 7 ✓ “Task Three: Analyze a complaint and draft a written analysis (120-min time limit).” |
| T4 | Draft NDA | Draft a nondisclosure agreement (NDA) for a client by adapting a template document. | Law students from the University of Minnesota and the University of Michigan | p. 7 ✓ “Task Four: Draft a nondisclosure agreement (NDA) for a client (180-min time limit).” |
| T5 | Draft motion to consolidate | Draft a motion to consolidate presenting an argument meeting a court's formal requirements. | Law students from the University of Minnesota and the University of Michigan | p. 7 ✓ “Task Five: Draft a motion to consolidate (150-min time limit).” |
| T6 | Draft persuasive letter | Draft a persuasive letter addressing the enforceability of a covenant not to compete. | Law students from the University of Minnesota and the University of Michigan | p. 7 ✓ “Task Six: Draft a persuasive letter addressing the enforceability of a covenant not to compete (150-min time limit).” |
| T7 | Pooled legal tasks | Pooled analysis across all six assigned legal tasks. | Law students from the University of Minnesota and the University of Michigan | p. 8 ✓ “By pooling the data, however, we can also estimate treatment effects for AI access overall (across tasks and outcomes)” |
| T8 | Post-experiment survey | Post-experiment survey about experiences completing the tasks and using the AI tools. | Law students from the University of Minnesota and the University of Michigan | p. 9 ✓ “At the conclusion of the experiment, we also invited all participants to complete a post-experiment survey about their experiences” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6, T7 | yes | no_ai_concurrent | No AI | No AI assistance. | Law students from the University of Minnesota and the University of Michigan | 137 | p. 7 ✓ “Of these students, 153 formally enrolled in the study, 125 students completed all tasks, and 137 completed at least one task.” | p. 4 ✓ “For two tasks, participants received no AI assistance” |
| T1 | T1, T2, T3, T4, T5, T6, T7, T8 |  |  | Vincent AI | Access to the mid-2024 version of Vincent AI. | Law students from the University of Minnesota and the University of Michigan | 137 | p. 7 ✓ “Of these students, 153 formally enrolled in the study, 125 students completed all tasks, and 137 completed at least one task.” | p. 4 ✓ “for two, they had access to the mid-2024 version of Vincent AI, a leading tool that integrates RAG and automated prompting assistance” |
| T2 | T1, T2, T3, T4, T5, T6, T7, T8 |  |  | o1-preview | Access to an early AI reasoning model (o1-preview). | Law students from the University of Minnesota and the University of Michigan | 137 | p. 7 ✓ “Of these students, 153 formally enrolled in the study, 125 students completed all tasks, and 137 completed at least one task.” | p. 4 ✓ “for the remaining two, they worked with an early AI reasoning model (o1-preview).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_mean_score | Mean quality score | 1-7 scale | up | performance | rating | productivity_quality | output | Sum of all five quality attributes graded by three blind co-authors, or average of attributes. | p. 11 ✓ “Effects are shown as absolute changes in the mean quality score (on the 1–7 scale)” |
| out_accuracy | Accuracy | 1-7 scale | up | performance | rating | productivity_quality | output | Graded by three blind co-authors using a standardized rubric. | p. 7 ✓ “Accuracy (the precision and usefulness of the research)” |
| out_analysis | Analysis | 1-7 scale | up | performance | rating | productivity_quality | output | Graded by three blind co-authors using a standardized rubric. | p. 7 ✓ “Analysis (the depth and insightfulness of the reasoning)” |
| out_organization | Organization | 1-7 scale | up | performance | rating | productivity_quality | output | Graded by three blind co-authors using a standardized rubric. | p. 7 ✓ “Organization (the structure of the work product)” |
| out_clarity | Clarity | 1-7 scale | up | performance | rating | productivity_quality | output | Graded by three blind co-authors using a standardized rubric. | p. 7 ✓ “Clarity (the quality and persuasiveness of the writing)” |
| out_professionalism | Professionalism | 1-7 scale | up | performance | rating | productivity_quality | output | Graded by three blind co-authors using a standardized rubric. | p. 7 ✓ “Professionalism (the extent to which directions were followed)” |
| out_time_spent | Time spent | Share of allotted time | down | performance | duration | productivity_time | worker | Participants' self-reported time spent on each assigned task, divided by the task's time limit. | p. 8 ✓ “We define efficiency as the fraction of the task’s allotted time spent completing the task” |
| out_productivity | Productivity | Quality points per share of time | up | performance | throughput | productivity_time | worker | The sum of the five quality attribute scores divided by the fraction of allotted time spent. | p. 8 ✓ “we define task-level productivity as the sum of the five quality attribute scores divided by the fraction of allotted time spent.” |
| out_hallucinations | Hallucinations | Submissions | down | performance | error_count | productivity_quality | output | Number of submissions in which at least one hallucination was identified. | p. 17 ✓ “hallucinations, which we define as citations to entirely fabricated sources or to real sources cited based on a fundamentally inaccurate understanding of their content.” |
| out_perceived_quality | Perceived quality impact | 1-5 scale | up | subjective |  | secondary_outcome | worker | Post-experiment survey responses. | p. 29 ✓ “mean participant ratings on post-experiment survey questions assessing perceived quality impact” |
| out_perceived_speed | Perceived speed impact | 1-5 scale | up | subjective |  | secondary_outcome | worker | Post-experiment survey responses. | p. 29 ✓ “mean participant ratings on post-experiment survey questions assessing... perceived speed impact” |
| out_satisfaction | Self-reported satisfaction | 1-5 scale | up | subjective |  | secondary_outcome | worker | Post-experiment survey responses. | p. 29 ✓ “mean participant ratings on post-experiment survey questions assessing... self-reported satisfaction” |
| out_self_improvement | Self-assessed improvement | 1-5 scale | up | subjective |  | secondary_outcome | worker | Post-experiment survey responses. | p. 29 ✓ “mean participant ratings on post-experiment survey questions assessing... self-assessed improvement” |
| out_future_use | Intended future use | 1-5 scale | up | subjective |  | adoption_usage | worker | Post-experiment survey responses. | p. 29 ✓ “mean participant ratings on post-experiment survey questions assessing... intended future use” |
| out_helpfulness | Perceived helpfulness | 1-5 scale | up | subjective |  | secondary_outcome | worker | Post-experiment survey responses. | p. 29 ✓ “mean participant ratings on post-experiment survey questions assessing... perceived helpfulness of the two AI tools.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_1 | T7 | T1 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 2 | In Pooled legal tasks, Vincent AI versus No AI on Mean quality score. | p. 9 ✓ “Weighting all tasks and attributes equally, we find that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” |
| est_pool_2 | T7 | T2 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 2 | In Pooled legal tasks, o1-preview versus No AI on Mean quality score. | p. 9 ✓ “Weighting all tasks and attributes equally, we find that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” |
| est_pool_3 | T7 | T1 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 3 | In Pooled legal tasks, Vincent AI versus No AI on Accuracy. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| est_pool_4 | T7 | T2 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 3 | In Pooled legal tasks, o1-preview versus No AI on Accuracy. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| est_pool_5 | T7 | T1 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 3 | In Pooled legal tasks, Vincent AI versus No AI on Analysis. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| est_pool_6 | T7 | T2 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 3 | In Pooled legal tasks, o1-preview versus No AI on Analysis. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| est_pool_7 | T7 | T1 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 3 | In Pooled legal tasks, Vincent AI versus No AI on Organization. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| est_pool_8 | T7 | T2 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 3 | In Pooled legal tasks, o1-preview versus No AI on Organization. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| est_pool_9 | T7 | T1 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 3 | In Pooled legal tasks, Vincent AI versus No AI on Clarity. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| est_pool_10 | T7 | T2 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 3 | In Pooled legal tasks, o1-preview versus No AI on Clarity. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| est_pool_11 | T7 | T1 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 3 | In Pooled legal tasks, Vincent AI versus No AI on Professionalism. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| est_pool_12 | T7 | T2 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 3 | In Pooled legal tasks, o1-preview versus No AI on Professionalism. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| est_t1_1 | T1 | T1 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 1 | In Draft client email, Vincent AI versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t1_2 | T1 | T2 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 1 | In Draft client email, o1-preview versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t1_3 | T1 | T1 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft client email, Vincent AI versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t1_4 | T1 | T2 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft client email, o1-preview versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t1_5 | T1 | T1 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft client email, Vincent AI versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t1_6 | T1 | T2 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft client email, o1-preview versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t1_7 | T1 | T1 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft client email, Vincent AI versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t1_8 | T1 | T2 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft client email, o1-preview versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t1_9 | T1 | T1 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft client email, Vincent AI versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t1_10 | T1 | T2 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft client email, o1-preview versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t1_11 | T1 | T1 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft client email, Vincent AI versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t1_12 | T1 | T2 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft client email, o1-preview versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t1_13 | T1 | T1 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 8 | In Draft client email, Vincent AI versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t1_14 | T1 | T2 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 8 | In Draft client email, o1-preview versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t1_15 | T1 | T1 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft client email, Vincent AI versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t1_16 | T1 | T2 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft client email, o1-preview versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t1_17 | T1 | T1 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft client email, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t1_18 | T1 | T2 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft client email, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t1_19 | T1 | T2 vs T1 | out_helpfulness | Full sample |  | ai_vs_ai | itt | Figure 21 | In Draft client email, o1-preview versus Vincent AI on Perceived helpfulness. | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| est_t2_1 | T2 | T1 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 2 | In Draft legal memo, Vincent AI versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t2_2 | T2 | T2 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 2 | In Draft legal memo, o1-preview versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t2_3 | T2 | T1 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft legal memo, Vincent AI versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t2_4 | T2 | T2 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft legal memo, o1-preview versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t2_5 | T2 | T1 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft legal memo, Vincent AI versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t2_6 | T2 | T2 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft legal memo, o1-preview versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t2_7 | T2 | T1 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft legal memo, Vincent AI versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t2_8 | T2 | T2 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft legal memo, o1-preview versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t2_9 | T2 | T1 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft legal memo, Vincent AI versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t2_10 | T2 | T2 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft legal memo, o1-preview versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t2_11 | T2 | T1 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft legal memo, Vincent AI versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t2_12 | T2 | T2 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft legal memo, o1-preview versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t2_13 | T2 | T1 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 9 | In Draft legal memo, Vincent AI versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t2_14 | T2 | T2 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 9 | In Draft legal memo, o1-preview versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t2_15 | T2 | T1 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft legal memo, Vincent AI versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t2_16 | T2 | T2 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft legal memo, o1-preview versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t2_17 | T2 | T1 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft legal memo, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t2_18 | T2 | T2 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft legal memo, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t2_19 | T2 | T2 vs T1 | out_helpfulness | Full sample |  | ai_vs_ai | itt | Figure 21 | In Draft legal memo, o1-preview versus Vincent AI on Perceived helpfulness. | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| est_t3_1 | T3 | T1 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 3 | In Analysis of complaint, Vincent AI versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t3_2 | T3 | T2 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 3 | In Analysis of complaint, o1-preview versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t3_3 | T3 | T1 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Analysis of complaint, Vincent AI versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t3_4 | T3 | T2 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Analysis of complaint, o1-preview versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t3_5 | T3 | T1 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Analysis of complaint, Vincent AI versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t3_6 | T3 | T2 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Analysis of complaint, o1-preview versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t3_7 | T3 | T1 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Analysis of complaint, Vincent AI versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t3_8 | T3 | T2 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Analysis of complaint, o1-preview versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t3_9 | T3 | T1 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Analysis of complaint, Vincent AI versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t3_10 | T3 | T2 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Analysis of complaint, o1-preview versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t3_11 | T3 | T1 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Analysis of complaint, Vincent AI versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t3_12 | T3 | T2 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Analysis of complaint, o1-preview versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t3_13 | T3 | T1 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 10 | In Analysis of complaint, Vincent AI versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t3_14 | T3 | T2 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 10 | In Analysis of complaint, o1-preview versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t3_15 | T3 | T1 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Analysis of complaint, Vincent AI versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t3_16 | T3 | T2 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Analysis of complaint, o1-preview versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t3_17 | T3 | T1 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Analysis of complaint, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t3_18 | T3 | T2 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Analysis of complaint, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t3_19 | T3 | T2 vs T1 | out_helpfulness | Full sample |  | ai_vs_ai | itt | Figure 21 | In Analysis of complaint, o1-preview versus Vincent AI on Perceived helpfulness. | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| est_t4_1 | T4 | T1 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 4 | In Draft NDA, Vincent AI versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t4_2 | T4 | T2 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 4 | In Draft NDA, o1-preview versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t4_3 | T4 | T1 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft NDA, Vincent AI versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t4_4 | T4 | T2 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft NDA, o1-preview versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t4_5 | T4 | T1 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft NDA, Vincent AI versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t4_6 | T4 | T2 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft NDA, o1-preview versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t4_7 | T4 | T1 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft NDA, Vincent AI versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t4_8 | T4 | T2 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft NDA, o1-preview versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t4_9 | T4 | T1 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft NDA, Vincent AI versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t4_10 | T4 | T2 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft NDA, o1-preview versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t4_11 | T4 | T1 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft NDA, Vincent AI versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t4_12 | T4 | T2 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft NDA, o1-preview versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t4_13 | T4 | T1 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 11 | In Draft NDA, Vincent AI versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t4_14 | T4 | T2 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 11 | In Draft NDA, o1-preview versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t4_15 | T4 | T1 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft NDA, Vincent AI versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t4_16 | T4 | T2 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft NDA, o1-preview versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t4_17 | T4 | T1 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft NDA, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t4_18 | T4 | T2 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft NDA, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t4_19 | T4 | T2 vs T1 | out_helpfulness | Full sample |  | ai_vs_ai | itt | Figure 21 | In Draft NDA, o1-preview versus Vincent AI on Perceived helpfulness. | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| est_t5_1 | T5 | T1 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 5 | In Draft motion to consolidate, Vincent AI versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t5_2 | T5 | T2 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 5 | In Draft motion to consolidate, o1-preview versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t5_3 | T5 | T1 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft motion to consolidate, Vincent AI versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t5_4 | T5 | T2 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft motion to consolidate, o1-preview versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t5_5 | T5 | T1 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft motion to consolidate, Vincent AI versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t5_6 | T5 | T2 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft motion to consolidate, o1-preview versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t5_7 | T5 | T1 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft motion to consolidate, Vincent AI versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t5_8 | T5 | T2 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft motion to consolidate, o1-preview versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t5_9 | T5 | T1 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft motion to consolidate, Vincent AI versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t5_10 | T5 | T2 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft motion to consolidate, o1-preview versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t5_11 | T5 | T1 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft motion to consolidate, Vincent AI versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t5_12 | T5 | T2 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft motion to consolidate, o1-preview versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t5_13 | T5 | T1 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 12 | In Draft motion to consolidate, Vincent AI versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t5_14 | T5 | T2 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 12 | In Draft motion to consolidate, o1-preview versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t5_15 | T5 | T1 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft motion to consolidate, Vincent AI versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t5_16 | T5 | T2 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft motion to consolidate, o1-preview versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t5_17 | T5 | T1 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft motion to consolidate, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t5_18 | T5 | T2 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft motion to consolidate, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t5_19 | T5 | T2 vs T1 | out_helpfulness | Full sample |  | ai_vs_ai | itt | Figure 21 | In Draft motion to consolidate, o1-preview versus Vincent AI on Perceived helpfulness. | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| est_t6_1 | T6 | T1 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 6 | In Draft persuasive letter, Vincent AI versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t6_2 | T6 | T2 vs C | out_mean_score | Full sample |  | ai_vs_no_ai | itt | Table 4, Figure 6 | In Draft persuasive letter, o1-preview versus No AI on Mean quality score. | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| est_t6_3 | T6 | T1 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft persuasive letter, Vincent AI versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t6_4 | T6 | T2 vs C | out_accuracy | Full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft persuasive letter, o1-preview versus No AI on Accuracy. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t6_5 | T6 | T1 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft persuasive letter, Vincent AI versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t6_6 | T6 | T2 vs C | out_analysis | Full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft persuasive letter, o1-preview versus No AI on Analysis. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t6_7 | T6 | T1 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft persuasive letter, Vincent AI versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t6_8 | T6 | T2 vs C | out_organization | Full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft persuasive letter, o1-preview versus No AI on Organization. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t6_9 | T6 | T1 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft persuasive letter, Vincent AI versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t6_10 | T6 | T2 vs C | out_clarity | Full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft persuasive letter, o1-preview versus No AI on Clarity. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t6_11 | T6 | T1 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft persuasive letter, Vincent AI versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t6_12 | T6 | T2 vs C | out_professionalism | Full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft persuasive letter, o1-preview versus No AI on Professionalism. | p. 13 ✓ “Across the task–attribute results, a consistent pattern emerges: AI assistance improves several dimensions of legal work quality” |
| est_t6_13 | T6 | T1 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 13 | In Draft persuasive letter, Vincent AI versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t6_14 | T6 | T2 vs C | out_time_spent | Full sample |  | ai_vs_no_ai | itt | Table 10, Figure 13 | In Draft persuasive letter, o1-preview versus No AI on Time spent. | p. 17 ✓ “Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| est_t6_15 | T6 | T1 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft persuasive letter, Vincent AI versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t6_16 | T6 | T2 vs C | out_productivity | Full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft persuasive letter, o1-preview versus No AI on Productivity. | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| est_t6_17 | T6 | T1 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft persuasive letter, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t6_18 | T6 | T2 vs C | out_hallucinations | Full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft persuasive letter, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| est_t6_19 | T6 | T2 vs T1 | out_helpfulness | Full sample |  | ai_vs_ai | itt | Figure 21 | In Draft persuasive letter, o1-preview versus Vincent AI on Perceived helpfulness. | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| est_surv_1 | T8 | T2 vs T1 | out_perceived_quality | Full sample |  | ai_vs_ai | itt | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI on Perceived quality impact. | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants' experiences” |
| est_surv_2 | T8 | T2 vs T1 | out_perceived_speed | Full sample |  | ai_vs_ai | itt | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI on Perceived speed impact. | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants' experiences” |
| est_surv_3 | T8 | T2 vs T1 | out_satisfaction | Full sample |  | ai_vs_ai | itt | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI on Self-reported satisfaction. | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants' experiences” |
| est_surv_4 | T8 | T2 vs T1 | out_self_improvement | Full sample |  | ai_vs_ai | itt | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI on Self-assessed improvement. | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants' experiences” |
| est_surv_5 | T8 | T2 vs T1 | out_future_use | Full sample |  | ai_vs_ai | itt | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI on Intended future use. | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants' experiences” |
| est_surv_6 | T8 | T2 vs T1 | out_helpfulness | Full sample |  | ai_vs_ai | itt | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI on Perceived helpfulness. | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants' experiences” |

## b. The exhibits as printed

### Table 1 (p. 6) — Table 1. Baseline Balance Across Task –AI Assignment Groups

Cells found on the page: 60/60 (table_cells).

|  | Group A | Group B | Group C | Participants (N) |
|---|---|---|---|---|
| Group size | 47 | 45 | 45 | 137 |
| GPA (Mean) | 3.275 | 3.330 | 3.323 | 120 |
| Missing (%) | 12.8% | 11.1% | 13.3% |  |
| F-test p-value for GPA: 0.731 |  |  |  |  |
| Student type (Proportions) |  |  |  |  |
| 2L student | 46.8% | 37.8% | 46.7% | 60 |
| 3L student | 40.4% | 51.1% | 40.0% | 60 |
| LL.M. Student | 12.8% | 11.1% | 13.3% | 17 |
| Missing (%) | 0.0% | 0.0% | 0.0% |  |
| Chi-sq p-value for student type: 0.832 |  |  |  |  |
| Prior AI use (Proportions) |  |  |  |  |
| 0 times | 19.1% | 13.3% | 17.8% | 23 |
| 1–5 times | 38.3% | 33.3% | 33.3% | 48 |
| 6–10 times | 19.1% | 26.7% | 15.6% | 28 |
| 11–20 times | 6.4% | 4.4% | 8.9% | 9 |
| More than 20 times | 17.0% | 22.2% | 24.4% | 29 |
| Missing (%) | 0.0% | 0.0% | 0.0% |  |
| Chi-sq p-value for AI use: 0.903 |  |  |  |  |
| School (Proportions) |  |  |  |  |
| University of Michigan | 38.3% | 40.0% | 33.3% | 51 |
| University of Minnesota | 61.7% | 60.0% | 66.7% | 86 |
| Missing (%) | 0.0% | 0.0% | 0.0% |  |
| Chi-sq p-value for school: 0.793 |  |  |  |  |

*Notes:* This table reports baseline participant characteristics for Groups A, B, and C. Groups differ only in how the six legal tasks are paired with AI conditions; all participants complete tasks under all three conditions (No AI, o1-preview, and Vincent AI). Reported means and proportions therefore re ﬂect participant-level characteristics rather than differential exposure to AI conditions. Standard deviations are shown in parentheses for continuous variables. “Missing (%)” reports the share of participants within each group with missing data for the corresponding variable; ﬁrst-year GPA is unavailable for LL.M. students, so missing GPA values reﬂect program enrollment rather than attrition or nonresponse. P-values are from F-tests of equality of means for continuous variables and chi-square tests of independence for categorical variables. N denotes the number of participants in each group.

### Table 2 (p. 9) — Table 2. Treatment Effects on Overall Performance Pooled Across Tasks and Attributes

Cells found on the page: 12/12 (table_cells).

|  | No AI Mean (SD) | N | AI tool | W/o participant FEs Effect | W/o participant FEs SE | With participant FEs Effect | With participant FEs SE |
|---|---|---|---|---|---|---|---|
|  | 4.14 | 3,834 | Vincent AI | 0.26*** | (0.10) | 0.27*** | (0.10) |
|  | (1.60) |  | o1-preview | 0.52*** | (0.09) | 0.53*** | (0.09) |

*Notes:* Effects are shown as absolute changes in the mean quality score (on the 1–7 scale) relative to the No AI condition. Outcomes are pooled across all six tasks and all ﬁve quality attributes, weighting each task –attribute observation equally. Standard errors are clustered at the participant level. N denotes the number of participant –task–attribute observations contributing to the fully pooled regression. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 3 (p. 10) — Table 3. Treatment Effects on Quality Attribute Performance Pooled Across Tasks

Cells found on the page: 60/60 (table_cells).

| Attribute | No AI Mean (SD) | N | AI tool | W/o participant FEs Effect | W/o participant FEs SE | With participant FEs Effect | With participant FEs SE |
|---|---|---|---|---|---|---|---|
| Accuracy | 4.03 | 767 | Vincent AI | 0.01 | (0.10) | 0.03 | (0.11) |
|  | (1.71) |  | o1-preview | 0.09 | (0.12) | 0.10 | (0.12) |
| Analysis | 3.87 | 767 | Vincent AI | 0.16 | (0.12) | 0.17 | (0.11) |
|  | (1.53) |  | o1-preview | 0.35 ∗∗∗ | (0.11) | 0.36 ∗∗∗ | (0.11) |
| Organization | 4.25 | 767 | Vincent AI | 0.23 ∗ | (0.13) | 0.25 ∗ | (0.13) |
|  | (1.55) |  | o1-preview | 0.62 ∗∗∗ | (0.12) | 0.63 ∗∗∗ | (0.12) |
| Clarity | 4.24 | 766 | Vincent AI | 0.46 ∗∗∗ | (0.09) | 0.47 ∗∗∗ | (0.10) |
|  | (1.37) |  | o1-preview | 0.60 ∗∗∗ | (0.10) | 0.61 ∗∗∗ | (0.10) |
| Professionalism | 4.32 | 767 | Vincent AI | 0.42 ∗∗∗ | (0.14) | 0.43 ∗∗∗ | (0.14) |
|  | (1.76) |  | o1-preview | 0.95 ∗∗∗ | (0.12) | 0.95 ∗∗∗ | (0.13) |

*Notes:* Effects are shown as absolute changes in the mean attribute score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single quality attribute, pooling outcomes across all six tasks and weighting tasks equally. Standard errors are clustered at the participant level.N denotes the number of participant–task observations contributing to the attribute-speci ﬁc regression; N varies slightly across rows because some participants are missing scores for particular attributes on one or more tasks. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 4 (p. 11) — Table 4. Treatment Effects on Task Performance Pooled Across Attributes

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | W/o participant FEs Effect | W/o participant FEs SE | With participant FEs Effect | With participant FEs SE |
|---|---|---|---|---|---|---|---|
| Draft client email | 3.86 | 675 | Vincent AI | 0.68** | (0.30) | 0.28* | (0.16) |
|  | (1.70) |  | o1-preview | 0.37 | (0.29) | 0.56* | (0.29) |
| Draft legal memo | 3.46 | 625 | Vincent AI | 0.38 | (0.23) | 0.23 | (0.23) |
|  | (1.41) |  | o1-preview | 0.72*** | (0.23) | 0.10 | (0.28) |
| Analysis of complaint | 4.88 | 635 | Vincent AI | 0.39* | (0.22) | 1.00*** | (0.33) |
|  | (1.32) |  | o1-preview | 0.50** | (0.24) | 0.94*** | (0.30) |
| Draft NDA | 5.28 | 635 | Vincent AI | 0.01 | (0.16) | (/C0) 0.43 | (0.30) |
|  | (0.88) |  | o1-preview | (/C0) 0.22 | (0.17) | (/C0) 0.08 | (0.29) |
| Draft motion to consolidate | 3.50 | 634 | Vincent AI | 0.42* | (0.25) | 0.28* | (0.16) |
|  | (1.30) |  | o1-preview | 1.01*** | (0.22) | 0.41 | (0.27) |
| Draft persuasive letter | 3.91 | 630 | Vincent AI | 0.35 | (0.34) | 0.28* | (0.16) |
|  | (1.86) |  | o1-preview | 0.82*** | (0.31) | 1.28*** | (0.30) |

*Notes:* Effects are shown as absolute changes in the mean quality score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task, pooling outcomes across all ﬁve quality attributes and weighting attributes equally. Standard errors are clustered at the participant level. N denotes the number of participant–attribute observations contributing to the task-speciﬁc regression. These estimates are not adjusted for multiple hypothesis testing. ***p < 0.01,**p < 0.05, * p < 0.1.

### Table 5 (p. 14) — Table 5. Treatment Effects on Task-Level Accuracy

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 3.25 | 135 | Vincent AI | (/C0) 0.05 | (0.15) | (/C0) 1.6% |
|  | (1.71) |  | o1-preview | (/C0) 0.21 | (0.29) | (/C0) 6.3% |
| Draft legal memo | 3.02 | 125 | Vincent AI | 0.09 | (0.32) | +3.0% |
|  | (1.20) |  | o1-preview | (/C0) 0.67** | (0.33) | (/C0) 22.1% |
| Analysis of complaint | 5.10 | 127 | Vincent AI | 0.95*** | (0.33) | +18.6% |
|  | (1.26) |  | o1-preview | 0.98*** | (0.33) | +19.2% |
| Draft NDA | 5.70 | 127 | Vincent AI | (/C0) 0.60* | (0.33) | (/C0) 10.6% |
|  | (0.80) |  | o1-preview | (/C0) 0.05 | (0.32) | (/C0) 0.9% |
| Draft motion to consolidate | 3.78 | 127 | Vincent AI | (/C0) 0.05 | (0.15) | (/C0) 1.4% |
|  | (1.33) |  | o1-preview | (/C0) 0.27 | (0.30) | (/C0) 7.2% |
| Draft persuasive letter | 3.44 | 126 | Vincent AI | (/C0) 0.05 | (0.15) | (/C0) 1.5% |
|  | (1.89) |  | o1-preview | 0.85*** | (0.29) | +24.6% |

*Notes:* Effects are shown as absolute changes in the mean Accuracy score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Accuracy observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 6 (p. 15) — Table 6. Treatment Effects on Task-Level Analysis

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 3.64 | 135 | Vincent AI | 0.04 | (0.32) | +1.1% |
|  | (1.62) |  | o1-preview | (/C0) 0.02 | (0.32) | (/C0) 0.5% |
| Draft legal memo | 3.16 | 125 | Vincent AI | 0.16 | (0.32) | +5.0% |
|  | (1.13) |  | o1-preview | (/C0) 0.24 | (0.33) | (/C0) 7.7% |
| Analysis of complaint | 4.62 | 127 | Vincent AI | 1.02*** | (0.33) | +22.0% |
|  | (1.39) |  | o1-preview | 0.97*** | (0.33) | +20.9% |
| Draft NDA | 4.93 | 127 | Vincent AI | (/C0) 0.66** | (0.33) | (/C0) 13.3% |
|  | (0.91) |  | o1-preview | (/C0) 0.02 | (0.32) | (/C0) 0.3% |
| Draft motion to consolidate | 3.42 | 127 | Vincent AI | 0.16 | (0.32) | +4.8% |
|  | (1.29) |  | o1-preview | 0.16 | (0.33) | +4.7% |
| Draft persuasive letter | 3.46 | 126 | Vincent AI | 0.35 | (0.33) | +10.2% |
|  | (1.85) |  | o1-preview | 1.38*** | (0.33) | +39.8% |

*Notes:* Effects are shown as absolute changes in the mean Analysis score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Analysis observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 7 (p. 15) — Table 7. Treatment Effects on Task-Level Organization

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 4.05 | 135 | Vincent AI | 0.08 | (0.32) | +2.1% |
|  | (1.60) |  | o1-preview | 0.49 | (0.32) | +12.1% |
| Draft legal memo | 4.14 | 125 | Vincent AI | (/C0) 0.07 | (0.32) | (/C0) 1.8% |
|  | (1.57) |  | o1-preview | 0.19 | (0.33) | +4.6% |
| Analysis of complaint | 4.80 | 127 | Vincent AI | 1.16*** | (0.33) | +24.2% |
|  | (1.26) |  | o1-preview | 1.05*** | (0.33) | +21.8% |
| Draft NDA | 5.05 | 127 | Vincent AI | (/C0) 0.49 | (0.33) | (/C0) 9.7% |
|  | (0.79) |  | o1-preview | (/C0) 0.11 | (0.32) | (/C0) 2.2% |
| Draft motion to consolidate | 3.47 | 127 | Vincent AI | 0.63* | (0.32) | +18.2% |
|  | (1.39) |  | o1-preview | 0.81** | (0.33) | +23.3% |
| Draft persuasive letter | 4.00 | 126 | Vincent AI | 0.18 | (0.33) | +4.5% |
|  | (1.99) |  | o1-preview | 1.51*** | (0.33) | +37.9% |

*Notes:* Effects are shown as absolute changes in the mean Organization score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Organization observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 8 (p. 16) — Table 8. Treatment Effects on Task-Level Clarity

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 4.11 | 135 | Vincent AI | 0.58* | (0.32) | +14.2% |
|  | (1.47) |  | o1-preview | 1.27*** | (0.32) | +30.9% |
| Draft legal memo | 3.35 | 125 | Vincent AI | 0.55* | (0.32) | +16.6% |
|  | (1.33) |  | o1-preview | 0.16 | (0.33) | +4.8% |
| Analysis of complaint | 5.05 | 127 | Vincent AI | 0.84** | (0.33) | +16.7% |
|  | (1.15) |  | o1-preview | 0.71** | (0.33) | +14.0% |
| Draft NDA | 5.14 | 127 | Vincent AI | (/C0) 0.46 | (0.33) | (/C0) 8.9% |
|  | (0.77) |  | o1-preview | (/C0) 0.07 | (0.32) | (/C0) 1.4% |
| Draft motion to consolidate | 3.42 | 126 | Vincent AI | 0.33 | (0.32) | +9.5% |
|  | (0.84) |  | o1-preview | 0.16 | (0.33) | +4.5% |
| Draft persuasive letter | 4.44 | 126 | Vincent AI | 0.88*** | (0.33) | +19.8% |
|  | (1.41) |  | o1-preview | 1.29*** | (0.33) | +29.0% |

*Notes:* Effects are shown as absolute changes in the mean Clarity score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Clarity observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 9 (p. 16) — Table 9. Treatment Effects on Task-Level Professionalism

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 4.30 | 135 | Vincent AI | 0.36 | (0.32) | +8.3% |
|  | (1.95) |  | o1-preview | 1.26*** | (0.32) | +29.3% |
| Draft legal memo | 3.63 | 125 | Vincent AI | 0.44 | (0.32) | +12.1% |
|  | (1.56) |  | o1-preview | 0.68** | (0.33) | +18.6% |
| Analysis of complaint | 4.83 | 127 | Vincent AI | 1.41*** | (0.33) | +29.2% |
|  | (1.52) |  | o1-preview | 1.40*** | (0.33) | +28.9% |
| Draft NDA | 5.58 | 127 | Vincent AI | (/C0) 0.33 | (0.33) | (/C0) 6.0% |
|  | (0.91) |  | o1-preview | (/C0) 0.18 | (0.32) | (/C0) 3.2% |
| Draft motion to consolidate | 3.40 | 127 | Vincent AI | 0.35 | (0.32) | +10.2% |
|  | (1.57) |  | o1-preview | 0.82** | (0.33) | +24.2% |
| Draft persuasive letter | 4.23 | 126 | Vincent AI | 0.40 | (0.33) | +9.5% |
|  | (1.97) |  | o1-preview | 1.75*** | (0.33) | +41.3% |

*Notes:* Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Professionalism observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 10 (p. 18) — Table 10. Treatment Effects on Task Time Spent (Share of Allotted Time)

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 0.84 | 134 | Vincent AI | (/C0) 0.17*** | (0.03) | (/C0) 20.2% |
|  | (0.16) |  | o1-preview | (/C0) 0.05 | (0.06) | (/C0) 6.4% |
| Draft legal memo | 0.76 | 124 | Vincent AI | (/C0) 0.18*** | (0.05) | (/C0) 23.5% |
|  | (0.19) |  | o1-preview | (/C0) 0.20*** | (0.06) | (/C0) 25.7% |
| Analysis of complaint | 0.89 | 126 | Vincent AI | (/C0) 0.25*** | (0.05) | (/C0) 27.6% |
|  | (0.14) |  | o1-preview | (/C0) 0.22*** | (0.05) | (/C0) 25.1% |
| Draft NDA | 0.54 | 127 | Vincent AI | (/C0) 0.06 | (0.06) | (/C0) 11.9% |
|  | (0.25) |  | o1-preview | (/C0) 0.02 | (0.05) | (/C0) 3.9% |
| Draft motion to consolidate | 0.64 | 127 | Vincent AI | (/C0) 0.17*** | (0.03) | (/C0) 26.5% |
|  | (0.27) |  | o1-preview | (/C0) 0.21*** | (0.05) | (/C0) 33.0% |
| Draft persuasive letter | 0.74 | 126 | Vincent AI | (/C0) 0.17*** | (0.03) | (/C0) 22.9% |
|  | (0.24) |  | o1-preview | (/C0) 0.16*** | (0.05) | (/C0) 22.1% |

*Notes:* Effects are shown as absolute changes in the fraction of the task’s allotted time that the participant spent relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing time-spent observations for the corresponding task. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 11 (p. 22) — Table 11. Average Time Spent Completing Tasks With and Without GPT-4 (Choi et al., 2024)

Cells found on the page: 20/20 (table_cells).

| Task | No GPT-4 (Std. Dev.) | With GPT-4 (Std. Dev.) | Difference (95%CI) | % Diff. | p value |
|---|---|---|---|---|---|
| Complaint Drafting | 160.69 (72.38) | 122.00 (66.80) | (/C0) 38.77 ( (/C0) 64.00, (/C0) 13.36) | 24.1 | 0.0018 |
| Contract Drafting | 69.72 (32.00) | 47.59 (31.09) | (/C0) 22.40 ( (/C0) 33.71, (/C0) 10.91) | 32.1 | 0.0000 |
| Employee Handbook | 37.24 (9.55) | 29.41 (13.42) | (/C0) 7.84 ( (/C0) 12.03, (/C0) 3.74) | 21.1 | 0.0000 |
| Client Memo | 244.41 (58.03) | 215.69 (72.96) | (/C0) 28.75 ( (/C0) 52.59, (/C0) 5.05) | 11.8 | 0.0152 |

*Notes:* This table reproduces results reported in Choi et al. (2024) showing the average time their participants spent completing several legal tasks (in minutes) with and without access to GPT-4. See Choi et al. (2024) for details on the experimental design and estimation strategy.

### Table 12 (p. 22) — Table 12. Treatment Effects on Task-Level Productivity

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 23.57 | 134 | Vincent AI | 17.16*** | (3.21) | +72.8% |
|  | (10.70) |  | o1-preview | 4.97 | (6.50) | +21.1% |
| Draft legal memo | 24.08 | 124 | Vincent AI | 19.27*** | (6.00) | +80.0% |
|  | (10.02) |  | o1-preview | 25.86*** | (7.23) | +107.4% |
| Analysis of complaint | 28.55 | 126 | Vincent AI | 26.08*** | (8.80) | +91.4% |
|  | (9.63) |  | o1-preview | 22.07*** | (6.35) | +77.3% |
| Draft NDA | 67.12 | 127 | Vincent AI | 15.72 | (13.45) | +23.4% |
|  | (50.93) |  | o1-preview | 3.24 | (10.53) | +4.8% |
| Draft motion to consolidate | 35.18 | 127 | Vincent AI | 17.16*** | (3.21) | +48.8% |
|  | (24.05) |  | o1-preview | 32.11*** | (9.92) | +91.3% |
| Draft persuasive letter | 28.93 | 126 | Vincent AI | 17.16*** | (3.21) | +59.3% |
|  | (13.15) |  | o1-preview | 38.01*** | (12.81) | +131.4% |

*Notes:* Effects are shown as absolute changes in task productivity, deﬁned as the sum of the ﬁve quality attribute scores divided by the fraction of the task’s allotted time that the participant spent, relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing valid quality and time-spent observations for the corresponding task. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Figure 1 (p. 11) — Figure 1. Total Score Distributions, Draft Client Email.

This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Client Email task by AI condition. Total score is the sum of all ﬁve quality attributes for a given task.

| label | value |
|---|---|
| Total N | 135 |

Numbers found on the page: 1/1.

### Figure 2 (p. 12) — Figure 2. Total Score Distributions, Draft Legal Memo.

This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Legal Memo task by AI condition. Total score is the sum of all ﬁve quality attributes for a given task.

| label | value |
|---|---|
| Total N | 125 |

Numbers found on the page: 1/1.

### Figure 3 (p. 12) — Figure 3. Total Score Distributions, Analysis of Complaint.

This ﬁgure displays kernel-smoothed distributions of total scores for the Analysis of Complaint task by AI condition.

| label | value |
|---|---|
| Total N | 127 |

Numbers found on the page: 1/1.

### Figure 4 (p. 13) — Figure 4. Total Score Distributions, Draft NDA.

This ﬁgure displays kernel-smoothed distributions of total scores for the Draft NDA task by AI condition.

| label | value |
|---|---|
| Total N | 127 |

Numbers found on the page: 1/1.

### Figure 5 (p. 13) — Figure 5. Total Score Distributions, Draft Motion to Consolidate.

This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Motion to Consolidate task by AI condition.

| label | value |
|---|---|
| Total N | 127 |

Numbers found on the page: 1/1.

### Figure 6 (p. 14) — Figure 6. Total Score Distributions, Draft Persuasive Letter.

This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Persuasive Letter task by AI condition.

| label | value |
|---|---|
| Total N | 126 |

Numbers found on the page: 1/1.

### Figure 7 (p. 17) — Figure 7. Hallucinations.

This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed.

### Figure 8 (p. 19) — Figure 8. Time Spent Distributions, Draft Client Email.

This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Client Email task by AI condition.

| label | value |
|---|---|
| Total N | 134 |

Numbers found on the page: 1/1.

### Figure 9 (p. 19) — Figure 9. Time Spent Distributions, Draft Legal Memo.

This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Legal Memo task by AI condition.

| label | value |
|---|---|
| Total N | 124 |

Numbers found on the page: 1/1.

### Figure 10 (p. 20) — Figure 10. Time Spent Distributions, Analysis of Complaint.

This ﬁgure displays kernel-smoothed distributions of time spent on the Analysis of Complaint task by AI condition.

| label | value |
|---|---|
| Total N | 126 |

Numbers found on the page: 1/1.

### Figure 11 (p. 20) — Figure 11. Time Spent Distributions, Draft NDA.

This ﬁgure displays kernel-smoothed distributions of time spent on the Draft NDA task by AI condition.

| label | value |
|---|---|
| Total N | 127 |

Numbers found on the page: 1/1.

### Figure 12 (p. 21) — Figure 12. Time Spent Distributions, Draft Motion to Consolidate.

This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Motion to Consolidate task by AI condition.

| label | value |
|---|---|
| Total N | 127 |

Numbers found on the page: 1/1.

### Figure 13 (p. 21) — Figure 13. Time Spent Distributions, Draft Persuasive Letter.

This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Persuasive Letter task by AI condition.

| label | value |
|---|---|
| Total N | 126 |

Numbers found on the page: 1/1.

### Figure 14 (p. 23) — Figure 14. Productivity and First-Year Law School GPA, o1-preview.

This ﬁgure plots participant-level productivity against ﬁrst-year law school GPA.

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 15 (p. 24) — Figure 15. Total Score and First-Year Law School GPA, o1-preview.

This ﬁgure plots participant-level total score against ﬁrst-year law school GPA.

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 16 (p. 25) — Figure 16. Productivity and First-Year Law School GPA, Vincent AI.

This ﬁgure plots participant-level productivity against ﬁrst-year law school GPA.

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 17 (p. 26) — Figure 17. Total Score and First-Year Law School GPA, Vincent AI.

This ﬁgure plots participant-level total score against ﬁrst-year law school GPA.

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 18 (p. 27) — Figure 18. Change in Standardized Performance Relative to No-AI Benchmark, o1-preview.

This ﬁgure plots each participant ’s average standardized performance on tasks completed without AI assistance (x-axis) against the participant’s average change in standardized performance when using o1-preview (y-axis).

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 19 (p. 28) — Figure 19. Change in Standardized Performance Relative to No-AI Benchmark, Vincent AI.

This ﬁgure plots each participant’s average standardized performance on tasks completed without AI assistance ( x-axis) against the participant ’s average change in standardized performance when using Vincent AI ( y-axis).

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 20 (p. 29) — Figure 20. Self-Reported Experiences with o1-preview and Vincent AI.

This ﬁgure reports mean participant ratings on post-experiment survey questions assessing perceived quality impact, perceived speed impact, self-reported satisfaction, self-assessed improvement, intended future use, and perceived helpfulness of the two AI tools.

| label | value |
|---|---|
| Total N | 113 to 114 |

Numbers found on the page: 1/1.

### Figure 21 (p. 29) — Figure 21. Perceived Helpfulness by Task and AI Tool.

This ﬁgure reports mean participant ratings of the perceived helpfulness of o1-preview and Vincent AI for each of the six assigned tasks.

| label | value |
|---|---|
| Total N | 35 to 41 |

Numbers found on the page: 1/1.

### Numbers stated in the text

- p. 4 ✓ “Our study evaluates the performance of 137 law students from the University of Minnesota and the University of Michigan on various legal tasks with or without access to AI tools.” — Sample size
- p. 4 ✓ “For two tasks, participants received no AI assistance; for two, they had access to the mid-2024 version of Vincent AI, a leading tool that integrates RAG and automated prompting assistance; and for the remaining two, they worked with an early AI reasoning model (o1-preview).” — Arm definition
- p. 4 ✓ “On the other hand, Vincent AI-supported work appears to contain fewer “hallucinated” citations to nonexistent source materials (3 total) than work produced using o1-preview (11 total).” — Outcome
- p. 7 ✓ “Of these students, 153 formally enrolled in the study, 125 students completed all tasks, and 137 completed at least one task.” — Sample size
- p. 9 ✓ “Weighting all tasks and attributes equally, we ﬁnd that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” — Effect size
- p. 9 ✓ “A direct test of equality con ﬁrms that the larger o1-preview estimated effect is statistically distinguishable from the Vincent AI estimated effect at conventional levels: the 0.26-point difference between the two coefﬁcients yields a t-statistic of approximately 1.9.” — Effect size and stat
- p. 9 ✓ “Relative to control-group standard deviations, access to Vincent AI improves quality by roughly 0.15 to 0.20 standard deviations, while o1-preview produces gains of approximately 0.30 to 0.35 standard deviations.” — Effect size
- p. 9 ✓ “a 0.30 to 0.35 SD improvement is roughly equivalent to moving a lawyer from the 50th percentile of writing quality to about the 62nd to 64th percentile, and a 0.20 SD improvement corresponds to a shift to roughly the 58th percentile.” — Effect size
- p. 9 ✓ “For example, in Table 9 ,w e ﬁnd evidence that o1-preview improves Professionalism on the analyzing a complaint task by nearly a full standard deviation (0.92 SD improvement), an effect size consistent with moving a lawyer from the 50th percentile to roughly the mid-80s to high-80s in terms of quality” — Effect size
- p. 17 ✓ “Indeed, we identiﬁed fewer hallucinations in tasks completed with Vincent AI (3 total) than in those completed without any AI assistance at all (4 total).” — Outcome
- p. 17 ✓ “By contrast, tasks completed with o1-preview exhibit a substantially higher absolute number of hallucinations (11 total).” — Outcome
- p. 17 ✓ “Under the participant ﬁxed-effects speci ﬁcation, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on ﬁve of the six tasks we evaluate, with the lone exception of Draft NDA, where neither tool appears to meaningfully affect time spent.” — Effect size
- p. 18 ✓ “Access to Vincent AI generates substantial improvements on ﬁve of the six tasks, ranging from roughly +50% to +110%.” — Effect size
- p. 18 ✓ “Access to o1-preview produces comparably large and, on several tasks, even larger gains, improving productivity on four tasks with increases of about +75% to +130%.” — Effect size
- p. 22 ✓ “Although the overall number of hallucinated citations was very small (18 across all treatment groups on a total of 768 tasks), the pattern of inaccuracies was clear.” — Outcome

## c. The estimates mapped to the estimands

### est_pool_1 — In Pooled legal tasks, Vincent AI versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_1_main | main | Table 2, col With participant FEs Effect, row Vincent AI | Participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.27*** | 0.27 | mean_difference | Points (1-7 scale) | 0.1 |  |  | *** |  | Participant | p. 9 ✓ “Vincent AI \| 0.27***” |  |

*Why est_pool_1_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_pool_2 — In Pooled legal tasks, o1-preview versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_2_main | main | Table 2, col With participant FEs Effect, row o1-preview | Participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.53*** | 0.53 | mean_difference | Points (1-7 scale) | 0.09 |  |  | *** |  | Participant | p. 9 ✓ “o1-preview \| 0.53***” |  |

*Why est_pool_2_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_pool_3 — In Pooled legal tasks, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_3_main | main | Table 3, col With participant FEs Effect, row Accuracy \| Vincent AI | Participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.03 | 0.03 | mean_difference | Points (1-7 scale) | 0.11 |  |  |  |  | Participant | p. 10 ✓ “Accuracy 4.03 767 Vincent AI 0.01 (0.10) 0.03 (0.11” |  |

*Why est_pool_3_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_pool_4 — In Pooled legal tasks, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_4_main | main | Table 3, col With participant FEs Effect, row Accuracy \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 767 | 0.10 | 0.1 | mean_difference | Points (1-7 scale) | 0.12 |  |  |  |  | Participant | p. 10 ✓ “o1-preview \| 0.10 \| (0.12)” |  |

*Why est_pool_4_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_pool_5 — In Pooled legal tasks, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_5_main | main | Table 3, col With participant FEs Effect, row Analysis \| Vincent AI | Participant fixed effects |  | 3.87 | 1.53 |  |  |  | 767 | 0.17 | 0.17 | mean_difference | Points (1-7 scale) | 0.11 |  |  |  |  | Participant | p. 10 ✓ “Analysis 3.87 767 Vincent AI 0.16 (0.12) 0.17 (0.11” |  |

*Why est_pool_5_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_pool_6 — In Pooled legal tasks, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_6_main | main | Table 3, col With participant FEs Effect, row Analysis \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 767 | 0.36 ∗∗∗ | 0.36 | mean_difference | Points (1-7 scale) | 0.11 |  |  | ∗∗∗ |  | Participant | p. 10 ✓ “o1-preview \| 0.36 ∗∗∗ \| (0.11)” |  |

*Why est_pool_6_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_pool_7 — In Pooled legal tasks, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_7_main | main | Table 3, col With participant FEs Effect, row Organization \| Vincent AI | Participant fixed effects |  | 4.25 | 1.55 |  |  |  | 767 | 0.25 ∗ | 0.25 | mean_difference | Points (1-7 scale) | 0.13 |  |  | ∗ |  | Participant | p. 10 ✓ “Organization 4.25 767 Vincent AI 0.23 ∗ (0.13) 0.25 ∗ (0.13” |  |

*Why est_pool_7_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_pool_8 — In Pooled legal tasks, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_8_main | main | Table 3, col With participant FEs Effect, row Organization \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 767 | 0.63 ∗∗∗ | 0.63 | mean_difference | Points (1-7 scale) | 0.12 |  |  | ∗∗∗ |  | Participant | p. 10 ✓ “o1-preview \| 0.63 ∗∗∗ \| (0.12)” |  |

*Why est_pool_8_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_pool_9 — In Pooled legal tasks, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_9_main | main | Table 3, col With participant FEs Effect, row Clarity \| Vincent AI | Participant fixed effects |  | 4.24 | 1.37 |  |  |  | 766 | 0.47 ∗∗∗ | 0.47 | mean_difference | Points (1-7 scale) | 0.1 |  |  | ∗∗∗ |  | Participant | p. 10 ✓ “Clarity 4.24 766 Vincent AI 0.46 ∗∗∗ (0.09) 0.47 ∗∗∗ (0.10” |  |

*Why est_pool_9_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_pool_10 — In Pooled legal tasks, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_10_main | main | Table 3, col With participant FEs Effect, row Clarity \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 766 | 0.61 ∗∗∗ | 0.61 | mean_difference | Points (1-7 scale) | 0.1 |  |  | ∗∗∗ |  | Participant | p. 10 ✓ “o1-preview \| 0.61 ∗∗∗ \| (0.10)” |  |

*Why est_pool_10_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_pool_11 — In Pooled legal tasks, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_11_main | main | Table 3, col With participant FEs Effect, row Professionalism \| Vincent AI | Participant fixed effects |  | 4.32 | 1.76 |  |  |  | 767 | 0.43 ∗∗∗ | 0.43 | mean_difference | Points (1-7 scale) | 0.14 |  |  | ∗∗∗ |  | Participant | p. 10 ✓ “Professionalism 4.32 767 Vincent AI 0.42 ∗∗∗ (0.14) 0.43 ∗∗∗ (0.14” |  |

*Why est_pool_11_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_pool_12 — In Pooled legal tasks, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pool_12_main | main | Table 3, col With participant FEs Effect, row Professionalism \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 767 | 0.95 ∗∗∗ | 0.95 | mean_difference | Points (1-7 scale) | 0.13 |  |  | ∗∗∗ |  | Participant | p. 10 ✓ “o1-preview \| 0.95 ∗∗∗ \| (0.13)” |  |

*Why est_pool_12_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_1 — In Draft client email, Vincent AI versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_1_main | main | Table 4, col With participant FEs Effect, row Draft client email \| Vincent AI | Participant fixed effects |  | 3.86 | 1.7 |  |  |  | 675 | 0.28* | 0.28 | mean_difference | Points (1-7 scale) | 0.16 |  |  | * |  | Participant | p. 11 ✓ “Draft client email 3.86 675 Vincent AI 0.68** (0.30) 0.28* (0.16” |  |

*Why est_t1_1_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_2 — In Draft client email, o1-preview versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_2_main | main | Table 4, col With participant FEs Effect, row Draft client email \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 675 | 0.56* | 0.56 | mean_difference | Points (1-7 scale) | 0.29 |  |  | * |  | Participant | p. 11 ✓ “o1-preview \| 0.56* \| (0.29)” |  |

*Why est_t1_2_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_3 — In Draft client email, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_3_main | main | Table 5, col Effect, row Draft client email \| Vincent AI | Participant fixed effects |  | 3.25 | 1.71 |  |  |  | 135 | (/C0) 0.05 | -0.05 | mean_difference | Points (1-7 scale) | 0.15 |  |  |  |  | Participant | p. 14 ✓ “Draft client email \| 3.25 \| 135 \| Vincent AI \| (/C0) 0.05 \| (0.15)” |  |

*Why est_t1_3_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_4 — In Draft client email, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_4_main | main | Table 5, col Effect, row Draft client email \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 135 | (/C0) 0.21 | -0.21 | mean_difference | Points (1-7 scale) | 0.29 |  |  |  |  | Participant | p. 14 ✓ “o1-preview \| (/C0) 0.21 \| (0.29)” |  |

*Why est_t1_4_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_5 — In Draft client email, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_5_main | main | Table 6, col Effect, row Draft client email \| Vincent AI | Participant fixed effects |  | 3.64 | 1.62 |  |  |  | 135 | 0.04 | 0.04 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 15 ✓ “Draft client email \| 3.64 \| 135 \| Vincent AI \| 0.04 \| (0.32)” |  |

*Why est_t1_5_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_6 — In Draft client email, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_6_main | main | Table 6, col Effect, row Draft client email \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 135 | (/C0) 0.02 | -0.02 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 15 ✓ “o1-preview \| (/C0) 0.02 \| (0.32)” |  |

*Why est_t1_6_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_7 — In Draft client email, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_7_main | main | Table 7, col Effect, row Draft client email \| Vincent AI | Participant fixed effects |  | 4.05 | 1.6 |  |  |  | 135 | 0.08 | 0.08 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 15 ✓ “Draft client email \| 4.05 \| 135 \| Vincent AI \| 0.08 \| (0.32)” |  |

*Why est_t1_7_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_8 — In Draft client email, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_8_main | main | Table 7, col Effect, row Draft client email \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 135 | 0.49 | 0.49 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 15 ✓ “o1-preview \| 0.49 \| (0.32)” |  |

*Why est_t1_8_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_9 — In Draft client email, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_9_main | main | Table 8, col Effect, row Draft client email \| Vincent AI | Participant fixed effects |  | 4.11 | 1.47 |  |  |  | 135 | 0.58* | 0.58 | mean_difference | Points (1-7 scale) | 0.32 |  |  | * |  | Participant | p. 16 ✓ “Draft client email \| 4.11 \| 135 \| Vincent AI \| 0.58* \| (0.32)” |  |

*Why est_t1_9_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_10 — In Draft client email, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_10_main | main | Table 8, col Effect, row Draft client email \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 135 | 1.27*** | 1.27 | mean_difference | Points (1-7 scale) | 0.32 |  |  | *** |  | Participant | p. 16 ✓ “o1-preview \| 1.27*** \| (0.32)” |  |

*Why est_t1_10_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_11 — In Draft client email, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_11_main | main | Table 9, col Effect, row Draft client email \| Vincent AI | Participant fixed effects |  | 4.3 | 1.95 |  |  |  | 135 | 0.36 | 0.36 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 16 ✓ “Draft client email \| 4.30 \| 135 \| Vincent AI \| 0.36 \| (0.32)” |  |

*Why est_t1_11_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_12 — In Draft client email, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_12_main | main | Table 9, col Effect, row Draft client email \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 135 | 1.26*** | 1.26 | mean_difference | Points (1-7 scale) | 0.32 |  |  | *** |  | Participant | p. 16 ✓ “o1-preview \| 1.26*** \| (0.32)” |  |

*Why est_t1_12_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_13 — In Draft client email, Vincent AI versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_13_main | main | Table 10, col Effect, row Draft client email \| Vincent AI | Participant fixed effects |  | 0.84 | 0.16 |  |  |  | 134 | (/C0) 0.17*** | -0.17 | mean_difference | Share of allotted time | 0.03 |  |  | *** |  | Participant | p. 18 ✓ “Draft client email \| 0.84 \| 134 \| Vincent AI \| (/C0) 0.17*** \| (0.03)” |  |

*Why est_t1_13_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_14 — In Draft client email, o1-preview versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_14_main | main | Table 10, col Effect, row Draft client email \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 134 | (/C0) 0.05 | -0.05 | mean_difference | Share of allotted time | 0.06 |  |  |  |  | Participant | p. 18 ✓ “o1-preview \| (/C0) 0.05 \| (0.06)” |  |

*Why est_t1_14_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_15 — In Draft client email, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_15_main | main | Table 12, col Effect, row Draft client email \| Vincent AI | Participant fixed effects |  | 23.57 | 10.7 |  |  |  | 134 | 17.16*** | 17.16 | mean_difference | Quality points per share of time | 3.21 |  |  | *** |  | Participant | p. 22 ✓ “Draft client email \| 23.57 \| 134 \| Vincent AI \| 17.16*** \| (3.21)” |  |

*Why est_t1_15_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_16 — In Draft client email, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t1_16_main | main | Table 12, col Effect, row Draft client email \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 134 | 4.97 | 4.97 | mean_difference | Quality points per share of time | 6.5 |  |  |  |  | Participant | p. 22 ✓ “o1-preview \| 4.97 \| (6.50)” |  |

*Why est_t1_16_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t1_17 — In Draft client email, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### est_t1_18 — In Draft client email, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### est_t1_19 — In Draft client email, o1-preview versus Vincent AI on Perceived helpfulness.

*No estimate mapped.*

### est_t2_1 — In Draft legal memo, Vincent AI versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_1_main | main | Table 4, col With participant FEs Effect, row Draft legal memo \| Vincent AI | Participant fixed effects |  | 3.46 | 1.41 |  |  |  | 625 | 0.23 | 0.23 | mean_difference | Points (1-7 scale) | 0.23 |  |  |  |  | Participant | p. 11 ✓ “Draft legal memo 3.46 625 Vincent AI 0.38 (0.23) 0.23” |  |

*Why est_t2_1_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_2 — In Draft legal memo, o1-preview versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_2_main | main | Table 4, col With participant FEs Effect, row Draft legal memo \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 625 | 0.10 | 0.1 | mean_difference | Points (1-7 scale) | 0.28 |  |  |  |  | Participant | p. 11 ✓ “o1-preview \| 0.10 \| (0.28)” |  |

*Why est_t2_2_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_3 — In Draft legal memo, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_3_main | main | Table 5, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects |  | 3.02 | 1.2 |  |  |  | 125 | 0.09 | 0.09 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 14 ✓ “Draft legal memo \| 3.02 \| 125 \| Vincent AI \| 0.09 \| (0.32)” |  |

*Why est_t2_3_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_4 — In Draft legal memo, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_4_main | main | Table 5, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 125 | (/C0) 0.67** | -0.67 | mean_difference | Points (1-7 scale) | 0.33 |  |  | ** |  | Participant | p. 14 ✓ “o1-preview \| (/C0) 0.67** \| (0.33)” |  |

*Why est_t2_4_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_5 — In Draft legal memo, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_5_main | main | Table 6, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects |  | 3.16 | 1.13 |  |  |  | 125 | 0.16 | 0.16 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 15 ✓ “Draft legal memo \| 3.16 \| 125 \| Vincent AI \| 0.16 \| (0.32)” |  |

*Why est_t2_5_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_6 — In Draft legal memo, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_6_main | main | Table 6, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 125 | (/C0) 0.24 | -0.24 | mean_difference | Points (1-7 scale) | 0.33 |  |  |  |  | Participant | p. 15 ✓ “o1-preview \| (/C0) 0.24 \| (0.33)” |  |

*Why est_t2_6_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_7 — In Draft legal memo, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_7_main | main | Table 7, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects |  | 4.14 | 1.57 |  |  |  | 125 | (/C0) 0.07 | -0.07 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 15 ✓ “Draft legal memo \| 4.14 \| 125 \| Vincent AI \| (/C0) 0.07 \| (0.32)” |  |

*Why est_t2_7_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_8 — In Draft legal memo, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_8_main | main | Table 7, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 125 | 0.19 | 0.19 | mean_difference | Points (1-7 scale) | 0.33 |  |  |  |  | Participant | p. 15 ✓ “o1-preview \| 0.19 \| (0.33)” |  |

*Why est_t2_8_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_9 — In Draft legal memo, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_9_main | main | Table 8, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects |  | 3.35 | 1.33 |  |  |  | 125 | 0.55* | 0.55 | mean_difference | Points (1-7 scale) | 0.32 |  |  | * |  | Participant | p. 16 ✓ “Draft legal memo \| 3.35 \| 125 \| Vincent AI \| 0.55* \| (0.32)” |  |

*Why est_t2_9_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_10 — In Draft legal memo, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_10_main | main | Table 8, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 125 | 0.16 | 0.16 | mean_difference | Points (1-7 scale) | 0.33 |  |  |  |  | Participant | p. 16 ✓ “o1-preview \| 0.16 \| (0.33)” |  |

*Why est_t2_10_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_11 — In Draft legal memo, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_11_main | main | Table 9, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects |  | 3.63 | 1.56 |  |  |  | 125 | 0.44 | 0.44 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 16 ✓ “Draft legal memo \| 3.63 \| 125 \| Vincent AI \| 0.44 \| (0.32)” |  |

*Why est_t2_11_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_12 — In Draft legal memo, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_12_main | main | Table 9, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 125 | 0.68** | 0.68 | mean_difference | Points (1-7 scale) | 0.33 |  |  | ** |  | Participant | p. 16 ✓ “o1-preview \| 0.68** \| (0.33)” |  |

*Why est_t2_12_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_13 — In Draft legal memo, Vincent AI versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_13_main | main | Table 10, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects |  | 0.76 | 0.19 |  |  |  | 124 | (/C0) 0.18*** | -0.18 | mean_difference | Share of allotted time | 0.05 |  |  | *** |  | Participant | p. 18 ✓ “Draft legal memo \| 0.76 \| 124 \| Vincent AI \| (/C0) 0.18*** \| (0.05)” |  |

*Why est_t2_13_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_14 — In Draft legal memo, o1-preview versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_14_main | main | Table 10, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 124 | (/C0) 0.20*** | -0.2 | mean_difference | Share of allotted time | 0.06 |  |  | *** |  | Participant | p. 18 ✓ “o1-preview \| (/C0) 0.20*** \| (0.06)” |  |

*Why est_t2_14_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_15 — In Draft legal memo, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_15_main | main | Table 12, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects |  | 24.08 | 10.02 |  |  |  | 124 | 19.27*** | 19.27 | mean_difference | Quality points per share of time | 6.0 |  |  | *** |  | Participant | p. 22 ✓ “Draft legal memo \| 24.08 \| 124 \| Vincent AI \| 19.27*** \| (6.00)” |  |

*Why est_t2_15_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_16 — In Draft legal memo, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_16_main | main | Table 12, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 124 | 25.86*** | 25.86 | mean_difference | Quality points per share of time | 7.23 |  |  | *** |  | Participant | p. 22 ✓ “o1-preview \| 25.86*** \| (7.23)” |  |

*Why est_t2_16_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t2_17 — In Draft legal memo, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### est_t2_18 — In Draft legal memo, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### est_t2_19 — In Draft legal memo, o1-preview versus Vincent AI on Perceived helpfulness.

*No estimate mapped.*

### est_t3_1 — In Analysis of complaint, Vincent AI versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_1_main | main | Table 4, col With participant FEs Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects |  | 4.88 | 1.32 |  |  |  | 635 | 1.00*** | 1.0 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 11 ✓ “Analysis of complaint 4.88 635 Vincent AI 0.39* (0.22) 1.00*** (0.33” |  |

*Why est_t3_1_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_2 — In Analysis of complaint, o1-preview versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_2_main | main | Table 4, col With participant FEs Effect, row Analysis of complaint \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 635 | 0.94*** | 0.94 | mean_difference | Points (1-7 scale) | 0.3 |  |  | *** |  | Participant | p. 11 ✓ “o1-preview \| 0.94*** \| (0.30)” |  |

*Why est_t3_2_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_3 — In Analysis of complaint, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_3_main | main | Table 5, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects |  | 5.1 | 1.26 |  |  |  | 127 | 0.95*** | 0.95 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 14 ✓ “Analysis of complaint \| 5.10 \| 127 \| Vincent AI \| 0.95*** \| (0.33)” |  |

*Why est_t3_3_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_4 — In Analysis of complaint, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_4_main | main | Table 5, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | 0.98*** | 0.98 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 14 ✓ “o1-preview \| 0.98*** \| (0.33)” |  |

*Why est_t3_4_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_5 — In Analysis of complaint, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_5_main | main | Table 6, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects |  | 4.62 | 1.39 |  |  |  | 127 | 1.02*** | 1.02 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 15 ✓ “Analysis of complaint \| 4.62 \| 127 \| Vincent AI \| 1.02*** \| (0.33)” |  |

*Why est_t3_5_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_6 — In Analysis of complaint, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_6_main | main | Table 6, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | 0.97*** | 0.97 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 15 ✓ “o1-preview \| 0.97*** \| (0.33)” |  |

*Why est_t3_6_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_7 — In Analysis of complaint, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_7_main | main | Table 7, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects |  | 4.8 | 1.26 |  |  |  | 127 | 1.16*** | 1.16 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 15 ✓ “Analysis of complaint \| 4.80 \| 127 \| Vincent AI \| 1.16*** \| (0.33)” |  |

*Why est_t3_7_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_8 — In Analysis of complaint, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_8_main | main | Table 7, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | 1.05*** | 1.05 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 15 ✓ “o1-preview \| 1.05*** \| (0.33)” |  |

*Why est_t3_8_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_9 — In Analysis of complaint, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_9_main | main | Table 8, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects |  | 5.05 | 1.15 |  |  |  | 127 | 0.84** | 0.84 | mean_difference | Points (1-7 scale) | 0.33 |  |  | ** |  | Participant | p. 16 ✓ “Analysis of complaint \| 5.05 \| 127 \| Vincent AI \| 0.84** \| (0.33)” |  |

*Why est_t3_9_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_10 — In Analysis of complaint, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_10_main | main | Table 8, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | 0.71** | 0.71 | mean_difference | Points (1-7 scale) | 0.33 |  |  | ** |  | Participant | p. 16 ✓ “o1-preview \| 0.71** \| (0.33)” |  |

*Why est_t3_10_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_11 — In Analysis of complaint, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_11_main | main | Table 9, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects |  | 4.83 | 1.52 |  |  |  | 127 | 1.41*** | 1.41 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 16 ✓ “Analysis of complaint \| 4.83 \| 127 \| Vincent AI \| 1.41*** \| (0.33)” |  |

*Why est_t3_11_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_12 — In Analysis of complaint, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_12_main | main | Table 9, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | 1.40*** | 1.4 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 16 ✓ “o1-preview \| 1.40*** \| (0.33)” |  |

*Why est_t3_12_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_13 — In Analysis of complaint, Vincent AI versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_13_main | main | Table 10, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects |  | 0.89 | 0.14 |  |  |  | 126 | (/C0) 0.25*** | -0.25 | mean_difference | Share of allotted time | 0.05 |  |  | *** |  | Participant | p. 18 ✓ “Analysis of complaint \| 0.89 \| 126 \| Vincent AI \| (/C0) 0.25*** \| (0.05)” |  |

*Why est_t3_13_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_14 — In Analysis of complaint, o1-preview versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_14_main | main | Table 10, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 126 | (/C0) 0.22*** | -0.22 | mean_difference | Share of allotted time | 0.05 |  |  | *** |  | Participant | p. 18 ✓ “o1-preview \| (/C0) 0.22*** \| (0.05)” |  |

*Why est_t3_14_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_15 — In Analysis of complaint, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_15_main | main | Table 12, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects |  | 28.55 | 9.63 |  |  |  | 126 | 26.08*** | 26.08 | mean_difference | Quality points per share of time | 8.8 |  |  | *** |  | Participant | p. 22 ✓ “Analysis of complaint \| 28.55 \| 126 \| Vincent AI \| 26.08*** \| (8.80)” |  |

*Why est_t3_15_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_16 — In Analysis of complaint, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_16_main | main | Table 12, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 126 | 22.07*** | 22.07 | mean_difference | Quality points per share of time | 6.35 |  |  | *** |  | Participant | p. 22 ✓ “o1-preview \| 22.07*** \| (6.35)” |  |

*Why est_t3_16_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t3_17 — In Analysis of complaint, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### est_t3_18 — In Analysis of complaint, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### est_t3_19 — In Analysis of complaint, o1-preview versus Vincent AI on Perceived helpfulness.

*No estimate mapped.*

### est_t4_1 — In Draft NDA, Vincent AI versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_1_main | main | Table 4, col With participant FEs Effect, row Draft NDA \| Vincent AI | Participant fixed effects |  | 5.28 | 0.88 |  |  |  | 635 | (/C0) 0.43 | -0.43 | mean_difference | Points (1-7 scale) | 0.3 |  |  |  |  | Participant | p. 11 ✓ “Draft NDA \| 5.28 \| 635 \| Vincent AI \| 0.01 \| (0.16) \| (/C0) 0.43 \| (0.30)” |  |

*Why est_t4_1_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_2 — In Draft NDA, o1-preview versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_2_main | main | Table 4, col With participant FEs Effect, row Draft NDA \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 635 | (/C0) 0.08 | -0.08 | mean_difference | Points (1-7 scale) | 0.29 |  |  |  |  | Participant | p. 11 ✓ “o1-preview \| (/C0) 0.22 \| (0.17) \| (/C0) 0.08 \| (0.29)” |  |

*Why est_t4_2_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_3 — In Draft NDA, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_3_main | main | Table 5, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects |  | 5.7 | 0.8 |  |  |  | 127 | (/C0) 0.60* | -0.6 | mean_difference | Points (1-7 scale) | 0.33 |  |  | * |  | Participant | p. 14 ✓ “Draft NDA \| 5.70 \| 127 \| Vincent AI \| (/C0) 0.60* \| (0.33)” |  |

*Why est_t4_3_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_4 — In Draft NDA, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_4_main | main | Table 5, col Effect, row Draft NDA \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | (/C0) 0.05 | -0.05 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 14 ✓ “o1-preview \| (/C0) 0.05 \| (0.32)” |  |

*Why est_t4_4_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_5 — In Draft NDA, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_5_main | main | Table 6, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects |  | 4.93 | 0.91 |  |  |  | 127 | (/C0) 0.66** | -0.66 | mean_difference | Points (1-7 scale) | 0.33 |  |  | ** |  | Participant | p. 15 ✓ “Draft NDA \| 4.93 \| 127 \| Vincent AI \| (/C0) 0.66** \| (0.33)” |  |

*Why est_t4_5_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_6 — In Draft NDA, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_6_main | main | Table 6, col Effect, row Draft NDA \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | (/C0) 0.02 | -0.02 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 15 ✓ “o1-preview \| (/C0) 0.02 \| (0.32)” |  |

*Why est_t4_6_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_7 — In Draft NDA, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_7_main | main | Table 7, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects |  | 5.05 | 0.79 |  |  |  | 127 | (/C0) 0.49 | -0.49 | mean_difference | Points (1-7 scale) | 0.33 |  |  |  |  | Participant | p. 15 ✓ “Draft NDA \| 5.05 \| 127 \| Vincent AI \| (/C0) 0.49 \| (0.33)” |  |

*Why est_t4_7_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_8 — In Draft NDA, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_8_main | main | Table 7, col Effect, row Draft NDA \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | (/C0) 0.11 | -0.11 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 15 ✓ “o1-preview \| (/C0) 0.11 \| (0.32)” |  |

*Why est_t4_8_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_9 — In Draft NDA, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_9_main | main | Table 8, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects |  | 5.14 | 0.77 |  |  |  | 127 | (/C0) 0.46 | -0.46 | mean_difference | Points (1-7 scale) | 0.33 |  |  |  |  | Participant | p. 16 ✓ “Draft NDA \| 5.14 \| 127 \| Vincent AI \| (/C0) 0.46 \| (0.33)” |  |

*Why est_t4_9_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_10 — In Draft NDA, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_10_main | main | Table 8, col Effect, row Draft NDA \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | (/C0) 0.07 | -0.07 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 16 ✓ “o1-preview \| (/C0) 0.07 \| (0.32)” |  |

*Why est_t4_10_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_11 — In Draft NDA, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_11_main | main | Table 9, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects |  | 5.58 | 0.91 |  |  |  | 127 | (/C0) 0.33 | -0.33 | mean_difference | Points (1-7 scale) | 0.33 |  |  |  |  | Participant | p. 16 ✓ “Draft NDA \| 5.58 \| 127 \| Vincent AI \| (/C0) 0.33 \| (0.33)” |  |

*Why est_t4_11_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_12 — In Draft NDA, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_12_main | main | Table 9, col Effect, row Draft NDA \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | (/C0) 0.18 | -0.18 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 16 ✓ “o1-preview \| (/C0) 0.18 \| (0.32)” |  |

*Why est_t4_12_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_13 — In Draft NDA, Vincent AI versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_13_main | main | Table 10, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects |  | 0.54 | 0.25 |  |  |  | 127 | (/C0) 0.06 | -0.06 | mean_difference | Share of allotted time | 0.06 |  |  |  |  | Participant | p. 18 ✓ “Draft NDA \| 0.54 \| 127 \| Vincent AI \| (/C0) 0.06 \| (0.06)” |  |

*Why est_t4_13_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_14 — In Draft NDA, o1-preview versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_14_main | main | Table 10, col Effect, row Draft NDA \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | (/C0) 0.02 | -0.02 | mean_difference | Share of allotted time | 0.05 |  |  |  |  | Participant | p. 18 ✓ “o1-preview \| (/C0) 0.02 \| (0.05)” |  |

*Why est_t4_14_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_15 — In Draft NDA, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_15_main | main | Table 12, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects |  | 67.12 | 50.93 |  |  |  | 127 | 15.72 | 15.72 | mean_difference | Quality points per share of time | 13.45 |  |  |  |  | Participant | p. 22 ✓ “Draft NDA \| 67.12 \| 127 \| Vincent AI \| 15.72 \| (13.45)” |  |

*Why est_t4_15_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_16 — In Draft NDA, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t4_16_main | main | Table 12, col Effect, row Draft NDA \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | 3.24 | 3.24 | mean_difference | Quality points per share of time | 10.53 |  |  |  |  | Participant | p. 22 ✓ “o1-preview \| 3.24 \| (10.53)” |  |

*Why est_t4_16_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t4_17 — In Draft NDA, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### est_t4_18 — In Draft NDA, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### est_t4_19 — In Draft NDA, o1-preview versus Vincent AI on Perceived helpfulness.

*No estimate mapped.*

### est_t5_1 — In Draft motion to consolidate, Vincent AI versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_1_main | main | Table 4, col With participant FEs Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects |  | 3.5 | 1.3 |  |  |  | 634 | 0.28* | 0.28 | mean_difference | Points (1-7 scale) | 0.16 |  |  | * |  | Participant | p. 11 ✓ “Draft motion to consolidate 3.50 634 Vincent AI 0.42* (0.25) 0.28* (0.16” |  |

*Why est_t5_1_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_2 — In Draft motion to consolidate, o1-preview versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_2_main | main | Table 4, col With participant FEs Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 634 | 0.41 | 0.41 | mean_difference | Points (1-7 scale) | 0.27 |  |  |  |  | Participant | p. 11 ✓ “o1-preview \| 0.41 \| (0.27)” |  |

*Why est_t5_2_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_3 — In Draft motion to consolidate, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_3_main | main | Table 5, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects |  | 3.78 | 1.33 |  |  |  | 127 | (/C0) 0.05 | -0.05 | mean_difference | Points (1-7 scale) | 0.15 |  |  |  |  | Participant | p. 14 ✓ “Draft motion to consolidate \| 3.78 \| 127 \| Vincent AI \| (/C0) 0.05 \| (0.15)” |  |

*Why est_t5_3_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_4 — In Draft motion to consolidate, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_4_main | main | Table 5, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | (/C0) 0.27 | -0.27 | mean_difference | Points (1-7 scale) | 0.3 |  |  |  |  | Participant | p. 14 ✓ “o1-preview \| (/C0) 0.27 \| (0.30)” |  |

*Why est_t5_4_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_5 — In Draft motion to consolidate, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_5_main | main | Table 6, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects |  | 3.42 | 1.29 |  |  |  | 127 | 0.16 | 0.16 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 15 ✓ “Draft motion to consolidate \| 3.42 \| 127 \| Vincent AI \| 0.16 \| (0.32)” |  |

*Why est_t5_5_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_6 — In Draft motion to consolidate, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_6_main | main | Table 6, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | 0.16 | 0.16 | mean_difference | Points (1-7 scale) | 0.33 |  |  |  |  | Participant | p. 15 ✓ “o1-preview \| 0.16 \| (0.33)” |  |

*Why est_t5_6_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_7 — In Draft motion to consolidate, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_7_main | main | Table 7, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects |  | 3.47 | 1.39 |  |  |  | 127 | 0.63* | 0.63 | mean_difference | Points (1-7 scale) | 0.32 |  |  | * |  | Participant | p. 15 ✓ “Draft motion to consolidate \| 3.47 \| 127 \| Vincent AI \| 0.63* \| (0.32)” |  |

*Why est_t5_7_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_8 — In Draft motion to consolidate, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_8_main | main | Table 7, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | 0.81** | 0.81 | mean_difference | Points (1-7 scale) | 0.33 |  |  | ** |  | Participant | p. 15 ✓ “o1-preview \| 0.81** \| (0.33)” |  |

*Why est_t5_8_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_9 — In Draft motion to consolidate, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_9_main | main | Table 8, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects |  | 3.42 | 0.84 |  |  |  | 126 | 0.33 | 0.33 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 16 ✓ “Draft motion to consolidate \| 3.42 \| 126 \| Vincent AI \| 0.33 \| (0.32)” |  |

*Why est_t5_9_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_10 — In Draft motion to consolidate, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_10_main | main | Table 8, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 126 | 0.16 | 0.16 | mean_difference | Points (1-7 scale) | 0.33 |  |  |  |  | Participant | p. 16 ✓ “o1-preview \| 0.16 \| (0.33)” |  |

*Why est_t5_10_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_11 — In Draft motion to consolidate, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_11_main | main | Table 9, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects |  | 3.4 | 1.57 |  |  |  | 127 | 0.35 | 0.35 | mean_difference | Points (1-7 scale) | 0.32 |  |  |  |  | Participant | p. 16 ✓ “Draft motion to consolidate \| 3.40 \| 127 \| Vincent AI \| 0.35 \| (0.32)” |  |

*Why est_t5_11_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_12 — In Draft motion to consolidate, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_12_main | main | Table 9, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | 0.82** | 0.82 | mean_difference | Points (1-7 scale) | 0.33 |  |  | ** |  | Participant | p. 16 ✓ “o1-preview \| 0.82** \| (0.33)” |  |

*Why est_t5_12_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_13 — In Draft motion to consolidate, Vincent AI versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_13_main | main | Table 10, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects |  | 0.64 | 0.27 |  |  |  | 127 | (/C0) 0.17*** | -0.17 | mean_difference | Share of allotted time | 0.03 |  |  | *** |  | Participant | p. 18 ✓ “Draft motion to consolidate \| 0.64 \| 127 \| Vincent AI \| (/C0) 0.17*** \| (0.03)” |  |

*Why est_t5_13_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_14 — In Draft motion to consolidate, o1-preview versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_14_main | main | Table 10, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | (/C0) 0.21*** | -0.21 | mean_difference | Share of allotted time | 0.05 |  |  | *** |  | Participant | p. 18 ✓ “o1-preview \| (/C0) 0.21*** \| (0.05)” |  |

*Why est_t5_14_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_15 — In Draft motion to consolidate, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_15_main | main | Table 12, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects |  | 35.18 | 24.05 |  |  |  | 127 | 17.16*** | 17.16 | mean_difference | Quality points per share of time | 3.21 |  |  | *** |  | Participant | p. 22 ✓ “Draft motion to consolidate \| 35.18 \| 127 \| Vincent AI \| 17.16*** \| (3.21)” |  |

*Why est_t5_15_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_16 — In Draft motion to consolidate, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t5_16_main | main | Table 12, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 127 | 32.11*** | 32.11 | mean_difference | Quality points per share of time | 9.92 |  |  | *** |  | Participant | p. 22 ✓ “o1-preview \| 32.11*** \| (9.92)” |  |

*Why est_t5_16_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t5_17 — In Draft motion to consolidate, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### est_t5_18 — In Draft motion to consolidate, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### est_t5_19 — In Draft motion to consolidate, o1-preview versus Vincent AI on Perceived helpfulness.

*No estimate mapped.*

### est_t6_1 — In Draft persuasive letter, Vincent AI versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_1_main | main | Table 4, col With participant FEs Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects |  | 3.91 | 1.86 |  |  |  | 630 | 0.28* | 0.28 | mean_difference | Points (1-7 scale) | 0.16 |  |  | * |  | Participant | p. 11 ✓ “Draft persuasive letter 3.91 630 Vincent AI 0.35 (0.34) 0.28* (0.16” |  |

*Why est_t6_1_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_2 — In Draft persuasive letter, o1-preview versus No AI on Mean quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_2_main | main | Table 4, col With participant FEs Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 630 | 1.28*** | 1.28 | mean_difference | Points (1-7 scale) | 0.3 |  |  | *** |  | Participant | p. 11 ✓ “o1-preview \| 1.28*** \| (0.30)” |  |

*Why est_t6_2_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_3 — In Draft persuasive letter, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_3_main | main | Table 5, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects |  | 3.44 | 1.89 |  |  |  | 126 | (/C0) 0.05 | -0.05 | mean_difference | Points (1-7 scale) | 0.15 |  |  |  |  | Participant | p. 14 ✓ “Draft persuasive letter \| 3.44 \| 126 \| Vincent AI \| (/C0) 0.05 \| (0.15)” |  |

*Why est_t6_3_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_4 — In Draft persuasive letter, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_4_main | main | Table 5, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 126 | 0.85*** | 0.85 | mean_difference | Points (1-7 scale) | 0.29 |  |  | *** |  | Participant | p. 14 ✓ “o1-preview \| 0.85*** \| (0.29)” |  |

*Why est_t6_4_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_5 — In Draft persuasive letter, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_5_main | main | Table 6, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects |  | 3.46 | 1.85 |  |  |  | 126 | 0.35 | 0.35 | mean_difference | Points (1-7 scale) | 0.33 |  |  |  |  | Participant | p. 15 ✓ “Draft persuasive letter \| 3.46 \| 126 \| Vincent AI \| 0.35 \| (0.33)” |  |

*Why est_t6_5_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_6 — In Draft persuasive letter, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_6_main | main | Table 6, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 126 | 1.38*** | 1.38 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 15 ✓ “o1-preview \| 1.38*** \| (0.33)” |  |

*Why est_t6_6_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_7 — In Draft persuasive letter, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_7_main | main | Table 7, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects |  | 4.0 | 1.99 |  |  |  | 126 | 0.18 | 0.18 | mean_difference | Points (1-7 scale) | 0.33 |  |  |  |  | Participant | p. 15 ✓ “Draft persuasive letter \| 4.00 \| 126 \| Vincent AI \| 0.18 \| (0.33)” |  |

*Why est_t6_7_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_8 — In Draft persuasive letter, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_8_main | main | Table 7, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 126 | 1.51*** | 1.51 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 15 ✓ “o1-preview \| 1.51*** \| (0.33)” |  |

*Why est_t6_8_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_9 — In Draft persuasive letter, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_9_main | main | Table 8, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects |  | 4.44 | 1.41 |  |  |  | 126 | 0.88*** | 0.88 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 16 ✓ “Draft persuasive letter \| 4.44 \| 126 \| Vincent AI \| 0.88*** \| (0.33)” |  |

*Why est_t6_9_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_10 — In Draft persuasive letter, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_10_main | main | Table 8, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 126 | 1.29*** | 1.29 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 16 ✓ “o1-preview \| 1.29*** \| (0.33)” |  |

*Why est_t6_10_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_11 — In Draft persuasive letter, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_11_main | main | Table 9, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects |  | 4.23 | 1.97 |  |  |  | 126 | 0.40 | 0.4 | mean_difference | Points (1-7 scale) | 0.33 |  |  |  |  | Participant | p. 16 ✓ “Draft persuasive letter \| 4.23 \| 126 \| Vincent AI \| 0.40 \| (0.33)” |  |

*Why est_t6_11_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_12 — In Draft persuasive letter, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_12_main | main | Table 9, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 126 | 1.75*** | 1.75 | mean_difference | Points (1-7 scale) | 0.33 |  |  | *** |  | Participant | p. 16 ✓ “o1-preview \| 1.75*** \| (0.33)” |  |

*Why est_t6_12_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_13 — In Draft persuasive letter, Vincent AI versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_13_main | main | Table 10, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects |  | 0.74 | 0.24 |  |  |  | 126 | (/C0) 0.17*** | -0.17 | mean_difference | Share of allotted time | 0.03 |  |  | *** |  | Participant | p. 18 ✓ “Draft persuasive letter \| 0.74 \| 126 \| Vincent AI \| (/C0) 0.17*** \| (0.03)” |  |

*Why est_t6_13_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_14 — In Draft persuasive letter, o1-preview versus No AI on Time spent.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_14_main | main | Table 10, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 126 | (/C0) 0.16*** | -0.16 | mean_difference | Share of allotted time | 0.05 |  |  | *** |  | Participant | p. 18 ✓ “o1-preview \| (/C0) 0.16*** \| (0.05)” |  |

*Why est_t6_14_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_15 — In Draft persuasive letter, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_15_main | main | Table 12, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects |  | 28.93 | 13.15 |  |  |  | 126 | 17.16*** | 17.16 | mean_difference | Quality points per share of time | 3.21 |  |  | *** |  | Participant | p. 22 ✓ “Draft persuasive letter \| 28.93 \| 126 \| Vincent AI \| 17.16*** \| (3.21)” |  |

*Why est_t6_15_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_16 — In Draft persuasive letter, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t6_16_main | main | Table 12, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects |  |  |  |  |  |  | 126 | 38.01*** | 38.01 | mean_difference | Quality points per share of time | 12.81 |  |  | *** |  | Participant | p. 22 ✓ “o1-preview \| 38.01*** \| (12.81)” |  |

*Why est_t6_16_main is the main estimate:* The authors state they rely on the fixed-effects estimates because they isolate the impact of AI assistance on legal work quality.

### est_t6_17 — In Draft persuasive letter, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### est_t6_18 — In Draft persuasive letter, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### est_t6_19 — In Draft persuasive letter, o1-preview versus Vincent AI on Perceived helpfulness.

*No estimate mapped.*

### est_surv_1 — In Post-experiment survey, o1-preview versus Vincent AI on Perceived quality impact.

*No estimate mapped.*

### est_surv_2 — In Post-experiment survey, o1-preview versus Vincent AI on Perceived speed impact.

*No estimate mapped.*

### est_surv_3 — In Post-experiment survey, o1-preview versus Vincent AI on Self-reported satisfaction.

*No estimate mapped.*

### est_surv_4 — In Post-experiment survey, o1-preview versus Vincent AI on Self-assessed improvement.

*No estimate mapped.*

### est_surv_5 — In Post-experiment survey, o1-preview versus Vincent AI on Intended future use.

*No estimate mapped.*

### est_surv_6 — In Post-experiment survey, o1-preview versus Vincent AI on Perceived helpfulness.

*No estimate mapped.*

### Estimands without a number

- est_t1_17: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t1_18: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t1_19: Figure 21 is a bar chart without exact numbers.
- est_t2_17: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t2_18: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t2_19: Figure 21 is a bar chart without exact numbers.
- est_t3_17: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t3_18: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t3_19: Figure 21 is a bar chart without exact numbers.
- est_t4_17: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t4_18: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t4_19: Figure 21 is a bar chart without exact numbers.
- est_t5_17: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t5_18: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t5_19: Figure 21 is a bar chart without exact numbers.
- est_t6_17: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t6_18: Figure 7 provides aggregate numbers but not statistical estimates matching this estimand structure.
- est_t6_19: Figure 21 is a bar chart without exact numbers.
- est_surv_1: Figure 20 is a bar chart without exact numbers.
- est_surv_2: Figure 20 is a bar chart without exact numbers.
- est_surv_3: Figure 20 is a bar chart without exact numbers.
- est_surv_4: Figure 20 is a bar chart without exact numbers.
- est_surv_5: Figure 20 is a bar chart without exact numbers.
- est_surv_6: Figure 20 is a bar chart without exact numbers.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, all: Baseline characteristics
- Table 2, W/o participant FEs column: Pooled estimates without fixed effects
- Table 3, W/o participant FEs column: Pooled estimates without fixed effects
- Table 4, W/o participant FEs column: Pooled estimates without fixed effects
- Table 5, % change column: Percentage change in accuracy
- Table 6, % change column: Percentage change in analysis
- Table 7, % change column: Percentage change in organization
- Table 8, % change column: Percentage change in clarity
- Table 9, % change column: Percentage change in professionalism
- Table 10, % change column: Percentage change in time spent
- Table 11, all: Estimates from Choi et al. 2024
- Table 12, % change column: Percentage change in productivity

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 7 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "within_person" (p. 7 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 10 |
| period_end_year | 2024 (p. 7 ✓) |
| period_end_month | 10 |
| sample_size | 137 (p. 7 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "no" (p. 31 ✓) |
| focus_topic | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Draft client email" |
| task_label | "writing" (p. 7 ✗) |
| soc_major_group | "23" (p. 7 ✗) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Draft legal memo" |
| task_label | "problem_solving_reasoning" (p. 7 ✗) |
| soc_major_group | "23" (p. 7 ✗) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Analysis of complaint" |
| task_label | "problem_solving_reasoning" (p. 7 ✗) |
| soc_major_group | "23" (p. 7 ✗) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Draft NDA" |
| task_label | "editing_feedback" (p. 7 ✗) |
| soc_major_group | "23" (p. 7 ✗) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Draft motion to consolidate" |
| task_label | "writing" (p. 7 ✗) |
| soc_major_group | "23" (p. 7 ✗) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Draft persuasive letter" |
| task_label | "persuasion_negotiation" (p. 7 ✓) |
| soc_major_group | "23" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Pooled legal tasks" |
| task_label | "other" [proposed: pooled tasks] (p. 8 ✓) |
| soc_major_group | "23" (p. 8 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "Post-experiment survey" |
| task_label | "other" [proposed: survey] (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "open_ended" (p. 25 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

8 task(s), 23 arm(s), 162 result row(s) (54 reference-arm rows, 162 marked main). Quotes found: 608/623.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Mean quality score | Full sample |  | reference | ✓ |  | 3.86 | 1.7 |  |  |  | Table 4, col With participant FEs Effect, row Draft client email \| Vincent AI |
| T1 | T1 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs Effect, row Draft client email \| Vincent AI |
| T1 | T2 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 0.56* | 0.29 | * | Table 4, col With participant FEs Effect, row Draft client email \| o1-preview |
| T1 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 3.25 | 1.71 |  |  |  | Table 5, col Effect, row Draft client email \| Vincent AI |
| T1 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0) 0.05 | 0.15 |  | Table 5, col Effect, row Draft client email \| Vincent AI |
| T1 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0) 0.21 | 0.29 |  | Table 5, col Effect, row Draft client email \| o1-preview |
| T1 | C |  | Analysis | Full sample |  | reference | ✓ |  | 3.64 | 1.62 |  |  |  | Table 6, col Effect, row Draft client email \| Vincent AI |
| T1 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.04 | 0.32 |  | Table 6, col Effect, row Draft client email \| Vincent AI |
| T1 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | (/C0) 0.02 | 0.32 |  | Table 6, col Effect, row Draft client email \| o1-preview |
| T1 | C |  | Organization | Full sample |  | reference | ✓ |  | 4.05 | 1.6 |  |  |  | Table 7, col Effect, row Draft client email \| Vincent AI |
| T1 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.08 | 0.32 |  | Table 7, col Effect, row Draft client email \| Vincent AI |
| T1 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.49 | 0.32 |  | Table 7, col Effect, row Draft client email \| o1-preview |
| T1 | C |  | Clarity | Full sample |  | reference | ✓ |  | 4.11 | 1.47 |  |  |  | Table 8, col Effect, row Draft client email \| Vincent AI |
| T1 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.58* | 0.32 | * | Table 8, col Effect, row Draft client email \| Vincent AI |
| T1 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 1.27*** | 0.32 | *** | Table 8, col Effect, row Draft client email \| o1-preview |
| T1 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 4.3 | 1.95 |  |  |  | Table 9, col Effect, row Draft client email \| Vincent AI |
| T1 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.36 | 0.32 |  | Table 9, col Effect, row Draft client email \| Vincent AI |
| T1 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 1.26*** | 0.32 | *** | Table 9, col Effect, row Draft client email \| o1-preview |
| T1 | C |  | Time spent | Full sample |  | reference | ✓ |  | 0.84 | 0.16 |  |  |  | Table 10, col Effect, row Draft client email \| Vincent AI |
| T1 | T1 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.17*** | 0.03 | *** | Table 10, col Effect, row Draft client email \| Vincent AI |
| T1 | T2 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.05 | 0.06 |  | Table 10, col Effect, row Draft client email \| o1-preview |
| T1 | C |  | Productivity | Full sample |  | reference | ✓ |  | 23.57 | 10.7 |  |  |  | Table 12, col Effect, row Draft client email \| Vincent AI |
| T1 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft client email \| Vincent AI |
| T1 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 4.97 | 6.5 |  | Table 12, col Effect, row Draft client email \| o1-preview |
| T2 | C |  | Mean quality score | Full sample |  | reference | ✓ |  | 3.46 | 1.41 |  |  |  | Table 4, col With participant FEs Effect, row Draft legal memo \| Vincent AI |
| T2 | T1 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 0.23 | 0.23 |  | Table 4, col With participant FEs Effect, row Draft legal memo \| Vincent AI |
| T2 | T2 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 0.10 | 0.28 |  | Table 4, col With participant FEs Effect, row Draft legal memo \| o1-preview |
| T2 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 3.02 | 1.2 |  |  |  | Table 5, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.09 | 0.32 |  | Table 5, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0) 0.67** | 0.33 | ** | Table 5, col Effect, row Draft legal memo \| o1-preview |
| T2 | C |  | Analysis | Full sample |  | reference | ✓ |  | 3.16 | 1.13 |  |  |  | Table 6, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | (/C0) 0.24 | 0.33 |  | Table 6, col Effect, row Draft legal memo \| o1-preview |
| T2 | C |  | Organization | Full sample |  | reference | ✓ |  | 4.14 | 1.57 |  |  |  | Table 7, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | (/C0) 0.07 | 0.32 |  | Table 7, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.19 | 0.33 |  | Table 7, col Effect, row Draft legal memo \| o1-preview |
| T2 | C |  | Clarity | Full sample |  | reference | ✓ |  | 3.35 | 1.33 |  |  |  | Table 8, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.55* | 0.32 | * | Table 8, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect, row Draft legal memo \| o1-preview |
| T2 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 3.63 | 1.56 |  |  |  | Table 9, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.44 | 0.32 |  | Table 9, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.68** | 0.33 | ** | Table 9, col Effect, row Draft legal memo \| o1-preview |
| T2 | C |  | Time spent | Full sample |  | reference | ✓ |  | 0.76 | 0.19 |  |  |  | Table 10, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T1 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.18*** | 0.05 | *** | Table 10, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T2 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.20*** | 0.06 | *** | Table 10, col Effect, row Draft legal memo \| o1-preview |
| T2 | C |  | Productivity | Full sample |  | reference | ✓ |  | 24.08 | 10.02 |  |  |  | Table 12, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 19.27*** | 6.0 | *** | Table 12, col Effect, row Draft legal memo \| Vincent AI |
| T2 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 25.86*** | 7.23 | *** | Table 12, col Effect, row Draft legal memo \| o1-preview |
| T3 | C |  | Mean quality score | Full sample |  | reference | ✓ |  | 4.88 | 1.32 |  |  |  | Table 4, col With participant FEs Effect, row Analysis of complaint \| Vincent AI |
| T3 | T1 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 1.00*** | 0.33 | *** | Table 4, col With participant FEs Effect, row Analysis of complaint \| Vincent AI |
| T3 | T2 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 0.94*** | 0.3 | *** | Table 4, col With participant FEs Effect, row Analysis of complaint \| o1-preview |
| T3 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 5.1 | 1.26 |  |  |  | Table 5, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.95*** | 0.33 | *** | Table 5, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.98*** | 0.33 | *** | Table 5, col Effect, row Analysis of complaint \| o1-preview |
| T3 | C |  | Analysis | Full sample |  | reference | ✓ |  | 4.62 | 1.39 |  |  |  | Table 6, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 1.02*** | 0.33 | *** | Table 6, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.97*** | 0.33 | *** | Table 6, col Effect, row Analysis of complaint \| o1-preview |
| T3 | C |  | Organization | Full sample |  | reference | ✓ |  | 4.8 | 1.26 |  |  |  | Table 7, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | 1.16*** | 0.33 | *** | Table 7, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 1.05*** | 0.33 | *** | Table 7, col Effect, row Analysis of complaint \| o1-preview |
| T3 | C |  | Clarity | Full sample |  | reference | ✓ |  | 5.05 | 1.15 |  |  |  | Table 8, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.84** | 0.33 | ** | Table 8, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.71** | 0.33 | ** | Table 8, col Effect, row Analysis of complaint \| o1-preview |
| T3 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 4.83 | 1.52 |  |  |  | Table 9, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 1.41*** | 0.33 | *** | Table 9, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 1.40*** | 0.33 | *** | Table 9, col Effect, row Analysis of complaint \| o1-preview |
| T3 | C |  | Time spent | Full sample |  | reference | ✓ |  | 0.89 | 0.14 |  |  |  | Table 10, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T1 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.25*** | 0.05 | *** | Table 10, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T2 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.22*** | 0.05 | *** | Table 10, col Effect, row Analysis of complaint \| o1-preview |
| T3 | C |  | Productivity | Full sample |  | reference | ✓ |  | 28.55 | 9.63 |  |  |  | Table 12, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 26.08*** | 8.8 | *** | Table 12, col Effect, row Analysis of complaint \| Vincent AI |
| T3 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 22.07*** | 6.35 | *** | Table 12, col Effect, row Analysis of complaint \| o1-preview |
| T4 | C |  | Mean quality score | Full sample |  | reference | ✓ |  | 5.28 | 0.88 |  |  |  | Table 4, col With participant FEs Effect, row Draft NDA \| Vincent AI |
| T4 | T1 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | (/C0) 0.43 | 0.3 |  | Table 4, col With participant FEs Effect, row Draft NDA \| Vincent AI |
| T4 | T2 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | (/C0) 0.08 | 0.29 |  | Table 4, col With participant FEs Effect, row Draft NDA \| o1-preview |
| T4 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 5.7 | 0.8 |  |  |  | Table 5, col Effect, row Draft NDA \| Vincent AI |
| T4 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0) 0.60* | 0.33 | * | Table 5, col Effect, row Draft NDA \| Vincent AI |
| T4 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0) 0.05 | 0.32 |  | Table 5, col Effect, row Draft NDA \| o1-preview |
| T4 | C |  | Analysis | Full sample |  | reference | ✓ |  | 4.93 | 0.91 |  |  |  | Table 6, col Effect, row Draft NDA \| Vincent AI |
| T4 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | (/C0) 0.66** | 0.33 | ** | Table 6, col Effect, row Draft NDA \| Vincent AI |
| T4 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | (/C0) 0.02 | 0.32 |  | Table 6, col Effect, row Draft NDA \| o1-preview |
| T4 | C |  | Organization | Full sample |  | reference | ✓ |  | 5.05 | 0.79 |  |  |  | Table 7, col Effect, row Draft NDA \| Vincent AI |
| T4 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | (/C0) 0.49 | 0.33 |  | Table 7, col Effect, row Draft NDA \| Vincent AI |
| T4 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | (/C0) 0.11 | 0.32 |  | Table 7, col Effect, row Draft NDA \| o1-preview |
| T4 | C |  | Clarity | Full sample |  | reference | ✓ |  | 5.14 | 0.77 |  |  |  | Table 8, col Effect, row Draft NDA \| Vincent AI |
| T4 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | (/C0) 0.46 | 0.33 |  | Table 8, col Effect, row Draft NDA \| Vincent AI |
| T4 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | (/C0) 0.07 | 0.32 |  | Table 8, col Effect, row Draft NDA \| o1-preview |
| T4 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 5.58 | 0.91 |  |  |  | Table 9, col Effect, row Draft NDA \| Vincent AI |
| T4 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | (/C0) 0.33 | 0.33 |  | Table 9, col Effect, row Draft NDA \| Vincent AI |
| T4 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | (/C0) 0.18 | 0.32 |  | Table 9, col Effect, row Draft NDA \| o1-preview |
| T4 | C |  | Time spent | Full sample |  | reference | ✓ |  | 0.54 | 0.25 |  |  |  | Table 10, col Effect, row Draft NDA \| Vincent AI |
| T4 | T1 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.06 | 0.06 |  | Table 10, col Effect, row Draft NDA \| Vincent AI |
| T4 | T2 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.02 | 0.05 |  | Table 10, col Effect, row Draft NDA \| o1-preview |
| T4 | C |  | Productivity | Full sample |  | reference | ✓ |  | 67.12 | 50.93 |  |  |  | Table 12, col Effect, row Draft NDA \| Vincent AI |
| T4 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 15.72 | 13.45 |  | Table 12, col Effect, row Draft NDA \| Vincent AI |
| T4 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 3.24 | 10.53 |  | Table 12, col Effect, row Draft NDA \| o1-preview |
| T5 | C |  | Mean quality score | Full sample |  | reference | ✓ |  | 3.5 | 1.3 |  |  |  | Table 4, col With participant FEs Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T1 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T2 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 0.41 | 0.27 |  | Table 4, col With participant FEs Effect, row Draft motion to consolidate \| o1-preview |
| T5 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 3.78 | 1.33 |  |  |  | Table 5, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0) 0.05 | 0.15 |  | Table 5, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0) 0.27 | 0.3 |  | Table 5, col Effect, row Draft motion to consolidate \| o1-preview |
| T5 | C |  | Analysis | Full sample |  | reference | ✓ |  | 3.42 | 1.29 |  |  |  | Table 6, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 6, col Effect, row Draft motion to consolidate \| o1-preview |
| T5 | C |  | Organization | Full sample |  | reference | ✓ |  | 3.47 | 1.39 |  |  |  | Table 7, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.63* | 0.32 | * | Table 7, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.81** | 0.33 | ** | Table 7, col Effect, row Draft motion to consolidate \| o1-preview |
| T5 | C |  | Clarity | Full sample |  | reference | ✓ |  | 3.42 | 0.84 |  |  |  | Table 8, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.33 | 0.32 |  | Table 8, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect, row Draft motion to consolidate \| o1-preview |
| T5 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 3.4 | 1.57 |  |  |  | Table 9, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.35 | 0.32 |  | Table 9, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.82** | 0.33 | ** | Table 9, col Effect, row Draft motion to consolidate \| o1-preview |
| T5 | C |  | Time spent | Full sample |  | reference | ✓ |  | 0.64 | 0.27 |  |  |  | Table 10, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T1 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.17*** | 0.03 | *** | Table 10, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T2 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.21*** | 0.05 | *** | Table 10, col Effect, row Draft motion to consolidate \| o1-preview |
| T5 | C |  | Productivity | Full sample |  | reference | ✓ |  | 35.18 | 24.05 |  |  |  | Table 12, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft motion to consolidate \| Vincent AI |
| T5 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 32.11*** | 9.92 | *** | Table 12, col Effect, row Draft motion to consolidate \| o1-preview |
| T6 | C |  | Mean quality score | Full sample |  | reference | ✓ |  | 3.91 | 1.86 |  |  |  | Table 4, col With participant FEs Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T1 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T2 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 1.28*** | 0.3 | *** | Table 4, col With participant FEs Effect, row Draft persuasive letter \| o1-preview |
| T6 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 3.44 | 1.89 |  |  |  | Table 5, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0) 0.05 | 0.15 |  | Table 5, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.85*** | 0.29 | *** | Table 5, col Effect, row Draft persuasive letter \| o1-preview |
| T6 | C |  | Analysis | Full sample |  | reference | ✓ |  | 3.46 | 1.85 |  |  |  | Table 6, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.35 | 0.33 |  | Table 6, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 1.38*** | 0.33 | *** | Table 6, col Effect, row Draft persuasive letter \| o1-preview |
| T6 | C |  | Organization | Full sample |  | reference | ✓ |  | 4.0 | 1.99 |  |  |  | Table 7, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.18 | 0.33 |  | Table 7, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 1.51*** | 0.33 | *** | Table 7, col Effect, row Draft persuasive letter \| o1-preview |
| T6 | C |  | Clarity | Full sample |  | reference | ✓ |  | 4.44 | 1.41 |  |  |  | Table 8, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.88*** | 0.33 | *** | Table 8, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 1.29*** | 0.33 | *** | Table 8, col Effect, row Draft persuasive letter \| o1-preview |
| T6 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 4.23 | 1.97 |  |  |  | Table 9, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.40 | 0.33 |  | Table 9, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 1.75*** | 0.33 | *** | Table 9, col Effect, row Draft persuasive letter \| o1-preview |
| T6 | C |  | Time spent | Full sample |  | reference | ✓ |  | 0.74 | 0.24 |  |  |  | Table 10, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T1 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.17*** | 0.03 | *** | Table 10, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T2 | C | Time spent | Full sample |  | main | ✓ |  |  |  | (/C0) 0.16*** | 0.05 | *** | Table 10, col Effect, row Draft persuasive letter \| o1-preview |
| T6 | C |  | Productivity | Full sample |  | reference | ✓ |  | 28.93 | 13.15 |  |  |  | Table 12, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft persuasive letter \| Vincent AI |
| T6 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 38.01*** | 12.81 | *** | Table 12, col Effect, row Draft persuasive letter \| o1-preview |
| T7 | C |  | Mean quality score | Full sample |  | reference | ✓ |  | 4.14 | 1.6 |  |  |  | Table 2, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 0.27*** | 0.1 | *** | Table 2, col With participant FEs Effect, row Vincent AI |
| T7 | T2 | C | Mean quality score | Full sample |  | main | ✓ |  |  |  | 0.53*** | 0.09 | *** | Table 2, col With participant FEs Effect, row o1-preview |
| T7 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 4.03 | 1.71 |  |  |  | Table 3, col With participant FEs Effect, row Accuracy \| Vincent AI |
| T7 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.03 | 0.11 |  | Table 3, col With participant FEs Effect, row Accuracy \| Vincent AI |
| T7 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.10 | 0.12 |  | Table 3, col With participant FEs Effect, row Accuracy \| o1-preview |
| T7 | C |  | Analysis | Full sample |  | reference | ✓ |  | 3.87 | 1.53 |  |  |  | Table 3, col With participant FEs Effect, row Analysis \| Vincent AI |
| T7 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.17 | 0.11 |  | Table 3, col With participant FEs Effect, row Analysis \| Vincent AI |
| T7 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.36 ∗∗∗ | 0.11 | ∗∗∗ | Table 3, col With participant FEs Effect, row Analysis \| o1-preview |
| T7 | C |  | Organization | Full sample |  | reference | ✓ |  | 4.25 | 1.55 |  |  |  | Table 3, col With participant FEs Effect, row Organization \| Vincent AI |
| T7 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.25 ∗ | 0.13 | ∗ | Table 3, col With participant FEs Effect, row Organization \| Vincent AI |
| T7 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.63 ∗∗∗ | 0.12 | ∗∗∗ | Table 3, col With participant FEs Effect, row Organization \| o1-preview |
| T7 | C |  | Clarity | Full sample |  | reference | ✓ |  | 4.24 | 1.37 |  |  |  | Table 3, col With participant FEs Effect, row Clarity \| Vincent AI |
| T7 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.47 ∗∗∗ | 0.1 | ∗∗∗ | Table 3, col With participant FEs Effect, row Clarity \| Vincent AI |
| T7 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.61 ∗∗∗ | 0.1 | ∗∗∗ | Table 3, col With participant FEs Effect, row Clarity \| o1-preview |
| T7 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 4.32 | 1.76 |  |  |  | Table 3, col With participant FEs Effect, row Professionalism \| Vincent AI |
| T7 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.43 ∗∗∗ | 0.14 | ∗∗∗ | Table 3, col With participant FEs Effect, row Professionalism \| Vincent AI |
| T7 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.95 ∗∗∗ | 0.13 | ∗∗∗ | Table 3, col With participant FEs Effect, row Professionalism \| o1-preview |

### Checks: 175 failing, 256 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Draft an email for a client explaining legal precedents in plain language."
- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "Draft an email for a client explaining legal precedents in plain language."
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 7): "legal precedents"
- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Draft a legal memo for a partner involving a complex contract-interpretation issue."
- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "Draft a legal memo for a partner involving a complex contract-interpretation issue."
- **fail** `tasks[1].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "Draft a legal memo for a partner involving a complex contract-interpretation issue."
- **fail** `tasks[2].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Analyze a complaint and draft a written analysis evaluating elements of the claim."
- **fail** `tasks[2].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "Analyze a complaint and draft a written analysis evaluating elements of the claim."
- **fail** `tasks[2].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "Analyze a complaint and draft a written analysis evaluating elements of the claim."
- **fail** `tasks[3].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Draft a nondisclosure agreement (NDA) for a client by adapting a template document."
- **fail** `tasks[3].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "Draft a nondisclosure agreement (NDA) for a client by adapting a template document."
- **fail** `tasks[3].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "Draft a nondisclosure agreement (NDA) for a client by adapting a template document."
- **fail** `tasks[4].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Draft a motion to consolidate presenting an argument meeting a court's formal requirements."
- **fail** `tasks[4].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "Draft a motion to consolidate presenting an argument meeting a court's formal requirements."
- **fail** `tasks[4].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "Draft a motion to consolidate presenting an argument meeting a court's formal requirements."
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 1.7 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 1.71 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 1.62 does not appear in its quote
- **fail** `tasks[0].results[9].stats:sd` number_not_in_quote: sd = 1.6 does not appear in its quote
- **fail** `tasks[0].results[12].stats:sd` number_not_in_quote: sd = 1.47 does not appear in its quote
- **fail** `tasks[0].results[15].stats:sd` number_not_in_quote: sd = 1.95 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 0.16 does not appear in its quote
- **fail** `tasks[0].results[21].stats:sd` number_not_in_quote: sd = 10.7 does not appear in its quote
- **fail** `tasks[1].results[0].stats:sd` number_not_in_quote: sd = 1.41 does not appear in its quote
- **fail** `tasks[1].results[3].stats:sd` number_not_in_quote: sd = 1.2 does not appear in its quote
- **fail** `tasks[1].results[6].stats:sd` number_not_in_quote: sd = 1.13 does not appear in its quote
- **fail** `tasks[1].results[9].stats:sd` number_not_in_quote: sd = 1.57 does not appear in its quote
- **fail** `tasks[1].results[12].stats:sd` number_not_in_quote: sd = 1.33 does not appear in its quote
- **fail** `tasks[1].results[15].stats:sd` number_not_in_quote: sd = 1.56 does not appear in its quote
- **fail** `tasks[1].results[18].stats:sd` number_not_in_quote: sd = 0.19 does not appear in its quote
- **fail** `tasks[1].results[21].stats:sd` number_not_in_quote: sd = 10.02 does not appear in its quote
- **fail** `tasks[2].results[0].stats:sd` number_not_in_quote: sd = 1.32 does not appear in its quote
- **fail** `tasks[2].results[3].stats:sd` number_not_in_quote: sd = 1.26 does not appear in its quote
- **fail** `tasks[2].results[6].stats:sd` number_not_in_quote: sd = 1.39 does not appear in its quote
- **fail** `tasks[2].results[9].stats:sd` number_not_in_quote: sd = 1.26 does not appear in its quote
- **fail** `tasks[2].results[12].stats:sd` number_not_in_quote: sd = 1.15 does not appear in its quote
- **fail** `tasks[2].results[15].stats:sd` number_not_in_quote: sd = 1.52 does not appear in its quote
- **fail** `tasks[2].results[18].stats:sd` number_not_in_quote: sd = 0.14 does not appear in its quote
- **fail** `tasks[2].results[21].stats:sd` number_not_in_quote: sd = 9.63 does not appear in its quote
- **fail** `tasks[3].results[0].stats:sd` number_not_in_quote: sd = 0.88 does not appear in its quote
- **fail** `tasks[3].results[3].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[3].results[6].stats:sd` number_not_in_quote: sd = 0.91 does not appear in its quote
- **fail** `tasks[3].results[9].stats:sd` number_not_in_quote: sd = 0.79 does not appear in its quote
- **fail** `tasks[3].results[12].stats:sd` number_not_in_quote: sd = 0.77 does not appear in its quote
- **fail** `tasks[3].results[15].stats:sd` number_not_in_quote: sd = 0.91 does not appear in its quote
- **fail** `tasks[3].results[18].stats:sd` number_not_in_quote: sd = 0.25 does not appear in its quote
- **fail** `tasks[3].results[21].stats:sd` number_not_in_quote: sd = 50.93 does not appear in its quote
- **fail** `tasks[4].results[0].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[4].results[3].stats:sd` number_not_in_quote: sd = 1.33 does not appear in its quote
- **fail** `tasks[4].results[6].stats:sd` number_not_in_quote: sd = 1.29 does not appear in its quote
- **fail** `tasks[4].results[9].stats:sd` number_not_in_quote: sd = 1.39 does not appear in its quote
- **fail** `tasks[4].results[12].stats:sd` number_not_in_quote: sd = 0.84 does not appear in its quote
- **fail** `tasks[4].results[15].stats:sd` number_not_in_quote: sd = 1.57 does not appear in its quote
- **fail** `tasks[4].results[18].stats:sd` number_not_in_quote: sd = 0.27 does not appear in its quote
- **fail** `tasks[4].results[21].stats:sd` number_not_in_quote: sd = 24.05 does not appear in its quote
- **fail** `tasks[5].results[0].stats:sd` number_not_in_quote: sd = 1.86 does not appear in its quote
- **fail** `tasks[5].results[3].stats:sd` number_not_in_quote: sd = 1.89 does not appear in its quote
- **fail** `tasks[5].results[6].stats:sd` number_not_in_quote: sd = 1.85 does not appear in its quote
- **fail** `tasks[5].results[9].stats:sd` number_not_in_quote: sd = 1.99 does not appear in its quote
- **fail** `tasks[5].results[12].stats:sd` number_not_in_quote: sd = 1.41 does not appear in its quote
- **fail** `tasks[5].results[15].stats:sd` number_not_in_quote: sd = 1.97 does not appear in its quote
- **fail** `tasks[5].results[18].stats:sd` number_not_in_quote: sd = 0.24 does not appear in its quote
- **fail** `tasks[5].results[21].stats:sd` number_not_in_quote: sd = 13.15 does not appear in its quote
- **fail** `tasks[6].results[0].stats:mean` number_not_in_quote: mean = 4.14 does not appear in its quote
- **fail** `tasks[6].results[0].stats:sd` number_not_in_quote: sd = 1.6 does not appear in its quote
- **fail** `tasks[6].results[3].stats:sd` number_not_in_quote: sd = 1.71 does not appear in its quote
- **fail** `tasks[6].results[6].stats:sd` number_not_in_quote: sd = 1.53 does not appear in its quote
- **fail** `tasks[6].results[9].stats:sd` number_not_in_quote: sd = 1.55 does not appear in its quote
- **fail** `tasks[6].results[12].stats:sd` number_not_in_quote: sd = 1.37 does not appear in its quote
- **fail** `tasks[6].results[15].stats:sd` number_not_in_quote: sd = 1.76 does not appear in its quote
- **fail** `estimates[est_pool_4_main]` source_cell_mismatch: effect 0.1 is not printed in the cited cell “0.03” (Table 3, row “Accuracy”, column “With participant FEs Effect”)
- **fail** `estimates[est_pool_6_main]` source_cell_mismatch: effect 0.36 is not printed in the cited cell “0.17” (Table 3, row “Analysis”, column “With participant FEs Effect”)
- **fail** `estimates[est_pool_8_main]` source_cell_mismatch: effect 0.63 is not printed in the cited cell “0.25 ∗” (Table 3, row “Organization”, column “With participant FEs Effect”)
- **fail** `estimates[est_pool_10_main]` source_cell_mismatch: effect 0.61 is not printed in the cited cell “0.47 ∗∗∗” (Table 3, row “Clarity”, column “With participant FEs Effect”)
- **fail** `estimates[est_pool_12_main]` source_cell_mismatch: effect 0.95 is not printed in the cited cell “0.43 ∗∗∗” (Table 3, row “Professionalism”, column “With participant FEs Effect”)
- **fail** `estimates[est_t1_2_main]` source_cell_mismatch: effect 0.56 is not printed in the cited cell “0.28*” (Table 4, row “Draft client email”, column “With participant FEs Effect”)
- **fail** `estimates[est_t1_4_main]` source_cell_mismatch: effect -0.21 is not printed in the cited cell “(/C0) 0.05” (Table 5, row “Draft client email”, column “Effect”)
- **fail** `estimates[est_t1_6_main]` source_cell_mismatch: effect -0.02 is not printed in the cited cell “0.04” (Table 6, row “Draft client email”, column “Effect”)
- **fail** `estimates[est_t1_8_main]` source_cell_mismatch: effect 0.49 is not printed in the cited cell “0.08” (Table 7, row “Draft client email”, column “Effect”)
- **fail** `estimates[est_t1_10_main]` source_cell_mismatch: effect 1.27 is not printed in the cited cell “0.58*” (Table 8, row “Draft client email”, column “Effect”)
- **fail** `estimates[est_t1_12_main]` source_cell_mismatch: effect 1.26 is not printed in the cited cell “0.36” (Table 9, row “Draft client email”, column “Effect”)
- **fail** `estimates[est_t1_14_main]` source_cell_mismatch: effect -0.05 is not printed in the cited cell “(/C0) 0.17***” (Table 10, row “Draft client email”, column “Effect”)
- **fail** `estimates[est_t1_16_main]` source_cell_mismatch: effect 4.97 is not printed in the cited cell “17.16***” (Table 12, row “Draft client email”, column “Effect”)
- **fail** `estimates[est_t2_2_main]` source_cell_mismatch: effect 0.1 is not printed in the cited cell “0.23” (Table 4, row “Draft legal memo”, column “With participant FEs Effect”)
- **fail** `estimates[est_t2_4_main]` source_cell_mismatch: effect -0.67 is not printed in the cited cell “0.09” (Table 5, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[est_t2_6_main]` source_cell_mismatch: effect -0.24 is not printed in the cited cell “0.16” (Table 6, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[est_t2_8_main]` source_cell_mismatch: effect 0.19 is not printed in the cited cell “(/C0) 0.07” (Table 7, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[est_t2_10_main]` source_cell_mismatch: effect 0.16 is not printed in the cited cell “0.55*” (Table 8, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[est_t2_12_main]` source_cell_mismatch: effect 0.68 is not printed in the cited cell “0.44” (Table 9, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[est_t2_14_main]` source_cell_mismatch: effect -0.2 is not printed in the cited cell “(/C0) 0.18***” (Table 10, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[est_t2_16_main]` source_cell_mismatch: effect 25.86 is not printed in the cited cell “19.27***” (Table 12, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[est_t3_2_main]` source_cell_mismatch: effect 0.94 is not printed in the cited cell “1.00***” (Table 4, row “Analysis of complaint”, column “With participant FEs Effect”)
- **fail** `estimates[est_t3_4_main]` source_cell_mismatch: effect 0.98 is not printed in the cited cell “0.95***” (Table 5, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[est_t3_6_main]` source_cell_mismatch: effect 0.97 is not printed in the cited cell “1.02***” (Table 6, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[est_t3_8_main]` source_cell_mismatch: effect 1.05 is not printed in the cited cell “1.16***” (Table 7, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[est_t3_10_main]` source_cell_mismatch: effect 0.71 is not printed in the cited cell “0.84**” (Table 8, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[est_t3_12_main]` source_cell_mismatch: effect 1.4 is not printed in the cited cell “1.41***” (Table 9, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[est_t3_14_main]` source_cell_mismatch: effect -0.22 is not printed in the cited cell “(/C0) 0.25***” (Table 10, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[est_t3_16_main]` source_cell_mismatch: effect 22.07 is not printed in the cited cell “26.08***” (Table 12, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[est_t4_2_main]` source_cell_mismatch: effect -0.08 is not printed in the cited cell “(/C0) 0.43” (Table 4, row “Draft NDA”, column “With participant FEs Effect”)
- **fail** `estimates[est_t4_4_main]` source_cell_mismatch: effect -0.05 is not printed in the cited cell “(/C0) 0.60*” (Table 5, row “Draft NDA”, column “Effect”)
- **fail** `estimates[est_t4_6_main]` source_cell_mismatch: effect -0.02 is not printed in the cited cell “(/C0) 0.66**” (Table 6, row “Draft NDA”, column “Effect”)
- **fail** `estimates[est_t4_8_main]` source_cell_mismatch: effect -0.11 is not printed in the cited cell “(/C0) 0.49” (Table 7, row “Draft NDA”, column “Effect”)
- **fail** `estimates[est_t4_10_main]` source_cell_mismatch: effect -0.07 is not printed in the cited cell “(/C0) 0.46” (Table 8, row “Draft NDA”, column “Effect”)
- **fail** `estimates[est_t4_12_main]` source_cell_mismatch: effect -0.18 is not printed in the cited cell “(/C0) 0.33” (Table 9, row “Draft NDA”, column “Effect”)
- **fail** `estimates[est_t4_14_main]` source_cell_mismatch: effect -0.02 is not printed in the cited cell “(/C0) 0.06” (Table 10, row “Draft NDA”, column “Effect”)
- **fail** `estimates[est_t4_16_main]` source_cell_mismatch: effect 3.24 is not printed in the cited cell “15.72” (Table 12, row “Draft NDA”, column “Effect”)
- **fail** `estimates[est_t5_2_main]` source_cell_mismatch: effect 0.41 is not printed in the cited cell “0.28*” (Table 4, row “Draft motion to consolidate”, column “With participant FEs Effect”)
- **fail** `estimates[est_t5_4_main]` source_cell_mismatch: effect -0.27 is not printed in the cited cell “(/C0) 0.05” (Table 5, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[est_t5_8_main]` source_cell_mismatch: effect 0.81 is not printed in the cited cell “0.63*” (Table 7, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[est_t5_10_main]` source_cell_mismatch: effect 0.16 is not printed in the cited cell “0.33” (Table 8, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[est_t5_12_main]` source_cell_mismatch: effect 0.82 is not printed in the cited cell “0.35” (Table 9, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[est_t5_14_main]` source_cell_mismatch: effect -0.21 is not printed in the cited cell “(/C0) 0.17***” (Table 10, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[est_t5_16_main]` source_cell_mismatch: effect 32.11 is not printed in the cited cell “17.16***” (Table 12, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[est_t6_2_main]` source_cell_mismatch: effect 1.28 is not printed in the cited cell “0.28*” (Table 4, row “Draft persuasive letter”, column “With participant FEs Effect”)
- **fail** `estimates[est_t6_4_main]` source_cell_mismatch: effect 0.85 is not printed in the cited cell “(/C0) 0.05” (Table 5, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[est_t6_6_main]` source_cell_mismatch: effect 1.38 is not printed in the cited cell “0.35” (Table 6, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[est_t6_8_main]` source_cell_mismatch: effect 1.51 is not printed in the cited cell “0.18” (Table 7, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[est_t6_10_main]` source_cell_mismatch: effect 1.29 is not printed in the cited cell “0.88***” (Table 8, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[est_t6_12_main]` source_cell_mismatch: effect 1.75 is not printed in the cited cell “0.40” (Table 9, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[est_t6_14_main]` source_cell_mismatch: effect -0.16 is not printed in the cited cell “(/C0) 0.17***” (Table 10, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[est_t6_16_main]` source_cell_mismatch: effect 38.01 is not printed in the cited cell “17.16***” (Table 12, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[est_pool_3_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 0, column 6): est_pool_3_main, est_pool_4_main
- **fail** `estimates[est_pool_5_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 2, column 6): est_pool_5_main, est_pool_6_main
- **fail** `estimates[est_pool_7_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 4, column 6): est_pool_7_main, est_pool_8_main
- **fail** `estimates[est_pool_9_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 6, column 6): est_pool_9_main, est_pool_10_main
- **fail** `estimates[est_pool_11_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 8, column 6): est_pool_11_main, est_pool_12_main
- **fail** `estimates[est_t1_1_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 0, column 6): est_t1_1_main, est_t1_2_main
- **fail** `estimates[est_t1_3_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 0, column 4): est_t1_3_main, est_t1_4_main
- **fail** `estimates[est_t1_5_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 0, column 4): est_t1_5_main, est_t1_6_main
- **fail** `estimates[est_t1_7_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 0, column 4): est_t1_7_main, est_t1_8_main
- **fail** `estimates[est_t1_9_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 0, column 4): est_t1_9_main, est_t1_10_main
- **fail** `estimates[est_t1_11_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 0, column 4): est_t1_11_main, est_t1_12_main
- **fail** `estimates[est_t1_13_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 0, column 4): est_t1_13_main, est_t1_14_main
- **fail** `estimates[est_t1_15_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 0, column 4): est_t1_15_main, est_t1_16_main
- **fail** `estimates[est_t2_1_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 2, column 6): est_t2_1_main, est_t2_2_main
- **fail** `estimates[est_t2_3_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 2, column 4): est_t2_3_main, est_t2_4_main
- **fail** `estimates[est_t2_5_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 4): est_t2_5_main, est_t2_6_main
- **fail** `estimates[est_t2_7_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 2, column 4): est_t2_7_main, est_t2_8_main
- **fail** `estimates[est_t2_9_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 2, column 4): est_t2_9_main, est_t2_10_main
- **fail** `estimates[est_t2_11_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 2, column 4): est_t2_11_main, est_t2_12_main
- **fail** `estimates[est_t2_13_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 2, column 4): est_t2_13_main, est_t2_14_main
- **fail** `estimates[est_t2_15_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 2, column 4): est_t2_15_main, est_t2_16_main
- **fail** `estimates[est_t3_1_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 4, column 6): est_t3_1_main, est_t3_2_main
- **fail** `estimates[est_t3_3_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 4, column 4): est_t3_3_main, est_t3_4_main
- **fail** `estimates[est_t3_5_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 4, column 4): est_t3_5_main, est_t3_6_main
- **fail** `estimates[est_t3_7_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 4, column 4): est_t3_7_main, est_t3_8_main
- **fail** `estimates[est_t3_9_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 4, column 4): est_t3_9_main, est_t3_10_main
- **fail** `estimates[est_t3_11_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 4, column 4): est_t3_11_main, est_t3_12_main
- **fail** `estimates[est_t3_13_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 4, column 4): est_t3_13_main, est_t3_14_main
- **fail** `estimates[est_t3_15_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 4, column 4): est_t3_15_main, est_t3_16_main
- **fail** `estimates[est_t4_1_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 6, column 6): est_t4_1_main, est_t4_2_main
- **fail** `estimates[est_t4_3_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 6, column 4): est_t4_3_main, est_t4_4_main
- **fail** `estimates[est_t4_5_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 6, column 4): est_t4_5_main, est_t4_6_main
- **fail** `estimates[est_t4_7_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 6, column 4): est_t4_7_main, est_t4_8_main
- **fail** `estimates[est_t4_9_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 6, column 4): est_t4_9_main, est_t4_10_main
- **fail** `estimates[est_t4_11_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 6, column 4): est_t4_11_main, est_t4_12_main
- **fail** `estimates[est_t4_13_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 6, column 4): est_t4_13_main, est_t4_14_main
- **fail** `estimates[est_t4_15_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 6, column 4): est_t4_15_main, est_t4_16_main
- **fail** `estimates[est_t5_1_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 8, column 6): est_t5_1_main, est_t5_2_main
- **fail** `estimates[est_t5_3_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 8, column 4): est_t5_3_main, est_t5_4_main
- **fail** `estimates[est_t5_5_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 8, column 4): est_t5_5_main, est_t5_6_main
- **fail** `estimates[est_t5_7_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 8, column 4): est_t5_7_main, est_t5_8_main
- **fail** `estimates[est_t5_9_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 8, column 4): est_t5_9_main, est_t5_10_main
- **fail** `estimates[est_t5_11_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 8, column 4): est_t5_11_main, est_t5_12_main
- **fail** `estimates[est_t5_13_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 8, column 4): est_t5_13_main, est_t5_14_main
- **fail** `estimates[est_t5_15_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 8, column 4): est_t5_15_main, est_t5_16_main
- **fail** `estimates[est_t6_1_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 10, column 6): est_t6_1_main, est_t6_2_main
- **fail** `estimates[est_t6_3_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 10, column 4): est_t6_3_main, est_t6_4_main
- **fail** `estimates[est_t6_5_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 10, column 4): est_t6_5_main, est_t6_6_main
- **fail** `estimates[est_t6_7_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 10, column 4): est_t6_7_main, est_t6_8_main
- **fail** `estimates[est_t6_9_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 10, column 4): est_t6_9_main, est_t6_10_main
- **fail** `estimates[est_t6_11_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 10, column 4): est_t6_11_main, est_t6_12_main
- **fail** `estimates[est_t6_13_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 10, column 4): est_t6_13_main, est_t6_14_main
- **fail** `estimates[est_t6_15_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 10, column 4): est_t6_15_main, est_t6_16_main
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 675 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 134 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 134 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 625 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 125 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 125 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 125 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 125 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 125 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 635 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[2].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[2].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[2].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[2].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[2].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[2].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[3].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 635 is on the cited page but not in the quote
- **warn** `tasks[3].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[3].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[3].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[3].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[3].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[3].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[3].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 634 is on the cited page but not in the quote
- **warn** `tasks[4].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[4].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[5].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 630 is on the cited page but not in the quote
- **warn** `tasks[5].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[5].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[5].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[5].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[5].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[5].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[5].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[6].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `tasks[6].results[1].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[6].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `tasks[6].results[2].effect:se` number_on_page_not_in_quote: se = 0.09 is on the cited page but not in the quote
- **warn** `tasks[6].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 766 is on the cited page but not in the quote
- **warn** `tasks[6].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `estimates[est_pool_1_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'Vincent AI', 'page': 9}
- **warn** `estimates[est_pool_2_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'o1-preview', 'page': 9}
- **warn** `estimates[est_pool_3_main]` number_not_in_source_row: sd_ref = 1.71 is not in the cited row “Accuracy” nor its SE row
- …
