# Split extraction, a trial — Does Generative AI Narrow Education-Based Productivity Gaps? Evidence from a Randomized Experiment (4c7d93af3d88)

Four passes run 2026-11-17 23:41 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 232,386 input and 91,336 output tokens, about $1.56. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Business problem-solving task | Participants receive an email from their boss and must analyze several sources of information to write a reply that diagnoses the problem and proposes a solution. Follow-up non-AI-assisted questions were asked immediately after. | Adults aged 25-45 from Argentina, recruited online | p. 3 ✓ “In our preregistered online experiment, 1,174 individuals aged 25 to 45 from Argentina were recruited to complete a workplace-relevant task with randomized access to an AI assistant.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Completed the task without access to the AI assistant. | Low- and high-education adults aged 25-45 | 612 | p. 37 ✓ “Observations; 612; 562” | p. 8 ✓ “The main difference is that those in the treatment group had accesstoanAIassistanttocompletethetask,whilethoseinthecontrolgroupcompleted 6We preregistered the design of the experiment” |
| T1 | T1 |  |  | Treatment | Had access to a GPT-4.1-based AI assistant through a chat window embedded into the experimental platform. | Low- and high-education adults aged 25-45 | 562 | p. 37 ✓ “Observations; 612; 562” | p. 9 ✓ “Treated participants interacted with an OpenAI’s GPT-4.1-based AI assistant through a chat window embedded into the experimental platform, and all exchanges were recorded for subsequent analysis.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Overall task score | z-score | up | performance | rating | productivity_quality | output | graded by AI models against a rubric on a 0 to 10 scale and standardized | p. 10 ✓ “The main performance measure is an overall score, calculated as a weighted average of the two components (two thirds content, one third writing).” |
| O2 | Writing score | z-score | up | performance | rating | productivity_quality | output | graded by AI models against a rubric on a 0 to 10 scale and standardized | p. 10 ✓ “For writing, we preregistered a 10-point scale divided into spelling and grammar (2 points), clarity (3 points), organization (4 points), and tone (1 point).” |
| O3 | Content score | z-score | up | performance | rating | productivity_quality | output | graded by AI models against a rubric and standardized | p. 10 ✓ “For content, our preregistration indicates that participants receive up to 6 points for diagnosing the problem... and 4 points for proposing a solution” |
| O4 | Detected root cause | 0/1 | up | performance | pass_rate | productivity_quality | output | graded by AI models on whether the response correctly addresses the root cause | p. 10 ✓ “...and construct an indicator variable for whether the participant correctly identified the root cause of the problem.” |
| O5 | Task completion time | minutes | down | performance | duration | productivity_time | worker | time measured by the experimental platform | p. 11 ✓ “We also examine effects on task completion time, which is measured in minutes and top-coded at 20.” |
| O6 | Perceived task difficulty | percentage | down | subjective |  | secondary_outcome | worker | self-reported likelihood of finding the task very easy or easy | p. 11 ✓ “Finally, we preregistered as a secondary outcome participants’ perceived difficulty of the task, measured by means of a five-point Likert scale question.” |
| O7 | Experiment completion rate | share | up | behaviour |  | employment_hiring | worker | measured by tracking who finished the experiment modules | p. 12 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373) and are also balanced between treatment and control within each education group” |
| O8 | Share that used AI in task | share | up | behaviour |  | adoption_usage | worker | tracked interactions with assistant for treated, and inferred external AI use via snapshot changes and direct evidence for control | p. 14 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |
| O9 | Left the experimental page during the task | share | down | behaviour |  | other | worker | the platform recorded whether participants navigated away from the page | p. 13 ✓ “In the control group, 31% of participants left the page during the task (vs. 19% in the treatment group).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Low education |  | ai_vs_no_ai |  | Table 1, Figure 1, Figure 2, Figure A.6, Figure A.7, Figure A.8 | In Business problem-solving task, Treatment versus Control on Overall task score, for Low education | p. 3 ✓ “Measured in standard deviations (SD) relative to the low-education control group, AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals” |
| E2 | T1 | T1 vs C | O1 | High education |  | ai_vs_no_ai |  | Table 1, Figure 1, Figure 2, Figure A.6, Figure A.7, Figure A.8 | In Business problem-solving task, Treatment versus Control on Overall task score, for High education | p. 3 ✓ “...and by 0.834 SD for high-education individuals.” |
| E3 | T1 | T1 vs C | O1 | High vs. Low education |  | interaction |  | Table 1, Figure 1, Figure A.6, Figure A.7, Figure A.8 | In Business problem-solving task, Treatment versus Control on Overall task score, for High vs. Low education | p. 15 ✓ “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group with respect to that of the high-education group.” |
| E4 | T1 | T1 vs C | O2 | Low education |  | ai_vs_no_ai |  | Table 1 | In Business problem-solving task, Treatment versus Control on Writing score, for Low education | p. 17 ✓ “The two main components of the overall score are content and writing. As shown in the respective columns in Table 1, high-education participants in the control group perform significantly better” |
| E5 | T1 | T1 vs C | O2 | High education |  | ai_vs_no_ai |  | Table 1 | In Business problem-solving task, Treatment versus Control on Writing score, for High education | p. 17 ✓ “The two main components of the overall score are content and writing. As shown in the respective columns in Table 1, high-education participants in the control group perform significantly better” |
| E6 | T1 | T1 vs C | O2 | High vs. Low education |  | interaction |  | Table 1 | In Business problem-solving task, Treatment versus Control on Writing score, for High vs. Low education | p. 21 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content, and both differences are statistically significant” |
| E7 | T1 | T1 vs C | O3 | Low education |  | ai_vs_no_ai |  | Table 1 | In Business problem-solving task, Treatment versus Control on Content score, for Low education | p. 17 ✓ “The two main components of the overall score are content and writing. As shown in the respective columns in Table 1, high-education participants in the control group perform significantly better” |
| E8 | T1 | T1 vs C | O3 | High education |  | ai_vs_no_ai |  | Table 1 | In Business problem-solving task, Treatment versus Control on Content score, for High education | p. 17 ✓ “The two main components of the overall score are content and writing. As shown in the respective columns in Table 1, high-education participants in the control group perform significantly better” |
| E9 | T1 | T1 vs C | O3 | High vs. Low education |  | interaction |  | Table 1 | In Business problem-solving task, Treatment versus Control on Content score, for High vs. Low education | p. 21 ✓ “the treatment effect for low-education participants exceeds that for high-education participants by 0.382 SD in writing and 0.389 SD in content, and both differences are statistically significant” |
| E10 | T1 | T1 vs C | O4 | Low education |  | ai_vs_no_ai |  | Table 1 | In Business problem-solving task, Treatment versus Control on Detected root cause, for Low education | p. 17 ✓ “Access to the AI assistant substantially raises the probability of correctly identifying the root cause for both education groups, with larger gains for low-education participants” |
| E11 | T1 | T1 vs C | O4 | High education |  | ai_vs_no_ai |  | Table 1 | In Business problem-solving task, Treatment versus Control on Detected root cause, for High education | p. 17 ✓ “Access to the AI assistant substantially raises the probability of correctly identifying the root cause for both education groups, with larger gains for low-education participants” |
| E12 | T1 | T1 vs C | O4 | High vs. Low education |  | interaction |  | Table 1 | In Business problem-solving task, Treatment versus Control on Detected root cause, for High vs. Low education | p. 21 ✓ “the difference in treatment effects across education groups is -11.2 percentage points, statistically significant at the 5% level.” |
| E13 | T1 | T1 vs C | O5 | Low education |  | ai_vs_no_ai |  | Table 1 | In Business problem-solving task, Treatment versus Control on Task completion time, for Low education | p. 17 ✓ “Among low-education subjects, time falls by 0.961 minutes relative to a control-group average of 10.697 minutes (significant at the 10% level).” |
| E14 | T1 | T1 vs C | O5 | High education |  | ai_vs_no_ai |  | Table 1 | In Business problem-solving task, Treatment versus Control on Task completion time, for High education | p. 17 ✓ “Among high-education participants, the reduction is larger at 1.514 minutes relative to a control-group average of 10.423 minutes” |
| E15 | T1 | T1 vs C | O5 | High vs. Low education |  | interaction |  | Table 1 | In Business problem-solving task, Treatment versus Control on Task completion time, for High vs. Low education | p. 18 ✓ “the difference in treatment effects across groups is not statistically significant” |
| E16 | T1 | T1 vs C | O6 | Low education |  | ai_vs_no_ai |  | Figure A.1 | In Business problem-solving task, Treatment versus Control on Perceived task difficulty, for Low education | p. 18 ✓ “treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy” (statistically significant at the 10% level)” |
| E17 | T1 | T1 vs C | O6 | High education |  | ai_vs_no_ai |  | Figure A.1 | In Business problem-solving task, Treatment versus Control on Perceived task difficulty, for High education | p. 18 ✓ “treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy” (statistically significant at the 10% level)” |
| E18 | T1 | T1 vs C | O6 | High vs. Low education |  | interaction |  |  | In Business problem-solving task, Treatment versus Control on Perceived task difficulty, for High vs. Low education | p. 18 ✓ “treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy” (statistically significant at the 10% level), with no differential effect by education.” |
| E19 | T1 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  |  | In Business problem-solving task, Treatment versus Control on Experiment completion rate, for Full sample | p. 12 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373)” |
| E20 | T1 | T1 vs C | O7 | Low education |  | ai_vs_no_ai |  | Figure A.3 | In Business problem-solving task, Treatment versus Control on Experiment completion rate, for Low education | p. 12 ✓ “In the low-education group, the difference in completion rates between treatment and control is 0.321 percentage points; in the high-education group it is 3.681 percentage points.” |
| E21 | T1 | T1 vs C | O7 | High education |  | ai_vs_no_ai |  | Figure A.3 | In Business problem-solving task, Treatment versus Control on Experiment completion rate, for High education | p. 12 ✓ “In the low-education group, the difference in completion rates between treatment and control is 0.321 percentage points; in the high-education group it is 3.681 percentage points.” |
| E22 | T1 | T1 vs C | O7 | High vs. Low education |  | interaction |  | Figure A.3 | In Business problem-solving task, Treatment versus Control on Experiment completion rate, for High vs. Low education | p. 12 ✓ “We also cannot reject equality of completion rates across all four treatment-by-education cells (p-value=0.531).” |
| E23 | T1 | T1 vs C | O8 | Low education |  | ai_vs_no_ai |  | Figure A.5 | In Business problem-solving task, Treatment versus Control on Share that used AI in task, for Low education | p. 14 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively (Appendix Figure A.5).” |
| E24 | T1 | T1 vs C | O8 | High education |  | ai_vs_no_ai |  | Figure A.5 | In Business problem-solving task, Treatment versus Control on Share that used AI in task, for High education | p. 14 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively (Appendix Figure A.5).” |
| E25 | T1 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  |  | In Business problem-solving task, Treatment versus Control on Left the experimental page during the task, for Full sample | p. 13 ✓ “In the control group, 31% of participants left the page during the task (vs. 19% in the treatment group).” |

