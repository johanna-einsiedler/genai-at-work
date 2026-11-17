# Split extraction, a trial — AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice (381181c99ffb)

Four passes run 2026-11-17 05:38 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 176,496 input and 163,282 output tokens, about $2.31. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Draft client email | Draft an email for a client explaining legal precedents in plain language. | Law students | p. 7 ✓ “Task One: Draft an email for a client (60-min time limit).” |
| T2 | Draft legal memo | Draft a legal memo for a partner analyzing contract interpretation and competing case law. | Law students | p. 7 ✓ “Task Two: Draft a legal memo for a partner (240-min time limit).” |
| T3 | Analysis of complaint | Analyze a complaint and draft a written analysis evaluating claims and strategy. | Law students | p. 7 ✓ “Task Three: Analyze a complaint and draft a written analysis (120-min time limit).” |
| T4 | Draft NDA | Draft a nondisclosure agreement (NDA) for a client by adapting a template. | Law students | p. 7 ✓ “Task Four: Draft a nondisclosure agreement (NDA) for a client (180-min time limit).” |
| T5 | Draft motion to consolidate | Draft a motion to consolidate meeting court formal requirements. | Law students | p. 7 ✓ “Task Five: Draft a motion to consolidate (150-min time limit).” |
| T6 | Draft persuasive letter | Draft a persuasive letter addressing the enforceability of a non-compete covenant. | Law students | p. 7 ✓ “Task Six: Draft a persuasive letter addressing the enforceability of a covenant not to compete (150-min time limit).” |
| T7 | All tasks pooled | Pooled analysis across all six assigned legal tasks. | Law students | p. 8 ✓ “By pooling the data, however, we can also estimate treatment effects for AI access overall (across tasks and outcomes)” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6, T7 | yes | no_ai_concurrent | No AI | No AI assistance | Law students | 137 | p. 7 ✓ “137 completed at least one task.” | p. 4 ✓ “for two tasks, participants received no AI assistance” |
| C2 | T1, T2, T3, T4, T5, T6, T7 | yes | other_ai | o1-preview (reference) | Access to o1-preview AI reasoning model | Law students | 137 | p. 7 ✓ “137 completed at least one task.” | p. 4 ✓ “for the remaining two, they worked with an early AI reasoning model (o1-preview).” |
| T1 | T1, T2, T3, T4, T5, T6, T7 |  |  | Vincent AI | Access to Vincent AI, integrating RAG | Law students | 137 | p. 7 ✓ “137 completed at least one task.” | p. 4 ✓ “for two, they had access to the mid-2024 version of Vincent AI” |
| T2 | T1, T2, T3, T4, T5, T6, T7 |  |  | o1-preview | Access to o1-preview AI reasoning model | Law students | 137 | p. 7 ✓ “137 completed at least one task.” | p. 4 ✓ “for the remaining two, they worked with an early AI reasoning model (o1-preview).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Overall performance | 1-7 scale | up | performance | rating | productivity_quality | output | Graded by experts on a rubric | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes Task No AI N AI” |
| O2 | Total score | 0-35 points | up | performance | rating | productivity_quality | output | Graded by experts on a rubric | p. 11 ✓ “This figure displays kernel-smoothed distributions of total scores for the Draft Client Email task by AI condition.” |
| O3 | Accuracy | 1-7 scale | up | performance | rating | productivity_quality | output | Graded by experts on a rubric | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| O4 | Analysis | 1-7 scale | up | performance | rating | productivity_quality | output | Graded by experts on a rubric | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| O5 | Organization | 1-7 scale | up | performance | rating | productivity_quality | output | Graded by experts on a rubric | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| O6 | Clarity | 1-7 scale | up | performance | rating | productivity_quality | output | Graded by experts on a rubric | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| O7 | Professionalism | 1-7 scale | up | performance | rating | productivity_quality | output | Graded by experts on a rubric | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| O8 | Time spent | share of allotted time | down | performance | duration | productivity_time | worker | Self-reported | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| O9 | Time spent (minutes) | minutes | down | performance | duration | productivity_time | worker | Self-reported | p. 19 ✓ “This figure displays kernel-smoothed distributions of time spent on the Draft Client Email task by AI condition.” |
| O10 | Productivity | points per time fraction | up | performance | throughput | productivity_time | worker | Computed from grades and time | p. 8 ✓ “task-level productivity as the sum of the five quality attribute scores divided by the fraction of allotted time spent.” |
| O11 | Hallucinations | count | down | performance | error_count | productivity_quality | output | Graded by experts | p. 17 ✓ “This figure reports the number of submissions by task and AI condition in which at least one hallucination was identified.” |
| O12 | Standardized performance | standard deviations | up | performance | rating | productivity_quality | output | Computed from grades | p. 27 ✓ “This figure plots each participant’s average standardized performance on tasks completed without AI assistance” |
| O13 | Perceived quality impact | 1-5 scale | up | subjective |  | secondary_outcome | worker | Survey | p. 29 ✓ “assessing perceived quality impact, perceived speed impact, self-reported satisfaction” |
| O14 | Perceived speed impact | 1-5 scale | up | subjective |  | secondary_outcome | worker | Survey | p. 29 ✓ “assessing perceived quality impact, perceived speed impact, self-reported satisfaction” |
| O15 | Self-reported satisfaction | 1-5 scale | up | subjective |  | secondary_outcome | worker | Survey | p. 29 ✓ “assessing perceived quality impact, perceived speed impact, self-reported satisfaction” |
| O16 | Self-assessed improvement | 1-5 scale | up | subjective |  | secondary_outcome | worker | Survey | p. 29 ✓ “self-assessed improvement, intended future use, and perceived helpfulness of the two AI tools.” |
| O17 | Intended future use | 1-5 scale | up | subjective |  | secondary_outcome | worker | Survey | p. 29 ✓ “self-assessed improvement, intended future use, and perceived helpfulness of the two AI tools.” |
| O18 | Perceived helpfulness | 1-5 scale | up | subjective |  | secondary_outcome | worker | Survey | p. 29 ✓ “self-assessed improvement, intended future use, and perceived helpfulness of the two AI tools.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T7 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In All tasks pooled, Vincent AI versus No AI on Overall performance, for full sample | p. 9 ✓ “Treatment Effects on Overall Performance Pooled Across Tasks and Attributes” |
| E2 | T7 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In All tasks pooled, o1-preview versus No AI on Overall performance, for full sample | p. 9 ✓ “Treatment Effects on Overall Performance Pooled Across Tasks and Attributes” |
| E3 | T7 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In All tasks pooled, Vincent AI versus No AI on Accuracy, for full sample | p. 10 ✓ “Treatment Effects on Quality Attribute Performance Pooled Across Tasks” |
| E4 | T7 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3 | In All tasks pooled, Vincent AI versus No AI on Analysis, for full sample | p. 10 ✓ “Treatment Effects on Quality Attribute Performance Pooled Across Tasks” |
| E5 | T7 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 3 | In All tasks pooled, Vincent AI versus No AI on Organization, for full sample | p. 10 ✓ “Treatment Effects on Quality Attribute Performance Pooled Across Tasks” |
| E6 | T7 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3 | In All tasks pooled, Vincent AI versus No AI on Clarity, for full sample | p. 10 ✓ “Treatment Effects on Quality Attribute Performance Pooled Across Tasks” |
| E7 | T7 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 3 | In All tasks pooled, Vincent AI versus No AI on Professionalism, for full sample | p. 10 ✓ “Treatment Effects on Quality Attribute Performance Pooled Across Tasks” |
| E8 | T7 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In All tasks pooled, o1-preview versus No AI on Accuracy, for full sample | p. 10 ✓ “Treatment Effects on Quality Attribute Performance Pooled Across Tasks” |
| E9 | T7 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3 | In All tasks pooled, o1-preview versus No AI on Analysis, for full sample | p. 10 ✓ “Treatment Effects on Quality Attribute Performance Pooled Across Tasks” |
| E10 | T7 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 3 | In All tasks pooled, o1-preview versus No AI on Organization, for full sample | p. 10 ✓ “Treatment Effects on Quality Attribute Performance Pooled Across Tasks” |
| E11 | T7 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 3 | In All tasks pooled, o1-preview versus No AI on Clarity, for full sample | p. 10 ✓ “Treatment Effects on Quality Attribute Performance Pooled Across Tasks” |
| E12 | T7 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 3 | In All tasks pooled, o1-preview versus No AI on Professionalism, for full sample | p. 10 ✓ “Treatment Effects on Quality Attribute Performance Pooled Across Tasks” |
| E13 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft client email, Vincent AI versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E14 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft client email, o1-preview versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E15 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft legal memo, Vincent AI versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E16 | T2 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft legal memo, o1-preview versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E17 | T3 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Analysis of complaint, Vincent AI versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E18 | T3 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Analysis of complaint, o1-preview versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E19 | T4 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft NDA, Vincent AI versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E20 | T4 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft NDA, o1-preview versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E21 | T5 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft motion to consolidate, Vincent AI versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E22 | T5 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft motion to consolidate, o1-preview versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E23 | T6 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft persuasive letter, Vincent AI versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E24 | T6 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Draft persuasive letter, o1-preview versus No AI on Overall performance, for full sample | p. 11 ✓ “Treatment Effects on Task Performance Pooled Across Attributes” |
| E25 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft client email, Vincent AI versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E26 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft client email, o1-preview versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E27 | T2 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft legal memo, Vincent AI versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E28 | T2 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft legal memo, o1-preview versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E29 | T3 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Analysis of complaint, Vincent AI versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E30 | T3 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Analysis of complaint, o1-preview versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E31 | T4 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft NDA, Vincent AI versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E32 | T4 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft NDA, o1-preview versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E33 | T5 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft motion to consolidate, Vincent AI versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E34 | T5 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft motion to consolidate, o1-preview versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E35 | T6 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft persuasive letter, Vincent AI versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E36 | T6 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5 | In Draft persuasive letter, o1-preview versus No AI on Accuracy, for full sample | p. 14 ✓ “Treatment Effects on Task-Level Accuracy” |
| E37 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft client email, Vincent AI versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E38 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft client email, o1-preview versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E39 | T2 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft legal memo, Vincent AI versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E40 | T2 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft legal memo, o1-preview versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E41 | T3 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Analysis of complaint, Vincent AI versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E42 | T3 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Analysis of complaint, o1-preview versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E43 | T4 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft NDA, Vincent AI versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E44 | T4 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft NDA, o1-preview versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E45 | T5 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft motion to consolidate, Vincent AI versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E46 | T5 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft motion to consolidate, o1-preview versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E47 | T6 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft persuasive letter, Vincent AI versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E48 | T6 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6 | In Draft persuasive letter, o1-preview versus No AI on Analysis, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Analysis” |
| E49 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft client email, Vincent AI versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E50 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft client email, o1-preview versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E51 | T2 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft legal memo, Vincent AI versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E52 | T2 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft legal memo, o1-preview versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E53 | T3 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Analysis of complaint, Vincent AI versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E54 | T3 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Analysis of complaint, o1-preview versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E55 | T4 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft NDA, Vincent AI versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E56 | T4 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft NDA, o1-preview versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E57 | T5 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft motion to consolidate, Vincent AI versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E58 | T5 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft motion to consolidate, o1-preview versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E59 | T6 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft persuasive letter, Vincent AI versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E60 | T6 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7 | In Draft persuasive letter, o1-preview versus No AI on Organization, for full sample | p. 15 ✓ “Treatment Effects on Task-Level Organization” |
| E61 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft client email, Vincent AI versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E62 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft client email, o1-preview versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E63 | T2 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft legal memo, Vincent AI versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E64 | T2 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft legal memo, o1-preview versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E65 | T3 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Analysis of complaint, Vincent AI versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E66 | T3 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Analysis of complaint, o1-preview versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E67 | T4 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft NDA, Vincent AI versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E68 | T4 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft NDA, o1-preview versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E69 | T5 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft motion to consolidate, Vincent AI versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E70 | T5 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft motion to consolidate, o1-preview versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E71 | T6 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft persuasive letter, Vincent AI versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E72 | T6 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 8 | In Draft persuasive letter, o1-preview versus No AI on Clarity, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Clarity” |
| E73 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft client email, Vincent AI versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E74 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft client email, o1-preview versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E75 | T2 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft legal memo, Vincent AI versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E76 | T2 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft legal memo, o1-preview versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E77 | T3 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Analysis of complaint, Vincent AI versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E78 | T3 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Analysis of complaint, o1-preview versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E79 | T4 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft NDA, Vincent AI versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E80 | T4 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft NDA, o1-preview versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E81 | T5 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft motion to consolidate, Vincent AI versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E82 | T5 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft motion to consolidate, o1-preview versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E83 | T6 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft persuasive letter, Vincent AI versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E84 | T6 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 9 | In Draft persuasive letter, o1-preview versus No AI on Professionalism, for full sample | p. 16 ✓ “Treatment Effects on Task-Level Professionalism” |
| E85 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft client email, Vincent AI versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E86 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft client email, o1-preview versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E87 | T2 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft legal memo, Vincent AI versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E88 | T2 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft legal memo, o1-preview versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E89 | T3 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Analysis of complaint, Vincent AI versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E90 | T3 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Analysis of complaint, o1-preview versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E91 | T4 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft NDA, Vincent AI versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E92 | T4 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft NDA, o1-preview versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E93 | T5 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft motion to consolidate, Vincent AI versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E94 | T5 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft motion to consolidate, o1-preview versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E95 | T6 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft persuasive letter, Vincent AI versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E96 | T6 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 10 | In Draft persuasive letter, o1-preview versus No AI on Time spent, for full sample | p. 18 ✓ “Treatment Effects on Task Time Spent (Share of Allotted Time)” |
| E97 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft client email, Vincent AI versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E98 | T1 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft client email, o1-preview versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E99 | T2 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft legal memo, Vincent AI versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E100 | T2 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft legal memo, o1-preview versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E101 | T3 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Analysis of complaint, Vincent AI versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E102 | T3 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Analysis of complaint, o1-preview versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E103 | T4 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft NDA, Vincent AI versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E104 | T4 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft NDA, o1-preview versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E105 | T5 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft motion to consolidate, Vincent AI versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E106 | T5 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft motion to consolidate, o1-preview versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E107 | T6 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft persuasive letter, Vincent AI versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E108 | T6 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 12 | In Draft persuasive letter, o1-preview versus No AI on Productivity, for full sample | p. 22 ✓ “Treatment Effects on Task-Level Productivity” |
| E109 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Draft client email, Vincent AI versus No AI on Total score, for full sample | p. 11 ✓ “Total Score Distributions, Draft Client Email. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E110 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Draft client email, o1-preview versus No AI on Total score, for full sample | p. 11 ✓ “Total Score Distributions, Draft Client Email. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E111 | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Draft legal memo, Vincent AI versus No AI on Total score, for full sample | p. 12 ✓ “Total Score Distributions, Draft Legal Memo. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E112 | T2 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Draft legal memo, o1-preview versus No AI on Total score, for full sample | p. 12 ✓ “Total Score Distributions, Draft Legal Memo. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E113 | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Analysis of complaint, Vincent AI versus No AI on Total score, for full sample | p. 12 ✓ “Total Score Distributions, Draft Legal Memo. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E114 | T3 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Analysis of complaint, o1-preview versus No AI on Total score, for full sample | p. 12 ✓ “Total Score Distributions, Draft Legal Memo. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E115 | T4 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Draft NDA, Vincent AI versus No AI on Total score, for full sample | p. 13 ✓ “Total Score Distributions, Draft NDA. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E116 | T4 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Draft NDA, o1-preview versus No AI on Total score, for full sample | p. 13 ✓ “Total Score Distributions, Draft NDA. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E117 | T5 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Draft motion to consolidate, Vincent AI versus No AI on Total score, for full sample | p. 13 ✓ “Total Score Distributions, Draft NDA. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E118 | T5 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Draft motion to consolidate, o1-preview versus No AI on Total score, for full sample | p. 13 ✓ “Total Score Distributions, Draft NDA. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E119 | T6 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Draft persuasive letter, Vincent AI versus No AI on Total score, for full sample | p. 14 ✓ “Total Score Distributions, Draft Persuasive Letter. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E120 | T6 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Draft persuasive letter, o1-preview versus No AI on Total score, for full sample | p. 14 ✓ “Total Score Distributions, Draft Persuasive Letter. Notes: This ﬁgure displays kernel-smoothed distributions of total scores” |
| E121 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft client email, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E122 | T1 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft client email, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E123 | T2 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft legal memo, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E124 | T2 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft legal memo, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E125 | T3 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Analysis of complaint, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E126 | T3 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Analysis of complaint, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E127 | T4 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft NDA, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E128 | T4 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft NDA, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E129 | T5 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft motion to consolidate, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E130 | T5 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft motion to consolidate, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E131 | T6 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft persuasive letter, Vincent AI versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E132 | T6 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Draft persuasive letter, o1-preview versus No AI on Hallucinations, for full sample | p. 17 ✓ “Hallucinations. Notes: This ﬁgure reports the number of submissions by task and AI condition” |
| E133 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Draft client email, Vincent AI versus No AI on Time spent (minutes), for full sample | p. 19 ✓ “Time Spent Distributions, Draft Client Email. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E134 | T1 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 8 | In Draft client email, o1-preview versus No AI on Time spent (minutes), for full sample | p. 19 ✓ “Time Spent Distributions, Draft Client Email. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E135 | T2 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 9 | In Draft legal memo, Vincent AI versus No AI on Time spent (minutes), for full sample | p. 19 ✓ “Spent Distributions, Draft Client Email. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E136 | T2 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 9 | In Draft legal memo, o1-preview versus No AI on Time spent (minutes), for full sample | p. 19 ✓ “Spent Distributions, Draft Client Email. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E137 | T3 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 10 | In Analysis of complaint, Vincent AI versus No AI on Time spent (minutes), for full sample | p. 20 ✓ “Time Spent Distributions, Analysis of Complaint. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E138 | T3 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 10 | In Analysis of complaint, o1-preview versus No AI on Time spent (minutes), for full sample | p. 20 ✓ “Time Spent Distributions, Analysis of Complaint. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E139 | T4 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 11 | In Draft NDA, Vincent AI versus No AI on Time spent (minutes), for full sample | p. 20 ✓ “Analysis of Complaint. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E140 | T4 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 11 | In Draft NDA, o1-preview versus No AI on Time spent (minutes), for full sample | p. 20 ✓ “Analysis of Complaint. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E141 | T5 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 12 | In Draft motion to consolidate, Vincent AI versus No AI on Time spent (minutes), for full sample | p. 21 ✓ “Time Spent Distributions, Draft Motion to Consolidate. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E142 | T5 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 12 | In Draft motion to consolidate, o1-preview versus No AI on Time spent (minutes), for full sample | p. 21 ✓ “Time Spent Distributions, Draft Motion to Consolidate. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E143 | T6 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 13 | In Draft persuasive letter, Vincent AI versus No AI on Time spent (minutes), for full sample | p. 21 ✓ “Spent Distributions, Draft Motion to Consolidate. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E144 | T6 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 13 | In Draft persuasive letter, o1-preview versus No AI on Time spent (minutes), for full sample | p. 21 ✓ “Spent Distributions, Draft Motion to Consolidate. Notes: This ﬁgure displays kernel-smoothed distributions of time spent” |
| E145 | T7 | T2 vs C | O10 | by first-year GPA |  | interaction |  | Figure 14 | In All tasks pooled, o1-preview versus No AI on Productivity, for by first-year GPA | p. 23 ✓ “Productivity and First-Year Law School GPA, o1-preview. Notes: This ﬁgure plots participant-level productivity against ﬁrst-year law school GPA” |
| E146 | T7 | T2 vs C | O2 | by first-year GPA |  | interaction |  | Figure 15 | In All tasks pooled, o1-preview versus No AI on Total score, for by first-year GPA | p. 24 ✓ “Total Score and First-Year Law School GPA, o1-preview. Notes: This ﬁgure plots participant-level total score against ﬁrst-year law school GPA” |
| E147 | T7 | T1 vs C | O10 | by first-year GPA |  | interaction |  | Figure 16 | In All tasks pooled, Vincent AI versus No AI on Productivity, for by first-year GPA | p. 25 ✓ “Productivity and First-Year Law School GPA, Vincent AI. Notes: This ﬁgure plots participant-level productivity against ﬁrst-year law school GPA” |
| E148 | T7 | T1 vs C | O2 | by first-year GPA |  | interaction |  | Figure 17 | In All tasks pooled, Vincent AI versus No AI on Total score, for by first-year GPA | p. 26 ✓ “Total Score and First-Year Law School GPA, Vincent AI. Notes: This ﬁgure plots participant-level total score against ﬁrst-year law school GPA” |
| E149 | T7 | T2 vs C | O12 | by baseline performance |  | ai_vs_no_ai |  | Figure 18 | In All tasks pooled, o1-preview versus No AI on Standardized performance, for by baseline performance | p. 27 ✓ “Change in Standardized Performance Relative to No-AI Benchmark, o1-preview.” |
| E150 | T7 | T1 vs C | O12 | by baseline performance |  | ai_vs_no_ai |  | Figure 19 | In All tasks pooled, Vincent AI versus No AI on Standardized performance, for by baseline performance | p. 28 ✓ “Change in Standardized Performance Relative to No-AI Benchmark, Vincent AI.” |
| E151 | T7 | T1 vs C2 | O13 | full sample |  | ai_vs_ai |  | Figure 20 | In All tasks pooled, Vincent AI versus o1-preview (reference) on Perceived quality impact, for full sample | p. 29 ✓ “Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings” |
| E152 | T7 | T1 vs C2 | O14 | full sample |  | ai_vs_ai |  | Figure 20 | In All tasks pooled, Vincent AI versus o1-preview (reference) on Perceived speed impact, for full sample | p. 29 ✓ “Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings” |
| E153 | T7 | T1 vs C2 | O15 | full sample |  | ai_vs_ai |  | Figure 20 | In All tasks pooled, Vincent AI versus o1-preview (reference) on Self-reported satisfaction, for full sample | p. 29 ✓ “Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings” |
| E154 | T7 | T1 vs C2 | O16 | full sample |  | ai_vs_ai |  | Figure 20 | In All tasks pooled, Vincent AI versus o1-preview (reference) on Self-assessed improvement, for full sample | p. 29 ✓ “Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings” |
| E155 | T7 | T1 vs C2 | O17 | full sample |  | ai_vs_ai |  | Figure 20 | In All tasks pooled, Vincent AI versus o1-preview (reference) on Intended future use, for full sample | p. 29 ✓ “Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings” |
| E156 | T7 | T1 vs C2 | O18 | full sample |  | ai_vs_ai |  | Figure 20 | In All tasks pooled, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample | p. 29 ✓ “Self-Reported Experiences with o1-preview and Vincent AI. Notes: This ﬁgure reports mean participant ratings” |
| E157 | T1 | T1 vs C2 | O18 | full sample |  | ai_vs_ai |  | Figure 21 | In Draft client email, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample | p. 29 ✓ “Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness” |
| E158 | T2 | T1 vs C2 | O18 | full sample |  | ai_vs_ai |  | Figure 21 | In Draft legal memo, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample | p. 29 ✓ “Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness” |
| E159 | T3 | T1 vs C2 | O18 | full sample |  | ai_vs_ai |  | Figure 21 | In Analysis of complaint, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample | p. 29 ✓ “Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness” |
| E160 | T4 | T1 vs C2 | O18 | full sample |  | ai_vs_ai |  | Figure 21 | In Draft NDA, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample | p. 29 ✓ “Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness” |
| E161 | T5 | T1 vs C2 | O18 | full sample |  | ai_vs_ai |  | Figure 21 | In Draft motion to consolidate, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample | p. 29 ✓ “Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness” |
| E162 | T6 | T1 vs C2 | O18 | full sample |  | ai_vs_ai |  | Figure 21 | In Draft persuasive letter, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample | p. 29 ✓ “Perceived Helpfulness by Task and AI Tool. Notes: This ﬁgure reports mean participant ratings of the perceived helpfulness” |

