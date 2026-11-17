# Split extraction, a trial — Does Generative AI Narrow Education-Based Productivity Gaps? Evidence from a Randomized Experiment (4c7d93af3d88)

Four passes run 2026-11-17 05:45 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 231,576 input and 84,805 output tokens, about $1.48. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Business problem-solving task | Participants complete a simulated workplace scenario by analyzing attached data and replying to an email to diagnose a business problem and propose a solution. Immediately after the task, all participants completed a non-AI-assisted follow-up module to measure short-run unassisted performance on the root cause and recall questions. | 1,174 adults aged 25 to 45 from Argentina (low and high education) | p. 3 ✓ “The task involves solving a realistic hypothetical business scenario: participants receive an email from their boss, and to answer it they must analyze several sources of information. They must write a reply to the email that diagnoses the problem and proposes a solution.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Completed the task without access to the AI assistant. | Adults aged 25-45 from Argentina | 612 | p. 38 ✓ “Observations 612 562” | p. 8 ✗ “while those in the control group completed the same task without access to the assistant.” |
| T1 | T1 |  |  | Treatment group | Completed the task with access to an OpenAI GPT-4-mini-based AI assistant embedded in the experimental platform. | Adults aged 25-45 from Argentina | 562 | p. 38 ✓ “Observations 612 562” | p. 8 ✓ “those in the treatment group had access to an AI assistant to complete the task” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Overall task score | z-score | up | performance | rating | productivity_quality | output | AI-assisted scoring procedure grading the content and writing on a rubric. | p. 9 ✓ “The main performance measure is an overall score, calculated as a weighted average of the two components (two thirds content, one third writing).” |
| O2 | Writing score | z-score | up | performance | rating | productivity_quality | output | AI-assisted scoring procedure assessing spelling, clarity, organization, and tone. | p. 9 ✓ “For writing, we preregistered a 10-point scale divided into spelling and grammar (2 points), clarity (3 points), organization (4 points), and tone (1 point).” |
| O3 | Content score | z-score | up | performance | rating | productivity_quality | output | AI-assisted scoring procedure assessing problem diagnosis and proposed solution. | p. 9 ✓ “For content, our preregistration indicates that participants receive up to 6 points for diagnosing the problem... and 4 points for proposing a solution” |
| O4 | Detected root cause | 0/1 | up | performance | pass_rate | productivity_quality | output | Binary indicator based on AI-assisted grading of the response. | p. 9 ✓ “construct an indicator variable for whether the participant correctly identified the root cause of the problem.” |
| O5 | Duration | minutes | down | performance | duration | productivity_time | worker | Time recorded by the experimental platform. | p. 10 ✓ “We also examine effects on task completion time, which is measured in minutes and top-coded at 20.” |
| O6 | Perceived task difficulty | 5-point Likert scale | down | subjective |  | secondary_outcome | worker | Self-reported through a survey question. | p. 10 ✓ “we preregistered as a secondary outcome participants’ perceived difficulty of the task, measured by means of a five-point Likert scale question.” |
| O7 | Experiment completion rate | share | neutral | behaviour |  | other | worker | Proportion of participants completing the survey experiment. | p. 11 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373)” |
| O8 | AI use | share | neutral | behaviour |  | adoption_usage | worker | Recorded interactions with the AI assistant for treated participants; word count jumps and external page visits for the control group. | p. 13 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Low education |  | ai_vs_no_ai |  | Table 1, Figure 1, Figure A.6, Figure A.7, Figure A.8 | In T1, T versus C on Overall task score, for Low education | p. 14 ✓ “The overall score increases by 1.242 SD for those in the low-education group, whereas the impact of the assistant for high-education subjects is 0.834 SD” |
| E2 | T1 | T1 vs C | O1 | High education |  | ai_vs_no_ai |  | Table 1, Figure 1, Figure A.6, Figure A.7, Figure A.8 | In T1, T versus C on Overall task score, for High education | p. 14 ✓ “The overall score increases by 1.242 SD for those in the low-education group, whereas the impact of the assistant for high-education subjects is 0.834 SD” |
| E3 | T1 | T1 vs C | O1 | High vs. Low education |  | interaction |  | Table 1, Figure 1, Figure A.6, Figure A.7, Figure A.8 | In T1, T versus C on Overall task score, for High vs. Low education | p. 14 ✓ “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group with respect to that of the high-education group.” |
| E4 | T1 | T1 vs C | O2 | Low education |  | ai_vs_no_ai |  | Table 1 | In T1, T versus C on Writing score, for Low education | p. 16 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content” |
| E5 | T1 | T1 vs C | O2 | High education |  | ai_vs_no_ai |  | Table 1 | In T1, T versus C on Writing score, for High education | p. 16 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content” |
| E6 | T1 | T1 vs C | O2 | High vs. Low education |  | interaction |  | Table 1 | In T1, T versus C on Writing score, for High vs. Low education | p. 16 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content” |
| E7 | T1 | T1 vs C | O3 | Low education |  | ai_vs_no_ai |  | Table 1 | In T1, T versus C on Content score, for Low education | p. 16 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content” |
| E8 | T1 | T1 vs C | O3 | High education |  | ai_vs_no_ai |  | Table 1 | In T1, T versus C on Content score, for High education | p. 16 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content” |
| E9 | T1 | T1 vs C | O3 | High vs. Low education |  | interaction |  | Table 1 | In T1, T versus C on Content score, for High vs. Low education | p. 16 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content” |
| E10 | T1 | T1 vs C | O4 | Low education |  | ai_vs_no_ai |  | Table 1 | In T1, T versus C on Detected root cause, for Low education | p. 16 ✓ “the difference in treatment effects across education groups is -11.2 percentage points, statistically significant at the 5% level.” |
| E11 | T1 | T1 vs C | O4 | High education |  | ai_vs_no_ai |  | Table 1 | In T1, T versus C on Detected root cause, for High education | p. 16 ✓ “the difference in treatment effects across education groups is -11.2 percentage points, statistically significant at the 5% level.” |
| E12 | T1 | T1 vs C | O4 | High vs. Low education |  | interaction |  | Table 1 | In T1, T versus C on Detected root cause, for High vs. Low education | p. 16 ✓ “the difference in treatment effects across education groups is -11.2 percentage points, statistically significant at the 5% level.” |
| E13 | T1 | T1 vs C | O5 | Low education |  | ai_vs_no_ai |  | Table 1 | In T1, T versus C on Duration, for Low education | p. 16 ✓ “Among low-education subjects, time falls by 0.961 minutes relative to a control-group average of 10.697 minutes” |
| E14 | T1 | T1 vs C | O5 | High education |  | ai_vs_no_ai |  | Table 1 | In T1, T versus C on Duration, for High education | p. 16 ✓ “Among high-education participants, the reduction is larger at 1.514 minutes relative to a control-group average of 10.423 minutes” |
| E15 | T1 | T1 vs C | O5 | High vs. Low education |  | interaction |  | Table 1 | In T1, T versus C on Duration, for High vs. Low education | p. 18 ✓ “the difference in treatment effects across groups is not statistically significant” |
| E16 | T1 | T1 vs C | O6 | Low education |  | ai_vs_no_ai |  | Figure A.1 | In T1, T versus C on Perceived task difficulty, for Low education | p. 17 ✓ “treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy”” |
| E17 | T1 | T1 vs C | O6 | High education |  | ai_vs_no_ai |  | Figure A.1 | In T1, T versus C on Perceived task difficulty, for High education | p. 17 ✓ “treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy”” |
| E18 | T1 | T1 vs C | O6 | High vs. Low education |  | interaction |  |  | In T1, T versus C on Perceived task difficulty, for High vs. Low education | p. 17 ✓ “treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy” (statistically significant at the 10% level), with no differential effect by education.” |
| E19 | T1 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Figure A.3 | In T1, T versus C on Experiment completion rate, for Full sample | p. 11 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373)” |
| E20 | T1 | T1 vs C | O7 | Low education |  | ai_vs_no_ai |  | Figure A.3 | In T1, T versus C on Experiment completion rate, for Low education | p. 11 ✓ “In the low-education group, the difference in completion rates between treatment and control is 0.321 percentage points; in the high-education group it is 3.681 percentage points.” |
| E21 | T1 | T1 vs C | O7 | High education |  | ai_vs_no_ai |  | Figure A.3 | In T1, T versus C on Experiment completion rate, for High education | p. 11 ✓ “In the low-education group, the difference in completion rates between treatment and control is 0.321 percentage points; in the high-education group it is 3.681 percentage points.” |
| E22 | T1 | T1 vs C | O7 | High vs. Low education |  | interaction |  |  | In T1, T versus C on Experiment completion rate, for High vs. Low education | p. 11 ✓ “We also cannot reject equality of completion rates across all four treatment-by-education cells (p-value=0.531).” |
| E23 | T1 | T1 vs C | O8 | Low education |  | ai_vs_no_ai |  | Figure A.5 | In T1, T versus C on AI use, for Low education | p. 13 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |
| E24 | T1 | T1 vs C | O8 | High education |  | ai_vs_no_ai |  | Figure A.5 | In T1, T versus C on AI use, for High education | p. 13 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |
| E25 | T1 | T1 vs C | O1 | Low education (removing low-quality responses) |  | ai_vs_no_ai |  | Figure A.8 | In T1, T versus C on Overall task score, for Low education (removing low-quality responses) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |
| E26 | T1 | T1 vs C | O1 | High education (removing low-quality responses) |  | ai_vs_no_ai |  | Figure A.8 | In T1, T versus C on Overall task score, for High education (removing low-quality responses) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |
| E27 | T1 | T1 vs C | O1 | High vs. Low education (removing low-quality responses) |  | interaction |  | Figure A.8 | In T1, T versus C on Overall task score, for High vs. Low education (removing low-quality responses) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |
| E28 | T1 | T1 vs C | O1 | Low education (removing incomplete education) |  | ai_vs_no_ai |  | Figure A.8 | In T1, T versus C on Overall task score, for Low education (removing incomplete education) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |
| E29 | T1 | T1 vs C | O1 | High education (removing incomplete education) |  | ai_vs_no_ai |  | Figure A.8 | In T1, T versus C on Overall task score, for High education (removing incomplete education) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |
| E30 | T1 | T1 vs C | O1 | High vs. Low education (removing incomplete education) |  | interaction |  | Figure A.8 | In T1, T versus C on Overall task score, for High vs. Low education (removing incomplete education) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |
| E31 | T1 | T1 vs C | O1 | Low education (High education if more than high school) |  | ai_vs_no_ai |  | Figure A.8 | In T1, T versus C on Overall task score, for Low education (High education if more than high school) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |
| E32 | T1 | T1 vs C | O1 | High education (High education if more than high school) |  | ai_vs_no_ai |  | Figure A.8 | In T1, T versus C on Overall task score, for High education (High education if more than high school) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |
| E33 | T1 | T1 vs C | O1 | High vs. Low education (High education if more than high school) |  | interaction |  | Figure A.8 | In T1, T versus C on Overall task score, for High vs. Low education (High education if more than high school) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |
| E34 | T1 | T1 vs C | O1 | Low education (High education if complete postsecondary) |  | ai_vs_no_ai |  | Figure A.8 | In T1, T versus C on Overall task score, for Low education (High education if complete postsecondary) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |
| E35 | T1 | T1 vs C | O1 | High education (High education if complete postsecondary) |  | ai_vs_no_ai |  | Figure A.8 | In T1, T versus C on Overall task score, for High education (High education if complete postsecondary) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |
| E36 | T1 | T1 vs C | O1 | High vs. Low education (High education if complete postsecondary) |  | interaction |  | Figure A.8 | In T1, T versus C on Overall task score, for High vs. Low education (High education if complete postsecondary) | p. 50 ✓ “The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects” |

