# Split extraction, a trial — Generative AI and labour productivity: A quasi experiment on coding (92a1197547e2)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 113,996 input and 104,978 output tokens, about $1.49. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Programmers' regular work | Programmers' daily work producing lines of code and completing programming tasks, observed over 12 weeks, with interactions with the CodeFuse LLM recorded. | 1219 programmers | p. 2 ✓ “We conducted a controlled experiment to measure the productivity impact of using CodeFuse, an LLM introduced to assist with coding specific programmer teams.” |
| T2 | Ex-post survey of programmers | A survey among programmers who had used CodeFuse, assessing their satisfaction and perceived usefulness of the tool across different tasks. | 459 programmers | p. 6 ✓ “We conducted a survey among programmers who had used CodeFuse.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Did not receive information about or access to CodeFuse. | control group programmers | 884 | p. 2 ✓ “control group of 884 programmers working in other departments who were not informed about the introduction of CodeFuse.” | p. 2 ✓ “control group of 884 programmers working in other departments who were not informed about the introduction of CodeFuse.” |
| T1 | T1 |  |  | Treatment group | Received precise instructions about the new LLM and started to use the CodeFuse. | treatment group programmers | 335 | p. 2 ✓ “A treatment group of 335 programmers, belonging to two specific departments” | p. 2 ✓ “A treatment group of 335 programmers, belonging to two specific departments, was informed and received precise instructions about the new LLM from September 4th, 2023 to October 14th and started to use the CodeFuse during this period.” |
| C2 | T1 | yes | none | Treated group reference | Access to CodeFuse without comparison condition. | treatment group programmers | 335 | p. 2 ✓ “A treatment group of 335 programmers, belonging to two specific departments” | p. 2 ✓ “We identified employees who used CodeFuse as the treatment group and paired them with comparable employees in the control group to assess the impact of AI on their productivity.” |
| C3 | T1 | yes | other_ai | Model Version 1 | CodeFuse Model Version 1 | programmers using CodeFuse |  |  | p. 6 ✓ “Specifically, the model underwent three iterations (Model Version 1, 2, and 3), while the user interface evolved through four versions (UI Version 1 – 4).” |
| T2 | T1 |  |  | Model Version 2 | CodeFuse Model Version 2 | programmers using CodeFuse |  |  | p. 6 ✓ “First, the capability of the underlying model may affect user uptake — less powerful models may generate less relevant suggestions, leading to lower acceptance.” |
| T3 | T1 |  |  | Model Version 3 | CodeFuse Model Version 3 | programmers using CodeFuse |  |  | p. 6 ✓ “Higher version numbers correspond to newer releases, with improvements either in model quality or in user interface usability.” |
| C4 | T1 | yes | other_ai | UI Version 1 | CodeFuse User Interface Version 1 | programmers using CodeFuse |  |  | p. 6 ✓ “Second, the user interface design may play a critical role: a more intuitive and efficient interface could encourage greater engagement” |
| T4 | T1 |  |  | UI Version 2 | CodeFuse User Interface Version 2 | programmers using CodeFuse |  |  | p. 7 ✓ “Model version and User interface version indicate the version number of CodeFuse ’ s underlying LLM and interface, respectively.” |
| T5 | T1 |  |  | UI Version 3 | CodeFuse User Interface Version 3 | programmers using CodeFuse |  |  | p. 6 ✓ “upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| T6 | T1 |  |  | UI Version 4 | CodeFuse User Interface Version 4 | programmers using CodeFuse |  |  | p. 6 ✓ “enhancements to the user interface had a larger effect — particularly among junior programmers.” |
| C5 | T2 | yes | none | Survey reference | Programmers who had used CodeFuse answering a survey. | surveyed programmers | 459 | p. 6 ✓ “We received responses from 459 programmers, including 265 senior and 194 junior developers.” | p. 6 ✓ “We received responses from 459 programmers, including 265 senior and 194 junior developers.” |
| T7 | T2 |  |  | Survey participants | Programmers who had used CodeFuse answering a survey. | surveyed programmers | 459 | p. 6 ✓ “We received responses from 459 programmers” | p. 6 ✓ “The survey focused on user satisfaction and the tool ’ s contribution to programming tasks.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_1 | Lines of output code | log count | up | performance | output_count | productivity_time | worker | extracted from version control or code logs | p. 3 ✓ “Our key dependent variable is the volume of lines of code, which is an important indicator of work output for programmers in a tech company.” |
| out_2 | Number of requests to the LLM | count | neutral | behaviour |  | adoption_usage | worker | logged LLM requests | p. 5 ✓ “The number of requests per user is determined by the average number of times a programmer, categorised by years of work experience, has requested assistance from the LLM” |
| out_3 | Acceptance rate of suggestions | proportion | up | behaviour |  | adoption_usage | worker | AI application comparing suggested lines with final output | p. 5 ✓ “The acceptance rate represents the proportion of these requests for which a programmer has accepted the suggestions offered by the LLM application with less than 50% human modification.” |
| out_4 | Reading time per line | time per line | down | performance | duration | productivity_time | worker | time from receiving code suggestion to accepting or rejecting it | p. 5 ✓ “Reading time is the time needed for the programmer to read the CodeFuse suggestion, normalized by the number of rows in the specific program.” |
| out_5 | Words suggested by CodeFuse and used in code | count | up | performance | output_count | productivity_time | worker | number of words incorporated into code | p. 4 ✓ “Generated text measures how many words the AI helped to write in the program code.” |
| out_6 | Lines of code directly suggested by CodeFuse | count | up | performance | output_count | productivity_time | worker | logged code from LLM suggestions | p. 4 ✓ “This panel reports the productivity increase in terms of: (i) the number of lines of code directly suggested by CodeFuse” |
| out_7 | Tasks completed | count | up | performance | output_count | productivity_time | worker | tracker of assigned and completed programming units | p. 7 ✓ “Number of tasks completed. This metric captures the actual number of programming tasks assigned and completed.” |
| out_8 | Pull code lines requested | count | up | performance | output_count | productivity_time | worker | lines pulled from remote repositories | p. 7 ✓ “This measures the amount of external code pulled from remote repositories (e.g., GitHub, GitLab) into the local environment.” |
| out_9 | Commit code lines requested | count | up | performance | output_count | productivity_time | worker | lines committed to local repository | p. 8 ✓ “This tracks the number of lines saved to the local repository (i.e., “ committed ” ), reflecting meaningful progress and organization of code over time.” |
| out_10 | Satisfaction with CodeFuse | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | self-reported survey | p. 6 ✓ “Panel A reports the results on the level of satisfaction with the CodeFuse application, which is rated on a scale from 1 (lowest) to 7 (highest).” |
| out_11 | Code directly contributed by CodeFuse | percentage | neutral | subjective |  | adoption_usage | worker | self-reported survey estimate | p. 6 ✓ “We also asked a subset of survey participants to estimate the share of their weekly code output that was directly generated by CodeFuse” |
| out_12 | Perceived usefulness - Assist with programming roadblocks | percentage | up | subjective |  | secondary_outcome | worker | self-reported survey selection | p. 7 ✓ “Respondents could select multiple tasks for which they found CodeFuse helpful; as a result, percentages are not mutually exclusive and may exceed 100%.” |
| out_13 | Perceived usefulness - Help read and understand code | percentage | up | subjective |  | secondary_outcome | worker | self-reported survey selection | p. 7 ✓ “The results indicate that the majority of respondents found CodeFuse most helpful for handling simple programming tasks (56%) and for reading and understanding code (44%).” |
| out_14 | Perceived usefulness - Improve test coverage and code quality | percentage | up | subjective |  | secondary_outcome | worker | self-reported survey selection | p. 6 ✗ “Panel C reports the result on the perceived usefulness of CodeFuse across specific programming tasks.” |
| out_15 | Perceived usefulness - Quickly identify and fix bugs | percentage | up | subjective |  | secondary_outcome | worker | self-reported survey selection | p. 7 ✓ “In contrast, only 22% found it helpful for identifying and fixing bugs, and just 16% found it useful for supporting creative coding tasks.” |
| out_16 | Perceived usefulness - Handle simple programming tasks | percentage | up | subjective |  | secondary_outcome | worker | self-reported survey selection | p. 7 ✓ “Respondents were asked to indicate whether they found CodeFuse helpful for various tasks.” |
| out_17 | Perceived usefulness - Support creative coding tasks | percentage | up | subjective |  | secondary_outcome | worker | self-reported survey selection | p. 7 ✓ “These findings suggest that CodeFuse is currently more effective for routine or well-defined programming tasks than for complex or creative activities.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T1 | T1 vs C | out_1 | full sample | Post-treatment | ai_vs_no_ai |  | Table 1, Graph 1, Table 7 | In Programmers' regular work, Treatment group versus Control group on Lines of output code, at Post-treatment. | p. 2 ✓ “The results suggest that LLMs can boost productivity for programmers.” |
| est_2 | T1 | T1 vs C | out_1 | Junior programmers | Post-treatment | ai_vs_no_ai |  | Graph 2 | In Programmers' regular work, Treatment group versus Control group on Lines of output code, for Junior programmers, at Post-treatment. | p. 2 ✓ “productivity increases only among junior programmers.” |
| est_3 | T1 | T1 vs C | out_1 | Senior programmers | Post-treatment | ai_vs_no_ai |  | Graph 2 | In Programmers' regular work, Treatment group versus Control group on Lines of output code, for Senior programmers, at Post-treatment. | p. 4 ✓ “In contrast, the impact on more senior employees is positive but not statistically significant.” |
| est_4 | T1 | T1 vs C2 | out_6 | full sample |  | other |  | Graph 1 | In Programmers' regular work, Treatment group versus Treated group reference on Lines of code directly suggested by CodeFuse. | p. 2 ✓ “Roughly one third of this increase can be attributed to the code lines generated by the LLM directly” |
| est_5 | T1 | T1 vs C2 | out_5 | full sample |  | other |  | Graph 1 | In Programmers' regular work, Treatment group versus Treated group reference on Words suggested by CodeFuse and used in code. | p. 3 ✓ “The results reported in the right panel of Graph 1 indicate that direct LLM output contributes only to a 11%-18% increase in productivity” |
| est_6 | T1 | T1 vs C2 | out_2 | Senior programmers vs Junior programmers |  | association |  | Graph 3, Table 2 | In Programmers' regular work, Treatment group versus Treated group reference on Number of requests to the LLM, for Senior programmers vs Junior programmers. | p. 4 ✓ “From the first column, we can see that senior programmers solicit AI advice approximately 70% less frequently than junior programmers.” |
| est_7 | T1 | T1 vs C2 | out_2 | 1 additional working year |  | association |  | Table 2 | In Programmers' regular work, Treatment group versus Treated group reference on Number of requests to the LLM, for 1 additional working year. | p. 4 ✓ “From the second column, we observe that help requests decline with years of experience.” |
| est_8 | T1 | T1 vs C2 | out_3 | full sample |  | other |  | Graph 3 | In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions. | p. 4 ✓ “The blue line indicates that between 15% and 20% of the time (right scale), programmers, regardless of their seniority, used the suggestions of CodeFuse.” |
| est_9 | T1 | T1 vs C2 | out_3 | Senior programmers vs Junior programmers |  | association |  | Graph 3, Table 3 | In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Senior programmers vs Junior programmers. | p. 4 ✓ “We detect only a 2% lower acceptance rate for senior programmers.” |
| est_10 | T1 | T1 vs C2 | out_3 | 1 additional working year |  | association |  | Table 3 | In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for 1 additional working year. | p. 4 ✓ “Moreover, when we consider a more granular measure of work experience (number of working years), the difference is not statistically significant and the acceptance rate is similar” |
| est_11 | T1 | T1 vs C2 | out_3 | Complex tasks vs Simple tasks |  | association |  | Graph 3, Table 3 | In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Complex tasks vs Simple tasks. | p. 4 ✓ “This result is also confirmed by the regression in Table 3 : the acceptance rate for complex tasks is only 2.1–3.1% lower than for simpler ones.” |
| est_12 | T1 | T1 vs C2 | out_4 | Senior programmers vs Junior programmers |  | association |  | Table 4 | In Programmers' regular work, Treatment group versus Treated group reference on Reading time per line, for Senior programmers vs Junior programmers. | p. 5 ✓ “The results show no substantial differences in attention levels among programmers of varying experience.” |
| est_13 | T1 | T1 vs C2 | out_4 | 1 additional working year |  | association |  | Table 4 | In Programmers' regular work, Treatment group versus Treated group reference on Reading time per line, for 1 additional working year. | p. 5 ✓ “time (per unit of line of suggestions) correlates with the senior pro grammer dummy (column I) and the number of working years (column II” |
| est_14 | T1 | T1 vs C2 | out_4 | Complex tasks vs Simple tasks |  | association |  | Table 4 | In Programmers' regular work, Treatment group versus Treated group reference on Reading time per line, for Complex tasks vs Simple tasks. | p. 5 ✓ “Each observation corresponds to a task.” |
| est_15 | T1 | T2 vs C3 | out_3 | Junior programmers |  | ai_variant |  | Table 5 | In Programmers' regular work, Model Version 2 versus Model Version 1 on Acceptance rate of suggestions, for Junior programmers. | p. 6 ✓ “As reported in Table 5 , upgrades in both the model and the user interface significantly increased the acceptance rate of CodeFuse-generated suggestions.” |
| est_16 | T1 | T2 vs C3 | out_3 | Senior programmers vs Junior programmers |  | interaction |  | Table 5 | In Programmers' regular work, Model Version 2 versus Model Version 1 on Acceptance rate of suggestions, for Senior programmers vs Junior programmers. | p. 7 ✓ “Interaction terms test for heterogeneous effects between junior and senior programmers.” |
| est_17 | T1 | T3 vs C3 | out_3 | Junior programmers |  | ai_variant |  | Table 5 | In Programmers' regular work, Model Version 3 versus Model Version 1 on Acceptance rate of suggestions, for Junior programmers. | p. 7 ✓ “Model version 3” |
| est_18 | T1 | T3 vs C3 | out_3 | Senior programmers vs Junior programmers |  | interaction |  | Table 5 | In Programmers' regular work, Model Version 3 versus Model Version 1 on Acceptance rate of suggestions, for Senior programmers vs Junior programmers. | p. 7 ✓ “Model version 3 * Senior programmer (0/1)” |
| est_19 | T1 | T4 vs C4 | out_3 | Junior programmers |  | ai_variant |  | Table 5 | In Programmers' regular work, UI Version 2 versus UI Version 1 on Acceptance rate of suggestions, for Junior programmers. | p. 7 ✓ “User interface version 2” |
| est_20 | T1 | T4 vs C4 | out_3 | Senior programmers vs Junior programmers |  | interaction |  | Table 5 | In Programmers' regular work, UI Version 2 versus UI Version 1 on Acceptance rate of suggestions, for Senior programmers vs Junior programmers. | p. 7 ✓ “User interface version 2 * Senior programmer (0/1)” |
| est_21 | T1 | T5 vs C4 | out_3 | Junior programmers |  | ai_variant |  | Table 5 | In Programmers' regular work, UI Version 3 versus UI Version 1 on Acceptance rate of suggestions, for Junior programmers. | p. 7 ✓ “User interface version 3” |
| est_22 | T1 | T5 vs C4 | out_3 | Senior programmers vs Junior programmers |  | interaction |  | Table 5 | In Programmers' regular work, UI Version 3 versus UI Version 1 on Acceptance rate of suggestions, for Senior programmers vs Junior programmers. | p. 7 ✓ “User interface version 3 * Senior programmer (0/1)” |
| est_23 | T1 | T6 vs C4 | out_3 | Junior programmers |  | ai_variant |  | Table 5 | In Programmers' regular work, UI Version 4 versus UI Version 1 on Acceptance rate of suggestions, for Junior programmers. | p. 7 ✓ “User interface version 4” |
| est_24 | T1 | T6 vs C4 | out_3 | Senior programmers vs Junior programmers |  | interaction |  | Table 5 | In Programmers' regular work, UI Version 4 versus UI Version 1 on Acceptance rate of suggestions, for Senior programmers vs Junior programmers. | p. 7 ✓ “User interface version 4 * Senior programmer (0/1)” |
| est_25 | T1 | T1 vs C | out_7 | full sample | Post-treatment | ai_vs_no_ai |  | Table 7 | In Programmers' regular work, Treatment group versus Control group on Tasks completed, at Post-treatment. | p. 8 ✓ “The log-linear estimates indicate that CodeFuse increased tasks completed” |
| est_26 | T1 | T1 vs C | out_8 | full sample | Post-treatment | ai_vs_no_ai |  | Table 7 | In Programmers' regular work, Treatment group versus Control group on Pull code lines requested, at Post-treatment. | p. 8 ✓ “and pull code lines requested by approximately 22%” |
| est_27 | T1 | T1 vs C | out_9 | full sample | Post-treatment | ai_vs_no_ai |  | Table 7 | In Programmers' regular work, Treatment group versus Control group on Commit code lines requested, at Post-treatment. | p. 8 ✓ “and commit code lines requested by 42%.” |
| est_28 | T2 | T7 vs C5 | out_10 | full sample |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Satisfaction with CodeFuse. | p. 6 ✓ “The overall average score was 5.74.” |
| est_29 | T2 | T7 vs C5 | out_10 | Senior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Satisfaction with CodeFuse, for Senior programmers. | p. 6 ✓ “Senior programmers reported only a slightly lower satisfaction level (5.72) compared to junior programmers (5.77).” |
| est_30 | T2 | T7 vs C5 | out_10 | Junior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Satisfaction with CodeFuse, for Junior programmers. | p. 6 ✓ “These similar scores indicate that senior developers value CodeFuse ’ s functionality as much as their junior counterparts” |
| est_31 | T2 | T7 vs C5 | out_11 | full sample |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Code directly contributed by CodeFuse. | p. 6 ✓ “On average, programmers reported that 17.8% of their code was produced by the tool.” |
| est_32 | T2 | T7 vs C5 | out_11 | Senior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Code directly contributed by CodeFuse, for Senior programmers. | p. 6 ✓ “Specifically, the figure was 16.9% for senior programmers” |
| est_33 | T2 | T7 vs C5 | out_11 | Junior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Code directly contributed by CodeFuse, for Junior programmers. | p. 6 ✓ “and 18.7% for junior programmers.” |
| est_34 | T2 | T7 vs C5 | out_12 | full sample |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Assist with programming roadblocks. | p. 7 ✓ “Assist with programming roadblocks” |
| est_35 | T2 | T7 vs C5 | out_12 | Senior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Assist with programming roadblocks, for Senior programmers. | p. 7 ✗ “Assist with programming roadblocks (Senior programmers)” |
| est_36 | T2 | T7 vs C5 | out_12 | Junior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Assist with programming roadblocks, for Junior programmers. | p. 7 ✗ “Assist with programming roadblocks (Junior programmers)” |
| est_37 | T2 | T7 vs C5 | out_13 | full sample |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Help read and understand code. | p. 7 ✓ “Help read and understand code” |
| est_38 | T2 | T7 vs C5 | out_13 | Senior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Help read and understand code, for Senior programmers. | p. 7 ✓ “Disaggregating the results by experience level reveals a notable difference in one area: reading and understanding code.” |
| est_39 | T2 | T7 vs C5 | out_13 | Junior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Help read and understand code, for Junior programmers. | p. 7 ✓ “Half of junior programmers reported this feature as helpful, compared to only 40% of senior programmers.” |
| est_40 | T2 | T7 vs C5 | out_14 | full sample |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Improve test coverage and code quality. | p. 7 ✓ “Improve test coverage and code quality” |
| est_41 | T2 | T7 vs C5 | out_14 | Senior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Improve test coverage and code quality, for Senior programmers. | p. 7 ✗ “Improve test coverage and code quality (Senior programmers)” |
| est_42 | T2 | T7 vs C5 | out_14 | Junior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Improve test coverage and code quality, for Junior programmers. | p. 7 ✗ “Improve test coverage and code quality (Junior programmers)” |
| est_43 | T2 | T7 vs C5 | out_15 | full sample |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Quickly identify and fix bugs. | p. 7 ✓ “Quickly identify and fix bugs” |
| est_44 | T2 | T7 vs C5 | out_15 | Senior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Quickly identify and fix bugs, for Senior programmers. | p. 7 ✗ “Quickly identify and fix bugs (Senior programmers)” |
| est_45 | T2 | T7 vs C5 | out_15 | Junior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Quickly identify and fix bugs, for Junior programmers. | p. 7 ✗ “Quickly identify and fix bugs (Junior programmers)” |
| est_46 | T2 | T7 vs C5 | out_16 | full sample |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Handle simple programming tasks. | p. 7 ✓ “Handle simple programming tasks” |
| est_47 | T2 | T7 vs C5 | out_16 | Senior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Handle simple programming tasks, for Senior programmers. | p. 7 ✗ “Handle simple programming tasks (Senior programmers)” |
| est_48 | T2 | T7 vs C5 | out_16 | Junior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Handle simple programming tasks, for Junior programmers. | p. 7 ✗ “Handle simple programming tasks (Junior programmers)” |
| est_49 | T2 | T7 vs C5 | out_17 | full sample |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Support creative coding tasks. | p. 7 ✓ “Support creative coding tasks” |
| est_50 | T2 | T7 vs C5 | out_17 | Senior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Support creative coding tasks, for Senior programmers. | p. 7 ✗ “Support creative coding tasks (Senior programmers)” |
| est_51 | T2 | T7 vs C5 | out_17 | Junior programmers |  | other |  | Table 6 | In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Support creative coding tasks, for Junior programmers. | p. 7 ✗ “Support creative coding tasks (Junior programmers)” |
| est_52 | T1 | T1 vs C2 | out_2 | Junior programmers |  | other |  | Graph 3 | In Programmers' regular work, Treatment group versus Treated group reference on Number of requests to the LLM, for Junior programmers. | p. 4 ✓ “It is around 900 for programmers with less than two years of experience over the 8-week period” |
| est_53 | T1 | T1 vs C2 | out_2 | Senior programmers |  | other |  | Graph 3 | In Programmers' regular work, Treatment group versus Treated group reference on Number of requests to the LLM, for Senior programmers. | p. 4 ✓ “For more experienced programmers (with more than 5 years), the number is roughly half, around 450” |
| est_54 | T1 | T1 vs C2 | out_3 | Junior programmers |  | other |  | Graph 3 | In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Junior programmers. | p. 4 ✓ “Acceptance rate analysis reveals minimal differences between junior and senior programmers.” |
| est_55 | T1 | T1 vs C2 | out_3 | Senior programmers |  | other |  | Graph 3 | In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Senior programmers. | p. 4 ✓ “conditional on consultation, seniors’ acceptance of the LLM’s suggestions is comparable to that of juniors.” |
| est_56 | T1 | T1 vs C2 | out_3 | Simple tasks |  | other |  | Graph 3 | In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Simple tasks. | p. 4 ✓ “Simple tasks (red histograms) refer to those that can be instructed with a one-line command” |
| est_57 | T1 | T1 vs C2 | out_3 | Complex tasks |  | other |  | Graph 3 | In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Complex tasks. | p. 4 ✓ “while complex tasks (blue histograms) require several lines of prompt commands and necessitate more creativity.” |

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

