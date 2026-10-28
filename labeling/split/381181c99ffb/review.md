# Split extraction, a trial — AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice (381181c99ffb)

Four passes run 2026-10-28 00:49 with gemini-3.1-pro-preview, prompt version e70d3eb723+fefeff93b1; 174,348 input and 144,313 output tokens, about $2.08. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | All six legal tasks pooled | The six legal tasks pooled together to estimate overall treatment effects across all tasks. | 137 law students from the University of Minnesota and the University of Michigan. | p. 8 ✓ “By pooling the data, however, we can also estimate treatment effects for AI access overall (across tasks and outcomes)” |
| T2 | Draft client email | Draft an email for a client explaining legal precedents. | 137 law students from the University of Minnesota and the University of Michigan. | p. 7 ✓ “Task One: Draft an email for a client (60-min time limit).” |
| T3 | Draft legal memo | Draft a legal memo for a partner involving complex contract interpretation. | 137 law students from the University of Minnesota and the University of Michigan. | p. 7 ✓ “Task Two: Draft a legal memo for a partner (240-min time limit).” |
| T4 | Analysis of complaint | Analyze a complaint and draft a written analysis. | 137 law students from the University of Minnesota and the University of Michigan. | p. 7 ✓ “Task Three: Analyze a complaint and draft a written analysis (120-min time limit).” |
| T5 | Draft NDA | Draft a nondisclosure agreement for a client. | 137 law students from the University of Minnesota and the University of Michigan. | p. 7 ✓ “Task Four: Draft a nondisclosure agreement (NDA) for a client (180-min time limit).” |
| T6 | Draft motion to consolidate | Draft a motion to consolidate presenting an argument in court format. | 137 law students from the University of Minnesota and the University of Michigan. | p. 7 ✓ “Task Five: Draft a motion to consolidate (150-min time limit).” |
| T7 | Draft persuasive letter | Draft a persuasive letter evaluating competing arguments. | 137 law students from the University of Minnesota and the University of Michigan. | p. 7 ✓ “Task Six: Draft a persuasive letter addressing the enforceability of a covenant not to compete (150-min time limit).” |
| T8 | Post-experiment survey | A survey completed after the tasks to assess participants' experiences with the AI tools. | 120 law students who completed the survey. | p. 9 ✓ “At the conclusion of the experiment, we also invited all participants to complete a post-experiment survey about their experiences” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6, T7, T8 | yes | no_ai_concurrent | No AI | Participants completed the tasks without any generative AI assistance. | Law students |  |  | p. 4 ✓ “For two tasks, participants received no AI assistance” |
| T1 | T1, T2, T3, T4, T5, T6, T7, T8 |  |  | Vincent AI | Participants completed the tasks with access to the mid-2024 version of Vincent AI. | Law students |  |  | p. 4 ✓ “for two, they had access to the mid-2024 version of Vincent AI, a leading tool that integrates RAG and automated prompting assistance” |
| T2 | T1, T2, T3, T4, T5, T6, T7, T8 |  |  | o1-preview | Participants completed the tasks with access to an early AI reasoning model, o1-preview. | Law students |  |  | p. 4 ✓ “and for the remaining two, they worked with an early AI reasoning model (o1-preview).” |

### Outcomes

| id | measure | unit | better | finding type | class | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|
| O1 | Overall task performance | Sum of five quality attributes | up | productivity_quality | performance | output | Evaluated by human graders based on five attributes. | p. 9 ✓ “overall performance within each task pooled across the five quality dimensions” |
| O2 | Accuracy | 1-7 scale | up | productivity_quality | performance | output | Graded by co-authors based on precision and usefulness of research. | p. 7 ✓ “Accuracy (the precision and usefulness of the research)” |
| O3 | Analysis | 1-7 scale | up | productivity_quality | performance | output | Graded by co-authors based on depth and insightfulness of reasoning. | p. 7 ✓ “Analysis (the depth and insightfulness of the reasoning)” |
| O4 | Organization | 1-7 scale | up | productivity_quality | performance | output | Graded by co-authors based on the structure of the work product. | p. 7 ✓ “Organization (the structure of the work product)” |
| O5 | Clarity | 1-7 scale | up | productivity_quality | performance | output | Graded by co-authors based on quality and persuasiveness of writing. | p. 7 ✓ “Clarity (the quality and persuasiveness of the writing)” |
| O6 | Professionalism | 1-7 scale | up | productivity_quality | performance | output | Graded by co-authors based on extent to which directions were followed. | p. 7 ✓ “Professionalism (the extent to which directions were followed)” |
| O7 | Task time spent | Percentage of allotted time | down | productivity_time | performance | worker | Self-reported time spent, normalized by the task's time limit. | p. 8 ✓ “We define efficiency as the fraction of the task’s allotted time spent completing the task” |
| O8 | Productivity | Quality score divided by share of time | up | productivity_volume | performance | worker | Sum of quality attribute scores divided by fraction of time spent. | p. 8 ✓ “task-level productivity as the sum of the five quality attribute scores divided by the fraction of allotted time spent.” |
| O9 | Hallucinations | Count | down | productivity_quality | performance | output | Count of submissions with identified hallucinations graded by co-authors. | p. 7 ✓ “whether any cited sources or assertions appear to be hallucinated, either because they do not exist or because their descriptions are entirely inaccurate.” |
| O10 | Intended future use | 1-5 scale | up | adoption_usage | subjective | worker | Self-reported on a post-experiment survey. | p. 25 ✓ “participants' intended future use of AI tools” |
| O11 | Perceived improvement in proficiency | 1-5 scale | up | secondary_outcome | subjective | worker | Self-reported on a post-experiment survey. | p. 25 ✓ “their perceived improvement in proficiency with the AI tools over the course of the experiment” |
| O12 | Enhanced overall satisfaction | 1-5 scale | up | secondary_outcome | subjective | worker | Self-reported on a post-experiment survey. | p. 25 ✓ “the extent to which the AI tools enhanced their overall satisfaction as they completed their tasks” |
| O13 | Perceived quality impact | 1-5 scale | up | secondary_outcome | subjective | worker | Self-reported on a post-experiment survey. | p. 25 ✓ “their perceptions of how the tools affected the quality of their work” |
| O14 | Perceived speed impact | 1-5 scale | up | secondary_outcome | subjective | worker | Self-reported on a post-experiment survey. | p. 25 ✓ “their perceptions of how the tools affected their speed of completion” |
| O15 | Perceived helpfulness | 1-5 scale | up | secondary_outcome | subjective | worker | Self-reported rating of helpfulness for each task. | p. 25 ✓ “average overall helpfulness ratings of the two AI tools, computed for each task using the ratings provided by participants” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 2 | In All six legal tasks pooled, Vincent AI versus No AI on Overall task performance, for full sample | p. 9 ✓ “Weighting all tasks and attributes equally, we find that both tools improve work-product quality” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 2 | In All six legal tasks pooled, o1-preview versus No AI on Overall task performance, for full sample | p. 9 ✓ “Weighting all tasks and attributes equally, we find that both tools improve work-product quality” |
| E3 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 3 | In All six legal tasks pooled, Vincent AI versus No AI on Accuracy, for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E4 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 3 | In All six legal tasks pooled, o1-preview versus No AI on Accuracy, for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E5 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 3 | In All six legal tasks pooled, Vincent AI versus No AI on Analysis, for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E6 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 3 | In All six legal tasks pooled, o1-preview versus No AI on Analysis, for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E7 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 3 | In All six legal tasks pooled, Vincent AI versus No AI on Organization, for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E8 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 3 | In All six legal tasks pooled, o1-preview versus No AI on Organization, for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E9 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 3 | In All six legal tasks pooled, Vincent AI versus No AI on Clarity, for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E10 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 3 | In All six legal tasks pooled, o1-preview versus No AI on Clarity, for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E11 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 3 | In All six legal tasks pooled, Vincent AI versus No AI on Professionalism, for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E12 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 3 | In All six legal tasks pooled, o1-preview versus No AI on Professionalism, for full sample | p. 9 ✓ “Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E13 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 1 | In Draft client email, Vincent AI versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E14 | T2 | T2 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 1 | In Draft client email, o1-preview versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E15 | T3 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 2 | In Draft legal memo, Vincent AI versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E16 | T3 | T2 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 2 | In Draft legal memo, o1-preview versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E17 | T4 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 3 | In Analysis of complaint, Vincent AI versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E18 | T4 | T2 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 3 | In Analysis of complaint, o1-preview versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E19 | T5 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 4 | In Draft NDA, Vincent AI versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E20 | T5 | T2 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 4 | In Draft NDA, o1-preview versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E21 | T6 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 5 | In Draft motion to consolidate, Vincent AI versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E22 | T6 | T2 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 5 | In Draft motion to consolidate, o1-preview versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E23 | T7 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 6 | In Draft persuasive letter, Vincent AI versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E24 | T7 | T2 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 6 | In Draft persuasive letter, o1-preview versus No AI on Overall task performance, for full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E25 | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft client email, Vincent AI versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E26 | T2 | T2 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft client email, o1-preview versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E27 | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft legal memo, Vincent AI versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E28 | T3 | T2 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft legal memo, o1-preview versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E29 | T4 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Analysis of complaint, Vincent AI versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E30 | T4 | T2 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Analysis of complaint, o1-preview versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E31 | T5 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft NDA, Vincent AI versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E32 | T5 | T2 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft NDA, o1-preview versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E33 | T6 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft motion to consolidate, Vincent AI versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E34 | T6 | T2 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft motion to consolidate, o1-preview versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E35 | T7 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft persuasive letter, Vincent AI versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E36 | T7 | T2 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 5 | In Draft persuasive letter, o1-preview versus No AI on Accuracy, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E37 | T2 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft client email, Vincent AI versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E38 | T2 | T2 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft client email, o1-preview versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E39 | T3 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft legal memo, Vincent AI versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E40 | T3 | T2 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft legal memo, o1-preview versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E41 | T4 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Analysis of complaint, Vincent AI versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E42 | T4 | T2 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Analysis of complaint, o1-preview versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E43 | T5 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft NDA, Vincent AI versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E44 | T5 | T2 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft NDA, o1-preview versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E45 | T6 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft motion to consolidate, Vincent AI versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E46 | T6 | T2 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft motion to consolidate, o1-preview versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E47 | T7 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft persuasive letter, Vincent AI versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E48 | T7 | T2 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Draft persuasive letter, o1-preview versus No AI on Analysis, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E49 | T2 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft client email, Vincent AI versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E50 | T2 | T2 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft client email, o1-preview versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E51 | T3 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft legal memo, Vincent AI versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E52 | T3 | T2 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft legal memo, o1-preview versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E53 | T4 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Analysis of complaint, Vincent AI versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E54 | T4 | T2 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Analysis of complaint, o1-preview versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E55 | T5 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft NDA, Vincent AI versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E56 | T5 | T2 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft NDA, o1-preview versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E57 | T6 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft motion to consolidate, Vincent AI versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E58 | T6 | T2 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft motion to consolidate, o1-preview versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E59 | T7 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft persuasive letter, Vincent AI versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E60 | T7 | T2 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 7 | In Draft persuasive letter, o1-preview versus No AI on Organization, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E61 | T2 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft client email, Vincent AI versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E62 | T2 | T2 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft client email, o1-preview versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E63 | T3 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft legal memo, Vincent AI versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E64 | T3 | T2 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft legal memo, o1-preview versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E65 | T4 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Analysis of complaint, Vincent AI versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E66 | T4 | T2 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Analysis of complaint, o1-preview versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E67 | T5 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft NDA, Vincent AI versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E68 | T5 | T2 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft NDA, o1-preview versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E69 | T6 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft motion to consolidate, Vincent AI versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E70 | T6 | T2 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft motion to consolidate, o1-preview versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E71 | T7 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft persuasive letter, Vincent AI versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E72 | T7 | T2 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 8 | In Draft persuasive letter, o1-preview versus No AI on Clarity, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E73 | T2 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft client email, Vincent AI versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E74 | T2 | T2 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft client email, o1-preview versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E75 | T3 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft legal memo, Vincent AI versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E76 | T3 | T2 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft legal memo, o1-preview versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E77 | T4 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Analysis of complaint, Vincent AI versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E78 | T4 | T2 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Analysis of complaint, o1-preview versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E79 | T5 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft NDA, Vincent AI versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E80 | T5 | T2 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft NDA, o1-preview versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E81 | T6 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft motion to consolidate, Vincent AI versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E82 | T6 | T2 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft motion to consolidate, o1-preview versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E83 | T7 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft persuasive letter, Vincent AI versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E84 | T7 | T2 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 9 | In Draft persuasive letter, o1-preview versus No AI on Professionalism, for full sample | p. 12 ✓ “We next examine treatment effects at the most disaggregated level—each combination of legal task and quality attribute.” |
| E85 | T2 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 8 | In Draft client email, Vincent AI versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E86 | T2 | T2 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 8 | In Draft client email, o1-preview versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E87 | T3 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 9 | In Draft legal memo, Vincent AI versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E88 | T3 | T2 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 9 | In Draft legal memo, o1-preview versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E89 | T4 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 10 | In Analysis of complaint, Vincent AI versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E90 | T4 | T2 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 10 | In Analysis of complaint, o1-preview versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E91 | T5 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 11 | In Draft NDA, Vincent AI versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E92 | T5 | T2 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 11 | In Draft NDA, o1-preview versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E93 | T6 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 12 | In Draft motion to consolidate, Vincent AI versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E94 | T6 | T2 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 12 | In Draft motion to consolidate, o1-preview versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E95 | T7 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 13 | In Draft persuasive letter, Vincent AI versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E96 | T7 | T2 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 10, Figure 13 | In Draft persuasive letter, o1-preview versus No AI on Task time spent, for full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use” |
| E97 | T2 | T1 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft client email, Vincent AI versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E98 | T2 | T2 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft client email, o1-preview versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E99 | T3 | T1 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft legal memo, Vincent AI versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E100 | T3 | T2 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft legal memo, o1-preview versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E101 | T4 | T1 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Analysis of complaint, Vincent AI versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E102 | T4 | T2 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Analysis of complaint, o1-preview versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E103 | T5 | T1 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft NDA, Vincent AI versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E104 | T5 | T2 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft NDA, o1-preview versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E105 | T6 | T1 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft motion to consolidate, Vincent AI versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E106 | T6 | T2 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft motion to consolidate, o1-preview versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E107 | T7 | T1 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft persuasive letter, Vincent AI versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E108 | T7 | T2 vs C | O8 | full sample |  | ai_vs_no_ai | itt | Table 12 | In Draft persuasive letter, o1-preview versus No AI on Productivity, for full sample | p. 18 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity” |
| E109 | T2 | T1 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft client email, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E110 | T2 | T2 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft client email, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E111 | T3 | T1 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft legal memo, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E112 | T3 | T2 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft legal memo, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E113 | T4 | T1 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Analysis of complaint, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E114 | T4 | T2 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Analysis of complaint, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E115 | T5 | T1 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft NDA, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E116 | T5 | T2 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft NDA, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E117 | T6 | T1 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft motion to consolidate, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E118 | T6 | T2 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft motion to consolidate, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E119 | T7 | T1 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft persuasive letter, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E120 | T7 | T2 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Figure 7 | In Draft persuasive letter, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E121 | T1 | T2 vs C | O8 | Interaction with First-Year GPA |  | interaction | itt | Figure 14 | In All six legal tasks pooled, o1-preview versus No AI on Productivity, for Interaction with First-Year GPA | p. 23 ✓ “Figures 14 and 16 report the relationship between GPA and average task-level productivity” |
| E122 | T1 | T2 vs C | O1 | Interaction with First-Year GPA |  | interaction | itt | Figure 15 | In All six legal tasks pooled, o1-preview versus No AI on Overall task performance, for Interaction with First-Year GPA | p. 23 ✓ “Figures 15 and 17 present the corresponding relationship for average task-level quality scores” |
| E123 | T1 | T1 vs C | O8 | Interaction with First-Year GPA |  | interaction | itt | Figure 16 | In All six legal tasks pooled, Vincent AI versus No AI on Productivity, for Interaction with First-Year GPA | p. 23 ✓ “Figures 14 and 16 report the relationship between GPA and average task-level productivity” |
| E124 | T1 | T1 vs C | O1 | Interaction with First-Year GPA |  | interaction | itt | Figure 17 | In All six legal tasks pooled, Vincent AI versus No AI on Overall task performance, for Interaction with First-Year GPA | p. 23 ✓ “Figures 15 and 17 present the corresponding relationship for average task-level quality scores” |
| E125 | T1 | T2 vs C | O1 | Interaction with Baseline Skill |  | interaction | itt | Figure 18 | In All six legal tasks pooled, o1-preview versus No AI on Overall task performance, for Interaction with Baseline Skill | p. 24 ✓ “Figures 18 and 19 illustrate this approach for o1-preview and Vincent AI, respectively.” |
| E126 | T1 | T1 vs C | O1 | Interaction with Baseline Skill |  | interaction | itt | Figure 19 | In All six legal tasks pooled, Vincent AI versus No AI on Overall task performance, for Interaction with Baseline Skill | p. 24 ✓ “Figures 18 and 19 illustrate this approach for o1-preview and Vincent AI, respectively.” |
| E127 | T8 | T1 vs T2 | O10 | full sample |  | ai_vs_ai | itt | Figure 20 | In Post-experiment survey, Vincent AI versus o1-preview on Intended future use, for full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants' experiences” |
| E128 | T8 | T1 vs T2 | O11 | full sample |  | ai_vs_ai | itt | Figure 20 | In Post-experiment survey, Vincent AI versus o1-preview on Perceived improvement in proficiency, for full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants' experiences” |
| E129 | T8 | T1 vs T2 | O12 | full sample |  | ai_vs_ai | itt | Figure 20 | In Post-experiment survey, Vincent AI versus o1-preview on Enhanced overall satisfaction, for full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants' experiences” |
| E130 | T8 | T1 vs T2 | O13 | full sample |  | ai_vs_ai | itt | Figure 20 | In Post-experiment survey, Vincent AI versus o1-preview on Perceived quality impact, for full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants' experiences” |
| E131 | T8 | T1 vs T2 | O14 | full sample |  | ai_vs_ai | itt | Figure 20 | In Post-experiment survey, Vincent AI versus o1-preview on Perceived speed impact, for full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants' experiences” |
| E132 | T2 | T1 vs T2 | O15 | full sample |  | ai_vs_ai | itt | Figure 21 | In Draft client email, Vincent AI versus o1-preview on Perceived helpfulness, for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| E133 | T3 | T1 vs T2 | O15 | full sample |  | ai_vs_ai | itt | Figure 21 | In Draft legal memo, Vincent AI versus o1-preview on Perceived helpfulness, for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| E134 | T4 | T1 vs T2 | O15 | full sample |  | ai_vs_ai | itt | Figure 21 | In Analysis of complaint, Vincent AI versus o1-preview on Perceived helpfulness, for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| E135 | T5 | T1 vs T2 | O15 | full sample |  | ai_vs_ai | itt | Figure 21 | In Draft NDA, Vincent AI versus o1-preview on Perceived helpfulness, for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| E136 | T6 | T1 vs T2 | O15 | full sample |  | ai_vs_ai | itt | Figure 21 | In Draft motion to consolidate, Vincent AI versus o1-preview on Perceived helpfulness, for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |
| E137 | T7 | T1 vs T2 | O15 | full sample |  | ai_vs_ai | itt | Figure 21 | In Draft persuasive letter, Vincent AI versus o1-preview on Perceived helpfulness, for full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task” |

