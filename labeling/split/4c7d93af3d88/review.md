# Split extraction, a trial — Does Generative AI Narrow Education-Based Productivity Gaps? Evidence from a Randomized Experiment (4c7d93af3d88)

Four passes run 2026-11-17 02:06 with gemini-3.1-pro-preview, prompt version 6c23d30a34+afbb8492d2; 235,628 input and 97,310 output tokens, about $1.64. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Business problem-solving task and follow-up | Participants analyze a hypothetical business scenario, draft an email reply diagnosing the problem and proposing a solution, and then complete an unassisted follow-up module with recall and diagnostic questions. | 1,174 individuals aged 25 to 45 from Argentina | p. 3 ✓ “The task involves solving a realistic hypothetical business scenario: participants receive an email from their boss, and to answer it they must analyze several sources of information. They must write a reply to the email that diagnoses the problem and proposes a solution.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Completed the same task without access to the assistant. | Adults aged 25-45 from Argentina | 612 | p. 38 ✓ “Observations; 612; 562” | p. 8 ✗ “while those in the control group completed the same task without access to the assistant.” |
| T1 | T1 |  |  | Treatment (AI Assistant) | Access to an AI assistant based on OpenAI's GPT-4.1 model embedded in the experiment interface. | Adults aged 25-45 from Argentina | 562 | p. 38 ✓ “Observations; 612; 562” | p. 8 ✓ “those in the treatment group had access to an AI assistant to complete the task” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_1 | Overall task score | z-score | up | performance | rating | productivity_quality | output | Weighted average of content and writing scores, graded by AI on a 0-10 scale and standardized relative to the low-education control group. | p. 10 ✓ “The main performance measure is an overall score, calculated as a weighted average of the two components (two thirds content, one third writing).” |
| out_2 | Writing score | z-score | up | performance | rating | productivity_quality | output | 10-point scale divided into spelling and grammar, clarity, organization, and tone. | p. 10 ✓ “For writing, we preregistered a 10-point scale divided into spelling and grammar (2 points), clarity (3 points), organization (4 points), and tone (1 point).” |
| out_3 | Content score | z-score | up | performance | rating | productivity_quality | output | Up to 6 points for diagnosing the problem and 4 points for proposing a solution. | p. 10 ✓ “For content, our preregistration indicates that participants receive up to 6 points for diagnosing the problem (up to 2 points for each of the questions posed in the email), and 4 points for proposing a solution” |
| out_4 | Detected root cause | 0/1 indicator | up | performance | pass_rate | productivity_quality | output | Indicator for whether the participant correctly identified the root cause of the problem. | p. 10 ✓ “construct an indicator variable for whether the participant correctly identified the root cause of the problem.” |
| out_5 | Task completion time | minutes | down | performance | duration | productivity_time | worker | Measured in minutes and top-coded at 20. | p. 11 ✓ “We also examine effects on task completion time, which is measured in minutes and top-coded at 20.” |
| out_6 | Overall follow-up score | z-score | up | learning |  | other | output | Weighted average of open-ended score and two multiple-choice questions. | p. 11 ✓ “For the follow-up questions, the main outcome is a weighted average of the score on an open-ended question (graded on a 0–2 scale) and two binary indicators for correct answers to multiple-choice questions.” |
| out_7 | Open-ended follow-up score | z-score | up | learning |  | other | output | Graded on a 0-2 scale by AI-assisted scoring. | p. 11 ✓ “the score on an open-ended question (graded on a 0–2 scale)” |
| out_8 | Multiple-choice follow-up score | z-score | up | learning |  | other | output | Binary indicators for correct answers to multiple-choice questions. | p. 10 ✓ “it directly. Next, they were presented with two multiple-choice questions: one assessing their interpretation of the figure from the task, and another probing factual recall” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1 | T1 | T1 vs C | out_1 | Low education | Task | ai_vs_no_ai | itt | Table 1, Figure 1 | In task_1, T1 versus C on out_1, for Low education, at Task | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_1_2 | T1 | T1 vs C | out_1 | High education | Task | ai_vs_no_ai | itt | Table 1, Figure 1 | In task_1, T1 versus C on out_1, for High education, at Task | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_1_3 | T1 | C vs C | out_1 | High vs. Low education | Task | ai_vs_no_ai | not_applicable | Table 1, Figure 1 | In task_1, C versus C on out_1, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_1_4 | T1 | T1 vs T1 | out_1 | High vs. Low education | Task | other | not_applicable | Table 1, Figure 1 | In task_1, T1 versus T1 on out_1, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_1_5 | T1 | T1 vs C | out_1 | High vs. Low education | Task | interaction | itt | Table 1, Figure 1 | In task_1, T1 versus C on out_1, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_2_1 | T1 | T1 vs C | out_2 | Low education | Task | ai_vs_no_ai | itt | Table 1 | In task_1, T1 versus C on out_2, for Low education, at Task | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_2_2 | T1 | T1 vs C | out_2 | High education | Task | ai_vs_no_ai | itt | Table 1 | In task_1, T1 versus C on out_2, for High education, at Task | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_2_3 | T1 | C vs C | out_2 | High vs. Low education | Task | ai_vs_no_ai | not_applicable | Table 1 | In task_1, C versus C on out_2, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_2_4 | T1 | T1 vs T1 | out_2 | High vs. Low education | Task | other | not_applicable | Table 1 | In task_1, T1 versus T1 on out_2, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_2_5 | T1 | T1 vs C | out_2 | High vs. Low education | Task | interaction | itt | Table 1 | In task_1, T1 versus C on out_2, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_3_1 | T1 | T1 vs C | out_3 | Low education | Task | ai_vs_no_ai | itt | Table 1 | In task_1, T1 versus C on out_3, for Low education, at Task | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_3_2 | T1 | T1 vs C | out_3 | High education | Task | ai_vs_no_ai | itt | Table 1 | In task_1, T1 versus C on out_3, for High education, at Task | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_3_3 | T1 | C vs C | out_3 | High vs. Low education | Task | ai_vs_no_ai | not_applicable | Table 1 | In task_1, C versus C on out_3, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_3_4 | T1 | T1 vs T1 | out_3 | High vs. Low education | Task | other | not_applicable | Table 1 | In task_1, T1 versus T1 on out_3, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_3_5 | T1 | T1 vs C | out_3 | High vs. Low education | Task | interaction | itt | Table 1 | In task_1, T1 versus C on out_3, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_4_1 | T1 | T1 vs C | out_4 | Low education | Task | ai_vs_no_ai | itt | Table 1 | In task_1, T1 versus C on out_4, for Low education, at Task | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_4_2 | T1 | T1 vs C | out_4 | High education | Task | ai_vs_no_ai | itt | Table 1 | In task_1, T1 versus C on out_4, for High education, at Task | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_4_3 | T1 | C vs C | out_4 | High vs. Low education | Task | ai_vs_no_ai | not_applicable | Table 1 | In task_1, C versus C on out_4, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_4_4 | T1 | T1 vs T1 | out_4 | High vs. Low education | Task | other | not_applicable | Table 1 | In task_1, T1 versus T1 on out_4, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_4_5 | T1 | T1 vs C | out_4 | High vs. Low education | Task | interaction | itt | Table 1 | In task_1, T1 versus C on out_4, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_5_1 | T1 | T1 vs C | out_5 | Low education | Task | ai_vs_no_ai | itt | Table 1 | In task_1, T1 versus C on out_5, for Low education, at Task | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_5_2 | T1 | T1 vs C | out_5 | High education | Task | ai_vs_no_ai | itt | Table 1 | In task_1, T1 versus C on out_5, for High education, at Task | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_5_3 | T1 | C vs C | out_5 | High vs. Low education | Task | ai_vs_no_ai | not_applicable | Table 1 | In task_1, C versus C on out_5, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_5_4 | T1 | T1 vs T1 | out_5 | High vs. Low education | Task | other | not_applicable | Table 1 | In task_1, T1 versus T1 on out_5, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_5_5 | T1 | T1 vs C | out_5 | High vs. Low education | Task | interaction | itt | Table 1 | In task_1, T1 versus C on out_5, for High vs. Low education, at Task | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_6_1 | T1 | T1 vs C | out_6 | Low education | Follow-up | ai_vs_no_ai | itt | Table 1, Table A.5 | In task_1, T1 versus C on out_6, for Low education, at Follow-up | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_6_2 | T1 | T1 vs C | out_6 | High education | Follow-up | ai_vs_no_ai | itt | Table 1, Table A.5 | In task_1, T1 versus C on out_6, for High education, at Follow-up | p. 31 ✓ “The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_6_3 | T1 | C vs C | out_6 | High vs. Low education | Follow-up | ai_vs_no_ai | not_applicable | Table 1, Table A.5 | In task_1, C versus C on out_6, for High vs. Low education, at Follow-up | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_6_4 | T1 | T1 vs T1 | out_6 | High vs. Low education | Follow-up | other | not_applicable | Table 1, Table A.5 | In task_1, T1 versus T1 on out_6, for High vs. Low education, at Follow-up | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_6_5 | T1 | T1 vs C | out_6 | High vs. Low education | Follow-up | interaction | itt | Table 1, Table A.5 | In task_1, T1 versus C on out_6, for High vs. Low education, at Follow-up | p. 31 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_7_1 | T1 | T1 vs C | out_7 | Low education | Follow-up | ai_vs_no_ai | itt | Table A.5 | In task_1, T1 versus C on out_7, for Low education, at Follow-up | p. 42 ✓ “The top and central panels show the mean of the control group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_7_2 | T1 | T1 vs C | out_7 | High education | Follow-up | ai_vs_no_ai | itt | Table A.5 | In task_1, T1 versus C on out_7, for High education, at Follow-up | p. 42 ✓ “The top and central panels show the mean of the control group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_7_3 | T1 | C vs C | out_7 | High vs. Low education | Follow-up | ai_vs_no_ai | not_applicable | Table A.5 | In task_1, C versus C on out_7, for High vs. Low education, at Follow-up | p. 42 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_7_4 | T1 | T1 vs T1 | out_7 | High vs. Low education | Follow-up | other | not_applicable | Table A.5 | In task_1, T1 versus T1 on out_7, for High vs. Low education, at Follow-up | p. 42 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_7_5 | T1 | T1 vs C | out_7 | High vs. Low education | Follow-up | interaction | itt | Table A.5 | In task_1, T1 versus C on out_7, for High vs. Low education, at Follow-up | p. 42 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_8_1 | T1 | T1 vs C | out_8 | Low education | Follow-up | ai_vs_no_ai | itt | Table A.5 | In task_1, T1 versus C on out_8, for Low education, at Follow-up | p. 42 ✓ “The top and central panels show the mean of the control group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_8_2 | T1 | T1 vs C | out_8 | High education | Follow-up | ai_vs_no_ai | itt | Table A.5 | In task_1, T1 versus C on out_8, for High education, at Follow-up | p. 42 ✓ “The top and central panels show the mean of the control group and the difference between the treatment and control group for the low- and high-education groups, respectively.” |
| est_8_3 | T1 | C vs C | out_8 | High vs. Low education | Follow-up | ai_vs_no_ai | not_applicable | Table A.5 | In task_1, C versus C on out_8, for High vs. Low education, at Follow-up | p. 42 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_8_4 | T1 | T1 vs T1 | out_8 | High vs. Low education | Follow-up | other | not_applicable | Table A.5 | In task_1, T1 versus T1 on out_8, for High vs. Low education, at Follow-up | p. 42 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |
| est_8_5 | T1 | T1 vs C | out_8 | High vs. Low education | Follow-up | interaction | itt | Table A.5 | In task_1, T1 versus C on out_8, for High vs. Low education, at Follow-up | p. 42 ✓ “The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups.” |

## b. The exhibits as printed

### Table 1 (p. 31) — Table 1: Main results

Cells found on the page: 60/60 (table_cells).

**Panel Low education**

