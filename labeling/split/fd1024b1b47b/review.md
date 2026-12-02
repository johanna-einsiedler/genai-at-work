# Split extraction, a trial — DeepSeek-assisted physics instructional design: An empirical study of high school physics teaching (fd1024b1b47b)

Four passes run 2026-11-30 20:09 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 78,823 input and 64,317 output tokens, about $0.93. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Instructional design task | Preservice physics teachers designed a complete 45-min high school physics lesson on Newton's third law, scored holistically on nine dimensions. Their previous semester's grades in Physics Teaching Theory were used as a pretest. After the task, some participants underwent semistructured interviews about their experience. | second-year preservice physics teachers | p. 4 ✓ “Both groups independently produced a handwritten 45-min ID on Newton’s third law within 90 min.” |
| T2 | Resource usefulness evaluation | Students in the experimental group evaluated the usefulness of printed materials and DeepSeek on a 5-point scale. | students in the experimental group | p. 5 ✓ “students in the experimental group were first asked to evaluate the usefulness of both the printed materials and DeepSeek during the ID process, using a five-point Likert scale.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | The control group completed the same task using only the printed curriculum standards and textbook. | preservice physics teachers | 107 | p. 6 ✓ “valid sample included 100 IDs from the experimental group and 107 IDs from the control group” | p. 4 ✓ “The control group completed the same task using only the printed curriculum standards and textbook.” |
| T1 | T1 |  |  | Experimental group | The experimental group was allowed to use DeepSeek alongside the printed curriculum standards and textbook. | preservice physics teachers | 100 | p. 6 ✓ “valid sample included 100 IDs from the experimental group and 107 IDs from the control group” | p. 4 ✓ “The experimental group was allowed to use DeepSeek alongside the printed curriculum standards and textbook.” |
| C2 | T1 | yes | none | Descriptive baseline | No comparison condition | Not applicable |  |  | p. 12 ✓ “Further ENA revealed cognitive differences among learners of varying performance levels in the AI-assisted ID process.” |
| C3 | T2 | yes | placebo_tool | Printed materials | evaluating the usefulness of both the printed materials and DeepSeek during the ID process | students in the experimental group | 85 | p. 9 ✓ “64 out of 85, accounting for 75.3%” | p. 9 ✓ “students' ratings of the usefulness of the printed materials were mainly concentrated in the 1–2 range” |
| T2 | T2 |  |  | DeepSeek | ratings of DeepSeek | students in the experimental group | 85 | p. 10 ✓ “69 out of 85, accounting for 81.2%” | p. 10 ✓ “whereas their ratings of DeepSeek were primarily concentrated at 3 and above” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_1 | Total ID score | points | up | performance | rating | productivity_quality | output | calculated as the sum of individual dimension scores | p. 4 ✓ “the final score for each ID was calculated as the sum of individual dimension scores (maximum = 100).” |
| out_2 | Teaching content analysis score | points | up | performance | rating | productivity_quality | output | raters assigned a single overall score for each dimension based on qualitative performance descriptors and predefined evaluative criteria. | p. 4 ✓ “Each dimension was scored holistically; that is, raters assigned a single overall score for each dimension based on qualitative performance descriptors” |
| out_3 | Learner analysis score | points | up | performance | rating | productivity_quality | output | raters assigned a single overall score for each dimension based on qualitative performance descriptors and predefined evaluative criteria. | p. 4 ✓ “The rubric was developed based on the systems approach to ID developed by Dick et al. to ensure alignment with the systematic requirements of ID.” |
| out_4 | Instructional objectives score | points | up | performance | rating | productivity_quality | output | raters assigned a single overall score for each dimension based on qualitative performance descriptors and predefined evaluative criteria. | p. 4 ✓ “Except for the instructional process detailing dimension, which was assigned a maximum of 20 points, all other dimensions ... were allocated 10 points each” |
| out_5 | Key and difficult points score | points | up | performance | rating | productivity_quality | output | raters assigned a single overall score for each dimension based on qualitative performance descriptors and predefined evaluative criteria. | p. 4 ✓ “Scores were assigned on a dimension-by-dimension basis” |
| out_6 | Teaching strategies and methods score | points | up | performance | rating | productivity_quality | output | raters assigned a single overall score for each dimension based on qualitative performance descriptors and predefined evaluative criteria. | p. 4 ✓ “after calibration, each rater independently assessed all IDs.” |
| out_7 | Instructional materials score | points | up | performance | rating | productivity_quality | output | raters assigned a single overall score for each dimension based on qualitative performance descriptors and predefined evaluative criteria. | p. 4 ✓ “In cases of scoring discrepancies larger than three points on any dimension, the two raters discussed the case and reached consensus” |
| out_8 | Teaching procedure score | points | up | performance | rating | productivity_quality | output | raters assigned a single overall score for each dimension based on qualitative performance descriptors and predefined evaluative criteria. | p. 4 ✓ “The instructional process detailing dimension was given a higher weight because it plays a central role in overall ID” |
| out_9 | Instructional process detailing score | points | up | performance | rating | productivity_quality | output | raters assigned a single overall score for each dimension based on qualitative performance descriptors and predefined evaluative criteria. | p. 8 ✓ “To provide a visual comparison across all rubric dimensions, Fig. 2 presents a radar chart contrasting the experimental and control groups.” |
| out_10 | Blackboard design score | points | up | performance | rating | productivity_quality | output | raters assigned a single overall score for each dimension based on qualitative performance descriptors and predefined evaluative criteria. | p. 8 ✓ “By contrast, the control group scored significantly higher than the experimental group in blackboard design” |
| out_11 | Number of prompts issued | prompts | neutral | behaviour |  | adoption_usage | worker | extracted from text-based interaction logs generated by preservice teachers during their exchanges with the GenAI system | p. 9 ✓ “Participants in the experimental group issued an average of 2.74 prompts (SD = 1.65), with prompt counts ranging from 1 to 11” |
| out_12 | Centroid coordinates on the second SVD dimension |  | neutral | behaviour |  | other | worker | quantifies the co-occurrence relationships among different codes and reveals between-group differences in cognitive structures through network centroids | p. 9 ✓ “the centroid coordinates of the high and low groups in the unrotated ENA model were analyzed using the Mann-Whitney U test.” |
| out_13 | Usefulness evaluation | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | evaluate the usefulness of both the printed materials and DeepSeek during the ID process, using a five-point Likert scale | p. 9 ✓ “The frequency was assessed using a five-point Likert scale for both DeepSeek and the printed materials, defined as: 0 = never, 1 = seldom, 2 = sometimes, 3 = often, 4 = always.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T1 | T1 vs C | out_1 | full sample | Pretest | ai_vs_no_ai |  | Table IV | In Instructional design task, Experimental group versus Control group on Total ID score, at Pretest | p. 6 ✓ “For the pretest, the control group significantly outperformed the experimental group” |
| est_2 | T1 | T1 vs C | out_1 | full sample | Post-test | ai_vs_no_ai |  | Table IV, Table V, Table VI | In Instructional design task, Experimental group versus Control group on Total ID score, at Post-test | p. 6 ✓ “The experimental group significantly outperformed the control group [t(205) = 4.46, p < 0.001, d = 0.62], reflecting a moderate effect size.” |
| est_3 | T1 | T1 vs C | out_2 | full sample | Post-test | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Teaching content analysis score, at Post-test | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis” |
| est_4 | T1 | T1 vs C | out_3 | full sample | Post-test | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Learner analysis score, at Post-test | p. 8 ✓ “learner analysis, instructional objectives, instructional materials, instructional process detailing, and total score, indicating statistically significant differences” |
| est_5 | T1 | T1 vs C | out_4 | full sample | Post-test | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Instructional objectives score, at Post-test | p. 7 ✓ “Independent-samples t tests were conducted to compare the experimental and control groups across the dimensions of ID quality (see Table VI).” |
| est_6 | T1 | T1 vs C | out_5 | full sample | Post-test | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Key and difficult points score, at Post-test | p. 8 ✓ “whereas no significant differences were found between the two groups in key and difficult points, teaching procedure, and teaching strategies and methods.” |
| est_7 | T1 | T1 vs C | out_6 | full sample | Post-test | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Teaching strategies and methods score, at Post-test | p. 12 ✓ “These null findings suggest that the contribution of GenAI may be limited in domains that rely more heavily on pedagogical judgment and contextualized instructional decision making.” |
| est_8 | T1 | T1 vs C | out_7 | full sample | Post-test | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Instructional materials score, at Post-test | p. 8 ✓ “The comparison of dimensions showed that the experimental group scored significantly higher than the control group in teaching content analysis, learner analysis, instructional objectives, instructional materials” |
| est_9 | T1 | T1 vs C | out_8 | full sample | Post-test | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Teaching procedure score, at Post-test | p. 8 ✓ “whereas no significant differences were found between the two groups in key and difficult points, teaching procedure” |
| est_10 | T1 | T1 vs C | out_9 | full sample | Post-test | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Instructional process detailing score, at Post-test | p. 8 ✓ “scored significantly higher than the control group in ... instructional materials, instructional process detailing, and total score” |
| est_11 | T1 | T1 vs C | out_10 | full sample | Post-test | ai_vs_no_ai |  | Table VI, Figure 2 | In Instructional design task, Experimental group versus Control group on Blackboard design score, at Post-test | p. 8 ✓ “By contrast, the control group scored significantly higher than the experimental group in blackboard design (t = -4.20, p < 0.001).” |
| est_12 | T1 | T1 vs C2 | out_11 | high-performing learners |  | other |  |  | In Instructional design task, Experimental group versus Descriptive baseline on Number of prompts issued, for high-performing learners | p. 9 ✓ “The high group issued an average of 2.96 prompts (SD = 2.20)” |
| est_13 | T1 | T1 vs C2 | out_11 | low-performing learners |  | other |  |  | In Instructional design task, Experimental group versus Descriptive baseline on Number of prompts issued, for low-performing learners | p. 9 ✓ “while the low group issued an average of 2.61 prompts (SD = 1.23)” |
| est_14 | T1 | T1 vs C2 | out_12 | high-performing vs low-performing learners |  | other |  | Figure 5 | In Instructional design task, Experimental group versus Descriptive baseline on Centroid coordinates on the second SVD dimension, for high-performing vs low-performing learners | p. 9 ✓ “The results indicated a significant difference between the two groups on the second SVD dimension (U = 422.00, p = 0.03, r = -0.35).” |
| est_15 | T2 | T2 vs C3 | out_13 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Resource usefulness evaluation, DeepSeek versus Printed materials on Usefulness evaluation | p. 10 ✓ “A comparison of means showed that students rated DeepSeek significantly higher (M = 2.91) than the printed materials (M = 2.04)” |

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