## b. The exhibits as printed

### Table 1 (p. 6) — Table 1. Baseline Balance Across Task –AI Assignment Groups

Cells found on the page: 60/60 (table_cells).

|  | Group A | Group B | Group C | Participants ( N) |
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

*Notes:* Notes. This table reports baseline participant characteristics for Groups A, B, and C. Groups differ only in how the six legal tasks are paired with AI conditions; all participants complete tasks under all three conditions (No AI, o1-preview, and Vincent AI). Reported means and proportions therefore re ﬂect participant-level characteristics rather than differential exposure to AI conditions. Standard deviations are shown in parentheses for continuous variables. “Missing (%)” reports the share of participants within each group with missing data for the corresponding variable; ﬁrst-year GPA is unavailable for LL.M. students, so missing GPA values reﬂect program enrollment rather than attrition or nonresponse. P-values are from F-tests of equality of means for continuous variables and chi-square tests of independence for categorical variables. N denotes the number of participants in each group.

### Table 2 (p. 9) — Table 2. Treatment Effects on Overall Performance Pooled Across Tasks and Attributes

Cells found on the page: 12/12 (table_cells).

|  | No AI Mean (SD) | N | AI tool | W/o participant FEs Effect | W/o participant FEs SE | With participant FEs Effect | With participant FEs SE |
|---|---|---|---|---|---|---|---|
|  | 4.14 | 3,834 | Vincent AI | 0.26*** | (0.10) | 0.27*** | (0.10) |
|  | (1.60) |  | o1-preview | 0.52*** | (0.09) | 0.53*** | (0.09) |

*Notes:* Notes. Effects are shown as absolute changes in the mean quality score (on the 1–7 scale) relative to the No AI condition. Outcomes are pooled across all six tasks and all ﬁve quality attributes, weighting each task –attribute observation equally. Standard errors are clustered at the participant level. N denotes the number of participant –task–attribute observations contributing to the fully pooled regression. *** p < 0.01,** p < 0.05, * p < 0.1.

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

*Notes:* Notes. Effects are shown as absolute changes in the mean attribute score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single quality attribute, pooling outcomes across all six tasks and weighting tasks equally. Standard errors are clustered at the participant level.N denotes the number of participant–task observations contributing to the attribute-speci ﬁc regression; N varies slightly across rows because some participants are missing scores for particular attributes on one or more tasks. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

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
| Draft NDA | 5.28 | 635 | Vincent AI | 0.01 | (0.16) | /C0 0.43 | (0.30) |
|  | (0.88) |  | o1-preview | /C0 0.22 | (0.17) | /C0 0.08 | (0.29) |
| Draft motion to consolidate | 3.50 | 634 | Vincent AI | 0.42* | (0.25) | 0.28* | (0.16) |
|  | (1.30) |  | o1-preview | 1.01*** | (0.22) | 0.41 | (0.27) |
| Draft persuasive letter | 3.91 | 630 | Vincent AI | 0.35 | (0.34) | 0.28* | (0.16) |
|  | (1.86) |  | o1-preview | 0.82*** | (0.31) | 1.28*** | (0.30) |

*Notes:* Notes. Effects are shown as absolute changes in the mean quality score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task, pooling outcomes across all ﬁve quality attributes and weighting attributes equally. Standard errors are clustered at the participant level. N denotes the number of participant–attribute observations contributing to the task-speciﬁc regression. These estimates are not adjusted for multiple hypothesis testing. ***p < 0.01,**p < 0.05, * p < 0.1.

### Table 5 (p. 14) — Table 5. Treatment Effects on Task-Level Accuracy

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 3.25 | 135 | Vincent AI | /C0 0.05 | (0.15) | /C0 1.6% |
|  | (1.71) |  | o1-preview | /C0 0.21 | (0.29) | /C0 6.3% |
| Draft legal memo | 3.02 | 125 | Vincent AI | 0.09 | (0.32) | +3.0% |
|  | (1.20) |  | o1-preview | /C0 0.67** | (0.33) | /C0 22.1% |
| Analysis of complaint | 5.10 | 127 | Vincent AI | 0.95*** | (0.33) | +18.6% |
|  | (1.26) |  | o1-preview | 0.98*** | (0.33) | +19.2% |
| Draft NDA | 5.70 | 127 | Vincent AI | /C0 0.60* | (0.33) | /C0 10.6% |
|  | (0.80) |  | o1-preview | /C0 0.05 | (0.32) | /C0 0.9% |
| Draft motion to consolidate | 3.78 | 127 | Vincent AI | /C0 0.05 | (0.15) | /C0 1.4% |
|  | (1.33) |  | o1-preview | /C0 0.27 | (0.30) | /C0 7.2% |
| Draft persuasive letter | 3.44 | 126 | Vincent AI | /C0 0.05 | (0.15) | /C0 1.5% |
|  | (1.89) |  | o1-preview | 0.85*** | (0.29) | +24.6% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Accuracy score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Accuracy observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 6 (p. 15) — Table 6. Treatment Effects on Task-Level Analysis

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 3.64 | 135 | Vincent AI | 0.04 | (0.32) | +1.1% |
|  | (1.62) |  | o1-preview | /C0 0.02 | (0.32) | /C0 0.5% |
| Draft legal memo | 3.16 | 125 | Vincent AI | 0.16 | (0.32) | +5.0% |
|  | (1.13) |  | o1-preview | /C0 0.24 | (0.33) | /C0 7.7% |
| Analysis of complaint | 4.62 | 127 | Vincent AI | 1.02*** | (0.33) | +22.0% |
|  | (1.39) |  | o1-preview | 0.97*** | (0.33) | +20.9% |
| Draft NDA | 4.93 | 127 | Vincent AI | /C0 0.66** | (0.33) | /C0 13.3% |
|  | (0.91) |  | o1-preview | /C0 0.02 | (0.32) | /C0 0.3% |
| Draft motion to consolidate | 3.42 | 127 | Vincent AI | 0.16 | (0.32) | +4.8% |
|  | (1.29) |  | o1-preview | 0.16 | (0.33) | +4.7% |
| Draft persuasive letter | 3.46 | 126 | Vincent AI | 0.35 | (0.33) | +10.2% |
|  | (1.85) |  | o1-preview | 1.38*** | (0.33) | +39.8% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Analysis score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Analysis observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 7 (p. 15) — Table 7. Treatment Effects on Task-Level Organization

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 4.05 | 135 | Vincent AI | 0.08 | (0.32) | +2.1% |
|  | (1.60) |  | o1-preview | 0.49 | (0.32) | +12.1% |
| Draft legal memo | 4.14 | 125 | Vincent AI | /C0 0.07 | (0.32) | /C0 1.8% |
|  | (1.57) |  | o1-preview | 0.19 | (0.33) | +4.6% |
| Analysis of complaint | 4.80 | 127 | Vincent AI | 1.16*** | (0.33) | +24.2% |
|  | (1.26) |  | o1-preview | 1.05*** | (0.33) | +21.8% |
| Draft NDA | 5.05 | 127 | Vincent AI | /C0 0.49 | (0.33) | /C0 9.7% |
|  | (0.79) |  | o1-preview | /C0 0.11 | (0.32) | /C0 2.2% |
| Draft motion to consolidate | 3.47 | 127 | Vincent AI | 0.63* | (0.32) | +18.2% |
|  | (1.39) |  | o1-preview | 0.81** | (0.33) | +23.3% |
| Draft persuasive letter | 4.00 | 126 | Vincent AI | 0.18 | (0.33) | +4.5% |
|  | (1.99) |  | o1-preview | 1.51*** | (0.33) | +37.9% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Organization score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Organization observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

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
| Draft NDA | 5.14 | 127 | Vincent AI | /C0 0.46 | (0.33) | /C0 8.9% |
|  | (0.77) |  | o1-preview | /C0 0.07 | (0.32) | /C0 1.4% |
| Draft motion to consolidate | 3.42 | 126 | Vincent AI | 0.33 | (0.32) | +9.5% |
|  | (0.84) |  | o1-preview | 0.16 | (0.33) | +4.5% |
| Draft persuasive letter | 4.44 | 126 | Vincent AI | 0.88*** | (0.33) | +19.8% |
|  | (1.41) |  | o1-preview | 1.29*** | (0.33) | +29.0% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Clarity score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Clarity observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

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
| Draft NDA | 5.58 | 127 | Vincent AI | /C0 0.33 | (0.33) | /C0 6.0% |
|  | (0.91) |  | o1-preview | /C0 0.18 | (0.32) | /C0 3.2% |
| Draft motion to consolidate | 3.40 | 127 | Vincent AI | 0.35 | (0.32) | +10.2% |
|  | (1.57) |  | o1-preview | 0.82** | (0.33) | +24.2% |
| Draft persuasive letter | 4.23 | 126 | Vincent AI | 0.40 | (0.33) | +9.5% |
|  | (1.97) |  | o1-preview | 1.75*** | (0.33) | +41.3% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Professionalism observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 10 (p. 18) — Table 10. Treatment Effects on Task Time Spent (Share of Allotted Time)

