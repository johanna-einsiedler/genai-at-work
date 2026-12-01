# Split extraction, a trial — Exploring artificial intelligence literacy and the use of ChatGPT and copilot in instruction on nursing academic report writing (1876d49d7eef)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 68,286 input and 54,352 output tokens, about $0.79. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Writing Case Reports and Seminars | Students took a course on writing case reports. They completed a survey on AI literacy (MAILS) at the beginning and end of the semester. Throughout the semester, they completed group case reports. At the end of the semester, they completed an individual writing assessment without the use of any informational tools (which is an unaided post-test and thus not listed as an outcome). | Fourth-year nursing students | p. 3 ✓ “Throughout the semester, the students were required to complete teacher-assigned case reports in traditional Chinese.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Traditional methodologies without AI instruction or tools. | Fourth-year nursing students | 101 | p. 2 ✓ “The remaining two classes, comprising 101 students, formed the control group” | p. 2 ✓ “The remaining two classes, comprising 101 students, formed the control group and were taught using traditional methodologies.” |
| T1 | T1 |  |  | Experimental group | Instruction in fundamental AI concepts and permitted use of ChatGPT and Copilot. | Fourth-year nursing students | 102 | p. 2 ✓ “Two of these classes, consisting of 102 students, were designated as the experimental group” | p. 2 ✓ “Two of these classes, consisting of 102 students, were designated as the experimental group, which received instruction in fundamental AI concepts and integrated AI tools, specifically ChatGPT and Copilot, into their curriculum.” |
| C2 | T1 | yes | no_ai_prior | Experimental group (Beginning of semester) | Prior to receiving AI instruction or utilizing AI tools. | Fourth-year nursing students | 75 | p. 5 ✓ “Beginning of semester (n = 75)” | p. 3 ✓ “The experimental group completed the survey at both the beginning and end of the semester, whereas the control group only participated at the beginning of the study.” |
| C3 | T1 | yes | none | Descriptive reference | No comparison condition (descriptive baseline). | None |  |  | p. 4 ✓ “Students in the experimental group utilized AI software extensively throughout the course, with 89 students responding to the survey, yielding a response rate of 87.25 %.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | AI Literacy | 5-point scale | up | subjective |  | secondary_outcome | worker | Self-assessed via the Meta AI Literacy Scale (MAILS) questionnaire using a 5-point Likert scale. | p. 3 ✓ “The participants rated the items using a 5-point Likert scale ranging from 5 ( strongly agree ) to 1 ( strongly disagree ).” |
| O2 | Create AI | 5-point scale | up | subjective |  | secondary_outcome | worker | Self-assessed via a designated construct of the MAILS instrument using a 5-point Likert scale. | p. 3 ✓ “The MAILS, developed by Carolus et al. (2023) , served as the instrument for measuring AI literacy.” |
| O3 | AI Self-Efficacy | 5-point scale | up | subjective |  | secondary_outcome | worker | Self-assessed via an online questionnaire on a 5-point Likert scale. | p. 3 ✓ “Data were collected using Google Forms for 102 students in the experimental group and 101 in the control group.” |
| O4 | AI Self-Competency | 5-point scale | up | subjective |  | secondary_outcome | worker | Self-assessed via the validated MAILS questionnaire on a 5-point Likert scale. | p. 3 ✓ “The translation was refined and validated through a pilot testing phase conducted by a team comprising two nursing professionals, two information technology experts, and a university professor.” |
| O5 | Group report score | points | up | performance | rating | productivity_quality | output | Scored by instructors evaluating collaborative case reports according to standardized professional guidelines. | p. 3 ✓ “These group reports were assessed using a mixed quantitative and qualitative approach, adhering strictly to the Taiwan Nursing Association ’ s standards to ensure consistent and comprehensive evaluation.” |
| O6 | Use of ChatGPT | percentage | neutral | behaviour |  | adoption_usage | worker | Students self-reported their application of the software via an end-of-semester survey. | p. 6 ✓ “The analysis revealed that students used ChatGPT more frequently than Copilot, particularly in content-heavy sections like the “ Introduction ” and “ Nursing Plan. ”” |
| O7 | Use of Copilot | percentage | neutral | behaviour |  | adoption_usage | worker | Students self-reported their application of the software via an end-of-semester survey. | p. 4 ✓ “Notably, all students (100 %) reported using ChatGPT, while 52.8 % employed Copilot.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | End of semester | ai_vs_no_ai |  | Table 3 | In Task 1, Experimental group versus Control group on AI Literacy, at End of semester. | p. 4 ✓ “Compared with the control group, the experimental group demonstrated significant improvements in all four constructs, as indicated in Table 3 .” |
| E2 | T1 | T1 vs C | O2 | full sample | End of semester | ai_vs_no_ai |  | Table 3 | In Task 1, Experimental group versus Control group on Create AI, at End of semester. | p. 4 ✓ “Specifically, significant differences were discovered in AI Literacy [t(79.75) = 6.084, p < .001], Create AI [t(79.75) = 3.476, p < .01], AI Self-Efficacy [t (79.75) = 5.296, p < .001], and AI Self-Competency [t(79.75) = 7.801, p < .001].” |
| E3 | T1 | T1 vs C | O3 | full sample | End of semester | ai_vs_no_ai |  | Table 3 | In Task 1, Experimental group versus Control group on AI Self-Efficacy, at End of semester. | p. 4 ✓ “Notably, the mean scores of the experimental group were significantly higher than those of the control group, with differences exceeding 0.5 points.” |
| E4 | T1 | T1 vs C | O4 | full sample | End of semester | ai_vs_no_ai |  | Table 3 | In Task 1, Experimental group versus Control group on AI Self-Competency, at End of semester. | p. 4 ✓ “These findings indicate that the AI educational intervention had a significant impact on MAILS outcomes.” |
| E5 | T1 | T1 vs C2 | O1 | full sample | End of semester | pre_vs_post |  | Table 4 | In Task 1, Experimental group versus Experimental group (Beginning of semester) on AI Literacy, at End of semester. | p. 4 ✓ “Paired-samples t- tests were used to analyze the results, which indicated significant improvements in all four constructs, as shown in Table 4 :” |
| E6 | T1 | T1 vs C2 | O2 | full sample | End of semester | pre_vs_post |  | Table 4 | In Task 1, Experimental group versus Experimental group (Beginning of semester) on Create AI, at End of semester. | p. 4 ✓ “AI Literacy [t(75.75) = 5.686, p < .001], Create AI [t(75.75) = 3.076, p < .01], AI Self-Efficacy [t(75.75) = 4.569, p < .001], and AI Self-Competency [t(75.75) = 5.006, p < .001].” |
| E7 | T1 | T1 vs C2 | O3 | full sample | End of semester | pre_vs_post |  | Table 4 | In Task 1, Experimental group versus Experimental group (Beginning of semester) on AI Self-Efficacy, at End of semester. | p. 4 ✓ “The mean scores at the end of the semester were significantly higher than those at the beginning, with differences exceeding 0.5 points.” |
| E8 | T1 | T1 vs C2 | O4 | full sample | End of semester | pre_vs_post |  | Table 4 | In Task 1, Experimental group versus Experimental group (Beginning of semester) on AI Self-Competency, at End of semester. | p. 4 ✓ “These findings indicate that the AI teaching intervention significantly enhanced self-assessment AI literacy and related constructs in the experimental group.” |
| E9 | T1 | T1 vs C | O5 | full sample | End of semester | ai_vs_no_ai |  | Table 7 | In Task 1, Experimental group versus Control group on Group report score, at End of semester. | p. 4 ✓ “Similarly, the end-of-semester group report scores were significantly different, with the experimental group averaging 82.50 compared with 75.42 for the control group [t(12.12) = 3.094, p < .05], as detailed in Table 7 .” |
| E10 | T1 | T1 vs C3 | O6 | full sample | End of semester | other |  | Table 5 | In Task 1, Experimental group versus Descriptive reference on Use of ChatGPT, at End of semester. | p. 4 ✓ “The highest rates of AI usage were observed in the “ Nursing Plan ” (94.4 %) and “ Introduction ” (87.6 %) sections of the case reports.” |
| E11 | T1 | T1 vs C3 | O7 | full sample | End of semester | other |  | Table 5 | In Task 1, Experimental group versus Descriptive reference on Use of Copilot, at End of semester. | p. 4 ✓ “In contrast, AI usage for the “ References ” section was relatively low, as outlined in Table 5 .” |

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
- p. 4 ✓ “The results indicated that the overall Cronbach ’ s alpha for the MAILS questionnaire was 0.933.” — Overall reliability of the MAILS questionnaire.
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
- p. 5 ✓ “The average score for Create AI was 3.19 (SD = 1.07), the lowest among the constructs, highlighting greater variation in student performance.” — Average score and variance for the Create AI construct.
- p. 5 ✓ “The average score for AI Self-efficacy was 3.68, which indicated that the students felt reasonably confident in solving AI-related problems and learning new AI skills.” — Average score for AI Self-efficacy.
- p. 5 ✓ “Finally, the average score for AI Self-Competency was 4.12, which indicated favorable performance in emotional regulation and self-control.” — Average score for AI Self-Competency.
- p. 6 ✓ “In the experimental group, generative AI software was employed in part to produce approximately 20 % of the student reports, revealing a lack of understanding regarding the effective use of prompts in ChatGPT.” — Percentage of student reports produced by generative AI.

