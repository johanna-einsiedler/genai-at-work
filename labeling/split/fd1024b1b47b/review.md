# Split extraction, a trial — DeepSeek-assisted physics instructional design: An empirical study of high school physics teaching (fd1024b1b47b)

Four passes run 2026-11-18 00:49 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 87,745 input and 63,491 output tokens, about $0.94. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Instructional design task | design a complete 45-min high school physics lesson on Newton’s third law | 220 second-year preservice physics teachers | p. 3 ✓ “assigned an individual formative task: to design a complete 45-min high school physics lesson on Newton’s third law.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | The control group completed the same task using only the printed curriculum standards and textbook. | second-year preservice physics teachers | 107 | p. 6 ✓ “valid sample included 100 IDs from the experimental group and 107 IDs from the control group.” | p. 4 ✓ “The control group completed the same task using only the printed curriculum standards and textbook.” |
| T1 | T1 |  |  | Experimental group | The experimental group was allowed to use DeepSeek alongside the printed curriculum standards and textbook. | second-year preservice physics teachers | 100 | p. 6 ✓ “valid sample included 100 IDs from the experimental group and 107 IDs from the control group.” | p. 4 ✓ “The experimental group was allowed to use DeepSeek alongside the printed curriculum standards and textbook.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Teaching content analysis score | points | up | performance | rating | productivity_quality | output | evaluated using a rubric | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |
| O2 | Learner analysis score | points | up | performance | rating | productivity_quality | output | evaluated using a rubric | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |
| O3 | Instructional objectives score | points | up | performance | rating | productivity_quality | output | evaluated using a rubric | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |
| O4 | Key and difficult points score | points | up | performance | rating | productivity_quality | output | evaluated using a rubric | p. 8 ✓ “whereas no significant differences were found between the two groups in key and difficult points, teaching procedure, and teaching strategies and methods.” |
| O5 | Teaching strategies and methods score | points | up | performance | rating | productivity_quality | output | evaluated using a rubric | p. 8 ✓ “whereas no significant differences were found between the two groups in key and difficult points, teaching procedure, and teaching strategies and methods.” |
| O6 | Instructional materials score | points | up | performance | rating | productivity_quality | output | evaluated using a rubric | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |
| O7 | Teaching procedure score | points | up | performance | rating | productivity_quality | output | evaluated using a rubric | p. 8 ✓ “whereas no significant differences were found between the two groups in key and difficult points, teaching procedure, and teaching strategies and methods.” |
| O8 | Instructional process detailing score | points | up | performance | rating | productivity_quality | output | evaluated using a rubric | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |
| O9 | Blackboard design score | points | up | performance | rating | productivity_quality | output | evaluated using a rubric | p. 8 ✓ “By contrast, the control group scored significantly higher than the experimental group in blackboard design ( t ¼ –4.20, p< 0.001).” |
| O10 | Total ID score | points | up | performance | rating | productivity_quality | output | calculated as the sum of individual dimension scores | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Teaching content analysis score, for full sample. | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Learner analysis score, for full sample. | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Instructional objectives score, for full sample. | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Key and difficult points score, for full sample. | p. 8 ✓ “whereas no significant differences were found between the two groups in key and difficult points, teaching procedure, and teaching strategies and methods.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Teaching strategies and methods score, for full sample. | p. 8 ✓ “whereas no significant differences were found between the two groups in key and difficult points, teaching procedure, and teaching strategies and methods.” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Instructional materials score, for full sample. | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Teaching procedure score, for full sample. | p. 8 ✓ “whereas no significant differences were found between the two groups in key and difficult points, teaching procedure, and teaching strategies and methods.” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Instructional process detailing score, for full sample. | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Blackboard design score, for full sample. | p. 8 ✓ “By contrast, the control group scored significantly higher than the experimental group in blackboard design ( t ¼ –4.20, p< 0.001).” |
| E10 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table IV, Table V, Table VI | In Instructional design task, Experimental group versus Control group on Total ID score, for full sample. | p. 6 ✓ “The experimental group significantly outperformed the control group [ tð205Þ¼ 4.46, p< 0.001, d ¼ 0.62], reflecting a moderate effect size.” |

## b. The exhibits as printed

### Table I (p. 4) — Data analysis method.

Cells found on the page: 4/4 (table_cells).

