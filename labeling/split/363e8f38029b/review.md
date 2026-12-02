# Split extraction, a trial — Less stress, better scores, same learning: The dissociation of performance and learning in AI-supported programming education (363e8f38029b)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 145,465 input and 73,464 output tokens, about $1.17. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Divide and Conquer programming exercise | Participants completed a 90-minute programming exercise requiring the implementation of parallel sum calculators using Java's concurrency primitives. Knowledge Assessment and Code Comprehension were administered post-intervention as retention tests. | students enrolled in a CS1 course at the TUM | p. 2 ✓ “Participants completed a 90-minute, auto-graded programming task covering concurrent programming concepts using Java.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No-AI control group | traditional web resources | students | 96 | p. 11 ✓ “NOAI (n = 96)” | p. 6 ✓ “Students relied on lecture slides and web resources, such as StackOverflow, Google, or YouTube, to complete the exercise.” |
| T1 | T1 |  |  | Iris group | scaffolded AI support | students | 91 | p. 11 ✓ “IRIS (n = 91)” | p. 6 ✓ “Students used only Iris (see Section 3) within Artemis based on OpenAI’s GPT-4.0 for the experiment, avoiding the web, ChatGPT, or other AI assistants.” |
| T2 | T1 |  |  | ChatGPT group | unrestricted AI assistance | students | 88 | p. 11 ✓ “GPT (n = 88)” | p. 6 ✓ “Students used only ChatGPT within Artemis based on OpenAI’s GPT-4.0 for the experiment, excluding the web, Iris, or other AI assistants.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Exercise Performance | % | up | performance | pass_rate | productivity_quality | output | percentage of test cases passed | p. 8 ✓ “Performance was measured as the percentage of test cases passed (0 %–100 %)” |
| O2 | Exercise Duration | min | down | performance | duration | productivity_time | worker | elapsed time from exercise start to final submission | p. 9 ✓ “One important measure was exercise duration, which the analysis calculated by determining the time elapsed between when students started the programming exercise and the last submission.” |
| O3 | Frustration | 5-point Likert scale | down | subjective |  | secondary_outcome | worker | single item on a 5-point Likert scale | p. 14 ✓ “Left panel shows FR levels measured on a 5-point scale, with both AI groups demonstrating significantly lower FR than the NOAI group” |
| O4 | Intrinsic Motivation | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | 7 items from the Interest & Enjoyment subscale | p. 9 ✓ “The analysis evaluated this construct using seven items from the well-validated Interest & Enjoyment subscale of the Intrinsic Motivation Inventory” |
| O5 | Intrinsic Cognitive Load | 5-point Likert scale | neutral | subjective |  | secondary_outcome | worker | 2 items on a 5-point Likert scale | p. 9 ✓ “Intrinsic Cognitive Load (ICL) represents the mental effort inherent in the learning material itself and is the answer to the question: How much information must be understood and connected by the learner to comprehend the material.” |
| O6 | Germane Cognitive Load | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | 2 items on a 5-point Likert scale | p. 9 ✓ “Germane Cognitive Load (GCL) reflects the mental effort devoted to processing and constructing knowledge schemas.” |
| O7 | Extraneous Cognitive Load | 5-point Likert scale | down | subjective |  | secondary_outcome | worker | 3 items on a 5-point Likert scale | p. 9 ✓ “Extraneous Cognitive Load (ECL) refers to the mental effort caused by poor instructional design or irrelevant information; thus, it is the load that hinders meaningful learning and should be minimized.” |
| O8 | Overall AI experience | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | single item on a 5-point Likert scale | p. 14 ✓ “The table presents results from independent samples t-tests comparing user perceptions and experiences with the two AI assistants across multiple dimensions. All measures used 5-point Likert scales” |
| O9 | Ease of use | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | single item on a 5-point Likert scale | p. 14 ✓ “The table presents results from independent samples t-tests comparing user perceptions and experiences with the two AI assistants across multiple dimensions. All measures used 5-point Likert scales” |
| O10 | More effective than traditional | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | single item on a 5-point Likert scale | p. 14 ✓ “The table presents results from independent samples t-tests comparing user perceptions and experiences with the two AI assistants across multiple dimensions. All measures used 5-point Likert scales” |
| O11 | Feedback was helpful | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | single item on a 5-point Likert scale | p. 14 ✓ “The table presents results from independent samples t-tests comparing user perceptions and experiences with the two AI assistants across multiple dimensions. All measures used 5-point Likert scales” |
| O12 | AI understood queries | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | single item on a 5-point Likert scale | p. 14 ✓ “The table presents results from independent samples t-tests comparing user perceptions and experiences with the two AI assistants across multiple dimensions. All measures used 5-point Likert scales” |
| O13 | Helped resolve exercise issues | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | single item on a 5-point Likert scale | p. 14 ✓ “The table presents results from independent samples t-tests comparing user perceptions and experiences with the two AI assistants across multiple dimensions. All measures used 5-point Likert scales” |
| O14 | Improved concept understanding | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | single item on a 5-point Likert scale | p. 14 ✓ “The table presents results from independent samples t-tests comparing user perceptions and experiences with the two AI assistants across multiple dimensions. All measures used 5-point Likert scales” |
| O15 | General helpfulness | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | single item on a 5-point Likert scale | p. 14 ✓ “The table presents results from independent samples t-tests comparing user perceptions and experiences with the two AI assistants across multiple dimensions. All measures used 5-point Likert scales” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5, Fig 3 | In Divide and Conquer programming exercise, Iris group versus No-AI control group on Exercise Performance. | p. 12 ✓ “while IRIS users also significantly outperformed the NOAI group” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5, Fig 3 | In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Exercise Performance. | p. 12 ✓ “EP demonstrates the immediate performance advantage of AI assistance, with GPT users achieving 2.4× higher scores than NOAI.” |
| E3 | T1 | T2 vs T1 | O1 | full sample |  | ai_vs_ai |  | Table 4, Table 5, Fig 3 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Exercise Performance. | p. 12 ✓ “GPT users outperformed both IRIS (𝑝 = .031) and NOAI (𝑝 < .001) groups” |
| E4 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4 | In Divide and Conquer programming exercise, Iris group versus No-AI control group on Exercise Duration. | p. 12 ✓ “Despite these performance differences, exercise duration remained similar across all three groups” |
| E5 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4 | In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Exercise Duration. | p. 12 ✓ “Despite these performance differences, exercise duration remained similar across all three groups” |
| E6 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 7, Table 8, Fig 4 | In Divide and Conquer programming exercise, Iris group versus No-AI control group on Frustration. | p. 12 ✓ “Frustration levels differed significantly across groups, with both AI groups reporting lower frustration than the NOAI group, while the two AI groups did not differ from each other” |
| E7 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 7, Table 8, Fig 4 | In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Frustration. | p. 12 ✓ “Frustration levels differed significantly across groups, with both AI groups reporting lower frustration than the NOAI group, while the two AI groups did not differ from each other” |
| E8 | T1 | T2 vs T1 | O3 | full sample |  | ai_vs_ai |  | Table 7, Table 8, Fig 4 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Frustration. | p. 12 ✓ “Frustration levels differed significantly across groups, with both AI groups reporting lower frustration than the NOAI group, while the two AI groups did not differ from each other” |
| E9 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7, Table 8, Fig 4 | In Divide and Conquer programming exercise, Iris group versus No-AI control group on Intrinsic Motivation. | p. 12 ✓ “only the IRIS group demonstrated significantly higher motivation compared to the NOAI group” |
| E10 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7, Table 8, Fig 4 | In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Intrinsic Motivation. | p. 12 ✓ “while the GPT group showed no motivational advantage over traditional resources” |
| E11 | T1 | T2 vs T1 | O4 | full sample |  | ai_vs_ai |  | Table 7, Table 8, Fig 4 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Intrinsic Motivation. | p. 13 ✓ “Table 8 (p. 13): Affective measures and cognitive load: Post-hoc pairwise comparisons.” |
| E12 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7, Fig 5 | In Divide and Conquer programming exercise, Iris group versus No-AI control group on Intrinsic Cognitive Load. | p. 12 ✓ “ICL showed no significant differences between groups (𝑝 = .080), with all three conditions reporting similar task complexity.” |
| E13 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 7, Fig 5 | In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Intrinsic Cognitive Load. | p. 12 ✓ “ICL showed no significant differences between groups (𝑝 = .080), with all three conditions reporting similar task complexity.” |
| E14 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 7, Table 8, Fig 5 | In Divide and Conquer programming exercise, Iris group versus No-AI control group on Germane Cognitive Load. | p. 12 ✓ “For GCL, both AI groups showed significant reductions compared to NOAI” |
| E15 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 7, Table 8, Fig 5 | In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Germane Cognitive Load. | p. 12 ✓ “For GCL, both AI groups showed significant reductions compared to NOAI” |
| E16 | T1 | T2 vs T1 | O6 | full sample |  | ai_vs_ai |  | Table 7, Table 8, Fig 5 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Germane Cognitive Load. | p. 12 ✓ “though the difference between AI groups was not significant (𝑝 = .191).” |
| E17 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 7, Table 8, Fig 5 | In Divide and Conquer programming exercise, Iris group versus No-AI control group on Extraneous Cognitive Load. | p. 12 ✓ “Similarly, ECL decreased significantly in both AI groups compared to NOAI” |
| E18 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 7, Table 8, Fig 5 | In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Extraneous Cognitive Load. | p. 12 ✓ “Similarly, ECL decreased significantly in both AI groups compared to NOAI” |
| E19 | T1 | T2 vs T1 | O7 | full sample |  | ai_vs_ai |  | Table 7, Table 8, Fig 5 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Extraneous Cognitive Load. | p. 13 ✓ “with no significant difference between AI groups (𝑝 = .342).” |
| E20 | T1 | T2 vs T1 | O8 | full sample |  | ai_vs_ai |  | Table 9 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Overall AI experience. | p. 13 ✓ “Differences in overall perceived AI experience favoring Iris approached but did not reach significance” |
| E21 | T1 | T2 vs T1 | O9 | full sample |  | ai_vs_ai |  | Table 9 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Ease of use. | p. 13 ✓ “Students perceived ChatGPT as significantly easier to use compared to Iris” |
| E22 | T1 | T2 vs T1 | O10 | full sample |  | ai_vs_ai |  | Table 9 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on More effective than traditional. | p. 13 ✓ “both tools were rated similarly when students compared them to traditional learning methods.” |
| E23 | T1 | T2 vs T1 | O11 | full sample |  | ai_vs_ai |  | Table 9 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Feedback was helpful. | p. 13 ✓ “GPT users rated its feedback as more helpful than IRIS users” |
| E24 | T1 | T2 vs T1 | O12 | full sample |  | ai_vs_ai |  | Table 9 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on AI understood queries. | p. 13 ✓ “GPT users also felt the tool better understood their queries” |
| E25 | T1 | T2 vs T1 | O13 | full sample |  | ai_vs_ai |  | Table 9 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Helped resolve exercise issues. | p. 13 ✓ “and was more effective at helping resolve exercise-related issues” |
| E26 | T1 | T2 vs T1 | O14 | full sample |  | ai_vs_ai |  | Table 9 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Improved concept understanding. | p. 13 ✓ “Additionally, GPT users reported greater perceived improvement in their concept understanding compared to IRIS users” |
| E27 | T1 | T2 vs T1 | O15 | full sample |  | ai_vs_ai |  | Table 9 | In Divide and Conquer programming exercise, ChatGPT group versus Iris group on General helpfulness. | p. 13 ✓ “Perceived general helpfulness for understanding showed no significant difference between the AI tools” |

