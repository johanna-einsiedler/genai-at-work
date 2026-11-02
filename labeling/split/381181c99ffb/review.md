# Split extraction, a trial — AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice (381181c99ffb)

Four passes run 2026-11-02 07:00 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 179,136 input and 150,810 output tokens, about $2.17. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Draft client email | Draft an email for a client explaining legal precedents. | Law students | p. 7 ✓ “Task One: Draft an email for a client (60-min time limit).” |
| T2 | Draft legal memo | Draft a legal memo for a partner. | Law students | p. 7 ✓ “Task Two: Draft a legal memo for a partner (240-min time limit).” |
| T3 | Analysis of complaint | Analyze a complaint and draft a written analysis. | Law students | p. 7 ✓ “Task Three: Analyze a complaint and draft a written analysis (120-min time limit).” |
| T4 | Draft NDA | Draft a nondisclosure agreement (NDA) for a client. | Law students | p. 7 ✓ “Task Four: Draft a nondisclosure agreement (NDA) for a client (180-min time limit).” |
| T5 | Draft motion to consolidate | Draft a motion to consolidate. | Law students | p. 7 ✓ “Task Five: Draft a motion to consolidate (150-min time limit).” |
| T6 | Draft persuasive letter | Draft a persuasive letter addressing enforceability. | Law students | p. 7 ✓ “Task Six: Draft a persuasive letter addressing the enforceability of a covenant not to compete (150-min time limit).” |
| T7 | All tasks pooled | All six legal tasks pooled for aggregate analysis. | Law students | p. 8 ✓ “By pooling the data, however, we can also estimate treatment effects for AI access overall (across tasks and outcomes)” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6, T7 | yes | no_ai_concurrent | No AI | Completed the tasks without any AI assistance. | Law students | 137 | p. 7 ✓ “137 completed at least one task.” | p. 4 ✓ “For two tasks, participants received no AI assistance” |
| T1 | T1, T2, T3, T4, T5, T6, T7 |  |  | Vincent AI | Completed the tasks with access to the mid-2024 version of Vincent AI, a specialized RAG legal AI tool. | Law students | 137 | p. 7 ✓ “137 completed at least one task.” | p. 4 ✓ “for two, they had access to the mid-2024 version of Vincent AI, a leading tool that integrates RAG and automated prompting assistance” |
| T2 | T1, T2, T3, T4, T5, T6, T7 |  |  | o1-preview | Completed the tasks with access to an early AI reasoning model (o1-preview). | Law students | 137 | p. 7 ✓ “137 completed at least one task.” | p. 4 ✓ “and for the remaining two, they worked with an early AI reasoning model (o1-preview).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_qual | Total Score | score | up | performance | rating | productivity_quality | output | sum of five quality attribute scores | p. 11 ✓ “Total score is the sum of all five quality attributes for a given task.” |
| o_acc | Accuracy | score | up | performance | rating | productivity_quality | output | graded on a 1-7 scale | p. 7 ✓ “Accuracy (the precision and usefulness of the research)” |
| o_anal | Analysis | score | up | performance | rating | productivity_quality | output | graded on a 1-7 scale | p. 7 ✓ “Analysis (the depth and insightfulness of the reasoning)” |
| o_org | Organization | score | up | performance | rating | productivity_quality | output | graded on a 1-7 scale | p. 7 ✓ “Organization (the structure of the work product)” |
| o_clar | Clarity | score | up | performance | rating | productivity_quality | output | graded on a 1-7 scale | p. 7 ✓ “Clarity (the quality and persuasiveness of the writing)” |
| o_prof | Professionalism | score | up | performance | rating | productivity_quality | output | graded on a 1-7 scale | p. 7 ✓ “Professionalism (the extent to which directions were followed)” |
| o_time | Time spent | fraction | down | performance | duration | productivity_time | worker | share of allotted time used | p. 8 ✓ “We define efficiency as the fraction of the task’s allotted time spent completing the task” |
| o_prod | Productivity | score per time | up | performance | completion_share | productivity_time | worker | quality index divided by time | p. 8 ✓ “task-level productivity as the sum of the five quality attribute scores divided by the fraction of allotted time spent.” |
| o_hal | Hallucinations | count | down | performance | error_count | productivity_quality | output | count of submissions with at least one hallucination | p. 17 ✓ “hallucinations, which we define as citations to entirely fabricated sources or to real sources cited based on a fundamentally inaccurate understanding” |
| o_sq | Perceived quality impact | rating | up | subjective |  | secondary_outcome | worker | 1-5 survey scale | p. 4 ✗ “questions assessing perceived quality impact, speed impact, satisfaction, improvement, future use, and helpfulness.” |
| o_ss | Perceived speed impact | rating | up | subjective |  | secondary_outcome | worker | 1-5 survey scale | p. 4 ✗ “questions assessing perceived quality impact, speed impact, satisfaction, improvement, future use, and helpfulness.” |
| o_ssat | Satisfaction | rating | up | subjective |  | secondary_outcome | worker | 1-5 survey scale | p. 4 ✗ “questions assessing perceived quality impact, speed impact, satisfaction, improvement, future use, and helpfulness.” |
| o_simp | Perceived improvement | rating | up | subjective |  | secondary_outcome | worker | 1-5 survey scale | p. 4 ✗ “questions assessing perceived quality impact, speed impact, satisfaction, improvement, future use, and helpfulness.” |
| o_sfut | Intended future use | rating | up | subjective |  | secondary_outcome | worker | 1-5 survey scale | p. 4 ✗ “questions assessing perceived quality impact, speed impact, satisfaction, improvement, future use, and helpfulness.” |
| o_shelp | Perceived helpfulness | rating | up | subjective |  | secondary_outcome | worker | 1-5 survey scale | p. 4 ✗ “questions assessing perceived quality impact, speed impact, satisfaction, improvement, future use, and helpfulness.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_vincent | T7 | T1 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 2 | In all tasks pooled, Vincent AI vs No AI on Total Score for full sample | p. 9 ✓ “We report these findings in Table 2. Weighting all tasks and attributes equally, we find that both tools improve work-product quality” |
| e_t2_o1 | T7 | T2 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 2 | In all tasks pooled, o1-preview vs No AI on Total Score for full sample | p. 9 ✓ “We report these findings in Table 2. Weighting all tasks and attributes equally, we find that both tools improve work-product quality” |
| e_t3_acc_vincent | T7 | T1 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 3 | In all tasks pooled, Vincent AI vs No AI on Accuracy for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| e_t3_acc_o1 | T7 | T2 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 3 | In all tasks pooled, o1-preview vs No AI on Accuracy for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| e_t3_anal_vincent | T7 | T1 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 3 | In all tasks pooled, Vincent AI vs No AI on Analysis for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| e_t3_anal_o1 | T7 | T2 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 3 | In all tasks pooled, o1-preview vs No AI on Analysis for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| e_t3_org_vincent | T7 | T1 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 3 | In all tasks pooled, Vincent AI vs No AI on Organization for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| e_t3_org_o1 | T7 | T2 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 3 | In all tasks pooled, o1-preview vs No AI on Organization for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| e_t3_clar_vincent | T7 | T1 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 3 | In all tasks pooled, Vincent AI vs No AI on Clarity for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| e_t3_clar_o1 | T7 | T2 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 3 | In all tasks pooled, o1-preview vs No AI on Clarity for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| e_t3_prof_vincent | T7 | T1 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 3 | In all tasks pooled, Vincent AI vs No AI on Professionalism for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| e_t3_prof_o1 | T7 | T2 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 3 | In all tasks pooled, o1-preview vs No AI on Professionalism for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| e_t4_t1_v | T1 | T1 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 1 | In Draft client email, Vincent AI vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t4_t1_o | T1 | T2 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 1 | In Draft client email, o1-preview vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t4_t2_v | T2 | T1 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 2 | In Draft legal memo, Vincent AI vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t4_t2_o | T2 | T2 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 2 | In Draft legal memo, o1-preview vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t4_t3_v | T3 | T1 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 3 | In Analysis of complaint, Vincent AI vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t4_t3_o | T3 | T2 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 3 | In Analysis of complaint, o1-preview vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t4_t4_v | T4 | T1 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 4 | In Draft NDA, Vincent AI vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t4_t4_o | T4 | T2 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 4 | In Draft NDA, o1-preview vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t4_t5_v | T5 | T1 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 5 | In Draft motion to consolidate, Vincent AI vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t4_t5_o | T5 | T2 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 5 | In Draft motion to consolidate, o1-preview vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t4_t6_v | T6 | T1 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 6 | In Draft persuasive letter, Vincent AI vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t4_t6_o | T6 | T2 vs C | o_qual | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 6 | In Draft persuasive letter, o1-preview vs No AI on Total Score for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| e_t5_t1_v | T1 | T1 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft client email, Vincent AI vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t5_t1_o | T1 | T2 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft client email, o1-preview vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t5_t2_v | T2 | T1 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft legal memo, Vincent AI vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t5_t2_o | T2 | T2 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft legal memo, o1-preview vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t5_t3_v | T3 | T1 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Analysis of complaint, Vincent AI vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t5_t3_o | T3 | T2 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Analysis of complaint, o1-preview vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t5_t4_v | T4 | T1 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft NDA, Vincent AI vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t5_t4_o | T4 | T2 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft NDA, o1-preview vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t5_t5_v | T5 | T1 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft motion to consolidate, Vincent AI vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t5_t5_o | T5 | T2 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft motion to consolidate, o1-preview vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t5_t6_v | T6 | T1 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft persuasive letter, Vincent AI vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t5_t6_o | T6 | T2 vs C | o_acc | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft persuasive letter, o1-preview vs No AI on Accuracy for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t1_v | T1 | T1 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft client email, Vincent AI vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t1_o | T1 | T2 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft client email, o1-preview vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t2_v | T2 | T1 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft legal memo, Vincent AI vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t2_o | T2 | T2 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft legal memo, o1-preview vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t3_v | T3 | T1 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Analysis of complaint, Vincent AI vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t3_o | T3 | T2 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Analysis of complaint, o1-preview vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t4_v | T4 | T1 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft NDA, Vincent AI vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t4_o | T4 | T2 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft NDA, o1-preview vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t5_v | T5 | T1 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft motion to consolidate, Vincent AI vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t5_o | T5 | T2 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft motion to consolidate, o1-preview vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t6_v | T6 | T1 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft persuasive letter, Vincent AI vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t6_t6_o | T6 | T2 vs C | o_anal | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft persuasive letter, o1-preview vs No AI on Analysis for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t1_v | T1 | T1 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft client email, Vincent AI vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t1_o | T1 | T2 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft client email, o1-preview vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t2_v | T2 | T1 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft legal memo, Vincent AI vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t2_o | T2 | T2 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft legal memo, o1-preview vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t3_v | T3 | T1 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Analysis of complaint, Vincent AI vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t3_o | T3 | T2 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Analysis of complaint, o1-preview vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t4_v | T4 | T1 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft NDA, Vincent AI vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t4_o | T4 | T2 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft NDA, o1-preview vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t5_v | T5 | T1 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft motion to consolidate, Vincent AI vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t5_o | T5 | T2 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft motion to consolidate, o1-preview vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t6_v | T6 | T1 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft persuasive letter, Vincent AI vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t7_t6_o | T6 | T2 vs C | o_org | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft persuasive letter, o1-preview vs No AI on Organization for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t1_v | T1 | T1 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft client email, Vincent AI vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t1_o | T1 | T2 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft client email, o1-preview vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t2_v | T2 | T1 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft legal memo, Vincent AI vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t2_o | T2 | T2 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft legal memo, o1-preview vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t3_v | T3 | T1 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Analysis of complaint, Vincent AI vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t3_o | T3 | T2 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Analysis of complaint, o1-preview vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t4_v | T4 | T1 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft NDA, Vincent AI vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t4_o | T4 | T2 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft NDA, o1-preview vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t5_v | T5 | T1 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft motion to consolidate, Vincent AI vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t5_o | T5 | T2 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft motion to consolidate, o1-preview vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t6_v | T6 | T1 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft persuasive letter, Vincent AI vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t8_t6_o | T6 | T2 vs C | o_clar | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft persuasive letter, o1-preview vs No AI on Clarity for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t1_v | T1 | T1 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft client email, Vincent AI vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t1_o | T1 | T2 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft client email, o1-preview vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t2_v | T2 | T1 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft legal memo, Vincent AI vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t2_o | T2 | T2 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft legal memo, o1-preview vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t3_v | T3 | T1 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Analysis of complaint, Vincent AI vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t3_o | T3 | T2 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Analysis of complaint, o1-preview vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t4_v | T4 | T1 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft NDA, Vincent AI vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t4_o | T4 | T2 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft NDA, o1-preview vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t5_v | T5 | T1 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft motion to consolidate, Vincent AI vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t5_o | T5 | T2 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft motion to consolidate, o1-preview vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t6_v | T6 | T1 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft persuasive letter, Vincent AI vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t9_t6_o | T6 | T2 vs C | o_prof | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft persuasive letter, o1-preview vs No AI on Professionalism for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| e_t10_t1_v | T1 | T1 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 8 | In Draft client email, Vincent AI vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t10_t1_o | T1 | T2 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 8 | In Draft client email, o1-preview vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t10_t2_v | T2 | T1 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 9 | In Draft legal memo, Vincent AI vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t10_t2_o | T2 | T2 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 9 | In Draft legal memo, o1-preview vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t10_t3_v | T3 | T1 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 10 | In Analysis of complaint, Vincent AI vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t10_t3_o | T3 | T2 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 10 | In Analysis of complaint, o1-preview vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t10_t4_v | T4 | T1 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 11 | In Draft NDA, Vincent AI vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t10_t4_o | T4 | T2 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 11 | In Draft NDA, o1-preview vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t10_t5_v | T5 | T1 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 12 | In Draft motion to consolidate, Vincent AI vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t10_t5_o | T5 | T2 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 12 | In Draft motion to consolidate, o1-preview vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t10_t6_v | T6 | T1 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 13 | In Draft persuasive letter, Vincent AI vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t10_t6_o | T6 | T2 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 13 | In Draft persuasive letter, o1-preview vs No AI on Time spent for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage” |
| e_t12_t1_v | T1 | T1 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft client email, Vincent AI vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_t12_t1_o | T1 | T2 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft client email, o1-preview vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_t12_t2_v | T2 | T1 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft legal memo, Vincent AI vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_t12_t2_o | T2 | T2 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft legal memo, o1-preview vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_t12_t3_v | T3 | T1 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Analysis of complaint, Vincent AI vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_t12_t3_o | T3 | T2 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Analysis of complaint, o1-preview vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_t12_t4_v | T4 | T1 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft NDA, Vincent AI vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_t12_t4_o | T4 | T2 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft NDA, o1-preview vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_t12_t5_v | T5 | T1 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft motion to consolidate, Vincent AI vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_t12_t5_o | T5 | T2 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft motion to consolidate, o1-preview vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_t12_t6_v | T6 | T1 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft persuasive letter, Vincent AI vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_t12_t6_o | T6 | T2 vs C | o_prod | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft persuasive letter, o1-preview vs No AI on Productivity for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| e_f7_t1_v | T1 | T1 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft client email, Vincent AI vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f7_t1_o | T1 | T2 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft client email, o1-preview vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f7_t2_v | T2 | T1 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft legal memo, Vincent AI vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f7_t2_o | T2 | T2 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft legal memo, o1-preview vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f7_t3_v | T3 | T1 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Analysis of complaint, Vincent AI vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f7_t3_o | T3 | T2 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Analysis of complaint, o1-preview vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f7_t4_v | T4 | T1 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft NDA, Vincent AI vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f7_t4_o | T4 | T2 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft NDA, o1-preview vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f7_t5_v | T5 | T1 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft motion to consolidate, Vincent AI vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f7_t5_o | T5 | T2 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft motion to consolidate, o1-preview vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f7_t6_v | T6 | T1 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft persuasive letter, Vincent AI vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f7_t6_o | T6 | T2 vs C | o_hal | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft persuasive letter, o1-preview vs No AI on Hallucinations for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| e_f14 | T7 | T2 vs C | o_prod | by first-year law school GPA |  | interaction | itt | Figure 14 | In All tasks pooled, o1-preview vs No AI on Productivity for by first-year law school GPA | p. 22 ✓ “Figure 14 through 17 plot two outcomes—productivity and quality—averaged across the two tasks each participant completed” |
| e_f16 | T7 | T1 vs C | o_prod | by first-year law school GPA |  | interaction | itt | Figure 16 | In All tasks pooled, Vincent AI vs No AI on Productivity for by first-year law school GPA | p. 22 ✓ “Figure 14 through 17 plot two outcomes—productivity and quality—averaged across the two tasks each participant completed” |
| e_f15 | T7 | T2 vs C | o_qual | by first-year law school GPA |  | interaction | itt | Figure 15 | In All tasks pooled, o1-preview vs No AI on Total Score for by first-year law school GPA | p. 22 ✓ “Figure 14 through 17 plot two outcomes—productivity and quality—averaged across the two tasks each participant completed” |
| e_f17 | T7 | T1 vs C | o_qual | by first-year law school GPA |  | interaction | itt | Figure 17 | In All tasks pooled, Vincent AI vs No AI on Total Score for by first-year law school GPA | p. 22 ✓ “Figure 14 through 17 plot two outcomes—productivity and quality—averaged across the two tasks each participant completed” |
| e_f18 | T7 | T2 vs C | o_qual | by No-AI baseline score |  | interaction | itt | Figure 18 | In All tasks pooled, o1-preview vs No AI on Total Score for by No-AI baseline score | p. 24 ✓ “Figures 18 and 19 illustrate this approach for o1-preview and Vincent AI, respectively.” |
| e_f19 | T7 | T1 vs C | o_qual | by No-AI baseline score |  | interaction | itt | Figure 19 | In All tasks pooled, Vincent AI vs No AI on Total Score for by No-AI baseline score | p. 24 ✓ “Figures 18 and 19 illustrate this approach for o1-preview and Vincent AI, respectively.” |
| e_f20_sq | T7 | T1 vs T2 | o_sq | full sample |  | ai_vs_ai | itt | Figure 20 | In All tasks pooled, Vincent AI vs o1-preview on Perceived quality impact for full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension” |
| e_f20_ss | T7 | T1 vs T2 | o_ss | full sample |  | ai_vs_ai | itt | Figure 20 | In All tasks pooled, Vincent AI vs o1-preview on Perceived speed impact for full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension” |
| e_f20_ssat | T7 | T1 vs T2 | o_ssat | full sample |  | ai_vs_ai | itt | Figure 20 | In All tasks pooled, Vincent AI vs o1-preview on Satisfaction for full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension” |
| e_f20_simp | T7 | T1 vs T2 | o_simp | full sample |  | ai_vs_ai | itt | Figure 20 | In All tasks pooled, Vincent AI vs o1-preview on Perceived improvement for full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension” |
| e_f20_sfut | T7 | T1 vs T2 | o_sfut | full sample |  | ai_vs_ai | itt | Figure 20 | In All tasks pooled, Vincent AI vs o1-preview on Intended future use for full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension” |
| e_f20_shelp | T7 | T1 vs T2 | o_shelp | full sample |  | ai_vs_ai | itt | Figure 20 | In All tasks pooled, Vincent AI vs o1-preview on Perceived helpfulness for full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension” |
| e_f21_t1 | T1 | T1 vs T2 | o_shelp | full sample |  | ai_vs_ai | itt | Figure 21 | In Draft client email, Vincent AI vs o1-preview on Perceived helpfulness for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| e_f21_t2 | T2 | T1 vs T2 | o_shelp | full sample |  | ai_vs_ai | itt | Figure 21 | In Draft legal memo, Vincent AI vs o1-preview on Perceived helpfulness for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| e_f21_t3 | T3 | T1 vs T2 | o_shelp | full sample |  | ai_vs_ai | itt | Figure 21 | In Analysis of complaint, Vincent AI vs o1-preview on Perceived helpfulness for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| e_f21_t4 | T4 | T1 vs T2 | o_shelp | full sample |  | ai_vs_ai | itt | Figure 21 | In Draft NDA, Vincent AI vs o1-preview on Perceived helpfulness for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| e_f21_t5 | T5 | T1 vs T2 | o_shelp | full sample |  | ai_vs_ai | itt | Figure 21 | In Draft motion to consolidate, Vincent AI vs o1-preview on Perceived helpfulness for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| e_f21_t6 | T6 | T1 vs T2 | o_shelp | full sample |  | ai_vs_ai | itt | Figure 21 | In Draft persuasive letter, Vincent AI vs o1-preview on Perceived helpfulness for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |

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
| Accuracy (SE) | (1.71) |  | o1-preview | 0.09 | (0.12) | 0.10 | (0.12) |
| Analysis | 3.87 | 767 | Vincent AI | 0.16 | (0.12) | 0.17 | (0.11) |
| Analysis (SE) | (1.53) |  | o1-preview | 0.35 ∗∗∗ | (0.11) | 0.36 ∗∗∗ | (0.11) |
| Organization | 4.25 | 767 | Vincent AI | 0.23 ∗ | (0.13) | 0.25 ∗ | (0.13) |
| Organization (SE) | (1.55) |  | o1-preview | 0.62 ∗∗∗ | (0.12) | 0.63 ∗∗∗ | (0.12) |
| Clarity | 4.24 | 766 | Vincent AI | 0.46 ∗∗∗ | (0.09) | 0.47 ∗∗∗ | (0.10) |
| Clarity (SE) | (1.37) |  | o1-preview | 0.60 ∗∗∗ | (0.10) | 0.61 ∗∗∗ | (0.10) |
| Professionalism | 4.32 | 767 | Vincent AI | 0.42 ∗∗∗ | (0.14) | 0.43 ∗∗∗ | (0.14) |
| Professionalism (SE) | (1.76) |  | o1-preview | 0.95 ∗∗∗ | (0.12) | 0.95 ∗∗∗ | (0.13) |