## b. The exhibits as printed

### Table 1 (p. 31) — Table 1: Main results

Cells found on the page: 60/60 (table_cells).

**Panel Low education**

**Low education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| 𝑌𝐶𝐿 | 0.000 | 0.000 | 0.000 | 0.495*** | 10.697*** | 0.000 |
| 𝑌𝐶𝐿 (SE) | (0.060) | (0.060) | (0.060) | (0.029) | (0.367) | (0.060) |
| 𝑌𝑇𝐿 | 1.242*** | 1.201*** | 1.166*** | 0.841*** | 9.736*** | 0.171*** |
| 𝑌𝑇𝐿 (SE) | (0.065) | (0.059) | (0.066) | (0.022) | (0.397) | (0.063) |
| 𝑌𝑇𝐿−𝑌𝐶𝐿 | 1.242*** | 1.201*** | 1.166*** | 0.346*** | -0.961* | 0.171** |
| 𝑌𝑇𝐿−𝑌𝐶𝐿 (SE) | (0.088) | (0.084) | (0.089) | (0.036) | (0.541) | (0.087) |

**Panel High education**

**High education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| 𝑌𝐶𝐻 | 0.548*** | 0.503*** | 0.525*** | 0.647*** | 10.423*** | 0.300*** |
| 𝑌𝐶𝐻 (SE) | (0.061) | (0.056) | (0.062) | (0.025) | (0.319) | (0.058) |
| 𝑌𝑇𝐻 | 1.382*** | 1.323*** | 1.302*** | 0.881*** | 8.909*** | 0.371*** |
| 𝑌𝑇𝐻 (SE) | (0.059) | (0.054) | (0.059) | (0.018) | (0.339) | (0.056) |
| 𝑌𝑇𝐻−𝑌𝐶𝐻 | 0.834*** | 0.820*** | 0.777*** | 0.234*** | -1.514*** | 0.071 |
| 𝑌𝑇𝐻−𝑌𝐶𝐻 (SE) | (0.084) | (0.078) | (0.085) | (0.031) | (0.465) | (0.080) |

**Panel High vs. Low education**

**High vs. Low education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| 𝑌𝐶𝐻−𝑌𝐶𝐿 | 0.548*** | 0.503*** | 0.525*** | 0.152*** | -0.274 | 0.300*** |
| 𝑌𝐶𝐻−𝑌𝐶𝐿 (SE) | (0.086) | (0.082) | (0.086) | (0.038) | (0.486) | (0.083) |
| 𝑌𝑇𝐻−𝑌𝑇𝐿 | 0.139 | 0.122 | 0.136 | 0.040 | -0.827 | 0.200** |
| 𝑌𝑇𝐻−𝑌𝑇𝐿 (SE) | (0.087) | (0.080) | (0.088) | (0.028) | (0.522) | (0.084) |
| (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) | -0.408*** | -0.382*** | -0.389*** | -0.112** | -0.553 | -0.100 |
| (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) (SE) | (0.122) | (0.114) | (0.123) | (0.048) | (0.713) | (0.118) |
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
| High engagement + Low assistance | 0.372** | 0.244 | 0.502** | 0.644*** | 0.591*** | 0.724*** |
| High engagement + Low assistance (SE) | (0.118) | (0.169) | (0.165) | (0.114) | (0.170) | (0.154) |
| Constant | 0.554*** | 0.555*** | 0.553*** | -0.154* | -0.235 | -0.096 |
| Constant (SE) | (0.082) | (0.122) | (0.110) | (0.077) | (0.122) | (0.100) |
| Observations | 562 | 244 | 318 | 562 | 244 | 318 |
| R2 | 0.356 | 0.356 | 0.359 | 0.130 | 0.091 | 0.172 |
| P-values |  |  |  |  |  |  |
| High/High=Low/High | 0.206 | 0.629 | 0.229 | 0.000 | 0.005 | 0.000 |
| High/High=High/Low | 0.000 | 0.000 | 0.000 | 0.029 | 0.357 | 0.069 |
| Low/High=High/Low | 0.000 | 0.000 | 0.000 | 0.000 | 0.055 | 0.001 |

