# Split extraction, a trial — Exploring artificial intelligence literacy and the use of ChatGPT and copilot in instruction on nursing academic report writing (1876d49d7eef)

Four passes run 2026-11-18 00:41 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 75,861 input and 72,602 output tokens, about $1.02. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | MAILS AI literacy survey | A 34-item survey assessing AI literacy across four constructs: AI Literacy, Create AI, AI Self-Efficacy, and AI Self-Competency, completed at the beginning and end of the semester. | Fourth-year nursing students | p. 3 ✓ “The MAILS, developed by Carolus et al. (2023), served as the instrument for measuring AI literacy.” |
| T2 | Case report writing | Students completed case reports, with the experimental group permitted to use ChatGPT and Copilot. By the end of the term, an individual case report was completed in class without AI tools, and group reports were submitted and assessed. | Fourth-year nursing students | p. 3 ✓ “Throughout the semester, the students were required to complete teacher-assigned case reports in traditional Chinese.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Experimental group at the beginning of the semester | Traditional methodologies / before AI | Fourth-year nursing students in the experimental group | 75 | p. 4 ✓ “Experimental group (n = 75)” | p. 3 ✓ “The experimental group completed the survey at both the beginning and end of the semester, whereas the control group only participated at the beginning of the study.” |
| C2 | T1, T2 | yes | no_ai_concurrent | Control group | Traditional methodologies | Fourth-year nursing students in the control group | 101 | p. 2 ✓ “The remaining two classes, comprising 101 students, formed the control group and were taught using traditional methodologies.” | p. 2 ✓ “The remaining two classes, comprising 101 students, formed the control group and were taught using traditional methodologies.” |
| T1 | T1, T2 |  |  | Experimental group | Instruction in fundamental AI concepts and integrated AI tools, specifically ChatGPT and Copilot | Fourth-year nursing students in the experimental group | 102 | p. 2 ✓ “Two of these classes, consisting of 102 students, were designated as the experimental group, which received instruction in fundamental AI concepts and integrated AI tools” | p. 2 ✓ “Two of these classes, consisting of 102 students, were designated as the experimental group, which received instruction in fundamental AI concepts and integrated AI tools, specifically ChatGPT and Copilot, into their curriculum.” |
| C3 | T2 | yes | none | Descriptive (no comparison) | No comparison | None |  |  | p. 4 ✓ “Students in the experimental group utilized AI software extensively throughout the course, with 89 students responding to the survey, yielding a response rate of 87.25 %.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | AI Literacy | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | Self-reported survey using a 5-point Likert scale | p. 3 ✓ “The finalized questionnaire comprised four constructs: AI Literacy, Create AI, AI Self-Efficacy, and AI Self-Competency, with a total of 34 items.” |
| O2 | Create AI | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | Self-reported survey using a 5-point Likert scale | p. 3 ✓ “The finalized questionnaire comprised four constructs: AI Literacy, Create AI, AI Self-Efficacy, and AI Self-Competency, with a total of 34 items.” |
| O3 | AI Self-Efficacy | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | Self-reported survey using a 5-point Likert scale | p. 3 ✓ “The finalized questionnaire comprised four constructs: AI Literacy, Create AI, AI Self-Efficacy, and AI Self-Competency, with a total of 34 items.” |
| O4 | AI Self-Competency | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | Self-reported survey using a 5-point Likert scale | p. 3 ✓ “The finalized questionnaire comprised four constructs: AI Literacy, Create AI, AI Self-Efficacy, and AI Self-Competency, with a total of 34 items.” |
| O5 | AI software usage and application | percentage | neutral | behaviour |  | adoption_usage | worker | Anonymous experience survey using Google Forms | p. 4 ✓ “Students in the experimental group utilized AI software extensively throughout the course, with 89 students responding to the survey, yielding a response rate of 87.25 %.” |
| O6 | Group report score | score | up | performance | rating | productivity_quality | output | Graded by three teachers adhering to the Taiwan Nursing Association's standards | p. 3 ✓ “These group reports were assessed using a mixed quantitative and qualitative approach, adhering strictly to the Taiwan Nursing Association’s standards to ensure consistent and comprehensive evaluation.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | C vs C2 | O1 | full sample | beginning of the semester | ai_vs_no_ai |  | Table 2 | In MAILS AI literacy survey, Experimental group at the beginning of the semester versus Control group on AI Literacy, at beginning of the semester | p. 4 ✓ “Table 2 Results of the independent-samples t- test of MAILS at the beginning of the semester.” |
| E2 | T1 | C vs C2 | O2 | full sample | beginning of the semester | ai_vs_no_ai |  | Table 2 | In MAILS AI literacy survey, Experimental group at the beginning of the semester versus Control group on Create AI, at beginning of the semester | p. 4 ✓ “Table 2 Results of the independent-samples t- test of MAILS at the beginning of the semester.” |
| E3 | T1 | C vs C2 | O3 | full sample | beginning of the semester | ai_vs_no_ai |  | Table 2 | In MAILS AI literacy survey, Experimental group at the beginning of the semester versus Control group on AI Self-Efficacy, at beginning of the semester | p. 4 ✓ “Table 2 Results of the independent-samples t- test of MAILS at the beginning of the semester.” |
| E4 | T1 | C vs C2 | O4 | full sample | beginning of the semester | ai_vs_no_ai |  | Table 2 | In MAILS AI literacy survey, Experimental group at the beginning of the semester versus Control group on AI Self-Competency, at beginning of the semester | p. 4 ✓ “Table 2 Results of the independent-samples t- test of MAILS at the beginning of the semester.” |
| E5 | T1 | T1 vs C2 | O1 | full sample | end of the semester for the experimental group and beginning of the semester for the control group | ai_vs_no_ai |  | Table 3 | In MAILS AI literacy survey, Experimental group versus Control group on AI Literacy, at end of the semester for the experimental group and beginning of the semester for the control group | p. 5 ✓ “Table 3 Results of the independent-samples t -test of MAILS at the end of the semester for the experimental group and beginning of the semester for the control group.” |
| E6 | T1 | T1 vs C2 | O2 | full sample | end of the semester for the experimental group and beginning of the semester for the control group | ai_vs_no_ai |  | Table 3 | In MAILS AI literacy survey, Experimental group versus Control group on Create AI, at end of the semester for the experimental group and beginning of the semester for the control group | p. 5 ✓ “Table 3 Results of the independent-samples t -test of MAILS at the end of the semester for the experimental group and beginning of the semester for the control group.” |
| E7 | T1 | T1 vs C2 | O3 | full sample | end of the semester for the experimental group and beginning of the semester for the control group | ai_vs_no_ai |  | Table 3 | In MAILS AI literacy survey, Experimental group versus Control group on AI Self-Efficacy, at end of the semester for the experimental group and beginning of the semester for the control group | p. 5 ✓ “Table 3 Results of the independent-samples t -test of MAILS at the end of the semester for the experimental group and beginning of the semester for the control group.” |
| E8 | T1 | T1 vs C2 | O4 | full sample | end of the semester for the experimental group and beginning of the semester for the control group | ai_vs_no_ai |  | Table 3 | In MAILS AI literacy survey, Experimental group versus Control group on AI Self-Competency, at end of the semester for the experimental group and beginning of the semester for the control group | p. 5 ✓ “Table 3 Results of the independent-samples t -test of MAILS at the end of the semester for the experimental group and beginning of the semester for the control group.” |
| E9 | T1 | T1 vs C | O1 | full sample | beginning and end of the semester | pre_vs_post |  | Table 4 | In MAILS AI literacy survey, Experimental group versus Experimental group at the beginning of the semester on AI Literacy, at beginning and end of the semester | p. 5 ✓ “Table 4 Results of the paired-samples t- test for MAILS in the experimental group at the beginning and end of the semester.” |
| E10 | T1 | T1 vs C | O2 | full sample | beginning and end of the semester | pre_vs_post |  | Table 4 | In MAILS AI literacy survey, Experimental group versus Experimental group at the beginning of the semester on Create AI, at beginning and end of the semester | p. 5 ✓ “Table 4 Results of the paired-samples t- test for MAILS in the experimental group at the beginning and end of the semester.” |
| E11 | T1 | T1 vs C | O3 | full sample | beginning and end of the semester | pre_vs_post |  | Table 4 | In MAILS AI literacy survey, Experimental group versus Experimental group at the beginning of the semester on AI Self-Efficacy, at beginning and end of the semester | p. 5 ✓ “Table 4 Results of the paired-samples t- test for MAILS in the experimental group at the beginning and end of the semester.” |
| E12 | T1 | T1 vs C | O4 | full sample | beginning and end of the semester | pre_vs_post |  | Table 4 | In MAILS AI literacy survey, Experimental group versus Experimental group at the beginning of the semester on AI Self-Competency, at beginning and end of the semester | p. 5 ✓ “Table 4 Results of the paired-samples t- test for MAILS in the experimental group at the beginning and end of the semester.” |
| E13 | T2 | T1 vs C3 | O5 | full sample |  | none |  | Table 5 | In Case report writing, Experimental group versus Descriptive (no comparison) on AI software usage and application | p. 5 ✓ “Table 5 AI software usage and application by students in the experimental group (N = 89)” |
| E14 | T2 | T1 vs C2 | O6 | full sample | end of the semester | ai_vs_no_ai |  | Table 7 | In Case report writing, Experimental group versus Control group on Group report score, at end of the semester | p. 5 ✓ “Table 7 Results of the independent-samples t -test of writing assessment scores and group report scores at the end of the semester for the experimental group and the control group.” |