Cells found on the page: 60/60 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect | SE | % change |
|---|---|---|---|---|---|---|
| Draft client email | 0.84 | 134 | Vincent AI | /C0 0.17*** | (0.03) | /C0 20.2% |
|  | (0.16) |  | o1-preview | /C0 0.05 | (0.06) | /C0 6.4% |
| Draft legal memo | 0.76 | 124 | Vincent AI | /C0 0.18*** | (0.05) | /C0 23.5% |
|  | (0.19) |  | o1-preview | /C0 0.20*** | (0.06) | /C0 25.7% |
| Analysis of complaint | 0.89 | 126 | Vincent AI | /C0 0.25*** | (0.05) | /C0 27.6% |
|  | (0.14) |  | o1-preview | /C0 0.22*** | (0.05) | /C0 25.1% |
| Draft NDA | 0.54 | 127 | Vincent AI | /C0 0.06 | (0.06) | /C0 11.9% |
|  | (0.25) |  | o1-preview | /C0 0.02 | (0.05) | /C0 3.9% |
| Draft motion to consolidate | 0.64 | 127 | Vincent AI | /C0 0.17*** | (0.03) | /C0 26.5% |
|  | (0.27) |  | o1-preview | /C0 0.21*** | (0.05) | /C0 33.0% |
| Draft persuasive letter | 0.74 | 126 | Vincent AI | /C0 0.17*** | (0.03) | /C0 22.9% |
|  | (0.24) |  | o1-preview | /C0 0.16*** | (0.05) | /C0 22.1% |

*Notes:* Notes. Effects are shown as absolute changes in the fraction of the task’s allotted time that the participant spent relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing time-spent observations for the corresponding task. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 11 (p. 22) — Table 11. Average Time Spent Completing Tasks With and Without GPT-4 (Choi et al., 2024)

Cells found on the page: 20/20 (table_cells).

| Task | No GPT-4 (Std. Dev.) | With GPT-4 (Std. Dev.) | Difference (95%CI) | % Diff. | p value |
|---|---|---|---|---|---|
| Complaint Drafting | 160.69 (72.38) | 122.00 (66.80) | /C0 38.77 ( /C0 64.00, /C0 13.36) | 24.1 | 0.0018 |
| Contract Drafting | 69.72 (32.00) | 47.59 (31.09) | /C0 22.40 ( /C0 33.71, /C0 10.91) | 32.1 | 0.0000 |
| Employee Handbook | 37.24 (9.55) | 29.41 (13.42) | /C0 7.84 ( /C0 12.03, /C0 3.74) | 21.1 | 0.0000 |
| Client Memo | 244.41 (58.03) | 215.69 (72.96) | /C0 28.75 ( /C0 52.59, /C0 5.05) | 11.8 | 0.0152 |

*Notes:* Notes. This table reproduces results reported in Choi et al. (2024) showing the average time their participants spent completing several legal tasks (in minutes) with and without access to GPT-4. See Choi et al. (2024) for details on the experimental design and estimation strategy.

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

*Notes:* Notes. Effects are shown as absolute changes in task productivity, deﬁned as the sum of the ﬁve quality attribute scores divided by the fraction of the task’s allotted time that the participant spent, relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing valid quality and time-spent observations for the corresponding task. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Figure 1 (p. 11) — Figure 1. Total Score Distributions, Draft Client Email.

Kernel-smoothed distributions of total scores for Draft Client Email by AI condition.

### Figure 2 (p. 12) — Figure 2. Total Score Distributions, Draft Legal Memo.

Kernel-smoothed distributions of total scores for Draft Legal Memo by AI condition.

### Figure 3 (p. 12) — Figure 3. Total Score Distributions, Analysis of Complaint.

Kernel-smoothed distributions of total scores for Analysis of Complaint by AI condition.

### Figure 4 (p. 13) — Figure 4. Total Score Distributions, Draft NDA.

Kernel-smoothed distributions of total scores for Draft NDA by AI condition.

### Figure 5 (p. 13) — Figure 5. Total Score Distributions, Draft Motion to Consolidate.

Kernel-smoothed distributions of total scores for Draft Motion to Consolidate by AI condition.

### Figure 6 (p. 14) — Figure 6. Total Score Distributions, Draft Persuasive Letter.

Kernel-smoothed distributions of total scores for Draft Persuasive Letter by AI condition.

### Figure 7 (p. 17) — Figure 7. Hallucinations.

Bar chart reporting the number of submissions by task and AI condition in which at least one hallucination was identiﬁed.

### Figure 8 (p. 19) — Figure 8. Time Spent Distributions, Draft Client Email.

Kernel-smoothed distributions of time spent on the Draft Client Email task by AI condition.

### Figure 9 (p. 19) — Figure 9. Time Spent Distributions, Draft Legal Memo.

Kernel-smoothed distributions of time spent on the Draft Legal Memo task by AI condition.

### Figure 10 (p. 20) — Figure 10. Time Spent Distributions, Analysis of Complaint.

Kernel-smoothed distributions of time spent on the Analysis of Complaint task by AI condition.

### Figure 11 (p. 20) — Figure 11. Time Spent Distributions, Draft NDA.

Kernel-smoothed distributions of time spent on the Draft NDA task by AI condition.

### Figure 12 (p. 21) — Figure 12. Time Spent Distributions, Draft Motion to Consolidate.

Kernel-smoothed distributions of time spent on the Draft Motion to Consolidate task by AI condition.

### Figure 13 (p. 21) — Figure 13. Time Spent Distributions, Draft Persuasive Letter.

Kernel-smoothed distributions of time spent on the Draft Persuasive Letter task by AI condition.

### Figure 14 (p. 23) — Figure 14. Productivity and First-Year Law School GPA, o1-preview.

Scatterplot of productivity against first-year GPA for o1-preview vs No AI.

### Figure 15 (p. 24) — Figure 15. Total Score and First-Year Law School GPA, o1-preview.

Scatterplot of total score against first-year GPA for o1-preview vs No AI.

### Figure 16 (p. 25) — Figure 16. Productivity and First-Year Law School GPA, Vincent AI.

Scatterplot of productivity against first-year GPA for Vincent AI vs No AI.

### Figure 17 (p. 26) — Figure 17. Total Score and First-Year Law School GPA, Vincent AI.

Scatterplot of total score against first-year GPA for Vincent AI vs No AI.

### Figure 18 (p. 27) — Figure 18. Change in Standardized Performance Relative to No-AI Benchmark, o1-preview.

Scatterplot showing average standardized performance on tasks completed without AI against the change in performance when using o1-preview.

### Figure 19 (p. 28) — Figure 19. Change in Standardized Performance Relative to No-AI Benchmark, Vincent AI.

Scatterplot showing average standardized performance on tasks completed without AI against the change in performance when using Vincent AI.

### Figure 20 (p. 29) — Figure 20. Self-Reported Experiences with o1-preview and Vincent AI.

Bar chart reporting mean participant ratings on post-experiment survey questions assessing perceived quality impact, speed impact, etc. for o1-preview and Vincent AI.

### Figure 21 (p. 29) — Figure 21. Perceived Helpfulness by Task and AI Tool.

Bar chart reporting mean participant ratings of the perceived helpfulness of o1-preview and Vincent AI for each of the six assigned tasks.

### Numbers stated in the text

- p. 4 ✓ “Our study evaluates the performance of 137 law students from the University of Minnesota and the University of Michigan on various legal tasks with or without access to AI tools.” — Total sample size
- p. 4 ✓ “For two tasks, participants received no AI assistance; for two, they had access to the mid-2024 version of Vincent AI, a leading tool that integrates RAG and automated prompting assistance; and for the remaining two, they worked with an early AI reasoning model (o1-preview).” — Number of tasks per arm
- p. 4 ✓ “On the other hand, Vincent AI-supported work appears to contain fewer “hallucinated” citations to nonexistent source materials (3 total) than work produced using o1-preview (11 total).” — Hallucinations by arm
- p. 6 ✓ “More than 250 students expressed interest in participating.” — Recruitment pool
- p. 7 ✓ “Of these students, 153 formally enrolled in the study, 125 students completed all tasks, and 137 completed at least one task.” — Final sample sizes and attrition
- p. 9 ✓ “We collected responses from 120 participants.” — Survey sample size
- p. 9 ✓ “Weighting all tasks and attributes equally, we ﬁnd that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” — Overall quality improvement point estimate bounds
- p. 9 ✓ “Relative to control-group standard deviations, access to Vincent AI improves quality by roughly 0.15 to 0.20 standard deviations, while o1-preview produces gains of approximately 0.30 to 0.35 standard deviations.” — Overall quality improvement standardized effects
- p. 9 ✓ “For example, in Table 9 ,w e ﬁnd evidence that o1-preview improves Professionalism on the analyzing a complaint task by nearly a full standard deviation (0.92 SD improvement), an effect size consistent with moving a lawyer from the 50th percentile to roughly the mid-80s to high-80s in terms of quality (a striking improvement in practical terms and entirely separate from accompanying speed gains).” — Example of largest specific attribute effect
- p. 17 ✓ “Indeed, we identiﬁed fewer hallucinations in tasks completed with Vincent AI (3 total) than in those completed without any AI assistance at all (4 total).” — Hallucinations for Vincent AI and No AI
- p. 17 ✓ “By contrast, tasks completed with o1-preview exhibit a substantially higher absolute number of hallucinations (11 total).” — Hallucinations for o1-preview
- p. 18 ✓ “Under the participant ﬁxed-effects speci ﬁcation, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on ﬁve of the six tasks we evaluate, with the lone exception of Draft NDA, where neither tool appears to meaningfully affect time spent.” — Speed improvements
- p. 22 ✓ “Although the overall number of hallucinated citations was very small (18 across all treatment groups on a total of 768 tasks), the pattern of inaccuracies was clear.” — Total hallucinations and task denominator

## c. The estimates mapped to the estimands

### E1 — In All six legal tasks pooled, Vincent AI versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 2, col With participant FEs Effect, row Vincent AI | Participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.27*** | 0.27 | mean_difference | points | 0.1 |  |  | *** |  | participant level | p. 9 ✗ “0.27*** (0.10)” |  |

*Why est_1 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E2 — In All six legal tasks pooled, o1-preview versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 2, col With participant FEs Effect, row o1-preview | Participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.53*** | 0.53 | mean_difference | points | 0.09 |  |  | *** |  | participant level | p. 9 ✗ “0.53*** (0.09)” |  |

*Why est_2 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E3 — In All six legal tasks pooled, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 3, col With participant FEs Effect, row Accuracy \| Vincent AI | Participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.03 | 0.03 | mean_difference | points | 0.11 |  |  |  |  | participant level | p. 10 ✗ “0.03 (0.11)” |  |

*Why est_3 is the main estimate:* Fixed-effects estimates isolate the impact of AI assistance on legal work quality.

### E4 — In All six legal tasks pooled, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 3, col With participant FEs Effect, row Accuracy \| o1-preview | Participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.10 | 0.1 | mean_difference | points | 0.12 |  |  |  |  | participant level | p. 10 ✗ “0.10 (0.12)” |  |

*Why est_4 is the main estimate:* Fixed-effects estimates isolate the impact of AI assistance on legal work quality.

### E5 — In All six legal tasks pooled, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 3, col With participant FEs Effect, row Analysis \| Vincent AI | Participant fixed effects |  | 3.87 | 1.53 |  |  |  | 767 | 0.17 | 0.17 | mean_difference | points | 0.11 |  |  |  |  | participant level | p. 10 ✗ “0.17 (0.11)” |  |

*Why est_5 is the main estimate:* Fixed-effects estimates isolate the impact of AI assistance on legal work quality.

### E6 — In All six legal tasks pooled, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 3, col With participant FEs Effect, row Analysis \| o1-preview | Participant fixed effects |  | 3.87 | 1.53 |  |  |  | 767 | 0.36 *** | 0.36 | mean_difference | points | 0.11 |  |  | *** |  | participant level | p. 10 ✗ “0.36 ***” |  |

*Why est_6 is the main estimate:* Fixed-effects estimates isolate the impact of AI assistance on legal work quality.

### E7 — In All six legal tasks pooled, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 3, col With participant FEs Effect, row Organization \| Vincent AI | Participant fixed effects |  | 4.25 | 1.55 |  |  |  | 767 | 0.25 * | 0.25 | mean_difference | points | 0.13 |  |  | * |  | participant level | p. 10 ✗ “0.25 * (0.13)” |  |

*Why est_7 is the main estimate:* Fixed-effects estimates isolate the impact of AI assistance on legal work quality.

### E8 — In All six legal tasks pooled, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 3, col With participant FEs Effect, row Organization \| o1-preview | Participant fixed effects |  | 4.25 | 1.55 |  |  |  | 767 | 0.63 *** | 0.63 | mean_difference | points | 0.12 |  |  | *** |  | participant level | p. 10 ✗ “0.63 ***” |  |

*Why est_8 is the main estimate:* Fixed-effects estimates isolate the impact of AI assistance on legal work quality.

### E9 — In All six legal tasks pooled, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 3, col With participant FEs Effect, row Clarity \| Vincent AI | Participant fixed effects |  | 4.24 | 1.37 |  |  |  | 766 | 0.47 *** | 0.47 | mean_difference | points | 0.1 |  |  | *** |  | participant level | p. 10 ✗ “0.47 ***” |  |

*Why est_9 is the main estimate:* Fixed-effects estimates isolate the impact of AI assistance on legal work quality.

### E10 — In All six legal tasks pooled, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 3, col With participant FEs Effect, row Clarity \| o1-preview | Participant fixed effects |  | 4.24 | 1.37 |  |  |  | 766 | 0.61 *** | 0.61 | mean_difference | points | 0.1 |  |  | *** |  | participant level | p. 10 ✗ “0.61 ***” |  |

*Why est_10 is the main estimate:* Fixed-effects estimates isolate the impact of AI assistance on legal work quality.

### E11 — In All six legal tasks pooled, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 3, col With participant FEs Effect, row Professionalism \| Vincent AI | Participant fixed effects |  | 4.32 | 1.76 |  |  |  | 767 | 0.43 *** | 0.43 | mean_difference | points | 0.14 |  |  | *** |  | participant level | p. 10 ✗ “0.43 ***” |  |

*Why est_11 is the main estimate:* Fixed-effects estimates isolate the impact of AI assistance on legal work quality.

### E12 — In All six legal tasks pooled, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 3, col With participant FEs Effect, row Professionalism \| o1-preview | Participant fixed effects |  | 4.32 | 1.76 |  |  |  | 767 | 0.95 *** | 0.95 | mean_difference | points | 0.13 |  |  | *** |  | participant level | p. 10 ✗ “0.95 ***” |  |