| Data type | Data | Analytical methods | Analytical purpose |
|---|---|---|---|
| Performance data | Final ID scores (9 dimensions + total score) | Descriptive statistics; independent samples t test; ANCOV A | To compare ID quality between experimental and control groups (RQ1) |
| Log data | Interaction records with DeepSeek | Content coding; ENA | To analyze patterns and types of AI-assisted ID interactions (RQ2) |
| Interviews and questionnaires | Semistructured interview transcripts; evaluation questionnaires | Thematic analysis; frequency analysis | To explore preservice teachers ’ perceptions, experiences, and cognitive to AI support (RQ3) |

### Table II (p. 6) — Coding scheme for AI-user interaction process.

Cells found on the page: 7/7 (table_cells).

| Category | Subcategory | Code | Definition | Example |
|---|---|---|---|---|
| Instructional design activity | Problem representation | PR1 | Understanding the instructional task or problem based on prior experience or subject knowledge. | What preconceptions do students have about this topic? |
|  |  | PR2 | Focusing on the core of the task, clarifying boundaries, key requirements, and critical points. | I need to design the lesson according to the process shown in the picture. |
|  | Solution generation | SG | Proposing preliminary ideas for instructional steps, strategies, or activity designs. | I plan to use a short video as the introduction. |
|  | Interaction with AI | IA1 | Requesting AI to provide an initial plan or example. | Please generate an ID for me. |
|  |  | IA2 | Directly adopting AI-generated output without modification. | I’ll just use this one. |
|  |  | IA3 | Modifying or refining prompts to improve AI output. | Please help me improve the key points of instruction. |
|  |  | IA4 | Critiquing or questioning AI-generated content. | Y our learning objectives do not align with the core competencies. |
|  |  | IA5 | Asking AI to evaluate one ’s own ID or ideas. | Please evaluate my ID. |
| Metacognitive activity | Planning how to solve a problem | PH | Setting goals, conditions, and steps, and making adjustments as needed. | This lesson is for first-year students and should focus on core competencies. |
|  | Monitoring and regulations during problem-solving process | MP | Checking and adjusting the ID process to ensure logical consistency. | Students have not yet studied Newton’s first and second laws before this part. |
|  | Evaluation | E | Providing an overall evaluation of the ID or AI output. | Y our introduction is good, but the experiment design should not be like this. |
| Socioemotional activity | Positive emotion | PE | Expressing positive emotions when interacting with AI. | This idea is so helpful — it saved me a lot of time! |
|  | Negative emotion | NE | Expressing negative emotions when interacting with AI. | Y ou do not understand what I mean at all, stupid! |

### Table III (p. 7) — Interrater reliability of ID scoring.

Cells found on the page: 40/40 (table_cells).

| Dimension | ICC Experimental | ICC Control | p Experimental | p Control |
|---|---|---|---|---|
| Teaching content analysis | 0.74 | 0.71 | <0.001 | <0.001 |
| Learner analysis | 0.64 | 0.73 | <0.001 | <0.001 |
| Instructional objectives | 0.90 | 0.89 | <0.001 | <0.001 |
| Key and difficult points | 0.70 | 0.71 | <0.001 | <0.001 |
| Teaching strategies and methods | 0.71 | 0.61 | <0.001 | <0.001 |
| Instructional materials | 0.90 | 0.89 | <0.001 | <0.001 |
| Teaching procedure | 0.93 | 0.80 | <0.001 | <0.001 |
| Instructional process detailing | 0.90 | 0.96 | <0.001 | <0.001 |
| Blackboard design | 0.94 | 0.75 | <0.001 | <0.001 |
| Total | 0.91 | 0.90 | <0.001 | <0.001 |

### Table IV (p. 7) — Independent-samples t test results comparing pretest and post-test ID scores between the experimental and control groups.

Cells found on the page: 18/18 (table_cells).

| Test | Group | N | M | SD | t | p | d |
|---|---|---|---|---|---|---|---|
| Pretest | Experimental | 100 | 76.13 | 5.93 | −4.00 | <0.001 | 0.56 |
|  | Control | 107 | 79.67 | 6.76 |  |  |  |
| Post-test | Experimental | 100 | 83.69 | 6.25 | 4.46 | <0.001 | 0.62 |
|  | Control | 107 | 80.02 | 5.58 |  |  |  |

### Table V (p. 7) — ANCOV A results with pretest as covariate.

Cells found on the page: 10/10 (table_cells).

| Source | df | MS | F | p | Partial η2 |
|---|---|---|---|---|---|
| Pretest (cov) | 1 | 1920.13 | 74.64 | < 0.001 | 0.27 |
| Group | 1 | 1384.61 | 53.83 | < 0.001 | 0.21 |