## b. The exhibits as printed

### Table 1 (p. 3) — Table 1 Scaffolding techniques in the “ Writing Case Reports and Seminars ” course.

Cells found on the page: 1/1 (table_cells).

| Teaching method | Control group | Experimental group |
|---|---|---|
| Guided instruction | Introduce case report structure and provide examples to help students understand the format and content. | Deliver 4 h of AI concept training by using ChatGPT to generate structured examples and Copilot to identify real-world case applications in academic reports. |
| Collaborative practice | Group report writing with immediate teacher feedback, encouraging group discussions and peer reviews with constructive comments to enhance interactive learning. | Groups cocreate draft case reports by using ChatGPT. Students improve and refine the content, verify data, and strengthen the evidence base through Copilot searches. Facilitate group presentations and peer reviews to promote interactive learning. |
| Fading support | Reduce interventions, encouraging independent group completion of case reports and individual writing assessments. | Groups independently use ChatGPT to review and improve their report ’ s content, employ Copilot for in-depth literature verification and data searches, and complete individual writing assessments. |

### Table 2 (p. 4) — Table 2 Results of the independent-samples t- test of MAILS at the beginning of the semester.

Cells found on the page: 32/32 (table_cells).

| Construct | Experimental group (n = 75) M | Experimental group (n = 75) SD | Control group (n = 75) M | Control group (n = 75) SD | t value | df | Significance (two-tailed) | Cohen ’ s d |
|---|---|---|---|---|---|---|---|---|
| AI literacy | 3.77 | 0.481 | 3.71 | 0.527 | 0.810 | 148 | 0.419 | 0.12 |
| Create AI | 2.69 | 0.829 | 2.63 | 0.890 | 0.403 | 148 | 0.687 | 0.07 |
| AI self-efficacy | 3.09 | 0.775 | 3.02 | 0.740 | 0.557 | 148 | 0.579 | 0.09 |
| AI self-competency | 3.62 | 0.560 | 3.59 | 0.632 | 0.296 | 148 | 0.767 | 0.05 |