### est_1 — In Programmers' regular work, Treatment group versus Control group on Lines of output code, at Post-treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1 | main | Table 7, col Log-linear model: Code output, row Post*Treat | Log-linear difference-in-differences |  | 6.44 |  |  |  |  | 8533 | 0.552*** | 0.552 | difference_in_differences | log_points | 0.103 |  |  | *** |  |  | p. 8 ✓ “0.552***” | p. 3 ✓ “Our findings show that the use of the LLM increased code output by 55% on average” |
| est_1_2 | robustness | Table 7, col Poisson: Code output, row Post*Treat | Poisson difference-in-differences |  |  |  |  |  |  | 9324 | 0.283*** | 0.283 | difference_in_differences | Poisson coefficient | 0.078 |  |  | *** |  |  | p. 8 ✓ “0.283***” | p. 7 ✓ “The estimated coefficient on the treatment variable is 0.283, which corresponds to a 33% increase in coding output” |

*Why est_1_1 is the main estimate:* Main log-linear difference-in-differences specification reported in the text.

### est_2 — In Programmers' regular work, Treatment group versus Control group on Lines of output code, for Junior programmers, at Post-treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_1 | main | text | Difference-in-differences analysis for junior programmers |  |  |  |  |  |  |  | 67 | 67.0 | difference_in_differences | percent |  |  |  |  |  |  | p. 4 ✓ “The results of this test, reported in Graph 2, show that the positive effect of Gen AI on productivity is especially marked among entry-level or junior staff, with a 67% increase in code volume.” |  |