### Table VI (p. 7) — Group comparison of ID quality (independent samples t-test).

Cells found on the page: 60/60 (table_cells).

| Dimension | Experimental M | Experimental SD | Control M | Control SD | t | p | d |
|---|---|---|---|---|---|---|---|
| Teaching content analysis* | 8.01 | 1.08 | 7.26 | 0.70 | 5.97 | <0.001 | 0.83 |
| Learner analysis* | 8.66 | 0.91 | 7.43 | 0.88 | 9.87 | <0.001 | 1.37 |
| Instructional objectives* | 8.01 | 1.62 | 7.10 | 1.40 | 4.33 | <0.001 | 0.60 |
| Key and difficult points | 9.06 | 0.38 | 8.96 | 0.63 | 1.34 | 0.183 | 0.19 |
| Teaching strategies and methods | 8.78 | 1.05 | 8.90 | 0.79 | −0.95 | 0.346 | 0.13 |
| Instructional materials* | 9.00 | 1.89 | 8.52 | 1.24 | 2.14 | 0.034 | 0.30 |
| Teaching procedure | 8.33 | 2.17 | 7.94 | 1.55 | 1.46 | 0.146 | 0.20 |
| Instructional process detailing* | 16.52 | 1.63 | 15.67 | 2.05 | 3.28 | 0.001 | 0.46 |
| Blackboard design* | 7.35 | 1.94 | 8.26 | 1.09 | −4.20 | <0.001 | 0.58 |
| Total* | 83.69 | 6.25 | 80.02 | 5.58 | 4.46 | <0.001 | 0.62 |

*Notes:* Note: * indicates a statistically significant difference between groups ( p< 0.05).

### Table VII (p. 10) — Themes, subcodes, and frequencies of occurrence from structured interviews ( N = 10).

Cells found on the page: 30/30 (table_cells).

| Theme | Category | Direct quotes | Frequency |
|---|---|---|---|
| Conflicts between curriculum standards and textbooks | Inaccurate curriculum content provided | “The content requirements it mentioned were somewhat different from those in the actual curriculum standards. ” (PT2) | 3 |
|  | Outdated version of curriculum standards | “I forgot to check—it turned out to be generated based on the old ‘three-dimensional objectives’ version.” (PT5) “Some parts seem outdated and not aligned with current standards.” (PT6) | 4 |
|  | Misalignment between generated content and textbooks | “DeepSeek referred to Newton’s Second Law as the second lesson, but in the current textbook, Newton’s Third Law comes first. ” (PT10) | 5 |
| Language and logical issues | Overly absolute wording | “It said about 90% of students have this misconception—that’s too absolute. ” (PT2) | 1 |
|  | Incomplete expression | “Some sentences are hard to understand and a bit disorganized. The key idea of Newton ’s Third Law—equal in magnitude and opposite in direction —wasn’t emphasized. ” (PT7) | 2 |
| AI-supported insights and assistance | Learner analysis | “In the Learner Analysis part, it considered students’ preconceptions and cognitive characteristics.” (PT7) | 3 |
|  | Contextual introduction and examples | “The tug-of-war example really engages students and exposes their preconceptions; the magnet interaction example was excellent.” (PT 1) “The introduction cases were quite relatable to everyday life. ” (PT3) | 4 |
|  | Experiment design | “Having two students pull directly makes it more hands-on; using sensors allows real-time data display. ” (PT1) “The experiments were simple, easy to observe, and helped students become more involved. ” (PT3) | 4 |
|  | Question chains and analysis | “The question chain generated by DeepSeek matched students ’ cognitive structures well. ” (PT1) | 2 |
|  | Teaching procedure | “The Teaching Procedure part was the most helpful.” (PT6) | 2 |
| Ways of using AI | Direct adoption | “I basically just copied it. ” (PT6) | 1 |
|  | Modified adoption | “I made some changes because its experiment design was incomplete. ” (PT3) | 3 |
|  | Repeated prompting required | “The main challenge was that I had to repeatedly adjust the prompts before it got accurate.” (PT4) | 3 |
| Future intentions and expectations | Willingness to continue use | “I will keep using it. ” (PT 5, 6, and 9) | 6 |
|  | Expectations for improvement | “I hope it can align better with the latest version of the textbook.” (PT3) “I woin’t rely on it too much—it should be combined with the textbook and curriculum standards. ” (PT7) | 2 |

*Notes:* Note: PT indicates preservice teacher.

### Figure 1 (p. 4) — Research design and data collection flow.