*Why est_12 is the main estimate:* Fixed-effects estimates isolate the impact of AI assistance on legal work quality.

### E13 — In Draft client email, Vincent AI versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 4, col With participant FEs Effect, row Draft client email \| Vincent AI | Participant fixed effects |  | 3.86 | 1.7 |  |  |  | 675 | 0.28* | 0.28 | mean_difference | points | 0.16 |  |  | * |  | participant level | p. 11 ✗ “0.28* (0.16)” |  |

*Why est_13 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E14 — In Draft client email, o1-preview versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 4, col With participant FEs Effect, row Draft client email \| o1-preview | Participant fixed effects |  | 3.86 | 1.7 |  |  |  | 675 | 0.56* | 0.56 | mean_difference | points | 0.29 |  |  | * |  | participant level | p. 11 ✗ “0.56* (0.29)” |  |

*Why est_14 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E15 — In Draft legal memo, Vincent AI versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 4, col With participant FEs Effect, row Draft legal memo \| Vincent AI | Participant fixed effects |  | 3.46 | 1.41 |  |  |  | 625 | 0.23 | 0.23 | mean_difference | points | 0.23 |  |  |  |  | participant level | p. 11 ✗ “0.23 (0.23)” |  |

*Why est_15 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E16 — In Draft legal memo, o1-preview versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 4, col With participant FEs Effect, row Draft legal memo \| o1-preview | Participant fixed effects |  | 3.46 | 1.41 |  |  |  | 625 | 0.10 | 0.1 | mean_difference | points | 0.28 |  |  |  |  | participant level | p. 11 ✗ “0.10 (0.28)” |  |

*Why est_16 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E17 — In Analysis of complaint, Vincent AI versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 4, col With participant FEs Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects |  | 4.88 | 1.32 |  |  |  | 635 | 1.00*** | 1.0 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 11 ✗ “1.00*** (0.33)” |  |

*Why est_17 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E18 — In Analysis of complaint, o1-preview versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 4, col With participant FEs Effect, row Analysis of complaint \| o1-preview | Participant fixed effects |  | 4.88 | 1.32 |  |  |  | 635 | 0.94*** | 0.94 | mean_difference | points | 0.3 |  |  | *** |  | participant level | p. 11 ✗ “0.94*** (0.30)” |  |

*Why est_18 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E19 — In Draft NDA, Vincent AI versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 4, col With participant FEs Effect, row Draft NDA \| Vincent AI | Participant fixed effects |  | 5.28 | 0.88 |  |  |  | 635 | /C0 0.43 | -0.43 | mean_difference | points | 0.3 |  |  |  |  | participant level | p. 11 ✗ “/C0 0.43 (0.30)” |  |

*Why est_19 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E20 — In Draft NDA, o1-preview versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 4, col With participant FEs Effect, row Draft NDA \| o1-preview | Participant fixed effects |  | 5.28 | 0.88 |  |  |  | 635 | /C0 0.08 | -0.08 | mean_difference | points | 0.29 |  |  |  |  | participant level | p. 11 ✗ “/C0 0.08 (0.29)” |  |

*Why est_20 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E21 — In Draft motion to consolidate, Vincent AI versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 4, col With participant FEs Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects |  | 3.5 | 1.3 |  |  |  | 634 | 0.28* | 0.28 | mean_difference | points | 0.16 |  |  | * |  | participant level | p. 11 ✗ “0.28* (0.16)” |  |

*Why est_21 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E22 — In Draft motion to consolidate, o1-preview versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 4, col With participant FEs Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects |  | 3.5 | 1.3 |  |  |  | 634 | 0.41 | 0.41 | mean_difference | points | 0.27 |  |  |  |  | participant level | p. 11 ✗ “0.41 (0.27)” |  |

*Why est_22 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E23 — In Draft persuasive letter, Vincent AI versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 4, col With participant FEs Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects |  | 3.91 | 1.86 |  |  |  | 630 | 0.28* | 0.28 | mean_difference | points | 0.16 |  |  | * |  | participant level | p. 11 ✗ “0.28* (0.16)” |  |

*Why est_23 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E24 — In Draft persuasive letter, o1-preview versus No AI on Overall task performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 4, col With participant FEs Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects |  | 3.91 | 1.86 |  |  |  | 630 | 1.28*** | 1.28 | mean_difference | points | 0.3 |  |  | *** |  | participant level | p. 11 ✗ “1.28*** (0.30)” |  |

*Why est_24 is the main estimate:* The authors state they rely on fixed-effects estimates to isolate the causal effect.

### E25 — In Draft client email, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 5, col Effect, row Draft client email \| Vincent AI | Participant fixed effects | 135 | 3.25 | 1.71 |  |  |  |  | /C0 0.05 | -0.05 | mean_difference | points | 0.15 |  |  |  |  | participant level | p. 14 ✗ “/C0 0.05 (0.15)” |  |

*Why est_25 is the main estimate:* Table reports participant fixed effects.

### E26 — In Draft client email, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 5, col Effect, row Draft client email \| o1-preview | Participant fixed effects | 135 | 3.25 | 1.71 |  |  |  |  | /C0 0.21 | -0.21 | mean_difference | points | 0.29 |  |  |  |  | participant level | p. 14 ✗ “/C0 0.21 (0.29)” |  |

*Why est_26 is the main estimate:* Table reports participant fixed effects.

### E27 — In Draft legal memo, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 5, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects | 125 | 3.02 | 1.2 |  |  |  |  | 0.09 | 0.09 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 14 ✗ “0.09 (0.32)” |  |

*Why est_27 is the main estimate:* Table reports participant fixed effects.

### E28 — In Draft legal memo, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 5, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects | 125 | 3.02 | 1.2 |  |  |  |  | /C0 0.67** | -0.67 | mean_difference | points | 0.33 |  |  | ** |  | participant level | p. 14 ✗ “/C0 0.67** (0.33)” |  |

*Why est_28 is the main estimate:* Table reports participant fixed effects.

### E29 — In Analysis of complaint, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 5, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects | 127 | 5.1 | 1.26 |  |  |  |  | 0.95*** | 0.95 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 14 ✗ “0.95*** (0.33)” |  |

*Why est_29 is the main estimate:* Table reports participant fixed effects.

### E30 — In Analysis of complaint, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 5, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects | 127 | 5.1 | 1.26 |  |  |  |  | 0.98*** | 0.98 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 14 ✗ “0.98*** (0.33)” |  |

*Why est_30 is the main estimate:* Table reports participant fixed effects.

### E31 — In Draft NDA, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table 5, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects | 127 | 5.7 | 0.8 |  |  |  |  | /C0 0.60* | -0.6 | mean_difference | points | 0.33 |  |  | * |  | participant level | p. 14 ✗ “/C0 0.60* (0.33)” |  |

*Why est_31 is the main estimate:* Table reports participant fixed effects.

### E32 — In Draft NDA, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table 5, col Effect, row Draft NDA \| o1-preview | Participant fixed effects | 127 | 5.7 | 0.8 |  |  |  |  | /C0 0.05 | -0.05 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 14 ✗ “/C0 0.05 (0.32)” |  |

*Why est_32 is the main estimate:* Table reports participant fixed effects.

### E33 — In Draft motion to consolidate, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table 5, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects | 127 | 3.78 | 1.33 |  |  |  |  | /C0 0.05 | -0.05 | mean_difference | points | 0.15 |  |  |  |  | participant level | p. 14 ✗ “/C0 0.05 (0.15)” |  |

*Why est_33 is the main estimate:* Table reports participant fixed effects.

### E34 — In Draft motion to consolidate, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table 5, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects | 127 | 3.78 | 1.33 |  |  |  |  | /C0 0.27 | -0.27 | mean_difference | points | 0.3 |  |  |  |  | participant level | p. 14 ✗ “/C0 0.27 (0.30)” |  |

*Why est_34 is the main estimate:* Table reports participant fixed effects.

### E35 — In Draft persuasive letter, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table 5, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects | 126 | 3.44 | 1.89 |  |  |  |  | /C0 0.05 | -0.05 | mean_difference | points | 0.15 |  |  |  |  | participant level | p. 14 ✗ “/C0 0.05 (0.15)” |  |

*Why est_35 is the main estimate:* Table reports participant fixed effects.

### E36 — In Draft persuasive letter, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 5, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects | 126 | 3.44 | 1.89 |  |  |  |  | 0.85*** | 0.85 | mean_difference | points | 0.29 |  |  | *** |  | participant level | p. 14 ✗ “0.85*** (0.29)” |  |

*Why est_36 is the main estimate:* Table reports participant fixed effects.

### E37 — In Draft client email, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 6, col Effect, row Draft client email \| Vincent AI | Participant fixed effects | 135 | 3.64 | 1.62 |  |  |  |  | 0.04 | 0.04 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✗ “0.04 (0.32)” |  |

*Why est_37 is the main estimate:* Table reports participant fixed effects.

### E38 — In Draft client email, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table 6, col Effect, row Draft client email \| o1-preview | Participant fixed effects | 135 | 3.64 | 1.62 |  |  |  |  | /C0 0.02 | -0.02 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✗ “/C0 0.02 (0.32)” |  |

*Why est_38 is the main estimate:* Table reports participant fixed effects.

### E39 — In Draft legal memo, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table 6, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects | 125 | 3.16 | 1.13 |  |  |  |  | 0.16 | 0.16 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✗ “0.16 (0.32)” |  |

*Why est_39 is the main estimate:* Table reports participant fixed effects.

### E40 — In Draft legal memo, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table 6, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects | 125 | 3.16 | 1.13 |  |  |  |  | /C0 0.24 | -0.24 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✗ “/C0 0.24 (0.33)” |  |

*Why est_40 is the main estimate:* Table reports participant fixed effects.

### E41 — In Analysis of complaint, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table 6, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects | 127 | 4.62 | 1.39 |  |  |  |  | 1.02*** | 1.02 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 15 ✗ “1.02*** (0.33)” |  |

*Why est_41 is the main estimate:* Table reports participant fixed effects.

### E42 — In Analysis of complaint, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Table 6, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects | 127 | 4.62 | 1.39 |  |  |  |  | 0.97*** | 0.97 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 15 ✗ “0.97*** (0.33)” |  |

*Why est_42 is the main estimate:* Table reports participant fixed effects.

### E43 — In Draft NDA, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table 6, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects | 127 | 4.93 | 0.91 |  |  |  |  | /C0 0.66** | -0.66 | mean_difference | points | 0.33 |  |  | ** |  | participant level | p. 15 ✗ “/C0 0.66** (0.33)” |  |

*Why est_43 is the main estimate:* Table reports participant fixed effects.

### E44 — In Draft NDA, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | Table 6, col Effect, row Draft NDA \| o1-preview | Participant fixed effects | 127 | 4.93 | 0.91 |  |  |  |  | /C0 0.02 | -0.02 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✗ “/C0 0.02 (0.32)” |  |

*Why est_44 is the main estimate:* Table reports participant fixed effects.

### E45 — In Draft motion to consolidate, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | Table 6, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects | 127 | 3.42 | 1.29 |  |  |  |  | 0.16 | 0.16 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✗ “0.16 (0.32)” |  |

*Why est_45 is the main estimate:* Table reports participant fixed effects.

### E46 — In Draft motion to consolidate, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | Table 6, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects | 127 | 3.42 | 1.29 |  |  |  |  | 0.16 | 0.16 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✗ “0.16 (0.33)” |  |

*Why est_46 is the main estimate:* Table reports participant fixed effects.

### E47 — In Draft persuasive letter, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47 | main | Table 6, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects | 126 | 3.46 | 1.85 |  |  |  |  | 0.35 | 0.35 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✗ “0.35 (0.33)” |  |

*Why est_47 is the main estimate:* Table reports participant fixed effects.

### E48 — In Draft persuasive letter, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48 | main | Table 6, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects | 126 | 3.46 | 1.85 |  |  |  |  | 1.38*** | 1.38 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 15 ✗ “1.38*** (0.33)” |  |

*Why est_48 is the main estimate:* Table reports participant fixed effects.

### E49 — In Draft client email, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | Table 7, col Effect, row Draft client email \| Vincent AI | Participant fixed effects | 135 | 4.05 | 1.6 |  |  |  |  | 0.08 | 0.08 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✗ “0.08 (0.32)” |  |

*Why est_49 is the main estimate:* Table reports participant fixed effects.

### E50 — In Draft client email, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50 | main | Table 7, col Effect, row Draft client email \| o1-preview | Participant fixed effects | 135 | 4.05 | 1.6 |  |  |  |  | 0.49 | 0.49 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✗ “0.49 (0.32)” |  |

*Why est_50 is the main estimate:* Table reports participant fixed effects.

### E51 — In Draft legal memo, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51 | main | Table 7, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects | 125 | 4.14 | 1.57 |  |  |  |  | /C0 0.07 | -0.07 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✗ “/C0 0.07 (0.32)” |  |

*Why est_51 is the main estimate:* Table reports participant fixed effects.

### E52 — In Draft legal memo, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52 | main | Table 7, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects | 125 | 4.14 | 1.57 |  |  |  |  | 0.19 | 0.19 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✗ “0.19 (0.33)” |  |

*Why est_52 is the main estimate:* Table reports participant fixed effects.

### E53 — In Analysis of complaint, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53 | main | Table 7, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects | 127 | 4.8 | 1.26 |  |  |  |  | 1.16*** | 1.16 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 15 ✗ “1.16*** (0.33)” |  |

*Why est_53 is the main estimate:* Table reports participant fixed effects.

### E54 — In Analysis of complaint, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54 | main | Table 7, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects | 127 | 4.8 | 1.26 |  |  |  |  | 1.05*** | 1.05 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 15 ✗ “1.05*** (0.33)” |  |

*Why est_54 is the main estimate:* Table reports participant fixed effects.

### E55 — In Draft NDA, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55 | main | Table 7, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects | 127 | 5.05 | 0.79 |  |  |  |  | /C0 0.49 | -0.49 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✗ “/C0 0.49 (0.33)” |  |

*Why est_55 is the main estimate:* Table reports participant fixed effects.

### E56 — In Draft NDA, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_56 | main | Table 7, col Effect, row Draft NDA \| o1-preview | Participant fixed effects | 127 | 5.05 | 0.79 |  |  |  |  | /C0 0.11 | -0.11 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✗ “/C0 0.11 (0.32)” |  |

*Why est_56 is the main estimate:* Table reports participant fixed effects.