### Table 3 (p. 5) — Table 3 Results of the independent-samples t -test of MAILS at the end of the semester for the experimental group and beginning of the semester for the control group.

Cells found on the page: 32/32 (table_cells).

| Construct | Experimental group (n = 79) End of the semester M | Experimental group (n = 79) End of the semester SD | Control group (n = 75) Beginning of the semester M | Control group (n = 75) Beginning of the semester SD | t value | df | Significance (two-tailed) | Cohen ’ s d |
|---|---|---|---|---|---|---|---|---|
| AI literacy | 4.25 | 0.579 | 3.71 | 0.526 | 6.084 ** | 152 | 0.000 | 0.98 |
| Create AI | 3.18 | 1.052 | 2.63 | 0.890 | 3.476 * | 152 | 0.001 | 0.56 |
| AI self-efficacy | 3.68 | 0.792 | 3.02 | 0.740 | 5.296 ** | 152 | 0.000 | 0.86 |
| AI self-competency | 4.09 | 0.674 | 3.59 | 0.632 | 7.801 ** | 152 | 0.000 | 0.76 |

*Notes:* * p < .01. ** p < .001.

### Table 4 (p. 5) — Table 4 Results of the paired-samples t- test for MAILS in the experimental group at the beginning and end of the semester.

Cells found on the page: 32/32 (table_cells).

| Construct | Beginning of semester (n = 75) M | Beginning of semester (n = 75) SD | End of semester (n = 75) M | End of semester (n = 75) SD | t | df | Significance (two-tailed) | Cohen ’ s d |
|---|---|---|---|---|---|---|---|---|
| AI literacy | 3.77 | 0.472 | 4.28 | 0.566 | 5.686 ** | 74 | 0.000 | 0.98 |
| Create AI | 2.69 | 0.829 | 3.19 | 1.071 | 3.076 * | 74 | 0.003 | 0.52 |
| AI self-efficacy | 3.09 | 0.775 | 3.68 | 0.803 | 4.569 ** | 74 | 0.000 | 0.75 |
| AI self-competency | 3.62 | 0.560 | 4.12 | 0.666 | 5.006 ** | 74 | 0.000 | 0.81 |

*Notes:* * p < .01. ** p < .001.

### Table 5 (p. 5) — Table 5 AI software usage and application by students in the experimental group (N = 89)

Cells found on the page: 22/22 (table_cells).

| Item | Sub-item | N | % |
|---|---|---|---|
| Software used | ChatGPT | 89 | 100 |
|  | Copilot | 47 | 52.8 |
| Applications of AI software in assisting case report production | Abstract | 54 | 60.7 |
|  | Introduction | 78 | 87.6 |
|  | Literature review | 62 | 69.7 |
|  | Health assessment | 66 | 74.2 |
|  | Problem identification | 56 | 62.9 |
|  | Nursing diagnosis and care plan | 84 | 94.4 |
|  | Outcome evaluation | 62 | 69.7 |
|  | Discussion and conclusion | 89 | 100 |
|  | References | 47 | 52.8 |

### Table 6 (p. 5) — Table 6 Results of Kendall ’ s coefficient of concordance for interrater reliability in written in-class assessments.

Cells found on the page: 5/5 (table_cells).

| Metric | Value |
|---|---|
| Number of raters | 3 |
| Kendall ’ s W | 0.968 |
| Chi-square | 586.355 |
| Degrees of freedom | 202 |
| Asymptotic sig. | 0.000 |

### Table 7 (p. 5) — Table 7 Results of the independent-samples t -test of writing assessment scores and group report scores at the end of the semester for the experimental group and the control group.

Cells found on the page: 20/20 (table_cells).

| Assessment | Group | n | M (IQR) | SD | t value | df | Significance (two-tailed) | Cohen ’ s d |
|---|---|---|---|---|---|---|---|---|
| Individual writing | Experimental group | 102 | 81.0 (8.32) | 5.64 | 5.538 ** | 201 | 0.000 | 0.75 |
| Individual writing | Control group | 101 | 75.8 (10.6) | 7.68 |  |  |  |  |
| Group report | Experimental group | 12 | 82.5 (10.0) | 5.27 | 3.094 * | 22 | 0.005 | 1.03 |
| Group report | Control group | 12 | 75.4 (9.75) | 5.95 |  |  |  |  |

*Notes:* * p < .01. ** p < .001.

### Figure 1 (p. 3) — Fig. 1. Research flowchart.

Flowchart without printed numbers in the provided text.

### Numbers stated in the text

