# Split extraction, a trial — AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice (381181c99ffb)

Four passes run 2026-11-17 23:40 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 175,963 input and 160,211 output tokens, about $2.27. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Task One: Draft client email | Draft an email for a client explaining a set of legal precedents in plain language for a non-lawyer client. | 137 law students | p. 7 ✓ “Task One: Draft an email for a client (60-min time limit).” |
| T2 | Task Two: Draft legal memo | Grapple with a complex contract-interpretation issue and compare competing case law across jurisdictions to draft a legal memo. | 137 law students | p. 7 ✓ “Task Two: Draft a legal memo for a partner (240-min time limit).” |
| T3 | Task Three: Analysis of complaint | Identify key features of a complaint, evaluate the elements of the claim, and formulate a response strategy. | 137 law students | p. 7 ✓ “Task Three: Analyze a complaint and draft a written analysis (120-min time limit).” |
| T4 | Task Four: Draft NDA | Adapt a template document to a new context to draft a nondisclosure agreement (NDA). | 137 law students | p. 7 ✓ “Task Four: Draft a nondisclosure agreement (NDA) for a client (180-min time limit).” |
| T5 | Task Five: Draft motion to consolidate | Develop an argument and present it in the form of a motion that would meet a court's formal requirements. | 137 law students | p. 7 ✓ “Task Five: Draft a motion to consolidate (150-min time limit).” |
| T6 | Task Six: Draft persuasive letter | Evaluate the relative strengths of competing arguments to draft a document akin to a legal opinion. | 137 law students | p. 7 ✓ “Task Six: Draft a persuasive letter addressing the enforceability of a covenant not to compete (150-min time limit).” |
| T7 | All six legal tasks pooled | Estimates computing aggregate effects across the six distinct lawyering tasks. | 137 law students | p. 8 ✓ “By pooling the data, however, we can also estimate treatment effects for AI access overall (across tasks and outcomes)” |
| T8 | Post-experiment survey | A post-experiment survey administered to participants asking about their intentions, satisfaction, and perceived improvements when using the AI tools. | 120 law students | p. 9 ✓ “At the conclusion of the experiment, we also invited all participants to complete a post-experiment survey about their experiences with completing the tasks and using the AI tools” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6, T7 | yes | no_ai_concurrent | No AI | No access to generative AI while completing the assigned tasks | Law students | 137 | p. 7 ✓ “137 completed at least one task.” | p. 7 ✓ “ensuring that each participant completed two tasks without AI, two tasks using o1-preview, and two tasks using Vincent AI.” |
| T1 | T1, T2, T3, T4, T5, T6, T7, T8 |  |  | Vincent AI | Access to Vincent AI (an AI tool integrating RAG and automated prompting assistance) | Law students | 137 | p. 7 ✓ “137 completed at least one task.” | p. 4 ✓ “for two, they had access to the mid-2024 version of Vincent AI, a leading tool that integrates RAG and automated prompting assistance” |
| T2 | T1, T2, T3, T4, T5, T6, T7, T8 |  |  | o1-preview | Access to the o1-preview AI reasoning model | Law students | 137 | p. 7 ✓ “137 completed at least one task.” | p. 4 ✓ “for the remaining two, they worked with an early AI reasoning model (o1-preview).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Overall performance | 1-35 scale | up | performance | rating | productivity_quality | output | Sum of five quality attributes graded on a 1-7 scale by three independent graders. | p. 11 ✓ “Total score is the sum of all five quality attributes for a given task.” |
| O2 | Accuracy | 1-7 scale | up | performance | rating | productivity_quality | output | Graded on a 1-7 scale by independent graders. | p. 7 ✓ “Accuracy (the precision and usefulness of the research)” |
| O3 | Analysis | 1-7 scale | up | performance | rating | productivity_quality | output | Graded on a 1-7 scale by independent graders. | p. 7 ✓ “Analysis (the depth and insightfulness of the reasoning)” |
| O4 | Organization | 1-7 scale | up | performance | rating | productivity_quality | output | Graded on a 1-7 scale by independent graders. | p. 7 ✓ “Organization (the structure of the work product)” |
| O5 | Clarity | 1-7 scale | up | performance | rating | productivity_quality | output | Graded on a 1-7 scale by independent graders. | p. 7 ✓ “Clarity (the quality and persuasiveness of the writing)” |
| O6 | Professionalism | 1-7 scale | up | performance | rating | productivity_quality | output | Graded on a 1-7 scale by independent graders. | p. 7 ✓ “Professionalism (the extent to which directions were followed)” |
| O7 | Time spent (share) | fraction | down | performance | duration | productivity_time | worker | Percentage of the allotted time participants devoted to each task based on self-reported time. | p. 17 ✓ “we measure time spent as the percentage of the allotted time participants devote to each task.” |
| O8 | Time spent (minutes) | minutes | down | performance | duration | productivity_time | worker | Self-reported time spent on the task in minutes. | p. 19 ✓ “Time spent is measured in minutes and is bounded by the task’s time limit” |
| O9 | Hallucinations | count | down | performance | error_count | productivity_quality | output | Binary metric indicating whether any cited sources or assertions were hallucinated. | p. 7 ✓ “Each task rubric also includes a separate binary metric for whether any cited sources or assertions appear to be hallucinated” |
| O10 | Productivity | index (score/time fraction) | up | performance | completion_share | productivity_time | worker | The sum of the five quality attribute scores divided by the fraction of allotted time spent. | p. 8 ✓ “task-level productivity as the sum of the five quality attribute scores divided by the fraction of allotted time spent.” |
| O11 | Productivity by first-year GPA | slope | neutral | performance | dispersion | performance_dispersion | worker | Slope of participant-level productivity against first-year law school GPA. | p. 23 ✗ “Scatter plot of participant-level productivity against first-year law school GPA with fitted lines” |
| O12 | Total score by first-year GPA | slope | neutral | performance | dispersion | performance_dispersion | output | Slope of participant-level total score against first-year law school GPA. | p. 24 ✗ “Scatter plot of participant-level total score against first-year law school GPA with fitted lines” |
| O13 | Change in standardized performance by baseline performance | slope | neutral | performance | dispersion | performance_dispersion | output | Slope of average change in performance against average standardized performance on tasks completed without AI. | p. 27 ✓ “This ﬁgure plots each participant ’s average standardized performance on tasks completed without AI assistance (x-axis) against the participant’s average change in” |
| O14 | Intended future use | 1-5 scale | up | subjective |  | secondary_outcome | worker | Participant ratings on a post-experiment survey. | p. 29 ✓ “assessing perceived quality impact, perceived speed impact, self-reported satisfaction, self-assessed improvement, intended future use, and perceived helpfulness” |
| O15 | Self-assessed improvement | 1-5 scale | up | subjective |  | secondary_outcome | worker | Participant ratings on a post-experiment survey. | p. 29 ✓ “assessing perceived quality impact, perceived speed impact, self-reported satisfaction, self-assessed improvement, intended future use, and perceived helpfulness” |
| O16 | Satisfaction | 1-5 scale | up | subjective |  | secondary_outcome | worker | Participant ratings on a post-experiment survey. | p. 29 ✓ “assessing perceived quality impact, perceived speed impact, self-reported satisfaction, self-assessed improvement, intended future use, and perceived helpfulness” |
| O17 | Perceived quality impact | 1-5 scale | up | subjective |  | secondary_outcome | worker | Participant ratings on a post-experiment survey. | p. 29 ✓ “assessing perceived quality impact, perceived speed impact, self-reported satisfaction, self-assessed improvement, intended future use, and perceived helpfulness” |
| O18 | Perceived speed impact | 1-5 scale | up | subjective |  | secondary_outcome | worker | Participant ratings on a post-experiment survey. | p. 29 ✓ “assessing perceived quality impact, perceived speed impact, self-reported satisfaction, self-assessed improvement, intended future use, and perceived helpfulness” |
| O19 | Perceived helpfulness | 1-5 scale | up | subjective |  | secondary_outcome | worker | Participant ratings on a post-experiment survey. | p. 29 ✓ “mean participant ratings of the perceived helpfulness of o1-preview and Vincent AI for each of the six assigned tasks.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 1 | In Task One: Draft client email, Vincent AI versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E2 | T1 | T2 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 1 | In Task One: Draft client email, o1-preview versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E3 | T2 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 2 | In Task Two: Draft legal memo, Vincent AI versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E4 | T2 | T2 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 2 | In Task Two: Draft legal memo, o1-preview versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E5 | T3 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 3 | In Task Three: Analysis of complaint, Vincent AI versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E6 | T3 | T2 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 3 | In Task Three: Analysis of complaint, o1-preview versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E7 | T4 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 4 | In Task Four: Draft NDA, Vincent AI versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E8 | T4 | T2 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 4 | In Task Four: Draft NDA, o1-preview versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E9 | T5 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 5 | In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E10 | T5 | T2 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 5 | In Task Five: Draft motion to consolidate, o1-preview versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E11 | T6 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Task Six: Draft persuasive letter, Vincent AI versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E12 | T6 | T2 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 4, Figure 6 | In Task Six: Draft persuasive letter, o1-preview versus No AI on Overall performance, for Full sample | p. 9 ✓ “Table 4 reports the effect of AI access on overall performance within each task pooled across the five quality dimensions” |
| E13 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task One: Draft client email, Vincent AI versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E14 | T1 | T2 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task One: Draft client email, o1-preview versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E15 | T2 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task Two: Draft legal memo, Vincent AI versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E16 | T2 | T2 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task Two: Draft legal memo, o1-preview versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E17 | T3 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task Three: Analysis of complaint, Vincent AI versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E18 | T3 | T2 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task Three: Analysis of complaint, o1-preview versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E19 | T4 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task Four: Draft NDA, Vincent AI versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E20 | T4 | T2 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task Four: Draft NDA, o1-preview versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E21 | T5 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E22 | T5 | T2 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task Five: Draft motion to consolidate, o1-preview versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E23 | T6 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task Six: Draft persuasive letter, Vincent AI versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E24 | T6 | T2 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 5 | In Task Six: Draft persuasive letter, o1-preview versus No AI on Accuracy, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E25 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task One: Draft client email, Vincent AI versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E26 | T1 | T2 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task One: Draft client email, o1-preview versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E27 | T2 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task Two: Draft legal memo, Vincent AI versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E28 | T2 | T2 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task Two: Draft legal memo, o1-preview versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E29 | T3 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task Three: Analysis of complaint, Vincent AI versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E30 | T3 | T2 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task Three: Analysis of complaint, o1-preview versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E31 | T4 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task Four: Draft NDA, Vincent AI versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E32 | T4 | T2 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task Four: Draft NDA, o1-preview versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E33 | T5 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E34 | T5 | T2 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task Five: Draft motion to consolidate, o1-preview versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E35 | T6 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task Six: Draft persuasive letter, Vincent AI versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E36 | T6 | T2 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 6 | In Task Six: Draft persuasive letter, o1-preview versus No AI on Analysis, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E37 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task One: Draft client email, Vincent AI versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E38 | T1 | T2 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task One: Draft client email, o1-preview versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E39 | T2 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task Two: Draft legal memo, Vincent AI versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E40 | T2 | T2 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task Two: Draft legal memo, o1-preview versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E41 | T3 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task Three: Analysis of complaint, Vincent AI versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E42 | T3 | T2 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task Three: Analysis of complaint, o1-preview versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E43 | T4 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task Four: Draft NDA, Vincent AI versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E44 | T4 | T2 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task Four: Draft NDA, o1-preview versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E45 | T5 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E46 | T5 | T2 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task Five: Draft motion to consolidate, o1-preview versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E47 | T6 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task Six: Draft persuasive letter, Vincent AI versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E48 | T6 | T2 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7 | In Task Six: Draft persuasive letter, o1-preview versus No AI on Organization, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E49 | T1 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task One: Draft client email, Vincent AI versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E50 | T1 | T2 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task One: Draft client email, o1-preview versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E51 | T2 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task Two: Draft legal memo, Vincent AI versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E52 | T2 | T2 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task Two: Draft legal memo, o1-preview versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E53 | T3 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task Three: Analysis of complaint, Vincent AI versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E54 | T3 | T2 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task Three: Analysis of complaint, o1-preview versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E55 | T4 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task Four: Draft NDA, Vincent AI versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E56 | T4 | T2 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task Four: Draft NDA, o1-preview versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E57 | T5 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E58 | T5 | T2 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task Five: Draft motion to consolidate, o1-preview versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E59 | T6 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task Six: Draft persuasive letter, Vincent AI versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E60 | T6 | T2 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 8 | In Task Six: Draft persuasive letter, o1-preview versus No AI on Clarity, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E61 | T1 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task One: Draft client email, Vincent AI versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E62 | T1 | T2 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task One: Draft client email, o1-preview versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E63 | T2 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task Two: Draft legal memo, Vincent AI versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E64 | T2 | T2 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task Two: Draft legal memo, o1-preview versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E65 | T3 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task Three: Analysis of complaint, Vincent AI versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E66 | T3 | T2 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task Three: Analysis of complaint, o1-preview versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E67 | T4 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task Four: Draft NDA, Vincent AI versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E68 | T4 | T2 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task Four: Draft NDA, o1-preview versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E69 | T5 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E70 | T5 | T2 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task Five: Draft motion to consolidate, o1-preview versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E71 | T6 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task Six: Draft persuasive letter, Vincent AI versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E72 | T6 | T2 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 9 | In Task Six: Draft persuasive letter, o1-preview versus No AI on Professionalism, for Full sample | p. 14 ✓ “Because this approach more effectively isolates the impact of AI assistance on legal work quality, we rely on the fixed-effects estimates in Tables 5 through 9” |
| E73 | T1 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task One: Draft client email, Vincent AI versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E74 | T1 | T2 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task One: Draft client email, o1-preview versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E75 | T2 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task Two: Draft legal memo, Vincent AI versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E76 | T2 | T2 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task Two: Draft legal memo, o1-preview versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E77 | T3 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task Three: Analysis of complaint, Vincent AI versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E78 | T3 | T2 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task Three: Analysis of complaint, o1-preview versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E79 | T4 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task Four: Draft NDA, Vincent AI versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E80 | T4 | T2 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task Four: Draft NDA, o1-preview versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E81 | T5 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E82 | T5 | T2 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task Five: Draft motion to consolidate, o1-preview versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E83 | T6 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task Six: Draft persuasive letter, Vincent AI versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E84 | T6 | T2 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 10 | In Task Six: Draft persuasive letter, o1-preview versus No AI on Time spent (share), for Full sample | p. 17 ✓ “We report these results in Table 10. Across nearly all tasks, access to AI tools substantially reduces the percentage of the allotted time participants use to complete their work.” |
| E85 | T1 | T1 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 8 | In Task One: Draft client email, Vincent AI versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E86 | T1 | T2 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 8 | In Task One: Draft client email, o1-preview versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E87 | T2 | T1 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 9 | In Task Two: Draft legal memo, Vincent AI versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E88 | T2 | T2 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 9 | In Task Two: Draft legal memo, o1-preview versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E89 | T3 | T1 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 10 | In Task Three: Analysis of complaint, Vincent AI versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E90 | T3 | T2 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 10 | In Task Three: Analysis of complaint, o1-preview versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E91 | T4 | T1 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 11 | In Task Four: Draft NDA, Vincent AI versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E92 | T4 | T2 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 11 | In Task Four: Draft NDA, o1-preview versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E93 | T5 | T1 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 12 | In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E94 | T5 | T2 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 12 | In Task Five: Draft motion to consolidate, o1-preview versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E95 | T6 | T1 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 13 | In Task Six: Draft persuasive letter, Vincent AI versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E96 | T6 | T2 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Figure 13 | In Task Six: Draft persuasive letter, o1-preview versus No AI on Time spent (minutes), for Full sample | p. 17 ✓ “Figures 8 through 13 provide additional insight into how AI affects the distribution of time spent across the six forms of legal work.” |
| E97 | T1 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task One: Draft client email, Vincent AI versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E98 | T1 | T2 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task One: Draft client email, o1-preview versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E99 | T2 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task Two: Draft legal memo, Vincent AI versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E100 | T2 | T2 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task Two: Draft legal memo, o1-preview versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E101 | T3 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task Three: Analysis of complaint, Vincent AI versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E102 | T3 | T2 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task Three: Analysis of complaint, o1-preview versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E103 | T4 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task Four: Draft NDA, Vincent AI versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E104 | T4 | T2 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task Four: Draft NDA, o1-preview versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E105 | T5 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E106 | T5 | T2 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task Five: Draft motion to consolidate, o1-preview versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E107 | T6 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task Six: Draft persuasive letter, Vincent AI versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E108 | T6 | T2 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Figure 7 | In Task Six: Draft persuasive letter, o1-preview versus No AI on Hallucinations, for Full sample | p. 17 ✓ “The results, presented in Figure 7, indicate that while hallucinations are rare with these tools, they do occur.” |
| E109 | T1 | T1 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task One: Draft client email, Vincent AI versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E110 | T1 | T2 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task One: Draft client email, o1-preview versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E111 | T2 | T1 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task Two: Draft legal memo, Vincent AI versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E112 | T2 | T2 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task Two: Draft legal memo, o1-preview versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E113 | T3 | T1 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task Three: Analysis of complaint, Vincent AI versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E114 | T3 | T2 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task Three: Analysis of complaint, o1-preview versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E115 | T4 | T1 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task Four: Draft NDA, Vincent AI versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E116 | T4 | T2 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task Four: Draft NDA, o1-preview versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E117 | T5 | T1 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E118 | T5 | T2 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task Five: Draft motion to consolidate, o1-preview versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E119 | T6 | T1 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task Six: Draft persuasive letter, Vincent AI versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E120 | T6 | T2 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table 12 | In Task Six: Draft persuasive letter, o1-preview versus No AI on Productivity, for Full sample | p. 22 ✓ “Table 12 presents estimates from specifications that include participant fixed effects, isolating the effect of AI access on productivity using within-participant variation across tasks.” |
| E121 | T1 | T2 vs T1 | O19 | Full sample |  | ai_vs_ai |  | Figure 21 | In Task One: Draft client email, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task using the ratings provided by participants who completed that task” |
| E122 | T2 | T2 vs T1 | O19 | Full sample |  | ai_vs_ai |  | Figure 21 | In Task Two: Draft legal memo, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task using the ratings provided by participants who completed that task” |
| E123 | T3 | T2 vs T1 | O19 | Full sample |  | ai_vs_ai |  | Figure 21 | In Task Three: Analysis of complaint, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task using the ratings provided by participants who completed that task” |
| E124 | T4 | T2 vs T1 | O19 | Full sample |  | ai_vs_ai |  | Figure 21 | In Task Four: Draft NDA, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task using the ratings provided by participants who completed that task” |
| E125 | T5 | T2 vs T1 | O19 | Full sample |  | ai_vs_ai |  | Figure 21 | In Task Five: Draft motion to consolidate, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task using the ratings provided by participants who completed that task” |
| E126 | T6 | T2 vs T1 | O19 | Full sample |  | ai_vs_ai |  | Figure 21 | In Task Six: Draft persuasive letter, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample | p. 25 ✓ “Figure 21 displays the average overall helpfulness ratings of the two AI tools, computed for each task using the ratings provided by participants who completed that task” |
| E127 | T7 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 2 | In All six legal tasks pooled, Vincent AI versus No AI on Overall performance, for Full sample | p. 9 ✓ “We report these findings in Table 2. Weighting all tasks and attributes equally, we find that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” |
| E128 | T7 | T2 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 2 | In All six legal tasks pooled, o1-preview versus No AI on Overall performance, for Full sample | p. 9 ✓ “We report these findings in Table 2. Weighting all tasks and attributes equally, we find that both tools improve work-product quality by somewhere between 0.25 and 0.53 points on our seven-point scale.” |
| E129 | T7 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 3 | In All six legal tasks pooled, Vincent AI versus No AI on Accuracy, for Full sample | p. 9 ✓ “Tables 3 and 4 present these complementary views. Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E130 | T7 | T2 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 3 | In All six legal tasks pooled, o1-preview versus No AI on Accuracy, for Full sample | p. 9 ✓ “Tables 3 and 4 present these complementary views. Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E131 | T7 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 3 | In All six legal tasks pooled, Vincent AI versus No AI on Analysis, for Full sample | p. 9 ✓ “Tables 3 and 4 present these complementary views. Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E132 | T7 | T2 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 3 | In All six legal tasks pooled, o1-preview versus No AI on Analysis, for Full sample | p. 9 ✓ “Tables 3 and 4 present these complementary views. Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E133 | T7 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 3 | In All six legal tasks pooled, Vincent AI versus No AI on Organization, for Full sample | p. 9 ✓ “Tables 3 and 4 present these complementary views. Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E134 | T7 | T2 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 3 | In All six legal tasks pooled, o1-preview versus No AI on Organization, for Full sample | p. 9 ✓ “Tables 3 and 4 present these complementary views. Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E135 | T7 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 3 | In All six legal tasks pooled, Vincent AI versus No AI on Clarity, for Full sample | p. 9 ✓ “Tables 3 and 4 present these complementary views. Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E136 | T7 | T2 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Table 3 | In All six legal tasks pooled, o1-preview versus No AI on Clarity, for Full sample | p. 9 ✓ “Tables 3 and 4 present these complementary views. Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E137 | T7 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 3 | In All six legal tasks pooled, Vincent AI versus No AI on Professionalism, for Full sample | p. 9 ✓ “Tables 3 and 4 present these complementary views. Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E138 | T7 | T2 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Table 3 | In All six legal tasks pooled, o1-preview versus No AI on Professionalism, for Full sample | p. 9 ✓ “Tables 3 and 4 present these complementary views. Table 3 reports the effect of AI access on each quality attribute pooled across all six tasks” |
| E139 | T7 | T1 vs C | O11 | Full sample |  | ai_vs_no_ai |  | Figure 16 | In All six legal tasks pooled, Vincent AI versus No AI on Productivity by first-year GPA, for Full sample | p. 23 ✓ “Figures 14 and 16 report the relationship between GPA and average task-level productivity, while Figures 15 and 17 present the corresponding relationship for average task-level quality scores” |
| E140 | T7 | T2 vs C | O11 | Full sample |  | ai_vs_no_ai |  | Figure 14 | In All six legal tasks pooled, o1-preview versus No AI on Productivity by first-year GPA, for Full sample | p. 23 ✓ “Figures 14 and 16 report the relationship between GPA and average task-level productivity, while Figures 15 and 17 present the corresponding relationship for average task-level quality scores” |
| E141 | T7 | T1 vs C | O12 | Full sample |  | ai_vs_no_ai |  | Figure 17 | In All six legal tasks pooled, Vincent AI versus No AI on Total score by first-year GPA, for Full sample | p. 23 ✓ “Figures 14 and 16 report the relationship between GPA and average task-level productivity, while Figures 15 and 17 present the corresponding relationship for average task-level quality scores” |
| E142 | T7 | T2 vs C | O12 | Full sample |  | ai_vs_no_ai |  | Figure 15 | In All six legal tasks pooled, o1-preview versus No AI on Total score by first-year GPA, for Full sample | p. 23 ✓ “Figures 14 and 16 report the relationship between GPA and average task-level productivity, while Figures 15 and 17 present the corresponding relationship for average task-level quality scores” |
| E143 | T7 | T1 vs C | O13 | Full sample |  | ai_vs_no_ai |  | Figure 19 | In All six legal tasks pooled, Vincent AI versus No AI on Change in standardized performance by baseline performance, for Full sample | p. 24 ✓ “Figures 18 and 19 illustrate this approach for o1-preview and Vincent AI, respectively.” |
| E144 | T7 | T2 vs C | O13 | Full sample |  | ai_vs_no_ai |  | Figure 18 | In All six legal tasks pooled, o1-preview versus No AI on Change in standardized performance by baseline performance, for Full sample | p. 24 ✓ “Figures 18 and 19 illustrate this approach for o1-preview and Vincent AI, respectively.” |
| E145 | T8 | T2 vs T1 | O14 | Full sample |  | ai_vs_ai |  | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI on Intended future use, for Full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants’ experiences with the two AI tools” |
| E146 | T8 | T2 vs T1 | O15 | Full sample |  | ai_vs_ai |  | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI on Self-assessed improvement, for Full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants’ experiences with the two AI tools” |
| E147 | T8 | T2 vs T1 | O16 | Full sample |  | ai_vs_ai |  | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI on Satisfaction, for Full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants’ experiences with the two AI tools” |
| E148 | T8 | T2 vs T1 | O17 | Full sample |  | ai_vs_ai |  | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI on Perceived quality impact, for Full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants’ experiences with the two AI tools” |
| E149 | T8 | T2 vs T1 | O18 | Full sample |  | ai_vs_ai |  | Figure 20 | In Post-experiment survey, o1-preview versus Vincent AI on Perceived speed impact, for Full sample | p. 25 ✓ “Figure 20 displays the average responses to several survey questions, each of which we designed to elicit a distinct dimension of participants’ experiences with the two AI tools” |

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

