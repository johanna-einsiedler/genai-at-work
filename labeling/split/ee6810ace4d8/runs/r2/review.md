# Split extraction, a trial — No Great Equalizer: Experimental Evidence on Productivity Effects of Generative AI Use in the UK Labor Market (ee6810ace4d8)

Four passes run 2026-11-04 05:54 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 67,656 input and 9,587 output tokens, about $0.25. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Email Task | Improve an email addressing a hypothetical workplace dispute. | UK working-age population with a ChatGPT account | p. 10 ✓ “In the first task, participants were presented with an email addressing a hypothetical workplace dispute and were asked to make any improvements” |
| T2 | Assessment Task | Evaluate the persuasiveness of two texts presenting opposing views. | UK working-age population with a ChatGPT account | p. 10 ✓ “respondents evaluated the persuasiveness of two texts of about 500 words, each presenting opposing views on the merits of a universal basic income.” |
| T3 | Comprehension Task | Answer three short questions about a complex text on the economic history of Ireland. | UK working-age population with a ChatGPT account | p. 10 ✓ “In the final task we asked participants to answer three short questions about a complex text on the economic history of Ireland.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_concurrent | Control group | Complete the survey without using ChatGPT. | UK working-age population with a ChatGPT account | 537 | p. 9 ✓ “The sample was split into a treatment group (N = 504) ... and a control group (N = 537)” | p. 9 ✓ “a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” |
| T1 | T1, T2, T3 |  |  | Treatment group | Incentivized to use ChatGPT. | UK working-age population with a ChatGPT account | 504 | p. 9 ✓ “The sample was split into a treatment group (N = 504) ... and a control group (N = 537)” | p. 2 ✓ “” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| time | Time spent | seconds | down | performance | duration | productivity_time | worker | Recorded time spent on task, top-coded at 900 seconds. | p. 11 ✓ “we recorded the time (in seconds) respondents spent on each of the tasks.” |
| score | Grade achieved | 1-5 scale | up | performance | rating | productivity_quality | output | Evaluated using GPT-4 and a detailed grading scheme. | p. 11 ✓ “we evaluated their answers on a five-point scale using GPT-4 and a detailed grading scheme” |
| cv | Within-task variation in grades | ratio | neutral | performance | dispersion | performance_dispersion | worker | Coefficient of variation of task grades. | p. 13 ✓ “we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | time | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In Email Task, Treatment group versus Control group on Time spent, for full sample | p. 11 ✓ “We estimated the local average treatment effect (LATE) of using generative AI with a two-stage least squares(2SLS)procedure.” |
| e2 | T1 | T1 vs C | score | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In Email Task, Treatment group versus Control group on Grade achieved, for full sample | p. 11 ✓ “We estimated the local average treatment effect (LATE) of using generative AI with a two-stage least squares(2SLS)procedure.” |
| e3 | T1 | T1 vs C | time | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In Email Task, Treatment group versus Control group on Time spent, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| e4 | T1 | T1 vs C | score | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In Email Task, Treatment group versus Control group on Grade achieved, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| e5 | T1 | T1 vs C | time | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In Email Task, Treatment group versus Control group on Time spent, for full sample | p. 36 ✓ “Panel C shows that excluding non-compliers increases effect sizes.” |
| e6 | T1 | T1 vs C | score | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In Email Task, Treatment group versus Control group on Grade achieved, for full sample | p. 36 ✓ “Panel C shows that excluding non-compliers increases effect sizes.” |
| e7 | T1 | T1 vs C | cv | full sample |  | ai_vs_no_ai | itt | Table 2 | In Email Task, Treatment group versus Control group on Within-task variation in grades, for full sample | p. 13 ✓ “we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| e8 | T1 | T1 vs C | time | Frequent vs Infrequent AI users |  | interaction | tot | Figure 4, Table S2 | In Email Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e9 | T1 | T1 vs C | score | Frequent vs Infrequent AI users |  | interaction | tot | Figure 4, Table S2 | In Email Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e10 | T1 | T1 vs C | time | Frequent vs Infrequent AI users |  | interaction | itt | Table S20 | In Email Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e11 | T1 | T1 vs C | score | Frequent vs Infrequent AI users |  | interaction | itt | Table S20 | In Email Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e12 | T1 | T1 vs C | time | Female vs Male |  | interaction | tot | Figure 6, Table S3 | In Email Task, Treatment group versus Control group on Time spent, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e13 | T1 | T1 vs C | score | Female vs Male |  | interaction | tot | Figure 7, Table S3 | In Email Task, Treatment group versus Control group on Grade achieved, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e14 | T1 | T1 vs C | time | Female vs Male |  | interaction | itt | Table S20, Table S21 | In Email Task, Treatment group versus Control group on Time spent, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e15 | T1 | T1 vs C | score | Female vs Male |  | interaction | itt | Table S20, Table S21 | In Email Task, Treatment group versus Control group on Grade achieved, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e16 | T1 | T1 vs C | time | Under 40 vs 40+ |  | interaction | tot | Figure 6, Table S4 | In Email Task, Treatment group versus Control group on Time spent, comparing Under 40 and 40+ | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e17 | T1 | T1 vs C | score | Under 40 vs 40+ |  | interaction | tot | Figure 7, Table S4 | In Email Task, Treatment group versus Control group on Grade achieved, comparing Under 40 and 40+ | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e18 | T1 | T1 vs C | time | Degree vs No degree |  | interaction | tot | Figure 6, Table S5 | In Email Task, Treatment group versus Control group on Time spent, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e19 | T1 | T1 vs C | score | Degree vs No degree |  | interaction | tot | Figure 7, Table S5 | In Email Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e20 | T1 | T1 vs C | time | Degree vs No degree |  | interaction | itt | Table S20, Table S21 | In Email Task, Treatment group versus Control group on Time spent, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e21 | T1 | T1 vs C | score | Degree vs No degree |  | interaction | itt | Table S20, Table S21 | In Email Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e22 | T1 | T1 vs C | time | Professional vs Non-professional |  | interaction | tot | Figure 6, Table S6 | In Email Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e23 | T1 | T1 vs C | score | Professional vs Non-professional |  | interaction | tot | Figure 7, Table S6 | In Email Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e24 | T1 | T1 vs C | time | Professional vs Non-professional |  | interaction | itt | Table S20, Table S21 | In Email Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e25 | T1 | T1 vs C | score | Professional vs Non-professional |  | interaction | itt | Table S20, Table S21 | In Email Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e26 | T1 | T1 vs C | time | Under 50 vs 50+ |  | interaction | tot | Table S25 | In Email Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e27 | T1 | T1 vs C | score | Under 50 vs 50+ |  | interaction | tot | Table S25 | In Email Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e28 | T1 | T1 vs C | time | Under 50 vs 50+ |  | interaction | itt | Table S20, Table S21 | In Email Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e29 | T1 | T1 vs C | score | Under 50 vs 50+ |  | interaction | itt | Table S20, Table S21 | In Email Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e30 | T1 | T1 vs C | cv | Professionals |  | ai_vs_no_ai | itt | Table S18 | In Email Task, Treatment group versus Control group on Within-task variation in grades, for Professionals | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e31 | T1 | T1 vs C | cv | Managers |  | ai_vs_no_ai | itt | Table S18 | In Email Task, Treatment group versus Control group on Within-task variation in grades, for Managers | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e32 | T1 | T1 vs C | cv | Clerical & Service |  | ai_vs_no_ai | itt | Table S18 | In Email Task, Treatment group versus Control group on Within-task variation in grades, for Clerical & Service | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e33 | T1 | T1 vs C | cv | Manual |  | ai_vs_no_ai | itt | Table S18 | In Email Task, Treatment group versus Control group on Within-task variation in grades, for Manual | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e34 | T1 | T1 vs C | cv | Other |  | ai_vs_no_ai | itt | Table S18 | In Email Task, Treatment group versus Control group on Within-task variation in grades, for Other | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e35 | T2 | T1 vs C | time | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In Assessment Task, Treatment group versus Control group on Time spent, for full sample | p. 11 ✓ “We estimated the local average treatment effect (LATE) of using generative AI with a two-stage least squares(2SLS)procedure.” |
| e36 | T2 | T1 vs C | score | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In Assessment Task, Treatment group versus Control group on Grade achieved, for full sample | p. 11 ✓ “We estimated the local average treatment effect (LATE) of using generative AI with a two-stage least squares(2SLS)procedure.” |
| e37 | T2 | T1 vs C | time | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In Assessment Task, Treatment group versus Control group on Time spent, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| e38 | T2 | T1 vs C | score | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In Assessment Task, Treatment group versus Control group on Grade achieved, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| e39 | T2 | T1 vs C | time | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In Assessment Task, Treatment group versus Control group on Time spent, for full sample | p. 36 ✓ “Panel C shows that excluding non-compliers increases effect sizes.” |
| e40 | T2 | T1 vs C | score | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In Assessment Task, Treatment group versus Control group on Grade achieved, for full sample | p. 36 ✓ “Panel C shows that excluding non-compliers increases effect sizes.” |
| e41 | T2 | T1 vs C | cv | full sample |  | ai_vs_no_ai | itt | Table 2 | In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for full sample | p. 13 ✓ “we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| e42 | T2 | T1 vs C | time | Frequent vs Infrequent AI users |  | interaction | tot | Figure 4, Table S2 | In Assessment Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e43 | T2 | T1 vs C | score | Frequent vs Infrequent AI users |  | interaction | tot | Figure 4, Table S2 | In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e44 | T2 | T1 vs C | time | Frequent vs Infrequent AI users |  | interaction | itt | Table S20 | In Assessment Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e45 | T2 | T1 vs C | score | Frequent vs Infrequent AI users |  | interaction | itt | Table S20 | In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e46 | T2 | T1 vs C | time | Female vs Male |  | interaction | tot | Figure 6, Table S3 | In Assessment Task, Treatment group versus Control group on Time spent, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e47 | T2 | T1 vs C | score | Female vs Male |  | interaction | tot | Figure 7, Table S3 | In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e48 | T2 | T1 vs C | time | Female vs Male |  | interaction | itt | Table S20, Table S21 | In Assessment Task, Treatment group versus Control group on Time spent, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e49 | T2 | T1 vs C | score | Female vs Male |  | interaction | itt | Table S20, Table S21 | In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e50 | T2 | T1 vs C | time | Under 40 vs 40+ |  | interaction | tot | Figure 6, Table S4 | In Assessment Task, Treatment group versus Control group on Time spent, comparing Under 40 and 40+ | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e51 | T2 | T1 vs C | score | Under 40 vs 40+ |  | interaction | tot | Figure 7, Table S4 | In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Under 40 and 40+ | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e52 | T2 | T1 vs C | time | Degree vs No degree |  | interaction | tot | Figure 6, Table S5 | In Assessment Task, Treatment group versus Control group on Time spent, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e53 | T2 | T1 vs C | score | Degree vs No degree |  | interaction | tot | Figure 7, Table S5 | In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e54 | T2 | T1 vs C | time | Degree vs No degree |  | interaction | itt | Table S20, Table S21 | In Assessment Task, Treatment group versus Control group on Time spent, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e55 | T2 | T1 vs C | score | Degree vs No degree |  | interaction | itt | Table S20, Table S21 | In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e56 | T2 | T1 vs C | time | Professional vs Non-professional |  | interaction | tot | Figure 6, Table S6 | In Assessment Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e57 | T2 | T1 vs C | score | Professional vs Non-professional |  | interaction | tot | Figure 7, Table S6 | In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e58 | T2 | T1 vs C | time | Professional vs Non-professional |  | interaction | itt | Table S20, Table S21 | In Assessment Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e59 | T2 | T1 vs C | score | Professional vs Non-professional |  | interaction | itt | Table S20, Table S21 | In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e60 | T2 | T1 vs C | time | Under 50 vs 50+ |  | interaction | tot | Table S25 | In Assessment Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e61 | T2 | T1 vs C | score | Under 50 vs 50+ |  | interaction | tot | Table S25 | In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e62 | T2 | T1 vs C | time | Under 50 vs 50+ |  | interaction | itt | Table S20, Table S21 | In Assessment Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e63 | T2 | T1 vs C | score | Under 50 vs 50+ |  | interaction | itt | Table S20, Table S21 | In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e64 | T2 | T1 vs C | cv | Professionals |  | ai_vs_no_ai | itt | Table S18 | In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for Professionals | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e65 | T2 | T1 vs C | cv | Managers |  | ai_vs_no_ai | itt | Table S18 | In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for Managers | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e66 | T2 | T1 vs C | cv | Clerical & Service |  | ai_vs_no_ai | itt | Table S18 | In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for Clerical & Service | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e67 | T2 | T1 vs C | cv | Manual |  | ai_vs_no_ai | itt | Table S18 | In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for Manual | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e68 | T2 | T1 vs C | cv | Other |  | ai_vs_no_ai | itt | Table S18 | In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for Other | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e69 | T3 | T1 vs C | time | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In Comprehension Task, Treatment group versus Control group on Time spent, for full sample | p. 11 ✓ “We estimated the local average treatment effect (LATE) of using generative AI with a two-stage least squares(2SLS)procedure.” |
| e70 | T3 | T1 vs C | score | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In Comprehension Task, Treatment group versus Control group on Grade achieved, for full sample | p. 11 ✓ “We estimated the local average treatment effect (LATE) of using generative AI with a two-stage least squares(2SLS)procedure.” |
| e71 | T3 | T1 vs C | time | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In Comprehension Task, Treatment group versus Control group on Time spent, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| e72 | T3 | T1 vs C | score | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In Comprehension Task, Treatment group versus Control group on Grade achieved, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| e73 | T3 | T1 vs C | time | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In Comprehension Task, Treatment group versus Control group on Time spent, for full sample | p. 36 ✓ “Panel C shows that excluding non-compliers increases effect sizes.” |
| e74 | T3 | T1 vs C | score | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In Comprehension Task, Treatment group versus Control group on Grade achieved, for full sample | p. 36 ✓ “Panel C shows that excluding non-compliers increases effect sizes.” |
| e75 | T3 | T1 vs C | cv | full sample |  | ai_vs_no_ai | itt | Table 2 | In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for full sample | p. 13 ✓ “we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| e76 | T3 | T1 vs C | time | Frequent vs Infrequent AI users |  | interaction | tot | Figure 4, Table S2 | In Comprehension Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e77 | T3 | T1 vs C | score | Frequent vs Infrequent AI users |  | interaction | tot | Figure 4, Table S2 | In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e78 | T3 | T1 vs C | time | Frequent vs Infrequent AI users |  | interaction | itt | Table S20 | In Comprehension Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e79 | T3 | T1 vs C | score | Frequent vs Infrequent AI users |  | interaction | itt | Table S20 | In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| e80 | T3 | T1 vs C | time | Female vs Male |  | interaction | tot | Figure 6, Table S3 | In Comprehension Task, Treatment group versus Control group on Time spent, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e81 | T3 | T1 vs C | score | Female vs Male |  | interaction | tot | Figure 7, Table S3 | In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e82 | T3 | T1 vs C | time | Female vs Male |  | interaction | itt | Table S20, Table S21 | In Comprehension Task, Treatment group versus Control group on Time spent, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e83 | T3 | T1 vs C | score | Female vs Male |  | interaction | itt | Table S20, Table S21 | In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Female and Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e84 | T3 | T1 vs C | time | Under 40 vs 40+ |  | interaction | tot | Figure 6, Table S4 | In Comprehension Task, Treatment group versus Control group on Time spent, comparing Under 40 and 40+ | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e85 | T3 | T1 vs C | score | Under 40 vs 40+ |  | interaction | tot | Figure 7, Table S4 | In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Under 40 and 40+ | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e86 | T3 | T1 vs C | time | Degree vs No degree |  | interaction | tot | Figure 6, Table S5 | In Comprehension Task, Treatment group versus Control group on Time spent, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e87 | T3 | T1 vs C | score | Degree vs No degree |  | interaction | tot | Figure 7, Table S5 | In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e88 | T3 | T1 vs C | time | Degree vs No degree |  | interaction | itt | Table S20, Table S21 | In Comprehension Task, Treatment group versus Control group on Time spent, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e89 | T3 | T1 vs C | score | Degree vs No degree |  | interaction | itt | Table S20, Table S21 | In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e90 | T3 | T1 vs C | time | Professional vs Non-professional |  | interaction | tot | Figure 6, Table S6 | In Comprehension Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e91 | T3 | T1 vs C | score | Professional vs Non-professional |  | interaction | tot | Figure 7, Table S6 | In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e92 | T3 | T1 vs C | time | Professional vs Non-professional |  | interaction | itt | Table S20, Table S21 | In Comprehension Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e93 | T3 | T1 vs C | score | Professional vs Non-professional |  | interaction | itt | Table S20, Table S21 | In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| e94 | T3 | T1 vs C | time | Under 50 vs 50+ |  | interaction | tot | Table S25 | In Comprehension Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e95 | T3 | T1 vs C | score | Under 50 vs 50+ |  | interaction | tot | Table S25 | In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e96 | T3 | T1 vs C | time | Under 50 vs 50+ |  | interaction | itt | Table S20, Table S21 | In Comprehension Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e97 | T3 | T1 vs C | score | Under 50 vs 50+ |  | interaction | itt | Table S20, Table S21 | In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+ | p. 20 ✓ “distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence” |
| e98 | T3 | T1 vs C | cv | Professionals |  | ai_vs_no_ai | itt | Table S18 | In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for Professionals | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e99 | T3 | T1 vs C | cv | Managers |  | ai_vs_no_ai | itt | Table S18 | In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for Managers | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e100 | T3 | T1 vs C | cv | Clerical & Service |  | ai_vs_no_ai | itt | Table S18 | In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for Clerical & Service | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e101 | T3 | T1 vs C | cv | Manual |  | ai_vs_no_ai | itt | Table S18 | In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for Manual | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| e102 | T3 | T1 vs C | cv | Other |  | ai_vs_no_ai | itt | Table S18 | In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for Other | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |

## b. The exhibits as printed

### Table 1 (p. 11) — Overview of the tasks

Cells found on the page: 0/0 (empty).

| Task | Description | Skills tested | Complexity |
|---|---|---|---|
| Email | Improve email addressing a hypothetical workplace dispute | Professional communication, diligence, knowledge of spelling and grammar | Low |
| Assessment | Evaluate persuasiveness of two texts presenting opposing views | Appraisal of conflicting information, persuasive reasoning | Medium |
| Comprehension | Answer questions about a complex text | Dealing with complex information, precision | High |

*Notes:* Note: Please refer to Appendix E for more details.

### Table 2 (p. 15) — Within-task variation in grades, by group

Cells found on the page: 12/12 (table_cells).

| Task | CV Treated | CV Control | F-statistic | p-value |
|---|---|---|---|---|
| Email | 36.227 | 38.344 | 1.120 | 0.098 |
| Assessment | 41.525 | 35.552 | 1.364 | 0.000 |
| Comprehension | 46.412 | 50.028 | 1.162 | 0.044 |

*Notes:* Note: CV: coefficient of variation.

### Table 3 (p. 19) — Frequent users of ChatGPT by demographic characteristics

Cells found on the page: 18/18 (table_cells).

| Group | Infrequent | Frequent |
|---|---|---|
| Female | 76 | 24 |
| Male | 67 | 33 |
| Under 40 | 67 | 33 |
| 40 + | 74 | 26 |
| University degree | 69 | 31 |
| Non-university degree | 73 | 27 |
| Professional/managerial occupation | 67 | 33 |
| Other occupation | 76 | 24 |

*Notes:* Note: Respondents are classified as frequent users if they report using ChatGPT at least once per week and as infrequent users otherwise.

### Table S1 (p. 35) — Model results for Figure 3

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -134.010∗∗∗ | -234.902∗∗∗ | -101.230∗∗∗ | 1.262∗∗∗ | 0.645∗∗∗ | 2.137∗∗∗ |
| Used AI (SE) | (14.548) | (18.990) | (17.993) | (0.122) | (0.095) | (0.117) |
| Constant | 314.465∗∗∗ | 368.981∗∗∗ | 323.082∗∗∗ | 2.982∗∗∗ | 2.392∗∗∗ | 1.909∗∗∗ |
| Constant (SE) | (7.554) | (9.599) | (8.625) | (0.063) | (0.048) | (0.056) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.094 | 0.174 | 0.045 | 0.081 | 0.060 | 0.354 |

**Panel Panel B: First stage**

**Panel B: First stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.666∗∗∗ | 0.668∗∗∗ | 0.631∗∗∗ | 0.666∗∗∗ | 0.668∗∗∗ | 0.631∗∗∗ |
| Treatment (SE) | (0.022) | (0.022) | (0.023) | (0.022) | (0.022) | (0.023) |
| Constant | 0.076∗∗∗ | 0.056∗∗∗ | 0.056∗∗∗ | 0.076∗∗∗ | 0.056∗∗∗ | 0.056∗∗∗ |
| Constant (SE) | (0.016) | (0.015) | (0.016) | (0.016) | (0.015) | (0.016) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.462 | 0.474 | 0.430 | 0.462 | 0.474 | 0.430 |
| F Statistic (df = 1; 1039) | 891.139∗∗∗ | 935.435∗∗∗ | 785.369∗∗∗ | 891.139∗∗∗ | 935.435∗∗∗ | 785.369∗∗∗ |

*Notes:* Note: Full results for Figure 3. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S2 (p. 35) — Model results for Figure 4

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -139.413∗∗∗ | -230.298∗∗∗ | -95.276∗∗∗ | 1.334∗∗∗ | 0.459∗∗∗ | 2.000∗∗∗ |
| Used AI (SE) | (18.965) | (24.290) | (23.208) | (0.158) | (0.122) | (0.152) |
| Frequent AI user | -10.035 | 18.297 | 5.948 | -0.397∗ | -0.346∗∗ | -0.533∗∗∗ |
| Frequent AI user (SE) | (20.373) | (25.797) | (23.495) | (0.170) | (0.130) | (0.153) |
| Used AI × Frequent AI user | 17.484 | -19.931 | -17.493 | 0.006 | 0.623∗∗ | 0.596∗ |
| Used AI × Frequent AI user (SE) | (32.306) | (42.510) | (40.234) | (0.270) | (0.214) | (0.263) |
| Constant | 316.339∗∗∗ | 365.287∗∗∗ | 322.157∗∗∗ | 3.070∗∗∗ | 2.457∗∗∗ | 2.015∗∗∗ |
| Constant (SE) | (8.137) | (10.360) | (9.228) | (0.068) | (0.052) | (0.060) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.092 | 0.173 | 0.046 | 0.090 | 0.048 | 0.344 |

**Panel Panel B: First stage**

**Panel B: First stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.614∗∗∗ | 0.628∗∗∗ | 0.587∗∗∗ | 0.614∗∗∗ | 0.628∗∗∗ | 0.587∗∗∗ |
| Treatment (SE) | (0.026) | (0.025) | (0.026) | (0.026) | (0.025) | (0.026) |
| Frequent AI user | 0.189∗∗∗ | 0.174∗∗∗ | 0.185∗∗∗ | 0.189∗∗∗ | 0.174∗∗∗ | 0.185∗∗∗ |
| Frequent AI user (SE) | (0.035) | (0.035) | (0.035) | (0.035) | (0.035) | (0.035) |
| Treatment × Frequent AI user | 0.077 | 0.051 | 0.057 | 0.077 | 0.051 | 0.057 |
| Treatment × Frequent AI user (SE) | (0.047) | (0.047) | (0.048) | (0.047) | (0.047) | (0.048) |
| Constant | 0.032 | 0.015 | 0.012 | 0.032 | 0.015 | 0.012 |
| Constant (SE) | (0.017) | (0.017) | (0.017) | (0.017) | (0.017) | (0.017) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.509 | 0.510 | 0.472 | 0.509 | 0.510 | 0.472 |
| F Statistic (df = 3; 1037) | 357.680∗∗∗ | 359.590∗∗∗ | 309.546∗∗∗ | 357.680∗∗∗ | 359.590∗∗∗ | 309.546∗∗∗ |

*Notes:* Note: Full results for Figure 4. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S3 (p. 36) — Model results for Figure 6/7 - Panel A: Sex

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -141.754∗∗∗ | -245.248∗∗∗ | -121.829∗∗∗ | 1.405∗∗∗ | 0.659∗∗∗ | 2.091∗∗∗ |
| Used AI (SE) | (17.851) | (22.665) | (21.717) | (0.151) | (0.113) | (0.141) |
| Female | -1.505 | -20.563 | -22.446 | 0.319∗ | 0.018 | 0.079 |
| Female (SE) | (15.940) | (20.438) | (18.289) | (0.134) | (0.102) | (0.119) |
| Used AI × Female | 23.157 | 33.796 | 64.484 | -0.441 | -0.045 | 0.137 |
| Used AI × Female (SE) | (30.790) | (41.507) | (38.598) | (0.260) | (0.208) | (0.250) |
| Constant | 315.145∗∗∗ | 375.628∗∗∗ | 330.498∗∗∗ | 2.877∗∗∗ | 2.387∗∗∗ | 1.884∗∗∗ |
| Constant (SE) | (9.300) | (11.720) | (10.522) | (0.078) | (0.059) | (0.068) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.095 | 0.174 | 0.050 | 0.075 | 0.059 | 0.356 |

**Panel Panel B: First stage**

**Panel B: First stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.659∗∗∗ | 0.681∗∗∗ | 0.633∗∗∗ | 0.659∗∗∗ | 0.681∗∗∗ | 0.633∗∗∗ |
| Treatment (SE) | (0.027) | (0.027) | (0.027) | (0.027) | (0.027) | (0.027) |
| Female | -0.034 | -0.021 | -0.021 | -0.034 | -0.021 | -0.021 |
| Female (SE) | (0.033) | (0.033) | (0.034) | (0.033) | (0.033) | (0.034) |
| Treatment × Female | 0.021 | -0.037 | -0.008 | 0.021 | -0.037 | -0.008 |
| Treatment × Female (SE) | (0.048) | (0.047) | (0.048) | (0.048) | (0.047) | (0.048) |
| Constant | 0.087∗∗∗ | 0.063∗∗∗ | 0.063∗∗∗ | 0.087∗∗∗ | 0.063∗∗∗ | 0.063∗∗∗ |
| Constant (SE) | (0.019) | (0.018) | (0.019) | (0.019) | (0.018) | (0.019) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.462 | 0.476 | 0.431 | 0.462 | 0.476 | 0.431 |
| F Statistic (df = 3; 1037) | 297.216∗∗∗ | 313.427∗∗∗ | 261.953∗∗∗ | 297.216∗∗∗ | 313.427∗∗∗ | 261.953∗∗∗ |

*Notes:* Note: Full results for Figure 6/7 - Panel A: Sex. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S4 (p. 37) — Model results for Figure 6/7 - Panel B: Age

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -153.773∗∗∗ | -268.751∗∗∗ | -103.761∗∗∗ | 1.218∗∗∗ | 0.653∗∗∗ | 2.267∗∗∗ |
| Used AI (SE) | (21.911) | (28.516) | (28.341) | (0.184) | (0.142) | (0.184) |
| Under 40 | -25.488 | -44.801∗ | -21.706 | -0.104 | 0.138 | 0.129 |
| Under 40 (SE) | (15.066) | (19.134) | (17.125) | (0.127) | (0.096) | (0.111) |
| Used AI × Under 40 | 36.034 | 61.717 | 3.525 | 0.079 | -0.010 | -0.229 |
| Used AI × Under 40 (SE) | (29.264) | (38.146) | (36.502) | (0.246) | (0.190) | (0.236) |
| Constant | 327.306∗∗∗ | 391.692∗∗∗ | 334.533∗∗∗ | 3.036∗∗∗ | 2.319∗∗∗ | 1.844∗∗∗ |
| Constant (SE) | (10.396) | (13.272) | (11.814) | (0.087) | (0.066) | (0.077) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.093 | 0.175 | 0.048 | 0.080 | 0.064 | 0.356 |

**Panel Panel B: First stage**

**Panel B: First stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.639∗∗∗ | 0.643∗∗∗ | 0.578∗∗∗ | 0.639∗∗∗ | 0.643∗∗∗ | 0.578∗∗∗ |
| Treatment (SE) | (0.032) | (0.031) | (0.032) | (0.032) | (0.031) | (0.032) |
| Under 40 | 0.077∗ | 0.068∗ | 0.076∗ | 0.077∗ | 0.068∗ | 0.076∗ |
| Under 40 (SE) | (0.031) | (0.030) | (0.031) | (0.031) | (0.030) | (0.031) |
| Treatment × Under 40 | 0.054 | 0.052 | 0.106∗ | 0.054 | 0.052 | 0.106∗ |
| Treatment × Under 40 (SE) | (0.044) | (0.043) | (0.044) | (0.044) | (0.043) | (0.044) |
| Constant | 0.036 | 0.020 | 0.016 | 0.036 | 0.020 | 0.016 |
| Constant (SE) | (0.022) | (0.022) | (0.022) | (0.022) | (0.022) | (0.022) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.474 | 0.484 | 0.451 | 0.474 | 0.484 | 0.451 |
| F Statistic (df = 3; 1037) | 310.992∗∗∗ | 323.915∗∗∗ | 283.954∗∗∗ | 310.992∗∗∗ | 323.915∗∗∗ | 283.954∗∗∗ |

*Notes:* Note: Full results for Figures 6/7 - Panel B: Age. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S5 (p. 38) — Model results for Figure 6/7 - Panel C: Education

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -124.111∗∗∗ | -191.893∗∗∗ | -91.311∗ | 1.094∗∗∗ | 0.626∗∗ | 2.248∗∗∗ |
| Used AI (SE) | (32.341) | (41.054) | (42.779) | (0.270) | (0.205) | (0.275) |
| Degree | 10.911 | 15.960 | 10.632 | 0.112 | 0.129 | 0.189 |
| Degree (SE) | (18.091) | (22.945) | (20.901) | (0.151) | (0.115) | (0.134) |
| Used AI × Degree | -11.028 | -55.758 | -14.318 | 0.215 | 0.037 | -0.122 |
| Used AI × Degree (SE) | (36.303) | (46.408) | (47.327) | (0.303) | (0.232) | (0.305) |
| Constant | 305.677∗∗∗ | 357.486∗∗∗ | 316.082∗∗∗ | 2.896∗∗∗ | 2.291∗∗∗ | 1.758∗∗∗ |
| Constant (SE) | (15.885) | (20.143) | (18.414) | (0.133) | (0.101) | (0.118) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.094 | 0.176 | 0.044 | 0.085 | 0.063 | 0.358 |

**Panel Panel B: First stage**

**Panel B: First stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.665∗∗∗ | 0.684∗∗∗ | 0.588∗∗∗ | 0.665∗∗∗ | 0.684∗∗∗ | 0.588∗∗∗ |
| Treatment (SE) | (0.049) | (0.048) | (0.050) | (0.049) | (0.048) | (0.050) |
| Degree | 0.046 | 0.046 | 0.037 | 0.046 | 0.046 | 0.037 |
| Degree (SE) | (0.038) | (0.038) | (0.039) | (0.038) | (0.038) | (0.039) |
| Treatment × Degree | 0.002 | -0.020 | 0.048 | 0.002 | -0.020 | 0.048 |
| Treatment × Degree (SE) | (0.055) | (0.054) | (0.056) | (0.055) | (0.054) | (0.056) |
| Constant | 0.037 | 0.018 | 0.028 | 0.037 | 0.018 | 0.028 |
| Constant (SE) | (0.034) | (0.034) | (0.035) | (0.034) | (0.034) | (0.035) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.466 | 0.475 | 0.427 | 0.466 | 0.475 | 0.427 |
| F Statistic (df = 3; 1023) | 297.292∗∗∗ | 307.926∗∗∗ | 254.539∗∗∗ | 297.292∗∗∗ | 307.926∗∗∗ | 254.539∗∗∗ |

*Notes:* Note: Full results for Figures 6/7 - Panel C: Education. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S6 (p. 39) — Model results for Figure 6/7 - Panel D: Occupation

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -131.182∗∗∗ | -205.098∗∗∗ | -109.294∗∗∗ | 1.324∗∗∗ | 0.604∗∗∗ | 2.161∗∗∗ |
| Used AI (SE) | (26.415) | (34.547) | (30.318) | (0.222) | (0.172) | (0.196) |
| Professional | 13.961 | 18.813 | -7.477 | 0.138 | 0.155 | 0.203 |
| Professional (SE) | (15.872) | (20.080) | (17.925) | (0.133) | (0.100) | (0.116) |
| Used AI × Professional | -4.803 | -43.670 | 12.397 | -0.095 | 0.050 | -0.048 |
| Used AI × Professional (SE) | (31.667) | (41.413) | (37.703) | (0.266) | (0.206) | (0.243) |
| Constant | 305.279∗∗∗ | 356.749∗∗∗ | 327.921∗∗∗ | 2.891∗∗∗ | 2.290∗∗∗ | 1.775∗∗∗ |
| Constant (SE) | (12.828) | (16.127) | (14.277) | (0.108) | (0.080) | (0.092) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.095 | 0.173 | 0.044 | 0.083 | 0.065 | 0.358 |

**Panel Panel B: First stage**

**Panel B: First stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.643∗∗∗ | 0.645∗∗∗ | 0.657∗∗∗ | 0.643∗∗∗ | 0.645∗∗∗ | 0.657∗∗∗ |
| Treatment (SE) | (0.039) | (0.038) | (0.039) | (0.039) | (0.038) | (0.039) |
| Professional | 0.016 | 0.026 | 0.035 | 0.016 | 0.026 | 0.035 |
| Professional (SE) | (0.033) | (0.032) | (0.033) | (0.033) | (0.032) | (0.033) |
| Treatment × Professional | 0.033 | 0.033 | -0.040 | 0.033 | 0.033 | -0.040 |
| Treatment × Professional (SE) | (0.048) | (0.047) | (0.048) | (0.048) | (0.047) | (0.048) |
| Constant | 0.066∗ | 0.038 | 0.033 | 0.066∗ | 0.038 | 0.033 |
| Constant (SE) | (0.027) | (0.026) | (0.027) | (0.027) | (0.026) | (0.027) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.463 | 0.476 | 0.431 | 0.463 | 0.476 | 0.431 |
| F Statistic (df = 3; 1037) | 297.833∗∗∗ | 313.582∗∗∗ | 261.939∗∗∗ | 297.833∗∗∗ | 313.582∗∗∗ | 261.939∗∗∗ |