*Notes:* Notes. Effects are shown as absolute changes in the mean attribute score (on the 1–7 scale) relative to the No AI condition. Each row reports results for a single quality attribute, pooling outcomes across all six tasks and weighting tasks equally. Standard errors are clustered at the participant level.N denotes the number of participant–task observations contributing to the attribute-speciﬁc regression; N varies slightly across rows because some participants are missing scores for particular attributes on one or more tasks. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 4 (p. 11) — Treatment Effects on Task Performance Pooled Across Attributes

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | W/o participant FEs Effect | W/o participant FEs SE | With participant FEs Effect | With participant FEs SE |
|---|---|---|---|---|---|---|---|
| Draft client email | 3.86 | 675 | Vincent AI | 0.68** | (0.30) | 0.28* | (0.16) |
| Draft client email (SE) | (1.70) |  | o1-preview | 0.37 | (0.29) | 0.56* | (0.29) |
| Draft legal memo | 3.46 | 625 | Vincent AI | 0.38 | (0.23) | 0.23 | (0.23) |
| Draft legal memo (SE) | (1.41) |  | o1-preview | 0.72*** | (0.23) | 0.10 | (0.28) |
| Analysis of complaint | 4.88 | 635 | Vincent AI | 0.39* | (0.22) | 1.00*** | (0.33) |
| Analysis of complaint (SE) | (1.32) |  | o1-preview | 0.50** | (0.24) | 0.94*** | (0.30) |
| Draft NDA | 5.28 | 635 | Vincent AI | 0.01 | (0.16) | /C0 0.43 | (0.30) |
| Draft NDA (SE) | (0.88) |  | o1-preview | /C0 0.22 | (0.17) | /C0 0.08 | (0.29) |
| Draft motion to consolidate | 3.50 | 634 | Vincent AI | 0.42* | (0.25) | 0.28* | (0.16) |
| Draft motion to consolidate (SE) | (1.30) |  | o1-preview | 1.01*** | (0.22) | 0.41 | (0.27) |
| Draft persuasive letter | 3.91 | 630 | Vincent AI | 0.35 | (0.34) | 0.28* | (0.16) |
| Draft persuasive letter (SE) | (1.86) |  | o1-preview | 0.82*** | (0.31) | 1.28*** | (0.30) |

*Notes:* Notes. Effects are shown as absolute changes in the mean quality score (on the 1–7 scale) relative to the No AI condition. Each row reports results for a single legal task, pooling outcomes across all ﬁve quality attributes and weighting attributes equally. Standard errors are clustered at the participant level. N denotes the number of participant–attribute observations contributing to the task-speciﬁc regression. These estimates are not adjusted for multiple hypothesis testing. ***p < 0.01,**p < 0.05, * p < 0.1.