*Why est_2_1 is the main estimate:* Only quantitative estimate reported for this subgroup.

### est_3 — In Programmers' regular work, Treatment group versus Control group on Lines of output code, for Senior programmers, at Post-treatment.

*No estimate mapped.*

### est_4 — In Programmers' regular work, Treatment group versus Treated group reference on Lines of code directly suggested by CodeFuse.

*No estimate mapped.*

### est_5 — In Programmers' regular work, Treatment group versus Treated group reference on Words suggested by CodeFuse and used in code.

*No estimate mapped.*

### est_6 — In Programmers' regular work, Treatment group versus Treated group reference on Number of requests to the LLM, for Senior programmers vs Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1 | main | Table 2, col (I), row Senior programmer (0/1 dummy) | OLS regression with program size controls |  |  |  |  |  |  | 3350 | – 0.643 *** | -0.643 | regression_coefficient | log_points | 0.181 |  |  | *** |  |  | p. 5 ✓ “– 0.643 ***” | p. 4 ✓ “From the first column, we can see that senior programmers solicit AI advice approximately 70% less frequently than junior programmers.” |

*Why est_6_1 is the main estimate:* Only estimate of this specific contrast.

### est_7 — In Programmers' regular work, Treatment group versus Treated group reference on Number of requests to the LLM, for 1 additional working year.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1 | main | Table 2, col (II), row Number of working years | OLS regression with program size controls |  |  |  |  |  |  | 3350 | – 0.093 *** | -0.093 | regression_coefficient | log_points | 0.044 |  |  | *** |  |  | p. 5 ✓ “– 0.093 ***” | p. 4 ✓ “With each additional year of programming experience, the reliance on AI-generated code advice decreases by 13%.” |

