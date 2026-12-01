# Split extraction, a trial — Mind and the Machine: How Does Generative Artificial Intelligence Usage Affect the Coding Performance of Developers? (bb94af97ef02)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 117,411 input and 78,623 output tokens, about $1.18. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Workplace coding | Developers completing coding tasks (user stories) at a global mid-sized IT organization. | 201 developers | p. 9 ✓ “we collected coding-related data from the organization’s developers between September 1, 2023, and March 1, 2024. GenAI tool usage was introduced on October 1, 2023.” |
| T2 | Online coding experiment | Completing up to five coding tasks in an online experiment. | 253 developers from Prolific | p. 15 ✓ “Participants were then asked to complete five commonly used coding tasks... participants were required to complete the first task, while the remaining four tasks were voluntary.” |
| T3 | Workplace coding (self-reported) | Self-assessed coding quality performance in regular workplace tasks over the last week. | 253 developers from Prolific | p. 21 ✓ “we gathered data on developers’ regular GenAI usage and their self-assessed coding quality performance during our online experiment.” |
| T4 | Complementary online coding experiment | Replication of the online experiment using five more complex coding tasks from the APPS dataset. | 272 developers | p. 23 ✓ “We also conducted a complementary online experiment... we collected 272 valid developers using the same process as Study 2.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Without GenAI usage | Did not use GenAI tools during the week. | Developers at the IT firm. |  |  | p. 9 ✓ “For our study, we identify developers who reported using a GenAI tool during the observational period as treated users and those who did not as control users.” |
| T1 | T1 |  |  | With GenAI usage | Used GenAI tools (GitHub Copilot, ChatGPT, Gemini). | Developers at the IT firm. |  |  | p. 9 ✓ “developers using GenAI tools were classified as the treatment group. Developers were required to disclose whether they used these tools when completing their coding tasks.” |
| C2 | T2 | yes | no_ai_concurrent | Without ChatGPT | No access to ChatGPT interface, restricted from copying and pasting to avoid external GenAI use. | Developers from Prolific | 133 | p. 16 ✓ “Without GenAI usage \| 133 \|” | p. 15 ✓ “In the condition where GenAI usage was not permitted, the interface was not provided, and additional restrictions were implemented to prevent participants from copying and pasting content to answer coding questions” |
| T2 | T2 |  |  | With ChatGPT | Provided with a ChatGPT interaction interface to ask coding-related queries. | Developers from Prolific | 120 | p. 16 ✓ “With GenAI usage \| 120 \|” | p. 15 ✓ “For the experimental condition allowing GenAI usage, we developed a ChatGPT interaction interface (shown in Figure 4a) that enables developers to ask questions during the online experiment.” |
| C3 | T2 | yes | other | ChatGPT users without direct acceptance | Did not use direct acceptance style. | Developers in the ChatGPT condition. |  |  | p. 19 ✓ “We conducted regression analyses comparing the coding performance of developers who used specific generative AI interaction styles with that of developers who did not.” |
| T3 | T2 |  |  | ChatGPT users with direct acceptance | Direct acceptance of content or coding suggestions. | Developers in the ChatGPT condition. |  |  | p. 19 ✓ “/modification of content or coding suggestions from generative AI tools” |
| C4 | T2 | yes | other | ChatGPT users without adaptation | Did not use adaptation style. | Developers in the ChatGPT condition. |  |  | p. 19 ✓ “We conducted regression analyses comparing the coding performance of developers who used specific generative AI interaction styles with that of developers who did not.” |
| T4 | T2 |  |  | ChatGPT users with adaptation | Adaptation/modification of content or coding suggestions. | Developers in the ChatGPT condition. |  |  | p. 20 ✓ “Adaptation/modification of content or coding suggestions from generative AI tools” |
| C5 | T2 | yes | other | ChatGPT users without improving codes | Did not use improving style. | Developers in the ChatGPT condition. |  |  | p. 19 ✓ “We conducted regression analyses comparing the coding performance of developers who used specific generative AI interaction styles with that of developers who did not.” |
| T5 | T2 |  |  | ChatGPT users with improving codes | Using generative AI as a tool for improving or correcting code. | Developers in the ChatGPT condition. |  |  | p. 20 ✓ “Using generative AI as a tool for improving or correcting code” |
| C6 | T2 | yes | other | ChatGPT users without ideation | Did not use ideation style. | Developers in the ChatGPT condition. |  |  | p. 19 ✓ “We conducted regression analyses comparing the coding performance of developers who used specific generative AI interaction styles with that of developers who did not.” |
| T6 | T2 |  |  | ChatGPT users with ideation | Using generative AI to generate general ideas. | Developers in the ChatGPT condition. |  |  | p. 20 ✓ “Using generative AI to generate general ideas while coding independently” |
| C7 | T2 | yes | other | ChatGPT users without debugging | Did not use debugging style. | Developers in the ChatGPT condition. |  |  | p. 19 ✓ “We conducted regression analyses comparing the coding performance of developers who used specific generative AI interaction styles with that of developers who did not.” |
| T7 | T2 |  |  | ChatGPT users with debugging | Using generative AI to debug code. | Developers in the ChatGPT condition. |  |  | p. 20 ✓ “Using generative AI to debug code.” |
| C8 | T3 | yes | no_ai_concurrent | Without workplace GenAI usage | Did not use GenAI in the workplace. | Developers from Prolific |  |  | p. 21 ✓ “We then regressed these quality measures on the self-reported GenAI usage in the workplace.” |
| T8 | T3 |  |  | With workplace GenAI usage | Used generative AI tools in the workplace over the last week. | Developers from Prolific |  |  | p. 16 ✓ “Participants were directed to answer questions about their regular interactions with GenAI tools in their workplace” |
| C9 | T4 | yes | no_ai_concurrent | Without ChatGPT (complex tasks) | No access to ChatGPT for complex tasks. | Developers in the complementary experiment. |  |  | p. 23 ✓ “we collected 272 valid developers using the same process as Study 2.” |
| T9 | T4 |  |  | With ChatGPT (complex tasks) | Provided with ChatGPT for complex tasks. | Developers in the complementary experiment. |  |  | p. 23 ✓ “generative AI use significantly enhances developers’ coding performance across both simple and complex tasks.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| NumStories | Number of user stories completed | user stories per week | up | performance | output_count | productivity_time | worker | Counted from organizational data. | p. 9 ✓ “The organization evaluates developers’ coding performance based on the number of user stories they complete each week.” |
| LogNumStories | Log of number of user stories completed | log user stories | up | performance | output_count | productivity_time | worker | Log transformation of the count of completed user stories. | p. 10 ✓ “LogNumStoriesit Represents the log transformation with natural logarithm of the number of user stories completed by user i on week t.” |
| codes | Number of coding tasks completed | tasks | up | performance | output_count | productivity_time | worker | Counted during the online experiment. | p. 17 ✓ “We measured coding quantity using the number of coding tasks completed (#codes)” |
| accuracy | Percentage of correct answers | percentage | up | performance | pass_rate | productivity_quality | output | Percentage of correct answers across the coding tasks. | p. 17 ✓ “coding quality using the percentage of correct answers across the five coding tasks (accuracy).” |
| Reliability | Self-evaluated reliability of code | scale/score | up | subjective |  | productivity_quality | worker | Self-reported on a scale in the survey. | p. 21 ✓ “How do you evaluate the reliability of the code you wrote over the last week?” |
| Complexity | Self-evaluated complexity of code | scale/score | neutral | subjective |  | productivity_quality | worker | Self-reported on a scale in the survey. | p. 21 ✓ “How do you evaluate the complexity of the code you wrote over the last week?” |
| Reusability | Self-evaluated reusability of code | scale/score | up | subjective |  | productivity_quality | worker | Self-reported on a scale in the survey. | p. 21 ✓ “How do you evaluate the reusability of the code you wrote over the last week?” |
| Testability | Self-evaluated testability of code | scale/score | up | subjective |  | productivity_quality | worker | Self-reported on a scale in the survey. | p. 21 ✓ “How do you evaluate the testability of the code you wrote over the last week?” |
| Maintainability | Coding maintainability | scale/score | up | subjective |  | productivity_quality | worker | Measured using multi-item scales adapted from prior literature. | p. 24 ✓ “we measured coding maintainability and technical debt, with the adapted items and corresponding references reported” |
| Technical_debt | Technical debt | scale/score | down | subjective |  | productivity_quality | worker | Measured using multi-item scales adapted from prior literature. | p. 24 ✓ “the use of AI was associated with decreased coding maintainability and increased technical debt” |
| time_coding | Time spent on coding tasks | time | down | performance | duration | productivity_time | worker | Captured by the online survey platform. | p. 24 ✓ “found that participants using ChatGPT spent more time on multiple-choice questions but less time on coding tasks.” |
| time_mc | Time spent on multiple-choice questions | time | down | performance | duration | productivity_time | worker | Captured by the online survey platform. | p. 24 ✓ “participants using ChatGPT spent more time on multiple-choice questions” |
| time_total | Overall average time | time | down | performance | duration | productivity_time | worker | Captured by the online survey platform. | p. 24 ✓ “the overall average time was longer for the ChatGPT group” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| Est1 | T1 | T1 vs C | NumStories | full sample |  | ai_vs_no_ai |  | Table 4, Table 5, Figure 1, Figure 2, Figure 3 | In Task1, T1 versus C1 on NumStories, for full sample | p. 11 ✓ “Our results indicate that GenAI tools indeed improve developers’ coding performance, as evidenced by the higher number of user stories completed by developers who use them.” |
| Est2 | T1 | T1 vs C | LogNumStories | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Task1, T1 versus C1 on LogNumStories, for full sample | p. 11 ✓ “This result is consistent when using the log transformation of the number of user stories completed (see column (2) of Table 4).” |
| Est3 | T2 | T2 vs C2 | codes | full sample |  | ai_vs_no_ai |  | Table 8 | In Task2, T2 versus C2 on codes, for full sample | p. 17 ✓ “The regression results, presented in Table 8, indicate that ChatGPT usage significantly enhances coding performance in terms of both quantity and quality.” |
| Est4 | T2 | T2 vs C2 | accuracy | full sample |  | ai_vs_no_ai |  | Table 8 | In Task2, T2 versus C2 on accuracy, for full sample | p. 17 ✓ “The regression results, presented in Table 8, indicate that ChatGPT usage significantly enhances coding performance in terms of both quantity and quality.” |
| Est5 | T2 | T2 vs C2 | codes | fewer years of experience |  | ai_vs_no_ai |  |  | In Task2, T2 versus C2 on codes, for fewer years of experience | p. 18 ✓ “developers with fewer years of experience benefit in terms of faster coding” |
| Est6 | T2 | T2 vs C2 | accuracy | fewer years of experience |  | ai_vs_no_ai |  |  | In Task2, T2 versus C2 on accuracy, for fewer years of experience | p. 18 ✓ “developers with fewer years of experience benefit in terms of faster coding, while coding quality remains unaffected.” |
| Est7 | T2 | T2 vs C2 | codes | more years of experience |  | ai_vs_no_ai |  |  | In Task2, T2 versus C2 on codes, for more years of experience | p. 18 ✓ “we conducted a moderation analysis to examine the impact of generative AI across developers with varying levels of coding experience.” |
| Est8 | T2 | T2 vs C2 | accuracy | more years of experience |  | ai_vs_no_ai |  |  | In Task2, T2 versus C2 on accuracy, for more years of experience | p. 18 ✓ “we conducted a moderation analysis to examine the impact of generative AI across developers with varying levels of coding experience.” |
| Est9 | T2 | T2 vs C2 | codes | fewer years of experience vs more years of experience |  | interaction |  |  | In Task2, T2 versus C2 on codes, for fewer years of experience vs more years of experience | p. 18 ✓ “we conducted a moderation analysis to examine the impact of generative AI across developers with varying levels of coding experience.” |
| Est10 | T2 | T2 vs C2 | accuracy | fewer years of experience vs more years of experience |  | interaction |  |  | In Task2, T2 versus C2 on accuracy, for fewer years of experience vs more years of experience | p. 18 ✓ “we conducted a moderation analysis to examine the impact of generative AI across developers with varying levels of coding experience.” |
| Est11 | T2 | T3 vs C3 | codes | full sample |  | association |  | Table 10 | In Task2, T2_DA versus C2_DA on codes, for full sample | p. 20 ✓ “developers who directly apply code suggestions from ChatGPT experience an increase in coding quantity” |
| Est12 | T2 | T3 vs C3 | accuracy | full sample |  | association |  | Table 10 | In Task2, T2_DA versus C2_DA on accuracy, for full sample | p. 20 ✓ “but their coding quality, in terms of accuracy, does not improve.” |
| Est13 | T2 | T4 vs C4 | codes | full sample |  | association |  | Table 10 | In Task2, T2_Adapt versus C2_Adapt on codes, for full sample | p. 20 ✓ “The results, presented in Table 10, indicate that the effectiveness of generative AI on developers’ coding performance depends on how the tools are used.” |
| Est14 | T2 | T4 vs C4 | accuracy | full sample |  | association |  | Table 10 | In Task2, T2_Adapt versus C2_Adapt on accuracy, for full sample | p. 20 ✓ “In contrast, developers who adapt or modify the code generated by ChatGPT demonstrate improvements in coding accuracy.” |
| Est15 | T2 | T5 vs C5 | codes | full sample |  | association |  | Table 10 | In Task2, T2_Improve versus C2_Improve on codes, for full sample | p. 20 ✓ “using generative AI tools for correction or improvement purposes enhanced developers’ coding accuracy but reduced their coding speed.” |
| Est16 | T2 | T5 vs C5 | accuracy | full sample |  | association |  | Table 10 | In Task2, T2_Improve versus C2_Improve on accuracy, for full sample | p. 20 ✓ “using generative AI tools for correction or improvement purposes enhanced developers’ coding accuracy” |
| Est17 | T2 | T6 vs C6 | codes | full sample |  | association |  | Table 10 | In Task2, T2_Idea versus C2_Idea on codes, for full sample | p. 20 ✓ “using generative AI as an ideation tool, where it helps generate ideas for coding tasks, improved coding accuracy without significantly affecting coding speed.” |
| Est18 | T2 | T6 vs C6 | accuracy | full sample |  | association |  | Table 10 | In Task2, T2_Idea versus C2_Idea on accuracy, for full sample | p. 20 ✓ “using generative AI as an ideation tool, where it helps generate ideas for coding tasks, improved coding accuracy” |
| Est19 | T2 | T7 vs C7 | codes | full sample |  | association |  | Table 10 | In Task2, T2_Debug versus C2_Debug on codes, for full sample | p. 20 ✓ “using generative AI as a debugging tool significantly improved coding accuracy but negatively affected coding speed.” |
| Est20 | T2 | T7 vs C7 | accuracy | full sample |  | association |  | Table 10 | In Task2, T2_Debug versus C2_Debug on accuracy, for full sample | p. 20 ✓ “using generative AI as a debugging tool significantly improved coding accuracy” |
| Est21 | T3 | T8 vs C8 | Reliability | full sample |  | association |  | Table 11 | In Task3, T3 versus C3 on Reliability, for full sample | p. 22 ✓ “The results, presented in Table 11, provide insights into the relationship between GenAI usage and developers’ coding quality.” |
| Est22 | T3 | T8 vs C8 | Complexity | full sample |  | association |  | Table 11 | In Task3, T3 versus C3 on Complexity, for full sample | p. 22 ✓ “while the reliability and complexity of the code remain unaffected.” |
| Est23 | T3 | T8 vs C8 | Reusability | full sample |  | association |  | Table 11 | In Task3, T3 versus C3 on Reusability, for full sample | p. 22 ✓ “We find that using generative AI tools in the workplace significantly improves coding reusability” |
| Est24 | T3 | T8 vs C8 | Testability | full sample |  | association |  | Table 11 | In Task3, T3 versus C3 on Testability, for full sample | p. 22 ✓ “We find that using generative AI tools in the workplace significantly improves coding reusability and testability” |
| Est25 | T4 | T9 vs C9 | codes | full sample |  | ai_vs_no_ai |  |  | In Task4, T4 versus C4 on codes, for full sample | p. 23 ✓ “We reran our main analyses and found consistent results” |
| Est26 | T4 | T9 vs C9 | accuracy | full sample |  | ai_vs_no_ai |  |  | In Task4, T4 versus C4 on accuracy, for full sample | p. 23 ✓ “generative AI use significantly enhances developers’ coding performance across both simple and complex tasks.” |
| Est27 | T4 | T9 vs C9 | Maintainability | full sample |  | ai_vs_no_ai |  |  | In Task4, T4 versus C4 on Maintainability, for full sample | p. 24 ✓ “the use of AI was associated with decreased coding maintainability” |
| Est28 | T4 | T9 vs C9 | Technical_debt | full sample |  | ai_vs_no_ai |  |  | In Task4, T4 versus C4 on Technical_debt, for full sample | p. 24 ✓ “the use of AI was associated with decreased coding maintainability and increased technical debt” |
| Est29 | T4 | T9 vs C9 | time_coding | full sample |  | ai_vs_no_ai |  |  | In Task4, T4 versus C4 on time_coding, for full sample | p. 24 ✓ “We conducted t-tests to compare time differences between groups and found that participants using ChatGPT spent more time on multiple-choice questions but less time on coding tasks.” |
| Est30 | T4 | T9 vs C9 | time_mc | full sample |  | ai_vs_no_ai |  |  | In Task4, T4 versus C4 on time_mc, for full sample | p. 24 ✓ “found that participants using ChatGPT spent more time on multiple-choice questions” |
| Est31 | T4 | T9 vs C9 | time_total | full sample |  | ai_vs_no_ai |  |  | In Task4, T4 versus C4 on time_total, for full sample | p. 24 ✓ “the overall average time was longer for the ChatGPT group” |

## b. The exhibits as printed

### Table 1 (p. 9) — Variables and definitions

Cells found on the page: 3/3 (table_cells).

| Variables | Definitions |
|---|---|
| Treatmentit | Shows whether user i used GenAI tools on week t . |
| NumStoriesit | Represents the number of user stories completed by user i on week t. |
| LogNumStoriesit | Represents the log transformation with natural logarithm of the number of user stories completed by user i on week t. |
| Yearsofexperiencei | Represents the working experience of user i in the focal organization, measured by the number of years. |
| Educationi | Represents the education level of user i (=1, Master; =0, Bachelor). |
| Malei | Represents whether user i is a male (=1) or female (=0). |
| Stemi | Represents whether the major of user i is a STEM major (=1) or not (=0). |
| Fronti | Represents whether user i is a front-end or back-end developer. |

### Table 2 (p. 9) — Variable summary statistics.

Cells found on the page: 40/40 (table_cells).

| Variables | Obs | Mean | SD | Min | Max |
|---|---|---|---|---|---|
| Treatment | 5427 | 0.512 | 0.500 | 0 | 1.000 |
| NumStories | 5427 | 5.971 | 1.326 | 3.000 | 10.000 |
| LogNumStories | 5427 | 1.924 | 0.189 | 1.386 | 2.398 |
| Yearsofexperience | 5427 | 5.378 | 3.363 | 1.000 | 17.000 |
| Education | 5427 | 0.134 | 0.341 | 0 | 1.000 |
| Male | 5427 | 0.697 | 0.460 | 0 | 1.000 |
| Stem | 5427 | 0.821 | 0.383 | 0 | 1.000 |
| Front | 5427 | 0.343 | 0.475 | 0 | 1.000 |

*Notes:* Note : SD, standard deviation.

### Table 3 (p. 10) — Main identification strategy and robustness checks.

Cells found on the page: 0/0 (empty).

| Potential issues | Adopted methods | Findings |
|---|---|---|
| Unobserved time-varying confounders and treatment heterogeneity | IFEct and MC estimators | Main findings are robust. |
| Parallel trend assumption | Equivalence tests | It passes, and parallel trend is not violated. |
| Pre-trend over-fitting | Placebo test | There is no over-fitting in the pre- trend. |
| Self-selection on observable factors | CEM + DID | Main findings are robust. |
| False significance | Random implementation tests | False significance is not an issue. |

*Notes:* Notes : IFEct, interactive fixed effects counterfactual; MC, matrix completion; CEM, coarsened exact matching; DID, difference- in-differences.

### Table 4 (p. 10) — Estimation results of the baseline DID model.

Cells found on the page: 6/6 (table_cells).

| a | (1) NumStories | (2) LogNumStories |
|---|---|---|
| Treatment | 1.082*** | 0.158*** |
| Treatment (SE) | (0.05) | (0.01) |
| User fixed effects | Yes | Yes |
| Week fixed effects | Yes | Yes |
| Observations | 5427 | 5427 |

*Notes:* Note : a User cluster standard errors in parentheses. ***p < 0.01.

### Table 5 (p. 12) — Results of IFEct and MC estimators.

Cells found on the page: 12/12 (table_cells).

| Variables | (1) NumStories | (2) LogNumStories | (3) NumStories | (4) LogNumStories |
|---|---|---|---|---|
| Treatment | 1.852*** | 0.251*** | 1.421*** | 0.194*** |
| Treatment (SE) | (0.10) | (0.01) | (0.05) | (0.01) |
| User fixed effects | Yes | Yes | Yes | Yes |
| Week fixed effects | Yes | Yes | Yes | Yes |
| Observations | 5427 | 5427 | 5427 | 5427 |
| Estimator | IFEct | IFEct | MC | MC |

*Notes:* Note : a Standard errors in parentheses. ***p < 0.01.

### Table 6 (p. 16) — Sample characteristics.

Cells found on the page: 46/46 (table_cells).

| Category | Variable | Frequency | Percentage |
|---|---|---|---|
| Gender | Men | 133 | 52.6 |
| Gender | Women | 120 | 47.4 |
| Education (degree) | High school | 15 | 5.9 |
| Education (degree) | Undergraduate | 142 | 56.1 |
| Education (degree) | Master | 81 | 32.0 |
| Education (degree) | PhD/Doctoral degree | 7 | 2.8 |
| Education (degree) | Other | 8 | 3.2 |
| Age | 18 – 26 (Gen Z) | 68 | 26.9 |
| Age | 27 – 42 (Gen Y) | 126 | 49.8 |
| Age | 43 – 58 (Gen X) | 51 | 20.2 |
| Age | 59 – 77 (Baby Boomer) | 8 | 3.2 |
| Race | Asian | 50 | 19.8 |
| Race | Black | 49 | 19.4 |
| Race | Hispanic or Latin | 8 | 3.2 |
| Race | White | 139 | 54.9 |
| Race | Others | 7 | 2.8 |
| Marriage | Single, never married | 111 | 43.9 |
| Marriage | Married or domestic partnership | 136 | 53.8 |
| Marriage | Divorced | 6 | 2.4 |
| STEM | STEM | 206 | 81.4 |
| STEM | Others | 47 | 18.6 |

*Notes:* Notes : STEM, science, technology, engineering, and mathematics.

### Table 7 (p. 16) — Randomization checks.

Cells found on the page: 34/34 (table_cells).

| Group | N | Gender | Education | Age | Race | Marriage | STEM | Working_exp | Coding_freq |
|---|---|---|---|---|---|---|---|---|---|
| With GenAI usage | 120 | 0.56 | 0.35 | 1.98 | 0.54 | 0.54 | 0.77 | 6.64 | 1.80 |
| Without GenAI usage | 133 | 0.50 | 0.35 | 2.01 | 0.62 | 0.53 | 0.86 | 7.15 | 1.77 |
| T-value |  | 0.986 | 0.069 | -0.248 | -1.328 | 0.124 | -1.853 | -0.711 | 0.660 |
| P-value |  | 0.163 | 0.473 | 0.598 | 0.907 | 0.451 | 0.968 | 0.761 | 0.255 |

*Notes:* Note . Gender (Male = 1, Female = 0); Education (Master = 1, Others = 0); Age (18 – 26 = 1; 27 – 42 = 2; 43 – 58 = 3; 59 – 77 = 4; 78 or over = 5); Race (White = 1; Others = 0); Marriage (Married = 1; Others =0); STEM, science, technology, engineering, and mathematics (STEM major = 1; Others = 0); Working_exp (shorted for working experience with value range from 0-20 years); Coding_freq (shorted for coding frequency: Less than once a week = 1; Once a week = 2; Multiple times a week = 3).

### Table 8 (p. 17) — Impact of generative AI usage on coding performance.

Cells found on the page: 10/10 (table_cells).

|  | (1) #codes | (2) accuracy |
|---|---|---|
| ChatGPT assignment | 0.245*** | 0.264*** |
| ChatGPT assignment (SE) | (0.0703) | (0.0296) |
| Constant | 4.647*** | 0.649*** |
| Constant (SE) | (0.0642) | (0.0259) |
| Observations | 253 | 253 |

*Notes:* Note : Robust standard errors in parentheses. ***p < 0.01.

### Table 9 (p. 18) — The impact of cognitive load on coding performance.

Cells found on the page: 20/20 (table_cells).

|  | (1)a #codes | (2)a accuracy | (3)b #codes | (4)b accuracy |
|---|---|---|---|---|
| Cognitive load | -0.438*** | -0.0563 | -0.466*** | -0.0646 |
| Cognitive load (SE) | (0.1036) | (0.0453) | (0.0995) | (0.0436) |
| Constant | 4.979*** | 0.925*** | 5.039*** | 0.981*** |
| Constant (SE) | (0.0147) | (0.0143) | (0.1652) | (0.0977) |
| Controls | No | No | Yes | Yes |
| Observations | 120 | 120 | 120 | 120 |

*Notes:* Note : Robust standard errors in parentheses. ***p < 0.01. a Columns (1) and (2) represent the models without adding controls. b Columns (3) and (4) represent the models with adding controls.

### Table 10 (p. 20) — Impact of the way to use GenAI on coding performance.

Cells found on the page: 60/60 (table_cells).

**Panel Panel A. Direct acceptance**

**Panel A. Direct acceptance**
|  | –1 #codesb | –2 Accuracyb | –3 #codesc | –4 Accuracyc |
|---|---|---|---|---|
| Direct Acceptance | 0.265*** | -0.0302 | 0.251*** | -0.0266 |
| Direct Acceptance (SE) | -0.0636 | -0.029 | -0.0623 | -0.0278 |
| Constant | 4.735*** | 0.932*** | 4.845*** | 1.003*** |
| Constant (SE) | -0.0636 | -0.0217 | -0.1718 | -0.0961 |
| Controls | No | No | Yes | Yes |
| Observations | 120 | 120 | 120 | 120 |

**Panel Panel B. Adaptation**

**Panel B. Adaptation**
|  | –1 #codes | –2 accuracy | –3 #codes | –4 accuracy |
|---|---|---|---|---|
| Adaptation | -0.0215 | 0.0514* | -0.0282 | 0.0546* |
| Adaptation (SE) | -0.057 | -0.0305 | -0.058 | -0.0318 |
| Constant | 4.904*** | 0.885*** | 5.049*** | 0.982*** |
| Constant (SE) | -0.0412 | -0.0267 | -0.1788 | -0.0965 |
| Controls | No | No | Yes | Yes |
| Observations | 120 | 120 | 120 | 120 |

**Panel Panel C. Improving Codes**

**Panel C. Improving Codes**
|  | -1 #codes | -2 accuracy | -3 #codes | -4 accuracy |
|---|---|---|---|---|
| Improving | -0.114** | 0.101*** | -0.124** | 0.0878*** |
| Improving (SE) | -0.0518 | -0.0313 | -0.0575 | -0.0301 |
| Constant | 4.959*** | 0.854*** | 5.157*** | 0.905*** |
| Constant (SE) | -0.0285 | -0.0291 | -0.186 | -0.0966 |
| Controls | No | No | Yes | Yes |
| Observations | 120 | 120 | 120 | 120 |

**Panel Panel D. Ideation**

**Panel D. Ideation**
|  | -1 #codes | -2 accuracy | -3 #codes | -4 accuracy |
|---|---|---|---|---|
| Ideation | -0.0111 | 0.112** | -0.0165 | 0.101** |
| Ideation (SE) | -0.0646 | -0.0433 | -0.0596 | -0.0438 |
| Constant | 4.900*** | 0.830*** | 5.057*** | 0.933*** |
| Constant (SE) | -0.0552 | -0.0416 | -0.1769 | -0.095 |
| Controls | No | No | Yes | Yes |
| Observations | 120 | 120 | 120 | 120 |

**Panel Panel E. Debugging**

**Panel E. Debugging**
|  | -1 #codes | -2 accuracy | -3 #codes | -4 accuracy |
|---|---|---|---|---|
| Debugging | -0.278*** | 0.0752*** | -0.287*** | 0.0529** |
| Debugging (SE) | -0.0916 | -0.0224 | -0.0893 | -0.0232 |
| Constant | 4.957*** | 0.896*** | 5.146*** | 0.964*** |
| Constant (SE) | -0.0214 | -0.018 | -0.165 | -0.0969 |
| Controls | No | No | Yes | Yes |
| Observations | 120 | 120 | 120 | 120 |

*Notes:* Note : a Robust standard errors in parentheses. b Columns (1) and (2) represent the models without adding controls. c Columns (3) and (4) represent the models with adding controls. *p < 0.1. **p < 0.05. ***p < 0.01.

### Table 11 (p. 21) — The impact of GenAI usage in the workplace on coding quality.

Cells found on the page: 40/40 (table_cells).

|  | (1)b Reliability | (2)b Complexity | (3)b Reusability | (4)b Testability | (5)c Reliability | (6)c Complexity | (7)c Reusability | (8)c Testability |
|---|---|---|---|---|---|---|---|---|
| GenAI usage | -0.0125 | -0.0479 | 0.323*** | 0.361*** | -0.0405 | -0.0737 | 0.299*** | 0.342*** |
| GenAI usage (SE) | (0.1081) | (0.1013) | (0.1088) | (0.1231) | (0.1036) | (0.0993) | (0.1101) | (0.1204) |
| Constant | 4.045*** | 3.806*** | 4.000*** | 4.045*** | 3.604*** | 3.784*** | 3.693*** | 3.682*** |
| Constant (SE) | (0.0958) | (0.0854) | (0.0971) | (0.0958) | (0.2661) | (0.2789) | (0.2772) | (0.3105) |
| Controls | No | No | No | No | Yes | Yes | Yes | Yes |
| Observations | 253 | 253 | 253 | 253 | 253 | 253 | 253 | 253 |

*Notes:* Note : a Robust standard errors in parentheses. b Columns (1)-(4) represent the models without adding controls. c Columns (5)-(8) represent the models with adding controls. ***p < 0.01.

### Figure 1 (p. 12) — Parallel trend investigation.

Plots showing average differences between observed outcomes and predicted counterfactuals for IFEct and MC estimators over time relative to treatment.

### Figure 2 (p. 13) — Equivalence tests.

Equivalence tests for the parallel trends assumption.

### Figure 3 (p. 13) — Placebo tests.

Placebo tests to check for pre-trend overfitting.

### Figure 4 (p. 14) — ChatGPT interface design.

Screenshots of the ChatGPT interaction interface.

### Figure 5 (p. 15) — Experimental procedure.

Flowchart outlining the experimental procedure.

### Numbers stated in the text

- p. 3 ✓ “For example, Brynjolfsson et al. report a 14 percent productivity increase among customer support agents using GenAI tools [ 13 ].” — Productivity increase
- p. 3 ✓ “With the software development market projected to exceed USD$800 billion by 2027 [ 80 ], enhancing developer productivity through GenAI has become a strategic priority [ 11 ].” — Market size projection
- p. 7 ✓ “This company was established as a separate legal entity in 2022 through a spin-off.” — Year of spin-off
- p. 7 ✓ “It employs over 5,000 people and has experienced growth primarily driven by strategic mergers and acquisitions (M&A).” — Number of employees
- p. 7 ✓ “The company’s expertise spans digital platforms, cloud engineering, data and AI, metaverse integration, and digital talent transformation, generating an annual revenue of $500 million.” — Annual revenue
- p. 8 ✓ “To address our research questions, we collected coding-related data from the organization’s developers between September 1, 2023, and March 1, 2024.” — Data collection dates
- p. 8 ✓ “We organized it into a panel format comprising 201 developers observed over 27 weeks, and measured developers’ coding performance using the number of user stories completed.” — Sample size and duration
- p. 8 ✓ “From Table 2 , the mean value of the treatment variable is 0.512, indicating that 51.2 percent of observations (n = 5,427) involved the use of GenAI tools.” — Treatment variable mean and percentage
- p. 8 ✓ “The average number of user stories completed weekly is 5.971, with a corresponding log-transformed value of 1.924.” — Average user stories completed
- p. 8 ✓ “The variables for years of experience, education, male, STEM, and front- end development have mean values of 5.378, 0.134, 0.697, 0.821, and 0.343, respectively.” — Mean values of control variables
- p. 8 ✓ “These indicate that, on average, developers have 5.378 years of work experience, 13.4 percent hold a master’s degree, 69.7 percent are male, 82.1 percent majored in a STEM field, and 34.3 percent are front-end developers.” — Interpretations of control variable means
- p. 10 ✓ “Specifically, we find that GenAI usage results in an average increase of 1.082 user stories per week, representing a productivity boost of 18.12 percent (=1.082/5.971).” — Productivity boost from GenAI usage
- p. 10 ✓ “Extrapolated to the global IT market, this productivity gain translates to an estimated contribution of approximately US$0.906 trillion (18.12 percent of US$5 trillion, https://www.trade.gov/selectusa-software-and-information-technology-industry ) to the global GDP, further underscoring the substantive economic potential of GenAI adoption Table 3. Main identification strategy” — Estimated contribution to global GDP
- p. 12 ✓ “Following Lee et al. [ 48 ], Moghaddam and Djaladat [ 58 ], and Schlegal et al. [ 71 ], we adopt an equivalence margin of ±0.20 number of stories (around 5 percent of the mean of number of stories across pre-treated periods).” — Equivalence margin for equivalence tests
- p. 15 ✓ “For our randomized between-subjects experiment with two experimental conditions, we recruited over 222 developers from Prolific to achieve a statistical power of 0.98 with a medium effect size.” — Target sample size and statistical power
- p. 15 ✓ “Ultimately, we recruited 267 developers, of whom 253 passed the manipulation check, resulting in the final valid sample.” — Final valid sample size
- p. 15 ✓ “Participants were compensated US $1.50 for completing our ten-minute survey, and the payment was not contingent upon speed, accuracy, or any other performance criteria.” — Compensation and survey duration
- p. 16 ✓ “Table 6 shows that, among the 253 participants, gender distribution is binary, with men accounting for 52.6 percent and women 47.4 percent.” — Gender distribution of participants
- p. 17 ✓ “these two variables are as follows: #codes—4.76, 2, 5, and 0.59, respectively; accuracy—0.77, 0, 1, and 0.28, respectively” — Summary statistics for coding quantity and accuracy
- p. 22 ✓ “We collected 272 valid developers using the same process as Study 2.” — Sample size for complementary experiment
- p. 22 ✓ “Specifically, we recruited 100 developers via Prolific and asked them to rate the difficulty of each of the five questions.” — Sample size for pretest
- p. 22 ✓ “Comparing with the estimation results in Table 8 and Table 6.3, we also found suggestive evidence that the generative AI usage helps improve the developers’ coding quantity more for the more complex coding tasks (0.283 > 0.245), while it helps improve the developers’ coding accuracy more for the simple coding tasks (0.124 < 0.264).” — Comparison of GenAI impact across task complexity
- p. 23 ✓ “Additionally, we found that there are 11 respondents who said they have zero years of working experiences.” — Number of respondents with zero working experience
- p. 24 ✓ “Developers using GenAI complete an average of 1.082 additional user stories per week, representing an 18.12 percent productivity gain that is projected to add $0.906 trillion to global GDP based on the IT market size.” — Productivity gain and GDP projection
- p. 24 ✓ “Study 2 involves a randomized online experiment with 253 developers, 120 of whom used ChatGPT to solve five coding tasks.” — Sample size and treatment group size in Study 2
- p. 25 ✓ “This results in tangible performance improvements, including an 18.12 percent increase in productivity and a 26.4 percent gain in code accuracy.” — Productivity and accuracy improvements
- p. 27 ✓ “Developers using GenAI completed 18.12 percent more user stories per week and produced code with 26.4 percent greater accuracy.” — Performance improvements from GenAI

## c. The estimates mapped to the estimands

### Est1 — In Task1, T1 versus C1 on NumStories, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est1_1 | main | Table 4, col (1) NumStories, row Treatment | Difference-in-differences with two-way fixed effects (user and week) |  | 5.971 |  |  |  |  | 5427 | 1.082*** | 1.082 | difference_in_differences | user stories per week | 0.05 |  |  | *** |  | User | p. 10 ✓ “Treatment \| 1.082*** \| 0.158***” | p. 10 ✓ “Specifically, we find that GenAI usage results in an average increase of 1.082 user stories per week” |
| Est1_2 | robustness | Table 5, col (1) NumStories, row Treatment | Interactive fixed effects counterfactual (IFEct) estimator |  | 5.971 |  |  |  |  | 5427 | 1.852*** | 1.852 | regression_coefficient | user stories per week | 0.1 |  |  | *** |  |  | p. 12 ✓ “Treatment \| 1.852*** \| 0.251*** \| 1.421*** \| 0.194***” |  |
| Est1_3 | robustness | Table 5, col (3) NumStories, row Treatment | Matrix completion (MC) estimator |  | 5.971 |  |  |  |  | 5427 | 1.421*** | 1.421 | regression_coefficient | user stories per week | 0.05 |  |  | *** |  |  | p. 12 ✓ “Treatment \| 1.852*** \| 0.251*** \| 1.421*** \| 0.194***” |  |

*Why Est1_1 is the main estimate:* Baseline DID model in the main text

### Est2 — In Task1, T1 versus C1 on LogNumStories, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est2_1 | main | Table 4, col (2) LogNumStories, row Treatment | Difference-in-differences with two-way fixed effects (user and week) |  | 1.924 |  |  |  |  | 5427 | 0.158*** | 0.158 | difference_in_differences | log points | 0.01 |  |  | *** |  | User | p. 10 ✓ “Treatment \| 1.082*** \| 0.158***” |  |
| Est2_2 | robustness | Table 5, col (2) LogNumStories, row Treatment | Interactive fixed effects counterfactual (IFEct) estimator |  | 1.924 |  |  |  |  | 5427 | 0.251*** | 0.251 | regression_coefficient | log points | 0.01 |  |  | *** |  |  | p. 12 ✓ “Treatment \| 1.852*** \| 0.251*** \| 1.421*** \| 0.194***” |  |
| Est2_3 | robustness | Table 5, col (4) LogNumStories, row Treatment | Matrix completion (MC) estimator |  | 1.924 |  |  |  |  | 5427 | 0.194*** | 0.194 | regression_coefficient | log points | 0.01 |  |  | *** |  |  | p. 12 ✓ “Treatment \| 1.852*** \| 0.251*** \| 1.421*** \| 0.194***” |  |

*Why Est2_1 is the main estimate:* Baseline DID model in the main text

### Est3 — In Task2, T2 versus C2 on codes, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est3_1 | main | Table 8, col (1) #codes, row ChatGPT assignment | Regression model with ChatGPT assignment | 133 | 4.647 |  | 120 |  |  | 253 | 0.245*** | 0.245 | regression_coefficient | tasks | 0.0703 |  |  | *** |  |  | p. 17 ✓ “ChatGPT assignment \| 0.245***” |  |

*Why Est3_1 is the main estimate:* Main table for randomized experiment outcomes

### Est4 — In Task2, T2 versus C2 on accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est4_1 | main | Table 8, col (2) accuracy, row ChatGPT assignment | Regression model with ChatGPT assignment | 133 | 0.649 |  | 120 |  |  | 253 | 0.264*** | 0.264 | regression_coefficient | proportion | 0.0296 |  |  | *** |  |  | p. 17 ✓ “ChatGPT assignment \| 0.264***” |  |

*Why Est4_1 is the main estimate:* Main table for randomized experiment outcomes

### Est5 — In Task2, T2 versus C2 on codes, for fewer years of experience

*No estimate mapped.*

### Est6 — In Task2, T2 versus C2 on accuracy, for fewer years of experience

*No estimate mapped.*

### Est7 — In Task2, T2 versus C2 on codes, for more years of experience

*No estimate mapped.*

### Est8 — In Task2, T2 versus C2 on accuracy, for more years of experience

*No estimate mapped.*

### Est9 — In Task2, T2 versus C2 on codes, for fewer years of experience vs more years of experience

*No estimate mapped.*

### Est10 — In Task2, T2 versus C2 on accuracy, for fewer years of experience vs more years of experience

*No estimate mapped.*

### Est11 — In Task2, T2_DA versus C2_DA on codes, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est11_1 | main | Table 10, panel Panel A. Direct acceptance, col –1 #codesb, row Direct Acceptance | Regression without controls |  | 4.735 |  |  |  |  | 120 | 0.265*** | 0.265 | regression_coefficient | tasks | -0.0636 |  |  | *** |  |  | p. 20 ✓ “Direct Acceptance \| 0.265***” |  |
| Est11_2 | supporting | Table 10, panel Panel A. Direct acceptance, col –3 #codesc, row Direct Acceptance | Regression with controls |  | 4.845 |  |  |  |  | 120 | 0.251*** | 0.251 | regression_coefficient | tasks | -0.0623 |  |  | *** |  |  | p. 20 ✓ “Direct Acceptance 0.265” |  |

*Why Est11_1 is the main estimate:* Results section presents this as primary for the given usage style without controls

### Est12 — In Task2, T2_DA versus C2_DA on accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est12_1 | main | Table 10, panel Panel A. Direct acceptance, col –2 Accuracyb, row Direct Acceptance | Regression without controls |  | 0.932 |  |  |  |  | 120 | -0.0302 | -0.0302 | regression_coefficient | proportion | -0.029 |  |  |  |  |  | p. 20 ✓ “Direct Acceptance \| -0.0302” |  |
| Est12_2 | supporting | Table 10, panel Panel A. Direct acceptance, col –4 Accuracyc, row Direct Acceptance | Regression with controls |  | 1.003 |  |  |  |  | 120 | -0.0266 | -0.0266 | regression_coefficient | proportion | -0.0278 |  |  |  |  |  | p. 20 ✓ “Direct Acceptance 0.265*** -0.0302” |  |

*Why Est12_1 is the main estimate:* Results section presents this as primary for the given usage style without controls

### Est13 — In Task2, T2_Adapt versus C2_Adapt on codes, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est13_1 | main | Table 10, panel Panel B. Adaptation, col –1 #codes, row Adaptation | Regression without controls |  | 4.904 |  |  |  |  | 120 | -0.0215 | -0.0215 | regression_coefficient | tasks | -0.057 |  |  |  |  |  | p. 20 ✓ “Adaptation \| -0.0215” |  |
| Est13_2 | supporting | Table 10, panel Panel B. Adaptation, col –3 #codes, row Adaptation | Regression with controls |  | 5.049 |  |  |  |  | 120 | -0.0282 | -0.0282 | regression_coefficient | tasks | -0.058 |  |  |  |  |  | p. 20 ✓ “Adaptation \| -0.0282” |  |

*Why Est13_1 is the main estimate:* Results section presents this as primary for the given usage style without controls

### Est14 — In Task2, T2_Adapt versus C2_Adapt on accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est14_1 | main | Table 10, panel Panel B. Adaptation, col –2 accuracy, row Adaptation | Regression without controls |  | 0.885 |  |  |  |  | 120 | 0.0514* | 0.0514 | regression_coefficient | proportion | -0.0305 |  |  | * |  |  | p. 20 ✓ “Adaptation \| 0.0514*” |  |
| Est14_2 | supporting | Table 10, panel Panel B. Adaptation, col –4 accuracy, row Adaptation | Regression with controls |  | 0.982 |  |  |  |  | 120 | 0.0546* | 0.0546 | regression_coefficient | proportion | -0.0318 |  |  | * |  |  | p. 20 ✓ “Adaptation \| 0.0546*” |  |

*Why Est14_1 is the main estimate:* Results section presents this as primary for the given usage style without controls

### Est15 — In Task2, T2_Improve versus C2_Improve on codes, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est15_1 | main | Table 10, panel Panel C. Improving Codes, col -1 #codes, row Improving | Regression without controls |  | 4.959 |  |  |  |  | 120 | -0.114** | -0.114 | regression_coefficient | tasks | -0.0518 |  |  | ** |  |  | p. 20 ✓ “Improving \| -0.114**” |  |
| Est15_2 | supporting | Table 10, panel Panel C. Improving Codes, col -3 #codes, row Improving | Regression with controls |  | 5.157 |  |  |  |  | 120 | -0.124** | -0.124 | regression_coefficient | tasks | -0.0575 |  |  | ** |  |  | p. 20 ✓ “Improving \| -0.124**” |  |

*Why Est15_1 is the main estimate:* Results section presents this as primary for the given usage style without controls

### Est16 — In Task2, T2_Improve versus C2_Improve on accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est16_1 | main | Table 10, panel Panel C. Improving Codes, col -2 accuracy, row Improving | Regression without controls |  | 0.854 |  |  |  |  | 120 | 0.101*** | 0.101 | regression_coefficient | proportion | -0.0313 |  |  | *** |  |  | p. 20 ✓ “Improving \| 0.101***” |  |
| Est16_2 | supporting | Table 10, panel Panel C. Improving Codes, col -4 accuracy, row Improving | Regression with controls |  | 0.905 |  |  |  |  | 120 | 0.0878*** | 0.0878 | regression_coefficient | proportion | -0.0301 |  |  | *** |  |  | p. 20 ✓ “Improving \| 0.0878***” |  |

*Why Est16_1 is the main estimate:* Results section presents this as primary for the given usage style without controls

### Est17 — In Task2, T2_Idea versus C2_Idea on codes, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est17_1 | main | Table 10, panel Panel D. Ideation, col -1 #codes, row Ideation | Regression without controls |  | 4.9 |  |  |  |  | 120 | -0.0111 | -0.0111 | regression_coefficient | tasks | -0.0646 |  |  |  |  |  | p. 20 ✓ “Ideation \| -0.0111” |  |
| Est17_2 | supporting | Table 10, panel Panel D. Ideation, col -3 #codes, row Ideation | Regression with controls |  | 5.057 |  |  |  |  | 120 | -0.0165 | -0.0165 | regression_coefficient | tasks | -0.0596 |  |  |  |  |  | p. 20 ✓ “Ideation \| -0.0165” |  |

*Why Est17_1 is the main estimate:* Results section presents this as primary for the given usage style without controls

### Est18 — In Task2, T2_Idea versus C2_Idea on accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est18_1 | main | Table 10, panel Panel D. Ideation, col -2 accuracy, row Ideation | Regression without controls |  | 0.83 |  |  |  |  | 120 | 0.112** | 0.112 | regression_coefficient | proportion | -0.0433 |  |  | ** |  |  | p. 20 ✓ “Ideation \| 0.112**” |  |
| Est18_2 | supporting | Table 10, panel Panel D. Ideation, col -4 accuracy, row Ideation | Regression with controls |  | 0.933 |  |  |  |  | 120 | 0.101** | 0.101 | regression_coefficient | proportion | -0.0438 |  |  | ** |  |  | p. 20 ✓ “Ideation \| 0.101**” |  |

*Why Est18_1 is the main estimate:* Results section presents this as primary for the given usage style without controls

### Est19 — In Task2, T2_Debug versus C2_Debug on codes, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est19_1 | main | Table 10, panel Panel E. Debugging, col -1 #codes, row Debugging | Regression without controls |  | 4.957 |  |  |  |  | 120 | -0.278*** | -0.278 | regression_coefficient | tasks | -0.0916 |  |  | *** |  |  | p. 20 ✓ “Debugging \| -0.278***” |  |
| Est19_2 | supporting | Table 10, panel Panel E. Debugging, col -3 #codes, row Debugging | Regression with controls |  | 5.146 |  |  |  |  | 120 | -0.287*** | -0.287 | regression_coefficient | tasks | -0.0893 |  |  | *** |  |  | p. 20 ✓ “Debugging \| -0.287***” |  |

*Why Est19_1 is the main estimate:* Results section presents this as primary for the given usage style without controls

### Est20 — In Task2, T2_Debug versus C2_Debug on accuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est20_1 | main | Table 10, panel Panel E. Debugging, col -2 accuracy, row Debugging | Regression without controls |  | 0.896 |  |  |  |  | 120 | 0.0752*** | 0.0752 | regression_coefficient | proportion | -0.0224 |  |  | *** |  |  | p. 20 ✓ “Debugging \| 0.0752***” |  |
| Est20_2 | supporting | Table 10, panel Panel E. Debugging, col -4 accuracy, row Debugging | Regression with controls |  | 0.964 |  |  |  |  | 120 | 0.0529** | 0.0529 | regression_coefficient | proportion | -0.0232 |  |  | ** |  |  | p. 20 ✓ “Debugging \| 0.0529**” |  |

*Why Est20_1 is the main estimate:* Results section presents this as primary for the given usage style without controls

### Est21 — In Task3, T3 versus C3 on Reliability, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est21_1 | main | Table 11, col (1)b Reliability, row GenAI usage | Regression without controls |  | 4.045 |  |  |  |  | 253 | -0.0125 | -0.0125 | regression_coefficient | scale points | 0.1081 |  |  |  |  |  | p. 21 ✓ “GenAI usage \| -0.0125” |  |
| Est21_2 | supporting | Table 11, col (5)c Reliability, row GenAI usage | Regression with controls |  | 3.604 |  |  |  |  | 253 | -0.0405 | -0.0405 | regression_coefficient | scale points | 0.1036 |  |  |  |  |  | p. 21 ✓ “GenAI usage \| -0.0405” |  |

*Why Est21_1 is the main estimate:* First column in the table of the outcome

### Est22 — In Task3, T3 versus C3 on Complexity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est22_1 | main | Table 11, col (2)b Complexity, row GenAI usage | Regression without controls |  | 3.806 |  |  |  |  | 253 | -0.0479 | -0.0479 | regression_coefficient | scale points | 0.1013 |  |  |  |  |  | p. 21 ✓ “GenAI usage \| -0.0479” |  |
| Est22_2 | supporting | Table 11, col (6)c Complexity, row GenAI usage | Regression with controls |  | 3.784 |  |  |  |  | 253 | -0.0737 | -0.0737 | regression_coefficient | scale points | 0.0993 |  |  |  |  |  | p. 21 ✓ “GenAI usage \| -0.0737” |  |

*Why Est22_1 is the main estimate:* First column in the table of the outcome

### Est23 — In Task3, T3 versus C3 on Reusability, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est23_1 | main | Table 11, col (3)b Reusability, row GenAI usage | Regression without controls |  | 4.0 |  |  |  |  | 253 | 0.323*** | 0.323 | regression_coefficient | scale points | 0.1088 |  |  | *** |  |  | p. 21 ✓ “GenAI usage \| 0.323***” |  |
| Est23_2 | supporting | Table 11, col (7)c Reusability, row GenAI usage | Regression with controls |  | 3.693 |  |  |  |  | 253 | 0.299*** | 0.299 | regression_coefficient | scale points | 0.1101 |  |  | *** |  |  | p. 21 ✓ “GenAI usage \| 0.299***” |  |

*Why Est23_1 is the main estimate:* First column in the table of the outcome

### Est24 — In Task3, T3 versus C3 on Testability, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est24_1 | main | Table 11, col (4)b Testability, row GenAI usage | Regression without controls |  | 4.045 |  |  |  |  | 253 | 0.361*** | 0.361 | regression_coefficient | scale points | 0.1231 |  |  | *** |  |  | p. 21 ✓ “GenAI usage \| 0.361***” |  |
| Est24_2 | supporting | Table 11, col (8)c Testability, row GenAI usage | Regression with controls |  | 3.682 |  |  |  |  | 253 | 0.342*** | 0.342 | regression_coefficient | scale points | 0.1204 |  |  | *** |  |  | p. 21 ✓ “GenAI usage \| 0.342***” |  |

*Why Est24_1 is the main estimate:* First column in the table of the outcome

### Est25 — In Task4, T4 versus C4 on codes, for full sample

*No estimate mapped.*

### Est26 — In Task4, T4 versus C4 on accuracy, for full sample

*No estimate mapped.*

### Est27 — In Task4, T4 versus C4 on Maintainability, for full sample

*No estimate mapped.*

### Est28 — In Task4, T4 versus C4 on Technical_debt, for full sample

*No estimate mapped.*

### Est29 — In Task4, T4 versus C4 on time_coding, for full sample

*No estimate mapped.*

### Est30 — In Task4, T4 versus C4 on time_mc, for full sample

*No estimate mapped.*

### Est31 — In Task4, T4 versus C4 on time_total, for full sample

*No estimate mapped.*

### Estimands without a number

- Est5: Estimation results for the fewer years of experience subgroup are reported in the online appendix (Table 5.2)
- Est6: Estimation results for the fewer years of experience subgroup are reported in the online appendix (Table 5.2)
- Est7: Estimation results for the more years of experience subgroup are reported in the online appendix (Table 5.2)
- Est8: Estimation results for the more years of experience subgroup are reported in the online appendix (Table 5.2)
- Est9: Estimation results for the interaction are reported in the online appendix (Table 5.2)
- Est10: Estimation results for the interaction are reported in the online appendix (Table 5.2)
- Est25: Estimation results for the complementary experiment (Task 4) are reported in the online appendix (Table 6.3)
- Est26: Estimation results for the complementary experiment (Task 4) are reported in the online appendix (Table 6.3)
- Est27: Estimation results for the complementary experiment (Task 4) are reported in the online appendix
- Est28: Estimation results for the complementary experiment (Task 4) are reported in the online appendix
- Est29: Estimation results for the complementary experiment (Task 4) are reported in the online appendix
- Est30: Estimation results for the complementary experiment (Task 4) are reported in the online appendix
- Est31: Estimation results for the complementary experiment (Task 4) are reported in the online appendix

### Effect estimates in the exhibits that belong to no estimand

- Table 9, column (1)a #codes, row Cognitive load: Effect of cognitive load on the number of coding tasks completed, without controls
- Table 9, column (2)a accuracy, row Cognitive load: Effect of cognitive load on coding accuracy, without controls
- Table 9, column (3)b #codes, row Cognitive load: Effect of cognitive load on the number of coding tasks completed, with controls
- Table 9, column (4)b accuracy, row Cognitive load: Effect of cognitive load on coding accuracy, with controls

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "quasi_experiment" (p. 8 ✓) |
| identification_strategy | "difference_in_differences" (p. 8 ✓) |
| experimental_design | "within_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["private_admin_data", "experimental_data"] (p. 8 ✓) |
| period_start_year | 2023 (p. 8 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 8 ✓) |
| period_end_month | 3 |
| sample_size | 272 (p. 22 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 15 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper includes two main studies: Study 1 is a field study with a quasi-experimental setting (DID) using proprietary panel data; Study 2 is an online randomized controlled experiment on Prolific. A complementary online experiment (Study 4 equivalent) is also run on 272 developers." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Workplace coding" |
| task_label | "programming" (p. 8 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Observed workplace task evaluated by user stories completed per week." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without GenAI usage" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "201 developers" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 7 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Did not use GenAI tools during the week." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With GenAI usage" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "201 developers" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["US"] (p. 7 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Used GenAI tools (GitHub Copilot, ChatGPT, Gemini)." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot, ChatGPT, and Gemini" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 11 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "observed_usage" (p. 8 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Online coding experiment" |
| task_label | "programming" (p. 14 ✓) |
| soc_major_group | "15" (p. 14 ✓) |
| task_structure | "closed" (p. 16 ✓) |
| task_embodiment | "remote" (p. 14 ✓) |
| task_notes | "Five coding tasks in an online Qualtrics survey." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Without ChatGPT" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 15 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | 133 (p. 16 ✓) |
| arm_description | "No access to ChatGPT interface, restricted from copying and pasting to avoid external GenAI use." (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "With ChatGPT" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | 120 (p. 16 ✓) |
| arm_description | "Provided with a ChatGPT interaction interface to ask coding-related queries." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✗) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "ChatGPT users without direct acceptance" |
| is_baseline | true |
| control_type | "other" (p. 19 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Did not use direct acceptance style." (p. 19 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "ChatGPT users with direct acceptance" |
| is_baseline | false |
| control_type | null (p. 19 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Direct acceptance of content or coding suggestions." (p. 19 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "ChatGPT users without adaptation" |
| is_baseline | true |
| control_type | "other" (p. 19 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Did not use adaptation style." (p. 19 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "ChatGPT users with adaptation" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Adaptation/modification of content or coding suggestions." (p. 20 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "ChatGPT users without improving codes" |
| is_baseline | true |
| control_type | "other" (p. 19 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Did not use improving style." (p. 19 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "ChatGPT users with improving codes" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Using generative AI as a tool for improving or correcting code." (p. 20 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "ChatGPT users without ideation" |
| is_baseline | true |
| control_type | "other" (p. 19 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Did not use ideation style." (p. 19 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "ChatGPT users with ideation" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Using generative AI to generate general ideas." (p. 20 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "ChatGPT users without debugging" |
| is_baseline | true |
| control_type | "other" (p. 19 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 19 ✓) |
| arm_description | "Did not use debugging style." (p. 19 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "ChatGPT users with debugging" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Using generative AI to debug code." (p. 20 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "observed_usage" (p. 18 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Workplace coding (self-reported)" |
| task_label | "programming" (p. 21 ✓) |
| soc_major_group | "15" (p. 21 ✓) |
| task_structure | "open_ended" (p. 21 ✓) |
| task_embodiment | "remote" (p. 21 ✓) |
| task_notes | "Self-reported quality of regular workplace coding tasks from Prolific participants." |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Without workplace GenAI usage" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 21 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 21 ✓) |
| arm_description | "Did not use GenAI in the workplace." (p. 21 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 21 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "With workplace GenAI usage" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "253 participants" (p. 16 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Used generative AI tools in the workplace over the last week." (p. 16 ✓) |
| arm_notes | null |
| ai_model | "generative AI tools" (p. 21 ✓) |
| ai_role | "open_ended_assistance" (p. 21 ✓) |
| ai_use_required | "optional" (p. 21 ✓) |
| is_agentic | false (p. 21 ✓) |
| ai_measure | "observed_usage" (p. 21 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Complementary online coding experiment" |
| task_label | "programming" (p. 22 ✓) |
| soc_major_group | "15" (p. 22 ✓) |
| task_structure | "closed" (p. 22 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | "Complementary study with harder tasks." |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Without ChatGPT (complex tasks)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 23 ✓) |
| sample_population | "272 valid developers" (p. 22 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 22 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["online, unspecified"] (p. 22 ✓) |
| n_arm | null (p. 23 ✓) |
| arm_description | "No access to ChatGPT for complex tasks." (p. 23 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "With ChatGPT (complex tasks)" |
| is_baseline | false |
| control_type | null (p. 23 ✓) |
| sample_population | "272 valid developers" (p. 22 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 22 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 22 ✓) |
| countries | ["online, unspecified"] (p. 22 ✓) |
| n_arm | null (p. 23 ✓) |
| arm_description | "Provided with ChatGPT for complex tasks." (p. 23 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✗) |

## The assembled record and its checks

4 task(s), 18 arm(s), 54 result row(s) (18 reference-arm rows, 36 marked main). Quotes found: 350/352.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Number of user stories completed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) NumStories, row Treatment |
| T1 | T1 | C | Number of user stories completed | full sample |  | main | ✓ |  |  |  | 1.082*** | 0.05 | *** | Table 4, col (1) NumStories, row Treatment |
| T1 | T1 | C | Number of user stories completed | full sample |  | robustness |  |  |  |  | 1.852*** | 0.1 | *** | Table 5, col (1) NumStories, row Treatment |
| T1 | T1 | C | Number of user stories completed | full sample |  | robustness |  |  |  |  | 1.421*** | 0.05 | *** | Table 5, col (3) NumStories, row Treatment |
| T1 | C |  | Log of number of user stories completed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (2) LogNumStories, row Treatment |
| T1 | T1 | C | Log of number of user stories completed | full sample |  | main | ✓ |  |  |  | 0.158*** | 0.01 | *** | Table 4, col (2) LogNumStories, row Treatment |
| T1 | T1 | C | Log of number of user stories completed | full sample |  | robustness |  |  |  |  | 0.251*** | 0.01 | *** | Table 5, col (2) LogNumStories, row Treatment |
| T1 | T1 | C | Log of number of user stories completed | full sample |  | robustness |  |  |  |  | 0.194*** | 0.01 | *** | Table 5, col (4) LogNumStories, row Treatment |
| T2 | C2 |  | Number of coding tasks completed | full sample |  | reference | ✓ | 133 | 4.647 |  |  |  |  | Table 8, col (1) #codes, row ChatGPT assignment |
| T2 | T2 | C2 | Number of coding tasks completed | full sample |  | main | ✓ | 120 |  |  | 0.245*** | 0.0703 | *** | Table 8, col (1) #codes, row ChatGPT assignment |
| T2 | C2 |  | Percentage of correct answers | full sample |  | reference | ✓ | 133 | 0.649 |  |  |  |  | Table 8, col (2) accuracy, row ChatGPT assignment |
| T2 | T2 | C2 | Percentage of correct answers | full sample |  | main | ✓ | 120 |  |  | 0.264*** | 0.0296 | *** | Table 8, col (2) accuracy, row ChatGPT assignment |
| T2 | C3 |  | Number of coding tasks completed | full sample |  | reference | ✓ |  | 4.735 |  |  |  |  | Table 10, panel Panel A. Direct acceptance, col –1 #codesb, row Direct Acceptance |
| T2 | T3 | C3 | Number of coding tasks completed | full sample |  | main | ✓ |  |  |  | 0.265*** | -0.0636 | *** | Table 10, panel Panel A. Direct acceptance, col –1 #codesb, row Direct Acceptance |
| T2 | T3 | C3 | Number of coding tasks completed | full sample |  | supporting |  |  |  |  | 0.251*** | -0.0623 | *** | Table 10, panel Panel A. Direct acceptance, col –3 #codesc, row Direct Acceptance |
| T2 | C3 |  | Percentage of correct answers | full sample |  | reference | ✓ |  | 0.932 |  |  |  |  | Table 10, panel Panel A. Direct acceptance, col –2 Accuracyb, row Direct Acceptance |
| T2 | T3 | C3 | Percentage of correct answers | full sample |  | main | ✓ |  |  |  | -0.0302 | -0.029 |  | Table 10, panel Panel A. Direct acceptance, col –2 Accuracyb, row Direct Acceptance |
| T2 | T3 | C3 | Percentage of correct answers | full sample |  | supporting |  |  |  |  | -0.0266 | -0.0278 |  | Table 10, panel Panel A. Direct acceptance, col –4 Accuracyc, row Direct Acceptance |
| T2 | C4 |  | Number of coding tasks completed | full sample |  | reference | ✓ |  | 4.904 |  |  |  |  | Table 10, panel Panel B. Adaptation, col –1 #codes, row Adaptation |
| T2 | T4 | C4 | Number of coding tasks completed | full sample |  | main | ✓ |  |  |  | -0.0215 | -0.057 |  | Table 10, panel Panel B. Adaptation, col –1 #codes, row Adaptation |
| T2 | T4 | C4 | Number of coding tasks completed | full sample |  | supporting |  |  |  |  | -0.0282 | -0.058 |  | Table 10, panel Panel B. Adaptation, col –3 #codes, row Adaptation |
| T2 | C4 |  | Percentage of correct answers | full sample |  | reference | ✓ |  | 0.885 |  |  |  |  | Table 10, panel Panel B. Adaptation, col –2 accuracy, row Adaptation |
| T2 | T4 | C4 | Percentage of correct answers | full sample |  | main | ✓ |  |  |  | 0.0514* | -0.0305 | * | Table 10, panel Panel B. Adaptation, col –2 accuracy, row Adaptation |
| T2 | T4 | C4 | Percentage of correct answers | full sample |  | supporting |  |  |  |  | 0.0546* | -0.0318 | * | Table 10, panel Panel B. Adaptation, col –4 accuracy, row Adaptation |
| T2 | C5 |  | Number of coding tasks completed | full sample |  | reference | ✓ |  | 4.959 |  |  |  |  | Table 10, panel Panel C. Improving Codes, col -1 #codes, row Improving |
| T2 | T5 | C5 | Number of coding tasks completed | full sample |  | main | ✓ |  |  |  | -0.114** | -0.0518 | ** | Table 10, panel Panel C. Improving Codes, col -1 #codes, row Improving |
| T2 | T5 | C5 | Number of coding tasks completed | full sample |  | supporting |  |  |  |  | -0.124** | -0.0575 | ** | Table 10, panel Panel C. Improving Codes, col -3 #codes, row Improving |
| T2 | C5 |  | Percentage of correct answers | full sample |  | reference | ✓ |  | 0.854 |  |  |  |  | Table 10, panel Panel C. Improving Codes, col -2 accuracy, row Improving |
| T2 | T5 | C5 | Percentage of correct answers | full sample |  | main | ✓ |  |  |  | 0.101*** | -0.0313 | *** | Table 10, panel Panel C. Improving Codes, col -2 accuracy, row Improving |
| T2 | T5 | C5 | Percentage of correct answers | full sample |  | supporting |  |  |  |  | 0.0878*** | -0.0301 | *** | Table 10, panel Panel C. Improving Codes, col -4 accuracy, row Improving |
| T2 | C6 |  | Number of coding tasks completed | full sample |  | reference | ✓ |  | 4.9 |  |  |  |  | Table 10, panel Panel D. Ideation, col -1 #codes, row Ideation |
| T2 | T6 | C6 | Number of coding tasks completed | full sample |  | main | ✓ |  |  |  | -0.0111 | -0.0646 |  | Table 10, panel Panel D. Ideation, col -1 #codes, row Ideation |
| T2 | T6 | C6 | Number of coding tasks completed | full sample |  | supporting |  |  |  |  | -0.0165 | -0.0596 |  | Table 10, panel Panel D. Ideation, col -3 #codes, row Ideation |
| T2 | C6 |  | Percentage of correct answers | full sample |  | reference | ✓ |  | 0.83 |  |  |  |  | Table 10, panel Panel D. Ideation, col -2 accuracy, row Ideation |
| T2 | T6 | C6 | Percentage of correct answers | full sample |  | main | ✓ |  |  |  | 0.112** | -0.0433 | ** | Table 10, panel Panel D. Ideation, col -2 accuracy, row Ideation |
| T2 | T6 | C6 | Percentage of correct answers | full sample |  | supporting |  |  |  |  | 0.101** | -0.0438 | ** | Table 10, panel Panel D. Ideation, col -4 accuracy, row Ideation |
| T2 | C7 |  | Number of coding tasks completed | full sample |  | reference | ✓ |  | 4.957 |  |  |  |  | Table 10, panel Panel E. Debugging, col -1 #codes, row Debugging |
| T2 | T7 | C7 | Number of coding tasks completed | full sample |  | main | ✓ |  |  |  | -0.278*** | -0.0916 | *** | Table 10, panel Panel E. Debugging, col -1 #codes, row Debugging |
| T2 | T7 | C7 | Number of coding tasks completed | full sample |  | supporting |  |  |  |  | -0.287*** | -0.0893 | *** | Table 10, panel Panel E. Debugging, col -3 #codes, row Debugging |
| T2 | C7 |  | Percentage of correct answers | full sample |  | reference | ✓ |  | 0.896 |  |  |  |  | Table 10, panel Panel E. Debugging, col -2 accuracy, row Debugging |
| T2 | T7 | C7 | Percentage of correct answers | full sample |  | main | ✓ |  |  |  | 0.0752*** | -0.0224 | *** | Table 10, panel Panel E. Debugging, col -2 accuracy, row Debugging |
| T2 | T7 | C7 | Percentage of correct answers | full sample |  | supporting |  |  |  |  | 0.0529** | -0.0232 | ** | Table 10, panel Panel E. Debugging, col -4 accuracy, row Debugging |
| T3 | C8 |  | Self-evaluated reliability of code | full sample |  | reference | ✓ |  | 4.045 |  |  |  |  | Table 11, col (1)b Reliability, row GenAI usage |
| T3 | T8 | C8 | Self-evaluated reliability of code | full sample |  | main | ✓ |  |  |  | -0.0125 | 0.1081 |  | Table 11, col (1)b Reliability, row GenAI usage |
| T3 | T8 | C8 | Self-evaluated reliability of code | full sample |  | supporting |  |  |  |  | -0.0405 | 0.1036 |  | Table 11, col (5)c Reliability, row GenAI usage |
| T3 | C8 |  | Self-evaluated complexity of code | full sample |  | reference | ✓ |  | 3.806 |  |  |  |  | Table 11, col (2)b Complexity, row GenAI usage |
| T3 | T8 | C8 | Self-evaluated complexity of code | full sample |  | main | ✓ |  |  |  | -0.0479 | 0.1013 |  | Table 11, col (2)b Complexity, row GenAI usage |
| T3 | T8 | C8 | Self-evaluated complexity of code | full sample |  | supporting |  |  |  |  | -0.0737 | 0.0993 |  | Table 11, col (6)c Complexity, row GenAI usage |
| T3 | C8 |  | Self-evaluated reusability of code | full sample |  | reference | ✓ |  | 4.0 |  |  |  |  | Table 11, col (3)b Reusability, row GenAI usage |
| T3 | T8 | C8 | Self-evaluated reusability of code | full sample |  | main | ✓ |  |  |  | 0.323*** | 0.1088 | *** | Table 11, col (3)b Reusability, row GenAI usage |
| T3 | T8 | C8 | Self-evaluated reusability of code | full sample |  | supporting |  |  |  |  | 0.299*** | 0.1101 | *** | Table 11, col (7)c Reusability, row GenAI usage |
| T3 | C8 |  | Self-evaluated testability of code | full sample |  | reference | ✓ |  | 4.045 |  |  |  |  | Table 11, col (4)b Testability, row GenAI usage |
| T3 | T8 | C8 | Self-evaluated testability of code | full sample |  | main | ✓ |  |  |  | 0.361*** | 0.1231 | *** | Table 11, col (4)b Testability, row GenAI usage |
| T3 | T8 | C8 | Self-evaluated testability of code | full sample |  | supporting |  |  |  |  | 0.342*** | 0.1204 | *** | Table 11, col (8)c Testability, row GenAI usage |

### Checks: 40 failing, 190 warnings

- **fail** `tasks[1].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 14): "provided with a ChatGPT interaction interface"
- **fail** `tasks[3].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 14): "provided with a ChatGPT interaction interface"
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 4.647 does not appear in its quote
- **fail** `tasks[1].results[2].stats:mean` number_not_in_quote: mean = 0.649 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = 4.735 does not appear in its quote
- **fail** `tasks[1].results[6].effect:effect_value` number_not_in_quote: effect_value = 0.251 does not appear in its quote
- **fail** `tasks[1].results[7].stats:mean` number_not_in_quote: mean = 0.932 does not appear in its quote
- **fail** `tasks[1].results[9].effect:effect_value` number_not_in_quote: effect_value = -0.0266 does not appear in its quote
- **fail** `tasks[1].results[10].stats:mean` number_not_in_quote: mean = 4.904 does not appear in its quote
- **fail** `tasks[1].results[13].stats:mean` number_not_in_quote: mean = 0.885 does not appear in its quote
- **fail** `tasks[1].results[16].stats:mean` number_not_in_quote: mean = 4.959 does not appear in its quote
- **fail** `tasks[1].results[19].stats:mean` number_not_in_quote: mean = 0.854 does not appear in its quote
- **fail** `tasks[1].results[22].stats:mean` number_not_in_quote: mean = 4.9 does not appear in its quote
- **fail** `tasks[1].results[25].stats:mean` number_not_in_quote: mean = 0.83 does not appear in its quote
- **fail** `tasks[1].results[28].stats:mean` number_not_in_quote: mean = 4.957 does not appear in its quote
- **fail** `tasks[1].results[31].stats:mean` number_not_in_quote: mean = 0.896 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 4.045 does not appear in its quote
- **fail** `tasks[2].results[3].stats:mean` number_not_in_quote: mean = 3.806 does not appear in its quote
- **fail** `tasks[2].results[6].stats:mean` number_not_in_quote: mean = 4.0 does not appear in its quote
- **fail** `tasks[2].results[9].stats:mean` number_not_in_quote: mean = 4.045 does not appear in its quote
- **fail** `tasks[1].results[5].se` se_nonpositive: se = -0.0636
- **fail** `tasks[1].results[6].se` se_nonpositive: se = -0.0623
- **fail** `tasks[1].results[8].se` se_nonpositive: se = -0.029
- **fail** `tasks[1].results[9].se` se_nonpositive: se = -0.0278
- **fail** `tasks[1].results[11].se` se_nonpositive: se = -0.057
- **fail** `tasks[1].results[12].se` se_nonpositive: se = -0.058
- **fail** `tasks[1].results[14].se` se_nonpositive: se = -0.0305
- **fail** `tasks[1].results[15].se` se_nonpositive: se = -0.0318
- **fail** `tasks[1].results[17].se` se_nonpositive: se = -0.0518
- **fail** `tasks[1].results[18].se` se_nonpositive: se = -0.0575
- **fail** `tasks[1].results[20].se` se_nonpositive: se = -0.0313
- **fail** `tasks[1].results[21].se` se_nonpositive: se = -0.0301
- **fail** `tasks[1].results[23].se` se_nonpositive: se = -0.0646
- **fail** `tasks[1].results[24].se` se_nonpositive: se = -0.0596
- **fail** `tasks[1].results[26].se` se_nonpositive: se = -0.0433
- **fail** `tasks[1].results[27].se` se_nonpositive: se = -0.0438
- **fail** `tasks[1].results[29].se` se_nonpositive: se = -0.0916
- **fail** `tasks[1].results[30].se` se_nonpositive: se = -0.0893
- **fail** `tasks[1].results[32].se` se_nonpositive: se = -0.0224
- **fail** `tasks[1].results[33].se` se_nonpositive: se = -0.0232
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 5427 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 5427 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 5427 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 5427 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 5427 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 5427 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[1].results[0].stats:n` number_on_page_not_in_quote: n = 133 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 253 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.0703 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].stats:n` number_on_page_not_in_quote: n = 133 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 253 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.0296 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = -0.0636 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:se` number_on_page_not_in_quote: se = -0.0623 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = -0.029 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = -0.0278 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:se` number_on_page_not_in_quote: se = -0.057 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:se` number_on_page_not_in_quote: se = -0.058 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:se` number_on_page_not_in_quote: se = -0.0305 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:se` number_on_page_not_in_quote: se = -0.0318 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:se` number_on_page_not_in_quote: se = -0.0518 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:se` number_on_page_not_in_quote: se = -0.0575 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].effect:se` number_on_page_not_in_quote: se = -0.0313 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:se` number_on_page_not_in_quote: se = -0.0301 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:se` number_on_page_not_in_quote: se = -0.0646 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].effect:se` number_on_page_not_in_quote: se = -0.0596 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].effect:se` number_on_page_not_in_quote: se = -0.0433 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:se` number_on_page_not_in_quote: se = -0.0438 is on the cited page but not in the quote
- **warn** `tasks[1].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[29].effect:se` number_on_page_not_in_quote: se = -0.0916 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].effect:se` number_on_page_not_in_quote: se = -0.0893 is on the cited page but not in the quote
- **warn** `tasks[1].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[32].effect:se` number_on_page_not_in_quote: se = -0.0224 is on the cited page but not in the quote
- **warn** `tasks[1].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[33].effect:se` number_on_page_not_in_quote: se = -0.0232 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 18 of 18; outcomes 13 of 13
- estimands: 31 in both runs, 0 only here, 0 only in r2
- estimates: 36 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 16/16, arms 143/144
- design cells over 0 runs and the primary: 144 agree, 18 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'quasi_experiment' by 2 of 3 readings; also observational (1)
- `tasks[0].arms[1].ai_measure`: 'observed_usage' by 2 of 3 readings; also adoption (1)
- `tasks[1].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[2].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[3].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[4].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[5].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[6].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[7].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[8].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[9].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[10].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[11].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[2].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[2].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[3].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[3].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