## b. The exhibits as printed

### Table 1 (p. 8) — Study measures and instruments across experimental timeline. Knowledge Assessment (KA) and Code Comprehension (CC) scores are calculated as the sum of correct answers. Likert-scale measures (IMI, cognitive load subscales, FR) are reported as mean scores across items. All measures were collected via online surveys except EP and duration, which were automatically recorded by the learning management system.

Cells found on the page: 41/41 (table_cells).

| Measure | Items | Scoring | Abbreviation |
|---|---|---|---|
| Baseline (T1) |  |  |  |
| Demographics (gender, age, major) | 3 | Categorical | — |
| Programming experience | 1 | Ordinal (4 levels) | — |
| Knowledge Assessment | 6 | Sum of correct (0–6) | KAT1 |
| Intervention (During exercise) |  |  |  |
| Exercise performance | — | Percentage (0 %–100 %) | EP |
| Exercise duration | — | Minutes | ED |
| Post-intervention (T2) |  |  |  |
| Knowledge Assessment | 6 | Sum of correct (0–6) | KAT2 |
| Code Comprehension | 3 | Sum of correct (0–3) | CC |
| Intrinsic Motivation (Interest & Enjoyment) | 7 | Mean of items (5-point Likert) | IM |
| Intrinsic Cognitive Load (task complexity) | 2 | Mean of items (5-point Likert) | ICL |
| Germane Cognitive Load (learning effort) | 2 | Mean of items (5-point Likert) | GCL |
| Extraneous Cognitive Load (inefficient processing) | 3 | Mean of items (5-point Likert) | ECL |
| Frustration level | 1 | Single item (5-point Likert) | FR |
| AI groups only (T2) |  |  |  |
| Overall experience | 1 | Single item (5-point scale) | — |
| Ease of use | 1 | Single item (5-point Likert) | — |
| Comparison to traditional methods | 1 | Single item (5-point Likert) | — |
| Feedback helpfulness | 1 | Single item (5-point Likert) | — |
| Understanding queries | 1 | Single item (5-point Likert) | — |
| Help with exercises | 1 | Single item (5-point Likert) | — |
| Improved concept understanding | 1 | Single item (5-point Likert) | — |
| General helpfulness | 1 | Single item (5-point Likert) | — |

### Table 2 (p. 10) — Participant exclusions by category (initial 𝑁= 452 ). The table shows the systematic application of data quality filters, ordered by number of exclusions. Timing inconsistencies were the largest category, including violations of logical temporal sequences. The final analytical sample of 275 participants (60.8 % retention) represents those with complete, valid data across all measures. The 39.2 % exclusion rate, while substantial, ensures data integrity for a large-scale field experiment conducted across 35 tutorial sessions with 19 different tutors.

Cells found on the page: 16/16 (table_cells).

| Exclusion reason | Number of participants | Percent (%) |
|---|---|---|
| Timing inconsistencies | 48 | 10.6 |
| Outside study window | 40 | 8.8 |
| Attention checks failed | 26 | 5.7 |
| Chat history presence | 22 | 4.9 |
| Demographic data issues | 20 | 4.4 |
| Implausible or missing exercise duration | 17 | 3.8 |
| Opt-out | 4 | 0.9 |
| Total excluded | 177 | 39.2 |

### Table 3 (p. 11) — Participant characteristics and randomization checks (𝑁 = 275). The table presents demographic distributions and statistical tests confirming successful randomization across experimental groups. Chi-square (C-S) tests for categorical variables and ANOVA (AN) for continuous variables or Kruskal-Wallis (K-W) tests for ordinal variables showed no significant differences between groups (all 𝑝 > . 05), indicating equivalent baseline characteristics. Gender distribution was balanced (approximately 50 % female), programming experience was predominantly at the beginner and intermediate levels, and age averaged 23 years across all conditions.

Cells found on the page: 27/27 (table_cells).

| Characteristic | Test | Statistic | 𝑝-value | GPT (n = 88) | IRIS (n = 91) | NOAI (n = 96) |
|---|---|---|---|---|---|---|
| Gender | C-S | 𝜒2 = 1.37 | .504 |  |  |  |
| Female |  |  |  | 49 (55.7 %) | 44 (48.4 %) | 46 (47.9 %) |
| Male |  |  |  | 39 (44.3 %) | 47 (51.6 %) | 50 (52.1 %) |
| Programming Experience | K-W | 𝜒2 = 0.80 | .669 |  |  |  |
| None |  |  |  | 13 (14.8 %) | 17 (18.7 %) | 17 (17.7 %) |
| Beginner |  |  |  | 41 (46.6 %) | 39 (42.9 %) | 47 (49.0 %) |
| Intermediate |  |  |  | 32 (36.4 %) | 35 (38.5 %) | 32 (33.3 %) |
| Expert |  |  |  | 2 (2.3 %) | 0 (0.0 %) | 0 (0.0 %) |
| Age (years) | AN | 𝐹 = 1.77 | .173 | 22.53 (2.64) | 23.07 (2.92) | 23.29 (2.80) |

*Notes:* C-S = Chi-square test; K-W = Kruskal-Wallis test; AN = Analysis of Variance. Descriptive statistics are count and percentage for categorical variables and mean and standard deviation for continuous variables.

### Table 4 (p. 12) — Primary learning outcomes: ANOVA results and descriptive statistics ( 𝑁 = 275). The table presents one-way ANOVA results for EP and CC, showing significant group differences for EP (𝑝 < . 001, 𝜂2 𝑔 =.179) but not for CC (𝑝 = .136). EP demonstrates the immediate performance advantage of AI assistance, with GPT users achieving 2.4× higher scores than NOAI. The non-significant difference in CC suggests that enhanced EP did not translate to improved CC abilities. W indicates Welch’s ANOVA was used due to heterogeneous variances.

Cells found on the page: 18/18 (table_cells).

| Measure | Test | Test Statistic (𝐹) | Effect Size (𝜂2 𝑔) | 𝑝-value | GPT (n = 88) | IRIS (n = 91) | NOAI (n = 96) |
|---|---|---|---|---|---|---|---|
| Exercise Performance (%) | AN | 29.69 | .179 | < .001 | 71.84 (39.65) | 57.50 (37.36) | 29.85 (36.17) |
| Exercise Duration (min) | W-AN | 1.97 | .022 | .142 | 88.16 (12.22) | 90.93 (8.69) | 91.28 (10.55) |
| Code Comprehension | AN | 2.01 | .015 | .136 | 1.36 (0.91) | 1.43 (0.87) | 1.18 (0.89) |

*Notes:* AN = Analysis of Variance; W-AN = Welch’s ANOVA.

### Table 5 (p. 12) — Post-hoc pairwise comparisons for exercise scores. Tukey HSD test results show that all three groups differed significantly from each other. GPT users outperformed both IRIS (𝑝 = .031) and NOAI (𝑝 < .001) groups, while IRIS users also significantly outperformed the NOAI group (𝑝 < .001). Effect sizes (Cohen’s d) indicate large practical differences, with the GPT vs. NOAI comparison showing the strongest effect (𝑑 = 1.12). These results demonstrate a performance hierarchy: GPT > IRIS > NOAI.

Cells found on the page: 9/9 (table_cells).

| Comparison | Mean difference | Effect size (𝑑) | 𝑝-value |
|---|---|---|---|
| GPT vs. IRIS | 14.339 | 0.38 | .031 |
| GPT vs. NOAI | 41.988 | 1.10 | < .001 |
| IRIS vs. NOAI | 27.649 | 0.76 | < .001 |

*Notes:* All comparisons use the Tukey HSD post-hoc test.