## b. The exhibits as printed

### Table 1 (p. 6) — Baseline Balance Across Task –AI Assignment Groups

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

### Table 2 (p. 9) — Treatment Effects on Overall Performance Pooled Across Tasks and Attributes

Cells found on the page: 8/8 (table_cells).

|  | No AI Mean (SD) | N | AI tool | W/o participant FEs Effect SE | With participant FEs Effect SE |
|---|---|---|---|---|---|
|  | 4.14 | 3,834 | Vincent AI | 0.26*** (0.10) | 0.27*** (0.10) |
|  | (1.60) |  | o1-preview | 0.52*** (0.09) | 0.53*** (0.09) |

*Notes:* Notes. Effects are shown as absolute changes in the mean quality score (on the 1–7 scale) relative to the No AI condition. Outcomes are pooled across all six tasks and all ﬁve quality attributes, weighting each task –attribute observation equally. Standard errors are clustered at the participant level. N denotes the number of participant –task–attribute observations contributing to the fully pooled regression. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 3 (p. 10) — Treatment Effects on Quality Attribute Performance Pooled Across Tasks

Cells found on the page: 40/40 (table_cells).

| Attribute | No AI Mean (SD) | N | AI tool | W/o participant FEs Effect SE | With participant FEs Effect SE |
|---|---|---|---|---|---|
| Accuracy | 4.03 | 767 | Vincent AI | 0.01 (0.10) | 0.03 (0.11) |
|  | (1.71) |  | o1-preview | 0.09 (0.12) | 0.10 (0.12) |
| Analysis | 3.87 | 767 | Vincent AI | 0.16 (0.12) | 0.17 (0.11) |
|  | (1.53) |  | o1-preview | 0.35 ∗∗∗ (0.11) | 0.36 ∗∗∗ (0.11) |
| Organization | 4.25 | 767 | Vincent AI | 0.23 ∗ (0.13) | 0.25 ∗ (0.13) |
|  | (1.55) |  | o1-preview | 0.62 ∗∗∗ (0.12) | 0.63 ∗∗∗ (0.12) |
| Clarity | 4.24 | 766 | Vincent AI | 0.46 ∗∗∗ (0.09) | 0.47 ∗∗∗ (0.10) |
|  | (1.37) |  | o1-preview | 0.60 ∗∗∗ (0.10) | 0.61 ∗∗∗ (0.10) |
| Professionalism | 4.32 | 767 | Vincent AI | 0.42 ∗∗∗ (0.14) | 0.43 ∗∗∗ (0.14) |
|  | (1.76) |  | o1-preview | 0.95 ∗∗∗ (0.12) | 0.95 ∗∗∗ (0.13) |

*Notes:* Notes. Effects are shown as absolute changes in the mean attribute score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single quality attribute, pooling outcomes across all six tasks and weighting tasks equally. Standard errors are clustered at the participant level.N denotes the number of participant–task observations contributing to the attribute-speci ﬁc regression; N varies slightly across rows because some participants are missing scores for particular attributes on one or more tasks. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 4 (p. 11) — Treatment Effects on Task Performance Pooled Across Attributes

Cells found on the page: 48/48 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | W/o participant FEs Effect SE | With participant FEs Effect SE |
|---|---|---|---|---|---|
| Draft client email | 3.86 | 675 | Vincent AI | 0.68** (0.30) | 0.28* (0.16) |
|  | (1.70) |  | o1-preview | 0.37 (0.29) | 0.56* (0.29) |
| Draft legal memo | 3.46 | 625 | Vincent AI | 0.38 (0.23) | 0.23 (0.23) |
|  | (1.41) |  | o1-preview | 0.72*** (0.23) | 0.10 (0.28) |
| Analysis of complaint | 4.88 | 635 | Vincent AI | 0.39* (0.22) | 1.00*** (0.33) |
|  | (1.32) |  | o1-preview | 0.50** (0.24) | 0.94*** (0.30) |
| Draft NDA | 5.28 | 635 | Vincent AI | 0.01 (0.16) | /C0 0.43 (0.30) |
|  | (0.88) |  | o1-preview | /C0 0.22 (0.17) | /C0 0.08 (0.29) |
| Draft motion to consolidate | 3.50 | 634 | Vincent AI | 0.42* (0.25) | 0.28* (0.16) |
|  | (1.30) |  | o1-preview | 1.01*** (0.22) | 0.41 (0.27) |
| Draft persuasive letter | 3.91 | 630 | Vincent AI | 0.35 (0.34) | 0.28* (0.16) |
|  | (1.86) |  | o1-preview | 0.82*** (0.31) | 1.28*** (0.30) |

*Notes:* Notes. Effects are shown as absolute changes in the mean quality score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task, pooling outcomes across all ﬁve quality attributes and weighting attributes equally. Standard errors are clustered at the participant level. N denotes the number of participant–attribute observations contributing to the task-speciﬁc regression. These estimates are not adjusted for multiple hypothesis testing. ***p < 0.01,**p < 0.05, * p < 0.1.

### Table 5 (p. 14) — Treatment Effects on Task-Level Accuracy