**Low education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| 𝑌 𝐶 𝐿 | 0.000 | 0.000 | 0.000 | 0.495*** | 10.697*** | 0.000 |
| 𝑌 𝐶 𝐿 (SE) | (0.060) | (0.060) | (0.060) | (0.029) | (0.367) | (0.060) |
| 𝑌 𝑇 𝐿 | 1.242*** | 1.201*** | 1.166*** | 0.841*** | 9.736*** | 0.171*** |
| 𝑌 𝑇 𝐿 (SE) | (0.065) | (0.059) | (0.066) | (0.022) | (0.397) | (0.063) |
| 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 | 1.242*** | 1.201*** | 1.166*** | 0.346*** | -0.961* | 0.171** |
| 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 (SE) | (0.088) | (0.084) | (0.089) | (0.036) | (0.541) | (0.087) |

**Panel High education**

**High education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| 𝑌 𝐶 𝐻 | 0.548*** | 0.503*** | 0.525*** | 0.647*** | 10.423*** | 0.300*** |
| 𝑌 𝐶 𝐻 (SE) | (0.061) | (0.056) | (0.062) | (0.025) | (0.319) | (0.058) |
| 𝑌 𝑇 𝐻 | 1.382*** | 1.323*** | 1.302*** | 0.881*** | 8.909*** | 0.371*** |
| 𝑌 𝑇 𝐻 (SE) | (0.059) | (0.054) | (0.059) | (0.018) | (0.339) | (0.056) |
| 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 | 0.834*** | 0.820*** | 0.777*** | 0.234*** | -1.514*** | 0.071 |
| 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 (SE) | (0.084) | (0.078) | (0.085) | (0.031) | (0.465) | (0.080) |

**Panel High vs. Low education**

**High vs. Low education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 | 0.548*** | 0.503*** | 0.525*** | 0.152*** | -0.274 | 0.300*** |
| 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 (SE) | (0.086) | (0.082) | (0.086) | (0.038) | (0.486) | (0.083) |
| 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 | 0.139 | 0.122 | 0.136 | 0.040 | -0.827 | 0.200** |
| 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 (SE) | (0.087) | (0.080) | (0.088) | (0.028) | (0.522) | (0.084) |
| (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) | -0.408*** | -0.382*** | -0.389*** | -0.112** | -0.553 | -0.100 |
| (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) (SE) | (0.122) | (0.114) | (0.123) | (0.048) | (0.713) | (0.118) |
| Observations | 1174 | 1174 | 1174 | 1174 | 1174 | 1174 |

*Notes:* Note: The first three columns report the results of estimations where the dependent variable is the task score (average across 10 grading iterations), standardized relative to the low-education control group: overall score (column 1), writing score (column 2), and content score (column 3). In column 4, the dependent variable is the average across ten grading iterations of a dummy for whether the respondent detected the root cause of the problem. In column 5, the dependent variable is time taken to complete the task (in minutes). In the last column, the dependent variable is the overall score in the follow-up questions, standardized relative to the low-education control group. The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively. The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups. * significant at 10%; ** significant at 5%; *** significant at 1%.

### Table 2 (p. 32) — Table 2: Relationship between scores and AI assistance and task engagement

Cells found on the page: 60/60 (table_cells).

|  | Task (z-score) Pooled | Task (z-score) Low education | Task (z-score) High education | Follow-up (z-score) Pooled | Follow-up (z-score) Low education | Follow-up (z-score) High education |
|---|---|---|---|---|---|---|
| High engagement + High assistance | 1.324*** | 1.286*** | 1.351*** | 0.886*** | 0.743*** | 0.992*** |
| High engagement + High assistance (SE) | (0.098) | (0.145) | (0.132) | (0.106) | (0.168) | (0.134) |
| Low engagement + High assistance | 1.418*** | 1.342*** | 1.469*** | 0.219 | 0.254 | 0.193 |
| Low engagement + High assistance (SE) | (0.097) | (0.148) | (0.129) | (0.112) | (0.176) | (0.146) |
| High engagement + Low assistance | 0.372*** | 0.244 | 0.502*** | 0.644*** | 0.591*** | 0.724*** |
| High engagement + Low assistance (SE) | (0.118) | (0.169) | (0.165) | (0.114) | (0.170) | (0.154) |
| Constant | 0.554*** | 0.555*** | 0.553*** | -0.154* | -0.235 | -0.096 |
| Constant (SE) | (0.082) | (0.122) | (0.110) | (0.077) | (0.122) | (0.100) |
| Observations | 562 | 244 | 318 | 562 | 244 | 318 |
| R2 | 0.356 | 0.356 | 0.359 | 0.130 | 0.091 | 0.172 |
| P-values High/High=Low/High | 0.206 | 0.629 | 0.229 | 0.000 | 0.005 | 0.000 |
| P-values High/High=High/Low | 0.000 | 0.000 | 0.000 | 0.029 | 0.357 | 0.069 |
| P-values Low/High=High/Low | 0.000 | 0.000 | 0.000 | 0.000 | 0.055 | 0.001 |

*Notes:* Note: This table reports the results of estimations where the dependent variable is the overall score in the task (columns 1-3) and follow-up questions (columns 4-6), standardized relative to the low-education control group. We conduct these regressions pooling low- and high-education participants, as well as separately for each group, as specified in the column headers. The regressors are indicator variables for four mutually exclusive groups defined by whether participants spent above- or below-median time on the task (engagement) and whether they required above- or below-median AI solution assistance. Task time is measured relative to the treatment-group median. AI solution assistance is measured as the share of task components for which the participant requested help from the AI assistant. The omitted category is participants with below-median time on the task and below-median AI solution assistance. * significant at 10%; ** significant at 5%; *** significant at 1%.

### Table 3 (p. 33) — Table 3: AI use by education level

Cells found on the page: 49/50 (table_cells).

**Panel Number and length of messages sent**

**Number and length of messages sent**
|  | Low education | High education | Difference |
|---|---|---|---|
| Number of messages sent to AI assistant | 2.813 | 2.971 | 0.158 |
| Total characters sent to AI assistant | 794.172 | 847.396 | 53.224 |

**Panel Assistance with working through the task**

**Assistance with working through the task**
|  | Low education | High education | Difference |
|---|---|---|---|
| Share of task components with any AI assistance | 0.608 | 0.615 | 0.007 |
| Detailed instructions for thinking through task (std. index) | -0.000 | 0.174 | 0.174* |

**Panel Assistance with generating the output**

**Assistance with generating the output**
|  | Low education | High education | Difference |
|---|---|---|---|
| Explicitly requested AI to draft answer | 0.702 | 0.652 | -0.050 |
| Requested AI to extend or complete user output | 0.020 | 0.040 | 0.020 |
| Requested AI to edit user output | 0.035 | 0.022 | -0.013 |
| No explicit request for AI assistance for output generation | 0.242 | 0.286 | 0.043 |
| Detailed instructions for drafting response (std. index) | -0.000 | 0.066 | 0.066 |

**Panel Use of AI output**

**Use of AI output**
|  | Low education | High education | Difference |
|---|---|---|---|
| Final output full copy/paste of AI content | 0.702 | 0.601 | -0.101** |
| Final output partial copy/paste of AI content | 0.242 | 0.308 | 0.065 |
| Final output paraphrases AI content | 0.045 | 0.073 | 0.028 |
| Final output does not rely on AI content | 0.010 | 0.018 | 0.008 |

**Panel Workflow/orchestration of the conversation**

**Workflow/orchestration of the conversation**
|  | Low education | High education | Difference |
|---|---|---|---|
| High initial specificity | 0.288 | 0.355 | 0.067 |
| Iterative engagement | 0.465 | 0.473 | 0.008 |
| Structured workflow | 0.141 | 0.216 | 0.075** |
| Observations | 227 | 244 |  |

*Notes:* Notes: This table reports mean values of different measures of AI use for participants with low (column 1) and high education (column 2), all of whom used the AI assistant to complete the task. Column 3 reports the difference between both groups. All variables are constructed from detailed logs of interactions with the AI assistant during the task. Measures of assistance with thinking through the response capture the share of task components (diagnostic questions and solution) for which participants requested AI help. The index for detailed instructions for thinking through the task captures the degree to which participants requested disciplined, evidence-based reasoning from the assistant, and provided relevant contextual information. Measures of assistance with generating the output classify the type of drafting assistance requested (generate, extend, or edit); each category is coded as a binary indicator. The index on detailed instructions for drafting the response captures the extent to which participants guided the writing process through stylistic and content-specific constraints. Use of AI-generated output classifies final submissions according to whether they incorporate AI-generated text through full copy-paste, partial copy-paste, paraphrasing, or no direct use; these categories are also indicator variables. Workflow measures capture three dimensions of conversation orchestration using indicator variables that measure whether the first message provides sufficient context and direction (initial specificity), whether participants actively refine the interaction beyond a single exchange (iterative engagement), and whether they deliberately distribute their request across multiple substantive turns (structured workflow). All indices are standardized relative to the low-education group. See Appendix E for further details on the classification methodology. * significant at 10%; ** significant at 5%; *** significant at 1%.

### Table A.1 (p. 38) — Table A.1: Balance between treatment and control

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Initial sample**

**Panel A: Initial sample**
| Variable | Control | Treatment | Difference | P-value (diff.) |
|---|---|---|---|---|
| Age | 35.234 | 35.239 | 0.005 | 0.985 |
| Female | 0.511 | 0.501 | -0.010 | 0.664 |
| Male | 0.485 | 0.493 | 0.008 | 0.743 |
| Another gender | 0.004 | 0.007 | 0.003 | 0.474 |
| High school | 0.311 | 0.249 | -0.063*** | 0.003 |
| Less than half postsecondary | 0.140 | 0.171 | 0.031* | 0.072 |
| More than half postsecondary | 0.151 | 0.170 | 0.019 | 0.279 |
| Complete postsecondary | 0.349 | 0.367 | 0.017 | 0.445 |
| Graduate degree | 0.049 | 0.045 | -0.004 | 0.678 |
| Self employed or employer | 0.155 | 0.136 | -0.019 | 0.259 |
| Employee | 0.692 | 0.702 | 0.010 | 0.638 |
| Not employed | 0.153 | 0.162 | 0.009 | 0.618 |
| Years of work experience | 10.980 | 11.257 | 0.276 | 0.376 |
| Observations | 922 | 873 |  |  |
| P-value (joint significance) | 0.172 |  |  |  |

**Panel Panel B: Sample that finished experiment**

**Panel B: Sample that finished experiment**
| Variable | Control | Treatment | Difference | P-value (diff.) |
|---|---|---|---|---|
| Age | 35.124 | 34.945 | -0.179 | 0.601 |
| Female | 0.490 | 0.504 | 0.013 | 0.648 |
| Male | 0.503 | 0.491 | -0.012 | 0.677 |
| Another gender | 0.007 | 0.005 | -0.001 | 0.789 |
| High school | 0.306 | 0.260 | -0.046* | 0.082 |
| Less than half postsecondary | 0.145 | 0.174 | 0.029 | 0.177 |
| More than half postsecondary | 0.154 | 0.167 | 0.014 | 0.525 |
| Complete postsecondary | 0.346 | 0.359 | 0.013 | 0.641 |
| Graduate degree | 0.049 | 0.039 | -0.010 | 0.410 |
| Self employed or employer | 0.144 | 0.141 | -0.003 | 0.875 |
| Employee | 0.696 | 0.705 | 0.009 | 0.750 |
| Not employed | 0.160 | 0.155 | -0.005 | 0.803 |
| Years of work experience | 10.853 | 11.215 | 0.362 | 0.341 |
| Observations | 612 | 562 |  |  |
| P-value (joint significance) | 0.616 |  |  |  |

*Notes:* Notes: This table shows the average characteristics at baseline of the control (column 1) and treatment (column 2) groups. Column 3 reports the difference between both groups, and column 4 reports the p-value of the difference in means test. In Panel A, the analysis is conducted for the entire sample, and in Panel B, for the sample that finished the experiment.

### Table A.2 (p. 39) — Table A.2: Comparison of participants that finished and did not finish the experiment

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Low education**