Flowchart representing research design and data collection. No printed numbers estimate an effect.

### Figure 2 (p. 8) — Radar chart comparing ID quality across nine dimensions between the experimental and control groups.

Radar chart comparing ID quality across nine dimensions between the experimental and control groups. Note: TCA, teaching content analysis; LA, learner analysis; IO, instructional objectives; KDP , key and difficult points; TSM, teaching strategies and methods; IM. instructional materials; TP , teaching procedure; IPD, instructional process detailing; BD, blackboard design.

### Figure 3 (p. 8) — Example of blackboard design from the control group.

Example of blackboard design from the control group. No printed numbers estimate an effect.

### Figure 4 (p. 8) — Example of blackboard design from the experimental group.

Example of blackboard design from the experimental group. No printed numbers estimate an effect.

### Figure 5 (p. 9) — ENA comparison of cognitive network structures between high- and low-performing learners.

ENA comparison of cognitive network structures between high- and low-performing learners.

### Figure 6 (p. 11) — Bar chart of the experimental group ’s evaluation of the usefulness of printed materials and DeepSeek.

Bar chart of the experimental group ’s evaluation of the usefulness of printed materials and DeepSeek.

### Numbers stated in the text

- p. 3 ✓ “For example, Lee and Zhai investigated 29 preservice science teachers ’ use of ChatGPT in curriculum design.” — Sample of prior study
- p. 3 ✓ “The participants were 220 second-year preservice physics teachers (135 males and 85 females, aged 20–22) from a comprehensive normal university in eastern China.” — Sample size and demographics.
- p. 3 ✓ “As part of the course requirements, each student was assigned an individual formative task: to design a complete 45-min high school physics lesson on Newton ’s third law.” — Task length requirement.
- p. 3 ✓ “The participants were two intact classes of second-year preservice physics teachers (N ¼ 220), assigned to the experimental group ( N ¼ 110) and the control group (N ¼ 110).” — Group sample sizes.
- p. 3 ✓ “Before the task, the experimental group received a 10-min introduction to the DeepSeek platform, accessed via its web-based interface.” — Intervention duration.
- p. 4 ✓ “Both groups independently produced a handwritten 45-min ID on Newton ’s third law within 90 min.” — Task time limit.
- p. 4 ✓ “Except for the instructional process detailing dimension, which was assigned a maximum of 20 points, all other dimensions (teaching content analysis, learner analysis, instructional objectives, key and difficult points, teaching strategies and methods, instructional materials, teaching procedure, and blackboard design) were allocated 10 points each, resulting in a total maximum score of 100.” — Scoring rubric weights.
- p. 5 ✓ “Two raters independently evaluated a set of five sample IDs, selected to represent a range of quality levels.” — Reliability sample size.
- p. 5 ✓ “In cases of scoring discrepancies larger than three points on any dimension, the two raters discussed the case and reached consensus under the guidance of the third expert.” — Scoring discrepancy threshold.
- p. 5 ✓ “The result showed a high level of consistency (Kappa ¼ 0.749,S E ¼ 0.029, p< 0.001, N ¼ 271), indicating substantial agreement between coders.” — Intercoder agreement.
- p. 5 ✓ “On the following day, a pool of representative cases was first identified based on the characteristics and quality of the instructional design outcomes, from which ten students were randomly selected for semistructured interviews.” — Interview sample size.
- p. 6 ✓ “valid sample included 100 IDs from the experimental group and 107 IDs from the control group” — Final group sample sizes.
- p. 6 ✓ “The average-measures ICC values across the rubric dimensions ranged from 0.61 to 0.96, all reaching statistical significance ( p< 0.001).” — Range of ICC values.
- p. 6 ✓ “The overall ICC was 0.91 for the experimental group and 0.90 for the control group, both indicating excellent reliability [36].” — Overall ICC values by group.
- p. 6 ✓ “Although the dimensions of learner analysis and teaching strategies and methods showed relatively lower consistency, their ICC values still exceeded the commonly accepted threshold of 0.50, suggesting acceptable reliability.” — ICC threshold.
- p. 7 ✓ “For the pretest, the control group significantly outperformed the experimental group [ tð205Þ¼ –4.00, p< 0.001, d ¼ 0.56], indicating a moderate effect size [37].” — Pretest score comparison.
- p. 7 ✓ “The experimental group significantly outperformed the control group [ tð205Þ¼ 4.46, p< 0.001, d ¼ 0.62], reflecting a moderate effect size.” — Post-test score comparison.
- p. 7 ✗ “The experimental group demonstrated a mean gain of 7.56 points, compared with 0.35 points in the control group.” — Mean gain by group.
- p. 7 ✓ “A significant main effect of group was found [Fð1; 204Þ¼ 53.83, p< 0.001, partial η 2 ¼ 0.21].” — Main effect of group on ID quality.
- p. 8 ✓ “By contrast, the control group scored significantly higher than the experimental group in blackboard design ( t ¼ –4.20, p< 0.001).” — Blackboard design score comparison.
- p. 8 ✓ “Since the instructional process detailing dimension had a maximum score of 20, its values were standardized to a ten-point scale to ensure comparability with the other dimensions.” — Score standardization.
- p. 8 ✓ “Participants were then ranked based on the residual scores and according to the quartile split method, the top quartile (top 25%, N ¼ 25)w a s classified as the high group, and the bottom quartile (bottom 25%, N ¼ 25) as the low group.” — Grouping method by performance.
- p. 9 ✓ “Participants in the experimental group issued an average of 2.74 prompts (SD ¼ 1.65), with prompt counts ranging from 1 to 11 (median ¼ 3).” — Prompt usage statistics.
- p. 9 ✓ “Specifically, the high group issued an average of 2.96 prompts (SD ¼ 2.20), while the low group issued an average of 2.61 prompts (SD ¼ 1.23), indicating comparable levels of AI usage across groups.” — Prompt usage by performance group.
- p. 9 ✓ “The results indicated a significant difference between the two groups on the second SVD dimension ( U ¼ 422.00, p ¼ 0.03, r ¼ –0.35).” — Difference on ENA SVD dimension.
- p. 9 ✓ “Results revealed that the students ’ ratings of the usefulness of the printed materials were mainly concentrated in the 1 –2 range (64 out of 85, accounting for 75.3%),” — Survey ratings for printed materials.
- p. 10 ✓ “whereas their ratings of DeepSeek were primarily concentrated at 3 and above (69 out of 85, accounting for 81.2%).” — Survey ratings for DeepSeek.
- p. 10 ✓ “A comparison of means showed that students rated DeepSeek significantly higher (M ¼ 2.91) than the printed materials (M ¼ 2.04), indicating that they generally perceived DeepSeek as more helpful in the ID process, see Fig. 6.” — Comparison of usefulness ratings.
- p. 11 ✓ “Analysis of interaction logs and final ID drafts showed that 29% of preservice teachers failed to recognize the outdated nature of the instructional objectives and directly adopted the “three-dimensional objectives ” generated by DeepSeek.” — Percentage of participants adopting outdated objectives.
- p. 12 ✓ “Moreover, the interview sample was relatively small ( N ¼ 10), and the qualitative findings should therefore be interpreted as illustrative rather than representative.” — Interview sample size limitation.