### est_1 — In Instructional design task, Experimental group versus Control group on Total ID score, at Pretest

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1 | main | Table IV, col M, row Pretest | Independent-samples t test | 107 | 79.67 | 6.76 | 100 | 76.13 | 5.93 |  |  |  | mean_difference | points |  |  | 0.001 | <0.001 | -4.00 |  | p. 7 ✓ “Pretest Experimental 100 76.13 5.93 −4.00 <0.001 0.56 Control 107 79.67 6.76” | p. 7 ✓ “For the pretest, the control group significantly outperformed the experimental group [ tð205Þ¼ –4.00, p< 0.001, d ¼ 0.56], indicating a moderate effect size [37].” |
| est_1_2 | supporting | Table IV, col d, row Pretest | Cohen's d | 107 | 79.67 | 6.76 | 100 | 76.13 | 5.93 |  | 0.56 | 0.56 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Pretest Experimental 100 76.13 5.93 −4.00 <0.001 0.56 Control 107 79.67 6.76” | p. 7 ✓ “For the pretest, the control group significantly outperformed the experimental group [ tð205Þ¼ –4.00, p< 0.001, d ¼ 0.56], indicating a moderate effect size [37].” |

*Why est_1_1 is the main estimate:* Main descriptive and t-test result for the pretest.