### E57 — In Draft motion to consolidate, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_57 | main | Table 7, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects | 127 | 3.47 | 1.39 |  |  |  |  | 0.63* | 0.63 | mean_difference | points | 0.32 |  |  | * |  | participant level | p. 15 ✗ “0.63* (0.32)” |  |

*Why est_57 is the main estimate:* Table reports participant fixed effects.

### E58 — In Draft motion to consolidate, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_58 | main | Table 7, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects | 127 | 3.47 | 1.39 |  |  |  |  | 0.81** | 0.81 | mean_difference | points | 0.33 |  |  | ** |  | participant level | p. 15 ✗ “0.81** (0.33)” |  |

*Why est_58 is the main estimate:* Table reports participant fixed effects.

### E59 — In Draft persuasive letter, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_59 | main | Table 7, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects | 126 | 4.0 | 1.99 |  |  |  |  | 0.18 | 0.18 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✗ “0.18 (0.33)” |  |

*Why est_59 is the main estimate:* Table reports participant fixed effects.

### E60 — In Draft persuasive letter, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_60 | main | Table 7, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects | 126 | 4.0 | 1.99 |  |  |  |  | 1.51*** | 1.51 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 15 ✗ “1.51*** (0.33)” |  |

*Why est_60 is the main estimate:* Table reports participant fixed effects.

### E61 — In Draft client email, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_61 | main | Table 8, col Effect, row Draft client email \| Vincent AI | Participant fixed effects | 135 | 4.11 | 1.47 |  |  |  |  | 0.58* | 0.58 | mean_difference | points | 0.32 |  |  | * |  | participant level | p. 16 ✗ “0.58* (0.32)” |  |

*Why est_61 is the main estimate:* Table reports participant fixed effects.

### E62 — In Draft client email, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_62 | main | Table 8, col Effect, row Draft client email \| o1-preview | Participant fixed effects | 135 | 4.11 | 1.47 |  |  |  |  | 1.27*** | 1.27 | mean_difference | points | 0.32 |  |  | *** |  | participant level | p. 16 ✗ “1.27*** (0.32)” |  |

*Why est_62 is the main estimate:* Table reports participant fixed effects.

### E63 — In Draft legal memo, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_63 | main | Table 8, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects | 125 | 3.35 | 1.33 |  |  |  |  | 0.55* | 0.55 | mean_difference | points | 0.32 |  |  | * |  | participant level | p. 16 ✗ “0.55* (0.32)” |  |

*Why est_63 is the main estimate:* Table reports participant fixed effects.

### E64 — In Draft legal memo, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_64 | main | Table 8, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects | 125 | 3.35 | 1.33 |  |  |  |  | 0.16 | 0.16 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 16 ✗ “0.16 (0.33)” |  |

*Why est_64 is the main estimate:* Table reports participant fixed effects.

### E65 — In Analysis of complaint, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_65 | main | Table 8, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects | 127 | 5.05 | 1.15 |  |  |  |  | 0.84** | 0.84 | mean_difference | points | 0.33 |  |  | ** |  | participant level | p. 16 ✗ “0.84** (0.33)” |  |

*Why est_65 is the main estimate:* Table reports participant fixed effects.

### E66 — In Analysis of complaint, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_66 | main | Table 8, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects | 127 | 5.05 | 1.15 |  |  |  |  | 0.71** | 0.71 | mean_difference | points | 0.33 |  |  | ** |  | participant level | p. 16 ✗ “0.71** (0.33)” |  |

*Why est_66 is the main estimate:* Table reports participant fixed effects.

### E67 — In Draft NDA, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_67 | main | Table 8, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects | 127 | 5.14 | 0.77 |  |  |  |  | /C0 0.46 | -0.46 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 16 ✗ “/C0 0.46 (0.33)” |  |

*Why est_67 is the main estimate:* Table reports participant fixed effects.

### E68 — In Draft NDA, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_68 | main | Table 8, col Effect, row Draft NDA \| o1-preview | Participant fixed effects | 127 | 5.14 | 0.77 |  |  |  |  | /C0 0.07 | -0.07 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✗ “/C0 0.07 (0.32)” |  |

*Why est_68 is the main estimate:* Table reports participant fixed effects.

### E69 — In Draft motion to consolidate, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_69 | main | Table 8, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects | 126 | 3.42 | 0.84 |  |  |  |  | 0.33 | 0.33 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✗ “0.33 (0.32)” |  |

*Why est_69 is the main estimate:* Table reports participant fixed effects.

### E70 — In Draft motion to consolidate, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_70 | main | Table 8, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects | 126 | 3.42 | 0.84 |  |  |  |  | 0.16 | 0.16 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 16 ✗ “0.16 (0.33)” |  |

*Why est_70 is the main estimate:* Table reports participant fixed effects.

### E71 — In Draft persuasive letter, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_71 | main | Table 8, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects | 126 | 4.44 | 1.41 |  |  |  |  | 0.88*** | 0.88 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 16 ✗ “0.88*** (0.33)” |  |

*Why est_71 is the main estimate:* Table reports participant fixed effects.

### E72 — In Draft persuasive letter, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_72 | main | Table 8, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects | 126 | 4.44 | 1.41 |  |  |  |  | 1.29*** | 1.29 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 16 ✗ “1.29*** (0.33)” |  |

*Why est_72 is the main estimate:* Table reports participant fixed effects.

### E73 — In Draft client email, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_73 | main | Table 9, col Effect, row Draft client email \| Vincent AI | Participant fixed effects | 135 | 4.3 | 1.95 |  |  |  |  | 0.36 | 0.36 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✗ “0.36 (0.32)” |  |

*Why est_73 is the main estimate:* Table reports participant fixed effects.

### E74 — In Draft client email, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_74 | main | Table 9, col Effect, row Draft client email \| o1-preview | Participant fixed effects | 135 | 4.3 | 1.95 |  |  |  |  | 1.26*** | 1.26 | mean_difference | points | 0.32 |  |  | *** |  | participant level | p. 16 ✗ “1.26*** (0.32)” |  |

*Why est_74 is the main estimate:* Table reports participant fixed effects.

### E75 — In Draft legal memo, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_75 | main | Table 9, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects | 125 | 3.63 | 1.56 |  |  |  |  | 0.44 | 0.44 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✗ “0.44 (0.32)” |  |

*Why est_75 is the main estimate:* Table reports participant fixed effects.

### E76 — In Draft legal memo, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_76 | main | Table 9, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects | 125 | 3.63 | 1.56 |  |  |  |  | 0.68** | 0.68 | mean_difference | points | 0.33 |  |  | ** |  | participant level | p. 16 ✗ “0.68** (0.33)” |  |

*Why est_76 is the main estimate:* Table reports participant fixed effects.

### E77 — In Analysis of complaint, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_77 | main | Table 9, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects | 127 | 4.83 | 1.52 |  |  |  |  | 1.41*** | 1.41 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 16 ✗ “1.41*** (0.33)” |  |

*Why est_77 is the main estimate:* Table reports participant fixed effects.

### E78 — In Analysis of complaint, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_78 | main | Table 9, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects | 127 | 4.83 | 1.52 |  |  |  |  | 1.40*** | 1.4 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 16 ✗ “1.40*** (0.33)” |  |

*Why est_78 is the main estimate:* Table reports participant fixed effects.

### E79 — In Draft NDA, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_79 | main | Table 9, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects | 127 | 5.58 | 0.91 |  |  |  |  | /C0 0.33 | -0.33 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 16 ✗ “/C0 0.33 (0.33)” |  |

*Why est_79 is the main estimate:* Table reports participant fixed effects.

### E80 — In Draft NDA, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_80 | main | Table 9, col Effect, row Draft NDA \| o1-preview | Participant fixed effects | 127 | 5.58 | 0.91 |  |  |  |  | /C0 0.18 | -0.18 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✗ “/C0 0.18 (0.32)” |  |

*Why est_80 is the main estimate:* Table reports participant fixed effects.

### E81 — In Draft motion to consolidate, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_81 | main | Table 9, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects | 127 | 3.4 | 1.57 |  |  |  |  | 0.35 | 0.35 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✗ “0.35 (0.32)” |  |

*Why est_81 is the main estimate:* Table reports participant fixed effects.

### E82 — In Draft motion to consolidate, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_82 | main | Table 9, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects | 127 | 3.4 | 1.57 |  |  |  |  | 0.82** | 0.82 | mean_difference | points | 0.33 |  |  | ** |  | participant level | p. 16 ✗ “0.82** (0.33)” |  |

*Why est_82 is the main estimate:* Table reports participant fixed effects.

### E83 — In Draft persuasive letter, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_83 | main | Table 9, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects | 126 | 4.23 | 1.97 |  |  |  |  | 0.40 | 0.4 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 16 ✗ “0.40 (0.33)” |  |

*Why est_83 is the main estimate:* Table reports participant fixed effects.

### E84 — In Draft persuasive letter, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_84 | main | Table 9, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects | 126 | 4.23 | 1.97 |  |  |  |  | 1.75*** | 1.75 | mean_difference | points | 0.33 |  |  | *** |  | participant level | p. 16 ✗ “1.75*** (0.33)” |  |

*Why est_84 is the main estimate:* Table reports participant fixed effects.

### E85 — In Draft client email, Vincent AI versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_85 | main | Table 10, col Effect, row Draft client email \| Vincent AI | Participant fixed effects | 134 | 0.84 | 0.16 |  |  |  |  | /C0 0.17*** | -0.17 | mean_difference | share | 0.03 |  |  | *** |  | participant level | p. 18 ✗ “/C0 0.17*** (0.03)” |  |

*Why est_85 is the main estimate:* Table reports participant fixed effects.

### E86 — In Draft client email, o1-preview versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_86 | main | Table 10, col Effect, row Draft client email \| o1-preview | Participant fixed effects | 134 | 0.84 | 0.16 |  |  |  |  | /C0 0.05 | -0.05 | mean_difference | share | 0.06 |  |  |  |  | participant level | p. 18 ✗ “/C0 0.05 (0.06)” |  |

*Why est_86 is the main estimate:* Table reports participant fixed effects.

### E87 — In Draft legal memo, Vincent AI versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_87 | main | Table 10, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects | 124 | 0.76 | 0.19 |  |  |  |  | /C0 0.18*** | -0.18 | mean_difference | share | 0.05 |  |  | *** |  | participant level | p. 18 ✗ “/C0 0.18*** (0.05)” |  |

*Why est_87 is the main estimate:* Table reports participant fixed effects.

### E88 — In Draft legal memo, o1-preview versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_88 | main | Table 10, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects | 124 | 0.76 | 0.19 |  |  |  |  | /C0 0.20*** | -0.2 | mean_difference | share | 0.06 |  |  | *** |  | participant level | p. 18 ✗ “/C0 0.20*** (0.06)” |  |

*Why est_88 is the main estimate:* Table reports participant fixed effects.

### E89 — In Analysis of complaint, Vincent AI versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_89 | main | Table 10, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects | 126 | 0.89 | 0.14 |  |  |  |  | /C0 0.25*** | -0.25 | mean_difference | share | 0.05 |  |  | *** |  | participant level | p. 18 ✗ “/C0 0.25*** (0.05)” |  |

*Why est_89 is the main estimate:* Table reports participant fixed effects.

### E90 — In Analysis of complaint, o1-preview versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_90 | main | Table 10, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects | 126 | 0.89 | 0.14 |  |  |  |  | /C0 0.22*** | -0.22 | mean_difference | share | 0.05 |  |  | *** |  | participant level | p. 18 ✗ “/C0 0.22*** (0.05)” |  |

*Why est_90 is the main estimate:* Table reports participant fixed effects.

### E91 — In Draft NDA, Vincent AI versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_91 | main | Table 10, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects | 127 | 0.54 | 0.25 |  |  |  |  | /C0 0.06 | -0.06 | mean_difference | share | 0.06 |  |  |  |  | participant level | p. 18 ✗ “/C0 0.06 (0.06)” |  |

*Why est_91 is the main estimate:* Table reports participant fixed effects.

### E92 — In Draft NDA, o1-preview versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_92 | main | Table 10, col Effect, row Draft NDA \| o1-preview | Participant fixed effects | 127 | 0.54 | 0.25 |  |  |  |  | /C0 0.02 | -0.02 | mean_difference | share | 0.05 |  |  |  |  | participant level | p. 18 ✗ “/C0 0.02 (0.05)” |  |

*Why est_92 is the main estimate:* Table reports participant fixed effects.

### E93 — In Draft motion to consolidate, Vincent AI versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_93 | main | Table 10, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects | 127 | 0.64 | 0.27 |  |  |  |  | /C0 0.17*** | -0.17 | mean_difference | share | 0.03 |  |  | *** |  | participant level | p. 18 ✗ “/C0 0.17*** (0.03)” |  |

*Why est_93 is the main estimate:* Table reports participant fixed effects.

### E94 — In Draft motion to consolidate, o1-preview versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_94 | main | Table 10, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects | 127 | 0.64 | 0.27 |  |  |  |  | /C0 0.21*** | -0.21 | mean_difference | share | 0.05 |  |  | *** |  | participant level | p. 18 ✗ “/C0 0.21*** (0.05)” |  |

*Why est_94 is the main estimate:* Table reports participant fixed effects.

### E95 — In Draft persuasive letter, Vincent AI versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_95 | main | Table 10, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects | 126 | 0.74 | 0.24 |  |  |  |  | /C0 0.17*** | -0.17 | mean_difference | share | 0.03 |  |  | *** |  | participant level | p. 18 ✗ “/C0 0.17*** (0.03)” |  |

*Why est_95 is the main estimate:* Table reports participant fixed effects.

### E96 — In Draft persuasive letter, o1-preview versus No AI on Task time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_96 | main | Table 10, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects | 126 | 0.74 | 0.24 |  |  |  |  | /C0 0.16*** | -0.16 | mean_difference | share | 0.05 |  |  | *** |  | participant level | p. 18 ✗ “/C0 0.16*** (0.05)” |  |

*Why est_96 is the main estimate:* Table reports participant fixed effects.

### E97 — In Draft client email, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_97 | main | Table 12, col Effect, row Draft client email \| Vincent AI | Participant fixed effects | 134 | 23.57 | 10.7 |  |  |  |  | 17.16*** | 17.16 | mean_difference | points | 3.21 |  |  | *** |  | participant level | p. 22 ✗ “17.16*** (3.21)” |  |

*Why est_97 is the main estimate:* Table reports participant fixed effects.