**Panel A: Low education**
|  | Finished experiment No | Finished experiment Yes | Difference | P-value (diff.) |
|---|---|---|---|---|
| Age | 35.767 | 34.852 | -0.915** | 0.039 |
| Female | 0.557 | 0.494 | -0.063* | 0.096 |
| Male | 0.439 | 0.502 | 0.063* | 0.096 |
| Another gender | 0.004 | 0.004 | 0.000 | 0.995 |
| High school | 0.653 | 0.640 | -0.012 | 0.734 |
| Less than half postsecondary | 0.347 | 0.360 | 0.012 | 0.734 |
| Self employed or employer | 0.137 | 0.150 | 0.013 | 0.634 |
| Employee | 0.611 | 0.633 | 0.022 | 0.551 |
| Not employed | 0.252 | 0.217 | -0.035 | 0.286 |
| Years of work experience | 10.626 | 10.310 | -0.316 | 0.548 |
| Observations | 262 | 520 |  |  |
| P-value (joint significance) | 0.260 |  |  |  |

**Panel Panel B: High education**

**Panel B: High education**
|  | Finished experiment No | Finished experiment Yes | Difference | P-value (diff.) |
|---|---|---|---|---|
| Age | 35.499 | 35.187 | -0.312 | 0.418 |
| Female | 0.499 | 0.498 | -0.000 | 0.997 |
| Male | 0.496 | 0.494 | -0.002 | 0.953 |
| Another gender | 0.006 | 0.008 | 0.002 | 0.690 |
| More than half postsecondary | 0.276 | 0.287 | 0.012 | 0.692 |
| Complete postsecondary | 0.635 | 0.633 | -0.002 | 0.948 |
| Graduate degree | 0.089 | 0.080 | -0.010 | 0.601 |
| Self employed or employer | 0.164 | 0.136 | -0.028 | 0.234 |
| Employee | 0.749 | 0.754 | 0.005 | 0.874 |
| Not employed | 0.086 | 0.110 | 0.024 | 0.218 |
| Years of work experience | 11.760 | 11.596 | -0.164 | 0.697 |
| Observations | 359 | 654 |  |  |
| P-value (joint significance) | 0.913 |  |  |  |

*Notes:* Notes: This table compares the average characteristics at baseline of participants who did not complete and who completed the entire experiment. Column 3 reports the difference between both groups, and column 4 reports the p-value of the difference in means test. Panel A presents statistics for the low-education group, and Panel B for the high-education group.

### Table A.3 (p. 40) — Table A.3: Balance between treatment and control by education level – sample that finished experiment

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Low education**

**Panel A: Low education**
|  | Control | Treatment | Difference | P-value (diff.) |
|---|---|---|---|---|
| Age | 34.797 | 34.914 | 0.117 | 0.821 |
| Female | 0.478 | 0.512 | 0.034 | 0.440 |
| Male | 0.518 | 0.484 | -0.035 | 0.433 |
| Another gender | 0.004 | 0.004 | 0.000 | 0.931 |
| High school | 0.678 | 0.598 | -0.079* | 0.061 |
| Less than half postsecondary | 0.322 | 0.402 | 0.079* | 0.061 |
| Self employed or employer | 0.149 | 0.152 | 0.003 | 0.922 |
| Employee | 0.627 | 0.639 | 0.013 | 0.768 |
| Not employed | 0.225 | 0.209 | -0.016 | 0.667 |
| Years of work experience | 9.931 | 10.738 | 0.807 | 0.176 |
| Observations | 276 | 244 |  |  |
| P-value (joint significance) | 0.436 |  |  |  |

**Panel Panel B: High education**

**Panel B: High education**
|  | Control | Treatment | Difference | P-value (diff.) |
|---|---|---|---|---|
| Age | 35.393 | 34.969 | -0.424 | 0.355 |
| Female | 0.500 | 0.497 | -0.003 | 0.936 |
| Male | 0.491 | 0.497 | 0.006 | 0.883 |
| Another gender | 0.009 | 0.006 | -0.003 | 0.698 |
| More than half postsecondary | 0.280 | 0.296 | 0.016 | 0.655 |
| Complete postsecondary | 0.631 | 0.635 | 0.004 | 0.910 |
| Graduate degree | 0.089 | 0.069 | -0.020 | 0.341 |
| Self employed or employer | 0.140 | 0.132 | -0.008 | 0.771 |
| Employee | 0.753 | 0.755 | 0.002 | 0.959 |
| Not employed | 0.107 | 0.113 | 0.006 | 0.805 |
| Years of work experience | 11.610 | 11.582 | -0.028 | 0.954 |
| Observations | 336 | 318 |  |  |
| P-value (joint significance) | 0.959 |  |  |  |

*Notes:* Notes: This table shows the average characteristics at baseline of the control (column 1) and treatment (column 2) groups, for the sample that finished the experiment. Column 3 reports the difference between both groups, and column 4 reports the p-value of the difference in means test. Panel A presents statistics for the low-education group, and Panel B for the high-education group.

### Table A.4 (p. 41) — Table A.4: Descriptive statistics by education group

Cells found on the page: 28/28 (table_cells).

**Panel Demographics**

**Demographics**
|  | Low education | High education |
|---|---|---|
| Age | 34.852 | 35.187 |
| Female | 0.494 | 0.498 |
| Male | 0.502 | 0.494 |
| Another gender | 0.004 | 0.008 |

**Panel Educational attainment**

**Educational attainment**
|  | Low education | High education |
|---|---|---|
| High school | 0.640 | 0.000 |
| Less than half postsecondary | 0.360 | 0.000 |
| More than half postsecondary | 0.000 | 0.287 |
| Complete postsecondary | 0.000 | 0.633 |
| Graduate degree | 0.000 | 0.080 |

**Panel Labor market characteristics**

**Labor market characteristics**
|  | Low education | High education |
|---|---|---|
| Self employed or employer | 0.150 | 0.136 |
| Employee | 0.633 | 0.754 |
| Not employed | 0.217 | 0.110 |
| Years of work experience | 10.310 | 11.596 |
| Observations | 520 | 654 |

*Notes:* Notes: This table shows the average characteristics of the low- and high-education participants.

### Table A.5 (p. 42) — Table A.5: Effect on follow-up scores

Cells found on the page: 57/57 (table_cells).

**Panel Low education**

**Low education**
|  | Overall (z-score) | Open ended (z-score) | Multiple choice (z-score) |
|---|---|---|---|
| 𝑌 𝐶 𝐿 | 0.000 | 0.000 | 0.000 |
| 𝑌 𝐶 𝐿 (SE) | (0.060) | (0.060) | (0.060) |
| 𝑌 𝑇 𝐿 | 0.171*** | 0.237*** | -0.078 |
| 𝑌 𝑇 𝐿 (SE) | (0.063) | (0.061) | (0.069) |
| 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 | 0.171** | 0.237*** | -0.078 |
| 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 (SE) | (0.087) | (0.086) | (0.091) |

**Panel High education**

**High education**
|  | Overall (z-score) | Open ended (z-score) | Multiple choice (z-score) |
|---|---|---|---|
| 𝑌 𝐶 𝐻 | 0.300*** | 0.260*** | 0.208*** |
| 𝑌 𝐶 𝐻 (SE) | (0.058) | (0.057) | (0.057) |
| 𝑌 𝑇 𝐻 | 0.371*** | 0.378*** | 0.133** |
| 𝑌 𝑇 𝐻 (SE) | (0.056) | (0.055) | (0.060) |
| 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 | 0.071 | 0.118 | -0.075 |
| 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 (SE) | (0.080) | (0.079) | (0.083) |

**Panel High vs. Low education**

**High vs. Low education**
|  | Overall (z-score) | Open ended (z-score) | Multiple choice (z-score) |
|---|---|---|---|
| 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 | 0.300*** | 0.260*** | 0.208** |
| 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 (SE) | (0.083) | (0.083) | (0.083) |
| 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 | 0.200** | 0.141* | 0.211** |
| 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 (SE) | (0.084) | (0.082) | (0.091) |
| (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) | -0.100 | -0.119 | 0.003 |
| (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) (SE) | (0.118) | (0.116) | (0.124) |
| Observations | 1174 | 1174 | 1174 |

*Notes:* Note: This table reports the results of estimations where the dependent variable is the score in the follow-up questions, standardized relative to the low-education control group: overall follow-up score (column 1), average across ten grading iterations of the open-ended question score (column 2), and multiple-choice score (column 3). The top and central panels show the mean of the control group and the difference between the treatment and control group for the low- and high-education groups, respectively. The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups. * significant at 10%; ** significant at 5%; *** significant at 1%.

### Table A.6 (p. 43) — Table A.6: Overall task score and AI use

Cells found on the page: 37/37 (table_cells).

**Panel Thinking through response**

**Thinking through response**
|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| Share of task components with any AI assistance | 1.495*** |  |  |  |  |  |
| Share of task components with any AI assistance (SE) | (0.089) |  |  |  |  |  |
| Detailed instructions for thinking through task (std. index) |  | 0.250*** |  |  |  |  |
| Detailed instructions for thinking through task (std. index) (SE) |  | (0.039) |  |  |  |  |

**Panel Generating the output**

**Generating the output**
|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| Explicitly requested AI to draft answer |  |  | 0.569*** |  |  |  |
| Explicitly requested AI to draft answer (SE) |  |  | (0.095) |  |  |  |
| Requested AI to extend or complete user output |  |  | 0.328 |  |  |  |
| Requested AI to extend or complete user output (SE) |  |  | (0.242) |  |  |  |
| Requested AI to edit user output |  |  | 0.586** |  |  |  |
| Requested AI to edit user output (SE) |  |  | (0.246) |  |  |  |
| Detailed instructions for drafting response (std. index) |  |  |  | 0.173*** |  |  |
| Detailed instructions for drafting response (std. index) (SE) |  |  |  | (0.029) |  |  |

**Panel Use of AI output**

**Use of AI output**
|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| Final output full copy/paste of AI content |  |  |  |  | 1.672*** |  |
| Final output full copy/paste of AI content (SE) |  |  |  |  | (0.577) |  |
| Final output partial copy/paste of AI content |  |  |  |  | 1.560*** |  |
| Final output partial copy/paste of AI content (SE) |  |  |  |  | (0.579) |  |
| Final output paraphrases AI content |  |  |  |  | 0.923 |  |
| Final output paraphrases AI content (SE) |  |  |  |  | (0.591) |  |

**Panel Workflow and orchestration of conversation**

**Workflow and orchestration of conversation**
|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| High initial specificity |  |  |  |  |  | 0.577*** |
| High initial specificity (SE) |  |  |  |  |  | (0.078) |
| Iterative engagement |  |  |  |  |  | 0.289*** |
| Iterative engagement (SE) |  |  |  |  |  | (0.080) |
| Structured workflow |  |  |  |  |  | 0.311*** |
| Structured workflow (SE) |  |  |  |  |  | (0.095) |
| Observations | 471 | 471 | 471 | 471 | 471 | 471 |
| R2 | 0.422 | 0.105 | 0.082 | 0.043 | 0.090 | 0.151 |

*Notes:* Notes: This table reports the result of several regressions where the dependent variable is the average score on the task (average across 10 grading iterations), standardized relative to the low-education control group. The sample is composed of treatment group participants who interacted with the AI assistant. All regressors are constructed from detailed logs of interactions with the AI assistant during the task. Measures of assistance with thinking through the response capture the share of task components (diagnostic questions and solution) for which participants requested AI help, as well as an index capture the degree to which participants requested disciplined, evidence-based reasoning from the assistant, and provided relevant contextual information. Measures of assistance with generating the output classify the way in which the participant requested type of drafting assistance requested(generate,extend,oredit),withnoexplicitassistancefordraftingastheomittedcategory. Theindexmeasuringdetailed instructionsfordraftingresponsecapturestheextenttowhichparticipantsguidedthewritingprocessthroughstylisticandcontent-specificconstraints. UseofAI-generatedoutputarebinaryindicatorsofwhetherthefinalresponseincorporatesAI-generatedtext through full copy-paste, partial copy-paste, or paraphrasing (with no direct use as the omitted category). The workflow measures are indicator variables that capture three dimensions of conversation orchestration: whether the first message provides sufficient context and direction (initial specificity), whether participants actively refine the interaction beyond a single exchange (iterative engagement), and whether they deliberately distribute their request across multiple substantive turns (structured workflow). All indicesarestandardizedrelativetothelow-educationgroup. SeeAppendixEforfurtherdetailsontheclassificationmethodology. * significant at 10%; ** significant at 5%; *** significant at 1%.

### Table B.1 (p. 17) — Table B.1: Sample Sizes

Cells found on the page: 13/13 (table_cells).

