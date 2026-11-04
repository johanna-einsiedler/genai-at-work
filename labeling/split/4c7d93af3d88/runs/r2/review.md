# Split extraction, a trial — Does Generative AI Narrow Education-Based Productivity Gaps? Evidence from a Randomized Experiment (4c7d93af3d88)

Four passes run 2026-11-04 01:13 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 67,692 input and 5,783 output tokens, about $0.20. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Business problem-solving task | An incentivized, workplace-relevant task where participants diagnose a business problem and propose a solution based on an email and an attached report, followed by a non-AI-assisted module with recall and diagnostic questions. | 1,174 adults aged 25-45 from Argentina (low and high education) | p. 2 ✓ “we designed a randomized online experiment outside firms in which high school-educated and postsecondary-educated adults complete the same incentivized business problem-solving task either with or without access to a GPT-based assistant.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Completed the task without access to the AI assistant. | Adults aged 25-45 from Argentina | 612 | p. 38 ✓ “Observations 612” | p. 7 ✗ “those in the control group completed the same task without access to the assistant.” |
| T1 | T1 |  |  | Treatment | Completed the task with access to an OpenAI GPT-4.1-based AI assistant embedded in the experiment interface. | Adults aged 25-45 from Argentina | 562 | p. 38 ✓ “Observations 562” | p. 7 ✓ “those in the treatment group had access to an AI assistant to complete the task” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Overall score | z-score | up | performance | rating | productivity_quality | output | AI-assisted scoring (weighted average of content and writing) | p. 9 ✓ “The main performance measure is an overall score, calculated as a weighted average of the two components (two thirds content, one third writing).” |
| O2 | Writing score | z-score | up | performance | rating | productivity_quality | output | AI-assisted scoring based on spelling, clarity, organization, and tone | p. 9 ✓ “For writing, we preregistered a 10-point scale divided into spelling and grammar (2 points), clarity (3 points), organization (4 points), and tone (1 point).” |
| O3 | Content score | z-score | up | performance | rating | productivity_quality | output | AI-assisted scoring for diagnosing the problem and proposing a solution | p. 9 ✓ “For content, our preregistration indicates that participants receive up to 6 points for diagnosing the problem... and 4 points for proposing a solution” |
| O4 | Detected root cause | indicator | up | performance | pass_rate | productivity_quality | output | AI-assisted scoring of correctly identifying the problem's root cause | p. 9 ✓ “we also analyze each dimension (content and writing) separately, and construct an indicator variable for whether the participant correctly identified the root cause of the problem.” |
| O5 | Duration | minutes | down | performance | duration | productivity_time | worker | Time spent on the experimental platform | p. 10 ✓ “We also examine effects on task completion time, which is measured in minutes and top-coded at 20.” |
| O6 | Overall score | z-score | up | learning |  | productivity_quality | output | Weighted average of follow-up open-ended and multiple-choice answers | p. 10 ✓ “we construct an overall follow-up score that assigns half the weight to the performance in the open-ended question and one quarter to each multiple-choice question.” |
| O7 | Open-ended score | z-score | up | learning |  | productivity_quality | output | AI-assisted scoring of follow-up open-ended response | p. 10 ✓ “a weighted average of the score on an open-ended question (graded on a 0–2 scale) and two binary indicators for correct answers to multiple-choice questions.” |
| O8 | Multiple-choice score | z-score | up | learning |  | productivity_quality | worker | Sum of correct answers on follow-up multiple-choice questions | p. 9 ✓ “they were presented with two multiple-choice questions: one assessing their interpretation of the figure from the task, and another probing factual recall” |
| O9 | Experiment completion rate | share | up | behaviour |  | other | worker | Share of participants who finished the experiment | p. 11 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373) and are also balanced between treatment and control within each education group” |
| O10 | AI use | share | up | behaviour |  | adoption_usage | worker | Interaction with virtual assistant (treatment) or detected non-compliance (control) | p. 13 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |
| O11 | Probability of reporting task as very easy or easy | probability | up | subjective |  | secondary_outcome | worker | Self-reported on a five-point Likert scale | p. 10 ✓ “we preregistered as a secondary outcome participants’ perceived difficulty of the task, measured by means of a five-point Likert scale question.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Low education | task | ai_vs_no_ai | itt | Table 1, Figure 1 | In T1, Treatment versus Control on Overall score, for Low education, at task | p. 3 ✓ “AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” |
| E2 | T1 | T1 vs C | O1 | High education | task | ai_vs_no_ai | itt | Table 1, Figure 1 | In T1, Treatment versus Control on Overall score, for High education, at task | p. 3 ✓ “AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” |
| E3 | T1 | T1 vs C | O1 | High vs. Low education | task | interaction | itt | Table 1, Figure 1 | In T1, Treatment versus Control on Overall score, for High vs. Low education, at task | p. 14 ✓ “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group with respect to that of the high-education group.” |
| E4 | T1 | T1 vs C | O2 | Low education | task | ai_vs_no_ai | itt | Table 1 | In T1, Treatment versus Control on Writing score, for Low education, at task | p. 20 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content” |
| E5 | T1 | T1 vs C | O2 | High education | task | ai_vs_no_ai | itt | Table 1 | In T1, Treatment versus Control on Writing score, for High education, at task | p. 20 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content” |
| E6 | T1 | T1 vs C | O2 | High vs. Low education | task | interaction | itt | Table 1 | In T1, Treatment versus Control on Writing score, for High vs. Low education, at task | p. 20 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content, and both differences are statistically significant” |
| E7 | T1 | T1 vs C | O3 | Low education | task | ai_vs_no_ai | itt | Table 1 | In T1, Treatment versus Control on Content score, for Low education, at task | p. 20 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content” |
| E8 | T1 | T1 vs C | O3 | High education | task | ai_vs_no_ai | itt | Table 1 | In T1, Treatment versus Control on Content score, for High education, at task | p. 20 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content” |
| E9 | T1 | T1 vs C | O3 | High vs. Low education | task | interaction | itt | Table 1 | In T1, Treatment versus Control on Content score, for High vs. Low education, at task | p. 20 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content, and both differences are statistically significant” |
| E10 | T1 | T1 vs C | O4 | Low education | task | ai_vs_no_ai | itt | Table 1 | In T1, Treatment versus Control on Detected root cause, for Low education, at task | p. 16 ✓ “Access to the AI assistant substantially raises the probability of correctly identifying the root cause for both education groups, with larger gains for low-education participants” |
| E11 | T1 | T1 vs C | O4 | High education | task | ai_vs_no_ai | itt | Table 1 | In T1, Treatment versus Control on Detected root cause, for High education, at task | p. 16 ✓ “Access to the AI assistant substantially raises the probability of correctly identifying the root cause for both education groups, with larger gains for low-education participants” |
| E12 | T1 | T1 vs C | O4 | High vs. Low education | task | interaction | itt | Table 1 | In T1, Treatment versus Control on Detected root cause, for High vs. Low education, at task | p. 20 ✓ “the difference in treatment effects across education groups is -11.2 percentage points, statistically significant at the 5% level.” |
| E13 | T1 | T1 vs C | O5 | Low education | task | ai_vs_no_ai | itt | Table 1 | In T1, Treatment versus Control on Duration, for Low education, at task | p. 16 ✓ “Among low-education subjects, time falls by 0.961 minutes relative to a control-group average of 10.697 minutes (significant at the 10% level).” |
| E14 | T1 | T1 vs C | O5 | High education | task | ai_vs_no_ai | itt | Table 1 | In T1, Treatment versus Control on Duration, for High education, at task | p. 16 ✓ “Among high-education participants, the reduction is larger at 1.514 minutes relative to a control-group average of 10.423 minutes (significant at the 1% level).” |
| E15 | T1 | T1 vs C | O5 | High vs. Low education | task | interaction | itt | Table 1 | In T1, Treatment versus Control on Duration, for High vs. Low education, at task | p. 17 ✓ “the difference in treatment effects across groups is not statistically significant.” |
| E16 | T1 | T1 vs C | O6 | Low education | follow-up | ai_vs_no_ai | itt | Table 1, Table A.5 | In T1, Treatment versus Control on Overall score, for Low education, at follow-up | p. 18 ✓ “access to AI during the task leads to modest improvements in follow-up performance for low-education participants. As shown in Table 1, their follow-up score rises by 0.171 SD” |
| E17 | T1 | T1 vs C | O6 | High education | follow-up | ai_vs_no_ai | itt | Table 1, Table A.5 | In T1, Treatment versus Control on Overall score, for High education, at follow-up | p. 18 ✓ “For high-education individuals, the estimated treatment effect is smaller (0.071 SD) and not statistically significant.” |
| E18 | T1 | T1 vs C | O6 | High vs. Low education | follow-up | interaction | itt | Table 1, Table A.5 | In T1, Treatment versus Control on Overall score, for High vs. Low education, at follow-up | p. 18 ✓ “the estimated difference in treatment effects across education groups of -0.100 is not statistically distinguishable from zero (p-value=0.398).” |
| E19 | T1 | T1 vs C | O7 | Low education | follow-up | ai_vs_no_ai | itt | Table A.5 | In T1, Treatment versus Control on Open-ended score, for Low education, at follow-up | p. 21 ✓ “For the open-ended question, we only find a positive and statistically significant treatment effect among low-education individuals, with a point estimate of 0.237 SD” |
| E20 | T1 | T1 vs C | O7 | High education | follow-up | ai_vs_no_ai | itt | Table A.5 | In T1, Treatment versus Control on Open-ended score, for High education, at follow-up | p. 21 ✓ “For high-education individuals, the estimated effect is smaller (0.118 SD) and not statistically different from zero.” |
| E21 | T1 | T1 vs C | O7 | High vs. Low education | follow-up | interaction | itt | Table A.5 | In T1, Treatment versus Control on Open-ended score, for High vs. Low education, at follow-up | p. 21 ✓ “the estimated difference in treatment effects across education groups of -0.119 is again not statistically significant.” |
| E22 | T1 | T1 vs C | O8 | Low education | follow-up | ai_vs_no_ai | itt | Table A.5 | In T1, Treatment versus Control on Multiple-choice score, for Low education, at follow-up | p. 21 ✓ “The estimated effects, equal to -0.078 SD for low-education participants and -0.075 SD for high-education participants, are relatively smaller, statistically insignificant” |
| E23 | T1 | T1 vs C | O8 | High education | follow-up | ai_vs_no_ai | itt | Table A.5 | In T1, Treatment versus Control on Multiple-choice score, for High education, at follow-up | p. 21 ✓ “The estimated effects, equal to -0.078 SD for low-education participants and -0.075 SD for high-education participants, are relatively smaller, statistically insignificant” |
| E24 | T1 | T1 vs C | O8 | High vs. Low education | follow-up | interaction | itt | Table A.5 | In T1, Treatment versus Control on Multiple-choice score, for High vs. Low education, at follow-up | p. 21 ✓ “The estimated effects, equal to -0.078 SD for low-education participants and -0.075 SD for high-education participants, are relatively smaller, statistically insignificant, and nearly identical across groups.” |
| E25 | T1 | T1 vs C | O9 | Full sample | task | ai_vs_no_ai | itt |  | In T1, Treatment versus Control on Experiment completion rate, for Full sample, at task | p. 11 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373)” |
| E26 | T1 | T1 vs C | O9 | Low education | task | ai_vs_no_ai | itt | Figure A.3 | In T1, Treatment versus Control on Experiment completion rate, for Low education, at task | p. 11 ✓ “In the low-education group, the difference in completion rates between treatment and control is 0.321 percentage points” |
| E27 | T1 | T1 vs C | O9 | High education | task | ai_vs_no_ai | itt | Figure A.3 | In T1, Treatment versus Control on Experiment completion rate, for High education, at task | p. 11 ✓ “in the high-education group it is 3.681 percentage points.” |
| E28 | T1 | T1 vs C | O9 | High vs. Low education | task | interaction | itt | Figure A.3 | In T1, Treatment versus Control on Experiment completion rate, for High vs. Low education, at task | p. 11 ✓ “We also cannot reject equality of completion rates across all four treatment-by-education cells (p-value=0.531).” |
| E29 | T1 | T1 vs C | O10 | Low education | task | ai_vs_no_ai | itt | Figure A.5 | In T1, Treatment versus Control on AI use, for Low education, at task | p. 13 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |
| E30 | T1 | T1 vs C | O10 | High education | task | ai_vs_no_ai | itt | Figure A.5 | In T1, Treatment versus Control on AI use, for High education, at task | p. 13 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |
| E31 | T1 | T1 vs C | O11 | Full sample | task | ai_vs_no_ai | itt | Figure A.1 | In T1, Treatment versus Control on Probability of reporting task as very easy or easy, for Full sample, at task | p. 17 ✓ “treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy” (statistically significant at the 10% level)” |
| E32 | T1 | T1 vs C | O11 | High vs. Low education | task | interaction | itt | Figure A.1 | In T1, Treatment versus Control on Probability of reporting task as very easy or easy, for High vs. Low education, at task | p. 17 ✓ “treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy” (statistically significant at the 10% level), with no differential effect by education.” |