## c. The estimates mapped to the estimands

### E1 — In Instructional design task, Experimental group versus Control group on Teaching content analysis score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table VI, col d, row Teaching content analysis* | Independent samples t-test |  | 7.26 | 0.7 |  | 8.01 | 1.08 |  | 0.83 | 0.83 | standardized_difference | SDs |  |  |  | <0.001 | 5.97 |  | p. 7 ✓ “Teaching content analysis* 8.01 1.08 7.26 0.70 5.97 <0.001 0.83” | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |

*Why E1_1 is the main estimate:* Main table comparing dimensions of ID quality.

### E2 — In Instructional design task, Experimental group versus Control group on Learner analysis score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table VI, col d, row Learner analysis* | Independent samples t-test |  | 7.43 | 0.88 |  | 8.66 | 0.91 |  | 1.37 | 1.37 | standardized_difference | SDs |  |  |  | <0.001 | 9.87 |  | p. 7 ✓ “Learner analysis* 8.66 0.91 7.43 0.88 9.87 <0.001 1.37” | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |

*Why E2_1 is the main estimate:* Main table comparing dimensions of ID quality.

### E3 — In Instructional design task, Experimental group versus Control group on Instructional objectives score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table VI, col d, row Instructional objectives* | Independent samples t-test |  | 7.1 | 1.4 |  | 8.01 | 1.62 |  | 0.60 | 0.6 | standardized_difference | SDs |  |  |  | <0.001 | 4.33 |  | p. 7 ✓ “Instructional objectives* 8.01 1.62 7.10 1.40 4.33 <0.001 0.60” | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |

*Why E3_1 is the main estimate:* Main table comparing dimensions of ID quality.