*Notes:* Note: This table reports the results of estimations where the dependent variable is the overall score in the task (columns 1-3) and follow-up questions (columns 4-6), standardized relative to the low-education control group. We conduct these regressions pooling low- and high-education participants, as well as separately for each group, as specified in the column headers. The regressors are indicator variables for four mutually exclusive groups defined by whether participants spent above- or below-median time on the task (engagement) and whether they required above- or below-median AI solution assistance. Task time is measured relative to the treatment-group median. AI solution assistance is measured as the share of task components for which the participant requested help from the AI assistant. The omitted category is participants with below-median time on the task and below-median AI solution assistance. * significant at 10%; ** significant at 5%; *** significant at 1%.

### Table 3 (p. 33) — Table 3: AI use by education level

Cells found on the page: 48/48 (table_cells).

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
| Observations |  |  |  |

*Notes:* Notes: This table reports mean values of different measures of AI use for participants with low (column 1) and high education (column 2), all of whom used the AI assistant to complete the task. Column 3 reports the difference between both groups. All variables are constructed from detailed logs of interactions with the AI assistant during the task. Measures of assistance with thinking through the response capture the share of task components (diagnostic questions and solution) for which participants requested AI help. The index for detailed instructions for thinking through the task captures the degree to which participants requested disciplined, evidence-based reasoning from the assistant, and provided relevant contextual information. Measures of assistance with generating the output classify the type of drafting assistance requested (generate, extend, or edit); each category is coded as a binary indicator. The index on detailed instructions for drafting the response captures the extent to which participants guided the writing process through stylistic and content-specific constraints. Use of AI-generated output classifies final submissions according to whether they incorporate AI-generated text through full copy-paste, partial copy-paste, paraphrasing, or no direct use; these categories are also coded as indicator variables. Workflow measures capture three dimensions of conversation orchestration using indicator variables that measure whether the first message provides sufficient context and direction (initial specificity), whether participants actively refine the interaction beyond a single exchange (iterative engagement), and whether they deliberately distribute their request across multiple substantive turns (structured workflow). All indices are standardized relative to the low-education group. See Appendix E for further details on the classification methodology. * significant at 10%; ** significant at 5%; *** significant at 1%.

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
| P-value (joint significance) |  |  |  | 0.172 |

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
| P-value (joint significance) |  |  |  | 0.616 |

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
| P-value (joint significance) |  |  |  | 0.260 |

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
| P-value (joint significance) |  |  |  | 0.913 |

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
| P-value (joint significance) |  |  |  | 0.436 |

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
| P-value (joint significance) |  |  |  | 0.959 |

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
| 𝑌𝐶𝐿 | 0.000 | 0.000 | 0.000 |
| 𝑌𝐶𝐿 (SE) | (0.060) | (0.060) | (0.060) |
| 𝑌𝑇𝐿 | 0.171*** | 0.237*** | -0.078 |
| 𝑌𝑇𝐿 (SE) | (0.063) | (0.061) | (0.069) |
| 𝑌𝑇𝐿−𝑌𝐶𝐿 | 0.171** | 0.237*** | -0.078 |
| 𝑌𝑇𝐿−𝑌𝐶𝐿 (SE) | (0.087) | (0.086) | (0.091) |

**Panel High education**

**High education**
|  | Overall (z-score) | Open ended (z-score) | Multiple choice (z-score) |
|---|---|---|---|
| 𝑌𝐶𝐻 | 0.300*** | 0.260*** | 0.208*** |
| 𝑌𝐶𝐻 (SE) | (0.058) | (0.057) | (0.057) |
| 𝑌𝑇𝐻 | 0.371*** | 0.378*** | 0.133** |
| 𝑌𝑇𝐻 (SE) | (0.056) | (0.055) | (0.060) |
| 𝑌𝑇𝐻−𝑌𝐶𝐻 | 0.071 | 0.118 | -0.075 |
| 𝑌𝑇𝐻−𝑌𝐶𝐻 (SE) | (0.080) | (0.079) | (0.083) |

**Panel High vs. Low education**

**High vs. Low education**
|  | Overall (z-score) | Open ended (z-score) | Multiple choice (z-score) |
|---|---|---|---|
| 𝑌𝐶𝐻−𝑌𝐶𝐿 | 0.300*** | 0.260*** | 0.208** |
| 𝑌𝐶𝐻−𝑌𝐶𝐿 (SE) | (0.083) | (0.083) | (0.083) |
| 𝑌𝑇𝐻−𝑌𝑇𝐿 | 0.200** | 0.141* | 0.211** |
| 𝑌𝑇𝐻−𝑌𝑇𝐿 (SE) | (0.084) | (0.082) | (0.091) |
| (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) | -0.100 | -0.119 | 0.003 |
| (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) (SE) | (0.118) | (0.116) | (0.124) |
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

### Table B.1 (p. 54) — Table B.1: Sample Sizes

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

### Table D.1 (p. 63) — Table D.1: Correlation of scores between AI-grading iterations

Cells found on the page: 60/60 (table_cells).

|  | Iteration 1 | Iteration 2 | Iteration 3 | Iteration 4 | Iteration 5 | Iteration 6 | Iteration 7 | Iteration 8 | Iteration 9 | Iteration 10 |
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

### Table D.2 (p. 64) — Table D.2: Correlation between human-codified scores and AI-obtained scores

Cells found on the page: 8/8 (table_cells).

|  | Pearson | Spearman |
|---|---|---|
| Average across graders | 0.951 | 0.957 |
| Grader 1 | 0.918 | 0.939 |
| Grader 2 | 0.950 | 0.951 |

*Notes:* Note: This table reports the Pearson and Spearman rank correlations between AI-generated task scores and human-coded scores for a random sample of 117 responses. “Average across graders” refers to the average of the two human graders’ scores.

### Table D.3 (p. 70) — Table D.3: Correlation between independently developed and own AI-assisted scores

Cells found on the page: 9/9 (table_cells).

|  | Pearson | Spearman |
|---|---|---|
| Strategy 1 | 0.936 | 0.939 |
| Strategy 2 | 0.928 | 0.926 |
| Strategy 3 | 0.784 | 0.934 |

*Notes:* Note: This table reports the Pearson and Spearman rank correlations between our own AI-generated taskscoresandthescoresobtainedbytheindependentresearcherunderallthreestrategies. Forstrategy 1 and 2, we compare the overall score for each strategy on a 0–10 scale with the average overall score across 10 iterations of our own AI-assisted grading, also on a 0–10 scale. For strategy 3, we compare the Elo rating obtained in strategy 3 (standardized within task by the mean and standard deviation of the low-education control group) against our own AI-generated task scores (standardized by the mean and standard deviation of the low-education control group).

### Figure 1 (p. 34) — Figure 1: Effects of AI assistance on overall task score by education level

The left panel shows the average score on the task (average across 10 grading iterations), standardized relative to the low-education control group, alongwith95%confidenceintervals,separatelyforhigh-andlow-educationparticipantsinthetreatmentandcontrolgroups. Aboveeacheducationgroup, we report the difference between the treatment and control groups within that education category. The right panel presents the estimated treatment effects for high- and low-education participants. Above, we report the difference between the treatment effects of high- and low-education participants.

| label | value |
|---|---|
| Low education | Δ=1.242 pv<0.01 |
| High education | Δ=0.834 pv<0.01 |
| High vs low education (control) | Δ=0.548 (pv<0.01) |
| High vs. low education (treatment) | Δ=0.139 (pv=0.110) |
| High vs. low education Treatment effects | Δ=-0.408 pv<0.01 |

Numbers found on the page: 5/5.

### Figure 2 (p. 35) — Figure 2: Distribution of overall task score by treatment and education group