## b. The exhibits as printed

### Table 1 (p. 31) — Table 1: Main results

Cells found on the page: 60/60 (table_cells).

**Panel Low education**

**Low education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| Y_C^L | 0.000 | 0.000 | 0.000 | 0.495*** | 10.697*** | 0.000 |
| Y_C^L (SE) | (0.060) | (0.060) | (0.060) | (0.029) | (0.367) | (0.060) |
| Y_T^L | 1.242*** | 1.201*** | 1.166*** | 0.841*** | 9.736*** | 0.171*** |
| Y_T^L (SE) | (0.065) | (0.059) | (0.066) | (0.022) | (0.397) | (0.063) |
| Y_T^L - Y_C^L | 1.242*** | 1.201*** | 1.166*** | 0.346*** | -0.961* | 0.171** |
| Y_T^L - Y_C^L (SE) | (0.088) | (0.084) | (0.089) | (0.036) | (0.541) | (0.087) |

**Panel High education**

**High education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| Y_C^H | 0.548*** | 0.503*** | 0.525*** | 0.647*** | 10.423*** | 0.300*** |
| Y_C^H (SE) | (0.061) | (0.056) | (0.062) | (0.025) | (0.319) | (0.058) |
| Y_T^H | 1.382*** | 1.323*** | 1.302*** | 0.881*** | 8.909*** | 0.371*** |
| Y_T^H (SE) | (0.059) | (0.054) | (0.059) | (0.018) | (0.339) | (0.056) |
| Y_T^H - Y_C^H | 0.834*** | 0.820*** | 0.777*** | 0.234*** | -1.514*** | 0.071 |
| Y_T^H - Y_C^H (SE) | (0.084) | (0.078) | (0.085) | (0.031) | (0.465) | (0.080) |

**Panel High vs. Low education**

**High vs. Low education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| Y_C^H - Y_C^L | 0.548*** | 0.503*** | 0.525*** | 0.152*** | -0.274 | 0.300*** |
| Y_C^H - Y_C^L (SE) | (0.086) | (0.082) | (0.086) | (0.038) | (0.486) | (0.083) |
| Y_T^H - Y_T^L | 0.139 | 0.122 | 0.136 | 0.040 | -0.827 | 0.200** |
| Y_T^H - Y_T^L (SE) | (0.087) | (0.080) | (0.088) | (0.028) | (0.522) | (0.084) |
| (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) | -0.408*** | -0.382*** | -0.389*** | -0.112** | -0.553 | -0.100 |
| (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) (SE) | (0.122) | (0.114) | (0.123) | (0.048) | (0.713) | (0.118) |
| Observations | 1174 | 1174 | 1174 | 1174 | 1174 | 1174 |

*Notes:* Note: The first three columns report the results of estimations where the dependent variable is the task score (average across 10 grading iterations), standardized relative to the low-education control group: overall score (column 1), writing score (column 2), and content score (column 3). In column 4, the dependent variable is the average across ten grading iterations of a dummy for whether the respondent detected the root cause of the problem. In column 5, the dependent variable is time taken to complete the task (in minutes). In the last column, the dependent variable is the overall score in the follow-up questions, standardized relative to the low-education control group. The top and central panels show the mean of the control and treatment group and the difference between the treatment and control group for the low- and high-education groups, respectively. The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups. *significant at 10%; **significant at 5%; ***significant at 1%.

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
| Y_C^L | 0.000 | 0.000 | 0.000 |
| Y_C^L (SE) | (0.060) | (0.060) | (0.060) |
| Y_T^L | 0.171*** | 0.237*** | -0.078 |
| Y_T^L (SE) | (0.063) | (0.061) | (0.069) |
| Y_T^L - Y_C^L | 0.171** | 0.237*** | -0.078 |
| Y_T^L - Y_C^L (SE) | (0.087) | (0.086) | (0.091) |

**Panel High education**

**High education**
|  | Overall (z-score) | Open ended (z-score) | Multiple choice (z-score) |
|---|---|---|---|
| Y_C^H | 0.300*** | 0.260*** | 0.208*** |
| Y_C^H (SE) | (0.058) | (0.057) | (0.057) |
| Y_T^H | 0.371*** | 0.378*** | 0.133** |
| Y_T^H (SE) | (0.056) | (0.055) | (0.060) |
| Y_T^H - Y_C^H | 0.071 | 0.118 | -0.075 |
| Y_T^H - Y_C^H (SE) | (0.080) | (0.079) | (0.083) |

**Panel High vs. Low education**

**High vs. Low education**
|  | Overall (z-score) | Open ended (z-score) | Multiple choice (z-score) |
|---|---|---|---|
| Y_C^H - Y_C^L | 0.300*** | 0.260*** | 0.208** |
| Y_C^H - Y_C^L (SE) | (0.083) | (0.083) | (0.083) |
| Y_T^H - Y_T^L | 0.200** | 0.141* | 0.211** |
| Y_T^H - Y_T^L (SE) | (0.084) | (0.082) | (0.091) |
| (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) | -0.100 | -0.119 | 0.003 |
| (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) (SE) | (0.118) | (0.116) | (0.124) |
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