*Why est_7_1 is the main estimate:* Only estimate of this specific contrast.

### est_8 — In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions.

*No estimate mapped.*

### est_9 — In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Senior programmers vs Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_1 | main | Table 3, col (I), row Senior programmer (0/1) | OLS regression with time and language fixed effects |  |  |  |  |  |  | 561320 | – 0.019** | -0.019 | regression_coefficient | proportion | 0.007 |  |  | ** |  |  | p. 6 ✓ “– 0.019**” |  |
| est_9_2 | robustness | Table 3, col (II), row Senior programmer (0/1) | OLS regression with complex tasks control |  |  |  |  |  |  | 561320 | – 0.019** | -0.019 | regression_coefficient | proportion | 0.007 |  |  | ** |  |  | p. 6 ✓ “– 0.019**” |  |

*Why est_9_1 is the main estimate:* Base specification in Table 3.

### est_10 — In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for 1 additional working year.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_1 | main | Table 3, col (III), row Number of working years | OLS regression with complex tasks and fixed effects |  |  |  |  |  |  | 561320 | – 0.002 | -0.002 | regression_coefficient | proportion | 0.002 |  |  |  |  |  | p. 6 ✓ “– 0.002” |  |
| est_10_2 | robustness | Table 3, col (IV), row Number of working years | OLS regression with extensive controls |  |  |  |  |  |  | 481763 | – 0.003 | -0.003 | regression_coefficient | proportion | 0.002 |  |  |  |  |  | p. 6 ✓ “– 0.003” |  |

*Why est_10_1 is the main estimate:* Base specification for working years.

### est_11 — In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Complex tasks vs Simple tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_1 | main | Table 3, col (II), row Complex tasks 1 | OLS regression with senior dummy and fixed effects |  |  |  |  |  |  | 561320 | – 0.021*** | -0.021 | regression_coefficient | proportion | 0.004 |  |  | *** |  |  | p. 6 ✓ “– 0.021***” | p. 4 ✓ “This result is also confirmed by the regression in Table 3 : the acceptance rate for complex tasks is only 2.1–3.1% lower than for simpler ones.” |
| est_11_2 | robustness | Table 3, col (III), row Complex tasks 1 | OLS regression with working years and fixed effects |  |  |  |  |  |  | 561320 | – 0.021** | -0.021 | regression_coefficient | proportion | 0.004 |  |  | ** |  |  | p. 6 ✓ “– 0.021**” |  |
| est_11_3 | robustness | Table 3, col (IV), row Complex tasks 1 | OLS regression with extensive controls |  |  |  |  |  |  | 481763 | – 0.031*** | -0.031 | regression_coefficient | proportion | 0.003 |  |  | *** |  |  | p. 6 ✓ “– 0.031***” |  |

*Why est_11_1 is the main estimate:* Base specification for task complexity.

### est_12 — In Programmers' regular work, Treatment group versus Treated group reference on Reading time per line, for Senior programmers vs Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_1 | main | Table 4, col (I), row Senior programmer (0/1) | OLS regression with complex tasks and fixed effects |  |  |  |  |  |  | 561320 | 38.82 | 38.82 | regression_coefficient | milliseconds | 180.59 |  |  |  |  |  | p. 6 ✓ “38.82” |  |

*Why est_12_1 is the main estimate:* Only estimate of this specific contrast.

### est_13 — In Programmers' regular work, Treatment group versus Treated group reference on Reading time per line, for 1 additional working year.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_1 | main | Table 4, col (II), row Number of working years | OLS regression with complex tasks and fixed effects |  |  |  |  |  |  | 561320 | -39.85 | -39.85 | regression_coefficient | milliseconds | 63.06 |  |  |  |  |  | p. 6 ✓ “-39.85” |  |

*Why est_13_1 is the main estimate:* Only estimate of this specific contrast.

### est_14 — In Programmers' regular work, Treatment group versus Treated group reference on Reading time per line, for Complex tasks vs Simple tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_1 | main | Table 4, col (I), row Complex tasks 2 | OLS regression with senior dummy |  |  |  |  |  |  | 561320 | -50.60 | -50.6 | regression_coefficient | milliseconds | 61.3 |  |  |  |  |  | p. 6 ✓ “-50.60” |  |
| est_14_2 | robustness | Table 4, col (II), row Complex tasks 2 | OLS regression with working years |  |  |  |  |  |  | 561320 | -49.30 | -49.3 | regression_coefficient | milliseconds | 61.36 |  |  |  |  |  | p. 6 ✓ “-49.30” |  |

*Why est_14_1 is the main estimate:* Base specification in Table 4.

### est_15 — In Programmers' regular work, Model Version 2 versus Model Version 1 on Acceptance rate of suggestions, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_1 | main | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 | Regression with interaction term evaluated at base category (Junior programmers) |  | 0.167 |  |  |  |  | 816710 | 0.0101*** | 0.0101 | regression_coefficient | proportion | 0.00168 |  |  | *** |  |  | p. 7 ✓ “0.0101***” |  |

*Why est_15_1 is the main estimate:* Only estimate of this specific contrast.

### est_16 — In Programmers' regular work, Model Version 2 versus Model Version 1 on Acceptance rate of suggestions, for Senior programmers vs Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_1 | main | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 * Senior programmer (0/1) | Interaction coefficient |  |  |  |  |  |  | 816710 | – 0.00569** | -0.00569 | interaction | proportion | 0.00239 |  |  | ** |  |  | p. 7 ✓ “– 0.00569**” |  |

*Why est_16_1 is the main estimate:* Only estimate of this specific contrast.

### est_17 — In Programmers' regular work, Model Version 3 versus Model Version 1 on Acceptance rate of suggestions, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_1 | main | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 3 | Regression with interaction term evaluated at base category (Junior programmers) |  | 0.167 |  |  |  |  | 816710 | 0.0331*** | 0.0331 | regression_coefficient | proportion | 0.00149 |  |  | *** |  |  | p. 7 ✓ “0.0331***” |  |

*Why est_17_1 is the main estimate:* Only estimate of this specific contrast.

### est_18 — In Programmers' regular work, Model Version 3 versus Model Version 1 on Acceptance rate of suggestions, for Senior programmers vs Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_1 | main | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 3 * Senior programmer (0/1) | Interaction coefficient |  |  |  |  |  |  | 816710 | – 0.0138*** | -0.0138 | interaction | proportion | 0.00214 |  |  | *** |  |  | p. 7 ✓ “– 0.0138***” |  |

*Why est_18_1 is the main estimate:* Only estimate of this specific contrast.

### est_19 — In Programmers' regular work, UI Version 2 versus UI Version 1 on Acceptance rate of suggestions, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19_1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 | Regression with interaction term evaluated at base category (Junior programmers) |  | 0.132 |  |  |  |  | 541082 | 0.0865*** | 0.0865 | regression_coefficient | proportion | 0.00317 |  |  | *** |  |  | p. 7 ✓ “0.0865***” |  |

*Why est_19_1 is the main estimate:* Only estimate of this specific contrast.

### est_20 — In Programmers' regular work, UI Version 2 versus UI Version 1 on Acceptance rate of suggestions, for Senior programmers vs Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20_1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 * Senior programmer (0/1) | Interaction coefficient |  |  |  |  |  |  | 541082 | – 0.0188*** | -0.0188 | interaction | proportion | 0.00447 |  |  | *** |  |  | p. 7 ✓ “– 0.0188***” |  |

*Why est_20_1 is the main estimate:* Only estimate of this specific contrast.

### est_21 — In Programmers' regular work, UI Version 3 versus UI Version 1 on Acceptance rate of suggestions, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21_1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 3 | Regression with interaction term evaluated at base category (Junior programmers) |  | 0.132 |  |  |  |  | 541082 | 0.0675*** | 0.0675 | regression_coefficient | proportion | 0.00298 |  |  | *** |  |  | p. 7 ✓ “0.0675***” |  |

*Why est_21_1 is the main estimate:* Only estimate of this specific contrast.