### Table 6 (p. 12) — KAT1 and KAT2 scores: Repeated measures ANOVA results (𝑁 = 275). The analysis reveals a significant main effect of time (𝑝 < . 001, 𝜂2 𝑔 =.042), indicating that learning occurred from T1 to T2 across all conditions. However, neither the group main effect (𝑝 = .311) nor the time × group interaction (𝑝 = .773) reached significance, demonstrating that while all students learned from the exercise, AI assistance did not differentially affect conceptual knowledge gains.

Cells found on the page: 20/20 (table_cells).

| Source | 𝐹 | 𝜂2 𝑔 | 𝑝-value | Time | GPT (n = 88) | IRIS (n = 91) | NOAI (n = 96) |
|---|---|---|---|---|---|---|---|
| Time | 88.23 | .042 | < .001 | T1 | 2.33 (1.82) | 2.18 (1.95) | 1.92 (1.86) |
| Group | 1.17 | .007 | .311 | T2 | 3.16 (1.90) | 2.89 (1.92) | 2.77 (1.98) |
| Group × Time | 0.26 | < .001 | .773 | Gain | 0.83 | 0.71 | 0.85 |

*Notes:* Descriptive statistics are means and standard deviations in parentheses. Gain scores represent the mean difference between T1 and T2.

### Table 7 (p. 13) — Affective measures and cognitive load: ANOVA results and descriptive statistics. FR shows significant reduction in both AI groups. IM reveals a unique advantage for the IRIS group. Cognitive load analysis shows that intrinsic load remains unchanged, while germane and extraneous loads are significantly reduced in both AI groups.

Cells found on the page: 30/30 (table_cells).

| Measure | Test | Test Statistic (𝐹) | Effect size (𝜂2 𝑔) | 𝑝-value | GPT (n = 88) | IRIS (n = 91) | NOAI (n = 96) |
|---|---|---|---|---|---|---|---|
| Affective Factors |  |  |  |  |  |  |  |
| Frustration | W-AN | 23.41 | .054 | < .001 | 3.13 (1.21) | 3.21 (1.18) | 4.09 (1.00) |
| Intrinsic Motivation | AN | 7.54 | .053 | < .001 | 2.64 (0.65) | 2.82 (0.70) | 2.42 (0.74) |
| Cognitive Load |  |  |  |  |  |  |  |
| Intrinsic | AN | 2.55 | .018 | .080 | 3.81 (0.74) | 3.59 (0.84) | 3.81 (0.76) |
| Germane | W-AN | 16.08 | .026 | < .001 | 3.56 (1.12) | 3.83 (0.91) | 4.28 (0.69) |
| Extraneous | AN | 19.24 | .124 | < .001 | 3.13 (0.92) | 3.31 (0.85) | 3.86 (0.74) |

*Notes:* AN = Analysis of Variance; W-AN = Welch’s ANOVA.

### Table 8 (p. 13) — Affective measures and cognitive load: Post-hoc pairwise comparisons. Games-Howell tests were used for variables with heterogeneous variances, while Tukey HSD was used for homogeneous variances. Effect sizes (Cohen’s d) indicate medium to large practical significance for most comparisons, with FR and extraneous load showing the strongest effects.

Cells found on the page: 36/36 (table_cells).

| Measure | Test | Mean difference | Effect size (𝑑) | 𝑝-value |
|---|---|---|---|---|
| FR |  |  |  |  |
| GPT vs. IRIS | G-H | −0.084 | −0.07 | .886 |
| GPT vs. NOAI | G-H | −0.969 | −0.87 | < .001 |
| IRIS vs. NOAI | G-H | −0.885 | −0.81 | < .001 |
| IM |  |  |  |  |
| GPT vs. IRIS | TK | −0.170 | −0.25 | .234 |
| GPT vs. NOAI | TK | 0.225 | 0.32 | .076 |
| IRIS vs. NOAI | TK | 0.395 | 0.55 | < .001 |
| GCL |  |  |  |  |
| GPT vs. IRIS | G-H | −0.267 | −0.26 | .191 |
| GPT vs. NOAI | G-H | −0.719 | −0.77 | < .001 |
| IRIS vs. NOAI | G-H | −0.452 | −0.56 | < .001 |
| ECL |  |  |  |  |
| GPT vs. IRIS | TK | −0.175 | −0.20 | .342 |
| GPT vs. NOAI | TK | −0.729 | −0.87 | < .001 |
| IRIS vs. NOAI | TK | −0.553 | −0.70 | < .001 |

*Notes:* G-H = Games-Howell; TK = Tukey HSD.

### Table 9 (p. 14) — Direct comparison of AI tool experiences between the GPT and IRIS groups (𝑛 = 179). The table presents results from independent samples t-tests comparing user perceptions and experiences with the two AI assistants across multiple dimensions. All measures used 5-point Likert scales (1 = strongly disagree, 5 = strongly agree). Statistical tests employed Welch’s t-test to account for unequal variances. Effect sizes are reported as Cohen’s d, with positive values favoring ChatGPT.

Cells found on the page: 40/40 (table_cells).

| Measure | Statistic (𝑡) | Cohen’s 𝑑 | 𝑝-value | ChatGPT (n = 88) | Iris (n = 91) |
|---|---|---|---|---|---|
| General AI Perceptions |  |  |  |  |  |
| Overall AI experience | −1.90 | −0.29 | .059 | 2.10 (1.04) | 2.40 (1.02) |
| AI was easy to use | 3.00 | 0.45 | .003 | 4.36 (0.82) | 3.97 (0.95) |
| More effective than traditional | 1.47 | 0.22 | .143 | 3.85 (1.15) | 3.60 (1.10) |
| AI Helpfulness & Impact |  |  |  |  |  |
| Feedback was helpful | 2.96 | 0.44 | .004 | 3.98 (0.96) | 3.54 (1.03) |
| AI understood queries | 2.57 | 0.38 | .011 | 3.90 (0.86) | 3.56 (0.90) |
| Helped resolve exercise issues | 4.25 | 0.63 | < .001 | 4.08 (0.83) | 3.49 (1.00) |
| Improved concept understanding | 3.30 | 0.49 | .001 | 3.86 (1.05) | 3.37 (0.93) |
| General helpfulness | 0.94 | 0.14 | .351 | 3.75 (1.14) | 3.60 (0.93) |

*Notes:* All tests are independent samples 𝑡-tests with Welch’s correction for unequal variances.

### Fig 1 (p. 7) — Fig. 1. Overview of the research procedure. The study followed an eight-step process: (1) design experiment, (2) prepare surveys and materials, (3) develop exercise and tutorial, (4) conduct tutor training, (5) run tutorial groups, (6) clean data, (7) analyze data, and (8) document results.

Diagram showing the research procedure without quantitative values for an outcome or arm.

### Fig 2 (p. 10) — Fig. 2. Overview of the experimental procedure within tutorial session groups. Each 90-minute session began with introduction and consent procedures, followed by the pre-survey and knowledge assessment. Students then received their randomized group assignment (ChatGPT, Iris, or No-AI) and completed the concurrent programming exercise. The session concluded with the post-survey containing knowledge assessment, cognitive load measures, and experience ratings. Tutors supervised all sessions to ensure protocol adherence.

Diagram showing the experimental procedure without quantitative values for an outcome or arm.

### Fig 3 (p. 13) — Fig. 3. Learning and performance outcomes across experimental conditions. (1) Knowledge scores over time showing parallel increases from T1 to T2 across all groups, with no differential learning gains despite AI assistance. (2) Code Comprehension scores showing no significant differences between groups the ability to understand the code. (3) Exercise Performance scores (violin plot with embedded boxplot) revealing the dramatic performance advantage of AI-assisted groups, particularly GPT, while IRIS users showed a broad distribution across the possible range of scores.

Box and violin plots without specific printed text numbers estimating values in the figure.

### Fig 4 (p. 14) — Fig. 4. Affective measures across experimental conditions comparing the NOAI, GPT, and IRIS groups. Left panel shows FR levels measured on a 5-point scale, with both AI groups demonstrating significantly lower FR than the NOAI group (𝑝 < . 001). Right panel displays IM scores from the Interest and Enjoyment subscale of the Intrinsic Motivation Inventory, showing a unique motivational advantage for the IRIS group compared to the NOAI group (𝑝 < . 001), while the GPT group showed no significant motivational benefit. Boxplots display median values, interquartile ranges, and individual outliers.

Boxplots without specific printed text numbers estimating values in the figure.

### Fig 5 (p. 14) — Fig. 5. Cognitive load measures across experimental conditions comparing the NOAI, GPT, and IRIS groups. Left panel shows ICL (task complexity), which did not differ significantly between groups (𝑝 = .080). Middle panel displays GCL (learning-oriented effort), with both AI groups showing significantly lower values than the NOAI group (𝑝 < .001). Right panel presents ECL (inefficient processing), with both AI groups significantly reducing values compared to traditional resources (𝑝 < . 001). Boxplots display median values, interquartile ranges, and individual outliers.

Boxplots without specific printed text numbers estimating values in the figure.

### Numbers stated in the text