### est_2 — In Instructional design task, Experimental group versus Control group on Total ID score, at Post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_1 | main | Table VI, col Experimental M, row Total* | Independent-samples t test |  | 80.02 | 5.58 |  | 83.69 | 6.25 |  |  |  | mean_difference | points |  |  | 0.001 | <0.001 | 4.46 |  | p. 7 ✓ “Total* 83.69 6.25 80.02 5.58 4.46 <0.001 0.62” | p. 7 ✓ “The experimental group significantly outperformed the control group [ tð205Þ¼ 4.46, p< 0.001, d ¼ 0.62], reflecting a moderate effect size.” |
| est_2_2 | supporting | Table VI, col d, row Total* | Cohen's d |  | 80.02 | 5.58 |  | 83.69 | 6.25 |  | 0.62 | 0.62 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Total* 83.69 6.25 80.02 5.58 4.46 <0.001 0.62” | p. 7 ✓ “The experimental group significantly outperformed the control group [ tð205Þ¼ 4.46, p< 0.001, d ¼ 0.62], reflecting a moderate effect size.” |
| est_2_3 | robustness | Table V, col Partial η2, row Group | ANCOVA with pretest as covariate |  |  |  |  |  |  |  | 0.21 | 0.21 | other | other |  |  | 0.001 | < 0.001 | 53.83 |  | p. 7 ✓ “Group 1 1384.61 53.83 < 0.001 0.21” | p. 7 ✓ “A significant main effect of group was found [Fð1; 204Þ¼ 53.83, p< 0.001, partial η 2 ¼ 0.21].” |