### E1 — In Task One: Draft client email, Vincent AI versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 4, col With participant FEs, row Draft client email | Fixed effects at participant level |  | 3.86 | 1.7 |  |  |  | 675 | 0.28* | 0.28 | mean_difference | score | 0.16 |  |  | * |  | participant | p. 11 ✓ “Draft client email 3.86 675 Vincent AI 0.68** (0.30) 0.28* (0.16” |  |

*Why est_1 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E2 — In Task One: Draft client email, o1-preview versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 4, col With participant FEs, row Draft client email | Fixed effects at participant level |  | 3.86 | 1.7 |  |  |  | 675 | 0.56* | 0.56 | mean_difference | score | 0.29 |  |  | * |  | participant | p. 11 ✓ “o1-preview \| 0.37 \| (0.29) \| 0.56* \| (0.29)” |  |

*Why est_2 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E3 — In Task Two: Draft legal memo, Vincent AI versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 4, col With participant FEs, row Draft legal memo | Fixed effects at participant level |  | 3.46 | 1.41 |  |  |  | 625 | 0.23 | 0.23 | mean_difference | score | 0.23 |  |  |  |  | participant | p. 11 ✓ “Draft legal memo 3.46 625 Vincent AI 0.38 (0.23) 0.23 (0.23” |  |

*Why est_3 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E4 — In Task Two: Draft legal memo, o1-preview versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 4, col With participant FEs, row Draft legal memo | Fixed effects at participant level |  | 3.46 | 1.41 |  |  |  | 625 | 0.10 | 0.1 | mean_difference | score | 0.28 |  |  |  |  | participant | p. 11 ✓ “o1-preview \| 0.72*** \| (0.23) \| 0.10 \| (0.28)” |  |

*Why est_4 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E5 — In Task Three: Analysis of complaint, Vincent AI versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 4, col With participant FEs, row Analysis of complaint | Fixed effects at participant level |  | 4.88 | 1.32 |  |  |  | 635 | 1.00*** | 1.0 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 11 ✓ “Analysis of complaint 4.88 635 Vincent AI 0.39* (0.22) 1.00*** (0.33” |  |

*Why est_5 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E6 — In Task Three: Analysis of complaint, o1-preview versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 4, col With participant FEs, row Analysis of complaint | Fixed effects at participant level |  | 4.88 | 1.32 |  |  |  | 635 | 0.94*** | 0.94 | mean_difference | score | 0.3 |  |  | *** |  | participant | p. 11 ✓ “o1-preview \| 0.50** \| (0.24) \| 0.94*** \| (0.30)” |  |

*Why est_6 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E7 — In Task Four: Draft NDA, Vincent AI versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 4, col With participant FEs, row Draft NDA | Fixed effects at participant level |  | 5.28 | 0.88 |  |  |  | 635 | (/C0 0.43) | -0.43 | mean_difference | score | 0.3 |  |  |  |  | participant | p. 11 ✓ “Draft NDA 5.28 635 Vincent AI 0.01 (0.16) /C0 0.43 (0.30” |  |

*Why est_7 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E8 — In Task Four: Draft NDA, o1-preview versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 4, col With participant FEs, row Draft NDA | Fixed effects at participant level |  | 5.28 | 0.88 |  |  |  | 635 | (/C0 0.08) | -0.08 | mean_difference | score | 0.29 |  |  |  |  | participant | p. 11 ✓ “o1-preview \| (/C0 0.22) \| (0.17) \| (/C0 0.08) \| (0.29)” |  |

*Why est_8 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E9 — In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 4, col With participant FEs, row Draft motion to consolidate | Fixed effects at participant level |  | 3.5 | 1.3 |  |  |  | 634 | 0.28* | 0.28 | mean_difference | score | 0.16 |  |  | * |  | participant | p. 11 ✓ “Draft motion to consolidate 3.50 634 Vincent AI 0.42* (0.25) 0.28* (0.16” |  |

*Why est_9 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E10 — In Task Five: Draft motion to consolidate, o1-preview versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 4, col With participant FEs, row Draft motion to consolidate | Fixed effects at participant level |  | 3.5 | 1.3 |  |  |  | 634 | 0.41 | 0.41 | mean_difference | score | 0.27 |  |  |  |  | participant | p. 11 ✓ “o1-preview \| 1.01*** \| (0.22) \| 0.41 \| (0.27)” |  |

*Why est_10 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E11 — In Task Six: Draft persuasive letter, Vincent AI versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 4, col With participant FEs, row Draft persuasive letter | Fixed effects at participant level |  | 3.91 | 1.86 |  |  |  | 630 | 0.28* | 0.28 | mean_difference | score | 0.16 |  |  | * |  | participant | p. 11 ✓ “Draft persuasive letter 3.91 630 Vincent AI 0.35 (0.34) 0.28* (0.16” |  |

*Why est_11 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E12 — In Task Six: Draft persuasive letter, o1-preview versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 4, col With participant FEs, row Draft persuasive letter | Fixed effects at participant level |  | 3.91 | 1.86 |  |  |  | 630 | 1.28*** | 1.28 | mean_difference | score | 0.3 |  |  | *** |  | participant | p. 11 ✓ “o1-preview \| 0.82*** \| (0.31) \| 1.28*** \| (0.30)” |  |

*Why est_12 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E13 — In Task One: Draft client email, Vincent AI versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 5, col Effect, row Draft client email | Fixed effects at participant level |  | 3.25 | 1.71 |  |  |  | 135 | (/C0 0.05) | -0.05 | mean_difference | score | 0.15 |  |  |  |  | participant | p. 14 ✓ “Draft client email 3.25 135 Vincent AI /C0 0.05 (0.15) /C0 1.6” |  |

*Why est_13 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E14 — In Task One: Draft client email, o1-preview versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 5, col Effect, row Draft client email | Fixed effects at participant level |  | 3.25 | 1.71 |  |  |  | 135 | (/C0 0.21) | -0.21 | mean_difference | score | 0.29 |  |  |  |  | participant | p. 14 ✓ “o1-preview \| (/C0 0.21) \| (0.29) \| (/C0 6.3%)” |  |

*Why est_14 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E15 — In Task Two: Draft legal memo, Vincent AI versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 5, col Effect, row Draft legal memo | Fixed effects at participant level |  | 3.02 | 1.2 |  |  |  | 125 | 0.09 | 0.09 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 14 ✓ “Draft legal memo 3.02 125 Vincent AI 0.09 (0.32) +3.0” |  |

*Why est_15 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E16 — In Task Two: Draft legal memo, o1-preview versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 5, col Effect, row Draft legal memo | Fixed effects at participant level |  | 3.02 | 1.2 |  |  |  | 125 | (/C0 0.67**) | -0.67 | mean_difference | score | 0.33 |  |  | ** |  | participant | p. 14 ✓ “o1-preview \| (/C0 0.67**) \| (0.33) \| (/C0 22.1%)” |  |

*Why est_16 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E17 — In Task Three: Analysis of complaint, Vincent AI versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 5, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 5.1 | 1.26 |  |  |  | 127 | 0.95*** | 0.95 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 14 ✓ “Analysis of complaint 5.10 127 Vincent AI 0.95*** (0.33) +18.6” |  |

*Why est_17 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E18 — In Task Three: Analysis of complaint, o1-preview versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 5, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 5.1 | 1.26 |  |  |  | 127 | 0.98*** | 0.98 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 14 ✓ “o1-preview \| 0.98*** \| (0.33) \| +19.2%” |  |

*Why est_18 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E19 — In Task Four: Draft NDA, Vincent AI versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 5, col Effect, row Draft NDA | Fixed effects at participant level |  | 5.7 | 0.8 |  |  |  | 127 | (/C0 0.60*) | -0.6 | mean_difference | score | 0.33 |  |  | * |  | participant | p. 14 ✓ “Draft NDA 5.70 127 Vincent AI /C0 0.60* (0.33) /C0 10.6” |  |

*Why est_19 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E20 — In Task Four: Draft NDA, o1-preview versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 5, col Effect, row Draft NDA | Fixed effects at participant level |  | 5.7 | 0.8 |  |  |  | 127 | (/C0 0.05) | -0.05 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 14 ✓ “o1-preview \| (/C0 0.05) \| (0.32) \| (/C0 0.9%)” |  |

*Why est_20 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E21 — In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 5, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 3.78 | 1.33 |  |  |  | 127 | (/C0 0.05) | -0.05 | mean_difference | score | 0.15 |  |  |  |  | participant | p. 14 ✓ “Draft motion to consolidate 3.78 127 Vincent AI /C0 0.05 (0.15) /C0 1.4” |  |

*Why est_21 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E22 — In Task Five: Draft motion to consolidate, o1-preview versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 5, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 3.78 | 1.33 |  |  |  | 127 | (/C0 0.27) | -0.27 | mean_difference | score | 0.3 |  |  |  |  | participant | p. 14 ✓ “o1-preview \| (/C0 0.27) \| (0.30) \| (/C0 7.2%)” |  |

*Why est_22 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E23 — In Task Six: Draft persuasive letter, Vincent AI versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 5, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 3.44 | 1.89 |  |  |  | 126 | (/C0 0.05) | -0.05 | mean_difference | score | 0.15 |  |  |  |  | participant | p. 14 ✓ “Draft persuasive letter 3.44 126 Vincent AI /C0 0.05 (0.15) /C0 1.5” |  |

*Why est_23 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E24 — In Task Six: Draft persuasive letter, o1-preview versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 5, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 3.44 | 1.89 |  |  |  | 126 | 0.85*** | 0.85 | mean_difference | score | 0.29 |  |  | *** |  | participant | p. 14 ✓ “o1-preview \| 0.85*** \| (0.29) \| +24.6%” |  |

*Why est_24 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E25 — In Task One: Draft client email, Vincent AI versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 6, col Effect, row Draft client email | Fixed effects at participant level |  | 3.64 | 1.62 |  |  |  | 135 | 0.04 | 0.04 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 15 ✓ “Draft client email 3.64 135 Vincent AI 0.04 (0.32) +1.1” |  |

*Why est_25 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E26 — In Task One: Draft client email, o1-preview versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 6, col Effect, row Draft client email | Fixed effects at participant level |  | 3.64 | 1.62 |  |  |  | 135 | (/C0 0.02) | -0.02 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 15 ✓ “o1-preview \| (/C0 0.02) \| (0.32) \| (/C0 0.5%)” |  |

*Why est_26 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E27 — In Task Two: Draft legal memo, Vincent AI versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 6, col Effect, row Draft legal memo | Fixed effects at participant level |  | 3.16 | 1.13 |  |  |  | 125 | 0.16 | 0.16 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 15 ✓ “Draft legal memo 3.16 125 Vincent AI 0.16 (0.32) +5.0” |  |

*Why est_27 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E28 — In Task Two: Draft legal memo, o1-preview versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 6, col Effect, row Draft legal memo | Fixed effects at participant level |  | 3.16 | 1.13 |  |  |  | 125 | (/C0 0.24) | -0.24 | mean_difference | score | 0.33 |  |  |  |  | participant | p. 15 ✓ “o1-preview \| (/C0 0.24) \| (0.33) \| (/C0 7.7%)” |  |

*Why est_28 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E29 — In Task Three: Analysis of complaint, Vincent AI versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 6, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 4.62 | 1.39 |  |  |  | 127 | 1.02*** | 1.02 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 15 ✓ “Analysis of complaint 4.62 127 Vincent AI 1.02*** (0.33) +22.0” |  |

*Why est_29 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E30 — In Task Three: Analysis of complaint, o1-preview versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 6, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 4.62 | 1.39 |  |  |  | 127 | 0.97*** | 0.97 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 15 ✓ “o1-preview \| 0.97*** \| (0.33) \| +20.9%” |  |

*Why est_30 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E31 — In Task Four: Draft NDA, Vincent AI versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table 6, col Effect, row Draft NDA | Fixed effects at participant level |  | 4.93 | 0.91 |  |  |  | 127 | (/C0 0.66**) | -0.66 | mean_difference | score | 0.33 |  |  | ** |  | participant | p. 15 ✓ “Draft NDA 4.93 127 Vincent AI /C0 0.66** (0.33) /C0 13.3” |  |

*Why est_31 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E32 — In Task Four: Draft NDA, o1-preview versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table 6, col Effect, row Draft NDA | Fixed effects at participant level |  | 4.93 | 0.91 |  |  |  | 127 | (/C0 0.02) | -0.02 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 15 ✓ “o1-preview \| (/C0 0.02) \| (0.32) \| (/C0 0.3%)” |  |

*Why est_32 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E33 — In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table 6, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 3.42 | 1.29 |  |  |  | 127 | 0.16 | 0.16 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 15 ✓ “Draft motion to consolidate 3.42 127 Vincent AI 0.16 (0.32) +4.8” |  |

*Why est_33 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E34 — In Task Five: Draft motion to consolidate, o1-preview versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table 6, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 3.42 | 1.29 |  |  |  | 127 | 0.16 | 0.16 | mean_difference | score | 0.33 |  |  |  |  | participant | p. 15 ✓ “o1-preview \| 0.16 \| (0.33) \| +4.7%” |  |

*Why est_34 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E35 — In Task Six: Draft persuasive letter, Vincent AI versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table 6, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 3.46 | 1.85 |  |  |  | 126 | 0.35 | 0.35 | mean_difference | score | 0.33 |  |  |  |  | participant | p. 15 ✓ “Draft persuasive letter 3.46 126 Vincent AI 0.35 (0.33) +10.2” |  |

*Why est_35 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E36 — In Task Six: Draft persuasive letter, o1-preview versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 6, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 3.46 | 1.85 |  |  |  | 126 | 1.38*** | 1.38 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 15 ✓ “o1-preview \| 1.38*** \| (0.33) \| +39.8%” |  |

*Why est_36 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E37 — In Task One: Draft client email, Vincent AI versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 7, col Effect, row Draft client email | Fixed effects at participant level |  | 4.05 | 1.6 |  |  |  | 135 | 0.08 | 0.08 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 15 ✓ “Draft client email 4.05 135 Vincent AI 0.08 (0.32) +2.1” |  |

*Why est_37 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E38 — In Task One: Draft client email, o1-preview versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table 7, col Effect, row Draft client email | Fixed effects at participant level |  | 4.05 | 1.6 |  |  |  | 135 | 0.49 | 0.49 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 15 ✓ “o1-preview \| 0.49 \| (0.32) \| +12.1%” |  |

*Why est_38 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E39 — In Task Two: Draft legal memo, Vincent AI versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table 7, col Effect, row Draft legal memo | Fixed effects at participant level |  | 4.14 | 1.57 |  |  |  | 125 | (/C0 0.07) | -0.07 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 15 ✓ “Draft legal memo 4.14 125 Vincent AI /C0 0.07 (0.32) /C0 1.8” |  |

*Why est_39 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E40 — In Task Two: Draft legal memo, o1-preview versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table 7, col Effect, row Draft legal memo | Fixed effects at participant level |  | 4.14 | 1.57 |  |  |  | 125 | 0.19 | 0.19 | mean_difference | score | 0.33 |  |  |  |  | participant | p. 15 ✓ “o1-preview \| 0.19 \| (0.33) \| +4.6%” |  |

*Why est_40 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E41 — In Task Three: Analysis of complaint, Vincent AI versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table 7, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 4.8 | 1.26 |  |  |  | 127 | 1.16*** | 1.16 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 15 ✓ “Analysis of complaint 4.80 127 Vincent AI 1.16*** (0.33) +24.2” |  |

*Why est_41 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E42 — In Task Three: Analysis of complaint, o1-preview versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Table 7, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 4.8 | 1.26 |  |  |  | 127 | 1.05*** | 1.05 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 15 ✓ “o1-preview \| 1.05*** \| (0.33) \| +21.8%” |  |

*Why est_42 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E43 — In Task Four: Draft NDA, Vincent AI versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table 7, col Effect, row Draft NDA | Fixed effects at participant level |  | 5.05 | 0.79 |  |  |  | 127 | (/C0 0.49) | -0.49 | mean_difference | score | 0.33 |  |  |  |  | participant | p. 15 ✓ “Draft NDA 5.05 127 Vincent AI /C0 0.49 (0.33) /C0 9.7” |  |

*Why est_43 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E44 — In Task Four: Draft NDA, o1-preview versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | Table 7, col Effect, row Draft NDA | Fixed effects at participant level |  | 5.05 | 0.79 |  |  |  | 127 | (/C0 0.11) | -0.11 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 15 ✓ “o1-preview \| (/C0 0.11) \| (0.32) \| (/C0 2.2%)” |  |

*Why est_44 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E45 — In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | Table 7, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 3.47 | 1.39 |  |  |  | 127 | 0.63* | 0.63 | mean_difference | score | 0.32 |  |  | * |  | participant | p. 15 ✓ “Draft motion to consolidate 3.47 127 Vincent AI 0.63* (0.32) +18.2” |  |

*Why est_45 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E46 — In Task Five: Draft motion to consolidate, o1-preview versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | Table 7, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 3.47 | 1.39 |  |  |  | 127 | 0.81** | 0.81 | mean_difference | score | 0.33 |  |  | ** |  | participant | p. 15 ✓ “o1-preview \| 0.81** \| (0.33) \| +23.3%” |  |

*Why est_46 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E47 — In Task Six: Draft persuasive letter, Vincent AI versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47 | main | Table 7, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 4.0 | 1.99 |  |  |  | 126 | 0.18 | 0.18 | mean_difference | score | 0.33 |  |  |  |  | participant | p. 15 ✓ “Draft persuasive letter 4.00 126 Vincent AI 0.18 (0.33) +4.5” |  |

*Why est_47 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E48 — In Task Six: Draft persuasive letter, o1-preview versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48 | main | Table 7, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 4.0 | 1.99 |  |  |  | 126 | 1.51*** | 1.51 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 15 ✓ “o1-preview \| 1.51*** \| (0.33) \| +37.9%” |  |

*Why est_48 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E49 — In Task One: Draft client email, Vincent AI versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | Table 8, col Effect, row Draft client email | Fixed effects at participant level |  | 4.11 | 1.47 |  |  |  | 135 | 0.58* | 0.58 | mean_difference | score | 0.32 |  |  | * |  | participant | p. 16 ✓ “Draft client email 4.11 135 Vincent AI 0.58* (0.32) +14.2” |  |

*Why est_49 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E50 — In Task One: Draft client email, o1-preview versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50 | main | Table 8, col Effect, row Draft client email | Fixed effects at participant level |  | 4.11 | 1.47 |  |  |  | 135 | 1.27*** | 1.27 | mean_difference | score | 0.32 |  |  | *** |  | participant | p. 16 ✓ “o1-preview \| 1.27*** \| (0.32) \| +30.9%” |  |

*Why est_50 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E51 — In Task Two: Draft legal memo, Vincent AI versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51 | main | Table 8, col Effect, row Draft legal memo | Fixed effects at participant level |  | 3.35 | 1.33 |  |  |  | 125 | 0.55* | 0.55 | mean_difference | score | 0.32 |  |  | * |  | participant | p. 16 ✓ “Draft legal memo 3.35 125 Vincent AI 0.55* (0.32) +16.6” |  |

*Why est_51 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E52 — In Task Two: Draft legal memo, o1-preview versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52 | main | Table 8, col Effect, row Draft legal memo | Fixed effects at participant level |  | 3.35 | 1.33 |  |  |  | 125 | 0.16 | 0.16 | mean_difference | score | 0.33 |  |  |  |  | participant | p. 16 ✓ “o1-preview \| 0.16 \| (0.33) \| +4.8%” |  |

*Why est_52 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E53 — In Task Three: Analysis of complaint, Vincent AI versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53 | main | Table 8, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 5.05 | 1.15 |  |  |  | 127 | 0.84** | 0.84 | mean_difference | score | 0.33 |  |  | ** |  | participant | p. 16 ✓ “Analysis of complaint 5.05 127 Vincent AI 0.84** (0.33) +16.7” |  |

*Why est_53 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E54 — In Task Three: Analysis of complaint, o1-preview versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54 | main | Table 8, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 5.05 | 1.15 |  |  |  | 127 | 0.71** | 0.71 | mean_difference | score | 0.33 |  |  | ** |  | participant | p. 16 ✓ “o1-preview \| 0.71** \| (0.33) \| +14.0%” |  |

*Why est_54 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E55 — In Task Four: Draft NDA, Vincent AI versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55 | main | Table 8, col Effect, row Draft NDA | Fixed effects at participant level |  | 5.14 | 0.77 |  |  |  | 127 | (/C0 0.46) | -0.46 | mean_difference | score | 0.33 |  |  |  |  | participant | p. 16 ✓ “Draft NDA 5.14 127 Vincent AI /C0 0.46 (0.33) /C0 8.9” |  |

*Why est_55 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E56 — In Task Four: Draft NDA, o1-preview versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_56 | main | Table 8, col Effect, row Draft NDA | Fixed effects at participant level |  | 5.14 | 0.77 |  |  |  | 127 | (/C0 0.07) | -0.07 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 16 ✓ “o1-preview \| (/C0 0.07) \| (0.32) \| (/C0 1.4%)” |  |

*Why est_56 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E57 — In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_57 | main | Table 8, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 3.42 | 0.84 |  |  |  | 126 | 0.33 | 0.33 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 16 ✓ “Draft motion to consolidate 3.42 126 Vincent AI 0.33 (0.32) +9.5” |  |

*Why est_57 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E58 — In Task Five: Draft motion to consolidate, o1-preview versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_58 | main | Table 8, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 3.42 | 0.84 |  |  |  | 126 | 0.16 | 0.16 | mean_difference | score | 0.33 |  |  |  |  | participant | p. 16 ✓ “o1-preview \| 0.16 \| (0.33) \| +4.5%” |  |

*Why est_58 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E59 — In Task Six: Draft persuasive letter, Vincent AI versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_59 | main | Table 8, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 4.44 | 1.41 |  |  |  | 126 | 0.88*** | 0.88 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 16 ✓ “Draft persuasive letter 4.44 126 Vincent AI 0.88*** (0.33) +19.8” |  |

*Why est_59 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E60 — In Task Six: Draft persuasive letter, o1-preview versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_60 | main | Table 8, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 4.44 | 1.41 |  |  |  | 126 | 1.29*** | 1.29 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 16 ✓ “o1-preview \| 1.29*** \| (0.33) \| +29.0%” |  |

*Why est_60 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E61 — In Task One: Draft client email, Vincent AI versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_61 | main | Table 9, col Effect, row Draft client email | Fixed effects at participant level |  | 4.3 | 1.95 |  |  |  | 135 | 0.36 | 0.36 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 16 ✓ “Draft client email 4.30 135 Vincent AI 0.36 (0.32) +8.3” |  |

*Why est_61 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E62 — In Task One: Draft client email, o1-preview versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_62 | main | Table 9, col Effect, row Draft client email | Fixed effects at participant level |  | 4.3 | 1.95 |  |  |  | 135 | 1.26*** | 1.26 | mean_difference | score | 0.32 |  |  | *** |  | participant | p. 16 ✓ “o1-preview \| 1.26*** \| (0.32) \| +29.3%” |  |

*Why est_62 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E63 — In Task Two: Draft legal memo, Vincent AI versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_63 | main | Table 9, col Effect, row Draft legal memo | Fixed effects at participant level |  | 3.63 | 1.56 |  |  |  | 125 | 0.44 | 0.44 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 16 ✓ “Draft legal memo 3.63 125 Vincent AI 0.44 (0.32) +12.1” |  |

*Why est_63 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E64 — In Task Two: Draft legal memo, o1-preview versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_64 | main | Table 9, col Effect, row Draft legal memo | Fixed effects at participant level |  | 3.63 | 1.56 |  |  |  | 125 | 0.68** | 0.68 | mean_difference | score | 0.33 |  |  | ** |  | participant | p. 16 ✓ “o1-preview \| 0.68** \| (0.33) \| +18.6%” |  |

*Why est_64 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E65 — In Task Three: Analysis of complaint, Vincent AI versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_65 | main | Table 9, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 4.83 | 1.52 |  |  |  | 127 | 1.41*** | 1.41 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 16 ✓ “Analysis of complaint 4.83 127 Vincent AI 1.41*** (0.33) +29.2” |  |

*Why est_65 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E66 — In Task Three: Analysis of complaint, o1-preview versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_66 | main | Table 9, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 4.83 | 1.52 |  |  |  | 127 | 1.40*** | 1.4 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 16 ✓ “o1-preview \| 1.40*** \| (0.33) \| +28.9%” |  |

*Why est_66 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E67 — In Task Four: Draft NDA, Vincent AI versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_67 | main | Table 9, col Effect, row Draft NDA | Fixed effects at participant level |  | 5.58 | 0.91 |  |  |  | 127 | (/C0 0.33) | -0.33 | mean_difference | score | 0.33 |  |  |  |  | participant | p. 16 ✓ “Draft NDA 5.58 127 Vincent AI /C0 0.33 (0.33) /C0 6.0” |  |

*Why est_67 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E68 — In Task Four: Draft NDA, o1-preview versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_68 | main | Table 9, col Effect, row Draft NDA | Fixed effects at participant level |  | 5.58 | 0.91 |  |  |  | 127 | (/C0 0.18) | -0.18 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 16 ✓ “o1-preview \| (/C0 0.18) \| (0.32) \| (/C0 3.2%)” |  |

*Why est_68 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E69 — In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_69 | main | Table 9, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 3.4 | 1.57 |  |  |  | 127 | 0.35 | 0.35 | mean_difference | score | 0.32 |  |  |  |  | participant | p. 16 ✓ “Draft motion to consolidate 3.40 127 Vincent AI 0.35 (0.32) +10.2” |  |

*Why est_69 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E70 — In Task Five: Draft motion to consolidate, o1-preview versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_70 | main | Table 9, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 3.4 | 1.57 |  |  |  | 127 | 0.82** | 0.82 | mean_difference | score | 0.33 |  |  | ** |  | participant | p. 16 ✓ “o1-preview \| 0.82** \| (0.33) \| +24.2%” |  |

*Why est_70 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E71 — In Task Six: Draft persuasive letter, Vincent AI versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_71 | main | Table 9, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 4.23 | 1.97 |  |  |  | 126 | 0.40 | 0.4 | mean_difference | score | 0.33 |  |  |  |  | participant | p. 16 ✓ “Draft persuasive letter 4.23 126 Vincent AI 0.40 (0.33) +9.5” |  |

*Why est_71 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E72 — In Task Six: Draft persuasive letter, o1-preview versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_72 | main | Table 9, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 4.23 | 1.97 |  |  |  | 126 | 1.75*** | 1.75 | mean_difference | score | 0.33 |  |  | *** |  | participant | p. 16 ✓ “o1-preview \| 1.75*** \| (0.33) \| +41.3%” |  |

*Why est_72 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E73 — In Task One: Draft client email, Vincent AI versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_73 | main | Table 10, col Effect, row Draft client email | Fixed effects at participant level |  | 0.84 | 0.16 |  |  |  | 134 | (/C0 0.17***) | -0.17 | mean_difference | fraction | 0.03 |  |  | *** |  | participant | p. 18 ✓ “Draft client email 0.84 134 Vincent AI /C0 0.17*** (0.03) /C0 20.2” |  |

*Why est_73 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E74 — In Task One: Draft client email, o1-preview versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_74 | main | Table 10, col Effect, row Draft client email | Fixed effects at participant level |  | 0.84 | 0.16 |  |  |  | 134 | (/C0 0.05) | -0.05 | mean_difference | fraction | 0.06 |  |  |  |  | participant | p. 18 ✓ “o1-preview \| (/C0 0.05) \| (0.06) \| (/C0 6.4%)” |  |

*Why est_74 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E75 — In Task Two: Draft legal memo, Vincent AI versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_75 | main | Table 10, col Effect, row Draft legal memo | Fixed effects at participant level |  | 0.76 | 0.19 |  |  |  | 124 | (/C0 0.18***) | -0.18 | mean_difference | fraction | 0.05 |  |  | *** |  | participant | p. 18 ✓ “Draft legal memo 0.76 124 Vincent AI /C0 0.18*** (0.05) /C0 23.5” |  |

*Why est_75 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E76 — In Task Two: Draft legal memo, o1-preview versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_76 | main | Table 10, col Effect, row Draft legal memo | Fixed effects at participant level |  | 0.76 | 0.19 |  |  |  | 124 | (/C0 0.20***) | -0.2 | mean_difference | fraction | 0.06 |  |  | *** |  | participant | p. 18 ✓ “o1-preview \| (/C0 0.20***) \| (0.06) \| (/C0 25.7%)” |  |

*Why est_76 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E77 — In Task Three: Analysis of complaint, Vincent AI versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_77 | main | Table 10, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 0.89 | 0.14 |  |  |  | 126 | (/C0 0.25***) | -0.25 | mean_difference | fraction | 0.05 |  |  | *** |  | participant | p. 18 ✓ “Analysis of complaint 0.89 126 Vincent AI /C0 0.25*** (0.05) /C0 27.6” |  |

*Why est_77 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E78 — In Task Three: Analysis of complaint, o1-preview versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_78 | main | Table 10, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 0.89 | 0.14 |  |  |  | 126 | (/C0 0.22***) | -0.22 | mean_difference | fraction | 0.05 |  |  | *** |  | participant | p. 18 ✓ “o1-preview \| (/C0 0.22***) \| (0.05) \| (/C0 25.1%)” |  |

*Why est_78 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E79 — In Task Four: Draft NDA, Vincent AI versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_79 | main | Table 10, col Effect, row Draft NDA | Fixed effects at participant level |  | 0.54 | 0.25 |  |  |  | 127 | (/C0 0.06) | -0.06 | mean_difference | fraction | 0.06 |  |  |  |  | participant | p. 18 ✓ “Draft NDA 0.54 127 Vincent AI /C0 0.06 (0.06) /C0 11.9” |  |

*Why est_79 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E80 — In Task Four: Draft NDA, o1-preview versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_80 | main | Table 10, col Effect, row Draft NDA | Fixed effects at participant level |  | 0.54 | 0.25 |  |  |  | 127 | (/C0 0.02) | -0.02 | mean_difference | fraction | 0.05 |  |  |  |  | participant | p. 18 ✓ “o1-preview \| (/C0 0.02) \| (0.05) \| (/C0 3.9%)” |  |

*Why est_80 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E81 — In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_81 | main | Table 10, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 0.64 | 0.27 |  |  |  | 127 | (/C0 0.17***) | -0.17 | mean_difference | fraction | 0.03 |  |  | *** |  | participant | p. 18 ✓ “Draft motion to consolidate 0.64 127 Vincent AI /C0 0.17*** (0.03) /C0 26.5” |  |

*Why est_81 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E82 — In Task Five: Draft motion to consolidate, o1-preview versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_82 | main | Table 10, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 0.64 | 0.27 |  |  |  | 127 | (/C0 0.21***) | -0.21 | mean_difference | fraction | 0.05 |  |  | *** |  | participant | p. 18 ✓ “o1-preview \| (/C0 0.21***) \| (0.05) \| (/C0 33.0%)” |  |

*Why est_82 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E83 — In Task Six: Draft persuasive letter, Vincent AI versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_83 | main | Table 10, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 0.74 | 0.24 |  |  |  | 126 | (/C0 0.17***) | -0.17 | mean_difference | fraction | 0.03 |  |  | *** |  | participant | p. 18 ✓ “Draft persuasive letter 0.74 126 Vincent AI /C0 0.17*** (0.03) /C0 22.9” |  |

*Why est_83 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E84 — In Task Six: Draft persuasive letter, o1-preview versus No AI on Time spent (share), for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_84 | main | Table 10, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 0.74 | 0.24 |  |  |  | 126 | (/C0 0.16***) | -0.16 | mean_difference | fraction | 0.05 |  |  | *** |  | participant | p. 18 ✓ “o1-preview \| (/C0 0.16***) \| (0.05) \| (/C0 22.1%)” |  |

*Why est_84 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E85 — In Task One: Draft client email, Vincent AI versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E86 — In Task One: Draft client email, o1-preview versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E87 — In Task Two: Draft legal memo, Vincent AI versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E88 — In Task Two: Draft legal memo, o1-preview versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E89 — In Task Three: Analysis of complaint, Vincent AI versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E90 — In Task Three: Analysis of complaint, o1-preview versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E91 — In Task Four: Draft NDA, Vincent AI versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E92 — In Task Four: Draft NDA, o1-preview versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E93 — In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E94 — In Task Five: Draft motion to consolidate, o1-preview versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E95 — In Task Six: Draft persuasive letter, Vincent AI versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E96 — In Task Six: Draft persuasive letter, o1-preview versus No AI on Time spent (minutes), for Full sample

*No estimate mapped.*

### E97 — In Task One: Draft client email, Vincent AI versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E98 — In Task One: Draft client email, o1-preview versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E99 — In Task Two: Draft legal memo, Vincent AI versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E100 — In Task Two: Draft legal memo, o1-preview versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E101 — In Task Three: Analysis of complaint, Vincent AI versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E102 — In Task Three: Analysis of complaint, o1-preview versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E103 — In Task Four: Draft NDA, Vincent AI versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E104 — In Task Four: Draft NDA, o1-preview versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E105 — In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E106 — In Task Five: Draft motion to consolidate, o1-preview versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E107 — In Task Six: Draft persuasive letter, Vincent AI versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E108 — In Task Six: Draft persuasive letter, o1-preview versus No AI on Hallucinations, for Full sample

*No estimate mapped.*

### E109 — In Task One: Draft client email, Vincent AI versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_85 | main | Table 12, col Effect, row Draft client email | Fixed effects at participant level |  | 23.57 | 10.7 |  |  |  | 134 | 17.16*** | 17.16 | mean_difference | index (score/time fraction) | 3.21 |  |  | *** |  | participant | p. 22 ✓ “Draft client email 23.57 134 Vincent AI 17.16*** (3.21) +72.8” |  |

*Why est_85 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E110 — In Task One: Draft client email, o1-preview versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_86 | main | Table 12, col Effect, row Draft client email | Fixed effects at participant level |  | 23.57 | 10.7 |  |  |  | 134 | 4.97 | 4.97 | mean_difference | index (score/time fraction) | 6.5 |  |  |  |  | participant | p. 22 ✓ “o1-preview \| 4.97 \| (6.50) \| +21.1%” |  |

*Why est_86 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E111 — In Task Two: Draft legal memo, Vincent AI versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_87 | main | Table 12, col Effect, row Draft legal memo | Fixed effects at participant level |  | 24.08 | 10.02 |  |  |  | 124 | 19.27*** | 19.27 | mean_difference | index (score/time fraction) | 6.0 |  |  | *** |  | participant | p. 22 ✓ “Draft legal memo 24.08 124 Vincent AI 19.27*** (6.00) +80.0” |  |

*Why est_87 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E112 — In Task Two: Draft legal memo, o1-preview versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_88 | main | Table 12, col Effect, row Draft legal memo | Fixed effects at participant level |  | 24.08 | 10.02 |  |  |  | 124 | 25.86*** | 25.86 | mean_difference | index (score/time fraction) | 7.23 |  |  | *** |  | participant | p. 22 ✓ “o1-preview \| 25.86*** \| (7.23) \| +107.4%” |  |

*Why est_88 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E113 — In Task Three: Analysis of complaint, Vincent AI versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_89 | main | Table 12, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 28.55 | 9.63 |  |  |  | 126 | 26.08*** | 26.08 | mean_difference | index (score/time fraction) | 8.8 |  |  | *** |  | participant | p. 22 ✓ “Analysis of complaint 28.55 126 Vincent AI 26.08*** (8.80) +91.4” |  |

*Why est_89 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E114 — In Task Three: Analysis of complaint, o1-preview versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_90 | main | Table 12, col Effect, row Analysis of complaint | Fixed effects at participant level |  | 28.55 | 9.63 |  |  |  | 126 | 22.07*** | 22.07 | mean_difference | index (score/time fraction) | 6.35 |  |  | *** |  | participant | p. 22 ✓ “o1-preview \| 22.07*** \| (6.35) \| +77.3%” |  |

*Why est_90 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E115 — In Task Four: Draft NDA, Vincent AI versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_91 | main | Table 12, col Effect, row Draft NDA | Fixed effects at participant level |  | 67.12 | 50.93 |  |  |  | 127 | 15.72 | 15.72 | mean_difference | index (score/time fraction) | 13.45 |  |  |  |  | participant | p. 22 ✓ “Draft NDA 67.12 127 Vincent AI 15.72 (13.45) +23.4” |  |

*Why est_91 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E116 — In Task Four: Draft NDA, o1-preview versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_92 | main | Table 12, col Effect, row Draft NDA | Fixed effects at participant level |  | 67.12 | 50.93 |  |  |  | 127 | 3.24 | 3.24 | mean_difference | index (score/time fraction) | 10.53 |  |  |  |  | participant | p. 22 ✓ “o1-preview \| 3.24 \| (10.53) \| +4.8%” |  |

*Why est_92 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E117 — In Task Five: Draft motion to consolidate, Vincent AI versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_93 | main | Table 12, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 35.18 | 24.05 |  |  |  | 127 | 17.16*** | 17.16 | mean_difference | index (score/time fraction) | 3.21 |  |  | *** |  | participant | p. 22 ✓ “Draft motion to consolidate 35.18 127 Vincent AI 17.16*** (3.21) +48.8” |  |

*Why est_93 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E118 — In Task Five: Draft motion to consolidate, o1-preview versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_94 | main | Table 12, col Effect, row Draft motion to consolidate | Fixed effects at participant level |  | 35.18 | 24.05 |  |  |  | 127 | 32.11*** | 32.11 | mean_difference | index (score/time fraction) | 9.92 |  |  | *** |  | participant | p. 22 ✓ “o1-preview \| 32.11*** \| (9.92) \| +91.3%” |  |

*Why est_94 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E119 — In Task Six: Draft persuasive letter, Vincent AI versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_95 | main | Table 12, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 28.93 | 13.15 |  |  |  | 126 | 17.16*** | 17.16 | mean_difference | index (score/time fraction) | 3.21 |  |  | *** |  | participant | p. 22 ✓ “Draft persuasive letter 28.93 126 Vincent AI 17.16*** (3.21) +59.3” |  |

*Why est_95 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E120 — In Task Six: Draft persuasive letter, o1-preview versus No AI on Productivity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_96 | main | Table 12, col Effect, row Draft persuasive letter | Fixed effects at participant level |  | 28.93 | 13.15 |  |  |  | 126 | 38.01*** | 38.01 | mean_difference | index (score/time fraction) | 12.81 |  |  | *** |  | participant | p. 22 ✓ “o1-preview \| 38.01*** \| (12.81) \| +131.4%” |  |

*Why est_96 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E121 — In Task One: Draft client email, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample

*No estimate mapped.*

### E122 — In Task Two: Draft legal memo, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample

*No estimate mapped.*

### E123 — In Task Three: Analysis of complaint, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample

*No estimate mapped.*

### E124 — In Task Four: Draft NDA, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample

*No estimate mapped.*

### E125 — In Task Five: Draft motion to consolidate, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample

*No estimate mapped.*

### E126 — In Task Six: Draft persuasive letter, o1-preview versus Vincent AI on Perceived helpfulness, for Full sample

*No estimate mapped.*

### E127 — In All six legal tasks pooled, Vincent AI versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_97 | main | Table 2, col With participant FEs, row Vincent AI | Fixed effects at participant level |  | 4.14 | 1.6 |  |  |  | 3834 | 0.27*** | 0.27 | mean_difference | score | 0.1 |  |  | *** |  | participant | p. 9 ✓ “4.14 3,834 Vincent AI 0.26*** (0.10) 0.27*** (0.10” |  |

*Why est_97 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E128 — In All six legal tasks pooled, o1-preview versus No AI on Overall performance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_98 | main | Table 2, col With participant FEs, row o1-preview | Fixed effects at participant level |  | 4.14 | 1.6 |  |  |  | 3834 | 0.53*** | 0.53 | mean_difference | score | 0.09 |  |  | *** |  | participant | p. 9 ✓ “o1-preview \| 0.52*** \| (0.09) \| 0.53*** \| (0.09)” |  |

*Why est_98 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E129 — In All six legal tasks pooled, Vincent AI versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_99 | main | Table 3, col With participant FEs, row Accuracy | Fixed effects at participant level |  | 4.03 | 1.71 |  |  |  | 767 | 0.03 | 0.03 | mean_difference | score | 0.11 |  |  |  |  | participant | p. 10 ✓ “Accuracy 4.03 767 Vincent AI 0.01 (0.10) 0.03 (0.11” |  |

*Why est_99 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E130 — In All six legal tasks pooled, o1-preview versus No AI on Accuracy, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_100 | main | Table 3, col With participant FEs, row Accuracy | Fixed effects at participant level |  | 4.03 | 1.71 |  |  |  | 767 | 0.10 | 0.1 | mean_difference | score | 0.12 |  |  |  |  | participant | p. 10 ✓ “o1-preview \| 0.09 \| (0.12) \| 0.10 \| (0.12)” |  |

*Why est_100 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E131 — In All six legal tasks pooled, Vincent AI versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_101 | main | Table 3, col With participant FEs, row Analysis | Fixed effects at participant level |  | 3.87 | 1.53 |  |  |  | 767 | 0.17 | 0.17 | mean_difference | score | 0.11 |  |  |  |  | participant | p. 10 ✓ “Analysis 3.87 767 Vincent AI 0.16 (0.12) 0.17 (0.11” |  |

*Why est_101 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E132 — In All six legal tasks pooled, o1-preview versus No AI on Analysis, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_102 | main | Table 3, col With participant FEs, row Analysis | Fixed effects at participant level |  | 3.87 | 1.53 |  |  |  | 767 | 0.36 *** | 0.36 | mean_difference | score | 0.11 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.35 *** \| (0.11) \| 0.36 *** \| (0.11)” |  |

*Why est_102 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E133 — In All six legal tasks pooled, Vincent AI versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_103 | main | Table 3, col With participant FEs, row Organization | Fixed effects at participant level |  | 4.25 | 1.55 |  |  |  | 767 | 0.25 * | 0.25 | mean_difference | score | 0.13 |  |  | * |  | participant | p. 10 ✓ “Organization 4.25 767 Vincent AI 0.23 ∗ (0.13) 0.25 ∗ (0.13” |  |

*Why est_103 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E134 — In All six legal tasks pooled, o1-preview versus No AI on Organization, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_104 | main | Table 3, col With participant FEs, row Organization | Fixed effects at participant level |  | 4.25 | 1.55 |  |  |  | 767 | 0.63 *** | 0.63 | mean_difference | score | 0.12 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.62 *** \| (0.12) \| 0.63 *** \| (0.12)” |  |

*Why est_104 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E135 — In All six legal tasks pooled, Vincent AI versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_105 | main | Table 3, col With participant FEs, row Clarity | Fixed effects at participant level |  | 4.24 | 1.37 |  |  |  | 766 | 0.47 *** | 0.47 | mean_difference | score | 0.1 |  |  | *** |  | participant | p. 10 ✓ “Clarity 4.24 766 Vincent AI 0.46 ∗∗∗ (0.09) 0.47 ∗∗∗ (0.10” |  |

*Why est_105 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E136 — In All six legal tasks pooled, o1-preview versus No AI on Clarity, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_106 | main | Table 3, col With participant FEs, row Clarity | Fixed effects at participant level |  | 4.24 | 1.37 |  |  |  | 766 | 0.61 *** | 0.61 | mean_difference | score | 0.1 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.60 *** \| (0.10) \| 0.61 *** \| (0.10)” |  |

*Why est_106 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E137 — In All six legal tasks pooled, Vincent AI versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_107 | main | Table 3, col With participant FEs, row Professionalism | Fixed effects at participant level |  | 4.32 | 1.76 |  |  |  | 767 | 0.43 *** | 0.43 | mean_difference | score | 0.14 |  |  | *** |  | participant | p. 10 ✓ “Professionalism 4.32 767 Vincent AI 0.42 ∗∗∗ (0.14) 0.43 ∗∗∗ (0.14” |  |

*Why est_107 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E138 — In All six legal tasks pooled, o1-preview versus No AI on Professionalism, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_108 | main | Table 3, col With participant FEs, row Professionalism | Fixed effects at participant level |  | 4.32 | 1.76 |  |  |  | 767 | 0.95 *** | 0.95 | mean_difference | score | 0.13 |  |  | *** |  | participant | p. 10 ✓ “o1-preview \| 0.95 *** \| (0.12) \| 0.95 *** \| (0.13)” |  |

*Why est_108 is the main estimate:* Because this approach more effectively isolates the impact... we rely on the fixed-effects estimates

### E139 — In All six legal tasks pooled, Vincent AI versus No AI on Productivity by first-year GPA, for Full sample

*No estimate mapped.*

### E140 — In All six legal tasks pooled, o1-preview versus No AI on Productivity by first-year GPA, for Full sample

*No estimate mapped.*

### E141 — In All six legal tasks pooled, Vincent AI versus No AI on Total score by first-year GPA, for Full sample

*No estimate mapped.*

### E142 — In All six legal tasks pooled, o1-preview versus No AI on Total score by first-year GPA, for Full sample

*No estimate mapped.*

### E143 — In All six legal tasks pooled, Vincent AI versus No AI on Change in standardized performance by baseline performance, for Full sample

*No estimate mapped.*

### E144 — In All six legal tasks pooled, o1-preview versus No AI on Change in standardized performance by baseline performance, for Full sample

*No estimate mapped.*

### E145 — In Post-experiment survey, o1-preview versus Vincent AI on Intended future use, for Full sample

*No estimate mapped.*

### E146 — In Post-experiment survey, o1-preview versus Vincent AI on Self-assessed improvement, for Full sample

*No estimate mapped.*

### E147 — In Post-experiment survey, o1-preview versus Vincent AI on Satisfaction, for Full sample

*No estimate mapped.*

### E148 — In Post-experiment survey, o1-preview versus Vincent AI on Perceived quality impact, for Full sample

*No estimate mapped.*

### E149 — In Post-experiment survey, o1-preview versus Vincent AI on Perceived speed impact, for Full sample

*No estimate mapped.*

### Estimands without a number

- E85: Figure 8 displays kernel-smoothed distributions but prints no numeric effect.
- E86: Figure 8 displays kernel-smoothed distributions but prints no numeric effect.
- E87: Figure 9 displays kernel-smoothed distributions but prints no numeric effect.
- E88: Figure 9 displays kernel-smoothed distributions but prints no numeric effect.
- E89: Figure 10 displays kernel-smoothed distributions but prints no numeric effect.
- E90: Figure 10 displays kernel-smoothed distributions but prints no numeric effect.
- E91: Figure 11 displays kernel-smoothed distributions but prints no numeric effect.
- E92: Figure 11 displays kernel-smoothed distributions but prints no numeric effect.
- E93: Figure 12 displays kernel-smoothed distributions but prints no numeric effect.
- E94: Figure 12 displays kernel-smoothed distributions but prints no numeric effect.
- E95: Figure 13 displays kernel-smoothed distributions but prints no numeric effect.
- E96: Figure 13 displays kernel-smoothed distributions but prints no numeric effect.
- E97: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E98: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E99: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E100: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E101: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E102: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E103: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E104: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E105: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E106: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E107: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E108: Figure 7 displays a bar chart of hallucinations but prints no numbers.
- E121: Figure 21 displays a bar chart with no printed numbers.
- E122: Figure 21 displays a bar chart with no printed numbers.
- E123: Figure 21 displays a bar chart with no printed numbers.
- E124: Figure 21 displays a bar chart with no printed numbers.
- E125: Figure 21 displays a bar chart with no printed numbers.
- E126: Figure 21 displays a bar chart with no printed numbers.
- E139: Figure 16 displays a scatter plot and fitted lines but prints no numeric estimate of the slope.
- E140: Figure 14 displays a scatter plot and fitted lines but prints no numeric estimate of the slope.
- E141: Figure 17 displays a scatter plot and fitted lines but prints no numeric estimate of the slope.
- E142: Figure 15 displays a scatter plot and fitted lines but prints no numeric estimate of the slope.
- E143: Figure 19 displays a scatter plot and fitted lines but prints no numeric estimate of the slope.
- E144: Figure 18 displays a scatter plot and fitted lines but prints no numeric estimate of the slope.
- E145: Figure 20 displays a bar chart but prints no numbers.
- E146: Figure 20 displays a bar chart but prints no numbers.
- E147: Figure 20 displays a bar chart but prints no numbers.
- E148: Figure 20 displays a bar chart but prints no numbers.
- E149: Figure 20 displays a bar chart but prints no numbers.

### Effect estimates in the exhibits that belong to no estimand

- Table 11, All rows: The effect of GPT-4 on task time spent, reproducing results from another study.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 7 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "within_person" (p. 7 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 10 |
| period_end_year | 2024 (p. 7 ✓) |
| period_end_month | 10 |
| sample_size | 137 (p. 7 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "no" (p. 28 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "137 students participated, with 125 completing all tasks. It is an online randomized controlled trial focusing on the productivity of law students performing legal tasks." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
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
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No access to generative AI while completing the assigned tasks" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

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
| arm_description | "Access to Vincent AI (an AI tool integrating RAG and automated prompting assistance)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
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
| arm_description | "Access to the o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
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
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No access to generative AI while completing the assigned tasks" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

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
| arm_description | "Access to Vincent AI (an AI tool integrating RAG and automated prompting assistance)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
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
| arm_description | "Access to the o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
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
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No access to generative AI while completing the assigned tasks" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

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
| arm_description | "Access to Vincent AI (an AI tool integrating RAG and automated prompting assistance)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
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
| arm_description | "Access to the o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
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
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No access to generative AI while completing the assigned tasks" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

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
| arm_description | "Access to Vincent AI (an AI tool integrating RAG and automated prompting assistance)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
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
| arm_description | "Access to the o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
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
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No access to generative AI while completing the assigned tasks" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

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
| arm_description | "Access to Vincent AI (an AI tool integrating RAG and automated prompting assistance)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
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
| arm_description | "Access to the o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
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
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No access to generative AI while completing the assigned tasks" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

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
| arm_description | "Access to Vincent AI (an AI tool integrating RAG and automated prompting assistance)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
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
| arm_description | "Access to the o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "All six legal tasks pooled" |
| task_label | "other" [proposed: pooled] (p. 9 ✓) |
| soc_major_group | "23" (p. 9 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Represents the pooled results across the six distinct lawyering tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "second- and third-year law students, as well as Master of Laws (LL.M.) students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "intermediate" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 137 (p. 7 ✓) |
| arm_description | "No access to generative AI while completing the assigned tasks" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| is_agentic | null |
| ai_measure | null |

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
| arm_description | "Access to Vincent AI (an AI tool integrating RAG and automated prompting assistance)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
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
| arm_description | "Access to the o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "Post-experiment survey" |
| task_label | "other" [proposed: survey] (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "open_ended" (p. 26 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "A survey measuring the participants' perceptions of the AI tools." |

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
| arm_description | "Access to Vincent AI (an AI tool integrating RAG and automated prompting assistance)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Vincent AI" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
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
| arm_description | "Access to the o1-preview AI reasoning model" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "o1-preview" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

8 task(s), 23 arm(s), 162 result row(s) (54 reference-arm rows, 162 marked main). Quotes found: 594/602.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall performance | Full sample |  | reference | ✓ |  | 3.86 | 1.7 |  |  |  | Table 4, col With participant FEs, row Draft client email |
| T1 | T1 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs, row Draft client email |
| T1 | T2 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 0.56* | 0.29 | * | Table 4, col With participant FEs, row Draft client email |
| T1 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 3.25 | 1.71 |  |  |  | Table 5, col Effect, row Draft client email |
| T1 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0 0.05) | 0.15 |  | Table 5, col Effect, row Draft client email |
| T1 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0 0.21) | 0.29 |  | Table 5, col Effect, row Draft client email |
| T1 | C |  | Analysis | Full sample |  | reference | ✓ |  | 3.64 | 1.62 |  |  |  | Table 6, col Effect, row Draft client email |
| T1 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.04 | 0.32 |  | Table 6, col Effect, row Draft client email |
| T1 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | (/C0 0.02) | 0.32 |  | Table 6, col Effect, row Draft client email |
| T1 | C |  | Organization | Full sample |  | reference | ✓ |  | 4.05 | 1.6 |  |  |  | Table 7, col Effect, row Draft client email |
| T1 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.08 | 0.32 |  | Table 7, col Effect, row Draft client email |
| T1 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.49 | 0.32 |  | Table 7, col Effect, row Draft client email |
| T1 | C |  | Clarity | Full sample |  | reference | ✓ |  | 4.11 | 1.47 |  |  |  | Table 8, col Effect, row Draft client email |
| T1 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.58* | 0.32 | * | Table 8, col Effect, row Draft client email |
| T1 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 1.27*** | 0.32 | *** | Table 8, col Effect, row Draft client email |
| T1 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 4.3 | 1.95 |  |  |  | Table 9, col Effect, row Draft client email |
| T1 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.36 | 0.32 |  | Table 9, col Effect, row Draft client email |
| T1 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 1.26*** | 0.32 | *** | Table 9, col Effect, row Draft client email |
| T1 | C |  | Time spent (share) | Full sample |  | reference | ✓ |  | 0.84 | 0.16 |  |  |  | Table 10, col Effect, row Draft client email |
| T1 | T1 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.17***) | 0.03 | *** | Table 10, col Effect, row Draft client email |
| T1 | T2 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.05) | 0.06 |  | Table 10, col Effect, row Draft client email |
| T1 | C |  | Productivity | Full sample |  | reference | ✓ |  | 23.57 | 10.7 |  |  |  | Table 12, col Effect, row Draft client email |
| T1 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft client email |
| T1 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 4.97 | 6.5 |  | Table 12, col Effect, row Draft client email |
| T2 | C |  | Overall performance | Full sample |  | reference | ✓ |  | 3.46 | 1.41 |  |  |  | Table 4, col With participant FEs, row Draft legal memo |
| T2 | T1 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 0.23 | 0.23 |  | Table 4, col With participant FEs, row Draft legal memo |
| T2 | T2 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 0.10 | 0.28 |  | Table 4, col With participant FEs, row Draft legal memo |
| T2 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 3.02 | 1.2 |  |  |  | Table 5, col Effect, row Draft legal memo |
| T2 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.09 | 0.32 |  | Table 5, col Effect, row Draft legal memo |
| T2 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0 0.67**) | 0.33 | ** | Table 5, col Effect, row Draft legal memo |
| T2 | C |  | Analysis | Full sample |  | reference | ✓ |  | 3.16 | 1.13 |  |  |  | Table 6, col Effect, row Draft legal memo |
| T2 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect, row Draft legal memo |
| T2 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | (/C0 0.24) | 0.33 |  | Table 6, col Effect, row Draft legal memo |
| T2 | C |  | Organization | Full sample |  | reference | ✓ |  | 4.14 | 1.57 |  |  |  | Table 7, col Effect, row Draft legal memo |
| T2 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | (/C0 0.07) | 0.32 |  | Table 7, col Effect, row Draft legal memo |
| T2 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.19 | 0.33 |  | Table 7, col Effect, row Draft legal memo |
| T2 | C |  | Clarity | Full sample |  | reference | ✓ |  | 3.35 | 1.33 |  |  |  | Table 8, col Effect, row Draft legal memo |
| T2 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.55* | 0.32 | * | Table 8, col Effect, row Draft legal memo |
| T2 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect, row Draft legal memo |
| T2 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 3.63 | 1.56 |  |  |  | Table 9, col Effect, row Draft legal memo |
| T2 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.44 | 0.32 |  | Table 9, col Effect, row Draft legal memo |
| T2 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.68** | 0.33 | ** | Table 9, col Effect, row Draft legal memo |
| T2 | C |  | Time spent (share) | Full sample |  | reference | ✓ |  | 0.76 | 0.19 |  |  |  | Table 10, col Effect, row Draft legal memo |
| T2 | T1 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.18***) | 0.05 | *** | Table 10, col Effect, row Draft legal memo |
| T2 | T2 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.20***) | 0.06 | *** | Table 10, col Effect, row Draft legal memo |
| T2 | C |  | Productivity | Full sample |  | reference | ✓ |  | 24.08 | 10.02 |  |  |  | Table 12, col Effect, row Draft legal memo |
| T2 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 19.27*** | 6.0 | *** | Table 12, col Effect, row Draft legal memo |
| T2 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 25.86*** | 7.23 | *** | Table 12, col Effect, row Draft legal memo |
| T3 | C |  | Overall performance | Full sample |  | reference | ✓ |  | 4.88 | 1.32 |  |  |  | Table 4, col With participant FEs, row Analysis of complaint |
| T3 | T1 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 1.00*** | 0.33 | *** | Table 4, col With participant FEs, row Analysis of complaint |
| T3 | T2 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 0.94*** | 0.3 | *** | Table 4, col With participant FEs, row Analysis of complaint |
| T3 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 5.1 | 1.26 |  |  |  | Table 5, col Effect, row Analysis of complaint |
| T3 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.95*** | 0.33 | *** | Table 5, col Effect, row Analysis of complaint |
| T3 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.98*** | 0.33 | *** | Table 5, col Effect, row Analysis of complaint |
| T3 | C |  | Analysis | Full sample |  | reference | ✓ |  | 4.62 | 1.39 |  |  |  | Table 6, col Effect, row Analysis of complaint |
| T3 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 1.02*** | 0.33 | *** | Table 6, col Effect, row Analysis of complaint |
| T3 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.97*** | 0.33 | *** | Table 6, col Effect, row Analysis of complaint |
| T3 | C |  | Organization | Full sample |  | reference | ✓ |  | 4.8 | 1.26 |  |  |  | Table 7, col Effect, row Analysis of complaint |
| T3 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | 1.16*** | 0.33 | *** | Table 7, col Effect, row Analysis of complaint |
| T3 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 1.05*** | 0.33 | *** | Table 7, col Effect, row Analysis of complaint |
| T3 | C |  | Clarity | Full sample |  | reference | ✓ |  | 5.05 | 1.15 |  |  |  | Table 8, col Effect, row Analysis of complaint |
| T3 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.84** | 0.33 | ** | Table 8, col Effect, row Analysis of complaint |
| T3 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.71** | 0.33 | ** | Table 8, col Effect, row Analysis of complaint |
| T3 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 4.83 | 1.52 |  |  |  | Table 9, col Effect, row Analysis of complaint |
| T3 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 1.41*** | 0.33 | *** | Table 9, col Effect, row Analysis of complaint |
| T3 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 1.40*** | 0.33 | *** | Table 9, col Effect, row Analysis of complaint |
| T3 | C |  | Time spent (share) | Full sample |  | reference | ✓ |  | 0.89 | 0.14 |  |  |  | Table 10, col Effect, row Analysis of complaint |
| T3 | T1 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.25***) | 0.05 | *** | Table 10, col Effect, row Analysis of complaint |
| T3 | T2 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.22***) | 0.05 | *** | Table 10, col Effect, row Analysis of complaint |
| T3 | C |  | Productivity | Full sample |  | reference | ✓ |  | 28.55 | 9.63 |  |  |  | Table 12, col Effect, row Analysis of complaint |
| T3 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 26.08*** | 8.8 | *** | Table 12, col Effect, row Analysis of complaint |
| T3 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 22.07*** | 6.35 | *** | Table 12, col Effect, row Analysis of complaint |
| T4 | C |  | Overall performance | Full sample |  | reference | ✓ |  | 5.28 | 0.88 |  |  |  | Table 4, col With participant FEs, row Draft NDA |
| T4 | T1 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | (/C0 0.43) | 0.3 |  | Table 4, col With participant FEs, row Draft NDA |
| T4 | T2 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | (/C0 0.08) | 0.29 |  | Table 4, col With participant FEs, row Draft NDA |
| T4 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 5.7 | 0.8 |  |  |  | Table 5, col Effect, row Draft NDA |
| T4 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0 0.60*) | 0.33 | * | Table 5, col Effect, row Draft NDA |
| T4 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0 0.05) | 0.32 |  | Table 5, col Effect, row Draft NDA |
| T4 | C |  | Analysis | Full sample |  | reference | ✓ |  | 4.93 | 0.91 |  |  |  | Table 6, col Effect, row Draft NDA |
| T4 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | (/C0 0.66**) | 0.33 | ** | Table 6, col Effect, row Draft NDA |
| T4 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | (/C0 0.02) | 0.32 |  | Table 6, col Effect, row Draft NDA |
| T4 | C |  | Organization | Full sample |  | reference | ✓ |  | 5.05 | 0.79 |  |  |  | Table 7, col Effect, row Draft NDA |
| T4 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | (/C0 0.49) | 0.33 |  | Table 7, col Effect, row Draft NDA |
| T4 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | (/C0 0.11) | 0.32 |  | Table 7, col Effect, row Draft NDA |
| T4 | C |  | Clarity | Full sample |  | reference | ✓ |  | 5.14 | 0.77 |  |  |  | Table 8, col Effect, row Draft NDA |
| T4 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | (/C0 0.46) | 0.33 |  | Table 8, col Effect, row Draft NDA |
| T4 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | (/C0 0.07) | 0.32 |  | Table 8, col Effect, row Draft NDA |
| T4 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 5.58 | 0.91 |  |  |  | Table 9, col Effect, row Draft NDA |
| T4 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | (/C0 0.33) | 0.33 |  | Table 9, col Effect, row Draft NDA |
| T4 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | (/C0 0.18) | 0.32 |  | Table 9, col Effect, row Draft NDA |
| T4 | C |  | Time spent (share) | Full sample |  | reference | ✓ |  | 0.54 | 0.25 |  |  |  | Table 10, col Effect, row Draft NDA |
| T4 | T1 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.06) | 0.06 |  | Table 10, col Effect, row Draft NDA |
| T4 | T2 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.02) | 0.05 |  | Table 10, col Effect, row Draft NDA |
| T4 | C |  | Productivity | Full sample |  | reference | ✓ |  | 67.12 | 50.93 |  |  |  | Table 12, col Effect, row Draft NDA |
| T4 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 15.72 | 13.45 |  | Table 12, col Effect, row Draft NDA |
| T4 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 3.24 | 10.53 |  | Table 12, col Effect, row Draft NDA |
| T5 | C |  | Overall performance | Full sample |  | reference | ✓ |  | 3.5 | 1.3 |  |  |  | Table 4, col With participant FEs, row Draft motion to consolidate |
| T5 | T1 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs, row Draft motion to consolidate |
| T5 | T2 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 0.41 | 0.27 |  | Table 4, col With participant FEs, row Draft motion to consolidate |
| T5 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 3.78 | 1.33 |  |  |  | Table 5, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0 0.05) | 0.15 |  | Table 5, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0 0.27) | 0.3 |  | Table 5, col Effect, row Draft motion to consolidate |
| T5 | C |  | Analysis | Full sample |  | reference | ✓ |  | 3.42 | 1.29 |  |  |  | Table 6, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.16 | 0.32 |  | Table 6, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 6, col Effect, row Draft motion to consolidate |
| T5 | C |  | Organization | Full sample |  | reference | ✓ |  | 3.47 | 1.39 |  |  |  | Table 7, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.63* | 0.32 | * | Table 7, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.81** | 0.33 | ** | Table 7, col Effect, row Draft motion to consolidate |
| T5 | C |  | Clarity | Full sample |  | reference | ✓ |  | 3.42 | 0.84 |  |  |  | Table 8, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.33 | 0.32 |  | Table 8, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.16 | 0.33 |  | Table 8, col Effect, row Draft motion to consolidate |
| T5 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 3.4 | 1.57 |  |  |  | Table 9, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.35 | 0.32 |  | Table 9, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.82** | 0.33 | ** | Table 9, col Effect, row Draft motion to consolidate |
| T5 | C |  | Time spent (share) | Full sample |  | reference | ✓ |  | 0.64 | 0.27 |  |  |  | Table 10, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.17***) | 0.03 | *** | Table 10, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.21***) | 0.05 | *** | Table 10, col Effect, row Draft motion to consolidate |
| T5 | C |  | Productivity | Full sample |  | reference | ✓ |  | 35.18 | 24.05 |  |  |  | Table 12, col Effect, row Draft motion to consolidate |
| T5 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft motion to consolidate |
| T5 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 32.11*** | 9.92 | *** | Table 12, col Effect, row Draft motion to consolidate |
| T6 | C |  | Overall performance | Full sample |  | reference | ✓ |  | 3.91 | 1.86 |  |  |  | Table 4, col With participant FEs, row Draft persuasive letter |
| T6 | T1 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 4, col With participant FEs, row Draft persuasive letter |
| T6 | T2 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 1.28*** | 0.3 | *** | Table 4, col With participant FEs, row Draft persuasive letter |
| T6 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 3.44 | 1.89 |  |  |  | Table 5, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | (/C0 0.05) | 0.15 |  | Table 5, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.85*** | 0.29 | *** | Table 5, col Effect, row Draft persuasive letter |
| T6 | C |  | Analysis | Full sample |  | reference | ✓ |  | 3.46 | 1.85 |  |  |  | Table 6, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.35 | 0.33 |  | Table 6, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 1.38*** | 0.33 | *** | Table 6, col Effect, row Draft persuasive letter |
| T6 | C |  | Organization | Full sample |  | reference | ✓ |  | 4.0 | 1.99 |  |  |  | Table 7, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.18 | 0.33 |  | Table 7, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 1.51*** | 0.33 | *** | Table 7, col Effect, row Draft persuasive letter |
| T6 | C |  | Clarity | Full sample |  | reference | ✓ |  | 4.44 | 1.41 |  |  |  | Table 8, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.88*** | 0.33 | *** | Table 8, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 1.29*** | 0.33 | *** | Table 8, col Effect, row Draft persuasive letter |
| T6 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 4.23 | 1.97 |  |  |  | Table 9, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.40 | 0.33 |  | Table 9, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 1.75*** | 0.33 | *** | Table 9, col Effect, row Draft persuasive letter |
| T6 | C |  | Time spent (share) | Full sample |  | reference | ✓ |  | 0.74 | 0.24 |  |  |  | Table 10, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.17***) | 0.03 | *** | Table 10, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Time spent (share) | Full sample |  | main | ✓ |  |  |  | (/C0 0.16***) | 0.05 | *** | Table 10, col Effect, row Draft persuasive letter |
| T6 | C |  | Productivity | Full sample |  | reference | ✓ |  | 28.93 | 13.15 |  |  |  | Table 12, col Effect, row Draft persuasive letter |
| T6 | T1 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 17.16*** | 3.21 | *** | Table 12, col Effect, row Draft persuasive letter |
| T6 | T2 | C | Productivity | Full sample |  | main | ✓ |  |  |  | 38.01*** | 12.81 | *** | Table 12, col Effect, row Draft persuasive letter |
| T7 | C |  | Overall performance | Full sample |  | reference | ✓ |  | 4.14 | 1.6 |  |  |  | Table 2, col With participant FEs, row Vincent AI |
| T7 | T1 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 0.27*** | 0.1 | *** | Table 2, col With participant FEs, row Vincent AI |
| T7 | T2 | C | Overall performance | Full sample |  | main | ✓ |  |  |  | 0.53*** | 0.09 | *** | Table 2, col With participant FEs, row o1-preview |
| T7 | C |  | Accuracy | Full sample |  | reference | ✓ |  | 4.03 | 1.71 |  |  |  | Table 3, col With participant FEs, row Accuracy |
| T7 | T1 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.03 | 0.11 |  | Table 3, col With participant FEs, row Accuracy |
| T7 | T2 | C | Accuracy | Full sample |  | main | ✓ |  |  |  | 0.10 | 0.12 |  | Table 3, col With participant FEs, row Accuracy |
| T7 | C |  | Analysis | Full sample |  | reference | ✓ |  | 3.87 | 1.53 |  |  |  | Table 3, col With participant FEs, row Analysis |
| T7 | T1 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.17 | 0.11 |  | Table 3, col With participant FEs, row Analysis |
| T7 | T2 | C | Analysis | Full sample |  | main | ✓ |  |  |  | 0.36 *** | 0.11 | *** | Table 3, col With participant FEs, row Analysis |
| T7 | C |  | Organization | Full sample |  | reference | ✓ |  | 4.25 | 1.55 |  |  |  | Table 3, col With participant FEs, row Organization |
| T7 | T1 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.25 * | 0.13 | * | Table 3, col With participant FEs, row Organization |
| T7 | T2 | C | Organization | Full sample |  | main | ✓ |  |  |  | 0.63 *** | 0.12 | *** | Table 3, col With participant FEs, row Organization |
| T7 | C |  | Clarity | Full sample |  | reference | ✓ |  | 4.24 | 1.37 |  |  |  | Table 3, col With participant FEs, row Clarity |
| T7 | T1 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.47 *** | 0.1 | *** | Table 3, col With participant FEs, row Clarity |
| T7 | T2 | C | Clarity | Full sample |  | main | ✓ |  |  |  | 0.61 *** | 0.1 | *** | Table 3, col With participant FEs, row Clarity |
| T7 | C |  | Professionalism | Full sample |  | reference | ✓ |  | 4.32 | 1.76 |  |  |  | Table 3, col With participant FEs, row Professionalism |
| T7 | T1 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.43 *** | 0.14 | *** | Table 3, col With participant FEs, row Professionalism |
| T7 | T2 | C | Professionalism | Full sample |  | main | ✓ |  |  |  | 0.95 *** | 0.13 | *** | Table 3, col With participant FEs, row Professionalism |