*Notes:* Notes: This table reports the result of several regressions where the dependent variable is the average score on the task (average across 10 grading iterations), standardized relative to the low-education control group. The sample is composed of treatment group participants who interacted with the AI assistant. All regressors are constructed from detailed logs of interactions with the AI assistant during the task. Measures of assistance with thinking through the response capture the share of task components (diagnostic questions and solution) for which participants requested AI help, as well as an index capture the degree to which participants requested disciplined, evidence-based reasoning from the assistant, and provided relevant contextual information. Measures of assistance with generating the output classify the way in which the participant requested type of drafting assistance requested (generate, extend, or edit), with no explicit assistance for drafting as the omitted category. The index measuring detailed instructions for drafting response captures the extent to which participants guided the writing process through stylistic and content-specific constraints. Use of AI-generated output are binary indicators of whether the final response incorporates AI-generated text through full copy-paste, partial copy-paste, or paraphrasing (with no direct use as the omitted category). The workflow measures are indicator variables that capture three dimensions of conversation orchestration: whether the first message provides sufficient context and direction (initial specificity), whether participants actively refine the interaction beyond a single exchange (iterative engagement), and whether they deliberately distribute their request across multiple substantive turns (structured workflow). All indices are standardized relative to the low-education group. See Appendix E for further details on the classification methodology. * significant at 10%; ** significant at 5%; *** significant at 1%.

### Table B.1 (p. 54) — Table B.1: Sample Sizes

Cells found on the page: 13/13 (table_cells).

**Panel Recruitment and advancement throughout the experiment**

**Recruitment and advancement throughout the experiment**
| Stage | N |
|---|---|
| Individuals invited to participate | 74,449 |
| Entered the experimental platform | 3,002 |
| Entered using a computer | 2,445 |
| Consented to participate | 1,858 |
| Completed demographic questions | 1,802 |
| Finished the experiment | 1,188 |

**Panel Exclusions**

**Exclusions**
| Stage | N |
|---|---|
| Excluding 1 copied response | 1,187 |
| Excluding 3 submissions when the AI assistant was not functional | 1,184 |
| Excluding 10 unintelligible submissions | 1,174 |
| Final sample | 1,174 |

*Notes:* Table B.1 summarizes the flow of participants from recruitment to the final sample.

### Table D.1 (p. 63) — Table D.1: Correlation of scores between AI-grading iterations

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

*Notes:* Note: This table reports the Pearson and Spearman rank correlations between our own AI-generated task scores and the scores obtained by the independent researcher under all three strategies. For strategy 1 and 2, we compare the overall score for each strategy on a 0–10 scale with the average overall score across 10 iterations of our own AI-assisted grading, also on a 0–10 scale. For strategy 3, we compare the Elo rating obtained in strategy 3 (standardized within task by the mean and standard deviation of the low-education control group) against our own AI-generated task scores (standardized by the mean and standard deviation of the low-education control group).

### Figure 1 (p. 34) — Figure 1: Effects of AI assistance on overall task score by education level

Notes: The left panel shows the average score on the task (average across 10 grading iterations), standardized relative to the low-education control group, along with 95% confidence intervals, separately for high- and low-education participants in the treatment and control groups. Above each education group, we report the difference between the treatment and control groups within that education category. The right panel presents the estimated treatment effects for high- and low-education participants. Above, we report the difference between the treatment effects of high- and low-education participants.

| label | value |
|---|---|
| Δ (Low education) | 1.242 |
| pv (Low education) | <0.01 |
| Δ (High education) | 0.834 |
| pv (High education) | <0.01 |
| High vs low education (control): Δ | 0.548 |
| High vs low education (control): pv | <0.01 |
| High vs. low education (treatment): Δ | 0.139 |
| High vs. low education (treatment): pv | 0.110 |
| High vs. low education (treatment effects): Δ | -0.408 |
| High vs. low education (treatment effects): pv | <0.01 |

Numbers found on the page: 10/10.

### Figure 2 (p. 35) — Figure 2: Distribution of overall task score by treatment and education group

Notes: The top figures show the distribution of overall task score (on a 0 to 10 scale, prior to standardizing) by treatment group for the sample of low-education (left) and high-education individuals (right). The bottom figures show the analogous distribution by education group for the sample of control group (left) and treatment group individuals (right).

### Figure A.1 (p. 44) — Figure A.1: Perceived task difficulty by treatment and education group

Notes: The top figures show the distribution of the perceived difficulty of the task by treatment group for the sample of low-education (left) and high-education individuals (right). The bottom figures show the analogous distribution by education group for the sample of control group (left) and treatment group individuals (right).

### Figure A.2 (p. 45) — Figure A.2: Familiarity with the task in the control group by education level

Notes: This figure shows the distribution of participants’ familiarity with the task by education level for the sample of individuals in the control group.

### Figure A.3 (p. 46) — Figure A.3: Experiment completion rate by education and treatment group

Notes: This figure shows the share of participants that finished the experiment, for each education and treatment group, along with the 95% confidence intervals. Above each education group, we report the p-value for the difference between the treatment and control groups within that education category.

| label | value |
|---|---|
| pv (Low education) | 0.925 |
| pv (High education) | 0.221 |
| F-test of equality of completion rate across groups: p-value | 0.530 |
| Low education Control | 0.66 |
| Low education Treatment | 0.67 |
| High education Control | 0.66 |
| High education Treatment | 0.63 |

Numbers found on the page: 7/7.

### Figure A.4 (p. 47) — Figure A.4: Frequency of previous AI use in the control group by education level

Notes: This figure plots the frequency of prior AI use for low- and high-education participants in the control group.

### Figure A.5 (p. 48) — Figure A.5: AI use by education and treatment group

Notes: This figure shows the share of participants that used AI to complete the experimental task, for each education and treatment group. In the treatment group, a respondent is considered to have used AI if they had at least one interaction with the virtual assistant. In the control group, we assume a respondent used AI if they exited the page during the task and there is direct evidence of AI use in their final responses or snapshots of their response, or if they exhibited a maximum word count between consecutive snapshots of their task response larger than 75 words (the 25th percentile among treated AI users).

| label | value |
|---|---|
| Low education Control | 0.11 |
| Low education Treatment | 0.81 |
| High education Control | 0.15 |
| High education Treatment | 0.86 |

Numbers found on the page: 4/4.

### Figure A.6 (p. 49) — Figure A.6: Treatment effects by education group – Sensitivity of results to grading iterations

Notes: This figure plots treatment effects on the overall task score (standardized relative to the low-education control group) for low-education participants, high-education participants, and the difference between these effects, estimated separately using each individual grading iteration as the final score. Point estimates are shown with 95% confidence intervals. The first set of estimates corresponds to the average of ten independent grading iterations used in the main analysis. The remaining sets report results for each individual iteration.

### Figure A.7 (p. 50) — Figure A.7: Treatment effects by education group – Robustness to alternative grading procedures

Notes: This figure summarizes a series of robustness checks for the estimated treatment effects on the overall task score (standardized relative to the low-education control group). The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects, together with 95% confidence intervals. “Baseline” corresponds to the estimates reported in the main analysis. “Haiku 4.5” and “Flash 3.0” report estimates obtained by grading all responses in a single run using Anthropic’s Haiku 4.5 and Google’s Gemini-Flash 3.0 models, respectively. “Independent grading” reports the estimates using the three AI-assisted grading strategies developed by an independent researcher not involved in the project.

### Figure A.8 (p. 51) — Figure A.8: Treatment effects by education group – Additional robustness checks

Notes: This figure summarizes a series of robustness checks for the estimated treatment effects on the overall task score (standardized relative to the low-education control group). The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects, together with 95% confidence intervals. “Baseline” corresponds to the estimates reported in the main analysis. “Adding controls” reports estimates from regressions that include task fixed effects, age, gender, employment status, educational attainment, and work experience. “Removing low-quality responses” excludes from the estimation sample the 25 individuals whose responses are identified as low quality. “Removing incomplete education” excludes participants with incomplete postsecondary education. “High education if more than high school” and “High education if complete postsecondary” present results using alternative definitions of the high-education group.

### Figure A.9 (p. 52) — Figure A.9: Self-reported usefulness and comfort of using the AI assistant in the treatment group by education group

Notes: The top figure shows the distribution of perceived usefulness of the AI assistant for participants in the treatment group that used it during the task, for low- and high-education individuals. The bottom figure shows the distribution of self-reported comfort in using the AI assistant, for the same sample.

### Figure B.1 (p. 56) — Figure B.1: Comparison of maximum change in word count between consecutive snapshots during task

Notes: These figures show the distribution in the maximum word count change between consecutive snapshots of participants’ task responses. For each participant, we computed the difference in word count between each consecutive snapshot and recorded the largest change observed. The top figure shows the distribution of the maximum word count change for individuals in the treatment group that used and did not use the AI assistant. The bottom figure shows the same for the individuals in the control group that exited the page during the task and those that did not exit.