## b. The exhibits as printed

### Table 1 (p. 31) — Table 1: Main results

Cells found on the page: 60/60 (table_cells).

**Panel Low education**

**Low education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| Y^C_L | 0.000 | 0.000 | 0.000 | 0.495*** | 10.697*** | 0.000 |
| Y^C_L (SE) | (0.060) | (0.060) | (0.060) | (0.029) | (0.367) | (0.060) |
| Y^T_L | 1.242*** | 1.201*** | 1.166*** | 0.841*** | 9.736*** | 0.171*** |
| Y^T_L (SE) | (0.065) | (0.059) | (0.066) | (0.022) | (0.397) | (0.063) |
| Y^T_L - Y^C_L | 1.242*** | 1.201*** | 1.166*** | 0.346*** | -0.961* | 0.171** |
| Y^T_L - Y^C_L (SE) | (0.088) | (0.084) | (0.089) | (0.036) | (0.541) | (0.087) |

**Panel High education**

**High education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| Y^C_H | 0.548*** | 0.503*** | 0.525*** | 0.647*** | 10.423*** | 0.300*** |
| Y^C_H (SE) | (0.061) | (0.056) | (0.062) | (0.025) | (0.319) | (0.058) |
| Y^T_H | 1.382*** | 1.323*** | 1.302*** | 0.881*** | 8.909*** | 0.371*** |
| Y^T_H (SE) | (0.059) | (0.054) | (0.059) | (0.018) | (0.339) | (0.056) |
| Y^T_H - Y^C_H | 0.834*** | 0.820*** | 0.777*** | 0.234*** | -1.514*** | 0.071 |
| Y^T_H - Y^C_H (SE) | (0.084) | (0.078) | (0.085) | (0.031) | (0.465) | (0.080) |

**Panel High vs. Low education**

**High vs. Low education**
|  | Overall (z-score) | Writing (z-score) | Content (z-score) | Detected root cause (0/1) | Duration (minutes) | Follow-up (z-score) |
|---|---|---|---|---|---|---|
| Y^C_H - Y^C_L | 0.548*** | 0.503*** | 0.525*** | 0.152*** | -0.274 | 0.300*** |
| Y^C_H - Y^C_L (SE) | (0.086) | (0.082) | (0.086) | (0.038) | (0.486) | (0.083) |
| Y^T_H - Y^T_L | 0.139 | 0.122 | 0.136 | 0.040 | -0.827 | 0.200** |
| Y^T_H - Y^T_L (SE) | (0.087) | (0.080) | (0.088) | (0.028) | (0.522) | (0.084) |
| (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) | -0.408*** | -0.382*** | -0.389*** | -0.112** | -0.553 | -0.100 |
| (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) (SE) | (0.122) | (0.114) | (0.123) | (0.048) | (0.713) | (0.118) |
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

|  | Low education | High education | Difference |
|---|---|---|---|
| Number and length of messages sent |  |  |  |
| Number of messages sent to AI assistant | 2.813 | 2.971 | 0.158 |
| Total characters sent to AI assistant | 794.172 | 847.396 | 53.224 |
| Assistance with working through the task |  |  |  |
| Share of task components with any AI assistance | 0.608 | 0.615 | 0.007 |
| Detailed instructions for thinking through task (std. index) | -0.000 | 0.174 | 0.174* |
| Assistance with generating the output |  |  |  |
| Explicitly requested AI to draft answer | 0.702 | 0.652 | -0.050 |
| Requested AI to extend or complete user output | 0.020 | 0.040 | 0.020 |
| Requested AI to edit user output | 0.035 | 0.022 | -0.013 |
| No explicit request for AI assistance for output generation | 0.242 | 0.286 | 0.043 |
| Detailed instructions for drafting response (std. index) | -0.000 | 0.066 | 0.066 |
| Use of AI output |  |  |  |
| Final output full copy/paste of AI content | 0.702 | 0.601 | -0.101** |
| Final output partial copy/paste of AI content | 0.242 | 0.308 | 0.065 |
| Final output paraphrases AI content | 0.045 | 0.073 | 0.028 |
| Final output does not rely on AI content | 0.010 | 0.018 | 0.008 |
| Workflow/orchestration of the conversation |  |  |  |
| High initial specificity | 0.288 | 0.355 | 0.067 |
| Iterative engagement | 0.465 | 0.473 | 0.008 |
| Structured workflow | 0.141 | 0.216 | 0.075** |
| Observations |  |  |  |

*Notes:* Notes: This table reports mean values of different measures of AI use for participants with low (column 1) and high education (column 2), all of whom used the AI assistant to complete the task. Column 3 reports the difference between both groups. All variables are constructed from detailed logs of interactions with the AI assistant during the task. Measures of assistance with thinking through the response capture the share of task components (diagnostic questions and solution) for which participants requested AI help. The index for detailed instructions for thinking through the task captures the degree to which participants requested disciplined, evidence-based reasoning from the assistant, and provided relevant contextual information. Measures of assistance with generating the output classify the type of drafting assistance requested (generate, extend, or edit); each category is coded as a binary indicator. The index on detailed instructions for drafting the response captures the extent to which participants guided the writing process through stylistic and content-specific constraints. Use of AI-generated output classifies final submissions according to whether they incorporate AI-generated text through full copy-paste, partial copy-paste, paraphrasing, or no direct use; these categories are also coded as indicator variables. Workflow measures capture three dimensions of conversation orchestration using indicator variables that measure whether the first message provides sufficient context and direction (initial specificity), whether participants actively refine the interaction beyond a single exchange (iterative engagement), and whether they deliberately distribute their request across multiple substantive turns (structured workflow). All indices are standardized relative to the low-education group. See Appendix E for further details on the classification methodology. * significant at 10%; ** significant at 5%; *** significant at 1%.

### Table A.1 (p. 37) — Table A.1: Balance between treatment and control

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

### Table A.2 (p. 38) — Table A.2: Comparison of participants that finished and did not finish the experiment

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Low education**

**Panel A: Low education**
|  | No | Yes | Difference | P-value (diff.) |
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
|  | No | Yes | Difference | P-value (diff.) |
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

### Table A.3 (p. 39) — Table A.3: Balance between treatment and control by education level – sample that finished experiment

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

### Table A.4 (p. 40) — Table A.4: Descriptive statistics by education group

Cells found on the page: 28/28 (table_cells).

|  | Low education | High education |
|---|---|---|
| Demographics |  |  |
| Age | 34.852 | 35.187 |
| Female | 0.494 | 0.498 |
| Male | 0.502 | 0.494 |
| Another gender | 0.004 | 0.008 |
| Educational attainment |  |  |
| High school | 0.640 | 0.000 |
| Less than half postsecondary | 0.360 | 0.000 |
| More than half postsecondary | 0.000 | 0.287 |
| Complete postsecondary | 0.000 | 0.633 |
| Graduate degree | 0.000 | 0.080 |
| Labor market characteristics |  |  |
| Self employed or employer | 0.150 | 0.136 |
| Employee | 0.633 | 0.754 |
| Not employed | 0.217 | 0.110 |
| Years of work experience | 10.310 | 11.596 |
| Observations | 520 | 654 |

*Notes:* Notes: This table shows the average characteristics of the low- and high-education participants.

### Table A.5 (p. 41) — Table A.5: Effect on follow-up scores

Cells found on the page: 57/57 (table_cells).

**Panel Low education**

