# Split extraction, a trial — AI-Powered Conversational Interfaces in Higher Education: An Experimental Comparison of Chatbots and Traditional Websites for Information Seeking (nd8a5bdfffca)

Four passes run 2026-12-03 05:33 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 119,531 input and 80,879 output tokens, about $1.21. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Information-Seeking Task | Participants were asked to locate five specific pieces of information about a sport management program using either a traditional website or an AI-powered conversational chatbot. | Young adults aged 18-25 recruited through Prolific | p. 8 ✓ “Participants in both conditions completed identical information-seeking tasks using the interface to which they were randomly assigned.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Traditional Website | A traditional, functional working copy of a sport management program website. | Young adults aged 18-25 | 144 | p. 7 ✓ “Out of those 299, 144 were assigned to the traditional website condition and 155 were assigned to the AI-powered conversational interface condition.” | p. 9 ✓ “The website supported searching through the browser’s Find function.” |
| T1 | T1 |  |  | AI Chatbot | An AI-powered conversational interface (powered by GPT-4o) answering from study-specific knowledge base. | Young adults aged 18-25 | 155 | p. 7 ✓ “Out of those 299, 144 were assigned to the traditional website condition and 155 were assigned to the AI-powered conversational interface condition.” | p. 9 ✓ “All chatbot participants used the same model and source material, and each began a new conversation.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Perceived Ease of Use | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported on a multi-item 7-point Likert scale. | p. 9 ✓ “Perceived usefulness (PU; four items) and perceived ease of use (PEOU; four items) were adapted from van der Heijden (2004).” |
| O2 | Perceived Usefulness | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported on a multi-item 7-point Likert scale. | p. 10 ✓ “All perceptual measures were assessed using 7-point Likert-type scales, with higher scores representing greater levels of the respective construct.” |
| O3 | Attitude Toward Use | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported on a multi-item 7-point Likert scale. | p. 9 ✓ “Attitude towards use (three items) and behavioral intention (three items) were based on the work of Venkatesh et al. (2003).” |
| O4 | Behavioral Intention | 7-point scale | up | subjective |  | adoption_usage | worker | Self-reported on a multi-item 7-point Likert scale. | p. 13 ✓ “Behavioral intention was the only perceptual outcome that did not significantly differ between the two groups.” |
| O5 | Utilitarian Value | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported on a multi-item 7-point Likert scale. | p. 10 ✓ “Utilitarian and hedonic value were measured using Voss et al.’s (2003) Hedonic/Utilitarian (HEDUT) Attitudes scale.” |
| O6 | Hedonic Value | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported on a multi-item 7-point Likert scale. | p. 10 ✓ “HEDUT consists of five items assessing utilitarian value and five items assessing hedonic value.” |
| O7 | Word-of-Mouth Intentions | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported on a multi-item 7-point Likert scale. | p. 10 ✓ “Word-of-mouth intentions (WOM; three items) were adapted from Goebert and Greenhalgh (2020) and their investigation of augmented reality use within sport marketing.” |
| O8 | Task Completion Time | seconds | down | performance | duration | productivity_time | worker | Elapsed time from starting the task page until submission of the final answer. | p. 10 ✓ “Task-completion time was measured in seconds, beginning when participants entered the interaction page and ending when they submitted the final answer to the five information-seeking tasks on that page.” |
| O9 | Objective Task Accuracy - Overall | percentage points | up | performance | pass_rate | productivity_quality | output | Percentage of responses correctly matched with the program information key across the 5 tasks. | p. 10 ✗ “Objective task accuracy was determined from responses to the five information-seeking questions.” |
| O10 | Objective Task Accuracy - Internship Hours Required | percentage points | up | performance | pass_rate | productivity_quality | output | Proportion of correct responses to the internship hours required task. | p. 9 ✓ “Participants were asked to locate information related to five areas of the sport management program: internship requirements, the Sport Management Majors Club contact, the maximum number of attempts allowed per course, the appropriate contact for course overrides, and the number of credit hours required to complete the program.” |
| O11 | Objective Task Accuracy - Sport Management Majors Club Contact | percentage points | up | performance | pass_rate | productivity_quality | output | Proportion of correct responses to the club contact task. | p. 15 ✓ “Objective task accuracy represents the number and percentage of participants who correctly completed each of the five information-seeking tasks.” |
| O12 | Objective Task Accuracy - Maximum Attempts per Course | percentage points | up | performance | pass_rate | productivity_quality | output | Proportion of correct responses to the maximum attempts per course task. | p. 14 ✓ “Task-specific estimates favored the chatbot on four questions and the website on the course override contact question.” |
| O13 | Objective Task Accuracy - Course Overrides Contact | percentage points | up | performance | pass_rate | productivity_quality | output | Proportion of correct responses to the course overrides contact task. | p. 19 ✓ “Participants using the website were more successful when locating the appropriate contact for course overrides.” |
| O14 | Objective Task Accuracy - Program Completion Hours | percentage points | up | performance | pass_rate | productivity_quality | output | Proportion of correct responses to the program completion hours task. | p. 11 ✓ “During coding, correct numerical answers and either the correct name or email address for contact questions were accepted.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 4 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Ease of Use, for full sample. | p. 13 ✓ “Participants in the chatbot condition reported significantly greater perceived ease of use (M = 5.76, SD = 1.00) than those in the website condition (M = 4.91, SD = 1.32)” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Usefulness, for full sample. | p. 13 ✓ “Perceived usefulness was also significantly higher for the chatbot group (M = 5.31, SD = 1.25) than the website group (M = 4.77, SD = 1.28)” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 4 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Attitude Toward Use, for full sample. | p. 13 ✓ “Participants using the chatbot reported more favorable attitudes toward use (M = 4.79, SD = 1.58) than participants using the website (M = 3.62, SD = 1.55)” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 4 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Behavioral Intention, for full sample. | p. 13 ✓ “Although behavioral intention was higher among participants in the chatbot condition (M = 5.00, SD = 1.52) than those in the website condition (M = 4.69, SD = 1.39)” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 4 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Utilitarian Value, for full sample. | p. 13 ✓ “Participants in the chatbot condition reported greater utilitarian value (M = 5.44, SD = 1.19) than those in the website condition (M = 4.98, SD = 1.39)” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 4 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Hedonic Value, for full sample. | p. 13 ✓ “Similarly, hedonic value was significantly higher for the chatbot group (M = 4.29, SD = 1.50) than the website group (M = 3.29, SD = 1.58)” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 4 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Word-of-Mouth Intentions, for full sample. | p. 13 ✓ “Finally, participants using the chatbot reported greater word-of-mouth intentions (M = 4.74, SD = 1.58) than participants using the website (M = 4.14, SD = 1.54)” |
| E8 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 4 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Task Completion Time, for full sample. | p. 13 ✓ “Participants using the chatbot completed the information-seeking tasks in an average of 312.05 s (SD = 212.37), compared with 505.22 s (SD = 310.01) for participants using the website” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 5 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Overall, for full sample. | p. 14 ✓ “Chatbot participants correctly answered 95.6% of the questions, compared with 78.5% for website participants.” |
| E10 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 5 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Internship Hours Required, for full sample. | p. 14 ✓ “Chatbot Group n (%) Difference (Percentage Points” |
| E11 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 5 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Sport Management Majors Club Contact, for full sample. | p. 14 ✓ “Sport Management Majors Club Contact Kalia Dubois 126 (87.5%) 153 (98.7%) +11.2” |
| E12 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 5 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Maximum Attempts per Course, for full sample. | p. 14 ✓ “Maximum Attempts per Course 2 133 (92.4%) 154 (99.4%) +7” |
| E13 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 5 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Course Overrides Contact, for full sample. | p. 14 ✓ “Course Overrides Contact Jessica Wallace 139 (96.5%) 132 (85.2%) −11.3” |
| E14 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 5 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Program Completion Hours, for full sample. | p. 15 ✓ “Program Completion Hours 120 111 (77.1%) 150 (96.8%) +19.7” |
| E15 | T1 | T1 vs C | O1 | higher vs lower optimism |  | interaction |  | Table 6 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Ease of Use, for higher vs lower optimism. | p. 15 ✓ “There were significant interaction effects found for perceived ease of use (B = 0.342, SE = 0.128, t = 2.67, p = 0.016)” |
| E16 | T1 | T1 vs C | O2 | higher vs lower optimism |  | interaction |  | Table 6 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Usefulness, for higher vs lower optimism. | p. 15 ✓ “perceived usefulness (B = 0.615, SE = 0.133, t = 4.64, p < 0.001)” |
| E17 | T1 | T1 vs C | O3 | higher vs lower optimism |  | interaction |  | Table 6 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Attitude Toward Use, for higher vs lower optimism. | p. 15 ✓ “attitude toward use (B = 0.708, SE = 0.161, t = 4.40, p < 0.001)” |
| E18 | T1 | T1 vs C | O4 | higher vs lower optimism |  | interaction |  | Table 6 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Behavioral Intention, for higher vs lower optimism. | p. 15 ✓ “and behavioral intention (B = 0.788, SE = 0.150, t = 5.27, p < 0.001).” |
| E19 | T1 | T1 vs C | O1 | higher vs lower innovativeness |  | interaction |  | Table 6 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Ease of Use, for higher vs lower innovativeness. | p. 16 ✓ “Innovativeness scores did not significantly moderate the effect of interface type on perceived ease of use (B = 0.235, SE = 0.128, t = 1.84, p = 0.067).” |
| E20 | T1 | T1 vs C | O2 | higher vs lower innovativeness |  | interaction |  | Table 6 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Usefulness, for higher vs lower innovativeness. | p. 16 ✓ “However, significant interaction effects were found for perceived usefulness (B = 0.449, SE = 0.136, t = 3.31, p = 0.004)” |
| E21 | T1 | T1 vs C | O3 | higher vs lower innovativeness |  | interaction |  | Table 6 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Attitude Toward Use, for higher vs lower innovativeness. | p. 16 ✓ “attitude toward use (B = 0.552, SE = 0.166, t = 3.33, p = 0.004)” |
| E22 | T1 | T1 vs C | O4 | higher vs lower innovativeness |  | interaction |  | Table 6 | In Information-Seeking Task, AI Chatbot versus Traditional Website on Behavioral Intention, for higher vs lower innovativeness. | p. 16 ✓ “and behavioral intention (B = 0.669, SE = 0.152, t = 4.39, p < 0.001).” |

## b. The exhibits as printed

### Table 1 (p. 8) — Sample Demographics.

Cells found on the page: 18/18 (table_cells).

|  |  |  |
|---|---|---|
| Age | Mean | 22.87 |
|  | Std. Dev. | 1.79 |
|  | Range | 18–25 |
|  | Median | 23 |
| Education | Undergraduate degree | 125 (41.8%) |
|  | High school diploma/A-levels | 109 (36.5%) |
|  | Technical/community college | 32 (10.7%) |
|  | Graduate degree | 22 (7.4%) |
|  | Secondary education (GED/GCSE) | 5 (1.7%) |
|  | No formal qualifications | 4 (1.3%) |
|  | Doctorate degree | 2 (0.7%) |
| Sex | Female | 173 (57.9%) |
|  | Male | 126 (42.1%) |
| Ethnicity | White | 152 (50.8%) |
|  | Asian | 62 (20.7%) |
|  | Black | 39 (13.0%) |
|  | Mixed | 28 (9.4%) |
|  | Other | 18 (6.0%) |

*Notes:* Note. N = 299. Percentages may not total 100 due to rounding.

### Table 2 (p. 10) — Internal Consistency Reliability of Study Constructs.

Cells found on the page: 18/18 (table_cells).

| Construct | Items | Cronbach’s 𝛂 |
|---|---|---|
| Perceived Ease of Use (PEOU) | 4 | 0.882 |
| Perceived Usefulness (PU) | 4 | 0.893 |
| Attitude | 3 | 0.933 |
| Behavioral Intention | 3 | 0.897 |
| Word-of-Mouth (WOM) | 3 | 0.942 |
| Utilitarian Value (UT) | 5 | 0.898 |
| Hedonic Value (HED) | 5 | 0.965 |
| Optimism | 5 | 0.839 |
| Innovativeness | 5 | 0.804 |

*Notes:* Note. Cronbach’s alpha (α) values represent internal consistency reliability for each multi-item construct. All scales exceeded the recommended threshold of 0.70, indicating acceptable to excellent reliability.

### Table 3 (p. 13) — Descriptive Statistics, Internal Consistency Reliability, and Pearson Correlations Among Study Variables (N = 299).

Cells found on the page: 60/60 (table_cells).

| Variable | M | SD | 𝛂 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Innovativeness | 5.03 | 1.04 | 0.804 | — |  |  |  |  |  |  |  |  |
| 2. Optimism | 5.09 | 1.03 | 0.839 | 0.697 ** | — |  |  |  |  |  |  |  |
| 3. Perceived Ease of Use | 5.35 | 1.24 | 0.882 | 0.198 ** | 0.190 ** | — |  |  |  |  |  |  |
| 4. Perceived Usefulness | 5.05 | 1.29 | 0.893 | 0.234 ** | 0.292 ** | 0.771 ** | — |  |  |  |  |  |
| 5. Attitude Toward Use | 4.22 | 1.67 | 0.933 | 0.277 ** | 0.347 ** | 0.681 ** | 0.771 ** | — |  |  |  |  |
| 6. Behavioral Intention | 4.85 | 1.46 | 0.897 | 0.274 ** | 0.314 ** | 0.612 ** | 0.752 ** | 0.747 ** | — |  |  |  |
| 7. Utilitarian Value | 5.22 | 1.31 | 0.898 | 0.177 ** | 0.251 ** | 0.721 ** | 0.819 ** | 0.745 ** | 0.773 ** | — |  |  |
| 8. Hedonic Value | 3.81 | 1.61 | 0.965 | 0.221 ** | 0.241 ** | 0.592 ** | 0.664 ** | 0.823 ** | 0.657 ** | 0.723 ** | — |  |
| 9. Word-of-Mouth Intentions | 4.45 | 1.59 | 0.942 | 0.283 ** | 0.357 ** | 0.677 ** | 0.774 ** | 0.820 ** | 0.831 ** | 0.806 ** | 0.754 ** | — |

*Notes:* Note. Values below the diagonal are Pearson product-moment correlation coefficients. Cronbach’s alpha (α) coefficients are reported in the fourth column. M = mean; SD = standard deviation. ** p < 0.01.

### Table 4 (p. 14) — Results of Welch Independent-Samples t Tests Comparing Website and AI-Powered Conversational Interface Conditions.

Cells found on the page: 56/56 (table_cells).

| Outcome Variable | Website M (SD) | Chatbot M (SD) | Welch’s t | df | p | Cohen’s d | Mean Difference [95% CI] | Decision |
|---|---|---|---|---|---|---|---|---|
| Subjective Outcomes |  |  |  |  |  |  |  |  |
| Perceived Ease of Use | 4.91 (1.32) | 5.76 (1.00) | 6.24 | 266.36 | <0.001 | 0.73 | 0.85 [0.58, 1.12] | Supported |
| Perceived Usefulness | 4.77 (1.28) | 5.31 (1.25) | 3.72 | 294.13 | <0.001 | 0.43 | 0.55 [0.26, 0.83] | Supported |
| Attitude Toward Use | 3.62 (1.55) | 4.79 (1.58) | 6.43 | 295.97 | <0.001 | 0.74 | 1.16 [0.81, 1.52] | Supported |
| Behavioral Intention | 4.69 (1.39) | 5.00 (1.52) | 1.90 | 296.95 | 0.058 | 0.22 | 0.32 [−0.01, 0.65] | Not Supported |
| Utilitarian Value | 4.98 (1.39) | 5.44 (1.19) | 3.07 | 282.57 | 0.005 | 0.36 | 0.46 [0.17, 0.76] | Supported |
| Hedonic Value | 3.29 (1.58) | 4.29 (1.50) | 5.60 | 292.24 | <0.001 | 0.65 | 1.00 [0.65, 1.35] | Supported |
| Word-of-Mouth Intentions | 4.14 (1.54) | 4.74 (1.58) | 3.29 | 296.44 | 0.003 | 0.38 | 0.59 [0.24, 0.95] | Supported |
| Objective Performance Outcomes |  |  |  |  |  |  |  |  |
| Task Completion Time (seconds) | 505.22 (310.01) | 312.05 (212.37) | −6.24 | 250.64 | <0.001 | −0.73 | −193.18 [−254.15, −132.21] | Supported |

*Notes:* Note. Welch independent-samples t tests were conducted for all subjective outcome measures. Cohen’s d values represent standardized mean differences. Holm-adjusted p values are reported for the seven subjective outcomes; the task-completion-time p value is unadjusted. Positive effect sizes indicate higher scores for the chatbot condition. Lower task completion times indicate greater efficiency. Mean differences are calculated as chatbot minus website. Confidence intervals are pointwise 95% Welch intervals and are not adjusted for multiple comparisons.

### Table 5 (p. 14) — Objective Information-Seeking Task Accuracy by Experimental Condition.

Cells found on the page: 21/21 (table_cells).

| Information-Seeking Task | Correct Answer | Website Group n (%) | Chatbot Group n (%) | Difference (Percentage Points) | Better Performing Condition |
|---|---|---|---|---|---|
| Internship Hours Required | 450 | 56 (38.9%) | 152 (98.1%) | +59.2 | Chatbot |
| Sport Management Majors Club Contact | Kalia Dubois | 126 (87.5%) | 153 (98.7%) | +11.2 | Chatbot |
| Maximum Attempts per Course | 2 | 133 (92.4%) | 154 (99.4%) | +7 | Chatbot |
| Course Overrides Contact | Jessica Wallace | 139 (96.5%) | 132 (85.2%) | −11.3 | Website |
| Program Completion Hours | 120 | 111 (77.1%) | 150 (96.8%) | +19.7 | Chatbot |
| Overall Accuracy | — | 565 / 720 (78.5%) | 741 / 775 (95.6%) | +17.1 | Chatbot |

*Notes:* Note. Objective task accuracy represents the number and percentage of participants who correctly completed each of the five information-seeking tasks. Overall accuracy was calculated by dividing the total number of correct responses across all five tasks by the total number of possible correct responses within each experimental condition (Website: 565/720; Chatbot: 741/775).

### Table 6 (p. 15) — Results of Moderated Regression Analyses Examining the Effects of Technology Readiness on User Outcomes.

Cells found on the page: 32/32 (table_cells).

| Outcome Variable | Moderator | B | SE | t | Holm-Adjusted p | Summary of Results | Decision |
|---|---|---|---|---|---|---|---|
| Perceived Ease of Use | Optimism | 0.342 | 0.128 | 2.67 | 0.016 | Optimism positively moderated the effect. | Supported |
| Perceived Usefulness | Optimism | 0.615 | 0.133 | 4.64 | <0.001 | Optimism positively moderated the effect. | Supported |
| Attitude Toward Use | Optimism | 0.708 | 0.161 | 4.40 | <0.001 | Optimism positively moderated the effect. | Supported |
| Behavioral Intention | Optimism | 0.788 | 0.150 | 5.27 | <0.001 | Optimism positively moderated the effect. | Supported |
| Perceived Ease of Use | Innovativeness | 0.235 | 0.128 | 1.84 | 0.067 | No significant moderating effect. | Not Supported |
| Perceived Usefulness | Innovativeness | 0.449 | 0.136 | 3.31 | 0.004 | Innovativeness positively moderated the effect. | Supported |
| Attitude Toward Use | Innovativeness | 0.552 | 0.166 | 3.33 | 0.004 | Innovativeness positively moderated the effect. | Supported |
| Behavioral Intention | Innovativeness | 0.669 | 0.152 | 4.39 | <0.001 | Innovativeness positively moderated the effect. | Supported |

*Notes:* Note. Moderated multiple regression analyses were conducted to examine whether optimism and innovativeness strengthened the relationship between interface type (website vs. AI-powered conversational interface) and user outcomes. Unstandardized regression coefficients (B) are reported. Holm-adjusted p values account for the eight interaction tests. Hypothesis decisions are based on the adjusted values. Positive interaction coefficients indicate that the chatbot–website difference became more favorable to the chatbot as the moderator increased.

### Figure 1 (p. 4) — Figure 1. Conceptual Model of Interface Effects and Technology Readiness Moderation. Note. Solid arrows represent proposed interface effects. Dashed arrows represent moderation of the interface effects on the four technology-acceptance outcomes. Optimism and innovativeness were examined in separate models. Arrows depict hypotheses, not statistical significance or mediation.

A conceptual flow diagram showing proposed hypotheses effects and moderations between constructs, containing no plotted numbers or statistics.

### Figure 2 (p. 8) — Figure 2. Panel (a) presents the traditional website used in the study, and Panel (b) presents the AI-powered conversational interface used in the study. Participants in both conditions completed identical information-seeking tasks using the interface to which they were randomly assigned.

Screenshots illustrating the design of the traditional website and the conversational chatbot interface, with no estimated numerical effects or data plots.

### Numbers stated in the text

- p. 7 ✓ “A total of 302 participants took part in the study. Three participants were removed prior to analysis because they did not complete the experimental information-seeking task as intended.” — Total sample size and participant exclusions.
- p. 7 ✓ “The removal of these three participants resulted in a final sample of 299. Out of those 299, 144 were assigned to the traditional website condition and 155 were assigned to the AI-powered conversational interface condition.” — Final sample size and group allocation.
- p. 7 ✓ “The age range of participants in this study was from 18 to 25 years old, with a mean age of 22.9 years.” — Age demographics of the participant sample.
- p. 7 ✓ “The sample had a relatively even gender distribution, with approximately 58% identifying as female and 42% as male.” — Gender distribution of the sample.
- p. 7 ✓ “The sample included 51% identifying as White, 21% Asian, 13% Black, 9% Mixed Race, and 6% Other.” — Racial demographics of the sample.
- p. 10 ✓ “In the current study, all nine multi-item measures demonstrated acceptable internal consistency, with Cronbach’s alpha coefficients ranging from 0.804 to 0.965 (see Table 2).” — Internal consistency reliability scores for the study measures.
- p. 12 ✓ “No significant differences were found for optimism, t(295.78) = 1.31, p = 0.190, d = 0.15, or innovativeness, t(294.44) = 1.03, p = 0.304, d = 0.12.” — Results showing no baseline differences in technology readiness between groups.
- p. 12 ✓ “Box’s test indicated that the covariance matrices differed between conditions, M = 66.69, approximate χ2 (28) = 65.03, p < 0.001.” — Assumption check results for the covariance matrices.
- p. 12 ✓ “The overall multivariate effect of interface type was significant, Wilks’ Λ = 0.758, F(7, 291) = 13.24, p < 0.001, partial η2 = 0.242.” — Results of the one-way MANOVA regarding the effect of interface type.
- p. 12 ✓ “Model fit indices were χ2 (593) = 1379.41, p < 0.001, CFI = 0.926, TLI = 0.916, RMSEA = 0.067, and SRMR = 0.050.” — Fit indices from the confirmatory factor analysis of the measurement structure.
- p. 12 ✓ “Standardized factor loadings ranged from 0.587 to 0.946, and composite reliability ranged from 0.819 to 0.965.” — Ranges for factor loadings and composite reliability in the measurement model.
- p. 12 ✓ “Average variance extracted exceeded 0.50 for eight constructs but was slightly below this benchmark for innovativeness (0.477).” — Average variance extracted scores across constructs.
- p. 13 ✓ “Participants in the chatbot condition reported significantly greater perceived ease of use (M = 5.76, SD = 1.00) than those in the website condition (M = 4.91, SD = 1.32), t(266.36) = 6.24, p < 0.001, d = 0.73, supporting H1.” — Difference between groups on perceived ease of use.
- p. 13 ✓ “Perceived usefulness was also significantly higher for the chatbot group (M = 5.31, SD = 1.25) than the website group (M = 4.77, SD = 1.28), t(294.13) = 3.72, p < 0.001, d = 0.43, supporting H2.” — Difference between groups on perceived usefulness.
- p. 13 ✓ “Participants using the chatbot reported more favorable attitudes toward use (M = 4.79, SD = 1.58) than participants using the website (M = 3.62, SD = 1.55), t(295.97) = 6.43, p < 0.001, d = 0.74, supporting H3.” — Difference between groups on attitude toward use.
- p. 13 ✓ “Although behavioral intention was higher among participants in the chatbot condition (M = 5.00, SD = 1.52) than those in the website condition (M = 4.69, SD = 1.39), the difference was not one of statistical significance, t(296.95) = 1.90, p = 0.058, d = 0.22.” — Comparison of behavioral intention between groups.
- p. 13 ✓ “Participants in the chatbot condition reported greater utilitarian value (M = 5.44, SD = 1.19) than those in the website condition (M = 4.98, SD = 1.39), t(282.57) = 3.07, p = 0.005, d = 0.36, supporting H7.” — Difference between groups on reported utilitarian value.
- p. 13 ✓ “Similarly, hedonic value was significantly higher for the chatbot group (M = 4.29, SD = 1.50) than the website group (M = 3.29, SD = 1.58), t(292.24) = 5.60, p < 0.001, d = 0.65, supporting H8.” — Difference between groups on reported hedonic value.
- p. 13 ✓ “Finally, participants using the chatbot reported greater word-of-mouth intentions (M = 4.74, SD = 1.58) than participants using the website (M = 4.14, SD = 1.54), t(296.44) = 3.29, p = 0.003, d = 0.38, H9 is supported.” — Difference between groups on word-of-mouth intentions.
- p. 13 ✓ “Participants using the chatbot completed the information-seeking tasks in an average of 312.05 s (SD = 212.37), compared with 505.22 s (SD = 310.01) for participants using the website, t(250.64) = −6.24, p < 0.001, d = −0.73.” — Difference between groups on average task completion time.
- p. 13 ✓ “In terms of real time, chatbot participants completed the tasks approximately 193 s, or 3.2 min, faster on average than those using the traditional website.” — Real-time average difference in task completion between conditions.
- p. 13 ✓ “Median completion times were 261.71 s (IQR = 162.51) for chatbot participants and 406.22 s (IQR = 305.39) for website participants.” — Median task completion times for the interface groups.
- p. 13 ✓ “The difference remained significant after log transformation, t(296.90) = −8.13, p < 0.001.” — Significance of the task completion time difference following log transformation.
- p. 14 ✓ “The accuracy analysis included 1495 responses from 299 participants. Chatbot participants correctly answered 95.6% of the questions, compared with 78.5% for website participants.” — Overall accuracy percentages per condition.
- p. 14 ✓ “Chatbot participants had higher odds of a correct answer after accounting for task and repeated responses (OR = 7.84, 95% CI [4.95, 12.42], p < 0.001), supporting H5 overall.” — Odds ratio indicating greater objective accuracy for the chatbot.
- p. 14 ✓ “The interface-by-task interaction was significant, χ2 (4) = 109.85, p < 0.001.” — Significance of the interface-by-task interaction effect.
- p. 14 ✓ “Task-specific estimates favored the chatbot on four questions and the website on the course override contact question.” — Distribution of task success by interface group.
- p. 15 ✓ “There were significant interaction effects found for perceived ease of use (B = 0.342, SE = 0.128, t = 2.67, p = 0.016), perceived usefulness (B = 0.615, SE = 0.133, t = 4.64, p < 0.001), attitude toward use (B = 0.708, SE = 0.161, t = 4.40, p < 0.001), and behavioral intention (B = 0.788, SE = 0.150, t = 5.27, p < 0.001).” — Statistics showing optimism significantly moderated the interface effect across multiple outcomes.
- p. 16 ✓ “Innovativeness scores did not significantly moderate the effect of interface type on perceived ease of use (B = 0.235, SE = 0.128, t = 1.84, p = 0.067).” — Results indicating innovativeness did not moderate perceived ease of use.
- p. 16 ✓ “However, significant interaction effects were found for perceived usefulness (B = 0.449, SE = 0.136, t = 3.31, p = 0.004), attitude toward use (B = 0.552, SE = 0.166, t = 3.33, p = 0.004), and behavioral intention (B = 0.669, SE = 0.152, t = 4.39, p < 0.001).” — Statistics indicating innovativeness moderated multiple subjective outcomes.

## c. The estimates mapped to the estimands

### E1 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Ease of Use, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Perceived Ease of Use | Welch independent-samples t test |  | 4.91 | 1.32 |  | 5.76 | 1.0 |  | 0.85 | 0.85 | mean_difference | points |  | [0.58, 1.12] | 0.001 | <0.001 | 6.24 |  | p. 14 ✓ “Perceived Ease of Use \| 4.91 (1.32) \| 5.76 (1.00) \| 6.24 \| 266.36 \| <0.001 \| 0.73 \| 0.85 [0.58, 1.12] \| Supported” | p. 13 ✓ “Participants in the chatbot condition reported significantly greater perceived ease of use (M = 5.76, SD = 1.00) than those in the website condition (M = 4.91, SD = 1.32), t(266.36) = 6.24, p < 0.001, d = 0.73, supporting H1.” |
| E1_d | supporting | Table 4, panel Subjective Outcomes, col Cohen’s d, row Perceived Ease of Use | Cohen's d standardized difference |  | 4.91 | 1.32 |  | 5.76 | 1.0 |  | 0.73 | 0.73 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “Perceived Ease of Use \| 4.91 (1.32) \| 5.76 (1.00) \| 6.24 \| 266.36 \| <0.001 \| 0.73 \| 0.85 [0.58, 1.12] \| Supported” | p. 13 ✓ “Participants in the chatbot condition reported significantly greater perceived ease of use (M = 5.76, SD = 1.00) than those in the website condition (M = 4.91, SD = 1.32), t(266.36) = 6.24, p < 0.001, d = 0.73, supporting H1.” |

*Why E1_main is the main estimate:* Main results table for subjective outcomes.

### E2 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Usefulness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Perceived Usefulness | Welch independent-samples t test |  | 4.77 | 1.28 |  | 5.31 | 1.25 |  | 0.55 | 0.55 | mean_difference | points |  | [0.26, 0.83] | 0.001 | <0.001 | 3.72 |  | p. 14 ✓ “Perceived Usefulness \| 4.77 (1.28) \| 5.31 (1.25) \| 3.72 \| 294.13 \| <0.001 \| 0.43 \| 0.55 [0.26, 0.83] \| Supported” | p. 13 ✓ “Perceived usefulness was also significantly higher for the chatbot group (M = 5.31, SD = 1.25) than the website group (M = 4.77, SD = 1.28), t(294.13) = 3.72, p < 0.001, d = 0.43, supporting H2.” |
| E2_d | supporting | Table 4, panel Subjective Outcomes, col Cohen’s d, row Perceived Usefulness | Cohen's d standardized difference |  | 4.77 | 1.28 |  | 5.31 | 1.25 |  | 0.43 | 0.43 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “Perceived Usefulness \| 4.77 (1.28) \| 5.31 (1.25) \| 3.72 \| 294.13 \| <0.001 \| 0.43 \| 0.55 [0.26, 0.83] \| Supported” | p. 13 ✓ “Perceived usefulness was also significantly higher for the chatbot group (M = 5.31, SD = 1.25) than the website group (M = 4.77, SD = 1.28), t(294.13) = 3.72, p < 0.001, d = 0.43, supporting H2.” |

*Why E2_main is the main estimate:* Main results table for subjective outcomes.

### E3 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Attitude Toward Use, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Attitude Toward Use | Welch independent-samples t test |  | 3.62 | 1.55 |  | 4.79 | 1.58 |  | 1.16 | 1.16 | mean_difference | points |  | [0.81, 1.52] | 0.001 | <0.001 | 6.43 |  | p. 14 ✓ “Attitude Toward Use \| 3.62 (1.55) \| 4.79 (1.58) \| 6.43 \| 295.97 \| <0.001 \| 0.74 \| 1.16 [0.81, 1.52] \| Supported” | p. 13 ✓ “Participants using the chatbot reported more favorable attitudes toward use (M = 4.79, SD = 1.58) than participants using the website (M = 3.62, SD = 1.55), t(295.97) = 6.43, p < 0.001, d = 0.74, supporting H3.” |
| E3_d | supporting | Table 4, panel Subjective Outcomes, col Cohen’s d, row Attitude Toward Use | Cohen's d standardized difference |  | 3.62 | 1.55 |  | 4.79 | 1.58 |  | 0.74 | 0.74 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “Attitude Toward Use \| 3.62 (1.55) \| 4.79 (1.58) \| 6.43 \| 295.97 \| <0.001 \| 0.74 \| 1.16 [0.81, 1.52] \| Supported” | p. 13 ✓ “Participants using the chatbot reported more favorable attitudes toward use (M = 4.79, SD = 1.58) than participants using the website (M = 3.62, SD = 1.55), t(295.97) = 6.43, p < 0.001, d = 0.74, supporting H3.” |

*Why E3_main is the main estimate:* Main results table for subjective outcomes.

### E4 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Behavioral Intention, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Behavioral Intention | Welch independent-samples t test |  | 4.69 | 1.39 |  | 5.0 | 1.52 |  | 0.32 | 0.32 | mean_difference | points |  | [-0.01, 0.65] | 0.058 | 0.058 | 1.90 |  | p. 14 ✓ “Behavioral Intention \| 4.69 (1.39) \| 5.00 (1.52) \| 1.90 \| 296.95 \| 0.058 \| 0.22 \| 0.32 [−0.01, 0.65] \| Not Supported” | p. 13 ✓ “Although behavioral intention was higher among participants in the chatbot condition (M = 5.00, SD = 1.52) than those in the website condition (M = 4.69, SD = 1.39), the difference was not one of statistical significance, t(296.95) = 1.90, p = 0.058, d = 0.22.” |
| E4_d | supporting | Table 4, panel Subjective Outcomes, col Cohen’s d, row Behavioral Intention | Cohen's d standardized difference |  | 4.69 | 1.39 |  | 5.0 | 1.52 |  | 0.22 | 0.22 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “Behavioral Intention \| 4.69 (1.39) \| 5.00 (1.52) \| 1.90 \| 296.95 \| 0.058 \| 0.22 \| 0.32 [−0.01, 0.65] \| Not Supported” | p. 13 ✓ “Although behavioral intention was higher among participants in the chatbot condition (M = 5.00, SD = 1.52) than those in the website condition (M = 4.69, SD = 1.39), the difference was not one of statistical significance, t(296.95) = 1.90, p = 0.058, d = 0.22.” |

*Why E4_main is the main estimate:* Main results table for subjective outcomes.

### E5 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Utilitarian Value, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Utilitarian Value | Welch independent-samples t test |  | 4.98 | 1.39 |  | 5.44 | 1.19 |  | 0.46 | 0.46 | mean_difference | points |  | [0.17, 0.76] | 0.005 | 0.005 | 3.07 |  | p. 14 ✓ “Utilitarian Value \| 4.98 (1.39) \| 5.44 (1.19) \| 3.07 \| 282.57 \| 0.005 \| 0.36 \| 0.46 [0.17, 0.76] \| Supported” | p. 13 ✓ “Participants in the chatbot condition reported greater utilitarian value (M = 5.44, SD = 1.19) than those in the website condition (M = 4.98, SD = 1.39), t(282.57) = 3.07, p = 0.005, d = 0.36, supporting H7.” |
| E5_d | supporting | Table 4, panel Subjective Outcomes, col Cohen’s d, row Utilitarian Value | Cohen's d standardized difference |  | 4.98 | 1.39 |  | 5.44 | 1.19 |  | 0.36 | 0.36 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “Utilitarian Value \| 4.98 (1.39) \| 5.44 (1.19) \| 3.07 \| 282.57 \| 0.005 \| 0.36 \| 0.46 [0.17, 0.76] \| Supported” | p. 13 ✓ “Participants in the chatbot condition reported greater utilitarian value (M = 5.44, SD = 1.19) than those in the website condition (M = 4.98, SD = 1.39), t(282.57) = 3.07, p = 0.005, d = 0.36, supporting H7.” |

*Why E5_main is the main estimate:* Main results table for subjective outcomes.

### E6 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Hedonic Value, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Hedonic Value | Welch independent-samples t test |  | 3.29 | 1.58 |  | 4.29 | 1.5 |  | 1.00 | 1.0 | mean_difference | points |  | [0.65, 1.35] | 0.001 | <0.001 | 5.60 |  | p. 14 ✓ “Hedonic Value \| 3.29 (1.58) \| 4.29 (1.50) \| 5.60 \| 292.24 \| <0.001 \| 0.65 \| 1.00 [0.65, 1.35] \| Supported” | p. 13 ✓ “Similarly, hedonic value was significantly higher for the chatbot group (M = 4.29, SD = 1.50) than the website group (M = 3.29, SD = 1.58), t(292.24) = 5.60, p < 0.001, d = 0.65, supporting H8.” |
| E6_d | supporting | Table 4, panel Subjective Outcomes, col Cohen’s d, row Hedonic Value | Cohen's d standardized difference |  | 3.29 | 1.58 |  | 4.29 | 1.5 |  | 0.65 | 0.65 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “Hedonic Value \| 3.29 (1.58) \| 4.29 (1.50) \| 5.60 \| 292.24 \| <0.001 \| 0.65 \| 1.00 [0.65, 1.35] \| Supported” | p. 13 ✓ “Similarly, hedonic value was significantly higher for the chatbot group (M = 4.29, SD = 1.50) than the website group (M = 3.29, SD = 1.58), t(292.24) = 5.60, p < 0.001, d = 0.65, supporting H8.” |

*Why E6_main is the main estimate:* Main results table for subjective outcomes.

### E7 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Word-of-Mouth Intentions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Word-of-Mouth Intentions | Welch independent-samples t test |  | 4.14 | 1.54 |  | 4.74 | 1.58 |  | 0.59 | 0.59 | mean_difference | points |  | [0.24, 0.95] | 0.003 | 0.003 | 3.29 |  | p. 14 ✓ “Word-of-Mouth Intentions \| 4.14 (1.54) \| 4.74 (1.58) \| 3.29 \| 296.44 \| 0.003 \| 0.38 \| 0.59 [0.24, 0.95] \| Supported” | p. 13 ✓ “Finally, participants using the chatbot reported greater word-of-mouth intentions (M = 4.74, SD = 1.58) than participants using the website (M = 4.14, SD = 1.54), t(296.44) = 3.29, p = 0.003, d = 0.38, H9 is supported.” |
| E7_d | supporting | Table 4, panel Subjective Outcomes, col Cohen’s d, row Word-of-Mouth Intentions | Cohen's d standardized difference |  | 4.14 | 1.54 |  | 4.74 | 1.58 |  | 0.38 | 0.38 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “Word-of-Mouth Intentions \| 4.14 (1.54) \| 4.74 (1.58) \| 3.29 \| 296.44 \| 0.003 \| 0.38 \| 0.59 [0.24, 0.95] \| Supported” | p. 13 ✓ “Finally, participants using the chatbot reported greater word-of-mouth intentions (M = 4.74, SD = 1.58) than participants using the website (M = 4.14, SD = 1.54), t(296.44) = 3.29, p = 0.003, d = 0.38, H9 is supported.” |

*Why E7_main is the main estimate:* Main results table for subjective outcomes.

### E8 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Task Completion Time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 4, panel Objective Performance Outcomes, col Mean Difference [95% CI], row Task Completion Time (seconds) | Welch independent-samples t test |  | 505.22 | 310.01 |  | 312.05 | 212.37 |  | −193.18 | -193.18 | mean_difference | seconds |  | [-254.15, -132.21] | 0.001 | <0.001 | −6.24 |  | p. 14 ✓ “Task Completion Time (seconds) \| 505.22 (310.01) \| 312.05 (212.37) \| −6.24 \| 250.64 \| <0.001 \| −0.73 \| −193.18 [−254.15, −132.21] \| Supported” | p. 13 ✓ “Participants using the chatbot completed the information-seeking tasks in an average of 312.05 s (SD = 212.37), compared with 505.22 s (SD = 310.01) for participants using the website, t(250.64) = −6.24, p < 0.001, d = −0.73.” |
| E8_d | supporting | Table 4, panel Objective Performance Outcomes, col Cohen’s d, row Task Completion Time (seconds) | Cohen's d standardized difference |  | 505.22 | 310.01 |  | 312.05 | 212.37 |  | −0.73 | -0.73 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “Task Completion Time (seconds) \| 505.22 (310.01) \| 312.05 (212.37) \| −6.24 \| 250.64 \| <0.001 \| −0.73 \| −193.18 [−254.15, −132.21] \| Supported” | p. 13 ✓ “Participants using the chatbot completed the information-seeking tasks in an average of 312.05 s (SD = 212.37), compared with 505.22 s (SD = 310.01) for participants using the website, t(250.64) = −6.24, p < 0.001, d = −0.73.” |
| E8_log | robustness | text | Welch t-test on log-transformed completion time |  |  |  |  |  |  |  |  |  | mean_difference | log points |  |  | 0.001 | <0.001 | −8.13 |  | p. 13 ✓ “The difference remained significant after log transformation, t(296.90) = −8.13, p < 0.001.” |  |
| E8_median | robustness | text | Median |  | 406.22 |  |  | 261.71 |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 13 ✓ “Median completion times were 261.71 s (IQR = 162.51) for chatbot participants and 406.22 s (IQR = 305.39) for website participants.” |  |

*Why E8_main is the main estimate:* Main results table for objective performance outcomes.

### E9 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Overall, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 5, col Difference (Percentage Points), row Overall Accuracy | Difference of proportions |  | 78.5 |  |  | 95.6 |  |  | +17.1 | 17.1 | mean_difference | percentage points |  |  |  |  |  |  | p. 14 ✓ “Overall Accuracy \| — \| 565 / 720 (78.5%) \| 741 / 775 (95.6%) \| +17.1 \| Chatbot” | p. 14 ✓ “The accuracy analysis included 1495 responses from 299 participants. Chatbot participants correctly answered 95.6% of the questions, compared with 78.5% for website participants.” |
| E9_or | robustness | text | Mixed-effects logistic regression accounting for task and repeated responses |  |  |  |  |  |  |  | 7.84 | 7.84 | ratio | ratio |  | [4.95, 12.42] | 0.001 | <0.001 |  | participant | p. 14 ✓ “Chatbot participants had higher odds of a correct answer after accounting for task and repeated responses (OR = 7.84, 95% CI [4.95, 12.42], p < 0.001), supporting H5 overall.” |  |

*Why E9_main is the main estimate:* Main results table for objective task accuracy.

### E10 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Internship Hours Required, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 5, col Difference (Percentage Points), row Internship Hours Required | Difference of proportions |  | 38.9 |  |  | 98.1 |  |  | +59.2 | 59.2 | mean_difference | percentage points |  |  |  |  |  |  | p. 14 ✓ “Internship Hours Required \| 450 \| 56 (38.9%) \| 152 (98.1%) \| +59.2 \| Chatbot” |  |

*Why E10_main is the main estimate:* Main results table for objective task accuracy.

### E11 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Sport Management Majors Club Contact, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 5, col Difference (Percentage Points), row Sport Management Majors Club Contact | Difference of proportions |  | 87.5 |  |  | 98.7 |  |  | +11.2 | 11.2 | mean_difference | percentage points |  |  |  |  |  |  | p. 14 ✓ “Sport Management Majors Club Contact \| Kalia Dubois \| 126 (87.5%) \| 153 (98.7%) \| +11.2 \| Chatbot” |  |

*Why E11_main is the main estimate:* Main results table for objective task accuracy.

### E12 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Maximum Attempts per Course, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 5, col Difference (Percentage Points), row Maximum Attempts per Course | Difference of proportions |  | 92.4 |  |  | 99.4 |  |  | +7 | 7.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 14 ✓ “Maximum Attempts per Course \| 2 \| 133 (92.4%) \| 154 (99.4%) \| +7 \| Chatbot” |  |

*Why E12_main is the main estimate:* Main results table for objective task accuracy.

### E13 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Course Overrides Contact, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 5, col Difference (Percentage Points), row Course Overrides Contact | Difference of proportions |  | 96.5 |  |  | 85.2 |  |  | −11.3 | -11.3 | mean_difference | percentage points |  |  |  |  |  |  | p. 14 ✓ “Course Overrides Contact \| Jessica Wallace \| 139 (96.5%) \| 132 (85.2%) \| −11.3 \| Website” |  |

*Why E13_main is the main estimate:* Main results table for objective task accuracy.

### E14 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Objective Task Accuracy - Program Completion Hours, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 5, col Difference (Percentage Points), row Program Completion Hours | Difference of proportions |  | 77.1 |  |  | 96.8 |  |  | +19.7 | 19.7 | mean_difference | percentage points |  |  |  |  |  |  | p. 14 ✓ “Program Completion Hours \| 120 \| 111 (77.1%) \| 150 (96.8%) \| +19.7 \| Chatbot” |  |

*Why E14_main is the main estimate:* Main results table for objective task accuracy.

### E15 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Ease of Use, for higher vs lower optimism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 6, col B, row Perceived Ease of Use, Optimism | Moderated multiple regression |  |  |  |  |  |  |  | 0.342 | 0.342 | interaction | points | 0.128 |  | 0.016 | 0.016 | 2.67 |  | p. 15 ✓ “Perceived Ease of Use \| Optimism \| 0.342 \| 0.128 \| 2.67 \| 0.016 \| Optimism positively moderated the effect. \| Supported” | p. 15 ✓ “There were significant interaction effects found for perceived ease of use (B = 0.342, SE = 0.128, t = 2.67, p = 0.016)...” |

*Why E15_main is the main estimate:* Main results for the moderation hypotheses in Table 6.

### E16 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Usefulness, for higher vs lower optimism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 6, col B, row Perceived Usefulness, Optimism | Moderated multiple regression |  |  |  |  |  |  |  | 0.615 | 0.615 | interaction | points | 0.133 |  | 0.001 | <0.001 | 4.64 |  | p. 15 ✓ “Perceived Usefulness \| Optimism \| 0.615 \| 0.133 \| 4.64 \| <0.001 \| Optimism positively moderated the effect. \| Supported” | p. 15 ✓ “...perceived usefulness (B = 0.615, SE = 0.133, t = 4.64, p < 0.001)...” |

*Why E16_main is the main estimate:* Main results for the moderation hypotheses in Table 6.

### E17 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Attitude Toward Use, for higher vs lower optimism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table 6, col B, row Attitude Toward Use, Optimism | Moderated multiple regression |  |  |  |  |  |  |  | 0.708 | 0.708 | interaction | points | 0.161 |  | 0.001 | <0.001 | 4.40 |  | p. 15 ✓ “Attitude Toward Use \| Optimism \| 0.708 \| 0.161 \| 4.40 \| <0.001 \| Optimism positively moderated the effect. \| Supported” | p. 15 ✓ “...attitude toward use (B = 0.708, SE = 0.161, t = 4.40, p < 0.001)...” |

*Why E17_main is the main estimate:* Main results for the moderation hypotheses in Table 6.

### E18 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Behavioral Intention, for higher vs lower optimism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table 6, col B, row Behavioral Intention, Optimism | Moderated multiple regression |  |  |  |  |  |  |  | 0.788 | 0.788 | interaction | points | 0.15 |  | 0.001 | <0.001 | 5.27 |  | p. 15 ✓ “Behavioral Intention \| Optimism \| 0.788 \| 0.150 \| 5.27 \| <0.001 \| Optimism positively moderated the effect. \| Supported” | p. 15 ✓ “...and behavioral intention (B = 0.788, SE = 0.150, t = 5.27, p < 0.001).” |

*Why E18_main is the main estimate:* Main results for the moderation hypotheses in Table 6.

### E19 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Ease of Use, for higher vs lower innovativeness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table 6, col B, row Perceived Ease of Use, Innovativeness | Moderated multiple regression |  |  |  |  |  |  |  | 0.235 | 0.235 | interaction | points | 0.128 |  | 0.067 | 0.067 | 1.84 |  | p. 15 ✓ “Perceived Ease of Use \| Innovativeness \| 0.235 \| 0.128 \| 1.84 \| 0.067 \| No significant moderating effect. \| Not Supported” | p. 16 ✓ “Innovativeness scores did not significantly moderate the effect of interface type on perceived ease of use (B = 0.235, SE = 0.128, t = 1.84, p = 0.067).” |

*Why E19_main is the main estimate:* Main results for the moderation hypotheses in Table 6.

### E20 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Perceived Usefulness, for higher vs lower innovativeness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 6, col B, row Perceived Usefulness, Innovativeness | Moderated multiple regression |  |  |  |  |  |  |  | 0.449 | 0.449 | interaction | points | 0.136 |  | 0.004 | 0.004 | 3.31 |  | p. 15 ✓ “Perceived Usefulness \| Innovativeness \| 0.449 \| 0.136 \| 3.31 \| 0.004 \| Innovativeness positively moderated the effect. \| Supported” | p. 16 ✓ “However, significant interaction effects were found for perceived usefulness (B = 0.449, SE = 0.136, t = 3.31, p = 0.004)...” |

*Why E20_main is the main estimate:* Main results for the moderation hypotheses in Table 6.

### E21 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Attitude Toward Use, for higher vs lower innovativeness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table 6, col B, row Attitude Toward Use, Innovativeness | Moderated multiple regression |  |  |  |  |  |  |  | 0.552 | 0.552 | interaction | points | 0.166 |  | 0.004 | 0.004 | 3.33 |  | p. 15 ✓ “Attitude Toward Use \| Innovativeness \| 0.552 \| 0.166 \| 3.33 \| 0.004 \| Innovativeness positively moderated the effect. \| Supported” | p. 16 ✓ “...attitude toward use (B = 0.552, SE = 0.166, t = 3.33, p = 0.004)...” |

*Why E21_main is the main estimate:* Main results for the moderation hypotheses in Table 6.

### E22 — In Information-Seeking Task, AI Chatbot versus Traditional Website on Behavioral Intention, for higher vs lower innovativeness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table 6, col B, row Behavioral Intention, Innovativeness | Moderated multiple regression |  |  |  |  |  |  |  | 0.669 | 0.669 | interaction | points | 0.152 |  | 0.001 | <0.001 | 4.39 |  | p. 15 ✓ “Behavioral Intention \| Innovativeness \| 0.669 \| 0.152 \| 4.39 \| <0.001 \| Innovativeness positively moderated the effect. \| Supported” | p. 16 ✓ “...and behavioral intention (B = 0.669, SE = 0.152, t = 4.39, p < 0.001).” |

*Why E22_main is the main estimate:* Main results for the moderation hypotheses in Table 6.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 8 ✓) |
| research_design | "online_rct" (p. 7 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 8 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 299 (p. 7 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 7 ✓) |
| focus_topic | "other" [proposed: technology acceptance and information-seeking performance] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study was conducted online via Prolific and tested information-seeking tasks on a sports management program." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Information-Seeking Task" |
| task_label | "finding_information" (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "closed" (p. 11 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Traditional Website" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 9 ✓) |
| sample_population | "Young adults aged 18-25 recruited through Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | 144 (p. 7 ✓) |
| arm_description | "A traditional, functional working copy of a sport management program website." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Chatbot" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "Young adults aged 18-25 recruited through Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | 155 (p. 7 ✓) |
| arm_description | "An AI-powered conversational interface (powered by GPT-4o) answering from study-specific knowledge base." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "required" (p. 9 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 55 result row(s) (22 reference-arm rows, 44 marked main). Quotes found: 128/128.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Perceived Ease of Use | full sample |  | reference | ✓ |  | 4.91 | 1.32 |  |  |  | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Perceived Ease of Use |
| T1 | T1 | C | Perceived Ease of Use | full sample |  | main | ✓ |  | 5.76 | 1.0 | 0.85 |  | <0.001 | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Perceived Ease of Use |
| T1 | T1 | C | Perceived Ease of Use | full sample |  | supporting |  |  | 5.76 | 1.0 | 0.73 |  |  | Table 4, panel Subjective Outcomes, col Cohen’s d, row Perceived Ease of Use |
| T1 | C |  | Perceived Usefulness | full sample |  | reference | ✓ |  | 4.77 | 1.28 |  |  |  | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Perceived Usefulness |
| T1 | T1 | C | Perceived Usefulness | full sample |  | main | ✓ |  | 5.31 | 1.25 | 0.55 |  | <0.001 | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Perceived Usefulness |
| T1 | T1 | C | Perceived Usefulness | full sample |  | supporting |  |  | 5.31 | 1.25 | 0.43 |  |  | Table 4, panel Subjective Outcomes, col Cohen’s d, row Perceived Usefulness |
| T1 | C |  | Attitude Toward Use | full sample |  | reference | ✓ |  | 3.62 | 1.55 |  |  |  | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Attitude Toward Use |
| T1 | T1 | C | Attitude Toward Use | full sample |  | main | ✓ |  | 4.79 | 1.58 | 1.16 |  | <0.001 | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Attitude Toward Use |
| T1 | T1 | C | Attitude Toward Use | full sample |  | supporting |  |  | 4.79 | 1.58 | 0.74 |  |  | Table 4, panel Subjective Outcomes, col Cohen’s d, row Attitude Toward Use |
| T1 | C |  | Behavioral Intention | full sample |  | reference | ✓ |  | 4.69 | 1.39 |  |  |  | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Behavioral Intention |
| T1 | T1 | C | Behavioral Intention | full sample |  | main | ✓ |  | 5.0 | 1.52 | 0.32 |  | 0.058 | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Behavioral Intention |
| T1 | T1 | C | Behavioral Intention | full sample |  | supporting |  |  | 5.0 | 1.52 | 0.22 |  |  | Table 4, panel Subjective Outcomes, col Cohen’s d, row Behavioral Intention |
| T1 | C |  | Utilitarian Value | full sample |  | reference | ✓ |  | 4.98 | 1.39 |  |  |  | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Utilitarian Value |
| T1 | T1 | C | Utilitarian Value | full sample |  | main | ✓ |  | 5.44 | 1.19 | 0.46 |  | 0.005 | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Utilitarian Value |
| T1 | T1 | C | Utilitarian Value | full sample |  | supporting |  |  | 5.44 | 1.19 | 0.36 |  |  | Table 4, panel Subjective Outcomes, col Cohen’s d, row Utilitarian Value |
| T1 | C |  | Hedonic Value | full sample |  | reference | ✓ |  | 3.29 | 1.58 |  |  |  | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Hedonic Value |
| T1 | T1 | C | Hedonic Value | full sample |  | main | ✓ |  | 4.29 | 1.5 | 1.00 |  | <0.001 | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Hedonic Value |
| T1 | T1 | C | Hedonic Value | full sample |  | supporting |  |  | 4.29 | 1.5 | 0.65 |  |  | Table 4, panel Subjective Outcomes, col Cohen’s d, row Hedonic Value |
| T1 | C |  | Word-of-Mouth Intentions | full sample |  | reference | ✓ |  | 4.14 | 1.54 |  |  |  | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Word-of-Mouth Intentions |
| T1 | T1 | C | Word-of-Mouth Intentions | full sample |  | main | ✓ |  | 4.74 | 1.58 | 0.59 |  | 0.003 | Table 4, panel Subjective Outcomes, col Mean Difference [95% CI], row Word-of-Mouth Intentions |
| T1 | T1 | C | Word-of-Mouth Intentions | full sample |  | supporting |  |  | 4.74 | 1.58 | 0.38 |  |  | Table 4, panel Subjective Outcomes, col Cohen’s d, row Word-of-Mouth Intentions |
| T1 | C |  | Task Completion Time | full sample |  | reference | ✓ |  | 505.22 | 310.01 |  |  |  | Table 4, panel Objective Performance Outcomes, col Mean Difference [95% CI], row Task Completion Time (seconds) |
| T1 | T1 | C | Task Completion Time | full sample |  | main | ✓ |  | 312.05 | 212.37 | −193.18 |  | <0.001 | Table 4, panel Objective Performance Outcomes, col Mean Difference [95% CI], row Task Completion Time (seconds) |
| T1 | T1 | C | Task Completion Time | full sample |  | supporting |  |  | 312.05 | 212.37 | −0.73 |  |  | Table 4, panel Objective Performance Outcomes, col Cohen’s d, row Task Completion Time (seconds) |
| T1 | T1 | C | Task Completion Time | full sample |  | robustness |  |  |  |  |  |  | <0.001 | text |
| T1 | T1 | C | Task Completion Time | full sample |  | robustness |  |  | 261.71 |  |  |  |  | text |
| T1 | C |  | Objective Task Accuracy - Overall | full sample |  | reference | ✓ |  | 78.5 |  |  |  |  | Table 5, col Difference (Percentage Points), row Overall Accuracy |
| T1 | T1 | C | Objective Task Accuracy - Overall | full sample |  | main | ✓ |  | 95.6 |  | +17.1 |  |  | Table 5, col Difference (Percentage Points), row Overall Accuracy |
| T1 | T1 | C | Objective Task Accuracy - Overall | full sample |  | robustness |  |  |  |  | 7.84 |  | <0.001 | text |
| T1 | C |  | Objective Task Accuracy - Internship Hours Required | full sample |  | reference | ✓ |  | 38.9 |  |  |  |  | Table 5, col Difference (Percentage Points), row Internship Hours Required |
| T1 | T1 | C | Objective Task Accuracy - Internship Hours Required | full sample |  | main | ✓ |  | 98.1 |  | +59.2 |  |  | Table 5, col Difference (Percentage Points), row Internship Hours Required |
| T1 | C |  | Objective Task Accuracy - Sport Management Majors Club Contact | full sample |  | reference | ✓ |  | 87.5 |  |  |  |  | Table 5, col Difference (Percentage Points), row Sport Management Majors Club Contact |
| T1 | T1 | C | Objective Task Accuracy - Sport Management Majors Club Contact | full sample |  | main | ✓ |  | 98.7 |  | +11.2 |  |  | Table 5, col Difference (Percentage Points), row Sport Management Majors Club Contact |
| T1 | C |  | Objective Task Accuracy - Maximum Attempts per Course | full sample |  | reference | ✓ |  | 92.4 |  |  |  |  | Table 5, col Difference (Percentage Points), row Maximum Attempts per Course |
| T1 | T1 | C | Objective Task Accuracy - Maximum Attempts per Course | full sample |  | main | ✓ |  | 99.4 |  | +7 |  |  | Table 5, col Difference (Percentage Points), row Maximum Attempts per Course |
| T1 | C |  | Objective Task Accuracy - Course Overrides Contact | full sample |  | reference | ✓ |  | 96.5 |  |  |  |  | Table 5, col Difference (Percentage Points), row Course Overrides Contact |
| T1 | T1 | C | Objective Task Accuracy - Course Overrides Contact | full sample |  | main | ✓ |  | 85.2 |  | −11.3 |  |  | Table 5, col Difference (Percentage Points), row Course Overrides Contact |
| T1 | C |  | Objective Task Accuracy - Program Completion Hours | full sample |  | reference | ✓ |  | 77.1 |  |  |  |  | Table 5, col Difference (Percentage Points), row Program Completion Hours |
| T1 | T1 | C | Objective Task Accuracy - Program Completion Hours | full sample |  | main | ✓ |  | 96.8 |  | +19.7 |  |  | Table 5, col Difference (Percentage Points), row Program Completion Hours |
| T1 | C |  | Perceived Ease of Use | higher vs lower optimism |  | reference | ✓ |  |  |  |  |  |  | Table 6, col B, row Perceived Ease of Use, Optimism |
| T1 | T1 | C | Perceived Ease of Use | higher vs lower optimism |  | main | ✓ |  |  |  | 0.342 | 0.128 | 0.016 | Table 6, col B, row Perceived Ease of Use, Optimism |
| T1 | C |  | Perceived Usefulness | higher vs lower optimism |  | reference | ✓ |  |  |  |  |  |  | Table 6, col B, row Perceived Usefulness, Optimism |
| T1 | T1 | C | Perceived Usefulness | higher vs lower optimism |  | main | ✓ |  |  |  | 0.615 | 0.133 | <0.001 | Table 6, col B, row Perceived Usefulness, Optimism |
| T1 | C |  | Attitude Toward Use | higher vs lower optimism |  | reference | ✓ |  |  |  |  |  |  | Table 6, col B, row Attitude Toward Use, Optimism |
| T1 | T1 | C | Attitude Toward Use | higher vs lower optimism |  | main | ✓ |  |  |  | 0.708 | 0.161 | <0.001 | Table 6, col B, row Attitude Toward Use, Optimism |
| T1 | C |  | Behavioral Intention | higher vs lower optimism |  | reference | ✓ |  |  |  |  |  |  | Table 6, col B, row Behavioral Intention, Optimism |
| T1 | T1 | C | Behavioral Intention | higher vs lower optimism |  | main | ✓ |  |  |  | 0.788 | 0.15 | <0.001 | Table 6, col B, row Behavioral Intention, Optimism |
| T1 | C |  | Perceived Ease of Use | higher vs lower innovativeness |  | reference | ✓ |  |  |  |  |  |  | Table 6, col B, row Perceived Ease of Use, Innovativeness |
| T1 | T1 | C | Perceived Ease of Use | higher vs lower innovativeness |  | main | ✓ |  |  |  | 0.235 | 0.128 | 0.067 | Table 6, col B, row Perceived Ease of Use, Innovativeness |
| T1 | C |  | Perceived Usefulness | higher vs lower innovativeness |  | reference | ✓ |  |  |  |  |  |  | Table 6, col B, row Perceived Usefulness, Innovativeness |
| T1 | T1 | C | Perceived Usefulness | higher vs lower innovativeness |  | main | ✓ |  |  |  | 0.449 | 0.136 | 0.004 | Table 6, col B, row Perceived Usefulness, Innovativeness |
| T1 | C |  | Attitude Toward Use | higher vs lower innovativeness |  | reference | ✓ |  |  |  |  |  |  | Table 6, col B, row Attitude Toward Use, Innovativeness |
| T1 | T1 | C | Attitude Toward Use | higher vs lower innovativeness |  | main | ✓ |  |  |  | 0.552 | 0.166 | 0.004 | Table 6, col B, row Attitude Toward Use, Innovativeness |
| T1 | C |  | Behavioral Intention | higher vs lower innovativeness |  | reference | ✓ |  |  |  |  |  |  | Table 6, col B, row Behavioral Intention, Innovativeness |
| T1 | T1 | C | Behavioral Intention | higher vs lower innovativeness |  | main | ✓ |  |  |  | 0.669 | 0.152 | <0.001 | Table 6, col B, row Behavioral Intention, Innovativeness |

### Checks: 8 failing, 26 warnings

- **fail** `estimates[E19_main]` source_cell_mismatch: effect 0.235 is not printed in the cited cell “0.342” (Table 6, row “Perceived Ease of Use”, column “B”)
- **fail** `estimates[E20_main]` source_cell_mismatch: effect 0.449 is not printed in the cited cell “0.615” (Table 6, row “Perceived Usefulness”, column “B”)
- **fail** `estimates[E21_main]` source_cell_mismatch: effect 0.552 is not printed in the cited cell “0.708” (Table 6, row “Attitude Toward Use”, column “B”)
- **fail** `estimates[E22_main]` source_cell_mismatch: effect 0.669 is not printed in the cited cell “0.788” (Table 6, row “Behavioral Intention”, column “B”)
- **fail** `estimates[E15_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 0, column 2): E15_main, E19_main
- **fail** `estimates[E16_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 1, column 2): E16_main, E20_main
- **fail** `estimates[E17_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 2, column 2): E17_main, E21_main
- **fail** `estimates[E18_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 6, row 3, column 2): E18_main, E22_main
- **warn** `estimates[E19_main]` number_not_in_source_row: p_value = 0.067 is not in the cited row “Perceived Ease of Use” nor its SE row
- **warn** `estimates[E20_main]` number_not_in_source_row: se = 0.136 is not in the cited row “Perceived Usefulness” nor its SE row
- **warn** `estimates[E20_main]` number_not_in_source_row: p_value = 0.004 is not in the cited row “Perceived Usefulness” nor its SE row
- **warn** `estimates[E21_main]` number_not_in_source_row: se = 0.166 is not in the cited row “Attitude Toward Use” nor its SE row
- **warn** `estimates[E21_main]` number_not_in_source_row: p_value = 0.004 is not in the cited row “Attitude Toward Use” nor its SE row
- **warn** `estimates[E22_main]` number_not_in_source_row: se = 0.152 is not in the cited row “Behavioral Intention” nor its SE row
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Website M (SD)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “Chatbot M (SD)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “Welch’s t” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[8]` exhibit_column_unreferenced: column “Decision” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Correct Answer” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[2]` exhibit_column_unreferenced: column “Website Group n (%)” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[3]` exhibit_column_unreferenced: column “Chatbot Group n (%)” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[5]` exhibit_column_unreferenced: column “Better Performing Condition” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].rows[4]` exhibit_row_unreferenced: row “Perceived Ease of Use” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[5]` exhibit_row_unreferenced: row “Perceived Usefulness” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[6]` exhibit_row_unreferenced: row “Attitude Toward Use” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[7]` exhibit_row_unreferenced: row “Behavioral Intention” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].header[1]` exhibit_column_unreferenced: column “Moderator” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[5]` exhibit_column_unreferenced: column “Holm-Adjusted p” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[6]` exhibit_column_unreferenced: column “Summary of Results” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[7]` exhibit_column_unreferenced: column “Decision” of Table 6 is never cited although the panel is in use
- **warn** `estimates[29]` cell_text_mismatch: cell_as_printed '0.235' differs from the transcribed cell '0.342'
- **warn** `estimates[30]` cell_text_mismatch: cell_as_printed '0.449' differs from the transcribed cell '0.615'
- **warn** `estimates[31]` cell_text_mismatch: cell_as_printed '0.552' differs from the transcribed cell '0.708'
- **warn** `estimates[32]` cell_text_mismatch: cell_as_printed '0.669' differs from the transcribed cell '0.788'

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 14 of 14
- estimands: 22 in both runs, 0 only here, 0 only in r2
- estimates: 33 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 31 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