### Figure D.1 (p. 62) — Figure D.1: Distribution of the variation in scores across AI-grading iterations

Notes: This figure plots the distribution of the difference between the minimum and maximum score for each response across ten AI-grading iterations.

### Figure D.2 (p. 64) — Figure D.2: Relationship between human-codified scores and AI-obtained scores

Notes: This figure plots the human-coded scores (average across both graders) against the AI-generated task scores for a random sample of 117 responses, along with a 45 degree line. The size of each marker is proportional to the number of observations at that coordinate.

### Figure D.3 (p. 68) — Figure D.3: Own and independently developed AI-assisted scores – Strategy 1

Notes: This figure plots the scores obtained by the independent researcher using Strategy 1 against our own AI-generated task scores, all on a 0–10 scale, along with a 45 degree line. The size of each marker is proportional to the number of observations at that coordinate.

### Figure D.4 (p. 68) — Figure D.4: Own and independently developed AI-assisted scores – Strategy 2

Notes: This figure plots the scores obtained by the independent researcher using Strategy 2 against our own AI-generated task scores, all on a 0–10 scale, along with a 45 degree line. The size of each marker is proportional to the number of observations at that coordinate.

### Figure D.5 (p. 69) — Figure D.5: Own and independently developed AI-assisted scores – Strategy 3

Notes: This figure plots the scores obtained by the independent researcher using Strategy 3 (standardized within task by the mean and standard deviation of the low-education control group) against our own AI-generated task scores (standardized by the mean and standard deviation of the low-education control group), along with a 45 degree line. The size of each marker is proportional to the number of observations at that coordinate.

### Numbers stated in the text