**Low education**
|  | Overall (z-score) | Open ended (z-score) | Multiple choice (z-score) |
|---|---|---|---|
| Y^C_L | 0.000 | 0.000 | 0.000 |
| Y^C_L (SE) | (0.060) | (0.060) | (0.060) |
| Y^T_L | 0.171*** | 0.237*** | -0.078 |
| Y^T_L (SE) | (0.063) | (0.061) | (0.069) |
| Y^T_L - Y^C_L | 0.171** | 0.237*** | -0.078 |
| Y^T_L - Y^C_L (SE) | (0.087) | (0.086) | (0.091) |

**Panel High education**

**High education**
|  | Overall (z-score) | Open ended (z-score) | Multiple choice (z-score) |
|---|---|---|---|
| Y^C_H | 0.300*** | 0.260*** | 0.208*** |
| Y^C_H (SE) | (0.058) | (0.057) | (0.057) |
| Y^T_H | 0.371*** | 0.378*** | 0.133** |
| Y^T_H (SE) | (0.056) | (0.055) | (0.060) |
| Y^T_H - Y^C_H | 0.071 | 0.118 | -0.075 |
| Y^T_H - Y^C_H (SE) | (0.080) | (0.079) | (0.083) |

**Panel High vs. Low education**

**High vs. Low education**
|  | Overall (z-score) | Open ended (z-score) | Multiple choice (z-score) |
|---|---|---|---|
| Y^C_H - Y^C_L | 0.300*** | 0.260*** | 0.208** |
| Y^C_H - Y^C_L (SE) | (0.083) | (0.083) | (0.083) |
| Y^T_H - Y^T_L | 0.200** | 0.141* | 0.211** |
| Y^T_H - Y^T_L (SE) | (0.084) | (0.082) | (0.091) |
| (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) | -0.100 | -0.119 | 0.003 |
| (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) (SE) | (0.118) | (0.116) | (0.124) |
| Observations | 1174 | 1174 | 1174 |

*Notes:* Note: This table reports the results of estimations where the dependent variable is the score in the follow-up questions, standardized relative to the low-education control group: overall follow-up score (column 1), average across ten grading iterations of the open-ended question score (column 2), and multiple-choice score (column 3). The top and central panels show the mean of the control group and the difference between the treatment and control group for the low- and high-education groups, respectively. The bottom panel shows the difference between control and treatment means for the high- and low-education groups, as well as the difference between the treatment effects of both education groups. * significant at 10%; ** significant at 5%; *** significant at 1%.

### Table A.6 (p. 42) — Table A.6: Overall task score and AI use

Cells found on the page: 37/37 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| Thinking through response |  |  |  |  |  |  |
| Share of task components with any AI assistance | 1.495*** |  |  |  |  |  |
| Share of task components with any AI assistance (SE) | (0.089) |  |  |  |  |  |
| Detailed instructions for thinking through task (std. index) |  | 0.250*** |  |  |  |  |
| Detailed instructions for thinking through task (std. index) (SE) |  | (0.039) |  |  |  |  |
| Generating the output |  |  |  |  |  |  |
| Explicitly requested AI to draft answer |  |  | 0.569*** |  |  |  |
| Explicitly requested AI to draft answer (SE) |  |  | (0.095) |  |  |  |
| Requested AI to extend or complete user output |  |  | 0.328 |  |  |  |
| Requested AI to extend or complete user output (SE) |  |  | (0.242) |  |  |  |
| Requested AI to edit user output |  |  | 0.586** |  |  |  |
| Requested AI to edit user output (SE) |  |  | (0.246) |  |  |  |
| Detailed instructions for drafting response (std. index) |  |  |  | 0.173*** |  |  |
| Detailed instructions for drafting response (std. index) (SE) |  |  |  | (0.029) |  |  |
| Use of AI output |  |  |  |  |  |  |
| Final output full copy/paste of AI content |  |  |  |  | 1.672*** |  |
| Final output full copy/paste of AI content (SE) |  |  |  |  | (0.577) |  |
| Final output partial copy/paste of AI content |  |  |  |  | 1.560*** |  |
| Final output partial copy/paste of AI content (SE) |  |  |  |  | (0.579) |  |
| Final output paraphrases AI content |  |  |  |  | 0.923 |  |
| Final output paraphrases AI content (SE) |  |  |  |  | (0.591) |  |
| Workflow and orchestration of conversation |  |  |  |  |  |  |
| High initial specificity |  |  |  |  |  | 0.577*** |
| High initial specificity (SE) |  |  |  |  |  | (0.078) |
| Iterative engagement |  |  |  |  |  | 0.289*** |
| Iterative engagement (SE) |  |  |  |  |  | (0.080) |
| Structured workflow |  |  |  |  |  | 0.311*** |
| Structured workflow (SE) |  |  |  |  |  | (0.095) |
| Observations | 471 | 471 | 471 | 471 | 471 | 471 |
| R2 | 0.422 | 0.105 | 0.082 | 0.043 | 0.090 | 0.151 |

*Notes:* Notes: This table reports the result of several regressions where the dependent variable is the average score on the task (average across 10 grading iterations), standardized relative to the low-education control group. The sample is composed of treatment group participants who interacted with the AI assistant. All regressors are constructed from detailed logs of interactions with the AI assistant during the task. Measures of assistance with thinking through the response capture the share of task components (diagnostic questions and solution) for which participants requested AI help, as well as an index capture the degree to which participants requested disciplined, evidence-based reasoning from the assistant, and provided relevant contextual information. Measures of assistance with generating the output classify the way in which the participant requested type of drafting assistance requested (generate, extend, or edit), with no explicit assistance for drafting as the omitted category. The index measuring detailed instructions for drafting response captures the extent to which participants guided the writing process through stylistic and content-specific constraints. Use of AI-generated output are binary indicators of whether the final response incorporates AI-generated text through full copy-paste, partial copy-paste, or paraphrasing (with no direct use as the omitted category). The workflow measures are indicator variables that capture three dimensions of conversation orchestration: whether the first message provides sufficient context and direction (initial specificity), whether participants actively refine the interaction beyond a single exchange (iterative engagement), and whether they deliberately distribute their request across multiple substantive turns (structured workflow). All indices are standardized relative to the low-education group. See Appendix E for further details on the classification methodology. * significant at 10%; ** significant at 5%; *** significant at 1%.

### Table B.1 (p. 53) — Table B.1: Sample Sizes

Cells found on the page: 13/13 (table_cells).

| Stage | N |
|---|---|
| Recruitment and advancement throughout the experiment |  |
| Individuals invited to participate | 74,449 |
| Entered the experimental platform | 3,002 |
| Entered using a computer | 2,445 |
| Consented to participate | 1,858 |
| Completed demographic questions | 1,802 |
| Finished the experiment | 1,188 |
| Exclusions |  |
| Excluding 1 copied response | 1,187 |
| Excluding 3 submissions when the AI assistant was not functional | 1,184 |
| Excluding 10 unintelligible submissions | 1,174 |
| Final sample | 1,174 |

### Table D.1 (p. 62) — Table D.1: Correlation of scores between AI-grading iterations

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
| Low education | Δ=1.242 pv<0.01 |
| High education | Δ=0.834 pv<0.01 |
| High vs low education (control) | Δ=0.548 (pv<0.01) |
| High vs. low education (treatment) | Δ=0.139 (pv=0.110) |
| Treatment effects (in SD) | Δ=-0.408 pv<0.01 |

Numbers found on the page: 5/5.

### Figure 2 (p. 35) — Figure 2: Distribution of overall task score by treatment and education group

Notes: The top figures show the distribution of overall task score (on a 0 to 10 scale, prior to standardizing) by treatment group for the sample of low-education (left) and high-education individuals (right). The bottom figures show the analogous distribution by education group for the sample of control group (left) and treatment group individuals (right).

### Figure A.1 (p. 43) — Figure A.1: Perceived task difficulty by treatment and education group

Notes: The top figures show the distribution of the perceived difficulty of the task by treatment group for the sample of low-education (left) and high-education individuals (right). The bottom figures show the analogous distribution by education group for the sample of control group (left) and treatment group individuals (right).

### Figure A.2 (p. 44) — Figure A.2: Familiarity with the task in the control group by education level

Notes: This figure shows the distribution of participants’ familiarity with the task by education level for the sample of individuals in the control group.

### Figure A.3 (p. 45) — Figure A.3: Experiment completion rate by education and treatment group

Notes: This figure shows the share of participants that finished the experiment, for each education and treatment group, along with the 95% confidence intervals. Above each education group, we report the p-value for the difference between the treatment and control groups within that education category.

| label | value |
|---|---|
| Low education pv | pv=0.925 |
| High education pv | pv=0.221 |
| F-test of equality of completion rate across groups | p-value=0.530 |

Numbers found on the page: 3/3.

### Figure A.4 (p. 46) — Figure A.4: Frequency of previous AI use in the control group by education level

Notes: This figure plots the frequency of prior AI use for low- and high-education participants in the control group.

### Figure A.5 (p. 47) — Figure A.5: AI use by education and treatment group

Notes: This figure shows the share of participants that used AI to complete the experimental task, for each education and treatment group. In the treatment group, a respondent is considered to have used AI if they had at least one interaction with the virtual assistant. In the control group, we assume a respondent used AI if they exited the page during the task and there is direct evidence of AI use in their final responses or snapshots of their response, or if they exhibited a maximum word count between consecutive snapshots of their task response larger than 75 words (the 25th percentile among treated AI users).