Cells found on the page: 48/48 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect SE | % change |
|---|---|---|---|---|---|
| Draft client email | 3.25 | 135 | Vincent AI | /C0 0.05 (0.15) | /C0 1.6% |
|  | (1.71) |  | o1-preview | /C0 0.21 (0.29) | /C0 6.3% |
| Draft legal memo | 3.02 | 125 | Vincent AI | 0.09 (0.32) | +3.0% |
|  | (1.20) |  | o1-preview | /C0 0.67** (0.33) | /C0 22.1% |
| Analysis of complaint | 5.10 | 127 | Vincent AI | 0.95*** (0.33) | +18.6% |
|  | (1.26) |  | o1-preview | 0.98*** (0.33) | +19.2% |
| Draft NDA | 5.70 | 127 | Vincent AI | /C0 0.60* (0.33) | /C0 10.6% |
|  | (0.80) |  | o1-preview | /C0 0.05 (0.32) | /C0 0.9% |
| Draft motion to consolidate | 3.78 | 127 | Vincent AI | /C0 0.05 (0.15) | /C0 1.4% |
|  | (1.33) |  | o1-preview | /C0 0.27 (0.30) | /C0 7.2% |
| Draft persuasive letter | 3.44 | 126 | Vincent AI | /C0 0.05 (0.15) | /C0 1.5% |
|  | (1.89) |  | o1-preview | 0.85*** (0.29) | +24.6% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Accuracy score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Accuracy observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 6 (p. 15) — Treatment Effects on Task-Level Analysis

Cells found on the page: 48/48 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect SE | % change |
|---|---|---|---|---|---|
| Draft client email | 3.64 | 135 | Vincent AI | 0.04 (0.32) | +1.1% |
|  | (1.62) |  | o1-preview | /C0 0.02 (0.32) | /C0 0.5% |
| Draft legal memo | 3.16 | 125 | Vincent AI | 0.16 (0.32) | +5.0% |
|  | (1.13) |  | o1-preview | /C0 0.24 (0.33) | /C0 7.7% |
| Analysis of complaint | 4.62 | 127 | Vincent AI | 1.02*** (0.33) | +22.0% |
|  | (1.39) |  | o1-preview | 0.97*** (0.33) | +20.9% |
| Draft NDA | 4.93 | 127 | Vincent AI | /C0 0.66** (0.33) | /C0 13.3% |
|  | (0.91) |  | o1-preview | /C0 0.02 (0.32) | /C0 0.3% |
| Draft motion to consolidate | 3.42 | 127 | Vincent AI | 0.16 (0.32) | +4.8% |
|  | (1.29) |  | o1-preview | 0.16 (0.33) | +4.7% |
| Draft persuasive letter | 3.46 | 126 | Vincent AI | 0.35 (0.33) | +10.2% |
|  | (1.85) |  | o1-preview | 1.38*** (0.33) | +39.8% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Analysis score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Analysis observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 7 (p. 15) — Treatment Effects on Task-Level Organization

Cells found on the page: 48/48 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect SE | % change |
|---|---|---|---|---|---|
| Draft client email | 4.05 | 135 | Vincent AI | 0.08 (0.32) | +2.1% |
|  | (1.60) |  | o1-preview | 0.49 (0.32) | +12.1% |
| Draft legal memo | 4.14 | 125 | Vincent AI | /C0 0.07 (0.32) | /C0 1.8% |
|  | (1.57) |  | o1-preview | 0.19 (0.33) | +4.6% |
| Analysis of complaint | 4.80 | 127 | Vincent AI | 1.16*** (0.33) | +24.2% |
|  | (1.26) |  | o1-preview | 1.05*** (0.33) | +21.8% |
| Draft NDA | 5.05 | 127 | Vincent AI | /C0 0.49 (0.33) | /C0 9.7% |
|  | (0.79) |  | o1-preview | /C0 0.11 (0.32) | /C0 2.2% |
| Draft motion to consolidate | 3.47 | 127 | Vincent AI | 0.63* (0.32) | +18.2% |
|  | (1.39) |  | o1-preview | 0.81** (0.33) | +23.3% |
| Draft persuasive letter | 4.00 | 126 | Vincent AI | 0.18 (0.33) | +4.5% |
|  | (1.99) |  | o1-preview | 1.51*** (0.33) | +37.9% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Organization score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Organization observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 8 (p. 16) — Treatment Effects on Task-Level Clarity