- p. 2 ✓ “To answer these questions, a three-group randomized controlled trial (RCT) examined N = 275 students enrolled in a CS1 course at the TUM.” — Sample size
- p. 4 ✓ “Peng et al. conducted a randomized controlled trial with 95 professional developers recruited through Upwork, tasking participants with implementing an HTTP server in JavaScript as quickly as possible” — Prior literature sample size
- p. 4 ✓ “Developers using GitHub Copilot completed the task 56 % faster, with modestly higher (though not statistically significant) success rates.” — Prior literature performance increase
- p. 4 ✓ “Gardella et al. examined 17 novice programmers completing HumanEval tasks with and without GitHub Copilot under time pressure” — Prior literature sample size
- p. 4 ✓ “Shihab et al. tasked 10 undergraduate computer science students with brownfield programming—adding features to unfamiliar legacy web applications—with and without GitHub Copilot” — Prior literature sample size
- p. 4 ✓ “Fan et al. examined AI-assisted pair programming’s impact on intrinsic motivation among 234 undergraduate students, comparing AI assistance (GPT-3.5 Turbo, Claude 3 Opus), human pairing, and individual programming” — Prior literature sample size
- p. 4 ✓ “Bastani et al., whose pre-registered randomized controlled trial enrolled nearly 1000 high school mathematics students across four 90-minute sessions, comparing unrestricted GPT-4, scaffolded graduated hints, and textbook-only controls” — Prior literature sample size
- p. 5 ✓ “Liffiton et al. deployed CodeHelp, an LLM-powered assistant with pedagogical guardrails that provide hints without revealing solutions, across a 12-week semester with 52 students in an introductory programming course” — Prior literature sample size
- p. 5 ✓ “Kazemitabaar et al. deployed CodeAid at larger scale, offering five scaffolded features including interactive code explanation and error annotation without direct solutions, across a 12-week C programming course with 700 students” — Prior literature sample size
- p. 7 ✓ “In the semester under study, 571 Master’s and Bachelor’s students actively participated in the course, most of whom had little or no prior experience in object-oriented programming.” — Course enrollment
- p. 7 ✓ “The course awards 12 ECTS credits, corresponding to an expected workload of 360 hours.” — Course credits and workload
- p. 7 ✓ “These workshops are complemented by 35 weekly on-site tutorial group sessions, each accommodating around 20 students.” — Tutorial group sizes
- p. 7 ✓ “19 different tutors facilitated these groups, with most tutors leading two sessions.” — Number of tutors
- p. 7 ✓ “A total of 452 students initially participated in the experiment; after predefined data-quality controls (see Section 5.1), 275 remained for analysis.” — Initial and final sample size
- p. 9 ✓ “The final IM score ranged from 1 to 5, with higher values indicating greater intrinsic motivation and enjoyment in the learning activity.” — Intrinsic motivation score range
- p. 9 ✓ “Internal consistency for this scale reached high levels (Cronbach’s 𝛼 = .862), confirming the reliability of the measure.” — Intrinsic motivation scale reliability
- p. 9 ✓ “The analysis confirmed excellent sampling adequacy (KMO = 0.805) and revealed a two-factor structure with the first component explaining 48.7 percent of variance and the second component explaining 16.5 percent of variance.” — Cognitive load PCA results
- p. 9 ✓ “All items demonstrated meaningful loadings on the first principal component (range: 0.275–0.422), with 𝐺𝐶𝐿 and 𝐸𝐶𝐿 items showing the strongest contributions.” — Principal component item loadings
- p. 9 ✓ “The full 7-item scale achieved excellent internal consistency (Cronbach’s 𝛼 = 0.82).” — Cognitive load full scale reliability
- p. 9 ✓ “𝐼𝐶𝐿 was calculated as the average of items 1–2, 𝐺𝐶𝐿 as the average of items 3–4, and 𝐸𝐶𝐿 as the average of items 5–7 (Cronbach’s 𝛼 = 0.737 for the 3-item 𝐸𝐶𝐿 subscale).” — Extraneous cognitive load reliability
- p. 10 ✓ “These quality control measures resulted in the exclusion of 177 participants (39.2 % of initial sample), yielding a final sample of 275 students with complete and valid data.” — Excluded participants and final sample size
- p. 12 ✓ “Regarding attrition patterns, the final sample distribution shows balanced retention across experimental conditions: GPT (n = 88 of 154, 57.1 %), IRIS (n = 91 of 150, 60.7 %), and NOAI (n = 96 of 148, 64.9 %).” — Group-specific retention rates
- p. 15 ✓ “Both AI-assisted groups (IRIS and GPT) achieved substantially higher exercise performance than the NOAI group, with GPT users reaching 71.84 % compared to 29.85 % for NOAI users, yet this performance advantage did not translate into superior learning.” — Exercise performance difference
- p. 18 ✓ “The high attrition rate (39.2 % of enrolled participants) may have introduced systematic selection bias, as students who completed the study following all the rules may differ meaningfully from those who withdrew or were excluded due to attention check failures or timing issues.” — Attrition rate and bias
- p. 18 ✓ “The findings demonstrate that generative AI tools can improve exercise performance—with the ChatGPT Group achieving scores 2.4 times higher than the No-AI control group—while showing no significant differences in conceptual understanding.” — Performance multiplier

## c. The estimates mapped to the estimands

### E1 — In Divide and Conquer programming exercise, Iris group versus No-AI control group on Exercise Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 5, col Mean difference, row IRIS vs. NOAI | Tukey HSD post-hoc test | 96 | 29.85 | 36.17 | 91 | 57.5 | 37.36 |  | 27.649 | 27.649 | mean_difference | percentage_points |  |  | 0.001 | < .001 |  |  | p. 12 ✓ “IRIS vs. NOAI 27.649 0.76 < .001” |  |
| E1_2 | supporting | Table 5, col Effect size (𝑑), row IRIS vs. NOAI | Cohen's d from post-hoc test | 96 | 29.85 | 36.17 | 91 | 57.5 | 37.36 |  | 0.76 | 0.76 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 12 ✓ “IRIS vs. NOAI 27.649 0.76 < .001” |  |

*Why E1_1 is the main estimate:* Main table providing pairwise mean difference.

### E2 — In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Exercise Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 5, col Mean difference, row GPT vs. NOAI | Tukey HSD post-hoc test | 96 | 29.85 | 36.17 | 88 | 71.84 | 39.65 |  | 41.988 | 41.988 | mean_difference | percentage_points |  |  | 0.001 | < .001 |  |  | p. 12 ✓ “GPT vs. NOAI 41.988 1.10 < .001” | p. 15 ✓ “Both AI-assisted groups (IRIS and GPT) achieved substantially higher exercise performance than the NOAI group, with GPT users reaching 71.84 % compared to 29.85 % for NOAI users...” |
| E2_2 | supporting | Table 5, col Effect size (𝑑), row GPT vs. NOAI | Cohen's d from post-hoc test | 96 | 29.85 | 36.17 | 88 | 71.84 | 39.65 |  | 1.10 | 1.1 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 12 ✓ “GPT vs. NOAI 41.988 1.10 < .001” |  |
| E2_3 | robustness | text | Ratio of means | 96 | 29.85 | 36.17 | 88 | 71.84 | 39.65 |  | 2.4 | 2.4 | ratio | ratio |  |  |  |  |  |  | p. 18 ✓ “The findings demonstrate that generative AI tools can improve exercise performance—with the ChatGPT Group achieving scores 2.4 times higher than the No-AI control group...” |  |

*Why E2_1 is the main estimate:* Main table providing pairwise mean difference.

### E3 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Exercise Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 5, col Mean difference, row GPT vs. IRIS | Tukey HSD post-hoc test | 91 | 57.5 | 37.36 | 88 | 71.84 | 39.65 |  | 14.339 | 14.339 | mean_difference | percentage_points |  |  | 0.031 | .031 |  |  | p. 12 ✓ “GPT vs. IRIS 14.339 0.38 .031” |  |
| E3_2 | supporting | Table 5, col Effect size (𝑑), row GPT vs. IRIS | Cohen's d from post-hoc test | 91 | 57.5 | 37.36 | 88 | 71.84 | 39.65 |  | 0.38 | 0.38 | standardized_difference | SDs |  |  | 0.031 | .031 |  |  | p. 12 ✓ “GPT vs. IRIS 14.339 0.38 .031” |  |

*Why E3_1 is the main estimate:* Main table providing pairwise mean difference.

### E4 — In Divide and Conquer programming exercise, Iris group versus No-AI control group on Exercise Duration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 4, col IRIS (n = 91), row Exercise Duration (min) | Welch's ANOVA descriptives | 96 | 91.28 | 10.55 | 91 | 90.93 | 8.69 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Exercise Duration (min) W-AN 1.97 .022 .142 88.16 (12.22) 90.93 (8.69) 91.28 (10.55)” |  |

*Why E4_1 is the main estimate:* Main text table reporting means without a pairwise effect size.

### E5 — In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Exercise Duration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 4, col GPT (n = 88), row Exercise Duration (min) | Welch's ANOVA descriptives | 96 | 91.28 | 10.55 | 88 | 88.16 | 12.22 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Exercise Duration (min) W-AN 1.97 .022 .142 88.16 (12.22) 90.93 (8.69) 91.28 (10.55)” |  |

*Why E5_1 is the main estimate:* Main text table reporting means without a pairwise effect size.

### E6 — In Divide and Conquer programming exercise, Iris group versus No-AI control group on Frustration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 8, panel FR, col Mean difference, row IRIS vs. NOAI | Games-Howell post-hoc test | 96 | 4.09 | 1.0 | 91 | 3.21 | 1.18 |  | −0.885 | -0.885 | mean_difference | points |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “IRIS vs. NOAI G-H −0.885 −0.81 < .001” |  |
| E6_2 | supporting | Table 8, panel FR, col Effect size (𝑑), row IRIS vs. NOAI | Cohen's d from post-hoc test | 96 | 4.09 | 1.0 | 91 | 3.21 | 1.18 |  | −0.81 | -0.81 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “IRIS vs. NOAI G-H −0.885 −0.81 < .001” |  |

*Why E6_1 is the main estimate:* Main table providing pairwise mean difference.

### E7 — In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Frustration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 8, panel FR, col Mean difference, row GPT vs. NOAI | Games-Howell post-hoc test | 96 | 4.09 | 1.0 | 88 | 3.13 | 1.21 |  | −0.969 | -0.969 | mean_difference | points |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “GPT vs. NOAI G-H −0.969 −0.87 < .001” |  |
| E7_2 | supporting | Table 8, panel FR, col Effect size (𝑑), row GPT vs. NOAI | Cohen's d from post-hoc test | 96 | 4.09 | 1.0 | 88 | 3.13 | 1.21 |  | −0.87 | -0.87 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “GPT vs. NOAI G-H −0.969 −0.87 < .001” |  |