*Notes:* Note: Full results for Figures 6/7 - Panel D: Occupation. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S7 (p. 40) — Sample characteristics

Cells found on the page: 18/18 (table_cells).

| Characteristic | Count/Mean (%/SD) Treatment | Count/Mean (%/SD) Control |
|---|---|---|
| Sex: Female | 165 (32.7%) | 170 (31.7%) |
| Sex: Male | 339 (67.3%) | 367 (68.3%) |
| Uni: Yes | 393 (79.1%) | 421 (79.4%) |
| Uni: No | 104 (20.9%) | 109 (20.6%) |
| Professional: Yes | 346 (68.7%) | 355 (66.1%) |
| Professional: No | 158 (31.4%) | 182 (33.9%) |
| Age | 40.5 (11.2) | 39.8 (11.3) |
| HH Income | 10.9 (3.2) | 10.6 (3.4) |
| Skills Average | 1.9 (0.5) | 2.0 (0.6) |

### Table S8 (p. 41) — Balance Tests

Cells found on the page: 13/13 (table_cells).

| Variable name | Type | Std. Mean Dif. |
|---|---|---|
| age | C | 0.0616 |
| sex: Male | B | -0.0108 |
| degree | B | -0.0036 |
| degree: NA | B | 0.0009 |
| prof_man | B | 0.0254 |
| hh_income | C | 0.1017* |
| hh_income: NA | B | -0.0116 |
| skills_avg | C | -0.0460 |
| skills_avg: NA | B | 0.0010 |
| education: GCSEs / O-Levels or none | B | 0.0046 |
| education: A-Levels or equivalent | B | -0.0010 |
| education: Undergraduate | B | -0.0216 |
| education: Postgraduate | B | 0.0180 |

*Notes:* Note: B = binary variable; C = continuous variable. Sample sizes: Control: 537; Treatment: 504.

### Table S9 (p. 41) — Inter-coder reliability between ChatGPT and human coders

Cells found on the page: 54/54 (table_cells).

| Task | GPT-4 & R1 O | GPT-4 & R1 T | GPT-4 & R1 C | GPT-4 & R2 O | GPT-4 & R2 T | GPT-4 & R2 C | R1 & R2 O | R1 & R2 T | R1 & R2 C |
|---|---|---|---|---|---|---|---|---|---|
| Email | 0.702 | 0.764 | 0.545 | 0.662 | 0.750 | 0.488 | 0.851 | 0.817 | 0.837 |
| Email (SE) | (5.72) | (7.47) | (3.39) | (4.92) | (6.69) | (2.91) | (12.4) | (9.93) | (11.2) |
| Assessment | 0.720 | 0.670 | 0.784 | 0.770 | 0.741 | 0.788 | 0.905 | 0.893 | 0.924 |
| Assessment (SE) | (6.15) | (5.07) | (8.25) | (7.69) | (6.72) | (8.42) | (20.1) | (17.6) | (25.2) |
| Comprehension | 0.940 | 0.958 | 0.883 | 0.888 | 0.835 | 0.878 | 0.874 | 0.846 | 0.849 |
| Comprehension (SE) | (32.3) | (46.2) | (16.1) | (16.9) | (11.1) | (15.4) | (14.9) | (12.0) | (12.3) |

*Notes:* Note: Intra-class correlations (F-statistics in parentheses) calculated based on a random sample of 100 responses that were also graded by two of the authors (R1 & R2).O: overall sample (N= 100); T: treatment group (N= 51); C: control group (N= 49).

### Table S10 (p. 41) — Comparison of means in the inter-coder subsample

Cells found on the page: 60/60 (table_cells).

| Grader | Email C | Email T | Email ∆ | Assessment C | Assessment T | Assessment ∆ | Comprehension C | Comprehension T | Comprehension ∆ |
|---|---|---|---|---|---|---|---|---|---|
| GPT-4 | 3.3 | 4.1 | 0.8 | 2.4 | 2.9 | 0.5 | 2.1 | 3.5 | 1.4 |
| GPT-4 (SE) | (1.3) | (1.3) | (1.0) | (1.3) | (1.1) | (1.4) | (1.4) | (1.4) | (1.4) |
| R1 | 3.1 | 4.0 | 0.9 | 2.8 | 3.1 | 0.3 | 2.4 | 3.5 | 1.1 |
| R1 (SE) | (1.0) | (1.2) | (1.2) | (1.4) | (1.2) | (1.5) | (1.5) | (1.5) | (1.5) |
| R2 | 3.4 | 4.3 | 0.9 | 2.7 | 3.3 | 0.6 | 2.3 | 3.8 | 1.5 |
| R2 (SE) | (1.2) | (1.1) | (1.1) | (1.3) | (1.1) | (1.3) | (1.3) | (1.3) | (1.3) |

*Notes:* Note: Means (standard deviations in parentheses) calculated based on a random sample of 100 responses that were also graded by two of the authors (R1 & R2). C: control group (N= 49); T: treatment group (N = 51); ∆: mean difference between control and treatment group.

### Table S11 (p. 43) — Performance on the tasks by treatment

Cells found on the page: 18/18 (table_cells).

| Task / Variable | Control | Treatment |
|---|---|---|
| Email Median score | 3 | 5 |
| Email Mean score (SD) | 3.1 (1.2) | 3.9 (1.4) |
| Email Median time | 263.2 | 182.4 |
| Assessment Median score | 2 | 3 |
| Assessment Mean score (SD) | 2.4 (0.9) | 2.9 (1.2) |
| Assessment Median time | 287.3 | 132.4 |
| Comprehension Median score | 1.7 | 3.7 |
| Comprehension Mean score (SD) | 2.0 (1.0) | 3.4 (1.6) |
| Comprehension Median time | 272.3 | 212.6 |

### Table S12 (p. 43) — Compliance by treatment group and device type

Cells found on the page: 36/36 (table_cells).

| Task / Variable | Control group Mobile device | Control group Other device | Treatment group Mobile device | Treatment group Other device |
|---|---|---|---|---|
| Email AI: No | 367 (95%) | 129 (85%) | 88 (25%) | 42 (27%) |
| Email AI: Yes | 19 (5%) | 22 (15%) | 258 (75%) | 116 (73%) |
| Email Mean score (SD) | 3.1 (1.2) | 3.1 (1.2) | 3.9 (1.4) | 3.9 (1.4) |
| Assessment AI: No | 375 (97%) | 132 (87%) | 103 (30%) | 36 (23%) |
| Assessment AI: Yes | 11 (3%) | 19 (13%) | 243 (70%) | 122 (77%) |
| Assessment Mean score (SD) | 2.4 (0.9) | 2.4 (0.8) | 2.8 (1.2) | 2.9 (1.2) |
| Comprehension AI: No | 377 (98%) | 130 (86%) | 115 (33%) | 43 (27%) |
| Comprehension AI: Yes | 9 (2%) | 21 (14%) | 231 (67%) | 115 (73%) |
| Comprehension Mean score (SD) | 1.9 (1.0) | 2.3 (1.1) | 3.3 (1.6) | 3.6 (1.5) |

*Notes:* Note: Cross-classification of treatment group by type of device used. The share of mobile device users is slightly higher in the control group, as is compliance with the instructions. Within-treatment group performance is not affected by type of device used, except in the comprehension task.

### Table S13 (p. 50) — Bayes Factors for Interaction Effects (Performance in Email Task)

Cells found on the page: 48/48 (table_cells).

| Hypothesis: Treatment * | BF (unconstrained) | BF (complement) | Posterior Probability |
|---|---|---|---|
| Age under 40 < 0 | 0.46 | 0.30 | 0.02 |
| Age under 40 = 0 | 24.43 | 24.43 | 0.92 |
| Age under 40 > 0 | 1.54 | 3.39 | 0.06 |
| Female < 0 | 1.88 | 16.05 | 0.16 |
| Female = 0 | 9.47 | 9.47 | 0.83 |
| Female > 0 | 0.12 | 0.06 | 0.01 |
| Degree < 0 | 0.47 | 0.30 | 0.02 |
| Degree = 0 | 24.59 | 24.59 | 0.92 |
| Degree > 0 | 1.53 | 3.29 | 0.06 |
| Professional < 0 | 1.10 | 1.22 | 0.03 |
| Professional = 0 | 32.02 | 32.02 | 0.94 |
| Professional > 0 | 0.90 | 0.82 | 0.03 |

### Table S14 (p. 50) — Bayes Factors for Interaction Effects (Performance in Assessment Task)

Cells found on the page: 48/48 (table_cells).

| Hypothesis: Treatment * | BF (unconstrained) | BF (complement) | Posterior Probability |
|---|---|---|---|
| Age under 40 < 0 | 0.83 | 0.71 | 0.02 |
| Age under 40 = 0 | 31.55 | 31.55 | 0.94 |
| Age under 40 > 0 | 1.17 | 1.40 | 0.03 |
| Female < 0 | 1.30 | 1.87 | 0.04 |
| Female = 0 | 29.90 | 29.90 | 0.94 |
| Female > 0 | 0.70 | 0.53 | 0.02 |
| Degree < 0 | 0.94 | 0.89 | 0.03 |
| Degree = 0 | 31.95 | 31.95 | 0.94 |
| Degree > 0 | 1.06 | 1.13 | 0.03 |
| Professional < 0 | 0.69 | 0.53 | 0.02 |
| Professional = 0 | 29.83 | 29.83 | 0.94 |
| Professional > 0 | 1.31 | 1.89 | 0.04 |

### Table S15 (p. 51) — Bayes Factors for Interaction Effects (Performance in Comprehension Task)

Cells found on the page: 48/48 (table_cells).

| Hypothesis: Treatment * | BF (unconstrained) | BF (complement) | Posterior Probability |
|---|---|---|---|
| Age under 40 < 0 | 0.60 | 0.43 | 0.02 |
| Age under 40 = 0 | 28.22 | 28.22 | 0.93 |
| Age under 40 > 0 | 1.40 | 2.31 | 0.05 |
| Female < 0 | 0.69 | 0.53 | 0.02 |
| Female = 0 | 29.84 | 29.84 | 0.94 |
| Female > 0 | 1.31 | 1.89 | 0.04 |
| Degree < 0 | 0.88 | 0.79 | 0.03 |
| Degree = 0 | 31.70 | 31.70 | 0.94 |
| Degree > 0 | 1.12 | 1.27 | 0.03 |
| Professional < 0 | 1.49 | 2.95 | 0.05 |
| Professional = 0 | 25.88 | 25.88 | 0.93 |
| Professional > 0 | 0.51 | 0.34 | 0.02 |

### Table S16 (p. 54) — Compliance by treatment group and age

Cells found on the page: 45/45 (table_cells).

| Task / Age | Control group Complier | Control group Non-complier | Treatment group Complier | Treatment group Non-complier |
|---|---|---|---|---|
| Email 15 - 35 | 186 (88%) | 26 (12%) | 159 (84%) | 31 (16%) |
| Email 36 - 50 | 219 (95%) | 12 (5%) | 163 (75%) | 53 (25%) |
| Email 51+ | 91 (97%) | 3 (3%) | 52 (53%) | 46 (47%) |
| Assessment 15 - 35 | 194 (92%) | 18 (8%) | 153 (81%) | 37 (19%) |
| Assessment 36 - 50 | 221 (96%) | 10 (4%) | 154 (71%) | 62 (29%) |
| Assessment 51+ | 92 (98%) | 2 (2%) | 58 (59%) | 40 (41%) |
| Comprehension 15 - 35 | 194 (92%) | 18 (8%) | 153 (81%) | 37 (19%) |
| Comprehension 36 - 50 | 220 (95%) | 11 (5%) | 144 (67%) | 72 (33%) |
| Comprehension 51+ | 93 (99%) | 1 (1%) | 49 (50%) | 49 (50%) |

*Notes:* Note: Cross-classification of age by treatment group and compliance status. Compliance increases with age in the control group and decreases with age in the treatment group.

### Table S17 (p. 54) — Comparison of Turnitin AI detection scores by treatment

Cells found on the page: 48/48 (table_cells).

| Sample | Email Treat. | Email Control | Assessment Treat. | Assessment Control | Comprehension Treat. | Comprehension Control |
|---|---|---|---|---|---|---|
| Sample 1 | 97 | 94 | 37 | 0 | 13 | 0 |
| Sample 2 | 99 | 83 | 37 | 0 | 19 | 0 |
| Sample 3 | 98 | 88 | 8 | 0 | 4 | 0 |
| Sample 4 | 95 | 90 | 24 | 0 | 18 | 0 |
| Sample 5 | 98 | 84 | 21 | 0 | 14 | 0 |
| Sample 6 | 100 | 81 | 24 | 0 | 13 | 0 |
| Mean | 97.8 | 86.7 | 25.2 | 0.0 | 13.5 | 0.0 |

### Table S18 (p. 68) — Within-occupational group variation in performance

Cells found on the page: 60/60 (table_cells).

| Occ. type / Task | CV Treated | CV Control | F-statistic | p-value | Emp. share |
|---|---|---|---|---|---|
| Professionals Email | 34.072 | 36.407 | 1.142 | 0.171 | 39.7 |
| Professionals Assess. | 40.196 | 33.423 | 1.446 | 0.004 |  |
| Professionals Comp. | 44.391 | 48.751 | 1.206 | 0.090 |  |
| Managers Email | 37.391 | 37.462 | 1.003 | 0.492 | 27.7 |
| Managers Assess. | 40.317 | 37.156 | 1.177 | 0.164 |  |
| Managers Comp. | 46.790 | 51.613 | 1.217 | 0.123 |  |
| Clerical & Service Email | 31.771 | 39.273 | 1.528 | 0.013 | 22.6 |
| Clerical & Service Assess. | 40.574 | 36.275 | 1.251 | 0.113 |  |
| Clerical & Service Comp. | 44.325 | 47.075 | 1.128 | 0.263 |  |
| Manual Email | 60.384 | 46.716 | 1.671 | 0.100 | 6.4 |
| Manual Assess. | 56.921 | 39.038 | 2.126 | 0.030 |  |
| Manual Comp. | 69.474 | 44.183 | 2.473 | 0.012 |  |
| Other Email | 25.590 | 46.810 | 3.346 | 0.009 | 3.7 |
| Other Assess. | 31.180 | 32.856 | 1.110 | 0.421 |  |
| Other Comp. | 44.525 | 52.980 | 1.416 | 0.242 |  |

*Notes:* Note: Coefficient of variation (CV) of task quality, by occupational group. Numbers in bold signify significantly higher CV than in the other group. AI tends to reduce variation in performance in all groups except manual workers in the email and comprehension tasks, and increases variation for all groups except "Other" in the assessment task.

### Table S19 (p. 69) — ITT estimates

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Unconditional treatment effects**

**Panel A: Unconditional treatment effects**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -89.212∗∗∗ | -156.995∗∗∗ | -63.840∗∗∗ | 0.840∗∗∗ | 0.431∗∗∗ | 1.348∗∗∗ |
| Treatment (SE) | (9.790) | (13.084) | (11.439) | (0.081) | (0.064) | (0.081) |
| Constant | 304.234∗∗∗ | 355.858∗∗∗ | 317.427∗∗∗ | 3.078∗∗∗ | 2.428∗∗∗ | 2.028∗∗∗ |
| Constant (SE) | (6.812) | (9.104) | (7.959) | (0.056) | (0.045) | (0.057) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.074 | 0.122 | 0.029 | 0.094 | 0.042 | 0.209 |

**Panel Panel B: Interaction treatment x compliance**

**Panel B: Interaction treatment x compliance**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -41.831∗∗ | -44.803∗ | -36.078∗ | -0.063 | -0.129 | -0.040 |
| Treatment (SE) | (15.286) | (19.457) | (16.611) | (0.123) | (0.096) | (0.104) |
| AI Use | -102.666∗∗∗ | -148.783∗∗∗ | -143.619∗∗∗ | -0.903∗∗∗ | -0.560∗∗ | 0.088 |
| AI Use (SE) | (25.210) | (38.186) | (34.256) | (0.202) | (0.189) | (0.214) |
| Treatment x AI Use | 28.252 | -17.611 | 91.493∗∗ | 2.027∗∗∗ | 1.289∗∗∗ | 1.940∗∗∗ |
| Treatment x AI Use (SE) | (29.750) | (43.225) | (38.470) | (0.239) | (0.214) | (0.240) |
| Constant | 312.072∗∗∗ | 364.170∗∗∗ | 325.450∗∗∗ | 3.147∗∗∗ | 2.460∗∗∗ | 2.023∗∗∗ |
| Constant (SE) | (6.966) | (9.026) | (8.097) | (0.056) | (0.045) | (0.050) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.107 | 0.187 | 0.053 | 0.173 | 0.096 | 0.407 |