## c. The estimates mapped to the estimands

### E1 — In Task 1, Experimental group versus Control group on AI Literacy, at End of semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_mean | main | Table 3, col Experimental group / Control group, row AI literacy | Independent-samples t-test | 75 | 3.71 | 0.526 | 79 | 4.25 | 0.579 |  |  |  | mean_difference | points |  |  | 0.0 | ** | 6.084 |  | p. 5 ✓ “AI literacy \| 4.25 \| 0.579 \| 3.71 \| 0.526 \| 6.084 ** \| 152 \| 0.000 \| 0.98” | p. 4 ✓ “Specifically, significant differences were discovered in AI Literacy [t(79.75) = 6.084, p < .001], Create AI [t(79.75) = 3.476, p < .01], AI Self-Efficacy [t (79.75) = 5.296, p < .001], and AI Self-Competency [t(79.75) = 7.801, p < .001].” |
| E1_d | main | Table 3, col Cohen ' s d, row AI literacy | Cohen's d | 75 | 3.71 | 0.526 | 79 | 4.25 | 0.579 |  | 0.98 | 0.98 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “AI literacy \| 4.25 \| 0.579 \| 3.71 \| 0.526 \| 6.084 ** \| 152 \| 0.000 \| 0.98” |  |

*Why E1_mean is the main estimate:* Main between-group comparison.