| label | value |
|---|---|
| Low education Control | 0.11 |
| Low education Treatment | 0.81 |
| High education Control | 0.15 |
| High education Treatment | 0.86 |

Numbers found on the page: 4/4.

### Figure A.6 (p. 48) — Figure A.6: Treatment effects by education group – Sensitivity of results to grading iterations

Notes: This figure plots treatment effects on the overall task score (standardized relative to the low-education control group) for low-education participants, high-education participants, and the difference between these effects, estimated separately using each individual grading iteration as the final score. Point estimates are shown with 95% confidence intervals. The first set of estimates corresponds to the average of ten independent grading iterations used in the main analysis. The remaining sets report results for each individual iteration.

### Figure A.7 (p. 49) — Figure A.7: Treatment effects by education group – Robustness to alternative grading procedures

Notes: This figure summarizes a series of robustness checks for the estimated treatment effects on the overall task score (standardized relative to the low-education control group). The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects, together with 95% confidence intervals. “Baseline” corresponds to the estimates reported in the main analysis. “Haiku 4.5” and “Flash 3.0” report estimates obtained by grading all responses in a single run using Anthropic’s Haiku 4.5 and Google’s Gemini-Flash 3.0 models, respectively. “Independent grading” reports the estimates using the three AI-assisted grading strategies developed by an independent researcher not involved in the project.

### Figure A.8 (p. 50) — Figure A.8: Treatment effects by education group – Additional robustness checks

Notes: This figure summarizes a series of robustness checks for the estimated treatment effects on the overall task score (standardized relative to the low-education control group). The figure reports the estimated treatment effects for low-education participants, high-education participants, and the difference between these effects, together with 95% confidence intervals. “Baseline” corresponds to the estimates reported in the main analysis. “Adding controls” reports estimates from regressions that include task fixed effects, age, gender, employment status, educational attainment, and work experience. “Removing low-quality responses” excludes from the estimation sample the 25 individuals whose responses are identified as low quality. “Removing incomplete education” excludes participants with incomplete postsecondary education. “High education if more than high school” and “High education if complete postsecondary” present results using alternative definitions of the high-education group.

### Figure A.9 (p. 51) — Figure A.9: Self-reported usefulness and comfort of using the AI assistant in the treatment group by education group

Notes: The top figure shows the distribution of perceived usefulness of the AI assistant for participants in the treatment group that used it during the task, for low- and high-education individuals. The bottom figure shows the distribution of self-reported comfort in using the AI assistant, for the same sample.

### Figure B.1 (p. 55) — Figure B.1: Comparison of maximum change in word count between consecutive snapshots during task

Notes: These figures show the distribution in the maximum word count change between consecutive snapshots of participants’ task responses. For each participant, we computed the difference in word count between each consecutive snapshot and recorded the largest change observed. The top figure shows the distribution of the maximum word count change for individuals in the treatment group that used and did not use the AI assistant. The bottom figure shows the same for the individuals in the control group that exited the page during the task and those that did not exit.

### Figure D.1 (p. 61) — Figure D.1: Distribution of the variation in scores across AI-grading iterations

Notes: This figure plots the distribution of the difference between the minimum and maximum score for each response across ten AI-grading iterations.

### Figure D.2 (p. 63) — Figure D.2: Relationship between human-codified scores and AI-obtained scores

Notes: This figure plots the human-coded scores (average across both graders) against the AI-generated task scores for a random sample of 117 responses, along with a 45 degree line. The size of each marker is proportional to the number of observations at that coordinate.

### Figure D.3 (p. 67) — Figure D.3: Own and independently developed AI-assisted scores – Strategy 1

Notes: This figure plots the scores obtained by the independent researcher using Strategy 1 against our own AI-generated task scores, all on a 0–10 scale, along with a 45 degree line. The size of each marker is proportional to the number of observations at that coordinate.

### Figure D.4 (p. 67) — Figure D.4: Own and independently developed AI-assisted scores – Strategy 2

Notes: This figure plots the scores obtained by the independent researcher using Strategy 2 against our own AI-generated task scores, all on a 0–10 scale, along with a 45 degree line. The size of each marker is proportional to the number of observations at that coordinate.

### Figure D.5 (p. 68) — Figure D.5: Own and independently developed AI-assisted scores – Strategy 3

Notes: This figure plots the scores obtained by the independent researcher using Strategy 3 (standardized within task by the mean and standard deviation of the low-education control group) against our own AI-generated task scores (standardized by the mean and standard deviation of the low-education control group), along with a 45 degree line. The size of each marker is proportional to the number of observations at that coordinate.

### Numbers stated in the text