**Panel Recruitment and advancement throughout the experiment**

**Recruitment and advancement throughout the experiment**
| Stage | 𝑁 |
|---|---|
| Individuals invited to participate | 74,449 |
| Entered the experimental platform | 3,002 |
| Entered using a computer | 2,445 |
| Consented to participate | 1,858 |
| Completed demographic questions | 1,802 |
| Finished the experiment | 1,188 |

**Panel Exclusions**

**Exclusions**
| Stage | 𝑁 |
|---|---|
| Excluding 1 copied response | 1,187 |
| Excluding 3 submissions when the AI assistant was not functional | 1,184 |
| Excluding 10 unintelligible submissions | 1,174 |
| Final sample | 1,174 |

### Table D.1 (p. 26) — Table D.1: Correlation of scores between AI-grading iterations

Cells found on the page: 60/60 (table_cells).

| Iteration | Iteration 1 | Iteration 2 | Iteration 3 | Iteration 4 | Iteration 5 | Iteration 6 | Iteration 7 | Iteration 8 | Iteration 9 | Iteration 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Iteration 1 | — | 0.984 | 0.984 | 0.981 | 0.984 | 0.983 | 0.983 | 0.983 | 0.984 | 0.981 |
| Iteration 2 | 0.984 | — | 0.984 | 0.984 | 0.981 | 0.985 | 0.982 | 0.984 | 0.984 | 0.983 |
| Iteration 3 | 0.984 | 0.984 | — | 0.982 | 0.985 | 0.985 | 0.984 | 0.985 | 0.985 | 0.985 |
| Iteration 4 | 0.981 | 0.984 | 0.982 | — | 0.983 | 0.982 | 0.985 | 0.984 | 0.983 | 0.982 |
| Iteration 5 | 0.984 | 0.981 | 0.985 | 0.983 | — | 0.983 | 0.984 | 0.984 | 0.983 | 0.982 |
| Iteration 6 | 0.983 | 0.985 | 0.985 | 0.982 | 0.983 | — | 0.986 | 0.984 | 0.985 | 0.985 |
| Iteration 7 | 0.983 | 0.982 | 0.984 | 0.985 | 0.984 | 0.986 | — | 0.986 | 0.984 | 0.985 |
| Iteration 8 | 0.983 | 0.984 | 0.985 | 0.984 | 0.984 | 0.984 | 0.986 | — | 0.984 | 0.983 |
| Iteration 9 | 0.984 | 0.984 | 0.985 | 0.983 | 0.983 | 0.985 | 0.984 | 0.984 | — | 0.984 |
| Iteration 10 | 0.981 | 0.983 | 0.985 | 0.982 | 0.982 | 0.985 | 0.985 | 0.983 | 0.984 | — |

*Notes:* Note: This table reports the correlation across iterations of the AI-generated task scores.

### Table D.2 (p. 28) — Table D.2: Correlation between human-codified scores and AI-obtained scores

Cells found on the page: 8/8 (table_cells).

|  | Pearson | Spearman |
|---|---|---|
| Average across graders | 0.951 | 0.957 |
| Grader 1 | 0.918 | 0.939 |
| Grader 2 | 0.950 | 0.951 |

*Notes:* Note: This table reports the Pearson and Spearman rank correlations between AI-generated task scores and human-coded scores for a random sample of 117 responses. “Average across graders” refers to the average of the two human graders’ scores.

### Table D.3 (p. 34) — Table D.3: Correlation between independently developed and own AI-assisted scores

Cells found on the page: 9/9 (table_cells).

|  | Pearson | Spearman |
|---|---|---|
| Strategy 1 | 0.936 | 0.939 |
| Strategy 2 | 0.928 | 0.926 |
| Strategy 3 | 0.784 | 0.934 |

*Notes:* Note: This table reports the Pearson and Spearman rank correlations between our own AI-generated taskscoresandthescoresobtainedbytheindependentresearcherunderallthreestrategies. Forstrategy 1 and 2, we compare the overall score for each strategy on a 0–10 scale with the average overall score across 10 iterations of our own AI-assisted grading, also on a 0–10 scale. For strategy 3, we compare the Elo rating obtained in strategy 3 (standardized within task by the mean and standard deviation of the low-education control group) against our own AI-generated task scores (standardized by the mean and standard deviation of the low-education control group).

### Figure 1 (p. 33) — Figure 1: Effects of AI assistance on overall task score by education level

The figure plots the treatment effects on the overall task score and their differences by education level, both absolute and relative.

| label | value |
|---|---|
| Low education treatment vs. control | Δ=1.242 pv<0.01 |
| High education treatment vs. control | Δ=0.834 pv<0.01 |
| High vs low education (control) | Δ=0.548 (pv<0.01) |
| High vs. low education (treatment) | Δ=0.139 (pv=0.110) |
| Treatment effects difference | Δ=-0.408 pv<0.01 |

Numbers found on the page: 5/5.

### Figure 2 (p. 34) — Figure 2: Distribution of overall task score by treatment and education group

Shows the distribution of overall task score by treatment and education groups.

### Figure A.1 (p. 44) — Figure A.1: Perceived task difficulty by treatment and education group

Shows the distribution of the perceived difficulty of the task by treatment group and education group.

### Figure A.2 (p. 45) — Figure A.2: Familiarity with the task in the control group by education level

Shows the distribution of participants' familiarity with the task by education level for the sample of individuals in the control group.

### Figure A.3 (p. 46) — Figure A.3: Experiment completion rate by education and treatment group

Shows the share of participants that finished the experiment for each education and treatment group.

| label | value |
|---|---|
| Low education difference p-value | pv=0.925 |
| High education difference p-value | pv=0.221 |
| F-test of equality of completion rate across groups | p-value=0.530 |

Numbers found on the page: 3/3.

### Figure A.4 (p. 47) — Figure A.4: Frequency of previous AI use in the control group by education level

Plots the frequency of prior AI use for low- and high-education participants in the control group.

### Figure A.5 (p. 48) — Figure A.5: AI use by education and treatment group

Shows the share of participants that used AI to complete the experimental task, for each education and treatment group.

### Figure A.6 (p. 49) — Figure A.6: Treatment effects by education group – Sensitivity of results to grading iterations

Plots treatment effects on the overall task score using each individual grading iteration as the final score.

### Figure A.7 (p. 50) — Figure A.7: Treatment effects by education group – Robustness to alternative grading procedures

Summarizes a series of robustness checks for the estimated treatment effects on the overall task score using alternative LLMs and independently developed strategies.

### Figure A.8 (p. 51) — Figure A.8: Treatment effects by education group – Additional robustness checks

Summarizes additional robustness checks for the estimated treatment effects varying controls, sample, and education definitions.

### Figure A.9 (p. 52) — Figure A.9: Self-reported usefulness and comfort of using the AI assistant in the treatment group by education group

Shows the distribution of perceived usefulness and self-reported comfort of using the AI assistant.

### Figure B.1 (p. 56) — Figure B.1: Comparison of maximum change in word count between consecutive snapshots during task

Shows the distribution in the maximum word count change between consecutive snapshots of participants' task responses.

### Figure D.1 (p. 62) — Figure D.1: Distribution of the variation in scores across AI-grading iterations

Plots the distribution of the difference between the minimum and maximum score for each response across ten AI-grading iterations.

### Figure D.2 (p. 64) — Figure D.2: Relationship between human-codified scores and AI-obtained scores

Plots the human-coded scores against the AI-generated task scores for a random sample of 117 responses.

### Figure D.3 (p. 68) — Figure D.3: Own and independently developed AI-assisted scores – Strategy 1

Plots the scores obtained by the independent researcher using Strategy 1 against own AI-generated task scores.

### Figure D.4 (p. 68) — Figure D.4: Own and independently developed AI-assisted scores – Strategy 2

Plots the scores obtained by the independent researcher using Strategy 2 against own AI-generated task scores.

### Figure D.5 (p. 69) — Figure D.5: Own and independently developed AI-assisted scores – Strategy 3

Plots the scores obtained by the independent researcher using Strategy 3 against own AI-generated task scores.

### Numbers stated in the text