### E2 — In Task 1, Experimental group versus Control group on Create AI, at End of semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_mean | main | Table 3, col Experimental group / Control group, row Create AI | Independent-samples t-test | 75 | 2.63 | 0.89 | 79 | 3.18 | 1.052 |  |  |  | mean_difference | points |  |  | 0.001 | * | 3.476 |  | p. 5 ✓ “Create AI \| 3.18 \| 1.052 \| 2.63 \| 0.890 \| 3.476 * \| 152 \| 0.001 \| 0.56” | p. 4 ✓ “Specifically, significant differences were discovered in AI Literacy [t(79.75) = 6.084, p < .001], Create AI [t(79.75) = 3.476, p < .01], AI Self-Efficacy [t (79.75) = 5.296, p < .001], and AI Self-Competency [t(79.75) = 7.801, p < .001].” |
| E2_d | main | Table 3, col Cohen ' s d, row Create AI | Cohen's d | 75 | 2.63 | 0.89 | 79 | 3.18 | 1.052 |  | 0.56 | 0.56 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “Create AI \| 3.18 \| 1.052 \| 2.63 \| 0.890 \| 3.476 * \| 152 \| 0.001 \| 0.56” |  |

*Why E2_mean is the main estimate:* Main between-group comparison.

### E3 — In Task 1, Experimental group versus Control group on AI Self-Efficacy, at End of semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_mean | main | Table 3, col Experimental group / Control group, row AI self-efficacy | Independent-samples t-test | 75 | 3.02 | 0.74 | 79 | 3.68 | 0.792 |  |  |  | mean_difference | points |  |  | 0.0 | ** | 5.296 |  | p. 5 ✓ “AI self-efficacy \| 3.68 \| 0.792 \| 3.02 \| 0.740 \| 5.296 ** \| 152 \| 0.000 \| 0.86” | p. 4 ✓ “Specifically, significant differences were discovered in AI Literacy [t(79.75) = 6.084, p < .001], Create AI [t(79.75) = 3.476, p < .01], AI Self-Efficacy [t (79.75) = 5.296, p < .001], and AI Self-Competency [t(79.75) = 7.801, p < .001].” |
| E3_d | main | Table 3, col Cohen ' s d, row AI self-efficacy | Cohen's d | 75 | 3.02 | 0.74 | 79 | 3.68 | 0.792 |  | 0.86 | 0.86 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “AI self-efficacy \| 3.68 \| 0.792 \| 3.02 \| 0.740 \| 5.296 ** \| 152 \| 0.000 \| 0.86” |  |