**Panel Panel C: Unconditional treatment effects excluding non-compliers**

**Panel C: Unconditional treatment effects excluding non-compliers**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -116.245∗∗∗ | -211.197∗∗∗ | -88.204∗∗∗ | 1.061∗∗∗ | 0.601∗∗∗ | 1.989∗∗∗ |
| Treatment (SE) | (10.466) | (13.946) | (12.315) | (0.084) | (0.069) | (0.080) |
| Constant | 312.072∗∗∗ | 364.170∗∗∗ | 325.450∗∗∗ | 3.147∗∗∗ | 2.460∗∗∗ | 2.023∗∗∗ |
| Constant (SE) | (6.862) | (9.023) | (7.843) | (0.055) | (0.045) | (0.051) |
| Observations | 870 | 872 | 853 | 870 | 872 | 853 |
| R2 | 0.124 | 0.209 | 0.057 | 0.155 | 0.080 | 0.418 |

*Notes:* Note: Figure S7 is created based on the models in Panels B. Panel C shows that excluding non-compliers increases effect sizes. ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S20 (p. 70) — ITT estimates for heterogeneous effects analyses

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -85.635∗∗∗ | -144.678∗∗∗ | -55.944∗∗∗ | 0.819∗∗∗ | 0.288∗∗∗ | 1.174∗∗∗ |
| Treatment (SE) | (11.717) | (15.662) | (13.720) | (0.097) | (0.077) | (0.097) |
| GPT frequent | -32.496∗∗ | -25.621 | -15.089 | -0.144 | -0.148 | -0.047 |
| GPT frequent (SE) | (15.980) | (21.360) | (18.712) | (0.132) | (0.104) | (0.132) |
| Treatment x GPT frequent | 1.307 | -25.266 | -16.657 | 0.108 | 0.446∗∗∗ | 0.497∗∗∗ |
| Treatment x GPT frequent (SE) | (21.640) | (28.927) | (25.340) | (0.179) | (0.141) | (0.179) |
| Constant | 311.919∗∗∗ | 361.917∗∗∗ | 320.996∗∗∗ | 3.112∗∗∗ | 2.463∗∗∗ | 2.039∗∗∗ |
| Constant (SE) | (7.771) | (10.388) | (9.100) | (0.064) | (0.051) | (0.064) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.082 | 0.129 | 0.033 | 0.096 | 0.052 | 0.220 |

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -119.137∗∗∗ | -179.803∗∗∗ | -63.848∗ | 0.540∗∗ | 0.347∗ | 0.947∗∗∗ |
| Treatment (SE) | (21.739) | (28.885) | (25.396) | (0.180) | (0.143) | (0.180) |
| Under 50 | -59.251∗∗∗ | -93.997∗∗∗ | -51.780∗ | -0.064 | 0.096 | 0.067 |
| Under 50 (SE) | (17.403) | (23.124) | (20.331) | (0.144) | (0.114) | (0.144) |
| Treatment × Under 50 | 35.910 | 25.498 | -1.975 | 0.381 | 0.110 | 0.514∗ |
| Treatment × Under 50 (SE) | (24.319) | (32.312) | (28.410) | (0.201) | (0.160) | (0.202) |
| Constant | 352.451∗∗∗ | 432.351∗∗∗ | 359.565∗∗∗ | 3.130∗∗∗ | 2.350∗∗∗ | 1.973∗∗∗ |
| Constant (SE) | (15.700) | (20.860) | (18.340) | (0.130) | (0.103) | (0.130) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.086 | 0.143 | 0.042 | 0.099 | 0.046 | 0.222 |

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -93.433∗∗∗ | -166.938∗∗∗ | -77.178∗∗∗ | 0.926∗∗∗ | 0.448∗∗∗ | 1.325∗∗∗ |
| Treatment (SE) | (11.895) | (15.898) | (13.888) | (0.098) | (0.078) | (0.099) |
| Female | 4.576 | -13.900 | -17.172 | 0.247∗ | 0.002 | 0.039 |
| Female (SE) | (14.649) | (19.580) | (17.104) | (0.121) | (0.096) | (0.122) |
| Treatment x Female | 12.741 | 30.833 | 41.309 | -0.270 | -0.053 | 0.069 |
| Treatment x Female (SE) | (20.959) | (28.013) | (24.471) | (0.173) | (0.137) | (0.174) |
| Constant | 302.785∗∗∗ | 360.258∗∗∗ | 322.863∗∗∗ | 3.000∗∗∗ | 2.428∗∗∗ | 2.015∗∗∗ |
| Constant (SE) | (8.242) | (11.017) | (9.624) | (0.068) | (0.054) | (0.068) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.075 | 0.123 | 0.032 | 0.098 | 0.042 | 0.210 |

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -82.562∗∗∗ | -131.173∗∗∗ | -53.678∗ | 0.728∗∗∗ | 0.428∗∗ | 1.321∗∗∗ |
| Treatment (SE) | (21.767) | (28.944) | (25.337) | (0.178) | (0.141) | (0.179) |
| Uni | 4.230 | 3.598 | 6.371 | 0.181 | 0.160 | 0.264 |
| Uni (SE) | (17.066) | (22.692) | (19.864) | (0.140) | (0.111) | (0.140) |
| Treatment x Uni | -7.644 | -33.169 | -13.461 | 0.146 | 0.012 | 0.030 |
| Treatment x Uni (SE) | (24.451) | (32.513) | (28.461) | (0.200) | (0.159) | (0.201) |
| Constant | 301.123∗∗∗ | 353.965∗∗∗ | 313.569∗∗∗ | 2.936∗∗∗ | 2.303∗∗∗ | 1.820∗∗∗ |
| Constant (SE) | (15.210) | (20.225) | (17.704) | (0.125) | (0.099) | (0.125) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.073 | 0.124 | 0.030 | 0.101 | 0.047 | 0.214 |

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -84.341∗∗∗ | -132.305∗∗∗ | -71.796∗∗∗ | 0.851∗∗∗ | 0.389∗∗∗ | 1.420∗∗∗ |
| Treatment (SE) | (17.176) | (22.941) | (20.071) | (0.141) | (0.112) | (0.142) |
| Professional | 11.502 | 10.584 | -10.424 | 0.152 | 0.174 | 0.275∗ |
| Professional (SE) | (14.401) | (19.234) | (16.828) | (0.119) | (0.094) | (0.119) |
| Treatment x Professional | -7.522 | -36.356 | 11.975 | -0.021 | 0.054 | -0.115 |
| Treatment x Professional (SE) | (20.914) | (27.934) | (24.440) | (0.172) | (0.136) | (0.173) |
| Constant | 296.630∗∗∗ | 348.861∗∗∗ | 324.318∗∗∗ | 2.978∗∗∗ | 2.313∗∗∗ | 1.846∗∗∗ |
| Constant (SE) | (11.709) | (15.639) | (13.683) | (0.096) | (0.076) | (0.097) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.075 | 0.123 | 0.029 | 0.097 | 0.050 | 0.214 |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S21 (p. 71) — ITT analyses with weights

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -86.298∗∗∗ | -156.017∗∗∗ | -65.938∗∗∗ | 0.810∗∗∗ | 0.446∗∗∗ | 1.424∗∗∗ |
| Treatment (SE) | (9.925) | (13.113) | (11.491) | (0.082) | (0.064) | (0.082) |
| Constant | 296.744∗∗∗ | 347.756∗∗∗ | 312.276∗∗∗ | 3.068∗∗∗ | 2.414∗∗∗ | 1.988∗∗∗ |
| Constant (SE) | (6.873) | (9.081) | (7.958) | (0.056) | (0.044) | (0.057) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.068 | 0.120 | 0.031 | 0.087 | 0.045 | 0.226 |

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -129.860∗∗∗ | -187.072∗∗∗ | -73.030∗ | 0.494∗ | 0.366∗ | 0.958∗∗∗ |
| Treatment (SE) | (26.407) | (34.775) | (30.604) | (0.218) | (0.171) | (0.218) |
| Under 50 | -68.258∗∗∗ | -97.049∗∗∗ | -55.518∗ | -0.017 | 0.114 | 0.042 |
| Under 50 (SE) | (20.470) | (26.958) | (23.724) | (0.169) | (0.133) | (0.169) |
| Treatment × Under 50 | 49.422 | 33.810 | 6.741 | 0.372 | 0.099 | 0.552∗ |
| Treatment × Under 50 (SE) | (28.476) | (37.501) | (33.003) | (0.235) | (0.184) | (0.235) |
| Constant | 356.261∗∗∗ | 432.377∗∗∗ | 360.684∗∗∗ | 3.082∗∗∗ | 2.315∗∗∗ | 1.951∗∗∗ |
| Constant (SE) | (19.115) | (25.172) | (22.153) | (0.158) | (0.124) | (0.158) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.079 | 0.136 | 0.040 | 0.091 | 0.048 | 0.235 |

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -88.236∗∗∗ | -159.058∗∗∗ | -72.931∗∗∗ | 0.863∗∗∗ | 0.459∗∗∗ | 1.406∗∗∗ |
| Treatment (SE) | (11.621) | (15.365) | (13.460) | (0.096) | (0.075) | (0.096) |
| Female | 12.215 | 2.567 | -5.273 | 0.164 | 0.057 | 0.130 |
| Female (SE) | (15.595) | (20.620) | (18.063) | (0.128) | (0.101) | (0.129) |
| Treatment x Female | 6.441 | 10.875 | 25.519 | -0.198 | -0.050 | 0.059 |
| Treatment x Female (SE) | (22.347) | (29.546) | (25.883) | (0.184) | (0.144) | (0.184) |
| Constant | 293.520∗∗∗ | 347.079∗∗∗ | 313.668∗∗∗ | 3.024∗∗∗ | 2.399∗∗∗ | 1.954∗∗∗ |
| Constant (SE) | (8.011) | (10.592) | (9.279) | (0.066) | (0.052) | (0.066) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.070 | 0.120 | 0.032 | 0.088 | 0.045 | 0.228 |

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -66.839∗∗∗ | -106.135∗∗∗ | -37.459 | 0.683∗∗∗ | 0.518∗∗∗ | 1.503∗∗∗ |
| Treatment (SE) | (19.235) | (25.259) | (22.151) | (0.157) | (0.123) | (0.156) |
| Uni | 15.847 | 25.856 | 27.676 | 0.152 | 0.179 | 0.412∗∗∗ |
| Uni (SE) | (15.243) | (20.017) | (17.554) | (0.124) | (0.097) | (0.124) |
| Treatment x Uni | -25.873 | -68.680∗∗ | -39.357 | 0.174 | -0.090 | -0.117 |
| Treatment x Uni (SE) | (22.569) | (29.637) | (25.990) | (0.184) | (0.144) | (0.183) |
| Constant | 285.749∗∗∗ | 330.370∗∗∗ | 293.855∗∗∗ | 2.961∗∗∗ | 2.289∗∗∗ | 1.698∗∗∗ |
| Constant (SE) | (12.795) | (16.803) | (14.735) | (0.104) | (0.082) | (0.104) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.067 | 0.125 | 0.033 | 0.095 | 0.051 | 0.240 |

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -75.754∗∗∗ | -116.239∗∗∗ | -59.637∗∗ | 0.803∗∗∗ | 0.408∗∗∗ | 1.571∗∗∗ |
| Treatment (SE) | (16.303) | (21.499) | (18.889) | (0.134) | (0.105) | (0.134) |
| Professional | 17.600 | 31.638 | 5.618 | 0.080 | 0.121 | 0.357∗∗ |
| Professional (SE) | (14.048) | (18.525) | (16.276) | (0.116) | (0.090) | (0.115) |
| Treatment x Professional | -17.507 | -63.466∗ | -10.098 | 0.004 | 0.050 | -0.251 |
| Treatment x Professional (SE) | (20.567) | (27.122) | (23.829) | (0.169) | (0.132) | (0.169) |
| Constant | 286.139∗∗∗ | 328.694∗∗∗ | 308.891∗∗∗ | 3.019∗∗∗ | 2.341∗∗∗ | 1.773∗∗∗ |
| Constant (SE) | (10.904) | (14.379) | (12.634) | (0.090) | (0.070) | (0.090) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.069 | 0.125 | 0.031 | 0.087 | 0.049 | 0.233 |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S22 (p. 72) — ITT analysis with controls

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -89.355∗∗∗ | -157.988∗∗∗ | -64.704∗∗∗ | 0.840∗∗∗ | 0.436∗∗∗ | 1.344∗∗∗ |
| Treatment (SE) | (9.892) | (13.135) | (11.510) | (0.081) | (0.064) | (0.081) |
| Under 40 | -26.170∗∗ | -46.369∗∗∗ | -35.266∗∗ | 0.059 | 0.220∗∗∗ | 0.339∗∗∗ |
| Under 40 (SE) | (10.046) | (13.339) | (11.688) | (0.082) | (0.065) | (0.082) |
| Female | 14.727 | 5.795 | 6.450 | 0.102 | -0.040 | 0.026 |
| Female (SE) | (10.694) | (14.201) | (12.443) | (0.088) | (0.069) | (0.087) |
| Degree | -1.079 | -7.533 | 4.211 | 0.207∗ | 0.094 | 0.191 |
| Degree (SE) | (12.749) | (16.929) | (14.834) | (0.105) | (0.082) | (0.104) |
| Professional | 5.207 | -10.983 | -10.539 | 0.110 | 0.204∗∗ | 0.222∗ |
| Professional (SE) | (11.093) | (14.730) | (12.907) | (0.091) | (0.072) | (0.091) |
| Constant | 311.031∗∗∗ | 392.709∗∗∗ | 338.819∗∗∗ | 2.778∗∗∗ | 2.117∗∗∗ | 1.543∗∗∗ |
| Constant (SE) | (14.058) | (18.667) | (16.356) | (0.115) | (0.091) | (0.115) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.080 | 0.133 | 0.038 | 0.103 | 0.063 | 0.230 |

*Notes:* Note: ∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S23 (p. 72) — LATE analysis with weights

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -128.419∗∗∗ | -223.851∗∗∗ | -99.492∗∗∗ | 1.205∗∗∗ | 0.640∗∗∗ | 2.149∗∗∗ |
| Used AI (SE) | (14.497) | (18.284) | (17.228) | (0.123) | (0.092) | (0.113) |
| Constant | 307.323∗∗∗ | 361.309∗∗∗ | 318.341∗∗∗ | 2.968∗∗∗ | 2.376∗∗∗ | 1.857∗∗∗ |
| Constant (SE) | (7.623) | (9.625) | (8.667) | (0.065) | (0.048) | (0.057) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.102 | 0.169 | 0.043 | 0.062 | 0.050 | 0.351 |

**Panel Panel B: First stage**

**Panel B: First stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.672∗∗∗ | 0.697∗∗∗ | 0.663∗∗∗ | 0.672∗∗∗ | 0.697∗∗∗ | 0.663∗∗∗ |
| Treatment (SE) | (0.022) | (0.021) | (0.022) | (0.022) | (0.021) | (0.022) |
| Constant | 0.082∗∗∗ | 0.061∗∗∗ | 0.061∗∗∗ | 0.082∗∗∗ | 0.061∗∗∗ | 0.061∗∗∗ |
| Constant (SE) | (0.015) | (0.015) | (0.015) | (0.015) | (0.015) | (0.015) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.468 | 0.507 | 0.466 | 0.468 | 0.507 | 0.466 |
| F Statistic (df = 1; 1039) | 913.439∗∗∗ | 1,070.277∗∗∗ | 906.232∗∗∗ | 913.439∗∗∗ | 1,070.277∗∗∗ | 906.232∗∗∗ |

*Notes:* Note: Replicating Table S1 using survey weights. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S24 (p. 73) — LATE analysis with controls

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -133.717∗∗∗ | -236.270∗∗∗ | -103.046∗∗∗ | 1.257∗∗∗ | 0.652∗∗∗ | 2.141∗∗∗ |
| Used AI (SE) | (14.679) | (19.151) | (18.236) | (0.122) | (0.095) | (0.117) |
| Female | 9.756 | -5.501 | 1.739 | 0.149 | -0.009 | 0.124 |
| Female (SE) | (10.611) | (13.861) | (12.395) | (0.088) | (0.069) | (0.080) |
| Under 40 | -12.015 | -22.672 | -21.409 | -0.074 | 0.154∗ | 0.052 |
| Under 40 (SE) | (10.059) | (13.117) | (11.849) | (0.084) | (0.065) | (0.076) |
| Uni degree | 3.621 | -2.488 | 9.539 | 0.163 | 0.080 | 0.080 |
| Uni degree (SE) | (12.646) | (16.504) | (14.776) | (0.105) | (0.082) | (0.095) |
| Professional | 9.578 | -0.908 | -8.708 | 0.069 | 0.176∗ | 0.184∗ |
| Professional (SE) | (11.026) | (14.409) | (12.855) | (0.092) | (0.072) | (0.083) |
| Constant | 308.357∗∗∗ | 386.059∗∗∗ | 333.392∗∗∗ | 2.803∗∗∗ | 2.136∗∗∗ | 1.656∗∗∗ |
| Constant (SE) | (13.844) | (18.024) | (15.976) | (0.115) | (0.089) | (0.103) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.095 | 0.176 | 0.048 | 0.092 | 0.074 | 0.362 |