- p. 2 ✓ “Two of these classes, consisting of 102 students, were designated as the experimental group, which received instruction in fundamental AI concepts and integrated AI tools, specifically ChatGPT and Copilot, into their curriculum.” — Experimental group sample size.
- p. 2 ✓ “The remaining two classes, comprising 101 students, formed the control group and were taught using traditional methodologies.” — Control group sample size.
- p. 2 ✓ “The students’ ages ranged from 18 to 22 years, with the majority being female, representing approximately 84 % of the participants.” — Sample age and gender representation.
- p. 2 ✓ ““Writing Case Reports and Seminars” is a mandatory two-credit, 36-h course for fourth-year nursing students in the first semester.” — Course details.
- p. 3 ✓ “The finalized questionnaire comprised four constructs: AI Literacy, Create AI, AI Self-Efficacy, and AI Self-Competency, with a total of 34 items.” — Questionnaire constructs and items.
- p. 3 ✓ “The participants rated the items using a 5-point Likert scale ranging from 5 ( strongly agree ) to 1 ( strongly disagree ).” — Likert scale used in the survey.
- p. 3 ✓ “Missing data occurred only during the questionnaire collection, with 24 % of responses missing.” — Percentage of missing responses.
- p. 4 ✓ “The analysis employed data from 150 valid questionnaires collected at the beginning of the semester, achieving a response rate of 73.89 %.” — Valid questionnaires and baseline response rate.
- p. 3 ✓ “The results indicated that the overall Cronbach ’ s alpha for the MAILS questionnaire was” — Overall reliability of the MAILS questionnaire.
- p. 4 ✓ “The reliability coefficients for the individual constructs were as follows: 0.923 for AI Literacy, 0.852 for Create AI, 0.882 for AI Self-Efficacy, and 0.842 for AI Self-Competency.” — Reliability coefficients of MAILS constructs.
- p. 4 ✓ “The CFA produced strong model fit indices ( χ 2 = 886.87, CFI = 0.926, RMSEA = 0.057), and no significant cross-loadings were observed among items.” — Confirmatory factor analysis model fit.
- p. 4 ✓ “Specifically, significant differences were discovered in AI Literacy [t(79.75) = 6.084, p < .001], Create AI [t(79.75) = 3.476, p < .01], AI Self-Efficacy [t (79.75) = 5.296, p < .001], and AI Self-Competency [t(79.75) = 7.801, p < .001].” — Between-group t-test results post-intervention.
- p. 4 ✓ “Paired-samples t- tests were used to analyze the results, which indicated significant improvements in all four constructs, as shown in Table 4 : AI Literacy [t(75.75) = 5.686, p < .001], Create AI [t(75.75) = 3.076, p < .01], AI Self-Efficacy [t(75.75) = 4.569, p < .001], and AI Self-Competency [t(75.75) = 5.006, p < .001].” — Within-group improvements in experimental group.
- p. 4 ✓ “Students in the experimental group utilized AI software extensively throughout the course, with 89 students responding to the survey, yielding a response rate of 87.25 %.” — Survey response rate for AI software usage.
- p. 4 ✓ “Notably, all students (100 %) reported using ChatGPT, while 52.8 % employed Copilot.” — Rates of specific AI tool usage.
- p. 4 ✓ “The highest rates of AI usage were observed in the “ Nursing Plan ” (94.4 %) and “ Introduction ” (87.6 %) sections of the case reports.” — Highest reported AI tool usage in case report sections.
- p. 4 ✓ “Interrater reliability, assessed using Kendall ’ s coefficient of concordance, indicated high agreement among the raters (Kendall ’ s W = 0.968, χ 2 = 586.355, p < .01), as indicated in Table 6 .” — Interrater reliability among grading instructors.
- p. 4 ✓ “The Kolmogorov-Smirnov test indicated a p -value of 0.20, confirming that the residuals followed a normal distribution.” — Normality test of residuals.
- p. 4 ✓ “Following this, the results of the independent-samples t- tests revealed significant differences in writing assessment scores between the groups [t(102.101) = 5.538, p < .05], with the experimental group achieving higher average scores.” — Writing assessment score differences between groups.
- p. 4 ✓ “Similarly, the end-of-semester group report scores were significantly different, with the experimental group averaging 82.50 compared with 75.42 for the control group [t(12.12) = 3.094, p < .05], as detailed in Table 7 .” — Group report score differences between groups.
- p. 4 ✓ “The analysis revealed a weak correlation between AI Literacy and Create AI (r = 0.241, p < .01).” — Correlation between AI Literacy and Create AI.
- p. 4 ✓ “By contrast, moderate correlations were discovered between AI Self-Efficacy and AI Literacy (r = 0.513, p < .001) and between AI Self-Efficacy and Create AI ( r = 0.682, p < .001).” — Correlations between AI Self-Efficacy, AI Literacy, and Create AI.
- p. 4 ✓ “Similarly, AI Self-Competency was moderately correlated with both AI Literacy (r = 0.543, p < .001) and AI Self-Efficacy ( r = 0.402, p < .001).” — Correlations of AI Self-Competency.
- p. 4 ✓ “However, AI Self-Competency was not significantly correlated with Create AI (r = 0.120, p > .05).” — Non-significant correlation between AI Self-Competency and Create AI.
- p. 5 ✓ “score for Create AI was 3.19 (SD = 1.07), the lowest among the con structs, highlighting greater variation in student performance” — Average score and variance for the Create AI construct.
- p. 5 ✓ “The average score for AI Self-efficacy was 3.68, which indicated that the students felt reasonably confident in solving AI-related problems and learning new AI skills.” — Average score for AI Self-efficacy.
- p. 5 ✓ “Finally, the average score for AI Self-Competency was 4.12, which indicated favorable performance in emotional regulation and self-control.” — Average score for AI Self-Competency.
- p. 6 ✓ “In the experimental group, generative AI software was employed in part to produce approximately 20 % of the student reports, revealing a lack of understanding regarding the effective use of prompts in ChatGPT.” — Percentage of student reports produced by generative AI.