*Why E3_mean is the main estimate:* Main between-group comparison.

### E4 — In Task 1, Experimental group versus Control group on AI Self-Competency, at End of semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_mean | main | Table 3, col Experimental group / Control group, row AI self-competency | Independent-samples t-test | 75 | 3.59 | 0.632 | 79 | 4.09 | 0.674 |  |  |  | mean_difference | points |  |  | 0.0 | ** | 7.801 |  | p. 5 ✓ “AI self-competency \| 4.09 \| 0.674 \| 3.59 \| 0.632 \| 7.801 ** \| 152 \| 0.000 \| 0.76” | p. 4 ✓ “Specifically, significant differences were discovered in AI Literacy [t(79.75) = 6.084, p < .001], Create AI [t(79.75) = 3.476, p < .01], AI Self-Efficacy [t (79.75) = 5.296, p < .001], and AI Self-Competency [t(79.75) = 7.801, p < .001].” |
| E4_d | main | Table 3, col Cohen ' s d, row AI self-competency | Cohen's d | 75 | 3.59 | 0.632 | 79 | 4.09 | 0.674 |  | 0.76 | 0.76 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “AI self-competency \| 4.09 \| 0.674 \| 3.59 \| 0.632 \| 7.801 ** \| 152 \| 0.000 \| 0.76” |  |

*Why E4_mean is the main estimate:* Main between-group comparison.

### E5 — In Task 1, Experimental group versus Experimental group (Beginning of semester) on AI Literacy, at End of semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_mean | main | Table 4, col Beginning of semester / End of semester, row AI literacy | Paired-samples t-test | 75 | 3.77 | 0.472 | 75 | 4.28 | 0.566 |  |  |  | mean_difference | points |  |  | 0.0 | ** | 5.686 |  | p. 5 ✓ “AI literacy \| 3.77 \| 0.472 \| 4.28 \| 0.566 \| 5.686 ** \| 74 \| 0.000 \| 0.98” | p. 4 ✓ “Paired-samples t- tests were used to analyze the results, which indicated significant improvements in all four constructs, as shown in Table 4 : AI Literacy [t(75.75) = 5.686, p < .001], Create AI [t(75.75) = 3.076, p < .01], AI Self-Efficacy [t(75.75) = 4.569, p < .001], and AI Self-Competency [t(75.75) = 5.006, p < .001].” |
| E5_d | main | Table 4, col Cohen ' s d, row AI literacy | Cohen's d | 75 | 3.77 | 0.472 | 75 | 4.28 | 0.566 |  | 0.98 | 0.98 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “AI literacy \| 3.77 \| 0.472 \| 4.28 \| 0.566 \| 5.686 ** \| 74 \| 0.000 \| 0.98” |  |

*Why E5_mean is the main estimate:* Main within-group comparison.

### E6 — In Task 1, Experimental group versus Experimental group (Beginning of semester) on Create AI, at End of semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_mean | main | Table 4, col Beginning of semester / End of semester, row Create AI | Paired-samples t-test | 75 | 2.69 | 0.829 | 75 | 3.19 | 1.071 |  |  |  | mean_difference | points |  |  | 0.003 | * | 3.076 |  | p. 5 ✓ “Create AI \| 2.69 \| 0.829 \| 3.19 \| 1.071 \| 3.076 * \| 74 \| 0.003 \| 0.52” | p. 4 ✓ “Paired-samples t- tests were used to analyze the results, which indicated significant improvements in all four constructs, as shown in Table 4 : AI Literacy [t(75.75) = 5.686, p < .001], Create AI [t(75.75) = 3.076, p < .01], AI Self-Efficacy [t(75.75) = 4.569, p < .001], and AI Self-Competency [t(75.75) = 5.006, p < .001].” |
| E6_d | main | Table 4, col Cohen ' s d, row Create AI | Cohen's d | 75 | 2.69 | 0.829 | 75 | 3.19 | 1.071 |  | 0.52 | 0.52 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “Create AI \| 2.69 \| 0.829 \| 3.19 \| 1.071 \| 3.076 * \| 74 \| 0.003 \| 0.52” |  |