The top figures show the distribution of overall task score (on a 0 to 10 scale, prior to standardizing) by treatment group for the sample of low-education (left) and high-education individuals (right). The bottom figures show the analogous distribution by education group for the sample of control group (left) and treatment group individuals (right).

### Figure A.1 (p. 44) — Figure A.1: Perceived task difficulty by treatment and education group

Thetopfiguresshowthedistributionoftheperceiveddifficultyofthetaskbytreatmentgroupforthesampleoflow-education(left)andhigh-education individuals (right). The bottom figures show the analogous distribution by education group for the sample of control group (left) and treatment group individuals (right).

### Figure A.2 (p. 45) — Figure A.2: Familiarity with the task in the control group by education level

Thisfigureshowsthedistributionofparticipants’familiaritywiththetaskbyeducationlevelfor the sample of individuals in the control group.

### Figure A.3 (p. 46) — Figure A.3: Experiment completion rate by education and treatment group

This figure shows the share of participants that finished the experiment, for each education and treatment group, along with the 95% confidence intervals. Above each education group, we report the p-value for the difference between the treatment and control groups within that education category.

| label | value |
|---|---|
| Low education | pv=0.925 |
| High education | pv=0.221 |
| F-test of equality of completion rate across groups | p-value=0.530 |

Numbers found on the page: 3/3.

### Figure A.4 (p. 47) — Figure A.4: Frequency of previous AI use in the control group by education level

This figure plots the frequency of prior AI use for low- and high-education participants in the control group.

### Figure A.5 (p. 48) — Figure A.5: AI use by education and treatment group

This figure shows the share of participants that used AI to complete the experimental task, for each education and treatment group. In the treatment group, a respondent is considered to have used AI if they had at least one interaction with the virtual assistant. In the control group, we assume a respondent used AI if they exited the page during the task and there is direct evidence of AI use in theirfinalresponsesorsnapshotsoftheirresponse,oriftheyexhibitedamaximumwordcountbetween consecutive snapshots of their task response larger than 75 words (the 25th percentile among treated AI users).

### Figure A.6 (p. 49) — Figure A.6: Treatment effects by education group – Sensitivity of results to grading iterations

Thisfigureplotstreatmenteffectsontheoveralltaskscore(standardizedrelativetothelow-educationcontrolgroup)forlow-educationparticipants, high-education participants, and the difference between these effects, estimated separately using each individual grading iteration as the final score. Point estimates are shown with 95% confidence intervals. The first set of estimates corresponds to the average of ten independent grading iterations used in the main analysis. The remaining sets report results for each individual iteration.

### Figure A.7 (p. 50) — Figure A.7: Treatment effects by education group – Robustness to alternative grading procedures

This figure summarizes a series of robustness checks for the estimated treatment effects on the overall task score (standardized relative to the low- education control group). The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference betweentheseeffects,togetherwith95%confidenceintervals. “Baseline”correspondstotheestimatesreportedinthemainanalysis. “Haiku4.5”and“Flash 3.0” report estimates obtained by grading all responses in a single run using Anthropic’s Haiku 4.5 and Google’s Gemini-Flash 3.0 models, respectively. “Independent grading” reports the estimates using the three AI-assisted grading strategies developed by an independent researcher not involved in the project.

### Figure A.8 (p. 51) — Figure A.8: Treatment effects by education group – Additional robustness checks

This figure summarizes a series of robustness checks for the estimated treatment effects on the overall task score (standardized relative to the low- education control group). The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects, together with 95% confidence intervals. “Baseline” corresponds to the estimates reported in the main analysis. “Adding controls” reportsestimatesfromregressionsthatincludetaskfixedeffects,age,gender,employmentstatus,educationalattainment,andworkexperience. “Removing low-quality responses” excludes from the estimation sample the 25 individuals whose responses are identified as low quality. “Removing incomplete education” excludes participants with incomplete postsecondary education. “High education if more than high school” and “High education if complete postsecondary” present results using alternative definitions of the high-education group.

### Figure A.9 (p. 52) — Figure A.9: Self-reported usefulness and comfort of using the AI assistant in the treatment group by education group

The top figure shows the distribution of perceived usefulness of the AI assistant for participants in the treatment group that used it during the task, for low- and high-education individuals. The bottom figure shows the distribution of self-reported comfort in using the AI assistant, for the same sample.

### Figure B.1 (p. 56) — Figure B.1: Comparison of maximum change in word count between consecutive snapshots during task

These figures show the distribution in the maximum word count change between consecutive snapshots of participants’ task responses. For each participant, we computed the difference in word count between each consecutive snapshot and recorded the largest change observed. The top figure shows the distribution of the maximum word count change for individuals in the treatment group that used and did not use the AI assistant. The bottom figure shows the same for the individuals in the control group that exited the page during the task and those that did not exit.

### Figure D.1 (p. 62) — Figure D.1: Distribution of the variation in scores across AI-grading iterations

Thisfigureplotsthedistributionofthedifferencebetweentheminimumandmaximumscorefor each response across ten AI-grading iterations.

### Figure D.2 (p. 64) — Figure D.2: Relationship between human-codified scores and AI-obtained scores

Thisfigureplots thehuman-coded scores(averageacross bothgraders) againsttheAI-generated task scores for a random sample of 117 responses, along with a 45 degree line. The size of each marker is proportional to the number of observations at that coordinate.

### Figure D.3 (p. 68) — Figure D.3: Own and independently developed AI-assisted scores – Strategy 1

This figure plots the scores obtained by the independent researcher using Strategy 1 against our ownAI-generatedtaskscores, allona0–10scale, alongwitha45degreeline. Thesizeofeachmarkeris proportional to the number of observations at that coordinate.

### Figure D.4 (p. 68) — Figure D.4: Own and independently developed AI-assisted scores – Strategy 2

This figure plots the scores obtained by the independent researcher using Strategy 2 against our ownAI-generatedtaskscores, allona0–10scale, alongwitha45degreeline. Thesizeofeachmarkeris proportional to the number of observations at that coordinate.

### Figure D.5 (p. 69) — Figure D.5: Own and independently developed AI-assisted scores – Strategy 3

ThisfigureplotsthescoresobtainedbytheindependentresearcherusingStrategy3(standardized within task by the mean and standard deviation of the low-education control group) against our own AI-generatedtaskscores(standardizedbythemeanandstandarddeviationofthelow-educationcontrol group),alongwitha45degreeline. Thesizeofeachmarkerisproportionaltothenumberofobservations at that coordinate.

### Numbers stated in the text

