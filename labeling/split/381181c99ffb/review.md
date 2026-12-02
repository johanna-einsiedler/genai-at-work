# Split extraction, a trial — AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice (381181c99ffb)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 380,921 input and 282,560 output tokens, about $4.15. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Draft client email | Draft an email for a client explaining legal precedents in plain language. | Law students | p. 7 ✓ “Task One : Draft an email for a client (60-min time limit).” |
| T2 | Draft legal memo | Draft a legal memo for a partner grappling with a complex contract-interpretation issue. | Law students | p. 7 ✓ “Task Two: Draft a legal memo for a partner (240-min time limit).” |
| T3 | Analysis of complaint | Analyze a complaint and draft a written analysis evaluating elements of a claim. | Law students | p. 7 ✓ “Task Three: Analyze a complaint and draft a written analysis (120-min time limit).” |
| T4 | Draft NDA | Draft a nondisclosure agreement (NDA) for a client by adapting a template. | Law students | p. 7 ✓ “Task Four : Draft a nondisclosure agreement (NDA) for a client (180-min time limit).” |
| T5 | Draft motion to consolidate | Draft a motion to consolidate meeting formal court requirements. | Law students | p. 7 ✓ “Task Five: Draft a motion to consolidate (150-min time limit).” |
| T6 | Draft persuasive letter | Draft a persuasive letter addressing the enforceability of a covenant not to compete. | Law students | p. 7 ✓ “Task Six : Draft a persuasive letter addressing the enforceability of a covenant not to compete (150-min time limit).” |
| T7 | Pooled tasks | Pooled over T1, T2, T3, T4, T5, T6 for aggregate treatment effects and relationships with baseline skill. | Law students | p. 8 ✓ “By pooling the data, however, we can also estimate treatment effects for AI access overall (across tasks and outcomes)” |
| T8 | Post-experiment survey | A survey asking participants about their experiences using the assigned AI tools. | Law students | p. 9 ✓ “At the conclusion of the experiment, we also invited all participants to complete a post-experiment survey about their experiences” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6, T7 | yes | no_ai_concurrent | No AI | No AI assistance | Law students | 137 | p. 7 ✓ “137 completed at least one task” | p. 4 ✓ “For two tasks, participants received no AI assistance” |
| T1 | T1, T2, T3, T4, T5, T6, T7 |  |  | Vincent AI | Vincent AI | Law students |  |  | p. 4 ✓ “for two, they had access to the mid-2024 version of Vincent AI, a leading tool that integrates RAG” |
| T2 | T1, T2, T3, T4, T5, T6, T7, T8 |  |  | o1-preview | o1-preview | Law students |  |  | p. 4 ✓ “for the remaining two, they worked with an early AI reasoning model (o1-preview)” |
| C2 | T8, T1, T2, T3, T4, T5, T6 | yes | other_ai | Vincent AI (reference) | Vincent AI | Law students |  |  | p. 25 ✓ “Interestingly, participants perceived o1-preview as more effective for boosting speed and Vincent AI as more helpful for enhancing quality.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Overall quality score | 1-7 scale | up | performance | rating | productivity_quality | output | average of five quality attribute scores | p. 11 ✓ “Each row reports results for a single legal task, pooling outcomes across all five quality attributes and weighting attributes equally.” |
| O2 | Accuracy | 1-7 scale | up | performance | rating | productivity_quality | output | graded on a 1-7 scale for precision and usefulness | p. 7 ✓ “Accuracy (the precision and usefulness of the research)” |
| O3 | Analysis | 1-7 scale | up | performance | rating | productivity_quality | output | graded on a 1-7 scale for depth and insightfulness | p. 7 ✓ “Analysis (the depth and insightfulness of the reasoning)” |
| O4 | Organization | 1-7 scale | up | performance | rating | productivity_quality | output | graded on a 1-7 scale for structure | p. 7 ✓ “Organization (the structure of the work product)” |
| O5 | Clarity | 1-7 scale | up | performance | rating | productivity_quality | output | graded on a 1-7 scale for quality and persuasiveness | p. 7 ✓ “Clarity (the quality and persuasiveness of the writing)” |
| O6 | Professionalism | 1-7 scale | up | performance | rating | productivity_quality | output | graded on a 1-7 scale for following directions | p. 7 ✓ “Professionalism (the extent to which directions were followed)” |
| O7 | Total score | 0-35 scale | up | performance | rating | productivity_quality | output | sum of five quality attribute scores | p. 11 ✓ “Total score is the sum of all five quality attributes for a given task.” |
| O8 | Hallucinations | binary | down | performance | error_count | productivity_quality | output | whether cited sources or assertions appear to be hallucinated | p. 7 ✓ “Each task rubric also includes a separate binary metric for whether any cited sources or assertions appear to be hallucinated” |
| O9 | Time spent (share) | fraction of allotted time | down | performance | duration | productivity_time | worker | percentage of the allotted time participants devote to each task | p. 17 ✓ “we measure time spent as the percentage of the allotted time participants devote to each task.” |
| O10 | Time spent (minutes) | minutes | down | performance | duration | productivity_time | worker | self-reported time spent on each assigned task | p. 7 ✓ “instructed all participants to complete the six tasks in order and to report the amount of time they spent working on each task.” |
| O11 | Productivity | score per fraction of time | up | performance | completion_share | productivity_time | worker | sum of the five quality attribute scores divided by the fraction of allotted time spent | p. 8 ✓ “task-level productivity as the sum of the five quality attribute scores divided by the fraction of allotted time spent.” |
| O12 | Intended future use | 1-5 scale | up | subjective |  | adoption_usage | worker | mean participant ratings on post-experiment survey questions | p. 25 ✓ “participants’ intended future use of AI tools” |
| O13 | Self-assessed improvement | 1-5 scale | up | subjective |  | secondary_outcome | worker | mean participant ratings on post-experiment survey questions | p. 25 ✓ “their perceived improvement in proficiency with the AI tools over the course of the experiment” |
| O14 | Satisfaction | 1-5 scale | up | subjective |  | secondary_outcome | worker | mean participant ratings on post-experiment survey questions | p. 25 ✓ “the extent to which the AI tools enhanced their overall satisfaction as they completed their tasks” |
| O15 | Perceived quality impact | 1-5 scale | up | subjective |  | secondary_outcome | worker | mean participant ratings on post-experiment survey questions | p. 25 ✓ “their perceptions of how the tools affected the quality of their work” |
| O16 | Perceived speed impact | 1-5 scale | up | subjective |  | secondary_outcome | worker | mean participant ratings on post-experiment survey questions | p. 25 ✓ “their perceptions of how the tools affected their speed of completion.” |
| O17 | Perceived helpfulness | 1-5 scale | up | subjective |  | secondary_outcome | worker | mean participant ratings of the perceived helpfulness | p. 29 ✓ “mean participant ratings of the perceived helpfulness of o1-preview and Vincent AI for each of the six assigned tasks.” |
| O18 | Standardized performance | standard deviations | up | performance | dispersion | performance_dispersion | output | standardized using the mean and standard deviation of scores | p. 27 ✓ “For each task, the score is standardized using the mean and standard deviation of scores among participants who completed that task without AI assistance.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T_V_O1_pooled | T7 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Pooled tasks, Vincent AI versus No AI on Overall quality score. | p. 9 ✓ “Weighting all tasks and attributes equally, we find that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” |
| E_T_o_O1_pooled | T7 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Pooled tasks, o1-preview versus No AI on Overall quality score. | p. 9 ✓ “Weighting all tasks and attributes equally, we find that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” |
| E_T_V_O2_pooled | T7 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled tasks, Vincent AI versus No AI on Accuracy. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks —for example, the average effect on Accuracy” |
| E_T_o_O2_pooled | T7 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled tasks, o1-preview versus No AI on Accuracy. | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks —for example, the average effect on Accuracy” |
| E_T_V_O3_pooled | T7 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled tasks, Vincent AI versus No AI on Analysis. | p. 10 ✓ “For Analysis, we observe a statistically significant improvement for o1-preview—a result consistent with the model’s more advanced reasoning capabilities.” |
| E_T_o_O3_pooled | T7 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled tasks, o1-preview versus No AI on Analysis. | p. 10 ✓ “For Analysis, we observe a statistically significant improvement for o1-preview—a result consistent with the model’s more advanced reasoning capabilities.” |
| E_T_V_O4_pooled | T7 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled tasks, Vincent AI versus No AI on Organization. | p. 10 ✓ “Table 3 shows clear, statistically significant improvements in Clarity, Organization, and Professionalism when participants have access to either AI tool.” |
| E_T_o_O4_pooled | T7 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled tasks, o1-preview versus No AI on Organization. | p. 10 ✓ “Table 3 shows clear, statistically significant improvements in Clarity, Organization, and Professionalism when participants have access to either AI tool.” |
| E_T_V_O5_pooled | T7 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled tasks, Vincent AI versus No AI on Clarity. | p. 10 ✓ “Table 3 shows clear, statistically significant improvements in Clarity, Organization, and Professionalism when participants have access to either AI tool.” |
| E_T_o_O5_pooled | T7 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled tasks, o1-preview versus No AI on Clarity. | p. 10 ✓ “Table 3 shows clear, statistically significant improvements in Clarity, Organization, and Professionalism when participants have access to either AI tool.” |
| E_T_V_O6_pooled | T7 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled tasks, Vincent AI versus No AI on Professionalism. | p. 10 ✓ “Table 3 shows clear, statistically significant improvements in Clarity, Organization, and Professionalism when participants have access to either AI tool.” |
| E_T_o_O6_pooled | T7 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled tasks, o1-preview versus No AI on Professionalism. | p. 10 ✓ “Table 3 shows clear, statistically significant improvements in Clarity, Organization, and Professionalism when participants have access to either AI tool.” |
| E_Fig14_o1 | T7 | T2 vs C | O11 | by First-Year Law School GPA |  | interaction |  | Figure 14 | In Pooled tasks, o1-preview versus No AI on Productivity, for by First-Year Law School GPA. | p. 23 ✓ “14. Productivity and First-Year Law School GPA, o1-preview. Notes: This ﬁgure plots participant-level productivity against ﬁrst-year law school GPA. Productivity is deﬁned” |
| E_Fig15_o1 | T7 | T2 vs C | O7 | by First-Year Law School GPA |  | interaction |  | Figure 15 | In Pooled tasks, o1-preview versus No AI on Total score, for by First-Year Law School GPA. | p. 24 ✓ “15. Total Score and First-Year Law School GPA, o1-preview. Notes: This ﬁgure plots participant-level total score against ﬁrst-year law school GPA. Total score is de ﬁned” |
| E_Fig16_V | T7 | T1 vs C | O11 | by First-Year Law School GPA |  | interaction |  | Figure 16 | In Pooled tasks, Vincent AI versus No AI on Productivity, for by First-Year Law School GPA. | p. 25 ✓ “16. Productivity and First-Year Law School GPA, Vincent AI. Notes: This ﬁgure plots participant-level productivity against ﬁrst-year law school GPA. Productivity is deﬁned” |
| E_Fig17_V | T7 | T1 vs C | O7 | by First-Year Law School GPA |  | interaction |  | Figure 17 | In Pooled tasks, Vincent AI versus No AI on Total score, for by First-Year Law School GPA. | p. 26 ✓ “17. Total Score and First-Year Law School GPA, Vincent AI. Notes: This ﬁgure plots participant-level total score against ﬁrst-year law school GPA. Total score is de ﬁned” |
| E_Fig18_o1 | T7 | T2 vs C | O18 | by baseline No-AI performance |  | interaction |  | Figure 18 | In Pooled tasks, o1-preview versus No AI on Standardized performance, for by baseline No-AI performance. | p. 27 ✓ “18. Change in Standardized Performance Relative to No-AI Benchmark, o1-preview. Notes: This ﬁgure plots each participant ’s average standardized performance on tasks completed without AI assistance” |
| E_Fig19_V | T7 | T1 vs C | O18 | by baseline No-AI performance |  | interaction |  | Figure 19 | In Pooled tasks, Vincent AI versus No AI on Standardized performance, for by baseline No-AI performance. | p. 28 ✓ “19. Change in Standardized Performance Relative to No-AI Benchmark, Vincent AI. Notes: This ﬁgure plots each participant’s average standardized performance on tasks completed without AI assistance” |
| E_survey_O12 | T8 | T2 vs C2 | O12 | full sample |  | ai_vs_ai |  | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI (reference) on Intended future use. | p. 29 ✓ “Figure 20. Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings on postexperiment survey questions assessing perceived quality impact, perceived speed” |
| E_survey_O13 | T8 | T2 vs C2 | O13 | full sample |  | ai_vs_ai |  | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI (reference) on Self-assessed improvement. | p. 29 ✓ “Figure 20. Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings on postexperiment survey questions assessing perceived quality impact, perceived speed” |
| E_survey_O14 | T8 | T2 vs C2 | O14 | full sample |  | ai_vs_ai |  | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI (reference) on Satisfaction. | p. 29 ✓ “Figure 20. Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings on postexperiment survey questions assessing perceived quality impact, perceived speed” |
| E_survey_O15 | T8 | T2 vs C2 | O15 | full sample |  | ai_vs_ai |  | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI (reference) on Perceived quality impact. | p. 29 ✓ “Figure 20. Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings on postexperiment survey questions assessing perceived quality impact, perceived speed” |
| E_survey_O16 | T8 | T2 vs C2 | O16 | full sample |  | ai_vs_ai |  | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI (reference) on Perceived speed impact. | p. 29 ✓ “Figure 20. Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings on postexperiment survey questions assessing perceived quality impact, perceived speed” |
| E_survey_O17 | T8 | T2 vs C2 | O17 | full sample |  | ai_vs_ai |  | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI (reference) on Perceived helpfulness. | p. 29 ✓ “Figure 20. Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings on postexperiment survey questions assessing perceived quality impact, perceived speed” |
| E_T1_V_O1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft client email, Vincent AI versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T1_o_O1 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft client email, o1-preview versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T1_V_O2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft client email, Vincent AI versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T1_o_O2 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft client email, o1-preview versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T1_V_O3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft client email, Vincent AI versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T1_o_O3 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft client email, o1-preview versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T1_V_O4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft client email, Vincent AI versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T1_o_O4 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft client email, o1-preview versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T1_V_O5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft client email, Vincent AI versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T1_o_O5 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft client email, o1-preview versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T1_V_O6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft client email, Vincent AI versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T1_o_O6 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft client email, o1-preview versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T1_V_O7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Draft client email, Vincent AI versus No AI on Total score. | p. 11 ✓ “Draft Client Email. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Client Email task by AI condition” |
| E_T1_o_O7 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Draft client email, o1-preview versus No AI on Total score. | p. 11 ✓ “Draft Client Email. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Client Email task by AI condition” |
| E_T1_V_O8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft client email, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T1_o_O8 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft client email, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T1_V_O9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft client email, Vincent AI versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T1_o_O9 | T1 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft client email, o1-preview versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T1_V_O10 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Draft client email, Vincent AI versus No AI on Time spent (minutes). | p. 19 ✓ “Draft Client Email. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Client Email task by AI condition” |
| E_T1_o_O10 | T1 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Draft client email, o1-preview versus No AI on Time spent (minutes). | p. 19 ✓ “Draft Client Email. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Client Email task by AI condition” |
| E_T1_V_O11 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft client email, Vincent AI versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T1_o_O11 | T1 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft client email, o1-preview versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T1_survey | T1 | T2 vs C2 | O17 | full sample |  | ai_vs_ai |  | Figure 21 | In Draft client email, o1-preview versus Vincent AI (reference) on Perceived helpfulness. | p. 29 ✓ “Figure 21. Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness of o1preview and Vincent AI for each of the six assigned tasks” |
| E_T2_V_O1 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft legal memo, Vincent AI versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T2_o_O1 | T2 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft legal memo, o1-preview versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T2_V_O2 | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft legal memo, Vincent AI versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T2_o_O2 | T2 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft legal memo, o1-preview versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T2_V_O3 | T2 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft legal memo, Vincent AI versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T2_o_O3 | T2 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft legal memo, o1-preview versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T2_V_O4 | T2 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft legal memo, Vincent AI versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T2_o_O4 | T2 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft legal memo, o1-preview versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T2_V_O5 | T2 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft legal memo, Vincent AI versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T2_o_O5 | T2 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft legal memo, o1-preview versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T2_V_O6 | T2 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft legal memo, Vincent AI versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T2_o_O6 | T2 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft legal memo, o1-preview versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T2_V_O7 | T2 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Draft legal memo, Vincent AI versus No AI on Total score. | p. 12 ✓ “Draft Legal Memo. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Legal Memo task by AI condition” |
| E_T2_o_O7 | T2 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Draft legal memo, o1-preview versus No AI on Total score. | p. 12 ✓ “Draft Legal Memo. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Legal Memo task by AI condition” |
| E_T2_V_O8 | T2 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft legal memo, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T2_o_O8 | T2 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft legal memo, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T2_V_O9 | T2 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft legal memo, Vincent AI versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T2_o_O9 | T2 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft legal memo, o1-preview versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T2_V_O10 | T2 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 9 | In Draft legal memo, Vincent AI versus No AI on Time spent (minutes). | p. 19 ✓ “Draft Legal Memo. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Legal Memo task by AI condition” |
| E_T2_o_O10 | T2 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 9 | In Draft legal memo, o1-preview versus No AI on Time spent (minutes). | p. 19 ✓ “Draft Legal Memo. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Legal Memo task by AI condition” |
| E_T2_V_O11 | T2 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft legal memo, Vincent AI versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T2_o_O11 | T2 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft legal memo, o1-preview versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T2_survey | T2 | T2 vs C2 | O17 | full sample |  | ai_vs_ai |  | Figure 21 | In Draft legal memo, o1-preview versus Vincent AI (reference) on Perceived helpfulness. | p. 29 ✓ “Figure 21. Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness of o1preview and Vincent AI for each of the six assigned tasks” |
| E_T3_V_O1 | T3 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Analysis of complaint, Vincent AI versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T3_o_O1 | T3 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Analysis of complaint, o1-preview versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T3_V_O2 | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Analysis of complaint, Vincent AI versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T3_o_O2 | T3 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Analysis of complaint, o1-preview versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T3_V_O3 | T3 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Analysis of complaint, Vincent AI versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T3_o_O3 | T3 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Analysis of complaint, o1-preview versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T3_V_O4 | T3 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Analysis of complaint, Vincent AI versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T3_o_O4 | T3 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Analysis of complaint, o1-preview versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T3_V_O5 | T3 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Analysis of complaint, Vincent AI versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T3_o_O5 | T3 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Analysis of complaint, o1-preview versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T3_V_O6 | T3 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Analysis of complaint, Vincent AI versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T3_o_O6 | T3 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Analysis of complaint, o1-preview versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T3_V_O7 | T3 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Analysis of complaint, Vincent AI versus No AI on Total score. | p. 12 ✓ “Analysis of Complaint. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Analysis of Complaint task by AI condition” |
| E_T3_o_O7 | T3 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Analysis of complaint, o1-preview versus No AI on Total score. | p. 12 ✓ “Analysis of Complaint. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Analysis of Complaint task by AI condition” |
| E_T3_V_O8 | T3 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Analysis of complaint, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T3_o_O8 | T3 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Analysis of complaint, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T3_V_O9 | T3 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Analysis of complaint, Vincent AI versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T3_o_O9 | T3 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Analysis of complaint, o1-preview versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T3_V_O10 | T3 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 10 | In Analysis of complaint, Vincent AI versus No AI on Time spent (minutes). | p. 20 ✓ “Analysis of Complaint. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Analysis of Complaint task by AI condition” |
| E_T3_o_O10 | T3 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 10 | In Analysis of complaint, o1-preview versus No AI on Time spent (minutes). | p. 20 ✓ “Analysis of Complaint. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Analysis of Complaint task by AI condition” |
| E_T3_V_O11 | T3 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Analysis of complaint, Vincent AI versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T3_o_O11 | T3 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Analysis of complaint, o1-preview versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T3_survey | T3 | T2 vs C2 | O17 | full sample |  | ai_vs_ai |  | Figure 21 | In Analysis of complaint, o1-preview versus Vincent AI (reference) on Perceived helpfulness. | p. 29 ✓ “Figure 21. Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness of o1preview and Vincent AI for each of the six assigned tasks” |
| E_T4_V_O1 | T4 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft NDA, Vincent AI versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T4_o_O1 | T4 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft NDA, o1-preview versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T4_V_O2 | T4 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft NDA, Vincent AI versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T4_o_O2 | T4 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft NDA, o1-preview versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T4_V_O3 | T4 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft NDA, Vincent AI versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T4_o_O3 | T4 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft NDA, o1-preview versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T4_V_O4 | T4 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft NDA, Vincent AI versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T4_o_O4 | T4 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft NDA, o1-preview versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T4_V_O5 | T4 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft NDA, Vincent AI versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T4_o_O5 | T4 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft NDA, o1-preview versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T4_V_O6 | T4 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft NDA, Vincent AI versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T4_o_O6 | T4 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft NDA, o1-preview versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T4_V_O7 | T4 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Draft NDA, Vincent AI versus No AI on Total score. | p. 13 ✓ “Draft NDA. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Draft NDA task by AI condition” |
| E_T4_o_O7 | T4 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Draft NDA, o1-preview versus No AI on Total score. | p. 13 ✓ “Draft NDA. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Draft NDA task by AI condition” |
| E_T4_V_O8 | T4 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft NDA, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T4_o_O8 | T4 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft NDA, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T4_V_O9 | T4 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft NDA, Vincent AI versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T4_o_O9 | T4 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft NDA, o1-preview versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T4_V_O10 | T4 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 11 | In Draft NDA, Vincent AI versus No AI on Time spent (minutes). | p. 20 ✓ “Draft NDA. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Draft NDA task by AI condition” |
| E_T4_o_O10 | T4 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 11 | In Draft NDA, o1-preview versus No AI on Time spent (minutes). | p. 20 ✓ “Draft NDA. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Draft NDA task by AI condition” |
| E_T4_V_O11 | T4 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft NDA, Vincent AI versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T4_o_O11 | T4 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft NDA, o1-preview versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T4_survey | T4 | T2 vs C2 | O17 | full sample |  | ai_vs_ai |  | Figure 21 | In Draft NDA, o1-preview versus Vincent AI (reference) on Perceived helpfulness. | p. 29 ✓ “Figure 21. Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness of o1preview and Vincent AI for each of the six assigned tasks” |
| E_T5_V_O1 | T5 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft motion to consolidate, Vincent AI versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T5_o_O1 | T5 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft motion to consolidate, o1-preview versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T5_V_O2 | T5 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft motion to consolidate, Vincent AI versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T5_o_O2 | T5 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft motion to consolidate, o1-preview versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T5_V_O3 | T5 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft motion to consolidate, Vincent AI versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T5_o_O3 | T5 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft motion to consolidate, o1-preview versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T5_V_O4 | T5 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft motion to consolidate, Vincent AI versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T5_o_O4 | T5 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft motion to consolidate, o1-preview versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T5_V_O5 | T5 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft motion to consolidate, Vincent AI versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T5_o_O5 | T5 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft motion to consolidate, o1-preview versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T5_V_O6 | T5 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft motion to consolidate, Vincent AI versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T5_o_O6 | T5 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft motion to consolidate, o1-preview versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T5_V_O7 | T5 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Draft motion to consolidate, Vincent AI versus No AI on Total score. | p. 13 ✓ “Draft Motion to Consolidate. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Motion to Consolidate task by AI condition” |
| E_T5_o_O7 | T5 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Draft motion to consolidate, o1-preview versus No AI on Total score. | p. 13 ✓ “Draft Motion to Consolidate. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Motion to Consolidate task by AI condition” |
| E_T5_V_O8 | T5 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft motion to consolidate, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T5_o_O8 | T5 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft motion to consolidate, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T5_V_O9 | T5 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft motion to consolidate, Vincent AI versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T5_o_O9 | T5 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft motion to consolidate, o1-preview versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T5_V_O10 | T5 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 12 | In Draft motion to consolidate, Vincent AI versus No AI on Time spent (minutes). | p. 21 ✓ “Draft Motion to Consolidate. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Motion to Consolidate task by AI condition” |
| E_T5_o_O10 | T5 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 12 | In Draft motion to consolidate, o1-preview versus No AI on Time spent (minutes). | p. 21 ✓ “Draft Motion to Consolidate. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Motion to Consolidate task by AI condition” |
| E_T5_V_O11 | T5 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft motion to consolidate, Vincent AI versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T5_o_O11 | T5 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft motion to consolidate, o1-preview versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T5_survey | T5 | T2 vs C2 | O17 | full sample |  | ai_vs_ai |  | Figure 21 | In Draft motion to consolidate, o1-preview versus Vincent AI (reference) on Perceived helpfulness. | p. 29 ✓ “Figure 21. Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness of o1preview and Vincent AI for each of the six assigned tasks” |
| E_T6_V_O1 | T6 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft persuasive letter, Vincent AI versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T6_o_O1 | T6 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft persuasive letter, o1-preview versus No AI on Overall quality score. | p. 10 ✓ “In Table 4, we see that access to AI tools improves task performance, although the size of these improvements varies substantially across tasks.” |
| E_T6_V_O2 | T6 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft persuasive letter, Vincent AI versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T6_o_O2 | T6 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft persuasive letter, o1-preview versus No AI on Accuracy. | p. 14 ✓ “Table 5: Treatment Effects on Task-Level Accuracy. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition.” |
| E_T6_V_O3 | T6 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft persuasive letter, Vincent AI versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T6_o_O3 | T6 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft persuasive letter, o1-preview versus No AI on Analysis. | p. 15 ✓ “Table 6: Treatment Effects on Task-Level Analysis. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition.” |
| E_T6_V_O4 | T6 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft persuasive letter, Vincent AI versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T6_o_O4 | T6 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft persuasive letter, o1-preview versus No AI on Organization. | p. 15 ✓ “Table 7: Treatment Effects on Task-Level Organization. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition.” |
| E_T6_V_O5 | T6 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft persuasive letter, Vincent AI versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T6_o_O5 | T6 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft persuasive letter, o1-preview versus No AI on Clarity. | p. 16 ✓ “Table 8: Treatment Effects on Task-Level Clarity. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition.” |
| E_T6_V_O6 | T6 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft persuasive letter, Vincent AI versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T6_o_O6 | T6 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft persuasive letter, o1-preview versus No AI on Professionalism. | p. 16 ✓ “Table 9: Treatment Effects on Task-Level Professionalism. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition.” |
| E_T6_V_O7 | T6 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Draft persuasive letter, Vincent AI versus No AI on Total score. | p. 14 ✓ “Draft Persuasive Letter. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Persuasive Letter task by AI condition” |
| E_T6_o_O7 | T6 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Draft persuasive letter, o1-preview versus No AI on Total score. | p. 14 ✓ “Draft Persuasive Letter. Notes: This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Persuasive Letter task by AI condition” |
| E_T6_V_O8 | T6 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft persuasive letter, Vincent AI versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T6_o_O8 | T6 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft persuasive letter, o1-preview versus No AI on Hallucinations. | p. 17 ✓ “Figure 7. Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed” |
| E_T6_V_O9 | T6 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft persuasive letter, Vincent AI versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T6_o_O9 | T6 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft persuasive letter, o1-preview versus No AI on Time spent (share). | p. 18 ✓ “Table 10: Treatment Effects on Task Time Spent (Share of Allotted Time). Effects are shown as absolute changes in the fraction of the task’s allotted time” |
| E_T6_V_O10 | T6 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 13 | In Draft persuasive letter, Vincent AI versus No AI on Time spent (minutes). | p. 21 ✓ “Draft Persuasive Letter. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Persuasive Letter task by AI condition” |
| E_T6_o_O10 | T6 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 13 | In Draft persuasive letter, o1-preview versus No AI on Time spent (minutes). | p. 21 ✓ “Draft Persuasive Letter. Notes: This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Persuasive Letter task by AI condition” |
| E_T6_V_O11 | T6 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft persuasive letter, Vincent AI versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T6_o_O11 | T6 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft persuasive letter, o1-preview versus No AI on Productivity. | p. 22 ✓ “Table 12: Treatment Effects on Task-Level Productivity. Effects are shown as absolute changes in task productivity, defined as the sum of the five quality attribute scores” |
| E_T6_survey | T6 | T2 vs C2 | O17 | full sample |  | ai_vs_ai |  | Figure 21 | In Draft persuasive letter, o1-preview versus Vincent AI (reference) on Perceived helpfulness. | p. 29 ✓ “Figure 21. Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness of o1preview and Vincent AI for each of the six assigned tasks” |