*Why E7_1 is the main estimate:* Main table providing pairwise mean difference.

### E8 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Frustration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 8, panel FR, col Mean difference, row GPT vs. IRIS | Games-Howell post-hoc test | 91 | 3.21 | 1.18 | 88 | 3.13 | 1.21 |  | −0.084 | -0.084 | mean_difference | points |  |  | 0.886 | .886 |  |  | p. 13 ✓ “GPT vs. IRIS G-H −0.084 −0.07 .886” |  |
| E8_2 | supporting | Table 8, panel FR, col Effect size (𝑑), row GPT vs. IRIS | Cohen's d from post-hoc test | 91 | 3.21 | 1.18 | 88 | 3.13 | 1.21 |  | −0.07 | -0.07 | standardized_difference | SDs |  |  | 0.886 | .886 |  |  | p. 13 ✓ “GPT vs. IRIS G-H −0.084 −0.07 .886” |  |

*Why E8_1 is the main estimate:* Main table providing pairwise mean difference.

### E9 — In Divide and Conquer programming exercise, Iris group versus No-AI control group on Intrinsic Motivation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 8, panel IM, col Mean difference, row IRIS vs. NOAI | Tukey HSD post-hoc test | 96 | 2.42 | 0.74 | 91 | 2.82 | 0.7 |  | 0.395 | 0.395 | mean_difference | points |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “IRIS vs. NOAI TK 0.395 0.55 < .001” |  |
| E9_2 | supporting | Table 8, panel IM, col Effect size (𝑑), row IRIS vs. NOAI | Cohen's d from post-hoc test | 96 | 2.42 | 0.74 | 91 | 2.82 | 0.7 |  | 0.55 | 0.55 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “IRIS vs. NOAI TK 0.395 0.55 < .001” |  |

*Why E9_1 is the main estimate:* Main table providing pairwise mean difference.

### E10 — In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Intrinsic Motivation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 8, panel IM, col Mean difference, row GPT vs. NOAI | Tukey HSD post-hoc test | 96 | 2.42 | 0.74 | 88 | 2.64 | 0.65 |  | 0.225 | 0.225 | mean_difference | points |  |  | 0.076 | .076 |  |  | p. 13 ✓ “GPT vs. NOAI TK 0.225 0.32 .076” |  |
| E10_2 | supporting | Table 8, panel IM, col Effect size (𝑑), row GPT vs. NOAI | Cohen's d from post-hoc test | 96 | 2.42 | 0.74 | 88 | 2.64 | 0.65 |  | 0.32 | 0.32 | standardized_difference | SDs |  |  | 0.076 | .076 |  |  | p. 13 ✓ “GPT vs. NOAI TK 0.225 0.32 .076” |  |

*Why E10_1 is the main estimate:* Main table providing pairwise mean difference.

### E11 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Intrinsic Motivation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 8, panel IM, col Mean difference, row GPT vs. IRIS | Tukey HSD post-hoc test | 91 | 2.82 | 0.7 | 88 | 2.64 | 0.65 |  | −0.170 | -0.17 | mean_difference | points |  |  | 0.234 | .234 |  |  | p. 13 ✓ “GPT vs. IRIS TK −0.170 −0.25 .234” |  |
| E11_2 | supporting | Table 8, panel IM, col Effect size (𝑑), row GPT vs. IRIS | Cohen's d from post-hoc test | 91 | 2.82 | 0.7 | 88 | 2.64 | 0.65 |  | −0.25 | -0.25 | standardized_difference | SDs |  |  | 0.234 | .234 |  |  | p. 13 ✓ “GPT vs. IRIS TK −0.170 −0.25 .234” |  |

*Why E11_1 is the main estimate:* Main table providing pairwise mean difference.

### E12 — In Divide and Conquer programming exercise, Iris group versus No-AI control group on Intrinsic Cognitive Load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 7, panel Cognitive Load, col IRIS (n = 91), row Intrinsic | ANOVA descriptives | 96 | 3.81 | 0.76 | 91 | 3.59 | 0.84 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Intrinsic AN 2.55 .018 .080 3.81 (0.74) 3.59 (0.84) 3.81 (0.76)” |  |

*Why E12_1 is the main estimate:* Main text table reporting means without a pairwise effect size.

### E13 — In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Intrinsic Cognitive Load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 7, panel Cognitive Load, col GPT (n = 88), row Intrinsic | ANOVA descriptives | 96 | 3.81 | 0.76 | 88 | 3.81 | 0.74 |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Intrinsic AN 2.55 .018 .080 3.81 (0.74) 3.59 (0.84) 3.81 (0.76)” |  |

*Why E13_1 is the main estimate:* Main text table reporting means without a pairwise effect size.

### E14 — In Divide and Conquer programming exercise, Iris group versus No-AI control group on Germane Cognitive Load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 8, panel GCL, col Mean difference, row IRIS vs. NOAI | Games-Howell post-hoc test | 96 | 4.28 | 0.69 | 91 | 3.83 | 0.91 |  | −0.452 | -0.452 | mean_difference | points |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “IRIS vs. NOAI G-H −0.452 −0.56 < .001” |  |
| E14_2 | supporting | Table 8, panel GCL, col Effect size (𝑑), row IRIS vs. NOAI | Cohen's d from post-hoc test | 96 | 4.28 | 0.69 | 91 | 3.83 | 0.91 |  | −0.56 | -0.56 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “IRIS vs. NOAI G-H −0.452 −0.56 < .001” |  |

*Why E14_1 is the main estimate:* Main table providing pairwise mean difference.

### E15 — In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Germane Cognitive Load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 8, panel GCL, col Mean difference, row GPT vs. NOAI | Games-Howell post-hoc test | 96 | 4.28 | 0.69 | 88 | 3.56 | 1.12 |  | −0.719 | -0.719 | mean_difference | points |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “GPT vs. NOAI G-H −0.719 −0.77 < .001” |  |
| E15_2 | supporting | Table 8, panel GCL, col Effect size (𝑑), row GPT vs. NOAI | Cohen's d from post-hoc test | 96 | 4.28 | 0.69 | 88 | 3.56 | 1.12 |  | −0.77 | -0.77 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “GPT vs. NOAI G-H −0.719 −0.77 < .001” |  |

*Why E15_1 is the main estimate:* Main table providing pairwise mean difference.

### E16 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Germane Cognitive Load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 8, panel GCL, col Mean difference, row GPT vs. IRIS | Games-Howell post-hoc test | 91 | 3.83 | 0.91 | 88 | 3.56 | 1.12 |  | −0.267 | -0.267 | mean_difference | points |  |  | 0.191 | .191 |  |  | p. 13 ✓ “GPT vs. IRIS G-H −0.267 −0.26 .191” |  |
| E16_2 | supporting | Table 8, panel GCL, col Effect size (𝑑), row GPT vs. IRIS | Cohen's d from post-hoc test | 91 | 3.83 | 0.91 | 88 | 3.56 | 1.12 |  | −0.26 | -0.26 | standardized_difference | SDs |  |  | 0.191 | .191 |  |  | p. 13 ✓ “GPT vs. IRIS G-H −0.267 −0.26 .191” |  |

*Why E16_1 is the main estimate:* Main table providing pairwise mean difference.

### E17 — In Divide and Conquer programming exercise, Iris group versus No-AI control group on Extraneous Cognitive Load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 8, panel ECL, col Mean difference, row IRIS vs. NOAI | Tukey HSD post-hoc test | 96 | 3.86 | 0.74 | 91 | 3.31 | 0.85 |  | −0.553 | -0.553 | mean_difference | points |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “IRIS vs. NOAI TK −0.553 −0.70 < .001” |  |
| E17_2 | supporting | Table 8, panel ECL, col Effect size (𝑑), row IRIS vs. NOAI | Cohen's d from post-hoc test | 96 | 3.86 | 0.74 | 91 | 3.31 | 0.85 |  | −0.70 | -0.7 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “IRIS vs. NOAI TK −0.553 −0.70 < .001” |  |

*Why E17_1 is the main estimate:* Main table providing pairwise mean difference.

### E18 — In Divide and Conquer programming exercise, ChatGPT group versus No-AI control group on Extraneous Cognitive Load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 8, panel ECL, col Mean difference, row GPT vs. NOAI | Tukey HSD post-hoc test | 96 | 3.86 | 0.74 | 88 | 3.13 | 0.92 |  | −0.729 | -0.729 | mean_difference | points |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “GPT vs. NOAI TK −0.729 −0.87 < .001” |  |
| E18_2 | supporting | Table 8, panel ECL, col Effect size (𝑑), row GPT vs. NOAI | Cohen's d from post-hoc test | 96 | 3.86 | 0.74 | 88 | 3.13 | 0.92 |  | −0.87 | -0.87 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 13 ✓ “GPT vs. NOAI TK −0.729 −0.87 < .001” |  |

*Why E18_1 is the main estimate:* Main table providing pairwise mean difference.

### E19 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Extraneous Cognitive Load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table 8, panel ECL, col Mean difference, row GPT vs. IRIS | Tukey HSD post-hoc test | 91 | 3.31 | 0.85 | 88 | 3.13 | 0.92 |  | −0.175 | -0.175 | mean_difference | points |  |  | 0.342 | .342 |  |  | p. 13 ✓ “GPT vs. IRIS TK −0.175 −0.20 .342” |  |
| E19_2 | supporting | Table 8, panel ECL, col Effect size (𝑑), row GPT vs. IRIS | Cohen's d from post-hoc test | 91 | 3.31 | 0.85 | 88 | 3.13 | 0.92 |  | −0.20 | -0.2 | standardized_difference | SDs |  |  | 0.342 | .342 |  |  | p. 13 ✓ “GPT vs. IRIS TK −0.175 −0.20 .342” |  |