- p. 3 ✓ “In our preregistered online experiment, 1,174 individuals aged 25 to 45 from Argentina were recruited to complete a workplace-relevant task with randomized access to an AI assistant.” — Sample size and demographics.
- p. 3 ✓ “Measured in standard deviations (SD) relative to the low-education control group, AI access increases the overall task score (our main outcome of interest) by 1.242 SD for low-education individuals and by 0.834 SD for high-education individuals.” — Increase in task score due to AI access.
- p. 3 ✓ “In the absence of AI access, high-education individuals outperform low-education individuals by 0.548 SD.” — Baseline performance gap between education groups.
- p. 3 ✓ “Importantly, this gap between low- and high-education participants falls to 0.139 SD with AI access, closing 75% of the baseline difference.” — Performance gap with AI access.
- p. 4 ✓ “If anything, AI access modestly improves follow-up performance among lower-education participants by about 0.171 SD, while higher-education participants also show a small, non-significant gain.” — Effect of AI access on follow-up performance.
- p. 4 ✓ “Despite these gains, lower-education treated participants still lag behind their higher-education counterparts in the follow-up by 0.200 SD, indicating that underlying human capital continues to shape unassisted performance.” — Remaining follow-up performance gap between education groups.
- p. 5 ✓ “In an online experiment with 444 college-educated professionals, Noy and Zhang (2023) find that access to ChatGPT increases output quality by about 0.45 SD and reduces completion time by about 0.83 SD, with larger gains for lower baseline performers.” — Findings from a related study on ChatGPT's effects.
- p. 5 ✓ “In a lab-in-the-field experiment with 758 Boston Consulting Group consultants, Dell’Acqua et al. (2026) show that AI access raises productivity and output quality for tasks within the “jagged technological frontier” (e.g., completing 12.2% more tasks and doing so 25.1% faster, with quality gains exceeding 40%), and that improvements are larger for initially lower-performing consultants (about 43% versus 17% for top-half performers).” — Findings from a related study on AI and consultant productivity.
- p. 5 ✓ “In a field rollout of an AI assistant to 5,172 customer-support agents, Brynjolfsson et al. (2025) estimate an average 15% increase in issues resolved per hour, driven by gains of roughly 30–34% among novice or lower-skilled agents and small effects for the most experienced agents.” — Findings from a related study on AI support agents.
- p. 5 ✓ “Finally, Cui et al. (Forthcoming) study three field experiments with 4,867 software developers and report that access to an AI coding assistant increases completed tasks by 26% on average, with larger effects among less experienced developers.” — Findings from a related study on AI and developer tasks.
- p. 7 ✓ “In addition to each panel’s standard participation arrangements, participants could earn up to AR$ 25,000 (approximately US$ 18) in supermarket gift cards based on their performance in the task and some follow-up questions related to the task.” — Participant compensation details.
- p. 7 ✓ “The experiment was designed to be completed in 20 minutes, with a maximum time limit of one hour.” — Expected completion time.
- p. 7 ✓ “Participants took 21 minutes on average to complete the experiment.” — Average experiment duration.
- p. 7 ✓ “For simplicity and for fairness reasons, we assigned participants to one of three equally sized payment tiers (AR$ 0, AR$ 12,500, or AR$ 25,000) based on their relative performance compared to other participants within the same treatment and education group (low/high).” — Details of the payment structure.
- p. 8 ✓ “We obtained a sample of 1,174 individuals, 520 low-education and 654 high-education.” — Sample breakdown by education.
- p. 8 ✓ “Our sample is moderately unbalanced in terms of educational attainment (44% low- and 56% high-education) because the requirement of completing the task using a personal computer proved to be slightly more limiting for participation among low-education subjects.” — Proportion of educational groups in the sample.
- p. 9 ✓ “Overall, 94% of treated participants interacted with the virtual assistant during the tutorial, and 77% completed the tutorial module (76% low- and 77% high-education).” — Assistant interaction and tutorial completion rates.
- p. 10 ✓ “At the same time, the majority of low-education participants in the control group reported some level of familiarity with the task (only 25% said it was not at all similar to their job or to other tasks they had faced before), as shown in Appendix Figure A.2.” — Reported task familiarity.
- p. 10 ✓ “A large fraction (62%) of individuals in the control group expressed interest in this option, with near-identical rates across education groups (61% low education and 63% high education).” — Control group interest in the tutorial.
- p. 11 ✓ “In the low-education group, the difference in completion rates between treatment and control is 0.321 percentage points; in the high-education group it is 3.681 percentage points.” — Completion rate differences across arms.
- p. 11 ✓ “Both groups have a similar average age (approximately 35 years), and are balanced in terms of gender.” — Average age of the sample.
- p. 12 ✓ “Of the 1,795 participants who met the eligibility criteria, 1,174 (65%) completed the experiment.” — Overall completion rate.
- p. 12 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373) and are also balanced between treatment and control within each education group (Appendix Figure A.3).” — Completion rates by treatment arm.
- p. 12 ✓ “In the low-education group, 64% of participants have only a high school diploma, and the remaining 36% have less than half of a postsecondary degree.” — Educational details of the low-education group.
- p. 12 ✓ “In the high-education group, 29% of participants completed more than half of a postsecondary degree without finishing it, 63% completed their post-secondary studies, and 8% have a graduate degree.” — Educational details of the high-education group.
- p. 13 ✓ “In terms of labor-market characteristics, 78% of low-education participants are currently employed (15% are employers or self-employed, and 63% are employees), whereas 89% of the high-education participants currently work (14% as employers/self-employed, and 75% as employees).” — Labor-market characteristics of participants.
- p. 13 ✓ “High-education individuals also report, on average, one additional year of work experience (11.6 vs. 10.3 years).” — Difference in work experience.
- p. 13 ✓ “In terms of previous AI use, most participants in both education groups report having used AI before (68% low education and 77% high education), with usage mainly concentrated in occasional and constant use categories...” — Prior usage of AI by group.
- p. 13 ✓ “Takeup was high, with 84% of treated participants using the virtual assistant during the task (81% low education and 86% high education).” — AI assistant takeup rate.
- p. 13 ✓ “In the control group, 31% of participants left the page during the task (vs. 19% in the treatment group).” — Rates of leaving the task page.
- p. 14 ✓ “Using these two methods, we detected potential AI use for 6% of control-group participants based on direct evidence and an additional 7% based on abrupt word-count changes.” — Rates of suspected AI usage in the control group.
- p. 14 ✓ “Overall, we estimate that 13% of the control-group participants were noncompliant (11% among low-education and 15% among high-education participants), implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” — Overall noncompliance estimates.
- p. 15 ✓ “their high-education counterparts perform 0.548 standard deviations (SD) higher in the overall score,16 with the gap reflecting differences in both the content and writing subcomponents (see Section 4.2” — Control gap in overall score.
- p. 14 ✓ “The overall score increases by 1.242 SD for those in the low-education group, whereas the impact of the assistant for high-education subjects is 0.834 SD (both estimates are statistically significant at the 1% level).” — Treatment effects on overall score.
- p. 14 ✓ “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group with respect to that of the high-education group.” — Difference in treatment effects.
- p. 15 ✓ “High-education individuals with access to the AI assistant still outperform their low-education counterparts by 0.139 SD, a large and economically meaningful difference (although marginally insignificant, with p-value=0.110).” — Remaining performance gap.
- p. 15 ✓ “The AI assistance generates a pronounced rightward shift in the score distribution for both education groups, but only about 13% of treated low-education participants and about 21% of treated high-education subjects end up with a score in the top category (9.75 to 10).” — Proportion hitting top scores.
- p. 15 ✓ “Their average score in the treatment group is more than twice that of high-education participants in the control group (1.242 SD versus 0.548 SD, difference significant at the 1% level).” — Comparison of treated low-ed to control high-ed performance.
- p. 16 ✓ “Among treated participants, high-education individuals still outperform low-education individuals by 0.122 SD in writing and 0.136 SD in content, although we are underpowered to detect these differences (p-values are 0.127 and 0.122, respectively).” — Treatment gap in subcomponents.
- p. 16 ✓ “Among low-education subjects, time falls by 0.961 minutes relative to a control-group average of 10.697 minutes (significant at the 10% level).” — Treatment effect on completion time for low-education.
- p. 16 ✓ “Among high-education participants, the reduction is larger at 1.514 minutes relative to a control-group average of 10.423 minutes (significant at the 1% level).” — Treatment effect on completion time for high-education.
- p. 17 ✓ “The combination of both factors implies that high-education treated participants finish the task 0.827 minutes faster on average than low-education treated participants (marginally insignificant, with p-value=0.113).” — Gap in task duration among treated participants.
- p. 17 ✓ “As seen in Panels A and B of Appendix Figure A.1, treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy” (statistically significant at the 10% level), with no differential effect by education.” — Change in perceived task difficulty.
- p. 19 ✓ “First, baseline performance on the follow-up questions in the control group is higher among high-education participants, who score 0.300 SD higher than their low-education counterparts (a difference that is statistically significant at the 1% level), consistent with underlying differences in human capital.” — Baseline gap in follow-up scores.
- p. 18 ✓ “As shown in Table 1, their follow-up score rises by 0.171 SD (significant at the 5% level).” — Treatment effect on low-education follow-up scores.
- p. 18 ✓ “For high-education individuals, the estimated treatment effect is smaller (0.071 SD) and not statistically significant.” — Treatment effect on high-education follow-up scores.
- p. 18 ✓ “Third, despite the positive effect of access to AI on the follow-up scores of low-education participants, they still lag behind their high-education counterparts by 0.200 SD (significant at the 5% level).” — Remaining follow-up gap among treated groups.
- p. 19 ✓ “Among low-education treated participants, 27% are in the high engagement/high assistance group, 21% in the low engagement/high assistance group, 26% in the high engagement/low assistance group, and 26% in the low engagement/low assistance group.” — Distribution of low-education treated group by engagement/assistance.
- p. 19 ✓ “In the pooled specification, the task scores of the high-engagement/high-assistance and low-engagement/high-assistance groups are statistically indistinguishable (1.878 and 1.972 SD, respectively; p-value for equality = 0.206).” — Comparison of task scores by assistance level.
- p. 20 ✓ “In the pooled specification, the follow-up score for the high-engagement/high-assistance group is 0.732 SD, compared with 0.065 SD for the low-engagement/high-assistance group (p-value of the 21Fordetailsontheconstructionofthisvariable” — Comparison of follow-up scores by assistance level.
- p. 20 ✓ “We analyze the recorded conversations with the AI assistant for the 471 treated participants who used the assistant (out of a total of 562 in the combined treatment group) and classify patterns of AI use along three dimensions.” — Number of recorded AI conversations analyzed.
- p. 21 ✓ “Overall, our measures of AI use correlate positively with overall task scores, and together explain almost 49% of the variation in overall scores within the group of treated participants who used the AI assistant to complete the task...” — Explanatory power of AI usage measures.
- p. 21 ✓ “Participants in both groups send a similar number of messages (almost 3 on average) and a similar amount of text (measured by number of characters), and they request AI help in working through the task for a comparable share of task components (around 61% in both groups).” — Intensity of interaction with the AI assistant.
- p. 21 ✓ “The majority of participants explicitly request the assistant to generate the output: around 67% directly ask the AI to draft the response, and only a minor share ask the assistant to extend or edit a user-written draft.” — Types of drafting requests.
- p. 21 ✓ “High-education participants provide more detailed instructions aimed at guiding how the assistant thinks through the response, scoring 0.174 SD higher on the index capturing this.” — Difference in prompt instruction detail.
- p. 21 ✓ “High-education participants are slightly more likely to provide content-specific instructions for the AI assistant to generate the output, scoring 0.066 SD higher on an index measuring this.” — Difference in prompt constraints.
- p. 21 ✓ “Furthermore, high-education participants better organize their interaction with the assistant, with a higher likelihood of having an initial prompt that is highly specific (6.7 percentage points), and a higher likelihood of having a structured workflow (7.5 percentage points), consistent with a more systematic orchestration of the conversation.” — Differences in workflow and organization.
- p. 21 ✓ “Most participants rely on AI-generated content in their final output: 64% of final submissions include a full copy-paste of AI-generated text, and 34% partially rely on AI-generated text; only a small minority rely exclusively on self-generated content.” — Extent of reliance on AI-generated content.
- p. 23 ✓ “whereas high-education participants are 9.3 percentage points more likely to only partially incorporate AI-generated content, either by combining it with their own writing (6.5 percentage points more likely), or by paraphrasing AI-generated content (2.8 percentage points more likely” — Difference in reliance behavior on AI text.
- p. 23 ✓ “Reassuringly, the correlations between the students’ manual grading and our own were all above 0.9, as discussed in Appendix D.3.” — Correlation with manual student grading.
- p. 23 ✓ “The scores for 29 observations from the independent researcher grading are missing because these were inadvertently not sent for external grading.” — Number of missing observations in independent grading.
- p. 24 ✓ “While the correlation of our score to the scores from the first two alternative gradings is high (above 0.9), this might be expected given the common nature of all these measures.” — Correlation with alternative grading strategies 1 and 2.
- p. 24 ✓ “The correlation between our main score and the Elo-based score is still very high at 0.78, which gives us confidence that we are truly capturing some underlying latent performance.” — Correlation with Elo-based grading.
- p. 24 ✓ “The figure also presents the estimated effects after removing from the sample 25 responses classified as very low quality (about 2% of the sample).” — Size of low-quality responses sample cut.

## c. The estimates mapped to the estimands

### E1 — In Business problem-solving task, Treatment versus Control on Overall task score, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_Table1 | main | Table 1, panel Low education, col Overall (z-score), row Y^T_L - Y^C_L | Mean comparison |  | 0.0 |  |  | 1.242 |  | 1174 | 1.242*** | 1.242 | mean_difference | SDs | 0.088 |  |  | *** |  |  | p. 31 ✓ “Y^T_L - Y^C_L \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171**” | p. 14 ✓ “The overall score increases by 1.242 SD for those in the low-education group” |
| E1_Figure1 | supporting | Figure 1, row Low education | Mean comparison |  |  |  |  |  |  |  | Δ=1.242 | 1.242 | mean_difference | SDs |  |  |  | pv<0.01 |  |  | p. 34 ✓ “Low education: Δ=1.242 pv<0.01” |  |

*Why E1_Table1 is the main estimate:* Preferred specification in the main results table

### E2 — In Business problem-solving task, Treatment versus Control on Overall task score, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_Table1 | main | Table 1, panel High education, col Overall (z-score), row Y^T_H - Y^C_H | Mean comparison |  | 0.548 |  |  | 1.382 |  | 1174 | 0.834*** | 0.834 | mean_difference | SDs | 0.084 |  |  | *** |  |  | p. 31 ✓ “Y^T_H - Y^C_H \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071” | p. 14 ✓ “whereas the impact of the assistant for high-education subjects is 0.834 SD” |
| E2_Figure1 | supporting | Figure 1, row High education | Mean comparison |  |  |  |  |  |  |  | Δ=0.834 | 0.834 | mean_difference | SDs |  |  |  | pv<0.01 |  |  | p. 41 ✓ “High education 𝑌 𝐶 𝐻 0.300” |  |

*Why E2_Table1 is the main estimate:* Preferred specification in the main results table

### E3 — In Business problem-solving task, Treatment versus Control on Overall task score, for High vs. Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_Table1 | main | Table 1, panel High vs. Low education, col Overall (z-score), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.408*** | -0.408 | difference_in_differences | SDs | 0.122 |  |  | *** |  |  | p. 31 ✓ “(Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100” | p. 14 ✓ “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group with respect to that of the high-education group.” |
| E3_Figure1 | supporting | Figure 1, row Treatment effects (in SD) | Difference in differences |  |  |  |  |  |  |  | Δ=-0.408 | -0.408 | difference_in_differences | SDs |  |  |  | pv<0.01 |  |  | p. 34 ✓ “Treatment effects (in SD): Δ=-0.408 pv<0.01” |  |

*Why E3_Table1 is the main estimate:* Preferred specification in the main results table

### E4 — In Business problem-solving task, Treatment versus Control on Writing score, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_Table1 | main | Table 1, panel Low education, col Writing (z-score), row Y^T_L - Y^C_L | Mean comparison |  | 0.0 |  |  | 1.201 |  | 1174 | 1.201*** | 1.201 | mean_difference | SDs | 0.084 |  |  | *** |  |  | p. 31 ✓ “Y^T_L - Y^C_L \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171**” |  |

*Why E4_Table1 is the main estimate:* Preferred specification in the main results table

### E5 — In Business problem-solving task, Treatment versus Control on Writing score, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_Table1 | main | Table 1, panel High education, col Writing (z-score), row Y^T_H - Y^C_H | Mean comparison |  | 0.503 |  |  | 1.323 |  | 1174 | 0.820*** | 0.82 | mean_difference | SDs | 0.078 |  |  | *** |  |  | p. 31 ✓ “Y^T_H - Y^C_H \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071” |  |

*Why E5_Table1 is the main estimate:* Preferred specification in the main results table

### E6 — In Business problem-solving task, Treatment versus Control on Writing score, for High vs. Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_Table1 | main | Table 1, panel High vs. Low education, col Writing (z-score), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.382*** | -0.382 | difference_in_differences | SDs | 0.114 |  |  | *** |  |  | p. 31 ✓ “(Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100” |  |

*Why E6_Table1 is the main estimate:* Preferred specification in the main results table

### E7 — In Business problem-solving task, Treatment versus Control on Content score, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_Table1 | main | Table 1, panel Low education, col Content (z-score), row Y^T_L - Y^C_L | Mean comparison |  | 0.0 |  |  | 1.166 |  | 1174 | 1.166*** | 1.166 | mean_difference | SDs | 0.089 |  |  | *** |  |  | p. 31 ✓ “Y^T_L - Y^C_L \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171**” |  |

*Why E7_Table1 is the main estimate:* Preferred specification in the main results table

### E8 — In Business problem-solving task, Treatment versus Control on Content score, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_Table1 | main | Table 1, panel High education, col Content (z-score), row Y^T_H - Y^C_H | Mean comparison |  | 0.525 |  |  | 1.302 |  | 1174 | 0.777*** | 0.777 | mean_difference | SDs | 0.085 |  |  | *** |  |  | p. 31 ✓ “Y^T_H - Y^C_H \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071” |  |

*Why E8_Table1 is the main estimate:* Preferred specification in the main results table

### E9 — In Business problem-solving task, Treatment versus Control on Content score, for High vs. Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_Table1 | main | Table 1, panel High vs. Low education, col Content (z-score), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.389*** | -0.389 | difference_in_differences | SDs | 0.123 |  |  | *** |  |  | p. 31 ✓ “(Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100” |  |

*Why E9_Table1 is the main estimate:* Preferred specification in the main results table

### E10 — In Business problem-solving task, Treatment versus Control on Detected root cause, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_Table1 | main | Table 1, panel Low education, col Detected root cause (0/1), row Y^T_L - Y^C_L | Mean comparison |  | 0.495 |  |  | 0.841 |  | 1174 | 0.346*** | 0.346 | mean_difference |  | 0.036 |  |  | *** |  |  | p. 31 ✓ “Y^T_L - Y^C_L \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171**” |  |

*Why E10_Table1 is the main estimate:* Preferred specification in the main results table

### E11 — In Business problem-solving task, Treatment versus Control on Detected root cause, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_Table1 | main | Table 1, panel High education, col Detected root cause (0/1), row Y^T_H - Y^C_H | Mean comparison |  | 0.647 |  |  | 0.881 |  | 1174 | 0.234*** | 0.234 | mean_difference |  | 0.031 |  |  | *** |  |  | p. 31 ✓ “Y^T_H - Y^C_H \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071” |  |

*Why E11_Table1 is the main estimate:* Preferred specification in the main results table

### E12 — In Business problem-solving task, Treatment versus Control on Detected root cause, for High vs. Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_Table1 | main | Table 1, panel High vs. Low education, col Detected root cause (0/1), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.112** | -0.112 | difference_in_differences |  | 0.048 |  |  | ** |  |  | p. 31 ✓ “(Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100” |  |

*Why E12_Table1 is the main estimate:* Preferred specification in the main results table

### E13 — In Business problem-solving task, Treatment versus Control on Task completion time, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_Table1 | main | Table 1, panel Low education, col Duration (minutes), row Y^T_L - Y^C_L | Mean comparison |  | 10.697 |  |  | 9.736 |  | 1174 | -0.961* | -0.961 | mean_difference | minutes | 0.541 |  |  | * |  |  | p. 31 ✓ “Y^T_L - Y^C_L \| 1.242*** \| 1.201*** \| 1.166*** \| 0.346*** \| -0.961* \| 0.171**” | p. 16 ✓ “Among low-education subjects, time falls by 0.961 minutes relative to a control-group average of 10.697 minutes” |

*Why E13_Table1 is the main estimate:* Preferred specification in the main results table

### E14 — In Business problem-solving task, Treatment versus Control on Task completion time, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_Table1 | main | Table 1, panel High education, col Duration (minutes), row Y^T_H - Y^C_H | Mean comparison |  | 10.423 |  |  | 8.909 |  | 1174 | -1.514*** | -1.514 | mean_difference | minutes | 0.465 |  |  | *** |  |  | p. 31 ✓ “Y^T_H - Y^C_H \| 0.834*** \| 0.820*** \| 0.777*** \| 0.234*** \| -1.514*** \| 0.071” | p. 16 ✓ “Among high-education participants, the reduction is larger at 1.514 minutes relative to a control-group average of 10.423 minutes” |

*Why E14_Table1 is the main estimate:* Preferred specification in the main results table

### E15 — In Business problem-solving task, Treatment versus Control on Task completion time, for High vs. Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_Table1 | main | Table 1, panel High vs. Low education, col Duration (minutes), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) | Difference in differences |  |  |  |  |  |  | 1174 | -0.553 | -0.553 | difference_in_differences | minutes | 0.713 |  |  |  |  |  | p. 31 ✓ “(Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) \| -0.408*** \| -0.382*** \| -0.389*** \| -0.112** \| -0.553 \| -0.100” |  |

*Why E15_Table1 is the main estimate:* Preferred specification in the main results table

### E16 — In Business problem-solving task, Treatment versus Control on Perceived task difficulty, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_text | main | text | Mean comparison |  |  |  |  |  |  |  | 7 percentage points | 7.0 | mean_difference | percentage points |  |  |  | 10% |  |  | p. 17 ✓ “As seen in Panels A and B of Appendix Figure A.1, treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy” (statistically significant at the 10% level)” |  |

*Why E16_text is the main estimate:* Only estimate reported, presented in text

### E17 — In Business problem-solving task, Treatment versus Control on Perceived task difficulty, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_text | main | text | Mean comparison |  |  |  |  |  |  |  | 7 percentage points | 7.0 | mean_difference | percentage points |  |  |  | 10% |  |  | p. 17 ✓ “As seen in Panels A and B of Appendix Figure A.1, treated participants in both education groups are about 7 percentage points more likely to report that the task was “very easy” or “easy” (statistically significant at the 10% level)” |  |

*Why E17_text is the main estimate:* Only estimate reported, presented in text

### E18 — In Business problem-solving task, Treatment versus Control on Perceived task difficulty, for High vs. Low education

*No estimate mapped.*

### E19 — In Business problem-solving task, Treatment versus Control on Experiment completion rate, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_text | main | text | Mean comparison |  | 66.0 |  |  | 64.0 |  |  |  |  | mean_difference | percent |  |  | 0.373 |  |  |  | p. 11 ✓ “Completion rates are similar across treatment arms (64% in the treatment group and 66% in the control group, p-value=0.373)” |  |

*Why E19_text is the main estimate:* Only estimate reported, presented in text

### E20 — In Business problem-solving task, Treatment versus Control on Experiment completion rate, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_FigureA3 | main | Figure A.3 | Mean comparison |  |  |  |  |  |  |  | 0.321 | 0.321 | mean_difference | percentage points |  |  | 0.925 |  |  |  | p. 45 ✓ “Low education pv: pv=0.925” | p. 11 ✓ “In the low-education group, the difference in completion rates between treatment and control is 0.321 percentage points; ... The corresponding p-values are 0.925” |

*Why E20_FigureA3 is the main estimate:* Estimate reported in figure and text

### E21 — In Business problem-solving task, Treatment versus Control on Experiment completion rate, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_FigureA3 | main | Figure A.3 | Mean comparison |  |  |  |  |  |  |  | 3.681 | 3.681 | mean_difference | percentage points |  |  | 0.221 |  |  |  | p. 10 ✓ “high education). 2” | p. 12 ✓ “in the high-education group it is 3.681 percentage points” |

*Why E21_FigureA3 is the main estimate:* Estimate reported in figure and text

### E22 — In Business problem-solving task, Treatment versus Control on Experiment completion rate, for High vs. Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_FigureA3 | main | Figure A.3 | Difference in differences |  |  |  |  |  |  |  |  |  | difference_in_differences |  |  |  | 0.53 |  |  |  | p. 45 ✓ “F-test of equality of completion rate across groups: p-value=0.530” | p. 11 ✓ “We also cannot reject equality of completion rates across all four treatment-by-education cells (p-value=0.531).” |

*Why E22_FigureA3 is the main estimate:* Estimate reported in figure and text

### E23 — In Business problem-solving task, Treatment versus Control on Share that used AI in task, for Low education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_FigA5 | main | Figure A.5, row Low education | Mean comparison |  | 0.11 |  |  | 0.81 |  |  | 70 | 70.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 47 ✓ “- Low education Control: 0.11  - Low education Treatment: 0.81” | p. 14 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |

*Why E23_FigA5 is the main estimate:* Estimate reported in figure and text

### E24 — In Business problem-solving task, Treatment versus Control on Share that used AI in task, for High education

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_FigA5 | main | Figure A.5, row High education | Mean comparison |  | 0.15 |  |  | 0.86 |  |  | 71 | 71.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 47 ✓ “- High education Control: 0.15  - High education Treatment: 0.86” | p. 14 ✓ “implying a 70 and 71 percentage point difference in AI use between treatment and control in the low- and high-education groups, respectively” |

*Why E24_FigA5 is the main estimate:* Estimate reported in figure and text

### E25 — In Business problem-solving task, Treatment versus Control on Left the experimental page during the task, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_text | main | text | Mean comparison |  | 31.0 |  |  | 19.0 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 13 ✓ “In the control group, 31% of participants left the page during the task (vs. 19% in the treatment group).” |  |

*Why E25_text is the main estimate:* Only estimate reported, presented in text

### Estimands without a number

- E18: The text mentions 'no differential effect by education' but prints no number for the interaction.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Follow-up (z-score) column: Treatment effect on follow-up scores
- Table 1, High vs. Low education panel, rows Y^C_H - Y^C_L and Y^T_H - Y^T_L: Differences between education groups within control and treatment arms
- Table 2, All rows and columns: Relationship between task scores, AI assistance and task engagement
- Table A.5, All panels and columns: Treatment effect on follow-up scores
- Figure 1, High vs low education (control) and (treatment) values: Performance gap between education groups

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 7 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | 2025 (p. 6 ✓) |
| period_start_month | 9 |
| period_end_year | 2025 (p. 6 ✓) |
| period_end_month | 11 |
| sample_size | 1174 (p. 3 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "yes" (p. 6 ✓) |
| focus_topic | "inequality" (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 2 ✓) |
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
| task_notes | "Immediate non-AI-assisted follow-up questions were asked afterwards." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "low- and high-education individuals aged 25 to 45" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Argentina"] (p. 3 ✓) |
| n_arm | 612 (p. 37 ✓) |
| arm_description | "Completed the task without access to the AI assistant." (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "low- and high-education individuals aged 25 to 45" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Argentina"] (p. 3 ✓) |
| n_arm | 562 (p. 37 ✓) |
| arm_description | "Had access to a GPT-4.1-based AI assistant through a chat window embedded into the experimental platform." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s GPT-4.1-based AI assistant" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 51 result row(s) (24 reference-arm rows, 48 marked main). Quotes found: 121/121.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Overall task score | Low education |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Overall (z-score), row Y^T_L - Y^C_L |
| T1 | T1 | C | Overall task score | Low education |  | main | ✓ |  | 1.242 |  | 1.242*** | 0.088 | *** | Table 1, panel Low education, col Overall (z-score), row Y^T_L - Y^C_L |
| T1 | T1 | C | Overall task score | Low education |  | supporting |  |  |  |  | Δ=1.242 |  | pv<0.01 | Figure 1, row Low education |
| T1 | C |  | Overall task score | High education |  | reference | ✓ |  | 0.548 |  |  |  |  | Table 1, panel High education, col Overall (z-score), row Y^T_H - Y^C_H |
| T1 | T1 | C | Overall task score | High education |  | main | ✓ |  | 1.382 |  | 0.834*** | 0.084 | *** | Table 1, panel High education, col Overall (z-score), row Y^T_H - Y^C_H |
| T1 | T1 | C | Overall task score | High education |  | supporting |  |  |  |  | Δ=0.834 |  | pv<0.01 | Figure 1, row High education |
| T1 | C |  | Overall task score | High vs. Low education |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Overall (z-score), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) |
| T1 | T1 | C | Overall task score | High vs. Low education |  | main | ✓ |  |  |  | -0.408*** | 0.122 | *** | Table 1, panel High vs. Low education, col Overall (z-score), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) |
| T1 | T1 | C | Overall task score | High vs. Low education |  | supporting |  |  |  |  | Δ=-0.408 |  | pv<0.01 | Figure 1, row Treatment effects (in SD) |
| T1 | C |  | Writing score | Low education |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Writing (z-score), row Y^T_L - Y^C_L |
| T1 | T1 | C | Writing score | Low education |  | main | ✓ |  | 1.201 |  | 1.201*** | 0.084 | *** | Table 1, panel Low education, col Writing (z-score), row Y^T_L - Y^C_L |
| T1 | C |  | Writing score | High education |  | reference | ✓ |  | 0.503 |  |  |  |  | Table 1, panel High education, col Writing (z-score), row Y^T_H - Y^C_H |
| T1 | T1 | C | Writing score | High education |  | main | ✓ |  | 1.323 |  | 0.820*** | 0.078 | *** | Table 1, panel High education, col Writing (z-score), row Y^T_H - Y^C_H |
| T1 | C |  | Writing score | High vs. Low education |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Writing (z-score), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) |
| T1 | T1 | C | Writing score | High vs. Low education |  | main | ✓ |  |  |  | -0.382*** | 0.114 | *** | Table 1, panel High vs. Low education, col Writing (z-score), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) |
| T1 | C |  | Content score | Low education |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 1, panel Low education, col Content (z-score), row Y^T_L - Y^C_L |
| T1 | T1 | C | Content score | Low education |  | main | ✓ |  | 1.166 |  | 1.166*** | 0.089 | *** | Table 1, panel Low education, col Content (z-score), row Y^T_L - Y^C_L |
| T1 | C |  | Content score | High education |  | reference | ✓ |  | 0.525 |  |  |  |  | Table 1, panel High education, col Content (z-score), row Y^T_H - Y^C_H |
| T1 | T1 | C | Content score | High education |  | main | ✓ |  | 1.302 |  | 0.777*** | 0.085 | *** | Table 1, panel High education, col Content (z-score), row Y^T_H - Y^C_H |
| T1 | C |  | Content score | High vs. Low education |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Content (z-score), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) |
| T1 | T1 | C | Content score | High vs. Low education |  | main | ✓ |  |  |  | -0.389*** | 0.123 | *** | Table 1, panel High vs. Low education, col Content (z-score), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) |
| T1 | C |  | Detected root cause | Low education |  | reference | ✓ |  | 0.495 |  |  |  |  | Table 1, panel Low education, col Detected root cause (0/1), row Y^T_L - Y^C_L |
| T1 | T1 | C | Detected root cause | Low education |  | main | ✓ |  | 0.841 |  | 0.346*** | 0.036 | *** | Table 1, panel Low education, col Detected root cause (0/1), row Y^T_L - Y^C_L |
| T1 | C |  | Detected root cause | High education |  | reference | ✓ |  | 0.647 |  |  |  |  | Table 1, panel High education, col Detected root cause (0/1), row Y^T_H - Y^C_H |
| T1 | T1 | C | Detected root cause | High education |  | main | ✓ |  | 0.881 |  | 0.234*** | 0.031 | *** | Table 1, panel High education, col Detected root cause (0/1), row Y^T_H - Y^C_H |
| T1 | C |  | Detected root cause | High vs. Low education |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Detected root cause (0/1), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) |
| T1 | T1 | C | Detected root cause | High vs. Low education |  | main | ✓ |  |  |  | -0.112** | 0.048 | ** | Table 1, panel High vs. Low education, col Detected root cause (0/1), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) |
| T1 | C |  | Task completion time | Low education |  | reference | ✓ |  | 10.697 |  |  |  |  | Table 1, panel Low education, col Duration (minutes), row Y^T_L - Y^C_L |
| T1 | T1 | C | Task completion time | Low education |  | main | ✓ |  | 9.736 |  | -0.961* | 0.541 | * | Table 1, panel Low education, col Duration (minutes), row Y^T_L - Y^C_L |
| T1 | C |  | Task completion time | High education |  | reference | ✓ |  | 10.423 |  |  |  |  | Table 1, panel High education, col Duration (minutes), row Y^T_H - Y^C_H |
| T1 | T1 | C | Task completion time | High education |  | main | ✓ |  | 8.909 |  | -1.514*** | 0.465 | *** | Table 1, panel High education, col Duration (minutes), row Y^T_H - Y^C_H |
| T1 | C |  | Task completion time | High vs. Low education |  | reference | ✓ |  |  |  |  |  |  | Table 1, panel High vs. Low education, col Duration (minutes), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) |
| T1 | T1 | C | Task completion time | High vs. Low education |  | main | ✓ |  |  |  | -0.553 | 0.713 |  | Table 1, panel High vs. Low education, col Duration (minutes), row (Y^T_H - Y^C_H) - (Y^T_L - Y^C_L) |
| T1 | C |  | Perceived task difficulty | Low education |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived task difficulty | Low education |  | main | ✓ |  |  |  | 7 percentage points |  | 10% | text |
| T1 | C |  | Perceived task difficulty | High education |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived task difficulty | High education |  | main | ✓ |  |  |  | 7 percentage points |  | 10% | text |
| T1 | C |  | Experiment completion rate | Full sample |  | reference | ✓ |  | 66.0 |  |  |  |  | text |
| T1 | T1 | C | Experiment completion rate | Full sample |  | main | ✓ |  | 64.0 |  |  |  | 0.373 | text |
| T1 | C |  | Experiment completion rate | Low education |  | reference | ✓ |  |  |  |  |  |  | Figure A.3 |
| T1 | T1 | C | Experiment completion rate | Low education |  | main | ✓ |  |  |  | 0.321 |  | 0.925 | Figure A.3 |
| T1 | C |  | Experiment completion rate | High education |  | reference | ✓ |  |  |  |  |  |  | Figure A.3 |
| T1 | T1 | C | Experiment completion rate | High education |  | main | ✓ |  |  |  | 3.681 |  | 0.221 | Figure A.3 |
| T1 | C |  | Experiment completion rate | High vs. Low education |  | reference | ✓ |  |  |  |  |  |  | Figure A.3 |
| T1 | T1 | C | Experiment completion rate | High vs. Low education |  | main | ✓ |  |  |  |  |  | 0.53 | Figure A.3 |
| T1 | C |  | Share that used AI in task | Low education |  | reference | ✓ |  | 0.11 |  |  |  |  | Figure A.5, row Low education |
| T1 | T1 | C | Share that used AI in task | Low education |  | main | ✓ |  | 0.81 |  | 70 |  |  | Figure A.5, row Low education |
| T1 | C |  | Share that used AI in task | High education |  | reference | ✓ |  | 0.15 |  |  |  |  | Figure A.5, row High education |
| T1 | T1 | C | Share that used AI in task | High education |  | main | ✓ |  | 0.86 |  | 71 |  |  | Figure A.5, row High education |
| T1 | C |  | Left the experimental page during the task | Full sample |  | reference | ✓ |  | 31.0 |  |  |  |  | text |
| T1 | T1 | C | Left the experimental page during the task | Full sample |  | main | ✓ |  | 19.0 |  |  |  |  | text |