### Table 5 (p. 14) — Treatment Effects on Task-Level Accuracy

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 3.25 | 135 | Vincent AI | /C0 0.05 | (0.15) | /C0 1.6% |
| Draft client email (SE) | (1.71) |  | o1-preview | /C0 0.21 | (0.29) | /C0 6.3% |
| Draft legal memo | 3.02 | 125 | Vincent AI | 0.09 | (0.32) | +3.0% |
| Draft legal memo (SE) | (1.20) |  | o1-preview | /C0 0.67** | (0.33) | /C0 22.1% |
| Analysis of complaint | 5.10 | 127 | Vincent AI | 0.95*** | (0.33) | +18.6% |
| Analysis of complaint (SE) | (1.26) |  | o1-preview | 0.98*** | (0.33) | +19.2% |
| Draft NDA | 5.70 | 127 | Vincent AI | /C0 0.60* | (0.33) | /C0 10.6% |
| Draft NDA (SE) | (0.80) |  | o1-preview | /C0 0.05 | (0.32) | /C0 0.9% |
| Draft motion to consolidate | 3.78 | 127 | Vincent AI | /C0 0.05 | (0.15) | /C0 1.4% |
| Draft motion to consolidate (SE) | (1.33) |  | o1-preview | /C0 0.27 | (0.30) | /C0 7.2% |
| Draft persuasive letter | 3.44 | 126 | Vincent AI | /C0 0.05 | (0.15) | /C0 1.5% |
| Draft persuasive letter (SE) | (1.89) |  | o1-preview | 0.85*** | (0.29) | +24.6% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Accuracy score (on the 1–7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Accuracy observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 6 (p. 15) — Treatment Effects on Task-Level Analysis

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 3.64 | 135 | Vincent AI | 0.04 | (0.32) | +1.1% |
| Draft client email (SE) | (1.62) |  | o1-preview | /C0 0.02 | (0.32) | /C0 0.5% |
| Draft legal memo | 3.16 | 125 | Vincent AI | 0.16 | (0.32) | +5.0% |
| Draft legal memo (SE) | (1.13) |  | o1-preview | /C0 0.24 | (0.33) | /C0 7.7% |
| Analysis of complaint | 4.62 | 127 | Vincent AI | 1.02*** | (0.33) | +22.0% |
| Analysis of complaint (SE) | (1.39) |  | o1-preview | 0.97*** | (0.33) | +20.9% |
| Draft NDA | 4.93 | 127 | Vincent AI | /C0 0.66** | (0.33) | /C0 13.3% |
| Draft NDA (SE) | (0.91) |  | o1-preview | /C0 0.02 | (0.32) | /C0 0.3% |
| Draft motion to consolidate | 3.42 | 127 | Vincent AI | 0.16 | (0.32) | +4.8% |
| Draft motion to consolidate (SE) | (1.29) |  | o1-preview | 0.16 | (0.33) | +4.7% |
| Draft persuasive letter | 3.46 | 126 | Vincent AI | 0.35 | (0.33) | +10.2% |
| Draft persuasive letter (SE) | (1.85) |  | o1-preview | 1.38*** | (0.33) | +39.8% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Analysis score (on the 1–7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Analysis observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 7 (p. 15) — Treatment Effects on Task-Level Organization

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 4.05 | 135 | Vincent AI | 0.08 | (0.32) | +2.1% |
| Draft client email (SE) | (1.60) |  | o1-preview | 0.49 | (0.32) | +12.1% |
| Draft legal memo | 4.14 | 125 | Vincent AI | /C0 0.07 | (0.32) | /C0 1.8% |
| Draft legal memo (SE) | (1.57) |  | o1-preview | 0.19 | (0.33) | +4.6% |
| Analysis of complaint | 4.80 | 127 | Vincent AI | 1.16*** | (0.33) | +24.2% |
| Analysis of complaint (SE) | (1.26) |  | o1-preview | 1.05*** | (0.33) | +21.8% |
| Draft NDA | 5.05 | 127 | Vincent AI | /C0 0.49 | (0.33) | /C0 9.7% |
| Draft NDA (SE) | (0.79) |  | o1-preview | /C0 0.11 | (0.32) | /C0 2.2% |
| Draft motion to consolidate | 3.47 | 127 | Vincent AI | 0.63* | (0.32) | +18.2% |
| Draft motion to consolidate (SE) | (1.39) |  | o1-preview | 0.81** | (0.33) | +23.3% |
| Draft persuasive letter | 4.00 | 126 | Vincent AI | 0.18 | (0.33) | +4.5% |
| Draft persuasive letter (SE) | (1.99) |  | o1-preview | 1.51*** | (0.33) | +37.9% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Organization score (on the 1–7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Organization observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 8 (p. 16) — Treatment Effects on Task-Level Clarity

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 4.11 | 135 | Vincent AI | 0.58* | (0.32) | +14.2% |
| Draft client email (SE) | (1.47) |  | o1-preview | 1.27*** | (0.32) | +30.9% |
| Draft legal memo | 3.35 | 125 | Vincent AI | 0.55* | (0.32) | +16.6% |
| Draft legal memo (SE) | (1.33) |  | o1-preview | 0.16 | (0.33) | +4.8% |
| Analysis of complaint | 5.05 | 127 | Vincent AI | 0.84** | (0.33) | +16.7% |
| Analysis of complaint (SE) | (1.15) |  | o1-preview | 0.71** | (0.33) | +14.0% |
| Draft NDA | 5.14 | 127 | Vincent AI | /C0 0.46 | (0.33) | /C0 8.9% |
| Draft NDA (SE) | (0.77) |  | o1-preview | /C0 0.07 | (0.32) | /C0 1.4% |
| Draft motion to consolidate | 3.42 | 126 | Vincent AI | 0.33 | (0.32) | +9.5% |
| Draft motion to consolidate (SE) | (0.84) |  | o1-preview | 0.16 | (0.33) | +4.5% |
| Draft persuasive letter | 4.44 | 126 | Vincent AI | 0.88*** | (0.33) | +19.8% |
| Draft persuasive letter (SE) | (1.41) |  | o1-preview | 1.29*** | (0.33) | +29.0% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Clarity score (on the 1–7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Clarity observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 9 (p. 16) — Treatment Effects on Task-Level Professionalism

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 4.30 | 135 | Vincent AI | 0.36 | (0.32) | +8.3% |
| Draft client email (SE) | (1.95) |  | o1-preview | 1.26*** | (0.32) | +29.3% |
| Draft legal memo | 3.63 | 125 | Vincent AI | 0.44 | (0.32) | +12.1% |
| Draft legal memo (SE) | (1.56) |  | o1-preview | 0.68** | (0.33) | +18.6% |
| Analysis of complaint | 4.83 | 127 | Vincent AI | 1.41*** | (0.33) | +29.2% |
| Analysis of complaint (SE) | (1.52) |  | o1-preview | 1.40*** | (0.33) | +28.9% |
| Draft NDA | 5.58 | 127 | Vincent AI | /C0 0.33 | (0.33) | /C0 6.0% |
| Draft NDA (SE) | (0.91) |  | o1-preview | /C0 0.18 | (0.32) | /C0 3.2% |
| Draft motion to consolidate | 3.40 | 127 | Vincent AI | 0.35 | (0.32) | +10.2% |
| Draft motion to consolidate (SE) | (1.57) |  | o1-preview | 0.82** | (0.33) | +24.2% |
| Draft persuasive letter | 4.23 | 126 | Vincent AI | 0.40 | (0.33) | +9.5% |
| Draft persuasive letter (SE) | (1.97) |  | o1-preview | 1.75*** | (0.33) | +41.3% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Professionalism observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 10 (p. 18) — Treatment Effects on Task Time Spent (Share of Allotted Time)

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 0.84 | 134 | Vincent AI | /C0 0.17*** | (0.03) | /C0 20.2% |
| Draft client email (SE) | (0.16) |  | o1-preview | /C0 0.05 | (0.06) | /C0 6.4% |
| Draft legal memo | 0.76 | 124 | Vincent AI | /C0 0.18*** | (0.05) | /C0 23.5% |
| Draft legal memo (SE) | (0.19) |  | o1-preview | /C0 0.20*** | (0.06) | /C0 25.7% |
| Analysis of complaint | 0.89 | 126 | Vincent AI | /C0 0.25*** | (0.05) | /C0 27.6% |
| Analysis of complaint (SE) | (0.14) |  | o1-preview | /C0 0.22*** | (0.05) | /C0 25.1% |
| Draft NDA | 0.54 | 127 | Vincent AI | /C0 0.06 | (0.06) | /C0 11.9% |
| Draft NDA (SE) | (0.25) |  | o1-preview | /C0 0.02 | (0.05) | /C0 3.9% |
| Draft motion to consolidate | 0.64 | 127 | Vincent AI | /C0 0.17*** | (0.03) | /C0 26.5% |
| Draft motion to consolidate (SE) | (0.27) |  | o1-preview | /C0 0.21*** | (0.05) | /C0 33.0% |
| Draft persuasive letter | 0.74 | 126 | Vincent AI | /C0 0.17*** | (0.03) | /C0 22.9% |
| Draft persuasive letter (SE) | (0.24) |  | o1-preview | /C0 0.16*** | (0.05) | /C0 22.1% |

*Notes:* Notes. Effects are shown as absolute changes in the fraction of the task’s allotted time that the participant spent relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing time-spent observations for the corresponding task. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 11 (p. 22) — Average Time Spent Completing Tasks With and Without GPT-4 (Choi et al., 2024)

Cells found on the page: 20/20 (table_cells).

| Task | No GPT-4 (Std. Dev.) | With GPT-4 (Std. Dev.) | Difference (95%CI) | % Diff. | p value |
|---|---|---|---|---|---|
| Complaint Drafting | 160.69 (72.38) | 122.00 (66.80) | /C0 38.77 ( /C0 64.00, /C0 13.36) | 24.1 | 0.0018 |
| Contract Drafting | 69.72 (32.00) | 47.59 (31.09) | /C0 22.40 ( /C0 33.71, /C0 10.91) | 32.1 | 0.0000 |
| Employee Handbook | 37.24 (9.55) | 29.41 (13.42) | /C0 7.84 ( /C0 12.03, /C0 3.74) | 21.1 | 0.0000 |
| Client Memo | 244.41 (58.03) | 215.69 (72.96) | /C0 28.75 ( /C0 52.59, /C0 5.05) | 11.8 | 0.0152 |

*Notes:* Notes. This table reproduces results reported in Choi et al. (2024) showing the average time their participants spent completing several legal tasks (in minutes) with and without access to GPT-4. See Choi et al. (2024) for details on the experimental design and estimation strategy.

### Table 12 (p. 22) — Treatment Effects on Task-Level Productivity

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 23.57 | 134 | Vincent AI | 17.16*** | (3.21) | +72.8% |
| Draft client email (SE) | (10.70) |  | o1-preview | 4.97 | (6.50) | +21.1% |
| Draft legal memo | 24.08 | 124 | Vincent AI | 19.27*** | (6.00) | +80.0% |
| Draft legal memo (SE) | (10.02) |  | o1-preview | 25.86*** | (7.23) | +107.4% |
| Analysis of complaint | 28.55 | 126 | Vincent AI | 26.08*** | (8.80) | +91.4% |
| Analysis of complaint (SE) | (9.63) |  | o1-preview | 22.07*** | (6.35) | +77.3% |
| Draft NDA | 67.12 | 127 | Vincent AI | 15.72 | (13.45) | +23.4% |
| Draft NDA (SE) | (50.93) |  | o1-preview | 3.24 | (10.53) | +4.8% |
| Draft motion to consolidate | 35.18 | 127 | Vincent AI | 17.16*** | (3.21) | +48.8% |
| Draft motion to consolidate (SE) | (24.05) |  | o1-preview | 32.11*** | (9.92) | +91.3% |
| Draft persuasive letter | 28.93 | 126 | Vincent AI | 17.16*** | (3.21) | +59.3% |
| Draft persuasive letter (SE) | (13.15) |  | o1-preview | 38.01*** | (12.81) | +131.4% |

*Notes:* Notes. Effects are shown as absolute changes in task productivity, deﬁned as the sum of the ﬁve quality attribute scores divided by the fraction of the task’s allotted time that the participant spent, relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speciﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing valid quality and time-spent observations for the corresponding task. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Figure 1 (p. 11) — Total Score Distributions, Draft Client Email.

Distribution of total scores for Draft Client Email by AI condition.

| label | value |
|---|---|
| Total N | 135 |

Numbers found on the page: 1/1.

### Figure 2 (p. 12) — Total Score Distributions, Draft Legal Memo.

Distribution of total scores for Draft Legal Memo by AI condition.

| label | value |
|---|---|
| Total N | 125 |

Numbers found on the page: 1/1.

### Figure 3 (p. 12) — Total Score Distributions, Analysis of Complaint.

Distribution of total scores for Analysis of Complaint by AI condition.

| label | value |
|---|---|
| Total N | 127 |

Numbers found on the page: 1/1.

### Figure 4 (p. 13) — Total Score Distributions, Draft NDA.

Distribution of total scores for Draft NDA by AI condition.

| label | value |
|---|---|
| Total N | 127 |

Numbers found on the page: 1/1.

### Figure 5 (p. 13) — Total Score Distributions, Draft Motion to Consolidate.

Distribution of total scores for Draft Motion to Consolidate by AI condition.

| label | value |
|---|---|
| Total N | 127 |

Numbers found on the page: 1/1.

### Figure 6 (p. 14) — Total Score Distributions, Draft Persuasive Letter.

Distribution of total scores for Draft Persuasive Letter by AI condition.

| label | value |
|---|---|
| Total N | 126 |

Numbers found on the page: 1/1.

### Figure 7 (p. 17) — Hallucinations.

Number of submissions by task and AI condition in which at least one hallucination was identified.

### Figure 8 (p. 19) — Time Spent Distributions, Draft Client Email.

Distribution of time spent on Draft Client Email by AI condition.

| label | value |
|---|---|
| Total N | 134 |

Numbers found on the page: 1/1.

### Figure 9 (p. 19) — Time Spent Distributions, Draft Legal Memo.

Distribution of time spent on Draft Legal Memo by AI condition.

| label | value |
|---|---|
| Total N | 124 |

Numbers found on the page: 1/1.

### Figure 10 (p. 20) — Time Spent Distributions, Analysis of Complaint.

Distribution of time spent on Analysis of Complaint by AI condition.

| label | value |
|---|---|
| Total N | 126 |

Numbers found on the page: 1/1.

### Figure 11 (p. 20) — Time Spent Distributions, Draft NDA.

Distribution of time spent on Draft NDA by AI condition.

| label | value |
|---|---|
| Total N | 127 |

Numbers found on the page: 1/1.

### Figure 12 (p. 21) — Time Spent Distributions, Draft Motion to Consolidate.

Distribution of time spent on Draft Motion to Consolidate by AI condition.

| label | value |
|---|---|
| Total N | 127 |

Numbers found on the page: 1/1.

### Figure 13 (p. 21) — Time Spent Distributions, Draft Persuasive Letter.

Distribution of time spent on Draft Persuasive Letter by AI condition.

| label | value |
|---|---|
| Total N | 126 |

Numbers found on the page: 1/1.

### Figure 14 (p. 23) — Productivity and First-Year Law School GPA, o1-preview.

Participant-level productivity against first-year law school GPA for o1-preview.

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 15 (p. 24) — Total Score and First-Year Law School GPA, o1-preview.

Participant-level total score against first-year law school GPA for o1-preview.

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 16 (p. 25) — Productivity and First-Year Law School GPA, Vincent AI.

Participant-level productivity against first-year law school GPA for Vincent AI.

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 17 (p. 26) — Total Score and First-Year Law School GPA, Vincent AI.

Participant-level total score against first-year law school GPA for Vincent AI.

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 18 (p. 27) — Change in Standardized Performance Relative to No-AI Benchmark, o1-preview.

Participant's average standardized performance on tasks completed without AI assistance against change in standardized performance when using o1-preview.

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 19 (p. 28) — Change in Standardized Performance Relative to No-AI Benchmark, Vincent AI.

Participant's average standardized performance on tasks completed without AI assistance against change in standardized performance when using Vincent AI.

| label | value |
|---|---|
| Total N | 122 participants |

Numbers found on the page: 1/1.

### Figure 20 (p. 29) — Self-Reported Experiences with o1-preview and Vincent AI.

Mean participant ratings on post-experiment survey questions assessing perceived quality impact, speed impact, satisfaction, improvement, future use, and helpfulness.

| label | value |
|---|---|
| Total N | 113 to 114 participants |

Numbers found on the page: 1/1.

### Figure 21 (p. 29) — Perceived Helpfulness by Task and AI Tool.

Mean participant ratings of the perceived helpfulness of o1-preview and Vincent AI for each of the six assigned tasks.

| label | value |
|---|---|
| Total N | 35 to 41 participants |

Numbers found on the page: 1/1.

### Numbers stated in the text

- p. 3 ✓ “Our study evaluates the performance of 137 law students from the University of Minnesota and the University of Michigan on various legal tasks with or without access to AI tools.” — Sample size of law students in the study
- p. 3 ✓ “We asked each participant to complete six realistic legal tasks developed in collaboration with practicing lawyers.” — Number of legal tasks assigned to each participant
- p. 3 ✓ “For two tasks, participants received no AI assistance; for two, they had access to the mid-2024 version of Vincent AI, a leading tool that integrates RAG and automated prompting assistance; and for the remaining two, they worked with an early AI reasoning model (o1-preview).” — Allocation of tasks to control and AI arms
- p. 4 ✓ “On the other hand, Vincent AI-supported work appears to contain fewer “hallucinated” citations to nonexistent source materials (3 total) than work produced using o1-preview (11 total).” — Total hallucinated citations by AI tool
- p. 6 ✓ “More than 250 students expressed interest in participating.” — Number of students interested in the study
- p. 6 ✓ “Of these students, 153 formally enrolled in the study, 125 students completed all tasks, and 137 completed at least one task.” — Number of students enrolled and completing tasks
- p. 7 ✓ “After participants formally enrolled, we randomly assigned them to one of three groups of equal size.” — Number of experimental groups
- p. 7 ✓ “The study began with all participants in the study completing three online training modules.” — Number of training modules
- p. 7 ✓ “Task One : Draft an email for a client (60-min time limit).” — Time limit for Task One
- p. 7 ✓ “Task Two: Draft a legal memo for a partner (240-min time limit).” — Time limit for Task Two
- p. 7 ✓ “Task Three: Analyze a complaint and draft a written analysis (120-min time limit).” — Time limit for Task Three
- p. 7 ✓ “Task Four : Draft a nondisclosure agreement (NDA) for a client (180-min time limit).” — Time limit for Task Four
- p. 7 ✓ “Task Five: Draft a motion to consolidate (150-min time limit).” — Time limit for Task Five
- p. 7 ✓ “Task Six : Draft a persuasive letter addressing the enforceability of a covenant not to compete (150-min time limit).” — Time limit for Task Six
- p. 7 ✓ “We use a standard 1–7 scale to assess performance on each attribute for each task.” — Scale used for assessing performance
- p. 8 ✓ “Following Equations ( 1) and ( 2), one straightforward way to proceed would be to produce treatment estimates for each task and attribute, with approximately 125 observations per test, treating each attribute outcome for each task separately and conducting the test by separate regressions for each task/attribute.” — Approximate number of observations per test
- p. 8 ✓ “To elaborate, for each participant, we have performance information about six tasks and five attribute scores per task using the same 1 –7 scale, which gives us 30 total observations per participant (if the participant completed all tasks).” — Number of observations per participant
- p. 9 ✓ “We collected responses from 120 participants.” — Number of responses collected from post-experiment survey
- p. 9 ✓ “Weighting all tasks and attributes equally, we find that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” — Overall effect on work-product quality
- p. 9 ✓ “Relative to control-group standard deviations, access to Vincent AI improves quality by roughly 0.15 to 0.20 standard deviations, while o1-preview produces gains of approximately 0.30 to 0.35 standard deviations.” — Effect on quality in standard deviations
- p. 9 ✓ “Because standard deviations capture the typical spread in the quality of work product without access to AI tools (i.e., of the control group), expressing effects in standard-deviation units (SD) provides an intuitive sense of magnitude: a 0.30 to 0.35 SD improvement is roughly equivalent to moving a lawyer from the 50th percentile of writing quality to about the 62nd to 64th percentile, and a 0.20 SD improvement corresponds to a shift to roughly the 58th percentile.” — Interpretation of standard deviation improvements
- p. 9 ✓ “For example, in Table 9 ,w e find evidence that o1-preview improves Professionalism on the analyzing a complaint task by nearly a full standard deviation (0.92 SD improvement), an effect size consistent with moving a lawyer from the 50th percentile to roughly the mid-80s to high-80s in terms of quality (a striking improvement in practical terms and entirely separate from accompanying speed gains).” — Effect on Professionalism for analyzing a complaint
- p. 17 ✓ “Indeed, we identified fewer hallucinations in tasks completed with Vincent AI (3 total) than in those completed without any AI assistance at all (4 total).” — Hallucinations for Vincent AI vs No AI
- p. 17 ✓ “By contrast, tasks completed with o1-preview exhibit a substantially higher absolute number of hallucinations (11 total).” — Hallucinations for o1-preview
- p. 17 ✓ “Choi et al. (2024) report that access to GPT-4 reduces the time needed to complete realistic lawyering tasks by 12 to 32%.” — Time reduction from GPT-4 in a prior study
- p. 17 ✓ “Under the participant fixed-effects specification, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on five of the six tasks we evaluate, with the lone exception of Draft NDA, where neither tool appears to meaningfully affect time spent.” — Time reduction from Vincent AI and o1-preview
- p. 18 ✓ “Access to Vincent AI generates substantial improvements on five of the six tasks, ranging from roughly +50% to +110%.” — Productivity improvements from Vincent AI
- p. 18 ✓ “Access to o1-preview produces comparably large and, on several tasks, even larger gains, improving productivity on four tasks with increases of about +75% to +130%.” — Productivity improvements from o1-preview
- p. 18 ✓ “To put these magnitudes in perspective, a 130% increase in productivity means that lawyers using o1-preview produce more than twice as much quality-adjusted work after accounting for the fraction of the task’s allotted time spent (for example, by completing a task in less than half the allotted time without sacrificing quality or by delivering substantially higher-quality work in the same amount of time).” — Interpretation of productivity increase
- p. 22 ✓ “Although the overall number of hallucinated citations was very small (18 across all treatment groups on a total of 768 tasks), the pattern of inaccuracies was clear.” — Overall number of hallucinated citations

## c. The estimates mapped to the estimands

### e_t2_vincent — In all tasks pooled, Vincent AI vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_vincent_1 | main | Table 2, col With participant FEs Effect, row Vincent AI | With participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.27*** | 0.27 | mean_difference | score | 0.1 |  |  | *** |  | participant level | p. 9 ✓ “Vincent AI 0.26*** (0.10) 0.27*** (0.10)” | p. 9 ✓ “Weighting all tasks and attributes equally, we find that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” |
| e_t2_vincent_2 | supporting | Table 2, col W/o participant FEs Effect, row Vincent AI | Without participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.26*** | 0.26 | mean_difference | score | 0.1 |  |  | *** |  | participant level | p. 9 ✓ “Vincent AI 0.26*** (0.10) 0.27*** (0.10)” |  |

*Why e_t2_vincent_1 is the main estimate:* The authors state they rely on the fixed-effects model to more cleanly capture the causal effect.

### e_t2_o1 — In all tasks pooled, o1-preview vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_o1_1 | main | Table 2, col With participant FEs Effect, row o1-preview | With participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.53*** | 0.53 | mean_difference | score | 0.09 |  |  | *** |  | participant level | p. 9 ✓ “o1-preview 0.52*** (0.09) 0.53*** (0.09)” | p. 9 ✓ “Weighting all tasks and attributes equally, we find that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” |
| e_t2_o1_2 | supporting | Table 2, col W/o participant FEs Effect, row o1-preview | Without participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.52*** | 0.52 | mean_difference | score | 0.09 |  |  | *** |  | participant level | p. 9 ✓ “o1-preview 0.52*** (0.09) 0.53*** (0.09)” |  |

*Why e_t2_o1_1 is the main estimate:* The authors state they rely on the fixed-effects model to more cleanly capture the causal effect.

### e_t3_acc_vincent — In all tasks pooled, Vincent AI vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_acc_vincent_1 | main | Table 3, col With participant FEs Effect, row Accuracy | With participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.03 | 0.03 | mean_difference | score | 0.11 |  |  |  |  | participant level | p. 10 ✓ “Accuracy 4.03 767 Vincent AI 0.01 (0.10) 0.03 (0.11)” |  |
| e_t3_acc_vincent_2 | supporting | Table 3, col W/o participant FEs Effect, row Accuracy | Without participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.01 | 0.01 | mean_difference | score | 0.1 |  |  |  |  | participant level | p. 10 ✓ “Accuracy 4.03 767 Vincent AI 0.01 (0.10) 0.03 (0.11)” |  |

*Why e_t3_acc_vincent_1 is the main estimate:* The fixed-effects model is preferred to account for differences across participants.

### e_t3_acc_o1 — In all tasks pooled, o1-preview vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_acc_o1_1 | main | Table 3, col With participant FEs Effect, row Accuracy | With participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.10 | 0.1 | mean_difference | score | 0.12 |  |  |  |  | participant level | p. 10 ✓ “Accuracy (SE) (1.71) o1-preview 0.09 (0.12) 0.10 (0.12)” |  |
| e_t3_acc_o1_2 | supporting | Table 3, col W/o participant FEs Effect, row Accuracy | Without participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.09 | 0.09 | mean_difference | score | 0.12 |  |  |  |  | participant level | p. 10 ✓ “Accuracy (SE) (1.71) o1-preview 0.09 (0.12) 0.10 (0.12)” |  |

*Why e_t3_acc_o1_1 is the main estimate:* The fixed-effects model is preferred to account for differences across participants.

### e_t3_anal_vincent — In all tasks pooled, Vincent AI vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_anal_vincent_1 | main | Table 3, col With participant FEs Effect, row Analysis | With participant fixed effects |  | 3.87 | 1.53 |  |  |  | 767 | 0.17 | 0.17 | mean_difference | score | 0.11 |  |  |  |  | participant level | p. 10 ✓ “Analysis 3.87 767 Vincent AI 0.16 (0.12) 0.17 (0.11)” |  |

*Why e_t3_anal_vincent_1 is the main estimate:* The fixed-effects model is preferred to account for differences across participants.

### e_t3_anal_o1 — In all tasks pooled, o1-preview vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_anal_o1_1 | main | Table 3, col With participant FEs Effect, row Analysis | With participant fixed effects |  | 3.87 | 1.53 |  |  |  | 767 | 0.36 ∗∗∗ | 0.36 | mean_difference | score | 0.11 |  |  | *** |  | participant level | p. 10 ✓ “Analysis (SE) (1.53) o1-preview 0.35 ∗∗∗ (0.11) 0.36 ∗∗∗ (0.11)” |  |

*Why e_t3_anal_o1_1 is the main estimate:* The fixed-effects model is preferred to account for differences across participants.

### e_t3_org_vincent — In all tasks pooled, Vincent AI vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_org_vincent_1 | main | Table 3, col With participant FEs Effect, row Organization | With participant fixed effects |  | 4.25 | 1.55 |  |  |  | 767 | 0.25 ∗ | 0.25 | mean_difference | score | 0.13 |  |  | * |  | participant level | p. 10 ✓ “Organization 4.25 767 Vincent AI 0.23 ∗ (0.13) 0.25 ∗ (0.13)” |  |

*Why e_t3_org_vincent_1 is the main estimate:* The fixed-effects model is preferred to account for differences across participants.

### e_t3_org_o1 — In all tasks pooled, o1-preview vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_org_o1_1 | main | Table 3, col With participant FEs Effect, row Organization | With participant fixed effects |  | 4.25 | 1.55 |  |  |  | 767 | 0.63 ∗∗∗ | 0.63 | mean_difference | score | 0.12 |  |  | *** |  | participant level | p. 10 ✓ “Organization (SE) (1.55) o1-preview 0.62 ∗∗∗ (0.12) 0.63 ∗∗∗ (0.12)” |  |

*Why e_t3_org_o1_1 is the main estimate:* The fixed-effects model is preferred to account for differences across participants.

### e_t3_clar_vincent — In all tasks pooled, Vincent AI vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_clar_vincent_1 | main | Table 3, col With participant FEs Effect, row Clarity | With participant fixed effects |  | 4.24 | 1.37 |  |  |  | 766 | 0.47 ∗∗∗ | 0.47 | mean_difference | score | 0.1 |  |  | *** |  | participant level | p. 10 ✓ “Clarity 4.24 766 Vincent AI 0.46 ∗∗∗ (0.09) 0.47 ∗∗∗ (0.10)” |  |

*Why e_t3_clar_vincent_1 is the main estimate:* The fixed-effects model is preferred to account for differences across participants.

### e_t3_clar_o1 — In all tasks pooled, o1-preview vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_clar_o1_1 | main | Table 3, col With participant FEs Effect, row Clarity | With participant fixed effects |  | 4.24 | 1.37 |  |  |  | 766 | 0.61 ∗∗∗ | 0.61 | mean_difference | score | 0.1 |  |  | *** |  | participant level | p. 10 ✓ “Clarity (SE) (1.37) o1-preview 0.60 ∗∗∗ (0.10) 0.61 ∗∗∗ (0.10)” |  |

*Why e_t3_clar_o1_1 is the main estimate:* The fixed-effects model is preferred to account for differences across participants.

### e_t3_prof_vincent — In all tasks pooled, Vincent AI vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_prof_vincent_1 | main | Table 3, col With participant FEs Effect, row Professionalism | With participant fixed effects |  | 4.32 | 1.76 |  |  |  | 767 | 0.43 ∗∗∗ | 0.43 | mean_difference | score | 0.14 |  |  | *** |  | participant level | p. 10 ✓ “Professionalism 4.32 767 Vincent AI 0.42 ∗∗∗ (0.14) 0.43 ∗∗∗ (0.14)” |  |

*Why e_t3_prof_vincent_1 is the main estimate:* The fixed-effects model is preferred to account for differences across participants.

### e_t3_prof_o1 — In all tasks pooled, o1-preview vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_prof_o1_1 | main | Table 3, col With participant FEs Effect, row Professionalism | With participant fixed effects |  | 4.32 | 1.76 |  |  |  | 767 | 0.95 ∗∗∗ | 0.95 | mean_difference | score | 0.13 |  |  | *** |  | participant level | p. 10 ✓ “Professionalism (SE) (1.76) o1-preview 0.95 ∗∗∗ (0.12) 0.95 ∗∗∗ (0.13)” |  |

*Why e_t3_prof_o1_1 is the main estimate:* The fixed-effects model is preferred to account for differences across participants.

### e_t4_t1_v — In Draft client email, Vincent AI vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t1_v_1 | main | Table 4, col With participant FEs Effect, row Draft client email | With participant fixed effects |  | 3.86 | 1.7 |  |  |  | 675 | 0.28* | 0.28 | mean_difference | score | 0.16 |  |  | * |  | participant level | p. 11 ✓ “Draft client email 3.86 675 Vincent AI 0.68** (0.30) 0.28* (0.16)” |  |

*Why e_t4_t1_v_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t4_t1_o — In Draft client email, o1-preview vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t1_o_1 | main | Table 4, col With participant FEs Effect, row Draft client email | With participant fixed effects |  | 3.86 | 1.7 |  |  |  | 675 | 0.56* | 0.56 | mean_difference | score | 0.29 |  |  | * |  | participant level | p. 11 ✓ “Draft client email (SE) (1.70) o1-preview 0.37 (0.29) 0.56* (0.29)” |  |

*Why e_t4_t1_o_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t4_t2_v — In Draft legal memo, Vincent AI vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t2_v_1 | main | Table 4, col With participant FEs Effect, row Draft legal memo | With participant fixed effects |  | 3.46 | 1.41 |  |  |  | 625 | 0.23 | 0.23 | mean_difference | score | 0.23 |  |  |  |  | participant level | p. 11 ✓ “Draft legal memo 3.46 625 Vincent AI 0.38 (0.23) 0.23 (0.23)” |  |

*Why e_t4_t2_v_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t4_t2_o — In Draft legal memo, o1-preview vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t2_o_1 | main | Table 4, col With participant FEs Effect, row Draft legal memo | With participant fixed effects |  | 3.46 | 1.41 |  |  |  | 625 | 0.10 | 0.1 | mean_difference | score | 0.28 |  |  |  |  | participant level | p. 11 ✓ “Draft legal memo (SE) (1.41) o1-preview 0.72*** (0.23) 0.10 (0.28)” |  |

*Why e_t4_t2_o_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t4_t3_v — In Analysis of complaint, Vincent AI vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t3_v_1 | main | Table 4, col With participant FEs Effect, row Analysis of complaint | With participant fixed effects |  | 4.88 | 1.32 |  |  |  | 635 | 1.00*** | 1.0 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 11 ✓ “Analysis of complaint 4.88 635 Vincent AI 0.39* (0.22) 1.00*** (0.33)” |  |

*Why e_t4_t3_v_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t4_t3_o — In Analysis of complaint, o1-preview vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t3_o_1 | main | Table 4, col With participant FEs Effect, row Analysis of complaint | With participant fixed effects |  | 4.88 | 1.32 |  |  |  | 635 | 0.94*** | 0.94 | mean_difference | score | 0.3 |  |  | *** |  | participant level | p. 11 ✓ “Analysis of complaint (SE) (1.32) o1-preview 0.50** (0.24) 0.94*** (0.30)” |  |

*Why e_t4_t3_o_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t4_t4_v — In Draft NDA, Vincent AI vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t4_v_1 | main | Table 4, col With participant FEs Effect, row Draft NDA | With participant fixed effects |  | 5.28 | 0.88 |  |  |  | 635 | /C0 0.43 | -0.43 | mean_difference | score | 0.3 |  |  |  |  | participant level | p. 11 ✓ “Draft NDA 5.28 635 Vincent AI 0.01 (0.16) /C0 0.43 (0.30)” |  |

*Why e_t4_t4_v_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t4_t4_o — In Draft NDA, o1-preview vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t4_o_1 | main | Table 4, col With participant FEs Effect, row Draft NDA | With participant fixed effects |  | 5.28 | 0.88 |  |  |  | 635 | /C0 0.08 | -0.08 | mean_difference | score | 0.29 |  |  |  |  | participant level | p. 11 ✓ “0.88) o1-preview /C0 0.22 (0.17) /C0 0.08 (0.29” |  |

*Why e_t4_t4_o_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t4_t5_v — In Draft motion to consolidate, Vincent AI vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t5_v_1 | main | Table 4, col With participant FEs Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.5 | 1.3 |  |  |  | 634 | 0.28* | 0.28 | mean_difference | score | 0.16 |  |  | * |  | participant level | p. 11 ✓ “Draft motion to consolidate 3.50 634 Vincent AI 0.42* (0.25) 0.28* (0.16)” |  |

*Why e_t4_t5_v_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t4_t5_o — In Draft motion to consolidate, o1-preview vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t5_o_1 | main | Table 4, col With participant FEs Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.5 | 1.3 |  |  |  | 634 | 0.41 | 0.41 | mean_difference | score | 0.27 |  |  |  |  | participant level | p. 11 ✓ “Draft motion to consolidate (SE) (1.30) o1-preview 1.01*** (0.22) 0.41 (0.27)” |  |

*Why e_t4_t5_o_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t4_t6_v — In Draft persuasive letter, Vincent AI vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t6_v_1 | main | Table 4, col With participant FEs Effect, row Draft persuasive letter | With participant fixed effects |  | 3.91 | 1.86 |  |  |  | 630 | 0.28* | 0.28 | mean_difference | score | 0.16 |  |  | * |  | participant level | p. 11 ✓ “Draft persuasive letter 3.91 630 Vincent AI 0.35 (0.34) 0.28* (0.16)” |  |

*Why e_t4_t6_v_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t4_t6_o — In Draft persuasive letter, o1-preview vs No AI on Total Score for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_t6_o_1 | main | Table 4, col With participant FEs Effect, row Draft persuasive letter | With participant fixed effects |  | 3.91 | 1.86 |  |  |  | 630 | 1.28*** | 1.28 | mean_difference | score | 0.3 |  |  | *** |  | participant level | p. 11 ✓ “Draft persuasive letter (SE) (1.86) o1-preview 0.82*** (0.31) 1.28*** (0.30)” |  |

*Why e_t4_t6_o_1 is the main estimate:* The fixed-effects model is preferred to account for baseline skill differences.

### e_t5_t1_v — In Draft client email, Vincent AI vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t1_v_1 | main | Table 5, col Effect, row Draft client email | With participant fixed effects |  | 3.25 | 1.71 |  |  |  | 135 | /C0 0.05 | -0.05 | mean_difference | score | 0.15 |  |  |  |  | participant level | p. 14 ✓ “Draft client email 3.25 135 Vincent AI /C0 0.05 (0.15) /C0 1.6%” |  |
| e_t5_t1_v_2 | supporting | Table 5, col % change, row Draft client email | With participant fixed effects |  | 3.25 | 1.71 |  |  |  | 135 | /C0 1.6% | -1.6 | percent_change | percent |  |  |  |  |  | participant level | p. 14 ✓ “Draft client email 3.25 135 Vincent AI /C0 0.05 (0.15) /C0 1.6%” |  |

*Why e_t5_t1_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t5_t1_o — In Draft client email, o1-preview vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t1_o_1 | main | Table 5, col Effect, row Draft client email | With participant fixed effects |  | 3.25 | 1.71 |  |  |  | 135 | /C0 0.21 | -0.21 | mean_difference | score | 0.29 |  |  |  |  | participant level | p. 14 ✓ “Draft client email (SE) (1.71) o1-preview /C0 0.21 (0.29) /C0 6.3%” |  |

*Why e_t5_t1_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t5_t2_v — In Draft legal memo, Vincent AI vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t2_v_1 | main | Table 5, col Effect, row Draft legal memo | With participant fixed effects |  | 3.02 | 1.2 |  |  |  | 125 | 0.09 | 0.09 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 14 ✓ “Draft legal memo 3.02 125 Vincent AI 0.09 (0.32) +3.0%” |  |

*Why e_t5_t2_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t5_t2_o — In Draft legal memo, o1-preview vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t2_o_1 | main | Table 5, col Effect, row Draft legal memo | With participant fixed effects |  | 3.02 | 1.2 |  |  |  | 125 | /C0 0.67** | -0.67 | mean_difference | score | 0.33 |  |  | ** |  | participant level | p. 14 ✓ “Draft legal memo (SE) (1.20) o1-preview /C0 0.67** (0.33) /C0 22.1%” |  |

*Why e_t5_t2_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t5_t3_v — In Analysis of complaint, Vincent AI vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t3_v_1 | main | Table 5, col Effect, row Analysis of complaint | With participant fixed effects |  | 5.1 | 1.26 |  |  |  | 127 | 0.95*** | 0.95 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 14 ✓ “Analysis of complaint 5.10 127 Vincent AI 0.95*** (0.33) +18.6%” |  |

*Why e_t5_t3_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t5_t3_o — In Analysis of complaint, o1-preview vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t3_o_1 | main | Table 5, col Effect, row Analysis of complaint | With participant fixed effects |  | 5.1 | 1.26 |  |  |  | 127 | 0.98*** | 0.98 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 14 ✓ “Analysis of complaint (SE) (1.26) o1-preview 0.98*** (0.33) +19.2%” |  |

*Why e_t5_t3_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t5_t4_v — In Draft NDA, Vincent AI vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t4_v_1 | main | Table 5, col Effect, row Draft NDA | With participant fixed effects |  | 5.7 | 0.8 |  |  |  | 127 | /C0 0.60* | -0.6 | mean_difference | score | 0.33 |  |  | * |  | participant level | p. 14 ✓ “Draft NDA 5.70 127 Vincent AI /C0 0.60* (0.33) /C0 10.6%” |  |

*Why e_t5_t4_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t5_t4_o — In Draft NDA, o1-preview vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t4_o_1 | main | Table 5, col Effect, row Draft NDA | With participant fixed effects |  | 5.7 | 0.8 |  |  |  | 127 | /C0 0.05 | -0.05 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 14 ✓ “Draft NDA (SE) (0.80) o1-preview /C0 0.05 (0.32) /C0 0.9%” |  |

*Why e_t5_t4_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t5_t5_v — In Draft motion to consolidate, Vincent AI vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t5_v_1 | main | Table 5, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.78 | 1.33 |  |  |  | 127 | /C0 0.05 | -0.05 | mean_difference | score | 0.15 |  |  |  |  | participant level | p. 14 ✓ “Draft motion to consolidate 3.78 127 Vincent AI /C0 0.05 (0.15) /C0 1.4%” |  |

*Why e_t5_t5_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t5_t5_o — In Draft motion to consolidate, o1-preview vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t5_o_1 | main | Table 5, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.78 | 1.33 |  |  |  | 127 | /C0 0.27 | -0.27 | mean_difference | score | 0.3 |  |  |  |  | participant level | p. 14 ✓ “Draft motion to consolidate (SE) (1.33) o1-preview /C0 0.27 (0.30) /C0 7.2%” |  |

*Why e_t5_t5_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t5_t6_v — In Draft persuasive letter, Vincent AI vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t6_v_1 | main | Table 5, col Effect, row Draft persuasive letter | With participant fixed effects |  | 3.44 | 1.89 |  |  |  | 126 | /C0 0.05 | -0.05 | mean_difference | score | 0.15 |  |  |  |  | participant level | p. 14 ✓ “Draft persuasive letter 3.44 126 Vincent AI /C0 0.05 (0.15) /C0 1.5%” |  |

*Why e_t5_t6_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t5_t6_o — In Draft persuasive letter, o1-preview vs No AI on Accuracy for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_t6_o_1 | main | Table 5, col Effect, row Draft persuasive letter | With participant fixed effects |  | 3.44 | 1.89 |  |  |  | 126 | 0.85*** | 0.85 | mean_difference | score | 0.29 |  |  | *** |  | participant level | p. 14 ✓ “Draft persuasive letter (SE) (1.89) o1-preview 0.85*** (0.29) +24.6%” |  |

*Why e_t5_t6_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t1_v — In Draft client email, Vincent AI vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t1_v_1 | main | Table 6, col Effect, row Draft client email | With participant fixed effects |  | 3.64 | 1.62 |  |  |  | 135 | 0.04 | 0.04 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft client email 3.64 135 Vincent AI 0.04 (0.32) +1.1%” |  |

*Why e_t6_t1_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t1_o — In Draft client email, o1-preview vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t1_o_1 | main | Table 6, col Effect, row Draft client email | With participant fixed effects |  | 3.64 | 1.62 |  |  |  | 135 | /C0 0.02 | -0.02 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft client email (SE) (1.62) o1-preview /C0 0.02 (0.32) /C0 0.5%” |  |

*Why e_t6_t1_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t2_v — In Draft legal memo, Vincent AI vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t2_v_1 | main | Table 6, col Effect, row Draft legal memo | With participant fixed effects |  | 3.16 | 1.13 |  |  |  | 125 | 0.16 | 0.16 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft legal memo 3.16 125 Vincent AI 0.16 (0.32) +5.0%” |  |

*Why e_t6_t2_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t2_o — In Draft legal memo, o1-preview vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t2_o_1 | main | Table 6, col Effect, row Draft legal memo | With participant fixed effects |  | 3.16 | 1.13 |  |  |  | 125 | /C0 0.24 | -0.24 | mean_difference | score | 0.33 |  |  |  |  | participant level | p. 15 ✓ “Draft legal memo (SE) (1.13) o1-preview /C0 0.24 (0.33) /C0 7.7%” |  |

*Why e_t6_t2_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t3_v — In Analysis of complaint, Vincent AI vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t3_v_1 | main | Table 6, col Effect, row Analysis of complaint | With participant fixed effects |  | 4.62 | 1.39 |  |  |  | 127 | 1.02*** | 1.02 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 15 ✓ “Analysis of complaint 4.62 127 Vincent AI 1.02*** (0.33) +22.0%” |  |

*Why e_t6_t3_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t3_o — In Analysis of complaint, o1-preview vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t3_o_1 | main | Table 6, col Effect, row Analysis of complaint | With participant fixed effects |  | 4.62 | 1.39 |  |  |  | 127 | 0.97*** | 0.97 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 15 ✓ “Analysis of complaint (SE) (1.39) o1-preview 0.97*** (0.33) +20.9%” |  |

*Why e_t6_t3_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t4_v — In Draft NDA, Vincent AI vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t4_v_1 | main | Table 6, col Effect, row Draft NDA | With participant fixed effects |  | 4.93 | 0.91 |  |  |  | 127 | /C0 0.66** | -0.66 | mean_difference | score | 0.33 |  |  | ** |  | participant level | p. 15 ✓ “Draft NDA 4.93 127 Vincent AI /C0 0.66** (0.33) /C0 13.3%” |  |

*Why e_t6_t4_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t4_o — In Draft NDA, o1-preview vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t4_o_1 | main | Table 6, col Effect, row Draft NDA | With participant fixed effects |  | 4.93 | 0.91 |  |  |  | 127 | /C0 0.02 | -0.02 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft NDA (SE) (0.91) o1-preview /C0 0.02 (0.32) /C0 0.3%” |  |

*Why e_t6_t4_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t5_v — In Draft motion to consolidate, Vincent AI vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t5_v_1 | main | Table 6, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.42 | 1.29 |  |  |  | 127 | 0.16 | 0.16 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft motion to consolidate 3.42 127 Vincent AI 0.16 (0.32) +4.8%” |  |

*Why e_t6_t5_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t5_o — In Draft motion to consolidate, o1-preview vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t5_o_1 | main | Table 6, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.42 | 1.29 |  |  |  | 127 | 0.16 | 0.16 | mean_difference | score | 0.33 |  |  |  |  | participant level | p. 15 ✓ “Draft motion to consolidate (SE) (1.29) o1-preview 0.16 (0.33) +4.7%” |  |

*Why e_t6_t5_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t6_v — In Draft persuasive letter, Vincent AI vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t6_v_1 | main | Table 6, col Effect, row Draft persuasive letter | With participant fixed effects |  | 3.46 | 1.85 |  |  |  | 126 | 0.35 | 0.35 | mean_difference | score | 0.33 |  |  |  |  | participant level | p. 15 ✓ “Draft persuasive letter 3.46 126 Vincent AI 0.35 (0.33) +10.2%” |  |

*Why e_t6_t6_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t6_t6_o — In Draft persuasive letter, o1-preview vs No AI on Analysis for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t6_t6_o_1 | main | Table 6, col Effect, row Draft persuasive letter | With participant fixed effects |  | 3.46 | 1.85 |  |  |  | 126 | 1.38*** | 1.38 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 15 ✓ “Draft persuasive letter (SE) (1.85) o1-preview 1.38*** (0.33) +39.8%” |  |

*Why e_t6_t6_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t1_v — In Draft client email, Vincent AI vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t1_v_1 | main | Table 7, col Effect, row Draft client email | With participant fixed effects |  | 4.05 | 1.6 |  |  |  | 135 | 0.08 | 0.08 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft client email 4.05 135 Vincent AI 0.08 (0.32) +2.1%” |  |

*Why e_t7_t1_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t1_o — In Draft client email, o1-preview vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t1_o_1 | main | Table 7, col Effect, row Draft client email | With participant fixed effects |  | 4.05 | 1.6 |  |  |  | 135 | 0.49 | 0.49 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft client email (SE) (1.60) o1-preview 0.49 (0.32) +12.1%” |  |

*Why e_t7_t1_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t2_v — In Draft legal memo, Vincent AI vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t2_v_1 | main | Table 7, col Effect, row Draft legal memo | With participant fixed effects |  | 4.14 | 1.57 |  |  |  | 125 | /C0 0.07 | -0.07 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft legal memo 4.14 125 Vincent AI /C0 0.07 (0.32) /C0 1.8%” |  |

*Why e_t7_t2_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t2_o — In Draft legal memo, o1-preview vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t2_o_1 | main | Table 7, col Effect, row Draft legal memo | With participant fixed effects |  | 4.14 | 1.57 |  |  |  | 125 | 0.19 | 0.19 | mean_difference | score | 0.33 |  |  |  |  | participant level | p. 15 ✓ “Draft legal memo (SE) (1.57) o1-preview 0.19 (0.33) +4.6%” |  |

*Why e_t7_t2_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t3_v — In Analysis of complaint, Vincent AI vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t3_v_1 | main | Table 7, col Effect, row Analysis of complaint | With participant fixed effects |  | 4.8 | 1.26 |  |  |  | 127 | 1.16*** | 1.16 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 15 ✓ “Analysis of complaint 4.80 127 Vincent AI 1.16*** (0.33) +24.2%” |  |

*Why e_t7_t3_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t3_o — In Analysis of complaint, o1-preview vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t3_o_1 | main | Table 7, col Effect, row Analysis of complaint | With participant fixed effects |  | 4.8 | 1.26 |  |  |  | 127 | 1.05*** | 1.05 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 15 ✓ “Analysis of complaint (SE) (1.26) o1-preview 1.05*** (0.33) +21.8%” |  |

*Why e_t7_t3_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t4_v — In Draft NDA, Vincent AI vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t4_v_1 | main | Table 7, col Effect, row Draft NDA | With participant fixed effects |  | 5.05 | 0.79 |  |  |  | 127 | /C0 0.49 | -0.49 | mean_difference | score | 0.33 |  |  |  |  | participant level | p. 15 ✓ “Draft NDA 5.05 127 Vincent AI /C0 0.49 (0.33) /C0 9.7%” |  |

*Why e_t7_t4_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t4_o — In Draft NDA, o1-preview vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t4_o_1 | main | Table 7, col Effect, row Draft NDA | With participant fixed effects |  | 5.05 | 0.79 |  |  |  | 127 | /C0 0.11 | -0.11 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft NDA (SE) (0.79) o1-preview /C0 0.11 (0.32) /C0 2.2%” |  |

*Why e_t7_t4_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t5_v — In Draft motion to consolidate, Vincent AI vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t5_v_1 | main | Table 7, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.47 | 1.39 |  |  |  | 127 | 0.63* | 0.63 | mean_difference | score | 0.32 |  |  | * |  | participant level | p. 15 ✓ “Draft motion to consolidate 3.47 127 Vincent AI 0.63* (0.32) +18.2%” |  |

*Why e_t7_t5_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t5_o — In Draft motion to consolidate, o1-preview vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t5_o_1 | main | Table 7, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.47 | 1.39 |  |  |  | 127 | 0.81** | 0.81 | mean_difference | score | 0.33 |  |  | ** |  | participant level | p. 15 ✓ “Draft motion to consolidate (SE) (1.39) o1-preview 0.81** (0.33) +23.3%” |  |

*Why e_t7_t5_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t6_v — In Draft persuasive letter, Vincent AI vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t6_v_1 | main | Table 7, col Effect, row Draft persuasive letter | With participant fixed effects |  | 4.0 | 1.99 |  |  |  | 126 | 0.18 | 0.18 | mean_difference | score | 0.33 |  |  |  |  | participant level | p. 15 ✓ “Draft persuasive letter 4.00 126 Vincent AI 0.18 (0.33) +4.5%” |  |

*Why e_t7_t6_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t7_t6_o — In Draft persuasive letter, o1-preview vs No AI on Organization for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t7_t6_o_1 | main | Table 7, col Effect, row Draft persuasive letter | With participant fixed effects |  | 4.0 | 1.99 |  |  |  | 126 | 1.51*** | 1.51 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 15 ✓ “Draft persuasive letter (SE) (1.99) o1-preview 1.51*** (0.33) +37.9%” |  |

*Why e_t7_t6_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t1_v — In Draft client email, Vincent AI vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t1_v_1 | main | Table 8, col Effect, row Draft client email | With participant fixed effects |  | 4.11 | 1.47 |  |  |  | 135 | 0.58* | 0.58 | mean_difference | score | 0.32 |  |  | * |  | participant level | p. 16 ✓ “Draft client email 4.11 135 Vincent AI 0.58* (0.32) +14.2%” |  |

*Why e_t8_t1_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t1_o — In Draft client email, o1-preview vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t1_o_1 | main | Table 8, col Effect, row Draft client email | With participant fixed effects |  | 4.11 | 1.47 |  |  |  | 135 | 1.27*** | 1.27 | mean_difference | score | 0.32 |  |  | *** |  | participant level | p. 16 ✓ “Draft client email (SE) (1.47) o1-preview 1.27*** (0.32) +30.9%” |  |

*Why e_t8_t1_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t2_v — In Draft legal memo, Vincent AI vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t2_v_1 | main | Table 8, col Effect, row Draft legal memo | With participant fixed effects |  | 3.35 | 1.33 |  |  |  | 125 | 0.55* | 0.55 | mean_difference | score | 0.32 |  |  | * |  | participant level | p. 16 ✓ “Draft legal memo 3.35 125 Vincent AI 0.55* (0.32) +16.6%” |  |

*Why e_t8_t2_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t2_o — In Draft legal memo, o1-preview vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t2_o_1 | main | Table 8, col Effect, row Draft legal memo | With participant fixed effects |  | 3.35 | 1.33 |  |  |  | 125 | 0.16 | 0.16 | mean_difference | score | 0.33 |  |  |  |  | participant level | p. 16 ✓ “Draft legal memo (SE) (1.33) o1-preview 0.16 (0.33) +4.8%” |  |

*Why e_t8_t2_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t3_v — In Analysis of complaint, Vincent AI vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t3_v_1 | main | Table 8, col Effect, row Analysis of complaint | With participant fixed effects |  | 5.05 | 1.15 |  |  |  | 127 | 0.84** | 0.84 | mean_difference | score | 0.33 |  |  | ** |  | participant level | p. 16 ✓ “Analysis of complaint 5.05 127 Vincent AI 0.84** (0.33) +16.7%” |  |

*Why e_t8_t3_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t3_o — In Analysis of complaint, o1-preview vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t3_o_1 | main | Table 8, col Effect, row Analysis of complaint | With participant fixed effects |  | 5.05 | 1.15 |  |  |  | 127 | 0.71** | 0.71 | mean_difference | score | 0.33 |  |  | ** |  | participant level | p. 16 ✓ “Analysis of complaint (SE) (1.15) o1-preview 0.71** (0.33) +14.0%” |  |

*Why e_t8_t3_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t4_v — In Draft NDA, Vincent AI vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t4_v_1 | main | Table 8, col Effect, row Draft NDA | With participant fixed effects |  | 5.14 | 0.77 |  |  |  | 127 | /C0 0.46 | -0.46 | mean_difference | score | 0.33 |  |  |  |  | participant level | p. 16 ✓ “Draft NDA 5.14 127 Vincent AI /C0 0.46 (0.33) /C0 8.9%” |  |

*Why e_t8_t4_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t4_o — In Draft NDA, o1-preview vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t4_o_1 | main | Table 8, col Effect, row Draft NDA | With participant fixed effects |  | 5.14 | 0.77 |  |  |  | 127 | /C0 0.07 | -0.07 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 16 ✓ “Draft NDA (SE) (0.77) o1-preview /C0 0.07 (0.32) /C0 1.4%” |  |

*Why e_t8_t4_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t5_v — In Draft motion to consolidate, Vincent AI vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t5_v_1 | main | Table 8, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.42 | 0.84 |  |  |  | 126 | 0.33 | 0.33 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 16 ✓ “Draft motion to consolidate 3.42 126 Vincent AI 0.33 (0.32) +9.5%” |  |

*Why e_t8_t5_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t5_o — In Draft motion to consolidate, o1-preview vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t5_o_1 | main | Table 8, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.42 | 0.84 |  |  |  | 126 | 0.16 | 0.16 | mean_difference | score | 0.33 |  |  |  |  | participant level | p. 16 ✓ “Draft motion to consolidate (SE) (0.84) o1-preview 0.16 (0.33) +4.5%” |  |

*Why e_t8_t5_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t6_v — In Draft persuasive letter, Vincent AI vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t6_v_1 | main | Table 8, col Effect, row Draft persuasive letter | With participant fixed effects |  | 4.44 | 1.41 |  |  |  | 126 | 0.88*** | 0.88 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 16 ✓ “Draft persuasive letter 4.44 126 Vincent AI 0.88*** (0.33) +19.8%” |  |

*Why e_t8_t6_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t8_t6_o — In Draft persuasive letter, o1-preview vs No AI on Clarity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t8_t6_o_1 | main | Table 8, col Effect, row Draft persuasive letter | With participant fixed effects |  | 4.44 | 1.41 |  |  |  | 126 | 1.29*** | 1.29 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 16 ✓ “Draft persuasive letter (SE) (1.41) o1-preview 1.29*** (0.33) +29.0%” |  |

*Why e_t8_t6_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t9_t1_v — In Draft client email, Vincent AI vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t1_v_1 | main | Table 9, col Effect, row Draft client email | With participant fixed effects |  | 4.3 | 1.95 |  |  |  | 135 | 0.36 | 0.36 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 16 ✓ “Draft client email 4.30 135 Vincent AI 0.36 (0.32) +8.3%” |  |

*Why e_t9_t1_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t9_t1_o — In Draft client email, o1-preview vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t1_o_1 | main | Table 9, col Effect, row Draft client email | With participant fixed effects |  | 4.3 | 1.95 |  |  |  | 135 | 1.26*** | 1.26 | mean_difference | score | 0.32 |  |  | *** |  | participant level | p. 16 ✓ “Draft client email (SE) (1.95) o1-preview 1.26*** (0.32) +29.3%” |  |

*Why e_t9_t1_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t9_t2_v — In Draft legal memo, Vincent AI vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t2_v_1 | main | Table 9, col Effect, row Draft legal memo | With participant fixed effects |  | 3.63 | 1.56 |  |  |  | 125 | 0.44 | 0.44 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 16 ✓ “Draft legal memo 3.63 125 Vincent AI 0.44 (0.32) +12.1%” |  |

*Why e_t9_t2_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t9_t2_o — In Draft legal memo, o1-preview vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t2_o_1 | main | Table 9, col Effect, row Draft legal memo | With participant fixed effects |  | 3.63 | 1.56 |  |  |  | 125 | 0.68** | 0.68 | mean_difference | score | 0.33 |  |  | ** |  | participant level | p. 16 ✓ “Draft legal memo (SE) (1.56) o1-preview 0.68** (0.33) +18.6%” |  |

*Why e_t9_t2_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t9_t3_v — In Analysis of complaint, Vincent AI vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t3_v_1 | main | Table 9, col Effect, row Analysis of complaint | With participant fixed effects |  | 4.83 | 1.52 |  |  |  | 127 | 1.41*** | 1.41 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 16 ✓ “Analysis of complaint 4.83 127 Vincent AI 1.41*** (0.33) +29.2%” |  |

*Why e_t9_t3_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t9_t3_o — In Analysis of complaint, o1-preview vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t3_o_1 | main | Table 9, col Effect, row Analysis of complaint | With participant fixed effects |  | 4.83 | 1.52 |  |  |  | 127 | 1.40*** | 1.4 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 16 ✓ “Analysis of complaint (SE) (1.52) o1-preview 1.40*** (0.33) +28.9%” | p. 9 ✓ “For example, in Table 9 ,w e find evidence that o1-preview improves Professionalism on the analyzing a complaint task by nearly a full standard deviation (0.92 SD improvement)” |

*Why e_t9_t3_o_1 is the main estimate:* The authors highlight this specific finding in the text to interpret effect magnitude.

### e_t9_t4_v — In Draft NDA, Vincent AI vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t4_v_1 | main | Table 9, col Effect, row Draft NDA | With participant fixed effects |  | 5.58 | 0.91 |  |  |  | 127 | /C0 0.33 | -0.33 | mean_difference | score | 0.33 |  |  |  |  | participant level | p. 16 ✓ “Draft NDA 5.58 127 Vincent AI /C0 0.33 (0.33) /C0 6.0%” |  |

*Why e_t9_t4_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t9_t4_o — In Draft NDA, o1-preview vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t4_o_1 | main | Table 9, col Effect, row Draft NDA | With participant fixed effects |  | 5.58 | 0.91 |  |  |  | 127 | /C0 0.18 | -0.18 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 16 ✓ “Draft NDA (SE) (0.91) o1-preview /C0 0.18 (0.32) /C0 3.2%” |  |

*Why e_t9_t4_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t9_t5_v — In Draft motion to consolidate, Vincent AI vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t5_v_1 | main | Table 9, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.4 | 1.57 |  |  |  | 127 | 0.35 | 0.35 | mean_difference | score | 0.32 |  |  |  |  | participant level | p. 16 ✓ “Draft motion to consolidate 3.40 127 Vincent AI 0.35 (0.32) +10.2%” |  |

*Why e_t9_t5_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t9_t5_o — In Draft motion to consolidate, o1-preview vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t5_o_1 | main | Table 9, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 3.4 | 1.57 |  |  |  | 127 | 0.82** | 0.82 | mean_difference | score | 0.33 |  |  | ** |  | participant level | p. 16 ✓ “Draft motion to consolidate (SE) (1.57) o1-preview 0.82** (0.33) +24.2%” |  |

*Why e_t9_t5_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t9_t6_v — In Draft persuasive letter, Vincent AI vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t6_v_1 | main | Table 9, col Effect, row Draft persuasive letter | With participant fixed effects |  | 4.23 | 1.97 |  |  |  | 126 | 0.40 | 0.4 | mean_difference | score | 0.33 |  |  |  |  | participant level | p. 16 ✓ “Draft persuasive letter 4.23 126 Vincent AI 0.40 (0.33) +9.5%” |  |

*Why e_t9_t6_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t9_t6_o — In Draft persuasive letter, o1-preview vs No AI on Professionalism for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t9_t6_o_1 | main | Table 9, col Effect, row Draft persuasive letter | With participant fixed effects |  | 4.23 | 1.97 |  |  |  | 126 | 1.75*** | 1.75 | mean_difference | score | 0.33 |  |  | *** |  | participant level | p. 16 ✓ “Draft persuasive letter (SE) (1.97) o1-preview 1.75*** (0.33) +41.3%” |  |

*Why e_t9_t6_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t1_v — In Draft client email, Vincent AI vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t1_v_1 | main | Table 10, col Effect, row Draft client email | With participant fixed effects |  | 0.84 | 0.16 |  |  |  | 134 | /C0 0.17*** | -0.17 | mean_difference | share | 0.03 |  |  | *** |  | participant level | p. 18 ✓ “Draft client email 0.84 134 Vincent AI /C0 0.17*** (0.03) /C0 20.2%” | p. 17 ✓ “Under the participant fixed-effects specification, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on five of the six tasks we evaluate...” |

*Why e_t10_t1_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t1_o — In Draft client email, o1-preview vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t1_o_1 | main | Table 10, col Effect, row Draft client email | With participant fixed effects |  | 0.84 | 0.16 |  |  |  | 134 | /C0 0.05 | -0.05 | mean_difference | share | 0.06 |  |  |  |  | participant level | p. 18 ✓ “Draft client email (SE) (0.16) o1-preview /C0 0.05 (0.06) /C0 6.4%” | p. 17 ✓ “Under the participant fixed-effects specification, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on five of the six tasks we evaluate...” |

*Why e_t10_t1_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t2_v — In Draft legal memo, Vincent AI vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t2_v_1 | main | Table 10, col Effect, row Draft legal memo | With participant fixed effects |  | 0.76 | 0.19 |  |  |  | 124 | /C0 0.18*** | -0.18 | mean_difference | share | 0.05 |  |  | *** |  | participant level | p. 18 ✓ “Draft legal memo 0.76 124 Vincent AI /C0 0.18*** (0.05) /C0 23.5%” | p. 17 ✓ “Under the participant fixed-effects specification, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on five of the six tasks we evaluate...” |

*Why e_t10_t2_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t2_o — In Draft legal memo, o1-preview vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t2_o_1 | main | Table 10, col Effect, row Draft legal memo | With participant fixed effects |  | 0.76 | 0.19 |  |  |  | 124 | /C0 0.20*** | -0.2 | mean_difference | share | 0.06 |  |  | *** |  | participant level | p. 18 ✓ “Draft legal memo (SE) (0.19) o1-preview /C0 0.20*** (0.06) /C0 25.7%” | p. 17 ✓ “Under the participant fixed-effects specification, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on five of the six tasks we evaluate...” |

*Why e_t10_t2_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t3_v — In Analysis of complaint, Vincent AI vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t3_v_1 | main | Table 10, col Effect, row Analysis of complaint | With participant fixed effects |  | 0.89 | 0.14 |  |  |  | 126 | /C0 0.25*** | -0.25 | mean_difference | share | 0.05 |  |  | *** |  | participant level | p. 18 ✓ “Analysis of complaint 0.89 126 Vincent AI /C0 0.25*** (0.05) /C0 27.6%” | p. 17 ✓ “Under the participant fixed-effects specification, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on five of the six tasks we evaluate...” |

*Why e_t10_t3_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t3_o — In Analysis of complaint, o1-preview vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t3_o_1 | main | Table 10, col Effect, row Analysis of complaint | With participant fixed effects |  | 0.89 | 0.14 |  |  |  | 126 | /C0 0.22*** | -0.22 | mean_difference | share | 0.05 |  |  | *** |  | participant level | p. 18 ✓ “Analysis of complaint (SE) (0.14) o1-preview /C0 0.22*** (0.05) /C0 25.1%” | p. 17 ✓ “Under the participant fixed-effects specification, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on five of the six tasks we evaluate...” |

*Why e_t10_t3_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t4_v — In Draft NDA, Vincent AI vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t4_v_1 | main | Table 10, col Effect, row Draft NDA | With participant fixed effects |  | 0.54 | 0.25 |  |  |  | 127 | /C0 0.06 | -0.06 | mean_difference | share | 0.06 |  |  |  |  | participant level | p. 18 ✓ “Draft NDA 0.54 127 Vincent AI /C0 0.06 (0.06) /C0 11.9%” | p. 17 ✓ “with the lone exception of Draft NDA, where neither tool appears to meaningfully affect time spent.” |

*Why e_t10_t4_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t4_o — In Draft NDA, o1-preview vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t4_o_1 | main | Table 10, col Effect, row Draft NDA | With participant fixed effects |  | 0.54 | 0.25 |  |  |  | 127 | /C0 0.02 | -0.02 | mean_difference | share | 0.05 |  |  |  |  | participant level | p. 18 ✓ “Draft NDA (SE) (0.25) o1-preview /C0 0.02 (0.05) /C0 3.9%” | p. 17 ✓ “with the lone exception of Draft NDA, where neither tool appears to meaningfully affect time spent.” |

*Why e_t10_t4_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t5_v — In Draft motion to consolidate, Vincent AI vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t5_v_1 | main | Table 10, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 0.64 | 0.27 |  |  |  | 127 | /C0 0.17*** | -0.17 | mean_difference | share | 0.03 |  |  | *** |  | participant level | p. 18 ✓ “Draft motion to consolidate 0.64 127 Vincent AI /C0 0.17*** (0.03) /C0 26.5%” | p. 17 ✓ “Under the participant fixed-effects specification, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on five of the six tasks we evaluate...” |

*Why e_t10_t5_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t5_o — In Draft motion to consolidate, o1-preview vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t5_o_1 | main | Table 10, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 0.64 | 0.27 |  |  |  | 127 | /C0 0.21*** | -0.21 | mean_difference | share | 0.05 |  |  | *** |  | participant level | p. 18 ✓ “Draft motion to consolidate (SE) (0.27) o1-preview /C0 0.21*** (0.05) /C0 33.0%” | p. 17 ✓ “Under the participant fixed-effects specification, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on five of the six tasks we evaluate...” |

*Why e_t10_t5_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t6_v — In Draft persuasive letter, Vincent AI vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t6_v_1 | main | Table 10, col Effect, row Draft persuasive letter | With participant fixed effects |  | 0.74 | 0.24 |  |  |  | 126 | /C0 0.17*** | -0.17 | mean_difference | share | 0.03 |  |  | *** |  | participant level | p. 18 ✓ “Draft persuasive letter 0.74 126 Vincent AI /C0 0.17*** (0.03) /C0 22.9%” | p. 17 ✓ “Under the participant fixed-effects specification, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on five of the six tasks we evaluate...” |

*Why e_t10_t6_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t10_t6_o — In Draft persuasive letter, o1-preview vs No AI on Time spent for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t10_t6_o_1 | main | Table 10, col Effect, row Draft persuasive letter | With participant fixed effects |  | 0.74 | 0.24 |  |  |  | 126 | /C0 0.16*** | -0.16 | mean_difference | share | 0.05 |  |  | *** |  | participant level | p. 18 ✓ “Draft persuasive letter (SE) (0.24) o1-preview /C0 0.16*** (0.05) /C0 22.1%” | p. 17 ✓ “Under the participant fixed-effects specification, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on five of the six tasks we evaluate...” |

*Why e_t10_t6_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t1_v — In Draft client email, Vincent AI vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t1_v_1 | main | Table 12, col Effect, row Draft client email | With participant fixed effects |  | 23.57 | 10.7 |  |  |  | 134 | 17.16*** | 17.16 | mean_difference | score per time | 3.21 |  |  | *** |  | participant level | p. 22 ✓ “Draft client email 23.57 134 Vincent AI 17.16*** (3.21) +72.8%” | p. 18 ✓ “Access to Vincent AI generates substantial improvements on five of the six tasks, ranging from roughly +50% to +110%.” |

*Why e_t12_t1_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t1_o — In Draft client email, o1-preview vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t1_o_1 | main | Table 12, col Effect, row Draft client email | With participant fixed effects |  | 23.57 | 10.7 |  |  |  | 134 | 4.97 | 4.97 | mean_difference | score per time | 6.5 |  |  |  |  | participant level | p. 22 ✓ “Draft client email (SE) (10.70) o1-preview 4.97 (6.50) +21.1%” | p. 18 ✓ “Access to o1-preview produces comparably large and, on several tasks, even larger gains, improving productivity on four tasks with increases of about +75% to +130%.” |

*Why e_t12_t1_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t2_v — In Draft legal memo, Vincent AI vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t2_v_1 | main | Table 12, col Effect, row Draft legal memo | With participant fixed effects |  | 24.08 | 10.02 |  |  |  | 124 | 19.27*** | 19.27 | mean_difference | score per time | 6.0 |  |  | *** |  | participant level | p. 22 ✓ “Draft legal memo 24.08 124 Vincent AI 19.27*** (6.00) +80.0%” | p. 18 ✓ “Access to Vincent AI generates substantial improvements on five of the six tasks, ranging from roughly +50% to +110%.” |

*Why e_t12_t2_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t2_o — In Draft legal memo, o1-preview vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t2_o_1 | main | Table 12, col Effect, row Draft legal memo | With participant fixed effects |  | 24.08 | 10.02 |  |  |  | 124 | 25.86*** | 25.86 | mean_difference | score per time | 7.23 |  |  | *** |  | participant level | p. 22 ✓ “Draft legal memo (SE) (10.02) o1-preview 25.86*** (7.23) +107.4%” | p. 18 ✓ “Access to o1-preview produces comparably large and, on several tasks, even larger gains, improving productivity on four tasks with increases of about +75% to +130%.” |

*Why e_t12_t2_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t3_v — In Analysis of complaint, Vincent AI vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t3_v_1 | main | Table 12, col Effect, row Analysis of complaint | With participant fixed effects |  | 28.55 | 9.63 |  |  |  | 126 | 26.08*** | 26.08 | mean_difference | score per time | 8.8 |  |  | *** |  | participant level | p. 22 ✓ “Analysis of complaint 28.55 126 Vincent AI 26.08*** (8.80) +91.4%” | p. 18 ✓ “Access to Vincent AI generates substantial improvements on five of the six tasks, ranging from roughly +50% to +110%.” |

*Why e_t12_t3_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t3_o — In Analysis of complaint, o1-preview vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t3_o_1 | main | Table 12, col Effect, row Analysis of complaint | With participant fixed effects |  | 28.55 | 9.63 |  |  |  | 126 | 22.07*** | 22.07 | mean_difference | score per time | 6.35 |  |  | *** |  | participant level | p. 22 ✓ “Analysis of complaint (SE) (9.63) o1-preview 22.07*** (6.35) +77.3%” | p. 18 ✓ “Access to o1-preview produces comparably large and, on several tasks, even larger gains, improving productivity on four tasks with increases of about +75% to +130%.” |

*Why e_t12_t3_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t4_v — In Draft NDA, Vincent AI vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t4_v_1 | main | Table 12, col Effect, row Draft NDA | With participant fixed effects |  | 67.12 | 50.93 |  |  |  | 127 | 15.72 | 15.72 | mean_difference | score per time | 13.45 |  |  |  |  | participant level | p. 22 ✓ “Draft NDA 67.12 127 Vincent AI 15.72 (13.45) +23.4%” |  |

*Why e_t12_t4_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t4_o — In Draft NDA, o1-preview vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t4_o_1 | main | Table 12, col Effect, row Draft NDA | With participant fixed effects |  | 67.12 | 50.93 |  |  |  | 127 | 3.24 | 3.24 | mean_difference | score per time | 10.53 |  |  |  |  | participant level | p. 22 ✓ “Draft NDA (SE) (50.93) o1-preview 3.24 (10.53) +4.8%” |  |

*Why e_t12_t4_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t5_v — In Draft motion to consolidate, Vincent AI vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t5_v_1 | main | Table 12, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 35.18 | 24.05 |  |  |  | 127 | 17.16*** | 17.16 | mean_difference | score per time | 3.21 |  |  | *** |  | participant level | p. 22 ✓ “Draft motion to consolidate 35.18 127 Vincent AI 17.16*** (3.21) +48.8%” | p. 18 ✓ “Access to Vincent AI generates substantial improvements on five of the six tasks, ranging from roughly +50% to +110%.” |

*Why e_t12_t5_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t5_o — In Draft motion to consolidate, o1-preview vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t5_o_1 | main | Table 12, col Effect, row Draft motion to consolidate | With participant fixed effects |  | 35.18 | 24.05 |  |  |  | 127 | 32.11*** | 32.11 | mean_difference | score per time | 9.92 |  |  | *** |  | participant level | p. 22 ✓ “Draft motion to consolidate (SE) (24.05) o1-preview 32.11*** (9.92) +91.3%” | p. 18 ✓ “Access to o1-preview produces comparably large and, on several tasks, even larger gains, improving productivity on four tasks with increases of about +75% to +130%.” |

*Why e_t12_t5_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t6_v — In Draft persuasive letter, Vincent AI vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t6_v_1 | main | Table 12, col Effect, row Draft persuasive letter | With participant fixed effects |  | 28.93 | 13.15 |  |  |  | 126 | 17.16*** | 17.16 | mean_difference | score per time | 3.21 |  |  | *** |  | participant level | p. 22 ✓ “Draft persuasive letter 28.93 126 Vincent AI 17.16*** (3.21) +59.3%” | p. 18 ✓ “Access to Vincent AI generates substantial improvements on five of the six tasks, ranging from roughly +50% to +110%.” |

*Why e_t12_t6_v_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_t12_t6_o — In Draft persuasive letter, o1-preview vs No AI on Productivity for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t12_t6_o_1 | main | Table 12, col Effect, row Draft persuasive letter | With participant fixed effects |  | 28.93 | 13.15 |  |  |  | 126 | 38.01*** | 38.01 | mean_difference | score per time | 12.81 |  |  | *** |  | participant level | p. 22 ✓ “Draft persuasive letter (SE) (13.15) o1-preview 38.01*** (12.81) +131.4%” | p. 18 ✓ “Access to o1-preview produces comparably large and, on several tasks, even larger gains, improving productivity on four tasks with increases of about +75% to +130%.” |

*Why e_t12_t6_o_1 is the main estimate:* The authors present the fixed effects estimate as the primary causal effect.

### e_f7_t1_v — In Draft client email, Vincent AI vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f7_t1_o — In Draft client email, o1-preview vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f7_t2_v — In Draft legal memo, Vincent AI vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f7_t2_o — In Draft legal memo, o1-preview vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f7_t3_v — In Analysis of complaint, Vincent AI vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f7_t3_o — In Analysis of complaint, o1-preview vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f7_t4_v — In Draft NDA, Vincent AI vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f7_t4_o — In Draft NDA, o1-preview vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f7_t5_v — In Draft motion to consolidate, Vincent AI vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f7_t5_o — In Draft motion to consolidate, o1-preview vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f7_t6_v — In Draft persuasive letter, Vincent AI vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f7_t6_o — In Draft persuasive letter, o1-preview vs No AI on Hallucinations for full sample

*No estimate mapped.*

### e_f14 — In All tasks pooled, o1-preview vs No AI on Productivity for by first-year law school GPA

*No estimate mapped.*

### e_f16 — In All tasks pooled, Vincent AI vs No AI on Productivity for by first-year law school GPA

*No estimate mapped.*

### e_f15 — In All tasks pooled, o1-preview vs No AI on Total Score for by first-year law school GPA

*No estimate mapped.*

### e_f17 — In All tasks pooled, Vincent AI vs No AI on Total Score for by first-year law school GPA

*No estimate mapped.*

### e_f18 — In All tasks pooled, o1-preview vs No AI on Total Score for by No-AI baseline score

*No estimate mapped.*

### e_f19 — In All tasks pooled, Vincent AI vs No AI on Total Score for by No-AI baseline score

*No estimate mapped.*

### e_f20_sq — In All tasks pooled, Vincent AI vs o1-preview on Perceived quality impact for full sample

*No estimate mapped.*

### e_f20_ss — In All tasks pooled, Vincent AI vs o1-preview on Perceived speed impact for full sample

*No estimate mapped.*

### e_f20_ssat — In All tasks pooled, Vincent AI vs o1-preview on Satisfaction for full sample

*No estimate mapped.*

### e_f20_simp — In All tasks pooled, Vincent AI vs o1-preview on Perceived improvement for full sample

*No estimate mapped.*

### e_f20_sfut — In All tasks pooled, Vincent AI vs o1-preview on Intended future use for full sample

*No estimate mapped.*

### e_f20_shelp — In All tasks pooled, Vincent AI vs o1-preview on Perceived helpfulness for full sample

*No estimate mapped.*

### e_f21_t1 — In Draft client email, Vincent AI vs o1-preview on Perceived helpfulness for full sample

*No estimate mapped.*

### e_f21_t2 — In Draft legal memo, Vincent AI vs o1-preview on Perceived helpfulness for full sample

*No estimate mapped.*

### e_f21_t3 — In Analysis of complaint, Vincent AI vs o1-preview on Perceived helpfulness for full sample

*No estimate mapped.*

### e_f21_t4 — In Draft NDA, Vincent AI vs o1-preview on Perceived helpfulness for full sample

*No estimate mapped.*

### e_f21_t5 — In Draft motion to consolidate, Vincent AI vs o1-preview on Perceived helpfulness for full sample

*No estimate mapped.*

### e_f21_t6 — In Draft persuasive letter, Vincent AI vs o1-preview on Perceived helpfulness for full sample

*No estimate mapped.*

### Estimands without a number

- e_f7_t1_v: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f7_t1_o: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f7_t2_v: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f7_t2_o: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f7_t3_v: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f7_t3_o: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f7_t4_v: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f7_t4_o: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f7_t5_v: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f7_t5_o: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f7_t6_v: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f7_t6_o: Figure 7 reports raw counts of hallucinations per arm but no numerical treatment effect estimates for this task.
- e_f14: Figure 14 is a scatter plot with fitted lines and does not report numerical treatment effect estimates.
- e_f15: Figure 15 is a scatter plot with fitted lines and does not report numerical treatment effect estimates.
- e_f16: Figure 16 is a scatter plot with fitted lines and does not report numerical treatment effect estimates.
- e_f17: Figure 17 is a scatter plot with fitted lines and does not report numerical treatment effect estimates.
- e_f18: Figure 18 is a scatter plot with fitted lines and does not report numerical treatment effect estimates.
- e_f19: Figure 19 is a scatter plot with fitted lines and does not report numerical treatment effect estimates.
- e_f20_sq: Figure 20 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.
- e_f20_ss: Figure 20 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.
- e_f20_ssat: Figure 20 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.
- e_f20_simp: Figure 20 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.
- e_f20_sfut: Figure 20 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.
- e_f20_shelp: Figure 20 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.
- e_f21_t1: Figure 21 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.
- e_f21_t2: Figure 21 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.
- e_f21_t3: Figure 21 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.
- e_f21_t4: Figure 21 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.
- e_f21_t5: Figure 21 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.
- e_f21_t6: Figure 21 reports mean ratings per arm as a bar chart, without reporting a numerical difference or treatment effect estimate.

### Effect estimates in the exhibits that belong to no estimand

- Table 11, Table 11: Treatment effect of GPT-4 vs No GPT-4 on Time spent from a prior study (Choi et al., 2024).

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 7 ✓) |
| research_design | "online_rct" (p. 7 ✓) |
| experimental_design | "within_person" (p. 7 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 10 |
| period_end_year | 2024 (p. 7 ✓) |
| period_end_month | 10 |
| sample_size | 137 (p. 7 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "no" (p. 6 ✓) |
| focus_topic | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study tests legal task performance using early reasoning AI models and RAG legal AI tools across six lawyering tasks among law students." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Draft client email" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "23" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Task one focuses on drafting an email." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks without any AI assistance." (p. 4 ✓) |
| arm_notes | "Control arm without generative AI access." |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to the mid-2024 version of Vincent AI, a specialized RAG legal AI tool." (p. 4 ✓) |
| arm_notes | "Treatment arm with Vincent AI access." |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | "Treatment arm with o1-preview AI access." |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Draft legal memo" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "23" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Task two focuses on drafting a legal memo." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks without any AI assistance." (p. 4 ✓) |
| arm_notes | "Control arm." |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to the mid-2024 version of Vincent AI, a specialized RAG legal AI tool." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Analysis of complaint" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "23" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Task three involves analyzing a complaint." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks without any AI assistance." (p. 4 ✓) |
| arm_notes | "Control arm." |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to the mid-2024 version of Vincent AI, a specialized RAG legal AI tool." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Draft NDA" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "23" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Task four involves drafting an NDA based on a template." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks without any AI assistance." (p. 4 ✓) |
| arm_notes | "Control arm." |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to the mid-2024 version of Vincent AI, a specialized RAG legal AI tool." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Draft motion to consolidate" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "23" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Task five focuses on drafting a legal motion." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks without any AI assistance." (p. 4 ✓) |
| arm_notes | "Control arm." |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to the mid-2024 version of Vincent AI, a specialized RAG legal AI tool." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Draft persuasive letter" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "23" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Task six focuses on drafting a persuasive letter." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks without any AI assistance." (p. 4 ✓) |
| arm_notes | "Control arm." |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to the mid-2024 version of Vincent AI, a specialized RAG legal AI tool." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "All tasks pooled" |
| task_label | "writing" (p. 4 ✓) |
| soc_major_group | "23" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Pooled analysis of all six tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks without any AI assistance." (p. 4 ✓) |
| arm_notes | "Control arm." |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Vincent AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to the mid-2024 version of Vincent AI, a specialized RAG legal AI tool." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "o1-preview" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Completed the tasks with access to an early AI reasoning model (o1-preview)." (p. 4 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

7 task(s), 21 arm(s), 167 result row(s) (54 reference-arm rows, 162 marked main). Quotes found: 600/600.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total Score | full sample |  | reference | ✓ |  | 3.86 | 1.7 |  |  |  | Table 4, col With participant FEs Effect, row Draft client email |
| T1 | T1 | C | Total Score | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs Effect, row Draft client email |
| T1 | T2 | C | Total Score | full sample |  | main | ✓ |  |  |  | 0.56* | 0.29 | * | Table 4, col With participant FEs Effect, row Draft client email |
| T1 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.25 | 1.71 |  |  |  | Table 5, col Effect, row Draft client email |
| T1 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.05 | 0.15 |  | Table 5, col Effect, row Draft client email |
| T1 | T1 | C | Accuracy | full sample |  | supporting |  |  |  |  | /C0 1.6% |  |  | Table 5, col % change, row Draft client email |
| T1 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.21 | 0.29 |  | Table 5, col Effect, row Draft client email |
| T1 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.64 | 1.62 |  |  |  | Table 6, col Effect, row Draft client email |
| T1 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.04 | 0.32 |  | Table 6, col Effect, row Draft client email |
| T1 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | /C0 0.02 | 0.32 |  | Table 6, col Effect, row Draft client email |
| T1 | C |  | Organization | full sample |  | reference | ✓ |  | 4.05 | 1.6 |  |  |  | Table 7, col Effect, row Draft client email |
| T1 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.08 | 0.32 |  | Table 7, col Effect, row Draft client email |
| T1 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.49 | 0.32 |  | Table 7, col Effect, row Draft client email |
| T1 | C |  | Clarity | full sample |  | reference | ✓ |  | 4.11 | 1.47 |  |  |  | Table 8, col Effect, row Draft client email |
| T1 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.58* | 0.32 | * | Table 8, col Effect, row Draft client email |
| T1 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 1.27*** | 0.32 | *** | Table 8, col Effect, row Draft client email |
| T1 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.3 | 1.95 |  |  |  | Table 9, col Effect, row Draft client email |
| T1 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.36 | 0.32 |  | Table 9, col Effect, row Draft client email |
| T1 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.26*** | 0.32 | *** | Table 9, col Effect, row Draft client email |
| T1 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.84 | 0.16 |  |  |  | Table 10, col Effect, row Draft client email |
| T1 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.17*** | 0.03 | *** | Table 10, col Effect, row Draft client email |
| T1 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.05 | 0.06 |  | Table 10, col Effect, row Draft client email |
| T1 | C |  | Productivity | full sample |  | reference | ✓ |  | 23.57 | 10.7 |  |  |  | Table 12, col Effect, row Draft client email |
| T1 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft client email |
| T1 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 4.97 | 6.5 |  | Table 12, col Effect, row Draft client email |
| T2 | C |  | Total Score | full sample |  | reference | ✓ |  | 3.46 | 1.41 |  |  |  | Table 4, col With participant FEs Effect, row Draft legal memo |
| T2 | T1 | C | Total Score | full sample |  | main | ✓ |  |  |  | 0.23 | 0.23 |  | Table 4, col With participant FEs Effect, row Draft legal memo |
| T2 | T2 | C | Total Score | full sample |  | main | ✓ |  |  |  | 0.10 | 0.28 |  | Table 4, col With participant FEs Effect, row Draft legal memo |
| T2 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.02 | 1.2 |  |  |  | Table 5, col Effect, row Draft legal memo |
| T2 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.09 | 0.32 |  | Table 5, col Effect, row Draft legal memo |
| T2 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.67** | 0.33 | ** | Table 5, col Effect, row Draft legal memo |
| T2 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.16 | 1.13 |  |  |  | Table 6, col Effect, row Draft legal memo |
| T2 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect, row Draft legal memo |
| T2 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | /C0 0.24 | 0.33 |  | Table 6, col Effect, row Draft legal memo |
| T2 | C |  | Organization | full sample |  | reference | ✓ |  | 4.14 | 1.57 |  |  |  | Table 7, col Effect, row Draft legal memo |
| T2 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | /C0 0.07 | 0.32 |  | Table 7, col Effect, row Draft legal memo |
| T2 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.19 | 0.33 |  | Table 7, col Effect, row Draft legal memo |
| T2 | C |  | Clarity | full sample |  | reference | ✓ |  | 3.35 | 1.33 |  |  |  | Table 8, col Effect, row Draft legal memo |
| T2 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.55* | 0.32 | * | Table 8, col Effect, row Draft legal memo |
| T2 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect, row Draft legal memo |
| T2 | C |  | Professionalism | full sample |  | reference | ✓ |  | 3.63 | 1.56 |  |  |  | Table 9, col Effect, row Draft legal memo |
| T2 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.44 | 0.32 |  | Table 9, col Effect, row Draft legal memo |
| T2 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.68** | 0.33 | ** | Table 9, col Effect, row Draft legal memo |
| T2 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.76 | 0.19 |  |  |  | Table 10, col Effect, row Draft legal memo |
| T2 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.18*** | 0.05 | *** | Table 10, col Effect, row Draft legal memo |
| T2 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.20*** | 0.06 | *** | Table 10, col Effect, row Draft legal memo |
| T2 | C |  | Productivity | full sample |  | reference | ✓ |  | 24.08 | 10.02 |  |  |  | Table 12, col Effect, row Draft legal memo |
| T2 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 19.27*** | 6.0 | *** | Table 12, col Effect, row Draft legal memo |
| T2 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 25.86*** | 7.23 | *** | Table 12, col Effect, row Draft legal memo |
| T3 | C |  | Total Score | full sample |  | reference | ✓ |  | 4.88 | 1.32 |  |  |  | Table 4, col With participant FEs Effect, row Analysis of complaint |
| T3 | T1 | C | Total Score | full sample |  | main | ✓ |  |  |  | 1.00*** | 0.33 | *** | Table 4, col With participant FEs Effect, row Analysis of complaint |
| T3 | T2 | C | Total Score | full sample |  | main | ✓ |  |  |  | 0.94*** | 0.3 | *** | Table 4, col With participant FEs Effect, row Analysis of complaint |
| T3 | C |  | Accuracy | full sample |  | reference | ✓ |  | 5.1 | 1.26 |  |  |  | Table 5, col Effect, row Analysis of complaint |
| T3 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.95*** | 0.33 | *** | Table 5, col Effect, row Analysis of complaint |
| T3 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.98*** | 0.33 | *** | Table 5, col Effect, row Analysis of complaint |
| T3 | C |  | Analysis | full sample |  | reference | ✓ |  | 4.62 | 1.39 |  |  |  | Table 6, col Effect, row Analysis of complaint |
| T3 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 1.02*** | 0.33 | *** | Table 6, col Effect, row Analysis of complaint |
| T3 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.97*** | 0.33 | *** | Table 6, col Effect, row Analysis of complaint |
| T3 | C |  | Organization | full sample |  | reference | ✓ |  | 4.8 | 1.26 |  |  |  | Table 7, col Effect, row Analysis of complaint |
| T3 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.16*** | 0.33 | *** | Table 7, col Effect, row Analysis of complaint |
| T3 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.05*** | 0.33 | *** | Table 7, col Effect, row Analysis of complaint |
| T3 | C |  | Clarity | full sample |  | reference | ✓ |  | 5.05 | 1.15 |  |  |  | Table 8, col Effect, row Analysis of complaint |
| T3 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.84** | 0.33 | ** | Table 8, col Effect, row Analysis of complaint |
| T3 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.71** | 0.33 | ** | Table 8, col Effect, row Analysis of complaint |
| T3 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.83 | 1.52 |  |  |  | Table 9, col Effect, row Analysis of complaint |
| T3 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.41*** | 0.33 | *** | Table 9, col Effect, row Analysis of complaint |
| T3 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.40*** | 0.33 | *** | Table 9, col Effect, row Analysis of complaint |
| T3 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.89 | 0.14 |  |  |  | Table 10, col Effect, row Analysis of complaint |
| T3 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.25*** | 0.05 | *** | Table 10, col Effect, row Analysis of complaint |
| T3 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.22*** | 0.05 | *** | Table 10, col Effect, row Analysis of complaint |
| T3 | C |  | Productivity | full sample |  | reference | ✓ |  | 28.55 | 9.63 |  |  |  | Table 12, col Effect, row Analysis of complaint |
| T3 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 26.08*** | 8.8 | *** | Table 12, col Effect, row Analysis of complaint |
| T3 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 22.07*** | 6.35 | *** | Table 12, col Effect, row Analysis of complaint |
| T4 | C |  | Total Score | full sample |  | reference | ✓ |  | 5.28 | 0.88 |  |  |  | Table 4, col With participant FEs Effect, row Draft NDA |
| T4 | T1 | C | Total Score | full sample |  | main | ✓ |  |  |  | /C0 0.43 | 0.3 |  | Table 4, col With participant FEs Effect, row Draft NDA |
| T4 | T2 | C | Total Score | full sample |  | main | ✓ |  |  |  | /C0 0.08 | 0.29 |  | Table 4, col With participant FEs Effect, row Draft NDA |
| T4 | C |  | Accuracy | full sample |  | reference | ✓ |  | 5.7 | 0.8 |  |  |  | Table 5, col Effect, row Draft NDA |
| T4 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.60* | 0.33 | * | Table 5, col Effect, row Draft NDA |
| T4 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.05 | 0.32 |  | Table 5, col Effect, row Draft NDA |
| T4 | C |  | Analysis | full sample |  | reference | ✓ |  | 4.93 | 0.91 |  |  |  | Table 6, col Effect, row Draft NDA |
| T4 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | /C0 0.66** | 0.33 | ** | Table 6, col Effect, row Draft NDA |
| T4 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | /C0 0.02 | 0.32 |  | Table 6, col Effect, row Draft NDA |
| T4 | C |  | Organization | full sample |  | reference | ✓ |  | 5.05 | 0.79 |  |  |  | Table 7, col Effect, row Draft NDA |
| T4 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | /C0 0.49 | 0.33 |  | Table 7, col Effect, row Draft NDA |
| T4 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | /C0 0.11 | 0.32 |  | Table 7, col Effect, row Draft NDA |
| T4 | C |  | Clarity | full sample |  | reference | ✓ |  | 5.14 | 0.77 |  |  |  | Table 8, col Effect, row Draft NDA |
| T4 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | /C0 0.46 | 0.33 |  | Table 8, col Effect, row Draft NDA |
| T4 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | /C0 0.07 | 0.32 |  | Table 8, col Effect, row Draft NDA |
| T4 | C |  | Professionalism | full sample |  | reference | ✓ |  | 5.58 | 0.91 |  |  |  | Table 9, col Effect, row Draft NDA |
| T4 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | /C0 0.33 | 0.33 |  | Table 9, col Effect, row Draft NDA |
| T4 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | /C0 0.18 | 0.32 |  | Table 9, col Effect, row Draft NDA |
| T4 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.54 | 0.25 |  |  |  | Table 10, col Effect, row Draft NDA |
| T4 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.06 | 0.06 |  | Table 10, col Effect, row Draft NDA |
| T4 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.02 | 0.05 |  | Table 10, col Effect, row Draft NDA |
| T4 | C |  | Productivity | full sample |  | reference | ✓ |  | 67.12 | 50.93 |  |  |  | Table 12, col Effect, row Draft NDA |
| T4 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 15.72 | 13.45 |  | Table 12, col Effect, row Draft NDA |
| T4 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 3.24 | 10.53 |  | Table 12, col Effect, row Draft NDA |
| T5 | C |  | Total Score | full sample |  | reference | ✓ |  | 3.5 | 1.3 |  |  |  | Table 4, col With participant FEs Effect, row Draft motion to consolidate |
| T5 | T1 | C | Total Score | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs Effect, row Draft motion to consolidate |
| T5 | T2 | C | Total Score | full sample |  | main | ✓ |  |  |  | 0.41 | 0.27 |  | Table 4, col With participant FEs Effect, row Draft motion to consolidate |
| T5 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.78 | 1.33 |  |  |  | Table 5, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.05 | 0.15 |  | Table 5, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.27 | 0.3 |  | Table 5, col Effect, row Draft motion to consolidate |
| T5 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.42 | 1.29 |  |  |  | Table 6, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 6, col Effect, row Draft motion to consolidate |
| T5 | C |  | Organization | full sample |  | reference | ✓ |  | 3.47 | 1.39 |  |  |  | Table 7, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.63* | 0.32 | * | Table 7, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.81** | 0.33 | ** | Table 7, col Effect, row Draft motion to consolidate |
| T5 | C |  | Clarity | full sample |  | reference | ✓ |  | 3.42 | 0.84 |  |  |  | Table 8, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.33 | 0.32 |  | Table 8, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect, row Draft motion to consolidate |
| T5 | C |  | Professionalism | full sample |  | reference | ✓ |  | 3.4 | 1.57 |  |  |  | Table 9, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.35 | 0.32 |  | Table 9, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.82** | 0.33 | ** | Table 9, col Effect, row Draft motion to consolidate |
| T5 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.64 | 0.27 |  |  |  | Table 10, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.17*** | 0.03 | *** | Table 10, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.21*** | 0.05 | *** | Table 10, col Effect, row Draft motion to consolidate |
| T5 | C |  | Productivity | full sample |  | reference | ✓ |  | 35.18 | 24.05 |  |  |  | Table 12, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 32.11*** | 9.92 | *** | Table 12, col Effect, row Draft motion to consolidate |
| T6 | C |  | Total Score | full sample |  | reference | ✓ |  | 3.91 | 1.86 |  |  |  | Table 4, col With participant FEs Effect, row Draft persuasive letter |
| T6 | T1 | C | Total Score | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs Effect, row Draft persuasive letter |
| T6 | T2 | C | Total Score | full sample |  | main | ✓ |  |  |  | 1.28*** | 0.3 | *** | Table 4, col With participant FEs Effect, row Draft persuasive letter |
| T6 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.44 | 1.89 |  |  |  | Table 5, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.05 | 0.15 |  | Table 5, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.85*** | 0.29 | *** | Table 5, col Effect, row Draft persuasive letter |
| T6 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.46 | 1.85 |  |  |  | Table 6, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.35 | 0.33 |  | Table 6, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 1.38*** | 0.33 | *** | Table 6, col Effect, row Draft persuasive letter |
| T6 | C |  | Organization | full sample |  | reference | ✓ |  | 4.0 | 1.99 |  |  |  | Table 7, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.18 | 0.33 |  | Table 7, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.51*** | 0.33 | *** | Table 7, col Effect, row Draft persuasive letter |
| T6 | C |  | Clarity | full sample |  | reference | ✓ |  | 4.44 | 1.41 |  |  |  | Table 8, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.88*** | 0.33 | *** | Table 8, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 1.29*** | 0.33 | *** | Table 8, col Effect, row Draft persuasive letter |
| T6 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.23 | 1.97 |  |  |  | Table 9, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.40 | 0.33 |  | Table 9, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.75*** | 0.33 | *** | Table 9, col Effect, row Draft persuasive letter |
| T6 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.74 | 0.24 |  |  |  | Table 10, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.17*** | 0.03 | *** | Table 10, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | /C0 0.16*** | 0.05 | *** | Table 10, col Effect, row Draft persuasive letter |
| T6 | C |  | Productivity | full sample |  | reference | ✓ |  | 28.93 | 13.15 |  |  |  | Table 12, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 38.01*** | 12.81 | *** | Table 12, col Effect, row Draft persuasive letter |
| T7 | C |  | Total Score | full sample |  | reference | ✓ |  | 4.14 | 1.6 |  |  |  | Table 2, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Total Score | full sample |  | main | ✓ |  |  |  | 0.27*** | 0.1 | *** | Table 2, col With participant FEs Effect, row Vincent AI |
| T7 | T1 | C | Total Score | full sample |  | supporting |  |  |  |  | 0.26*** | 0.1 | *** | Table 2, col W/o participant FEs Effect, row Vincent AI |
| T7 | T2 | C | Total Score | full sample |  | main | ✓ |  |  |  | 0.53*** | 0.09 | *** | Table 2, col With participant FEs Effect, row o1-preview |
| T7 | T2 | C | Total Score | full sample |  | supporting |  |  |  |  | 0.52*** | 0.09 | *** | Table 2, col W/o participant FEs Effect, row o1-preview |
| T7 | C |  | Accuracy | full sample |  | reference | ✓ |  | 4.03 | 1.71 |  |  |  | Table 3, col With participant FEs Effect, row Accuracy |
| T7 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.03 | 0.11 |  | Table 3, col With participant FEs Effect, row Accuracy |
| T7 | T1 | C | Accuracy | full sample |  | supporting |  |  |  |  | 0.01 | 0.1 |  | Table 3, col W/o participant FEs Effect, row Accuracy |
| T7 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.10 | 0.12 |  | Table 3, col With participant FEs Effect, row Accuracy |
| T7 | T2 | C | Accuracy | full sample |  | supporting |  |  |  |  | 0.09 | 0.12 |  | Table 3, col W/o participant FEs Effect, row Accuracy |
| T7 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.87 | 1.53 |  |  |  | Table 3, col With participant FEs Effect, row Analysis |
| T7 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.17 | 0.11 |  | Table 3, col With participant FEs Effect, row Analysis |
| T7 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.36 ∗∗∗ | 0.11 | *** | Table 3, col With participant FEs Effect, row Analysis |
| T7 | C |  | Organization | full sample |  | reference | ✓ |  | 4.25 | 1.55 |  |  |  | Table 3, col With participant FEs Effect, row Organization |
| T7 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.25 ∗ | 0.13 | * | Table 3, col With participant FEs Effect, row Organization |
| T7 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.63 ∗∗∗ | 0.12 | *** | Table 3, col With participant FEs Effect, row Organization |
| T7 | C |  | Clarity | full sample |  | reference | ✓ |  | 4.24 | 1.37 |  |  |  | Table 3, col With participant FEs Effect, row Clarity |
| T7 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.47 ∗∗∗ | 0.1 | *** | Table 3, col With participant FEs Effect, row Clarity |
| T7 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.61 ∗∗∗ | 0.1 | *** | Table 3, col With participant FEs Effect, row Clarity |
| T7 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.32 | 1.76 |  |  |  | Table 3, col With participant FEs Effect, row Professionalism |
| T7 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.43 ∗∗∗ | 0.14 | *** | Table 3, col With participant FEs Effect, row Professionalism |
| T7 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.95 ∗∗∗ | 0.13 | *** | Table 3, col With participant FEs Effect, row Professionalism |

### Checks: 228 failing, 115 warnings

- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 1.7 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 1.71 does not appear in its quote
- **fail** `tasks[0].results[7].stats:sd` number_not_in_quote: sd = 1.62 does not appear in its quote
- **fail** `tasks[0].results[10].stats:sd` number_not_in_quote: sd = 1.6 does not appear in its quote
- **fail** `tasks[0].results[13].stats:sd` number_not_in_quote: sd = 1.47 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 1.95 does not appear in its quote
- **fail** `tasks[0].results[19].stats:sd` number_not_in_quote: sd = 0.16 does not appear in its quote
- **fail** `tasks[0].results[22].stats:sd` number_not_in_quote: sd = 10.7 does not appear in its quote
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
- **fail** `tasks[6].results[5].stats:sd` number_not_in_quote: sd = 1.71 does not appear in its quote
- **fail** `tasks[6].results[10].stats:sd` number_not_in_quote: sd = 1.53 does not appear in its quote
- **fail** `tasks[6].results[13].stats:sd` number_not_in_quote: sd = 1.55 does not appear in its quote
- **fail** `tasks[6].results[16].stats:sd` number_not_in_quote: sd = 1.37 does not appear in its quote
- **fail** `tasks[6].results[19].stats:sd` number_not_in_quote: sd = 1.76 does not appear in its quote
- **fail** `estimates[e_t3_acc_o1_1]` source_cell_mismatch: effect 0.1 is not printed in the cited cell “0.03” (Table 3, row “Accuracy”, column “With participant FEs Effect”)
- **fail** `estimates[e_t3_acc_o1_2]` source_cell_mismatch: effect 0.09 is not printed in the cited cell “0.01” (Table 3, row “Accuracy”, column “W/o participant FEs Effect”)
- **fail** `estimates[e_t3_anal_o1_1]` source_cell_mismatch: effect 0.36 is not printed in the cited cell “0.17” (Table 3, row “Analysis”, column “With participant FEs Effect”)
- **fail** `estimates[e_t3_org_o1_1]` source_cell_mismatch: effect 0.63 is not printed in the cited cell “0.25 ∗” (Table 3, row “Organization”, column “With participant FEs Effect”)
- **fail** `estimates[e_t3_clar_o1_1]` source_cell_mismatch: effect 0.61 is not printed in the cited cell “0.47 ∗∗∗” (Table 3, row “Clarity”, column “With participant FEs Effect”)
- **fail** `estimates[e_t3_prof_o1_1]` source_cell_mismatch: effect 0.95 is not printed in the cited cell “0.43 ∗∗∗” (Table 3, row “Professionalism”, column “With participant FEs Effect”)
- **fail** `estimates[e_t4_t1_o_1]` source_cell_mismatch: effect 0.56 is not printed in the cited cell “0.28*” (Table 4, row “Draft client email”, column “With participant FEs Effect”)
- **fail** `estimates[e_t4_t2_o_1]` source_cell_mismatch: effect 0.1 is not printed in the cited cell “0.23” (Table 4, row “Draft legal memo”, column “With participant FEs Effect”)
- **fail** `estimates[e_t4_t3_o_1]` source_cell_mismatch: effect 0.94 is not printed in the cited cell “1.00***” (Table 4, row “Analysis of complaint”, column “With participant FEs Effect”)
- **fail** `estimates[e_t4_t4_o_1]` source_cell_mismatch: effect -0.08 is not printed in the cited cell “/C0 0.43” (Table 4, row “Draft NDA”, column “With participant FEs Effect”)
- **fail** `estimates[e_t4_t5_o_1]` source_cell_mismatch: effect 0.41 is not printed in the cited cell “0.28*” (Table 4, row “Draft motion to consolidate”, column “With participant FEs Effect”)
- **fail** `estimates[e_t4_t6_o_1]` source_cell_mismatch: effect 1.28 is not printed in the cited cell “0.28*” (Table 4, row “Draft persuasive letter”, column “With participant FEs Effect”)
- **fail** `estimates[e_t5_t1_o_1]` source_cell_mismatch: effect -0.21 is not printed in the cited cell “/C0 0.05” (Table 5, row “Draft client email”, column “Effect”)
- **fail** `estimates[e_t5_t2_o_1]` source_cell_mismatch: effect -0.67 is not printed in the cited cell “0.09” (Table 5, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[e_t5_t3_o_1]` source_cell_mismatch: effect 0.98 is not printed in the cited cell “0.95***” (Table 5, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[e_t5_t4_o_1]` source_cell_mismatch: effect -0.05 is not printed in the cited cell “/C0 0.60*” (Table 5, row “Draft NDA”, column “Effect”)
- **fail** `estimates[e_t5_t5_o_1]` source_cell_mismatch: effect -0.27 is not printed in the cited cell “/C0 0.05” (Table 5, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[e_t5_t6_o_1]` source_cell_mismatch: effect 0.85 is not printed in the cited cell “/C0 0.05” (Table 5, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[e_t6_t1_o_1]` source_cell_mismatch: effect -0.02 is not printed in the cited cell “0.04” (Table 6, row “Draft client email”, column “Effect”)
- **fail** `estimates[e_t6_t2_o_1]` source_cell_mismatch: effect -0.24 is not printed in the cited cell “0.16” (Table 6, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[e_t6_t3_o_1]` source_cell_mismatch: effect 0.97 is not printed in the cited cell “1.02***” (Table 6, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[e_t6_t4_o_1]` source_cell_mismatch: effect -0.02 is not printed in the cited cell “/C0 0.66**” (Table 6, row “Draft NDA”, column “Effect”)
- **fail** `estimates[e_t6_t6_o_1]` source_cell_mismatch: effect 1.38 is not printed in the cited cell “0.35” (Table 6, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[e_t7_t1_o_1]` source_cell_mismatch: effect 0.49 is not printed in the cited cell “0.08” (Table 7, row “Draft client email”, column “Effect”)
- **fail** `estimates[e_t7_t2_o_1]` source_cell_mismatch: effect 0.19 is not printed in the cited cell “/C0 0.07” (Table 7, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[e_t7_t3_o_1]` source_cell_mismatch: effect 1.05 is not printed in the cited cell “1.16***” (Table 7, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[e_t7_t4_o_1]` source_cell_mismatch: effect -0.11 is not printed in the cited cell “/C0 0.49” (Table 7, row “Draft NDA”, column “Effect”)
- **fail** `estimates[e_t7_t5_o_1]` source_cell_mismatch: effect 0.81 is not printed in the cited cell “0.63*” (Table 7, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[e_t7_t6_o_1]` source_cell_mismatch: effect 1.51 is not printed in the cited cell “0.18” (Table 7, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[e_t8_t1_o_1]` source_cell_mismatch: effect 1.27 is not printed in the cited cell “0.58*” (Table 8, row “Draft client email”, column “Effect”)
- **fail** `estimates[e_t8_t2_o_1]` source_cell_mismatch: effect 0.16 is not printed in the cited cell “0.55*” (Table 8, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[e_t8_t3_o_1]` source_cell_mismatch: effect 0.71 is not printed in the cited cell “0.84**” (Table 8, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[e_t8_t4_o_1]` source_cell_mismatch: effect -0.07 is not printed in the cited cell “/C0 0.46” (Table 8, row “Draft NDA”, column “Effect”)
- **fail** `estimates[e_t8_t5_o_1]` source_cell_mismatch: effect 0.16 is not printed in the cited cell “0.33” (Table 8, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[e_t8_t6_o_1]` source_cell_mismatch: effect 1.29 is not printed in the cited cell “0.88***” (Table 8, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[e_t9_t1_o_1]` source_cell_mismatch: effect 1.26 is not printed in the cited cell “0.36” (Table 9, row “Draft client email”, column “Effect”)
- **fail** `estimates[e_t9_t2_o_1]` source_cell_mismatch: effect 0.68 is not printed in the cited cell “0.44” (Table 9, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[e_t9_t3_o_1]` source_cell_mismatch: effect 1.4 is not printed in the cited cell “1.41***” (Table 9, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[e_t9_t4_o_1]` source_cell_mismatch: effect -0.18 is not printed in the cited cell “/C0 0.33” (Table 9, row “Draft NDA”, column “Effect”)
- **fail** `estimates[e_t9_t5_o_1]` source_cell_mismatch: effect 0.82 is not printed in the cited cell “0.35” (Table 9, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[e_t9_t6_o_1]` source_cell_mismatch: effect 1.75 is not printed in the cited cell “0.40” (Table 9, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[e_t10_t1_o_1]` source_cell_mismatch: effect -0.05 is not printed in the cited cell “/C0 0.17***” (Table 10, row “Draft client email”, column “Effect”)
- **fail** `estimates[e_t10_t2_o_1]` source_cell_mismatch: effect -0.2 is not printed in the cited cell “/C0 0.18***” (Table 10, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[e_t10_t3_o_1]` source_cell_mismatch: effect -0.22 is not printed in the cited cell “/C0 0.25***” (Table 10, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[e_t10_t4_o_1]` source_cell_mismatch: effect -0.02 is not printed in the cited cell “/C0 0.06” (Table 10, row “Draft NDA”, column “Effect”)
- **fail** `estimates[e_t10_t5_o_1]` source_cell_mismatch: effect -0.21 is not printed in the cited cell “/C0 0.17***” (Table 10, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[e_t10_t6_o_1]` source_cell_mismatch: effect -0.16 is not printed in the cited cell “/C0 0.17***” (Table 10, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[e_t12_t1_o_1]` source_cell_mismatch: effect 4.97 is not printed in the cited cell “17.16***” (Table 12, row “Draft client email”, column “Effect”)
- **fail** `estimates[e_t12_t2_o_1]` source_cell_mismatch: effect 25.86 is not printed in the cited cell “19.27***” (Table 12, row “Draft legal memo”, column “Effect”)
- **fail** `estimates[e_t12_t3_o_1]` source_cell_mismatch: effect 22.07 is not printed in the cited cell “26.08***” (Table 12, row “Analysis of complaint”, column “Effect”)
- **fail** `estimates[e_t12_t4_o_1]` source_cell_mismatch: effect 3.24 is not printed in the cited cell “15.72” (Table 12, row “Draft NDA”, column “Effect”)
- **fail** `estimates[e_t12_t5_o_1]` source_cell_mismatch: effect 32.11 is not printed in the cited cell “17.16***” (Table 12, row “Draft motion to consolidate”, column “Effect”)
- **fail** `estimates[e_t12_t6_o_1]` source_cell_mismatch: effect 38.01 is not printed in the cited cell “17.16***” (Table 12, row “Draft persuasive letter”, column “Effect”)
- **fail** `estimates[e_t3_acc_vincent_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 0, column 6): e_t3_acc_vincent_1, e_t3_acc_o1_1
- **fail** `estimates[e_t3_acc_vincent_2]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 0, column 4): e_t3_acc_vincent_2, e_t3_acc_o1_2
- **fail** `estimates[e_t3_anal_vincent_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 2, column 6): e_t3_anal_vincent_1, e_t3_anal_o1_1
- **fail** `estimates[e_t3_org_vincent_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 4, column 6): e_t3_org_vincent_1, e_t3_org_o1_1
- **fail** `estimates[e_t3_clar_vincent_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 6, column 6): e_t3_clar_vincent_1, e_t3_clar_o1_1
- **fail** `estimates[e_t3_prof_vincent_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 8, column 6): e_t3_prof_vincent_1, e_t3_prof_o1_1
- **fail** `estimates[e_t4_t1_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 0, column 6): e_t4_t1_v_1, e_t4_t1_o_1
- **fail** `estimates[e_t4_t2_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 2, column 6): e_t4_t2_v_1, e_t4_t2_o_1
- **fail** `estimates[e_t4_t3_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 4, column 6): e_t4_t3_v_1, e_t4_t3_o_1
- **fail** `estimates[e_t4_t4_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 6, column 6): e_t4_t4_v_1, e_t4_t4_o_1
- **fail** `estimates[e_t4_t5_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 8, column 6): e_t4_t5_v_1, e_t4_t5_o_1
- **fail** `estimates[e_t4_t6_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 10, column 6): e_t4_t6_v_1, e_t4_t6_o_1
- **fail** `estimates[e_t5_t1_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 0, column 4): e_t5_t1_v_1, e_t5_t1_o_1
- **fail** `estimates[e_t5_t2_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 2, column 4): e_t5_t2_v_1, e_t5_t2_o_1
- **fail** `estimates[e_t5_t3_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 4, column 4): e_t5_t3_v_1, e_t5_t3_o_1
- **fail** `estimates[e_t5_t4_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 6, column 4): e_t5_t4_v_1, e_t5_t4_o_1
- **fail** `estimates[e_t5_t5_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 8, column 4): e_t5_t5_v_1, e_t5_t5_o_1
- **fail** `estimates[e_t5_t6_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 10, column 4): e_t5_t6_v_1, e_t5_t6_o_1
- **fail** `estimates[e_t6_t1_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 0, column 4): e_t6_t1_v_1, e_t6_t1_o_1
- **fail** `estimates[e_t6_t2_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 4): e_t6_t2_v_1, e_t6_t2_o_1
- **fail** `estimates[e_t6_t3_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 4, column 4): e_t6_t3_v_1, e_t6_t3_o_1
- **fail** `estimates[e_t6_t4_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 6, column 4): e_t6_t4_v_1, e_t6_t4_o_1
- **fail** `estimates[e_t6_t5_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 8, column 4): e_t6_t5_v_1, e_t6_t5_o_1
- **fail** `estimates[e_t6_t6_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 10, column 4): e_t6_t6_v_1, e_t6_t6_o_1
- **fail** `estimates[e_t7_t1_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 0, column 4): e_t7_t1_v_1, e_t7_t1_o_1
- **fail** `estimates[e_t7_t2_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 2, column 4): e_t7_t2_v_1, e_t7_t2_o_1
- **fail** `estimates[e_t7_t3_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 4, column 4): e_t7_t3_v_1, e_t7_t3_o_1
- **fail** `estimates[e_t7_t4_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 6, column 4): e_t7_t4_v_1, e_t7_t4_o_1
- **fail** `estimates[e_t7_t5_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 8, column 4): e_t7_t5_v_1, e_t7_t5_o_1
- **fail** `estimates[e_t7_t6_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 7, row 10, column 4): e_t7_t6_v_1, e_t7_t6_o_1
- **fail** `estimates[e_t8_t1_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 0, column 4): e_t8_t1_v_1, e_t8_t1_o_1
- **fail** `estimates[e_t8_t2_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 2, column 4): e_t8_t2_v_1, e_t8_t2_o_1
- **fail** `estimates[e_t8_t3_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 4, column 4): e_t8_t3_v_1, e_t8_t3_o_1
- **fail** `estimates[e_t8_t4_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 6, column 4): e_t8_t4_v_1, e_t8_t4_o_1
- **fail** `estimates[e_t8_t5_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 8, column 4): e_t8_t5_v_1, e_t8_t5_o_1
- **fail** `estimates[e_t8_t6_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 10, column 4): e_t8_t6_v_1, e_t8_t6_o_1
- **fail** `estimates[e_t9_t1_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 0, column 4): e_t9_t1_v_1, e_t9_t1_o_1
- **fail** `estimates[e_t9_t2_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 2, column 4): e_t9_t2_v_1, e_t9_t2_o_1
- **fail** `estimates[e_t9_t3_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 4, column 4): e_t9_t3_v_1, e_t9_t3_o_1
- **fail** `estimates[e_t9_t4_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 6, column 4): e_t9_t4_v_1, e_t9_t4_o_1
- **fail** `estimates[e_t9_t5_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 8, column 4): e_t9_t5_v_1, e_t9_t5_o_1
- **fail** `estimates[e_t9_t6_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 10, column 4): e_t9_t6_v_1, e_t9_t6_o_1
- **fail** `estimates[e_t10_t1_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 0, column 4): e_t10_t1_v_1, e_t10_t1_o_1
- **fail** `estimates[e_t10_t2_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 2, column 4): e_t10_t2_v_1, e_t10_t2_o_1
- **fail** `estimates[e_t10_t3_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 4, column 4): e_t10_t3_v_1, e_t10_t3_o_1
- **fail** `estimates[e_t10_t4_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 6, column 4): e_t10_t4_v_1, e_t10_t4_o_1
- **fail** `estimates[e_t10_t5_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 8, column 4): e_t10_t5_v_1, e_t10_t5_o_1
- **fail** `estimates[e_t10_t6_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 10, column 4): e_t10_t6_v_1, e_t10_t6_o_1
- **fail** `estimates[e_t12_t1_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 0, column 4): e_t12_t1_v_1, e_t12_t1_o_1
- **fail** `estimates[e_t12_t2_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 2, column 4): e_t12_t2_v_1, e_t12_t2_o_1
- **fail** `estimates[e_t12_t3_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 4, column 4): e_t12_t3_v_1, e_t12_t3_o_1
- **fail** `estimates[e_t12_t4_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 6, column 4): e_t12_t4_v_1, e_t12_t4_o_1
- **fail** `estimates[e_t12_t5_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 8, column 4): e_t12_t5_v_1, e_t12_t5_o_1
- **fail** `estimates[e_t12_t6_v_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 12, row 10, column 4): e_t12_t6_v_1, e_t12_t6_o_1
- **fail** `estimates[e_t3_acc_vincent_1]` se_differs_from_table: se 0.11 but the table prints “0.10”
- **fail** `estimates[e_t3_acc_vincent_2]` se_differs_from_table: se 0.1 but the table prints “0.09”
- **fail** `estimates[e_t3_acc_o1_1]` se_differs_from_table: se 0.12 but the table prints “0.10”
- **fail** `estimates[e_t3_acc_o1_2]` se_differs_from_table: se 0.12 but the table prints “0.09”
- **fail** `estimates[e_t4_t1_v_1]` se_differs_from_table: se 0.16 but the table prints “0.56*”
- **fail** `estimates[e_t4_t1_o_1]` se_differs_from_table: se 0.29 but the table prints “0.56*”
- **fail** `estimates[e_t4_t2_v_1]` se_differs_from_table: se 0.23 but the table prints “0.10”
- **fail** `estimates[e_t4_t2_o_1]` se_differs_from_table: se 0.28 but the table prints “0.10”
- **fail** `estimates[e_t4_t3_v_1]` se_differs_from_table: se 0.33 but the table prints “0.94***”
- **fail** `estimates[e_t4_t3_o_1]` se_differs_from_table: se 0.3 but the table prints “0.94***”
- **fail** `estimates[e_t4_t5_v_1]` se_differs_from_table: se 0.16 but the table prints “0.41”
- **fail** `estimates[e_t4_t5_o_1]` se_differs_from_table: se 0.27 but the table prints “0.41”
- **fail** `estimates[e_t4_t6_v_1]` se_differs_from_table: se 0.16 but the table prints “1.28***”
- **fail** `estimates[e_t4_t6_o_1]` se_differs_from_table: se 0.3 but the table prints “1.28***”
- **fail** `estimates[e_t5_t3_v_1]` se_differs_from_table: se 0.33 but the table prints “0.98***”
- **fail** `estimates[e_t5_t3_o_1]` se_differs_from_table: se 0.33 but the table prints “0.98***”
- **fail** `estimates[e_t5_t6_v_1]` se_differs_from_table: se 0.15 but the table prints “0.85***”
- **fail** `estimates[e_t5_t6_o_1]` se_differs_from_table: se 0.29 but the table prints “0.85***”
- **fail** `estimates[e_t6_t3_v_1]` se_differs_from_table: se 0.33 but the table prints “0.97***”
- **fail** `estimates[e_t6_t3_o_1]` se_differs_from_table: se 0.33 but the table prints “0.97***”
- **fail** `estimates[e_t6_t5_v_1]` se_differs_from_table: se 0.32 but the table prints “0.16”
- **fail** `estimates[e_t6_t5_o_1]` se_differs_from_table: se 0.33 but the table prints “0.16”
- **fail** `estimates[e_t6_t6_v_1]` se_differs_from_table: se 0.33 but the table prints “1.38***”
- **fail** `estimates[e_t6_t6_o_1]` se_differs_from_table: se 0.33 but the table prints “1.38***”
- **fail** `estimates[e_t7_t1_v_1]` se_differs_from_table: se 0.32 but the table prints “0.49”
- **fail** `estimates[e_t7_t1_o_1]` se_differs_from_table: se 0.32 but the table prints “0.49”
- **fail** `estimates[e_t7_t2_v_1]` se_differs_from_table: se 0.32 but the table prints “0.19”
- **fail** `estimates[e_t7_t2_o_1]` se_differs_from_table: se 0.33 but the table prints “0.19”
- **fail** `estimates[e_t7_t3_v_1]` se_differs_from_table: se 0.33 but the table prints “1.05***”
- **fail** `estimates[e_t7_t3_o_1]` se_differs_from_table: se 0.33 but the table prints “1.05***”
- **fail** `estimates[e_t7_t5_v_1]` se_differs_from_table: se 0.32 but the table prints “0.81**”
- **fail** `estimates[e_t7_t5_o_1]` se_differs_from_table: se 0.33 but the table prints “0.81**”
- **fail** `estimates[e_t7_t6_v_1]` se_differs_from_table: se 0.33 but the table prints “1.51***”
- **fail** `estimates[e_t7_t6_o_1]` se_differs_from_table: se 0.33 but the table prints “1.51***”
- **fail** `estimates[e_t8_t1_v_1]` se_differs_from_table: se 0.32 but the table prints “1.27***”
- **fail** `estimates[e_t8_t1_o_1]` se_differs_from_table: se 0.32 but the table prints “1.27***”
- **fail** `estimates[e_t8_t2_v_1]` se_differs_from_table: se 0.32 but the table prints “0.16”
- **fail** `estimates[e_t8_t2_o_1]` se_differs_from_table: se 0.33 but the table prints “0.16”
- **fail** `estimates[e_t8_t3_v_1]` se_differs_from_table: se 0.33 but the table prints “0.71**”
- **fail** `estimates[e_t8_t3_o_1]` se_differs_from_table: se 0.33 but the table prints “0.71**”
- **fail** `estimates[e_t8_t5_v_1]` se_differs_from_table: se 0.32 but the table prints “0.16”
- **fail** `estimates[e_t8_t5_o_1]` se_differs_from_table: se 0.33 but the table prints “0.16”
- **fail** `estimates[e_t8_t6_v_1]` se_differs_from_table: se 0.33 but the table prints “1.29***”
- **fail** `estimates[e_t8_t6_o_1]` se_differs_from_table: se 0.33 but the table prints “1.29***”
- **fail** `estimates[e_t9_t1_v_1]` se_differs_from_table: se 0.32 but the table prints “1.26***”
- **fail** `estimates[e_t9_t1_o_1]` se_differs_from_table: se 0.32 but the table prints “1.26***”
- **fail** `estimates[e_t9_t2_v_1]` se_differs_from_table: se 0.32 but the table prints “0.68**”
- **fail** `estimates[e_t9_t2_o_1]` se_differs_from_table: se 0.33 but the table prints “0.68**”
- **fail** `estimates[e_t9_t3_v_1]` se_differs_from_table: se 0.33 but the table prints “1.40***”
- **fail** `estimates[e_t9_t3_o_1]` se_differs_from_table: se 0.33 but the table prints “1.40***”
- **fail** `estimates[e_t9_t5_v_1]` se_differs_from_table: se 0.32 but the table prints “0.82**”
- **fail** `estimates[e_t9_t5_o_1]` se_differs_from_table: se 0.33 but the table prints “0.82**”
- **fail** `estimates[e_t9_t6_v_1]` se_differs_from_table: se 0.33 but the table prints “1.75***”
- **fail** `estimates[e_t9_t6_o_1]` se_differs_from_table: se 0.33 but the table prints “1.75***”
- **fail** `estimates[e_t12_t1_v_1]` se_differs_from_table: se 3.21 but the table prints “4.97”
- **fail** `estimates[e_t12_t1_o_1]` se_differs_from_table: se 6.5 but the table prints “4.97”
- **fail** `estimates[e_t12_t2_v_1]` se_differs_from_table: se 6.0 but the table prints “25.86***”
- **fail** `estimates[e_t12_t2_o_1]` se_differs_from_table: se 7.23 but the table prints “25.86***”
- **fail** `estimates[e_t12_t3_v_1]` se_differs_from_table: se 8.8 but the table prints “22.07***”
- **fail** `estimates[e_t12_t3_o_1]` se_differs_from_table: se 6.35 but the table prints “22.07***”
- **fail** `estimates[e_t12_t4_v_1]` se_differs_from_table: se 13.45 but the table prints “3.24”
- **fail** `estimates[e_t12_t4_o_1]` se_differs_from_table: se 10.53 but the table prints “3.24”
- **fail** `estimates[e_t12_t5_v_1]` se_differs_from_table: se 3.21 but the table prints “32.11***”
- **fail** `estimates[e_t12_t5_o_1]` se_differs_from_table: se 9.92 but the table prints “32.11***”
- **fail** `estimates[e_t12_t6_v_1]` se_differs_from_table: se 3.21 but the table prints “38.01***”
- **fail** `estimates[e_t12_t6_o_1]` se_differs_from_table: se 12.81 but the table prints “38.01***”
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 675 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 135 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 134 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 134 is on the cited page but not in the quote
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
- **warn** `tasks[5].results[20].effect:n_obs` n_not_in_quote: n_obs = 126 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[5].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[6].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `tasks[6].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `tasks[6].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `tasks[6].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `tasks[6].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 766 is on the cited page but not in the quote
- **warn** `tasks[6].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `estimates[e_t2_vincent_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'With participant FEs Effect', 'row': 'Vincent AI', 'page': 9}
- **warn** `estimates[e_t2_vincent_2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'W/o participant FEs Effect', 'row': 'Vincent AI', 'page': 9}
- …

## Stability across runs (primary vs r2)

- tasks: 7 of 7 aligned (8 in r2); arms 3 of 3; outcomes 15 of 15
- estimands: 120 in both runs, 18 only here, 12 only in r2
- estimates: 55 stable, 53 with a differing field, 5 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/12, tasks 25/28, arms 168/168

Disagreements:

- `tasks[0].results[2]`: estimate e_t4_t1_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[0].results[6]`: estimate e_t5_t1_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[0].results[9]`: estimate e_t6_t1_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[0].results[12]`: estimate e_t7_t1_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[0].results[15]`: estimate e_t8_t1_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[0].results[18]`: estimate e_t9_t1_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[0].results[21]`: estimate e_t10_t1_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[0].results[24]`: estimate e_t12_t1_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[1].results[2]`: estimate e_t4_t2_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[1].results[5]`: estimate e_t5_t2_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[1].results[8]`: estimate e_t6_t2_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[1].results[11]`: estimate e_t7_t2_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[1].results[14]`: estimate e_t8_t2_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[1].results[17]`: estimate e_t9_t2_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[1].results[20]`: estimate e_t10_t2_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[1].results[23]`: estimate e_t12_t2_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[2].task_label`: the runs give 'writing' and 'problem_solving_reasoning'
- `tasks[2].results[2]`: estimate e_t4_t3_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[2].results[5]`: estimate e_t5_t3_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[2].results[8]`: estimate e_t6_t3_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[2].results[11]`: estimate e_t7_t3_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[2].results[14]`: estimate e_t8_t3_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[2].results[17]`: estimate e_t9_t3_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[2].results[20]`: estimate e_t10_t3_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[2].results[23]`: estimate e_t12_t3_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[3].results[2]`: estimate e_t4_t4_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[3].results[5]`: estimate e_t5_t4_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[3].results[8]`: estimate e_t6_t4_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[3].results[11]`: estimate e_t7_t4_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[3].results[14]`: estimate e_t8_t4_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[3].results[17]`: estimate e_t9_t4_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[3].results[20]`: estimate e_t10_t4_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[3].results[23]`: estimate e_t12_t4_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[4].results[2]`: estimate e_t4_t5_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[4].results[5]`: estimate e_t5_t5_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[4].results[8]`: estimate e_t6_t5_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[4].results[11]`: estimate e_t7_t5_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[4].results[14]`: estimate e_t8_t5_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[4].results[17]`: estimate e_t9_t5_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[4].results[20]`: estimate e_t10_t5_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[4].results[23]`: estimate e_t12_t5_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[5].task_label`: the runs give 'writing' and 'persuasion_negotiation'
- `tasks[5].results[2]`: estimate e_t4_t6_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[5].results[5]`: estimate e_t5_t6_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[5].results[8]`: estimate e_t6_t6_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[5].results[11]`: estimate e_t7_t6_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[5].results[14]`: estimate e_t8_t6_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[5].results[17]`: estimate e_t9_t6_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[5].results[20]`: estimate e_t10_t6_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[5].results[23]`: estimate e_t12_t6_o_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[6].task_label`: the runs give 'writing' and 'other'
- `tasks[6].results[8]`: estimate e_t3_acc_o1_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[6].results[12]`: estimate e_t3_anal_o1_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[6].results[15]`: estimate e_t3_org_o1_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[6].results[18]`: estimate e_t3_clar_o1_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks[6].results[21]`: estimate e_t3_prof_o1_1: run r2 gives mean_ref=None, sd_ref=None
- `tasks`: 7 tasks in the primary run, 8 in run r2