## c. The estimates mapped to the estimands

### E1 — In MAILS AI literacy survey, Experimental group at the beginning of the semester versus Control group on AI Literacy, at beginning of the semester

*No estimate mapped.*

### E2 — In MAILS AI literacy survey, Experimental group at the beginning of the semester versus Control group on Create AI, at beginning of the semester

*No estimate mapped.*

### E3 — In MAILS AI literacy survey, Experimental group at the beginning of the semester versus Control group on AI Self-Efficacy, at beginning of the semester

*No estimate mapped.*

### E4 — In MAILS AI literacy survey, Experimental group at the beginning of the semester versus Control group on AI Self-Competency, at beginning of the semester

*No estimate mapped.*

### E5 — In MAILS AI literacy survey, Experimental group versus Control group on AI Literacy, at end of the semester for the experimental group and beginning of the semester for the control group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 3, col Cohen ’ s d, row AI literacy | Independent-samples t-test | 75 | 3.71 | 0.526 | 79 | 4.25 | 0.579 | 154 | 0.98 | 0.98 | standardized_difference | SDs |  |  | 0.0 | ** | 6.084 ** |  | p. 5 ✓ “AI literacy \| 4.25 \| 0.579 \| 3.71 \| 0.526 \| 6.084 ** \| 152 \| 0.000 \| 0.98” | p. 4 ✓ “Specifically, significant differences were discovered in AI Literacy [t(79.75) = 6.084, p < .001], Create AI [t(79.75) = 3.476, p < .01], AI Self-Efficacy [t (79.75) = 5.296, p < .001], and AI Self-Competency [t(79.75) = 7.801, p < .001].” |

*Why est_E5_1 is the main estimate:* Primary between-group comparison for this outcome, reported in the main text and Table 3.

### E6 — In MAILS AI literacy survey, Experimental group versus Control group on Create AI, at end of the semester for the experimental group and beginning of the semester for the control group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | Table 3, col Cohen ’ s d, row Create AI | Independent-samples t-test | 75 | 2.63 | 0.89 | 79 | 3.18 | 1.052 | 154 | 0.56 | 0.56 | standardized_difference | SDs |  |  | 0.001 | * | 3.476 * |  | p. 5 ✓ “Create AI \| 3.18 \| 1.052 \| 2.63 \| 0.890 \| 3.476 * \| 152 \| 0.001 \| 0.56” | p. 4 ✓ “Specifically, significant differences were discovered in AI Literacy [t(79.75) = 6.084, p < .001], Create AI [t(79.75) = 3.476, p < .01], AI Self-Efficacy [t (79.75) = 5.296, p < .001], and AI Self-Competency [t(79.75) = 7.801, p < .001].” |

*Why est_E6_1 is the main estimate:* Primary between-group comparison for this outcome, reported in the main text and Table 3.

### E7 — In MAILS AI literacy survey, Experimental group versus Control group on AI Self-Efficacy, at end of the semester for the experimental group and beginning of the semester for the control group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | Table 3, col Cohen ’ s d, row AI self-efficacy | Independent-samples t-test | 75 | 3.02 | 0.74 | 79 | 3.68 | 0.792 | 154 | 0.86 | 0.86 | standardized_difference | SDs |  |  | 0.0 | ** | 5.296 ** |  | p. 5 ✓ “AI self-efficacy \| 3.68 \| 0.792 \| 3.02 \| 0.740 \| 5.296 ** \| 152 \| 0.000 \| 0.86” | p. 4 ✓ “Specifically, significant differences were discovered in AI Literacy [t(79.75) = 6.084, p < .001], Create AI [t(79.75) = 3.476, p < .01], AI Self-Efficacy [t (79.75) = 5.296, p < .001], and AI Self-Competency [t(79.75) = 7.801, p < .001].” |

*Why est_E7_1 is the main estimate:* Primary between-group comparison for this outcome, reported in the main text and Table 3.

### E8 — In MAILS AI literacy survey, Experimental group versus Control group on AI Self-Competency, at end of the semester for the experimental group and beginning of the semester for the control group

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table 3, col Cohen ’ s d, row AI self-competency | Independent-samples t-test | 75 | 3.59 | 0.632 | 79 | 4.09 | 0.674 | 154 | 0.76 | 0.76 | standardized_difference | SDs |  |  | 0.0 | ** | 7.801 ** |  | p. 5 ✓ “AI self-competency \| 4.09 \| 0.674 \| 3.59 \| 0.632 \| 7.801 ** \| 152 \| 0.000 \| 0.76” | p. 4 ✓ “Specifically, significant differences were discovered in AI Literacy [t(79.75) = 6.084, p < .001], Create AI [t(79.75) = 3.476, p < .01], AI Self-Efficacy [t (79.75) = 5.296, p < .001], and AI Self-Competency [t(79.75) = 7.801, p < .001].” |

*Why est_E8_1 is the main estimate:* Primary between-group comparison for this outcome, reported in the main text and Table 3.