*Why E6_mean is the main estimate:* Main within-group comparison.

### E7 — In Task 1, Experimental group versus Experimental group (Beginning of semester) on AI Self-Efficacy, at End of semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_mean | main | Table 4, col Beginning of semester / End of semester, row AI self-efficacy | Paired-samples t-test | 75 | 3.09 | 0.775 | 75 | 3.68 | 0.803 |  |  |  | mean_difference | points |  |  | 0.0 | ** | 4.569 |  | p. 5 ✓ “AI self-efficacy \| 3.09 \| 0.775 \| 3.68 \| 0.803 \| 4.569 ** \| 74 \| 0.000 \| 0.75” | p. 4 ✓ “Paired-samples t- tests were used to analyze the results, which indicated significant improvements in all four constructs, as shown in Table 4 : AI Literacy [t(75.75) = 5.686, p < .001], Create AI [t(75.75) = 3.076, p < .01], AI Self-Efficacy [t(75.75) = 4.569, p < .001], and AI Self-Competency [t(75.75) = 5.006, p < .001].” |
| E7_d | main | Table 4, col Cohen ' s d, row AI self-efficacy | Cohen's d | 75 | 3.09 | 0.775 | 75 | 3.68 | 0.803 |  | 0.75 | 0.75 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “AI self-efficacy \| 3.09 \| 0.775 \| 3.68 \| 0.803 \| 4.569 ** \| 74 \| 0.000 \| 0.75” |  |

*Why E7_mean is the main estimate:* Main within-group comparison.

### E8 — In Task 1, Experimental group versus Experimental group (Beginning of semester) on AI Self-Competency, at End of semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_mean | main | Table 4, col Beginning of semester / End of semester, row AI self-competency | Paired-samples t-test | 75 | 3.62 | 0.56 | 75 | 4.12 | 0.666 |  |  |  | mean_difference | points |  |  | 0.0 | ** | 5.006 |  | p. 5 ✓ “AI self-competency \| 3.62 \| 0.560 \| 4.12 \| 0.666 \| 5.006 ** \| 74 \| 0.000 \| 0.81” | p. 4 ✓ “Paired-samples t- tests were used to analyze the results, which indicated significant improvements in all four constructs, as shown in Table 4 : AI Literacy [t(75.75) = 5.686, p < .001], Create AI [t(75.75) = 3.076, p < .01], AI Self-Efficacy [t(75.75) = 4.569, p < .001], and AI Self-Competency [t(75.75) = 5.006, p < .001].” |
| E8_d | main | Table 4, col Cohen ' s d, row AI self-competency | Cohen's d | 75 | 3.62 | 0.56 | 75 | 4.12 | 0.666 |  | 0.81 | 0.81 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “AI self-competency \| 3.62 \| 0.560 \| 4.12 \| 0.666 \| 5.006 ** \| 74 \| 0.000 \| 0.81” |  |

*Why E8_mean is the main estimate:* Main within-group comparison.

### E9 — In Task 1, Experimental group versus Control group on Group report score, at End of semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_mean | main | Table 7, col Experimental group / Control group, row Group report | Independent-samples t-test | 12 | 75.4 | 5.95 | 12 | 82.5 | 5.27 |  |  |  | mean_difference | points |  |  | 0.005 | * | 3.094 |  | p. 5 ✓ “Group report \| Experimental group \| 12 \| 82.5 (10.0) \| 5.27 \| 3.094 * \| 22 \| 0.005 \| 1.03” | p. 4 ✓ “Similarly, the end-of-semester group report scores were significantly different, with the experimental group averaging 82.50 compared with 75.42 for the control group [t(12.12) = 3.094, p < .05], as detailed in Table 7 .” |
| E9_d | main | Table 7, col Cohen ' s d, row Group report | Cohen's d | 12 | 75.4 | 5.95 | 12 | 82.5 | 5.27 |  | 1.03 | 1.03 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “Group report \| Experimental group \| 12 \| 82.5 (10.0) \| 5.27 \| 3.094 * \| 22 \| 0.005 \| 1.03” |  |