### E98 — In Draft client email, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_98 | main | Table 12, col Effect, row Draft client email \| o1-preview | Participant fixed effects | 134 | 23.57 | 10.7 |  |  |  |  | 4.97 | 4.97 | mean_difference | points | 6.5 |  |  |  |  | participant level | p. 22 ✗ “4.97 (6.50)” |  |

*Why est_98 is the main estimate:* Table reports participant fixed effects.

### E99 — In Draft legal memo, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_99 | main | Table 12, col Effect, row Draft legal memo \| Vincent AI | Participant fixed effects | 124 | 24.08 | 10.02 |  |  |  |  | 19.27*** | 19.27 | mean_difference | points | 6.0 |  |  | *** |  | participant level | p. 22 ✗ “19.27*** (6.00)” |  |

*Why est_99 is the main estimate:* Table reports participant fixed effects.

### E100 — In Draft legal memo, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_100 | main | Table 12, col Effect, row Draft legal memo \| o1-preview | Participant fixed effects | 124 | 24.08 | 10.02 |  |  |  |  | 25.86*** | 25.86 | mean_difference | points | 7.23 |  |  | *** |  | participant level | p. 22 ✗ “25.86*** (7.23)” |  |

*Why est_100 is the main estimate:* Table reports participant fixed effects.

### E101 — In Analysis of complaint, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_101 | main | Table 12, col Effect, row Analysis of complaint \| Vincent AI | Participant fixed effects | 126 | 28.55 | 9.63 |  |  |  |  | 26.08*** | 26.08 | mean_difference | points | 8.8 |  |  | *** |  | participant level | p. 22 ✗ “26.08*** (8.80)” |  |

*Why est_101 is the main estimate:* Table reports participant fixed effects.

### E102 — In Analysis of complaint, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_102 | main | Table 12, col Effect, row Analysis of complaint \| o1-preview | Participant fixed effects | 126 | 28.55 | 9.63 |  |  |  |  | 22.07*** | 22.07 | mean_difference | points | 6.35 |  |  | *** |  | participant level | p. 22 ✗ “22.07*** (6.35)” |  |

*Why est_102 is the main estimate:* Table reports participant fixed effects.

### E103 — In Draft NDA, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_103 | main | Table 12, col Effect, row Draft NDA \| Vincent AI | Participant fixed effects | 127 | 67.12 | 50.93 |  |  |  |  | 15.72 | 15.72 | mean_difference | points | 13.45 |  |  |  |  | participant level | p. 22 ✓ “15.72 (13.45)” |  |

*Why est_103 is the main estimate:* Table reports participant fixed effects.

### E104 — In Draft NDA, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_104 | main | Table 12, col Effect, row Draft NDA \| o1-preview | Participant fixed effects | 127 | 67.12 | 50.93 |  |  |  |  | 3.24 | 3.24 | mean_difference | points | 10.53 |  |  |  |  | participant level | p. 22 ✗ “3.24 (10.53)” |  |

*Why est_104 is the main estimate:* Table reports participant fixed effects.

### E105 — In Draft motion to consolidate, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_105 | main | Table 12, col Effect, row Draft motion to consolidate \| Vincent AI | Participant fixed effects | 127 | 35.18 | 24.05 |  |  |  |  | 17.16*** | 17.16 | mean_difference | points | 3.21 |  |  | *** |  | participant level | p. 22 ✗ “17.16*** (3.21)” |  |

*Why est_105 is the main estimate:* Table reports participant fixed effects.

### E106 — In Draft motion to consolidate, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_106 | main | Table 12, col Effect, row Draft motion to consolidate \| o1-preview | Participant fixed effects | 127 | 35.18 | 24.05 |  |  |  |  | 32.11*** | 32.11 | mean_difference | points | 9.92 |  |  | *** |  | participant level | p. 22 ✗ “32.11*** (9.92)” |  |

*Why est_106 is the main estimate:* Table reports participant fixed effects.

### E107 — In Draft persuasive letter, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_107 | main | Table 12, col Effect, row Draft persuasive letter \| Vincent AI | Participant fixed effects | 126 | 28.93 | 13.15 |  |  |  |  | 17.16*** | 17.16 | mean_difference | points | 3.21 |  |  | *** |  | participant level | p. 22 ✗ “17.16*** (3.21)” |  |

*Why est_107 is the main estimate:* Table reports participant fixed effects.

### E108 — In Draft persuasive letter, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_108 | main | Table 12, col Effect, row Draft persuasive letter \| o1-preview | Participant fixed effects | 126 | 28.93 | 13.15 |  |  |  |  | 38.01*** | 38.01 | mean_difference | points | 12.81 |  |  | *** |  | participant level | p. 22 ✓ “38.01*** (12.81)” |  |

*Why est_108 is the main estimate:* Table reports participant fixed effects.

### E109 — In Draft client email, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E110 — In Draft client email, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E111 — In Draft legal memo, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E112 — In Draft legal memo, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E113 — In Analysis of complaint, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E114 — In Analysis of complaint, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E115 — In Draft NDA, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E116 — In Draft NDA, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E117 — In Draft motion to consolidate, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E118 — In Draft motion to consolidate, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E119 — In Draft persuasive letter, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E120 — In Draft persuasive letter, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E121 — In All six legal tasks pooled, o1-preview versus No AI on Productivity, for Interaction with First-Year GPA

*No estimate mapped.*

### E122 — In All six legal tasks pooled, o1-preview versus No AI on Overall task performance, for Interaction with First-Year GPA

*No estimate mapped.*

### E123 — In All six legal tasks pooled, Vincent AI versus No AI on Productivity, for Interaction with First-Year GPA

*No estimate mapped.*

### E124 — In All six legal tasks pooled, Vincent AI versus No AI on Overall task performance, for Interaction with First-Year GPA

*No estimate mapped.*

### E125 — In All six legal tasks pooled, o1-preview versus No AI on Overall task performance, for Interaction with Baseline Skill

*No estimate mapped.*

### E126 — In All six legal tasks pooled, Vincent AI versus No AI on Overall task performance, for Interaction with Baseline Skill

*No estimate mapped.*

### E127 — In Post-experiment survey, Vincent AI versus o1-preview on Intended future use, for full sample

*No estimate mapped.*

### E128 — In Post-experiment survey, Vincent AI versus o1-preview on Perceived improvement in proficiency, for full sample

*No estimate mapped.*

### E129 — In Post-experiment survey, Vincent AI versus o1-preview on Enhanced overall satisfaction, for full sample

*No estimate mapped.*

### E130 — In Post-experiment survey, Vincent AI versus o1-preview on Perceived quality impact, for full sample

*No estimate mapped.*

### E131 — In Post-experiment survey, Vincent AI versus o1-preview on Perceived speed impact, for full sample

*No estimate mapped.*

### E132 — In Draft client email, Vincent AI versus o1-preview on Perceived helpfulness, for full sample

*No estimate mapped.*

### E133 — In Draft legal memo, Vincent AI versus o1-preview on Perceived helpfulness, for full sample

*No estimate mapped.*

### E134 — In Analysis of complaint, Vincent AI versus o1-preview on Perceived helpfulness, for full sample

*No estimate mapped.*

### E135 — In Draft NDA, Vincent AI versus o1-preview on Perceived helpfulness, for full sample

*No estimate mapped.*

### E136 — In Draft motion to consolidate, Vincent AI versus o1-preview on Perceived helpfulness, for full sample

*No estimate mapped.*

### E137 — In Draft persuasive letter, Vincent AI versus o1-preview on Perceived helpfulness, for full sample

*No estimate mapped.*

### Estimands without a number