- p. 3 ✓ “In our preregistered online experiment, 1,174 individuals aged 25 to 45 from Argentina were recruited to complete a workplace-relevant task with randomized access to an AI assistant.” — Overall sample size and demographics
- p. 3 ✓ “Measured in standard deviations (SD) relative to the low-education control group, AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” — AI effect on task score by education
- p. 3 ✓ “In the absence of AI access, high-education individuals outperform low-education individuals by 0.548 SD.” — Baseline performance gap
- p. 3 ✓ “Importantly, this gap between low- and high-education participants falls to 0.139 SD with AI access, closing 75% of the baseline difference.” — Remaining gap with AI access
- p. 4 ✓ “If anything, AI access modestly improves follow-up performance among lower-education participants by about 0.171 SD, while higher-education participants also show a small, non-significant gain.” — Carry-over effect on unassisted follow-up
- p. 4 ✓ “Despite these gains, lower-education treated participants still lag behind their higher-education counterparts in the follow-up by 0.200 SD, indicating that underlying human capital continues to shape unassisted performance.” — Remaining gap in follow-up performance
- p. 5 ✓ “In an online experiment with 444 college-educated professionals, Noy and Zhang (2023) find that access to ChatGPT increases output quality by about 0.45 SD and reduces completion time by about 0.83 SD, with larger gains for lower baseline performers.” — Reference to previous study sample and effects
- p. 5 ✓ “In a lab-in-the-field experiment with 758 Boston Consulting Group consultants, Dell’Acqua et al. (2026) show that AI access raises productivity and output quality for tasks within the “jagged technological frontier” (e.g., completing 12.2% more tasks and doing so 25.1% faster, with quality gains exceeding 40%).” — Reference to previous study sample and effects
- p. 5 ✓ “In a field rollout of an AI assistant to 5,172 customer-support agents, Brynjolfsson et al. (2025) estimate an average 15% increase in issues resolved per hour, driven by gains of roughly 30–34% among novice or lower-skilled agents and small effects for the most experienced agents.” — Reference to previous study sample and effects
- p. 5 ✓ “Finally, Cui et al. (Forthcoming) study three field experiments with 4,867 software developers and report that access to an AI coding assistant increases completed tasks by 26% on average, with larger effects among less experienced developers.” — Reference to previous study sample and effects
- p. 7 ✓ “In addition to each panel’s standard participation arrangements, participants could earn up to AR$ 25,000 (approximately US$ 18) in supermarket gift cards based on their performance in the task and some follow-up questions related to the task.” — Incentive structure
- p. 7 ✓ “The experiment was designed to be completed in 20 minutes, with a maximum time limit of one hour. Participants took 21 minutes on average to complete the experiment.” — Experiment duration
- p. 7 ✓ “For simplicity and for fairness reasons, we assigned participants to one of three equally sized payment tiers (AR$ 0, AR$ 12,500, or AR$ 25,000) based on their relative performance compared to other participants within the same treatment and education group (low/high).” — Payment tiers
- p. 8 ✓ “We obtained a sample of 1,174 individuals, 520 low-education and 654 high-education.” — Sample composition by education level
- p. 8 ✓ “Our sample is moderately unbalanced in terms of educational attainment (44% low- and 56% high-education) because the requirement of completing the task using a personal computer proved to be slightly more limiting for participation among low-education subjects.” — Sample composition balance
- p. 9 ✓ “Overall, 94% of treated participants interacted with the virtual assistant during the tutorial, and 77% completed the tutorial module (76% low- and 77% high-education).” — Tutorial completion rates
- p. 11 ✓ “Of the 1,795 participants who met the eligibility criteria, 1,174 (65%) completed the experiment.” — Experiment completion rate
- p. 11 ✓ “In the low-education group, 64% of participants have only a high school diploma, and the remaining 36% have less than half of a postsecondary degree.” — Low-education sample details
- p. 12 ✓ “In the high-education group, 29% of participants completed more than half of a postsecondary degree without finishing it, 63% completed their postsecondary studies, and 8% have a graduate degree.” — High-education sample details
- p. 12 ✓ “In terms of labor-market characteristics, 78% of low-education participants are currently employed (15% are employers or self-employed, and 63% are employees), whereas 89% of the high-education participants currently work (14% as employers/self-employed, and 75% as employees).” — Labor-market characteristics of sample
- p. 12 ✓ “High-education individuals also report, on average, one additional year of work experience (11.6 vs. 10.3 years).” — Work experience difference
- p. 12 ✓ “Takeup was high, with 84% of treated participants using the virtual assistant during the task (81% low education and 86% high education).” — AI assistant takeup rate
- p. 12 ✓ “In the control group, 31% of participants left the page during the task (vs. 19% in the treatment group).” — Page exit rates during task
- p. 13 ✓ “Using these two methods, we detected potential AI use for 6% of control-group participants based on direct evidence and an additional 7% based on abrupt word-count changes.” — AI use detection in control group
- p. 13 ✓ “Overall, we estimate that 13% of the control-group participants were noncompliant (11% among low-education and 15% among high-education participants), implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” — Noncompliance rates
- p. 15 ✓ “their high-education counterparts perform 0.548 standard deviations (SD) higher in the overall score,16 with the gap reflecting differences in both the content and writing subcomponents (see Section 4.2” — Baseline score gap
- p. 14 ✓ “The overall score increases by 1.242 SD for those in the low-education group, whereas the impact of the assistant for high-education subjects is 0.834 SD (both estimates are statistically significant at the 1% level).” — Treatment effects on overall score
- p. 14 ✓ “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group with respect to that of the high-education group.” — Difference in treatment effects by education
- p. 15 ✓ “High-education individuals with access to the AI assistant still outperform their low-education counterparts by 0.139 SD, a large and economically meaningful difference (although marginally insignificant, with p-value=0.110).” — Remaining gap with AI access
- p. 16 ✓ “The AI assistance generates a pronounced rightward shift in the score distribution for both education groups, but only about 13% of treated low-education participants and about 21% of treated high-education subjects end up with a score in the top category (9.75 to 10).” — Top score achievement rates
- p. 16 ✓ “Among treated participants, high-education individuals still outperform low-education individuals by 0.122 SD in writing and 0.136 SD in content, although we are underpowered to detect these differences (p-values are 0.127 and 0.122, respectively).” — Remaining gap in subcomponents
- p. 16 ✓ “Among low-education subjects, time falls by 0.961 minutes relative to a control-group average of 10.697 minutes (significant at the 10% level).” — Effect on task completion time for low-education group
- p. 16 ✓ “Among high-education participants, the reduction is larger at 1.514 minutes relative to a control-group average of 10.423 minutes (significant at the 1% level).” — Effect on task completion time for high-education group
- p. 17 ✓ “The combination of both factors implies that high-education treated participants finish the task 0.827 minutes faster on average than low-education treated participants (marginally insignificant, with p-value=0.113).” — Difference in completion times between treated groups
- p. 17 ✓ “As seen in Panels A and B of Appendix Figure A.1, treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy” (statistically significant at the 10% level), with no differential effect by education.” — Effect on perceived task difficulty
- p. 18 ✓ “As shown in Table 1, their follow-up score rises by 0.171 SD (significant at the 5% level). For high-education individuals, the estimated treatment effect is smaller (0.071 SD) and not statistically significant.” — Follow-up score treatment effects
- p. 18 ✓ “Third, despite the positive effect of access to AI on the follow-up scores of low-education participants, they still lag behind their high-education counterparts by 0.200 SD (significant at the 5% level).” — Remaining follow-up score gap
- p. 19 ✓ “Among low-education treated participants, 27% are in the high engagement/high assistance group, 21% in the low engagement/high assistance group, 26% in the high engagement/low assistance group, and 26% in the low engagement/low assistance group.” — Distribution across engagement groups for low education
- p. 20 ✓ “In the pooled specification, the follow-up score for the high-engagement/high-assistance group is 0.732 SD, compared with 0.065 SD for the low-engagement/high-assistance group (p-value of the 21Fordetailsontheconstructionofthisvariable” — Follow-up score difference by engagement group
- p. 20 ✓ “We analyze the recorded conversations with the AI assistant for the 471 treated participants who used the assistant (out of a total of 562 in the combined treatment group)...” — Sample of analyzed chat logs
- p. 21 ✓ “Overall, our measures of AI use correlate positively with overall task scores, and together explain almost 49% of the variation in overall scores within the group of treated participants who used the AI assistant to complete the task” — Explanatory power of AI use measures
- p. 21 ✓ “Participants in both groups send a similar number of messages (almost 3 on average) and a similar amount of text (measured by number of characters), and they request AI help in working through the task for a comparable share of task components (around 61% in both groups).” — AI interaction intensity similarities
- p. 21 ✓ “The majority of participants explicitly request the assistant to generate the output: around 67% directly ask the AI to draft the response, and only a minor share ask the assistant to extend or edit a user-written draft.” — Drafting assistance requests
- p. 21 ✓ “High-education participants provide more detailed instructions aimed at guiding how the assistant thinks through the response, scoring 0.174 SD higher on the index capturing this.” — Instruction detail difference
- p. 21 ✓ “High-education participants are slightly more likely to provide content-specific instructions for the AI assistant to generate the output, scoring 0.066 SD higher on an index measuring this.” — Drafting instruction quality difference
- p. 21 ✓ “Furthermore, high-education participants better organize their interaction with the assistant, with a higher likelihood of having an initial prompt that is highly specific (6.7 percentage points), and a higher likelihood of having a structured workflow (7.5 percentage points), consistent with a more systematic orchestration of the conversation.” — Workflow organization differences
- p. 21 ✓ “Most participants rely on AI-generated content in their final output: 64% of final submissions include a full copy-paste of AI-generated text, and 34% partially rely on AI-generated text; only a small minority rely exclusively on self-generated content.” — Reliance on AI output
- p. 23 ✓ “Low-education participants are 10 percentage points more likely to fully copy and paste AI-generated text into their final answer, whereas high-education participants are 9.3 percentage points more likely to only partially incorporate AI-generated content...” — Difference in copy-paste reliance
- p. 24 ✓ “The figure also presents the estimated effects after removing from the sample 25 responses classified as very low quality (about 2% of the sample).” — Exclusion of low-quality responses
- p. 24 ✓ “The correlation between our main score and the Elo-based score is still very high at 0.78, which gives us confidence that we are truly capturing some underlying latent performance.” — Correlation with Elo-based score

## c. The estimates mapped to the estimands

### est_1_1 — In task_1, T1 versus C on out_1, for Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1_main | main | Table 1, panel Low education, col Overall (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 1.242 |  | 1174 | 1.242*** | 1.242 | mean_difference | SDs | 0.088 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171** \|” | p. 3 ✓ “Measured in standard deviations (SD) relative to the low-education control group, AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” |
| est_1_1_supp | supporting | Figure 1 | Difference in means |  |  |  |  |  |  |  | Δ=1.242 | 1.242 | mean_difference | SDs |  |  |  | pv<0.01 |  |  | p. 35 ✓ “-education sample: treatment vs. control 05101520012345678910Overall” |  |

*Why est_1_1_main is the main estimate:* Main table presenting primary results.

### est_1_2 — In task_1, T1 versus C on out_1, for High education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_2_main | main | Table 1, panel High education, col Overall (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 | Difference in means |  | 0.548 |  |  | 1.382 |  | 1174 | 0.834*** | 0.834 | mean_difference | SDs | 0.084 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071 \|” | p. 3 ✓ “Measured in standard deviations (SD) relative to the low-education control group, AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” |
| est_1_2_supp | supporting | Figure 1 | Difference in means |  |  |  |  |  |  |  | Δ=0.834 | 0.834 | mean_difference | SDs |  |  |  | pv<0.01 |  |  | p. 34 ✓ “- High education treatment vs. control: Δ=0.834 pv<0.01” |  |

*Why est_1_2_main is the main estimate:* Main table presenting primary results.

### est_1_3 — In task_1, C versus C on out_1, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_3_main | main | Table 1, panel High vs. Low education, col Overall (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 0.548 |  | 1174 | 0.548*** | 0.548 | mean_difference | SDs | 0.086 |  |  |  |  |  | p. 31 ✓ “𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 \| 0.548*** \| 0.503*** \| 0.525*** \| 0.152*** \| -0.274 \| 0.300*** \|” | p. 3 ✓ “In the absence of AI access, high-education individuals outperform low-education individuals by 0.548 SD.” |
| est_1_3_supp | supporting | Figure 1 | Difference in means |  |  |  |  |  |  |  | Δ=0.548 | 0.548 | mean_difference | SDs |  |  |  | pv<0.01 |  |  | p. 33 ✓ “- High vs low education (control): Δ=0.548 (pv<0.01)” |  |

*Why est_1_3_main is the main estimate:* Main table presenting primary results.

### est_1_4 — In task_1, T1 versus T1 on out_1, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_4_main | main | Table 1, panel High vs. Low education, col Overall (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 | Difference in means |  | 1.242 |  |  | 1.382 |  | 1174 | 0.139 | 0.139 | mean_difference | SDs | 0.087 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 \| 0.139 \| 0.122 \| 0.136 \| 0.040 \| -0.827 \| 0.200** \|” | p. 3 ✓ “Importantly, this gap between low- and high-education participants falls to 0.139 SD with AI access, closing 75% of the baseline difference.” |
| est_1_4_supp | supporting | Figure 1 | Difference in means |  |  |  |  |  |  |  | Δ=0.139 | 0.139 | mean_difference | SDs |  |  |  | pv=0.110 |  |  | p. 33 ✓ “- High vs. low education (treatment): Δ=0.139 (pv=0.110)” |  |

*Why est_1_4_main is the main estimate:* Main table presenting primary results.

### est_1_5 — In task_1, T1 versus C on out_1, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_5_main | main | Table 1, panel High vs. Low education, col Overall (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) | Difference in differences |  |  |  |  |  |  | 1174 | -0.408*** | -0.408 | difference_in_differences | SDs | 0.122 |  |  |  |  |  | p. 31 ✓ “(𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100 \|” | p. 14 ✓ “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group with respect to that of the high-education group.” |
| est_1_5_supp | supporting | Figure 1 | Difference in differences |  |  |  |  |  |  |  | Δ=-0.408 | -0.408 | difference_in_differences | SDs |  |  |  | pv<0.01 |  |  | p. 34 ✓ “- Treatment effects difference: Δ=-0.408 pv<0.01” |  |

*Why est_1_5_main is the main estimate:* Main table presenting primary results.

### est_2_1 — In task_1, T1 versus C on out_2, for Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_1_main | main | Table 1, panel Low education, col Writing (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 1.201 |  | 1174 | 1.201*** | 1.201 | mean_difference | SDs | 0.084 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171** \|” |  |

*Why est_2_1_main is the main estimate:* Main table presenting primary results.

### est_2_2 — In task_1, T1 versus C on out_2, for High education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_2_main | main | Table 1, panel High education, col Writing (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 | Difference in means |  | 0.503 |  |  | 1.323 |  | 1174 | 0.820*** | 0.82 | mean_difference | SDs | 0.078 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071 \|” |  |

*Why est_2_2_main is the main estimate:* Main table presenting primary results.

### est_2_3 — In task_1, C versus C on out_2, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_3_main | main | Table 1, panel High vs. Low education, col Writing (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 0.503 |  | 1174 | 0.503*** | 0.503 | mean_difference | SDs | 0.082 |  |  |  |  |  | p. 31 ✓ “𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 \| 0.548*** \| 0.503*** \| 0.525*** \| 0.152*** \| -0.274 \| 0.300*** \|” |  |

*Why est_2_3_main is the main estimate:* Main table presenting primary results.

### est_2_4 — In task_1, T1 versus T1 on out_2, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_4_main | main | Table 1, panel High vs. Low education, col Writing (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 | Difference in means |  | 1.201 |  |  | 1.323 |  | 1174 | 0.122 | 0.122 | mean_difference | SDs | 0.08 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 \| 0.139 \| 0.122 \| 0.136 \| 0.040 \| -0.827 \| 0.200** \|” | p. 16 ✓ “Among treated participants, high-education individuals still outperform low-education individuals by 0.122 SD in writing and 0.136 SD in content, although we are underpowered to detect these differences (p-values are 0.127 and 0.122, respectively).” |

*Why est_2_4_main is the main estimate:* Main table presenting primary results.

### est_2_5 — In task_1, T1 versus C on out_2, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_5_main | main | Table 1, panel High vs. Low education, col Writing (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) | Difference in differences |  |  |  |  |  |  | 1174 | -0.382*** | -0.382 | difference_in_differences | SDs | 0.114 |  |  |  |  |  | p. 31 ✓ “(𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100 \|” |  |

*Why est_2_5_main is the main estimate:* Main table presenting primary results.

### est_3_1 — In task_1, T1 versus C on out_3, for Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_1_main | main | Table 1, panel Low education, col Content (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 1.166 |  | 1174 | 1.166*** | 1.166 | mean_difference | SDs | 0.089 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171** \|” |  |

*Why est_3_1_main is the main estimate:* Main table presenting primary results.

### est_3_2 — In task_1, T1 versus C on out_3, for High education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_2_main | main | Table 1, panel High education, col Content (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 | Difference in means |  | 0.525 |  |  | 1.302 |  | 1174 | 0.777*** | 0.777 | mean_difference | SDs | 0.085 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071 \|” |  |

*Why est_3_2_main is the main estimate:* Main table presenting primary results.

### est_3_3 — In task_1, C versus C on out_3, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_3_main | main | Table 1, panel High vs. Low education, col Content (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 0.525 |  | 1174 | 0.525*** | 0.525 | mean_difference | SDs | 0.086 |  |  |  |  |  | p. 31 ✓ “𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 \| 0.548*** \| 0.503*** \| 0.525*** \| 0.152*** \| -0.274 \| 0.300*** \|” |  |

*Why est_3_3_main is the main estimate:* Main table presenting primary results.

### est_3_4 — In task_1, T1 versus T1 on out_3, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_4_main | main | Table 1, panel High vs. Low education, col Content (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 | Difference in means |  | 1.166 |  |  | 1.302 |  | 1174 | 0.136 | 0.136 | mean_difference | SDs | 0.088 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 \| 0.139 \| 0.122 \| 0.136 \| 0.040 \| -0.827 \| 0.200** \|” | p. 16 ✓ “Among treated participants, high-education individuals still outperform low-education individuals by 0.122 SD in writing and 0.136 SD in content, although we are underpowered to detect these differences (p-values are 0.127 and 0.122, respectively).” |

*Why est_3_4_main is the main estimate:* Main table presenting primary results.

### est_3_5 — In task_1, T1 versus C on out_3, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_5_main | main | Table 1, panel High vs. Low education, col Content (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) | Difference in differences |  |  |  |  |  |  | 1174 | -0.389*** | -0.389 | difference_in_differences | SDs | 0.123 |  |  |  |  |  | p. 31 ✓ “(𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100 \|” |  |

*Why est_3_5_main is the main estimate:* Main table presenting primary results.

### est_4_1 — In task_1, T1 versus C on out_4, for Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_1_main | main | Table 1, panel Low education, col Detected root cause (0/1), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.495 |  |  | 0.841 |  | 1174 | 0.346*** | 0.346 | mean_difference |  | 0.036 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171** \|” |  |

*Why est_4_1_main is the main estimate:* Main table presenting primary results.

### est_4_2 — In task_1, T1 versus C on out_4, for High education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_2_main | main | Table 1, panel High education, col Detected root cause (0/1), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 | Difference in means |  | 0.647 |  |  | 0.881 |  | 1174 | 0.234*** | 0.234 | mean_difference |  | 0.031 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071 \|” |  |

*Why est_4_2_main is the main estimate:* Main table presenting primary results.

### est_4_3 — In task_1, C versus C on out_4, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_3_main | main | Table 1, panel High vs. Low education, col Detected root cause (0/1), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.495 |  |  | 0.647 |  | 1174 | 0.152*** | 0.152 | mean_difference |  | 0.038 |  |  |  |  |  | p. 31 ✓ “𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 \| 0.548*** \| 0.503*** \| 0.525*** \| 0.152*** \| -0.274 \| 0.300*** \|” |  |

*Why est_4_3_main is the main estimate:* Main table presenting primary results.

### est_4_4 — In task_1, T1 versus T1 on out_4, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_4_main | main | Table 1, panel High vs. Low education, col Detected root cause (0/1), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 | Difference in means |  | 0.841 |  |  | 0.881 |  | 1174 | 0.040 | 0.04 | mean_difference |  | 0.028 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 \| 0.139 \| 0.122 \| 0.136 \| 0.040 \| -0.827 \| 0.200** \|” |  |

*Why est_4_4_main is the main estimate:* Main table presenting primary results.

### est_4_5 — In task_1, T1 versus C on out_4, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_5_main | main | Table 1, panel High vs. Low education, col Detected root cause (0/1), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) | Difference in differences |  |  |  |  |  |  | 1174 | -0.112** | -0.112 | difference_in_differences |  | 0.048 |  |  |  |  |  | p. 31 ✓ “(𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100 \|” |  |

*Why est_4_5_main is the main estimate:* Main table presenting primary results.

### est_5_1 — In task_1, T1 versus C on out_5, for Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1_main | main | Table 1, panel Low education, col Duration (minutes), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 | Difference in means |  | 10.697 |  |  | 9.736 |  | 1174 | -0.961* | -0.961 | mean_difference | minutes | 0.541 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171** \|” | p. 16 ✓ “Among low-education subjects, time falls by 0.961 minutes relative to a control-group average of 10.697 minutes (significant at the 10% level).” |

*Why est_5_1_main is the main estimate:* Main table presenting primary results.

### est_5_2 — In task_1, T1 versus C on out_5, for High education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_2_main | main | Table 1, panel High education, col Duration (minutes), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 | Difference in means |  | 10.423 |  |  | 8.909 |  | 1174 | -1.514*** | -1.514 | mean_difference | minutes | 0.465 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071 \|” | p. 16 ✓ “Among high-education participants, the reduction is larger at 1.514 minutes relative to a control-group average of 10.423 minutes (significant at the 1% level).” |

*Why est_5_2_main is the main estimate:* Main table presenting primary results.

### est_5_3 — In task_1, C versus C on out_5, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_3_main | main | Table 1, panel High vs. Low education, col Duration (minutes), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 | Difference in means |  | 10.697 |  |  | 10.423 |  | 1174 | -0.274 | -0.274 | mean_difference | minutes | 0.486 |  |  |  |  |  | p. 31 ✓ “𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 \| 0.548*** \| 0.503*** \| 0.525*** \| 0.152*** \| -0.274 \| 0.300*** \|” |  |

*Why est_5_3_main is the main estimate:* Main table presenting primary results.

### est_5_4 — In task_1, T1 versus T1 on out_5, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_4_main | main | Table 1, panel High vs. Low education, col Duration (minutes), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 | Difference in means |  | 9.736 |  |  | 8.909 |  | 1174 | -0.827 | -0.827 | mean_difference | minutes | 0.522 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 \| 0.139 \| 0.122 \| 0.136 \| 0.040 \| -0.827 \| 0.200** \|” | p. 17 ✓ “The combination of both factors implies that high-education treated participants finish the task 0.827 minutes faster on average than low-education treated participants (marginally insignificant, with p-value=0.113).” |

*Why est_5_4_main is the main estimate:* Main table presenting primary results.

### est_5_5 — In task_1, T1 versus C on out_5, for High vs. Low education, at Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_5_main | main | Table 1, panel High vs. Low education, col Duration (minutes), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) | Difference in differences |  |  |  |  |  |  | 1174 | -0.553 | -0.553 | difference_in_differences | minutes | 0.713 |  |  |  |  |  | p. 31 ✓ “(𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100 \|” |  |

*Why est_5_5_main is the main estimate:* Main table presenting primary results.

### est_6_1 — In task_1, T1 versus C on out_6, for Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1_main | main | Table 1, panel Low education, col Follow-up (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 0.171 |  | 1174 | 0.171** | 0.171 | mean_difference | SDs | 0.087 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171** \|” | p. 18 ✓ “As shown in Table 1, their follow-up score rises by 0.171 SD (significant at the 5% level). For high-education individuals, the estimated treatment effect is smaller (0.071 SD) and not statistically significant.” |
| est_6_1_supp | supporting | Table A.5, panel Low education, col Overall (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 0.171 |  | 1174 | 0.171** | 0.171 | mean_difference | SDs | 0.087 |  |  |  |  |  | p. 42 ✓ “𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 \| 0.171** \| 0.237*** \| -0.078 \|” |  |

*Why est_6_1_main is the main estimate:* Main table presenting primary results.

### est_6_2 — In task_1, T1 versus C on out_6, for High education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_2_main | main | Table 1, panel High education, col Follow-up (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 | Difference in means |  | 0.3 |  |  | 0.371 |  | 1174 | 0.071 | 0.071 | mean_difference | SDs | 0.08 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071 \|” | p. 18 ✓ “As shown in Table 1, their follow-up score rises by 0.171 SD (significant at the 5% level). For high-education individuals, the estimated treatment effect is smaller (0.071 SD) and not statistically significant.” |
| est_6_2_supp | supporting | Table A.5, panel High education, col Overall (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 | Difference in means |  | 0.3 |  |  | 0.371 |  | 1174 | 0.071 | 0.071 | mean_difference | SDs | 0.08 |  |  |  |  |  | p. 42 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 \| 0.071 \| 0.118 \| -0.075 \|” |  |

*Why est_6_2_main is the main estimate:* Main table presenting primary results.

### est_6_3 — In task_1, C versus C on out_6, for High vs. Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_3_main | main | Table 1, panel High vs. Low education, col Follow-up (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 0.3 |  | 1174 | 0.300*** | 0.3 | mean_difference | SDs | 0.083 |  |  |  |  |  | p. 31 ✓ “𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 \| 0.548*** \| 0.503*** \| 0.525*** \| 0.152*** \| -0.274 \| 0.300*** \|” |  |
| est_6_3_supp | supporting | Table A.5, panel High vs. Low education, col Overall (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 0.3 |  | 1174 | 0.300*** | 0.3 | mean_difference | SDs | 0.083 |  |  |  |  |  | p. 42 ✓ “𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 \| 0.300*** \| 0.260*** \| 0.208** \|” |  |

*Why est_6_3_main is the main estimate:* Main table presenting primary results.

### est_6_4 — In task_1, T1 versus T1 on out_6, for High vs. Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_4_main | main | Table 1, panel High vs. Low education, col Follow-up (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 | Difference in means |  | 0.171 |  |  | 0.371 |  | 1174 | 0.200** | 0.2 | mean_difference | SDs | 0.084 |  |  |  |  |  | p. 31 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 \| 0.139 \| 0.122 \| 0.136 \| 0.040 \| -0.827 \| 0.200** \|” | p. 18 ✓ “Third, despite the positive effect of access to AI on the follow-up scores of low-education participants, they still lag behind their high-education counterparts by 0.200 SD (significant at the 5% level).” |
| est_6_4_supp | supporting | Table A.5, panel High vs. Low education, col Overall (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 | Difference in means |  | 0.171 |  |  | 0.371 |  | 1174 | 0.200** | 0.2 | mean_difference | SDs | 0.084 |  |  |  |  |  | p. 42 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 \| 0.200** \| 0.141* \| 0.211** \|” |  |

*Why est_6_4_main is the main estimate:* Main table presenting primary results.

### est_6_5 — In task_1, T1 versus C on out_6, for High vs. Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_5_main | main | Table 1, panel High vs. Low education, col Follow-up (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) | Difference in differences |  |  |  |  |  |  | 1174 | -0.100 | -0.1 | difference_in_differences | SDs | 0.118 |  |  |  |  |  | p. 31 ✓ “(𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100 \|” |  |
| est_6_5_supp | supporting | Table A.5, panel High vs. Low education, col Overall (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) | Difference in differences |  |  |  |  |  |  | 1174 | -0.100 | -0.1 | difference_in_differences | SDs | 0.118 |  |  |  |  |  | p. 42 ✓ “(𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) \| -0.100 \| -0.119 \| 0.003 \|” |  |

*Why est_6_5_main is the main estimate:* Main table presenting primary results.

### est_7_1 — In task_1, T1 versus C on out_7, for Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1_main | main | Table A.5, panel Low education, col Open ended (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 0.237 |  | 1174 | 0.237*** | 0.237 | mean_difference | SDs | 0.086 |  |  |  |  |  | p. 42 ✓ “𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 \| 0.171** \| 0.237*** \| -0.078 \|” |  |

*Why est_7_1_main is the main estimate:* Appendix table providing sole decomposition of follow-up outcome.

### est_7_2 — In task_1, T1 versus C on out_7, for High education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_2_main | main | Table A.5, panel High education, col Open ended (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 | Difference in means |  | 0.26 |  |  | 0.378 |  | 1174 | 0.118 | 0.118 | mean_difference | SDs | 0.079 |  |  |  |  |  | p. 42 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 \| 0.071 \| 0.118 \| -0.075 \|” |  |

*Why est_7_2_main is the main estimate:* Appendix table providing sole decomposition of follow-up outcome.

### est_7_3 — In task_1, C versus C on out_7, for High vs. Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_3_main | main | Table A.5, panel High vs. Low education, col Open ended (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 0.26 |  | 1174 | 0.260*** | 0.26 | mean_difference | SDs | 0.083 |  |  |  |  |  | p. 42 ✓ “𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 \| 0.300*** \| 0.260*** \| 0.208** \|” |  |

*Why est_7_3_main is the main estimate:* Appendix table providing sole decomposition of follow-up outcome.

### est_7_4 — In task_1, T1 versus T1 on out_7, for High vs. Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_4_main | main | Table A.5, panel High vs. Low education, col Open ended (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 | Difference in means |  | 0.237 |  |  | 0.378 |  | 1174 | 0.141* | 0.141 | mean_difference | SDs | 0.082 |  |  |  |  |  | p. 42 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 \| 0.200** \| 0.141* \| 0.211** \|” |  |

*Why est_7_4_main is the main estimate:* Appendix table providing sole decomposition of follow-up outcome.

### est_7_5 — In task_1, T1 versus C on out_7, for High vs. Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_5_main | main | Table A.5, panel High vs. Low education, col Open ended (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) | Difference in differences |  |  |  |  |  |  | 1174 | -0.119 | -0.119 | difference_in_differences | SDs | 0.116 |  |  |  |  |  | p. 42 ✓ “(𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) \| -0.100 \| -0.119 \| 0.003 \|” |  |

*Why est_7_5_main is the main estimate:* Appendix table providing sole decomposition of follow-up outcome.

### est_8_1 — In task_1, T1 versus C on out_8, for Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_1_main | main | Table A.5, panel Low education, col Multiple choice (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | -0.078 |  | 1174 | -0.078 | -0.078 | mean_difference | SDs | 0.091 |  |  |  |  |  | p. 42 ✓ “𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 \| 0.171** \| 0.237*** \| -0.078 \|” |  |

*Why est_8_1_main is the main estimate:* Appendix table providing sole decomposition of follow-up outcome.

### est_8_2 — In task_1, T1 versus C on out_8, for High education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_2_main | main | Table A.5, panel High education, col Multiple choice (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 | Difference in means |  | 0.208 |  |  | 0.133 |  | 1174 | -0.075 | -0.075 | mean_difference | SDs | 0.083 |  |  |  |  |  | p. 42 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 \| 0.071 \| 0.118 \| -0.075 \|” |  |

*Why est_8_2_main is the main estimate:* Appendix table providing sole decomposition of follow-up outcome.

### est_8_3 — In task_1, C versus C on out_8, for High vs. Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_3_main | main | Table A.5, panel High vs. Low education, col Multiple choice (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 | Difference in means |  | 0.0 |  |  | 0.208 |  | 1174 | 0.208** | 0.208 | mean_difference | SDs | 0.083 |  |  |  |  |  | p. 42 ✓ “𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 \| 0.300*** \| 0.260*** \| 0.208** \|” |  |

*Why est_8_3_main is the main estimate:* Appendix table providing sole decomposition of follow-up outcome.

### est_8_4 — In task_1, T1 versus T1 on out_8, for High vs. Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_4_main | main | Table A.5, panel High vs. Low education, col Multiple choice (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 | Difference in means |  | -0.078 |  |  | 0.133 |  | 1174 | 0.211** | 0.211 | mean_difference | SDs | 0.091 |  |  |  |  |  | p. 42 ✓ “𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 \| 0.200** \| 0.141* \| 0.211** \|” |  |

*Why est_8_4_main is the main estimate:* Appendix table providing sole decomposition of follow-up outcome.

### est_8_5 — In task_1, T1 versus C on out_8, for High vs. Low education, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_5_main | main | Table A.5, panel High vs. Low education, col Multiple choice (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) | Difference in differences |  |  |  |  |  |  | 1174 | 0.003 | 0.003 | difference_in_differences | SDs | 0.124 |  |  |  |  |  | p. 42 ✓ “(𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) \| -0.100 \| -0.119 \| 0.003 \|” |  |

*Why est_8_5_main is the main estimate:* Appendix table providing sole decomposition of follow-up outcome.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, All rows: Observational correlation between engagement/AI assistance levels and task/follow-up scores.
- Table 3, All rows: Observational differences in AI usage metrics between low and high education participants.
- Table A.6, All columns: Correlation of various AI usage patterns with overall task score within the treated group.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2025 (p. 7 ✓) |
| period_start_month | 9 |
| period_end_year | 2025 (p. 7 ✓) |
| period_end_month | 11 |
| sample_size | 1174 (p. 3 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "yes" (p. 2 ✓) |
| focus_topic | "inequality" (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Business problem-solving task and follow-up" |
| task_label | "problem_solving_reasoning" (p. 3 ✗) |
| soc_major_group | "11" (p. 81 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✗) |
| sample_population | "Adults aged 25-45 from Argentina" (p. 3 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Argentina"] (p. 3 ✓) |
| n_arm | 612 (p. 38 ✓) |
| arm_description | "Completed the same task without access to the assistant." (p. 8 ✗) |
| arm_notes | null |
| ai_model | null (p. 8 ✗) |
| ai_role | "none" (p. 8 ✗) |
| is_agentic | null (p. 8 ✗) |
| ai_measure | null (p. 8 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (AI Assistant)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "Adults aged 25-45 from Argentina" (p. 3 ✓) |
| sample_population_type | "general_population" (p. 3 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Argentina"] (p. 3 ✓) |
| n_arm | 562 (p. 38 ✓) |
| arm_description | "Access to an AI assistant based on OpenAI's GPT-4.1 model embedded in the experiment interface." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "OpenAI's GPT-4.1" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 82 result row(s) (32 reference-arm rows, 72 marked main). Quotes found: 171/178.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall task score | Low education | Task | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Overall (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | T1 | C | Overall task score | Low education | Task | main | ✓ |  | 1.242 |  | 1.242*** | 0.088 |  | Table 1, panel Low education, col Overall (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | T1 | C | Overall task score | Low education | Task | supporting |  |  |  |  | Δ=1.242 |  | pv<0.01 | Figure 1 |
| T1 | C |  | Overall task score | High education | Task | reference | ✓ |  | 0.548 |  |  |  |  | Table 1, panel High education, col Overall (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | T1 | C | Overall task score | High education | Task | main | ✓ |  | 1.382 |  | 0.834*** | 0.084 |  | Table 1, panel High education, col Overall (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | T1 | C | Overall task score | High education | Task | supporting |  |  |  |  | Δ=0.834 |  | pv<0.01 | Figure 1 |
| T1 | C |  | Overall task score | High vs. Low education | Task | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel High vs. Low education, col Overall (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | C | C | Overall task score | High vs. Low education | Task | main | ✓ |  | 0.548 |  | 0.548*** | 0.086 |  | Table 1, panel High vs. Low education, col Overall (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | C | C | Overall task score | High vs. Low education | Task | supporting |  |  |  |  | Δ=0.548 |  | pv<0.01 | Figure 1 |
| T1 | T1 |  | Overall task score | High vs. Low education | Task | reference | ✓ |  | 1.242 |  |  |  |  | Table 1, panel High vs. Low education, col Overall (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | T1 | Overall task score | High vs. Low education | Task | main | ✓ |  | 1.382 |  | 0.139 | 0.087 |  | Table 1, panel High vs. Low education, col Overall (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | T1 | Overall task score | High vs. Low education | Task | supporting |  |  |  |  | Δ=0.139 |  | pv=0.110 | Figure 1 |
| T1 | T1 | C | Overall task score | High vs. Low education | Task | main | ✓ |  |  |  | -0.408*** | 0.122 |  | Table 1, panel High vs. Low education, col Overall (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) |
| T1 | T1 | C | Overall task score | High vs. Low education | Task | supporting |  |  |  |  | Δ=-0.408 |  | pv<0.01 | Figure 1 |
| T1 | C |  | Writing score | Low education | Task | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Writing (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | T1 | C | Writing score | Low education | Task | main | ✓ |  | 1.201 |  | 1.201*** | 0.084 |  | Table 1, panel Low education, col Writing (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | C |  | Writing score | High education | Task | reference | ✓ |  | 0.503 |  |  |  |  | Table 1, panel High education, col Writing (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | T1 | C | Writing score | High education | Task | main | ✓ |  | 1.323 |  | 0.820*** | 0.078 |  | Table 1, panel High education, col Writing (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | C |  | Writing score | High vs. Low education | Task | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel High vs. Low education, col Writing (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | C | C | Writing score | High vs. Low education | Task | main | ✓ |  | 0.503 |  | 0.503*** | 0.082 |  | Table 1, panel High vs. Low education, col Writing (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | T1 |  | Writing score | High vs. Low education | Task | reference | ✓ |  | 1.201 |  |  |  |  | Table 1, panel High vs. Low education, col Writing (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | T1 | Writing score | High vs. Low education | Task | main | ✓ |  | 1.323 |  | 0.122 | 0.08 |  | Table 1, panel High vs. Low education, col Writing (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | C | Writing score | High vs. Low education | Task | main | ✓ |  |  |  | -0.382*** | 0.114 |  | Table 1, panel High vs. Low education, col Writing (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) |
| T1 | C |  | Content score | Low education | Task | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Content (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | T1 | C | Content score | Low education | Task | main | ✓ |  | 1.166 |  | 1.166*** | 0.089 |  | Table 1, panel Low education, col Content (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | C |  | Content score | High education | Task | reference | ✓ |  | 0.525 |  |  |  |  | Table 1, panel High education, col Content (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | T1 | C | Content score | High education | Task | main | ✓ |  | 1.302 |  | 0.777*** | 0.085 |  | Table 1, panel High education, col Content (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | C |  | Content score | High vs. Low education | Task | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel High vs. Low education, col Content (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | C | C | Content score | High vs. Low education | Task | main | ✓ |  | 0.525 |  | 0.525*** | 0.086 |  | Table 1, panel High vs. Low education, col Content (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | T1 |  | Content score | High vs. Low education | Task | reference | ✓ |  | 1.166 |  |  |  |  | Table 1, panel High vs. Low education, col Content (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | T1 | Content score | High vs. Low education | Task | main | ✓ |  | 1.302 |  | 0.136 | 0.088 |  | Table 1, panel High vs. Low education, col Content (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | C | Content score | High vs. Low education | Task | main | ✓ |  |  |  | -0.389*** | 0.123 |  | Table 1, panel High vs. Low education, col Content (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) |
| T1 | C |  | Detected root cause | Low education | Task | reference | ✓ |  | 0.495 |  |  |  |  | Table 1, panel Low education, col Detected root cause (0/1), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | T1 | C | Detected root cause | Low education | Task | main | ✓ |  | 0.841 |  | 0.346*** | 0.036 |  | Table 1, panel Low education, col Detected root cause (0/1), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | C |  | Detected root cause | High education | Task | reference | ✓ |  | 0.647 |  |  |  |  | Table 1, panel High education, col Detected root cause (0/1), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | T1 | C | Detected root cause | High education | Task | main | ✓ |  | 0.881 |  | 0.234*** | 0.031 |  | Table 1, panel High education, col Detected root cause (0/1), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | C |  | Detected root cause | High vs. Low education | Task | reference | ✓ |  | 0.495 |  |  |  |  | Table 1, panel High vs. Low education, col Detected root cause (0/1), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | C | C | Detected root cause | High vs. Low education | Task | main | ✓ |  | 0.647 |  | 0.152*** | 0.038 |  | Table 1, panel High vs. Low education, col Detected root cause (0/1), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | T1 |  | Detected root cause | High vs. Low education | Task | reference | ✓ |  | 0.841 |  |  |  |  | Table 1, panel High vs. Low education, col Detected root cause (0/1), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | T1 | Detected root cause | High vs. Low education | Task | main | ✓ |  | 0.881 |  | 0.040 | 0.028 |  | Table 1, panel High vs. Low education, col Detected root cause (0/1), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | C | Detected root cause | High vs. Low education | Task | main | ✓ |  |  |  | -0.112** | 0.048 |  | Table 1, panel High vs. Low education, col Detected root cause (0/1), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) |
| T1 | C |  | Task completion time | Low education | Task | reference | ✓ |  | 10.697 |  |  |  |  | Table 1, panel Low education, col Duration (minutes), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | T1 | C | Task completion time | Low education | Task | main | ✓ |  | 9.736 |  | -0.961* | 0.541 |  | Table 1, panel Low education, col Duration (minutes), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | C |  | Task completion time | High education | Task | reference | ✓ |  | 10.423 |  |  |  |  | Table 1, panel High education, col Duration (minutes), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | T1 | C | Task completion time | High education | Task | main | ✓ |  | 8.909 |  | -1.514*** | 0.465 |  | Table 1, panel High education, col Duration (minutes), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | C |  | Task completion time | High vs. Low education | Task | reference | ✓ |  | 10.697 |  |  |  |  | Table 1, panel High vs. Low education, col Duration (minutes), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | C | C | Task completion time | High vs. Low education | Task | main | ✓ |  | 10.423 |  | -0.274 | 0.486 |  | Table 1, panel High vs. Low education, col Duration (minutes), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | T1 |  | Task completion time | High vs. Low education | Task | reference | ✓ |  | 9.736 |  |  |  |  | Table 1, panel High vs. Low education, col Duration (minutes), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | T1 | Task completion time | High vs. Low education | Task | main | ✓ |  | 8.909 |  | -0.827 | 0.522 |  | Table 1, panel High vs. Low education, col Duration (minutes), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | C | Task completion time | High vs. Low education | Task | main | ✓ |  |  |  | -0.553 | 0.713 |  | Table 1, panel High vs. Low education, col Duration (minutes), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) |
| T1 | C |  | Overall follow-up score | Low education | Follow-up | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Follow-up (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | T1 | C | Overall follow-up score | Low education | Follow-up | main | ✓ |  | 0.171 |  | 0.171** | 0.087 |  | Table 1, panel Low education, col Follow-up (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | T1 | C | Overall follow-up score | Low education | Follow-up | supporting |  |  | 0.171 |  | 0.171** | 0.087 |  | Table A.5, panel Low education, col Overall (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | C |  | Overall follow-up score | High education | Follow-up | reference | ✓ |  | 0.3 |  |  |  |  | Table 1, panel High education, col Follow-up (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | T1 | C | Overall follow-up score | High education | Follow-up | main | ✓ |  | 0.371 |  | 0.071 | 0.08 |  | Table 1, panel High education, col Follow-up (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | T1 | C | Overall follow-up score | High education | Follow-up | supporting |  |  | 0.371 |  | 0.071 | 0.08 |  | Table A.5, panel High education, col Overall (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | C |  | Overall follow-up score | High vs. Low education | Follow-up | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel High vs. Low education, col Follow-up (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | C | C | Overall follow-up score | High vs. Low education | Follow-up | main | ✓ |  | 0.3 |  | 0.300*** | 0.083 |  | Table 1, panel High vs. Low education, col Follow-up (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | C | C | Overall follow-up score | High vs. Low education | Follow-up | supporting |  |  | 0.3 |  | 0.300*** | 0.083 |  | Table A.5, panel High vs. Low education, col Overall (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | T1 |  | Overall follow-up score | High vs. Low education | Follow-up | reference | ✓ |  | 0.171 |  |  |  |  | Table 1, panel High vs. Low education, col Follow-up (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | T1 | Overall follow-up score | High vs. Low education | Follow-up | main | ✓ |  | 0.371 |  | 0.200** | 0.084 |  | Table 1, panel High vs. Low education, col Follow-up (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | T1 | Overall follow-up score | High vs. Low education | Follow-up | supporting |  |  | 0.371 |  | 0.200** | 0.084 |  | Table A.5, panel High vs. Low education, col Overall (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | C | Overall follow-up score | High vs. Low education | Follow-up | main | ✓ |  |  |  | -0.100 | 0.118 |  | Table 1, panel High vs. Low education, col Follow-up (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) |
| T1 | T1 | C | Overall follow-up score | High vs. Low education | Follow-up | supporting |  |  |  |  | -0.100 | 0.118 |  | Table A.5, panel High vs. Low education, col Overall (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) |
| T1 | C |  | Open-ended follow-up score | Low education | Follow-up | reference | ✓ |  | 0.0 |  |  |  |  | Table A.5, panel Low education, col Open ended (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | T1 | C | Open-ended follow-up score | Low education | Follow-up | main | ✓ |  | 0.237 |  | 0.237*** | 0.086 |  | Table A.5, panel Low education, col Open ended (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | C |  | Open-ended follow-up score | High education | Follow-up | reference | ✓ |  | 0.26 |  |  |  |  | Table A.5, panel High education, col Open ended (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | T1 | C | Open-ended follow-up score | High education | Follow-up | main | ✓ |  | 0.378 |  | 0.118 | 0.079 |  | Table A.5, panel High education, col Open ended (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | C |  | Open-ended follow-up score | High vs. Low education | Follow-up | reference | ✓ |  | 0.0 |  |  |  |  | Table A.5, panel High vs. Low education, col Open ended (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | C | C | Open-ended follow-up score | High vs. Low education | Follow-up | main | ✓ |  | 0.26 |  | 0.260*** | 0.083 |  | Table A.5, panel High vs. Low education, col Open ended (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | T1 |  | Open-ended follow-up score | High vs. Low education | Follow-up | reference | ✓ |  | 0.237 |  |  |  |  | Table A.5, panel High vs. Low education, col Open ended (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | T1 | Open-ended follow-up score | High vs. Low education | Follow-up | main | ✓ |  | 0.378 |  | 0.141* | 0.082 |  | Table A.5, panel High vs. Low education, col Open ended (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | C | Open-ended follow-up score | High vs. Low education | Follow-up | main | ✓ |  |  |  | -0.119 | 0.116 |  | Table A.5, panel High vs. Low education, col Open ended (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) |
| T1 | C |  | Multiple-choice follow-up score | Low education | Follow-up | reference | ✓ |  | 0.0 |  |  |  |  | Table A.5, panel Low education, col Multiple choice (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | T1 | C | Multiple-choice follow-up score | Low education | Follow-up | main | ✓ |  | -0.078 |  | -0.078 | 0.091 |  | Table A.5, panel Low education, col Multiple choice (z-score), row 𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 |
| T1 | C |  | Multiple-choice follow-up score | High education | Follow-up | reference | ✓ |  | 0.208 |  |  |  |  | Table A.5, panel High education, col Multiple choice (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | T1 | C | Multiple-choice follow-up score | High education | Follow-up | main | ✓ |  | 0.133 |  | -0.075 | 0.083 |  | Table A.5, panel High education, col Multiple choice (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 |
| T1 | C |  | Multiple-choice follow-up score | High vs. Low education | Follow-up | reference | ✓ |  | 0.0 |  |  |  |  | Table A.5, panel High vs. Low education, col Multiple choice (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | C | C | Multiple-choice follow-up score | High vs. Low education | Follow-up | main | ✓ |  | 0.208 |  | 0.208** | 0.083 |  | Table A.5, panel High vs. Low education, col Multiple choice (z-score), row 𝑌 𝐶 𝐻 − 𝑌 𝐶 𝐿 |
| T1 | T1 |  | Multiple-choice follow-up score | High vs. Low education | Follow-up | reference | ✓ |  | -0.078 |  |  |  |  | Table A.5, panel High vs. Low education, col Multiple choice (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | T1 | Multiple-choice follow-up score | High vs. Low education | Follow-up | main | ✓ |  | 0.133 |  | 0.211** | 0.091 |  | Table A.5, panel High vs. Low education, col Multiple choice (z-score), row 𝑌 𝑇 𝐻 − 𝑌 𝑇 𝐿 |
| T1 | T1 | C | Multiple-choice follow-up score | High vs. Low education | Follow-up | main | ✓ |  |  |  | 0.003 | 0.124 |  | Table A.5, panel High vs. Low education, col Multiple choice (z-score), row (𝑌 𝑇 𝐻 − 𝑌 𝐶 𝐻 ) − (𝑌 𝑇 𝐿 − 𝑌 𝐶 𝐿 ) |

### Checks: 100 failing, 188 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 3): "The task involves solving a realistic hypothetical business scenario... diagnose the problem and proposes a solution"
- **fail** `tasks[0].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 8): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 8): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 8): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 8): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 0.548 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 1.382 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 1.242 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 1.382 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 0.503 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 1.323 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 1.201 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 1.323 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 0.525 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 1.302 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 1.166 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 1.302 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 0.495 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 0.841 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = 0.647 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 0.881 does not appear in its quote
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 0.495 does not appear in its quote
- **fail** `tasks[0].results[37].stats:mean` number_not_in_quote: mean = 0.647 does not appear in its quote
- **fail** `tasks[0].results[38].stats:mean` number_not_in_quote: mean = 0.841 does not appear in its quote
- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 0.881 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 9.736 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 8.909 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 10.697 does not appear in its quote
- **fail** `tasks[0].results[46].stats:mean` number_not_in_quote: mean = 10.423 does not appear in its quote
- **fail** `tasks[0].results[47].stats:mean` number_not_in_quote: mean = 9.736 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 8.909 does not appear in its quote
- **fail** `tasks[0].results[48].effect:se` number_not_in_quote: se = 0.522 does not appear in its quote
- **fail** `tasks[0].results[53].stats:mean` number_not_in_quote: mean = 0.3 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 0.371 does not appear in its quote
- **fail** `tasks[0].results[55].stats:mean` number_not_in_quote: mean = 0.371 does not appear in its quote
- **fail** `tasks[0].results[59].stats:mean` number_not_in_quote: mean = 0.171 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 0.371 does not appear in its quote
- **fail** `tasks[0].results[61].stats:mean` number_not_in_quote: mean = 0.371 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 0.26 does not appear in its quote
- **fail** `tasks[0].results[67].stats:mean` number_not_in_quote: mean = 0.378 does not appear in its quote
- **fail** `tasks[0].results[70].stats:mean` number_not_in_quote: mean = 0.237 does not appear in its quote
- **fail** `tasks[0].results[71].stats:mean` number_not_in_quote: mean = 0.378 does not appear in its quote
- **fail** `tasks[0].results[75].stats:mean` number_not_in_quote: mean = 0.208 does not appear in its quote
- **fail** `tasks[0].results[76].stats:mean` number_not_in_quote: mean = 0.133 does not appear in its quote
- **fail** `tasks[0].results[79].stats:mean` number_not_in_quote: mean = -0.078 does not appear in its quote
- **fail** `tasks[0].results[80].stats:mean` number_not_in_quote: mean = 0.133 does not appear in its quote
- **fail** `tasks[0].results[7]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[8]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[10]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[11]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[19]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[21]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[28]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[30]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[37]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[39]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[46]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[48]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[57]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[58]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[60]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[61]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[69]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[71]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[78]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[80]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[50].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[51].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[52].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[53].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[54].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[55].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[56].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[57].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[58].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[59].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[60].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[61].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[62].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[63].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[64].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[65].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[66].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[67].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[68].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[69].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[70].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[71].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[72].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[73].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[74].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[75].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[76].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[77].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[78].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[79].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[80].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **fail** `tasks[0].results[81].outcome_class` not_in_options: 'learning' is not a category of outcome_class
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.084 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.086 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.087 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.084 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.078 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.082 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.114 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.089 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.086 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.123 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.048 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.541 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.465 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.486 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.713 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.087 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.087 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.083 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 8 of 8
- estimands: 24 in both runs, 16 only here, 8 only in r2
- estimates: 30 stable, 0 with a differing field, 20 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 13/16
- design cells over 0 runs and the primary: 28 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
- `study.focus_topic`: 'inequality' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('inequality',) (1)
- `tasks[0].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