### E4 — In Instructional design task, Experimental group versus Control group on Key and difficult points score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table VI, col d, row Key and difficult points | Independent samples t-test |  | 8.96 | 0.63 |  | 9.06 | 0.38 |  | 0.19 | 0.19 | standardized_difference | SDs |  |  | 0.183 |  | 1.34 |  | p. 7 ✓ “Key and difficult points 9.06 0.38 8.96 0.63 1.34 0.183 0.19” | p. 8 ✓ “whereas no significant differences were found between the two groups in key and difficult points, teaching procedure, and teaching strategies and methods.” |

*Why E4_1 is the main estimate:* Main table comparing dimensions of ID quality.

### E5 — In Instructional design task, Experimental group versus Control group on Teaching strategies and methods score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table VI, col d, row Teaching strategies and methods | Independent samples t-test |  | 8.9 | 0.79 |  | 8.78 | 1.05 |  | 0.13 | 0.13 | standardized_difference | SDs |  |  | 0.346 |  | −0.95 |  | p. 7 ✓ “Teaching strategies and methods 8.78 1.05 8.90 0.79 −0.95 0.346 0.13” | p. 8 ✓ “whereas no significant differences were found between the two groups in key and difficult points, teaching procedure, and teaching strategies and methods.” |

*Why E5_1 is the main estimate:* Main table comparing dimensions of ID quality.

### E6 — In Instructional design task, Experimental group versus Control group on Instructional materials score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table VI, col d, row Instructional materials* | Independent samples t-test |  | 8.52 | 1.24 |  | 9.0 | 1.89 |  | 0.30 | 0.3 | standardized_difference | SDs |  |  | 0.034 |  | 2.14 |  | p. 7 ✓ “Instructional materials* 9.00 1.89 8.52 1.24 2.14 0.034 0.30” | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |

*Why E6_1 is the main estimate:* Main table comparing dimensions of ID quality.

### E7 — In Instructional design task, Experimental group versus Control group on Teaching procedure score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table VI, col d, row Teaching procedure | Independent samples t-test |  | 7.94 | 1.55 |  | 8.33 | 2.17 |  | 0.20 | 0.2 | standardized_difference | SDs |  |  | 0.146 |  | 1.46 |  | p. 7 ✓ “Teaching procedure 8.33 2.17 7.94 1.55 1.46 0.146 0.20” | p. 8 ✓ “whereas no significant differences were found between the two groups in key and difficult points, teaching procedure, and teaching strategies and methods.” |

*Why E7_1 is the main estimate:* Main table comparing dimensions of ID quality.

### E8 — In Instructional design task, Experimental group versus Control group on Instructional process detailing score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table VI, col d, row Instructional process detailing* | Independent samples t-test |  | 15.67 | 2.05 |  | 16.52 | 1.63 |  | 0.46 | 0.46 | standardized_difference | SDs |  |  | 0.001 |  | 3.28 |  | p. 7 ✓ “Instructional process detailing* 16.52 1.63 15.67 2.05 3.28 0.001 0.46” | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |

*Why E8_1 is the main estimate:* Main table comparing dimensions of ID quality.

### E9 — In Instructional design task, Experimental group versus Control group on Blackboard design score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table VI, col d, row Blackboard design* | Independent samples t-test |  | 8.26 | 1.09 |  | 7.35 | 1.94 |  | 0.58 | 0.58 | standardized_difference | SDs |  |  |  | <0.001 | −4.20 |  | p. 7 ✓ “Blackboard design* 7.35 1.94 8.26 1.09 −4.20 <0.001 0.58” | p. 8 ✓ “By contrast, the control group scored significantly higher than the experimental group in blackboard design ( t ¼ –4.20, p< 0.001” |

*Why E9_1 is the main estimate:* Main table comparing dimensions of ID quality.