*Why E9_mean is the main estimate:* Main between-group comparison for performance.

### E10 — In Task 1, Experimental group versus Descriptive reference on Use of ChatGPT, at End of semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_mean | main | Table 5, col %, row ChatGPT | Descriptive percentage |  |  |  | 89 | 100.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “ChatGPT \| 89 \| 100” | p. 4 ✓ “Notably, all students (100 %) reported using ChatGPT, while 52.8 % employed Copilot.” |

*Why E10_mean is the main estimate:* Descriptive statistic of AI use.

### E11 — In Task 1, Experimental group versus Descriptive reference on Use of Copilot, at End of semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_mean | main | Table 5, col %, row Copilot | Descriptive percentage |  |  |  | 89 | 52.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Copilot \| 47 \| 52.8” | p. 4 ✓ “Notably, all students (100 %) reported using ChatGPT, while 52.8 % employed Copilot.” |

*Why E11_mean is the main estimate:* Descriptive statistic of AI use.

### Effect estimates in the exhibits that belong to no estimand

- Table 7, row 'Individual writing': Effect of the intervention on individual writing assessment scores

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "quasi_experiment" (p. 2 ✓) |
| identification_strategy | "none" (p. 3 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2023 (p. 2 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 2 ✓) |
| period_end_month | 1 |
| sample_size | 203 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 2 ✓) |
| focus_topic | "other" [proposed: academic report writing and AI literacy] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Quasi-experiment with intact classes assigned to experimental and control groups." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Writing Case Reports and Seminars" |
| task_label | "writing_editing" (p. 3 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "The AI literacy surveys (MAILS) were conducted pre- and post-intervention, and group case reports were written during the semester." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "fourth-year nursing students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Taiwan"] (p. 2 ✓) |
| n_arm | 101 (p. 2 ✓) |
| arm_description | "Traditional methodologies without AI instruction or tools." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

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
| arm_description | "Instruction in fundamental AI concepts and permitted use of ChatGPT and Copilot." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT and Copilot" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Experimental group (Beginning of semester)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "fourth-year nursing students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Taiwan"] (p. 2 ✓) |
| n_arm | 75 (p. 5 ✓) |
| arm_description | "Prior to receiving AI instruction or utilizing AI tools." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Descriptive reference" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "None" (p. 3 ✓) |
| sample_population_type | "other" [proposed: none] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Taiwan"] (p. 2 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No comparison condition (descriptive baseline)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 4 arm(s), 31 result row(s) (11 reference-arm rows, 31 marked main). Quotes found: 111/111.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | AI Literacy | full sample | End of semester | reference | ✓ | 75 | 3.71 | 0.526 |  |  |  | Table 3, col Experimental group / Control group, row AI literacy |
| T1 | T1 | C | AI Literacy | full sample | End of semester | main | ✓ | 79 | 4.25 | 0.579 |  |  | ** | Table 3, col Experimental group / Control group, row AI literacy |
| T1 | T1 | C | AI Literacy | full sample | End of semester | main | ✓ | 79 | 4.25 | 0.579 | 0.98 |  |  | Table 3, col Cohen ' s d, row AI literacy |
| T1 | C |  | Create AI | full sample | End of semester | reference | ✓ | 75 | 2.63 | 0.89 |  |  |  | Table 3, col Experimental group / Control group, row Create AI |
| T1 | T1 | C | Create AI | full sample | End of semester | main | ✓ | 79 | 3.18 | 1.052 |  |  | * | Table 3, col Experimental group / Control group, row Create AI |
| T1 | T1 | C | Create AI | full sample | End of semester | main | ✓ | 79 | 3.18 | 1.052 | 0.56 |  |  | Table 3, col Cohen ' s d, row Create AI |
| T1 | C |  | AI Self-Efficacy | full sample | End of semester | reference | ✓ | 75 | 3.02 | 0.74 |  |  |  | Table 3, col Experimental group / Control group, row AI self-efficacy |
| T1 | T1 | C | AI Self-Efficacy | full sample | End of semester | main | ✓ | 79 | 3.68 | 0.792 |  |  | ** | Table 3, col Experimental group / Control group, row AI self-efficacy |
| T1 | T1 | C | AI Self-Efficacy | full sample | End of semester | main | ✓ | 79 | 3.68 | 0.792 | 0.86 |  |  | Table 3, col Cohen ' s d, row AI self-efficacy |
| T1 | C |  | AI Self-Competency | full sample | End of semester | reference | ✓ | 75 | 3.59 | 0.632 |  |  |  | Table 3, col Experimental group / Control group, row AI self-competency |
| T1 | T1 | C | AI Self-Competency | full sample | End of semester | main | ✓ | 79 | 4.09 | 0.674 |  |  | ** | Table 3, col Experimental group / Control group, row AI self-competency |
| T1 | T1 | C | AI Self-Competency | full sample | End of semester | main | ✓ | 79 | 4.09 | 0.674 | 0.76 |  |  | Table 3, col Cohen ' s d, row AI self-competency |
| T1 | C2 |  | AI Literacy | full sample | End of semester | reference | ✓ | 75 | 3.77 | 0.472 |  |  |  | Table 4, col Beginning of semester / End of semester, row AI literacy |
| T1 | T1 | C2 | AI Literacy | full sample | End of semester | main | ✓ | 75 | 4.28 | 0.566 |  |  | ** | Table 4, col Beginning of semester / End of semester, row AI literacy |
| T1 | T1 | C2 | AI Literacy | full sample | End of semester | main | ✓ | 75 | 4.28 | 0.566 | 0.98 |  |  | Table 4, col Cohen ' s d, row AI literacy |
| T1 | C2 |  | Create AI | full sample | End of semester | reference | ✓ | 75 | 2.69 | 0.829 |  |  |  | Table 4, col Beginning of semester / End of semester, row Create AI |
| T1 | T1 | C2 | Create AI | full sample | End of semester | main | ✓ | 75 | 3.19 | 1.071 |  |  | * | Table 4, col Beginning of semester / End of semester, row Create AI |
| T1 | T1 | C2 | Create AI | full sample | End of semester | main | ✓ | 75 | 3.19 | 1.071 | 0.52 |  |  | Table 4, col Cohen ' s d, row Create AI |
| T1 | C2 |  | AI Self-Efficacy | full sample | End of semester | reference | ✓ | 75 | 3.09 | 0.775 |  |  |  | Table 4, col Beginning of semester / End of semester, row AI self-efficacy |
| T1 | T1 | C2 | AI Self-Efficacy | full sample | End of semester | main | ✓ | 75 | 3.68 | 0.803 |  |  | ** | Table 4, col Beginning of semester / End of semester, row AI self-efficacy |
| T1 | T1 | C2 | AI Self-Efficacy | full sample | End of semester | main | ✓ | 75 | 3.68 | 0.803 | 0.75 |  |  | Table 4, col Cohen ' s d, row AI self-efficacy |
| T1 | C2 |  | AI Self-Competency | full sample | End of semester | reference | ✓ | 75 | 3.62 | 0.56 |  |  |  | Table 4, col Beginning of semester / End of semester, row AI self-competency |
| T1 | T1 | C2 | AI Self-Competency | full sample | End of semester | main | ✓ | 75 | 4.12 | 0.666 |  |  | ** | Table 4, col Beginning of semester / End of semester, row AI self-competency |
| T1 | T1 | C2 | AI Self-Competency | full sample | End of semester | main | ✓ | 75 | 4.12 | 0.666 | 0.81 |  |  | Table 4, col Cohen ' s d, row AI self-competency |
| T1 | C |  | Group report score | full sample | End of semester | reference | ✓ | 12 | 75.4 | 5.95 |  |  |  | Table 7, col Experimental group / Control group, row Group report |
| T1 | T1 | C | Group report score | full sample | End of semester | main | ✓ | 12 | 82.5 | 5.27 |  |  | * | Table 7, col Experimental group / Control group, row Group report |
| T1 | T1 | C | Group report score | full sample | End of semester | main | ✓ | 12 | 82.5 | 5.27 | 1.03 |  |  | Table 7, col Cohen ' s d, row Group report |
| T1 | C3 |  | Use of ChatGPT | full sample | End of semester | reference | ✓ |  |  |  |  |  |  | Table 5, col %, row ChatGPT |
| T1 | T1 | C3 | Use of ChatGPT | full sample | End of semester | main | ✓ | 89 | 100.0 |  |  |  |  | Table 5, col %, row ChatGPT |
| T1 | C3 |  | Use of Copilot | full sample | End of semester | reference | ✓ |  |  |  |  |  |  | Table 5, col %, row Copilot |
| T1 | T1 | C3 | Use of Copilot | full sample | End of semester | main | ✓ | 89 | 52.8 |  |  |  |  | Table 5, col %, row Copilot |