## b. The exhibits as printed

### Table 1 (p. 6) — Baseline Balance Across Task –AI Assignment Groups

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

*Notes:* Notes. This table reports baseline participant characteristics for Groups A, B, and C. Groups differ only in how the six legal tasks are paired with AI conditions; all participants complete tasks under all three conditions (No AI, o1-preview, and Vincent AI). Reported means and proportions therefore reﬂect participant-level characteristics rather than differential exposure to AI conditions. Standard deviations are shown in parentheses for continuous variables. “Missing (%)” reports the share of participants within each group with missing data for the corresponding variable; ﬁrst-year GPA is unavailable for LL.M. students, so missing GPA values reﬂect program enrollment rather than attrition or nonresponse. P-values are from F-tests of equality of means for continuous variables and chi-square tests of independence for categorical variables. N denotes the number of participants in each group.

### Table 2 (p. 9) — Treatment Effects on Overall Performance Pooled Across Tasks and Attributes

Cells found on the page: 12/12 (table_cells).

|  | No AI Mean (SD) | N | AI tool | W/o participant FEs Effect | W/o participant FEs SE | With participant FEs Effect | With participant FEs SE |
|---|---|---|---|---|---|---|---|
|  | 4.14 | 3,834 | Vincent AI | 0.26*** | (0.10) | 0.27*** | (0.10) |
|  | (1.60) |  | o1-preview | 0.52*** | (0.09) | 0.53*** | (0.09) |

*Notes:* Notes. Effects are shown as absolute changes in the mean quality score (on the 1–7 scale) relative to the No AI condition. Outcomes are pooled across all six tasks and all ﬁve quality attributes, weighting each task–attribute observation equally. Standard errors are clustered at the participant level. N denotes the number of participant–task–attribute observations contributing to the fully pooled regression. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 3 (p. 10) — Treatment Effects on Quality Attribute Performance Pooled Across Tasks

Cells found on the page: 60/60 (table_cells).

| Attribute | No AI Mean (SD) | N | AI tool | W/o participant FEs Effect | W/o participant FEs SE | With participant FEs Effect | With participant FEs SE |
|---|---|---|---|---|---|---|---|
| Accuracy | 4.03 | 767 | Vincent AI | 0.01 | (0.10) | 0.03 | (0.11) |
|  | (1.71) |  | o1-preview | 0.09 | (0.12) | 0.10 | (0.12) |
| Analysis | 3.87 | 767 | Vincent AI | 0.16 | (0.12) | 0.17 | (0.11) |
|  | (1.53) |  | o1-preview | 0.35 *** | (0.11) | 0.36 *** | (0.11) |
| Organization | 4.25 | 767 | Vincent AI | 0.23 * | (0.13) | 0.25 * | (0.13) |
|  | (1.55) |  | o1-preview | 0.62 *** | (0.12) | 0.63 *** | (0.12) |
| Clarity | 4.24 | 766 | Vincent AI | 0.46 *** | (0.09) | 0.47 *** | (0.10) |
|  | (1.37) |  | o1-preview | 0.60 *** | (0.10) | 0.61 *** | (0.10) |
| Professionalism | 4.32 | 767 | Vincent AI | 0.42 *** | (0.14) | 0.43 *** | (0.14) |
|  | (1.76) |  | o1-preview | 0.95 *** | (0.12) | 0.95 *** | (0.13) |

*Notes:* Notes. Effects are shown as absolute changes in the mean attribute score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single quality attribute, pooling outcomes across all six tasks and weighting tasks equally. Standard errors are clustered at the participant level.N denotes the number of participant–task observations contributing to the attribute-speciﬁc regression; N varies slightly across rows because some participants are missing scores for particular attributes on one or more tasks. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 4 (p. 11) — Treatment Effects on Task Performance Pooled Across Attributes

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | W/o participant FEs Effect | W/o participant FEs SE | With participant FEs Effect | With participant FEs SE |
|---|---|---|---|---|---|---|---|
| Draft client email | 3.86 | 675 | Vincent AI | 0.68** | (0.30) | 0.28* | (0.16) |
|  | (1.70) |  | o1-preview | 0.37 | (0.29) | 0.56* | (0.29) |
| Draft legal memo | 3.46 | 625 | Vincent AI | 0.38 | (0.23) | 0.23 | (0.23) |
|  | (1.41) |  | o1-preview | 0.72*** | (0.23) | 0.10 | (0.28) |
| Analysis of complaint | 4.88 | 635 | Vincent AI | 0.39* | (0.22) | 1.00*** | (0.33) |
|  | (1.32) |  | o1-preview | 0.50** | (0.24) | 0.94*** | (0.30) |
| Draft NDA | 5.28 | 635 | Vincent AI | 0.01 | (0.16) | (/C0 0.43) | (0.30) |
|  | (0.88) |  | o1-preview | (/C0 0.22) | (0.17) | (/C0 0.08) | (0.29) |
| Draft motion to consolidate | 3.50 | 634 | Vincent AI | 0.42* | (0.25) | 0.28* | (0.16) |
|  | (1.30) |  | o1-preview | 1.01*** | (0.22) | 0.41 | (0.27) |
| Draft persuasive letter | 3.91 | 630 | Vincent AI | 0.35 | (0.34) | 0.28* | (0.16) |
|  | (1.86) |  | o1-preview | 0.82*** | (0.31) | 1.28*** | (0.30) |

*Notes:* Notes. Effects are shown as absolute changes in the mean quality score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task, pooling outcomes across all ﬁve quality attributes and weighting attributes equally. Standard errors are clustered at the participant level. N denotes the number of participant–attribute observations contributing to the task-speciﬁc regression. These estimates are not adjusted for multiple hypothesis testing. ***p < 0.01,**p < 0.05, * p < 0.1.

### Table 5 (p. 14) — Treatment Effects on Task-Level Accuracy

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 3.25 | 135 | Vincent AI | (/C0 0.05) | (0.15) | (/C0 1.6%) |
|  | (1.71) |  | o1-preview | (/C0 0.21) | (0.29) | (/C0 6.3%) |
| Draft legal memo | 3.02 | 125 | Vincent AI | 0.09 | (0.32) | +3.0% |
|  | (1.20) |  | o1-preview | (/C0 0.67**) | (0.33) | (/C0 22.1%) |
| Analysis of complaint | 5.10 | 127 | Vincent AI | 0.95*** | (0.33) | +18.6% |
|  | (1.26) |  | o1-preview | 0.98*** | (0.33) | +19.2% |
| Draft NDA | 5.70 | 127 | Vincent AI | (/C0 0.60*) | (0.33) | (/C0 10.6%) |
|  | (0.80) |  | o1-preview | (/C0 0.05) | (0.32) | (/C0 0.9%) |
| Draft motion to consolidate | 3.78 | 127 | Vincent AI | (/C0 0.05) | (0.15) | (/C0 1.4%) |
|  | (1.33) |  | o1-preview | (/C0 0.27) | (0.30) | (/C0 7.2%) |
| Draft persuasive letter | 3.44 | 126 | Vincent AI | (/C0 0.05) | (0.15) | (/C0 1.5%) |
|  | (1.89) |  | o1-preview | 0.85*** | (0.29) | +24.6% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Accuracy score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Accuracy observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 6 (p. 15) — Treatment Effects on Task-Level Analysis

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 3.64 | 135 | Vincent AI | 0.04 | (0.32) | +1.1% |
|  | (1.62) |  | o1-preview | (/C0 0.02) | (0.32) | (/C0 0.5%) |
| Draft legal memo | 3.16 | 125 | Vincent AI | 0.16 | (0.32) | +5.0% |
|  | (1.13) |  | o1-preview | (/C0 0.24) | (0.33) | (/C0 7.7%) |
| Analysis of complaint | 4.62 | 127 | Vincent AI | 1.02*** | (0.33) | +22.0% |
|  | (1.39) |  | o1-preview | 0.97*** | (0.33) | +20.9% |
| Draft NDA | 4.93 | 127 | Vincent AI | (/C0 0.66**) | (0.33) | (/C0 13.3%) |
|  | (0.91) |  | o1-preview | (/C0 0.02) | (0.32) | (/C0 0.3%) |
| Draft motion to consolidate | 3.42 | 127 | Vincent AI | 0.16 | (0.32) | +4.8% |
|  | (1.29) |  | o1-preview | 0.16 | (0.33) | +4.7% |
| Draft persuasive letter | 3.46 | 126 | Vincent AI | 0.35 | (0.33) | +10.2% |
|  | (1.85) |  | o1-preview | 1.38*** | (0.33) | +39.8% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Analysis score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Analysis observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 7 (p. 15) — Treatment Effects on Task-Level Organization

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 4.05 | 135 | Vincent AI | 0.08 | (0.32) | +2.1% |
|  | (1.60) |  | o1-preview | 0.49 | (0.32) | +12.1% |
| Draft legal memo | 4.14 | 125 | Vincent AI | (/C0 0.07) | (0.32) | (/C0 1.8%) |
|  | (1.57) |  | o1-preview | 0.19 | (0.33) | +4.6% |
| Analysis of complaint | 4.80 | 127 | Vincent AI | 1.16*** | (0.33) | +24.2% |
|  | (1.26) |  | o1-preview | 1.05*** | (0.33) | +21.8% |
| Draft NDA | 5.05 | 127 | Vincent AI | (/C0 0.49) | (0.33) | (/C0 9.7%) |
|  | (0.79) |  | o1-preview | (/C0 0.11) | (0.32) | (/C0 2.2%) |
| Draft motion to consolidate | 3.47 | 127 | Vincent AI | 0.63* | (0.32) | +18.2% |
|  | (1.39) |  | o1-preview | 0.81** | (0.33) | +23.3% |
| Draft persuasive letter | 4.00 | 126 | Vincent AI | 0.18 | (0.33) | +4.5% |
|  | (1.99) |  | o1-preview | 1.51*** | (0.33) | +37.9% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Organization score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Organization observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 8 (p. 16) — Treatment Effects on Task-Level Clarity

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 4.11 | 135 | Vincent AI | 0.58* | (0.32) | +14.2% |
|  | (1.47) |  | o1-preview | 1.27*** | (0.32) | +30.9% |
| Draft legal memo | 3.35 | 125 | Vincent AI | 0.55* | (0.32) | +16.6% |
|  | (1.33) |  | o1-preview | 0.16 | (0.33) | +4.8% |
| Analysis of complaint | 5.05 | 127 | Vincent AI | 0.84** | (0.33) | +16.7% |
|  | (1.15) |  | o1-preview | 0.71** | (0.33) | +14.0% |
| Draft NDA | 5.14 | 127 | Vincent AI | (/C0 0.46) | (0.33) | (/C0 8.9%) |
|  | (0.77) |  | o1-preview | (/C0 0.07) | (0.32) | (/C0 1.4%) |
| Draft motion to consolidate | 3.42 | 126 | Vincent AI | 0.33 | (0.32) | +9.5% |
|  | (0.84) |  | o1-preview | 0.16 | (0.33) | +4.5% |
| Draft persuasive letter | 4.44 | 126 | Vincent AI | 0.88*** | (0.33) | +19.8% |
|  | (1.41) |  | o1-preview | 1.29*** | (0.33) | +29.0% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Clarity score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Clarity observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 9 (p. 16) — Treatment Effects on Task-Level Professionalism

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 4.30 | 135 | Vincent AI | 0.36 | (0.32) | +8.3% |
|  | (1.95) |  | o1-preview | 1.26*** | (0.32) | +29.3% |
| Draft legal memo | 3.63 | 125 | Vincent AI | 0.44 | (0.32) | +12.1% |
|  | (1.56) |  | o1-preview | 0.68** | (0.33) | +18.6% |
| Analysis of complaint | 4.83 | 127 | Vincent AI | 1.41*** | (0.33) | +29.2% |
|  | (1.52) |  | o1-preview | 1.40*** | (0.33) | +28.9% |
| Draft NDA | 5.58 | 127 | Vincent AI | (/C0 0.33) | (0.33) | (/C0 6.0%) |
|  | (0.91) |  | o1-preview | (/C0 0.18) | (0.32) | (/C0 3.2%) |
| Draft motion to consolidate | 3.40 | 127 | Vincent AI | 0.35 | (0.32) | +10.2% |
|  | (1.57) |  | o1-preview | 0.82** | (0.33) | +24.2% |
| Draft persuasive letter | 4.23 | 126 | Vincent AI | 0.40 | (0.33) | +9.5% |
|  | (1.97) |  | o1-preview | 1.75*** | (0.33) | +41.3% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Professionalism observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 10 (p. 18) — Treatment Effects on Task Time Spent (Share of Allotted Time)

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 0.84 | 134 | Vincent AI | (/C0 0.17***) | (0.03) | (/C0 20.2%) |
|  | (0.16) |  | o1-preview | (/C0 0.05) | (0.06) | (/C0 6.4%) |
| Draft legal memo | 0.76 | 124 | Vincent AI | (/C0 0.18***) | (0.05) | (/C0 23.5%) |
|  | (0.19) |  | o1-preview | (/C0 0.20***) | (0.06) | (/C0 25.7%) |
| Analysis of complaint | 0.89 | 126 | Vincent AI | (/C0 0.25***) | (0.05) | (/C0 27.6%) |
|  | (0.14) |  | o1-preview | (/C0 0.22***) | (0.05) | (/C0 25.1%) |
| Draft NDA | 0.54 | 127 | Vincent AI | (/C0 0.06) | (0.06) | (/C0 11.9%) |
|  | (0.25) |  | o1-preview | (/C0 0.02) | (0.05) | (/C0 3.9%) |
| Draft motion to consolidate | 0.64 | 127 | Vincent AI | (/C0 0.17***) | (0.03) | (/C0 26.5%) |
|  | (0.27) |  | o1-preview | (/C0 0.21***) | (0.05) | (/C0 33.0%) |
| Draft persuasive letter | 0.74 | 126 | Vincent AI | (/C0 0.17***) | (0.03) | (/C0 22.9%) |
|  | (0.24) |  | o1-preview | (/C0 0.16***) | (0.05) | (/C0 22.1%) |

*Notes:* Notes. Effects are shown as absolute changes in the fraction of the task’s allotted time that the participant spent relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing time-spent observations for the corresponding task. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 11 (p. 22) — Average Time Spent Completing Tasks With and Without GPT-4 (Choi et al., 2024)

Cells found on the page: 20/20 (table_cells).

| Task | No GPT-4 (Std. Dev.) | With GPT-4 (Std. Dev.) | Difference (95%CI) | % Diff. | p value |
|---|---|---|---|---|---|
| Complaint Drafting | 160.69 (72.38) | 122.00 (66.80) | (/C0 38.77 ( /C0 64.00, /C0 13.36)) | 24.1 | 0.0018 |
| Contract Drafting | 69.72 (32.00) | 47.59 (31.09) | (/C0 22.40 ( /C0 33.71, /C0 10.91)) | 32.1 | 0.0000 |
| Employee Handbook | 37.24 (9.55) | 29.41 (13.42) | (/C0 7.84 ( /C0 12.03, /C0 3.74)) | 21.1 | 0.0000 |
| Client Memo | 244.41 (58.03) | 215.69 (72.96) | (/C0 28.75 ( /C0 52.59, /C0 5.05)) | 11.8 | 0.0152 |

*Notes:* Notes. This table reproduces results reported in Choi et al. (2024) showing the average time their participants spent completing several legal tasks (in minutes) with and without access to GPT-4. See Choi et al. (2024) for details on the experimental design and estimation strategy.

### Table 12 (p. 22) — Treatment Effects on Task-Level Productivity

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

*Notes:* Notes. Effects are shown as absolute changes in task productivity, deﬁned as the sum of the ﬁve quality attribute scores divided by the fraction of the task’s allotted time that the participant spent, relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing valid quality and time-spent observations for the corresponding task. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Figure 1 (p. 11) — Total Score Distributions, Draft Client Email.

Kernel-smoothed distributions of total scores for the Draft Client Email task by AI condition.

### Figure 2 (p. 12) — Total Score Distributions, Draft Legal Memo.

Kernel-smoothed distributions of total scores for the Draft Legal Memo task by AI condition.

### Figure 3 (p. 12) — Total Score Distributions, Analysis of Complaint.

Kernel-smoothed distributions of total scores for the Analysis of Complaint task by AI condition.

### Figure 4 (p. 13) — Total Score Distributions, Draft NDA.

Kernel-smoothed distributions of total scores for the Draft NDA task by AI condition.

### Figure 5 (p. 13) — Total Score Distributions, Draft Motion to Consolidate.

Kernel-smoothed distributions of total scores for the Draft Motion to Consolidate task by AI condition.

### Figure 6 (p. 14) — Total Score Distributions, Draft Persuasive Letter.

Kernel-smoothed distributions of total scores for the Draft Persuasive Letter task by AI condition.

### Figure 7 (p. 17) — Hallucinations.

Bar chart reporting the number of submissions by task and AI condition in which at least one hallucination was identiﬁed.

### Figure 8 (p. 19) — Time Spent Distributions, Draft Client Email.

Kernel-smoothed distributions of time spent on the Draft Client Email task by AI condition.

### Figure 9 (p. 19) — Time Spent Distributions, Draft Legal Memo.

Kernel-smoothed distributions of time spent on the Draft Legal Memo task by AI condition.

### Figure 10 (p. 20) — Time Spent Distributions, Analysis of Complaint.

Kernel-smoothed distributions of time spent on the Analysis of Complaint task by AI condition.

### Figure 11 (p. 20) — Time Spent Distributions, Draft NDA.

Kernel-smoothed distributions of time spent on the Draft NDA task by AI condition.

### Figure 12 (p. 21) — Time Spent Distributions, Draft Motion to Consolidate.

Kernel-smoothed distributions of time spent on the Draft Motion to Consolidate task by AI condition.

### Figure 13 (p. 21) — Time Spent Distributions, Draft Persuasive Letter.

Kernel-smoothed distributions of time spent on the Draft Persuasive Letter task by AI condition.

### Figure 14 (p. 23) — Productivity and First-Year Law School GPA, o1-preview.

Scatter plot of participant-level productivity against ﬁrst-year law school GPA with fitted lines, showing results for tasks completed with and without o1-preview.

### Figure 15 (p. 24) — Total Score and First-Year Law School GPA, o1-preview.

Scatter plot of participant-level total score against ﬁrst-year law school GPA with fitted lines, showing results for tasks completed with and without o1-preview.

### Figure 16 (p. 25) — Productivity and First-Year Law School GPA, Vincent AI.

Scatter plot of participant-level productivity against ﬁrst-year law school GPA with fitted lines, showing results for tasks completed with and without Vincent AI.

### Figure 17 (p. 26) — Total Score and First-Year Law School GPA, Vincent AI.

Scatter plot of participant-level total score against ﬁrst-year law school GPA with fitted lines, showing results for tasks completed with and without Vincent AI.

### Figure 18 (p. 27) — Change in Standardized Performance Relative to No-AI Benchmark, o1-preview.

Scatter plot of each participant’s average standardized performance on tasks completed without AI assistance against the average change in performance when using o1-preview.

### Figure 19 (p. 28) — Change in Standardized Performance Relative to No-AI Benchmark, Vincent AI.

Scatter plot of each participant’s average standardized performance on tasks completed without AI assistance against the average change in performance when using Vincent AI.

### Figure 20 (p. 29) — Self-Reported Experiences with o1-preview and Vincent AI.

Bar chart reporting mean participant ratings on post-experiment survey questions assessing perceived effects of the two AI tools.

### Figure 21 (p. 29) — Perceived Helpfulness by Task and AI Tool.

Bar chart reporting mean participant ratings of the perceived helpfulness of o1-preview and Vincent AI for each of the six assigned tasks.

### Numbers stated in the text

- p. 4 ✓ “Our study evaluates the performance of 137 law students from the University of Minnesota and the University of Michigan on various legal tasks with or without access to AI tools.” — Sample size of law students
- p. 4 ✓ “We asked each participant to complete six realistic legal tasks developed in collaboration with practicing lawyers.” — Number of tasks assigned
- p. 4 ✓ “For two tasks, participants received no AI assistance; for two, they had access to the mid-2024 version of Vincent AI, a leading tool that integrates RAG and automated prompting assistance; and for the remaining two, they worked with an early AI reasoning model (o1-preview).” — Task allocation across study arms
- p. 4 ✓ “On the other hand, Vincent AI-supported work appears to contain fewer “hallucinated” citations to nonexistent source materials (3 total) than work produced using o1-preview (11 total).” — Number of hallucinated citations by AI tool
- p. 6 ✓ “More than 250 students expressed interest in participating.” — Number of interested students
- p. 7 ✓ “Of these students, 153 formally enrolled in the study, 125 students completed all tasks, and 137 completed at least one task.” — Enrollment and task completion counts
- p. 9 ✓ “We collected responses from 120 participants.” — Number of survey responses
- p. 9 ✓ “Relative to control-group standard deviations, access to Vincent AI improves quality by roughly 0.15 to 0.20 standard deviations, while o1-preview produces gains of approximately 0.30 to 0.35 standard deviations.” — Magnitudes of quality improvements
- p. 9 ✓ “a 0.30 to 0.35 SD improvement is roughly equivalent to moving a lawyer from the 50th percentile of writing quality to about the 62nd to 64th percentile, and a 0.20 SD improvement corresponds to a shift to roughly the 58th percentile.” — Interpretation of standard deviation improvements
- p. 18 ✓ “Under the participant ﬁxed-effects speciﬁcation, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on ﬁve of the six tasks we evaluate, with the lone exception of Draft NDA, where neither tool appears to meaningfully affect time spent.” — Reductions in time spent
- p. 22 ✓ “Access to Vincent AI generates substantial improvements on ﬁve of the six tasks, ranging from roughly +50% to +110%.” — Productivity improvements from Vincent AI
- p. 22 ✓ “Access to o1-preview produces comparably large and, on several tasks, even larger gains, improving productivity on four tasks with increases of about +75% to +130%.” — Productivity improvements from o1-preview
- p. 22 ✓ “To put these magnitudes in perspective, a 130% increase in productivity means that lawyers using o1-preview produce more than twice as much quality-adjusted work after accounting for the fraction of the task’s allotted time spent” — Interpretation of productivity increase
- p. 28 ✓ “Although the overall number of hallucinated citations was very small (18 across all treatment groups on a total of 768 tasks), the pattern of inaccuracies was clear.” — Total hallucinated citations across all tasks