- p. 3 ✓ “In our preregistered online experiment, 1,174 individuals aged 25 to 45 from Argentina were recruited to complete a workplace-relevant task with randomized access to an AI assistant.” — Sample size and demographics.
- p. 3 ✓ “Measured in standard deviations (SD) relative to the low-education control group, AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” — Increase in overall task score by education group due to AI access.
- p. 3 ✓ “In the absence of AI access, high-education individuals outperform low-education individuals by 0.548 SD.” — Baseline performance difference between high- and low-education individuals without AI.
- p. 3 ✓ “Importantly, this gap between low- and high-education participants falls to 0.139 SD with AI access, closing 75% of the baseline difference.” — Remaining performance gap and percentage closed due to AI access.
- p. 4 ✓ “If anything, AI accessmodestly improves follow-up performance among lower-education participants by about 0.171 SD, while higher-education participants also show a small, non-significant gain.” — Effect of previous AI access on unassisted follow-up performance.
- p. 4 ✓ “Despite these gains, lower-education treated participants still lag behind their higher-education counterparts in the follow-up by 0.200 SD, indicating that underlying human capital continues to shape unassisted performance.” — Remaining unassisted follow-up performance gap between treated low- and high-education participants.
- p. 7 ✓ “Participants could earn up to AR$ 25,000 (approximately US$ 18) in supermarket gift cards based on their performance in the task and some follow-up questions related to the task.” — Maximum potential incentive payment.
- p. 7 ✓ “Participants took 21 minutes on average to complete the experiment.” — Average experiment completion time.
- p. 8 ✓ “We obtained a sample of 1,174 individuals, 520 low-education and 654 high-education.” — Sample sizes for each education group.
- p. 9 ✓ “Overall, 94% of treated participants interacted with the virtual assistant during the tutorial, and 77% completed the tutorial module (76% low- and 77% high-education).” — Rates of interaction with and completion of the AI assistant tutorial.
- p. 10 ✓ “A large fraction (62%) of individuals in the control group expressed interest in this option, with near-identical rates across education groups (61% low education and 63% high education).” — Fraction of control group interested in viewing the tutorial and AI assistant.
- p. 11 ✓ “Of the 1,795 participants who met the eligibility criteria, 1,174 (65%) completed the experiment.” — Completion rate among eligible participants.
- p. 11 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373) and are also balanced between treatment and control within each education group” — Completion rates by treatment arm.
- p. 11 ✓ “In the low-education group, 64% of participants have only a high school diploma, and the remaining 36% have less than half of a postsecondary degree.” — Distribution of educational attainment in the low-education sample.
- p. 12 ✓ “In the high-education group, 29% of participants completed more than half of a postsecondary degree without finishing it, 63% completed their postsecondary studies, and 8% have a graduate degree.” — Distribution of educational attainment in the high-education sample.
- p. 12 ✓ “In terms of labor-market characteristics, 78% of low-education participants are currently employed (15% are employers or self-employed, and 63% are employees), whereas 89% of the high-education participants currently work (14% as employers/self-employed, and 75% as employees).” — Labor-market characteristics of participants by education group.
- p. 12 ✓ “High-education individuals also report, on average, one additional year of work experience (11.6 vs. 10.3 years).” — Difference in years of work experience across education groups.
- p. 12 ✓ “Takeup was high, with 84% of treated participants using the virtual assistant during the task (81% low education and 86% high education).” — Takeup rate of the AI assistant among treated participants.
- p. 12 ✓ “In the control group, 31% of participants left the page during the task (vs. 19% in the treatment group).” — Percentage of participants who left the experimental module page during the task.
- p. 13 ✓ “Using these two methods, we detected potential AI use for 6% of control-group participants based on direct evidence and an additional 7% based on abrupt word-count changes.” — Detection rate of unauthorized AI use in the control group.
- p. 13 ✓ “Overall, we estimate that 13% of the control-group participants were noncompliant (11% among low-education and 15% among high-education participants), implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” — Overall estimated noncompliance rate in the control group and net AI usage difference.
- p. 14 ✓ “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group with respect to that of the high-education group.” — Difference in AI treatment effects between low- and high-education groups.
- p. 15 ✓ “The AI assistance generates a pronounced rightward shift in the score distribution for both education groups, but only about 13% of treated low-education participants and about 21% of treated high-education subjects end up with a score in the top category (9.75 to 10).” — Percentage of treated participants achieving a top score.
- p. 16 ✓ “Among treated participants, high-education individuals still outperform low-education individuals by 0.122 SD in writing and 0.136 SD in content, although we are underpowered to detect these differences (p-values are 0.127 and 0.122, respectively).” — Remaining gaps in writing and content performance among treated participants.
- p. 16 ✓ “Among low-education subjects, time falls by 0.961 minutes relative to a control-group average of 10.697 minutes (significant at the 10% level).” — Reduction in task completion time for treated low-education participants.
- p. 16 ✓ “Among high-education participants, the reduction is larger at 1.514 minutes relative to a control-group average of 10.423 minutes (significant at the 1% level).” — Reduction in task completion time for treated high-education participants.
- p. 17 ✓ “The combination of both factors implies that high-education treated participants finish the task 0.827 minutes faster on average than low-education treated participants (marginally insignificant, with p-value=0.113).” — Difference in task completion time between treated high- and low-education participants.
- p. 19 ✓ “In the pooled specification, the task scores of the high-engagement/high-assistance and low-engagement/high-assistance groups are statistically indistinguishable (1.878 and 1.972 SD, respectively; p-value for equality = 0.206).” — Task performance scores based on AI engagement and assistance levels.
- p. 20 ✓ “In the pooled specification, the follow-up score for the high-engagement/high-assistance group is 0.732 SD, compared with 0.065 SD for the low-engagement/high-assistance group (p-value of the 21Fordetailsontheconstructionofthisvariable” — Follow-up performance scores based on AI engagement and assistance levels.
- p. 20 ✓ “We analyze the recorded conversations with the AI assistant for the 471 treated participants who used the assistant (out of a total of 562 in the combined treatment group) and classify patterns of AI use along three dimensions.” — Number of treated participants who used the AI assistant.
- p. 21 ✓ “Overall, our measures of AI use correlate positively with overall task scores, and together explain almost 49% of the variation in overall scores within the group of treated participants who used the AI assistant to complete the task” — Variance in overall task score explained by measures of AI use.
- p. 21 ✓ “Participants in both groups send a similar number of messages (almost 3 on average) and a similar amount of text (measured by number of characters), and they request AI help in working through the task for a comparable share of task components (around 61% in both groups).” — Average usage patterns (messages and task components) of the AI assistant.
- p. 21 ✓ “The majority of participants explicitly request the assistant to generate the output: around 67% directly ask the AI to draft the response, and only a minor share ask the assistant to extend or edit a user-written draft.” — Types of drafting requests made to the AI assistant.
- p. 21 ✓ “High-education participants provide more detailed instructions aimed at guiding how the assistant thinks through the response, scoring 0.174 SD higher on the index capturing this.” — Difference in quality of instructions provided to AI between high- and low-education participants.
- p. 21 ✓ “High-education participants are slightly more likely to provide content-specific instructions for the AI assistant to generate the output, scoring 0.066 SD higher on an index measuring this.” — Difference in content-specific drafting instructions between education groups.
- p. 21 ✓ “Furthermore, high-education participants better organize their interaction with the assistant, with a higher likelihood of having an initial prompt that is highly specific (6.7 percentage points), and a higher likelihood of having a structured workflow (7.5 percentage points)” — Differences in conversation organization and structure with the AI.
- p. 21 ✓ “Most participants rely on AI-generated content in their final output: 64% of final submissions include a full copy-paste of AI-generated text, and 34% partially rely on AI-generated text; only a small minority rely exclusively on self-generated content.” — Distribution of reliance on AI-generated text for the final output.
- p. 23 ✓ “Low-education participants are 10 percentage points more likely to fully copy and paste AI-generated text into their final answer, whereas high-education participants are 9.3 percentage points more likely to only partially incorporate AI-generated content” — Differences in how AI-generated text is incorporated into final answers.

## c. The estimates mapped to the estimands

### E1 — In T1, T versus C on Overall task score, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | Table 1, panel Low education, col Overall (z-score), row 𝑌𝑇𝐿−𝑌𝐶𝐿 | Difference in means |  | 0.0 |  |  | 1.242 |  | 1174 | 1.242*** | 1.242 | mean_difference | z-score | 0.088 |  |  | *** |  |  | p. 31 ✓ “𝑌𝑇𝐿−𝑌𝐶𝐿 \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171**” | p. 3 ✓ “Measured in standard deviations (SD) relative to the low-education control group, AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” |

*Why est_E1_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E2 — In T1, T versus C on Overall task score, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table 1, panel High education, col Overall (z-score), row 𝑌𝑇𝐻−𝑌𝐶𝐻 | Difference in means |  | 0.548 |  |  | 1.382 |  | 1174 | 0.834*** | 0.834 | mean_difference | z-score | 0.084 |  |  | *** |  |  | p. 31 ✓ “𝑌𝑇𝐻−𝑌𝐶𝐻 \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071” | p. 3 ✓ “Measured in standard deviations (SD) relative to the low-education control group, AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” |

*Why est_E2_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E3 — In T1, T versus C on Overall task score, for High vs. Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | Table 1, panel High vs. Low education, col Overall (z-score), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) | Difference-in-differences in means across groups |  |  |  |  |  |  | 1174 | -0.408*** | -0.408 | interaction | z-score | 0.122 |  |  | *** |  |  | p. 31 ✓ “(𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100” | p. 14 ✓ “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group with respect to that of the high-education group.” |

*Why est_E3_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E4 — In T1, T versus C on Writing score, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table 1, panel Low education, col Writing (z-score), row 𝑌𝑇𝐿−𝑌𝐶𝐿 | Difference in means |  | 0.0 |  |  | 1.201 |  | 1174 | 1.201*** | 1.201 | mean_difference | z-score | 0.084 |  |  | *** |  |  | p. 31 ✓ “𝑌𝑇𝐿−𝑌𝐶𝐿 \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171**” |  |

*Why est_E4_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E5 — In T1, T versus C on Writing score, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 1, panel High education, col Writing (z-score), row 𝑌𝑇𝐻−𝑌𝐶𝐻 | Difference in means |  | 0.503 |  |  | 1.323 |  | 1174 | 0.820*** | 0.82 | mean_difference | z-score | 0.078 |  |  | *** |  |  | p. 31 ✓ “𝑌𝑇𝐻−𝑌𝐶𝐻 \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071” |  |

*Why est_E5_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E6 — In T1, T versus C on Writing score, for High vs. Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | Table 1, panel High vs. Low education, col Writing (z-score), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) | Difference-in-differences in means across groups |  |  |  |  |  |  | 1174 | -0.382*** | -0.382 | interaction | z-score | 0.114 |  |  | *** |  |  | p. 31 ✓ “(𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100” |  |

*Why est_E6_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E7 — In T1, T versus C on Content score, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | Table 1, panel Low education, col Content (z-score), row 𝑌𝑇𝐿−𝑌𝐶𝐿 | Difference in means |  | 0.0 |  |  | 1.166 |  | 1174 | 1.166*** | 1.166 | mean_difference | z-score | 0.089 |  |  | *** |  |  | p. 31 ✓ “𝑌𝑇𝐿−𝑌𝐶𝐿 \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171**” |  |

*Why est_E7_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E8 — In T1, T versus C on Content score, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table 1, panel High education, col Content (z-score), row 𝑌𝑇𝐻−𝑌𝐶𝐻 | Difference in means |  | 0.525 |  |  | 1.302 |  | 1174 | 0.777*** | 0.777 | mean_difference | z-score | 0.085 |  |  | *** |  |  | p. 31 ✓ “𝑌𝑇𝐻−𝑌𝐶𝐻 \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071” |  |

*Why est_E8_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E9 — In T1, T versus C on Content score, for High vs. Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_1 | main | Table 1, panel High vs. Low education, col Content (z-score), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) | Difference-in-differences in means across groups |  |  |  |  |  |  | 1174 | -0.389*** | -0.389 | interaction | z-score | 0.123 |  |  | *** |  |  | p. 31 ✓ “(𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100” |  |

*Why est_E9_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E10 — In T1, T versus C on Detected root cause, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | Table 1, panel Low education, col Detected root cause (0/1), row 𝑌𝑇𝐿−𝑌𝐶𝐿 | Difference in means |  | 0.495 |  |  | 0.841 |  | 1174 | 0.346*** | 0.346 | mean_difference | 0/1 | 0.036 |  |  | *** |  |  | p. 31 ✓ “𝑌𝑇𝐿−𝑌𝐶𝐿 \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171**” |  |

*Why est_E10_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E11 — In T1, T versus C on Detected root cause, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | Table 1, panel High education, col Detected root cause (0/1), row 𝑌𝑇𝐻−𝑌𝐶𝐻 | Difference in means |  | 0.647 |  |  | 0.881 |  | 1174 | 0.234*** | 0.234 | mean_difference | 0/1 | 0.031 |  |  | *** |  |  | p. 31 ✓ “𝑌𝑇𝐻−𝑌𝐶𝐻 \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071” |  |

*Why est_E11_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E12 — In T1, T versus C on Detected root cause, for High vs. Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 1, panel High vs. Low education, col Detected root cause (0/1), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) | Difference-in-differences in means across groups |  |  |  |  |  |  | 1174 | -0.112** | -0.112 | interaction | 0/1 | 0.048 |  |  | ** |  |  | p. 31 ✓ “(𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100” |  |

*Why est_E12_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E13 — In T1, T versus C on Duration, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | Table 1, panel Low education, col Duration (minutes), row 𝑌𝑇𝐿−𝑌𝐶𝐿 | Difference in means |  | 10.697 |  |  | 9.736 |  | 1174 | -0.961* | -0.961 | mean_difference | minutes | 0.541 |  |  | * |  |  | p. 31 ✓ “𝑌𝑇𝐿−𝑌𝐶𝐿 \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171**” | p. 16 ✓ “Among low-education subjects, time falls by 0.961 minutes relative to a control-group average of 10.697 minutes (significant at the 10% level).” |

*Why est_E13_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E14 — In T1, T versus C on Duration, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | Table 1, panel High education, col Duration (minutes), row 𝑌𝑇𝐻−𝑌𝐶𝐻 | Difference in means |  | 10.423 |  |  | 8.909 |  | 1174 | -1.514*** | -1.514 | mean_difference | minutes | 0.465 |  |  | *** |  |  | p. 31 ✓ “𝑌𝑇𝐻−𝑌𝐶𝐻 \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071” | p. 16 ✓ “Among high-education participants, the reduction is larger at 1.514 minutes relative to a control-group average of 10.423 minutes (significant at the 1% level).” |

*Why est_E14_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E15 — In T1, T versus C on Duration, for High vs. Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | Table 1, panel High vs. Low education, col Duration (minutes), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) | Difference-in-differences in means across groups |  |  |  |  |  |  | 1174 | -0.553 | -0.553 | interaction | minutes | 0.713 |  |  |  |  |  | p. 31 ✓ “(𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100” |  |

*Why est_E15_1 is the main estimate:* Main table in the text reporting the preferred specification.

### E16 — In T1, T versus C on Perceived task difficulty, for Low education

*No estimate mapped.*

### E17 — In T1, T versus C on Perceived task difficulty, for High education

*No estimate mapped.*

### E18 — In T1, T versus C on Perceived task difficulty, for High vs. Low education

*No estimate mapped.*

### E19 — In T1, T versus C on Experiment completion rate, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | text | Difference in means |  | 0.66 |  |  | 0.64 |  |  |  |  | mean_difference |  |  |  | 0.373 |  |  |  | p. 11 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373)” |  |

*Why est_E19_1 is the main estimate:* Only estimate in the text for the full sample.

### E20 — In T1, T versus C on Experiment completion rate, for Low education

*No estimate mapped.*

### E21 — In T1, T versus C on Experiment completion rate, for High education

*No estimate mapped.*

### E22 — In T1, T versus C on Experiment completion rate, for High vs. Low education

*No estimate mapped.*

### E23 — In T1, T versus C on AI use, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_1 | main | text | Difference in means |  |  |  |  |  |  |  | 70 | 70.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 13 ✓ “Overall, we estimate that 13% of the control-group participants were noncompliant (11% among low-education and 15% among high-education participants), implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |  |

*Why est_E23_1 is the main estimate:* Only estimate in the text.

### E24 — In T1, T versus C on AI use, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_1 | main | text | Difference in means |  |  |  |  |  |  |  | 71 | 71.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 13 ✓ “Overall, we estimate that 13% of the control-group participants were noncompliant (11% among low-education and 15% among high-education participants), implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |  |

*Why est_E24_1 is the main estimate:* Only estimate in the text.

### E25 — In T1, T versus C on Overall task score, for Low education (removing low-quality responses)

*No estimate mapped.*

### E26 — In T1, T versus C on Overall task score, for High education (removing low-quality responses)

*No estimate mapped.*

### E27 — In T1, T versus C on Overall task score, for High vs. Low education (removing low-quality responses)

*No estimate mapped.*

### E28 — In T1, T versus C on Overall task score, for Low education (removing incomplete education)

*No estimate mapped.*

### E29 — In T1, T versus C on Overall task score, for High education (removing incomplete education)

*No estimate mapped.*

### E30 — In T1, T versus C on Overall task score, for High vs. Low education (removing incomplete education)

*No estimate mapped.*

### E31 — In T1, T versus C on Overall task score, for Low education (High education if more than high school)

*No estimate mapped.*

### E32 — In T1, T versus C on Overall task score, for High education (High education if more than high school)

*No estimate mapped.*

### E33 — In T1, T versus C on Overall task score, for High vs. Low education (High education if more than high school)

*No estimate mapped.*

### E34 — In T1, T versus C on Overall task score, for Low education (High education if complete postsecondary)

*No estimate mapped.*

### E35 — In T1, T versus C on Overall task score, for High education (High education if complete postsecondary)

*No estimate mapped.*

### E36 — In T1, T versus C on Overall task score, for High vs. Low education (High education if complete postsecondary)

*No estimate mapped.*

### Estimands without a number

- E16: Figure A.1 prints no numbers for the treatment effect.
- E17: Figure A.1 prints no numbers for the treatment effect.
- E18: The text mentions no differential effect but provides no number.
- E20: Figure A.3 prints no numbers for the completion rate effect by subgroup.
- E21: Figure A.3 prints no numbers for the completion rate effect by subgroup.
- E22: The text mentions completion rates are balanced within groups but provides no number for the interaction.
- E25: Figure A.8 prints no exact numbers for the estimates.
- E26: Figure A.8 prints no exact numbers for the estimates.
- E27: Figure A.8 prints no exact numbers for the estimates.
- E28: Figure A.8 prints no exact numbers for the estimates.
- E29: Figure A.8 prints no exact numbers for the estimates.
- E30: Figure A.8 prints no exact numbers for the estimates.
- E31: Figure A.8 prints no exact numbers for the estimates.
- E32: Figure A.8 prints no exact numbers for the estimates.
- E33: Figure A.8 prints no exact numbers for the estimates.
- E34: Figure A.8 prints no exact numbers for the estimates.
- E35: Figure A.8 prints no exact numbers for the estimates.
- E36: Figure A.8 prints no exact numbers for the estimates.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Column 'Follow-up (z-score)': Treatment effect on follow-up score
- Table A.5, All columns: Treatment effect on follow-up score and its subcomponents
- Table 2, Columns 4 to 6: Association between AI engagement and follow-up score among treated participants
- Table 2, Columns 1 to 3: Association between AI engagement and task score among treated participants
- Table A.6, All columns: Association between AI use measures and overall task score among treated participants

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 12 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 15 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | 2025 (p. 7 ✓) |
| period_start_month | 9 |
| period_end_year | 2025 (p. 7 ✓) |
| period_end_month | 11 |
| sample_size | 1174 (p. 3 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "yes" (p. 1 ✓) |
| focus_topic | "inequality" (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study stratifies participants into low- and high-education groups to measure between-group performance gaps." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Business problem-solving task" |
| task_label | "problem_solving_reasoning" (p. 3 ✓) |
| soc_major_group | "11" (p. 45 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "The task included three variations (cafeteria, food delivery service, home appliances store) assigned randomly." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✗) |
| sample_population | "Adults aged 25-45 from Argentina" (p. 3 ✓) |
| sample_population_type | "general_population" (p. 7 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Argentina"] (p. 3 ✓) |
| n_arm | 612 (p. 38 ✓) |
| arm_description | "Completed the task without access to the AI assistant." (p. 8 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "Adults aged 25-45 from Argentina" (p. 3 ✓) |
| sample_population_type | "general_population" (p. 7 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Argentina"] (p. 3 ✓) |
| n_arm | 562 (p. 38 ✓) |
| arm_description | "Completed the task with access to an OpenAI GPT-4-mini-based AI assistant embedded in the experimental platform." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.1" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 36 result row(s) (18 reference-arm rows, 36 marked main). Quotes found: 88/97.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall task score | Low education |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Overall (z-score), row 𝑌𝑇𝐿−𝑌𝐶𝐿 |
| T1 | T1 | C | Overall task score | Low education |  | main | ✓ |  | 1.242 |  | 1.242*** | 0.088 | *** | Table 1, panel Low education, col Overall (z-score), row 𝑌𝑇𝐿−𝑌𝐶𝐿 |
| T1 | C |  | Overall task score | High education |  | reference | ✓ |  | 0.548 |  |  |  |  | Table 1, panel High education, col Overall (z-score), row 𝑌𝑇𝐻−𝑌𝐶𝐻 |
| T1 | T1 | C | Overall task score | High education |  | main | ✓ |  | 1.382 |  | 0.834*** | 0.084 | *** | Table 1, panel High education, col Overall (z-score), row 𝑌𝑇𝐻−𝑌𝐶𝐻 |
| T1 | C |  | Overall task score | High vs. Low education |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Overall (z-score), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) |
| T1 | T1 | C | Overall task score | High vs. Low education |  | main | ✓ |  |  |  | -0.408*** | 0.122 | *** | Table 1, panel High vs. Low education, col Overall (z-score), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) |
| T1 | C |  | Writing score | Low education |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Writing (z-score), row 𝑌𝑇𝐿−𝑌𝐶𝐿 |
| T1 | T1 | C | Writing score | Low education |  | main | ✓ |  | 1.201 |  | 1.201*** | 0.084 | *** | Table 1, panel Low education, col Writing (z-score), row 𝑌𝑇𝐿−𝑌𝐶𝐿 |
| T1 | C |  | Writing score | High education |  | reference | ✓ |  | 0.503 |  |  |  |  | Table 1, panel High education, col Writing (z-score), row 𝑌𝑇𝐻−𝑌𝐶𝐻 |
| T1 | T1 | C | Writing score | High education |  | main | ✓ |  | 1.323 |  | 0.820*** | 0.078 | *** | Table 1, panel High education, col Writing (z-score), row 𝑌𝑇𝐻−𝑌𝐶𝐻 |
| T1 | C |  | Writing score | High vs. Low education |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Writing (z-score), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) |
| T1 | T1 | C | Writing score | High vs. Low education |  | main | ✓ |  |  |  | -0.382*** | 0.114 | *** | Table 1, panel High vs. Low education, col Writing (z-score), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) |
| T1 | C |  | Content score | Low education |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Content (z-score), row 𝑌𝑇𝐿−𝑌𝐶𝐿 |
| T1 | T1 | C | Content score | Low education |  | main | ✓ |  | 1.166 |  | 1.166*** | 0.089 | *** | Table 1, panel Low education, col Content (z-score), row 𝑌𝑇𝐿−𝑌𝐶𝐿 |
| T1 | C |  | Content score | High education |  | reference | ✓ |  | 0.525 |  |  |  |  | Table 1, panel High education, col Content (z-score), row 𝑌𝑇𝐻−𝑌𝐶𝐻 |
| T1 | T1 | C | Content score | High education |  | main | ✓ |  | 1.302 |  | 0.777*** | 0.085 | *** | Table 1, panel High education, col Content (z-score), row 𝑌𝑇𝐻−𝑌𝐶𝐻 |
| T1 | C |  | Content score | High vs. Low education |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Content (z-score), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) |
| T1 | T1 | C | Content score | High vs. Low education |  | main | ✓ |  |  |  | -0.389*** | 0.123 | *** | Table 1, panel High vs. Low education, col Content (z-score), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) |
| T1 | C |  | Detected root cause | Low education |  | reference | ✓ |  | 0.495 |  |  |  |  | Table 1, panel Low education, col Detected root cause (0/1), row 𝑌𝑇𝐿−𝑌𝐶𝐿 |
| T1 | T1 | C | Detected root cause | Low education |  | main | ✓ |  | 0.841 |  | 0.346*** | 0.036 | *** | Table 1, panel Low education, col Detected root cause (0/1), row 𝑌𝑇𝐿−𝑌𝐶𝐿 |
| T1 | C |  | Detected root cause | High education |  | reference | ✓ |  | 0.647 |  |  |  |  | Table 1, panel High education, col Detected root cause (0/1), row 𝑌𝑇𝐻−𝑌𝐶𝐻 |
| T1 | T1 | C | Detected root cause | High education |  | main | ✓ |  | 0.881 |  | 0.234*** | 0.031 | *** | Table 1, panel High education, col Detected root cause (0/1), row 𝑌𝑇𝐻−𝑌𝐶𝐻 |
| T1 | C |  | Detected root cause | High vs. Low education |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Detected root cause (0/1), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) |
| T1 | T1 | C | Detected root cause | High vs. Low education |  | main | ✓ |  |  |  | -0.112** | 0.048 | ** | Table 1, panel High vs. Low education, col Detected root cause (0/1), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) |
| T1 | C |  | Duration | Low education |  | reference | ✓ |  | 10.697 |  |  |  |  | Table 1, panel Low education, col Duration (minutes), row 𝑌𝑇𝐿−𝑌𝐶𝐿 |
| T1 | T1 | C | Duration | Low education |  | main | ✓ |  | 9.736 |  | -0.961* | 0.541 | * | Table 1, panel Low education, col Duration (minutes), row 𝑌𝑇𝐿−𝑌𝐶𝐿 |
| T1 | C |  | Duration | High education |  | reference | ✓ |  | 10.423 |  |  |  |  | Table 1, panel High education, col Duration (minutes), row 𝑌𝑇𝐻−𝑌𝐶𝐻 |
| T1 | T1 | C | Duration | High education |  | main | ✓ |  | 8.909 |  | -1.514*** | 0.465 | *** | Table 1, panel High education, col Duration (minutes), row 𝑌𝑇𝐻−𝑌𝐶𝐻 |
| T1 | C |  | Duration | High vs. Low education |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Duration (minutes), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) |
| T1 | T1 | C | Duration | High vs. Low education |  | main | ✓ |  |  |  | -0.553 | 0.713 |  | Table 1, panel High vs. Low education, col Duration (minutes), row (𝑌𝑇𝐻−𝑌𝐶𝐻)−(𝑌𝑇𝐿−𝑌𝐶𝐿) |
| T1 | C |  | Experiment completion rate | Full sample |  | reference | ✓ |  | 0.66 |  |  |  |  | text |
| T1 | T1 | C | Experiment completion rate | Full sample |  | main | ✓ |  | 0.64 |  |  |  | 0.373 | text |
| T1 | C |  | AI use | Low education |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | AI use | Low education |  | main | ✓ |  |  |  | 70 |  |  | text |
| T1 | C |  | AI use | High education |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | AI use | High education |  | main | ✓ |  |  |  | 71 |  |  | text |