### Checks: 13 failing, 86 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 203 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 75.4 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 5.95 does not appear in its quote
- **fail** `tasks[0].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[5]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[8]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[11]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[14]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[17]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[20]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[23]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[26]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].arms[3].confidence.arm` low_confidence: Descriptive baseline derived from the schema rather than actual participants.
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 79 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 79 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 79 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 79 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 79 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 79 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 79 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 79 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 89 is on the cited page but not in the quote
- **warn** `estimates[E1_mean]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'Experimental group / Control group', 'row': 'AI literacy', 'page': 5}
- **warn** `estimates[E2_mean]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'Experimental group / Control group', 'row': 'Create AI', 'page': 5}
- **warn** `estimates[E3_mean]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'Experimental group / Control group', 'row': 'AI self-efficacy', 'page': 5}
- **warn** `estimates[E4_mean]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'Experimental group / Control group', 'row': 'AI self-competency', 'page': 5}
- **warn** `estimates[E9_mean]` number_not_in_source_row: mean_ref = 75.4 is not in the cited row “Group report” nor its SE row
- **warn** `estimates[E9_mean]` number_not_in_source_row: sd_ref = 5.95 is not in the cited row “Group report” nor its SE row
- **warn** `estimates[E9_d]` number_not_in_source_row: mean_ref = 75.4 is not in the cited row “Group report” nor its SE row
- **warn** `estimates[E9_d]` number_not_in_source_row: sd_ref = 5.95 is not in the cited row “Group report” nor its SE row
- **warn** `estimates[E10_mean]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': '%', 'row': 'ChatGPT', 'page': 5}
- **warn** `estimates[E11_mean]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': '%', 'row': 'Copilot', 'page': 5}
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Experimental group (n = 79) End of the semester M” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Experimental group (n = 79) End of the semester SD” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “Control group (n = 75) Beginning of the semester M” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “Control group (n = 75) Beginning of the semester SD” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[7]` exhibit_column_unreferenced: column “Significance (two-tailed)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “Beginning of semester (n = 75) SD” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “End of semester (n = 75) M” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[4]` exhibit_column_unreferenced: column “End of semester (n = 75) SD” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[7]` exhibit_column_unreferenced: column “Significance (two-tailed)” of Table 4 is never cited although the panel is in use
- **info** `exhibits[Table 7].panels[0].rows[0]` exhibit_row_unreferenced: row “Individual writing” of Table 7 carries coefficients but no estimate cites it
- **info** `exhibits[Table 7].panels[0].rows[1]` exhibit_row_unreferenced: row “Individual writing” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[3]` exhibit_row_unreferenced: row “Group report” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].header[3]` exhibit_column_unreferenced: column “M (IQR)” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[4]` exhibit_column_unreferenced: column “SD” of Table 7 is never cited although the panel is in use
- **warn** `exhibits[Table 7].panels[0].header[7]` exhibit_column_unreferenced: column “Significance (two-tailed)” of Table 7 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O3
- **info** `estimates[E1_mean]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E1_d]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E2_mean]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 7 of 7
- estimands: 11 in both runs, 0 only here, 0 only in r2
- estimates: 20 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 3/4, arms 32/32
- design cells over 0 runs and the primary: 47 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also writing_editing (1)
- `tasks[0].arms[3].sample_population_type`: 'other' by 2 of 3 readings; also students (1)
- `tasks[0].arms[3].sample_expertise`: 'not_applicable' by 2 of 3 readings; also intermediate (1)