- p. 3 ✓ “In our preregistered online experiment, 1,174 individuals aged 25 to 45 from Argentina were recruited to complete a workplace-relevant task with randomized access to an AI assistant.” — Sample size, age range, and location
- p. 3 ✓ “Measured in standard deviations (SD) relative to the low-education control group, AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” — Increase in task score due to AI
- p. 3 ✓ “In the absence of AI access, high-education individuals outperform low-education individuals by 0.548 SD.” — Baseline performance gap between education groups
- p. 3 ✓ “Importantly, this gap between low- and high-education participants falls to 0.139 SD with AI access, closing 75% of the baseline difference.” — Performance gap with AI access
- p. 4 ✓ “If anything, AI access modestly improves follow-up performance among lower-education participants by about 0.171 SD, while higher-education participants also show a small, non-significant gain.” — Follow-up performance improvement with AI
- p. 4 ✓ “Despite these gains, lower-education treated participants still lag behind their higher-education counterparts in the follow-up by 0.200 SD, indicating that underlying human capital continues to shape unassisted performance.” — Remaining follow-up performance gap
- p. 5 ✓ “In an online experiment with 444 college-educated professionals, Noy and Zhang (2023) find that access to ChatGPT increases output quality by about 0.45 SD and reduces completion time by about 0.83 SD, with larger gains for lower baseline performers.” — Prior literature estimates on ChatGPT impact
- p. 5 ✓ “In a lab-in-the-field experiment with 758 Boston Consulting Group consultants, Dell’Acqua et al. (2026) show that AI access raises productivity and output quality for tasks within the “jagged technological frontier” (e.g., completing 12.2% more tasks and doing so 25.1% faster, with quality gains exceeding 40%), and that improvements are larger for initially lower-performing consultants (about 43% versus 17% for top-half performers).” — Prior literature estimates on AI consulting productivity
- p. 5 ✓ “In a field rollout of an AI assistant to 5,172 customer-support agents, Brynjolfsson et al. (2025) estimate an average 15% increase in issues resolved per hour, driven by gains of roughly 30–34% among novice or lower-skilled agents and small effects for the most experienced agents.” — Prior literature estimates on customer support agents
- p. 5 ✓ “Finally, Cui et al. (Forthcoming) study three field experiments with 4,867 software developers and report that access to an AI coding assistant increases completed tasks by 26% on average, with larger effects among less experienced developers.” — Prior literature estimates on software developer productivity
- p. 6 ✓ “In addition to each panel’s standard participation arrangements, participants could earn up to AR$ 25,000 (approximately US$ 18) in supermarket gift cards based on their performance in the task and some follow-up questions related to the task.” — Experiment compensation structure
- p. 6 ✓ “The experiment was designed to be completed in 20 minutes, with a maximum time limit of one hour.” — Expected completion time limit
- p. 6 ✓ “Participants took 21 minutes on average to complete the experiment.” — Average completion time
- p. 8 ✓ “We obtained a sample of 1,174 individuals, 520 low-education and 654 high-education.” — Sample composition by education level
- p. 9 ✓ “Overall, 94% of treated participants interacted with the virtual assistant during the tutorial, and 77% completed the tutorial module (76% low- and 77% high-education).” — Interaction and completion rates for tutorial module
- p. 10 ✓ “A large fraction (62%) of individuals in the control group expressed interest in this option, with near-identical rates across education groups (61% low education and 63% high education).” — Interest in viewing the AI assistant among control group
- p. 11 ✓ “Of the 1,795 participants who met the eligibility criteria, 1,174 (65%) completed the experiment.” — Completion rate among eligible participants
- p. 11 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373) and are also balanced between treatment and control within each education group (Appendix Figure A.3).” — Completion rate comparison across treatment and control
- p. 12 ✓ “In the low-education group, 64% of participants have only a high school diploma, and the remaining 36% have less than half of a postsecondary degree.” — Breakdown of low-education sample characteristics
- p. 12 ✓ “In the high-education group, 29% of participants completed more than half of a postsecondary degree without finishing it, 63% completed their postsecondary studies, and 8% have a graduate degree.” — Breakdown of high-education sample characteristics
- p. 12 ✓ “Takeup was high, with 84% of treated participants using the virtual assistant during the task (81% low education and 86% high education).” — AI assistant takeup rate among treatment group
- p. 12 ✓ “In the control group, 31% of participants left the page during the task (vs. 19% in the treatment group).” — Rate of leaving the page during the task
- p. 13 ✓ “Using these two methods, we detected potential AI use for 6% of control-group participants based on direct evidence and an additional 7% based on abrupt word-count changes.” — Detection of unauthorized AI use in control group
- p. 13 ✓ “Overall, we estimate that 13% of the control-group participants were noncompliant (11% among low-education and 15% among high-education participants), implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively (Appendix Figure A.5).” — Overall noncompliance estimates in control group
- p. 14 ✓ “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group with respect to that of the high-education group.” — Difference in AI treatment effect across education groups
- p. 16 ✓ “The AI assistance generates a pronounced rightward shift in the score distribution for both education groups, but only about 13% of treated low-education participants and about 21% of treated high-education subjects end up with a score in the top category (9.75 to 10).” — Distribution shift and perfect scores with AI access
- p. 16 ✓ “Among treated participants, high-education individuals still outperform low-education individuals by 0.122 SD in writing and 0.136 SD in content, although we are underpowered to detect these differences (p-values are 0.127 and 0.122, respectively).” — Remaining gap between education groups in subcomponents with AI
- p. 16 ✓ “Among low-education subjects, time falls by 0.961 minutes relative to a control-group average of 10.697 minutes (significant at the 10% level).” — Reduction in task time for low-education participants
- p. 16 ✓ “Among high-education participants, the reduction is larger at 1.514 minutes relative to a control-group average of 10.423 minutes (significant at the 1% level).” — Reduction in task time for high-education participants
- p. 19 ✓ “First, baseline performance on the follow-up questions in the control group is higher among high-education participants, who score 0.300 SD higher than their low-education counterparts (a difference that is statistically significant at the 1% level), consistent with underlying differences in human capital.” — Baseline gap in follow-up questions
- p. 18 ✓ “As shown in Table 1, their follow-up score rises by 0.171 SD (significant at the 5% level).” — Increase in follow-up score for low-education participants
- p. 19 ✓ “In the pooled specification, the task scores of the high-engagement/high-assistance and low-engagement/high-assistance groups are statistically indistinguishable (1.878 and 1.972 SD, respectively; p-value for equality = 0.206).” — Task score comparison among engagement/assistance groups
- p. 20 ✓ “In the pooled specification, the follow-up score for the high-engagement/high-assistance group is 0.732 SD, compared with 0.065 SD for the low-engagement/high-assistance group (p-value of the 21Fordetailsontheconstructionofthisvariable” — Follow-up score comparison among engagement/assistance groups
- p. 20 ✓ “We analyze the recorded conversations with the AI assistant for the 471 treated participants who used the assistant (out of a total of 562 in the combined treatment group) and classify patterns of AI use along three dimensions.” — Number of treated participants analyzed for AI chat logs
- p. 21 ✓ “Overall, our measures of AI use correlate positively with overall task scores, and together explain almost 49% of the variation in overall scores within the group of treated participants who used the AI assistant to complete the task (see Appendix Table A.6 for details).” — Variation in task scores explained by AI use measures
- p. 21 ✓ “The majority of participants explicitly request the assistant to generate the output: around 67% directly ask the AI to draft the response, and only a minor share ask the assistant to extend or edit a user-written draft.” — Proportion requesting AI to explicitly draft response
- p. 21 ✓ “High-education participants provide more detailed instructions aimed at guiding how the assistant thinks through the response, scoring 0.174 SD higher on the index capturing this.” — Difference in prompt detail between education groups
- p. 21 ✓ “High-education participants are slightly more likely to provide content-specific instructions for the AI assistant to generate the output, scoring 0.066 SD higher on an index measuring this.” — Difference in output generation instructions between education groups
- p. 21 ✓ “Most participants rely on AI-generated content in their final output: 64% of final submissions include a full copy-paste of AI-generated text, and 34% partially rely on AI-generated text; only a small minority rely exclusively on self-generated content.” — Proportions of reliance on AI-generated text
- p. 23 ✓ “whereas high-education participants are 9.3 percentage points more likely to only partially incorporate AI-generated content, either by combining it with their own writing (6.5 percentage points more likely), or by paraphrasing AI-generated content (2.8 percentage points more likely” — Differences in incorporation patterns of AI text between education groups
- p. 24 ✓ “The figure also presents the estimated effects after removing from the sample 25 responses classified as very low quality (about 2% of the sample).” — Robustness check removing low-quality responses
- p. 17 ✓ “There were 3,662 entries to the experimental platform, of which 3,002 correspond to unique IP addresses.” — Number of initial experimental platform entries
- p. 17 ✓ “Of these 3,002 unique IP observations, 2,445 entered the experimental platform using a personal computer.” — Number of entries on a personal computer
- p. 17 ✓ “Among those, 1,858 individuals consented to participate, and 1,802 completed the demographic questions.” — Number of individuals consenting and completing demographics
- p. 18 ✓ “Using only direct textual evidence, we identify 6% of control participants as noncompliant.” — Identification of control noncompliance using textual evidence
- p. 20 ✓ “In the control group, high-education participants score 0.503 SD higher in writing and 0.525 SD higher in content (both gaps statistically significant at the 1% level).” — Baseline gaps in writing and content scores
- p. 20 ✓ “Regarding AI assistant-based performance convergence between the groups, the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content, and both differences are statistically significant at the 1% level.” — Difference in AI treatment effects for writing and content
- p. 20 ✓ “The pattern for this coarser and more limited outcome is similar to that for the overall score and its subcomponents: for those without access to the AI assistant, 49.5% of low-education participants and 64.7% of high-education participants correctly detected the root cause of the problem in the task, whereas this proportion increases in treated subjects to 84.1% and 88.1% respectively.” — Root cause detection rates by group
- p. 20 ✓ “Again, low education individuals seem to gain more in their performance from access to the AI assistance: the difference in treatment effects across education groups is -11.2 percentage points, statistically significant at the 5% level.” — Difference in AI treatment effect for root cause detection
- p. 21 ✓ “For the open-ended question, we only find a positive and statistically significant treatment effect among low-education individuals, with a point estimate of 0.237 SD (significant at the 1% level).” — Open-ended question treatment effect for low-education individuals
- p. 25 ✓ “The variation is modest: 83% of responses have less than a 1.5-point-difference (out of a maximum of 10 points) between their minimum and maximum scores across iterations.” — Stability of grading scores across iterations
- p. 25 ✓ “The correlations are consistently high, ranging from 0.981 to 0.986, indicating strong consistency across different grading runs.” — Correlation bounds between grading iterations
- p. 27 ✓ “To assess the reliability of our AI grading approach, we compare the scores obtained in our AI procedure with human-codified scores for a sample of 117 responses (approximately 10% of our sample).” — Sample size for manual grading verification

## c. The estimates mapped to the estimands

### E1 — In T1, Treatment versus Control on Overall score, for Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_Table1 | main | Table 1, panel Low education, col Overall (z-score), row Y_T^L - Y_C^L | Difference in means |  | 0.0 |  |  | 1.242 |  | 1174 | 1.242*** | 1.242 | mean_difference | z-score | 0.088 |  |  | *** |  |  | p. 31 ✓ “Y_T^L - Y_C^L \| 1.242***” | p. 3 ✓ “Measured in standard deviations (SD) relative to the low-education control group, AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” |
| E1_Fig1 | supporting | Figure 1, row Δ (Low education) | Difference in means |  |  |  |  |  |  |  | 1.242 | 1.242 | mean_difference | z-score |  |  |  | <0.01 |  |  | p. 34 ✓ “- Δ (Low education): 1.242” |  |

*Why E1_Table1 is the main estimate:* Reported in the main results table.

### E2 — In T1, Treatment versus Control on Overall score, for High education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_Table1 | main | Table 1, panel High education, col Overall (z-score), row Y_T^H - Y_C^H | Difference in means |  | 0.548 |  |  | 1.382 |  | 1174 | 0.834*** | 0.834 | mean_difference | z-score | 0.084 |  |  | *** |  |  | p. 31 ✓ “Y_T^H - Y_C^H \| 0.834***” | p. 3 ✓ “Measured in standard deviations (SD) relative to the low-education control group, AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” |
| E2_Fig1 | supporting | Figure 1, row Δ (High education) | Difference in means |  |  |  |  |  |  |  | 0.834 | 0.834 | mean_difference | z-score |  |  |  | <0.01 |  |  | p. 34 ✓ “- Δ (High education): 0.834” |  |

*Why E2_Table1 is the main estimate:* Reported in the main results table.

### E3 — In T1, Treatment versus Control on Overall score, for High vs. Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_Table1 | main | Table 1, panel High vs. Low education, col Overall (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.408*** | -0.408 | difference_in_differences | z-score | 0.122 |  |  | *** |  |  | p. 31 ✓ “(Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) \| -0.408***” | p. 14 ✓ “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group with respect to that of the high-education group.” |
| E3_Fig1 | supporting | Figure 1, row High vs. low education (treatment effects) | Difference in differences |  |  |  |  |  |  |  | -0.408 | -0.408 | difference_in_differences | z-score |  |  |  | <0.01 |  |  | p. 48 ✓ “- Low education Treatment effect” |  |

*Why E3_Table1 is the main estimate:* Reported in the main results table.

### E4 — In T1, Treatment versus Control on Writing score, for Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_Table1 | main | Table 1, panel Low education, col Writing (z-score), row Y_T^L - Y_C^L | Difference in means |  | 0.0 |  |  | 1.201 |  | 1174 | 1.201*** | 1.201 | mean_difference | z-score | 0.084 |  |  | *** |  |  | p. 31 ✓ “Y_T^L - Y_C^L \| 1.242*** \| 1.201***” |  |

*Why E4_Table1 is the main estimate:* Reported in the main results table.

### E5 — In T1, Treatment versus Control on Writing score, for High education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_Table1 | main | Table 1, panel High education, col Writing (z-score), row Y_T^H - Y_C^H | Difference in means |  | 0.503 |  |  | 1.323 |  | 1174 | 0.820*** | 0.82 | mean_difference | z-score | 0.078 |  |  | *** |  |  | p. 31 ✓ “Y_T^H - Y_C^H \| 0.834*** \| 0.820***” |  |

*Why E5_Table1 is the main estimate:* Reported in the main results table.

### E6 — In T1, Treatment versus Control on Writing score, for High vs. Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_Table1 | main | Table 1, panel High vs. Low education, col Writing (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.382*** | -0.382 | difference_in_differences | z-score | 0.114 |  |  | *** |  |  | p. 31 ✓ “(Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) \| -0.408*** \| -0.382***” | p. 20 ✓ “Regarding AI assistant-based performance convergence between the groups, the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing” |

*Why E6_Table1 is the main estimate:* Reported in the main results table.

### E7 — In T1, Treatment versus Control on Content score, for Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_Table1 | main | Table 1, panel Low education, col Content (z-score), row Y_T^L - Y_C^L | Difference in means |  | 0.0 |  |  | 1.166 |  | 1174 | 1.166*** | 1.166 | mean_difference | z-score | 0.089 |  |  | *** |  |  | p. 31 ✓ “Y_T^L - Y_C^L \| 1.242*** \| 1.201*** \| 1.166***” |  |

*Why E7_Table1 is the main estimate:* Reported in the main results table.

### E8 — In T1, Treatment versus Control on Content score, for High education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_Table1 | main | Table 1, panel High education, col Content (z-score), row Y_T^H - Y_C^H | Difference in means |  | 0.525 |  |  | 1.302 |  | 1174 | 0.777*** | 0.777 | mean_difference | z-score | 0.085 |  |  | *** |  |  | p. 31 ✓ “Y_T^H - Y_C^H \| 0.834*** \| 0.820*** \| 0.777***” |  |

*Why E8_Table1 is the main estimate:* Reported in the main results table.

### E9 — In T1, Treatment versus Control on Content score, for High vs. Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_Table1 | main | Table 1, panel High vs. Low education, col Content (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.389*** | -0.389 | difference_in_differences | z-score | 0.123 |  |  | *** |  |  | p. 31 ✓ “(Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) \| -0.408*** \| -0.382*** \| -0.389***” | p. 20 ✓ “...and 0.389 SD in content, and both differences are statistically significant at the 1% level.” |

*Why E9_Table1 is the main estimate:* Reported in the main results table.

### E10 — In T1, Treatment versus Control on Detected root cause, for Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_Table1 | main | Table 1, panel Low education, col Detected root cause (0/1), row Y_T^L - Y_C^L | Difference in means |  | 0.495 |  |  | 0.841 |  | 1174 | 0.346*** | 0.346 | mean_difference | probability | 0.036 |  |  | *** |  |  | p. 31 ✓ “Y_T^L - Y_C^L \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346***” |  |

*Why E10_Table1 is the main estimate:* Reported in the main results table.

### E11 — In T1, Treatment versus Control on Detected root cause, for High education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_Table1 | main | Table 1, panel High education, col Detected root cause (0/1), row Y_T^H - Y_C^H | Difference in means |  | 0.647 |  |  | 0.881 |  | 1174 | 0.234*** | 0.234 | mean_difference | probability | 0.031 |  |  | *** |  |  | p. 31 ✓ “Y_T^H - Y_C^H \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234***” |  |

*Why E11_Table1 is the main estimate:* Reported in the main results table.

### E12 — In T1, Treatment versus Control on Detected root cause, for High vs. Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_Table1 | main | Table 1, panel High vs. Low education, col Detected root cause (0/1), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.112** | -0.112 | difference_in_differences | probability | 0.048 |  |  | ** |  |  | p. 31 ✓ “(Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112**” | p. 20 ✓ “the difference in treatment effects across education groups is -11.2 percentage points, statistically significant at the 5% level.” |

*Why E12_Table1 is the main estimate:* Reported in the main results table.

### E13 — In T1, Treatment versus Control on Duration, for Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_Table1 | main | Table 1, panel Low education, col Duration (minutes), row Y_T^L - Y_C^L | Difference in means |  | 10.697 |  |  | 9.736 |  | 1174 | -0.961* | -0.961 | mean_difference | minutes | 0.541 |  |  | * |  |  | p. 31 ✓ “Y_T^L - Y_C^L \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961*” | p. 16 ✓ “Among low-education subjects, time falls by 0.961 minutes relative to a control-group average of 10.697 minutes” |

*Why E13_Table1 is the main estimate:* Reported in the main results table.

### E14 — In T1, Treatment versus Control on Duration, for High education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_Table1 | main | Table 1, panel High education, col Duration (minutes), row Y_T^H - Y_C^H | Difference in means |  | 10.423 |  |  | 8.909 |  | 1174 | -1.514*** | -1.514 | mean_difference | minutes | 0.465 |  |  | *** |  |  | p. 31 ✓ “Y_T^H - Y_C^H \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514***” | p. 16 ✓ “Among high-education participants, the reduction is larger at 1.514 minutes relative to a control-group average of 10.423 minutes (significant at the 1% level).” |

*Why E14_Table1 is the main estimate:* Reported in the main results table.

### E15 — In T1, Treatment versus Control on Duration, for High vs. Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_Table1 | main | Table 1, panel High vs. Low education, col Duration (minutes), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.553 | -0.553 | difference_in_differences | minutes | 0.713 |  |  |  |  |  | p. 31 ✓ “(Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553” |  |

*Why E15_Table1 is the main estimate:* Reported in the main results table.

### E16 — In T1, Treatment versus Control on Overall score, for Low education, at follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_Table1 | main | Table 1, panel Low education, col Follow-up (z-score), row Y_T^L - Y_C^L | Difference in means |  | 0.0 |  |  | 0.171 |  | 1174 | 0.171** | 0.171 | mean_difference | z-score | 0.087 |  |  | ** |  |  | p. 31 ✓ “Y_T^L - Y_C^L \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171**” | p. 18 ✓ “As shown in Table 1, their follow-up score rises by 0.171 SD (significant at the 5% level).” |
| E16_TableA5 | supporting | Table A.5, panel Low education, col Overall (z-score), row Y_T^L - Y_C^L | Difference in means |  | 0.0 |  |  | 0.171 |  | 1174 | 0.171** | 0.171 | mean_difference | z-score | 0.087 |  |  | ** |  |  | p. 42 ✓ “Y_T^L - Y_C^L \| 0.171**” |  |

*Why E16_Table1 is the main estimate:* Reported in the main results table.

### E17 — In T1, Treatment versus Control on Overall score, for High education, at follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_Table1 | main | Table 1, panel High education, col Follow-up (z-score), row Y_T^H - Y_C^H | Difference in means |  | 0.3 |  |  | 0.371 |  | 1174 | 0.071 | 0.071 | mean_difference | z-score | 0.08 |  |  |  |  |  | p. 31 ✓ “Y_T^H - Y_C^H \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071” |  |
| E17_TableA5 | supporting | Table A.5, panel High education, col Overall (z-score), row Y_T^H - Y_C^H | Difference in means |  | 0.3 |  |  | 0.371 |  | 1174 | 0.071 | 0.071 | mean_difference | z-score | 0.08 |  |  |  |  |  | p. 42 ✓ “Y_T^H - Y_C^H \| 0.071” |  |

*Why E17_Table1 is the main estimate:* Reported in the main results table.

### E18 — In T1, Treatment versus Control on Overall score, for High vs. Low education, at follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_Table1 | main | Table 1, panel High vs. Low education, col Follow-up (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.100 | -0.1 | difference_in_differences | z-score | 0.118 |  |  |  |  |  | p. 31 ✓ “(Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100” |  |
| E18_TableA5 | supporting | Table A.5, panel High vs. Low education, col Overall (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.100 | -0.1 | difference_in_differences | z-score | 0.118 |  |  |  |  |  | p. 42 ✓ “(Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) \| -0.100” |  |

*Why E18_Table1 is the main estimate:* Reported in the main results table.

### E19 — In T1, Treatment versus Control on Open-ended score, for Low education, at follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_TableA5 | main | Table A.5, panel Low education, col Open ended (z-score), row Y_T^L - Y_C^L | Difference in means |  | 0.0 |  |  | 0.237 |  | 1174 | 0.237*** | 0.237 | mean_difference | z-score | 0.086 |  |  | *** |  |  | p. 42 ✓ “Y_T^L - Y_C^L \| 0.171** \| 0.237***” | p. 21 ✓ “For the open-ended question, we only find a positive and statistically significant treatment effect among low-education individuals, with a point estimate of 0.237 SD (significant at the 1% level).” |

*Why E19_TableA5 is the main estimate:* Only table for subcomponents of follow-up.

### E20 — In T1, Treatment versus Control on Open-ended score, for High education, at follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_TableA5 | main | Table A.5, panel High education, col Open ended (z-score), row Y_T^H - Y_C^H | Difference in means |  | 0.26 |  |  | 0.378 |  | 1174 | 0.118 | 0.118 | mean_difference | z-score | 0.079 |  |  |  |  |  | p. 42 ✓ “Y_T^H - Y_C^H \| 0.071 \| 0.118” |  |

*Why E20_TableA5 is the main estimate:* Only table for subcomponents of follow-up.

### E21 — In T1, Treatment versus Control on Open-ended score, for High vs. Low education, at follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_TableA5 | main | Table A.5, panel High vs. Low education, col Open ended (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.119 | -0.119 | difference_in_differences | z-score | 0.116 |  |  |  |  |  | p. 42 ✓ “(Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) \| -0.100 \| -0.119” |  |

*Why E21_TableA5 is the main estimate:* Only table for subcomponents of follow-up.

### E22 — In T1, Treatment versus Control on Multiple-choice score, for Low education, at follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_TableA5 | main | Table A.5, panel Low education, col Multiple choice (z-score), row Y_T^L - Y_C^L | Difference in means |  | 0.0 |  |  | -0.078 |  | 1174 | -0.078 | -0.078 | mean_difference | z-score | 0.091 |  |  |  |  |  | p. 42 ✓ “Y_T^L - Y_C^L \| 0.171** \| 0.237*** \| -0.078” |  |

*Why E22_TableA5 is the main estimate:* Only table for subcomponents of follow-up.

### E23 — In T1, Treatment versus Control on Multiple-choice score, for High education, at follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_TableA5 | main | Table A.5, panel High education, col Multiple choice (z-score), row Y_T^H - Y_C^H | Difference in means |  | 0.208 |  |  | 0.133 |  | 1174 | -0.075 | -0.075 | mean_difference | z-score | 0.083 |  |  |  |  |  | p. 42 ✓ “Y_T^H - Y_C^H \| 0.071 \| 0.118 \| -0.075” |  |

*Why E23_TableA5 is the main estimate:* Only table for subcomponents of follow-up.

### E24 — In T1, Treatment versus Control on Multiple-choice score, for High vs. Low education, at follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_TableA5 | main | Table A.5, panel High vs. Low education, col Multiple choice (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) | Difference in differences |  |  |  |  |  |  | 1174 | 0.003 | 0.003 | difference_in_differences | z-score | 0.124 |  |  |  |  |  | p. 42 ✓ “(Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) \| -0.100 \| -0.119 \| 0.003” |  |

*Why E24_TableA5 is the main estimate:* Only table for subcomponents of follow-up.

### E25 — In T1, Treatment versus Control on Experiment completion rate, for Full sample, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_Text | main | text | Difference in means |  | 0.66 |  |  | 0.64 |  | 1795 |  |  | mean_difference | share |  |  | 0.373 |  |  |  | p. 11 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373)” |  |

*Why E25_Text is the main estimate:* Reported only in text.

### E26 — In T1, Treatment versus Control on Experiment completion rate, for Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_FigA3 | main | Figure A.3 | Difference in means |  | 0.66 |  |  | 0.67 |  |  |  |  | mean_difference | share |  |  | 0.925 |  |  |  | p. 45 ✓ “- pv (Low education): 0.925 - Low education Control: 0.66 - Low education Treatment: 0.67” |  |

*Why E26_FigA3 is the main estimate:* Only figure reporting it.

### E27 — In T1, Treatment versus Control on Experiment completion rate, for High education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_FigA3 | main | Figure A.3 | Difference in means |  | 0.66 |  |  | 0.63 |  |  |  |  | mean_difference | share |  |  | 0.221 |  |  |  | p. 45 ✓ “- pv (High education): 0.221 - High education Control: 0.66 - High education Treatment: 0.63” |  |

*Why E27_FigA3 is the main estimate:* Only figure reporting it.

### E28 — In T1, Treatment versus Control on Experiment completion rate, for High vs. Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_FigA3 | main | Figure A.3 | F-test of equality |  |  |  |  |  |  |  |  |  | difference_in_differences | share |  |  | 0.53 |  |  |  | p. 46 ✓ “- F-test of equality of completion rate across groups: p-value: 0.530” |  |

*Why E28_FigA3 is the main estimate:* Only figure reporting it.

### E29 — In T1, Treatment versus Control on AI use, for Low education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_FigA5 | main | Figure A.5 | Difference in means |  | 0.11 |  |  | 0.81 |  |  | 70 | 70.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 47 ✓ “- Low education Control: 0.11 - Low education Treatment: 0.81” | p. 13 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |

*Why E29_FigA5 is the main estimate:* Only exhibit reporting it.

### E30 — In T1, Treatment versus Control on AI use, for High education, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_FigA5 | main | Figure A.5 | Difference in means |  | 0.15 |  |  | 0.86 |  |  | 71 | 71.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 47 ✓ “- High education Control: 0.15 - High education Treatment: 0.86” | p. 13 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |

*Why E30_FigA5 is the main estimate:* Only exhibit reporting it.

### E31 — In T1, Treatment versus Control on Probability of reporting task as very easy or easy, for Full sample, at task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_Text | main | text | Difference in means |  |  |  |  |  |  |  | 7 percentage points | 0.07 | mean_difference | percentage points |  |  |  | 10% |  |  | p. 17 ✓ “treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy” (statistically significant at the 10% level)” |  |

*Why E31_Text is the main estimate:* Only reported in text.

### E32 — In T1, Treatment versus Control on Probability of reporting task as very easy or easy, for High vs. Low education, at task

*No estimate mapped.*

### Estimands without a number

- E32: The text states 'with no differential effect by education' but prints no number for the difference.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | 2025 (p. 6 ✓) |
| period_start_month | 9 |
| period_end_year | 2025 (p. 6 ✓) |
| period_end_month | 11 |
| sample_size | 1174 (p. 7 ✓) |
| preregistered | "yes" (p. 7 ✓) |
| incentivized | "yes" (p. 6 ✓) |
| focus_topic | ["inequality", "productivity"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Business problem-solving task" |
| task_label | "problem_solving_reasoning" (p. 3 ✓) |
| soc_major_group | "11" (p. 45 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✗) |
| sample_population | "low- and high-education individuals aged 25 to 45" (p. 7 ✓) |
| sample_population_type | "general_population" (p. 7 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Argentina"] (p. 3 ✓) |
| n_arm | 612 (p. 38 ✓) |
| arm_description | "Completed the task without access to the AI assistant." (p. 7 ✗) |
| arm_notes | null |
| ai_model | null (p. 7 ✗) |
| ai_role | "none" (p. 7 ✗) |
| is_agentic | null (p. 7 ✗) |
| ai_measure | null (p. 7 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "low- and high-education individuals aged 25 to 45" (p. 7 ✓) |
| sample_population_type | "general_population" (p. 7 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Argentina"] (p. 3 ✓) |
| n_arm | 562 (p. 38 ✓) |
| arm_description | "Completed the task with access to an OpenAI GPT-4.1-based AI assistant embedded in the experiment interface." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s GPT-4.1-based AI assistant" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 68 result row(s) (31 reference-arm rows, 62 marked main). Quotes found: 134/150.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall score | Low education | task | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Overall (z-score), row Y_T^L - Y_C^L |
| T1 | T1 | C | Overall score | Low education | task | main | ✓ |  | 1.242 |  | 1.242*** | 0.088 | *** | Table 1, panel Low education, col Overall (z-score), row Y_T^L - Y_C^L |
| T1 | T1 | C | Overall score | Low education | task | supporting |  |  |  |  | 1.242 |  | <0.01 | Figure 1, row Δ (Low education) |
| T1 | C |  | Overall score | High education | task | reference | ✓ |  | 0.548 |  |  |  |  | Table 1, panel High education, col Overall (z-score), row Y_T^H - Y_C^H |
| T1 | T1 | C | Overall score | High education | task | main | ✓ |  | 1.382 |  | 0.834*** | 0.084 | *** | Table 1, panel High education, col Overall (z-score), row Y_T^H - Y_C^H |
| T1 | T1 | C | Overall score | High education | task | supporting |  |  |  |  | 0.834 |  | <0.01 | Figure 1, row Δ (High education) |
| T1 | C |  | Overall score | High vs. Low education | task | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Overall (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | T1 | C | Overall score | High vs. Low education | task | main | ✓ |  |  |  | -0.408*** | 0.122 | *** | Table 1, panel High vs. Low education, col Overall (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | T1 | C | Overall score | High vs. Low education | task | supporting |  |  |  |  | -0.408 |  | <0.01 | Figure 1, row High vs. low education (treatment effects) |
| T1 | C |  | Writing score | Low education | task | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Writing (z-score), row Y_T^L - Y_C^L |
| T1 | T1 | C | Writing score | Low education | task | main | ✓ |  | 1.201 |  | 1.201*** | 0.084 | *** | Table 1, panel Low education, col Writing (z-score), row Y_T^L - Y_C^L |
| T1 | C |  | Writing score | High education | task | reference | ✓ |  | 0.503 |  |  |  |  | Table 1, panel High education, col Writing (z-score), row Y_T^H - Y_C^H |
| T1 | T1 | C | Writing score | High education | task | main | ✓ |  | 1.323 |  | 0.820*** | 0.078 | *** | Table 1, panel High education, col Writing (z-score), row Y_T^H - Y_C^H |
| T1 | C |  | Writing score | High vs. Low education | task | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Writing (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | T1 | C | Writing score | High vs. Low education | task | main | ✓ |  |  |  | -0.382*** | 0.114 | *** | Table 1, panel High vs. Low education, col Writing (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | C |  | Content score | Low education | task | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Content (z-score), row Y_T^L - Y_C^L |
| T1 | T1 | C | Content score | Low education | task | main | ✓ |  | 1.166 |  | 1.166*** | 0.089 | *** | Table 1, panel Low education, col Content (z-score), row Y_T^L - Y_C^L |
| T1 | C |  | Content score | High education | task | reference | ✓ |  | 0.525 |  |  |  |  | Table 1, panel High education, col Content (z-score), row Y_T^H - Y_C^H |
| T1 | T1 | C | Content score | High education | task | main | ✓ |  | 1.302 |  | 0.777*** | 0.085 | *** | Table 1, panel High education, col Content (z-score), row Y_T^H - Y_C^H |
| T1 | C |  | Content score | High vs. Low education | task | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Content (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | T1 | C | Content score | High vs. Low education | task | main | ✓ |  |  |  | -0.389*** | 0.123 | *** | Table 1, panel High vs. Low education, col Content (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | C |  | Detected root cause | Low education | task | reference | ✓ |  | 0.495 |  |  |  |  | Table 1, panel Low education, col Detected root cause (0/1), row Y_T^L - Y_C^L |
| T1 | T1 | C | Detected root cause | Low education | task | main | ✓ |  | 0.841 |  | 0.346*** | 0.036 | *** | Table 1, panel Low education, col Detected root cause (0/1), row Y_T^L - Y_C^L |
| T1 | C |  | Detected root cause | High education | task | reference | ✓ |  | 0.647 |  |  |  |  | Table 1, panel High education, col Detected root cause (0/1), row Y_T^H - Y_C^H |
| T1 | T1 | C | Detected root cause | High education | task | main | ✓ |  | 0.881 |  | 0.234*** | 0.031 | *** | Table 1, panel High education, col Detected root cause (0/1), row Y_T^H - Y_C^H |
| T1 | C |  | Detected root cause | High vs. Low education | task | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Detected root cause (0/1), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | T1 | C | Detected root cause | High vs. Low education | task | main | ✓ |  |  |  | -0.112** | 0.048 | ** | Table 1, panel High vs. Low education, col Detected root cause (0/1), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | C |  | Duration | Low education | task | reference | ✓ |  | 10.697 |  |  |  |  | Table 1, panel Low education, col Duration (minutes), row Y_T^L - Y_C^L |
| T1 | T1 | C | Duration | Low education | task | main | ✓ |  | 9.736 |  | -0.961* | 0.541 | * | Table 1, panel Low education, col Duration (minutes), row Y_T^L - Y_C^L |
| T1 | C |  | Duration | High education | task | reference | ✓ |  | 10.423 |  |  |  |  | Table 1, panel High education, col Duration (minutes), row Y_T^H - Y_C^H |
| T1 | T1 | C | Duration | High education | task | main | ✓ |  | 8.909 |  | -1.514*** | 0.465 | *** | Table 1, panel High education, col Duration (minutes), row Y_T^H - Y_C^H |
| T1 | C |  | Duration | High vs. Low education | task | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Duration (minutes), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | T1 | C | Duration | High vs. Low education | task | main | ✓ |  |  |  | -0.553 | 0.713 |  | Table 1, panel High vs. Low education, col Duration (minutes), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | C |  | Overall score | Low education | follow-up | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Follow-up (z-score), row Y_T^L - Y_C^L |
| T1 | T1 | C | Overall score | Low education | follow-up | main | ✓ |  | 0.171 |  | 0.171** | 0.087 | ** | Table 1, panel Low education, col Follow-up (z-score), row Y_T^L - Y_C^L |
| T1 | T1 | C | Overall score | Low education | follow-up | supporting |  |  | 0.171 |  | 0.171** | 0.087 | ** | Table A.5, panel Low education, col Overall (z-score), row Y_T^L - Y_C^L |
| T1 | C |  | Overall score | High education | follow-up | reference | ✓ |  | 0.3 |  |  |  |  | Table 1, panel High education, col Follow-up (z-score), row Y_T^H - Y_C^H |
| T1 | T1 | C | Overall score | High education | follow-up | main | ✓ |  | 0.371 |  | 0.071 | 0.08 |  | Table 1, panel High education, col Follow-up (z-score), row Y_T^H - Y_C^H |
| T1 | T1 | C | Overall score | High education | follow-up | supporting |  |  | 0.371 |  | 0.071 | 0.08 |  | Table A.5, panel High education, col Overall (z-score), row Y_T^H - Y_C^H |
| T1 | C |  | Overall score | High vs. Low education | follow-up | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Follow-up (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | T1 | C | Overall score | High vs. Low education | follow-up | main | ✓ |  |  |  | -0.100 | 0.118 |  | Table 1, panel High vs. Low education, col Follow-up (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | T1 | C | Overall score | High vs. Low education | follow-up | supporting |  |  |  |  | -0.100 | 0.118 |  | Table A.5, panel High vs. Low education, col Overall (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | C |  | Open-ended score | Low education | follow-up | reference | ✓ |  | 0.0 |  |  |  |  | Table A.5, panel Low education, col Open ended (z-score), row Y_T^L - Y_C^L |
| T1 | T1 | C | Open-ended score | Low education | follow-up | main | ✓ |  | 0.237 |  | 0.237*** | 0.086 | *** | Table A.5, panel Low education, col Open ended (z-score), row Y_T^L - Y_C^L |
| T1 | C |  | Open-ended score | High education | follow-up | reference | ✓ |  | 0.26 |  |  |  |  | Table A.5, panel High education, col Open ended (z-score), row Y_T^H - Y_C^H |
| T1 | T1 | C | Open-ended score | High education | follow-up | main | ✓ |  | 0.378 |  | 0.118 | 0.079 |  | Table A.5, panel High education, col Open ended (z-score), row Y_T^H - Y_C^H |
| T1 | C |  | Open-ended score | High vs. Low education | follow-up | reference | ✓ |  |  |  |  |  |  | Table A.5, panel High vs. Low education, col Open ended (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | T1 | C | Open-ended score | High vs. Low education | follow-up | main | ✓ |  |  |  | -0.119 | 0.116 |  | Table A.5, panel High vs. Low education, col Open ended (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | C |  | Multiple-choice score | Low education | follow-up | reference | ✓ |  | 0.0 |  |  |  |  | Table A.5, panel Low education, col Multiple choice (z-score), row Y_T^L - Y_C^L |
| T1 | T1 | C | Multiple-choice score | Low education | follow-up | main | ✓ |  | -0.078 |  | -0.078 | 0.091 |  | Table A.5, panel Low education, col Multiple choice (z-score), row Y_T^L - Y_C^L |
| T1 | C |  | Multiple-choice score | High education | follow-up | reference | ✓ |  | 0.208 |  |  |  |  | Table A.5, panel High education, col Multiple choice (z-score), row Y_T^H - Y_C^H |
| T1 | T1 | C | Multiple-choice score | High education | follow-up | main | ✓ |  | 0.133 |  | -0.075 | 0.083 |  | Table A.5, panel High education, col Multiple choice (z-score), row Y_T^H - Y_C^H |
| T1 | C |  | Multiple-choice score | High vs. Low education | follow-up | reference | ✓ |  |  |  |  |  |  | Table A.5, panel High vs. Low education, col Multiple choice (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | T1 | C | Multiple-choice score | High vs. Low education | follow-up | main | ✓ |  |  |  | 0.003 | 0.124 |  | Table A.5, panel High vs. Low education, col Multiple choice (z-score), row (Y_T^H - Y_C^H) - (Y_T^L - Y_C^L) |
| T1 | C |  | Experiment completion rate | Full sample | task | reference | ✓ |  | 0.66 |  |  |  |  | text |
| T1 | T1 | C | Experiment completion rate | Full sample | task | main | ✓ |  | 0.64 |  |  |  | 0.373 | text |
| T1 | C |  | Experiment completion rate | Low education | task | reference | ✓ |  | 0.66 |  |  |  |  | Figure A.3 |
| T1 | T1 | C | Experiment completion rate | Low education | task | main | ✓ |  | 0.67 |  |  |  | 0.925 | Figure A.3 |
| T1 | C |  | Experiment completion rate | High education | task | reference | ✓ |  | 0.66 |  |  |  |  | Figure A.3 |
| T1 | T1 | C | Experiment completion rate | High education | task | main | ✓ |  | 0.63 |  |  |  | 0.221 | Figure A.3 |
| T1 | C |  | Experiment completion rate | High vs. Low education | task | reference | ✓ |  |  |  |  |  |  | Figure A.3 |
| T1 | T1 | C | Experiment completion rate | High vs. Low education | task | main | ✓ |  |  |  |  |  | 0.53 | Figure A.3 |
| T1 | C |  | AI use | Low education | task | reference | ✓ |  | 0.11 |  |  |  |  | Figure A.5 |
| T1 | T1 | C | AI use | Low education | task | main | ✓ |  | 0.81 |  | 70 |  |  | Figure A.5 |
| T1 | C |  | AI use | High education | task | reference | ✓ |  | 0.15 |  |  |  |  | Figure A.5 |
| T1 | T1 | C | AI use | High education | task | main | ✓ |  | 0.86 |  | 71 |  |  | Figure A.5 |
| T1 | C |  | Probability of reporting task as very easy or easy | Full sample | task | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Probability of reporting task as very easy or easy | Full sample | task | main | ✓ |  |  |  | 7 percentage points |  | 10% | text |

### Checks: 37 failing, 100 warnings

- **fail** `tasks[0].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 7): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 7): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 7): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 7): "while those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[6].stats` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[13].stats` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[19].stats` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[25].stats` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[31].stats` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[39].stats` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[46].stats` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[52].stats` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[60].stats` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[66].stats` quote_not_found: quote not found in the PDF text (p. 7): "those in the control group completed the same task without access to the assistant."
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 0.548 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 1.382 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 0.503 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 1.323 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 0.525 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 1.302 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 0.495 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 0.841 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 0.647 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 0.881 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 9.736 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 8.909 does not appear in its quote
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 0.3 does not appear in its quote
- **fail** `tasks[0].results[37].stats:mean` number_not_in_quote: mean = 0.371 does not appear in its quote
- **fail** `tasks[0].results[38].stats:mean` number_not_in_quote: mean = 0.371 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 0.26 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 0.378 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = 0.208 does not appear in its quote
- **fail** `tasks[0].results[51].stats:mean` number_not_in_quote: mean = 0.133 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.084 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.084 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.078 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.114 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.089 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.123 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.048 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.541 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.465 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.713 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.087 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.087 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.118 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.118 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.086 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.079 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.116 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.091 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.083 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.124 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 1795 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[55].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[56].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[57].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[58].finding_type` other_without_term: finding_type is other without a proposed term
- …