### Checks: 21 failing, 53 warnings

- **fail** `tasks[0].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 8): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 8): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[4].stats` quote_not_found: quote not found in the PDF text (p. 8): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[10].stats` quote_not_found: quote not found in the PDF text (p. 8): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[16].stats` quote_not_found: quote not found in the PDF text (p. 8): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[22].stats` quote_not_found: quote not found in the PDF text (p. 8): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[28].stats` quote_not_found: quote not found in the PDF text (p. 8): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[32].stats` quote_not_found: quote not found in the PDF text (p. 8): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[34].stats` quote_not_found: quote not found in the PDF text (p. 8): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 0.548 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 1.382 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 0.503 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 1.323 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 0.525 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 1.302 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 0.495 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 0.841 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.647 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 0.881 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 9.736 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 8.909 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.084 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.084 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.078 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.114 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.089 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.123 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.048 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.541 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.465 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.713 is on the cited page but not in the quote
- **warn** `estimates[est_E2_1]` number_not_in_source_row: mean_ref = 0.548 is not in the cited row “𝑌𝑇𝐻−𝑌𝐶𝐻” nor its SE row
- **warn** `estimates[est_E2_1]` number_not_in_source_row: mean_treat = 1.382 is not in the cited row “𝑌𝑇𝐻−𝑌𝐶𝐻” nor its SE row
- **warn** `estimates[est_E5_1]` number_not_in_source_row: mean_ref = 0.503 is not in the cited row “𝑌𝑇𝐻−𝑌𝐶𝐻” nor its SE row
- **warn** `estimates[est_E5_1]` number_not_in_source_row: mean_treat = 1.323 is not in the cited row “𝑌𝑇𝐻−𝑌𝐶𝐻” nor its SE row
- **warn** `estimates[est_E8_1]` number_not_in_source_row: mean_ref = 0.525 is not in the cited row “𝑌𝑇𝐻−𝑌𝐶𝐻” nor its SE row
- **warn** `estimates[est_E8_1]` number_not_in_source_row: mean_treat = 1.302 is not in the cited row “𝑌𝑇𝐻−𝑌𝐶𝐻” nor its SE row
- **warn** `estimates[est_E10_1]` number_not_in_source_row: mean_ref = 0.495 is not in the cited row “𝑌𝑇𝐿−𝑌𝐶𝐿” nor its SE row
- **warn** `estimates[est_E10_1]` number_not_in_source_row: mean_treat = 0.841 is not in the cited row “𝑌𝑇𝐿−𝑌𝐶𝐿” nor its SE row
- **warn** `estimates[est_E11_1]` number_not_in_source_row: mean_ref = 0.647 is not in the cited row “𝑌𝑇𝐻−𝑌𝐶𝐻” nor its SE row
- **warn** `estimates[est_E11_1]` number_not_in_source_row: mean_treat = 0.881 is not in the cited row “𝑌𝑇𝐻−𝑌𝐶𝐻” nor its SE row
- **warn** `estimates[est_E13_1]` number_not_in_source_row: mean_ref = 10.697 is not in the cited row “𝑌𝑇𝐿−𝑌𝐶𝐿” nor its SE row
- **warn** `estimates[est_E13_1]` number_not_in_source_row: mean_treat = 9.736 is not in the cited row “𝑌𝑇𝐿−𝑌𝐶𝐿” nor its SE row
- **warn** `estimates[est_E14_1]` number_not_in_source_row: mean_ref = 10.423 is not in the cited row “𝑌𝑇𝐻−𝑌𝐶𝐻” nor its SE row
- **warn** `estimates[est_E14_1]` number_not_in_source_row: mean_treat = 8.909 is not in the cited row “𝑌𝑇𝐻−𝑌𝐶𝐻” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “𝑌𝐶𝐿” of Table 1 Low education carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “𝑌𝑇𝐿” of Table 1 Low education carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[6]` exhibit_column_unreferenced: column “Follow-up (z-score)” of Table 1 Low education is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[1].rows[0]` exhibit_row_unreferenced: row “𝑌𝐶𝐻” of Table 1 High education carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[1].rows[2]` exhibit_row_unreferenced: row “𝑌𝑇𝐻” of Table 1 High education carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[1].header[6]` exhibit_column_unreferenced: column “Follow-up (z-score)” of Table 1 High education is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[2].rows[0]` exhibit_row_unreferenced: row “𝑌𝐶𝐻−𝑌𝐶𝐿” of Table 1 High vs. Low education carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[2].rows[2]` exhibit_row_unreferenced: row “𝑌𝑇𝐻−𝑌𝑇𝐿” of Table 1 High vs. Low education carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[2].header[6]` exhibit_column_unreferenced: column “Follow-up (z-score)” of Table 1 High vs. Low education is never cited although the panel is in use