*Why E19_1 is the main estimate:* Main table providing pairwise mean difference.

### E20 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Overall AI experience.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 9, panel General AI Perceptions, col Cohen’s 𝑑, row Overall AI experience | Welch's t-test | 91 | 2.4 | 1.02 | 88 | 2.1 | 1.04 |  | −0.29 | -0.29 | standardized_difference | SDs |  |  | 0.059 | .059 | −1.90 |  | p. 14 ✓ “Overall AI experience −1.90 −0.29 .059 2.10 (1.04) 2.40 (1.02)” |  |

*Why E20_1 is the main estimate:* Main table reporting standardized difference.

### E21 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Ease of use.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table 9, panel General AI Perceptions, col Cohen’s 𝑑, row AI was easy to use | Welch's t-test | 91 | 3.97 | 0.95 | 88 | 4.36 | 0.82 |  | 0.45 | 0.45 | standardized_difference | SDs |  |  | 0.003 | .003 | 3.00 |  | p. 14 ✓ “AI was easy to use 3.00 0.45 .003 4.36 (0.82) 3.97 (0.95)” |  |

*Why E21_1 is the main estimate:* Main table reporting standardized difference.

### E22 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on More effective than traditional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table 9, panel General AI Perceptions, col Cohen’s 𝑑, row More effective than traditional | Welch's t-test | 91 | 3.6 | 1.1 | 88 | 3.85 | 1.15 |  | 0.22 | 0.22 | standardized_difference | SDs |  |  | 0.143 | .143 | 1.47 |  | p. 14 ✓ “More effective than traditional 1.47 0.22 .143 3.85 (1.15) 3.60 (1.10)” |  |

*Why E22_1 is the main estimate:* Main table reporting standardized difference.

### E23 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Feedback was helpful.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row Feedback was helpful | Welch's t-test | 91 | 3.54 | 1.03 | 88 | 3.98 | 0.96 |  | 0.44 | 0.44 | standardized_difference | SDs |  |  | 0.004 | .004 | 2.96 |  | p. 14 ✓ “Feedback was helpful 2.96 0.44 .004 3.98 (0.96) 3.54 (1.03)” |  |

*Why E23_1 is the main estimate:* Main table reporting standardized difference.

### E24 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on AI understood queries.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row AI understood queries | Welch's t-test | 91 | 3.56 | 0.9 | 88 | 3.9 | 0.86 |  | 0.38 | 0.38 | standardized_difference | SDs |  |  | 0.011 | .011 | 2.57 |  | p. 14 ✓ “AI understood queries 2.57 0.38 .011 3.90 (0.86) 3.56 (0.90)” |  |

*Why E24_1 is the main estimate:* Main table reporting standardized difference.

### E25 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Helped resolve exercise issues.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row Helped resolve exercise issues | Welch's t-test | 91 | 3.49 | 1.0 | 88 | 4.08 | 0.83 |  | 0.63 | 0.63 | standardized_difference | SDs |  |  | 0.001 | < .001 | 4.25 |  | p. 14 ✓ “Helped resolve exercise issues 4.25 0.63 < .001 4.08 (0.83) 3.49 (1.00)” |  |

*Why E25_1 is the main estimate:* Main table reporting standardized difference.

### E26 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on Improved concept understanding.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row Improved concept understanding | Welch's t-test | 91 | 3.37 | 0.93 | 88 | 3.86 | 1.05 |  | 0.49 | 0.49 | standardized_difference | SDs |  |  | 0.001 | .001 | 3.30 |  | p. 14 ✓ “Improved concept understanding 3.30 0.49 .001 3.86 (1.05) 3.37 (0.93)” |  |

*Why E26_1 is the main estimate:* Main table reporting standardized difference.

### E27 — In Divide and Conquer programming exercise, ChatGPT group versus Iris group on General helpfulness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row General helpfulness | Welch's t-test | 91 | 3.6 | 0.93 | 88 | 3.75 | 1.14 |  | 0.14 | 0.14 | standardized_difference | SDs |  |  | 0.351 | .351 | 0.94 |  | p. 14 ✓ “General helpfulness 0.94 0.14 .351 3.75 (1.14) 3.60 (0.93)” |  |

*Why E27_1 is the main estimate:* Main table reporting standardized difference.

### Effect estimates in the exhibits that belong to no estimand