*Why est_2_1 is the main estimate:* Main post-test comparison for the Total score.

### est_3 — In Instructional design task, Experimental group versus Control group on Teaching content analysis score, at Post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_1 | main | Table VI, col Experimental M, row Teaching content analysis* | Independent-samples t test |  | 7.26 | 0.7 |  | 8.01 | 1.08 |  |  |  | mean_difference | points |  |  | 0.001 | <0.001 | 5.97 |  | p. 7 ✓ “Teaching content analysis* 8.01 1.08 7.26 0.70 5.97 <0.001 0.83” |  |
| est_3_2 | supporting | Table VI, col d, row Teaching content analysis* | Cohen's d |  | 7.26 | 0.7 |  | 8.01 | 1.08 |  | 0.83 | 0.83 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Teaching content analysis* 8.01 1.08 7.26 0.70 5.97 <0.001 0.83” |  |

*Why est_3_1 is the main estimate:* Main dimension score comparison.

### est_4 — In Instructional design task, Experimental group versus Control group on Learner analysis score, at Post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_1 | main | Table VI, col Experimental M, row Learner analysis* | Independent-samples t test |  | 7.43 | 0.88 |  | 8.66 | 0.91 |  |  |  | mean_difference | points |  |  | 0.001 | <0.001 | 9.87 |  | p. 7 ✓ “Learner analysis* 8.66 0.91 7.43 0.88 9.87 <0.001 1.37” |  |
| est_4_2 | supporting | Table VI, col d, row Learner analysis* | Cohen's d |  | 7.43 | 0.88 |  | 8.66 | 0.91 |  | 1.37 | 1.37 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Learner analysis* 8.66 0.91 7.43 0.88 9.87 <0.001 1.37” |  |

*Why est_4_1 is the main estimate:* Main dimension score comparison.

### est_5 — In Instructional design task, Experimental group versus Control group on Instructional objectives score, at Post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1 | main | Table VI, col Experimental M, row Instructional objectives* | Independent-samples t test |  | 7.1 | 1.4 |  | 8.01 | 1.62 |  |  |  | mean_difference | points |  |  | 0.001 | <0.001 | 4.33 |  | p. 7 ✓ “Instructional objectives* 8.01 1.62 7.10 1.40 4.33 <0.001 0.60” |  |
| est_5_2 | supporting | Table VI, col d, row Instructional objectives* | Cohen's d |  | 7.1 | 1.4 |  | 8.01 | 1.62 |  | 0.60 | 0.6 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Instructional objectives* 8.01 1.62 7.10 1.40 4.33 <0.001 0.60” |  |

*Why est_5_1 is the main estimate:* Main dimension score comparison.

### est_6 — In Instructional design task, Experimental group versus Control group on Key and difficult points score, at Post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1 | main | Table VI, col Experimental M, row Key and difficult points | Independent-samples t test |  | 8.96 | 0.63 |  | 9.06 | 0.38 |  |  |  | mean_difference | points |  |  | 0.183 | 0.183 | 1.34 |  | p. 7 ✓ “Key and difficult points 9.06 0.38 8.96 0.63 1.34 0.183 0.19” |  |
| est_6_2 | supporting | Table VI, col d, row Key and difficult points | Cohen's d |  | 8.96 | 0.63 |  | 9.06 | 0.38 |  | 0.19 | 0.19 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Key and difficult points 9.06 0.38 8.96 0.63 1.34 0.183 0.19” |  |

*Why est_6_1 is the main estimate:* Main dimension score comparison.

### est_7 — In Instructional design task, Experimental group versus Control group on Teaching strategies and methods score, at Post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1 | main | Table VI, col Experimental M, row Teaching strategies and methods | Independent-samples t test |  | 8.9 | 0.79 |  | 8.78 | 1.05 |  |  |  | mean_difference | points |  |  | 0.346 | 0.346 | -0.95 |  | p. 7 ✓ “Teaching strategies and methods 8.78 1.05 8.90 0.79 −0.95 0.346 0.13” |  |
| est_7_2 | supporting | Table VI, col d, row Teaching strategies and methods | Cohen's d |  | 8.9 | 0.79 |  | 8.78 | 1.05 |  | 0.13 | 0.13 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Teaching strategies and methods 8.78 1.05 8.90 0.79 −0.95 0.346 0.13” |  |