### est_22 — In Programmers' regular work, UI Version 3 versus UI Version 1 on Acceptance rate of suggestions, for Senior programmers vs Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22_1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 3 * Senior programmer (0/1) | Interaction coefficient |  |  |  |  |  |  | 541082 | – 0.00783* | -0.00783 | interaction | proportion | 0.00411 |  |  | * |  |  | p. 7 ✓ “– 0.00783*” |  |

*Why est_22_1 is the main estimate:* Only estimate of this specific contrast.

### est_23 — In Programmers' regular work, UI Version 4 versus UI Version 1 on Acceptance rate of suggestions, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23_1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 4 | Regression with interaction term evaluated at base category (Junior programmers) |  | 0.132 |  |  |  |  | 541082 | 0.101*** | 0.101 | regression_coefficient | proportion | 0.00302 |  |  | *** |  |  | p. 7 ✓ “0.101***” |  |

*Why est_23_1 is the main estimate:* Only estimate of this specific contrast.

### est_24 — In Programmers' regular work, UI Version 4 versus UI Version 1 on Acceptance rate of suggestions, for Senior programmers vs Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24_1 | main | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 4 * Senior programmer (0/1) | Interaction coefficient |  |  |  |  |  |  | 541082 | – 0.00975** | -0.00975 | interaction | proportion | 0.00421 |  |  | ** |  |  | p. 7 ✓ “– 0.00975**” |  |

*Why est_24_1 is the main estimate:* Only estimate of this specific contrast.

### est_25 — In Programmers' regular work, Treatment group versus Control group on Tasks completed, at Post-treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25_1 | main | Table 7, col Log-linear model: Tasks, row Post*Treat | Log-linear difference-in-differences |  |  |  |  |  |  | 8911 | 0.220*** | 0.22 | difference_in_differences | log_points | 0.043 |  |  | *** |  |  | p. 8 ✓ “0.220***” | p. 8 ✓ “The log-linear estimates indicate that CodeFuse increased tasks completed and pull code lines requested by approximately 22%” |
| est_25_2 | robustness | Table 7, col Poisson: Tasks, row Post*Treat | Poisson difference-in-differences |  |  |  |  |  |  | 7511 | 0.125* | 0.125 | difference_in_differences | Poisson coefficient | 0.05 |  |  | * |  |  | p. 8 ✓ “0.125*” | p. 8 ✓ “The Poisson model yields qualitatively similar results, with estimated increases of 13%, 18%, and 20%, respectively” |

*Why est_25_1 is the main estimate:* Main log-linear specification.

### est_26 — In Programmers' regular work, Treatment group versus Control group on Pull code lines requested, at Post-treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26_1 | main | Table 7, col Log-linear model: Pull code lines requested, row Post*Treat | Log-linear difference-in-differences |  |  |  |  |  |  | 9611 | 0.225*** | 0.225 | difference_in_differences | log_points | 0.051 |  |  | *** |  |  | p. 8 ✓ “0.225***” | p. 8 ✓ “The log-linear estimates indicate that CodeFuse increased tasks completed and pull code lines requested by approximately 22%” |
| est_26_2 | robustness | Table 7, col Poisson: Pull code lines requested, row Post*Treat | Poisson difference-in-differences |  |  |  |  |  |  | 9548 | 0.162** | 0.162 | difference_in_differences | Poisson coefficient | 0.044 |  |  | ** |  |  | p. 8 ✓ “0.162**” | p. 8 ✓ “The Poisson model yields qualitatively similar results, with estimated increases of 13%, 18%, and 20%, respectively” |

*Why est_26_1 is the main estimate:* Main log-linear specification.

### est_27 — In Programmers' regular work, Treatment group versus Control group on Commit code lines requested, at Post-treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27_1 | main | Table 7, col Log-linear model: Commit code lines requested, row Post*Treat | Log-linear difference-in-differences |  |  |  |  |  |  | 9807 | 0.423*** | 0.423 | difference_in_differences | log_points | 0.043 |  |  | *** |  |  | p. 8 ✓ “0.423***” | p. 8 ✓ “and commit code lines requested by 42%” |
| est_27_2 | robustness | Table 7, col Poisson: Commit code lines requested, row Post*Treat | Poisson difference-in-differences |  |  |  |  |  |  | 9954 | 0.186*** | 0.186 | difference_in_differences | Poisson coefficient | 0.04 |  |  | *** |  |  | p. 8 ✓ “0.186***” | p. 8 ✓ “The Poisson model yields qualitatively similar results, with estimated increases of 13%, 18%, and 20%, respectively” |

*Why est_27_1 is the main estimate:* Main log-linear specification.

### est_28 — In Ex-post survey of programmers, Survey participants versus Survey reference on Satisfaction with CodeFuse.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28_1 | main | Table 6, panel Panel A: Satisfaction with CodeFuse (1 7) 1, col All sample | Survey descriptive mean |  |  |  | 459 | 5.74 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “5.74” |  |

*Why est_28_1 is the main estimate:* Only estimate of this specific contrast.

### est_29 — In Ex-post survey of programmers, Survey participants versus Survey reference on Satisfaction with CodeFuse, for Senior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29_1 | main | Table 6, panel Panel A: Satisfaction with CodeFuse (1 7) 1, col Senior programmers | Survey descriptive mean |  |  |  | 265 | 5.72 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “5.72” | p. 6 ✓ “Senior programmers reported only a slightly lower satisfaction level (5.72) compared to junior programmers (5.77).” |

*Why est_29_1 is the main estimate:* Only estimate of this specific contrast.

### est_30 — In Ex-post survey of programmers, Survey participants versus Survey reference on Satisfaction with CodeFuse, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30_1 | main | Table 6, panel Panel A: Satisfaction with CodeFuse (1 7) 1, col Junior programmers | Survey descriptive mean |  |  |  | 194 | 5.77 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “5.77” | p. 6 ✓ “Senior programmers reported only a slightly lower satisfaction level (5.72) compared to junior programmers (5.77).” |

*Why est_30_1 is the main estimate:* Only estimate of this specific contrast.

### est_31 — In Ex-post survey of programmers, Survey participants versus Survey reference on Code directly contributed by CodeFuse.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31_1 | main | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col All sample | Survey descriptive mean |  |  |  | 283 | 17.83 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “17.83” | p. 7 ✓ “On average, programmers reported that 17.8% of their code was produced by the tool.” |

*Why est_31_1 is the main estimate:* Only estimate of this specific contrast.

### est_32 — In Ex-post survey of programmers, Survey participants versus Survey reference on Code directly contributed by CodeFuse, for Senior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32_1 | main | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Senior programmers | Survey descriptive mean |  |  |  | 139 | 16.91 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “16.91” | p. 7 ✓ “Specifically, the figure was 16.9% for senior programmers and 18.7% for junior programmers.” |

*Why est_32_1 is the main estimate:* Only estimate of this specific contrast.

### est_33 — In Ex-post survey of programmers, Survey participants versus Survey reference on Code directly contributed by CodeFuse, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33_1 | main | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Junior programmers | Survey descriptive mean |  |  |  | 144 | 18.71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “18.71” | p. 7 ✓ “Specifically, the figure was 16.9% for senior programmers and 18.7% for junior programmers.” |

*Why est_33_1 is the main estimate:* Only estimate of this specific contrast.

### est_34 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Assist with programming roadblocks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Assist with programming roadblocks | Survey descriptive mean |  |  |  | 459 | 31.37 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “31.37” |  |

*Why est_34_1 is the main estimate:* Only estimate of this specific contrast.

### est_35 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Assist with programming roadblocks, for Senior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Assist with programming roadblocks | Survey descriptive mean |  |  |  | 265 | 31.32 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “31.32” |  |

*Why est_35_1 is the main estimate:* Only estimate of this specific contrast.

### est_36 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Assist with programming roadblocks, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Assist with programming roadblocks | Survey descriptive mean |  |  |  | 194 | 31.44 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “31.44” |  |

*Why est_36_1 is the main estimate:* Only estimate of this specific contrast.

### est_37 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Help read and understand code.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Help read and understand code | Survey descriptive mean |  |  |  | 459 | 44.44 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “44.44” | p. 7 ✓ “The results indicate that the majority of respondents found CodeFuse most helpful for handling simple programming tasks (56%) and for reading and understanding code (44%).” |

*Why est_37_1 is the main estimate:* Only estimate of this specific contrast.

### est_38 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Help read and understand code, for Senior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Help read and understand code | Survey descriptive mean |  |  |  | 265 | 40.38 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “40.38” | p. 7 ✓ “Half of junior programmers reported this feature as helpful, compared to only 40% of senior programmers.” |