### E10 — In Instructional design task, Experimental group versus Control group on Total ID score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table VI, col d, row Total* | Independent samples t-test |  | 80.02 | 5.58 |  | 83.69 | 6.25 |  | 0.62 | 0.62 | standardized_difference | SDs |  |  |  | <0.001 | 4.46 |  | p. 7 ✓ “Total* 83.69 6.25 80.02 5.58 4.46 <0.001 0.62” | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score” |
| E10_2 | supporting | Table IV, col d, row Post-test | Independent samples t-test | 107 | 80.02 | 5.58 | 100 | 83.69 | 6.25 |  | 0.62 | 0.62 | standardized_difference | SDs |  |  |  | <0.001 | 4.46 |  | p. 7 ✓ “Post-test Experimental 100 83.69 6.25 4.46 <0.001 0.62” | p. 6 ✓ “The experimental group significantly outperformed the control group [ tð205Þ¼ 4.46, p< 0.001, d ¼ 0.62], reflecting a moderate effect size” |
| E10_3 | robustness | Table V, col Partial η2, row Group | ANCOVA with pretest as covariate |  |  |  |  |  |  |  | 0.21 | 0.21 | other |  |  |  |  | < 0.001 | 53.83 |  | p. 7 ✓ “Group 1204 1384.61 53.83 < 0.001 0.21” | p. 7 ✓ “A significant main effect of group was found [Fð1; 204Þ¼ 53.83, p< 0.001, partial η 2 ¼ 0.21” |
| E10_4 | supporting | text | Difference in mean gain from pretest to post-test |  | 0.35 |  |  | 7.56 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✗ “The experimental group demonstrated a mean gain of 7.56 points, compared with 0.35 points in the control group.” |  |

*Why E10_1 is the main estimate:* Main table comparing dimensions of ID quality and total score.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "other" [proposed: quasiexperimental design] (p. 3 ✓) |
| identification_strategy | "regression_adjustment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 207 (p. 6 ✓) |
| preregistered | "not_stated" (p. 3 ✓) |
| incentivized | "not_stated" (p. 3 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "design a complete 45-min high school physics lesson on Newton’s third law" |
| task_label | "planning_scheduling" (p. 3 ✓) |
| soc_major_group | "25" (p. 3 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "second-year preservice physics teachers" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | 107 (p. 6 ✓) |
| arm_description | "The control group completed the same task using only the printed curriculum standards and textbook." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental group" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "second-year preservice physics teachers" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | 100 (p. 6 ✓) |
| arm_description | "The experimental group was allowed to use DeepSeek alongside the printed curriculum standards and textbook." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 3 ✗) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 23 result row(s) (10 reference-arm rows, 20 marked main). Quotes found: 73/76.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Teaching content analysis score | full sample |  | reference | ✓ |  | 7.26 | 0.7 |  |  |  | Table VI, col d, row Teaching content analysis* |
| T1 | T1 | C | Teaching content analysis score | full sample |  | main | ✓ |  | 8.01 | 1.08 | 0.83 |  | <0.001 | Table VI, col d, row Teaching content analysis* |
| T1 | C |  | Learner analysis score | full sample |  | reference | ✓ |  | 7.43 | 0.88 |  |  |  | Table VI, col d, row Learner analysis* |
| T1 | T1 | C | Learner analysis score | full sample |  | main | ✓ |  | 8.66 | 0.91 | 1.37 |  | <0.001 | Table VI, col d, row Learner analysis* |
| T1 | C |  | Instructional objectives score | full sample |  | reference | ✓ |  | 7.1 | 1.4 |  |  |  | Table VI, col d, row Instructional objectives* |
| T1 | T1 | C | Instructional objectives score | full sample |  | main | ✓ |  | 8.01 | 1.62 | 0.60 |  | <0.001 | Table VI, col d, row Instructional objectives* |
| T1 | C |  | Key and difficult points score | full sample |  | reference | ✓ |  | 8.96 | 0.63 |  |  |  | Table VI, col d, row Key and difficult points |
| T1 | T1 | C | Key and difficult points score | full sample |  | main | ✓ |  | 9.06 | 0.38 | 0.19 |  | 0.183 | Table VI, col d, row Key and difficult points |
| T1 | C |  | Teaching strategies and methods score | full sample |  | reference | ✓ |  | 8.9 | 0.79 |  |  |  | Table VI, col d, row Teaching strategies and methods |
| T1 | T1 | C | Teaching strategies and methods score | full sample |  | main | ✓ |  | 8.78 | 1.05 | 0.13 |  | 0.346 | Table VI, col d, row Teaching strategies and methods |
| T1 | C |  | Instructional materials score | full sample |  | reference | ✓ |  | 8.52 | 1.24 |  |  |  | Table VI, col d, row Instructional materials* |
| T1 | T1 | C | Instructional materials score | full sample |  | main | ✓ |  | 9.0 | 1.89 | 0.30 |  | 0.034 | Table VI, col d, row Instructional materials* |
| T1 | C |  | Teaching procedure score | full sample |  | reference | ✓ |  | 7.94 | 1.55 |  |  |  | Table VI, col d, row Teaching procedure |
| T1 | T1 | C | Teaching procedure score | full sample |  | main | ✓ |  | 8.33 | 2.17 | 0.20 |  | 0.146 | Table VI, col d, row Teaching procedure |
| T1 | C |  | Instructional process detailing score | full sample |  | reference | ✓ |  | 15.67 | 2.05 |  |  |  | Table VI, col d, row Instructional process detailing* |
| T1 | T1 | C | Instructional process detailing score | full sample |  | main | ✓ |  | 16.52 | 1.63 | 0.46 |  | 0.001 | Table VI, col d, row Instructional process detailing* |
| T1 | C |  | Blackboard design score | full sample |  | reference | ✓ |  | 8.26 | 1.09 |  |  |  | Table VI, col d, row Blackboard design* |
| T1 | T1 | C | Blackboard design score | full sample |  | main | ✓ |  | 7.35 | 1.94 | 0.58 |  | <0.001 | Table VI, col d, row Blackboard design* |
| T1 | C |  | Total ID score | full sample |  | reference | ✓ |  | 80.02 | 5.58 |  |  |  | Table VI, col d, row Total* |
| T1 | T1 | C | Total ID score | full sample |  | main | ✓ |  | 83.69 | 6.25 | 0.62 |  | <0.001 | Table VI, col d, row Total* |
| T1 | T1 | C | Total ID score | full sample |  | supporting |  | 100 | 83.69 | 6.25 | 0.62 |  | <0.001 | Table IV, col d, row Post-test |
| T1 | T1 | C | Total ID score | full sample |  | robustness |  |  |  |  | 0.21 |  | < 0.001 | Table V, col Partial η2, row Group |
| T1 | T1 | C | Total ID score | full sample |  | supporting |  |  | 7.56 |  |  |  |  | text |

### Checks: 4 failing, 13 warnings

- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 3): "Participants interacted with the system using a standard browser environment."
- **fail** `tasks[0].results[22].stats` quote_not_found: quote not found in the PDF text (p. 7): "The experimental group demonstrated a mean gain of 7.56 points, compared with 0.35 points in the control group."
- **fail** `tasks[0].results[22].effect` quote_not_found: quote not found in the PDF text (p. 7): "The experimental group demonstrated a mean gain of 7.56 points, compared with 0.35 points in the control group."
- **fail** `study.sample_size` number_not_in_quote: sample_size = 207 does not appear in its quote
- **warn** `exhibits[Table IV].panels[0].rows[0]` exhibit_row_unreferenced: row “Pretest” of Table IV carries coefficients but no estimate cites it
- **warn** `exhibits[Table IV].panels[0].rows[1]` exhibit_row_unreferenced: row “” of Table IV carries coefficients but no estimate cites it
- **warn** `exhibits[Table IV].panels[0].rows[3]` exhibit_row_unreferenced: row “” of Table IV carries coefficients but no estimate cites it
- **warn** `exhibits[Table IV].panels[0].header[1]` exhibit_column_unreferenced: column “Group” of Table IV is never cited although the panel is in use
- **warn** `exhibits[Table IV].panels[0].header[3]` exhibit_column_unreferenced: column “M” of Table IV is never cited although the panel is in use
- **warn** `exhibits[Table IV].panels[0].header[4]` exhibit_column_unreferenced: column “SD” of Table IV is never cited although the panel is in use
- **warn** `exhibits[Table V].panels[0].rows[0]` exhibit_row_unreferenced: row “Pretest (cov)” of Table V carries coefficients but no estimate cites it
- **warn** `exhibits[Table V].panels[0].header[2]` exhibit_column_unreferenced: column “MS” of Table V is never cited although the panel is in use
- **warn** `exhibits[Table V].panels[0].header[3]` exhibit_column_unreferenced: column “F” of Table V is never cited although the panel is in use
- **warn** `exhibits[Table VI].panels[0].header[1]` exhibit_column_unreferenced: column “Experimental M” of Table VI is never cited although the panel is in use
- **warn** `exhibits[Table VI].panels[0].header[2]` exhibit_column_unreferenced: column “Experimental SD” of Table VI is never cited although the panel is in use
- **warn** `exhibits[Table VI].panels[0].header[3]` exhibit_column_unreferenced: column “Control M” of Table VI is never cited although the panel is in use
- **warn** `exhibits[Table VI].panels[0].header[4]` exhibit_column_unreferenced: column “Control SD” of Table VI is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 10 of 10
- estimands: 10 in both runs, 0 only here, 0 only in r2
- estimates: 13 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 34 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