*Why est_7_1 is the main estimate:* Main dimension score comparison.

### est_8 — In Instructional design task, Experimental group versus Control group on Instructional materials score, at Post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_1 | main | Table VI, col Experimental M, row Instructional materials* | Independent-samples t test |  | 8.52 | 1.24 |  | 9.0 | 1.89 |  |  |  | mean_difference | points |  |  | 0.034 | 0.034 | 2.14 |  | p. 7 ✓ “Instructional materials* 9.00 1.89 8.52 1.24 2.14 0.034 0.30” |  |
| est_8_2 | supporting | Table VI, col d, row Instructional materials* | Cohen's d |  | 8.52 | 1.24 |  | 9.0 | 1.89 |  | 0.30 | 0.3 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Instructional materials* 9.00 1.89 8.52 1.24 2.14 0.034 0.30” |  |

*Why est_8_1 is the main estimate:* Main dimension score comparison.

### est_9 — In Instructional design task, Experimental group versus Control group on Teaching procedure score, at Post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_1 | main | Table VI, col Experimental M, row Teaching procedure | Independent-samples t test |  | 7.94 | 1.55 |  | 8.33 | 2.17 |  |  |  | mean_difference | points |  |  | 0.146 | 0.146 | 1.46 |  | p. 7 ✓ “Teaching procedure 8.33 2.17 7.94 1.55 1.46 0.146 0.20” |  |
| est_9_2 | supporting | Table VI, col d, row Teaching procedure | Cohen's d |  | 7.94 | 1.55 |  | 8.33 | 2.17 |  | 0.20 | 0.2 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Teaching procedure 8.33 2.17 7.94 1.55 1.46 0.146 0.20” |  |

*Why est_9_1 is the main estimate:* Main dimension score comparison.

### est_10 — In Instructional design task, Experimental group versus Control group on Instructional process detailing score, at Post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_1 | main | Table VI, col Experimental M, row Instructional process detailing* | Independent-samples t test |  | 15.67 | 2.05 |  | 16.52 | 1.63 |  |  |  | mean_difference | points |  |  | 0.001 | 0.001 | 3.28 |  | p. 7 ✓ “Instructional process detailing* 16.52 1.63 15.67 2.05 3.28 0.001 0.46” |  |
| est_10_2 | supporting | Table VI, col d, row Instructional process detailing* | Cohen's d |  | 15.67 | 2.05 |  | 16.52 | 1.63 |  | 0.46 | 0.46 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Instructional process detailing* 16.52 1.63 15.67 2.05 3.28 0.001 0.46” |  |

*Why est_10_1 is the main estimate:* Main dimension score comparison.

### est_11 — In Instructional design task, Experimental group versus Control group on Blackboard design score, at Post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_1 | main | Table VI, col Experimental M, row Blackboard design* | Independent-samples t test |  | 8.26 | 1.09 |  | 7.35 | 1.94 |  |  |  | mean_difference | points |  |  | 0.001 | <0.001 | -4.20 |  | p. 7 ✓ “Blackboard design* 7.35 1.94 8.26 1.09 −4.20 <0.001 0.58” | p. 8 ✓ “By contrast, the control group scored significantly higher than the experimental group in blackboard design ( t ¼ –4.20, p< 0.001).” |
| est_11_2 | supporting | Table VI, col d, row Blackboard design* | Cohen's d |  | 8.26 | 1.09 |  | 7.35 | 1.94 |  | 0.58 | 0.58 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Blackboard design* 7.35 1.94 8.26 1.09 −4.20 <0.001 0.58” | p. 8 ✓ “By contrast, the control group scored significantly higher than the experimental group in blackboard design ( t ¼ –4.20, p< 0.001).” |

*Why est_11_1 is the main estimate:* Main dimension score comparison.

### est_12 — In Instructional design task, Experimental group versus Descriptive baseline on Number of prompts issued, for high-performing learners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_1 | main | text | Descriptive statistics |  |  |  |  | 2.96 | 2.2 |  |  |  | mean_difference | prompts |  |  |  |  |  |  | p. 9 ✓ “Specifically, the high group issued an average of 2.96 prompts (SD ¼ 2.20), while the low group issued an average of 2.61 prompts (SD ¼ 1.23)” |  |

*Why est_12_1 is the main estimate:* Descriptive statistic for the specified subgroup.