### E9 — In MAILS AI literacy survey, Experimental group versus Experimental group at the beginning of the semester on AI Literacy, at beginning and end of the semester

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_1 | main | Table 4, col Cohen ’ s d, row AI literacy | Paired-samples t-test | 75 | 3.77 | 0.472 | 75 | 4.28 | 0.566 | 150 | 0.98 | 0.98 | standardized_difference | SDs |  |  | 0.0 | ** | 5.686 ** |  | p. 5 ✓ “AI literacy \| 3.77 \| 0.472 \| 4.28 \| 0.566 \| 5.686 ** \| 74 \| 0.000 \| 0.98” | p. 4 ✓ “Paired-samples t- tests were used to analyze the results, which indicated significant improvements in all four constructs, as shown in Table 4 : AI Literacy [t(75.75) = 5.686, p < .001], Create AI [t(75.75) = 3.076, p < .01], AI Self-Efficacy [t(75.75) = 4.569, p < .001], and AI Self-Competency [t(75.75) = 5.006, p < .001].” |

*Why est_E9_1 is the main estimate:* Primary within-group comparison for this outcome, reported in the main text and Table 4.

### E10 — In MAILS AI literacy survey, Experimental group versus Experimental group at the beginning of the semester on Create AI, at beginning and end of the semester

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | Table 4, col Cohen ’ s d, row Create AI | Paired-samples t-test | 75 | 2.69 | 0.829 | 75 | 3.19 | 1.071 | 150 | 0.52 | 0.52 | standardized_difference | SDs |  |  | 0.003 | * | 3.076 * |  | p. 5 ✓ “Create AI \| 2.69 \| 0.829 \| 3.19 \| 1.071 \| 3.076 * \| 74 \| 0.003 \| 0.52” | p. 4 ✓ “Paired-samples t- tests were used to analyze the results, which indicated significant improvements in all four constructs, as shown in Table 4 : AI Literacy [t(75.75) = 5.686, p < .001], Create AI [t(75.75) = 3.076, p < .01], AI Self-Efficacy [t(75.75) = 4.569, p < .001], and AI Self-Competency [t(75.75) = 5.006, p < .001].” |

*Why est_E10_1 is the main estimate:* Primary within-group comparison for this outcome, reported in the main text and Table 4.

### E11 — In MAILS AI literacy survey, Experimental group versus Experimental group at the beginning of the semester on AI Self-Efficacy, at beginning and end of the semester

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | Table 4, col Cohen ’ s d, row AI self-efficacy | Paired-samples t-test | 75 | 3.09 | 0.775 | 75 | 3.68 | 0.803 | 150 | 0.75 | 0.75 | standardized_difference | SDs |  |  | 0.0 | ** | 4.569 ** |  | p. 5 ✓ “AI self-efficacy \| 3.09 \| 0.775 \| 3.68 \| 0.803 \| 4.569 ** \| 74 \| 0.000 \| 0.75” | p. 4 ✓ “Paired-samples t- tests were used to analyze the results, which indicated significant improvements in all four constructs, as shown in Table 4 : AI Literacy [t(75.75) = 5.686, p < .001], Create AI [t(75.75) = 3.076, p < .01], AI Self-Efficacy [t(75.75) = 4.569, p < .001], and AI Self-Competency [t(75.75) = 5.006, p < .001].” |

*Why est_E11_1 is the main estimate:* Primary within-group comparison for this outcome, reported in the main text and Table 4.

### E12 — In MAILS AI literacy survey, Experimental group versus Experimental group at the beginning of the semester on AI Self-Competency, at beginning and end of the semester

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 4, col Cohen ’ s d, row AI self-competency | Paired-samples t-test | 75 | 3.62 | 0.56 | 75 | 4.12 | 0.666 | 150 | 0.81 | 0.81 | standardized_difference | SDs |  |  | 0.0 | ** | 5.006 ** |  | p. 5 ✓ “AI self-competency \| 3.62 \| 0.560 \| 4.12 \| 0.666 \| 5.006 ** \| 74 \| 0.000 \| 0.81” | p. 4 ✓ “Paired-samples t- tests were used to analyze the results, which indicated significant improvements in all four constructs, as shown in Table 4 : AI Literacy [t(75.75) = 5.686, p < .001], Create AI [t(75.75) = 3.076, p < .01], AI Self-Efficacy [t(75.75) = 4.569, p < .001], and AI Self-Competency [t(75.75) = 5.006, p < .001].” |

*Why est_E12_1 is the main estimate:* Primary within-group comparison for this outcome, reported in the main text and Table 4.

### E13 — In Case report writing, Experimental group versus Descriptive (no comparison) on AI software usage and application

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | Table 5, col %, row Software used \| ChatGPT | Descriptive proportion |  |  |  | 89 | 100.0 |  | 89 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Software used \| ChatGPT \| 89 \| 100” | p. 4 ✓ “Notably, all students (100 %) reported using ChatGPT, while 52.8 % employed Copilot.” |

*Why est_E13_1 is the main estimate:* Descriptive statistics on software usage reported in Table 5.

### E14 — In Case report writing, Experimental group versus Control group on Group report score, at end of the semester

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | Table 7, col Cohen ’ s d, row Group report | Independent-samples t-test | 12 | 75.4 | 5.95 | 12 | 82.5 | 5.27 | 24 | 1.03 | 1.03 | standardized_difference | SDs |  |  | 0.005 | * | 3.094 * |  | p. 5 ✓ “Group report \| Experimental group \| 12 \| 82.5 (10.0) \| 5.27 \| 3.094 * \| 22 \| 0.005 \| 1.03” | p. 4 ✓ “Similarly, the end-of-semester group report scores were significantly different, with the experimental group averaging 82.50 compared with 75.42 for the control group [t(12.12) = 3.094, p < .05], as detailed in Table 7 .” |