## c. The estimates mapped to the estimands

### E_T_V_O1_pooled — In Pooled tasks, Vincent AI versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_V_O1_pooled_main | main | Table 2, col With participant FEs Effect, row Vincent AI | With participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.27*** | 0.27 | regression_coefficient | points | 0.1 |  |  | *** |  | participant | p. 9 ✓ “4.14 3,834 Vincent AI 0.26*** (0.10) 0.27*** (0.10” |  |
| E_T_V_O1_pooled_supp | supporting | Table 2, col W/o participant FEs Effect, row Vincent AI | Without participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.26*** | 0.26 | regression_coefficient | points | 0.1 |  |  | *** |  | participant | p. 9 ✓ “4.14 3,834 Vincent AI 0.26*** (0.10) 0.27*** (0.10” |  |

*Why E_T_V_O1_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred for isolating the impact of AI assistance on legal work quality.

### E_T_o_O1_pooled — In Pooled tasks, o1-preview versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_o_O1_pooled_main | main | Table 2, col With participant FEs Effect, row o1-preview | With participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.53*** | 0.53 | regression_coefficient | points | 0.09 |  |  | *** |  | participant | p. 9 ✓ “o1-preview \| 0.52*** \| (0.09) \| 0.53*** \| (0.09)” |  |
| E_T_o_O1_pooled_supp | supporting | Table 2, col W/o participant FEs Effect, row o1-preview | Without participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.52*** | 0.52 | regression_coefficient | points | 0.09 |  |  | *** |  | participant | p. 9 ✓ “o1-preview \| 0.52*** \| (0.09) \| 0.53*** \| (0.09)” |  |

*Why E_T_o_O1_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred for isolating the impact of AI assistance on legal work quality.

### E_T_V_O2_pooled — In Pooled tasks, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_V_O2_pooled_main | main | Table 3, col With participant FEs Effect, row Vincent AI | With participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.03 | 0.03 | regression_coefficient | points | 0.11 |  |  |  |  | participant | p. 10 ✓ “Accuracy 4.03 767 Vincent AI 0.01 (0.10) 0.03 (0.11” |  |
| E_T_V_O2_pooled_supp | supporting | Table 3, col W/o participant FEs Effect, row Vincent AI | Without participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.01 | 0.01 | regression_coefficient | points | 0.1 |  |  |  |  | participant | p. 10 ✓ “Accuracy 4.03 767 Vincent AI 0.01 (0.10) 0.03 (0.11” |  |

*Why E_T_V_O2_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_T_o_O2_pooled — In Pooled tasks, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_o_O2_pooled_main | main | Table 3, col With participant FEs Effect, row o1-preview | With participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.10 | 0.1 | regression_coefficient | points | 0.12 |  |  |  |  | participant | p. 10 ✓ “o1-preview \| 0.09 \| (0.12) \| 0.10 \| (0.12)” |  |
| E_T_o_O2_pooled_supp | supporting | Table 3, col W/o participant FEs Effect, row o1-preview | Without participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.09 | 0.09 | regression_coefficient | points | 0.12 |  |  |  |  | participant | p. 10 ✓ “o1-preview \| 0.09 \| (0.12) \| 0.10 \| (0.12)” |  |

*Why E_T_o_O2_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_T_V_O3_pooled — In Pooled tasks, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_V_O3_pooled_main | main | Table 3, col With participant FEs Effect, row Vincent AI | With participant fixed effects |  | 3.87 | 1.53 |  |  |  | 767 | 0.17 | 0.17 | regression_coefficient | points | 0.11 |  |  |  |  | participant | p. 10 ✓ “Analysis 3.87 767 Vincent AI 0.16 (0.12) 0.17 (0.11” |  |
| E_T_V_O3_pooled_supp | supporting | Table 3, col W/o participant FEs Effect, row Vincent AI | Without participant fixed effects |  | 3.87 | 1.53 |  |  |  | 767 | 0.16 | 0.16 | regression_coefficient | points | 0.12 |  |  |  |  | participant | p. 10 ✓ “Analysis 3.87 767 Vincent AI 0.16 (0.12) 0.17 (0.11” |  |

*Why E_T_V_O3_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_T_o_O3_pooled — In Pooled tasks, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_o_O3_pooled_main | main | Table 3, col With participant FEs Effect, row o1-preview | With participant fixed effects |  | 3.87 | 1.53 |  |  |  | 767 | 0.36 *** | 0.36 | regression_coefficient | points | 0.11 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.35 *** \| (0.11) \| 0.36 *** \| (0.11)” |  |
| E_T_o_O3_pooled_supp | supporting | Table 3, col W/o participant FEs Effect, row o1-preview | Without participant fixed effects |  | 3.87 | 1.53 |  |  |  | 767 | 0.35 *** | 0.35 | regression_coefficient | points | 0.11 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.35 *** \| (0.11) \| 0.36 *** \| (0.11)” |  |

*Why E_T_o_O3_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_T_V_O4_pooled — In Pooled tasks, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_V_O4_pooled_main | main | Table 3, col With participant FEs Effect, row Vincent AI | With participant fixed effects |  | 4.25 | 1.55 |  |  |  | 767 | 0.25 * | 0.25 | regression_coefficient | points | 0.13 |  |  | * |  | participant | p. 10 ✓ “Organization 4.25 767 Vincent AI 0.23 ∗ (0.13) 0.25 ∗ (0.13” |  |
| E_T_V_O4_pooled_supp | supporting | Table 3, col W/o participant FEs Effect, row Vincent AI | Without participant fixed effects |  | 4.25 | 1.55 |  |  |  | 767 | 0.23 * | 0.23 | regression_coefficient | points | 0.13 |  |  | * |  | participant | p. 10 ✓ “Organization 4.25 767 Vincent AI 0.23 ∗ (0.13) 0.25 ∗ (0.13” |  |

*Why E_T_V_O4_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_T_o_O4_pooled — In Pooled tasks, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_o_O4_pooled_main | main | Table 3, col With participant FEs Effect, row o1-preview | With participant fixed effects |  | 4.25 | 1.55 |  |  |  | 767 | 0.63 *** | 0.63 | regression_coefficient | points | 0.12 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.62 *** \| (0.12) \| 0.63 *** \| (0.12)” |  |
| E_T_o_O4_pooled_supp | supporting | Table 3, col W/o participant FEs Effect, row o1-preview | Without participant fixed effects |  | 4.25 | 1.55 |  |  |  | 767 | 0.62 *** | 0.62 | regression_coefficient | points | 0.12 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.62 *** \| (0.12) \| 0.63 *** \| (0.12)” |  |

*Why E_T_o_O4_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_T_V_O5_pooled — In Pooled tasks, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_V_O5_pooled_main | main | Table 3, col With participant FEs Effect, row Vincent AI | With participant fixed effects |  | 4.24 | 1.37 |  |  |  | 766 | 0.47 *** | 0.47 | regression_coefficient | points | 0.1 |  |  | *** |  | participant | p. 10 ✓ “Clarity 4.24 766 Vincent AI 0.46 ∗∗∗ (0.09) 0.47 ∗∗∗ (0.10” |  |
| E_T_V_O5_pooled_supp | supporting | Table 3, col W/o participant FEs Effect, row Vincent AI | Without participant fixed effects |  | 4.24 | 1.37 |  |  |  | 766 | 0.46 *** | 0.46 | regression_coefficient | points | 0.09 |  |  | *** |  | participant | p. 10 ✓ “Clarity 4.24 766 Vincent AI 0.46 ∗∗∗ (0.09) 0.47 ∗∗∗ (0.10” |  |

*Why E_T_V_O5_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_T_o_O5_pooled — In Pooled tasks, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_o_O5_pooled_main | main | Table 3, col With participant FEs Effect, row o1-preview | With participant fixed effects |  | 4.24 | 1.37 |  |  |  | 766 | 0.61 *** | 0.61 | regression_coefficient | points | 0.1 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.60 *** \| (0.10) \| 0.61 *** \| (0.10)” |  |
| E_T_o_O5_pooled_supp | supporting | Table 3, col W/o participant FEs Effect, row o1-preview | Without participant fixed effects |  | 4.24 | 1.37 |  |  |  | 766 | 0.60 *** | 0.6 | regression_coefficient | points | 0.1 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.60 *** \| (0.10) \| 0.61 *** \| (0.10)” |  |

*Why E_T_o_O5_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_T_V_O6_pooled — In Pooled tasks, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_V_O6_pooled_main | main | Table 3, col With participant FEs Effect, row Vincent AI | With participant fixed effects |  | 4.32 | 1.76 |  |  |  | 767 | 0.43 *** | 0.43 | regression_coefficient | points | 0.14 |  |  | *** |  | participant | p. 10 ✓ “Professionalism 4.32 767 Vincent AI 0.42 ∗∗∗ (0.14) 0.43 ∗∗∗ (0.14” |  |
| E_T_V_O6_pooled_supp | supporting | Table 3, col W/o participant FEs Effect, row Vincent AI | Without participant fixed effects |  | 4.32 | 1.76 |  |  |  | 767 | 0.42 *** | 0.42 | regression_coefficient | points | 0.14 |  |  | *** |  | participant | p. 10 ✓ “Professionalism 4.32 767 Vincent AI 0.42 ∗∗∗ (0.14) 0.43 ∗∗∗ (0.14” |  |

*Why E_T_V_O6_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_T_o_O6_pooled — In Pooled tasks, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_o_O6_pooled_main | main | Table 3, col With participant FEs Effect, row o1-preview | With participant fixed effects |  | 4.32 | 1.76 |  |  |  | 767 | 0.95 *** | 0.95 | regression_coefficient | points | 0.13 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.95 *** \| (0.12) \| 0.95 *** \| (0.13)” |  |
| E_T_o_O6_pooled_supp | supporting | Table 3, col W/o participant FEs Effect, row o1-preview | Without participant fixed effects |  | 4.32 | 1.76 |  |  |  | 767 | 0.95 *** | 0.95 | regression_coefficient | points | 0.12 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.95 *** \| (0.12) \| 0.95 *** \| (0.13)” |  |

*Why E_T_o_O6_pooled_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_Fig14_o1 — In Pooled tasks, o1-preview versus No AI on Productivity, for by First-Year Law School GPA.

*No estimate mapped.*

### E_Fig15_o1 — In Pooled tasks, o1-preview versus No AI on Total score, for by First-Year Law School GPA.

*No estimate mapped.*

### E_Fig16_V — In Pooled tasks, Vincent AI versus No AI on Productivity, for by First-Year Law School GPA.

*No estimate mapped.*

### E_Fig17_V — In Pooled tasks, Vincent AI versus No AI on Total score, for by First-Year Law School GPA.

*No estimate mapped.*

### E_Fig18_o1 — In Pooled tasks, o1-preview versus No AI on Standardized performance, for by baseline No-AI performance.

*No estimate mapped.*

### E_Fig19_V — In Pooled tasks, Vincent AI versus No AI on Standardized performance, for by baseline No-AI performance.

*No estimate mapped.*

### E_survey_O12 — In Post-experiment survey, o1-preview versus Vincent AI (reference) on Intended future use.

*No estimate mapped.*

### E_survey_O13 — In Post-experiment survey, o1-preview versus Vincent AI (reference) on Self-assessed improvement.

*No estimate mapped.*

### E_survey_O14 — In Post-experiment survey, o1-preview versus Vincent AI (reference) on Satisfaction.

*No estimate mapped.*

### E_survey_O15 — In Post-experiment survey, o1-preview versus Vincent AI (reference) on Perceived quality impact.

*No estimate mapped.*

### E_survey_O16 — In Post-experiment survey, o1-preview versus Vincent AI (reference) on Perceived speed impact.

*No estimate mapped.*

### E_survey_O17 — In Post-experiment survey, o1-preview versus Vincent AI (reference) on Perceived helpfulness.

*No estimate mapped.*

### E_T1_V_O1 — In Draft client email, Vincent AI versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_V_O1_main | main | Table 4, col With participant FEs Effect, row Vincent AI | With participant fixed effects |  | 3.86 | 1.7 |  |  |  | 675 | 0.28* | 0.28 | regression_coefficient | points | 0.16 |  |  | * |  | participant | p. 11 ✓ “Draft client email 3.86 675 Vincent AI 0.68** (0.30) 0.28* (0.16” |  |
| E_T1_V_O1_supp | supporting | Table 4, col W/o participant FEs Effect, row Vincent AI | Without participant fixed effects |  | 3.86 | 1.7 |  |  |  | 675 | 0.68** | 0.68 | regression_coefficient | points | 0.3 |  |  | ** |  | participant | p. 11 ✓ “Draft client email 3.86 675 Vincent AI 0.68** (0.30) 0.28* (0.16” |  |

*Why E_T1_V_O1_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_T1_o_O1 — In Draft client email, o1-preview versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_o_O1_main | main | Table 4, col With participant FEs Effect, row o1-preview | With participant fixed effects |  | 3.86 | 1.7 |  |  |  | 675 | 0.56* | 0.56 | regression_coefficient | points | 0.29 |  |  | * |  | participant | p. 11 ✓ “o1-preview \| 0.37 \| (0.29) \| 0.56* \| (0.29)” |  |
| E_T1_o_O1_supp | supporting | Table 4, col W/o participant FEs Effect, row o1-preview | Without participant fixed effects |  | 3.86 | 1.7 |  |  |  | 675 | 0.37 | 0.37 | regression_coefficient | points | 0.29 |  |  |  |  | participant | p. 11 ✓ “o1-preview \| 0.37 \| (0.29) \| 0.56* \| (0.29)” |  |

*Why E_T1_o_O1_main is the main estimate:* The text states that the fixed-effects specification is preferred.

### E_T1_V_O2 — In Draft client email, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_V_O2_main | main | Table 5, col Effect, row Vincent AI | With participant fixed effects |  | 3.25 | 1.71 |  |  |  | 135 | (/C0 0.05) | -0.05 | regression_coefficient | points | 0.15 |  |  |  |  | participant | p. 14 ✓ “Draft client email 3.25 135 Vincent AI /C0 0.05 (0.15) /C0 1.6” |  |
| E_T1_V_O2_pct | supporting | Table 5, col % change, row Vincent AI | Percent change |  | 3.25 | 1.71 |  |  |  | 135 | (/C0 1.6%) | -1.6 | percent_change | percent |  |  |  |  |  | participant | p. 14 ✓ “Draft client email 3.25 135 Vincent AI /C0 0.05 (0.15) /C0 1.6” |  |

*Why E_T1_V_O2_main is the main estimate:* Only regression specification provided in this table.

### E_T1_o_O2 — In Draft client email, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_o_O2_main | main | Table 5, col Effect, row o1-preview | With participant fixed effects |  | 3.25 | 1.71 |  |  |  | 135 | (/C0 0.21) | -0.21 | regression_coefficient | points | 0.29 |  |  |  |  | participant | p. 14 ✓ “o1-preview \| (/C0 0.21) \| (0.29) \| (/C0 6.3%)” |  |
| E_T1_o_O2_pct | supporting | Table 5, col % change, row o1-preview | Percent change |  | 3.25 | 1.71 |  |  |  | 135 | (/C0 6.3%) | -6.3 | percent_change | percent |  |  |  |  |  | participant | p. 14 ✓ “o1-preview \| (/C0 0.21) \| (0.29) \| (/C0 6.3%)” |  |

*Why E_T1_o_O2_main is the main estimate:* Only regression specification provided in this table.

### E_T1_V_O3 — In Draft client email, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_V_O3_main | main | Table 6, col Effect, row Vincent AI | With participant fixed effects |  | 3.64 | 1.62 |  |  |  | 135 | 0.04 | 0.04 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 15 ✓ “Draft client email 3.64 135 Vincent AI 0.04 (0.32) +1.1” |  |
| E_T1_V_O3_pct | supporting | Table 6, col % change, row Vincent AI | Percent change |  | 3.64 | 1.62 |  |  |  | 135 | +1.1% | 1.1 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft client email 3.64 135 Vincent AI 0.04 (0.32) +1.1” |  |

*Why E_T1_V_O3_main is the main estimate:* Only regression specification provided in this table.

### E_T1_o_O3 — In Draft client email, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_o_O3_main | main | Table 6, col Effect, row o1-preview | With participant fixed effects |  | 3.64 | 1.62 |  |  |  | 135 | (/C0 0.02) | -0.02 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 15 ✓ “o1-preview \| (/C0 0.02) \| (0.32) \| (/C0 0.5%)” |  |
| E_T1_o_O3_pct | supporting | Table 6, col % change, row o1-preview | Percent change |  | 3.64 | 1.62 |  |  |  | 135 | (/C0 0.5%) | -0.5 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “o1-preview \| (/C0 0.02) \| (0.32) \| (/C0 0.5%)” |  |

*Why E_T1_o_O3_main is the main estimate:* Only regression specification provided in this table.

### E_T1_V_O4 — In Draft client email, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_V_O4_main | main | Table 7, col Effect, row Vincent AI | With participant fixed effects |  | 4.05 | 1.6 |  |  |  | 135 | 0.08 | 0.08 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 15 ✓ “Draft client email 4.05 135 Vincent AI 0.08 (0.32) +2.1” |  |
| E_T1_V_O4_pct | supporting | Table 7, col % change, row Vincent AI | Percent change |  | 4.05 | 1.6 |  |  |  | 135 | +2.1% | 2.1 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft client email 4.05 135 Vincent AI 0.08 (0.32) +2.1” |  |

*Why E_T1_V_O4_main is the main estimate:* Only regression specification provided in this table.

### E_T1_o_O4 — In Draft client email, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_o_O4_main | main | Table 7, col Effect, row o1-preview | With participant fixed effects |  | 4.05 | 1.6 |  |  |  | 135 | 0.49 | 0.49 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 15 ✓ “o1-preview \| 0.49 \| (0.32) \| +12.1%” |  |
| E_T1_o_O4_pct | supporting | Table 7, col % change, row o1-preview | Percent change |  | 4.05 | 1.6 |  |  |  | 135 | +12.1% | 12.1 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “o1-preview \| 0.49 \| (0.32) \| +12.1%” |  |

*Why E_T1_o_O4_main is the main estimate:* Only regression specification provided in this table.

### E_T1_V_O5 — In Draft client email, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_V_O5_main | main | Table 8, col Effect, row Vincent AI | With participant fixed effects |  | 4.11 | 1.47 |  |  |  | 135 | 0.58* | 0.58 | regression_coefficient | points | 0.32 |  |  | * |  | participant | p. 16 ✓ “Draft client email 4.11 135 Vincent AI 0.58* (0.32) +14.2” |  |
| E_T1_V_O5_pct | supporting | Table 8, col % change, row Vincent AI | Percent change |  | 4.11 | 1.47 |  |  |  | 135 | +14.2% | 14.2 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft client email 4.11 135 Vincent AI 0.58* (0.32) +14.2” |  |

*Why E_T1_V_O5_main is the main estimate:* Only regression specification provided in this table.

### E_T1_o_O5 — In Draft client email, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_o_O5_main | main | Table 8, col Effect, row o1-preview | With participant fixed effects |  | 4.11 | 1.47 |  |  |  | 135 | 1.27*** | 1.27 | regression_coefficient | points | 0.32 |  |  | *** |  | participant | p. 16 ✓ “o1-preview \| 1.27*** \| (0.32) \| +30.9%” |  |
| E_T1_o_O5_pct | supporting | Table 8, col % change, row o1-preview | Percent change |  | 4.11 | 1.47 |  |  |  | 135 | +30.9% | 30.9 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “o1-preview \| 1.27*** \| (0.32) \| +30.9%” |  |

*Why E_T1_o_O5_main is the main estimate:* Only regression specification provided in this table.

### E_T1_V_O6 — In Draft client email, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_V_O6_main | main | Table 9, col Effect, row Vincent AI | With participant fixed effects |  | 4.3 | 1.95 |  |  |  | 135 | 0.36 | 0.36 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 16 ✓ “Draft client email 4.30 135 Vincent AI 0.36 (0.32) +8.3” |  |
| E_T1_V_O6_pct | supporting | Table 9, col % change, row Vincent AI | Percent change |  | 4.3 | 1.95 |  |  |  | 135 | +8.3% | 8.3 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft client email 4.30 135 Vincent AI 0.36 (0.32) +8.3” |  |

*Why E_T1_V_O6_main is the main estimate:* Only regression specification provided in this table.

### E_T1_o_O6 — In Draft client email, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_o_O6_main | main | Table 9, col Effect, row o1-preview | With participant fixed effects |  | 4.3 | 1.95 |  |  |  | 135 | 1.26*** | 1.26 | regression_coefficient | points | 0.32 |  |  | *** |  | participant | p. 16 ✓ “o1-preview \| 1.26*** \| (0.32) \| +29.3%” |  |
| E_T1_o_O6_pct | supporting | Table 9, col % change, row o1-preview | Percent change |  | 4.3 | 1.95 |  |  |  | 135 | +29.3% | 29.3 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “o1-preview \| 1.26*** \| (0.32) \| +29.3%” |  |

*Why E_T1_o_O6_main is the main estimate:* Only regression specification provided in this table.

### E_T1_V_O7 — In Draft client email, Vincent AI versus No AI on Total score.

*No estimate mapped.*

### E_T1_o_O7 — In Draft client email, o1-preview versus No AI on Total score.

*No estimate mapped.*

### E_T1_V_O8 — In Draft client email, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### E_T1_o_O8 — In Draft client email, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### E_T1_V_O9 — In Draft client email, Vincent AI versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_V_O9_main | main | Table 10, col Effect, row Draft client email / Vincent AI | Participant fixed effects |  | 0.84 | 0.16 |  |  |  | 134 | (/C0 0.17***) | -0.17 | regression_coefficient | fraction of allotted time | 0.03 |  |  |  |  | participant level | p. 18 ✓ “\| Draft client email \| 0.84 \| 134 \| Vincent AI \| (/C0 0.17***) \| (0.03) \| (/C0 20.2%) \|” |  |
| E_T1_V_O9_pct | supporting | Table 10, col % change, row Draft client email / Vincent AI | Percentage change relative to control mean |  | 0.84 | 0.16 |  |  |  | 134 | (/C0 20.2%) | -20.2 | percent_change | percent |  |  |  |  |  | participant level | p. 18 ✓ “\| Draft client email \| 0.84 \| 134 \| Vincent AI \| (/C0 0.17***) \| (0.03) \| (/C0 20.2%) \|” |  |

*Why E_T1_V_O9_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T1_o_O9 — In Draft client email, o1-preview versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_o_O9_main | main | Table 10, col Effect, row Draft client email / o1-preview | Participant fixed effects |  | 0.84 | 0.16 |  |  |  | 134 | (/C0 0.05) | -0.05 | regression_coefficient | fraction of allotted time | 0.06 |  |  |  |  | participant level | p. 18 ✓ “\|  \| (0.16) \|  \| o1-preview \| (/C0 0.05) \| (0.06) \| (/C0 6.4%) \|” |  |
| E_T1_o_O9_pct | supporting | Table 10, col % change, row Draft client email / o1-preview | Percentage change relative to control mean |  | 0.84 | 0.16 |  |  |  | 134 | (/C0 6.4%) | -6.4 | percent_change | percent |  |  |  |  |  | participant level | p. 18 ✓ “\|  \| (0.16) \|  \| o1-preview \| (/C0 0.05) \| (0.06) \| (/C0 6.4%) \|” |  |

*Why E_T1_o_O9_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T1_V_O10 — In Draft client email, Vincent AI versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T1_o_O10 — In Draft client email, o1-preview versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T1_V_O11 — In Draft client email, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_V_O11_main | main | Table 12, col Effect, row Draft client email / Vincent AI | Participant fixed effects |  | 23.57 | 10.7 |  |  |  | 134 | 17.16*** | 17.16 | regression_coefficient | points per fraction of time | 3.21 |  |  |  |  | participant level | p. 22 ✓ “\| Draft client email \| 23.57 \| 134 \| Vincent AI \| 17.16*** \| (3.21) \| +72.8% \|” |  |
| E_T1_V_O11_pct | supporting | Table 12, col % change, row Draft client email / Vincent AI | Percentage change relative to control mean |  | 23.57 | 10.7 |  |  |  | 134 | +72.8% | 72.8 | percent_change | percent |  |  |  |  |  | participant level | p. 22 ✓ “\| Draft client email \| 23.57 \| 134 \| Vincent AI \| 17.16*** \| (3.21) \| +72.8% \|” |  |

*Why E_T1_V_O11_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T1_o_O11 — In Draft client email, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_o_O11_main | main | Table 12, col Effect, row Draft client email / o1-preview | Participant fixed effects |  | 23.57 | 10.7 |  |  |  | 134 | 4.97 | 4.97 | regression_coefficient | points per fraction of time | 6.5 |  |  |  |  | participant level | p. 22 ✓ “\|  \| (10.70) \|  \| o1-preview \| 4.97 \| (6.50) \| +21.1% \|” |  |
| E_T1_o_O11_pct | supporting | Table 12, col % change, row Draft client email / o1-preview | Percentage change relative to control mean |  | 23.57 | 10.7 |  |  |  | 134 | +21.1% | 21.1 | percent_change | percent |  |  |  |  |  | participant level | p. 22 ✓ “\|  \| (10.70) \|  \| o1-preview \| 4.97 \| (6.50) \| +21.1% \|” |  |

*Why E_T1_o_O11_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T1_survey — In Draft client email, o1-preview versus Vincent AI (reference) on Perceived helpfulness.

*No estimate mapped.*

### E_T2_V_O1 — In Draft legal memo, Vincent AI versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_V_O1_main | main | Table 4, col With participant FEs Effect, row Draft legal memo / Vincent AI | Participant fixed effects |  | 3.46 | 1.41 |  |  |  | 625 | 0.23 | 0.23 | regression_coefficient | points | 0.23 |  |  |  |  | participant level | p. 11 ✓ “\| Draft legal memo \| 3.46 \| 625 \| Vincent AI \| 0.38 \| (0.23) \| 0.23 \| (0.23) \|” |  |
| E_T2_V_O1_robustness | supporting | Table 4, col W/o participant FEs Effect, row Draft legal memo / Vincent AI | No participant fixed effects |  | 3.46 | 1.41 |  |  |  | 625 | 0.38 | 0.38 | regression_coefficient | points | 0.23 |  |  |  |  | participant level | p. 11 ✓ “\| Draft legal memo \| 3.46 \| 625 \| Vincent AI \| 0.38 \| (0.23) \| 0.23 \| (0.23) \|” |  |

*Why E_T2_V_O1_main is the main estimate:* The text designates the specification that includes participant fixed effects as the preferred model.

### E_T2_o_O1 — In Draft legal memo, o1-preview versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_o_O1_main | main | Table 4, col With participant FEs Effect, row Draft legal memo / o1-preview | Participant fixed effects |  | 3.46 | 1.41 |  |  |  | 625 | 0.10 | 0.1 | regression_coefficient | points | 0.28 |  |  |  |  | participant level | p. 11 ✓ “\|  \| (1.41) \|  \| o1-preview \| 0.72*** \| (0.23) \| 0.10 \| (0.28) \|” |  |
| E_T2_o_O1_robustness | supporting | Table 4, col W/o participant FEs Effect, row Draft legal memo / o1-preview | No participant fixed effects |  | 3.46 | 1.41 |  |  |  | 625 | 0.72*** | 0.72 | regression_coefficient | points | 0.23 |  |  |  |  | participant level | p. 11 ✓ “\|  \| (1.41) \|  \| o1-preview \| 0.72*** \| (0.23) \| 0.10 \| (0.28) \|” |  |

*Why E_T2_o_O1_main is the main estimate:* The text designates the specification that includes participant fixed effects as the preferred model.

### E_T2_V_O2 — In Draft legal memo, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_V_O2_main | main | Table 5, col Effect, row Draft legal memo / Vincent AI | Participant fixed effects |  | 3.02 | 1.2 |  |  |  | 125 | 0.09 | 0.09 | regression_coefficient | points | 0.32 |  |  |  |  | participant level | p. 14 ✓ “\| Draft legal memo \| 3.02 \| 125 \| Vincent AI \| 0.09 \| (0.32) \| +3.0% \|” |  |
| E_T2_V_O2_pct | supporting | Table 5, col % change, row Draft legal memo / Vincent AI | Percentage change relative to control mean |  | 3.02 | 1.2 |  |  |  | 125 | +3.0% | 3.0 | percent_change | percent |  |  |  |  |  | participant level | p. 14 ✓ “\| Draft legal memo \| 3.02 \| 125 \| Vincent AI \| 0.09 \| (0.32) \| +3.0% \|” |  |

*Why E_T2_V_O2_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_o_O2 — In Draft legal memo, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_o_O2_main | main | Table 5, col Effect, row Draft legal memo / o1-preview | Participant fixed effects |  | 3.02 | 1.2 |  |  |  | 125 | (/C0 0.67**) | -0.67 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 14 ✓ “\|  \| (1.20) \|  \| o1-preview \| (/C0 0.67**) \| (0.33) \| (/C0 22.1%) \|” |  |
| E_T2_o_O2_pct | supporting | Table 5, col % change, row Draft legal memo / o1-preview | Percentage change relative to control mean |  | 3.02 | 1.2 |  |  |  | 125 | (/C0 22.1%) | -22.1 | percent_change | percent |  |  |  |  |  | participant level | p. 14 ✓ “\|  \| (1.20) \|  \| o1-preview \| (/C0 0.67**) \| (0.33) \| (/C0 22.1%) \|” |  |

*Why E_T2_o_O2_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_V_O3 — In Draft legal memo, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_V_O3_main | main | Table 6, col Effect, row Draft legal memo / Vincent AI | Participant fixed effects |  | 3.16 | 1.13 |  |  |  | 125 | 0.16 | 0.16 | regression_coefficient | points | 0.32 |  |  |  |  | participant level | p. 15 ✓ “\| Draft legal memo \| 3.16 \| 125 \| Vincent AI \| 0.16 \| (0.32) \| +5.0% \|” |  |
| E_T2_V_O3_pct | supporting | Table 6, col % change, row Draft legal memo / Vincent AI | Percentage change relative to control mean |  | 3.16 | 1.13 |  |  |  | 125 | +5.0% | 5.0 | percent_change | percent |  |  |  |  |  | participant level | p. 15 ✓ “\| Draft legal memo \| 3.16 \| 125 \| Vincent AI \| 0.16 \| (0.32) \| +5.0% \|” |  |

*Why E_T2_V_O3_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_o_O3 — In Draft legal memo, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_o_O3_main | main | Table 6, col Effect, row Draft legal memo / o1-preview | Participant fixed effects |  | 3.16 | 1.13 |  |  |  | 125 | (/C0 0.24) | -0.24 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “\|  \| (1.13) \|  \| o1-preview \| (/C0 0.24) \| (0.33) \| (/C0 7.7%) \|” |  |
| E_T2_o_O3_pct | supporting | Table 6, col % change, row Draft legal memo / o1-preview | Percentage change relative to control mean |  | 3.16 | 1.13 |  |  |  | 125 | (/C0 7.7%) | -7.7 | percent_change | percent |  |  |  |  |  | participant level | p. 15 ✓ “\|  \| (1.13) \|  \| o1-preview \| (/C0 0.24) \| (0.33) \| (/C0 7.7%) \|” |  |

*Why E_T2_o_O3_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_V_O4 — In Draft legal memo, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_V_O4_main | main | Table 7, col Effect, row Draft legal memo / Vincent AI | Participant fixed effects |  | 4.14 | 1.57 |  |  |  | 125 | (/C0 0.07) | -0.07 | regression_coefficient | points | 0.32 |  |  |  |  | participant level | p. 15 ✓ “\| Draft legal memo \| 4.14 \| 125 \| Vincent AI \| (/C0 0.07) \| (0.32) \| (/C0 1.8%) \|” |  |
| E_T2_V_O4_pct | supporting | Table 7, col % change, row Draft legal memo / Vincent AI | Percentage change relative to control mean |  | 4.14 | 1.57 |  |  |  | 125 | (/C0 1.8%) | -1.8 | percent_change | percent |  |  |  |  |  | participant level | p. 15 ✓ “\| Draft legal memo \| 4.14 \| 125 \| Vincent AI \| (/C0 0.07) \| (0.32) \| (/C0 1.8%) \|” |  |

*Why E_T2_V_O4_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_o_O4 — In Draft legal memo, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_o_O4_main | main | Table 7, col Effect, row Draft legal memo / o1-preview | Participant fixed effects |  | 4.14 | 1.57 |  |  |  | 125 | 0.19 | 0.19 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “\|  \| (1.57) \|  \| o1-preview \| 0.19 \| (0.33) \| +4.6% \|” |  |
| E_T2_o_O4_pct | supporting | Table 7, col % change, row Draft legal memo / o1-preview | Percentage change relative to control mean |  | 4.14 | 1.57 |  |  |  | 125 | +4.6% | 4.6 | percent_change | percent |  |  |  |  |  | participant level | p. 15 ✓ “\|  \| (1.57) \|  \| o1-preview \| 0.19 \| (0.33) \| +4.6% \|” |  |

*Why E_T2_o_O4_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_V_O5 — In Draft legal memo, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_V_O5_main | main | Table 8, col Effect, row Draft legal memo / Vincent AI | Participant fixed effects |  | 3.35 | 1.33 |  |  |  | 125 | 0.55* | 0.55 | regression_coefficient | points | 0.32 |  |  |  |  | participant level | p. 16 ✓ “\| Draft legal memo \| 3.35 \| 125 \| Vincent AI \| 0.55* \| (0.32) \| +16.6% \|” |  |
| E_T2_V_O5_pct | supporting | Table 8, col % change, row Draft legal memo / Vincent AI | Percentage change relative to control mean |  | 3.35 | 1.33 |  |  |  | 125 | +16.6% | 16.6 | percent_change | percent |  |  |  |  |  | participant level | p. 16 ✓ “\| Draft legal memo \| 3.35 \| 125 \| Vincent AI \| 0.55* \| (0.32) \| +16.6% \|” |  |

*Why E_T2_V_O5_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_o_O5 — In Draft legal memo, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_o_O5_main | main | Table 8, col Effect, row Draft legal memo / o1-preview | Participant fixed effects |  | 3.35 | 1.33 |  |  |  | 125 | 0.16 | 0.16 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 16 ✓ “\|  \| (1.33) \|  \| o1-preview \| 0.16 \| (0.33) \| +4.8% \|” |  |
| E_T2_o_O5_pct | supporting | Table 8, col % change, row Draft legal memo / o1-preview | Percentage change relative to control mean |  | 3.35 | 1.33 |  |  |  | 125 | +4.8% | 4.8 | percent_change | percent |  |  |  |  |  | participant level | p. 16 ✓ “\|  \| (1.33) \|  \| o1-preview \| 0.16 \| (0.33) \| +4.8% \|” |  |

*Why E_T2_o_O5_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_V_O6 — In Draft legal memo, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_V_O6_main | main | Table 9, col Effect, row Draft legal memo / Vincent AI | Participant fixed effects |  | 3.63 | 1.56 |  |  |  | 125 | 0.44 | 0.44 | regression_coefficient | points | 0.32 |  |  |  |  | participant level | p. 16 ✓ “\| Draft legal memo \| 3.63 \| 125 \| Vincent AI \| 0.44 \| (0.32) \| +12.1% \|” |  |
| E_T2_V_O6_pct | supporting | Table 9, col % change, row Draft legal memo / Vincent AI | Percentage change relative to control mean |  | 3.63 | 1.56 |  |  |  | 125 | +12.1% | 12.1 | percent_change | percent |  |  |  |  |  | participant level | p. 16 ✓ “\| Draft legal memo \| 3.63 \| 125 \| Vincent AI \| 0.44 \| (0.32) \| +12.1% \|” |  |

*Why E_T2_V_O6_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_o_O6 — In Draft legal memo, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_o_O6_main | main | Table 9, col Effect, row Draft legal memo / o1-preview | Participant fixed effects |  | 3.63 | 1.56 |  |  |  | 125 | 0.68** | 0.68 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 16 ✓ “\|  \| (1.56) \|  \| o1-preview \| 0.68** \| (0.33) \| +18.6% \|” |  |
| E_T2_o_O6_pct | supporting | Table 9, col % change, row Draft legal memo / o1-preview | Percentage change relative to control mean |  | 3.63 | 1.56 |  |  |  | 125 | +18.6% | 18.6 | percent_change | percent |  |  |  |  |  | participant level | p. 16 ✓ “\|  \| (1.56) \|  \| o1-preview \| 0.68** \| (0.33) \| +18.6% \|” |  |

*Why E_T2_o_O6_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_V_O7 — In Draft legal memo, Vincent AI versus No AI on Total score.

*No estimate mapped.*

### E_T2_o_O7 — In Draft legal memo, o1-preview versus No AI on Total score.

*No estimate mapped.*

### E_T2_V_O8 — In Draft legal memo, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### E_T2_o_O8 — In Draft legal memo, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### E_T2_V_O9 — In Draft legal memo, Vincent AI versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_V_O9_main | main | Table 10, col Effect, row Draft legal memo / Vincent AI | Participant fixed effects |  | 0.76 | 0.19 |  |  |  | 124 | (/C0 0.18***) | -0.18 | regression_coefficient | fraction of allotted time | 0.05 |  |  |  |  | participant level | p. 18 ✓ “\| Draft legal memo \| 0.76 \| 124 \| Vincent AI \| (/C0 0.18***) \| (0.05) \| (/C0 23.5%) \|” |  |
| E_T2_V_O9_pct | supporting | Table 10, col % change, row Draft legal memo / Vincent AI | Percentage change relative to control mean |  | 0.76 | 0.19 |  |  |  | 124 | (/C0 23.5%) | -23.5 | percent_change | percent |  |  |  |  |  | participant level | p. 18 ✓ “\| Draft legal memo \| 0.76 \| 124 \| Vincent AI \| (/C0 0.18***) \| (0.05) \| (/C0 23.5%) \|” |  |

*Why E_T2_V_O9_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_o_O9 — In Draft legal memo, o1-preview versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_o_O9_main | main | Table 10, col Effect, row Draft legal memo / o1-preview | Participant fixed effects |  | 0.76 | 0.19 |  |  |  | 124 | (/C0 0.20***) | -0.2 | regression_coefficient | fraction of allotted time | 0.06 |  |  |  |  | participant level | p. 18 ✓ “\|  \| (0.19) \|  \| o1-preview \| (/C0 0.20***) \| (0.06) \| (/C0 25.7%) \|” |  |
| E_T2_o_O9_pct | supporting | Table 10, col % change, row Draft legal memo / o1-preview | Percentage change relative to control mean |  | 0.76 | 0.19 |  |  |  | 124 | (/C0 25.7%) | -25.7 | percent_change | percent |  |  |  |  |  | participant level | p. 18 ✓ “\|  \| (0.19) \|  \| o1-preview \| (/C0 0.20***) \| (0.06) \| (/C0 25.7%) \|” |  |

*Why E_T2_o_O9_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_V_O10 — In Draft legal memo, Vincent AI versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T2_o_O10 — In Draft legal memo, o1-preview versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T2_V_O11 — In Draft legal memo, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_V_O11_main | main | Table 12, col Effect, row Draft legal memo / Vincent AI | Participant fixed effects |  | 24.08 | 10.02 |  |  |  | 124 | 19.27*** | 19.27 | regression_coefficient | points per fraction of time | 6.0 |  |  |  |  | participant level | p. 22 ✓ “\| Draft legal memo \| 24.08 \| 124 \| Vincent AI \| 19.27*** \| (6.00) \| +80.0% \|” |  |
| E_T2_V_O11_pct | supporting | Table 12, col % change, row Draft legal memo / Vincent AI | Percentage change relative to control mean |  | 24.08 | 10.02 |  |  |  | 124 | +80.0% | 80.0 | percent_change | percent |  |  |  |  |  | participant level | p. 22 ✓ “\| Draft legal memo \| 24.08 \| 124 \| Vincent AI \| 19.27*** \| (6.00) \| +80.0% \|” |  |

*Why E_T2_V_O11_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_o_O11 — In Draft legal memo, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_o_O11_main | main | Table 12, col Effect, row Draft legal memo / o1-preview | Participant fixed effects |  | 24.08 | 10.02 |  |  |  | 124 | 25.86*** | 25.86 | regression_coefficient | points per fraction of time | 7.23 |  |  |  |  | participant level | p. 22 ✓ “\|  \| (10.02) \|  \| o1-preview \| 25.86*** \| (7.23) \| +107.4% \|” |  |
| E_T2_o_O11_pct | supporting | Table 12, col % change, row Draft legal memo / o1-preview | Percentage change relative to control mean |  | 24.08 | 10.02 |  |  |  | 124 | +107.4% | 107.4 | percent_change | percent |  |  |  |  |  | participant level | p. 22 ✓ “\|  \| (10.02) \|  \| o1-preview \| 25.86*** \| (7.23) \| +107.4% \|” |  |

*Why E_T2_o_O11_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T2_survey — In Draft legal memo, o1-preview versus Vincent AI (reference) on Perceived helpfulness.

*No estimate mapped.*

### E_T3_V_O1 — In Analysis of complaint, Vincent AI versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_V_O1_main | main | Table 4, col With participant FEs Effect, row Analysis of complaint / Vincent AI | Participant fixed effects |  | 4.88 | 1.32 |  |  |  | 635 | 1.00*** | 1.0 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 11 ✓ “\| Analysis of complaint \| 4.88 \| 635 \| Vincent AI \| 0.39* \| (0.22) \| 1.00*** \| (0.33) \|” |  |
| E_T3_V_O1_robustness | supporting | Table 4, col W/o participant FEs Effect, row Analysis of complaint / Vincent AI | No participant fixed effects |  | 4.88 | 1.32 |  |  |  | 635 | 0.39* | 0.39 | regression_coefficient | points | 0.22 |  |  |  |  | participant level | p. 11 ✓ “\| Analysis of complaint \| 4.88 \| 635 \| Vincent AI \| 0.39* \| (0.22) \| 1.00*** \| (0.33) \|” |  |

*Why E_T3_V_O1_main is the main estimate:* The text designates the specification that includes participant fixed effects as the preferred model.

### E_T3_o_O1 — In Analysis of complaint, o1-preview versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_o_O1_main | main | Table 4, col With participant FEs Effect, row Analysis of complaint / o1-preview | Participant fixed effects |  | 4.88 | 1.32 |  |  |  | 635 | 0.94*** | 0.94 | regression_coefficient | points | 0.3 |  |  |  |  | participant level | p. 11 ✓ “\|  \| (1.32) \|  \| o1-preview \| 0.50** \| (0.24) \| 0.94*** \| (0.30) \|” |  |
| E_T3_o_O1_robustness | supporting | Table 4, col W/o participant FEs Effect, row Analysis of complaint / o1-preview | No participant fixed effects |  | 4.88 | 1.32 |  |  |  | 635 | 0.50** | 0.5 | regression_coefficient | points | 0.24 |  |  |  |  | participant level | p. 11 ✓ “\|  \| (1.32) \|  \| o1-preview \| 0.50** \| (0.24) \| 0.94*** \| (0.30) \|” |  |

*Why E_T3_o_O1_main is the main estimate:* The text designates the specification that includes participant fixed effects as the preferred model.

### E_T3_V_O2 — In Analysis of complaint, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_V_O2_main | main | Table 5, col Effect, row Analysis of complaint / Vincent AI | Participant fixed effects |  | 5.1 | 1.26 |  |  |  | 127 | 0.95*** | 0.95 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 14 ✓ “\| Analysis of complaint \| 5.10 \| 127 \| Vincent AI \| 0.95*** \| (0.33) \| +18.6% \|” |  |
| E_T3_V_O2_pct | supporting | Table 5, col % change, row Analysis of complaint / Vincent AI | Percentage change relative to control mean |  | 5.1 | 1.26 |  |  |  | 127 | +18.6% | 18.6 | percent_change | percent |  |  |  |  |  | participant level | p. 14 ✓ “\| Analysis of complaint \| 5.10 \| 127 \| Vincent AI \| 0.95*** \| (0.33) \| +18.6% \|” |  |

*Why E_T3_V_O2_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T3_o_O2 — In Analysis of complaint, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_o_O2_main | main | Table 5, col Effect, row Analysis of complaint / o1-preview | Participant fixed effects |  | 5.1 | 1.26 |  |  |  | 127 | 0.98*** | 0.98 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 14 ✓ “\|  \| (1.26) \|  \| o1-preview \| 0.98*** \| (0.33) \| +19.2% \|” |  |
| E_T3_o_O2_pct | supporting | Table 5, col % change, row Analysis of complaint / o1-preview | Percentage change relative to control mean |  | 5.1 | 1.26 |  |  |  | 127 | +19.2% | 19.2 | percent_change | percent |  |  |  |  |  | participant level | p. 14 ✓ “\|  \| (1.26) \|  \| o1-preview \| 0.98*** \| (0.33) \| +19.2% \|” |  |

*Why E_T3_o_O2_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T3_V_O3 — In Analysis of complaint, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_V_O3_main | main | Table 6, col Effect, row Analysis of complaint / Vincent AI | Participant fixed effects |  | 4.62 | 1.39 |  |  |  | 127 | 1.02*** | 1.02 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “\| Analysis of complaint \| 4.62 \| 127 \| Vincent AI \| 1.02*** \| (0.33) \| +22.0% \|” |  |
| E_T3_V_O3_pct | supporting | Table 6, col % change, row Analysis of complaint / Vincent AI | Percentage change relative to control mean |  | 4.62 | 1.39 |  |  |  | 127 | +22.0% | 22.0 | percent_change | percent |  |  |  |  |  | participant level | p. 15 ✓ “\| Analysis of complaint \| 4.62 \| 127 \| Vincent AI \| 1.02*** \| (0.33) \| +22.0% \|” |  |

*Why E_T3_V_O3_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T3_o_O3 — In Analysis of complaint, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_o_O3_main | main | Table 6, col Effect, row Analysis of complaint / o1-preview | Participant fixed effects |  | 4.62 | 1.39 |  |  |  | 127 | 0.97*** | 0.97 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “\|  \| (1.39) \|  \| o1-preview \| 0.97*** \| (0.33) \| +20.9% \|” |  |
| E_T3_o_O3_pct | supporting | Table 6, col % change, row Analysis of complaint / o1-preview | Percentage change relative to control mean |  | 4.62 | 1.39 |  |  |  | 127 | +20.9% | 20.9 | percent_change | percent |  |  |  |  |  | participant level | p. 15 ✓ “\|  \| (1.39) \|  \| o1-preview \| 0.97*** \| (0.33) \| +20.9% \|” |  |

*Why E_T3_o_O3_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T3_V_O4 — In Analysis of complaint, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_V_O4_main | main | Table 7, col Effect, row Analysis of complaint / Vincent AI | Participant fixed effects |  | 4.8 | 1.26 |  |  |  | 127 | 1.16*** | 1.16 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “\| Analysis of complaint \| 4.80 \| 127 \| Vincent AI \| 1.16*** \| (0.33) \| +24.2% \|” |  |
| E_T3_V_O4_pct | supporting | Table 7, col % change, row Analysis of complaint / Vincent AI | Percentage change relative to control mean |  | 4.8 | 1.26 |  |  |  | 127 | +24.2% | 24.2 | percent_change | percent |  |  |  |  |  | participant level | p. 15 ✓ “\| Analysis of complaint \| 4.80 \| 127 \| Vincent AI \| 1.16*** \| (0.33) \| +24.2% \|” |  |

*Why E_T3_V_O4_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T3_o_O4 — In Analysis of complaint, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_o_O4_main | main | Table 7, col Effect, row Analysis of complaint / o1-preview | Participant fixed effects |  | 4.8 | 1.26 |  |  |  | 127 | 1.05*** | 1.05 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “\|  \| (1.26) \|  \| o1-preview \| 1.05*** \| (0.33) \| +21.8% \|” |  |
| E_T3_o_O4_pct | supporting | Table 7, col % change, row Analysis of complaint / o1-preview | Percentage change relative to control mean |  | 4.8 | 1.26 |  |  |  | 127 | +21.8% | 21.8 | percent_change | percent |  |  |  |  |  | participant level | p. 15 ✓ “\|  \| (1.26) \|  \| o1-preview \| 1.05*** \| (0.33) \| +21.8% \|” |  |

*Why E_T3_o_O4_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T3_V_O5 — In Analysis of complaint, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_V_O5_main | main | Table 8, col Effect, row Analysis of complaint / Vincent AI | Participant fixed effects |  | 5.05 | 1.15 |  |  |  | 127 | 0.84** | 0.84 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 16 ✓ “\| Analysis of complaint \| 5.05 \| 127 \| Vincent AI \| 0.84** \| (0.33) \| +16.7% \|” |  |
| E_T3_V_O5_pct | supporting | Table 8, col % change, row Analysis of complaint / Vincent AI | Percentage change relative to control mean |  | 5.05 | 1.15 |  |  |  | 127 | +16.7% | 16.7 | percent_change | percent |  |  |  |  |  | participant level | p. 16 ✓ “\| Analysis of complaint \| 5.05 \| 127 \| Vincent AI \| 0.84** \| (0.33) \| +16.7% \|” |  |

*Why E_T3_V_O5_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T3_o_O5 — In Analysis of complaint, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_o_O5_main | main | Table 8, col Effect, row Analysis of complaint / o1-preview | Participant fixed effects |  | 5.05 | 1.15 |  |  |  | 127 | 0.71** | 0.71 | regression_coefficient | points | 0.33 |  |  |  |  | participant level | p. 16 ✓ “\|  \| (1.15) \|  \| o1-preview \| 0.71** \| (0.33) \| +14.0% \|” |  |
| E_T3_o_O5_pct | supporting | Table 8, col % change, row Analysis of complaint / o1-preview | Percentage change relative to control mean |  | 5.05 | 1.15 |  |  |  | 127 | +14.0% | 14.0 | percent_change | percent |  |  |  |  |  | participant level | p. 16 ✓ “\|  \| (1.15) \|  \| o1-preview \| 0.71** \| (0.33) \| +14.0% \|” |  |

*Why E_T3_o_O5_main is the main estimate:* The regression coefficient with participant fixed effects is the main treatment effect.

### E_T3_V_O6 — In Analysis of complaint, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_V_O6_1 | main | Table 9, col Effect, row Analysis of complaint | Participant fixed effects |  | 4.83 | 1.52 |  |  |  | 127 | 1.41*** | 1.41 | regression_coefficient | points | 0.33 |  |  | *** |  | participant | p. 16 ✓ “Analysis of complaint \| 4.83 \| 127 \| Vincent AI \| 1.41*** \| (0.33) \| +29.2%” |  |
| E_T3_V_O6_2 | supporting | Table 9, col % change, row Analysis of complaint | Participant fixed effects, expressed as percentage change |  | 4.83 | 1.52 |  |  |  | 127 | +29.2% | 29.2 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Analysis of complaint \| 4.83 \| 127 \| Vincent AI \| 1.41*** \| (0.33) \| +29.2%” |  |

*Why E_T3_V_O6_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T3_o_O6 — In Analysis of complaint, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_o_O6_1 | main | Table 9, col Effect, row Analysis of complaint | Participant fixed effects |  | 4.83 | 1.52 |  |  |  | 127 | 1.40*** | 1.4 | regression_coefficient | points | 0.33 |  |  | *** |  | participant | p. 16 ✓ “ \| (1.52) \|  \| o1-preview \| 1.40*** \| (0.33) \| +28.9%” |  |
| E_T3_o_O6_2 | supporting | Table 9, col % change, row Analysis of complaint | Participant fixed effects, expressed as percentage change |  | 4.83 | 1.52 |  |  |  | 127 | +28.9% | 28.9 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “ \| (1.52) \|  \| o1-preview \| 1.40*** \| (0.33) \| +28.9%” |  |

*Why E_T3_o_O6_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T3_V_O7 — In Analysis of complaint, Vincent AI versus No AI on Total score.

*No estimate mapped.*

### E_T3_o_O7 — In Analysis of complaint, o1-preview versus No AI on Total score.

*No estimate mapped.*

### E_T3_V_O8 — In Analysis of complaint, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### E_T3_o_O8 — In Analysis of complaint, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### E_T3_V_O9 — In Analysis of complaint, Vincent AI versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_V_O9_1 | main | Table 10, col Effect, row Analysis of complaint | Participant fixed effects |  | 0.89 | 0.14 |  |  |  | 126 | (/C0 0.25***) | -0.25 | regression_coefficient | fraction | 0.05 |  |  | *** |  | participant | p. 18 ✓ “Analysis of complaint \| 0.89 \| 126 \| Vincent AI \| (/C0 0.25***) \| (0.05) \| (/C0 27.6%)” |  |
| E_T3_V_O9_2 | supporting | Table 10, col % change, row Analysis of complaint | Participant fixed effects, expressed as percentage change |  | 0.89 | 0.14 |  |  |  | 126 | (/C0 27.6%) | -27.6 | percent_change | percent |  |  |  |  |  | participant | p. 18 ✓ “Analysis of complaint \| 0.89 \| 126 \| Vincent AI \| (/C0 0.25***) \| (0.05) \| (/C0 27.6%)” |  |

*Why E_T3_V_O9_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T3_o_O9 — In Analysis of complaint, o1-preview versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_o_O9_1 | main | Table 10, col Effect, row Analysis of complaint | Participant fixed effects |  | 0.89 | 0.14 |  |  |  | 126 | (/C0 0.22***) | -0.22 | regression_coefficient | fraction | 0.05 |  |  | *** |  | participant | p. 18 ✓ “ \| (0.14) \|  \| o1-preview \| (/C0 0.22***) \| (0.05) \| (/C0 25.1%)” |  |
| E_T3_o_O9_2 | supporting | Table 10, col % change, row Analysis of complaint | Participant fixed effects, expressed as percentage change |  | 0.89 | 0.14 |  |  |  | 126 | (/C0 25.1%) | -25.1 | percent_change | percent |  |  |  |  |  | participant | p. 18 ✓ “ \| (0.14) \|  \| o1-preview \| (/C0 0.22***) \| (0.05) \| (/C0 25.1%)” |  |

*Why E_T3_o_O9_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T3_V_O10 — In Analysis of complaint, Vincent AI versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T3_o_O10 — In Analysis of complaint, o1-preview versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T3_V_O11 — In Analysis of complaint, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_V_O11_1 | main | Table 12, col Effect, row Analysis of complaint | Participant fixed effects |  | 28.55 | 9.63 |  |  |  | 126 | 26.08*** | 26.08 | regression_coefficient | score per fraction of time | 8.8 |  |  | *** |  | participant | p. 22 ✓ “Analysis of complaint \| 28.55 \| 126 \| Vincent AI \| 26.08*** \| (8.80) \| +91.4%” |  |
| E_T3_V_O11_2 | supporting | Table 12, col % change, row Analysis of complaint | Participant fixed effects, expressed as percentage change |  | 28.55 | 9.63 |  |  |  | 126 | +91.4% | 91.4 | percent_change | percent |  |  |  |  |  | participant | p. 22 ✓ “Analysis of complaint \| 28.55 \| 126 \| Vincent AI \| 26.08*** \| (8.80) \| +91.4%” |  |

*Why E_T3_V_O11_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T3_o_O11 — In Analysis of complaint, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_o_O11_1 | main | Table 12, col Effect, row Analysis of complaint | Participant fixed effects |  | 28.55 | 9.63 |  |  |  | 126 | 22.07*** | 22.07 | regression_coefficient | score per fraction of time | 6.35 |  |  | *** |  | participant | p. 22 ✓ “ \| (9.63) \|  \| o1-preview \| 22.07*** \| (6.35) \| +77.3%” |  |
| E_T3_o_O11_2 | supporting | Table 12, col % change, row Analysis of complaint | Participant fixed effects, expressed as percentage change |  | 28.55 | 9.63 |  |  |  | 126 | +77.3% | 77.3 | percent_change | percent |  |  |  |  |  | participant | p. 22 ✓ “ \| (9.63) \|  \| o1-preview \| 22.07*** \| (6.35) \| +77.3%” |  |

*Why E_T3_o_O11_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T3_survey — In Analysis of complaint, o1-preview versus Vincent AI (reference) on Perceived helpfulness.

*No estimate mapped.*

### E_T4_V_O1 — In Draft NDA, Vincent AI versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_V_O1_1 | supporting | Table 4, col W/o participant FEs Effect, row Draft NDA | Without participant fixed effects |  | 5.28 | 0.88 |  |  |  | 635 | 0.01 | 0.01 | regression_coefficient | points | 0.16 |  |  |  |  | participant | p. 11 ✓ “Draft NDA \| 5.28 \| 635 \| Vincent AI \| 0.01 \| (0.16) \| (/C0 0.43) \| (0.30)” |  |
| E_T4_V_O1_2 | main | Table 4, col With participant FEs Effect, row Draft NDA | With participant fixed effects |  | 5.28 | 0.88 |  |  |  | 635 | (/C0 0.43) | -0.43 | regression_coefficient | points | 0.3 |  |  |  |  | participant | p. 11 ✓ “Draft NDA \| 5.28 \| 635 \| Vincent AI \| 0.01 \| (0.16) \| (/C0 0.43) \| (0.30)” |  |

*Why E_T4_V_O1_2 is the main estimate:* The authors rely primarily on the participant fixed-effects specification to isolate the impact.

### E_T4_o_O1 — In Draft NDA, o1-preview versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_o_O1_1 | supporting | Table 4, col W/o participant FEs Effect, row Draft NDA | Without participant fixed effects |  | 5.28 | 0.88 |  |  |  | 635 | (/C0 0.22) | -0.22 | regression_coefficient | points | 0.17 |  |  |  |  | participant | p. 11 ✓ “ \| (0.88) \|  \| o1-preview \| (/C0 0.22) \| (0.17) \| (/C0 0.08) \| (0.29)” |  |
| E_T4_o_O1_2 | main | Table 4, col With participant FEs Effect, row Draft NDA | With participant fixed effects |  | 5.28 | 0.88 |  |  |  | 635 | (/C0 0.08) | -0.08 | regression_coefficient | points | 0.29 |  |  |  |  | participant | p. 11 ✓ “ \| (0.88) \|  \| o1-preview \| (/C0 0.22) \| (0.17) \| (/C0 0.08) \| (0.29)” |  |

*Why E_T4_o_O1_2 is the main estimate:* The authors rely primarily on the participant fixed-effects specification to isolate the impact.

### E_T4_V_O2 — In Draft NDA, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_V_O2_1 | main | Table 5, col Effect, row Draft NDA | Participant fixed effects |  | 5.7 | 0.8 |  |  |  | 127 | (/C0 0.60*) | -0.6 | regression_coefficient | points | 0.33 |  |  | * |  | participant | p. 14 ✓ “Draft NDA \| 5.70 \| 127 \| Vincent AI \| (/C0 0.60*) \| (0.33) \| (/C0 10.6%)” |  |
| E_T4_V_O2_2 | supporting | Table 5, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 5.7 | 0.8 |  |  |  | 127 | (/C0 10.6%) | -10.6 | percent_change | percent |  |  |  |  |  | participant | p. 14 ✓ “Draft NDA \| 5.70 \| 127 \| Vincent AI \| (/C0 0.60*) \| (0.33) \| (/C0 10.6%)” |  |

*Why E_T4_V_O2_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_o_O2 — In Draft NDA, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_o_O2_1 | main | Table 5, col Effect, row Draft NDA | Participant fixed effects |  | 5.7 | 0.8 |  |  |  | 127 | (/C0 0.05) | -0.05 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 14 ✓ “ \| (0.80) \|  \| o1-preview \| (/C0 0.05) \| (0.32) \| (/C0 0.9%)” |  |
| E_T4_o_O2_2 | supporting | Table 5, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 5.7 | 0.8 |  |  |  | 127 | (/C0 0.9%) | -0.9 | percent_change | percent |  |  |  |  |  | participant | p. 14 ✓ “ \| (0.80) \|  \| o1-preview \| (/C0 0.05) \| (0.32) \| (/C0 0.9%)” |  |

*Why E_T4_o_O2_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_V_O3 — In Draft NDA, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_V_O3_1 | main | Table 6, col Effect, row Draft NDA | Participant fixed effects |  | 4.93 | 0.91 |  |  |  | 127 | (/C0 0.66**) | -0.66 | regression_coefficient | points | 0.33 |  |  | ** |  | participant | p. 15 ✓ “Draft NDA \| 4.93 \| 127 \| Vincent AI \| (/C0 0.66**) \| (0.33) \| (/C0 13.3%)” |  |
| E_T4_V_O3_2 | supporting | Table 6, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 4.93 | 0.91 |  |  |  | 127 | (/C0 13.3%) | -13.3 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft NDA \| 4.93 \| 127 \| Vincent AI \| (/C0 0.66**) \| (0.33) \| (/C0 13.3%)” |  |

*Why E_T4_V_O3_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_o_O3 — In Draft NDA, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_o_O3_1 | main | Table 6, col Effect, row Draft NDA | Participant fixed effects |  | 4.93 | 0.91 |  |  |  | 127 | (/C0 0.02) | -0.02 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 15 ✓ “ \| (0.91) \|  \| o1-preview \| (/C0 0.02) \| (0.32) \| (/C0 0.3%)” |  |
| E_T4_o_O3_2 | supporting | Table 6, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 4.93 | 0.91 |  |  |  | 127 | (/C0 0.3%) | -0.3 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “ \| (0.91) \|  \| o1-preview \| (/C0 0.02) \| (0.32) \| (/C0 0.3%)” |  |

*Why E_T4_o_O3_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_V_O4 — In Draft NDA, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_V_O4_1 | main | Table 7, col Effect, row Draft NDA | Participant fixed effects |  | 5.05 | 0.79 |  |  |  | 127 | (/C0 0.49) | -0.49 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 15 ✓ “Draft NDA \| 5.05 \| 127 \| Vincent AI \| (/C0 0.49) \| (0.33) \| (/C0 9.7%)” |  |
| E_T4_V_O4_2 | supporting | Table 7, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 5.05 | 0.79 |  |  |  | 127 | (/C0 9.7%) | -9.7 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft NDA \| 5.05 \| 127 \| Vincent AI \| (/C0 0.49) \| (0.33) \| (/C0 9.7%)” |  |

*Why E_T4_V_O4_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_o_O4 — In Draft NDA, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_o_O4_1 | main | Table 7, col Effect, row Draft NDA | Participant fixed effects |  | 5.05 | 0.79 |  |  |  | 127 | (/C0 0.11) | -0.11 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 15 ✓ “ \| (0.79) \|  \| o1-preview \| (/C0 0.11) \| (0.32) \| (/C0 2.2%)” |  |
| E_T4_o_O4_2 | supporting | Table 7, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 5.05 | 0.79 |  |  |  | 127 | (/C0 2.2%) | -2.2 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “ \| (0.79) \|  \| o1-preview \| (/C0 0.11) \| (0.32) \| (/C0 2.2%)” |  |

*Why E_T4_o_O4_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_V_O5 — In Draft NDA, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_V_O5_1 | main | Table 8, col Effect, row Draft NDA | Participant fixed effects |  | 5.14 | 0.77 |  |  |  | 127 | (/C0 0.46) | -0.46 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 16 ✓ “Draft NDA \| 5.14 \| 127 \| Vincent AI \| (/C0 0.46) \| (0.33) \| (/C0 8.9%)” |  |
| E_T4_V_O5_2 | supporting | Table 8, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 5.14 | 0.77 |  |  |  | 127 | (/C0 8.9%) | -8.9 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft NDA \| 5.14 \| 127 \| Vincent AI \| (/C0 0.46) \| (0.33) \| (/C0 8.9%)” |  |

*Why E_T4_V_O5_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_o_O5 — In Draft NDA, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_o_O5_1 | main | Table 8, col Effect, row Draft NDA | Participant fixed effects |  | 5.14 | 0.77 |  |  |  | 127 | (/C0 0.07) | -0.07 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 16 ✓ “ \| (0.77) \|  \| o1-preview \| (/C0 0.07) \| (0.32) \| (/C0 1.4%)” |  |
| E_T4_o_O5_2 | supporting | Table 8, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 5.14 | 0.77 |  |  |  | 127 | (/C0 1.4%) | -1.4 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “ \| (0.77) \|  \| o1-preview \| (/C0 0.07) \| (0.32) \| (/C0 1.4%)” |  |

*Why E_T4_o_O5_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_V_O6 — In Draft NDA, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_V_O6_1 | main | Table 9, col Effect, row Draft NDA | Participant fixed effects |  | 5.58 | 0.91 |  |  |  | 127 | (/C0 0.33) | -0.33 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 16 ✓ “Draft NDA \| 5.58 \| 127 \| Vincent AI \| (/C0 0.33) \| (0.33) \| (/C0 6.0%)” |  |
| E_T4_V_O6_2 | supporting | Table 9, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 5.58 | 0.91 |  |  |  | 127 | (/C0 6.0%) | -6.0 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft NDA \| 5.58 \| 127 \| Vincent AI \| (/C0 0.33) \| (0.33) \| (/C0 6.0%)” |  |

*Why E_T4_V_O6_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_o_O6 — In Draft NDA, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_o_O6_1 | main | Table 9, col Effect, row Draft NDA | Participant fixed effects |  | 5.58 | 0.91 |  |  |  | 127 | (/C0 0.18) | -0.18 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 16 ✓ “ \| (0.91) \|  \| o1-preview \| (/C0 0.18) \| (0.32) \| (/C0 3.2%)” |  |
| E_T4_o_O6_2 | supporting | Table 9, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 5.58 | 0.91 |  |  |  | 127 | (/C0 3.2%) | -3.2 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “ \| (0.91) \|  \| o1-preview \| (/C0 0.18) \| (0.32) \| (/C0 3.2%)” |  |

*Why E_T4_o_O6_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_V_O7 — In Draft NDA, Vincent AI versus No AI on Total score.

*No estimate mapped.*

### E_T4_o_O7 — In Draft NDA, o1-preview versus No AI on Total score.

*No estimate mapped.*

### E_T4_V_O8 — In Draft NDA, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### E_T4_o_O8 — In Draft NDA, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### E_T4_V_O9 — In Draft NDA, Vincent AI versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_V_O9_1 | main | Table 10, col Effect, row Draft NDA | Participant fixed effects |  | 0.54 | 0.25 |  |  |  | 127 | (/C0 0.06) | -0.06 | regression_coefficient | fraction | 0.06 |  |  |  |  | participant | p. 18 ✓ “Draft NDA \| 0.54 \| 127 \| Vincent AI \| (/C0 0.06) \| (0.06) \| (/C0 11.9%)” |  |
| E_T4_V_O9_2 | supporting | Table 10, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 0.54 | 0.25 |  |  |  | 127 | (/C0 11.9%) | -11.9 | percent_change | percent |  |  |  |  |  | participant | p. 18 ✓ “Draft NDA \| 0.54 \| 127 \| Vincent AI \| (/C0 0.06) \| (0.06) \| (/C0 11.9%)” |  |

*Why E_T4_V_O9_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_o_O9 — In Draft NDA, o1-preview versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_o_O9_1 | main | Table 10, col Effect, row Draft NDA | Participant fixed effects |  | 0.54 | 0.25 |  |  |  | 127 | (/C0 0.02) | -0.02 | regression_coefficient | fraction | 0.05 |  |  |  |  | participant | p. 18 ✓ “ \| (0.25) \|  \| o1-preview \| (/C0 0.02) \| (0.05) \| (/C0 3.9%)” |  |
| E_T4_o_O9_2 | supporting | Table 10, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 0.54 | 0.25 |  |  |  | 127 | (/C0 3.9%) | -3.9 | percent_change | percent |  |  |  |  |  | participant | p. 18 ✓ “ \| (0.25) \|  \| o1-preview \| (/C0 0.02) \| (0.05) \| (/C0 3.9%)” |  |

*Why E_T4_o_O9_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_V_O10 — In Draft NDA, Vincent AI versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T4_o_O10 — In Draft NDA, o1-preview versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T4_V_O11 — In Draft NDA, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_V_O11_1 | main | Table 12, col Effect, row Draft NDA | Participant fixed effects |  | 67.12 | 50.93 |  |  |  | 127 | 15.72 | 15.72 | regression_coefficient | score per fraction of time | 13.45 |  |  |  |  | participant | p. 22 ✓ “Draft NDA \| 67.12 \| 127 \| Vincent AI \| 15.72 \| (13.45) \| +23.4%” |  |
| E_T4_V_O11_2 | supporting | Table 12, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 67.12 | 50.93 |  |  |  | 127 | +23.4% | 23.4 | percent_change | percent |  |  |  |  |  | participant | p. 22 ✓ “Draft NDA \| 67.12 \| 127 \| Vincent AI \| 15.72 \| (13.45) \| +23.4%” |  |

*Why E_T4_V_O11_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_o_O11 — In Draft NDA, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_o_O11_1 | main | Table 12, col Effect, row Draft NDA | Participant fixed effects |  | 67.12 | 50.93 |  |  |  | 127 | 3.24 | 3.24 | regression_coefficient | score per fraction of time | 10.53 |  |  |  |  | participant | p. 22 ✓ “ \| (50.93) \|  \| o1-preview \| 3.24 \| (10.53) \| +4.8%” |  |
| E_T4_o_O11_2 | supporting | Table 12, col % change, row Draft NDA | Participant fixed effects, expressed as percentage change |  | 67.12 | 50.93 |  |  |  | 127 | +4.8% | 4.8 | percent_change | percent |  |  |  |  |  | participant | p. 22 ✓ “ \| (50.93) \|  \| o1-preview \| 3.24 \| (10.53) \| +4.8%” |  |

*Why E_T4_o_O11_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T4_survey — In Draft NDA, o1-preview versus Vincent AI (reference) on Perceived helpfulness.

*No estimate mapped.*

### E_T5_V_O1 — In Draft motion to consolidate, Vincent AI versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_V_O1_1 | supporting | Table 4, col W/o participant FEs Effect, row Draft motion to consolidate | Without participant fixed effects |  | 3.5 | 1.3 |  |  |  | 634 | 0.42* | 0.42 | regression_coefficient | points | 0.25 |  |  | * |  | participant | p. 11 ✓ “Draft motion to consolidate \| 3.50 \| 634 \| Vincent AI \| 0.42* \| (0.25) \| 0.28* \| (0.16)” |  |
| E_T5_V_O1_2 | main | Table 4, col With participant FEs Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.5 | 1.3 |  |  |  | 634 | 0.28* | 0.28 | regression_coefficient | points | 0.16 |  |  | * |  | participant | p. 11 ✓ “Draft motion to consolidate \| 3.50 \| 634 \| Vincent AI \| 0.42* \| (0.25) \| 0.28* \| (0.16)” |  |

*Why E_T5_V_O1_2 is the main estimate:* The authors rely primarily on the participant fixed-effects specification to isolate the impact.

### E_T5_o_O1 — In Draft motion to consolidate, o1-preview versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_o_O1_1 | supporting | Table 4, col W/o participant FEs Effect, row Draft motion to consolidate | Without participant fixed effects |  | 3.5 | 1.3 |  |  |  | 634 | 1.01*** | 1.01 | regression_coefficient | points | 0.22 |  |  | *** |  | participant | p. 11 ✓ “ \| (1.30) \|  \| o1-preview \| 1.01*** \| (0.22) \| 0.41 \| (0.27)” |  |
| E_T5_o_O1_2 | main | Table 4, col With participant FEs Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.5 | 1.3 |  |  |  | 634 | 0.41 | 0.41 | regression_coefficient | points | 0.27 |  |  |  |  | participant | p. 11 ✓ “ \| (1.30) \|  \| o1-preview \| 1.01*** \| (0.22) \| 0.41 \| (0.27)” |  |

*Why E_T5_o_O1_2 is the main estimate:* The authors rely primarily on the participant fixed-effects specification to isolate the impact.

### E_T5_V_O2 — In Draft motion to consolidate, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_V_O2_1 | main | Table 5, col Effect, row Draft motion to consolidate | Participant fixed effects |  | 3.78 | 1.33 |  |  |  | 127 | (/C0 0.05) | -0.05 | regression_coefficient | points | 0.15 |  |  |  |  | participant | p. 14 ✓ “Draft motion to consolidate \| 3.78 \| 127 \| Vincent AI \| (/C0 0.05) \| (0.15) \| (/C0 1.4%)” |  |
| E_T5_V_O2_2 | supporting | Table 5, col % change, row Draft motion to consolidate | Participant fixed effects, expressed as percentage change |  | 3.78 | 1.33 |  |  |  | 127 | (/C0 1.4%) | -1.4 | percent_change | percent |  |  |  |  |  | participant | p. 14 ✓ “Draft motion to consolidate \| 3.78 \| 127 \| Vincent AI \| (/C0 0.05) \| (0.15) \| (/C0 1.4%)” |  |

*Why E_T5_V_O2_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T5_o_O2 — In Draft motion to consolidate, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_o_O2_1 | main | Table 5, col Effect, row Draft motion to consolidate | Participant fixed effects |  | 3.78 | 1.33 |  |  |  | 127 | (/C0 0.27) | -0.27 | regression_coefficient | points | 0.3 |  |  |  |  | participant | p. 14 ✓ “ \| (1.33) \|  \| o1-preview \| (/C0 0.27) \| (0.30) \| (/C0 7.2%)” |  |
| E_T5_o_O2_2 | supporting | Table 5, col % change, row Draft motion to consolidate | Participant fixed effects, expressed as percentage change |  | 3.78 | 1.33 |  |  |  | 127 | (/C0 7.2%) | -7.2 | percent_change | percent |  |  |  |  |  | participant | p. 14 ✓ “ \| (1.33) \|  \| o1-preview \| (/C0 0.27) \| (0.30) \| (/C0 7.2%)” |  |

*Why E_T5_o_O2_1 is the main estimate:* Focus of the results for specific task-attribute outcomes with participant fixed effects.

### E_T5_V_O3 — In Draft motion to consolidate, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_V_O3_main | main | Table 6, col Effect, row Draft motion to consolidate / Vincent AI | Participant fixed effects |  | 3.42 | 1.29 |  |  |  | 127 | 0.16 | 0.16 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 15 ✓ “Draft motion to consolidate \| 3.42 \| 127 \| Vincent AI \| 0.16 \| (0.32) \| +4.8% \| \| (1.29) \| \| o1-preview \| 0.16 \| (0.33) \| +4.7%” |  |
| E_T5_V_O3_supp | supporting | Table 6, col % change, row Draft motion to consolidate / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 3.42 | 1.29 |  |  |  | 127 | +4.8% | 4.8 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft motion to consolidate \| 3.42 \| 127 \| Vincent AI \| 0.16 \| (0.32) \| +4.8% \| \| (1.29) \| \| o1-preview \| 0.16 \| (0.33) \| +4.7%” |  |

*Why E_T5_V_O3_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T5_o_O3 — In Draft motion to consolidate, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_o_O3_main | main | Table 6, col Effect, row Draft motion to consolidate / o1-preview | Participant fixed effects |  | 3.42 | 1.29 |  |  |  | 127 | 0.16 | 0.16 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 15 ✓ “Draft motion to consolidate \| 3.42 \| 127 \| Vincent AI \| 0.16 \| (0.32) \| +4.8% \| \| (1.29) \| \| o1-preview \| 0.16 \| (0.33) \| +4.7%” |  |
| E_T5_o_O3_supp | supporting | Table 6, col % change, row Draft motion to consolidate / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 3.42 | 1.29 |  |  |  | 127 | +4.7% | 4.7 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft motion to consolidate \| 3.42 \| 127 \| Vincent AI \| 0.16 \| (0.32) \| +4.8% \| \| (1.29) \| \| o1-preview \| 0.16 \| (0.33) \| +4.7%” |  |

*Why E_T5_o_O3_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T5_V_O4 — In Draft motion to consolidate, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_V_O4_main | main | Table 7, col Effect, row Draft motion to consolidate / Vincent AI | Participant fixed effects |  | 3.47 | 1.39 |  |  |  | 127 | 0.63* | 0.63 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 15 ✓ “Draft motion to consolidate \| 3.47 \| 127 \| Vincent AI \| 0.63* \| (0.32) \| +18.2% \| \| (1.39) \| \| o1-preview \| 0.81** \| (0.33) \| +23.3%” |  |
| E_T5_V_O4_supp | supporting | Table 7, col % change, row Draft motion to consolidate / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 3.47 | 1.39 |  |  |  | 127 | +18.2% | 18.2 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft motion to consolidate \| 3.47 \| 127 \| Vincent AI \| 0.63* \| (0.32) \| +18.2% \| \| (1.39) \| \| o1-preview \| 0.81** \| (0.33) \| +23.3%” |  |

*Why E_T5_V_O4_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T5_o_O4 — In Draft motion to consolidate, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_o_O4_main | main | Table 7, col Effect, row Draft motion to consolidate / o1-preview | Participant fixed effects |  | 3.47 | 1.39 |  |  |  | 127 | 0.81** | 0.81 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 15 ✓ “Draft motion to consolidate \| 3.47 \| 127 \| Vincent AI \| 0.63* \| (0.32) \| +18.2% \| \| (1.39) \| \| o1-preview \| 0.81** \| (0.33) \| +23.3%” |  |
| E_T5_o_O4_supp | supporting | Table 7, col % change, row Draft motion to consolidate / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 3.47 | 1.39 |  |  |  | 127 | +23.3% | 23.3 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft motion to consolidate \| 3.47 \| 127 \| Vincent AI \| 0.63* \| (0.32) \| +18.2% \| \| (1.39) \| \| o1-preview \| 0.81** \| (0.33) \| +23.3%” |  |

*Why E_T5_o_O4_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T5_V_O5 — In Draft motion to consolidate, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_V_O5_main | main | Table 8, col Effect, row Draft motion to consolidate / Vincent AI | Participant fixed effects |  | 3.42 | 0.84 |  |  |  | 126 | 0.33 | 0.33 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 16 ✓ “Draft motion to consolidate \| 3.42 \| 126 \| Vincent AI \| 0.33 \| (0.32) \| +9.5% \| \| (0.84) \| \| o1-preview \| 0.16 \| (0.33) \| +4.5%” |  |
| E_T5_V_O5_supp | supporting | Table 8, col % change, row Draft motion to consolidate / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 3.42 | 0.84 |  |  |  | 126 | +9.5% | 9.5 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft motion to consolidate \| 3.42 \| 126 \| Vincent AI \| 0.33 \| (0.32) \| +9.5% \| \| (0.84) \| \| o1-preview \| 0.16 \| (0.33) \| +4.5%” |  |

*Why E_T5_V_O5_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T5_o_O5 — In Draft motion to consolidate, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_o_O5_main | main | Table 8, col Effect, row Draft motion to consolidate / o1-preview | Participant fixed effects |  | 3.42 | 0.84 |  |  |  | 126 | 0.16 | 0.16 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 16 ✓ “Draft motion to consolidate \| 3.42 \| 126 \| Vincent AI \| 0.33 \| (0.32) \| +9.5% \| \| (0.84) \| \| o1-preview \| 0.16 \| (0.33) \| +4.5%” |  |
| E_T5_o_O5_supp | supporting | Table 8, col % change, row Draft motion to consolidate / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 3.42 | 0.84 |  |  |  | 126 | +4.5% | 4.5 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft motion to consolidate \| 3.42 \| 126 \| Vincent AI \| 0.33 \| (0.32) \| +9.5% \| \| (0.84) \| \| o1-preview \| 0.16 \| (0.33) \| +4.5%” |  |

*Why E_T5_o_O5_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T5_V_O6 — In Draft motion to consolidate, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_V_O6_main | main | Table 9, col Effect, row Draft motion to consolidate / Vincent AI | Participant fixed effects |  | 3.4 | 1.57 |  |  |  | 127 | 0.35 | 0.35 | regression_coefficient | points | 0.32 |  |  |  |  | participant | p. 16 ✓ “Draft motion to consolidate \| 3.40 \| 127 \| Vincent AI \| 0.35 \| (0.32) \| +10.2% \| \| (1.57) \| \| o1-preview \| 0.82** \| (0.33) \| +24.2%” |  |
| E_T5_V_O6_supp | supporting | Table 9, col % change, row Draft motion to consolidate / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 3.4 | 1.57 |  |  |  | 127 | +10.2% | 10.2 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft motion to consolidate \| 3.40 \| 127 \| Vincent AI \| 0.35 \| (0.32) \| +10.2% \| \| (1.57) \| \| o1-preview \| 0.82** \| (0.33) \| +24.2%” |  |

*Why E_T5_V_O6_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T5_o_O6 — In Draft motion to consolidate, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_o_O6_main | main | Table 9, col Effect, row Draft motion to consolidate / o1-preview | Participant fixed effects |  | 3.4 | 1.57 |  |  |  | 127 | 0.82** | 0.82 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 16 ✓ “Draft motion to consolidate \| 3.40 \| 127 \| Vincent AI \| 0.35 \| (0.32) \| +10.2% \| \| (1.57) \| \| o1-preview \| 0.82** \| (0.33) \| +24.2%” |  |
| E_T5_o_O6_supp | supporting | Table 9, col % change, row Draft motion to consolidate / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 3.4 | 1.57 |  |  |  | 127 | +24.2% | 24.2 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft motion to consolidate \| 3.40 \| 127 \| Vincent AI \| 0.35 \| (0.32) \| +10.2% \| \| (1.57) \| \| o1-preview \| 0.82** \| (0.33) \| +24.2%” |  |

*Why E_T5_o_O6_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T5_V_O7 — In Draft motion to consolidate, Vincent AI versus No AI on Total score.

*No estimate mapped.*

### E_T5_o_O7 — In Draft motion to consolidate, o1-preview versus No AI on Total score.

*No estimate mapped.*

### E_T5_V_O8 — In Draft motion to consolidate, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### E_T5_o_O8 — In Draft motion to consolidate, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### E_T5_V_O9 — In Draft motion to consolidate, Vincent AI versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_V_O9_main | main | Table 10, col Effect, row Draft motion to consolidate / Vincent AI | Participant fixed effects |  | 0.64 | 0.27 |  |  |  | 127 | -0.17*** | -0.17 | regression_coefficient | fraction of allotted time | 0.03 |  |  |  |  | participant | p. 18 ✓ “Draft motion to consolidate \| 0.64 \| 127 \| Vincent AI \| (/C0 0.17***) \| (0.03) \| (/C0 26.5%) \| \| (0.27) \| \| o1-preview \| (/C0 0.21***) \| (0.05) \| (/C0 33.0%)” |  |
| E_T5_V_O9_supp | supporting | Table 10, col % change, row Draft motion to consolidate / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 0.64 | 0.27 |  |  |  | 127 | -26.5% | -26.5 | percent_change | percent |  |  |  |  |  | participant | p. 18 ✓ “Draft motion to consolidate \| 0.64 \| 127 \| Vincent AI \| (/C0 0.17***) \| (0.03) \| (/C0 26.5%) \| \| (0.27) \| \| o1-preview \| (/C0 0.21***) \| (0.05) \| (/C0 33.0%)” |  |

*Why E_T5_V_O9_main is the main estimate:* The authors rely on the fixed-effects estimates to assess the impact on time use.

### E_T5_o_O9 — In Draft motion to consolidate, o1-preview versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_o_O9_main | main | Table 10, col Effect, row Draft motion to consolidate / o1-preview | Participant fixed effects |  | 0.64 | 0.27 |  |  |  | 127 | -0.21*** | -0.21 | regression_coefficient | fraction of allotted time | 0.05 |  |  |  |  | participant | p. 18 ✓ “Draft motion to consolidate \| 0.64 \| 127 \| Vincent AI \| (/C0 0.17***) \| (0.03) \| (/C0 26.5%) \| \| (0.27) \| \| o1-preview \| (/C0 0.21***) \| (0.05) \| (/C0 33.0%)” |  |
| E_T5_o_O9_supp | supporting | Table 10, col % change, row Draft motion to consolidate / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 0.64 | 0.27 |  |  |  | 127 | -33.0% | -33.0 | percent_change | percent |  |  |  |  |  | participant | p. 18 ✓ “Draft motion to consolidate \| 0.64 \| 127 \| Vincent AI \| (/C0 0.17***) \| (0.03) \| (/C0 26.5%) \| \| (0.27) \| \| o1-preview \| (/C0 0.21***) \| (0.05) \| (/C0 33.0%)” |  |

*Why E_T5_o_O9_main is the main estimate:* The authors rely on the fixed-effects estimates to assess the impact on time use.

### E_T5_V_O10 — In Draft motion to consolidate, Vincent AI versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T5_o_O10 — In Draft motion to consolidate, o1-preview versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T5_V_O11 — In Draft motion to consolidate, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_V_O11_main | main | Table 12, col Effect, row Draft motion to consolidate / Vincent AI | Participant fixed effects |  | 35.18 | 24.05 |  |  |  | 127 | 17.16*** | 17.16 | regression_coefficient | points | 3.21 |  |  |  |  | participant | p. 22 ✓ “Draft motion to consolidate \| 35.18 \| 127 \| Vincent AI \| 17.16*** \| (3.21) \| +48.8% \| \| (24.05) \| \| o1-preview \| 32.11*** \| (9.92) \| +91.3%” |  |
| E_T5_V_O11_supp | supporting | Table 12, col % change, row Draft motion to consolidate / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 35.18 | 24.05 |  |  |  | 127 | +48.8% | 48.8 | percent_change | percent |  |  |  |  |  | participant | p. 22 ✓ “Draft motion to consolidate \| 35.18 \| 127 \| Vincent AI \| 17.16*** \| (3.21) \| +48.8% \| \| (24.05) \| \| o1-preview \| 32.11*** \| (9.92) \| +91.3%” |  |

*Why E_T5_V_O11_main is the main estimate:* The authors rely on the fixed-effects estimates to assess the impact on productivity.

### E_T5_o_O11 — In Draft motion to consolidate, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T5_o_O11_main | main | Table 12, col Effect, row Draft motion to consolidate / o1-preview | Participant fixed effects |  | 35.18 | 24.05 |  |  |  | 127 | 32.11*** | 32.11 | regression_coefficient | points | 9.92 |  |  |  |  | participant | p. 22 ✓ “Draft motion to consolidate \| 35.18 \| 127 \| Vincent AI \| 17.16*** \| (3.21) \| +48.8% \| \| (24.05) \| \| o1-preview \| 32.11*** \| (9.92) \| +91.3%” |  |
| E_T5_o_O11_supp | supporting | Table 12, col % change, row Draft motion to consolidate / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 35.18 | 24.05 |  |  |  | 127 | +91.3% | 91.3 | percent_change | percent |  |  |  |  |  | participant | p. 22 ✓ “Draft motion to consolidate \| 35.18 \| 127 \| Vincent AI \| 17.16*** \| (3.21) \| +48.8% \| \| (24.05) \| \| o1-preview \| 32.11*** \| (9.92) \| +91.3%” |  |

*Why E_T5_o_O11_main is the main estimate:* The authors rely on the fixed-effects estimates to assess the impact on productivity.

### E_T5_survey — In Draft motion to consolidate, o1-preview versus Vincent AI (reference) on Perceived helpfulness.

*No estimate mapped.*

### E_T6_V_O1 — In Draft persuasive letter, Vincent AI versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_V_O1_main | main | Table 4, col With participant FEs Effect, row Draft persuasive letter / Vincent AI | With participant fixed effects |  | 3.91 | 1.86 |  |  |  | 630 | 0.28* | 0.28 | regression_coefficient | points | 0.16 |  |  |  |  | participant | p. 11 ✓ “Draft persuasive letter \| 3.91 \| 630 \| Vincent AI \| 0.35 \| (0.34) \| 0.28* \| (0.16) \| \| (1.86) \| \| o1-preview \| 0.82*** \| (0.31) \| 1.28*** \| (0.30)” |  |
| E_T6_V_O1_supp | supporting | Table 4, col W/o participant FEs Effect, row Draft persuasive letter / Vincent AI | Without participant fixed effects |  | 3.91 | 1.86 |  |  |  | 630 | 0.35 | 0.35 | regression_coefficient | points | 0.34 |  |  |  |  | participant | p. 11 ✓ “Draft persuasive letter \| 3.91 \| 630 \| Vincent AI \| 0.35 \| (0.34) \| 0.28* \| (0.16) \| \| (1.86) \| \| o1-preview \| 0.82*** \| (0.31) \| 1.28*** \| (0.30)” |  |

*Why E_T6_V_O1_main is the main estimate:* The authors state they focus on the specification that includes participant fixed effects.

### E_T6_o_O1 — In Draft persuasive letter, o1-preview versus No AI on Overall quality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_o_O1_main | main | Table 4, col With participant FEs Effect, row Draft persuasive letter / o1-preview | With participant fixed effects |  | 3.91 | 1.86 |  |  |  | 630 | 1.28*** | 1.28 | regression_coefficient | points | 0.3 |  |  |  |  | participant | p. 11 ✓ “Draft persuasive letter \| 3.91 \| 630 \| Vincent AI \| 0.35 \| (0.34) \| 0.28* \| (0.16) \| \| (1.86) \| \| o1-preview \| 0.82*** \| (0.31) \| 1.28*** \| (0.30)” |  |
| E_T6_o_O1_supp | supporting | Table 4, col W/o participant FEs Effect, row Draft persuasive letter / o1-preview | Without participant fixed effects |  | 3.91 | 1.86 |  |  |  | 630 | 0.82*** | 0.82 | regression_coefficient | points | 0.31 |  |  |  |  | participant | p. 11 ✓ “Draft persuasive letter \| 3.91 \| 630 \| Vincent AI \| 0.35 \| (0.34) \| 0.28* \| (0.16) \| \| (1.86) \| \| o1-preview \| 0.82*** \| (0.31) \| 1.28*** \| (0.30)” |  |

*Why E_T6_o_O1_main is the main estimate:* The authors state they focus on the specification that includes participant fixed effects.

### E_T6_V_O2 — In Draft persuasive letter, Vincent AI versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_V_O2_main | main | Table 5, col Effect, row Draft persuasive letter / Vincent AI | Participant fixed effects |  | 3.44 | 1.89 |  |  |  | 126 | -0.05 | -0.05 | regression_coefficient | points | 0.15 |  |  |  |  | participant | p. 14 ✓ “Draft persuasive letter \| 3.44 \| 126 \| Vincent AI \| (/C0 0.05) \| (0.15) \| (/C0 1.5%) \| \| (1.89) \| \| o1-preview \| 0.85*** \| (0.29) \| +24.6%” |  |
| E_T6_V_O2_supp | supporting | Table 5, col % change, row Draft persuasive letter / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 3.44 | 1.89 |  |  |  | 126 | -1.5% | -1.5 | percent_change | percent |  |  |  |  |  | participant | p. 14 ✓ “Draft persuasive letter \| 3.44 \| 126 \| Vincent AI \| (/C0 0.05) \| (0.15) \| (/C0 1.5%) \| \| (1.89) \| \| o1-preview \| 0.85*** \| (0.29) \| +24.6%” |  |

*Why E_T6_V_O2_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T6_o_O2 — In Draft persuasive letter, o1-preview versus No AI on Accuracy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_o_O2_main | main | Table 5, col Effect, row Draft persuasive letter / o1-preview | Participant fixed effects |  | 3.44 | 1.89 |  |  |  | 126 | 0.85*** | 0.85 | regression_coefficient | points | 0.29 |  |  |  |  | participant | p. 14 ✓ “Draft persuasive letter \| 3.44 \| 126 \| Vincent AI \| (/C0 0.05) \| (0.15) \| (/C0 1.5%) \| \| (1.89) \| \| o1-preview \| 0.85*** \| (0.29) \| +24.6%” |  |
| E_T6_o_O2_supp | supporting | Table 5, col % change, row Draft persuasive letter / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 3.44 | 1.89 |  |  |  | 126 | +24.6% | 24.6 | percent_change | percent |  |  |  |  |  | participant | p. 14 ✓ “Draft persuasive letter \| 3.44 \| 126 \| Vincent AI \| (/C0 0.05) \| (0.15) \| (/C0 1.5%) \| \| (1.89) \| \| o1-preview \| 0.85*** \| (0.29) \| +24.6%” |  |

*Why E_T6_o_O2_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T6_V_O3 — In Draft persuasive letter, Vincent AI versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_V_O3_main | main | Table 6, col Effect, row Draft persuasive letter / Vincent AI | Participant fixed effects |  | 3.46 | 1.85 |  |  |  | 126 | 0.35 | 0.35 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 15 ✓ “Draft persuasive letter \| 3.46 \| 126 \| Vincent AI \| 0.35 \| (0.33) \| +10.2% \| \| (1.85) \| \| o1-preview \| 1.38*** \| (0.33) \| +39.8%” |  |
| E_T6_V_O3_supp | supporting | Table 6, col % change, row Draft persuasive letter / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 3.46 | 1.85 |  |  |  | 126 | +10.2% | 10.2 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft persuasive letter \| 3.46 \| 126 \| Vincent AI \| 0.35 \| (0.33) \| +10.2% \| \| (1.85) \| \| o1-preview \| 1.38*** \| (0.33) \| +39.8%” |  |

*Why E_T6_V_O3_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T6_o_O3 — In Draft persuasive letter, o1-preview versus No AI on Analysis.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_o_O3_main | main | Table 6, col Effect, row Draft persuasive letter / o1-preview | Participant fixed effects |  | 3.46 | 1.85 |  |  |  | 126 | 1.38*** | 1.38 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 15 ✓ “Draft persuasive letter \| 3.46 \| 126 \| Vincent AI \| 0.35 \| (0.33) \| +10.2% \| \| (1.85) \| \| o1-preview \| 1.38*** \| (0.33) \| +39.8%” |  |
| E_T6_o_O3_supp | supporting | Table 6, col % change, row Draft persuasive letter / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 3.46 | 1.85 |  |  |  | 126 | +39.8% | 39.8 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft persuasive letter \| 3.46 \| 126 \| Vincent AI \| 0.35 \| (0.33) \| +10.2% \| \| (1.85) \| \| o1-preview \| 1.38*** \| (0.33) \| +39.8%” |  |

*Why E_T6_o_O3_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T6_V_O4 — In Draft persuasive letter, Vincent AI versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_V_O4_main | main | Table 7, col Effect, row Draft persuasive letter / Vincent AI | Participant fixed effects |  | 4.0 | 1.99 |  |  |  | 126 | 0.18 | 0.18 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 15 ✓ “Draft persuasive letter \| 4.00 \| 126 \| Vincent AI \| 0.18 \| (0.33) \| +4.5% \| \| (1.99) \| \| o1-preview \| 1.51*** \| (0.33) \| +37.9%” |  |
| E_T6_V_O4_supp | supporting | Table 7, col % change, row Draft persuasive letter / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 4.0 | 1.99 |  |  |  | 126 | +4.5% | 4.5 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft persuasive letter \| 4.00 \| 126 \| Vincent AI \| 0.18 \| (0.33) \| +4.5% \| \| (1.99) \| \| o1-preview \| 1.51*** \| (0.33) \| +37.9%” |  |

*Why E_T6_V_O4_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T6_o_O4 — In Draft persuasive letter, o1-preview versus No AI on Organization.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_o_O4_main | main | Table 7, col Effect, row Draft persuasive letter / o1-preview | Participant fixed effects |  | 4.0 | 1.99 |  |  |  | 126 | 1.51*** | 1.51 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 15 ✓ “Draft persuasive letter \| 4.00 \| 126 \| Vincent AI \| 0.18 \| (0.33) \| +4.5% \| \| (1.99) \| \| o1-preview \| 1.51*** \| (0.33) \| +37.9%” |  |
| E_T6_o_O4_supp | supporting | Table 7, col % change, row Draft persuasive letter / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 4.0 | 1.99 |  |  |  | 126 | +37.9% | 37.9 | percent_change | percent |  |  |  |  |  | participant | p. 15 ✓ “Draft persuasive letter \| 4.00 \| 126 \| Vincent AI \| 0.18 \| (0.33) \| +4.5% \| \| (1.99) \| \| o1-preview \| 1.51*** \| (0.33) \| +37.9%” |  |

*Why E_T6_o_O4_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T6_V_O5 — In Draft persuasive letter, Vincent AI versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_V_O5_main | main | Table 8, col Effect, row Draft persuasive letter / Vincent AI | Participant fixed effects |  | 4.44 | 1.41 |  |  |  | 126 | 0.88*** | 0.88 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 16 ✓ “Draft persuasive letter \| 4.44 \| 126 \| Vincent AI \| 0.88*** \| (0.33) \| +19.8% \| \| (1.41) \| \| o1-preview \| 1.29*** \| (0.33) \| +29.0%” |  |
| E_T6_V_O5_supp | supporting | Table 8, col % change, row Draft persuasive letter / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 4.44 | 1.41 |  |  |  | 126 | +19.8% | 19.8 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft persuasive letter \| 4.44 \| 126 \| Vincent AI \| 0.88*** \| (0.33) \| +19.8% \| \| (1.41) \| \| o1-preview \| 1.29*** \| (0.33) \| +29.0%” |  |

*Why E_T6_V_O5_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T6_o_O5 — In Draft persuasive letter, o1-preview versus No AI on Clarity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_o_O5_main | main | Table 8, col Effect, row Draft persuasive letter / o1-preview | Participant fixed effects |  | 4.44 | 1.41 |  |  |  | 126 | 1.29*** | 1.29 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 16 ✓ “Draft persuasive letter \| 4.44 \| 126 \| Vincent AI \| 0.88*** \| (0.33) \| +19.8% \| \| (1.41) \| \| o1-preview \| 1.29*** \| (0.33) \| +29.0%” |  |
| E_T6_o_O5_supp | supporting | Table 8, col % change, row Draft persuasive letter / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 4.44 | 1.41 |  |  |  | 126 | +29.0% | 29.0 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft persuasive letter \| 4.44 \| 126 \| Vincent AI \| 0.88*** \| (0.33) \| +19.8% \| \| (1.41) \| \| o1-preview \| 1.29*** \| (0.33) \| +29.0%” |  |

*Why E_T6_o_O5_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T6_V_O6 — In Draft persuasive letter, Vincent AI versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_V_O6_main | main | Table 9, col Effect, row Draft persuasive letter / Vincent AI | Participant fixed effects |  | 4.23 | 1.97 |  |  |  | 126 | 0.40 | 0.4 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 16 ✓ “Draft persuasive letter \| 4.23 \| 126 \| Vincent AI \| 0.40 \| (0.33) \| +9.5% \| \| (1.97) \| \| o1-preview \| 1.75*** \| (0.33) \| +41.3%” |  |
| E_T6_V_O6_supp | supporting | Table 9, col % change, row Draft persuasive letter / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 4.23 | 1.97 |  |  |  | 126 | +9.5% | 9.5 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft persuasive letter \| 4.23 \| 126 \| Vincent AI \| 0.40 \| (0.33) \| +9.5% \| \| (1.97) \| \| o1-preview \| 1.75*** \| (0.33) \| +41.3%” |  |

*Why E_T6_V_O6_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T6_o_O6 — In Draft persuasive letter, o1-preview versus No AI on Professionalism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_o_O6_main | main | Table 9, col Effect, row Draft persuasive letter / o1-preview | Participant fixed effects |  | 4.23 | 1.97 |  |  |  | 126 | 1.75*** | 1.75 | regression_coefficient | points | 0.33 |  |  |  |  | participant | p. 16 ✓ “Draft persuasive letter \| 4.23 \| 126 \| Vincent AI \| 0.40 \| (0.33) \| +9.5% \| \| (1.97) \| \| o1-preview \| 1.75*** \| (0.33) \| +41.3%” |  |
| E_T6_o_O6_supp | supporting | Table 9, col % change, row Draft persuasive letter / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 4.23 | 1.97 |  |  |  | 126 | +41.3% | 41.3 | percent_change | percent |  |  |  |  |  | participant | p. 16 ✓ “Draft persuasive letter \| 4.23 \| 126 \| Vincent AI \| 0.40 \| (0.33) \| +9.5% \| \| (1.97) \| \| o1-preview \| 1.75*** \| (0.33) \| +41.3%” |  |

*Why E_T6_o_O6_main is the main estimate:* The authors state they rely on the fixed-effects estimates to isolate the impact of AI assistance.

### E_T6_V_O7 — In Draft persuasive letter, Vincent AI versus No AI on Total score.

*No estimate mapped.*

### E_T6_o_O7 — In Draft persuasive letter, o1-preview versus No AI on Total score.

*No estimate mapped.*

### E_T6_V_O8 — In Draft persuasive letter, Vincent AI versus No AI on Hallucinations.

*No estimate mapped.*

### E_T6_o_O8 — In Draft persuasive letter, o1-preview versus No AI on Hallucinations.

*No estimate mapped.*

### E_T6_V_O9 — In Draft persuasive letter, Vincent AI versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_V_O9_main | main | Table 10, col Effect, row Draft persuasive letter / Vincent AI | Participant fixed effects |  | 0.74 | 0.24 |  |  |  | 126 | -0.17*** | -0.17 | regression_coefficient | fraction of allotted time | 0.03 |  |  |  |  | participant | p. 18 ✓ “Draft persuasive letter \| 0.74 \| 126 \| Vincent AI \| (/C0 0.17***) \| (0.03) \| (/C0 22.9%) \| \| (0.24) \| \| o1-preview \| (/C0 0.16***) \| (0.05) \| (/C0 22.1%)” |  |
| E_T6_V_O9_supp | supporting | Table 10, col % change, row Draft persuasive letter / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 0.74 | 0.24 |  |  |  | 126 | -22.9% | -22.9 | percent_change | percent |  |  |  |  |  | participant | p. 18 ✓ “Draft persuasive letter \| 0.74 \| 126 \| Vincent AI \| (/C0 0.17***) \| (0.03) \| (/C0 22.9%) \| \| (0.24) \| \| o1-preview \| (/C0 0.16***) \| (0.05) \| (/C0 22.1%)” |  |

*Why E_T6_V_O9_main is the main estimate:* The authors rely on the fixed-effects estimates to assess the impact on time use.

### E_T6_o_O9 — In Draft persuasive letter, o1-preview versus No AI on Time spent (share).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_o_O9_main | main | Table 10, col Effect, row Draft persuasive letter / o1-preview | Participant fixed effects |  | 0.74 | 0.24 |  |  |  | 126 | -0.16*** | -0.16 | regression_coefficient | fraction of allotted time | 0.05 |  |  |  |  | participant | p. 18 ✓ “Draft persuasive letter \| 0.74 \| 126 \| Vincent AI \| (/C0 0.17***) \| (0.03) \| (/C0 22.9%) \| \| (0.24) \| \| o1-preview \| (/C0 0.16***) \| (0.05) \| (/C0 22.1%)” |  |
| E_T6_o_O9_supp | supporting | Table 10, col % change, row Draft persuasive letter / o1-preview | Percent change relative to No AI mean with participant fixed effects |  | 0.74 | 0.24 |  |  |  | 126 | -22.1% | -22.1 | percent_change | percent |  |  |  |  |  | participant | p. 18 ✓ “Draft persuasive letter \| 0.74 \| 126 \| Vincent AI \| (/C0 0.17***) \| (0.03) \| (/C0 22.9%) \| \| (0.24) \| \| o1-preview \| (/C0 0.16***) \| (0.05) \| (/C0 22.1%)” |  |

*Why E_T6_o_O9_main is the main estimate:* The authors rely on the fixed-effects estimates to assess the impact on time use.

### E_T6_V_O10 — In Draft persuasive letter, Vincent AI versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T6_o_O10 — In Draft persuasive letter, o1-preview versus No AI on Time spent (minutes).

*No estimate mapped.*

### E_T6_V_O11 — In Draft persuasive letter, Vincent AI versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_V_O11_main | main | Table 12, col Effect, row Draft persuasive letter / Vincent AI | Participant fixed effects |  | 28.93 | 13.15 |  |  |  | 126 | 17.16*** | 17.16 | regression_coefficient | points | 3.21 |  |  |  |  | participant | p. 22 ✓ “Draft persuasive letter \| 28.93 \| 126 \| Vincent AI \| 17.16*** \| (3.21) \| +59.3% \| \| (13.15) \| \| o1-preview \| 38.01*** \| (12.81) \| +131.4%” |  |
| E_T6_V_O11_supp | supporting | Table 12, col % change, row Draft persuasive letter / Vincent AI | Percent change relative to No AI mean with participant fixed effects |  | 28.93 | 13.15 |  |  |  | 126 | +59.3% | 59.3 | percent_change | percent |  |  |  |  |  | participant | p. 22 ✓ “Draft persuasive letter \| 28.93 \| 126 \| Vincent AI \| 17.16*** \| (3.21) \| +59.3% \| \| (13.15) \| \| o1-preview \| 38.01*** \| (12.81) \| +131.4%” |  |

*Why E_T6_V_O11_main is the main estimate:* The authors rely on the fixed-effects estimates to assess the impact on productivity.

### E_T6_o_O11 — In Draft persuasive letter, o1-preview versus No AI on Productivity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T6_o_O11_main | main | Table 12, col Effect, row Draft persuasive letter | Participant fixed effects |  | 28.93 | 13.15 |  |  |  | 126 | 38.01*** | 38.01 | regression_coefficient | productivity | 12.81 |  |  | *** |  | participant | p. 22 ✗ “38.01***” |  |
| E_T6_o_O11_pct | supporting | Table 12, col % change, row Draft persuasive letter | Participant fixed effects (percentage change) |  | 28.93 | 13.15 |  |  |  | 126 | +131.4% | 131.4 | percent_change | percent |  |  |  |  |  | participant | p. 22 ✗ “+131.4%” |  |

*Why E_T6_o_O11_main is the main estimate:* It is the primary specification reported in the main text table with standard errors.

### E_T6_survey — In Draft persuasive letter, o1-preview versus Vincent AI (reference) on Perceived helpfulness.

*No estimate mapped.*

### Estimands without a number

- E_Fig14_o1: Figure 14 is a scatter plot and provides no printed numbers for the estimates.
- E_Fig15_o1: Figure 15 is a scatter plot and provides no printed numbers for the estimates.
- E_Fig16_V: Figure 16 is a scatter plot and provides no printed numbers for the estimates.
- E_Fig17_V: Figure 17 is a scatter plot and provides no printed numbers for the estimates.
- E_Fig18_o1: Figure 18 is a scatter plot and provides no printed numbers for the estimates.
- E_Fig19_V: Figure 19 is a scatter plot and provides no printed numbers for the estimates.
- E_survey_O12: Figure 20 is a bar chart and provides no printed numbers for the survey estimates.
- E_survey_O13: Figure 20 is a bar chart and provides no printed numbers for the survey estimates.
- E_survey_O14: Figure 20 is a bar chart and provides no printed numbers for the survey estimates.
- E_survey_O15: Figure 20 is a bar chart and provides no printed numbers for the survey estimates.
- E_survey_O16: Figure 20 is a bar chart and provides no printed numbers for the survey estimates.
- E_survey_O17: Figure 20 is a bar chart and provides no printed numbers for the survey estimates.
- E_T1_V_O7: Figure 1 displays kernel-smoothed distributions but provides no printed numbers for the effect.
- E_T1_o_O7: Figure 1 displays kernel-smoothed distributions but provides no printed numbers for the effect.
- E_T1_V_O8: Figure 7 is a bar chart without printed numbers, and the text only gives aggregate hallucination counts across all tasks, not specifically for Task 1.
- E_T1_o_O8: Figure 7 is a bar chart without printed numbers, and the text only gives aggregate hallucination counts across all tasks, not specifically for Task 1.
- E_T1_V_O10: The figure presents a density plot without reporting point estimates.
- E_T1_o_O10: The figure presents a density plot without reporting point estimates.
- E_T1_survey: The figure presents a bar chart without printed numerical labels for the means.
- E_T2_V_O7: The figure presents a density plot without reporting point estimates.
- E_T2_o_O7: The figure presents a density plot without reporting point estimates.
- E_T2_V_O8: The figure presents a bar chart of hallucinations without printed numerical labels by task.
- E_T2_o_O8: The figure presents a bar chart of hallucinations without printed numerical labels by task.
- E_T2_V_O10: The figure presents a density plot without reporting point estimates.
- E_T2_o_O10: The figure presents a density plot without reporting point estimates.
- E_T2_survey: The figure presents a bar chart without printed numerical labels for the means.
- E_T3_V_O7: The figure is a kernel-smoothed distribution plot that prints no values.
- E_T3_o_O7: The figure is a kernel-smoothed distribution plot that prints no values.
- E_T3_V_O8: The figure is a bar chart with no numbers printed.
- E_T3_o_O8: The figure is a bar chart with no numbers printed.
- E_T3_V_O10: The figure is a kernel-smoothed distribution plot that prints no values.
- E_T3_o_O10: The figure is a kernel-smoothed distribution plot that prints no values.
- E_T3_survey: The figure is a bar chart that prints no numbers.
- E_T4_V_O7: The figure is a kernel-smoothed distribution plot that prints no values.
- E_T4_o_O7: The figure is a kernel-smoothed distribution plot that prints no values.
- E_T4_V_O8: The figure is a bar chart with no numbers printed.
- E_T4_o_O8: The figure is a bar chart with no numbers printed.
- E_T4_V_O10: The figure is a kernel-smoothed distribution plot that prints no values.
- E_T4_o_O10: The figure is a kernel-smoothed distribution plot that prints no values.
- E_T4_survey: The figure is a bar chart that prints no numbers.
- E_T5_V_O7: Figure 5 displays density plots of the score distributions but prints no effect estimates.
- E_T5_o_O7: Figure 5 displays density plots of the score distributions but prints no effect estimates.
- E_T5_V_O8: Figure 7 is a bar chart that prints no specific numerical values for this task.
- E_T5_o_O8: Figure 7 is a bar chart that prints no specific numerical values for this task.
- E_T5_V_O10: Figure 12 displays density plots of time spent but prints no effect estimates.
- E_T5_o_O10: Figure 12 displays density plots of time spent but prints no effect estimates.
- E_T5_survey: Figure 21 is a bar chart that visualizes perceived helpfulness but prints no numerical effect estimates.
- E_T6_V_O7: Figure 6 displays density plots of the score distributions but prints no effect estimates.
- E_T6_o_O7: Figure 6 displays density plots of the score distributions but prints no effect estimates.
- E_T6_V_O8: Figure 7 is a bar chart that prints no specific numerical values for this task.
- E_T6_o_O8: Figure 7 is a bar chart that prints no specific numerical values for this task.
- E_T6_V_O10: Figure 13 displays density plots of time spent but prints no effect estimates.
- E_T6_o_O10: Figure 13 displays density plots of time spent but prints no effect estimates.
- E_T6_survey: Figure 21 is a bar chart without printed numerical labels for the means or effects.

### Effect estimates in the exhibits that belong to no estimand

- Table 11, all rows: Effect of GPT-4 on task completion time from a prior study (Choi et al., 2024)

*Pass c was asked in 5 request(s) of 40, 40, 40, 40, 2 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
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
| preregistration_id | "AEARCTR-0014957" (p. 28 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 27 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Draft client email" |
| task_label | "writing_editing" (p. 7 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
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
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Vincent AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "o1-preview" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Vincent AI (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 25 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Vincent AI" (p. 25 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Draft legal memo" |
| task_label | "analytical_problem_solving" (p. 7 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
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
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Vincent AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "o1-preview" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Vincent AI (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 25 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Vincent AI" (p. 25 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Analysis of complaint" |
| task_label | "analytical_problem_solving" (p. 7 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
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
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Vincent AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "o1-preview" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Vincent AI (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 25 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Vincent AI" (p. 25 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Draft NDA" |
| task_label | "writing_editing" (p. 7 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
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
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Vincent AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "o1-preview" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Vincent AI (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 25 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Vincent AI" (p. 25 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Draft motion to consolidate" |
| task_label | "analytical_problem_solving" (p. 7 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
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
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Vincent AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "o1-preview" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Vincent AI (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 25 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Vincent AI" (p. 25 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Draft persuasive letter" |
| task_label | "analytical_problem_solving" (p. 7 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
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
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Vincent AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "o1-preview" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Vincent AI (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 25 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Vincent AI" (p. 25 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Pooled tasks" |
| task_label | null (p. 9 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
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
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Vincent AI" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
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
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "o1-preview" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "Post-experiment survey" |
| task_label | null (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | null (p. 25 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "o1-preview" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Vincent AI (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 25 ✓) |
| sample_population | "law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Vincent AI" (p. 25 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

8 task(s), 29 arm(s), 270 result row(s) (54 reference-arm rows, 160 marked main). Quotes found: 910/913.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall quality score | full sample |  | reference | ✓ |  | 3.86 | 1.7 |  |  |  | Table 4, col With participant FEs Effect, row Vincent AI |
| T1 | T1 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs Effect, row Vincent AI |
| T1 | T1 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.68** | 0.3 | ** | Table 4, col W/o participant FEs Effect, row Vincent AI |
| T1 | T2 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 0.56* | 0.29 | * | Table 4, col With participant FEs Effect, row o1-preview |
| T1 | T2 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.37 | 0.29 |  | Table 4, col W/o participant FEs Effect, row o1-preview |
| T1 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.25 | 1.71 |  |  |  | Table 5, col Effect, row Vincent AI |
| T1 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | (/C0 0.05) | 0.15 |  | Table 5, col Effect, row Vincent AI |
| T1 | T1 | C | Accuracy | full sample |  | supporting |  |  |  |  | (/C0 1.6%) |  |  | Table 5, col % change, row Vincent AI |
| T1 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | (/C0 0.21) | 0.29 |  | Table 5, col Effect, row o1-preview |
| T1 | T2 | C | Accuracy | full sample |  | supporting |  |  |  |  | (/C0 6.3%) |  |  | Table 5, col % change, row o1-preview |
| T1 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.64 | 1.62 |  |  |  | Table 6, col Effect, row Vincent AI |
| T1 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.04 | 0.32 |  | Table 6, col Effect, row Vincent AI |
| T1 | T1 | C | Analysis | full sample |  | supporting |  |  |  |  | +1.1% |  |  | Table 6, col % change, row Vincent AI |
| T1 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | (/C0 0.02) | 0.32 |  | Table 6, col Effect, row o1-preview |
| T1 | T2 | C | Analysis | full sample |  | supporting |  |  |  |  | (/C0 0.5%) |  |  | Table 6, col % change, row o1-preview |
| T1 | C |  | Organization | full sample |  | reference | ✓ |  | 4.05 | 1.6 |  |  |  | Table 7, col Effect, row Vincent AI |
| T1 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.08 | 0.32 |  | Table 7, col Effect, row Vincent AI |
| T1 | T1 | C | Organization | full sample |  | supporting |  |  |  |  | +2.1% |  |  | Table 7, col % change, row Vincent AI |
| T1 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.49 | 0.32 |  | Table 7, col Effect, row o1-preview |
| T1 | T2 | C | Organization | full sample |  | supporting |  |  |  |  | +12.1% |  |  | Table 7, col % change, row o1-preview |
| T1 | C |  | Clarity | full sample |  | reference | ✓ |  | 4.11 | 1.47 |  |  |  | Table 8, col Effect, row Vincent AI |
| T1 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.58* | 0.32 | * | Table 8, col Effect, row Vincent AI |
| T1 | T1 | C | Clarity | full sample |  | supporting |  |  |  |  | +14.2% |  |  | Table 8, col % change, row Vincent AI |
| T1 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 1.27*** | 0.32 | *** | Table 8, col Effect, row o1-preview |
| T1 | T2 | C | Clarity | full sample |  | supporting |  |  |  |  | +30.9% |  |  | Table 8, col % change, row o1-preview |
| T1 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.3 | 1.95 |  |  |  | Table 9, col Effect, row Vincent AI |
| T1 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.36 | 0.32 |  | Table 9, col Effect, row Vincent AI |
| T1 | T1 | C | Professionalism | full sample |  | supporting |  |  |  |  | +8.3% |  |  | Table 9, col % change, row Vincent AI |
| T1 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.26*** | 0.32 | *** | Table 9, col Effect, row o1-preview |
| T1 | T2 | C | Professionalism | full sample |  | supporting |  |  |  |  | +29.3% |  |  | Table 9, col % change, row o1-preview |
| T1 | C |  | Time spent (share) | full sample |  | reference | ✓ |  | 0.84 | 0.16 |  |  |  | Table 10, col Effect, row Draft client email / Vincent AI |
| T1 | T1 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | (/C0 0.17***) | 0.03 |  | Table 10, col Effect, row Draft client email / Vincent AI |
| T1 | T1 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | (/C0 20.2%) |  |  | Table 10, col % change, row Draft client email / Vincent AI |
| T1 | T2 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | (/C0 0.05) | 0.06 |  | Table 10, col Effect, row Draft client email / o1-preview |
| T1 | T2 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | (/C0 6.4%) |  |  | Table 10, col % change, row Draft client email / o1-preview |
| T1 | C |  | Productivity | full sample |  | reference | ✓ |  | 23.57 | 10.7 |  |  |  | Table 12, col Effect, row Draft client email / Vincent AI |
| T1 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 |  | Table 12, col Effect, row Draft client email / Vincent AI |
| T1 | T1 | C | Productivity | full sample |  | supporting |  |  |  |  | +72.8% |  |  | Table 12, col % change, row Draft client email / Vincent AI |
| T1 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 4.97 | 6.5 |  | Table 12, col Effect, row Draft client email / o1-preview |
| T1 | T2 | C | Productivity | full sample |  | supporting |  |  |  |  | +21.1% |  |  | Table 12, col % change, row Draft client email / o1-preview |
| T2 | C |  | Overall quality score | full sample |  | reference | ✓ |  | 3.46 | 1.41 |  |  |  | Table 4, col With participant FEs Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 0.23 | 0.23 |  | Table 4, col With participant FEs Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.38 | 0.23 |  | Table 4, col W/o participant FEs Effect, row Draft legal memo / Vincent AI |
| T2 | T2 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 0.10 | 0.28 |  | Table 4, col With participant FEs Effect, row Draft legal memo / o1-preview |
| T2 | T2 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.72*** | 0.23 |  | Table 4, col W/o participant FEs Effect, row Draft legal memo / o1-preview |
| T2 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.02 | 1.2 |  |  |  | Table 5, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.09 | 0.32 |  | Table 5, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Accuracy | full sample |  | supporting |  |  |  |  | +3.0% |  |  | Table 5, col % change, row Draft legal memo / Vincent AI |
| T2 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | (/C0 0.67**) | 0.33 |  | Table 5, col Effect, row Draft legal memo / o1-preview |
| T2 | T2 | C | Accuracy | full sample |  | supporting |  |  |  |  | (/C0 22.1%) |  |  | Table 5, col % change, row Draft legal memo / o1-preview |
| T2 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.16 | 1.13 |  |  |  | Table 6, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Analysis | full sample |  | supporting |  |  |  |  | +5.0% |  |  | Table 6, col % change, row Draft legal memo / Vincent AI |
| T2 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | (/C0 0.24) | 0.33 |  | Table 6, col Effect, row Draft legal memo / o1-preview |
| T2 | T2 | C | Analysis | full sample |  | supporting |  |  |  |  | (/C0 7.7%) |  |  | Table 6, col % change, row Draft legal memo / o1-preview |
| T2 | C |  | Organization | full sample |  | reference | ✓ |  | 4.14 | 1.57 |  |  |  | Table 7, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | (/C0 0.07) | 0.32 |  | Table 7, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Organization | full sample |  | supporting |  |  |  |  | (/C0 1.8%) |  |  | Table 7, col % change, row Draft legal memo / Vincent AI |
| T2 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.19 | 0.33 |  | Table 7, col Effect, row Draft legal memo / o1-preview |
| T2 | T2 | C | Organization | full sample |  | supporting |  |  |  |  | +4.6% |  |  | Table 7, col % change, row Draft legal memo / o1-preview |
| T2 | C |  | Clarity | full sample |  | reference | ✓ |  | 3.35 | 1.33 |  |  |  | Table 8, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.55* | 0.32 |  | Table 8, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Clarity | full sample |  | supporting |  |  |  |  | +16.6% |  |  | Table 8, col % change, row Draft legal memo / Vincent AI |
| T2 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect, row Draft legal memo / o1-preview |
| T2 | T2 | C | Clarity | full sample |  | supporting |  |  |  |  | +4.8% |  |  | Table 8, col % change, row Draft legal memo / o1-preview |
| T2 | C |  | Professionalism | full sample |  | reference | ✓ |  | 3.63 | 1.56 |  |  |  | Table 9, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.44 | 0.32 |  | Table 9, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Professionalism | full sample |  | supporting |  |  |  |  | +12.1% |  |  | Table 9, col % change, row Draft legal memo / Vincent AI |
| T2 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.68** | 0.33 |  | Table 9, col Effect, row Draft legal memo / o1-preview |
| T2 | T2 | C | Professionalism | full sample |  | supporting |  |  |  |  | +18.6% |  |  | Table 9, col % change, row Draft legal memo / o1-preview |
| T2 | C |  | Time spent (share) | full sample |  | reference | ✓ |  | 0.76 | 0.19 |  |  |  | Table 10, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | (/C0 0.18***) | 0.05 |  | Table 10, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | (/C0 23.5%) |  |  | Table 10, col % change, row Draft legal memo / Vincent AI |
| T2 | T2 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | (/C0 0.20***) | 0.06 |  | Table 10, col Effect, row Draft legal memo / o1-preview |
| T2 | T2 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | (/C0 25.7%) |  |  | Table 10, col % change, row Draft legal memo / o1-preview |
| T2 | C |  | Productivity | full sample |  | reference | ✓ |  | 24.08 | 10.02 |  |  |  | Table 12, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 19.27*** | 6.0 |  | Table 12, col Effect, row Draft legal memo / Vincent AI |
| T2 | T1 | C | Productivity | full sample |  | supporting |  |  |  |  | +80.0% |  |  | Table 12, col % change, row Draft legal memo / Vincent AI |
| T2 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 25.86*** | 7.23 |  | Table 12, col Effect, row Draft legal memo / o1-preview |
| T2 | T2 | C | Productivity | full sample |  | supporting |  |  |  |  | +107.4% |  |  | Table 12, col % change, row Draft legal memo / o1-preview |
| T3 | C |  | Overall quality score | full sample |  | reference | ✓ |  | 4.88 | 1.32 |  |  |  | Table 4, col With participant FEs Effect, row Analysis of complaint / Vincent AI |
| T3 | T1 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 1.00*** | 0.33 |  | Table 4, col With participant FEs Effect, row Analysis of complaint / Vincent AI |
| T3 | T1 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.39* | 0.22 |  | Table 4, col W/o participant FEs Effect, row Analysis of complaint / Vincent AI |
| T3 | T2 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 0.94*** | 0.3 |  | Table 4, col With participant FEs Effect, row Analysis of complaint / o1-preview |
| T3 | T2 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.50** | 0.24 |  | Table 4, col W/o participant FEs Effect, row Analysis of complaint / o1-preview |
| T3 | C |  | Accuracy | full sample |  | reference | ✓ |  | 5.1 | 1.26 |  |  |  | Table 5, col Effect, row Analysis of complaint / Vincent AI |
| T3 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.95*** | 0.33 |  | Table 5, col Effect, row Analysis of complaint / Vincent AI |
| T3 | T1 | C | Accuracy | full sample |  | supporting |  |  |  |  | +18.6% |  |  | Table 5, col % change, row Analysis of complaint / Vincent AI |
| T3 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.98*** | 0.33 |  | Table 5, col Effect, row Analysis of complaint / o1-preview |
| T3 | T2 | C | Accuracy | full sample |  | supporting |  |  |  |  | +19.2% |  |  | Table 5, col % change, row Analysis of complaint / o1-preview |
| T3 | C |  | Analysis | full sample |  | reference | ✓ |  | 4.62 | 1.39 |  |  |  | Table 6, col Effect, row Analysis of complaint / Vincent AI |
| T3 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 1.02*** | 0.33 |  | Table 6, col Effect, row Analysis of complaint / Vincent AI |
| T3 | T1 | C | Analysis | full sample |  | supporting |  |  |  |  | +22.0% |  |  | Table 6, col % change, row Analysis of complaint / Vincent AI |
| T3 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.97*** | 0.33 |  | Table 6, col Effect, row Analysis of complaint / o1-preview |
| T3 | T2 | C | Analysis | full sample |  | supporting |  |  |  |  | +20.9% |  |  | Table 6, col % change, row Analysis of complaint / o1-preview |
| T3 | C |  | Organization | full sample |  | reference | ✓ |  | 4.8 | 1.26 |  |  |  | Table 7, col Effect, row Analysis of complaint / Vincent AI |
| T3 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.16*** | 0.33 |  | Table 7, col Effect, row Analysis of complaint / Vincent AI |
| T3 | T1 | C | Organization | full sample |  | supporting |  |  |  |  | +24.2% |  |  | Table 7, col % change, row Analysis of complaint / Vincent AI |
| T3 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.05*** | 0.33 |  | Table 7, col Effect, row Analysis of complaint / o1-preview |
| T3 | T2 | C | Organization | full sample |  | supporting |  |  |  |  | +21.8% |  |  | Table 7, col % change, row Analysis of complaint / o1-preview |
| T3 | C |  | Clarity | full sample |  | reference | ✓ |  | 5.05 | 1.15 |  |  |  | Table 8, col Effect, row Analysis of complaint / Vincent AI |
| T3 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.84** | 0.33 |  | Table 8, col Effect, row Analysis of complaint / Vincent AI |
| T3 | T1 | C | Clarity | full sample |  | supporting |  |  |  |  | +16.7% |  |  | Table 8, col % change, row Analysis of complaint / Vincent AI |
| T3 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.71** | 0.33 |  | Table 8, col Effect, row Analysis of complaint / o1-preview |
| T3 | T2 | C | Clarity | full sample |  | supporting |  |  |  |  | +14.0% |  |  | Table 8, col % change, row Analysis of complaint / o1-preview |
| T3 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.83 | 1.52 |  |  |  | Table 9, col Effect, row Analysis of complaint |
| T3 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.41*** | 0.33 | *** | Table 9, col Effect, row Analysis of complaint |
| T3 | T1 | C | Professionalism | full sample |  | supporting |  |  |  |  | +29.2% |  |  | Table 9, col % change, row Analysis of complaint |
| T3 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.40*** | 0.33 | *** | Table 9, col Effect, row Analysis of complaint |
| T3 | T2 | C | Professionalism | full sample |  | supporting |  |  |  |  | +28.9% |  |  | Table 9, col % change, row Analysis of complaint |
| T3 | C |  | Time spent (share) | full sample |  | reference | ✓ |  | 0.89 | 0.14 |  |  |  | Table 10, col Effect, row Analysis of complaint |
| T3 | T1 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | (/C0 0.25***) | 0.05 | *** | Table 10, col Effect, row Analysis of complaint |
| T3 | T1 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | (/C0 27.6%) |  |  | Table 10, col % change, row Analysis of complaint |
| T3 | T2 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | (/C0 0.22***) | 0.05 | *** | Table 10, col Effect, row Analysis of complaint |
| T3 | T2 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | (/C0 25.1%) |  |  | Table 10, col % change, row Analysis of complaint |
| T3 | C |  | Productivity | full sample |  | reference | ✓ |  | 28.55 | 9.63 |  |  |  | Table 12, col Effect, row Analysis of complaint |
| T3 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 26.08*** | 8.8 | *** | Table 12, col Effect, row Analysis of complaint |
| T3 | T1 | C | Productivity | full sample |  | supporting |  |  |  |  | +91.4% |  |  | Table 12, col % change, row Analysis of complaint |
| T3 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 22.07*** | 6.35 | *** | Table 12, col Effect, row Analysis of complaint |
| T3 | T2 | C | Productivity | full sample |  | supporting |  |  |  |  | +77.3% |  |  | Table 12, col % change, row Analysis of complaint |
| T4 | C |  | Overall quality score | full sample |  | reference |  |  | 5.28 | 0.88 |  |  |  | Table 4, col W/o participant FEs Effect, row Draft NDA |
| T4 | T1 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.01 | 0.16 |  | Table 4, col W/o participant FEs Effect, row Draft NDA |
| T4 | T1 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | (/C0 0.43) | 0.3 |  | Table 4, col With participant FEs Effect, row Draft NDA |
| T4 | T2 | C | Overall quality score | full sample |  | supporting |  |  |  |  | (/C0 0.22) | 0.17 |  | Table 4, col W/o participant FEs Effect, row Draft NDA |
| T4 | T2 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | (/C0 0.08) | 0.29 |  | Table 4, col With participant FEs Effect, row Draft NDA |
| T4 | C |  | Accuracy | full sample |  | reference | ✓ |  | 5.7 | 0.8 |  |  |  | Table 5, col Effect, row Draft NDA |
| T4 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | (/C0 0.60*) | 0.33 | * | Table 5, col Effect, row Draft NDA |
| T4 | T1 | C | Accuracy | full sample |  | supporting |  |  |  |  | (/C0 10.6%) |  |  | Table 5, col % change, row Draft NDA |
| T4 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | (/C0 0.05) | 0.32 |  | Table 5, col Effect, row Draft NDA |
| T4 | T2 | C | Accuracy | full sample |  | supporting |  |  |  |  | (/C0 0.9%) |  |  | Table 5, col % change, row Draft NDA |
| T4 | C |  | Analysis | full sample |  | reference | ✓ |  | 4.93 | 0.91 |  |  |  | Table 6, col Effect, row Draft NDA |
| T4 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | (/C0 0.66**) | 0.33 | ** | Table 6, col Effect, row Draft NDA |
| T4 | T1 | C | Analysis | full sample |  | supporting |  |  |  |  | (/C0 13.3%) |  |  | Table 6, col % change, row Draft NDA |
| T4 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | (/C0 0.02) | 0.32 |  | Table 6, col Effect, row Draft NDA |
| T4 | T2 | C | Analysis | full sample |  | supporting |  |  |  |  | (/C0 0.3%) |  |  | Table 6, col % change, row Draft NDA |
| T4 | C |  | Organization | full sample |  | reference | ✓ |  | 5.05 | 0.79 |  |  |  | Table 7, col Effect, row Draft NDA |
| T4 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | (/C0 0.49) | 0.33 |  | Table 7, col Effect, row Draft NDA |
| T4 | T1 | C | Organization | full sample |  | supporting |  |  |  |  | (/C0 9.7%) |  |  | Table 7, col % change, row Draft NDA |
| T4 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | (/C0 0.11) | 0.32 |  | Table 7, col Effect, row Draft NDA |
| T4 | T2 | C | Organization | full sample |  | supporting |  |  |  |  | (/C0 2.2%) |  |  | Table 7, col % change, row Draft NDA |
| T4 | C |  | Clarity | full sample |  | reference | ✓ |  | 5.14 | 0.77 |  |  |  | Table 8, col Effect, row Draft NDA |
| T4 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | (/C0 0.46) | 0.33 |  | Table 8, col Effect, row Draft NDA |
| T4 | T1 | C | Clarity | full sample |  | supporting |  |  |  |  | (/C0 8.9%) |  |  | Table 8, col % change, row Draft NDA |
| T4 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | (/C0 0.07) | 0.32 |  | Table 8, col Effect, row Draft NDA |
| T4 | T2 | C | Clarity | full sample |  | supporting |  |  |  |  | (/C0 1.4%) |  |  | Table 8, col % change, row Draft NDA |
| T4 | C |  | Professionalism | full sample |  | reference | ✓ |  | 5.58 | 0.91 |  |  |  | Table 9, col Effect, row Draft NDA |
| T4 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | (/C0 0.33) | 0.33 |  | Table 9, col Effect, row Draft NDA |
| T4 | T1 | C | Professionalism | full sample |  | supporting |  |  |  |  | (/C0 6.0%) |  |  | Table 9, col % change, row Draft NDA |
| T4 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | (/C0 0.18) | 0.32 |  | Table 9, col Effect, row Draft NDA |
| T4 | T2 | C | Professionalism | full sample |  | supporting |  |  |  |  | (/C0 3.2%) |  |  | Table 9, col % change, row Draft NDA |
| T4 | C |  | Time spent (share) | full sample |  | reference | ✓ |  | 0.54 | 0.25 |  |  |  | Table 10, col Effect, row Draft NDA |
| T4 | T1 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | (/C0 0.06) | 0.06 |  | Table 10, col Effect, row Draft NDA |
| T4 | T1 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | (/C0 11.9%) |  |  | Table 10, col % change, row Draft NDA |
| T4 | T2 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | (/C0 0.02) | 0.05 |  | Table 10, col Effect, row Draft NDA |
| T4 | T2 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | (/C0 3.9%) |  |  | Table 10, col % change, row Draft NDA |
| T4 | C |  | Productivity | full sample |  | reference | ✓ |  | 67.12 | 50.93 |  |  |  | Table 12, col Effect, row Draft NDA |
| T4 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 15.72 | 13.45 |  | Table 12, col Effect, row Draft NDA |
| T4 | T1 | C | Productivity | full sample |  | supporting |  |  |  |  | +23.4% |  |  | Table 12, col % change, row Draft NDA |
| T4 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 3.24 | 10.53 |  | Table 12, col Effect, row Draft NDA |
| T4 | T2 | C | Productivity | full sample |  | supporting |  |  |  |  | +4.8% |  |  | Table 12, col % change, row Draft NDA |
| T5 | C |  | Overall quality score | full sample |  | reference |  |  | 3.5 | 1.3 |  |  |  | Table 4, col W/o participant FEs Effect, row Draft motion to consolidate |
| T5 | T1 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.42* | 0.25 | * | Table 4, col W/o participant FEs Effect, row Draft motion to consolidate |
| T5 | T1 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs Effect, row Draft motion to consolidate |
| T5 | T2 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 1.01*** | 0.22 | *** | Table 4, col W/o participant FEs Effect, row Draft motion to consolidate |
| T5 | T2 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 0.41 | 0.27 |  | Table 4, col With participant FEs Effect, row Draft motion to consolidate |
| T5 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.78 | 1.33 |  |  |  | Table 5, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | (/C0 0.05) | 0.15 |  | Table 5, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Accuracy | full sample |  | supporting |  |  |  |  | (/C0 1.4%) |  |  | Table 5, col % change, row Draft motion to consolidate |
| T5 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | (/C0 0.27) | 0.3 |  | Table 5, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Accuracy | full sample |  | supporting |  |  |  |  | (/C0 7.2%) |  |  | Table 5, col % change, row Draft motion to consolidate |
| T5 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.42 | 1.29 |  |  |  | Table 6, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Analysis | full sample |  | supporting |  |  |  |  | +4.8% |  |  | Table 6, col % change, row Draft motion to consolidate / Vincent AI |
| T5 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 6, col Effect, row Draft motion to consolidate / o1-preview |
| T5 | T2 | C | Analysis | full sample |  | supporting |  |  |  |  | +4.7% |  |  | Table 6, col % change, row Draft motion to consolidate / o1-preview |
| T5 | C |  | Organization | full sample |  | reference | ✓ |  | 3.47 | 1.39 |  |  |  | Table 7, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.63* | 0.32 |  | Table 7, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Organization | full sample |  | supporting |  |  |  |  | +18.2% |  |  | Table 7, col % change, row Draft motion to consolidate / Vincent AI |
| T5 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.81** | 0.33 |  | Table 7, col Effect, row Draft motion to consolidate / o1-preview |
| T5 | T2 | C | Organization | full sample |  | supporting |  |  |  |  | +23.3% |  |  | Table 7, col % change, row Draft motion to consolidate / o1-preview |
| T5 | C |  | Clarity | full sample |  | reference | ✓ |  | 3.42 | 0.84 |  |  |  | Table 8, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.33 | 0.32 |  | Table 8, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Clarity | full sample |  | supporting |  |  |  |  | +9.5% |  |  | Table 8, col % change, row Draft motion to consolidate / Vincent AI |
| T5 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect, row Draft motion to consolidate / o1-preview |
| T5 | T2 | C | Clarity | full sample |  | supporting |  |  |  |  | +4.5% |  |  | Table 8, col % change, row Draft motion to consolidate / o1-preview |
| T5 | C |  | Professionalism | full sample |  | reference | ✓ |  | 3.4 | 1.57 |  |  |  | Table 9, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.35 | 0.32 |  | Table 9, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Professionalism | full sample |  | supporting |  |  |  |  | +10.2% |  |  | Table 9, col % change, row Draft motion to consolidate / Vincent AI |
| T5 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.82** | 0.33 |  | Table 9, col Effect, row Draft motion to consolidate / o1-preview |
| T5 | T2 | C | Professionalism | full sample |  | supporting |  |  |  |  | +24.2% |  |  | Table 9, col % change, row Draft motion to consolidate / o1-preview |
| T5 | C |  | Time spent (share) | full sample |  | reference | ✓ |  | 0.64 | 0.27 |  |  |  | Table 10, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | -0.17*** | 0.03 |  | Table 10, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | -26.5% |  |  | Table 10, col % change, row Draft motion to consolidate / Vincent AI |
| T5 | T2 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | -0.21*** | 0.05 |  | Table 10, col Effect, row Draft motion to consolidate / o1-preview |
| T5 | T2 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | -33.0% |  |  | Table 10, col % change, row Draft motion to consolidate / o1-preview |
| T5 | C |  | Productivity | full sample |  | reference | ✓ |  | 35.18 | 24.05 |  |  |  | Table 12, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 |  | Table 12, col Effect, row Draft motion to consolidate / Vincent AI |
| T5 | T1 | C | Productivity | full sample |  | supporting |  |  |  |  | +48.8% |  |  | Table 12, col % change, row Draft motion to consolidate / Vincent AI |
| T5 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 32.11*** | 9.92 |  | Table 12, col Effect, row Draft motion to consolidate / o1-preview |
| T5 | T2 | C | Productivity | full sample |  | supporting |  |  |  |  | +91.3% |  |  | Table 12, col % change, row Draft motion to consolidate / o1-preview |
| T6 | C |  | Overall quality score | full sample |  | reference | ✓ |  | 3.91 | 1.86 |  |  |  | Table 4, col With participant FEs Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 |  | Table 4, col With participant FEs Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.35 | 0.34 |  | Table 4, col W/o participant FEs Effect, row Draft persuasive letter / Vincent AI |
| T6 | T2 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 1.28*** | 0.3 |  | Table 4, col With participant FEs Effect, row Draft persuasive letter / o1-preview |
| T6 | T2 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.82*** | 0.31 |  | Table 4, col W/o participant FEs Effect, row Draft persuasive letter / o1-preview |
| T6 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.44 | 1.89 |  |  |  | Table 5, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | -0.05 | 0.15 |  | Table 5, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Accuracy | full sample |  | supporting |  |  |  |  | -1.5% |  |  | Table 5, col % change, row Draft persuasive letter / Vincent AI |
| T6 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.85*** | 0.29 |  | Table 5, col Effect, row Draft persuasive letter / o1-preview |
| T6 | T2 | C | Accuracy | full sample |  | supporting |  |  |  |  | +24.6% |  |  | Table 5, col % change, row Draft persuasive letter / o1-preview |
| T6 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.46 | 1.85 |  |  |  | Table 6, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.35 | 0.33 |  | Table 6, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Analysis | full sample |  | supporting |  |  |  |  | +10.2% |  |  | Table 6, col % change, row Draft persuasive letter / Vincent AI |
| T6 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 1.38*** | 0.33 |  | Table 6, col Effect, row Draft persuasive letter / o1-preview |
| T6 | T2 | C | Analysis | full sample |  | supporting |  |  |  |  | +39.8% |  |  | Table 6, col % change, row Draft persuasive letter / o1-preview |
| T6 | C |  | Organization | full sample |  | reference | ✓ |  | 4.0 | 1.99 |  |  |  | Table 7, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.18 | 0.33 |  | Table 7, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Organization | full sample |  | supporting |  |  |  |  | +4.5% |  |  | Table 7, col % change, row Draft persuasive letter / Vincent AI |
| T6 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.51*** | 0.33 |  | Table 7, col Effect, row Draft persuasive letter / o1-preview |
| T6 | T2 | C | Organization | full sample |  | supporting |  |  |  |  | +37.9% |  |  | Table 7, col % change, row Draft persuasive letter / o1-preview |
| T6 | C |  | Clarity | full sample |  | reference | ✓ |  | 4.44 | 1.41 |  |  |  | Table 8, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.88*** | 0.33 |  | Table 8, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Clarity | full sample |  | supporting |  |  |  |  | +19.8% |  |  | Table 8, col % change, row Draft persuasive letter / Vincent AI |
| T6 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 1.29*** | 0.33 |  | Table 8, col Effect, row Draft persuasive letter / o1-preview |
| T6 | T2 | C | Clarity | full sample |  | supporting |  |  |  |  | +29.0% |  |  | Table 8, col % change, row Draft persuasive letter / o1-preview |
| T6 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.23 | 1.97 |  |  |  | Table 9, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.40 | 0.33 |  | Table 9, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Professionalism | full sample |  | supporting |  |  |  |  | +9.5% |  |  | Table 9, col % change, row Draft persuasive letter / Vincent AI |
| T6 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.75*** | 0.33 |  | Table 9, col Effect, row Draft persuasive letter / o1-preview |
| T6 | T2 | C | Professionalism | full sample |  | supporting |  |  |  |  | +41.3% |  |  | Table 9, col % change, row Draft persuasive letter / o1-preview |
| T6 | C |  | Time spent (share) | full sample |  | reference | ✓ |  | 0.74 | 0.24 |  |  |  | Table 10, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | -0.17*** | 0.03 |  | Table 10, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | -22.9% |  |  | Table 10, col % change, row Draft persuasive letter / Vincent AI |
| T6 | T2 | C | Time spent (share) | full sample |  | main | ✓ |  |  |  | -0.16*** | 0.05 |  | Table 10, col Effect, row Draft persuasive letter / o1-preview |
| T6 | T2 | C | Time spent (share) | full sample |  | supporting |  |  |  |  | -22.1% |  |  | Table 10, col % change, row Draft persuasive letter / o1-preview |
| T6 | C |  | Productivity | full sample |  | reference | ✓ |  | 28.93 | 13.15 |  |  |  | Table 12, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 |  | Table 12, col Effect, row Draft persuasive letter / Vincent AI |
| T6 | T1 | C | Productivity | full sample |  | supporting |  |  |  |  | +59.3% |  |  | Table 12, col % change, row Draft persuasive letter / Vincent AI |
| T6 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 38.01*** | 12.81 | *** | Table 12, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Productivity | full sample |  | supporting |  |  |  |  | +131.4% |  |  | Table 12, col % change, row Draft persuasive letter |
| T7 | C |  | Overall quality score | full sample |  | reference | ✓ |  | 4.14 | 1.6 |  |  |  | Table 2, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 0.27*** | 0.1 | *** | Table 2, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.26*** | 0.1 | *** | Table 2, col W/o participant FEs Effect, row Vincent AI |
| T7 | T2 | C | Overall quality score | full sample |  | main | ✓ |  |  |  | 0.53*** | 0.09 | *** | Table 2, col With participant FEs Effect, row o1-preview |
| T7 | T2 | C | Overall quality score | full sample |  | supporting |  |  |  |  | 0.52*** | 0.09 | *** | Table 2, col W/o participant FEs Effect, row o1-preview |
| T7 | C |  | Accuracy | full sample |  | reference | ✓ |  | 4.03 | 1.71 |  |  |  | Table 3, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.03 | 0.11 |  | Table 3, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Accuracy | full sample |  | supporting |  |  |  |  | 0.01 | 0.1 |  | Table 3, col W/o participant FEs Effect, row Vincent AI |
| T7 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.10 | 0.12 |  | Table 3, col With participant FEs Effect, row o1-preview |
| T7 | T2 | C | Accuracy | full sample |  | supporting |  |  |  |  | 0.09 | 0.12 |  | Table 3, col W/o participant FEs Effect, row o1-preview |
| T7 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.87 | 1.53 |  |  |  | Table 3, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.17 | 0.11 |  | Table 3, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Analysis | full sample |  | supporting |  |  |  |  | 0.16 | 0.12 |  | Table 3, col W/o participant FEs Effect, row Vincent AI |
| T7 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.36 *** | 0.11 | *** | Table 3, col With participant FEs Effect, row o1-preview |
| T7 | T2 | C | Analysis | full sample |  | supporting |  |  |  |  | 0.35 *** | 0.11 | *** | Table 3, col W/o participant FEs Effect, row o1-preview |
| T7 | C |  | Organization | full sample |  | reference | ✓ |  | 4.25 | 1.55 |  |  |  | Table 3, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.25 * | 0.13 | * | Table 3, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Organization | full sample |  | supporting |  |  |  |  | 0.23 * | 0.13 | * | Table 3, col W/o participant FEs Effect, row Vincent AI |
| T7 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.63 *** | 0.12 | *** | Table 3, col With participant FEs Effect, row o1-preview |
| T7 | T2 | C | Organization | full sample |  | supporting |  |  |  |  | 0.62 *** | 0.12 | *** | Table 3, col W/o participant FEs Effect, row o1-preview |
| T7 | C |  | Clarity | full sample |  | reference | ✓ |  | 4.24 | 1.37 |  |  |  | Table 3, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.47 *** | 0.1 | *** | Table 3, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Clarity | full sample |  | supporting |  |  |  |  | 0.46 *** | 0.09 | *** | Table 3, col W/o participant FEs Effect, row Vincent AI |
| T7 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.61 *** | 0.1 | *** | Table 3, col With participant FEs Effect, row o1-preview |
| T7 | T2 | C | Clarity | full sample |  | supporting |  |  |  |  | 0.60 *** | 0.1 | *** | Table 3, col W/o participant FEs Effect, row o1-preview |
| T7 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.32 | 1.76 |  |  |  | Table 3, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.43 *** | 0.14 | *** | Table 3, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Professionalism | full sample |  | supporting |  |  |  |  | 0.42 *** | 0.14 | *** | Table 3, col W/o participant FEs Effect, row Vincent AI |
| T7 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.95 *** | 0.13 | *** | Table 3, col With participant FEs Effect, row o1-preview |
| T7 | T2 | C | Professionalism | full sample |  | supporting |  |  |  |  | 0.95 *** | 0.12 | *** | Table 3, col W/o participant FEs Effect, row o1-preview |

### Checks: 16 failing, 254 warnings

- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "Draft an email for a client explaining legal precedents in plain language."
- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "Draft a legal memo for a partner grappling with a complex contract-interpretation issue."
- **fail** `tasks[4].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "Draft a motion to consolidate meeting formal court requirements."
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 1.7 does not appear in its quote
- **fail** `tasks[0].results[5].stats:sd` number_not_in_quote: sd = 1.71 does not appear in its quote
- **fail** `tasks[0].results[10].stats:sd` number_not_in_quote: sd = 1.62 does not appear in its quote
- **fail** `tasks[0].results[15].stats:sd` number_not_in_quote: sd = 1.6 does not appear in its quote
- **fail** `tasks[0].results[20].stats:sd` number_not_in_quote: sd = 1.47 does not appear in its quote
- **fail** `tasks[0].results[25].stats:sd` number_not_in_quote: sd = 1.95 does not appear in its quote
- **fail** `tasks[6].results[0].stats:sd` number_not_in_quote: sd = 1.6 does not appear in its quote
- **fail** `tasks[6].results[5].stats:sd` number_not_in_quote: sd = 1.71 does not appear in its quote
- **fail** `tasks[6].results[10].stats:sd` number_not_in_quote: sd = 1.53 does not appear in its quote
- **fail** `tasks[6].results[15].stats:sd` number_not_in_quote: sd = 1.55 does not appear in its quote
- **fail** `tasks[6].results[20].stats:sd` number_not_in_quote: sd = 1.37 does not appear in its quote
- **fail** `tasks[6].results[25].stats:sd` number_not_in_quote: sd = 1.76 does not appear in its quote
- **fail** `estimates[E_T5_V_O3_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 8, column 4): E_T5_V_O3_main, E_T5_o_O3_main
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 675 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 675 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[5].results[38].effect:se` number_on_page_not_in_quote: se = 12.81 is on the cited page but not in the quote
- **warn** `tasks[6].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `tasks[6].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `tasks[6].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 766 is on the cited page but not in the quote
- **warn** `tasks[6].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 766 is on the cited page but not in the quote
- **warn** `tasks[6].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `estimates[E_T_V_O1_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'Vincent AI', 'page': 9}
- **warn** `estimates[E_T_V_O1_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'Vincent AI', 'page': 9}
- **warn** `estimates[E_T_o_O1_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'o1-preview', 'page': 9}
- **warn** `estimates[E_T_o_O1_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'o1-preview', 'page': 9}
- **warn** `estimates[E_T_V_O2_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[E_T_V_O2_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[E_T_o_O2_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'o1-preview', 'page': 10}
- **warn** `estimates[E_T_o_O2_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'o1-preview', 'page': 10}
- **warn** `estimates[E_T_V_O3_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[E_T_V_O3_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[E_T_o_O3_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'o1-preview', 'page': 10}
- **warn** `estimates[E_T_o_O3_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'o1-preview', 'page': 10}
- **warn** `estimates[E_T_V_O4_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[E_T_V_O4_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[E_T_o_O4_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'o1-preview', 'page': 10}
- **warn** `estimates[E_T_o_O4_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'o1-preview', 'page': 10}
- **warn** `estimates[E_T_V_O5_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[E_T_V_O5_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[E_T_o_O5_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'o1-preview', 'page': 10}
- **warn** `estimates[E_T_o_O5_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'o1-preview', 'page': 10}
- **warn** `estimates[E_T_V_O6_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[E_T_V_O6_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[E_T_o_O6_pooled_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'o1-preview', 'page': 10}
- **warn** `estimates[E_T_o_O6_pooled_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'o1-preview', 'page': 10}
- **warn** `estimates[E_T1_V_O1_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'Vincent AI', 'page': 11}
- **warn** `estimates[E_T1_V_O1_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'Vincent AI', 'page': 11}
- **warn** `estimates[E_T1_o_O1_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'o1-preview', 'page': 11}
- **warn** `estimates[E_T1_o_O1_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'o1-preview', 'page': 11}
- **warn** `estimates[E_T1_V_O2_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'Effect', 'row': 'Vincent AI', 'page': 14}
- **warn** `estimates[E_T1_V_O2_pct]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': '% change', 'row': 'Vincent AI', 'page': 14}
- **warn** `estimates[E_T1_o_O2_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'Effect', 'row': 'o1-preview', 'page': 14}
- **warn** `estimates[E_T1_o_O2_pct]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': '% change', 'row': 'o1-preview', 'page': 14}
- **warn** `estimates[E_T1_V_O3_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': 'Effect', 'row': 'Vincent AI', 'page': 15}
- **warn** `estimates[E_T1_V_O3_pct]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': '% change', 'row': 'Vincent AI', 'page': 15}
- **warn** `estimates[E_T1_o_O3_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 6', 'panel': None, 'column': 'Effect', 'row': 'o1-preview', 'page': 15}
- …

## Stability across runs (primary vs r2)

- tasks: 8 of 8 aligned (8 in r2); arms 4 of 4; outcomes 18 of 18
- estimands: 162 in both runs, 0 only here, 0 only in r2
- estimates: 216 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 27/32, arms 218/232
- design cells over 0 runs and the primary: 272 agree, 6 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].task_label`: 'writing_editing' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[6].soc_major_group`: None by 2 of 3 readings; also 23 (1)
- `tasks[6].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[6].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[7].soc_major_group`: None by 2 of 3 readings; also not_applicable (1)
- `tasks[7].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