### est_13 — In Instructional design task, Experimental group versus Descriptive baseline on Number of prompts issued, for low-performing learners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_1 | main | text | Descriptive statistics |  |  |  |  | 2.61 | 1.23 |  |  |  | mean_difference | prompts |  |  |  |  |  |  | p. 9 ✓ “while the low group issued an average of 2.61 prompts (SD ¼ 1.23)” |  |

*Why est_13_1 is the main estimate:* Descriptive statistic for the specified subgroup.

### est_14 — In Instructional design task, Experimental group versus Descriptive baseline on Centroid coordinates on the second SVD dimension, for high-performing vs low-performing learners

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_1 | main | text | Mann-Whitney U test |  |  |  |  |  |  |  | –0.35 | -0.35 | other | other |  |  | 0.03 | 0.03 | 422.00 |  | p. 9 ✓ “The results indicated a significant difference between the two groups on the second SVD dimension ( U ¼ 422.00, p ¼ 0.03, r ¼ –0.35).” |  |

*Why est_14_1 is the main estimate:* Comparison between high and low performing groups.

### est_15 — In Resource usefulness evaluation, DeepSeek versus Printed materials on Usefulness evaluation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_1 | main | text | Comparison of means |  | 2.04 |  |  | 2.91 |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 10 ✓ “A comparison of means showed that students rated DeepSeek significantly higher (M ¼ 2.91) than the printed materials (M ¼ 2.04)” |  |