*Why est_38_1 is the main estimate:* Only estimate of this specific contrast.

### est_39 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Help read and understand code, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Help read and understand code | Survey descriptive mean |  |  |  | 194 | 50.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “50.00” | p. 7 ✓ “Half of junior programmers reported this feature as helpful, compared to only 40% of senior programmers.” |

*Why est_39_1 is the main estimate:* Only estimate of this specific contrast.

### est_40 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Improve test coverage and code quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Improve test coverage and code quality | Survey descriptive mean |  |  |  | 459 | 34.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “34.20” |  |

*Why est_40_1 is the main estimate:* Only estimate of this specific contrast.

### est_41 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Improve test coverage and code quality, for Senior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Improve test coverage and code quality | Descriptive survey result |  |  |  | 265 | 31.7 |  | 265 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “31.70” |  |

*Why est_41_1 is the main estimate:* Main survey results descriptive statistics.

### est_42 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Improve test coverage and code quality, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Improve test coverage and code quality | Descriptive survey result |  |  |  | 194 | 37.63 |  | 194 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “37.63” |  |

*Why est_42_1 is the main estimate:* Main survey results descriptive statistics.

### est_43 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Quickly identify and fix bugs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Quickly identify and fix bugs | Descriptive survey result |  |  |  | 459 | 22.22 |  | 459 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “22.22” | p. 7 ✓ “In contrast, only 22% found it helpful for identifying and fixing bugs, and just 16% found it useful for supporting creative coding tasks.” |

*Why est_43_1 is the main estimate:* Main survey results descriptive statistics.

### est_44 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Quickly identify and fix bugs, for Senior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Quickly identify and fix bugs | Descriptive survey result |  |  |  | 265 | 21.89 |  | 265 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “21.89” |  |

*Why est_44_1 is the main estimate:* Main survey results descriptive statistics.

### est_45 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Quickly identify and fix bugs, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Quickly identify and fix bugs | Descriptive survey result |  |  |  | 194 | 22.68 |  | 194 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “22.68” |  |

*Why est_45_1 is the main estimate:* Main survey results descriptive statistics.

### est_46 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Handle simple programming tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Handle simple programming tasks | Descriptive survey result |  |  |  | 459 | 56.21 |  | 459 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “56.21” | p. 7 ✓ “The results indicate that the majority of respondents found CodeFuse most helpful for handling simple programming tasks (56%) and for reading and understanding code (44%).” |

*Why est_46_1 is the main estimate:* Main survey results descriptive statistics.

### est_47 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Handle simple programming tasks, for Senior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Handle simple programming tasks | Descriptive survey result |  |  |  | 265 | 57.74 |  | 265 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “57.74” |  |

*Why est_47_1 is the main estimate:* Main survey results descriptive statistics.

### est_48 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Handle simple programming tasks, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Handle simple programming tasks | Descriptive survey result |  |  |  | 194 | 54.12 |  | 194 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “54.12” |  |

*Why est_48_1 is the main estimate:* Main survey results descriptive statistics.

### est_49 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Support creative coding tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Support creative coding tasks | Descriptive survey result |  |  |  | 459 | 15.69 |  | 459 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “15.69” | p. 7 ✓ “In contrast, only 22% found it helpful for identifying and fixing bugs, and just 16% found it useful for supporting creative coding tasks.” |

*Why est_49_1 is the main estimate:* Main survey results descriptive statistics.

### est_50 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Support creative coding tasks, for Senior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Support creative coding tasks | Descriptive survey result |  |  |  | 265 | 16.6 |  | 265 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “16.60” |  |

*Why est_50_1 is the main estimate:* Main survey results descriptive statistics.

### est_51 — In Ex-post survey of programmers, Survey participants versus Survey reference on Perceived usefulness - Support creative coding tasks, for Junior programmers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51_1 | main | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Support creative coding tasks | Descriptive survey result |  |  |  | 194 | 14.43 |  | 194 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “14.43” |  |

*Why est_51_1 is the main estimate:* Main survey results descriptive statistics.

### est_52 — In Programmers' regular work, Treatment group versus Treated group reference on Number of requests to the LLM, for Junior programmers.

*No estimate mapped.*

### est_53 — In Programmers' regular work, Treatment group versus Treated group reference on Number of requests to the LLM, for Senior programmers.

*No estimate mapped.*

### est_54 — In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Junior programmers.

*No estimate mapped.*

### est_55 — In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Senior programmers.

*No estimate mapped.*

### est_56 — In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Simple tasks.

*No estimate mapped.*

### est_57 — In Programmers' regular work, Treatment group versus Treated group reference on Acceptance rate of suggestions, for Complex tasks.

*No estimate mapped.*

### Estimands without a number

- est_3: The text states 'the impact on more senior employees is positive but not statistically significant' without providing an exact number.
- est_4: Graph 1 reports results without labels, and the text gives a combined range (11-18%) for lines and words together, not a specific estimate for lines alone.
- est_5: Graph 1 reports results without labels, and the text gives a combined range (11-18%) for lines and words together, not a specific estimate for words alone.
- est_8: Graph 3 reports results without labels, and the text gives a range (between 15% and 20%) rather than an exact point estimate.
- est_52: Graph 3 prints no explicit numbers for Junior programmers.
- est_53: Graph 3 prints no explicit numbers for Senior programmers.
- est_54: Graph 3 prints no explicit numbers for the acceptance rate of Junior programmers.
- est_55: Graph 3 prints no explicit numbers for the acceptance rate of Senior programmers.
- est_56: Graph 3 prints no explicit numbers for the acceptance rate on Simple tasks.
- est_57: Graph 3 prints no explicit numbers for the acceptance rate on Complex tasks.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, row Change (b)-(a), column A. Treatment group Mean: Pre-post change in log lines of code for the treatment group.
- Table 1, row Change (b)-(a), column B. Control group Mean: Pre-post change in log lines of code for the control group.
- Table 1, row Change (b)-(a), column C. All sample Mean: Pre-post change in log lines of code for the entire sample.
- Table 5, Panel A, row Senior programmer (0/1): Difference in acceptance rate between Senior and Junior programmers using Model 1.
- Table 5, Panel B, row Senior programmer (0/1): Difference in acceptance rate between Senior and Junior programmers using UI version 1.