- Table 4, row Code Comprehension: Effect on Code Comprehension
- Table 6, rows T1, T2, Gain: Effect on Knowledge Assessment scores

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 7 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["experimental_data"] (p. 10 ✗) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 275 (p. 10 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 9 ✓) |
| focus_topic | "other" [proposed: learning] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The experiment examines the dissociation between task performance and learning outcomes in students using AI assistants for a programming task." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Divide and Conquer programming exercise" |
| task_label | "programming" (p. 7 ✓) |
| soc_major_group | "15" (p. 7 ✓) |
| task_structure | "closed" (p. 8 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Participants had 90 minutes to complete the programming exercise using Java's concurrency primitives." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "students enrolled in a CS1 course at the TUM" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Germany"] (p. 1 ✓) |
| n_arm | 96 (p. 11 ✓) |
| arm_description | "traditional web resources" (p. 6 ✓) |
| arm_notes | "Baseline control group with access to traditional web resources." |
| ai_model | null |
| ai_role | "none" (p. 7 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Iris group" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "students enrolled in a CS1 course at the TUM" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Germany"] (p. 1 ✓) |
| n_arm | 91 (p. 11 ✓) |
| arm_description | "scaffolded AI support" (p. 6 ✓) |
| arm_notes | "Received scaffolded AI support through Iris." |
| ai_model | "OpenAI’s GPT-4.0" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "not_stated" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT group" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "students enrolled in a CS1 course at the TUM" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Germany"] (p. 1 ✓) |
| n_arm | 88 (p. 11 ✓) |
| arm_description | "unrestricted AI assistance" (p. 6 ✓) |
| arm_notes | "Received unrestricted AI assistance." |
| ai_model | "OpenAI’s GPT-4.0" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "not_stated" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 63 result row(s) (20 reference-arm rows, 47 marked main). Quotes found: 158/159.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Exercise Performance | full sample |  | reference | ✓ | 96 | 29.85 | 36.17 |  |  |  | Table 5, col Mean difference, row IRIS vs. NOAI |
| T1 | T1 | C | Exercise Performance | full sample |  | main | ✓ | 91 | 57.5 | 37.36 | 27.649 |  | < .001 | Table 5, col Mean difference, row IRIS vs. NOAI |
| T1 | T1 | C | Exercise Performance | full sample |  | supporting |  | 91 | 57.5 | 37.36 | 0.76 |  | < .001 | Table 5, col Effect size (𝑑), row IRIS vs. NOAI |
| T1 | T2 | C | Exercise Performance | full sample |  | main | ✓ | 88 | 71.84 | 39.65 | 41.988 |  | < .001 | Table 5, col Mean difference, row GPT vs. NOAI |
| T1 | T2 | C | Exercise Performance | full sample |  | supporting |  | 88 | 71.84 | 39.65 | 1.10 |  | < .001 | Table 5, col Effect size (𝑑), row GPT vs. NOAI |
| T1 | T2 | C | Exercise Performance | full sample |  | robustness |  | 88 | 71.84 | 39.65 | 2.4 |  |  | text |
| T1 | T1 |  | Exercise Performance | full sample |  | reference | ✓ | 91 | 57.5 | 37.36 |  |  |  | Table 5, col Mean difference, row GPT vs. IRIS |
| T1 | T2 | T1 | Exercise Performance | full sample |  | main | ✓ | 88 | 71.84 | 39.65 | 14.339 |  | 0.031 | Table 5, col Mean difference, row GPT vs. IRIS |
| T1 | T2 | T1 | Exercise Performance | full sample |  | supporting |  | 88 | 71.84 | 39.65 | 0.38 |  | 0.031 | Table 5, col Effect size (𝑑), row GPT vs. IRIS |
| T1 | C |  | Exercise Duration | full sample |  | reference | ✓ | 96 | 91.28 | 10.55 |  |  |  | Table 4, col IRIS (n = 91), row Exercise Duration (min) |
| T1 | T1 | C | Exercise Duration | full sample |  | main | ✓ | 91 | 90.93 | 8.69 |  |  |  | Table 4, col IRIS (n = 91), row Exercise Duration (min) |
| T1 | T2 | C | Exercise Duration | full sample |  | main | ✓ | 88 | 88.16 | 12.22 |  |  |  | Table 4, col GPT (n = 88), row Exercise Duration (min) |
| T1 | C |  | Frustration | full sample |  | reference | ✓ | 96 | 4.09 | 1.0 |  |  |  | Table 8, panel FR, col Mean difference, row IRIS vs. NOAI |
| T1 | T1 | C | Frustration | full sample |  | main | ✓ | 91 | 3.21 | 1.18 | −0.885 |  | < .001 | Table 8, panel FR, col Mean difference, row IRIS vs. NOAI |
| T1 | T1 | C | Frustration | full sample |  | supporting |  | 91 | 3.21 | 1.18 | −0.81 |  | < .001 | Table 8, panel FR, col Effect size (𝑑), row IRIS vs. NOAI |
| T1 | T2 | C | Frustration | full sample |  | main | ✓ | 88 | 3.13 | 1.21 | −0.969 |  | < .001 | Table 8, panel FR, col Mean difference, row GPT vs. NOAI |
| T1 | T2 | C | Frustration | full sample |  | supporting |  | 88 | 3.13 | 1.21 | −0.87 |  | < .001 | Table 8, panel FR, col Effect size (𝑑), row GPT vs. NOAI |
| T1 | T1 |  | Frustration | full sample |  | reference | ✓ | 91 | 3.21 | 1.18 |  |  |  | Table 8, panel FR, col Mean difference, row GPT vs. IRIS |
| T1 | T2 | T1 | Frustration | full sample |  | main | ✓ | 88 | 3.13 | 1.21 | −0.084 |  | 0.886 | Table 8, panel FR, col Mean difference, row GPT vs. IRIS |
| T1 | T2 | T1 | Frustration | full sample |  | supporting |  | 88 | 3.13 | 1.21 | −0.07 |  | 0.886 | Table 8, panel FR, col Effect size (𝑑), row GPT vs. IRIS |
| T1 | C |  | Intrinsic Motivation | full sample |  | reference | ✓ | 96 | 2.42 | 0.74 |  |  |  | Table 8, panel IM, col Mean difference, row IRIS vs. NOAI |
| T1 | T1 | C | Intrinsic Motivation | full sample |  | main | ✓ | 91 | 2.82 | 0.7 | 0.395 |  | < .001 | Table 8, panel IM, col Mean difference, row IRIS vs. NOAI |
| T1 | T1 | C | Intrinsic Motivation | full sample |  | supporting |  | 91 | 2.82 | 0.7 | 0.55 |  | < .001 | Table 8, panel IM, col Effect size (𝑑), row IRIS vs. NOAI |
| T1 | T2 | C | Intrinsic Motivation | full sample |  | main | ✓ | 88 | 2.64 | 0.65 | 0.225 |  | 0.076 | Table 8, panel IM, col Mean difference, row GPT vs. NOAI |
| T1 | T2 | C | Intrinsic Motivation | full sample |  | supporting |  | 88 | 2.64 | 0.65 | 0.32 |  | 0.076 | Table 8, panel IM, col Effect size (𝑑), row GPT vs. NOAI |
| T1 | T1 |  | Intrinsic Motivation | full sample |  | reference | ✓ | 91 | 2.82 | 0.7 |  |  |  | Table 8, panel IM, col Mean difference, row GPT vs. IRIS |
| T1 | T2 | T1 | Intrinsic Motivation | full sample |  | main | ✓ | 88 | 2.64 | 0.65 | −0.170 |  | 0.234 | Table 8, panel IM, col Mean difference, row GPT vs. IRIS |
| T1 | T2 | T1 | Intrinsic Motivation | full sample |  | supporting |  | 88 | 2.64 | 0.65 | −0.25 |  | 0.234 | Table 8, panel IM, col Effect size (𝑑), row GPT vs. IRIS |
| T1 | C |  | Intrinsic Cognitive Load | full sample |  | reference | ✓ | 96 | 3.81 | 0.76 |  |  |  | Table 7, panel Cognitive Load, col IRIS (n = 91), row Intrinsic |
| T1 | T1 | C | Intrinsic Cognitive Load | full sample |  | main | ✓ | 91 | 3.59 | 0.84 |  |  |  | Table 7, panel Cognitive Load, col IRIS (n = 91), row Intrinsic |
| T1 | T2 | C | Intrinsic Cognitive Load | full sample |  | main | ✓ | 88 | 3.81 | 0.74 |  |  |  | Table 7, panel Cognitive Load, col GPT (n = 88), row Intrinsic |
| T1 | C |  | Germane Cognitive Load | full sample |  | reference | ✓ | 96 | 4.28 | 0.69 |  |  |  | Table 8, panel GCL, col Mean difference, row IRIS vs. NOAI |
| T1 | T1 | C | Germane Cognitive Load | full sample |  | main | ✓ | 91 | 3.83 | 0.91 | −0.452 |  | < .001 | Table 8, panel GCL, col Mean difference, row IRIS vs. NOAI |
| T1 | T1 | C | Germane Cognitive Load | full sample |  | supporting |  | 91 | 3.83 | 0.91 | −0.56 |  | < .001 | Table 8, panel GCL, col Effect size (𝑑), row IRIS vs. NOAI |
| T1 | T2 | C | Germane Cognitive Load | full sample |  | main | ✓ | 88 | 3.56 | 1.12 | −0.719 |  | < .001 | Table 8, panel GCL, col Mean difference, row GPT vs. NOAI |
| T1 | T2 | C | Germane Cognitive Load | full sample |  | supporting |  | 88 | 3.56 | 1.12 | −0.77 |  | < .001 | Table 8, panel GCL, col Effect size (𝑑), row GPT vs. NOAI |
| T1 | T1 |  | Germane Cognitive Load | full sample |  | reference | ✓ | 91 | 3.83 | 0.91 |  |  |  | Table 8, panel GCL, col Mean difference, row GPT vs. IRIS |
| T1 | T2 | T1 | Germane Cognitive Load | full sample |  | main | ✓ | 88 | 3.56 | 1.12 | −0.267 |  | 0.191 | Table 8, panel GCL, col Mean difference, row GPT vs. IRIS |
| T1 | T2 | T1 | Germane Cognitive Load | full sample |  | supporting |  | 88 | 3.56 | 1.12 | −0.26 |  | 0.191 | Table 8, panel GCL, col Effect size (𝑑), row GPT vs. IRIS |
| T1 | C |  | Extraneous Cognitive Load | full sample |  | reference | ✓ | 96 | 3.86 | 0.74 |  |  |  | Table 8, panel ECL, col Mean difference, row IRIS vs. NOAI |
| T1 | T1 | C | Extraneous Cognitive Load | full sample |  | main | ✓ | 91 | 3.31 | 0.85 | −0.553 |  | < .001 | Table 8, panel ECL, col Mean difference, row IRIS vs. NOAI |
| T1 | T1 | C | Extraneous Cognitive Load | full sample |  | supporting |  | 91 | 3.31 | 0.85 | −0.70 |  | < .001 | Table 8, panel ECL, col Effect size (𝑑), row IRIS vs. NOAI |
| T1 | T2 | C | Extraneous Cognitive Load | full sample |  | main | ✓ | 88 | 3.13 | 0.92 | −0.729 |  | < .001 | Table 8, panel ECL, col Mean difference, row GPT vs. NOAI |
| T1 | T2 | C | Extraneous Cognitive Load | full sample |  | supporting |  | 88 | 3.13 | 0.92 | −0.87 |  | < .001 | Table 8, panel ECL, col Effect size (𝑑), row GPT vs. NOAI |
| T1 | T1 |  | Extraneous Cognitive Load | full sample |  | reference | ✓ | 91 | 3.31 | 0.85 |  |  |  | Table 8, panel ECL, col Mean difference, row GPT vs. IRIS |
| T1 | T2 | T1 | Extraneous Cognitive Load | full sample |  | main | ✓ | 88 | 3.13 | 0.92 | −0.175 |  | 0.342 | Table 8, panel ECL, col Mean difference, row GPT vs. IRIS |
| T1 | T2 | T1 | Extraneous Cognitive Load | full sample |  | supporting |  | 88 | 3.13 | 0.92 | −0.20 |  | 0.342 | Table 8, panel ECL, col Effect size (𝑑), row GPT vs. IRIS |
| T1 | T1 |  | Overall AI experience | full sample |  | reference | ✓ | 91 | 2.4 | 1.02 |  |  |  | Table 9, panel General AI Perceptions, col Cohen’s 𝑑, row Overall AI experience |
| T1 | T2 | T1 | Overall AI experience | full sample |  | main | ✓ | 88 | 2.1 | 1.04 | −0.29 |  | 0.059 | Table 9, panel General AI Perceptions, col Cohen’s 𝑑, row Overall AI experience |
| T1 | T1 |  | Ease of use | full sample |  | reference | ✓ | 91 | 3.97 | 0.95 |  |  |  | Table 9, panel General AI Perceptions, col Cohen’s 𝑑, row AI was easy to use |
| T1 | T2 | T1 | Ease of use | full sample |  | main | ✓ | 88 | 4.36 | 0.82 | 0.45 |  | 0.003 | Table 9, panel General AI Perceptions, col Cohen’s 𝑑, row AI was easy to use |
| T1 | T1 |  | More effective than traditional | full sample |  | reference | ✓ | 91 | 3.6 | 1.1 |  |  |  | Table 9, panel General AI Perceptions, col Cohen’s 𝑑, row More effective than traditional |
| T1 | T2 | T1 | More effective than traditional | full sample |  | main | ✓ | 88 | 3.85 | 1.15 | 0.22 |  | 0.143 | Table 9, panel General AI Perceptions, col Cohen’s 𝑑, row More effective than traditional |
| T1 | T1 |  | Feedback was helpful | full sample |  | reference | ✓ | 91 | 3.54 | 1.03 |  |  |  | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row Feedback was helpful |
| T1 | T2 | T1 | Feedback was helpful | full sample |  | main | ✓ | 88 | 3.98 | 0.96 | 0.44 |  | 0.004 | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row Feedback was helpful |
| T1 | T1 |  | AI understood queries | full sample |  | reference | ✓ | 91 | 3.56 | 0.9 |  |  |  | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row AI understood queries |
| T1 | T2 | T1 | AI understood queries | full sample |  | main | ✓ | 88 | 3.9 | 0.86 | 0.38 |  | 0.011 | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row AI understood queries |
| T1 | T1 |  | Helped resolve exercise issues | full sample |  | reference | ✓ | 91 | 3.49 | 1.0 |  |  |  | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row Helped resolve exercise issues |
| T1 | T2 | T1 | Helped resolve exercise issues | full sample |  | main | ✓ | 88 | 4.08 | 0.83 | 0.63 |  | < .001 | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row Helped resolve exercise issues |
| T1 | T1 |  | Improved concept understanding | full sample |  | reference | ✓ | 91 | 3.37 | 0.93 |  |  |  | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row Improved concept understanding |
| T1 | T2 | T1 | Improved concept understanding | full sample |  | main | ✓ | 88 | 3.86 | 1.05 | 0.49 |  | 0.001 | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row Improved concept understanding |
| T1 | T1 |  | General helpfulness | full sample |  | reference | ✓ | 91 | 3.6 | 0.93 |  |  |  | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row General helpfulness |
| T1 | T2 | T1 | General helpfulness | full sample |  | main | ✓ | 88 | 3.75 | 1.14 | 0.14 |  | 0.351 | Table 9, panel AI Helpfulness & Impact, col Cohen’s 𝑑, row General helpfulness |