*Why est_15_1 is the main estimate:* Main comparison of perceived usefulness.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "quasi_experiment" (p. 3 ✓) |
| identification_strategy | "regression_adjustment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 207 (p. 6 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "design a complete 45-min high school physics lesson on Newton's third law" |
| task_label | "planning" (p. 3 ✓) |
| soc_major_group | "25" (p. 3 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "preservice physics teachers" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | 107 (p. 6 ✓) |
| arm_description | "The control group completed the same task using only the printed curriculum standards and textbook." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental group" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "preservice physics teachers" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | 100 (p. 6 ✓) |
| arm_description | "The experimental group was allowed to use DeepSeek alongside the printed curriculum standards and textbook." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✗) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Descriptive baseline" |
| is_baseline | true |
| control_type | "none" (p. 12 ✓) |
| sample_population | "preservice physics teachers" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "No comparison condition" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "evaluating the usefulness of both the printed materials and DeepSeek" |
| task_label | "other" [proposed: survey] (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Printed materials" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 9 ✓) |
| sample_population | "students in the experimental group" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | 85 (p. 9 ✓) |
| arm_description | "evaluating the usefulness of both the printed materials and DeepSeek during the ID process" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "DeepSeek" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "students in the experimental group" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | 85 (p. 10 ✓) |
| arm_description | "ratings of DeepSeek" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "DeepSeek" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

2 task(s), 5 arm(s), 42 result row(s) (15 reference-arm rows, 30 marked main). Quotes found: 145/147.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total ID score | full sample | Pretest | reference | ✓ | 107 | 79.67 | 6.76 |  |  |  | Table IV, col M, row Pretest |
| T1 | T1 | C | Total ID score | full sample | Pretest | main | ✓ | 100 | 76.13 | 5.93 |  |  | <0.001 | Table IV, col M, row Pretest |
| T1 | T1 | C | Total ID score | full sample | Pretest | supporting |  | 100 | 76.13 | 5.93 | 0.56 |  |  | Table IV, col d, row Pretest |
| T1 | C |  | Total ID score | full sample | Post-test | reference | ✓ |  | 80.02 | 5.58 |  |  |  | Table VI, col Experimental M, row Total* |
| T1 | T1 | C | Total ID score | full sample | Post-test | main | ✓ |  | 83.69 | 6.25 |  |  | <0.001 | Table VI, col Experimental M, row Total* |
| T1 | T1 | C | Total ID score | full sample | Post-test | supporting |  |  | 83.69 | 6.25 | 0.62 |  |  | Table VI, col d, row Total* |
| T1 | T1 | C | Total ID score | full sample | Post-test | robustness |  |  |  |  | 0.21 |  | < 0.001 | Table V, col Partial η2, row Group |
| T1 | C |  | Teaching content analysis score | full sample | Post-test | reference | ✓ |  | 7.26 | 0.7 |  |  |  | Table VI, col Experimental M, row Teaching content analysis* |
| T1 | T1 | C | Teaching content analysis score | full sample | Post-test | main | ✓ |  | 8.01 | 1.08 |  |  | <0.001 | Table VI, col Experimental M, row Teaching content analysis* |
| T1 | T1 | C | Teaching content analysis score | full sample | Post-test | supporting |  |  | 8.01 | 1.08 | 0.83 |  |  | Table VI, col d, row Teaching content analysis* |
| T1 | C |  | Learner analysis score | full sample | Post-test | reference | ✓ |  | 7.43 | 0.88 |  |  |  | Table VI, col Experimental M, row Learner analysis* |
| T1 | T1 | C | Learner analysis score | full sample | Post-test | main | ✓ |  | 8.66 | 0.91 |  |  | <0.001 | Table VI, col Experimental M, row Learner analysis* |
| T1 | T1 | C | Learner analysis score | full sample | Post-test | supporting |  |  | 8.66 | 0.91 | 1.37 |  |  | Table VI, col d, row Learner analysis* |
| T1 | C |  | Instructional objectives score | full sample | Post-test | reference | ✓ |  | 7.1 | 1.4 |  |  |  | Table VI, col Experimental M, row Instructional objectives* |
| T1 | T1 | C | Instructional objectives score | full sample | Post-test | main | ✓ |  | 8.01 | 1.62 |  |  | <0.001 | Table VI, col Experimental M, row Instructional objectives* |
| T1 | T1 | C | Instructional objectives score | full sample | Post-test | supporting |  |  | 8.01 | 1.62 | 0.60 |  |  | Table VI, col d, row Instructional objectives* |
| T1 | C |  | Key and difficult points score | full sample | Post-test | reference | ✓ |  | 8.96 | 0.63 |  |  |  | Table VI, col Experimental M, row Key and difficult points |
| T1 | T1 | C | Key and difficult points score | full sample | Post-test | main | ✓ |  | 9.06 | 0.38 |  |  | 0.183 | Table VI, col Experimental M, row Key and difficult points |
| T1 | T1 | C | Key and difficult points score | full sample | Post-test | supporting |  |  | 9.06 | 0.38 | 0.19 |  |  | Table VI, col d, row Key and difficult points |
| T1 | C |  | Teaching strategies and methods score | full sample | Post-test | reference | ✓ |  | 8.9 | 0.79 |  |  |  | Table VI, col Experimental M, row Teaching strategies and methods |
| T1 | T1 | C | Teaching strategies and methods score | full sample | Post-test | main | ✓ |  | 8.78 | 1.05 |  |  | 0.346 | Table VI, col Experimental M, row Teaching strategies and methods |
| T1 | T1 | C | Teaching strategies and methods score | full sample | Post-test | supporting |  |  | 8.78 | 1.05 | 0.13 |  |  | Table VI, col d, row Teaching strategies and methods |
| T1 | C |  | Instructional materials score | full sample | Post-test | reference | ✓ |  | 8.52 | 1.24 |  |  |  | Table VI, col Experimental M, row Instructional materials* |
| T1 | T1 | C | Instructional materials score | full sample | Post-test | main | ✓ |  | 9.0 | 1.89 |  |  | 0.034 | Table VI, col Experimental M, row Instructional materials* |
| T1 | T1 | C | Instructional materials score | full sample | Post-test | supporting |  |  | 9.0 | 1.89 | 0.30 |  |  | Table VI, col d, row Instructional materials* |
| T1 | C |  | Teaching procedure score | full sample | Post-test | reference | ✓ |  | 7.94 | 1.55 |  |  |  | Table VI, col Experimental M, row Teaching procedure |
| T1 | T1 | C | Teaching procedure score | full sample | Post-test | main | ✓ |  | 8.33 | 2.17 |  |  | 0.146 | Table VI, col Experimental M, row Teaching procedure |
| T1 | T1 | C | Teaching procedure score | full sample | Post-test | supporting |  |  | 8.33 | 2.17 | 0.20 |  |  | Table VI, col d, row Teaching procedure |
| T1 | C |  | Instructional process detailing score | full sample | Post-test | reference | ✓ |  | 15.67 | 2.05 |  |  |  | Table VI, col Experimental M, row Instructional process detailing* |
| T1 | T1 | C | Instructional process detailing score | full sample | Post-test | main | ✓ |  | 16.52 | 1.63 |  |  | 0.001 | Table VI, col Experimental M, row Instructional process detailing* |
| T1 | T1 | C | Instructional process detailing score | full sample | Post-test | supporting |  |  | 16.52 | 1.63 | 0.46 |  |  | Table VI, col d, row Instructional process detailing* |
| T1 | C |  | Blackboard design score | full sample | Post-test | reference | ✓ |  | 8.26 | 1.09 |  |  |  | Table VI, col Experimental M, row Blackboard design* |
| T1 | T1 | C | Blackboard design score | full sample | Post-test | main | ✓ |  | 7.35 | 1.94 |  |  | <0.001 | Table VI, col Experimental M, row Blackboard design* |
| T1 | T1 | C | Blackboard design score | full sample | Post-test | supporting |  |  | 7.35 | 1.94 | 0.58 |  |  | Table VI, col d, row Blackboard design* |
| T1 | C2 |  | Number of prompts issued | high-performing learners |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Number of prompts issued | high-performing learners |  | main | ✓ |  | 2.96 | 2.2 |  |  |  | text |
| T1 | C2 |  | Number of prompts issued | low-performing learners |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Number of prompts issued | low-performing learners |  | main | ✓ |  | 2.61 | 1.23 |  |  |  | text |
| T1 | C2 |  | Centroid coordinates on the second SVD dimension | high-performing vs low-performing learners |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Centroid coordinates on the second SVD dimension | high-performing vs low-performing learners |  | main | ✓ |  |  |  | –0.35 |  | 0.03 | text |
| T2 | C3 |  | Usefulness evaluation | full sample |  | reference | ✓ |  | 2.04 |  |  |  |  | text |
| T2 | T2 | C3 | Usefulness evaluation | full sample |  | main | ✓ |  | 2.91 |  |  |  |  | text |

### Checks: 4 failing, 29 warnings

- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 4): "DeepSeek, a generative large language model... interacted with the system using a standard browser environment."
- **fail** `tasks[0].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 3): "No comparison condition"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 207 does not appear in its quote
- **fail** `tasks[0].arms[2].confidence.arm` low_confidence: Descriptive setup with no distinct details presented.
- **warn** `exhibits[Table IV].panels[0].rows[1]` exhibit_row_unreferenced: row “” of Table IV carries coefficients but no estimate cites it
- **warn** `exhibits[Table IV].panels[0].rows[2]` exhibit_row_unreferenced: row “Post-test” of Table IV carries coefficients but no estimate cites it
- **warn** `exhibits[Table IV].panels[0].rows[3]` exhibit_row_unreferenced: row “” of Table IV carries coefficients but no estimate cites it
- **warn** `exhibits[Table IV].panels[0].header[1]` exhibit_column_unreferenced: column “Group” of Table IV is never cited although the panel is in use
- **warn** `exhibits[Table IV].panels[0].header[4]` exhibit_column_unreferenced: column “SD” of Table IV is never cited although the panel is in use
- **warn** `exhibits[Table V].panels[0].rows[0]` exhibit_row_unreferenced: row “Pretest (cov)” of Table V carries coefficients but no estimate cites it
- **warn** `exhibits[Table V].panels[0].header[2]` exhibit_column_unreferenced: column “MS” of Table V is never cited although the panel is in use
- **warn** `exhibits[Table V].panels[0].header[3]` exhibit_column_unreferenced: column “F” of Table V is never cited although the panel is in use
- **warn** `exhibits[Table VI].panels[0].header[2]` exhibit_column_unreferenced: column “Experimental SD” of Table VI is never cited although the panel is in use
- **warn** `exhibits[Table VI].panels[0].header[3]` exhibit_column_unreferenced: column “Control M” of Table VI is never cited although the panel is in use
- **warn** `exhibits[Table VI].panels[0].header[4]` exhibit_column_unreferenced: column “Control SD” of Table VI is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out_11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out_12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_10
- **info** `estimates[est_1_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_1_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_2_3]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_12_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_13_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_14_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 5 of 5; outcomes 13 of 13
- estimands: 15 in both runs, 0 only here, 0 only in r2
- estimates: 27 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 6/8, arms 38/40
- design cells over 0 runs and the primary: 56 agree, 4 settled by a majority (uncertainty marker), 2 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `tasks[0].arms[2].sample_population_type`: 'other' by 2 of 3 readings; also students (1)
- `tasks[0].arms[2].sample_expertise`: 'not_applicable' by 2 of 3 readings; also intermediate (1)
- `tasks[1].task_label`: 3 readings, no majority: other (1), None (1), evaluating_classifying (1)
- `tasks[1].task_structure`: 3 readings, no majority: closed (1), None (1), open_ended (1)
- `tasks[1].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