### Checks: 12 failing, 56 warnings

- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 0.548 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 1.382 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 0.503 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 1.323 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 0.525 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 1.302 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 0.495 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 0.841 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 0.647 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 0.881 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 9.736 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 8.909 does not appear in its quote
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
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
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
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.048 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.541 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` n_not_in_quote: n_obs = 1174 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.465 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 1174 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.713 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect_value` effect_vs_means: a raw difference of 70.0 but the means 0.81 vs 0.11 differ by 0.7
- **warn** `tasks[0].results[48].effect_value` effect_vs_means: a raw difference of 71.0 but the means 0.86 vs 0.15 differ by 0.71
- **warn** `estimates[E2_Table1]` number_not_in_source_row: mean_ref = 0.548 is not in the cited row “Y^T_H - Y^C_H” nor its SE row
- **warn** `estimates[E2_Table1]` number_not_in_source_row: mean_treat = 1.382 is not in the cited row “Y^T_H - Y^C_H” nor its SE row
- **warn** `estimates[E5_Table1]` number_not_in_source_row: mean_ref = 0.503 is not in the cited row “Y^T_H - Y^C_H” nor its SE row
- **warn** `estimates[E5_Table1]` number_not_in_source_row: mean_treat = 1.323 is not in the cited row “Y^T_H - Y^C_H” nor its SE row
- **warn** `estimates[E8_Table1]` number_not_in_source_row: mean_ref = 0.525 is not in the cited row “Y^T_H - Y^C_H” nor its SE row
- **warn** `estimates[E8_Table1]` number_not_in_source_row: mean_treat = 1.302 is not in the cited row “Y^T_H - Y^C_H” nor its SE row
- **warn** `estimates[E10_Table1]` number_not_in_source_row: mean_ref = 0.495 is not in the cited row “Y^T_L - Y^C_L” nor its SE row
- **warn** `estimates[E10_Table1]` number_not_in_source_row: mean_treat = 0.841 is not in the cited row “Y^T_L - Y^C_L” nor its SE row
- **warn** `estimates[E11_Table1]` number_not_in_source_row: mean_ref = 0.647 is not in the cited row “Y^T_H - Y^C_H” nor its SE row
- **warn** `estimates[E11_Table1]` number_not_in_source_row: mean_treat = 0.881 is not in the cited row “Y^T_H - Y^C_H” nor its SE row
- **warn** `estimates[E13_Table1]` number_not_in_source_row: mean_ref = 10.697 is not in the cited row “Y^T_L - Y^C_L” nor its SE row
- **warn** `estimates[E13_Table1]` number_not_in_source_row: mean_treat = 9.736 is not in the cited row “Y^T_L - Y^C_L” nor its SE row
- **warn** `estimates[E14_Table1]` number_not_in_source_row: mean_ref = 10.423 is not in the cited row “Y^T_H - Y^C_H” nor its SE row
- **warn** `estimates[E14_Table1]` number_not_in_source_row: mean_treat = 8.909 is not in the cited row “Y^T_H - Y^C_H” nor its SE row
- **info** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Y^C_L” of Table 1 Low education carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “Y^T_L” of Table 1 Low education carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[6]` exhibit_column_unreferenced: column “Follow-up (z-score)” of Table 1 Low education is never cited although the panel is in use
- **info** `exhibits[Table 1].panels[1].rows[0]` exhibit_row_unreferenced: row “Y^C_H” of Table 1 High education carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[1].rows[2]` exhibit_row_unreferenced: row “Y^T_H” of Table 1 High education carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[1].header[6]` exhibit_column_unreferenced: column “Follow-up (z-score)” of Table 1 High education is never cited although the panel is in use
- **info** `exhibits[Table 1].panels[2].rows[0]` exhibit_row_unreferenced: row “Y^C_H - Y^C_L” of Table 1 High vs. Low education carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[2].rows[2]` exhibit_row_unreferenced: row “Y^T_H - Y^T_L” of Table 1 High vs. Low education carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[2].header[6]` exhibit_column_unreferenced: column “Follow-up (z-score)” of Table 1 High vs. Low education is never cited although the panel is in use
- **warn** `estimates[E3_Table1]` sign_vs_text: effect -0.408 but the sentence says it went up: “The treatment effect of access to the AI assistant is 0.408 SD higher for the low-education group wi”

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 8 of 9
- estimands: 24 in both runs, 1 only here, 12 only in r2
- estimates: 15 stable, 3 with a differing field, 9 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 13/16
- design cells over 0 runs and the primary: 32 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[38]`: estimate E19_text: run r2 gives mean_ref=0.66, mean_treat=0.64
- `tasks[0].results[46]`: estimate E23_FigA5: run r2 gives mean_ref=None, mean_treat=None
- `tasks[0].results[48]`: estimate E24_FigA5: run r2 gives mean_ref=None, mean_treat=None
- `tasks[0].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[0].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also crowdworkers_online_panel (1)