*Why est_E14_1 is the main estimate:* Primary assessment outcome reported in Table 7.

### Estimands without a number

- E1: Baseline comparisons are not considered estimates according to the instructions.
- E2: Baseline comparisons are not considered estimates according to the instructions.
- E3: Baseline comparisons are not considered estimates according to the instructions.
- E4: Baseline comparisons are not considered estimates according to the instructions.

### Effect estimates in the exhibits that belong to no estimand

- Table 7, Row 'Individual writing': Effect of AI on individual writing assessment score

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "other" [proposed: quasi-experiment] (p. 2 ✓) |
| identification_strategy | "other" [proposed: comparisons via t-tests] (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2023 (p. 2 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 2 ✓) |
| period_end_month | 1 |
| sample_size | 203 (p. 2 ✓) |
| preregistered | "not_stated" (p. 3 ✓) |
| incentivized | "yes" (p. 3 ✓) |
| focus_topic | "other" [proposed: education and learning outcomes] (p. 2 ✓) |
| focus_topic_secondary | [] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates a scaffolding teaching methodology involving AI tools for nursing students in an assigned quasi-experimental design. There is some attrition observed in survey completion, reducing actual analyzed N for T1." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "MAILS AI literacy survey" |
| task_label | "other" [proposed: survey completion] (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 3 ✓) |
| task_structure | null (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "A self-report perception survey rather than a true work output task. Mapped to task logic to capture pre- and post-test literacy scores." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Experimental group at the beginning of the semester" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "fourth-year nursing students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Taiwan"] (p. 2 ✓) |
| n_arm | 75 (p. 4 ✓) |
| arm_description | "Traditional methodologies / before AI" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "fourth-year nursing students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Taiwan"] (p. 2 ✓) |
| n_arm | 101 (p. 2 ✓) |
| arm_description | "Traditional methodologies" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "fourth-year nursing students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Taiwan"] (p. 2 ✓) |
| n_arm | 102 (p. 2 ✓) |
| arm_description | "Instruction in fundamental AI concepts and integrated AI tools, specifically ChatGPT and Copilot" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT and Copilot" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Case report writing" |
| task_label | "writing" (p. 2 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Both individual and group reports were submitted and evaluated using rubrics." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "fourth-year nursing students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Taiwan"] (p. 2 ✓) |
| n_arm | 101 (p. 2 ✓) |
| arm_description | "Traditional methodologies" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "fourth-year nursing students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Taiwan"] (p. 2 ✓) |
| n_arm | 102 (p. 2 ✓) |
| arm_description | "Instruction in fundamental AI concepts and integrated AI tools, specifically ChatGPT and Copilot" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT and Copilot" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Descriptive (no comparison)" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "None" (p. 4 ✓) |
| sample_population_type | "other" [proposed: Not applicable/No comparison] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Taiwan"] (p. 2 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No comparison" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

## The assembled record and its checks

2 task(s), 6 arm(s), 20 result row(s) (10 reference-arm rows, 20 marked main). Quotes found: 132/132.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | AI Literacy | full sample | end of the semester for the experimental group and beginning of the semester for the control group | reference | ✓ | 75 | 3.71 | 0.526 |  |  |  | Table 3, col Cohen ’ s d, row AI literacy |
| T1 | T1 | C2 | AI Literacy | full sample | end of the semester for the experimental group and beginning of the semester for the control group | main | ✓ | 79 | 4.25 | 0.579 | 0.98 |  | ** | Table 3, col Cohen ’ s d, row AI literacy |
| T1 | C2 |  | Create AI | full sample | end of the semester for the experimental group and beginning of the semester for the control group | reference | ✓ | 75 | 2.63 | 0.89 |  |  |  | Table 3, col Cohen ’ s d, row Create AI |
| T1 | T1 | C2 | Create AI | full sample | end of the semester for the experimental group and beginning of the semester for the control group | main | ✓ | 79 | 3.18 | 1.052 | 0.56 |  | * | Table 3, col Cohen ’ s d, row Create AI |
| T1 | C2 |  | AI Self-Efficacy | full sample | end of the semester for the experimental group and beginning of the semester for the control group | reference | ✓ | 75 | 3.02 | 0.74 |  |  |  | Table 3, col Cohen ’ s d, row AI self-efficacy |
| T1 | T1 | C2 | AI Self-Efficacy | full sample | end of the semester for the experimental group and beginning of the semester for the control group | main | ✓ | 79 | 3.68 | 0.792 | 0.86 |  | ** | Table 3, col Cohen ’ s d, row AI self-efficacy |
| T1 | C2 |  | AI Self-Competency | full sample | end of the semester for the experimental group and beginning of the semester for the control group | reference | ✓ | 75 | 3.59 | 0.632 |  |  |  | Table 3, col Cohen ’ s d, row AI self-competency |
| T1 | T1 | C2 | AI Self-Competency | full sample | end of the semester for the experimental group and beginning of the semester for the control group | main | ✓ | 79 | 4.09 | 0.674 | 0.76 |  | ** | Table 3, col Cohen ’ s d, row AI self-competency |
| T1 | C |  | AI Literacy | full sample | beginning and end of the semester | reference | ✓ | 75 | 3.77 | 0.472 |  |  |  | Table 4, col Cohen ’ s d, row AI literacy |
| T1 | T1 | C | AI Literacy | full sample | beginning and end of the semester | main | ✓ | 75 | 4.28 | 0.566 | 0.98 |  | ** | Table 4, col Cohen ’ s d, row AI literacy |
| T1 | C |  | Create AI | full sample | beginning and end of the semester | reference | ✓ | 75 | 2.69 | 0.829 |  |  |  | Table 4, col Cohen ’ s d, row Create AI |
| T1 | T1 | C | Create AI | full sample | beginning and end of the semester | main | ✓ | 75 | 3.19 | 1.071 | 0.52 |  | * | Table 4, col Cohen ’ s d, row Create AI |
| T1 | C |  | AI Self-Efficacy | full sample | beginning and end of the semester | reference | ✓ | 75 | 3.09 | 0.775 |  |  |  | Table 4, col Cohen ’ s d, row AI self-efficacy |
| T1 | T1 | C | AI Self-Efficacy | full sample | beginning and end of the semester | main | ✓ | 75 | 3.68 | 0.803 | 0.75 |  | ** | Table 4, col Cohen ’ s d, row AI self-efficacy |
| T1 | C |  | AI Self-Competency | full sample | beginning and end of the semester | reference | ✓ | 75 | 3.62 | 0.56 |  |  |  | Table 4, col Cohen ’ s d, row AI self-competency |
| T1 | T1 | C | AI Self-Competency | full sample | beginning and end of the semester | main | ✓ | 75 | 4.12 | 0.666 | 0.81 |  | ** | Table 4, col Cohen ’ s d, row AI self-competency |
| T2 | C3 |  | AI software usage and application | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col %, row Software used \| ChatGPT |
| T2 | T1 | C3 | AI software usage and application | full sample |  | main | ✓ | 89 | 100.0 |  |  |  |  | Table 5, col %, row Software used \| ChatGPT |
| T2 | C2 |  | Group report score | full sample | end of the semester | reference | ✓ | 12 | 75.4 | 5.95 |  |  |  | Table 7, col Cohen ’ s d, row Group report |
| T2 | T1 | C2 | Group report score | full sample | end of the semester | main | ✓ | 12 | 82.5 | 5.27 | 1.03 |  | * | Table 7, col Cohen ’ s d, row Group report |