*Pass c was asked in 2 request(s) of 40, 17 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "quasi_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["private_admin_data"] (p. 2 ✓) |
| period_start_year | 2023 (p. 2 ✓) |
| period_start_month | 9 |
| period_end_year | 2023 (p. 2 ✓) |
| period_end_month | 11 |
| sample_size | 1219 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Programmers' regular work" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Programmers performing their daily coding work over 12 weeks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "control group of 884 programmers working in other departments" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 884 (p. 2 ✓) |
| arm_description | "Did not receive information about or access to CodeFuse." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "treatment group of 335 programmers, belonging to two specific departments" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 335 (p. 2 ✓) |
| arm_description | "Received precise instructions about the new LLM and started to use the CodeFuse." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Treated group reference" |
| is_baseline | true |
| control_type | "none" (p. 2 ✓) |
| sample_population | "treatment group of 335 programmers, belonging to two specific departments" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 335 (p. 2 ✓) |
| arm_description | "Access to CodeFuse without comparison condition." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Model Version 1" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "dataset includes individual-level request data from programmers." (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "CodeFuse Model Version 1" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse Model Version 1" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Model Version 2" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "dataset includes individual-level request data from programmers." (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "CodeFuse Model Version 2" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse Model Version 2" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Model Version 3" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "dataset includes individual-level request data from programmers." (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "CodeFuse Model Version 3" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse Model Version 3" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "UI Version 1" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "dataset includes individual-level request data from programmers." (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "CodeFuse User Interface Version 1" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse User Interface Version 1" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "UI Version 2" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "dataset includes individual-level request data from programmers." (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "CodeFuse User Interface Version 2" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse User Interface Version 2" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "UI Version 3" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "dataset includes individual-level request data from programmers." (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "CodeFuse User Interface Version 3" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse User Interface Version 3" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "UI Version 4" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "dataset includes individual-level request data from programmers." (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "CodeFuse User Interface Version 4" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse User Interface Version 4" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Ex-post survey of programmers" |
| task_label | null |
| soc_major_group | "15" (p. 6 ✓) |
| task_structure | null |
| task_embodiment | null |
| task_notes | "This entry represents a post-experiment survey given to participants." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Survey reference" |
| is_baseline | true |
| control_type | "none" (p. 6 ✓) |
| sample_population | "programmers who had used CodeFuse" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 459 (p. 6 ✓) |
| arm_description | "Programmers who had used CodeFuse answering a survey." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Survey participants" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "programmers who had used CodeFuse" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 459 (p. 6 ✓) |
| arm_description | "Programmers who had used CodeFuse answering a survey." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "CodeFuse" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

2 task(s), 12 arm(s), 97 result row(s) (41 reference-arm rows, 88 marked main). Quotes found: 329/329.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Lines of output code | full sample | Post-treatment | reference | ✓ |  | 6.44 |  |  |  |  | Table 7, col Log-linear model: Code output, row Post*Treat |
| T1 | T1 | C | Lines of output code | full sample | Post-treatment | main | ✓ |  |  |  | 0.552*** | 0.103 | *** | Table 7, col Log-linear model: Code output, row Post*Treat |
| T1 | T1 | C | Lines of output code | full sample | Post-treatment | robustness |  |  |  |  | 0.283*** | 0.078 | *** | Table 7, col Poisson: Code output, row Post*Treat |
| T1 | C |  | Lines of output code | Junior programmers | Post-treatment | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Lines of output code | Junior programmers | Post-treatment | main | ✓ |  |  |  | 67 |  |  | text |
| T1 | C2 |  | Number of requests to the LLM | Senior programmers vs Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (I), row Senior programmer (0/1 dummy) |
| T1 | T1 | C2 | Number of requests to the LLM | Senior programmers vs Junior programmers |  | main | ✓ |  |  |  | – 0.643 *** | 0.181 | *** | Table 2, col (I), row Senior programmer (0/1 dummy) |
| T1 | C2 |  | Number of requests to the LLM | 1 additional working year |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (II), row Number of working years |
| T1 | T1 | C2 | Number of requests to the LLM | 1 additional working year |  | main | ✓ |  |  |  | – 0.093 *** | 0.044 | *** | Table 2, col (II), row Number of working years |
| T1 | C2 |  | Acceptance rate of suggestions | Senior programmers vs Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (I), row Senior programmer (0/1) |
| T1 | T1 | C2 | Acceptance rate of suggestions | Senior programmers vs Junior programmers |  | main | ✓ |  |  |  | – 0.019** | 0.007 | ** | Table 3, col (I), row Senior programmer (0/1) |
| T1 | T1 | C2 | Acceptance rate of suggestions | Senior programmers vs Junior programmers |  | robustness |  |  |  |  | – 0.019** | 0.007 | ** | Table 3, col (II), row Senior programmer (0/1) |
| T1 | C2 |  | Acceptance rate of suggestions | 1 additional working year |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (III), row Number of working years |
| T1 | T1 | C2 | Acceptance rate of suggestions | 1 additional working year |  | main | ✓ |  |  |  | – 0.002 | 0.002 |  | Table 3, col (III), row Number of working years |
| T1 | T1 | C2 | Acceptance rate of suggestions | 1 additional working year |  | robustness |  |  |  |  | – 0.003 | 0.002 |  | Table 3, col (IV), row Number of working years |
| T1 | C2 |  | Acceptance rate of suggestions | Complex tasks vs Simple tasks |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (II), row Complex tasks 1 |
| T1 | T1 | C2 | Acceptance rate of suggestions | Complex tasks vs Simple tasks |  | main | ✓ |  |  |  | – 0.021*** | 0.004 | *** | Table 3, col (II), row Complex tasks 1 |
| T1 | T1 | C2 | Acceptance rate of suggestions | Complex tasks vs Simple tasks |  | robustness |  |  |  |  | – 0.021** | 0.004 | ** | Table 3, col (III), row Complex tasks 1 |
| T1 | T1 | C2 | Acceptance rate of suggestions | Complex tasks vs Simple tasks |  | robustness |  |  |  |  | – 0.031*** | 0.003 | *** | Table 3, col (IV), row Complex tasks 1 |
| T1 | C2 |  | Reading time per line | Senior programmers vs Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (I), row Senior programmer (0/1) |
| T1 | T1 | C2 | Reading time per line | Senior programmers vs Junior programmers |  | main | ✓ |  |  |  | 38.82 | 180.59 |  | Table 4, col (I), row Senior programmer (0/1) |
| T1 | C2 |  | Reading time per line | 1 additional working year |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (II), row Number of working years |
| T1 | T1 | C2 | Reading time per line | 1 additional working year |  | main | ✓ |  |  |  | -39.85 | 63.06 |  | Table 4, col (II), row Number of working years |
| T1 | C2 |  | Reading time per line | Complex tasks vs Simple tasks |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (I), row Complex tasks 2 |
| T1 | T1 | C2 | Reading time per line | Complex tasks vs Simple tasks |  | main | ✓ |  |  |  | -50.60 | 61.3 |  | Table 4, col (I), row Complex tasks 2 |
| T1 | T1 | C2 | Reading time per line | Complex tasks vs Simple tasks |  | robustness |  |  |  |  | -49.30 | 61.36 |  | Table 4, col (II), row Complex tasks 2 |
| T1 | C3 |  | Acceptance rate of suggestions | Junior programmers |  | reference | ✓ |  | 0.167 |  |  |  |  | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 |
| T1 | T2 | C3 | Acceptance rate of suggestions | Junior programmers |  | main | ✓ |  |  |  | 0.0101*** | 0.00168 | *** | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 |
| T1 | C3 |  | Acceptance rate of suggestions | Senior programmers vs Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 * Senior programmer (0/1) |
| T1 | T2 | C3 | Acceptance rate of suggestions | Senior programmers vs Junior programmers |  | main | ✓ |  |  |  | – 0.00569** | 0.00239 | ** | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 2 * Senior programmer (0/1) |
| T1 | T3 | C3 | Acceptance rate of suggestions | Junior programmers |  | main | ✓ |  |  |  | 0.0331*** | 0.00149 | *** | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 3 |
| T1 | T3 | C3 | Acceptance rate of suggestions | Senior programmers vs Junior programmers |  | main | ✓ |  |  |  | – 0.0138*** | 0.00214 | *** | Table 5, panel Panel A: Model version, col Dependent variable: Acceptance rate, row Model version 3 * Senior programmer (0/1) |
| T1 | C4 |  | Acceptance rate of suggestions | Junior programmers |  | reference | ✓ |  | 0.132 |  |  |  |  | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 |
| T1 | T4 | C4 | Acceptance rate of suggestions | Junior programmers |  | main | ✓ |  |  |  | 0.0865*** | 0.00317 | *** | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 |
| T1 | C4 |  | Acceptance rate of suggestions | Senior programmers vs Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 * Senior programmer (0/1) |
| T1 | T4 | C4 | Acceptance rate of suggestions | Senior programmers vs Junior programmers |  | main | ✓ |  |  |  | – 0.0188*** | 0.00447 | *** | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 2 * Senior programmer (0/1) |
| T1 | T5 | C4 | Acceptance rate of suggestions | Junior programmers |  | main | ✓ |  |  |  | 0.0675*** | 0.00298 | *** | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 3 |
| T1 | T5 | C4 | Acceptance rate of suggestions | Senior programmers vs Junior programmers |  | main | ✓ |  |  |  | – 0.00783* | 0.00411 | * | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 3 * Senior programmer (0/1) |
| T1 | T6 | C4 | Acceptance rate of suggestions | Junior programmers |  | main | ✓ |  |  |  | 0.101*** | 0.00302 | *** | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 4 |
| T1 | T6 | C4 | Acceptance rate of suggestions | Senior programmers vs Junior programmers |  | main | ✓ |  |  |  | – 0.00975** | 0.00421 | ** | Table 5, panel Panel B: User interface, col Dependent variable: Acceptance rate, row User interface version 4 * Senior programmer (0/1) |
| T1 | C |  | Tasks completed | full sample | Post-treatment | reference | ✓ |  |  |  |  |  |  | Table 7, col Log-linear model: Tasks, row Post*Treat |
| T1 | T1 | C | Tasks completed | full sample | Post-treatment | main | ✓ |  |  |  | 0.220*** | 0.043 | *** | Table 7, col Log-linear model: Tasks, row Post*Treat |
| T1 | T1 | C | Tasks completed | full sample | Post-treatment | robustness |  |  |  |  | 0.125* | 0.05 | * | Table 7, col Poisson: Tasks, row Post*Treat |
| T1 | C |  | Pull code lines requested | full sample | Post-treatment | reference | ✓ |  |  |  |  |  |  | Table 7, col Log-linear model: Pull code lines requested, row Post*Treat |
| T1 | T1 | C | Pull code lines requested | full sample | Post-treatment | main | ✓ |  |  |  | 0.225*** | 0.051 | *** | Table 7, col Log-linear model: Pull code lines requested, row Post*Treat |
| T1 | T1 | C | Pull code lines requested | full sample | Post-treatment | robustness |  |  |  |  | 0.162** | 0.044 | ** | Table 7, col Poisson: Pull code lines requested, row Post*Treat |
| T1 | C |  | Commit code lines requested | full sample | Post-treatment | reference | ✓ |  |  |  |  |  |  | Table 7, col Log-linear model: Commit code lines requested, row Post*Treat |
| T1 | T1 | C | Commit code lines requested | full sample | Post-treatment | main | ✓ |  |  |  | 0.423*** | 0.043 | *** | Table 7, col Log-linear model: Commit code lines requested, row Post*Treat |
| T1 | T1 | C | Commit code lines requested | full sample | Post-treatment | robustness |  |  |  |  | 0.186*** | 0.04 | *** | Table 7, col Poisson: Commit code lines requested, row Post*Treat |
| T2 | C5 |  | Satisfaction with CodeFuse | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1 7) 1, col All sample |
| T2 | T7 | C5 | Satisfaction with CodeFuse | full sample |  | main | ✓ | 459 | 5.74 |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1 7) 1, col All sample |
| T2 | C5 |  | Satisfaction with CodeFuse | Senior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1 7) 1, col Senior programmers |
| T2 | T7 | C5 | Satisfaction with CodeFuse | Senior programmers |  | main | ✓ | 265 | 5.72 |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1 7) 1, col Senior programmers |
| T2 | C5 |  | Satisfaction with CodeFuse | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1 7) 1, col Junior programmers |
| T2 | T7 | C5 | Satisfaction with CodeFuse | Junior programmers |  | main | ✓ | 194 | 5.77 |  |  |  |  | Table 6, panel Panel A: Satisfaction with CodeFuse (1 7) 1, col Junior programmers |
| T2 | C5 |  | Code directly contributed by CodeFuse | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col All sample |
| T2 | T7 | C5 | Code directly contributed by CodeFuse | full sample |  | main | ✓ | 283 | 17.83 |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col All sample |
| T2 | C5 |  | Code directly contributed by CodeFuse | Senior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Senior programmers |
| T2 | T7 | C5 | Code directly contributed by CodeFuse | Senior programmers |  | main | ✓ | 139 | 16.91 |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Senior programmers |
| T2 | C5 |  | Code directly contributed by CodeFuse | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Junior programmers |
| T2 | T7 | C5 | Code directly contributed by CodeFuse | Junior programmers |  | main | ✓ | 144 | 18.71 |  |  |  |  | Table 6, panel Panel B: Code directly contributed by CodeFuse (%) 2, col Junior programmers |
| T2 | C5 |  | Perceived usefulness - Assist with programming roadblocks | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Assist with programming roadblocks |
| T2 | T7 | C5 | Perceived usefulness - Assist with programming roadblocks | full sample |  | main | ✓ | 459 | 31.37 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Assist with programming roadblocks |
| T2 | C5 |  | Perceived usefulness - Assist with programming roadblocks | Senior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Assist with programming roadblocks |
| T2 | T7 | C5 | Perceived usefulness - Assist with programming roadblocks | Senior programmers |  | main | ✓ | 265 | 31.32 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Assist with programming roadblocks |
| T2 | C5 |  | Perceived usefulness - Assist with programming roadblocks | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Assist with programming roadblocks |
| T2 | T7 | C5 | Perceived usefulness - Assist with programming roadblocks | Junior programmers |  | main | ✓ | 194 | 31.44 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Assist with programming roadblocks |
| T2 | C5 |  | Perceived usefulness - Help read and understand code | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Help read and understand code |
| T2 | T7 | C5 | Perceived usefulness - Help read and understand code | full sample |  | main | ✓ | 459 | 44.44 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Help read and understand code |
| T2 | C5 |  | Perceived usefulness - Help read and understand code | Senior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Help read and understand code |
| T2 | T7 | C5 | Perceived usefulness - Help read and understand code | Senior programmers |  | main | ✓ | 265 | 40.38 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Help read and understand code |
| T2 | C5 |  | Perceived usefulness - Help read and understand code | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Help read and understand code |
| T2 | T7 | C5 | Perceived usefulness - Help read and understand code | Junior programmers |  | main | ✓ | 194 | 50.0 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Help read and understand code |
| T2 | C5 |  | Perceived usefulness - Improve test coverage and code quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Improve test coverage and code quality |
| T2 | T7 | C5 | Perceived usefulness - Improve test coverage and code quality | full sample |  | main | ✓ | 459 | 34.2 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Improve test coverage and code quality |
| T2 | C5 |  | Perceived usefulness - Improve test coverage and code quality | Senior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Improve test coverage and code quality |
| T2 | T7 | C5 | Perceived usefulness - Improve test coverage and code quality | Senior programmers |  | main | ✓ | 265 | 31.7 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Improve test coverage and code quality |
| T2 | C5 |  | Perceived usefulness - Improve test coverage and code quality | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Improve test coverage and code quality |
| T2 | T7 | C5 | Perceived usefulness - Improve test coverage and code quality | Junior programmers |  | main | ✓ | 194 | 37.63 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Improve test coverage and code quality |
| T2 | C5 |  | Perceived usefulness - Quickly identify and fix bugs | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Quickly identify and fix bugs |
| T2 | T7 | C5 | Perceived usefulness - Quickly identify and fix bugs | full sample |  | main | ✓ | 459 | 22.22 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Quickly identify and fix bugs |
| T2 | C5 |  | Perceived usefulness - Quickly identify and fix bugs | Senior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Quickly identify and fix bugs |
| T2 | T7 | C5 | Perceived usefulness - Quickly identify and fix bugs | Senior programmers |  | main | ✓ | 265 | 21.89 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Quickly identify and fix bugs |
| T2 | C5 |  | Perceived usefulness - Quickly identify and fix bugs | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Quickly identify and fix bugs |
| T2 | T7 | C5 | Perceived usefulness - Quickly identify and fix bugs | Junior programmers |  | main | ✓ | 194 | 22.68 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Quickly identify and fix bugs |
| T2 | C5 |  | Perceived usefulness - Handle simple programming tasks | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Handle simple programming tasks |
| T2 | T7 | C5 | Perceived usefulness - Handle simple programming tasks | full sample |  | main | ✓ | 459 | 56.21 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Handle simple programming tasks |
| T2 | C5 |  | Perceived usefulness - Handle simple programming tasks | Senior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Handle simple programming tasks |
| T2 | T7 | C5 | Perceived usefulness - Handle simple programming tasks | Senior programmers |  | main | ✓ | 265 | 57.74 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Handle simple programming tasks |
| T2 | C5 |  | Perceived usefulness - Handle simple programming tasks | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Handle simple programming tasks |
| T2 | T7 | C5 | Perceived usefulness - Handle simple programming tasks | Junior programmers |  | main | ✓ | 194 | 54.12 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Handle simple programming tasks |
| T2 | C5 |  | Perceived usefulness - Support creative coding tasks | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Support creative coding tasks |
| T2 | T7 | C5 | Perceived usefulness - Support creative coding tasks | full sample |  | main | ✓ | 459 | 15.69 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col All sample, row Support creative coding tasks |
| T2 | C5 |  | Perceived usefulness - Support creative coding tasks | Senior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Support creative coding tasks |
| T2 | T7 | C5 | Perceived usefulness - Support creative coding tasks | Senior programmers |  | main | ✓ | 265 | 16.6 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Senior programmers, row Support creative coding tasks |
| T2 | C5 |  | Perceived usefulness - Support creative coding tasks | Junior programmers |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Support creative coding tasks |
| T2 | T7 | C5 | Perceived usefulness - Support creative coding tasks | Junior programmers |  | main | ✓ | 194 | 14.43 |  |  |  |  | Table 6, panel Panel C: Perceived usefulness of CodeFuse by task (%) 3, col Junior programmers, row Support creative coding tasks |

### Checks: 2 failing, 375 warnings

- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 0.167 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 0.132 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 8533 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.103 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 9324 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.078 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 3350 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.181 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 3350 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 481763 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 481763 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 180.59 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 63.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 61.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 561320 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 61.36 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 816710 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.00168 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 816710 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.00239 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 816710 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.00149 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 816710 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.00214 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.00317 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.00447 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.00298 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.00411 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.00302 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 541082 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.00421 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 8911 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 7511 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 9611 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.051 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 9548 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 9807 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 9954 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 12 of 12; outcomes 17 of 17
- estimands: 57 in both runs, 0 only here, 0 only in r2
- estimates: 56 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 7/8, arms 88/96
- design cells over 0 runs and the primary: 103 agree, 9 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('private_admin_data',) by 2 of 3 readings; also ('private_admin_data', 'worker_household_survey') (1)
- `tasks[1].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 15 (1)
- `tasks[1].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[1].arms[0].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[1].arms[0].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[1].arms[0].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[1].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[1].arms[1].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[1].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