### Checks: 10 failing, 59 warnings

- **fail** `tasks[0].interdependence` quote_not_found: quote not found in the PDF text (p. 7): "Draft an email for a client explaining a set of legal precedents"
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 7): "explaining a set of legal precedents"
- **fail** `tasks[1].interdependence` quote_not_found: quote not found in the PDF text (p. 7): "compare competing case law across jurisdictions to draft a legal memo."
- **fail** `tasks[2].knowledge_education` quote_not_found: quote not found in the PDF text (p. 7): "evaluate the elements of the claim, and formulate a response strategy."
- **fail** `tasks[2].interdependence` quote_not_found: quote not found in the PDF text (p. 7): "Identify key features of a complaint, evaluate the elements of the claim, and formulate a response strategy."
- **fail** `tasks[3].interdependence` quote_not_found: quote not found in the PDF text (p. 7): "Adapt a template document to a new context to draft a nondisclosure agreement"
- **fail** `tasks[5].knowledge_education` quote_not_found: quote not found in the PDF text (p. 7): "Evaluate the relative strengths of competing arguments to draft a document akin to a legal opinion."
- **fail** `tasks[5].interdependence` quote_not_found: quote not found in the PDF text (p. 7): "Evaluate the relative strengths of competing arguments to draft a document"
- **fail** `tasks[6].results[0].stats:sd` number_not_in_quote: sd = 1.6 does not appear in its quote
- **fail** `estimates[est_33]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 8, column 4): est_33, est_34
- **warn** `tasks[4].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 127 is on the cited page but not in the quote
- **warn** `tasks[6].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 3834 is on the cited page but not in the quote
- **warn** `estimates[est_97]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'With participant FEs', 'row': 'Vincent AI', 'page': 9}
- **warn** `estimates[est_98]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'With participant FEs', 'row': 'o1-preview', 'page': 9}
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “No AI Mean (SD)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “AI tool” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “W/o participant FEs Effect” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[5]` exhibit_column_unreferenced: column “W/o participant FEs SE” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[7]` exhibit_column_unreferenced: column “With participant FEs SE” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “No AI Mean (SD)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “AI tool” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[4]` exhibit_column_unreferenced: column “W/o participant FEs Effect” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[5]` exhibit_column_unreferenced: column “W/o participant FEs SE” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[7]` exhibit_column_unreferenced: column “With participant FEs SE” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “No AI Mean (SD)” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[3]` exhibit_column_unreferenced: column “AI tool” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[6]` exhibit_column_unreferenced: column “% change” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].rows[9]` exhibit_row_unreferenced: row “” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].header[1]` exhibit_column_unreferenced: column “No AI Mean (SD)” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[3]` exhibit_column_unreferenced: column “AI tool” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[6]` exhibit_column_unreferenced: column “% change” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[1]` exhibit_column_unreferenced: column “No AI Mean (SD)” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[3]` exhibit_column_unreferenced: column “AI tool” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[6]` exhibit_column_unreferenced: column “% change” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 8].panels[0].header[1]` exhibit_column_unreferenced: column “No AI Mean (SD)” of Table 8 is never cited although the panel is in use
- **warn** `exhibits[Table 8].panels[0].header[3]` exhibit_column_unreferenced: column “AI tool” of Table 8 is never cited although the panel is in use
- **warn** `exhibits[Table 8].panels[0].header[6]` exhibit_column_unreferenced: column “% change” of Table 8 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[1]` exhibit_column_unreferenced: column “No AI Mean (SD)” of Table 9 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[3]` exhibit_column_unreferenced: column “AI tool” of Table 9 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[6]` exhibit_column_unreferenced: column “% change” of Table 9 is never cited although the panel is in use
- **warn** `exhibits[Table 10].panels[0].header[1]` exhibit_column_unreferenced: column “No AI Mean (SD)” of Table 10 is never cited although the panel is in use
- **warn** `exhibits[Table 10].panels[0].header[3]` exhibit_column_unreferenced: column “AI tool” of Table 10 is never cited although the panel is in use
- **warn** `exhibits[Table 10].panels[0].header[6]` exhibit_column_unreferenced: column “% change” of Table 10 is never cited although the panel is in use
- **warn** `exhibits[Table 12].panels[0].header[1]` exhibit_column_unreferenced: column “No AI Mean (SD)” of Table 12 is never cited although the panel is in use
- **warn** `exhibits[Table 12].panels[0].header[3]` exhibit_column_unreferenced: column “AI tool” of Table 12 is never cited although the panel is in use
- **warn** `exhibits[Table 12].panels[0].header[6]` exhibit_column_unreferenced: column “% change” of Table 12 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O19
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O19
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T2 vs C on O19
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T1 vs C on O19
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T2 vs C on O19
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T1 vs C on O19
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T2 vs C on O19
- **info** `estimands[T5]` grid_gap: task T5: no estimand for T1 vs C on O19
- **info** `estimands[T5]` grid_gap: task T5: no estimand for T2 vs C on O19
- **info** `estimands[T6]` grid_gap: task T6: no estimand for T1 vs C on O19
- **info** `estimands[T6]` grid_gap: task T6: no estimand for T2 vs C on O19
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T1 vs C on O17
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T1 vs C on O15
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T1 vs C on O14
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T1 vs C on O18
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T1 vs C on O16
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T2 vs C on O17
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T2 vs C on O15
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T2 vs C on O14
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T2 vs C on O18
- **info** `estimands[T8]` grid_gap: task T8: no estimand for T2 vs C on O16
- **warn** `estimates[est_34]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0.16, se = 0.33, mean_ref = 3.42) under estimands E34, E58: est_34, est_58

## Stability across runs (primary vs r2)

- tasks: 7 of 8 aligned (7 in r2); arms 3 of 3; outcomes 16 of 19
- estimands: 132 in both runs, 17 only here, 30 only in r2
- estimates: 108 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 27/28, arms 168/168
- design cells over 0 runs and the primary: 228 agree, 1 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `tasks`: 8 tasks in the primary run, 7 in run r2
- `tasks[1].task_label`: 'writing' by 2 of 3 readings; also problem_solving_reasoning (1)
- `tasks[7].arms[0].control_type`: 2 readings, no majority: other_ai (1), none (1)