### Checks: 5 failing, 45 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 203 does not appear in its quote
- **fail** `tasks[1].results[2].stats:mean` number_not_in_quote: mean = 75.4 does not appear in its quote
- **fail** `tasks[1].results[2].stats:sd` number_not_in_quote: sd = 5.95 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 278 exceeds sample_size 203
- **fail** `tasks[1].results[1].contrast_type` not_in_options: 'none' is not a category of contrast_type
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 154 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 154 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 154 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 154 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 150 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 24 is on the cited page but not in the quote
- **warn** `estimates[est_E14_1]` number_not_in_source_row: mean_ref = 75.4 is not in the cited row “Group report” nor its SE row
- **warn** `estimates[est_E14_1]` number_not_in_source_row: sd_ref = 5.95 is not in the cited row “Group report” nor its SE row
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Experimental group (n = 79) End of the semester M” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Experimental group (n = 79) End of the semester SD” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “Control group (n = 75) Beginning of the semester M” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “Control group (n = 75) Beginning of the semester SD” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[7]` exhibit_column_unreferenced: column “Significance (two-tailed)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Beginning of semester (n = 75) M” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “Beginning of semester (n = 75) SD” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “End of semester (n = 75) M” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[4]` exhibit_column_unreferenced: column “End of semester (n = 75) SD” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[7]` exhibit_column_unreferenced: column “Significance (two-tailed)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].rows[1]` exhibit_row_unreferenced: row “” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[2]` exhibit_row_unreferenced: row “Applications of AI software in assisting case report production” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[3]` exhibit_row_unreferenced: row “” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[4]` exhibit_row_unreferenced: row “” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[5]` exhibit_row_unreferenced: row “” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[6]` exhibit_row_unreferenced: row “” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[7]` exhibit_row_unreferenced: row “” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[8]` exhibit_row_unreferenced: row “” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[9]` exhibit_row_unreferenced: row “” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[10]` exhibit_row_unreferenced: row “” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Sub-item” of Table 5 is never cited although the panel is in use
- **info** `exhibits[Table 7].panels[0].rows[0]` exhibit_row_unreferenced: row “Individual writing” of Table 7 carries coefficients but no estimate cites it
- **info** `exhibits[Table 7].panels[0].rows[1]` exhibit_row_unreferenced: row “Individual writing” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[3]` exhibit_row_unreferenced: row “Group report” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].header[1]` exhibit_column_unreferenced: column “Group” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[3]` exhibit_column_unreferenced: column “M (IQR)” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[4]` exhibit_column_unreferenced: column “SD” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[7]` exhibit_column_unreferenced: column “Significance (two-tailed)” of Table 7 is never cited although the panel is in use
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C2 on O5
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C3 on O6

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 6 of 6
- estimands: 14 in both runs, 0 only here, 0 only in r2
- estimates: 10 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 7/8, arms 42/48
- design cells over 0 runs and the primary: 57 agree, 11 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.identification_strategy`: 'other' by 2 of 3 readings; also none (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].sample_expertise`: 'intermediate' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_expertise`: 'intermediate' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].sample_expertise`: 'intermediate' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[2].sample_population_type`: 'other' by 2 of 3 readings; also students (1)
- `tasks[1].arms[2].sample_expertise`: 3 readings, no majority: not_applicable (1), intermediate (1), not_stated (1)
- `tasks[1].arms[2].ai_role`: 'none' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[2].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[1].arms[2].ai_measure`: None by 2 of 3 readings; also observed_usage (1)
