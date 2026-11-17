# Split extraction, a trial — Generative AI and labour productivity: A quasi experiment on coding (92a1197547e2)

Four passes run 2026-11-17 11:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 29,352 input and 15,694 output tokens, about $0.25. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | CodeFuse quasi-experiment | Programmers did their software development work either with or without the CodeFuse generative AI tool over a 12-week period. Usage logs and a follow-up survey were also analysed. | 1219 programmers at Ant Group | p. 2 ✓ “We conducted a controlled experiment to measure the productivity impact of using CodeFuse, an LLM introduced to assist with coding specific programmer teams.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Worked without access to CodeFuse | Programmers in other departments | 884 | p. 2 ✓ “At the same time, we also analysed a control group of 884 programmers working in other departments who were not informed about the introduction of CodeFuse.” | p. 2 ✓ “At the same time, we also analysed a control group of 884 programmers working in other departments who were not informed about the introduction of CodeFuse.” |
| T1 | T1 |  |  | Treatment group | Received precise instructions and access to CodeFuse LLM | Programmers in two specific departments | 335 | p. 2 ✓ “A treatment group of 335 programmers, belonging to two specific departments, was informed and received precise instructions about the new LLM” | p. 2 ✓ “A treatment group of 335 programmers, belonging to two specific departments, was informed and received precise instructions about the new LLM” |
| C2 | T1 | yes | other_ai | Model version 1 | Used Model Version 1 of CodeFuse | Programmers in the treatment group |  |  | p. 6 ✓ “Specifically, the model underwent three iterations (Model Version 1, 2, and 3)” |
| T2 | T1 |  |  | Model version 2 | Used Model Version 2 of CodeFuse | Programmers in the treatment group |  |  | p. 7 ✓ “Model version 2” |
| T3 | T1 |  |  | Model version 3 | Used Model Version 3 of CodeFuse | Programmers in the treatment group |  |  | p. 7 ✓ “Model version 3” |
| C3 | T1 | yes | other_ai | User interface version 1 | Used User Interface Version 1 of CodeFuse | Programmers in the treatment group |  |  | p. 6 ✓ “while the user interface evolved through four versions (UI Version 1 – 4).” |
| T4 | T1 |  |  | User interface version 2 | Used User Interface Version 2 of CodeFuse | Programmers in the treatment group |  |  | p. 7 ✓ “User interface version 2” |
| T5 | T1 |  |  | User interface version 3 | Used User Interface Version 3 of CodeFuse | Programmers in the treatment group |  |  | p. 7 ✓ “User interface version 3” |
| T6 | T1 |  |  | User interface version 4 | Used User Interface Version 4 of CodeFuse | Programmers in the treatment group |  |  | p. 7 ✓ “User interface version 4” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Lines of output code (log) | log lines | up | performance | output_count | productivity_time | worker | system logs | p. 3 ✓ “Our key dependent variable is the volume of lines of code, which is an important indicator of work output for programmers in a tech company.” |
| O2 | Number of lines of code directly suggested by CodeFuse | lines | up | performance | output_count | productivity_time | worker | system logs | p. 4 ✓ “the productivity increase in terms of: (i) the number of lines of code directly suggested by CodeFuse” |
| O3 | Number of words suggested by CodeFuse and used in code | words | up | performance | output_count | productivity_time | worker | system logs | p. 4 ✓ “(ii) the number of words suggested by CodeFuse and used in code” |
| O4 | Log (AI code lines requested) | log lines | neutral | behaviour |  | adoption_usage | worker | system logs | p. 5 ✓ “Dependent variable: Log (AI code lines requested)” |
| O5 | Number of requests per user | requests | neutral | behaviour |  | adoption_usage | worker | system logs | p. 5 ✓ “The number of requests per user is determined by the average number of times a programmer... has requested assistance from the LLM” |
| O6 | Acceptance rate | % | neutral | behaviour |  | adoption_usage | worker | system logs | p. 5 ✓ “The acceptance rate represents the proportion of these requests for which a programmer has accepted the suggestions offered by the LLM application” |
| O7 | Reading time | milliseconds per line | down | behaviour |  | productivity_time | worker | system logs | p. 4 ✓ “Reading time is the time needed for the programmer to read the CodeFuse suggestion, normalized by the number of rows in the specific programme.” |
| O8 | Number of tasks completed | tasks | up | performance | output_count | productivity_time | worker | system logs | p. 7 ✓ “Number of tasks completed. This metric captures the actual number of programming tasks assigned and completed.” |
| O9 | Pull code lines requested | lines | up | performance | output_count | productivity_time | worker | system logs | p. 7 ✓ “Pull code lines requested . This measures the amount of external code pulled from remote repositories (e.g., GitHub, GitLab) into the local environment.” |
| O10 | Commit code lines requested | lines | up | performance | output_count | productivity_time | worker | system logs | p. 8 ✓ “Commit code lines requested. This tracks the number of lines saved to the local repository (i.e., “ committed ” )” |
| O11 | Satisfaction with CodeFuse | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | survey | p. 6 ✓ “Panel A reports the results on the level of satisfaction with the CodeFuse application, which is rated on a scale from 1 (lowest) to 7 (highest).” |
| O12 | Code directly contributed by CodeFuse | % | neutral | subjective |  | adoption_usage | worker | survey | p. 6 ✓ “We also asked a subset of survey participants to estimate the share of their weekly code output that was directly generated by CodeFuse” |
| O13 | Perceived usefulness of CodeFuse by task | % | up | subjective |  | secondary_outcome | worker | survey | p. 6 ✗ “Panel C reports the result on the perceived usefulness of CodeFuse across specific programming tasks.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | All sample |  | ai_vs_no_ai |  | Table 1, Graph 1, Table 7 | In CodeFuse quasi-experiment, Treatment group versus Control group on Lines of output code (log), for All sample. | p. 4 ✓ “Based on a difference-in-differences analysis to evaluate the effects on labour productivity between two groups of programmers: those with access to CodeFuse (treatment group) and those without (control group).” |
| E2 | T1 | T1 vs C | O1 | Junior programmers |  | ai_vs_no_ai |  | Graph 2 | In CodeFuse quasi-experiment, Treatment group versus Control group on Lines of output code (log), for Junior programmers. | p. 5 ✓ “Junior programmers (left panel) are defined as those with up to one year of experience. Senior programmers (right panel) have more than one year of experience.” |
| E3 | T1 | T1 vs C | O1 | Senior programmers |  | ai_vs_no_ai |  | Graph 2 | In CodeFuse quasi-experiment, Treatment group versus Control group on Lines of output code (log), for Senior programmers. | p. 5 ✓ “Junior programmers (left panel) are defined as those with up to one year of experience. Senior programmers (right panel) have more than one year of experience.” |
| E4 | T1 | T1 vs C | O2 | All sample |  | ai_vs_no_ai |  | Graph 1 | In CodeFuse quasi-experiment, Treatment group versus Control group on Number of lines of code directly suggested by CodeFuse, for All sample. | p. 4 ✓ “This panel reports the productivity increase in terms of: (i) the number of lines of code directly suggested by CodeFuse” |
| E5 | T1 | T1 vs C | O3 | All sample |  | ai_vs_no_ai |  | Graph 1 | In CodeFuse quasi-experiment, Treatment group versus Control group on Number of words suggested by CodeFuse and used in code, for All sample. | p. 4 ✓ “This panel reports the productivity increase in terms of: (i) the number of lines of code directly suggested by CodeFuse, (ii) the number of words suggested by CodeFuse and used in code” |
| E6 | T1 | T1 vs C | O4 | Senior vs junior programmers |  | ai_vs_no_ai |  | Table 2 | In CodeFuse quasi-experiment, Treatment group versus Control group on Log (AI code lines requested), for Senior vs junior programmers. | p. 4 ✓ “The results presented in Table 2 confirm the diff-in-diff analysis. We use both the senior programmer dummy (column I) and a more granular measure of seniority given by the number of working years (column II).” |
| E7 | T1 | T1 vs C | O4 | By working years |  | ai_vs_no_ai |  | Table 2 | In CodeFuse quasi-experiment, Treatment group versus Control group on Log (AI code lines requested), for By working years. | p. 4 ✓ “The results presented in Table 2 confirm the diff-in-diff analysis. We use both the senior programmer dummy (column I) and a more granular measure of seniority given by the number of working years (column II).” |
| E8 | T1 | T1 vs C | O5 | By working years |  | ai_vs_no_ai |  | Graph 3 | In CodeFuse quasi-experiment, Treatment group versus Control group on Number of requests per user, for By working years. | p. 5 ✓ “The number of requests per user is determined by the average number of times a programmer, categorised by years of work experience, has requested assistance” |
| E9 | T1 | T1 vs C | O6 | By working years |  | ai_vs_no_ai |  | Graph 3, Table 3 | In CodeFuse quasi-experiment, Treatment group versus Control group on Acceptance rate, for By working years. | p. 4 ✓ “In Table 3, we consider the evolution of the acceptance rates for different tasks, resulting in a larger number of observations compared to the previous regression.” |
| E10 | T1 | T1 vs C | O6 | Complex vs simple tasks |  | ai_vs_no_ai |  | Graph 3, Table 3 | In CodeFuse quasi-experiment, Treatment group versus Control group on Acceptance rate, for Complex vs simple tasks. | p. 4 ✓ “In Table 3, we consider the evolution of the acceptance rates for different tasks, resulting in a larger number of observations compared to the previous regression.” |
| E11 | T1 | T1 vs C | O6 | Senior vs junior programmers |  | ai_vs_no_ai |  | Table 3 | In CodeFuse quasi-experiment, Treatment group versus Control group on Acceptance rate, for Senior vs junior programmers. | p. 4 ✓ “In Table 3, we consider the evolution of the acceptance rates for different tasks, resulting in a larger number of observations compared to the previous regression.” |
| E12 | T1 | T1 vs C | O7 | Complex vs simple tasks |  | ai_vs_no_ai |  | Table 4 | In CodeFuse quasi-experiment, Treatment group versus Control group on Reading time, for Complex vs simple tasks. | p. 5 ✓ “time (per unit of line of suggestions) correlates with the senior pro grammer dummy (column I) and the number of working years (column II” |
| E13 | T1 | T1 vs C | O7 | Senior vs junior programmers |  | ai_vs_no_ai |  | Table 4 | In CodeFuse quasi-experiment, Treatment group versus Control group on Reading time, for Senior vs junior programmers. | p. 5 ✓ “time (per unit of line of suggestions) correlates with the senior pro grammer dummy (column I) and the number of working years (column II” |
| E14 | T1 | T1 vs C | O7 | By working years |  | ai_vs_no_ai |  | Table 4 | In CodeFuse quasi-experiment, Treatment group versus Control group on Reading time, for By working years. | p. 5 ✓ “time (per unit of line of suggestions) correlates with the senior pro grammer dummy (column I) and the number of working years (column II” |
| E15 | T1 | T2 vs C2 | O6 | All sample |  | ai_variant |  | Table 5 | In CodeFuse quasi-experiment, Model version 2 versus Model version 1 on Acceptance rate, for All sample. | p. 6 ✓ “As reported in Table 5, upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| E16 | T1 | T3 vs C2 | O6 | All sample |  | ai_variant |  | Table 5 | In CodeFuse quasi-experiment, Model version 3 versus Model version 1 on Acceptance rate, for All sample. | p. 6 ✓ “As reported in Table 5, upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| E17 | T1 | T2 vs C2 | O6 | Senior vs junior programmers |  | interaction |  | Table 5 | In CodeFuse quasi-experiment, Model version 2 versus Model version 1 on Acceptance rate, for Senior vs junior programmers. | p. 6 ✓ “As reported in Table 5, upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| E18 | T1 | T3 vs C2 | O6 | Senior vs junior programmers |  | interaction |  | Table 5 | In CodeFuse quasi-experiment, Model version 3 versus Model version 1 on Acceptance rate, for Senior vs junior programmers. | p. 6 ✓ “As reported in Table 5, upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| E19 | T1 | T4 vs C3 | O6 | All sample |  | ai_variant |  | Table 5 | In CodeFuse quasi-experiment, User interface version 2 versus User interface version 1 on Acceptance rate, for All sample. | p. 6 ✓ “As reported in Table 5, upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| E20 | T1 | T5 vs C3 | O6 | All sample |  | ai_variant |  | Table 5 | In CodeFuse quasi-experiment, User interface version 3 versus User interface version 1 on Acceptance rate, for All sample. | p. 6 ✓ “As reported in Table 5, upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| E21 | T1 | T6 vs C3 | O6 | All sample |  | ai_variant |  | Table 5 | In CodeFuse quasi-experiment, User interface version 4 versus User interface version 1 on Acceptance rate, for All sample. | p. 6 ✓ “As reported in Table 5, upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| E22 | T1 | T4 vs C3 | O6 | Senior vs junior programmers |  | interaction |  | Table 5 | In CodeFuse quasi-experiment, User interface version 2 versus User interface version 1 on Acceptance rate, for Senior vs junior programmers. | p. 6 ✓ “As reported in Table 5, upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| E23 | T1 | T5 vs C3 | O6 | Senior vs junior programmers |  | interaction |  | Table 5 | In CodeFuse quasi-experiment, User interface version 3 versus User interface version 1 on Acceptance rate, for Senior vs junior programmers. | p. 6 ✓ “As reported in Table 5, upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| E24 | T1 | T6 vs C3 | O6 | Senior vs junior programmers |  | interaction |  | Table 5 | In CodeFuse quasi-experiment, User interface version 4 versus User interface version 1 on Acceptance rate, for Senior vs junior programmers. | p. 6 ✓ “As reported in Table 5, upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| E25 | T1 | T1 vs C | O8 | All sample |  | ai_vs_no_ai |  | Table 7 | In CodeFuse quasi-experiment, Treatment group versus Control group on Number of tasks completed, for All sample. | p. 8 ✓ “We estimate the effect of CodeFuse on all three alternative measures using both log-linear and Poisson models. As shown in Table 7, the results are robust” |
| E26 | T1 | T1 vs C | O9 | All sample |  | ai_vs_no_ai |  | Table 7 | In CodeFuse quasi-experiment, Treatment group versus Control group on Pull code lines requested, for All sample. | p. 8 ✓ “We estimate the effect of CodeFuse on all three alternative measures using both log-linear and Poisson models. As shown in Table 7, the results are robust” |
| E27 | T1 | T1 vs C | O10 | All sample |  | ai_vs_no_ai |  | Table 7 | In CodeFuse quasi-experiment, Treatment group versus Control group on Commit code lines requested, for All sample. | p. 8 ✓ “We estimate the effect of CodeFuse on all three alternative measures using both log-linear and Poisson models. As shown in Table 7, the results are robust” |
| E28 | T1 | T1 vs C | O11 | All sample |  | ai_vs_no_ai |  | Table 6 | In CodeFuse quasi-experiment, Treatment group versus Control group on Satisfaction with CodeFuse, for All sample. | p. 6 ✓ “The results are presented in Table 6. Panel A reports the results on the level of satisfaction with the CodeFuse application” |
| E29 | T1 | T1 vs C | O11 | Senior programmers |  | ai_vs_no_ai |  | Table 6 | In CodeFuse quasi-experiment, Treatment group versus Control group on Satisfaction with CodeFuse, for Senior programmers. | p. 6 ✓ “The results are presented in Table 6. Panel A reports the results on the level of satisfaction with the CodeFuse application” |
| E30 | T1 | T1 vs C | O11 | Junior programmers |  | ai_vs_no_ai |  | Table 6 | In CodeFuse quasi-experiment, Treatment group versus Control group on Satisfaction with CodeFuse, for Junior programmers. | p. 6 ✓ “The results are presented in Table 6. Panel A reports the results on the level of satisfaction with the CodeFuse application” |
| E31 | T1 | T1 vs C | O12 | All sample |  | ai_vs_no_ai |  | Table 6 | In CodeFuse quasi-experiment, Treatment group versus Control group on Code directly contributed by CodeFuse, for All sample. | p. 6 ✓ “The results are presented in Table 6. Panel A reports the results on the level of satisfaction with the CodeFuse application” |
| E32 | T1 | T1 vs C | O12 | Senior programmers |  | ai_vs_no_ai |  | Table 6 | In CodeFuse quasi-experiment, Treatment group versus Control group on Code directly contributed by CodeFuse, for Senior programmers. | p. 6 ✓ “The results are presented in Table 6. Panel A reports the results on the level of satisfaction with the CodeFuse application” |
| E33 | T1 | T1 vs C | O12 | Junior programmers |  | ai_vs_no_ai |  | Table 6 | In CodeFuse quasi-experiment, Treatment group versus Control group on Code directly contributed by CodeFuse, for Junior programmers. | p. 6 ✓ “The results are presented in Table 6. Panel A reports the results on the level of satisfaction with the CodeFuse application” |
| E34 | T1 | T1 vs C | O13 | All sample |  | ai_vs_no_ai |  | Table 6 | In CodeFuse quasi-experiment, Treatment group versus Control group on Perceived usefulness of CodeFuse by task, for All sample. | p. 6 ✓ “The results are presented in Table 6. Panel A reports the results on the level of satisfaction with the CodeFuse application” |
| E35 | T1 | T1 vs C | O13 | Senior programmers |  | ai_vs_no_ai |  | Table 6 | In CodeFuse quasi-experiment, Treatment group versus Control group on Perceived usefulness of CodeFuse by task, for Senior programmers. | p. 6 ✓ “The results are presented in Table 6. Panel A reports the results on the level of satisfaction with the CodeFuse application” |
| E36 | T1 | T1 vs C | O13 | Junior programmers |  | ai_vs_no_ai |  | Table 6 | In CodeFuse quasi-experiment, Treatment group versus Control group on Perceived usefulness of CodeFuse by task, for Junior programmers. | p. 6 ✓ “The results are presented in Table 6. Panel A reports the results on the level of satisfaction with the CodeFuse application” |

## b. The exhibits as printed

### Table 1 (p. 3) — Summary statistics.

Cells found on the page: 60/60 (table_cells).

| Variables | A. Treatment group Obs | A. Treatment group Mean | A. Treatment group Std. Dev. | A. Treatment group Min | A. Treatment group Max | B. Control group Obs | B. Control group Mean | B. Control group Std. Dev. | B. Control group Min | B. Control group Max | C. All sample Obs | C. All sample Mean | C. All sample Std. Dev. | C. All sample Min | C. All sample Max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lines of output code (log) | 2345 | 6.65 | 2.36 | 0 | 11.31 | 6188 | 6.33 | 2.55 | 0 | 12.01 | 8533 | 6.42 | 2.51 | 0 | 12.01 |
| Working years | 2345 | 1.57 | 1.99 | 0 | 12 | 6188 | 1.69 | 1.85 | 0 | 12 | 8533 | 1.65 | 1.89 | 0 | 12 |
| Job level: |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| P5 | 2345 | 0.39 | 0.49 | 0 | 1 | 6188 | 0.35 | 0.48 | 0 | 1 | 8533 | 0.36 | 0.48 | 0 | 1 |
| P6 | 2345 | 0.19 | 0.39 | 0 | 1 | 6188 | 0.19 | 0.39 | 0 | 1 | 8533 | 0.19 | 0.39 | 0 | 1 |
| P7 | 2345 | 0.20 | 0.40 | 0 | 1 | 6188 | 0.22 | 0.42 | 0 | 1 | 8533 | 0.22 | 0.41 | 0 | 1 |
| P8 | 2345 | 0.21 | 0.41 | 0 | 1 | 6188 | 0.24 | 0.42 | 0 | 1 | 8533 | 0.23 | 0.42 | 0 | 1 |
| Senior programmer | 2345 | 0.40 | 0.49 | 0 | 1 | 6188 | 0.44 | 0.50 | 0 | 1 | 8533 | 0.43 | 0.50 | 0 | 1 |
| Number of programmers | 335 |  |  |  |  | 884 |  |  |  |  | 1219 |  |  |  |  |
| % | 27.5 |  |  |  |  | 72.5 |  |  |  |  | 100.0 |  |  |  |  |

**Panel Six weeks before the introduction of CodeFuse**

**Six weeks before the introduction of CodeFuse**
| Variables | A. Treatment group Obs | A. Treatment group Mean | A. Treatment group Std. Dev. | A. Treatment group Min | A. Treatment group Max | B. Control group Obs | B. Control group Mean | B. Control group Std. Dev. | B. Control group Min | B. Control group Max | C. All sample Obs | C. All sample Mean | C. All sample Std. Dev. | C. All sample Min | C. All sample Max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lines of output code (log) (a) | 1005 | 6.46 | 2.61 | 0 | 11.31 | 2652 | 6.44 | 2.56 | 0 | 11.89 | 3657 | 6.45 | 2.58 | 0 | 11.89 |

**Panel Two weeks at the introduction of CodeFuse and six weeks after the introduction of CodeFuse**

**Two weeks at the introduction of CodeFuse and six weeks after the introduction of CodeFuse**
| Variables | A. Treatment group Obs | A. Treatment group Mean | A. Treatment group Std. Dev. | A. Treatment group Min | A. Treatment group Max | B. Control group Obs | B. Control group Mean | B. Control group Std. Dev. | B. Control group Min | B. Control group Max | C. All sample Obs | C. All sample Mean | C. All sample Std. Dev. | C. All sample Min | C. All sample Max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lines of output code (log) (b) | 1340 | 6.79 | 2.15 | 0 | 11.24 | 3536 | 6.24 | 2.54 | 0 | 12.01 | 4876 | 6.39 | 2.45 | 0 | 12.01 |

**Panel Change (b)-(a)**

**Change (b)-(a)**
| Variables | A. Treatment group Obs | A. Treatment group Mean | A. Treatment group Std. Dev. | A. Treatment group Min | A. Treatment group Max | B. Control group Obs | B. Control group Mean | B. Control group Std. Dev. | B. Control group Min | B. Control group Max | C. All sample Obs | C. All sample Mean | C. All sample Std. Dev. | C. All sample Min | C. All sample Max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change (b)-(a) |  | 0.33 |  |  |  |  | -0.20 |  |  |  |  | -0.06 |  |  |  |

*Notes:* None printed.

### Table 2 (p. 5) — Senior programmers use less Gen AI.

Cells found on the page: 19/19 (table_cells).

| Explanatory variables: | (I) | (II) |
|---|---|---|
| Log (Total code line in program) | 0.471*** | 0.466*** |
| Log (Total code line in program) (SE) | (0.028) | (0.029) |
| Senior programmer (0/1 dummy) | – 0.643 *** |  |
| Senior programmer (0/1 dummy) (SE) | (0.181) |  |
| Number of working years |  | – 0.093 *** |
| Number of working years (SE) |  | (0.044) |
| Constant | – 1.639*** | – 1.545*** |
| Constant (SE) | (0.228) | (0.257) |
| Adj-R2 | 0.259 | 0.259 |
| Number of observations | 3350 | 3350 |

*Notes:* Notes: Standard errors in brackets. Significance level: *p < 0.1; ** p < 0.05; *** p < 0.01.

### Table 3 (p. 6) — When experienced programmers use Gen AI, they find it useful.

Cells found on the page: 36/36 (table_cells).

| Explanatory variables: | (I) | (II) | (III) | (IV) |
|---|---|---|---|---|
| Complex tasks 1 |  | – 0.021*** | – 0.021** | – 0.031*** |
| Complex tasks 1 (SE) |  | (0.004) | (0.004) | (0.003) |
| Reading time 2 |  |  |  | – 0.000001*** |
| Reading time 2 (SE) |  |  |  | (0.000) |
| Generated text 3 |  |  |  | 0.00014*** |
| Generated text 3 (SE) |  |  |  | (0.000) |
| Senior programmer (0/1) | – 0.019** | – 0.019** |  |  |
| Senior programmer (0/1) (SE) | (0.007) | (0.007) |  |  |
| Number of working years |  |  | – 0.002 | – 0.003 |
| Number of working years (SE) |  |  | (0.002) | (0.002) |
| Time* fixed effects 4 | Yes | Yes | Yes | Yes |
| Programming language fixed effects | Yes | Yes | Yes | Yes |
| Adj-R2 | 0.03 | 0.03 | 0.03 | 0.03 |
| Number of observations | 561,320 | 561,320 | 561,320 | 481,763 |

*Notes:* Notes: 1 Dummy variable equal to 1 for complex tasks requiring multiple lines of prompt input and higher levels of creativity, 0 elsewhere. 2 Reading time is the time (in milliseconds) between when a programmer receives a CodeFuse suggestion and when they accept or reject it, normalized by the number of code lines. 3 Generated text measures the number of words generated by CodeFuse that are incorporated into the code. 4 Time fixed effects refer to the starting date when the user first accessed CodeFuse, controlling for differences in user experience with the tool. Standard errors in brackets. Significance level: *p < 0.1 ** p < 0.05 *** p < 0.01.

### Table 4 (p. 6) — When seniors use Gen AI they pay attention to suggestions.

Cells found on the page: 18/18 (table_cells).

| Explanatory variables | (I) | (II) |
|---|---|---|
| Complex tasks 2 | -50.60 | -49.30 |
| Complex tasks 2 (SE) | (61.30) | (61.36) |
| Senior programmer (0/1) | 38.82 |  |
| Senior programmer (0/1) (SE) | (180.59) |  |
| Number of working years |  | -39.85 |
| Number of working years (SE) |  | (63.06) |
| Time*first time use fixed effects 3 | Yes | Yes |
| Programming language fixed effects | Yes | Yes |
| Adj-R2 | 0.11 | 0.11 |
| Observations | 561,320 | 561,320 |

*Notes:* Notes: 1 Reading time is the time needed for the programmer to read the CodeFuse suggestion, normalized by the number of rows in the specific program. Specifically, it is the time from when the programmer receives the code suggestion to when he decides to accept or reject it. 2 Dummy variable for complex tasks that need several lines of prompt command and require more creativity. 3 Time fixed effect for the first time the user starts to use CodeFuse, which can control for the user’s experience with the Gen AI application. Standard errors in brackets. Significance level: *p < 0.1 ** p < 0.05 *** p < 0.01.

### Table 5 (p. 7) — Impact of model and user interface versions on acceptance rate.

Cells found on the page: 58/58 (table_cells).

**Panel Panel A: Model version**

**Panel A: Model version**
|  | Dependent variable: Acceptance rate |
|---|---|
| Senior programmer (0/1) | – 0.00465*** |
| Senior programmer (0/1) (SE) | (0.00177) |
| Model version 2 | 0.0101*** |
| Model version 2 (SE) | (0.00168) |
| Model version 3 | 0.0331*** |
| Model version 3 (SE) | (0.00149) |
| Model version 2 * Senior programmer (0/1) | – 0.00569** |
| Model version 2 * Senior programmer (0/1) (SE) | (0.00239) |
| Model version 3 * Senior programmer (0/1) | – 0.0138*** |
| Model version 3 * Senior programmer (0/1) (SE) | (0.00214) |
| Constant | 0.167*** |
| Constant (SE) | (0.00122) |
| Adj-R2 | 0.001 |
| Observations | 816,710 |

**Panel Panel B: User interface**

**Panel B: User interface**
|  | Dependent variable: Acceptance rate |
|---|---|
| Senior programmer (0/1) | – 0.00992*** |
| Senior programmer (0/1) (SE) | (0.00374) |
| User interface version 2 | 0.0865*** |
| User interface version 2 (SE) | (0.00317) |
| User interface version 3 | 0.0675*** |
| User interface version 3 (SE) | (0.00298) |
| User interface version 4 | 0.101*** |
| User interface version 4 (SE) | (0.00302) |
| User interface version 2 * Senior programmer (0/1) | – 0.0188*** |
| User interface version 2 * Senior programmer (0/1) (SE) | (0.00447) |
| User interface version 3 * Senior programmer (0/1) | – 0.00783* |
| User interface version 3 * Senior programmer (0/1) (SE) | (0.00411) |
| User interface version 4 * Senior programmer (0/1) | – 0.00975** |
| User interface version 4 * Senior programmer (0/1) (SE) | (0.00421) |
| Constant | 0.132*** |
| Constant (SE) | (0.00272) |
| Adj-R2 | 0.005 |
| Observations | 541,082 |

*Notes:* Notes: The dependent variable is the acceptance rate of suggestions made by CodeFuse. The dataset includes individual-level request data from programmers. "Model version" and "User interface version" indicate the version number of CodeFuse’s underlying LLM and interface, respectively. Higher version numbers correspond to more advanced models or more user-friendly interfaces. Interaction terms test for heterogeneous effects between junior and senior programmers. Standard errors are in parentheses. Significance level *p < 0.1 ** p < 0.05 *** p < 0.01.

### Table 6 (p. 7) — Survey results on satisfaction and contribution of CodeFuse.

Cells found on the page: 24/24 (table_cells).

**Panel Panel A: Satisfaction with CodeFuse (1   7) 1**

**Panel A: Satisfaction with CodeFuse (1   7) 1**
|  | Senior programmers | Junior programmers | All sample |
|---|---|---|---|
|  | 5.72 | 5.77 | 5.74 |

**Panel Panel B: Code directly contributed by CodeFuse (%) 2**

**Panel B: Code directly contributed by CodeFuse (%) 2**
|  | Senior programmers | Junior programmers | All sample |
|---|---|---|---|
|  | 16.91 | 18.71 | 17.83 |

**Panel Panel C: Perceived usefulness of CodeFuse by task (%) 3**

**Panel C: Perceived usefulness of CodeFuse by task (%) 3**
|  | Senior programmers | Junior programmers | All sample |
|---|---|---|---|
| Assist with programming roadblocks | 31.32 | 31.44 | 31.37 |
| Help read and understand code | 40.38 | 50.00 | 44.44 |
| Improve test coverage and code quality | 31.70 | 37.63 | 34.20 |
| Quickly identify and fix bugs | 21.89 | 22.68 | 22.22 |
| Handle simple programming tasks | 57.74 | 54.12 | 56.21 |
| Support creative coding tasks | 16.60 | 14.43 | 15.69 |

*Notes:* Notes: The survey included 459 programmers: 194 junior and 265 senior. 1 Satisfaction was rated on a scale from 1 (lowest) to 7 (highest). 2 The percentage of code directly contributed by CodeFuse refers to the share of code generated by the tool relative to the total code produced by the programmer. This part of the survey was conducted among 283 programmers (139 senior and 144 junior). 3 Respondents could select multiple tasks for which they found CodeFuse helpful; as a result, percentages are not mutually exclusive and may exceed 100%.

### Table 7 (p. 8) — Alternative measures of programmers’ productivity.

Cells found on the page: 33/33 (table_cells).

|  | Log-linear model: Code output | Log-linear model: Tasks | Log-linear model: Pull code lines requested | Log-linear model: Commit code lines requested | Poisson: Code output | Poisson: Tasks | Poisson: Pull code lines requested | Poisson: Commit code lines requested |
|---|---|---|---|---|---|---|---|---|
| Post*Treat | 0.552*** | 0.220*** | 0.225*** | 0.423*** | 0.283*** | 0.125* | 0.162** | 0.186*** |
| Post*Treat (SE) | (0.103) | (0.043) | (0.051) | (0.043) | (0.078) | (0.050) | (0.044) | (0.040) |
| Time fixed effects | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| User fixed effect | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Adj. R2 (or Pseudo R2) | 0.298 | 0.685 | 0.608 | 0.423 | 0.482 | 0.37 | 0.438 | 0.408 |
| Number of observations | 8533 | 8911 | 9611 | 9807 | 9324 | 7511 | 9548 | 9954 |

*Notes:* Notes: For each dependent variable, we re-matched the treatment and control groups to ensure balance in pre-treatment values. This procedure results in slight differences in sample sizes across columns. For the log-linear model, the adjusted R² is presented, whereas for the Poisson regression, the Pseudo R² is reported. Standard errors in brackets. xSignificance level: *p < 0.1 ** p < 0.05 *** p < 0.01.

### Graph 1 (p. 4) — Graph 1.

Note: 1 Based on a difference-in-differences analysis to evaluate the effects on labour productivity between two groups of programmers: those with access to CodeFuse (treatment group) and those without (control group). The comparison spans 6 weeks prior to the introduction of CodeFuse (with time 0 marking the introduction) and 6 weeks afterwards. The y-axis approximates the growth rate in the number of lines of code produced (in logarithm). 2 This panel reports the productivity increase in terms of: (i) the number of lines of code directly suggested by CodeFuse, (ii) the number of words suggested by CodeFuse and used in code, and (iii) the total productivity in terms of lines of code. Source: Authors’ calculations.

### Graph 2 (p. 5) — Graph 2.

Note: Based on a difference-in-differences analysis to evaluate the effects on labour productivity between two groups of programmers: those with access to CodeFuse (treatment group) and those without (control group). The comparison spans 6 weeks prior to the introduction of CodeFuse (with time 0 marking the introduction) and 6 weeks afterwards. The y-axis approximates the growth rate in the number of lines of code produced (in logarithm). Junior programmers (left panel) are defined as those with up to one year of experience. Senior programmers (right panel) have more than one year of experience. Source: Authors ’ calculations.

### Graph 3 (p. 5) — Graph 3.

Note: 1 The number of requests per user is determined by the average number of times a programmer, categorised by years of work experience, has requested assistance from the LLM in the weeks of the introduction of CodeFuse (marked by 0) and 6 weeks afterwards. The acceptance rate represents the proportion of these requests for which a programmer has accepted the suggestions offered by the LLM application with less than 50% human modification. 2 Simple tasks refer to those tasks that can be instructed with a one-line command. Complex tasks need several lines of prompt command and require more creativity. Source: Authors ’ calculations.

### Numbers stated in the text

- p. 2 ✓ “One of the lowest estimates for AI’s macroeconomic productivity benefits is found in Acemoglu (2025) – an increase in total factor productivity (TFP) of 0.06% annually.” — Lit review estimate of AI productivity benefits.
- p. 2 ✓ “Bergeaud (2024) , Filippucci et al. (2024) , and Aghion and Bunel (2024) estimate a higher effect on TFP gains (0.3–0.9 %age points a year), in part due to higher estimates on the AI exposures of industries.” — Lit review estimates of AI TFP gains.
- p. 2 ✓ “Noy and Zhang (2023) find that college-educated employees took 40% less time to perform professional writing tasks when exposed to ChatGPT, with an increase in the quality of output.” — Lit review estimate of ChatGPT productivity effect.
- p. 2 ✓ “Brynjolfsson et al. (2025) document a 14% increase in productivity for customer support agents from the introduction of a Gen AI tool, measured by solved cases per hour, with larger impacts for low-skilled than for highly skilled workers.” — Lit review estimate of Gen AI productivity effect for support agents.
- p. 2 ✓ “Peng et al. (2024) find that software developers’ productivity rose by over 50% when exposed to Gen AI.” — Lit review estimate of Gen AI productivity effect for developers.
- p. 2 ✓ “Comparing programmers with similar productivity levels and work experience who did and did not have access to the LLM shows a 55% increase in productivity (measured by the number of lines of code produced) on average.” — Average productivity increase.
- p. 2 ✓ “Roughly one third of this increase can be attributed to the code lines generated by the LLM directly, with the rest resulting from improvements in programmers’ coding efficiency elsewhere (likely reflecting additional time available for other programming tasks).” — Share of productivity increase from direct LLM output.
- p. 2 ✓ “Estimating CodeFuse’s effect using both log-linear and Poisson models, we find consistent gains: roughly 22% for tasks completed and lines pulled, and 42% for lines committed in the log-linear model; and about 13%, 18%, and 20%, respectively in the Poisson model.” — Estimated productivity gains using alternative metrics.
- p. 2 ✓ “On average, respondents reported that CodeFuse directly contributed to only 18% of their output, confirming that most of the observed productivity gain stems from time savings that enable programmers to work more efficiently.” — Self-reported direct contribution of CodeFuse to output.
- p. 2 ✓ “The experiment was conducted for a total of 12 weeks.” — Duration of the experiment.
- p. 2 ✓ “For the experiment, we considered a random sample of 1219 programmers.” — Total sample size of programmers.
- p. 2 ✓ “A treatment group of 335 programmers, belonging to two specific departments, was informed and received precise instructions about the new LLM from September 4th, 2023 to October 14th and started to use the CodeFuse during this period.” — Size of the treatment group and timeline.
- p. 2 ✓ “At the same time, we also analysed a control group of 884 programmers working in other departments who were not informed about the introduction of CodeFuse.” — Size of the control group.
- p. 3 ✓ “For example, senior programmers - those with more than one year of experience - represented 40% of the treatment group and 44% of the control group.” — Share of senior programmers in treatment and control groups.
- p. 3 ✓ “Considering the six weeks before the introduction of CodeFuse, the treatment and the control groups registered a very similar number of lines of output code (6.46 vs 6.44, in logs, with standard errors of 2.61 and 2.56, respectively).” — Pre-treatment productivity levels.
- p. 3 ✓ “However, when comparing the two weeks at the introduction of CodeFuse and six weeks after the introduction of CodeFuse, we detected a 33% increase in productivity of the treated group, from 6.46 to 6.79, and a 20% reduction in the control group, from 6.44 to 6.24.” — Post-treatment productivity changes.
- p. 3 ✓ “In relative terms, the overall increase in productivity of the treated group versus the control group was around 53%.” — Relative productivity increase of treated vs control.
- p. 3 ✓ “Our findings show that the use of the LLM increased code output by 55% on average, and that this positive effect remains quite stable over time.” — Average impact of LLM on code output.
- p. 3 ✓ “For example, Peng et al. (2024) found that the introduction of GitHub Copilot, an AI pair programmer, made the treatment groups 56% faster in completing tasks than the control group.” — Lit review estimate of GitHub Copilot productivity effect.
- p. 3 ✓ “The results reported in the right panel of Graph 1 indicate that direct LLM output contributes only to a 11%-18% increase in productivity (depending on if we consider code lines or words).” — Direct LLM contribution to productivity.
- p. 3 ✓ “This means that the remaining 36–43% increase in productivity is probably due to the time savings, as AI can assist programmers in overcoming bottlenecks during coding.” — Indirect productivity gains from time savings.
- p. 4 ✓ “The results of this test, reported in Graph 2 , show that the positive effect of Gen AI on productivity is especially marked among entry-level or junior staff, with a 67% increase in code volume.” — Productivity increase for junior programmers.
- p. 4 ✓ “It is around 900 for programmers with less than two years of experience over the 8-week period, which averages to approximately 110 per week and 19 per day.” — Average LLM request volume for junior programmers.
- p. 4 ✓ “For more experienced programmers (with more than 5 years), the number is roughly half, around 450, which averages to about 55 per week and 9 per day.” — Average LLM request volume for senior programmers.
- p. 4 ✓ “From the first column, we can see that senior programmers solicit AI advice approximately 70% less frequently than junior programmers.” — Frequency of AI advice solicitation by senior vs junior.
- p. 4 ✓ “With each additional year of programming experience, the reliance on AI-generated code advice decreases by 13%.” — Decrease in reliance on AI per year of experience.
- p. 4 ✓ “The blue line indicates that between 15% and 20% of the time (right scale), programmers, regardless of their seniority, used the suggestions of CodeFuse.” — Acceptance rate of CodeFuse suggestions.
- p. 4 ✓ “We detect only a 2% lower acceptance rate for senior programmers.” — Difference in acceptance rate for senior programmers.
- p. 4 ✓ “This result is also confirmed by the regression in Table 3 : the acceptance rate for complex tasks is only 2.1–3.1% lower than for simpler ones.” — Acceptance rate difference between complex and simple tasks.
- p. 6 ✓ “We received responses from 459 programmers, including 265 senior and 194 junior developers.” — Survey sample size.
- p. 6 ✓ “Senior programmers reported only a slightly lower satisfaction level (5.72) compared to junior programmers (5.77).” — Satisfaction levels by seniority.
- p. 7 ✓ “On average, programmers reported that 17.8% of their code was produced by the tool.” — Share of code generated by the tool.
- p. 7 ✓ “Specifically, the figure was 16.9% for senior programmers and 18.7% for junior programmers.” — Code generated by tool by seniority.
- p. 7 ✓ “These shares are considerably lower than the 55% productivity increase estimated from our main analysis.” — Comparison of self-reported vs estimated productivity gains.
- p. 7 ✓ “The results indicate that the majority of respondents found CodeFuse most helpful for handling simple programming tasks (56%) and for reading and understanding code (44%).” — Survey results on helpfulness for specific tasks.
- p. 7 ✓ “In contrast, only 22% found it helpful for identifying and fixing bugs, and just 16% found it useful for supporting creative coding tasks.” — Survey results on helpfulness for complex tasks.
- p. 7 ✓ “Half of junior programmers reported this feature as helpful, compared to only 40% of senior programmers.” — Helpfulness for reading code by seniority.
- p. 7 ✓ “The estimated coefficient on the treatment variable is 0.283, which corresponds to a 33% increase in coding output ( exp (0.283)   1 = 0.33).” — Estimated increase in coding output from Poisson model.
- p. 8 ✓ “The log-linear estimates indicate that CodeFuse increased tasks completed and pull code lines requested by approximately 22%, and commit code lines requested by 42%.” — Estimated increases in alternative productivity metrics.
- p. 8 ✓ “The Poisson model yields qualitatively similar results, with estimated increases of 13%, 18%, and 20%, respectively (calculated using the transformation exp ( β )   1).” — Estimated increases in alternative metrics using Poisson model.
- p. 8 ✓ “By comparing a treatment group of programmers with access to CodeFuse to a matched control group that was not informed about the tool, we find that generative AI significantly increased code output — by over 50% on average.” — Overall impact of generative AI on code output.

## c. The estimates mapped to the estimands

### E1 — In CodeFuse quasi-experiment, Treatment group versus Control group on Lines of output code (log), for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1.1 | main | Table 7, col Log-linear model: Code output, row Post*Treat | Log-linear diff-in-diff with time and user fixed effects |  |  |  |  |  |  | 8533 | 0.552*** | 0.552 | difference_in_differences | log points | 0.103 |  |  | *** |  |  | p. 8 ✓ “Post*Treat 0.552*** (0.103)” | p. 7 ✓ “The estimated coefficient on the treatment variable is 0.283, which corresponds to a 33% increase in coding output” |
| E1.2 | robustness | Table 7, col Poisson: Code output, row Post*Treat | Poisson diff-in-diff with time and user fixed effects |  |  |  |  |  |  | 9324 | 0.283*** | 0.283 | difference_in_differences | log points | 0.078 |  |  | *** |  |  | p. 8 ✓ “Post*Treat 0.283*** (0.078)” | p. 7 ✓ “The estimated coefficient on the treatment variable is 0.283” |
| E1.3 | supporting | Table 1, col A. Treatment group Mean / B. Control group Mean, row Change (b)-(a) | Raw difference in pre and post means per arm |  | -0.2 |  |  | 0.33 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “Change (b)-(a)  0.33    -0.20” |  |

*Why E1.1 is the main estimate:* The text highlights the 55% increase in productivity, which corresponds to the log-linear diff-in-diff coefficient in this column.

### E2 — In CodeFuse quasi-experiment, Treatment group versus Control group on Lines of output code (log), for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2.1 | main | text | Diff-in-diff for junior programmers |  |  |  |  |  |  |  | 67% | 67 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “The results of this test, reported in Graph 2 , show that the positive effect of Gen AI on productivity is especially marked among entry-level or junior staff, with a 67% increase in code volume.” |  |

*Why E2.1 is the main estimate:* It is the only reported estimate of the effect size for junior programmers.

### E3 — In CodeFuse quasi-experiment, Treatment group versus Control group on Lines of output code (log), for Senior programmers.

*No estimate mapped.*

### E4 — In CodeFuse quasi-experiment, Treatment group versus Control group on Number of lines of code directly suggested by CodeFuse, for All sample.

*No estimate mapped.*

### E5 — In CodeFuse quasi-experiment, Treatment group versus Control group on Number of words suggested by CodeFuse and used in code, for All sample.

*No estimate mapped.*

### E6 — In CodeFuse quasi-experiment, Treatment group versus Control group on Log (AI code lines requested), for Senior vs junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6.1 | main | Table 2, col (I), row Senior programmer (0/1 dummy) | Regression of log requests on senior dummy and log code lines |  |  |  |  |  |  | 3350 | – 0.643 *** | -0.643 | regression_coefficient | log points | 0.181 |  |  | *** |  |  | p. 5 ✓ “Senior programmer (0/1 dummy) – 0.643 ***” | p. 4 ✓ “From the first column, we can see that senior programmers solicit AI advice approximately 70% less frequently than junior programmers.” |

*Why E6.1 is the main estimate:* First column comparing senior to junior requests.

### E7 — In CodeFuse quasi-experiment, Treatment group versus Control group on Log (AI code lines requested), for By working years.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7.1 | main | Table 2, col (II), row Number of working years | Regression of log requests on working years and log code lines |  |  |  |  |  |  | 3350 | – 0.093 *** | -0.093 | regression_coefficient | log points | 0.044 |  |  | *** |  |  | p. 5 ✓ “Number of working years  – 0.093 ***” | p. 4 ✓ “With each additional year of programming experience, the reliance on AI-generated code advice decreases by 13%.” |

*Why E7.1 is the main estimate:* Main specification showing requests by working years continuous variable.

### E8 — In CodeFuse quasi-experiment, Treatment group versus Control group on Number of requests per user, for By working years.

*No estimate mapped.*

### E9 — In CodeFuse quasi-experiment, Treatment group versus Control group on Acceptance rate, for By working years.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9.1 | main | Table 3, col (III), row Number of working years | Regression of acceptance rate on working years with time and language fixed effects |  |  |  |  |  |  | 561320 | – 0.002 | -0.002 | regression_coefficient |  | 0.002 |  |  |  |  |  | p. 6 ✓ “Number of working years   – 0.002” |  |
| E9.2 | supporting | Table 3, col (IV), row Number of working years | Regression of acceptance rate on working years, with reading time and generated text |  |  |  |  |  |  | 481763 | – 0.003 | -0.003 | regression_coefficient |  | 0.002 |  |  |  |  |  | p. 6 ✓ “Number of working years ​ ​ – 0.002 – 0.003” |  |

*Why E9.1 is the main estimate:* Primary column capturing the effect of working years before adding further task-level covariates.

### E10 — In CodeFuse quasi-experiment, Treatment group versus Control group on Acceptance rate, for Complex vs simple tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10.1 | main | Table 3, col (II), row Complex tasks 1 | Regression of acceptance rate on complex tasks and senior programmer dummy |  |  |  |  |  |  | 561320 | – 0.021*** | -0.021 | regression_coefficient |  | 0.004 |  |  | *** |  |  | p. 6 ✓ “Complex tasks 1  – 0.021***” | p. 4 ✓ “This result is also confirmed by the regression in Table 3 : the acceptance rate for complex tasks is only 2.1–3.1% lower than for simpler ones.” |
| E10.2 | supporting | Table 3, col (III), row Complex tasks 1 | Regression of acceptance rate on complex tasks and working years |  |  |  |  |  |  | 561320 | – 0.021** | -0.021 | regression_coefficient |  | 0.004 |  |  | ** |  |  | p. 6 ✓ “Complex tasks 1   – 0.021**” |  |
| E10.3 | supporting | Table 3, col (IV), row Complex tasks 1 | Regression with complex tasks, working years, reading time, and generated text |  |  |  |  |  |  | 481763 | – 0.031*** | -0.031 | regression_coefficient |  | 0.003 |  |  | *** |  |  | p. 6 ✓ “Complex tasks 1    – 0.031***” |  |

*Why E10.1 is the main estimate:* The base column for complex tasks effect without additional seniority continuous variable.

### E11 — In CodeFuse quasi-experiment, Treatment group versus Control group on Acceptance rate, for Senior vs junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11.1 | main | Table 3, col (I), row Senior programmer (0/1) | Regression of acceptance rate on senior dummy |  |  |  |  |  |  | 561320 | – 0.019** | -0.019 | regression_coefficient |  | 0.007 |  |  | ** |  |  | p. 6 ✓ “Senior programmer (0/1) – 0.019**” | p. 4 ✓ “We detect only a 2% lower acceptance rate for senior programmers.” |
| E11.2 | supporting | Table 3, col (II), row Senior programmer (0/1) | Regression of acceptance rate on senior dummy and complex tasks |  |  |  |  |  |  | 561320 | – 0.019** | -0.019 | regression_coefficient |  | 0.007 |  |  | ** |  |  | p. 6 ✓ “Senior programmer (0/1)  – 0.019**” |  |

*Why E11.1 is the main estimate:* Primary column evaluating senior programmer effect on acceptance rate.

### E12 — In CodeFuse quasi-experiment, Treatment group versus Control group on Reading time, for Complex vs simple tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12.1 | main | Table 4, col (I), row Complex tasks 2 | Regression of reading time on complex tasks and senior dummy |  |  |  |  |  |  | 561320 | -50.60 | -50.6 | regression_coefficient | milliseconds per line | 61.3 |  |  |  |  |  | p. 6 ✓ “Complex tasks 2 -50.60” |  |
| E12.2 | supporting | Table 4, col (II), row Complex tasks 2 | Regression of reading time on complex tasks and working years |  |  |  |  |  |  | 561320 | -49.30 | -49.3 | regression_coefficient | milliseconds per line | 61.36 |  |  |  |  |  | p. 6 ✓ “Complex tasks 2  -49.30” |  |

*Why E12.1 is the main estimate:* Column focusing on senior programmer classification.

### E13 — In CodeFuse quasi-experiment, Treatment group versus Control group on Reading time, for Senior vs junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13.1 | main | Table 4, col (I), row Senior programmer (0/1) | Regression of reading time on senior dummy |  |  |  |  |  |  | 561320 | 38.82 | 38.82 | regression_coefficient | milliseconds per line | 180.59 |  |  |  |  |  | p. 6 ✓ “Senior programmer (0/1) 38.82” |  |

*Why E13.1 is the main estimate:* Only specification testing senior dummy on reading time.

### E14 — In CodeFuse quasi-experiment, Treatment group versus Control group on Reading time, for By working years.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14.1 | main | Table 4, col (II), row Number of working years | Regression of reading time on working years |  |  |  |  |  |  | 561320 | -39.85 | -39.85 | regression_coefficient | milliseconds per line | 63.06 |  |  |  |  |  | p. 6 ✓ “Number of working years  -39.85” |  |

*Why E14.1 is the main estimate:* Only specification testing continuous working years on reading time.

### E15 — In CodeFuse quasi-experiment, Model version 2 versus Model version 1 on Acceptance rate, for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15.1 | main | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 | Regression of acceptance rate on model version, senior dummy, and interaction |  |  |  |  |  |  | 816710 | 0.0101*** | 0.0101 | regression_coefficient |  | 0.00168 |  |  | *** |  |  | p. 7 ✓ “Model version 2 0.0101***” |  |

*Why E15.1 is the main estimate:* Model 2 standalone effect in the acceptance regression model.

### E16 — In CodeFuse quasi-experiment, Model version 3 versus Model version 1 on Acceptance rate, for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16.1 | main | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 3 | Regression of acceptance rate on model version, senior dummy, and interaction |  |  |  |  |  |  | 816710 | 0.0331*** | 0.0331 | regression_coefficient |  | 0.00149 |  |  | *** |  |  | p. 7 ✓ “Model version 3 0.0331***” |  |

*Why E16.1 is the main estimate:* Model 3 standalone effect.

### E17 — In CodeFuse quasi-experiment, Model version 2 versus Model version 1 on Acceptance rate, for Senior vs junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17.1 | main | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 * Senior programmer (0/1) | Interaction term for model version 2 and senior dummy |  |  |  |  |  |  | 816710 | – 0.00569** | -0.00569 | interaction |  | 0.00239 |  |  | ** |  |  | p. 7 ✓ “Model version 2 * Senior programmer (0/1) – 0.00569**” |  |

*Why E17.1 is the main estimate:* The interaction component.

### E18 — In CodeFuse quasi-experiment, Model version 3 versus Model version 1 on Acceptance rate, for Senior vs junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18.1 | main | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 3 * Senior programmer (0/1) | Interaction term for model version 3 and senior dummy |  |  |  |  |  |  | 816710 | – 0.0138*** | -0.0138 | interaction |  | 0.00214 |  |  | *** |  |  | p. 7 ✓ “Model version 3 * Senior programmer (0/1) – 0.0138***” |  |

*Why E18.1 is the main estimate:* The interaction component.

### E19 — In CodeFuse quasi-experiment, User interface version 2 versus User interface version 1 on Acceptance rate, for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19.1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 | Regression of acceptance rate on UI version, senior dummy, and interaction |  |  |  |  |  |  | 541082 | 0.0865*** | 0.0865 | regression_coefficient |  | 0.00317 |  |  | *** |  |  | p. 7 ✓ “User interface version 2 0.0865***” |  |

*Why E19.1 is the main estimate:* UI version 2 standalone effect.

### E20 — In CodeFuse quasi-experiment, User interface version 3 versus User interface version 1 on Acceptance rate, for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20.1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 3 | Regression of acceptance rate on UI version, senior dummy, and interaction |  |  |  |  |  |  | 541082 | 0.0675*** | 0.0675 | regression_coefficient |  | 0.00298 |  |  | *** |  |  | p. 7 ✓ “User interface version 3 0.0675***” |  |

*Why E20.1 is the main estimate:* UI version 3 standalone effect.

### E21 — In CodeFuse quasi-experiment, User interface version 4 versus User interface version 1 on Acceptance rate, for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21.1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 4 | Regression of acceptance rate on UI version, senior dummy, and interaction |  |  |  |  |  |  | 541082 | 0.101*** | 0.101 | regression_coefficient |  | 0.00302 |  |  | *** |  |  | p. 7 ✓ “User interface version 4 0.101***” |  |

*Why E21.1 is the main estimate:* UI version 4 standalone effect.

### E22 — In CodeFuse quasi-experiment, User interface version 2 versus User interface version 1 on Acceptance rate, for Senior vs junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22.1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 * Senior programmer (0/1) | Interaction term for UI version 2 and senior dummy |  |  |  |  |  |  | 541082 | – 0.0188*** | -0.0188 | interaction |  | 0.00447 |  |  | *** |  |  | p. 7 ✓ “User interface version 2 * Senior programmer (0/1) – 0.0188***” |  |

*Why E22.1 is the main estimate:* Interaction component for UI version 2.

### E23 — In CodeFuse quasi-experiment, User interface version 3 versus User interface version 1 on Acceptance rate, for Senior vs junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23.1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 3 * Senior programmer (0/1) | Interaction term for UI version 3 and senior dummy |  |  |  |  |  |  | 541082 | – 0.00783* | -0.00783 | interaction |  | 0.00411 |  |  | * |  |  | p. 7 ✓ “User interface version 3 * Senior programmer (0/1) – 0.00783*” |  |

*Why E23.1 is the main estimate:* Interaction component for UI version 3.

### E24 — In CodeFuse quasi-experiment, User interface version 4 versus User interface version 1 on Acceptance rate, for Senior vs junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24.1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 4 * Senior programmer (0/1) | Interaction term for UI version 4 and senior dummy |  |  |  |  |  |  | 541082 | – 0.00975** | -0.00975 | interaction |  | 0.00421 |  |  | ** |  |  | p. 7 ✓ “User interface version 4 * Senior programmer (0/1) – 0.00975**” |  |

*Why E24.1 is the main estimate:* Interaction component for UI version 4.

### E25 — In CodeFuse quasi-experiment, Treatment group versus Control group on Number of tasks completed, for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25.1 | main | Table 7, col Log-linear model: Tasks, row Post*Treat | Log-linear diff-in-diff for tasks with fixed effects |  |  |  |  |  |  | 8911 | 0.220*** | 0.22 | difference_in_differences | log points | 0.043 |  |  | *** |  |  | p. 8 ✓ “Post*Treat  0.220***” | p. 8 ✓ “The log-linear estimates indicate that CodeFuse increased tasks completed and pull code lines requested by approximately 22%” |
| E25.2 | robustness | Table 7, col Poisson: Tasks, row Post*Treat | Poisson diff-in-diff for tasks with fixed effects |  |  |  |  |  |  | 7511 | 0.125* | 0.125 | difference_in_differences | log points | 0.05 |  |  | * |  |  | p. 8 ✓ “Post*Treat     0.125*” | p. 8 ✓ “The Poisson model yields qualitatively similar results, with estimated increases of 13%” |

*Why E25.1 is the main estimate:* Log-linear model is featured in text as the main robust alternative metrics model.

### E26 — In CodeFuse quasi-experiment, Treatment group versus Control group on Pull code lines requested, for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26.1 | main | Table 7, col Log-linear model: Pull code lines requested, row Post*Treat | Log-linear diff-in-diff for pull code lines requested |  |  |  |  |  |  | 9611 | 0.225*** | 0.225 | difference_in_differences | log points | 0.051 |  |  | *** |  |  | p. 8 ✓ “Post*Treat   0.225***” | p. 8 ✓ “and pull code lines requested by approximately 22%” |
| E26.2 | robustness | Table 7, col Poisson: Pull code lines requested, row Post*Treat | Poisson diff-in-diff for pull code lines requested |  |  |  |  |  |  | 9548 | 0.162** | 0.162 | difference_in_differences | log points | 0.044 |  |  | ** |  |  | p. 8 ✓ “Post*Treat      0.162**” | p. 8 ✓ “18%, and 20%, respectively” |

*Why E26.1 is the main estimate:* Log-linear model is the primary framework discussed.

### E27 — In CodeFuse quasi-experiment, Treatment group versus Control group on Commit code lines requested, for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27.1 | main | Table 7, col Log-linear model: Commit code lines requested, row Post*Treat | Log-linear diff-in-diff for commit code lines requested |  |  |  |  |  |  | 9807 | 0.423*** | 0.423 | difference_in_differences | log points | 0.043 |  |  | *** |  |  | p. 8 ✓ “Post*Treat    0.423***” | p. 8 ✓ “and commit code lines requested by 42%” |
| E27.2 | robustness | Table 7, col Poisson: Commit code lines requested, row Post*Treat | Poisson diff-in-diff for commit code lines requested |  |  |  |  |  |  | 9954 | 0.186*** | 0.186 | difference_in_differences | log points | 0.04 |  |  | *** |  |  | p. 8 ✓ “Post*Treat       0.186***” | p. 8 ✓ “and 20%, respectively” |

*Why E27.1 is the main estimate:* Main specification.

### E28 — In CodeFuse quasi-experiment, Treatment group versus Control group on Satisfaction with CodeFuse, for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28.1 | main | Table 6, panel Panel A: Satisfaction with CodeFuse (1   7) 1, col All sample | Survey unweighted mean |  |  |  |  | 5.74 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✗ “5.74” |  |

*Why E28.1 is the main estimate:* Descriptive survey mean level for all sample.

### E29 — In CodeFuse quasi-experiment, Treatment group versus Control group on Satisfaction with CodeFuse, for Senior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29.1 | main | Table 6, panel Panel A: Satisfaction with CodeFuse (1   7) 1, col Senior programmers | Survey unweighted mean |  |  |  |  | 5.72 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✗ “5.72” | p. 6 ✓ “Senior programmers reported only a slightly lower satisfaction level (5.72)” |

*Why E29.1 is the main estimate:* Descriptive survey mean level for senior programmers.

### E30 — In CodeFuse quasi-experiment, Treatment group versus Control group on Satisfaction with CodeFuse, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30.1 | main | Table 6, panel Panel A: Satisfaction with CodeFuse (1   7) 1, col Junior programmers | Survey unweighted mean |  |  |  |  | 5.77 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✗ “5.77” | p. 6 ✓ “compared to junior programmers (5.77).” |

*Why E30.1 is the main estimate:* Descriptive survey mean level for junior programmers.

### E31 — In CodeFuse quasi-experiment, Treatment group versus Control group on Code directly contributed by CodeFuse, for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31.1 | main | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col All sample | Survey unweighted mean |  |  |  |  | 17.83 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✗ “17.83” | p. 7 ✓ “On average, programmers reported that 17.8% of their code was produced by the tool.” |

*Why E31.1 is the main estimate:* Survey outcome on self-reported generated code contribution.

### E32 — In CodeFuse quasi-experiment, Treatment group versus Control group on Code directly contributed by CodeFuse, for Senior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32.1 | main | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Senior programmers | Survey unweighted mean |  |  |  |  | 16.91 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✗ “16.91” | p. 7 ✓ “Specifically, the figure was 16.9% for senior programmers” |

*Why E32.1 is the main estimate:* Survey outcome on self-reported generated code contribution for seniors.

### E33 — In CodeFuse quasi-experiment, Treatment group versus Control group on Code directly contributed by CodeFuse, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33.1 | main | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Junior programmers | Survey unweighted mean |  |  |  |  | 18.71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✗ “18.71” | p. 7 ✓ “and 18.7% for junior programmers.” |

*Why E33.1 is the main estimate:* Survey outcome on self-reported generated code contribution for juniors.

### E34 — In CodeFuse quasi-experiment, Treatment group versus Control group on Perceived usefulness of CodeFuse by task, for All sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34.1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Handle simple programming tasks | Survey unweighted mean proportion |  |  |  |  | 56.21 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Handle simple programming tasks 57.74 54.12 56.21” | p. 7 ✓ “The results indicate that the majority of respondents found CodeFuse most helpful for handling simple programming tasks (56%)” |

*Why E34.1 is the main estimate:* First row item for perceived usefulness scale.

### E35 — In CodeFuse quasi-experiment, Treatment group versus Control group on Perceived usefulness of CodeFuse by task, for Senior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35.1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Handle simple programming tasks | Survey unweighted mean proportion |  |  |  |  | 57.74 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Handle simple programming tasks 57.74” |  |

*Why E35.1 is the main estimate:* First row item for perceived usefulness scale, senior sample.

### E36 — In CodeFuse quasi-experiment, Treatment group versus Control group on Perceived usefulness of CodeFuse by task, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36.1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Handle simple programming tasks | Survey unweighted mean proportion |  |  |  |  | 54.12 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Handle simple programming tasks 57.74 54.12” |  |

*Why E36.1 is the main estimate:* First row item for perceived usefulness scale, junior sample.

### Estimands without a number

- E3: Graph 2 shows the effect for senior programmers, but it does not print the specific numbers, and the text only mentions it is positive but not statistically significant without supplying the value.
- E4: Graph 1 right panel plots the direct CodeFuse suggestion output effects on productivity, but no numbers are printed. The text offers a combined range '11%-18%' without assigning values to the specific metrics.
- E5: Graph 1 plots this outcome without specific numbers. The text uses a joint range (11-18%) for lines vs words but does not uniquely specify the exact number.
- E8: Graph 3 plots requests by working years with bars, but no precise estimates for the causal contrast are provided either in the graph or the text (only descriptive averages are stated in text).

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" [proposed: quasi experiment] (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["private_admin_data", "worker_household_survey"] (p. 2 ✓) |
| period_start_year | 2023 (p. 2 ✓) |
| period_start_month | 9 |
| period_end_year | 2023 (p. 2 ✓) |
| period_end_month | 11 |
| sample_size | 1219 (p. 2 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The quasi-experiment occurred as part of a staggered firm rollout, combined with a survey of programmers." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "software development" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "programmers working in other departments" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 884 (p. 2 ✓) |
| arm_description | "Worked without access to CodeFuse" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "programmers, belonging to two specific departments" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 335 (p. 2 ✓) |
| arm_description | "Received precise instructions and access to CodeFuse LLM" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Model version 1" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "programmers" (p. 6 ✗) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Used Model Version 1 of CodeFuse" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Model Version 1 of CodeFuse" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Model version 2" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "programmers" (p. 6 ✗) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Used Model Version 2 of CodeFuse" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "Model Version 2 of CodeFuse" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Model version 3" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "programmers" (p. 6 ✗) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Used Model Version 3 of CodeFuse" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "Model Version 3 of CodeFuse" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "User interface version 1" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "programmers" (p. 6 ✗) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Used User Interface Version 1 of CodeFuse" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "User interface version 2" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "programmers" (p. 6 ✗) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Used User Interface Version 2 of CodeFuse" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "User interface version 3" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "programmers" (p. 6 ✗) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Used User Interface Version 3 of CodeFuse" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "User interface version 4" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "programmers" (p. 6 ✗) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Used User Interface Version 4 of CodeFuse" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

## The assembled record and its checks

1 task(s), 9 arm(s), 68 result row(s) (26 reference-arm rows, 58 marked main). Quotes found: 227/234.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Lines of output code (log) | All sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Log-linear model: Code output, row Post*Treat |
| T1 | T1 | C | Lines of output code (log) | All sample |  | main | ✓ |  |  |  | 0.552*** | 0.103 | *** | Table 7, col Log-linear model: Code output, row Post*Treat |
| T1 | T1 | C | Lines of output code (log) | All sample |  | robustness |  |  |  |  | 0.283*** | 0.078 | *** | Table 7, col Poisson: Code output, row Post*Treat |
| T1 | T1 | C | Lines of output code (log) | All sample |  | supporting |  |  | 0.33 |  |  |  |  | Table 1, col A. Treatment group Mean / B. Control group Mean, row Change (b)-(a) |
| T1 | C |  | Lines of output code (log) | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Lines of output code (log) | Junior programmers |  | main | ✓ |  |  |  | 67% |  |  | text |
| T1 | C |  | Log (AI code lines requested) | Senior vs junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (I), row Senior programmer (0/1 dummy) |
| T1 | T1 | C | Log (AI code lines requested) | Senior vs junior programmers |  | main | ✓ |  |  |  | – 0.643 *** | 0.181 | *** | Table 2, col (I), row Senior programmer (0/1 dummy) |
| T1 | C |  | Log (AI code lines requested) | By working years |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (II), row Number of working years |
| T1 | T1 | C | Log (AI code lines requested) | By working years |  | main | ✓ |  |  |  | – 0.093 *** | 0.044 | *** | Table 2, col (II), row Number of working years |
| T1 | C |  | Acceptance rate | By working years |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (III), row Number of working years |
| T1 | T1 | C | Acceptance rate | By working years |  | main | ✓ |  |  |  | – 0.002 | 0.002 |  | Table 3, col (III), row Number of working years |
| T1 | T1 | C | Acceptance rate | By working years |  | supporting |  |  |  |  | – 0.003 | 0.002 |  | Table 3, col (IV), row Number of working years |
| T1 | C |  | Acceptance rate | Complex vs simple tasks |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (II), row Complex tasks 1 |
| T1 | T1 | C | Acceptance rate | Complex vs simple tasks |  | main | ✓ |  |  |  | – 0.021*** | 0.004 | *** | Table 3, col (II), row Complex tasks 1 |
| T1 | T1 | C | Acceptance rate | Complex vs simple tasks |  | supporting |  |  |  |  | – 0.021** | 0.004 | ** | Table 3, col (III), row Complex tasks 1 |
| T1 | T1 | C | Acceptance rate | Complex vs simple tasks |  | supporting |  |  |  |  | – 0.031*** | 0.003 | *** | Table 3, col (IV), row Complex tasks 1 |
| T1 | C |  | Acceptance rate | Senior vs junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (I), row Senior programmer (0/1) |
| T1 | T1 | C | Acceptance rate | Senior vs junior programmers |  | main | ✓ |  |  |  | – 0.019** | 0.007 | ** | Table 3, col (I), row Senior programmer (0/1) |
| T1 | T1 | C | Acceptance rate | Senior vs junior programmers |  | supporting |  |  |  |  | – 0.019** | 0.007 | ** | Table 3, col (II), row Senior programmer (0/1) |
| T1 | C |  | Reading time | Complex vs simple tasks |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (I), row Complex tasks 2 |
| T1 | T1 | C | Reading time | Complex vs simple tasks |  | main | ✓ |  |  |  | -50.60 | 61.3 |  | Table 4, col (I), row Complex tasks 2 |
| T1 | T1 | C | Reading time | Complex vs simple tasks |  | supporting |  |  |  |  | -49.30 | 61.36 |  | Table 4, col (II), row Complex tasks 2 |
| T1 | C |  | Reading time | Senior vs junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (I), row Senior programmer (0/1) |
| T1 | T1 | C | Reading time | Senior vs junior programmers |  | main | ✓ |  |  |  | 38.82 | 180.59 |  | Table 4, col (I), row Senior programmer (0/1) |
| T1 | C |  | Reading time | By working years |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (II), row Number of working years |
| T1 | T1 | C | Reading time | By working years |  | main | ✓ |  |  |  | -39.85 | 63.06 |  | Table 4, col (II), row Number of working years |
| T1 | C2 |  | Acceptance rate | All sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 |
| T1 | T2 | C2 | Acceptance rate | All sample |  | main | ✓ |  |  |  | 0.0101*** | 0.00168 | *** | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 |
| T1 | T3 | C2 | Acceptance rate | All sample |  | main | ✓ |  |  |  | 0.0331*** | 0.00149 | *** | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 3 |
| T1 | C2 |  | Acceptance rate | Senior vs junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 * Senior programmer (0/1) |
| T1 | T2 | C2 | Acceptance rate | Senior vs junior programmers |  | main | ✓ |  |  |  | – 0.00569** | 0.00239 | ** | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 * Senior programmer (0/1) |
| T1 | T3 | C2 | Acceptance rate | Senior vs junior programmers |  | main | ✓ |  |  |  | – 0.0138*** | 0.00214 | *** | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 3 * Senior programmer (0/1) |
| T1 | C3 |  | Acceptance rate | All sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 |
| T1 | T4 | C3 | Acceptance rate | All sample |  | main | ✓ |  |  |  | 0.0865*** | 0.00317 | *** | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 |
| T1 | T5 | C3 | Acceptance rate | All sample |  | main | ✓ |  |  |  | 0.0675*** | 0.00298 | *** | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 3 |
| T1 | T6 | C3 | Acceptance rate | All sample |  | main | ✓ |  |  |  | 0.101*** | 0.00302 | *** | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 4 |
| T1 | C3 |  | Acceptance rate | Senior vs junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 * Senior programmer (0/1) |
| T1 | T4 | C3 | Acceptance rate | Senior vs junior programmers |  | main | ✓ |  |  |  | – 0.0188*** | 0.00447 | *** | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 * Senior programmer (0/1) |
| T1 | T5 | C3 | Acceptance rate | Senior vs junior programmers |  | main | ✓ |  |  |  | – 0.00783* | 0.00411 | * | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 3 * Senior programmer (0/1) |
| T1 | T6 | C3 | Acceptance rate | Senior vs junior programmers |  | main | ✓ |  |  |  | – 0.00975** | 0.00421 | ** | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 4 * Senior programmer (0/1) |
| T1 | C |  | Number of tasks completed | All sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Log-linear model: Tasks, row Post*Treat |
| T1 | T1 | C | Number of tasks completed | All sample |  | main | ✓ |  |  |  | 0.220*** | 0.043 | *** | Table 7, col Log-linear model: Tasks, row Post*Treat |
| T1 | T1 | C | Number of tasks completed | All sample |  | robustness |  |  |  |  | 0.125* | 0.05 | * | Table 7, col Poisson: Tasks, row Post*Treat |
| T1 | C |  | Pull code lines requested | All sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Log-linear model: Pull code lines requested, row Post*Treat |
| T1 | T1 | C | Pull code lines requested | All sample |  | main | ✓ |  |  |  | 0.225*** | 0.051 | *** | Table 7, col Log-linear model: Pull code lines requested, row Post*Treat |
| T1 | T1 | C | Pull code lines requested | All sample |  | robustness |  |  |  |  | 0.162** | 0.044 | ** | Table 7, col Poisson: Pull code lines requested, row Post*Treat |
| T1 | C |  | Commit code lines requested | All sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Log-linear model: Commit code lines requested, row Post*Treat |
| T1 | T1 | C | Commit code lines requested | All sample |  | main | ✓ |  |  |  | 0.423*** | 0.043 | *** | Table 7, col Log-linear model: Commit code lines requested, row Post*Treat |
| T1 | T1 | C | Commit code lines requested | All sample |  | robustness |  |  |  |  | 0.186*** | 0.04 | *** | Table 7, col Poisson: Commit code lines requested, row Post*Treat |
| T1 | C |  | Satisfaction with CodeFuse | All sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1   7) 1, col All sample |
| T1 | T1 | C | Satisfaction with CodeFuse | All sample |  | main | ✓ |  | 5.74 |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1   7) 1, col All sample |
| T1 | C |  | Satisfaction with CodeFuse | Senior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1   7) 1, col Senior programmers |
| T1 | T1 | C | Satisfaction with CodeFuse | Senior programmers |  | main | ✓ |  | 5.72 |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1   7) 1, col Senior programmers |
| T1 | C |  | Satisfaction with CodeFuse | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1   7) 1, col Junior programmers |
| T1 | T1 | C | Satisfaction with CodeFuse | Junior programmers |  | main | ✓ |  | 5.77 |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1   7) 1, col Junior programmers |
| T1 | C |  | Code directly contributed by CodeFuse | All sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col All sample |
| T1 | T1 | C | Code directly contributed by CodeFuse | All sample |  | main | ✓ |  | 17.83 |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col All sample |
| T1 | C |  | Code directly contributed by CodeFuse | Senior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Senior programmers |
| T1 | T1 | C | Code directly contributed by CodeFuse | Senior programmers |  | main | ✓ |  | 16.91 |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Senior programmers |
| T1 | C |  | Code directly contributed by CodeFuse | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Junior programmers |
| T1 | T1 | C | Code directly contributed by CodeFuse | Junior programmers |  | main | ✓ |  | 18.71 |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Junior programmers |
| T1 | C |  | Perceived usefulness of CodeFuse by task | All sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Handle simple programming tasks |
| T1 | T1 | C | Perceived usefulness of CodeFuse by task | All sample |  | main | ✓ |  | 56.21 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Handle simple programming tasks |
| T1 | C |  | Perceived usefulness of CodeFuse by task | Senior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Handle simple programming tasks |
| T1 | T1 | C | Perceived usefulness of CodeFuse by task | Senior programmers |  | main | ✓ |  | 57.74 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Handle simple programming tasks |
| T1 | C |  | Perceived usefulness of CodeFuse by task | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Handle simple programming tasks |
| T1 | T1 | C | Perceived usefulness of CodeFuse by task | Junior programmers |  | main | ✓ |  | 54.12 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Handle simple programming tasks |