- E109: Figure 7 is a bar chart without printed numbers
- E110: Figure 7 is a bar chart without printed numbers
- E111: Figure 7 is a bar chart without printed numbers
- E112: Figure 7 is a bar chart without printed numbers
- E113: Figure 7 is a bar chart without printed numbers
- E114: Figure 7 is a bar chart without printed numbers
- E115: Figure 7 is a bar chart without printed numbers
- E116: Figure 7 is a bar chart without printed numbers
- E117: Figure 7 is a bar chart without printed numbers
- E118: Figure 7 is a bar chart without printed numbers
- E119: Figure 7 is a bar chart without printed numbers
- E120: Figure 7 is a bar chart without printed numbers
- E121: Figures 14-19 are scatterplots without printed numbers for the estimates
- E122: Figures 14-19 are scatterplots without printed numbers for the estimates
- E123: Figures 14-19 are scatterplots without printed numbers for the estimates
- E124: Figures 14-19 are scatterplots without printed numbers for the estimates
- E125: Figures 14-19 are scatterplots without printed numbers for the estimates
- E126: Figures 14-19 are scatterplots without printed numbers for the estimates
- E127: Figures 20-21 are bar charts without printed numbers
- E128: Figures 20-21 are bar charts without printed numbers
- E129: Figures 20-21 are bar charts without printed numbers
- E130: Figures 20-21 are bar charts without printed numbers
- E131: Figures 20-21 are bar charts without printed numbers
- E132: Figures 20-21 are bar charts without printed numbers
- E133: Figures 20-21 are bar charts without printed numbers
- E134: Figures 20-21 are bar charts without printed numbers
- E135: Figures 20-21 are bar charts without printed numbers
- E136: Figures 20-21 are bar charts without printed numbers
- E137: Figures 20-21 are bar charts without printed numbers

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Various columns: Other estimates not extracted
- Table 2, Various columns: Other estimates not extracted
- Table 3, Various columns: Other estimates not extracted
- Table 4, Various columns: Other estimates not extracted
- Table 11, Various columns: Other estimates not extracted

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| experimental_design | "within_person" (p. 7 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 10 |
| period_end_year | 2024 (p. 7 ✓) |
| period_end_month | 10 |
| sample_size | 137 (p. 7 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "no" (p. 31 ✓) |
| focus_topic | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "Randomized controlled trial with a within-person crossover design where participants completed tasks under all three AI conditions." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "All six legal tasks pooled" |
| task_label | "other" [proposed: pooled tasks] (p. 4 ✓) |
| soc_major_group | "23" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Aggregation of all six legal tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks without any generative AI assistance." (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "mid-2024 version of Vincent AI" (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to an early AI reasoning model, o1-preview." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Draft client email" |
| task_label | "writing" (p. 7 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks without any generative AI assistance." (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "mid-2024 version of Vincent AI" (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to an early AI reasoning model, o1-preview." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Draft legal memo" |
| task_label | "writing" (p. 7 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks without any generative AI assistance." (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "mid-2024 version of Vincent AI" (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to an early AI reasoning model, o1-preview." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Analysis of complaint" |
| task_label | "problem_solving_reasoning" (p. 7 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks without any generative AI assistance." (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "mid-2024 version of Vincent AI" (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to an early AI reasoning model, o1-preview." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Draft NDA" |
| task_label | "writing" (p. 7 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks without any generative AI assistance." (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "mid-2024 version of Vincent AI" (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to an early AI reasoning model, o1-preview." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Draft motion to consolidate" |
| task_label | "writing" (p. 7 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks without any generative AI assistance." (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "mid-2024 version of Vincent AI" (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to an early AI reasoning model, o1-preview." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks without any generative AI assistance." (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "mid-2024 version of Vincent AI" (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to an early AI reasoning model, o1-preview." (p. 4 ✓) |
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
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "A survey following the main tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks without any generative AI assistance." (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to the mid-2024 version of Vincent AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "mid-2024 version of Vincent AI" (p. 4 ✓) |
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
| sample_population | "137 law students from the University of Minnesota and the University of Michigan" (p. 4 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants completed the tasks with access to an early AI reasoning model, o1-preview." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

8 task(s), 24 arm(s), 162 result row(s) (54 reference-arm rows, 162 marked main). Quotes found: 634/634.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall task performance | full sample |  | reference | ✓ |  | 4.14 | 1.6 |  |  |  | Table 2, col With participant FEs Effect, row Vincent AI |
| T1 | T1 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 0.27*** | 0.1 | *** | Table 2, col With participant FEs Effect, row Vincent AI |
| T1 | T2 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 0.53*** | 0.09 | *** | Table 2, col With participant FEs Effect, row o1-preview |
| T1 | C |  | Accuracy | full sample |  | reference | ✓ |  | 4.03 | 1.71 |  |  |  | Table 3, col With participant FEs Effect, row Accuracy \| Vincent AI |
| T1 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.03 | 0.11 |  | Table 3, col With participant FEs Effect, row Accuracy \| Vincent AI |
| T1 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.10 | 0.12 |  | Table 3, col With participant FEs Effect, row Accuracy \| o1-preview |
| T1 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.87 | 1.53 |  |  |  | Table 3, col With participant FEs Effect, row Analysis \| Vincent AI |
| T1 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.17 | 0.11 |  | Table 3, col With participant FEs Effect, row Analysis \| Vincent AI |
| T1 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.36 *** | 0.11 | *** | Table 3, col With participant FEs Effect, row Analysis \| o1-preview |
| T1 | C |  | Organization | full sample |  | reference | ✓ |  | 4.25 | 1.55 |  |  |  | Table 3, col With participant FEs Effect, row Organization \| Vincent AI |
| T1 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.25 * | 0.13 | * | Table 3, col With participant FEs Effect, row Organization \| Vincent AI |
| T1 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.63 *** | 0.12 | *** | Table 3, col With participant FEs Effect, row Organization \| o1-preview |
| T1 | C |  | Clarity | full sample |  | reference | ✓ |  | 4.24 | 1.37 |  |  |  | Table 3, col With participant FEs Effect, row Clarity \| Vincent AI |
| T1 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.47 *** | 0.1 | *** | Table 3, col With participant FEs Effect, row Clarity \| Vincent AI |
| T1 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.61 *** | 0.1 | *** | Table 3, col With participant FEs Effect, row Clarity \| o1-preview |
| T1 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.32 | 1.76 |  |  |  | Table 3, col With participant FEs Effect, row Professionalism \| Vincent AI |
| T1 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.43 *** | 0.14 | *** | Table 3, col With participant FEs Effect, row Professionalism \| Vincent AI |
| T1 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.95 *** | 0.13 | *** | Table 3, col With participant FEs Effect, row Professionalism \| o1-preview |
| T2 | C |  | Overall task performance | full sample |  | reference | ✓ |  | 3.86 | 1.7 |  |  |  | Table 4, col With participant FEs Effect, row Draft client email \| Vincent AI |
| T2 | T1 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs Effect, row Draft client email \| Vincent AI |
| T2 | T2 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 0.56* | 0.29 | * | Table 4, col With participant FEs Effect, row Draft client email \| o1-preview |
| T2 | C |  | Accuracy | full sample |  | reference | ✓ | 135 | 3.25 | 1.71 |  |  |  | Table 5, col Effect, row Draft client email \| Vincent AI |
| T2 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.05 | 0.15 |  | Table 5, col Effect, row Draft client email \| Vincent AI |
| T2 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.21 | 0.29 |  | Table 5, col Effect, row Draft client email \| o1-preview |
| T2 | C |  | Analysis | full sample |  | reference | ✓ | 135 | 3.64 | 1.62 |  |  |  | Table 6, col Effect, row Draft client email \| Vincent AI |
| T2 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.04 | 0.32 |  | Table 6, col Effect, row Draft client email \| Vincent AI |
| T2 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | /C0 0.02 | 0.32 |  | Table 6, col Effect, row Draft client email \| o1-preview |
| T2 | C |  | Organization | full sample |  | reference | ✓ | 135 | 4.05 | 1.6 |  |  |  | Table 7, col Effect, row Draft client email \| Vincent AI |
| T2 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.08 | 0.32 |  | Table 7, col Effect, row Draft client email \| Vincent AI |
| T2 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.49 | 0.32 |  | Table 7, col Effect, row Draft client email \| o1-preview |
| T2 | C |  | Clarity | full sample |  | reference | ✓ | 135 | 4.11 | 1.47 |  |  |  | Table 8, col Effect, row Draft client email \| Vincent AI |
| T2 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.58* | 0.32 | * | Table 8, col Effect, row Draft client email \| Vincent AI |
| T2 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 1.27*** | 0.32 | *** | Table 8, col Effect, row Draft client email \| o1-preview |
| T2 | C |  | Professionalism | full sample |  | reference | ✓ | 135 | 4.3 | 1.95 |  |  |  | Table 9, col Effect, row Draft client email \| Vincent AI |
| T2 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.36 | 0.32 |  | Table 9, col Effect, row Draft client email \| Vincent AI |
| T2 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.26*** | 0.32 | *** | Table 9, col Effect, row Draft client email \| o1-preview |
| T2 | C |  | Task time spent | full sample |  | reference | ✓ | 134 | 0.84 | 0.16 |  |  |  | Table 10, col Effect, row Draft client email \| Vincent AI |
| T2 | T1 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.17*** | 0.03 | *** | Table 10, col Effect, row Draft client email \| Vincent AI |
| T2 | T2 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.05 | 0.06 |  | Table 10, col Effect, row Draft client email \| o1-preview |
| T2 | C |  | Productivity | full sample |  | reference | ✓ | 134 | 23.57 | 10.7 |  |  |  | Table 12, col Effect, row Draft client email \| Vincent AI |
| T2 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft client email \| Vincent AI |
| T2 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 4.97 | 6.5 |  | Table 12, col Effect, row Draft client email \| o1-preview |
| T3 | C |  | Overall task performance | full sample |  | reference | ✓ |  | 3.46 | 1.41 |  |  |  | Table 4, col With participant FEs Effect, row Draft legal memo \| Vincent AI |
| T3 | T1 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 0.23 | 0.23 |  | Table 4, col With participant FEs Effect, row Draft legal memo \| Vincent AI |
| T3 | T2 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 0.10 | 0.28 |  | Table 4, col With participant FEs Effect, row Draft legal memo \| o1-preview |
| T3 | C |  | Accuracy | full sample |  | reference | ✓ | 125 | 3.02 | 1.2 |  |  |  | Table 5, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.09 | 0.32 |  | Table 5, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.67** | 0.33 | ** | Table 5, col Effect, row Draft legal memo \| o1-preview |
| T3 | C |  | Analysis | full sample |  | reference | ✓ | 125 | 3.16 | 1.13 |  |  |  | Table 6, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | /C0 0.24 | 0.33 |  | Table 6, col Effect, row Draft legal memo \| o1-preview |
| T3 | C |  | Organization | full sample |  | reference | ✓ | 125 | 4.14 | 1.57 |  |  |  | Table 7, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | /C0 0.07 | 0.32 |  | Table 7, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.19 | 0.33 |  | Table 7, col Effect, row Draft legal memo \| o1-preview |
| T3 | C |  | Clarity | full sample |  | reference | ✓ | 125 | 3.35 | 1.33 |  |  |  | Table 8, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.55* | 0.32 | * | Table 8, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect, row Draft legal memo \| o1-preview |
| T3 | C |  | Professionalism | full sample |  | reference | ✓ | 125 | 3.63 | 1.56 |  |  |  | Table 9, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.44 | 0.32 |  | Table 9, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.68** | 0.33 | ** | Table 9, col Effect, row Draft legal memo \| o1-preview |
| T3 | C |  | Task time spent | full sample |  | reference | ✓ | 124 | 0.76 | 0.19 |  |  |  | Table 10, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T1 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.18*** | 0.05 | *** | Table 10, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T2 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.20*** | 0.06 | *** | Table 10, col Effect, row Draft legal memo \| o1-preview |
| T3 | C |  | Productivity | full sample |  | reference | ✓ | 124 | 24.08 | 10.02 |  |  |  | Table 12, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 19.27*** | 6.0 | *** | Table 12, col Effect, row Draft legal memo \| Vincent AI |
| T3 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 25.86*** | 7.23 | *** | Table 12, col Effect, row Draft legal memo \| o1-preview |
| T4 | C |  | Overall task performance | full sample |  | reference | ✓ |  | 4.88 | 1.32 |  |  |  | Table 4, col With participant FEs Effect, row Analysis of complaint \| Vincent AI |
| T4 | T1 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 1.00*** | 0.33 | *** | Table 4, col With participant FEs Effect, row Analysis of complaint \| Vincent AI |
| T4 | T2 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 0.94*** | 0.3 | *** | Table 4, col With participant FEs Effect, row Analysis of complaint \| o1-preview |
| T4 | C |  | Accuracy | full sample |  | reference | ✓ | 127 | 5.1 | 1.26 |  |  |  | Table 5, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.95*** | 0.33 | *** | Table 5, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.98*** | 0.33 | *** | Table 5, col Effect, row Analysis of complaint \| o1-preview |
| T4 | C |  | Analysis | full sample |  | reference | ✓ | 127 | 4.62 | 1.39 |  |  |  | Table 6, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 1.02*** | 0.33 | *** | Table 6, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.97*** | 0.33 | *** | Table 6, col Effect, row Analysis of complaint \| o1-preview |
| T4 | C |  | Organization | full sample |  | reference | ✓ | 127 | 4.8 | 1.26 |  |  |  | Table 7, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.16*** | 0.33 | *** | Table 7, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.05*** | 0.33 | *** | Table 7, col Effect, row Analysis of complaint \| o1-preview |
| T4 | C |  | Clarity | full sample |  | reference | ✓ | 127 | 5.05 | 1.15 |  |  |  | Table 8, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.84** | 0.33 | ** | Table 8, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.71** | 0.33 | ** | Table 8, col Effect, row Analysis of complaint \| o1-preview |
| T4 | C |  | Professionalism | full sample |  | reference | ✓ | 127 | 4.83 | 1.52 |  |  |  | Table 9, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.41*** | 0.33 | *** | Table 9, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.40*** | 0.33 | *** | Table 9, col Effect, row Analysis of complaint \| o1-preview |
| T4 | C |  | Task time spent | full sample |  | reference | ✓ | 126 | 0.89 | 0.14 |  |  |  | Table 10, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T1 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.25*** | 0.05 | *** | Table 10, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T2 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.22*** | 0.05 | *** | Table 10, col Effect, row Analysis of complaint \| o1-preview |
| T4 | C |  | Productivity | full sample |  | reference | ✓ | 126 | 28.55 | 9.63 |  |  |  | Table 12, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 26.08*** | 8.8 | *** | Table 12, col Effect, row Analysis of complaint \| Vincent AI |
| T4 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 22.07*** | 6.35 | *** | Table 12, col Effect, row Analysis of complaint \| o1-preview |
| T5 | C |  | Overall task performance | full sample |  | reference | ✓ |  | 5.28 | 0.88 |  |  |  | Table 4, col With participant FEs Effect, row Draft NDA \| Vincent AI |
| T5 | T1 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | /C0 0.43 | 0.3 |  | Table 4, col With participant FEs Effect, row Draft NDA \| Vincent AI |
| T5 | T2 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | /C0 0.08 | 0.29 |  | Table 4, col With participant FEs Effect, row Draft NDA \| o1-preview |
| T5 | C |  | Accuracy | full sample |  | reference | ✓ | 127 | 5.7 | 0.8 |  |  |  | Table 5, col Effect, row Draft NDA \| Vincent AI |
| T5 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.60* | 0.33 | * | Table 5, col Effect, row Draft NDA \| Vincent AI |
| T5 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.05 | 0.32 |  | Table 5, col Effect, row Draft NDA \| o1-preview |
| T5 | C |  | Analysis | full sample |  | reference | ✓ | 127 | 4.93 | 0.91 |  |  |  | Table 6, col Effect, row Draft NDA \| Vincent AI |
| T5 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | /C0 0.66** | 0.33 | ** | Table 6, col Effect, row Draft NDA \| Vincent AI |
| T5 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | /C0 0.02 | 0.32 |  | Table 6, col Effect, row Draft NDA \| o1-preview |
| T5 | C |  | Organization | full sample |  | reference | ✓ | 127 | 5.05 | 0.79 |  |  |  | Table 7, col Effect, row Draft NDA \| Vincent AI |
| T5 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | /C0 0.49 | 0.33 |  | Table 7, col Effect, row Draft NDA \| Vincent AI |
| T5 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | /C0 0.11 | 0.32 |  | Table 7, col Effect, row Draft NDA \| o1-preview |
| T5 | C |  | Clarity | full sample |  | reference | ✓ | 127 | 5.14 | 0.77 |  |  |  | Table 8, col Effect, row Draft NDA \| Vincent AI |
| T5 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | /C0 0.46 | 0.33 |  | Table 8, col Effect, row Draft NDA \| Vincent AI |
| T5 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | /C0 0.07 | 0.32 |  | Table 8, col Effect, row Draft NDA \| o1-preview |
| T5 | C |  | Professionalism | full sample |  | reference | ✓ | 127 | 5.58 | 0.91 |  |  |  | Table 9, col Effect, row Draft NDA \| Vincent AI |
| T5 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | /C0 0.33 | 0.33 |  | Table 9, col Effect, row Draft NDA \| Vincent AI |
| T5 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | /C0 0.18 | 0.32 |  | Table 9, col Effect, row Draft NDA \| o1-preview |
| T5 | C |  | Task time spent | full sample |  | reference | ✓ | 127 | 0.54 | 0.25 |  |  |  | Table 10, col Effect, row Draft NDA \| Vincent AI |
| T5 | T1 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.06 | 0.06 |  | Table 10, col Effect, row Draft NDA \| Vincent AI |
| T5 | T2 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.02 | 0.05 |  | Table 10, col Effect, row Draft NDA \| o1-preview |
| T5 | C |  | Productivity | full sample |  | reference | ✓ | 127 | 67.12 | 50.93 |  |  |  | Table 12, col Effect, row Draft NDA \| Vincent AI |
| T5 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 15.72 | 13.45 |  | Table 12, col Effect, row Draft NDA \| Vincent AI |
| T5 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 3.24 | 10.53 |  | Table 12, col Effect, row Draft NDA \| o1-preview |
| T6 | C |  | Overall task performance | full sample |  | reference | ✓ |  | 3.5 | 1.3 |  |  |  | Table 4, col With participant FEs Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T1 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T2 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 0.41 | 0.27 |  | Table 4, col With participant FEs Effect, row Draft motion to consolidate \| o1-preview |
| T6 | C |  | Accuracy | full sample |  | reference | ✓ | 127 | 3.78 | 1.33 |  |  |  | Table 5, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.05 | 0.15 |  | Table 5, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.27 | 0.3 |  | Table 5, col Effect, row Draft motion to consolidate \| o1-preview |
| T6 | C |  | Analysis | full sample |  | reference | ✓ | 127 | 3.42 | 1.29 |  |  |  | Table 6, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 6, col Effect, row Draft motion to consolidate \| o1-preview |
| T6 | C |  | Organization | full sample |  | reference | ✓ | 127 | 3.47 | 1.39 |  |  |  | Table 7, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.63* | 0.32 | * | Table 7, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.81** | 0.33 | ** | Table 7, col Effect, row Draft motion to consolidate \| o1-preview |
| T6 | C |  | Clarity | full sample |  | reference | ✓ | 126 | 3.42 | 0.84 |  |  |  | Table 8, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.33 | 0.32 |  | Table 8, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect, row Draft motion to consolidate \| o1-preview |
| T6 | C |  | Professionalism | full sample |  | reference | ✓ | 127 | 3.4 | 1.57 |  |  |  | Table 9, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.35 | 0.32 |  | Table 9, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.82** | 0.33 | ** | Table 9, col Effect, row Draft motion to consolidate \| o1-preview |
| T6 | C |  | Task time spent | full sample |  | reference | ✓ | 127 | 0.64 | 0.27 |  |  |  | Table 10, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T1 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.17*** | 0.03 | *** | Table 10, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T2 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.21*** | 0.05 | *** | Table 10, col Effect, row Draft motion to consolidate \| o1-preview |
| T6 | C |  | Productivity | full sample |  | reference | ✓ | 127 | 35.18 | 24.05 |  |  |  | Table 12, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft motion to consolidate \| Vincent AI |
| T6 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 32.11*** | 9.92 | *** | Table 12, col Effect, row Draft motion to consolidate \| o1-preview |
| T7 | C |  | Overall task performance | full sample |  | reference | ✓ |  | 3.91 | 1.86 |  |  |  | Table 4, col With participant FEs Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T1 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T2 | C | Overall task performance | full sample |  | main | ✓ |  |  |  | 1.28*** | 0.3 | *** | Table 4, col With participant FEs Effect, row Draft persuasive letter \| o1-preview |
| T7 | C |  | Accuracy | full sample |  | reference | ✓ | 126 | 3.44 | 1.89 |  |  |  | Table 5, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | /C0 0.05 | 0.15 |  | Table 5, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.85*** | 0.29 | *** | Table 5, col Effect, row Draft persuasive letter \| o1-preview |
| T7 | C |  | Analysis | full sample |  | reference | ✓ | 126 | 3.46 | 1.85 |  |  |  | Table 6, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.35 | 0.33 |  | Table 6, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 1.38*** | 0.33 | *** | Table 6, col Effect, row Draft persuasive letter \| o1-preview |
| T7 | C |  | Organization | full sample |  | reference | ✓ | 126 | 4.0 | 1.99 |  |  |  | Table 7, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.18 | 0.33 |  | Table 7, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.51*** | 0.33 | *** | Table 7, col Effect, row Draft persuasive letter \| o1-preview |
| T7 | C |  | Clarity | full sample |  | reference | ✓ | 126 | 4.44 | 1.41 |  |  |  | Table 8, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.88*** | 0.33 | *** | Table 8, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 1.29*** | 0.33 | *** | Table 8, col Effect, row Draft persuasive letter \| o1-preview |
| T7 | C |  | Professionalism | full sample |  | reference | ✓ | 126 | 4.23 | 1.97 |  |  |  | Table 9, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.40 | 0.33 |  | Table 9, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.75*** | 0.33 | *** | Table 9, col Effect, row Draft persuasive letter \| o1-preview |
| T7 | C |  | Task time spent | full sample |  | reference | ✓ | 126 | 0.74 | 0.24 |  |  |  | Table 10, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T1 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.17*** | 0.03 | *** | Table 10, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T2 | C | Task time spent | full sample |  | main | ✓ |  |  |  | /C0 0.16*** | 0.05 | *** | Table 10, col Effect, row Draft persuasive letter \| o1-preview |
| T7 | C |  | Productivity | full sample |  | reference | ✓ | 126 | 28.93 | 13.15 |  |  |  | Table 12, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft persuasive letter \| Vincent AI |
| T7 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 38.01*** | 12.81 | *** | Table 12, col Effect, row Draft persuasive letter \| o1-preview |

### Checks: 108 failing, 72 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 4.14 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 1.6 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 4.03 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 1.71 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 3.87 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 1.53 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 4.25 does not appear in its quote
- **fail** `tasks[0].results[9].stats:sd` number_not_in_quote: sd = 1.55 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 4.24 does not appear in its quote
- **fail** `tasks[0].results[12].stats:sd` number_not_in_quote: sd = 1.37 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 4.32 does not appear in its quote
- **fail** `tasks[0].results[15].stats:sd` number_not_in_quote: sd = 1.76 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 3.86 does not appear in its quote
- **fail** `tasks[1].results[0].stats:sd` number_not_in_quote: sd = 1.7 does not appear in its quote
- **fail** `tasks[1].results[3].stats:mean` number_not_in_quote: mean = 3.25 does not appear in its quote
- **fail** `tasks[1].results[3].stats:sd` number_not_in_quote: sd = 1.71 does not appear in its quote
- **fail** `tasks[1].results[6].stats:mean` number_not_in_quote: mean = 3.64 does not appear in its quote
- **fail** `tasks[1].results[6].stats:sd` number_not_in_quote: sd = 1.62 does not appear in its quote
- **fail** `tasks[1].results[9].stats:mean` number_not_in_quote: mean = 4.05 does not appear in its quote
- **fail** `tasks[1].results[9].stats:sd` number_not_in_quote: sd = 1.6 does not appear in its quote
- **fail** `tasks[1].results[12].stats:mean` number_not_in_quote: mean = 4.11 does not appear in its quote
- **fail** `tasks[1].results[12].stats:sd` number_not_in_quote: sd = 1.47 does not appear in its quote
- **fail** `tasks[1].results[15].stats:mean` number_not_in_quote: mean = 4.3 does not appear in its quote
- **fail** `tasks[1].results[15].stats:sd` number_not_in_quote: sd = 1.95 does not appear in its quote
- **fail** `tasks[1].results[18].stats:mean` number_not_in_quote: mean = 0.84 does not appear in its quote
- **fail** `tasks[1].results[18].stats:sd` number_not_in_quote: sd = 0.16 does not appear in its quote
- **fail** `tasks[1].results[21].stats:mean` number_not_in_quote: mean = 23.57 does not appear in its quote
- **fail** `tasks[1].results[21].stats:sd` number_not_in_quote: sd = 10.7 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 3.46 does not appear in its quote
- **fail** `tasks[2].results[0].stats:sd` number_not_in_quote: sd = 1.41 does not appear in its quote
- **fail** `tasks[2].results[3].stats:mean` number_not_in_quote: mean = 3.02 does not appear in its quote
- **fail** `tasks[2].results[3].stats:sd` number_not_in_quote: sd = 1.2 does not appear in its quote
- **fail** `tasks[2].results[6].stats:mean` number_not_in_quote: mean = 3.16 does not appear in its quote
- **fail** `tasks[2].results[6].stats:sd` number_not_in_quote: sd = 1.13 does not appear in its quote
- **fail** `tasks[2].results[9].stats:mean` number_not_in_quote: mean = 4.14 does not appear in its quote
- **fail** `tasks[2].results[9].stats:sd` number_not_in_quote: sd = 1.57 does not appear in its quote
- **fail** `tasks[2].results[12].stats:mean` number_not_in_quote: mean = 3.35 does not appear in its quote
- **fail** `tasks[2].results[12].stats:sd` number_not_in_quote: sd = 1.33 does not appear in its quote
- **fail** `tasks[2].results[15].stats:mean` number_not_in_quote: mean = 3.63 does not appear in its quote
- **fail** `tasks[2].results[15].stats:sd` number_not_in_quote: sd = 1.56 does not appear in its quote
- **fail** `tasks[2].results[18].stats:mean` number_not_in_quote: mean = 0.76 does not appear in its quote
- **fail** `tasks[2].results[18].stats:sd` number_not_in_quote: sd = 0.19 does not appear in its quote
- **fail** `tasks[2].results[21].stats:mean` number_not_in_quote: mean = 24.08 does not appear in its quote
- **fail** `tasks[2].results[21].stats:sd` number_not_in_quote: sd = 10.02 does not appear in its quote
- **fail** `tasks[3].results[0].stats:mean` number_not_in_quote: mean = 4.88 does not appear in its quote
- **fail** `tasks[3].results[0].stats:sd` number_not_in_quote: sd = 1.32 does not appear in its quote
- **fail** `tasks[3].results[3].stats:mean` number_not_in_quote: mean = 5.1 does not appear in its quote
- **fail** `tasks[3].results[3].stats:sd` number_not_in_quote: sd = 1.26 does not appear in its quote
- **fail** `tasks[3].results[6].stats:mean` number_not_in_quote: mean = 4.62 does not appear in its quote
- **fail** `tasks[3].results[6].stats:sd` number_not_in_quote: sd = 1.39 does not appear in its quote
- **fail** `tasks[3].results[9].stats:mean` number_not_in_quote: mean = 4.8 does not appear in its quote
- **fail** `tasks[3].results[9].stats:sd` number_not_in_quote: sd = 1.26 does not appear in its quote
- **fail** `tasks[3].results[12].stats:mean` number_not_in_quote: mean = 5.05 does not appear in its quote
- **fail** `tasks[3].results[12].stats:sd` number_not_in_quote: sd = 1.15 does not appear in its quote
- **fail** `tasks[3].results[15].stats:mean` number_not_in_quote: mean = 4.83 does not appear in its quote
- **fail** `tasks[3].results[15].stats:sd` number_not_in_quote: sd = 1.52 does not appear in its quote
- **fail** `tasks[3].results[18].stats:mean` number_not_in_quote: mean = 0.89 does not appear in its quote
- **fail** `tasks[3].results[18].stats:sd` number_not_in_quote: sd = 0.14 does not appear in its quote
- **fail** `tasks[3].results[21].stats:mean` number_not_in_quote: mean = 28.55 does not appear in its quote
- **fail** `tasks[3].results[21].stats:sd` number_not_in_quote: sd = 9.63 does not appear in its quote
- **fail** `tasks[4].results[0].stats:mean` number_not_in_quote: mean = 5.28 does not appear in its quote
- **fail** `tasks[4].results[0].stats:sd` number_not_in_quote: sd = 0.88 does not appear in its quote
- **fail** `tasks[4].results[3].stats:mean` number_not_in_quote: mean = 5.7 does not appear in its quote
- **fail** `tasks[4].results[3].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[4].results[6].stats:mean` number_not_in_quote: mean = 4.93 does not appear in its quote
- **fail** `tasks[4].results[6].stats:sd` number_not_in_quote: sd = 0.91 does not appear in its quote
- **fail** `tasks[4].results[9].stats:mean` number_not_in_quote: mean = 5.05 does not appear in its quote
- **fail** `tasks[4].results[9].stats:sd` number_not_in_quote: sd = 0.79 does not appear in its quote
- **fail** `tasks[4].results[12].stats:mean` number_not_in_quote: mean = 5.14 does not appear in its quote
- **fail** `tasks[4].results[12].stats:sd` number_not_in_quote: sd = 0.77 does not appear in its quote
- **fail** `tasks[4].results[15].stats:mean` number_not_in_quote: mean = 5.58 does not appear in its quote
- **fail** `tasks[4].results[15].stats:sd` number_not_in_quote: sd = 0.91 does not appear in its quote
- **fail** `tasks[4].results[18].stats:mean` number_not_in_quote: mean = 0.54 does not appear in its quote
- **fail** `tasks[4].results[18].stats:sd` number_not_in_quote: sd = 0.25 does not appear in its quote
- **fail** `tasks[4].results[21].stats:mean` number_not_in_quote: mean = 67.12 does not appear in its quote
- **fail** `tasks[4].results[21].stats:sd` number_not_in_quote: sd = 50.93 does not appear in its quote
- **fail** `tasks[5].results[0].stats:mean` number_not_in_quote: mean = 3.5 does not appear in its quote
- **fail** `tasks[5].results[0].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[5].results[3].stats:mean` number_not_in_quote: mean = 3.78 does not appear in its quote
- **fail** `tasks[5].results[3].stats:sd` number_not_in_quote: sd = 1.33 does not appear in its quote
- **fail** `tasks[5].results[6].stats:mean` number_not_in_quote: mean = 3.42 does not appear in its quote
- **fail** `tasks[5].results[6].stats:sd` number_not_in_quote: sd = 1.29 does not appear in its quote
- **fail** `tasks[5].results[9].stats:mean` number_not_in_quote: mean = 3.47 does not appear in its quote
- **fail** `tasks[5].results[9].stats:sd` number_not_in_quote: sd = 1.39 does not appear in its quote
- **fail** `tasks[5].results[12].stats:mean` number_not_in_quote: mean = 3.42 does not appear in its quote
- **fail** `tasks[5].results[12].stats:sd` number_not_in_quote: sd = 0.84 does not appear in its quote
- **fail** `tasks[5].results[15].stats:mean` number_not_in_quote: mean = 3.4 does not appear in its quote
- **fail** `tasks[5].results[15].stats:sd` number_not_in_quote: sd = 1.57 does not appear in its quote
- **fail** `tasks[5].results[18].stats:mean` number_not_in_quote: mean = 0.64 does not appear in its quote
- **fail** `tasks[5].results[18].stats:sd` number_not_in_quote: sd = 0.27 does not appear in its quote
- **fail** `tasks[5].results[21].stats:mean` number_not_in_quote: mean = 35.18 does not appear in its quote
- **fail** `tasks[5].results[21].stats:sd` number_not_in_quote: sd = 24.05 does not appear in its quote
- **fail** `tasks[6].results[0].stats:mean` number_not_in_quote: mean = 3.91 does not appear in its quote
- **fail** `tasks[6].results[0].stats:sd` number_not_in_quote: sd = 1.86 does not appear in its quote
- **fail** `tasks[6].results[3].stats:mean` number_not_in_quote: mean = 3.44 does not appear in its quote
- **fail** `tasks[6].results[3].stats:sd` number_not_in_quote: sd = 1.89 does not appear in its quote
- **fail** `tasks[6].results[6].stats:mean` number_not_in_quote: mean = 3.46 does not appear in its quote
- **fail** `tasks[6].results[6].stats:sd` number_not_in_quote: sd = 1.85 does not appear in its quote
- **fail** `tasks[6].results[9].stats:mean` number_not_in_quote: mean = 4.0 does not appear in its quote
- **fail** `tasks[6].results[9].stats:sd` number_not_in_quote: sd = 1.99 does not appear in its quote
- **fail** `tasks[6].results[12].stats:mean` number_not_in_quote: mean = 4.44 does not appear in its quote
- **fail** `tasks[6].results[12].stats:sd` number_not_in_quote: sd = 1.41 does not appear in its quote
- **fail** `tasks[6].results[15].stats:mean` number_not_in_quote: mean = 4.23 does not appear in its quote
- **fail** `tasks[6].results[15].stats:sd` number_not_in_quote: sd = 1.97 does not appear in its quote
- **fail** `tasks[6].results[18].stats:mean` number_not_in_quote: mean = 0.74 does not appear in its quote
- **fail** `tasks[6].results[18].stats:sd` number_not_in_quote: sd = 0.24 does not appear in its quote
- **fail** `tasks[6].results[21].stats:mean` number_not_in_quote: mean = 28.93 does not appear in its quote
- **fail** `tasks[6].results[21].stats:sd` number_not_in_quote: sd = 13.15 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.12 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 766 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 766 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 675 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 675 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].stats:n` number_on_page_not_in_quote: n = 135 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].stats:n` number_on_page_not_in_quote: n = 135 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].stats:n` number_on_page_not_in_quote: n = 135 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].stats:n` number_on_page_not_in_quote: n = 135 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].stats:n` number_on_page_not_in_quote: n = 135 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].stats:n` number_on_page_not_in_quote: n = 134 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].stats:n` number_on_page_not_in_quote: n = 134 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 625 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 625 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[2].results[9].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[2].results[12].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[2].results[15].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[2].results[18].stats:n` number_on_page_not_in_quote: n = 124 is on the cited page but not in the quote
- **warn** `tasks[2].results[21].stats:n` number_on_page_not_in_quote: n = 124 is on the cited page but not in the quote
- **warn** `tasks[3].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 635 is on the cited page but not in the quote
- **warn** `tasks[3].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 635 is on the cited page but not in the quote
- **warn** `tasks[3].results[3].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[3].results[6].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[3].results[9].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[3].results[12].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[3].results[15].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[3].results[18].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- **warn** `tasks[3].results[21].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- **warn** `tasks[4].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 635 is on the cited page but not in the quote
- **warn** `tasks[4].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 635 is on the cited page but not in the quote
- **warn** `tasks[4].results[3].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[6].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[9].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[12].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[15].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[18].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[4].results[21].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[5].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 634 is on the cited page but not in the quote
- **warn** `tasks[5].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 634 is on the cited page but not in the quote
- **warn** `tasks[5].results[3].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[5].results[6].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[5].results[9].stats:n` number_on_page_not_in_quote: n = 127 is on the cited page but not in the quote
- **warn** `tasks[5].results[12].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- …