**Panel Panel B: First stage**

**Panel B: First stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.668∗∗∗ | 0.669∗∗∗ | 0.628∗∗∗ | 0.668∗∗∗ | 0.669∗∗∗ | 0.628∗∗∗ |
| Treatment (SE) | (0.022) | (0.022) | (0.022) | (0.022) | (0.022) | (0.022) |
| Female | -0.037 | -0.048∗ | -0.046 | -0.037 | -0.048∗ | -0.046 |
| Female (SE) | (0.024) | (0.024) | (0.024) | (0.024) | (0.024) | (0.024) |
| Under 40 | 0.106∗∗∗ | 0.100∗∗∗ | 0.134∗∗∗ | 0.106∗∗∗ | 0.100∗∗∗ | 0.134∗∗∗ |
| Under 40 (SE) | (0.022) | (0.022) | (0.023) | (0.022) | (0.022) | (0.023) |
| Uni degree | 0.035 | 0.021 | 0.052 | 0.035 | 0.021 | 0.052 |
| Uni degree (SE) | (0.029) | (0.028) | (0.029) | (0.029) | (0.028) | (0.029) |
| Professional | 0.033 | 0.043 | 0.018 | 0.033 | 0.043 | 0.018 |
| Professional (SE) | (0.025) | (0.024) | (0.025) | (0.025) | (0.024) | (0.025) |
| Constant | -0.020 | -0.028 | -0.053 | -0.020 | -0.028 | -0.053 |
| Constant (SE) | (0.031) | (0.031) | (0.032) | (0.031) | (0.031) | (0.032) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.478 | 0.487 | 0.447 | 0.478 | 0.487 | 0.447 |
| F Statistic (df = 5; 1021) | 186.970∗∗∗ | 193.739∗∗∗ | 164.906∗∗∗ | 186.970∗∗∗ | 193.739∗∗∗ | 164.906∗∗∗ |

*Notes:* Note: Analysis in Table S1 with added controls. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Table S25 (p. 74) — LATE interaction with age - under 50/50+

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -233.015∗∗∗ | -307.090∗∗∗ | -131.533∗ | 1.056∗∗ | 0.593∗ | 1.951∗∗∗ |
| Used AI (SE) | (42.518) | (48.326) | (52.137) | (0.356) | (0.242) | (0.338) |
| Under 50 | -56.056∗∗ | -85.870∗∗∗ | -46.604∗ | -0.145 | 0.066 | -0.057 |
| Under 50 (SE) | (18.681) | (23.705) | (21.004) | (0.156) | (0.119) | (0.136) |
| Used AI × Under 50 | 115.879∗ | 84.392 | 33.710 | 0.241 | 0.067 | 0.220 |
| Used AI × Under 50 (SE) | (45.201) | (52.484) | (55.443) | (0.379) | (0.263) |  |
| Constant | 359.441∗∗∗ | 438.492∗∗∗ | 360.880∗∗∗ | 3.098∗∗∗ | 2.338∗∗∗ | 1.954∗∗∗ |
| Constant (SE) | (16.644) | (21.142) | (18.657) | (0.139) | (0.106) | (0.121) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.086 | 0.178 | 0.049 | 0.078 | 0.060 | 0.354 |

**Panel Panel B: First stage**

**Panel B: First stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.511∗∗∗ | 0.586∗∗∗ | 0.485∗∗∗ | 0.511∗∗∗ | 0.586∗∗∗ | 0.485∗∗∗ |
| Treatment (SE) | (0.049) | (0.048) | (0.049) | (0.049) | (0.048) | (0.049) |
| Under 50 | 0.057 | 0.044 | 0.056 | 0.057 | 0.044 | 0.056 |
| Under 50 (SE) | (0.039) | (0.039) | (0.039) | (0.039) | (0.039) | (0.039) |
| Treatment × Under 50 | 0.199∗∗∗ | 0.107∗ | 0.187∗∗∗ | 0.199∗∗∗ | 0.107∗ | 0.187∗∗∗ |
| Treatment × Under 50 (SE) | (0.055) | (0.054) | (0.055) | (0.055) | (0.054) | (0.055) |
| Constant | 0.030 | 0.020 | 0.010 | 0.030 | 0.020 | 0.010 |
| Constant (SE) | (0.035) | (0.035) | (0.036) | (0.035) | (0.035) | (0.036) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.485 | 0.482 | 0.453 | 0.485 | 0.482 | 0.453 |
| F Statistic (df = 3; 1037) | 325.819∗∗∗ | 322.176∗∗∗ | 285.929∗∗∗ | 325.819∗∗∗ | 322.176∗∗∗ | 285.929∗∗∗ |

*Notes:* Note: Replication of Table S4 with the cutoff at 50 years instead of 40 years. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.∗p<0.05; ∗∗p<0.01; ∗∗∗p<0.001.

### Figure 1 (p. 5) — Stylized within-task skill-based effects

The figure shows four different scenarios linking baseline skills and AI use to performance in a given task.

### Figure 2 (p. 5) — Simulated within- and between-task dynamics

This figure illustrates how the within-task effects of AI use that have been found in previous studies (upward compression) are compatible with different between-task dynamics (dispersion and equalization).

### Figure 3 (p. 14) — LATE of AI use in different tasks

The figure shows the local average treatment effects estimated using a 2SLS approach, with 90% and 95% confidence intervals.

| label | value |
|---|---|
| Time spent | -200 |
| Time spent | -100 |
| Time spent | 0 |
| Grade achieved | 0.0 |
| Grade achieved | 0.5 |
| Grade achieved | 1.0 |
| Grade achieved | 1.5 |
| Grade achieved | 2.0 |

Numbers found on the page: 8/8.

### Figure 4 (p. 17) — Frequent users benefit more in ambiguous tasks

The figure shows the LATE of using generative AI by frequency of generative AI use, estimated using a 2SLS approach, with 95% confidence intervals.

| label | value |
|---|---|
| Time spent (Email) | -150 |
| Time spent (Email) | -100 |
| Time spent (Email) | -50 |
| Time spent (Email) | 0 |
| Time spent (Assessment) | -200 |
| Time spent (Assessment) | -100 |
| Time spent (Assessment) | 0 |
| Time spent (Comprehension) | -150 |
| Time spent (Comprehension) | -100 |
| Time spent (Comprehension) | -50 |
| Time spent (Comprehension) | 0 |
| Time spent (Comprehension) | 50 |
| Grade achieved (Email) | 0 |
| Grade achieved (Email) | 1 |
| Grade achieved (Assessment) | -0.5 |
| Grade achieved (Assessment) | 0.0 |
| Grade achieved (Assessment) | 0.5 |
| Grade achieved (Assessment) | 1.0 |
| Grade achieved (Comprehension) | 0 |
| Grade achieved (Comprehension) | 1 |
| Grade achieved (Comprehension) | 2 |

Numbers found on the page: 21/21.

### Figure 5 (p. 18) — The time-performance trade-off

This figure shows the relationship between time spent and performance on a task. The predicted values are obtained by fitting a third degree polynomial of time spent on performance.

| label | value |
|---|---|
| Time spent | 0 |
| Time spent | 250 |
| Time spent | 500 |
| Time spent | 750 |
| Predicted score | 1 |
| Predicted score | 2 |
| Predicted score | 3 |
| Predicted score | 4 |
| Predicted score | 5 |

Numbers found on the page: 9/9.

### Figure 6 (p. 22) — AI use reduces time for completion by similar amounts across socio-demographic groups

The figure shows the LATE of using generative AI on answer quality, by socio-demographic characteristics, with 95% confidence intervals. LATE estimated using a 2SLS approach.

### Figure 7 (p. 23) — AI use improves answer quality by similar amounts across socio-demographic groups

The figure shows the LATE of using generative AI on answer quality, by socio-demographic characteristics, with 95% confidence intervals. LATE estimated using a 2SLS approach.

### Figure S1 (p. 44) — Skill self-assessments



### Figure S2 (p. 45) — English proficiency



### Figure S3 (p. 45) — Familiarity of respondents with the tasks

The figure shows whether respondents perform the task frequently (once a week or more often), sometimes, or never.

### Figure S4 (p. 46) — Density plots of performance by treatment group



### Figure S5 (p. 48) — Power Analysis for Realistic Parameters Given Sample Characteristics



### Figure S6 (p. 48) — Power Analysis for Hypothetical Larger Sample



### Figure S7 (p. 52) — Predicted values by treatment and compliance status

The figure shows predicted values calculated from linear probability models interacting the treatment dummy with a complier dummy, with 90% and 95% confidence intervals (thick and thin lines).

### Figure S8 (p. 55) — Usefulness of AI in relation to task complexity and ambiguity

Schematic depiction of the usefulness of AI in relation to task complexity and ambiguity.

### Numbers stated in the text

- p. 2 ✓ “In the first study of this kind, we recruited a sample of 1,041 working-age UKresidentswithaChatGPTaccountandrandomlyallocatedthemtoatreatmentgroupthatisincentivized” — Sample size and study arms
- p. 8 ✓ “Most remarkable, however, is the gender gap in ChatGPT use, which amounts to 9 percentage points in the US study and 20 percentage points in the Danish study (Humlum and Vestergaard, 2024; Bick, Blandin and Deming, 2024).” — Gender gap in ChatGPT use in other studies
- p. 10 ✓ “For our pre-registered online experiment, we recruited 1,041 respondents who had ChatGPT accounts through the survey company YouGov.” — Sample size
- p. 10 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT and a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” — Sample sizes of study arms
- p. 10 ✓ “The median time to complete the survey was approximately 28 minutes.” — Median time to complete survey
- p. 10 ✓ “In addition, we offered a performance-based reward equal to 50% of the participation reward to the top 10% of respondents in each group.” — Performance-based reward
- p. 12 ✓ “To assess the reliability of this approach, two of the authors coded a random subset of 100 answers based on the same grading scheme.” — Subset of answers for inter-coder reliability
- p. 13 ✓ “Predicted time savings range between 101 and 235 seconds (0.54 to 1.04 standard deviations (SD)), while performance increases amount to between 0.65 to 2.14 points (0.61 to 1.45 SD).” — Predicted time savings and performance increases
- p. 13 ✓ “As Table S11 shows, respondents in the control group achieved the highest average scores in the email task (3.1), with successively lower grades in the assessment task (2.4) and the comprehension task (2.0), validating our assessment of task complexity.” — Average scores in control group
- p. 13 ✓ “However, AI use increased the average score in the — arguably least complicated — email task by 1.26 points (0.92 SD), but boosted scores in the assessment task by only 0.65 points (0.61 SD).” — AI use effect on email and assessment tasks
- p. 13 ✓ “As expected, the return to AI use was greatest in the comprehension task with 2.14 points (1.45 SD).” — AI use effect on comprehension task
- p. 15 ✓ “In the assessment task, the LATE for frequent users is more than double that for infrequent users, reversing the difference observed in the control group.” — LATE for frequent users in assessment task
- p. 15 ✓ “In the comprehension task, the treatment effect is 30 percent larger for frequent users, erasing the performance differential observed in the control group.” — Treatment effect for frequent users in comprehension task
- p. 15 ✓ “In the assessment task, where AI use improved performance by only 0.61 SD, the time saved amounts to a full 1.04 SD.” — Effect on performance and time in assessment task
- p. 15 ✓ “Conversely, in the comprehension task, where answer quality improved by 1.45 SD, completion time was only 0.54 SD shorter.” — Effect on performance and time in comprehension task
- p. 16 ✓ “0.459pointscomparedto1.082pointsintheassessmenttaskand2.000pointscomparedto2.596pointsinthecomprehension task, see Table S2.” — Points comparison in assessment and comprehension tasks
- p. 18 ✓ “Men, respondents under 40, degree holders, and managers and professionals are between 4 and 9 percentage points more likely to report using ChatGPT at least once per week.” — Frequency of ChatGPT use by demographic groups
- p. 20 ✓ “The power analysis indicates that, at the conventional threshold of 80 percent power and a significance level of p < 0.05, we can detect small- to medium-sized interaction effects.” — Power analysis threshold and significance level
- p. 40 ✓ “To ensure the feasibility of the study, YouGov asked 34,211 people between 14th April and 4th May 2023 whether they have a ChatGPT account.” — Feasibility study sample size
- p. 40 ✓ “The study sample is recruited from the 5,350 respondents who stated that they have an account (free or paid).” — Respondents with a ChatGPT account
- p. 40 ✓ “- Yes, and I have a paid account (n=865)” — Number of respondents with a paid account
- p. 40 ✓ “- Yes, and I have a free account (n=4485)” — Number of respondents with a free account
- p. 40 ✓ “- Yes, but I used someone else’s account (n=774)” — Number of respondents using someone else's account
- p. 40 ✓ “- No, I have never used ChatGPT (n=28087)” — Number of respondents who never used ChatGPT
- p. 43 ✓ “To address this concern, we recorded the operating system of the device used to complete the survey, based on which we created a dummy for respondents who used a mobile device (approximately 70% of the sample).” — Percentage of respondents using a mobile device
- p. 43 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group and by up to 7 percentage points in the treatment group.” — AI uptake among mobile device users
- p. 46 ✓ “The Cohen’s d values for the main effects are 0.5, 0.8, and 1.0 for the treatment and 0.1, 0.2, and 0.35 for the moderator.” — Cohen's d values for main effects
- p. 46 ✓ “To calculate Cohen’s d, divide the interaction coefficient by the standard deviation, which is 1.37, 1.05, and 1.47 in the email, assessment, and comprehension tasks, respectively.” — Standard deviations for tasks
- p. 51 ✓ “People generally report high compliance with the instructions: well over 90% in the control group state for each task that they did not use AI, and between two thirds and three quarters of respondents in the treatment group report that they did (see Table S12).” — Compliance rates
- p. 51 ✓ “The low performance of the few non-compliers in the control group (between 30 and 41 individuals) is likely due to a number of inattentive respondents who exerted low effort on the tasks and selected random answers to the self-report question.” — Number of non-compliers in the control group
- p. 52 ✓ “In accordance with the maximum word limit, we randomly selected 40 answers for the email task, 100 answers for the assessment task, and 35 answers for the comprehension task.” — Number of answers selected for AI detection
- p. 52 ✓ “Scores range from 0-100 and estimate the percentage of the document that 24Turnitin is a commercial” — AI detection score range
- p. 52 ✓ “In the control group, over 600 answers to the assessment task and 210 answers to the comprehension task, the algorithm found no evidence of AI use.” — Number of answers with no evidence of AI use

## c. The estimates mapped to the estimands

### e1 — In Email Task, Treatment group versus Control group on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e1_main | main | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI | LATE via 2SLS |  |  |  |  |  |  | 1041 | -134.010*** | -134.01 | regression_coefficient | seconds | 14.548 |  |  | <0.001 |  |  | p. 35 ✓ “Used AI \| -134.010∗∗∗ \| -234.902∗∗∗ \| -101.230∗∗∗ \| 1.262∗∗∗ \| 0.645∗∗∗ \| 2.137∗∗∗ \|” |  |
| e1_robust_itt | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Email Time (1), row Treatment | ITT without controls |  |  |  |  |  |  | 1041 | -89.212*** | -89.212 | regression_coefficient | seconds | 9.79 |  |  | <0.001 |  |  | p. 69 ✓ “Treatment \| -89.212∗∗∗ \| -156.995∗∗∗ \| -63.840∗∗∗ \| 0.840∗∗∗ \| 0.431∗∗∗ \| 1.348∗∗∗ \|” |  |

*Why e1_main is the main estimate:* The authors state they focus on the LATE estimated via 2SLS.