Cells found on the page: 48/48 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect SE | % change |
|---|---|---|---|---|---|
| Draft client email | 4.11 | 135 | Vincent AI | 0.58* (0.32) | +14.2% |
|  | (1.47) |  | o1-preview | 1.27*** (0.32) | +30.9% |
| Draft legal memo | 3.35 | 125 | Vincent AI | 0.55* (0.32) | +16.6% |
|  | (1.33) |  | o1-preview | 0.16 (0.33) | +4.8% |
| Analysis of complaint | 5.05 | 127 | Vincent AI | 0.84** (0.33) | +16.7% |
|  | (1.15) |  | o1-preview | 0.71** (0.33) | +14.0% |
| Draft NDA | 5.14 | 127 | Vincent AI | /C0 0.46 (0.33) | /C0 8.9% |
|  | (0.77) |  | o1-preview | /C0 0.07 (0.32) | /C0 1.4% |
| Draft motion to consolidate | 3.42 | 126 | Vincent AI | 0.33 (0.32) | +9.5% |
|  | (0.84) |  | o1-preview | 0.16 (0.33) | +4.5% |
| Draft persuasive letter | 4.44 | 126 | Vincent AI | 0.88*** (0.33) | +19.8% |
|  | (1.41) |  | o1-preview | 1.29*** (0.33) | +29.0% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Clarity score (on the 1 –7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Clarity observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 9 (p. 16) — Treatment Effects on Task-Level Professionalism

Cells found on the page: 48/48 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect SE | % change |
|---|---|---|---|---|---|
| Draft client email | 4.30 | 135 | Vincent AI | 0.36 (0.32) | +8.3% |
|  | (1.95) |  | o1-preview | 1.26*** (0.32) | +29.3% |
| Draft legal memo | 3.63 | 125 | Vincent AI | 0.44 (0.32) | +12.1% |
|  | (1.56) |  | o1-preview | 0.68** (0.33) | +18.6% |
| Analysis of complaint | 4.83 | 127 | Vincent AI | 1.41*** (0.33) | +29.2% |
|  | (1.52) |  | o1-preview | 1.40*** (0.33) | +28.9% |
| Draft NDA | 5.58 | 127 | Vincent AI | /C0 0.33 (0.33) | /C0 6.0% |
|  | (0.91) |  | o1-preview | /C0 0.18 (0.32) | /C0 3.2% |
| Draft motion to consolidate | 3.40 | 127 | Vincent AI | 0.35 (0.32) | +10.2% |
|  | (1.57) |  | o1-preview | 0.82** (0.33) | +24.2% |
| Draft persuasive letter | 4.23 | 126 | Vincent AI | 0.40 (0.33) | +9.5% |
|  | (1.97) |  | o1-preview | 1.75*** (0.33) | +41.3% |

*Notes:* Notes. Effects are shown as absolute changes in the mean Professionalism score (on the 1–7 scale) relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing Professionalism observations for the corresponding task. Sample sizes may differ across Tables 5–9 because task completion and attribute scoring vary across tasks and attributes. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Table 10 (p. 18) — Treatment Effects on Task Time Spent (Share of Allotted Time)

Cells found on the page: 48/48 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect SE | % change |
|---|---|---|---|---|---|
| Draft client email | 0.84 | 134 | Vincent AI | /C0 0.17*** (0.03) | /C0 20.2% |
|  | (0.16) |  | o1-preview | /C0 0.05 (0.06) | /C0 6.4% |
| Draft legal memo | 0.76 | 124 | Vincent AI | /C0 0.18*** (0.05) | /C0 23.5% |
|  | (0.19) |  | o1-preview | /C0 0.20*** (0.06) | /C0 25.7% |
| Analysis of complaint | 0.89 | 126 | Vincent AI | /C0 0.25*** (0.05) | /C0 27.6% |
|  | (0.14) |  | o1-preview | /C0 0.22*** (0.05) | /C0 25.1% |
| Draft NDA | 0.54 | 127 | Vincent AI | /C0 0.06 (0.06) | /C0 11.9% |
|  | (0.25) |  | o1-preview | /C0 0.02 (0.05) | /C0 3.9% |
| Draft motion to consolidate | 0.64 | 127 | Vincent AI | /C0 0.17*** (0.03) | /C0 26.5% |
|  | (0.27) |  | o1-preview | /C0 0.21*** (0.05) | /C0 33.0% |
| Draft persuasive letter | 0.74 | 126 | Vincent AI | /C0 0.17*** (0.03) | /C0 22.9% |
|  | (0.24) |  | o1-preview | /C0 0.16*** (0.05) | /C0 22.1% |

*Notes:* Notes. Effects are shown as absolute changes in the fraction of the task’s allotted time that the participant spent relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing time-spent observations for the corresponding task. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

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

Cells found on the page: 48/48 (table_cells).

| Task | No AI Mean (SD) | N | AI tool | Effect SE | % change |
|---|---|---|---|---|---|
| Draft client email | 23.57 | 134 | Vincent AI | 17.16*** (3.21) | +72.8% |
|  | (10.70) |  | o1-preview | 4.97 (6.50) | +21.1% |
| Draft legal memo | 24.08 | 124 | Vincent AI | 19.27*** (6.00) | +80.0% |
|  | (10.02) |  | o1-preview | 25.86*** (7.23) | +107.4% |
| Analysis of complaint | 28.55 | 126 | Vincent AI | 26.08*** (8.80) | +91.4% |
|  | (9.63) |  | o1-preview | 22.07*** (6.35) | +77.3% |
| Draft NDA | 67.12 | 127 | Vincent AI | 15.72 (13.45) | +23.4% |
|  | (50.93) |  | o1-preview | 3.24 (10.53) | +4.8% |
| Draft motion to consolidate | 35.18 | 127 | Vincent AI | 17.16*** (3.21) | +48.8% |
|  | (24.05) |  | o1-preview | 32.11*** (9.92) | +91.3% |
| Draft persuasive letter | 28.93 | 126 | Vincent AI | 17.16*** (3.21) | +59.3% |
|  | (13.15) |  | o1-preview | 38.01*** (12.81) | +131.4% |

*Notes:* Notes. Effects are shown as absolute changes in task productivity, deﬁned as the sum of the ﬁve quality attribute scores divided by the fraction of the task’s allotted time that the participant spent, relative to the No AI condition. Each row reports results for a single legal task. Standard errors are clustered at the participant level. All estimates are from speci ﬁcations that include participant ﬁxed effects. N denotes the number of participants contributing valid quality and time-spent observations for the corresponding task. These estimates are not adjusted for multiple hypothesis testing. *** p < 0.01,** p < 0.05, * p < 0.1.

### Figure 1 (p. 11) — Total Score Distributions, Draft Client Email.

This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Client Email task by AI condition.

| label | value |
|---|---|
| allowable score range | 0-35 |
| Total N | 135 |

Numbers found on the page: 2/2.

### Figure 2 (p. 12) — Total Score Distributions, Draft Legal Memo.

This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Legal Memo task by AI condition.

| label | value |
|---|---|
| allowable score range | 0-35 |
| Total N | 125 |

Numbers found on the page: 2/2.

### Figure 3 (p. 12) — Total Score Distributions, Analysis of Complaint.

This ﬁgure displays kernel-smoothed distributions of total scores for the Analysis of Complaint task by AI condition.

| label | value |
|---|---|
| allowable score range | 0-35 |
| Total N | 127 |

Numbers found on the page: 2/2.

### Figure 4 (p. 13) — Total Score Distributions, Draft NDA.

This ﬁgure displays kernel-smoothed distributions of total scores for the Draft NDA task by AI condition.

| label | value |
|---|---|
| allowable score range | 0-35 |
| Total N | 127 |

Numbers found on the page: 2/2.

### Figure 5 (p. 13) — Total Score Distributions, Draft Motion to Consolidate.

This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Motion to Consolidate task by AI condition.

| label | value |
|---|---|
| allowable score range | 0-35 |
| Total N | 127 |

Numbers found on the page: 2/2.

### Figure 6 (p. 14) — Total Score Distributions, Draft Persuasive Letter.

This ﬁgure displays kernel-smoothed distributions of total scores for the Draft Persuasive Letter task by AI condition.

| label | value |
|---|---|
| allowable score range | 0-35 |
| Total N | 126 |

Numbers found on the page: 2/2.

### Figure 7 (p. 17) — Hallucinations.

This ﬁgure reports the number of submissions by task and AI condition in which at least one hallucination was identiﬁed.

### Figure 8 (p. 19) — Time Spent Distributions, Draft Client Email.

This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Client Email task by AI condition.

| label | value |
|---|---|
| time limit | 0-60 minutes |
| Total N | 134 |

Numbers found on the page: 2/2.

### Figure 9 (p. 19) — Time Spent Distributions, Draft Legal Memo.

This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Legal Memo task by AI condition.

| label | value |
|---|---|
| time limit | 0-240 minutes |
| Total N | 124 |

Numbers found on the page: 2/2.

### Figure 10 (p. 20) — Time Spent Distributions, Analysis of Complaint.

This ﬁgure displays kernel-smoothed distributions of time spent on the Analysis of Complaint task by AI condition.

| label | value |
|---|---|
| time limit | 0-120 minutes |
| Total N | 126 |

Numbers found on the page: 2/2.

### Figure 11 (p. 20) — Time Spent Distributions, Draft NDA.

This ﬁgure displays kernel-smoothed distributions of time spent on the Draft NDA task by AI condition.

| label | value |
|---|---|
| time limit | 0-180 minutes |
| Total N | 127 |

Numbers found on the page: 2/2.

### Figure 12 (p. 21) — Time Spent Distributions, Draft Motion to Consolidate.

This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Motion to Consolidate task by AI condition.

| label | value |
|---|---|
| time limit | 0-150 minutes |
| Total N | 127 |

Numbers found on the page: 2/2.

### Figure 13 (p. 21) — Time Spent Distributions, Draft Persuasive Letter.

This ﬁgure displays kernel-smoothed distributions of time spent on the Draft Persuasive Letter task by AI condition.

| label | value |
|---|---|
| time limit | 0-150 minutes |
| Total N | 126 |

Numbers found on the page: 2/2.

### Figure 14 (p. 23) — Productivity and First-Year Law School GPA, o1-preview.

This ﬁgure plots participant-level productivity against ﬁrst-year law school GPA.

| label | value |
|---|---|
| Total N | 122 |

Numbers found on the page: 1/1.

### Figure 15 (p. 24) — Total Score and First-Year Law School GPA, o1-preview.

This ﬁgure plots participant-level total score against ﬁrst-year law school GPA.

| label | value |
|---|---|
| Total N | 122 |

Numbers found on the page: 1/1.

### Figure 16 (p. 25) — Productivity and First-Year Law School GPA, Vincent AI.

This ﬁgure plots participant-level productivity against ﬁrst-year law school GPA.

| label | value |
|---|---|
| Total N | 122 |

Numbers found on the page: 1/1.

### Figure 17 (p. 26) — Total Score and First-Year Law School GPA, Vincent AI.

This ﬁgure plots participant-level total score against ﬁrst-year law school GPA.

| label | value |
|---|---|
| Total N | 122 |

Numbers found on the page: 1/1.

### Figure 18 (p. 27) — Change in Standardized Performance Relative to No-AI Benchmark, o1-preview.

This ﬁgure plots each participant ’s average standardized performance on tasks completed without AI assistance (x-axis) against the participant’s average change in standardized performance when using o1-preview (y-axis).

| label | value |
|---|---|
| Total N | 122 |

Numbers found on the page: 1/1.

### Figure 19 (p. 28) — Change in Standardized Performance Relative to No-AI Benchmark, Vincent AI.

This ﬁgure plots each participant’s average standardized performance on tasks completed without AI assistance ( x-axis) against the participant ’s average change in standardized performance when using Vincent AI ( y-axis).

| label | value |
|---|---|
| Total N | 122 |

Numbers found on the page: 1/1.

### Figure 20 (p. 29) — Self-Reported Experiences with o1-preview and Vincent AI.

This ﬁgure reports mean participant ratings on post-experiment survey questions assessing perceived quality impact, perceived speed impact, self-reported satisfaction, self-assessed improvement, intended future use, and perceived helpfulness of the two AI tools.

| label | value |
|---|---|
| scale | 1-5 |
| Total N ranges from | 113 |
| Total N ranges to | 114 |

Numbers found on the page: 3/3.

### Figure 21 (p. 29) — Perceived Helpfulness by Task and AI Tool.

This ﬁgure reports mean participant ratings of the perceived helpfulness of o1-preview and Vincent AI for each of the six assigned tasks.

| label | value |
|---|---|
| scale | 1-5 |
| Total N ranges from | 35 |
| Total N ranges to | 41 |

Numbers found on the page: 3/3.

### Numbers stated in the text

- p. 4 ✓ “Our study evaluates the performance of 137 law students from the University of Minnesota and the University of Michigan on various legal tasks with or without access to AI tools.” — Sample size of law students evaluated in the study.
- p. 4 ✓ “For two tasks, participants received no AI assistance; for two, they had access to the mid-2024 version of Vincent AI, a leading tool that integrates RAG and automated prompting assistance; and for the remaining two, they worked with an early AI reasoning model (o1-preview).” — Distribution of tasks across AI assistance conditions.
- p. 4 ✓ “On the other hand, Vincent AI-supported work appears to contain fewer “hallucinated” citations to nonexistent source materials (3 total) than work produced using o1-preview (11 total).” — Number of hallucinated citations by AI tool.
- p. 6 ✓ “Of these students, 153 formally enrolled in the study, 125 students completed all tasks, and 137 completed at least one task.” — Number of students enrolled and completing tasks.
- p. 9 ✓ “Weighting all tasks and attributes equally, we ﬁnd that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” — Overall improvement in work-product quality points.
- p. 9 ✓ “Relative to control-group standard deviations, access to Vincent AI improves quality by roughly 0.15 to 0.20 standard deviations, while o1-preview produces gains of approximately 0.30 to 0.35 standard deviations.” — Standardized quality gains for Vincent AI and o1-preview.
- p. 9 ✓ “For example, in Table 9 ,w e ﬁnd evidence that o1-preview improves Professionalism on the analyzing a complaint task by nearly a full standard deviation (0.92 SD improvement), an effect size consistent with moving a lawyer from the 50th percentile to roughly the mid-80s to high-80s in terms of quality (a striking improvement in practical terms and entirely separate from accompanying speed gains).” — Effect of o1-preview on Professionalism in analyzing a complaint.
- p. 17 ✓ “Indeed, we identiﬁed fewer hallucinations in tasks completed with Vincent AI (3 total) than in those completed without any AI assistance at all (4 total).” — Comparison of hallucinations with Vincent AI versus no AI.
- p. 17 ✓ “By contrast, tasks completed with o1-preview exhibit a substantially higher absolute number of hallucinations (11 total).” — Number of hallucinations in tasks using o1-preview.
- p. 17 ✓ “Choi et al. (2024) report that access to GPT-4 reduces the time needed to complete realistic lawyering tasks by 12 to 32%.” — Prior findings on time reduction from GPT-4.
- p. 17 ✓ “Under the participant ﬁxed-effects speci ﬁcation, both Vincent AI and o1-preview reduce time use by roughly 20 –28% on ﬁve of the six tasks we evaluate, with the lone exception of Draft NDA, where neither tool appears to meaningfully affect time spent.” — Reduction in time use from using Vincent AI and o1-preview.
- p. 18 ✓ “Access to Vincent AI generates substantial improvements on ﬁve of the six tasks, ranging from roughly +50% to +110%.” — Productivity improvements from Vincent AI.
- p. 18 ✓ “Access to o1-preview produces comparably large and, on several tasks, even larger gains, improving productivity on four tasks with increases of about +75% to +130%.” — Productivity improvements from o1-preview.
- p. 22 ✓ “Although the overall number of hallucinated citations was very small (18 across all treatment groups on a total of 768 tasks), the pattern of inaccuracies was clear.” — Total number of hallucinated citations across all tasks.

## c. The estimates mapped to the estimands

### E1 — In All tasks pooled, Vincent AI versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | Table 2, col With participant FEs, row Vincent AI | With participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.27*** | 0.27 | mean_difference | points | 0.1 |  |  | <0.01 |  | participant level | p. 9 ✓ “Vincent AI 0.27*** (0.10)” |  |

*Why est_E1_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E2 — In All tasks pooled, o1-preview versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | Table 2, col With participant FEs, row o1-preview | With participant fixed effects |  | 4.14 | 1.6 |  |  |  | 3834 | 0.53*** | 0.53 | mean_difference | points | 0.09 |  |  | <0.01 |  | participant level | p. 9 ✓ “o1-preview 0.53*** (0.09)” |  |

*Why est_E2_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E3 — In All tasks pooled, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | Table 3, col With participant FEs, row Vincent AI | With participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.03 | 0.03 | mean_difference | points | 0.11 |  |  |  |  | participant level | p. 10 ✓ “Accuracy 4.03 767 Vincent AI 0.01 (0.10) 0.03 (0.11” |  |

*Why est_E3_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E4 — In All tasks pooled, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_main | main | Table 3, col With participant FEs, row Vincent AI | With participant fixed effects |  | 3.87 | 1.53 |  |  |  | 767 | 0.17 | 0.17 | mean_difference | points | 0.11 |  |  |  |  | participant level | p. 10 ✓ “Analysis 3.87 767 Vincent AI 0.16 (0.12) 0.17 (0.11” |  |

*Why est_E4_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E5 — In All tasks pooled, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_main | main | Table 3, col With participant FEs, row Vincent AI | With participant fixed effects |  | 4.25 | 1.55 |  |  |  | 767 | 0.25* | 0.25 | mean_difference | points | 0.13 |  |  | <0.1 |  | participant level | p. 10 ✓ “Organization 4.25 767 Vincent AI 0.23 ∗ (0.13) 0.25 ∗ (0.13” |  |

*Why est_E5_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E6 — In All tasks pooled, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_main | main | Table 3, col With participant FEs, row Vincent AI | With participant fixed effects |  | 4.24 | 1.37 |  |  |  | 766 | 0.47*** | 0.47 | mean_difference | points | 0.1 |  |  | <0.01 |  | participant level | p. 10 ✓ “Clarity 4.24 766 Vincent AI 0.46 ∗∗∗ (0.09) 0.47 ∗∗∗ (0.10” |  |

*Why est_E6_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E7 — In All tasks pooled, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_main | main | Table 3, col With participant FEs, row Vincent AI | With participant fixed effects |  | 4.32 | 1.76 |  |  |  | 767 | 0.43*** | 0.43 | mean_difference | points | 0.14 |  |  | <0.01 |  | participant level | p. 10 ✓ “Professionalism 4.32 767 Vincent AI 0.42 ∗∗∗ (0.14) 0.43 ∗∗∗ (0.14” |  |

*Why est_E7_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E8 — In All tasks pooled, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_main | main | Table 3, col With participant FEs, row o1-preview | With participant fixed effects |  | 4.03 | 1.71 |  |  |  | 767 | 0.10 | 0.1 | mean_difference | points | 0.12 |  |  |  |  | participant level | p. 10 ✓ “o1-preview 0.10 (0.12)” |  |

*Why est_E8_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E9 — In All tasks pooled, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_main | main | Table 3, col With participant FEs, row o1-preview | With participant fixed effects |  | 3.87 | 1.53 |  |  |  | 767 | 0.36*** | 0.36 | mean_difference | points | 0.11 |  |  | <0.01 |  | participant level | p. 10 ✓ “o1-preview 0.36 ∗∗∗ (0.11)” |  |

*Why est_E9_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E10 — In All tasks pooled, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_main | main | Table 3, col With participant FEs, row o1-preview | With participant fixed effects |  | 4.25 | 1.55 |  |  |  | 767 | 0.63*** | 0.63 | mean_difference | points | 0.12 |  |  | <0.01 |  | participant level | p. 10 ✓ “o1-preview 0.63 ∗∗∗ (0.12)” |  |

*Why est_E10_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E11 — In All tasks pooled, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_main | main | Table 3, col With participant FEs, row o1-preview | With participant fixed effects |  | 4.24 | 1.37 |  |  |  | 766 | 0.61*** | 0.61 | mean_difference | points | 0.1 |  |  | <0.01 |  | participant level | p. 10 ✓ “o1-preview 0.61 ∗∗∗ (0.10)” |  |

*Why est_E11_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E12 — In All tasks pooled, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_main | main | Table 3, col With participant FEs, row o1-preview | With participant fixed effects |  | 4.32 | 1.76 |  |  |  | 767 | 0.95*** | 0.95 | mean_difference | points | 0.13 |  |  | <0.01 |  | participant level | p. 10 ✓ “o1-preview 0.95 ∗∗∗ (0.13)” |  |

*Why est_E12_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E13 — In Draft client email, Vincent AI versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_main | main | Table 4, col With participant FEs, row Vincent AI | With participant fixed effects |  | 3.86 | 1.7 |  |  |  | 675 | 0.28* | 0.28 | mean_difference | points | 0.16 |  |  | <0.1 |  | participant level | p. 11 ✓ “Draft client email 3.86 675 Vincent AI 0.68** (0.30) 0.28* (0.16” |  |

*Why est_E13_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E14 — In Draft client email, o1-preview versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_main | main | Table 4, col With participant FEs, row o1-preview | With participant fixed effects |  | 3.86 | 1.7 |  |  |  | 675 | 0.56* | 0.56 | mean_difference | points | 0.29 |  |  | <0.1 |  | participant level | p. 11 ✓ “o1-preview 0.56* (0.29)” |  |

*Why est_E14_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E15 — In Draft legal memo, Vincent AI versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_main | main | Table 4, col With participant FEs, row Vincent AI | With participant fixed effects |  | 3.46 | 1.41 |  |  |  | 625 | 0.23 | 0.23 | mean_difference | points | 0.23 |  |  |  |  | participant level | p. 11 ✓ “Draft legal memo 3.46 625 Vincent AI 0.38 (0.23) 0.23” |  |

*Why est_E15_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E16 — In Draft legal memo, o1-preview versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_main | main | Table 4, col With participant FEs, row o1-preview | With participant fixed effects |  | 3.46 | 1.41 |  |  |  | 625 | 0.10 | 0.1 | mean_difference | points | 0.28 |  |  |  |  | participant level | p. 11 ✓ “o1-preview 0.10 (0.28)” |  |

*Why est_E16_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E17 — In Analysis of complaint, Vincent AI versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_main | main | Table 4, col With participant FEs, row Vincent AI | With participant fixed effects |  | 4.88 | 1.32 |  |  |  | 635 | 1.00*** | 1.0 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 11 ✓ “Analysis of complaint 4.88 635 Vincent AI 0.39* (0.22) 1.00*** (0.33” |  |

*Why est_E17_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E18 — In Analysis of complaint, o1-preview versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_main | main | Table 4, col With participant FEs, row o1-preview | With participant fixed effects |  | 4.88 | 1.32 |  |  |  | 635 | 0.94*** | 0.94 | mean_difference | points | 0.3 |  |  | <0.01 |  | participant level | p. 11 ✓ “o1-preview 0.94*** (0.30)” |  |

*Why est_E18_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E19 — In Draft NDA, Vincent AI versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_main | main | Table 4, col With participant FEs, row Vincent AI | With participant fixed effects |  | 5.28 | 0.88 |  |  |  | 635 | -0.43 | -0.43 | mean_difference | points | 0.3 |  |  |  |  | participant level | p. 11 ✓ “Draft NDA 5.28 635 Vincent AI 0.01 (0.16) /C0 0.43 (0.30” |  |

*Why est_E19_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E20 — In Draft NDA, o1-preview versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_main | main | Table 4, col With participant FEs, row o1-preview | With participant fixed effects |  | 5.28 | 0.88 |  |  |  | 635 | -0.08 | -0.08 | mean_difference | points | 0.29 |  |  |  |  | participant level | p. 11 ✓ “o1-preview /C0 0.08 (0.29)” |  |

*Why est_E20_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E21 — In Draft motion to consolidate, Vincent AI versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_main | main | Table 4, col With participant FEs, row Vincent AI | With participant fixed effects |  | 3.5 | 1.3 |  |  |  | 634 | 0.28* | 0.28 | mean_difference | points | 0.16 |  |  | <0.1 |  | participant level | p. 11 ✓ “Draft motion to consolidate 3.50 634 Vincent AI 0.42* (0.25) 0.28* (0.16” |  |

*Why est_E21_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E22 — In Draft motion to consolidate, o1-preview versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_main | main | Table 4, col With participant FEs, row o1-preview | With participant fixed effects |  | 3.5 | 1.3 |  |  |  | 634 | 0.41 | 0.41 | mean_difference | points | 0.27 |  |  |  |  | participant level | p. 11 ✓ “o1-preview 0.41 (0.27)” |  |

*Why est_E22_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E23 — In Draft persuasive letter, Vincent AI versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_main | main | Table 4, col With participant FEs, row Vincent AI | With participant fixed effects |  | 3.91 | 1.86 |  |  |  | 630 | 0.28* | 0.28 | mean_difference | points | 0.16 |  |  | <0.1 |  | participant level | p. 11 ✓ “Draft persuasive letter 3.91 630 Vincent AI 0.35 (0.34) 0.28* (0.16” |  |

*Why est_E23_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E24 — In Draft persuasive letter, o1-preview versus No AI on Overall performance, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_main | main | Table 4, col With participant FEs, row o1-preview | With participant fixed effects |  | 3.91 | 1.86 |  |  |  | 630 | 1.28*** | 1.28 | mean_difference | points | 0.3 |  |  | <0.01 |  | participant level | p. 11 ✓ “o1-preview 1.28*** (0.30)” |  |

*Why est_E24_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E25 — In Draft client email, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_main | main | Table 5, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.25 | 1.71 |  |  |  | 135 | -0.05 | -0.05 | mean_difference | points | 0.15 |  |  |  |  | participant level | p. 14 ✓ “Draft client email 3.25 135 Vincent AI /C0 0.05 (0.15)” |  |

*Why est_E25_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E26 — In Draft client email, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26_main | main | Table 5, col Effect SE, row o1-preview | With participant fixed effects |  | 3.25 | 1.71 |  |  |  | 135 | -0.21 | -0.21 | mean_difference | points | 0.29 |  |  |  |  | participant level | p. 14 ✓ “o1-preview /C0 0.21 (0.29)” |  |

*Why est_E26_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E27 — In Draft legal memo, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_main | main | Table 5, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.02 | 1.2 |  |  |  | 125 | 0.09 | 0.09 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 14 ✓ “Draft legal memo 3.02 125 Vincent AI 0.09 (0.32)” |  |

*Why est_E27_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E28 — In Draft legal memo, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_main | main | Table 5, col Effect SE, row o1-preview | With participant fixed effects |  | 3.02 | 1.2 |  |  |  | 125 | -0.67** | -0.67 | mean_difference | points | 0.33 |  |  | <0.05 |  | participant level | p. 14 ✓ “o1-preview /C0 0.67** (0.33)” |  |

*Why est_E28_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E29 — In Analysis of complaint, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_main | main | Table 5, col Effect SE, row Vincent AI | With participant fixed effects |  | 5.1 | 1.26 |  |  |  | 127 | 0.95*** | 0.95 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 14 ✓ “Analysis of complaint 5.10 127 Vincent AI 0.95*** (0.33)” |  |

*Why est_E29_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E30 — In Analysis of complaint, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_main | main | Table 5, col Effect SE, row o1-preview | With participant fixed effects |  | 5.1 | 1.26 |  |  |  | 127 | 0.98*** | 0.98 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 14 ✓ “o1-preview 0.98*** (0.33)” |  |

*Why est_E30_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E31 — In Draft NDA, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_main | main | Table 5, col Effect SE, row Vincent AI | With participant fixed effects |  | 5.7 | 0.8 |  |  |  | 127 | -0.60* | -0.6 | mean_difference | points | 0.33 |  |  | <0.1 |  | participant level | p. 14 ✓ “Draft NDA 5.70 127 Vincent AI /C0 0.60* (0.33)” |  |

*Why est_E31_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E32 — In Draft NDA, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32_main | main | Table 5, col Effect SE, row o1-preview | With participant fixed effects |  | 5.7 | 0.8 |  |  |  | 127 | -0.05 | -0.05 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 14 ✓ “o1-preview /C0 0.05 (0.32)” |  |

*Why est_E32_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E33 — In Draft motion to consolidate, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_main | main | Table 5, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.78 | 1.33 |  |  |  | 127 | -0.05 | -0.05 | mean_difference | points | 0.15 |  |  |  |  | participant level | p. 14 ✓ “Draft motion to consolidate 3.78 127 Vincent AI /C0 0.05 (0.15)” |  |

*Why est_E33_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E34 — In Draft motion to consolidate, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_main | main | Table 5, col Effect SE, row o1-preview | With participant fixed effects |  | 3.78 | 1.33 |  |  |  | 127 | -0.27 | -0.27 | mean_difference | points | 0.3 |  |  |  |  | participant level | p. 14 ✓ “o1-preview /C0 0.27 (0.30)” |  |

*Why est_E34_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E35 — In Draft persuasive letter, Vincent AI versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_main | main | Table 5, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.44 | 1.89 |  |  |  | 126 | -0.05 | -0.05 | mean_difference | points | 0.15 |  |  |  |  | participant level | p. 14 ✓ “Draft persuasive letter 3.44 126 Vincent AI /C0 0.05 (0.15)” |  |

*Why est_E35_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E36 — In Draft persuasive letter, o1-preview versus No AI on Accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_main | main | Table 5, col Effect SE, row o1-preview | With participant fixed effects |  | 3.44 | 1.89 |  |  |  | 126 | 0.85*** | 0.85 | mean_difference | points | 0.29 |  |  | <0.01 |  | participant level | p. 14 ✓ “o1-preview 0.85*** (0.29)” |  |

*Why est_E36_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E37 — In Draft client email, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_main | main | Table 6, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.64 | 1.62 |  |  |  | 135 | 0.04 | 0.04 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft client email 3.64 135 Vincent AI 0.04 (0.32)” |  |

*Why est_E37_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E38 — In Draft client email, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_main | main | Table 6, col Effect SE, row o1-preview | With participant fixed effects |  | 3.64 | 1.62 |  |  |  | 135 | -0.02 | -0.02 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✓ “o1-preview /C0 0.02 (0.32)” |  |

*Why est_E38_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E39 — In Draft legal memo, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_main | main | Table 6, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.16 | 1.13 |  |  |  | 125 | 0.16 | 0.16 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft legal memo 3.16 125 Vincent AI 0.16 (0.32)” |  |

*Why est_E39_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E40 — In Draft legal memo, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40_main | main | Table 6, col Effect SE, row o1-preview | With participant fixed effects |  | 3.16 | 1.13 |  |  |  | 125 | -0.24 | -0.24 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “o1-preview /C0 0.24 (0.33)” |  |

*Why est_E40_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E41 — In Analysis of complaint, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_main | main | Table 6, col Effect SE, row Vincent AI | With participant fixed effects |  | 4.62 | 1.39 |  |  |  | 127 | 1.02*** | 1.02 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 15 ✓ “Analysis of complaint 4.62 127 Vincent AI 1.02*** (0.33)” |  |

*Why est_E41_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E42 — In Analysis of complaint, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_main | main | Table 6, col Effect SE, row o1-preview | With participant fixed effects |  | 4.62 | 1.39 |  |  |  | 127 | 0.97*** | 0.97 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 15 ✓ “o1-preview 0.97*** (0.33)” |  |

*Why est_E42_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E43 — In Draft NDA, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_main | main | Table 6, col Effect SE, row Vincent AI | With participant fixed effects |  | 4.93 | 0.91 |  |  |  | 127 | -0.66** | -0.66 | mean_difference | points | 0.33 |  |  | <0.05 |  | participant level | p. 15 ✓ “Draft NDA 4.93 127 Vincent AI /C0 0.66** (0.33)” |  |

*Why est_E43_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E44 — In Draft NDA, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_main | main | Table 6, col Effect SE, row o1-preview | With participant fixed effects |  | 4.93 | 0.91 |  |  |  | 127 | -0.02 | -0.02 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✓ “o1-preview /C0 0.02 (0.32)” |  |

*Why est_E44_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E45 — In Draft motion to consolidate, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_main | main | Table 6, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.42 | 1.29 |  |  |  | 127 | 0.16 | 0.16 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft motion to consolidate 3.42 127 Vincent AI 0.16 (0.32)” |  |

*Why est_E45_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E46 — In Draft motion to consolidate, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_main | main | Table 6, col Effect SE, row o1-preview | With participant fixed effects |  | 3.42 | 1.29 |  |  |  | 127 | 0.16 | 0.16 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “o1-preview 0.16 (0.33)” |  |

*Why est_E46_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E47 — In Draft persuasive letter, Vincent AI versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47_main | main | Table 6, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.46 | 1.85 |  |  |  | 126 | 0.35 | 0.35 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “Draft persuasive letter 3.46 126 Vincent AI 0.35 (0.33)” |  |

*Why est_E47_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E48 — In Draft persuasive letter, o1-preview versus No AI on Analysis, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E48_main | main | Table 6, col Effect SE, row o1-preview | With participant fixed effects |  | 3.46 | 1.85 |  |  |  | 126 | 1.38*** | 1.38 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 15 ✓ “o1-preview 1.38*** (0.33)” |  |

*Why est_E48_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E49 — In Draft client email, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49_main | main | Table 7, col Effect SE, row Vincent AI | With participant fixed effects |  | 4.05 | 1.6 |  |  |  | 135 | 0.08 | 0.08 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft client email 4.05 135 Vincent AI 0.08 (0.32)” |  |

*Why est_E49_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E50 — In Draft client email, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50_main | main | Table 7, col Effect SE, row o1-preview | With participant fixed effects |  | 4.05 | 1.6 |  |  |  | 135 | 0.49 | 0.49 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✓ “o1-preview 0.49 (0.32)” |  |

*Why est_E50_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E51 — In Draft legal memo, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51_main | main | Table 7, col Effect SE, row Vincent AI | With participant fixed effects |  | 4.14 | 1.57 |  |  |  | 125 | -0.07 | -0.07 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✓ “Draft legal memo 4.14 125 Vincent AI /C0 0.07 (0.32)” |  |

*Why est_E51_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E52 — In Draft legal memo, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52_main | main | Table 7, col Effect SE, row o1-preview | With participant fixed effects |  | 4.14 | 1.57 |  |  |  | 125 | 0.19 | 0.19 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “o1-preview 0.19 (0.33)” |  |

*Why est_E52_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E53 — In Analysis of complaint, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53_main | main | Table 7, col Effect SE, row Vincent AI | With participant fixed effects |  | 4.8 | 1.26 |  |  |  | 127 | 1.16*** | 1.16 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 15 ✓ “Analysis of complaint 4.80 127 Vincent AI 1.16*** (0.33)” |  |

*Why est_E53_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E54 — In Analysis of complaint, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54_main | main | Table 7, col Effect SE, row o1-preview | With participant fixed effects |  | 4.8 | 1.26 |  |  |  | 127 | 1.05*** | 1.05 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 15 ✓ “o1-preview 1.05*** (0.33)” |  |

*Why est_E54_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E55 — In Draft NDA, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55_main | main | Table 7, col Effect SE, row Vincent AI | With participant fixed effects |  | 5.05 | 0.79 |  |  |  | 127 | -0.49 | -0.49 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “Draft NDA 5.05 127 Vincent AI /C0 0.49 (0.33)” |  |

*Why est_E55_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E56 — In Draft NDA, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56_main | main | Table 7, col Effect SE, row o1-preview | With participant fixed effects |  | 5.05 | 0.79 |  |  |  | 127 | -0.11 | -0.11 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 15 ✓ “o1-preview /C0 0.11 (0.32)” |  |

*Why est_E56_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E57 — In Draft motion to consolidate, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57_main | main | Table 7, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.47 | 1.39 |  |  |  | 127 | 0.63* | 0.63 | mean_difference | points | 0.32 |  |  | <0.1 |  | participant level | p. 15 ✓ “Draft motion to consolidate 3.47 127 Vincent AI 0.63* (0.32)” |  |

*Why est_E57_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E58 — In Draft motion to consolidate, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E58_main | main | Table 7, col Effect SE, row o1-preview | With participant fixed effects |  | 3.47 | 1.39 |  |  |  | 127 | 0.81** | 0.81 | mean_difference | points | 0.33 |  |  | <0.05 |  | participant level | p. 15 ✓ “o1-preview 0.81** (0.33)” |  |

*Why est_E58_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E59 — In Draft persuasive letter, Vincent AI versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59_main | main | Table 7, col Effect SE, row Vincent AI | With participant fixed effects |  | 4.0 | 1.99 |  |  |  | 126 | 0.18 | 0.18 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 15 ✓ “Draft persuasive letter 4.00 126 Vincent AI 0.18 (0.33)” |  |

*Why est_E59_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E60 — In Draft persuasive letter, o1-preview versus No AI on Organization, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60_main | main | Table 7, col Effect SE, row o1-preview | With participant fixed effects |  | 4.0 | 1.99 |  |  |  | 126 | 1.51*** | 1.51 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 15 ✓ “o1-preview 1.51*** (0.33)” |  |

*Why est_E60_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E61 — In Draft client email, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61_main | main | Table 8, col Effect SE, row Vincent AI | With participant fixed effects |  | 4.11 | 1.47 |  |  |  | 135 | 0.58* | 0.58 | mean_difference | points | 0.32 |  |  | <0.1 |  | participant level | p. 16 ✓ “Draft client email 4.11 135 Vincent AI 0.58* (0.32)” |  |

*Why est_E61_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E62 — In Draft client email, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62_main | main | Table 8, col Effect SE, row o1-preview | With participant fixed effects |  | 4.11 | 1.47 |  |  |  | 135 | 1.27*** | 1.27 | mean_difference | points | 0.32 |  |  | <0.01 |  | participant level | p. 16 ✓ “o1-preview 1.27*** (0.32)” |  |

*Why est_E62_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E63 — In Draft legal memo, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E63_main | main | Table 8, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.35 | 1.33 |  |  |  | 125 | 0.55* | 0.55 | mean_difference | points | 0.32 |  |  | <0.1 |  | participant level | p. 16 ✓ “Draft legal memo 3.35 125 Vincent AI 0.55* (0.32)” |  |

*Why est_E63_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E64 — In Draft legal memo, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E64_main | main | Table 8, col Effect SE, row o1-preview | With participant fixed effects |  | 3.35 | 1.33 |  |  |  | 125 | 0.16 | 0.16 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 16 ✓ “o1-preview 0.16 (0.33)” |  |

*Why est_E64_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E65 — In Analysis of complaint, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E65_main | main | Table 8, col Effect SE, row Vincent AI | With participant fixed effects |  | 5.05 | 1.15 |  |  |  | 127 | 0.84** | 0.84 | mean_difference | points | 0.33 |  |  | <0.05 |  | participant level | p. 16 ✓ “Analysis of complaint 5.05 127 Vincent AI 0.84** (0.33)” |  |

*Why est_E65_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E66 — In Analysis of complaint, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E66_main | main | Table 8, col Effect SE, row o1-preview | With participant fixed effects |  | 5.05 | 1.15 |  |  |  | 127 | 0.71** | 0.71 | mean_difference | points | 0.33 |  |  | <0.05 |  | participant level | p. 16 ✓ “o1-preview 0.71** (0.33)” |  |

*Why est_E66_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E67 — In Draft NDA, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E67_main | main | Table 8, col Effect SE, row Vincent AI | With participant fixed effects |  | 5.14 | 0.77 |  |  |  | 127 | -0.46 | -0.46 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 16 ✓ “Draft NDA 5.14 127 Vincent AI /C0 0.46 (0.33)” |  |

*Why est_E67_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E68 — In Draft NDA, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E68_main | main | Table 8, col Effect SE, row o1-preview | With participant fixed effects |  | 5.14 | 0.77 |  |  |  | 127 | -0.07 | -0.07 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✓ “o1-preview /C0 0.07 (0.32)” |  |

*Why est_E68_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E69 — In Draft motion to consolidate, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E69_main | main | Table 8, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.42 | 0.84 |  |  |  | 126 | 0.33 | 0.33 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✓ “Draft motion to consolidate 3.42 126 Vincent AI 0.33 (0.32)” |  |

*Why est_E69_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E70 — In Draft motion to consolidate, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E70_main | main | Table 8, col Effect SE, row o1-preview | With participant fixed effects |  | 3.42 | 0.84 |  |  |  | 126 | 0.16 | 0.16 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 16 ✓ “o1-preview 0.16 (0.33)” |  |

*Why est_E70_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E71 — In Draft persuasive letter, Vincent AI versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E71_main | main | Table 8, col Effect SE, row Vincent AI | With participant fixed effects |  | 4.44 | 1.41 |  |  |  | 126 | 0.88*** | 0.88 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 16 ✓ “Draft persuasive letter 4.44 126 Vincent AI 0.88*** (0.33)” |  |

*Why est_E71_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E72 — In Draft persuasive letter, o1-preview versus No AI on Clarity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E72_main | main | Table 8, col Effect SE, row o1-preview | With participant fixed effects |  | 4.44 | 1.41 |  |  |  | 126 | 1.29*** | 1.29 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 16 ✓ “o1-preview 1.29*** (0.33)” |  |

*Why est_E72_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E73 — In Draft client email, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E73_main | main | Table 9, col Effect SE, row Vincent AI | With participant fixed effects |  | 4.3 | 1.95 |  |  |  | 135 | 0.36 | 0.36 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✓ “Draft client email 4.30 135 Vincent AI 0.36 (0.32)” |  |

*Why est_E73_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E74 — In Draft client email, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E74_main | main | Table 9, col Effect SE, row o1-preview | With participant fixed effects |  | 4.3 | 1.95 |  |  |  | 135 | 1.26*** | 1.26 | mean_difference | points | 0.32 |  |  | <0.01 |  | participant level | p. 16 ✓ “o1-preview 1.26*** (0.32)” |  |

*Why est_E74_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E75 — In Draft legal memo, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E75_main | main | Table 9, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.63 | 1.56 |  |  |  | 125 | 0.44 | 0.44 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✓ “Draft legal memo 3.63 125 Vincent AI 0.44 (0.32)” |  |

*Why est_E75_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E76 — In Draft legal memo, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E76_main | main | Table 9, col Effect SE, row o1-preview | With participant fixed effects |  | 3.63 | 1.56 |  |  |  | 125 | 0.68** | 0.68 | mean_difference | points | 0.33 |  |  | <0.05 |  | participant level | p. 16 ✓ “o1-preview 0.68** (0.33)” |  |

*Why est_E76_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E77 — In Analysis of complaint, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E77_main | main | Table 9, col Effect SE, row Vincent AI | With participant fixed effects |  | 4.83 | 1.52 |  |  |  | 127 | 1.41*** | 1.41 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 16 ✓ “Analysis of complaint 4.83 127 Vincent AI 1.41*** (0.33)” |  |

*Why est_E77_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E78 — In Analysis of complaint, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E78_main | main | Table 9, col Effect SE, row o1-preview | With participant fixed effects |  | 4.83 | 1.52 |  |  |  | 127 | 1.40*** | 1.4 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 16 ✓ “o1-preview 1.40*** (0.33)” |  |

*Why est_E78_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E79 — In Draft NDA, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E79_main | main | Table 9, col Effect SE, row Vincent AI | With participant fixed effects |  | 5.58 | 0.91 |  |  |  | 127 | -0.33 | -0.33 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 16 ✓ “Draft NDA 5.58 127 Vincent AI /C0 0.33 (0.33)” |  |

*Why est_E79_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E80 — In Draft NDA, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E80_main | main | Table 9, col Effect SE, row o1-preview | With participant fixed effects |  | 5.58 | 0.91 |  |  |  | 127 | -0.18 | -0.18 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✓ “o1-preview /C0 0.18 (0.32)” |  |

*Why est_E80_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E81 — In Draft motion to consolidate, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E81_main | main | Table 9, col Effect SE, row Vincent AI | With participant fixed effects |  | 3.4 | 1.57 |  |  |  | 127 | 0.35 | 0.35 | mean_difference | points | 0.32 |  |  |  |  | participant level | p. 16 ✓ “Draft motion to consolidate 3.40 127 Vincent AI 0.35 (0.32)” |  |

*Why est_E81_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E82 — In Draft motion to consolidate, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E82_main | main | Table 9, col Effect SE, row o1-preview | With participant fixed effects |  | 3.4 | 1.57 |  |  |  | 127 | 0.82** | 0.82 | mean_difference | points | 0.33 |  |  | <0.05 |  | participant level | p. 16 ✓ “o1-preview 0.82** (0.33)” |  |

*Why est_E82_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E83 — In Draft persuasive letter, Vincent AI versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E83_main | main | Table 9, col Effect SE, row Vincent AI | With participant fixed effects |  | 4.23 | 1.97 |  |  |  | 126 | 0.40 | 0.4 | mean_difference | points | 0.33 |  |  |  |  | participant level | p. 16 ✓ “Draft persuasive letter 4.23 126 Vincent AI 0.40 (0.33)” |  |

*Why est_E83_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E84 — In Draft persuasive letter, o1-preview versus No AI on Professionalism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E84_main | main | Table 9, col Effect SE, row o1-preview | With participant fixed effects |  | 4.23 | 1.97 |  |  |  | 126 | 1.75*** | 1.75 | mean_difference | points | 0.33 |  |  | <0.01 |  | participant level | p. 16 ✓ “o1-preview 1.75*** (0.33)” |  |

*Why est_E84_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E85 — In Draft client email, Vincent AI versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E85_main | main | Table 10, col Effect SE, row Vincent AI | With participant fixed effects |  | 0.84 | 0.16 |  |  |  | 134 | -0.17*** | -0.17 | mean_difference | fraction | 0.03 |  |  | <0.01 |  | participant level | p. 18 ✓ “Draft client email 0.84 134 Vincent AI /C0 0.17*** (0.03)” |  |

*Why est_E85_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E86 — In Draft client email, o1-preview versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E86_main | main | Table 10, col Effect SE, row o1-preview | With participant fixed effects |  | 0.84 | 0.16 |  |  |  | 134 | -0.05 | -0.05 | mean_difference | fraction | 0.06 |  |  |  |  | participant level | p. 18 ✓ “o1-preview /C0 0.05 (0.06)” |  |

*Why est_E86_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E87 — In Draft legal memo, Vincent AI versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E87_main | main | Table 10, col Effect SE, row Vincent AI | With participant fixed effects |  | 0.76 | 0.19 |  |  |  | 124 | -0.18*** | -0.18 | mean_difference | fraction | 0.05 |  |  | <0.01 |  | participant level | p. 18 ✓ “Draft legal memo 0.76 124 Vincent AI /C0 0.18*** (0.05)” |  |

*Why est_E87_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E88 — In Draft legal memo, o1-preview versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E88_main | main | Table 10, col Effect SE, row o1-preview | With participant fixed effects |  | 0.76 | 0.19 |  |  |  | 124 | -0.20*** | -0.2 | mean_difference | fraction | 0.06 |  |  | <0.01 |  | participant level | p. 18 ✓ “o1-preview /C0 0.20*** (0.06)” |  |

*Why est_E88_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E89 — In Analysis of complaint, Vincent AI versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E89_main | main | Table 10, col Effect SE, row Vincent AI | With participant fixed effects |  | 0.89 | 0.14 |  |  |  | 126 | -0.25*** | -0.25 | mean_difference | fraction | 0.05 |  |  | <0.01 |  | participant level | p. 18 ✓ “Analysis of complaint 0.89 126 Vincent AI /C0 0.25*** (0.05)” |  |

*Why est_E89_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E90 — In Analysis of complaint, o1-preview versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E90_main | main | Table 10, col Effect SE, row o1-preview | With participant fixed effects |  | 0.89 | 0.14 |  |  |  | 126 | -0.22*** | -0.22 | mean_difference | fraction | 0.05 |  |  | <0.01 |  | participant level | p. 18 ✓ “o1-preview /C0 0.22*** (0.05)” |  |

*Why est_E90_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E91 — In Draft NDA, Vincent AI versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E91_main | main | Table 10, col Effect SE, row Vincent AI | With participant fixed effects |  | 0.54 | 0.25 |  |  |  | 127 | -0.06 | -0.06 | mean_difference | fraction | 0.06 |  |  |  |  | participant level | p. 18 ✓ “Draft NDA 0.54 127 Vincent AI /C0 0.06 (0.06)” |  |

*Why est_E91_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E92 — In Draft NDA, o1-preview versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E92_main | main | Table 10, col Effect SE, row o1-preview | With participant fixed effects |  | 0.54 | 0.25 |  |  |  | 127 | -0.02 | -0.02 | mean_difference | fraction | 0.05 |  |  |  |  | participant level | p. 18 ✓ “o1-preview /C0 0.02 (0.05)” |  |

*Why est_E92_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E93 — In Draft motion to consolidate, Vincent AI versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E93_main | main | Table 10, col Effect SE, row Vincent AI | With participant fixed effects |  | 0.64 | 0.27 |  |  |  | 127 | -0.17*** | -0.17 | mean_difference | fraction | 0.03 |  |  | <0.01 |  | participant level | p. 18 ✓ “Draft motion to consolidate 0.64 127 Vincent AI /C0 0.17*** (0.03)” |  |

*Why est_E93_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E94 — In Draft motion to consolidate, o1-preview versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E94_main | main | Table 10, col Effect SE, row o1-preview | With participant fixed effects |  | 0.64 | 0.27 |  |  |  | 127 | -0.21*** | -0.21 | mean_difference | fraction | 0.05 |  |  | <0.01 |  | participant level | p. 18 ✓ “o1-preview /C0 0.21*** (0.05)” |  |

*Why est_E94_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E95 — In Draft persuasive letter, Vincent AI versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E95_main | main | Table 10, col Effect SE, row Vincent AI | With participant fixed effects |  | 0.74 | 0.24 |  |  |  | 126 | -0.17*** | -0.17 | mean_difference | fraction | 0.03 |  |  | <0.01 |  | participant level | p. 18 ✓ “Draft persuasive letter 0.74 126 Vincent AI /C0 0.17*** (0.03)” |  |

*Why est_E95_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E96 — In Draft persuasive letter, o1-preview versus No AI on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E96_main | main | Table 10, col Effect SE, row o1-preview | With participant fixed effects |  | 0.74 | 0.24 |  |  |  | 126 | -0.16*** | -0.16 | mean_difference | fraction | 0.05 |  |  | <0.01 |  | participant level | p. 18 ✓ “o1-preview /C0 0.16*** (0.05)” |  |

*Why est_E96_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E97 — In Draft client email, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E97_main | main | Table 12, col Effect SE, row Vincent AI | With participant fixed effects |  | 23.57 | 10.7 |  |  |  | 134 | 17.16*** | 17.16 | mean_difference | productivity score | 3.21 |  |  | <0.01 |  | participant level | p. 22 ✓ “Draft client email 23.57 134 Vincent AI 17.16*** (3.21)” |  |

*Why est_E97_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E98 — In Draft client email, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E98_main | main | Table 12, col Effect SE, row o1-preview | With participant fixed effects |  | 23.57 | 10.7 |  |  |  | 134 | 4.97 | 4.97 | mean_difference | productivity score | 6.5 |  |  |  |  | participant level | p. 22 ✓ “o1-preview 4.97 (6.50)” |  |

*Why est_E98_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E99 — In Draft legal memo, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E99_main | main | Table 12, col Effect SE, row Vincent AI | With participant fixed effects |  | 24.08 | 10.02 |  |  |  | 124 | 19.27*** | 19.27 | mean_difference | productivity score | 6.0 |  |  | <0.01 |  | participant level | p. 22 ✓ “Draft legal memo 24.08 124 Vincent AI 19.27*** (6.00)” |  |

*Why est_E99_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E100 — In Draft legal memo, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E100_main | main | Table 12, col Effect SE, row o1-preview | With participant fixed effects |  | 24.08 | 10.02 |  |  |  | 124 | 25.86*** | 25.86 | mean_difference | productivity score | 7.23 |  |  | <0.01 |  | participant level | p. 22 ✓ “o1-preview 25.86*** (7.23)” |  |

*Why est_E100_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E101 — In Analysis of complaint, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E101_main | main | Table 12, col Effect SE, row Vincent AI | With participant fixed effects |  | 28.55 | 9.63 |  |  |  | 126 | 26.08*** | 26.08 | mean_difference | productivity score | 8.8 |  |  | <0.01 |  | participant level | p. 22 ✓ “Analysis of complaint 28.55 126 Vincent AI 26.08*** (8.80)” |  |

*Why est_E101_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E102 — In Analysis of complaint, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E102_main | main | Table 12, col Effect SE, row o1-preview | With participant fixed effects |  | 28.55 | 9.63 |  |  |  | 126 | 22.07*** | 22.07 | mean_difference | productivity score | 6.35 |  |  | <0.01 |  | participant level | p. 22 ✓ “o1-preview 22.07*** (6.35)” |  |

*Why est_E102_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E103 — In Draft NDA, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E103_main | main | Table 12, col Effect SE, row Vincent AI | With participant fixed effects |  | 67.12 | 50.93 |  |  |  | 127 | 15.72 | 15.72 | mean_difference | productivity score | 13.45 |  |  |  |  | participant level | p. 22 ✓ “Draft NDA 67.12 127 Vincent AI 15.72 (13.45)” |  |

*Why est_E103_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E104 — In Draft NDA, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E104_main | main | Table 12, col Effect SE, row o1-preview | With participant fixed effects |  | 67.12 | 50.93 |  |  |  | 127 | 3.24 | 3.24 | mean_difference | productivity score | 10.53 |  |  |  |  | participant level | p. 22 ✓ “o1-preview 3.24 (10.53)” |  |

*Why est_E104_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E105 — In Draft motion to consolidate, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E105_main | main | Table 12, col Effect SE, row Vincent AI | With participant fixed effects |  | 35.18 | 24.05 |  |  |  | 127 | 17.16*** | 17.16 | mean_difference | productivity score | 3.21 |  |  | <0.01 |  | participant level | p. 22 ✓ “Draft motion to consolidate 35.18 127 Vincent AI 17.16*** (3.21)” |  |

*Why est_E105_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E106 — In Draft motion to consolidate, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E106_main | main | Table 12, col Effect SE, row o1-preview | With participant fixed effects |  | 35.18 | 24.05 |  |  |  | 127 | 32.11*** | 32.11 | mean_difference | productivity score | 9.92 |  |  | <0.01 |  | participant level | p. 22 ✓ “o1-preview 32.11*** (9.92)” |  |

*Why est_E106_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E107 — In Draft persuasive letter, Vincent AI versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E107_main | main | Table 12, col Effect SE, row Vincent AI | With participant fixed effects |  | 28.93 | 13.15 |  |  |  | 126 | 17.16*** | 17.16 | mean_difference | productivity score | 3.21 |  |  | <0.01 |  | participant level | p. 22 ✓ “Draft persuasive letter 28.93 126 Vincent AI 17.16*** (3.21)” |  |

*Why est_E107_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E108 — In Draft persuasive letter, o1-preview versus No AI on Productivity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E108_main | main | Table 12, col Effect SE, row o1-preview | With participant fixed effects |  | 28.93 | 13.15 |  |  |  | 126 | 38.01*** | 38.01 | mean_difference | productivity score | 12.81 |  |  | <0.01 |  | participant level | p. 22 ✓ “o1-preview 38.01*** (12.81)” |  |

*Why est_E108_main is the main estimate:* Preferred specification with participant fixed effects as stated in text.

### E109 — In Draft client email, Vincent AI versus No AI on Total score, for full sample

*No estimate mapped.*

### E110 — In Draft client email, o1-preview versus No AI on Total score, for full sample

*No estimate mapped.*

### E111 — In Draft legal memo, Vincent AI versus No AI on Total score, for full sample

*No estimate mapped.*

### E112 — In Draft legal memo, o1-preview versus No AI on Total score, for full sample

*No estimate mapped.*

### E113 — In Analysis of complaint, Vincent AI versus No AI on Total score, for full sample

*No estimate mapped.*

### E114 — In Analysis of complaint, o1-preview versus No AI on Total score, for full sample

*No estimate mapped.*

### E115 — In Draft NDA, Vincent AI versus No AI on Total score, for full sample

*No estimate mapped.*

### E116 — In Draft NDA, o1-preview versus No AI on Total score, for full sample

*No estimate mapped.*

### E117 — In Draft motion to consolidate, Vincent AI versus No AI on Total score, for full sample

*No estimate mapped.*

### E118 — In Draft motion to consolidate, o1-preview versus No AI on Total score, for full sample

*No estimate mapped.*

### E119 — In Draft persuasive letter, Vincent AI versus No AI on Total score, for full sample

*No estimate mapped.*

### E120 — In Draft persuasive letter, o1-preview versus No AI on Total score, for full sample

*No estimate mapped.*

### E121 — In Draft client email, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E122 — In Draft client email, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E123 — In Draft legal memo, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E124 — In Draft legal memo, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E125 — In Analysis of complaint, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E126 — In Analysis of complaint, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E127 — In Draft NDA, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E128 — In Draft NDA, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E129 — In Draft motion to consolidate, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E130 — In Draft motion to consolidate, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E131 — In Draft persuasive letter, Vincent AI versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E132 — In Draft persuasive letter, o1-preview versus No AI on Hallucinations, for full sample

*No estimate mapped.*

### E133 — In Draft client email, Vincent AI versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E134 — In Draft client email, o1-preview versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E135 — In Draft legal memo, Vincent AI versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E136 — In Draft legal memo, o1-preview versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E137 — In Analysis of complaint, Vincent AI versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E138 — In Analysis of complaint, o1-preview versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E139 — In Draft NDA, Vincent AI versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E140 — In Draft NDA, o1-preview versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E141 — In Draft motion to consolidate, Vincent AI versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E142 — In Draft motion to consolidate, o1-preview versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E143 — In Draft persuasive letter, Vincent AI versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E144 — In Draft persuasive letter, o1-preview versus No AI on Time spent (minutes), for full sample

*No estimate mapped.*

### E145 — In All tasks pooled, o1-preview versus No AI on Productivity, for by first-year GPA

*No estimate mapped.*

### E146 — In All tasks pooled, o1-preview versus No AI on Total score, for by first-year GPA

*No estimate mapped.*

### E147 — In All tasks pooled, Vincent AI versus No AI on Productivity, for by first-year GPA

*No estimate mapped.*

### E148 — In All tasks pooled, Vincent AI versus No AI on Total score, for by first-year GPA

*No estimate mapped.*

### E149 — In All tasks pooled, o1-preview versus No AI on Standardized performance, for by baseline performance

*No estimate mapped.*

### E150 — In All tasks pooled, Vincent AI versus No AI on Standardized performance, for by baseline performance

*No estimate mapped.*

### E151 — In All tasks pooled, Vincent AI versus o1-preview (reference) on Perceived quality impact, for full sample

*No estimate mapped.*

### E152 — In All tasks pooled, Vincent AI versus o1-preview (reference) on Perceived speed impact, for full sample

*No estimate mapped.*

### E153 — In All tasks pooled, Vincent AI versus o1-preview (reference) on Self-reported satisfaction, for full sample

*No estimate mapped.*

### E154 — In All tasks pooled, Vincent AI versus o1-preview (reference) on Self-assessed improvement, for full sample

*No estimate mapped.*

### E155 — In All tasks pooled, Vincent AI versus o1-preview (reference) on Intended future use, for full sample

*No estimate mapped.*

### E156 — In All tasks pooled, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample

*No estimate mapped.*

### E157 — In Draft client email, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample

*No estimate mapped.*

### E158 — In Draft legal memo, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample

*No estimate mapped.*

### E159 — In Analysis of complaint, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample

*No estimate mapped.*

### E160 — In Draft NDA, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample

*No estimate mapped.*

### E161 — In Draft motion to consolidate, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample

*No estimate mapped.*

### E162 — In Draft persuasive letter, Vincent AI versus o1-preview (reference) on Perceived helpfulness, for full sample

*No estimate mapped.*

### Estimands without a number

- E109: Figure prints no numbers.
- E110: Figure prints no numbers.
- E111: Figure prints no numbers.
- E112: Figure prints no numbers.
- E113: Figure prints no numbers.
- E114: Figure prints no numbers.
- E115: Figure prints no numbers.
- E116: Figure prints no numbers.
- E117: Figure prints no numbers.
- E118: Figure prints no numbers.
- E119: Figure prints no numbers.
- E120: Figure prints no numbers.
- E121: Figure prints no numbers.
- E122: Figure prints no numbers.
- E123: Figure prints no numbers.
- E124: Figure prints no numbers.
- E125: Figure prints no numbers.
- E126: Figure prints no numbers.
- E127: Figure prints no numbers.
- E128: Figure prints no numbers.
- E129: Figure prints no numbers.
- E130: Figure prints no numbers.
- E131: Figure prints no numbers.
- E132: Figure prints no numbers.
- E133: Figure prints no numbers.
- E134: Figure prints no numbers.
- E135: Figure prints no numbers.
- E136: Figure prints no numbers.
- E137: Figure prints no numbers.
- E138: Figure prints no numbers.
- E139: Figure prints no numbers.
- E140: Figure prints no numbers.
- E141: Figure prints no numbers.
- E142: Figure prints no numbers.
- E143: Figure prints no numbers.
- E144: Figure prints no numbers.
- E145: Figure prints no numbers.
- E146: Figure prints no numbers.
- E147: Figure prints no numbers.
- E148: Figure prints no numbers.
- E149: Figure prints no numbers.
- E150: Figure prints no numbers.
- E151: Figure prints no numbers.
- E152: Figure prints no numbers.
- E153: Figure prints no numbers.
- E154: Figure prints no numbers.
- E155: Figure prints no numbers.
- E156: Figure prints no numbers.
- E157: Figure prints no numbers.
- E158: Figure prints no numbers.
- E159: Figure prints no numbers.
- E160: Figure prints no numbers.
- E161: Figure prints no numbers.
- E162: Figure prints no numbers.

### Effect estimates in the exhibits that belong to no estimand

- Table 11, All rows: Prior findings from Choi et al. (2024)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 7 ✓) |
| identification_strategy | "random_assignment" (p. 7 ✓) |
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
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study is a within-person randomized controlled trial where law students performed legal tasks under varying AI conditions (no AI, Vincent AI, o1-preview) through a remote Canvas interface." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Draft client email" |
| task_label | "writing" (p. 7 ✗) |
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
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "o1-preview (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to Vincent AI, integrating RAG" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Draft legal memo" |
| task_label | "problem_solving_reasoning" (p. 7 ✗) |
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
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "o1-preview (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to Vincent AI, integrating RAG" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Analysis of complaint" |
| task_label | "problem_solving_reasoning" (p. 7 ✗) |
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
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "o1-preview (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to Vincent AI, integrating RAG" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Draft NDA" |
| task_label | "writing" (p. 7 ✗) |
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
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "o1-preview (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to Vincent AI, integrating RAG" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Draft motion to consolidate" |
| task_label | "writing" (p. 7 ✗) |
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
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "o1-preview (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to Vincent AI, integrating RAG" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No AI assistance" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "o1-preview (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to Vincent AI, integrating RAG" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "All tasks pooled" |
| task_label | "other" [proposed: pooled] (p. 9 ✓) |
| soc_major_group | "23" (p. 9 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Represents the aggregated analysis across all six assigned legal tasks." |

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
| arm_description | "No AI assistance" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "o1-preview (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to Vincent AI, integrating RAG" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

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
| arm_description | "Access to o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

7 task(s), 28 arm(s), 162 result row(s) (54 reference-arm rows, 162 marked main). Quotes found: 649/654.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall performance | full sample |  | reference | ✓ |  | 3.86 | 1.7 |  |  |  | Table 4, col With participant FEs, row Vincent AI |
| T1 | T1 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | <0.1 | Table 4, col With participant FEs, row Vincent AI |
| T1 | T2 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 0.56* | 0.29 | <0.1 | Table 4, col With participant FEs, row o1-preview |
| T1 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.25 | 1.71 |  |  |  | Table 5, col Effect SE, row Vincent AI |
| T1 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | -0.05 | 0.15 |  | Table 5, col Effect SE, row Vincent AI |
| T1 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | -0.21 | 0.29 |  | Table 5, col Effect SE, row o1-preview |
| T1 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.64 | 1.62 |  |  |  | Table 6, col Effect SE, row Vincent AI |
| T1 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.04 | 0.32 |  | Table 6, col Effect SE, row Vincent AI |
| T1 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | -0.02 | 0.32 |  | Table 6, col Effect SE, row o1-preview |
| T1 | C |  | Organization | full sample |  | reference | ✓ |  | 4.05 | 1.6 |  |  |  | Table 7, col Effect SE, row Vincent AI |
| T1 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.08 | 0.32 |  | Table 7, col Effect SE, row Vincent AI |
| T1 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.49 | 0.32 |  | Table 7, col Effect SE, row o1-preview |
| T1 | C |  | Clarity | full sample |  | reference | ✓ |  | 4.11 | 1.47 |  |  |  | Table 8, col Effect SE, row Vincent AI |
| T1 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.58* | 0.32 | <0.1 | Table 8, col Effect SE, row Vincent AI |
| T1 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 1.27*** | 0.32 | <0.01 | Table 8, col Effect SE, row o1-preview |
| T1 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.3 | 1.95 |  |  |  | Table 9, col Effect SE, row Vincent AI |
| T1 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.36 | 0.32 |  | Table 9, col Effect SE, row Vincent AI |
| T1 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.26*** | 0.32 | <0.01 | Table 9, col Effect SE, row o1-preview |
| T1 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.84 | 0.16 |  |  |  | Table 10, col Effect SE, row Vincent AI |
| T1 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.17*** | 0.03 | <0.01 | Table 10, col Effect SE, row Vincent AI |
| T1 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.05 | 0.06 |  | Table 10, col Effect SE, row o1-preview |
| T1 | C |  | Productivity | full sample |  | reference | ✓ |  | 23.57 | 10.7 |  |  |  | Table 12, col Effect SE, row Vincent AI |
| T1 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | <0.01 | Table 12, col Effect SE, row Vincent AI |
| T1 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 4.97 | 6.5 |  | Table 12, col Effect SE, row o1-preview |
| T2 | C |  | Overall performance | full sample |  | reference | ✓ |  | 3.46 | 1.41 |  |  |  | Table 4, col With participant FEs, row Vincent AI |
| T2 | T1 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 0.23 | 0.23 |  | Table 4, col With participant FEs, row Vincent AI |
| T2 | T2 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 0.10 | 0.28 |  | Table 4, col With participant FEs, row o1-preview |
| T2 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.02 | 1.2 |  |  |  | Table 5, col Effect SE, row Vincent AI |
| T2 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.09 | 0.32 |  | Table 5, col Effect SE, row Vincent AI |
| T2 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | -0.67** | 0.33 | <0.05 | Table 5, col Effect SE, row o1-preview |
| T2 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.16 | 1.13 |  |  |  | Table 6, col Effect SE, row Vincent AI |
| T2 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect SE, row Vincent AI |
| T2 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | -0.24 | 0.33 |  | Table 6, col Effect SE, row o1-preview |
| T2 | C |  | Organization | full sample |  | reference | ✓ |  | 4.14 | 1.57 |  |  |  | Table 7, col Effect SE, row Vincent AI |
| T2 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | -0.07 | 0.32 |  | Table 7, col Effect SE, row Vincent AI |
| T2 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.19 | 0.33 |  | Table 7, col Effect SE, row o1-preview |
| T2 | C |  | Clarity | full sample |  | reference | ✓ |  | 3.35 | 1.33 |  |  |  | Table 8, col Effect SE, row Vincent AI |
| T2 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.55* | 0.32 | <0.1 | Table 8, col Effect SE, row Vincent AI |
| T2 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect SE, row o1-preview |
| T2 | C |  | Professionalism | full sample |  | reference | ✓ |  | 3.63 | 1.56 |  |  |  | Table 9, col Effect SE, row Vincent AI |
| T2 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.44 | 0.32 |  | Table 9, col Effect SE, row Vincent AI |
| T2 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.68** | 0.33 | <0.05 | Table 9, col Effect SE, row o1-preview |
| T2 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.76 | 0.19 |  |  |  | Table 10, col Effect SE, row Vincent AI |
| T2 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.18*** | 0.05 | <0.01 | Table 10, col Effect SE, row Vincent AI |
| T2 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.20*** | 0.06 | <0.01 | Table 10, col Effect SE, row o1-preview |
| T2 | C |  | Productivity | full sample |  | reference | ✓ |  | 24.08 | 10.02 |  |  |  | Table 12, col Effect SE, row Vincent AI |
| T2 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 19.27*** | 6.0 | <0.01 | Table 12, col Effect SE, row Vincent AI |
| T2 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 25.86*** | 7.23 | <0.01 | Table 12, col Effect SE, row o1-preview |
| T3 | C |  | Overall performance | full sample |  | reference | ✓ |  | 4.88 | 1.32 |  |  |  | Table 4, col With participant FEs, row Vincent AI |
| T3 | T1 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 1.00*** | 0.33 | <0.01 | Table 4, col With participant FEs, row Vincent AI |
| T3 | T2 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 0.94*** | 0.3 | <0.01 | Table 4, col With participant FEs, row o1-preview |
| T3 | C |  | Accuracy | full sample |  | reference | ✓ |  | 5.1 | 1.26 |  |  |  | Table 5, col Effect SE, row Vincent AI |
| T3 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.95*** | 0.33 | <0.01 | Table 5, col Effect SE, row Vincent AI |
| T3 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.98*** | 0.33 | <0.01 | Table 5, col Effect SE, row o1-preview |
| T3 | C |  | Analysis | full sample |  | reference | ✓ |  | 4.62 | 1.39 |  |  |  | Table 6, col Effect SE, row Vincent AI |
| T3 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 1.02*** | 0.33 | <0.01 | Table 6, col Effect SE, row Vincent AI |
| T3 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.97*** | 0.33 | <0.01 | Table 6, col Effect SE, row o1-preview |
| T3 | C |  | Organization | full sample |  | reference | ✓ |  | 4.8 | 1.26 |  |  |  | Table 7, col Effect SE, row Vincent AI |
| T3 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.16*** | 0.33 | <0.01 | Table 7, col Effect SE, row Vincent AI |
| T3 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.05*** | 0.33 | <0.01 | Table 7, col Effect SE, row o1-preview |
| T3 | C |  | Clarity | full sample |  | reference | ✓ |  | 5.05 | 1.15 |  |  |  | Table 8, col Effect SE, row Vincent AI |
| T3 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.84** | 0.33 | <0.05 | Table 8, col Effect SE, row Vincent AI |
| T3 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.71** | 0.33 | <0.05 | Table 8, col Effect SE, row o1-preview |
| T3 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.83 | 1.52 |  |  |  | Table 9, col Effect SE, row Vincent AI |
| T3 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.41*** | 0.33 | <0.01 | Table 9, col Effect SE, row Vincent AI |
| T3 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.40*** | 0.33 | <0.01 | Table 9, col Effect SE, row o1-preview |
| T3 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.89 | 0.14 |  |  |  | Table 10, col Effect SE, row Vincent AI |
| T3 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.25*** | 0.05 | <0.01 | Table 10, col Effect SE, row Vincent AI |
| T3 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.22*** | 0.05 | <0.01 | Table 10, col Effect SE, row o1-preview |
| T3 | C |  | Productivity | full sample |  | reference | ✓ |  | 28.55 | 9.63 |  |  |  | Table 12, col Effect SE, row Vincent AI |
| T3 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 26.08*** | 8.8 | <0.01 | Table 12, col Effect SE, row Vincent AI |
| T3 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 22.07*** | 6.35 | <0.01 | Table 12, col Effect SE, row o1-preview |
| T4 | C |  | Overall performance | full sample |  | reference | ✓ |  | 5.28 | 0.88 |  |  |  | Table 4, col With participant FEs, row Vincent AI |
| T4 | T1 | C | Overall performance | full sample |  | main | ✓ |  |  |  | -0.43 | 0.3 |  | Table 4, col With participant FEs, row Vincent AI |
| T4 | T2 | C | Overall performance | full sample |  | main | ✓ |  |  |  | -0.08 | 0.29 |  | Table 4, col With participant FEs, row o1-preview |
| T4 | C |  | Accuracy | full sample |  | reference | ✓ |  | 5.7 | 0.8 |  |  |  | Table 5, col Effect SE, row Vincent AI |
| T4 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | -0.60* | 0.33 | <0.1 | Table 5, col Effect SE, row Vincent AI |
| T4 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | -0.05 | 0.32 |  | Table 5, col Effect SE, row o1-preview |
| T4 | C |  | Analysis | full sample |  | reference | ✓ |  | 4.93 | 0.91 |  |  |  | Table 6, col Effect SE, row Vincent AI |
| T4 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | -0.66** | 0.33 | <0.05 | Table 6, col Effect SE, row Vincent AI |
| T4 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | -0.02 | 0.32 |  | Table 6, col Effect SE, row o1-preview |
| T4 | C |  | Organization | full sample |  | reference | ✓ |  | 5.05 | 0.79 |  |  |  | Table 7, col Effect SE, row Vincent AI |
| T4 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | -0.49 | 0.33 |  | Table 7, col Effect SE, row Vincent AI |
| T4 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | -0.11 | 0.32 |  | Table 7, col Effect SE, row o1-preview |
| T4 | C |  | Clarity | full sample |  | reference | ✓ |  | 5.14 | 0.77 |  |  |  | Table 8, col Effect SE, row Vincent AI |
| T4 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | -0.46 | 0.33 |  | Table 8, col Effect SE, row Vincent AI |
| T4 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | -0.07 | 0.32 |  | Table 8, col Effect SE, row o1-preview |
| T4 | C |  | Professionalism | full sample |  | reference | ✓ |  | 5.58 | 0.91 |  |  |  | Table 9, col Effect SE, row Vincent AI |
| T4 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | -0.33 | 0.33 |  | Table 9, col Effect SE, row Vincent AI |
| T4 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | -0.18 | 0.32 |  | Table 9, col Effect SE, row o1-preview |
| T4 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.54 | 0.25 |  |  |  | Table 10, col Effect SE, row Vincent AI |
| T4 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.06 | 0.06 |  | Table 10, col Effect SE, row Vincent AI |
| T4 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.02 | 0.05 |  | Table 10, col Effect SE, row o1-preview |
| T4 | C |  | Productivity | full sample |  | reference | ✓ |  | 67.12 | 50.93 |  |  |  | Table 12, col Effect SE, row Vincent AI |
| T4 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 15.72 | 13.45 |  | Table 12, col Effect SE, row Vincent AI |
| T4 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 3.24 | 10.53 |  | Table 12, col Effect SE, row o1-preview |
| T5 | C |  | Overall performance | full sample |  | reference | ✓ |  | 3.5 | 1.3 |  |  |  | Table 4, col With participant FEs, row Vincent AI |
| T5 | T1 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | <0.1 | Table 4, col With participant FEs, row Vincent AI |
| T5 | T2 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 0.41 | 0.27 |  | Table 4, col With participant FEs, row o1-preview |
| T5 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.78 | 1.33 |  |  |  | Table 5, col Effect SE, row Vincent AI |
| T5 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | -0.05 | 0.15 |  | Table 5, col Effect SE, row Vincent AI |
| T5 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | -0.27 | 0.3 |  | Table 5, col Effect SE, row o1-preview |
| T5 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.42 | 1.29 |  |  |  | Table 6, col Effect SE, row Vincent AI |
| T5 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect SE, row Vincent AI |
| T5 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 6, col Effect SE, row o1-preview |
| T5 | C |  | Organization | full sample |  | reference | ✓ |  | 3.47 | 1.39 |  |  |  | Table 7, col Effect SE, row Vincent AI |
| T5 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.63* | 0.32 | <0.1 | Table 7, col Effect SE, row Vincent AI |
| T5 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.81** | 0.33 | <0.05 | Table 7, col Effect SE, row o1-preview |
| T5 | C |  | Clarity | full sample |  | reference | ✓ |  | 3.42 | 0.84 |  |  |  | Table 8, col Effect SE, row Vincent AI |
| T5 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.33 | 0.32 |  | Table 8, col Effect SE, row Vincent AI |
| T5 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect SE, row o1-preview |
| T5 | C |  | Professionalism | full sample |  | reference | ✓ |  | 3.4 | 1.57 |  |  |  | Table 9, col Effect SE, row Vincent AI |
| T5 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.35 | 0.32 |  | Table 9, col Effect SE, row Vincent AI |
| T5 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.82** | 0.33 | <0.05 | Table 9, col Effect SE, row o1-preview |
| T5 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.64 | 0.27 |  |  |  | Table 10, col Effect SE, row Vincent AI |
| T5 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.17*** | 0.03 | <0.01 | Table 10, col Effect SE, row Vincent AI |
| T5 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.21*** | 0.05 | <0.01 | Table 10, col Effect SE, row o1-preview |
| T5 | C |  | Productivity | full sample |  | reference | ✓ |  | 35.18 | 24.05 |  |  |  | Table 12, col Effect SE, row Vincent AI |
| T5 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | <0.01 | Table 12, col Effect SE, row Vincent AI |
| T5 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 32.11*** | 9.92 | <0.01 | Table 12, col Effect SE, row o1-preview |
| T6 | C |  | Overall performance | full sample |  | reference | ✓ |  | 3.91 | 1.86 |  |  |  | Table 4, col With participant FEs, row Vincent AI |
| T6 | T1 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | <0.1 | Table 4, col With participant FEs, row Vincent AI |
| T6 | T2 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 1.28*** | 0.3 | <0.01 | Table 4, col With participant FEs, row o1-preview |
| T6 | C |  | Accuracy | full sample |  | reference | ✓ |  | 3.44 | 1.89 |  |  |  | Table 5, col Effect SE, row Vincent AI |
| T6 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | -0.05 | 0.15 |  | Table 5, col Effect SE, row Vincent AI |
| T6 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.85*** | 0.29 | <0.01 | Table 5, col Effect SE, row o1-preview |
| T6 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.46 | 1.85 |  |  |  | Table 6, col Effect SE, row Vincent AI |
| T6 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.35 | 0.33 |  | Table 6, col Effect SE, row Vincent AI |
| T6 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 1.38*** | 0.33 | <0.01 | Table 6, col Effect SE, row o1-preview |
| T6 | C |  | Organization | full sample |  | reference | ✓ |  | 4.0 | 1.99 |  |  |  | Table 7, col Effect SE, row Vincent AI |
| T6 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.18 | 0.33 |  | Table 7, col Effect SE, row Vincent AI |
| T6 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 1.51*** | 0.33 | <0.01 | Table 7, col Effect SE, row o1-preview |
| T6 | C |  | Clarity | full sample |  | reference | ✓ |  | 4.44 | 1.41 |  |  |  | Table 8, col Effect SE, row Vincent AI |
| T6 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.88*** | 0.33 | <0.01 | Table 8, col Effect SE, row Vincent AI |
| T6 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 1.29*** | 0.33 | <0.01 | Table 8, col Effect SE, row o1-preview |
| T6 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.23 | 1.97 |  |  |  | Table 9, col Effect SE, row Vincent AI |
| T6 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.40 | 0.33 |  | Table 9, col Effect SE, row Vincent AI |
| T6 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 1.75*** | 0.33 | <0.01 | Table 9, col Effect SE, row o1-preview |
| T6 | C |  | Time spent | full sample |  | reference | ✓ |  | 0.74 | 0.24 |  |  |  | Table 10, col Effect SE, row Vincent AI |
| T6 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.17*** | 0.03 | <0.01 | Table 10, col Effect SE, row Vincent AI |
| T6 | T2 | C | Time spent | full sample |  | main | ✓ |  |  |  | -0.16*** | 0.05 | <0.01 | Table 10, col Effect SE, row o1-preview |
| T6 | C |  | Productivity | full sample |  | reference | ✓ |  | 28.93 | 13.15 |  |  |  | Table 12, col Effect SE, row Vincent AI |
| T6 | T1 | C | Productivity | full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | <0.01 | Table 12, col Effect SE, row Vincent AI |
| T6 | T2 | C | Productivity | full sample |  | main | ✓ |  |  |  | 38.01*** | 12.81 | <0.01 | Table 12, col Effect SE, row o1-preview |
| T7 | C |  | Overall performance | full sample |  | reference | ✓ |  | 4.14 | 1.6 |  |  |  | Table 2, col With participant FEs, row Vincent AI |
| T7 | T1 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 0.27*** | 0.1 | <0.01 | Table 2, col With participant FEs, row Vincent AI |
| T7 | T2 | C | Overall performance | full sample |  | main | ✓ |  |  |  | 0.53*** | 0.09 | <0.01 | Table 2, col With participant FEs, row o1-preview |
| T7 | C |  | Accuracy | full sample |  | reference | ✓ |  | 4.03 | 1.71 |  |  |  | Table 3, col With participant FEs, row Vincent AI |
| T7 | T1 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.03 | 0.11 |  | Table 3, col With participant FEs, row Vincent AI |
| T7 | C |  | Analysis | full sample |  | reference | ✓ |  | 3.87 | 1.53 |  |  |  | Table 3, col With participant FEs, row Vincent AI |
| T7 | T1 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.17 | 0.11 |  | Table 3, col With participant FEs, row Vincent AI |
| T7 | C |  | Organization | full sample |  | reference | ✓ |  | 4.25 | 1.55 |  |  |  | Table 3, col With participant FEs, row Vincent AI |
| T7 | T1 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.25* | 0.13 | <0.1 | Table 3, col With participant FEs, row Vincent AI |
| T7 | C |  | Clarity | full sample |  | reference | ✓ |  | 4.24 | 1.37 |  |  |  | Table 3, col With participant FEs, row Vincent AI |
| T7 | T1 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.47*** | 0.1 | <0.01 | Table 3, col With participant FEs, row Vincent AI |
| T7 | C |  | Professionalism | full sample |  | reference | ✓ |  | 4.32 | 1.76 |  |  |  | Table 3, col With participant FEs, row Vincent AI |
| T7 | T1 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.43*** | 0.14 | <0.01 | Table 3, col With participant FEs, row Vincent AI |
| T7 | T2 | C | Accuracy | full sample |  | main | ✓ |  |  |  | 0.10 | 0.12 |  | Table 3, col With participant FEs, row o1-preview |
| T7 | T2 | C | Analysis | full sample |  | main | ✓ |  |  |  | 0.36*** | 0.11 | <0.01 | Table 3, col With participant FEs, row o1-preview |
| T7 | T2 | C | Organization | full sample |  | main | ✓ |  |  |  | 0.63*** | 0.12 | <0.01 | Table 3, col With participant FEs, row o1-preview |
| T7 | T2 | C | Clarity | full sample |  | main | ✓ |  |  |  | 0.61*** | 0.1 | <0.01 | Table 3, col With participant FEs, row o1-preview |
| T7 | T2 | C | Professionalism | full sample |  | main | ✓ |  |  |  | 0.95*** | 0.13 | <0.01 | Table 3, col With participant FEs, row o1-preview |

### Checks: 60 failing, 349 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Draft an email for a client explaining legal precedents in plain language."
- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Draft a legal memo for a partner analyzing contract interpretation and competing case law."
- **fail** `tasks[2].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Analyze a complaint and draft a written analysis evaluating claims and strategy."
- **fail** `tasks[3].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Draft a nondisclosure agreement (NDA) for a client by adapting a template."
- **fail** `tasks[4].task_label` quote_not_found: quote not found in the PDF text (p. 7): "Draft a motion to consolidate meeting court formal requirements."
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
- **fail** `tasks[6].results[5].stats:sd` number_not_in_quote: sd = 1.53 does not appear in its quote
- **fail** `tasks[6].results[7].stats:sd` number_not_in_quote: sd = 1.55 does not appear in its quote
- **fail** `tasks[6].results[9].stats:sd` number_not_in_quote: sd = 1.37 does not appear in its quote
- **fail** `tasks[6].results[11].stats:sd` number_not_in_quote: sd = 1.76 does not appear in its quote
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
- **warn** `tasks[6].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `tasks[6].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `tasks[6].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 766 is on the cited page but not in the quote
- **warn** `tasks[6].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 767 is on the cited page but not in the quote
- **warn** `estimates[est_E1_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'With participant FEs', 'row': 'Vincent AI', 'page': 9}
- **warn** `estimates[est_E2_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'With participant FEs', 'row': 'o1-preview', 'page': 9}
- **warn** `estimates[est_E3_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[est_E4_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs', 'row': 'Vincent AI', 'page': 10}
- **warn** `estimates[est_E5_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'With participant FEs', 'row': 'Vincent AI', 'page': 10}
- …