### Checks: 7 failing, 303 warnings

- **fail** `tasks[0].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 6): "individual code suggestions... Both the CodeFuse model and its user interface evolved over time."
- **fail** `tasks[0].arms[3].sample_population` quote_not_found: quote not found in the PDF text (p. 6): "individual code suggestions... Both the CodeFuse model and its user interface evolved over time."
- **fail** `tasks[0].arms[4].sample_population` quote_not_found: quote not found in the PDF text (p. 6): "individual code suggestions... Both the CodeFuse model and its user interface evolved over time."
- **fail** `tasks[0].arms[5].sample_population` quote_not_found: quote not found in the PDF text (p. 6): "individual code suggestions... Both the CodeFuse model and its user interface evolved over time."
- **fail** `tasks[0].arms[6].sample_population` quote_not_found: quote not found in the PDF text (p. 6): "individual code suggestions... Both the CodeFuse model and its user interface evolved over time."
- **fail** `tasks[0].arms[7].sample_population` quote_not_found: quote not found in the PDF text (p. 6): "individual code suggestions... Both the CodeFuse model and its user interface evolved over time."
- **fail** `tasks[0].arms[8].sample_population` quote_not_found: quote not found in the PDF text (p. 6): "individual code suggestions... Both the CodeFuse model and its user interface evolved over time."
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 8533 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 9324 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 3350 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.181 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 3350 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 481763 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` n_not_in_quote: n_obs = 561320 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 481763 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 61.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 61.36 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 180.59 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 63.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 816710 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.00168 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 816710 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.00149 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 816710 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.00239 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 816710 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.00214 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.00317 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.00298 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.00302 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.00447 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.00411 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.00421 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 8911 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 7511 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 9611 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.051 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 9548 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 9807 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 9954 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `exhibits[Table 1].panels[3].header[1]` exhibit_column_unreferenced: column “A. Treatment group Obs” of Table 1 Change (b)-(a) is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[3].header[3]` exhibit_column_unreferenced: column “A. Treatment group Std. Dev.” of Table 1 Change (b)-(a) is never cited although the panel is in use
- …