### e2 — In Email Task, Treatment group versus Control group on Grade achieved, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e2_main | main | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI | LATE via 2SLS |  |  |  |  |  |  | 1041 | 1.262*** | 1.262 | regression_coefficient | points | 0.122 |  |  | <0.001 |  |  | p. 35 ✓ “Used AI \| -134.010∗∗∗ \| -234.902∗∗∗ \| -101.230∗∗∗ \| 1.262∗∗∗ \| 0.645∗∗∗ \| 2.137∗∗∗ \|” | p. 13 ✓ “However, AI use increased the average score in the — arguably least complicated — email task by 1.26 points (0.92 SD)” |
| e2_robust_raw | robustness | Table S11, row Email Mean score (SD) | Raw difference in means |  | 3.1 | 1.2 |  | 3.9 | 1.4 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 42 ✓ “3 5 Mean score (SD) 3.1 (1.2) 3.9 (1.4” |  |

*Why e2_main is the main estimate:* Main 2SLS LATE estimate, also quoted directly in the text.

### e3 — In Email Task, Treatment group versus Control group on Time spent, for full sample

*No estimate mapped.*

### e4 — In Email Task, Treatment group versus Control group on Grade achieved, for full sample

*No estimate mapped.*

### e5 — In Email Task, Treatment group versus Control group on Time spent, for full sample

*No estimate mapped.*

### e6 — In Email Task, Treatment group versus Control group on Grade achieved, for full sample

*No estimate mapped.*

### e7 — In Email Task, Treatment group versus Control group on Within-task variation in grades, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e7_main | main | Table 2, row Email | Comparison of coefficient of variation |  | 38.344 |  |  | 36.227 |  |  |  |  | other | percent |  |  | 0.098 |  | 1.120 |  | p. 15 ✓ “Email \| 36.227 \| 38.344 \| 1.120 \| 0.098 \|” |  |

*Why e7_main is the main estimate:* The only estimate for this estimand.

### e8 — In Email Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e8_main | main | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user | LATE via 2SLS interacting treatment with frequent AI use |  |  |  |  |  |  | 1041 | 17.484 | 17.484 | interaction | seconds | 32.306 |  |  |  |  |  | p. 35 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493 \| 0.006 \| 0.623∗∗ \| 0.596∗ \|” |  |

*Why e8_main is the main estimate:* Main table for LATE subgroup interactions.

### e9 — In Email Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e9_main | main | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user | LATE via 2SLS interacting treatment with frequent AI use |  |  |  |  |  |  | 1041 | 0.006 | 0.006 | interaction | points | 0.27 |  |  |  |  |  | p. 35 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493 \| 0.006 \| 0.623∗∗ \| 0.596∗ \|” |  |

*Why e9_main is the main estimate:* Main table for LATE subgroup interactions.

### e10 — In Email Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users

*No estimate mapped.*

### e11 — In Email Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users

*No estimate mapped.*

### e12 — In Email Task, Treatment group versus Control group on Time spent, comparing Female and Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e12_main | main | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female | LATE interaction by sex |  |  |  |  |  |  | 1041 | 23.157 | 23.157 | interaction | seconds | 30.79 |  |  |  |  |  | p. 36 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137 \|” |  |

*Why e12_main is the main estimate:* Main table for subgroup interactions by sex.

### e13 — In Email Task, Treatment group versus Control group on Grade achieved, comparing Female and Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e13_main | main | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female | LATE interaction by sex |  |  |  |  |  |  | 1041 | -0.441 | -0.441 | interaction | points | 0.26 |  |  |  |  |  | p. 36 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137 \|” |  |

*Why e13_main is the main estimate:* Main table for subgroup interactions by sex.

### e14 — In Email Task, Treatment group versus Control group on Time spent, comparing Female and Male

*No estimate mapped.*

### e15 — In Email Task, Treatment group versus Control group on Grade achieved, comparing Female and Male

*No estimate mapped.*

### e16 — In Email Task, Treatment group versus Control group on Time spent, comparing Under 40 and 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e16_main | main | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 | LATE interaction by age |  |  |  |  |  |  | 1041 | 36.034 | 36.034 | interaction | seconds | 29.264 |  |  |  |  |  | p. 37 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229 \|” |  |

*Why e16_main is the main estimate:* Main table for subgroup interactions by age.

### e17 — In Email Task, Treatment group versus Control group on Grade achieved, comparing Under 40 and 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e17_main | main | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 | LATE interaction by age |  |  |  |  |  |  | 1041 | 0.079 | 0.079 | interaction | points | 0.246 |  |  |  |  |  | p. 37 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229 \|” |  |

*Why e17_main is the main estimate:* Main table for subgroup interactions by age.

### e18 — In Email Task, Treatment group versus Control group on Time spent, comparing Degree and No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e18_main | main | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree | LATE interaction by education |  |  |  |  |  |  | 1027 | -11.028 | -11.028 | interaction | seconds | 36.303 |  |  |  |  |  | p. 38 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122 \|” |  |

*Why e18_main is the main estimate:* Main table for subgroup interactions by education.

### e19 — In Email Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e19_main | main | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree | LATE interaction by education |  |  |  |  |  |  | 1027 | 0.215 | 0.215 | interaction | points | 0.303 |  |  |  |  |  | p. 38 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122 \|” |  |

*Why e19_main is the main estimate:* Main table for subgroup interactions by education.

### e20 — In Email Task, Treatment group versus Control group on Time spent, comparing Degree and No degree

*No estimate mapped.*

### e21 — In Email Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree

*No estimate mapped.*

### e22 — In Email Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e22_main | main | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional | LATE interaction by occupation |  |  |  |  |  |  | 1041 | -4.803 | -4.803 | interaction | seconds | 31.667 |  |  |  |  |  | p. 39 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048 \|” |  |

*Why e22_main is the main estimate:* Main table for subgroup interactions by occupation.

### e23 — In Email Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e23_main | main | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional | LATE interaction by occupation |  |  |  |  |  |  | 1041 | -0.095 | -0.095 | interaction | points | 0.266 |  |  |  |  |  | p. 39 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048 \|” |  |

*Why e23_main is the main estimate:* Main table for subgroup interactions by occupation.

### e24 — In Email Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional

*No estimate mapped.*

### e25 — In Email Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional

*No estimate mapped.*

### e26 — In Email Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e26_main | main | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 | LATE interaction by age (<50) |  |  |  |  |  |  | 1041 | 115.879* | 115.879 | interaction | seconds | 45.201 |  |  | <0.05 |  |  | p. 74 ✓ “Used AI × Under 50 \| 115.879∗ \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220 \|” |  |

*Why e26_main is the main estimate:* Alternative age cutoff.

### e27 — In Email Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e27_main | main | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 | LATE interaction by age (<50) |  |  |  |  |  |  | 1041 | 0.241 | 0.241 | interaction | points | 0.379 |  |  |  |  |  | p. 74 ✓ “Used AI × Under 50 \| 115.879∗ \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220 \|” |  |

*Why e27_main is the main estimate:* Alternative age cutoff.

### e28 — In Email Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+

*No estimate mapped.*

### e29 — In Email Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+

*No estimate mapped.*

### e30 — In Email Task, Treatment group versus Control group on Within-task variation in grades, for Professionals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e30_main | main | Table S18, row Professionals Email | Comparison of CV within occupation |  | 36.407 |  |  | 34.072 |  |  |  |  | other | percent |  |  | 0.171 |  | 1.142 |  | p. 68 ✓ “Professionals Email \| 34.072 \| 36.407 \| 1.142 \| 0.171 \| 39.7 \|” |  |

*Why e30_main is the main estimate:* Only estimate for this CV subgroup.

### e31 — In Email Task, Treatment group versus Control group on Within-task variation in grades, for Managers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e31_main | main | Table S18, row Managers Email | Comparison of CV within occupation |  | 37.462 |  |  | 37.391 |  |  |  |  | other | percent |  |  | 0.492 |  | 1.003 |  | p. 68 ✓ “Managers Email \| 37.391 \| 37.462 \| 1.003 \| 0.492 \| 27.7 \|” |  |

*Why e31_main is the main estimate:* Only estimate for this CV subgroup.

### e32 — In Email Task, Treatment group versus Control group on Within-task variation in grades, for Clerical & Service

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e32_main | main | Table S18, row Clerical & Service Email | Comparison of CV within occupation |  | 39.273 |  |  | 31.771 |  |  |  |  | other | percent |  |  | 0.013 |  | 1.528 |  | p. 68 ✓ “Clerical & Service Email \| 31.771 \| 39.273 \| 1.528 \| 0.013 \| 22.6 \|” |  |

*Why e32_main is the main estimate:* Only estimate for this CV subgroup.

### e33 — In Email Task, Treatment group versus Control group on Within-task variation in grades, for Manual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e33_main | main | Table S18, row Manual Email | Comparison of CV within occupation |  | 46.716 |  |  | 60.384 |  |  |  |  | other | percent |  |  | 0.1 |  | 1.671 |  | p. 68 ✓ “Manual Email \| 60.384 \| 46.716 \| 1.671 \| 0.100 \| 6.4 \|” |  |

*Why e33_main is the main estimate:* Only estimate for this CV subgroup.

### e34 — In Email Task, Treatment group versus Control group on Within-task variation in grades, for Other

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e34_main | main | Table S18, row Other Email | Comparison of CV within occupation |  | 46.81 |  |  | 25.59 |  |  |  |  | other | percent |  |  | 0.009 |  | 3.346 |  | p. 68 ✓ “Other Email \| 25.590 \| 46.810 \| 3.346 \| 0.009 \| 3.7 \|” |  |

*Why e34_main is the main estimate:* Only estimate for this CV subgroup.

### e35 — In Assessment Task, Treatment group versus Control group on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e35_main | main | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI | LATE via 2SLS |  |  |  |  |  |  | 1041 | -234.902*** | -234.902 | regression_coefficient | seconds | 18.99 |  |  | <0.001 |  |  | p. 35 ✓ “Used AI \| -134.010∗∗∗ \| -234.902∗∗∗ \| -101.230∗∗∗ \| 1.262∗∗∗ \| 0.645∗∗∗ \| 2.137∗∗∗ \|” |  |
| e35_robust_itt | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Ass. Time (2), row Treatment | ITT without controls |  |  |  |  |  |  | 1041 | -156.995*** | -156.995 | regression_coefficient | seconds | 13.084 |  |  | <0.001 |  |  | p. 69 ✓ “Treatment \| -89.212∗∗∗ \| -156.995∗∗∗ \| -63.840∗∗∗ \| 0.840∗∗∗ \| 0.431∗∗∗ \| 1.348∗∗∗ \|” |  |

*Why e35_main is the main estimate:* The authors state they focus on the LATE estimated via 2SLS.

### e36 — In Assessment Task, Treatment group versus Control group on Grade achieved, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e36_main | main | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI | LATE via 2SLS |  |  |  |  |  |  | 1041 | 0.645*** | 0.645 | regression_coefficient | points | 0.095 |  |  | <0.001 |  |  | p. 35 ✓ “Used AI \| -134.010∗∗∗ \| -234.902∗∗∗ \| -101.230∗∗∗ \| 1.262∗∗∗ \| 0.645∗∗∗ \| 2.137∗∗∗ \|” | p. 13 ✓ “boosted scores in the assessment task by only 0.65 points (0.61 SD)” |
| e36_robust_raw | robustness | Table S11, row Assessment Mean score (SD) | Raw difference in means |  | 2.4 | 0.9 |  | 2.9 | 1.2 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 42 ✓ “Assessment Mean score (SD) \| 2.4 (0.9) \| 2.9 (1.2) \|” |  |

*Why e36_main is the main estimate:* Main 2SLS LATE estimate, directly quoted in text.

### e37 — In Assessment Task, Treatment group versus Control group on Time spent, for full sample

*No estimate mapped.*

### e38 — In Assessment Task, Treatment group versus Control group on Grade achieved, for full sample

*No estimate mapped.*

### e39 — In Assessment Task, Treatment group versus Control group on Time spent, for full sample

*No estimate mapped.*

### e40 — In Assessment Task, Treatment group versus Control group on Grade achieved, for full sample

*No estimate mapped.*

### e41 — In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e41_main | main | Table 2, row Assessment | Comparison of coefficient of variation |  | 35.552 |  |  | 41.525 |  |  |  |  | other | percent |  |  | 0.0 |  | 1.364 |  | p. 15 ✓ “Assessment \| 41.525 \| 35.552 \| 1.364 \| 0.000 \|” |  |

*Why e41_main is the main estimate:* The only estimate for this estimand.

### e42 — In Assessment Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e42_main | main | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user | LATE via 2SLS interacting treatment with frequent AI use |  |  |  |  |  |  | 1041 | -19.931 | -19.931 | interaction | seconds | 42.51 |  |  |  |  |  | p. 35 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493 \| 0.006 \| 0.623∗∗ \| 0.596∗ \|” |  |

*Why e42_main is the main estimate:* Main table for LATE subgroup interactions.

### e43 — In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e43_main | main | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user | LATE via 2SLS interacting treatment with frequent AI use |  |  |  |  |  |  | 1041 | 0.623** | 0.623 | interaction | points | 0.214 |  |  | <0.01 |  |  | p. 35 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493 \| 0.006 \| 0.623∗∗ \| 0.596∗ \|” | p. 15 ✓ “In the assessment task, the LATE for frequent users is more than double that for infrequent users” |

*Why e43_main is the main estimate:* Main table for LATE subgroup interactions.

### e44 — In Assessment Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users

*No estimate mapped.*

### e45 — In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users

*No estimate mapped.*

### e46 — In Assessment Task, Treatment group versus Control group on Time spent, comparing Female and Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e46_main | main | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female | LATE interaction by sex |  |  |  |  |  |  | 1041 | 33.796 | 33.796 | interaction | seconds | 41.507 |  |  |  |  |  | p. 36 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137 \|” |  |

*Why e46_main is the main estimate:* Main table for subgroup interactions by sex.

### e47 — In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Female and Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e47_main | main | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female | LATE interaction by sex |  |  |  |  |  |  | 1041 | -0.045 | -0.045 | interaction | points | 0.208 |  |  |  |  |  | p. 36 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137 \|” |  |

*Why e47_main is the main estimate:* Main table for subgroup interactions by sex.

### e48 — In Assessment Task, Treatment group versus Control group on Time spent, comparing Female and Male

*No estimate mapped.*

### e49 — In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Female and Male

*No estimate mapped.*

### e50 — In Assessment Task, Treatment group versus Control group on Time spent, comparing Under 40 and 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e50_main | main | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 | LATE interaction by age |  |  |  |  |  |  | 1041 | 61.717 | 61.717 | interaction | seconds | 38.146 |  |  |  |  |  | p. 37 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229 \|” |  |

*Why e50_main is the main estimate:* Main table for subgroup interactions by age.

### e51 — In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Under 40 and 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e51_main | main | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 | LATE interaction by age |  |  |  |  |  |  | 1041 | -0.010 | -0.01 | interaction | points | 0.19 |  |  |  |  |  | p. 37 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229 \|” |  |

*Why e51_main is the main estimate:* Main table for subgroup interactions by age.

### e52 — In Assessment Task, Treatment group versus Control group on Time spent, comparing Degree and No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e52_main | main | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree | LATE interaction by education |  |  |  |  |  |  | 1027 | -55.758 | -55.758 | interaction | seconds | 46.408 |  |  |  |  |  | p. 38 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122 \|” |  |

*Why e52_main is the main estimate:* Main table for subgroup interactions by education.

### e53 — In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e53_main | main | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree | LATE interaction by education |  |  |  |  |  |  | 1027 | 0.037 | 0.037 | interaction | points | 0.232 |  |  |  |  |  | p. 38 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122 \|” |  |

*Why e53_main is the main estimate:* Main table for subgroup interactions by education.

### e54 — In Assessment Task, Treatment group versus Control group on Time spent, comparing Degree and No degree

*No estimate mapped.*

### e55 — In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree

*No estimate mapped.*

### e56 — In Assessment Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e56_main | main | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional | LATE interaction by occupation |  |  |  |  |  |  | 1041 | -43.670 | -43.67 | interaction | seconds | 41.413 |  |  |  |  |  | p. 39 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048 \|” |  |

*Why e56_main is the main estimate:* Main table for subgroup interactions by occupation.

### e57 — In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e57_main | main | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional | LATE interaction by occupation |  |  |  |  |  |  | 1041 | 0.050 | 0.05 | interaction | points | 0.206 |  |  |  |  |  | p. 39 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048 \|” |  |

*Why e57_main is the main estimate:* Main table for subgroup interactions by occupation.

### e58 — In Assessment Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional

*No estimate mapped.*

### e59 — In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional

*No estimate mapped.*

### e60 — In Assessment Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e60_main | main | Table S25, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 50 | LATE interaction by age (<50) |  |  |  |  |  |  | 1041 | 84.392 | 84.392 | interaction | seconds | 52.484 |  |  |  |  |  | p. 74 ✓ “Used AI × Under 50 \| 115.879∗ \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220 \|” |  |

*Why e60_main is the main estimate:* Alternative age cutoff.

### e61 — In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e61_main | main | Table S25, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 50 | LATE interaction by age (<50) |  |  |  |  |  |  | 1041 | 0.067 | 0.067 | interaction | points | 0.263 |  |  |  |  |  | p. 74 ✓ “Used AI × Under 50 \| 115.879∗ \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220 \|” |  |

*Why e61_main is the main estimate:* Alternative age cutoff.

### e62 — In Assessment Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+

*No estimate mapped.*

### e63 — In Assessment Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+

*No estimate mapped.*

### e64 — In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for Professionals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e64_main | main | Table S18, row Professionals Assess. | Comparison of CV within occupation |  | 33.423 |  |  | 40.196 |  |  |  |  | other | percent |  |  | 0.004 |  | 1.446 |  | p. 67 ✓ “Professionals Assess. \| 40.196 \| 33.423 \| 1.446 \| 0.004 \| \|” |  |

*Why e64_main is the main estimate:* Only estimate for this CV subgroup.

### e65 — In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for Managers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e65_main | main | Table S18, row Managers Assess. | Comparison of CV within occupation |  | 37.156 |  |  | 40.317 |  |  |  |  | other | percent |  |  | 0.164 |  | 1.177 |  | p. 67 ✓ “Assess. 40.317 37.156 1.177 0.164” |  |

*Why e65_main is the main estimate:* Only estimate for this CV subgroup.

### e66 — In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for Clerical & Service

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e66_main | main | Table S18, row Clerical & Service Assess. | Comparison of CV within occupation |  | 36.275 |  |  | 40.574 |  |  |  |  | other | percent |  |  | 0.113 |  | 1.251 |  | p. 67 ✓ “Clerical & Service Assess. \| 40.574 \| 36.275 \| 1.251 \| 0.113 \| \|” |  |

*Why e66_main is the main estimate:* Only estimate for this CV subgroup.

### e67 — In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for Manual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e67_main | main | Table S18, row Manual Assess. | Comparison of CV within occupation |  | 39.038 |  |  | 56.921 |  |  |  |  | other | percent |  |  | 0.03 |  | 2.126 |  | p. 67 ✓ “Assess.56.921 39.038 2.126 0.030” |  |

*Why e67_main is the main estimate:* Only estimate for this CV subgroup.

### e68 — In Assessment Task, Treatment group versus Control group on Within-task variation in grades, for Other

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e68_main | main | Table S18, row Other Assess. | Comparison of CV within occupation |  | 32.856 |  |  | 31.18 |  |  |  |  | other | percent |  |  | 0.421 |  | 1.110 |  | p. 67 ✓ “Assess. 31.180 32.856 1.110 0.421” |  |

*Why e68_main is the main estimate:* Only estimate for this CV subgroup.

### e69 — In Comprehension Task, Treatment group versus Control group on Time spent, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e69_main | main | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI | LATE via 2SLS |  |  |  |  |  |  | 1041 | -101.230*** | -101.23 | regression_coefficient | seconds | 17.993 |  |  | <0.001 |  |  | p. 35 ✓ “Used AI \| -134.010∗∗∗ \| -234.902∗∗∗ \| -101.230∗∗∗ \| 1.262∗∗∗ \| 0.645∗∗∗ \| 2.137∗∗∗ \|” |  |
| e69_robust_itt | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Comp.Time (3), row Treatment | ITT without controls |  |  |  |  |  |  | 1041 | -63.840*** | -63.84 | regression_coefficient | seconds | 11.439 |  |  | <0.001 |  |  | p. 69 ✓ “Treatment \| -89.212∗∗∗ \| -156.995∗∗∗ \| -63.840∗∗∗ \| 0.840∗∗∗ \| 0.431∗∗∗ \| 1.348∗∗∗ \|” |  |

*Why e69_main is the main estimate:* The authors state they focus on the LATE estimated via 2SLS.

### e70 — In Comprehension Task, Treatment group versus Control group on Grade achieved, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e70_main | main | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI | LATE via 2SLS |  |  |  |  |  |  | 1041 | 2.137*** | 2.137 | regression_coefficient | points | 0.117 |  |  | <0.001 |  |  | p. 35 ✓ “Used AI \| -134.010∗∗∗ \| -234.902∗∗∗ \| -101.230∗∗∗ \| 1.262∗∗∗ \| 0.645∗∗∗ \| 2.137∗∗∗ \|” | p. 13 ✓ “As expected, the return to AI use was greatest in the comprehension task with 2.14 points (1.45 SD).” |
| e70_robust_raw | robustness | Table S11, row Comprehension Mean score (SD) | Raw difference in means |  | 2.0 | 1.0 |  | 3.4 | 1.6 |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 42 ✓ “Comprehension Mean score (SD) \| 2.0 (1.0) \| 3.4 (1.6) \|” |  |

*Why e70_main is the main estimate:* Main 2SLS LATE estimate, directly quoted in text.

### e71 — In Comprehension Task, Treatment group versus Control group on Time spent, for full sample

*No estimate mapped.*

### e72 — In Comprehension Task, Treatment group versus Control group on Grade achieved, for full sample

*No estimate mapped.*

### e73 — In Comprehension Task, Treatment group versus Control group on Time spent, for full sample

*No estimate mapped.*

### e74 — In Comprehension Task, Treatment group versus Control group on Grade achieved, for full sample

*No estimate mapped.*

### e75 — In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e75_main | main | Table 2, row Comprehension | Comparison of coefficient of variation |  | 50.028 |  |  | 46.412 |  |  |  |  | other | percent |  |  | 0.044 |  | 1.162 |  | p. 15 ✓ “Comprehension \| 46.412 \| 50.028 \| 1.162 \| 0.044 \|” |  |

*Why e75_main is the main estimate:* The only estimate for this estimand.

### e76 — In Comprehension Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e76_main | main | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user | LATE via 2SLS interacting treatment with frequent AI use |  |  |  |  |  |  | 1041 | -17.493 | -17.493 | interaction | seconds | 40.234 |  |  |  |  |  | p. 35 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493 \| 0.006 \| 0.623∗∗ \| 0.596∗ \|” |  |

*Why e76_main is the main estimate:* Main table for LATE subgroup interactions.

### e77 — In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e77_main | main | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user | LATE via 2SLS interacting treatment with frequent AI use |  |  |  |  |  |  | 1041 | 0.596* | 0.596 | interaction | points | 0.263 |  |  | <0.05 |  |  | p. 35 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493 \| 0.006 \| 0.623∗∗ \| 0.596∗ \|” |  |

*Why e77_main is the main estimate:* Main table for LATE subgroup interactions.

### e78 — In Comprehension Task, Treatment group versus Control group on Time spent, comparing Frequent and Infrequent AI users

*No estimate mapped.*

### e79 — In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Frequent and Infrequent AI users

*No estimate mapped.*

### e80 — In Comprehension Task, Treatment group versus Control group on Time spent, comparing Female and Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e80_main | main | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female | LATE interaction by sex |  |  |  |  |  |  | 1041 | 64.484 | 64.484 | interaction | seconds | 38.598 |  |  |  |  |  | p. 36 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137 \|” |  |

*Why e80_main is the main estimate:* Main table for subgroup interactions by sex.

### e81 — In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Female and Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e81_main | main | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female | LATE interaction by sex |  |  |  |  |  |  | 1041 | 0.137 | 0.137 | interaction | points | 0.25 |  |  |  |  |  | p. 36 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137 \|” |  |

*Why e81_main is the main estimate:* Main table for subgroup interactions by sex.

### e82 — In Comprehension Task, Treatment group versus Control group on Time spent, comparing Female and Male

*No estimate mapped.*

### e83 — In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Female and Male

*No estimate mapped.*

### e84 — In Comprehension Task, Treatment group versus Control group on Time spent, comparing Under 40 and 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e84_main | main | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 | LATE interaction by age |  |  |  |  |  |  | 1041 | 3.525 | 3.525 | interaction | seconds | 36.502 |  |  |  |  |  | p. 37 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229 \|” |  |

*Why e84_main is the main estimate:* Main table for subgroup interactions by age.

### e85 — In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Under 40 and 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e85_main | main | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 | LATE interaction by age |  |  |  |  |  |  | 1041 | -0.229 | -0.229 | interaction | points | 0.236 |  |  |  |  |  | p. 37 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229 \|” |  |

*Why e85_main is the main estimate:* Main table for subgroup interactions by age.

### e86 — In Comprehension Task, Treatment group versus Control group on Time spent, comparing Degree and No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e86_main | main | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree | LATE interaction by education |  |  |  |  |  |  | 1027 | -14.318 | -14.318 | interaction | seconds | 47.327 |  |  |  |  |  | p. 38 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122 \|” |  |

*Why e86_main is the main estimate:* Main table for subgroup interactions by education.

### e87 — In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e87_main | main | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree | LATE interaction by education |  |  |  |  |  |  | 1027 | -0.122 | -0.122 | interaction | points | 0.305 |  |  |  |  |  | p. 38 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122 \|” |  |

*Why e87_main is the main estimate:* Main table for subgroup interactions by education.

### e88 — In Comprehension Task, Treatment group versus Control group on Time spent, comparing Degree and No degree

*No estimate mapped.*

### e89 — In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Degree and No degree

*No estimate mapped.*

### e90 — In Comprehension Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e90_main | main | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional | LATE interaction by occupation |  |  |  |  |  |  | 1041 | 12.397 | 12.397 | interaction | seconds | 37.703 |  |  |  |  |  | p. 39 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048 \|” |  |

*Why e90_main is the main estimate:* Main table for subgroup interactions by occupation.

### e91 — In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e91_main | main | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional | LATE interaction by occupation |  |  |  |  |  |  | 1041 | -0.048 | -0.048 | interaction | points | 0.243 |  |  |  |  |  | p. 39 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048 \|” |  |

*Why e91_main is the main estimate:* Main table for subgroup interactions by occupation.

### e92 — In Comprehension Task, Treatment group versus Control group on Time spent, comparing Professional and Non-professional

*No estimate mapped.*

### e93 — In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Professional and Non-professional

*No estimate mapped.*

### e94 — In Comprehension Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e94_main | main | Table S25, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 50 | LATE interaction by age (<50) |  |  |  |  |  |  | 1041 | 33.710 | 33.71 | interaction | seconds | 55.443 |  |  |  |  |  | p. 74 ✓ “Used AI × Under 50 \| 115.879∗ \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220 \|” |  |

*Why e94_main is the main estimate:* Alternative age cutoff.

### e95 — In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e95_main | main | Table S25, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 50 | LATE interaction by age (<50) |  |  |  |  |  |  | 1041 | 0.220 | 0.22 | interaction | points |  |  |  |  |  |  | p. 74 ✓ “Used AI × Under 50 \| 115.879∗ \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220 \|” |  |

*Why e95_main is the main estimate:* Alternative age cutoff.

### e96 — In Comprehension Task, Treatment group versus Control group on Time spent, comparing Under 50 and 50+

*No estimate mapped.*

### e97 — In Comprehension Task, Treatment group versus Control group on Grade achieved, comparing Under 50 and 50+

*No estimate mapped.*

### e98 — In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for Professionals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e98_main | main | Table S18, row Professionals Comp. | Comparison of CV within occupation |  | 48.751 |  |  | 44.391 |  |  |  |  | other | percent |  |  | 0.09 |  | 1.206 |  | p. 67 ✓ “Professionals Comp. \| 44.391 \| 48.751 \| 1.206 \| 0.090 \| \|” |  |

*Why e98_main is the main estimate:* Only estimate for this CV subgroup.

### e99 — In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for Managers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e99_main | main | Table S18, row Managers Comp. | Comparison of CV within occupation |  | 51.613 |  |  | 46.79 |  |  |  |  | other | percent |  |  | 0.123 |  | 1.217 |  | p. 67 ✓ “Comp. 46.790 51.613 1.217 0.123” |  |

*Why e99_main is the main estimate:* Only estimate for this CV subgroup.

### e100 — In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for Clerical & Service

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e100_main | main | Table S18, row Clerical & Service Comp. | Comparison of CV within occupation |  | 47.075 |  |  | 44.325 |  |  |  |  | other | percent |  |  | 0.263 |  | 1.128 |  | p. 67 ✓ “Clerical & Service Comp. \| 44.325 \| 47.075 \| 1.128 \| 0.263 \| \|” |  |

*Why e100_main is the main estimate:* Only estimate for this CV subgroup.

### e101 — In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for Manual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e101_main | main | Table S18, row Manual Comp. | Comparison of CV within occupation |  | 44.183 |  |  | 69.474 |  |  |  |  | other | percent |  |  | 0.012 |  | 2.473 |  | p. 67 ✓ “Comp. 69.474 44.183 2.473 0.012” |  |

*Why e101_main is the main estimate:* Only estimate for this CV subgroup.

### e102 — In Comprehension Task, Treatment group versus Control group on Within-task variation in grades, for Other

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e102_main | main | Table S18, row Other Comp. | Comparison of CV within occupation |  | 52.98 |  |  | 44.525 |  |  |  |  | other | percent |  |  | 0.242 |  | 1.416 |  | p. 67 ✓ “Comp. 44.525 52.980 1.416 0.242” |  |

*Why e102_main is the main estimate:* Only estimate for this CV subgroup.

### Estimands without a number

- e3: Merged into e1 as it represents the same task, arm, outcome, and subgroup (different tables report alternative specifications, which are collected under e1).
- e4: Merged into e2 as it represents the same task, arm, outcome, and subgroup.
- e5: Merged into e1 as it represents the same task, arm, outcome, and subgroup.
- e6: Merged into e2 as it represents the same task, arm, outcome, and subgroup.
- e10: Merged into e8 as it represents the same task, arm, outcome, and subgroup.
- e11: Merged into e9 as it represents the same task, arm, outcome, and subgroup.
- e14: Merged into e12 as it represents the same task, arm, outcome, and subgroup.
- e15: Merged into e13 as it represents the same task, arm, outcome, and subgroup.
- e20: Merged into e18 as it represents the same task, arm, outcome, and subgroup.
- e21: Merged into e19 as it represents the same task, arm, outcome, and subgroup.
- e24: Merged into e22 as it represents the same task, arm, outcome, and subgroup.
- e25: Merged into e23 as it represents the same task, arm, outcome, and subgroup.
- e28: Merged into e26 as it represents the same task, arm, outcome, and subgroup.
- e29: Merged into e27 as it represents the same task, arm, outcome, and subgroup.
- e37: Merged into e35 as it represents the same task, arm, outcome, and subgroup.
- e38: Merged into e36 as it represents the same task, arm, outcome, and subgroup.
- e39: Merged into e35 as it represents the same task, arm, outcome, and subgroup.
- e40: Merged into e36 as it represents the same task, arm, outcome, and subgroup.
- e44: Merged into e42 as it represents the same task, arm, outcome, and subgroup.
- e45: Merged into e43 as it represents the same task, arm, outcome, and subgroup.
- e48: Merged into e46 as it represents the same task, arm, outcome, and subgroup.
- e49: Merged into e47 as it represents the same task, arm, outcome, and subgroup.
- e54: Merged into e52 as it represents the same task, arm, outcome, and subgroup.
- e55: Merged into e53 as it represents the same task, arm, outcome, and subgroup.
- e58: Merged into e56 as it represents the same task, arm, outcome, and subgroup.
- e59: Merged into e57 as it represents the same task, arm, outcome, and subgroup.
- e62: Merged into e60 as it represents the same task, arm, outcome, and subgroup.
- e63: Merged into e61 as it represents the same task, arm, outcome, and subgroup.
- e71: Merged into e69 as it represents the same task, arm, outcome, and subgroup.
- e72: Merged into e70 as it represents the same task, arm, outcome, and subgroup.
- e73: Merged into e69 as it represents the same task, arm, outcome, and subgroup.
- e74: Merged into e70 as it represents the same task, arm, outcome, and subgroup.
- e78: Merged into e76 as it represents the same task, arm, outcome, and subgroup.
- e79: Merged into e77 as it represents the same task, arm, outcome, and subgroup.
- e82: Merged into e80 as it represents the same task, arm, outcome, and subgroup.
- e83: Merged into e81 as it represents the same task, arm, outcome, and subgroup.
- e88: Merged into e86 as it represents the same task, arm, outcome, and subgroup.
- e89: Merged into e87 as it represents the same task, arm, outcome, and subgroup.
- e92: Merged into e90 as it represents the same task, arm, outcome, and subgroup.
- e93: Merged into e91 as it represents the same task, arm, outcome, and subgroup.
- e96: Merged into e94 as it represents the same task, arm, outcome, and subgroup.
- e97: Merged into e95 as it represents the same task, arm, outcome, and subgroup.

### Effect estimates in the exhibits that belong to no estimand

- Table S1, Panel B: First stage effect of treatment assignment on self-reported AI use.
- Table S2, Panel B: First stage effect of treatment assignment on self-reported AI use with frequent user interactions.
- Table S3, Panel B: First stage effect of treatment assignment on self-reported AI use with sex interactions.
- Table S4, Panel B: First stage effect of treatment assignment on self-reported AI use with age interactions.
- Table S5, Panel B: First stage effect of treatment assignment on self-reported AI use with education interactions.
- Table S6, Panel B: First stage effect of treatment assignment on self-reported AI use with occupation interactions.
- Table S23, Panel B: First stage effect of treatment assignment on self-reported AI use (using survey weights).
- Table S24, Panel B: First stage effect of treatment assignment on self-reported AI use (with controls).
- Table S25, Panel B: First stage effect of treatment assignment on self-reported AI use with alternative age cutoff interactions.
- Table S13, Entire table: Bayes Factors for interaction effects evaluating model posterior probabilities instead of point treatment effects.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 9 ✓) |
| identification_strategy | "instrumental_variable" (p. 11 ✓) |
| experimental_design | "across_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 9 ✓) |
| period_start_year | 2023 (p. 9 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 9 ✓) |
| period_end_month | 7 |
| sample_size | 1041 (p. 2 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Email Task" |
| task_label | "editing_feedback" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Low complexity task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "UK working-age population with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 537 (p. 9 ✓) |
| arm_description | "Complete the survey without using ChatGPT." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null (p. 9 ✓) |
| ai_role | "none" (p. 9 ✓) |
| is_agentic | null (p. 9 ✓) |
| ai_measure | null (p. 9 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null |
| sample_population | "UK working-age population with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "Incentivized to use ChatGPT." |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Assessment Task" |
| task_label | "evaluation_selection" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Medium complexity task, with high ambiguity." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "UK working-age population with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 537 (p. 9 ✓) |
| arm_description | "Complete the survey without using ChatGPT." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null (p. 9 ✓) |
| ai_role | "none" (p. 9 ✓) |
| is_agentic | null (p. 9 ✓) |
| ai_measure | null (p. 9 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null |
| sample_population | "UK working-age population with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "Incentivized to use ChatGPT." |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Comprehension Task" |
| task_label | "problem_solving_reasoning" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "High complexity task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "UK working-age population with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 537 (p. 9 ✓) |
| arm_description | "Complete the survey without using ChatGPT." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null (p. 9 ✓) |
| ai_role | "none" (p. 9 ✓) |
| is_agentic | null (p. 9 ✓) |
| ai_measure | null (p. 9 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null |
| sample_population | "UK working-age population with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "Incentivized to use ChatGPT." |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 126 result row(s) (60 reference-arm rows, 120 marked main). Quotes found: 295/296.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time spent | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | -134.010*** | 14.548 | <0.001 | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent | full sample |  | robustness |  |  |  |  | -89.212*** | 9.79 | <0.001 | Table S19, panel Panel A: Unconditional treatment effects, col Email Time (1), row Treatment |
| T1 | C |  | Grade achieved | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Grade achieved | full sample |  | main | ✓ |  |  |  | 1.262*** | 0.122 | <0.001 | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Grade achieved | full sample |  | robustness |  |  | 3.9 | 1.4 |  |  |  | Table S11, row Email Mean score (SD) |
| T1 | C |  | Within-task variation in grades | full sample |  | reference | ✓ |  | 38.344 |  |  |  |  | Table 2, row Email |
| T1 | T1 | C | Within-task variation in grades | full sample |  | main | ✓ |  | 36.227 |  |  |  | 0.098 | Table 2, row Email |
| T1 | C |  | Time spent | Frequent vs Infrequent AI users |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | T1 | C | Time spent | Frequent vs Infrequent AI users |  | main | ✓ |  |  |  | 17.484 | 32.306 |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | C |  | Grade achieved | Frequent vs Infrequent AI users |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user |
| T1 | T1 | C | Grade achieved | Frequent vs Infrequent AI users |  | main | ✓ |  |  |  | 0.006 | 0.27 |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user |
| T1 | C |  | Time spent | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | T1 | C | Time spent | Female vs Male |  | main | ✓ |  |  |  | 23.157 | 30.79 |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | C |  | Grade achieved | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female |
| T1 | T1 | C | Grade achieved | Female vs Male |  | main | ✓ |  |  |  | -0.441 | 0.26 |  | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female |
| T1 | C |  | Time spent | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | T1 | C | Time spent | Under 40 vs 40+ |  | main | ✓ |  |  |  | 36.034 | 29.264 |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | C |  | Grade achieved | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 |
| T1 | T1 | C | Grade achieved | Under 40 vs 40+ |  | main | ✓ |  |  |  | 0.079 | 0.246 |  | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 |
| T1 | C |  | Time spent | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | T1 | C | Time spent | Degree vs No degree |  | main | ✓ |  |  |  | -11.028 | 36.303 |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | C |  | Grade achieved | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree |
| T1 | T1 | C | Grade achieved | Degree vs No degree |  | main | ✓ |  |  |  | 0.215 | 0.303 |  | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree |
| T1 | C |  | Time spent | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | T1 | C | Time spent | Professional vs Non-professional |  | main | ✓ |  |  |  | -4.803 | 31.667 |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | C |  | Grade achieved | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional |
| T1 | T1 | C | Grade achieved | Professional vs Non-professional |  | main | ✓ |  |  |  | -0.095 | 0.266 |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional |
| T1 | C |  | Time spent | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 |
| T1 | T1 | C | Time spent | Under 50 vs 50+ |  | main | ✓ |  |  |  | 115.879* | 45.201 | <0.05 | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 |
| T1 | C |  | Grade achieved | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 |
| T1 | T1 | C | Grade achieved | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.241 | 0.379 |  | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 |
| T1 | C |  | Within-task variation in grades | Professionals |  | reference | ✓ |  | 36.407 |  |  |  |  | Table S18, row Professionals Email |
| T1 | T1 | C | Within-task variation in grades | Professionals |  | main | ✓ |  | 34.072 |  |  |  | 0.171 | Table S18, row Professionals Email |
| T1 | C |  | Within-task variation in grades | Managers |  | reference | ✓ |  | 37.462 |  |  |  |  | Table S18, row Managers Email |
| T1 | T1 | C | Within-task variation in grades | Managers |  | main | ✓ |  | 37.391 |  |  |  | 0.492 | Table S18, row Managers Email |
| T1 | C |  | Within-task variation in grades | Clerical & Service |  | reference | ✓ |  | 39.273 |  |  |  |  | Table S18, row Clerical & Service Email |
| T1 | T1 | C | Within-task variation in grades | Clerical & Service |  | main | ✓ |  | 31.771 |  |  |  | 0.013 | Table S18, row Clerical & Service Email |
| T1 | C |  | Within-task variation in grades | Manual |  | reference | ✓ |  | 46.716 |  |  |  |  | Table S18, row Manual Email |
| T1 | T1 | C | Within-task variation in grades | Manual |  | main | ✓ |  | 60.384 |  |  |  | 0.1 | Table S18, row Manual Email |
| T1 | C |  | Within-task variation in grades | Other |  | reference | ✓ |  | 46.81 |  |  |  |  | Table S18, row Other Email |
| T1 | T1 | C | Within-task variation in grades | Other |  | main | ✓ |  | 25.59 |  |  |  | 0.009 | Table S18, row Other Email |
| T2 | C |  | Time spent | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | -234.902*** | 18.99 | <0.001 | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Time spent | full sample |  | robustness |  |  |  |  | -156.995*** | 13.084 | <0.001 | Table S19, panel Panel A: Unconditional treatment effects, col Ass. Time (2), row Treatment |
| T2 | C |  | Grade achieved | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Grade achieved | full sample |  | main | ✓ |  |  |  | 0.645*** | 0.095 | <0.001 | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Grade achieved | full sample |  | robustness |  |  | 2.9 | 1.2 |  |  |  | Table S11, row Assessment Mean score (SD) |
| T2 | C |  | Within-task variation in grades | full sample |  | reference | ✓ |  | 35.552 |  |  |  |  | Table 2, row Assessment |
| T2 | T1 | C | Within-task variation in grades | full sample |  | main | ✓ |  | 41.525 |  |  |  | 0.0 | Table 2, row Assessment |
| T2 | C |  | Time spent | Frequent vs Infrequent AI users |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user |
| T2 | T1 | C | Time spent | Frequent vs Infrequent AI users |  | main | ✓ |  |  |  | -19.931 | 42.51 |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user |
| T2 | C |  | Grade achieved | Frequent vs Infrequent AI users |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user |
| T2 | T1 | C | Grade achieved | Frequent vs Infrequent AI users |  | main | ✓ |  |  |  | 0.623** | 0.214 | <0.01 | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user |
| T2 | C |  | Time spent | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female |
| T2 | T1 | C | Time spent | Female vs Male |  | main | ✓ |  |  |  | 33.796 | 41.507 |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female |
| T2 | C |  | Grade achieved | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female |
| T2 | T1 | C | Grade achieved | Female vs Male |  | main | ✓ |  |  |  | -0.045 | 0.208 |  | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female |
| T2 | C |  | Time spent | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 |
| T2 | T1 | C | Time spent | Under 40 vs 40+ |  | main | ✓ |  |  |  | 61.717 | 38.146 |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 |
| T2 | C |  | Grade achieved | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 |
| T2 | T1 | C | Grade achieved | Under 40 vs 40+ |  | main | ✓ |  |  |  | -0.010 | 0.19 |  | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 |
| T2 | C |  | Time spent | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree |
| T2 | T1 | C | Time spent | Degree vs No degree |  | main | ✓ |  |  |  | -55.758 | 46.408 |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree |
| T2 | C |  | Grade achieved | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree |
| T2 | T1 | C | Grade achieved | Degree vs No degree |  | main | ✓ |  |  |  | 0.037 | 0.232 |  | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree |
| T2 | C |  | Time spent | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional |
| T2 | T1 | C | Time spent | Professional vs Non-professional |  | main | ✓ |  |  |  | -43.670 | 41.413 |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional |
| T2 | C |  | Grade achieved | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional |
| T2 | T1 | C | Grade achieved | Professional vs Non-professional |  | main | ✓ |  |  |  | 0.050 | 0.206 |  | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional |
| T2 | C |  | Time spent | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 50 |
| T2 | T1 | C | Time spent | Under 50 vs 50+ |  | main | ✓ |  |  |  | 84.392 | 52.484 |  | Table S25, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 50 |
| T2 | C |  | Grade achieved | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 50 |
| T2 | T1 | C | Grade achieved | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.067 | 0.263 |  | Table S25, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 50 |
| T2 | C |  | Within-task variation in grades | Professionals |  | reference | ✓ |  | 33.423 |  |  |  |  | Table S18, row Professionals Assess. |
| T2 | T1 | C | Within-task variation in grades | Professionals |  | main | ✓ |  | 40.196 |  |  |  | 0.004 | Table S18, row Professionals Assess. |
| T2 | C |  | Within-task variation in grades | Managers |  | reference | ✓ |  | 37.156 |  |  |  |  | Table S18, row Managers Assess. |
| T2 | T1 | C | Within-task variation in grades | Managers |  | main | ✓ |  | 40.317 |  |  |  | 0.164 | Table S18, row Managers Assess. |
| T2 | C |  | Within-task variation in grades | Clerical & Service |  | reference | ✓ |  | 36.275 |  |  |  |  | Table S18, row Clerical & Service Assess. |
| T2 | T1 | C | Within-task variation in grades | Clerical & Service |  | main | ✓ |  | 40.574 |  |  |  | 0.113 | Table S18, row Clerical & Service Assess. |
| T2 | C |  | Within-task variation in grades | Manual |  | reference | ✓ |  | 39.038 |  |  |  |  | Table S18, row Manual Assess. |
| T2 | T1 | C | Within-task variation in grades | Manual |  | main | ✓ |  | 56.921 |  |  |  | 0.03 | Table S18, row Manual Assess. |
| T2 | C |  | Within-task variation in grades | Other |  | reference | ✓ |  | 32.856 |  |  |  |  | Table S18, row Other Assess. |
| T2 | T1 | C | Within-task variation in grades | Other |  | main | ✓ |  | 31.18 |  |  |  | 0.421 | Table S18, row Other Assess. |
| T3 | C |  | Time spent | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent | full sample |  | main | ✓ |  |  |  | -101.230*** | 17.993 | <0.001 | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent | full sample |  | robustness |  |  |  |  | -63.840*** | 11.439 | <0.001 | Table S19, panel Panel A: Unconditional treatment effects, col Comp.Time (3), row Treatment |
| T3 | C |  | Grade achieved | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Grade achieved | full sample |  | main | ✓ |  |  |  | 2.137*** | 0.117 | <0.001 | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Grade achieved | full sample |  | robustness |  |  | 3.4 | 1.6 |  |  |  | Table S11, row Comprehension Mean score (SD) |
| T3 | C |  | Within-task variation in grades | full sample |  | reference | ✓ |  | 50.028 |  |  |  |  | Table 2, row Comprehension |
| T3 | T1 | C | Within-task variation in grades | full sample |  | main | ✓ |  | 46.412 |  |  |  | 0.044 | Table 2, row Comprehension |
| T3 | C |  | Time spent | Frequent vs Infrequent AI users |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user |
| T3 | T1 | C | Time spent | Frequent vs Infrequent AI users |  | main | ✓ |  |  |  | -17.493 | 40.234 |  | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user |
| T3 | C |  | Grade achieved | Frequent vs Infrequent AI users |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user |
| T3 | T1 | C | Grade achieved | Frequent vs Infrequent AI users |  | main | ✓ |  |  |  | 0.596* | 0.263 | <0.05 | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user |
| T3 | C |  | Time spent | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female |
| T3 | T1 | C | Time spent | Female vs Male |  | main | ✓ |  |  |  | 64.484 | 38.598 |  | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female |
| T3 | C |  | Grade achieved | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female |
| T3 | T1 | C | Grade achieved | Female vs Male |  | main | ✓ |  |  |  | 0.137 | 0.25 |  | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female |
| T3 | C |  | Time spent | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 |
| T3 | T1 | C | Time spent | Under 40 vs 40+ |  | main | ✓ |  |  |  | 3.525 | 36.502 |  | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 |
| T3 | C |  | Grade achieved | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 |
| T3 | T1 | C | Grade achieved | Under 40 vs 40+ |  | main | ✓ |  |  |  | -0.229 | 0.236 |  | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 |
| T3 | C |  | Time spent | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree |
| T3 | T1 | C | Time spent | Degree vs No degree |  | main | ✓ |  |  |  | -14.318 | 47.327 |  | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree |
| T3 | C |  | Grade achieved | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree |
| T3 | T1 | C | Grade achieved | Degree vs No degree |  | main | ✓ |  |  |  | -0.122 | 0.305 |  | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree |
| T3 | C |  | Time spent | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional |
| T3 | T1 | C | Time spent | Professional vs Non-professional |  | main | ✓ |  |  |  | 12.397 | 37.703 |  | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional |
| T3 | C |  | Grade achieved | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional |
| T3 | T1 | C | Grade achieved | Professional vs Non-professional |  | main | ✓ |  |  |  | -0.048 | 0.243 |  | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional |
| T3 | C |  | Time spent | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 50 |
| T3 | T1 | C | Time spent | Under 50 vs 50+ |  | main | ✓ |  |  |  | 33.710 | 55.443 |  | Table S25, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 50 |
| T3 | C |  | Grade achieved | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 50 |
| T3 | T1 | C | Grade achieved | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.220 |  |  | Table S25, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 50 |
| T3 | C |  | Within-task variation in grades | Professionals |  | reference | ✓ |  | 48.751 |  |  |  |  | Table S18, row Professionals Comp. |
| T3 | T1 | C | Within-task variation in grades | Professionals |  | main | ✓ |  | 44.391 |  |  |  | 0.09 | Table S18, row Professionals Comp. |
| T3 | C |  | Within-task variation in grades | Managers |  | reference | ✓ |  | 51.613 |  |  |  |  | Table S18, row Managers Comp. |
| T3 | T1 | C | Within-task variation in grades | Managers |  | main | ✓ |  | 46.79 |  |  |  | 0.123 | Table S18, row Managers Comp. |
| T3 | C |  | Within-task variation in grades | Clerical & Service |  | reference | ✓ |  | 47.075 |  |  |  |  | Table S18, row Clerical & Service Comp. |
| T3 | T1 | C | Within-task variation in grades | Clerical & Service |  | main | ✓ |  | 44.325 |  |  |  | 0.263 | Table S18, row Clerical & Service Comp. |
| T3 | C |  | Within-task variation in grades | Manual |  | reference | ✓ |  | 44.183 |  |  |  |  | Table S18, row Manual Comp. |
| T3 | T1 | C | Within-task variation in grades | Manual |  | main | ✓ |  | 69.474 |  |  |  | 0.012 | Table S18, row Manual Comp. |
| T3 | C |  | Within-task variation in grades | Other |  | reference | ✓ |  | 52.98 |  |  |  |  | Table S18, row Other Comp. |
| T3 | T1 | C | Within-task variation in grades | Other |  | main | ✓ |  | 44.525 |  |  |  | 0.242 | Table S18, row Other Comp. |

### Checks: 2 failing, 145 warnings

- **fail** `tasks[2].resources_context` quote_not_found: quote not found in the PDF text (p. 10): "complex text on the economic history of Ireland. The text and questions are adapted from a publicly available LSAT pract"
- **fail** `tasks[1].results[39].stats:mean` number_not_in_quote: mean = 56.921 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 14.548 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 9.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 32.306 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 30.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.26 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 29.264 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.246 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 36.303 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.303 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 31.667 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.266 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 45.201 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.379 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 18.99 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 13.084 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:se` number_on_page_not_in_quote: se = 0.095 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = 42.51 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:se` number_on_page_not_in_quote: se = 0.214 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:se` number_on_page_not_in_quote: se = 41.507 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:se` number_on_page_not_in_quote: se = 0.208 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:se` number_on_page_not_in_quote: se = 38.146 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:se` number_on_page_not_in_quote: se = 46.408 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].effect:se` number_on_page_not_in_quote: se = 0.232 is on the cited page but not in the quote
- **warn** `tasks[1].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[25].effect:se` number_on_page_not_in_quote: se = 41.413 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:se` number_on_page_not_in_quote: se = 0.206 is on the cited page but not in the quote
- **warn** `tasks[1].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[29].effect:se` number_on_page_not_in_quote: se = 52.484 is on the cited page but not in the quote
- **warn** `tasks[1].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[31].effect:se` number_on_page_not_in_quote: se = 0.263 is on the cited page but not in the quote
- …