### Checks: 85 failing, 239 warnings

- **fail** `study.data_source` quote_not_found: quote not found in the PDF text (p. 10): "The data analysis consisted of merging and pseudonymizing datasets: pre-surveys, post-surveys, Artemis platform data suc"
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 57.5 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 37.36 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 57.5 does not appear in its quote
- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 37.36 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 39.65 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 71.84 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 39.65 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 71.84 does not appear in its quote
- **fail** `tasks[0].results[5].stats:sd` number_not_in_quote: sd = 39.65 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 71.84 does not appear in its quote
- **fail** `tasks[0].results[7].stats:sd` number_not_in_quote: sd = 39.65 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 71.84 does not appear in its quote
- **fail** `tasks[0].results[8].stats:sd` number_not_in_quote: sd = 39.65 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 3.21 does not appear in its quote
- **fail** `tasks[0].results[13].stats:sd` number_not_in_quote: sd = 1.18 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 3.21 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 1.18 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 3.13 does not appear in its quote
- **fail** `tasks[0].results[15].stats:sd` number_not_in_quote: sd = 1.21 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 3.13 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 1.21 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 3.13 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 1.21 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 3.13 does not appear in its quote
- **fail** `tasks[0].results[19].stats:sd` number_not_in_quote: sd = 1.21 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 2.82 does not appear in its quote
- **fail** `tasks[0].results[21].stats:sd` number_not_in_quote: sd = 0.7 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 2.82 does not appear in its quote
- **fail** `tasks[0].results[22].stats:sd` number_not_in_quote: sd = 0.7 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 2.64 does not appear in its quote
- **fail** `tasks[0].results[23].stats:sd` number_not_in_quote: sd = 0.65 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 2.64 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 0.65 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 2.64 does not appear in its quote
- **fail** `tasks[0].results[26].stats:sd` number_not_in_quote: sd = 0.65 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 2.64 does not appear in its quote
- **fail** `tasks[0].results[27].stats:sd` number_not_in_quote: sd = 0.65 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 3.83 does not appear in its quote
- **fail** `tasks[0].results[32].stats:sd` number_not_in_quote: sd = 0.91 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 3.83 does not appear in its quote
- **fail** `tasks[0].results[33].stats:sd` number_not_in_quote: sd = 0.91 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = 3.56 does not appear in its quote
- **fail** `tasks[0].results[34].stats:sd` number_not_in_quote: sd = 1.12 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 3.56 does not appear in its quote
- **fail** `tasks[0].results[35].stats:sd` number_not_in_quote: sd = 1.12 does not appear in its quote
- **fail** `tasks[0].results[37].stats:mean` number_not_in_quote: mean = 3.56 does not appear in its quote
- **fail** `tasks[0].results[37].stats:sd` number_not_in_quote: sd = 1.12 does not appear in its quote
- **fail** `tasks[0].results[38].stats:mean` number_not_in_quote: mean = 3.56 does not appear in its quote
- **fail** `tasks[0].results[38].stats:sd` number_not_in_quote: sd = 1.12 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 3.31 does not appear in its quote
- **fail** `tasks[0].results[40].stats:sd` number_not_in_quote: sd = 0.85 does not appear in its quote
- **fail** `tasks[0].results[41].stats:mean` number_not_in_quote: mean = 3.31 does not appear in its quote
- **fail** `tasks[0].results[41].stats:sd` number_not_in_quote: sd = 0.85 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 3.13 does not appear in its quote
- **fail** `tasks[0].results[42].stats:sd` number_not_in_quote: sd = 0.92 does not appear in its quote
- **fail** `tasks[0].results[43].stats:mean` number_not_in_quote: mean = 3.13 does not appear in its quote
- **fail** `tasks[0].results[43].stats:sd` number_not_in_quote: sd = 0.92 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 3.13 does not appear in its quote
- **fail** `tasks[0].results[45].stats:sd` number_not_in_quote: sd = 0.92 does not appear in its quote
- **fail** `tasks[0].results[46].stats:mean` number_not_in_quote: mean = 3.13 does not appear in its quote
- **fail** `tasks[0].results[46].stats:sd` number_not_in_quote: sd = 0.92 does not appear in its quote
- **fail** `estimates[E9_1]` source_cell_mismatch: effect 0.395 is not printed in the cited cell “−0.885” (Table 8, row “IRIS vs. NOAI”, column “Mean difference”)
- **fail** `estimates[E9_2]` source_cell_mismatch: effect 0.55 is not printed in the cited cell “−0.81” (Table 8, row “IRIS vs. NOAI”, column “Effect size (𝑑)”)
- **fail** `estimates[E10_1]` source_cell_mismatch: effect 0.225 is not printed in the cited cell “−0.969” (Table 8, row “GPT vs. NOAI”, column “Mean difference”)
- **fail** `estimates[E10_2]` source_cell_mismatch: effect 0.32 is not printed in the cited cell “−0.87” (Table 8, row “GPT vs. NOAI”, column “Effect size (𝑑)”)
- **fail** `estimates[E11_1]` source_cell_mismatch: effect -0.17 is not printed in the cited cell “−0.084” (Table 8, row “GPT vs. IRIS”, column “Mean difference”)
- **fail** `estimates[E11_2]` source_cell_mismatch: effect -0.25 is not printed in the cited cell “−0.07” (Table 8, row “GPT vs. IRIS”, column “Effect size (𝑑)”)
- **fail** `estimates[E14_1]` source_cell_mismatch: effect -0.452 is not printed in the cited cell “−0.885” (Table 8, row “IRIS vs. NOAI”, column “Mean difference”)
- **fail** `estimates[E14_2]` source_cell_mismatch: effect -0.56 is not printed in the cited cell “−0.81” (Table 8, row “IRIS vs. NOAI”, column “Effect size (𝑑)”)
- **fail** `estimates[E15_1]` source_cell_mismatch: effect -0.719 is not printed in the cited cell “−0.969” (Table 8, row “GPT vs. NOAI”, column “Mean difference”)
- **fail** `estimates[E15_2]` source_cell_mismatch: effect -0.77 is not printed in the cited cell “−0.87” (Table 8, row “GPT vs. NOAI”, column “Effect size (𝑑)”)
- **fail** `estimates[E16_1]` source_cell_mismatch: effect -0.267 is not printed in the cited cell “−0.084” (Table 8, row “GPT vs. IRIS”, column “Mean difference”)
- **fail** `estimates[E16_2]` source_cell_mismatch: effect -0.26 is not printed in the cited cell “−0.07” (Table 8, row “GPT vs. IRIS”, column “Effect size (𝑑)”)
- **fail** `estimates[E17_1]` source_cell_mismatch: effect -0.553 is not printed in the cited cell “−0.885” (Table 8, row “IRIS vs. NOAI”, column “Mean difference”)
- **fail** `estimates[E17_2]` source_cell_mismatch: effect -0.7 is not printed in the cited cell “−0.81” (Table 8, row “IRIS vs. NOAI”, column “Effect size (𝑑)”)
- **fail** `estimates[E18_1]` source_cell_mismatch: effect -0.729 is not printed in the cited cell “−0.969” (Table 8, row “GPT vs. NOAI”, column “Mean difference”)
- **fail** `estimates[E19_1]` source_cell_mismatch: effect -0.175 is not printed in the cited cell “−0.084” (Table 8, row “GPT vs. IRIS”, column “Mean difference”)
- **fail** `estimates[E19_2]` source_cell_mismatch: effect -0.2 is not printed in the cited cell “−0.07” (Table 8, row “GPT vs. IRIS”, column “Effect size (𝑑)”)
- **fail** `estimates[E6_1]` duplicate_source_cell: 4 estimates cite the same cell (Table 8, row 3, column 2): E6_1, E9_1, E14_1, E17_1
- **fail** `estimates[E6_2]` duplicate_source_cell: 4 estimates cite the same cell (Table 8, row 3, column 3): E6_2, E9_2, E14_2, E17_2
- **fail** `estimates[E7_1]` duplicate_source_cell: 4 estimates cite the same cell (Table 8, row 2, column 2): E7_1, E10_1, E15_1, E18_1
- **fail** `estimates[E7_2]` duplicate_source_cell: 4 estimates cite the same cell (Table 8, row 2, column 3): E7_2, E10_2, E15_2, E18_2
- **fail** `estimates[E8_1]` duplicate_source_cell: 4 estimates cite the same cell (Table 8, row 1, column 2): E8_1, E11_1, E16_1, E19_1
- **fail** `estimates[E8_2]` duplicate_source_cell: 4 estimates cite the same cell (Table 8, row 1, column 3): E8_2, E11_2, E16_2, E19_2
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` n_not_in_quote: n = 88 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 96 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 91 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 88 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 15 of 15
- estimands: 27 in both runs, 0 only here, 0 only in r2
- estimates: 43 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 24/24
- design cells over 0 runs and the primary: 38 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'no' by 2 of 3 readings; also yes (1)
- `tasks[0].arms[0].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[1].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[2].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
