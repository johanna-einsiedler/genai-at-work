# Split extraction, a trial — No Great Equalizer: Experimental Evidence on Productivity Effects of Generative AI Use in the UK Labor Market (ee6810ace4d8)

Four passes run 2026-11-30 20:09 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 374,663 input and 166,427 output tokens, about $2.75. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Email | Improve an email addressing a hypothetical workplace dispute. | Working-age UK residents with a ChatGPT account | p. 10 ✓ “In the first task, participants were presented with an email addressing a hypothetical workplace dispute and were asked to make any improvements they deemed appropriate.” |
| T2 | Assessment | Evaluate the persuasiveness of two texts presenting opposing views on a universal basic income. | Working-age UK residents with a ChatGPT account | p. 10 ✓ “In the second task, respondents evaluated the persuasiveness of two texts of about 500 words, each presenting opposing views on the merits of a universal basic income.” |
| T3 | Comprehension | Answer three short questions about a complex text on the economic history of Ireland. | Working-age UK residents with a ChatGPT account | p. 10 ✓ “In the final task we asked participants to answer three short questions about a complex text on the economic history of Ireland.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_concurrent | Control | Instructed to complete the survey without using ChatGPT. | Working-age UK residents | 537 | p. 9 ✓ “a control group (N = 537) which was instructed to complete the survey without using ChatGPT” | p. 9 ✓ “a control group (N = 537) which was instructed to complete the survey without using ChatGPT” |
| T1 | T1, T2, T3 |  |  | Treatment | Incentivized or encouraged to use ChatGPT. | Working-age UK residents | 504 | p. 9 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT” | p. 9 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| time_spent | Time to complete the task | seconds | down | performance | duration | productivity_time | worker | Recorded by the survey software, top-coded at 900 seconds. | p. 11 ✓ “we recorded the time (in seconds) respondents spent on each of the tasks.” |
| grade_gpt4 | Answer quality (graded by GPT-4) | points | up | performance | rating | productivity_quality | output | Evaluated on a 1-5 scale using GPT-4 and a detailed grading scheme. | p. 11 ✓ “we evaluated their answers on a five-point scale using GPT-4 and a detailed grading scheme” |
| grade_cv | Within-task variation in grades | coefficient of variation | neutral | performance | dispersion | performance_dispersion | worker | Ratio of the standard deviation to the mean. | p. 13 ✓ “we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| ai_use | Self-reported ChatGPT use | share | up | behaviour |  | adoption_usage | worker | Self-reported by respondents. | p. 19 ✓ “we asked respondents after each task to self-report which, if any, online tools they used.” |
| turnitin_ai | Turnitin AI detection score | percentage | up | output |  | adoption_usage | output | Percentage of the document that is AI generated as estimated by Turnitin's detection tool. | p. 52 ✓ “Scores range from 0-100 and estimate the percentage of the document that 24Turnitin is a commercial” |
| grade_human_r1 | Answer quality (graded by human R1) | points | up | performance | rating | productivity_quality | output | Evaluated on a 1-5 scale by a human coder. | p. 11 ✓ “two of the authors coded a random subset of 100 answers based on the same grading scheme.” |
| icc | Inter-coder reliability | ICC | neutral | performance |  | other | output | Agreement between different coders measured by intra-class correlation. | p. 11 ✓ “Average inter-coder agreement between ChatGPT and human coders, as measured by intra-class correlations, was similar to human- human inter-coder agreement” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| T1_time_full | T1 | T1 vs C | time_spent | full sample |  | ai_vs_no_ai |  | Figure 3, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In T1, T versus C on time_spent | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| T1_score_full | T1 | T1 vs C | grade_gpt4 | full sample |  | ai_vs_no_ai |  | Figure 3, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In T1, T versus C on grade_gpt4 | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| T1_cv_full | T1 | T1 vs C | grade_cv | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T versus C on grade_cv | p. 13 ✓ “we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| T2_time_full | T2 | T1 vs C | time_spent | full sample |  | ai_vs_no_ai |  | Figure 3, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In T2, T versus C on time_spent | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| T2_score_full | T2 | T1 vs C | grade_gpt4 | full sample |  | ai_vs_no_ai |  | Figure 3, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In T2, T versus C on grade_gpt4 | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| T2_cv_full | T2 | T1 vs C | grade_cv | full sample |  | ai_vs_no_ai |  | Table 2 | In T2, T versus C on grade_cv | p. 13 ✓ “we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| T3_time_full | T3 | T1 vs C | time_spent | full sample |  | ai_vs_no_ai |  | Figure 3, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In T3, T versus C on time_spent | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| T3_score_full | T3 | T1 vs C | grade_gpt4 | full sample |  | ai_vs_no_ai |  | Figure 3, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In T3, T versus C on grade_gpt4 | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| T3_cv_full | T3 | T1 vs C | grade_cv | full sample |  | ai_vs_no_ai |  | Table 2 | In T3, T versus C on grade_cv | p. 13 ✓ “we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| T1_ai_use_full | T1 | T1 vs C | ai_use | full sample |  | ai_vs_no_ai |  | Table S1, Table S11, Table S12, Table S23, Table S24 | In T1, T versus C on ai_use | p. 19 ✓ “we asked respondents after each task to self-report which, if any, online tools they used.” |
| T2_ai_use_full | T2 | T1 vs C | ai_use | full sample |  | ai_vs_no_ai |  | Table S1, Table S11, Table S12, Table S23, Table S24 | In T2, T versus C on ai_use | p. 19 ✓ “we asked respondents after each task to self-report which, if any, online tools they used.” |
| T3_ai_use_full | T3 | T1 vs C | ai_use | full sample |  | ai_vs_no_ai |  | Table S1, Table S11, Table S12, Table S23, Table S24 | In T3, T versus C on ai_use | p. 19 ✓ “we asked respondents after each task to self-report which, if any, online tools they used.” |
| T1_turnitin_full | T1 | T1 vs C | turnitin_ai | full sample |  | ai_vs_no_ai |  | Table S17 | In T1, T versus C on turnitin_ai | p. 20 ✓ “we uploaded a random selection of responses from the treatment and control groups for each of the tasks into Turnitin and compared AI detection scores” |
| T2_turnitin_full | T2 | T1 vs C | turnitin_ai | full sample |  | ai_vs_no_ai |  | Table S17 | In T2, T versus C on turnitin_ai | p. 20 ✓ “we uploaded a random selection of responses from the treatment and control groups for each of the tasks into Turnitin and compared AI detection scores” |
| T3_turnitin_full | T3 | T1 vs C | turnitin_ai | full sample |  | ai_vs_no_ai |  | Table S17 | In T3, T versus C on turnitin_ai | p. 20 ✓ “we uploaded a random selection of responses from the treatment and control groups for each of the tasks into Turnitin and compared AI detection scores” |
| T1_grade_r1_full | T1 | T1 vs C | grade_human_r1 | full sample |  | ai_vs_no_ai |  | Table S10 | In T1, T versus C on grade_human_r1 | p. 11 ✓ “there was no systematic ChatGPT-human difference in the score difference between the treatment and control group” |
| T2_grade_r1_full | T2 | T1 vs C | grade_human_r1 | full sample |  | ai_vs_no_ai |  | Table S10 | In T2, T versus C on grade_human_r1 | p. 11 ✓ “there was no systematic ChatGPT-human difference in the score difference between the treatment and control group” |
| T3_grade_r1_full | T3 | T1 vs C | grade_human_r1 | full sample |  | ai_vs_no_ai |  | Table S10 | In T3, T versus C on grade_human_r1 | p. 11 ✓ “there was no systematic ChatGPT-human difference in the score difference between the treatment and control group” |
| T1_icc_full | T1 | T1 vs C | icc | full sample |  | ai_vs_no_ai |  | Table S9 | In T1, T versus C on icc | p. 11 ✓ “Average inter-coder agreement between ChatGPT and human coders, as measured by intra-class correlations, was similar to human- human inter-coder agreement” |
| T2_icc_full | T2 | T1 vs C | icc | full sample |  | ai_vs_no_ai |  | Table S9 | In T2, T versus C on icc | p. 11 ✓ “Average inter-coder agreement between ChatGPT and human coders, as measured by intra-class correlations, was similar to human- human inter-coder agreement” |
| T3_icc_full | T3 | T1 vs C | icc | full sample |  | ai_vs_no_ai |  | Table S9 | In T3, T versus C on icc | p. 11 ✓ “Average inter-coder agreement between ChatGPT and human coders, as measured by intra-class correlations, was similar to human- human inter-coder agreement” |
| T1_time_freq_vs_infreq | T1 | T1 vs C | time_spent | Frequent vs Infrequent |  | interaction |  | Table S2, Table S20 | In T1, T versus C on time_spent, for Frequent vs Infrequent | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| T1_score_freq_vs_infreq | T1 | T1 vs C | grade_gpt4 | Frequent vs Infrequent |  | interaction |  | Table S2, Table S20 | In T1, T versus C on grade_gpt4, for Frequent vs Infrequent | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| T2_time_freq_vs_infreq | T2 | T1 vs C | time_spent | Frequent vs Infrequent |  | interaction |  | Table S2, Table S20 | In T2, T versus C on time_spent, for Frequent vs Infrequent | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| T2_score_freq_vs_infreq | T2 | T1 vs C | grade_gpt4 | Frequent vs Infrequent |  | interaction |  | Table S2, Table S20 | In T2, T versus C on grade_gpt4, for Frequent vs Infrequent | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| T3_time_freq_vs_infreq | T3 | T1 vs C | time_spent | Frequent vs Infrequent |  | interaction |  | Table S2, Table S20 | In T3, T versus C on time_spent, for Frequent vs Infrequent | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| T3_score_freq_vs_infreq | T3 | T1 vs C | grade_gpt4 | Frequent vs Infrequent |  | interaction |  | Table S2, Table S20 | In T3, T versus C on grade_gpt4, for Frequent vs Infrequent | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| T1_time_freq | T1 | T1 vs C | time_spent | Frequent |  | ai_vs_no_ai |  | Figure 4 | In T1, T versus C on time_spent, for Frequent | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| T1_score_freq | T1 | T1 vs C | grade_gpt4 | Frequent |  | ai_vs_no_ai |  | Figure 4 | In T1, T versus C on grade_gpt4, for Frequent | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| T1_time_infreq | T1 | T1 vs C | time_spent | Infrequent |  | ai_vs_no_ai |  | Figure 4 | In T1, T versus C on time_spent, for Infrequent | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| T1_score_infreq | T1 | T1 vs C | grade_gpt4 | Infrequent |  | ai_vs_no_ai |  | Figure 4 | In T1, T versus C on grade_gpt4, for Infrequent | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| T1_time_fem_vs_male | T1 | T1 vs C | time_spent | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21, Table S22 | In T1, T versus C on time_spent, for Female vs Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_score_fem_vs_male | T1 | T1 vs C | grade_gpt4 | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21, Table S22, Table S13 | In T1, T versus C on grade_gpt4, for Female vs Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T2_time_fem_vs_male | T2 | T1 vs C | time_spent | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21, Table S22 | In T2, T versus C on time_spent, for Female vs Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T2_score_fem_vs_male | T2 | T1 vs C | grade_gpt4 | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21, Table S22, Table S14 | In T2, T versus C on grade_gpt4, for Female vs Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T3_time_fem_vs_male | T3 | T1 vs C | time_spent | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21, Table S22 | In T3, T versus C on time_spent, for Female vs Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T3_score_fem_vs_male | T3 | T1 vs C | grade_gpt4 | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21, Table S22, Table S15 | In T3, T versus C on grade_gpt4, for Female vs Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_time_female | T1 | T1 vs C | time_spent | Female |  | ai_vs_no_ai |  | Figure 6 | In T1, T versus C on time_spent, for Female | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_score_female | T1 | T1 vs C | grade_gpt4 | Female |  | ai_vs_no_ai |  | Figure 7 | In T1, T versus C on grade_gpt4, for Female | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_time_male | T1 | T1 vs C | time_spent | Male |  | ai_vs_no_ai |  | Figure 6 | In T1, T versus C on time_spent, for Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_score_male | T1 | T1 vs C | grade_gpt4 | Male |  | ai_vs_no_ai |  | Figure 7 | In T1, T versus C on grade_gpt4, for Male | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_time_u40_vs_40p | T1 | T1 vs C | time_spent | Under 40 vs 40+ |  | interaction |  | Table S4, Table S22 | In T1, T versus C on time_spent, for Under 40 vs 40+ | p. 19 ✓ “Next, we investigate potential heterogeneity by age, distinguishing between respondents under 40 and those aged 40 years and older.” |
| T1_score_u40_vs_40p | T1 | T1 vs C | grade_gpt4 | Under 40 vs 40+ |  | interaction |  | Table S4, Table S22, Table S13 | In T1, T versus C on grade_gpt4, for Under 40 vs 40+ | p. 19 ✓ “Next, we investigate potential heterogeneity by age, distinguishing between respondents under 40 and those aged 40 years and older.” |
| T2_time_u40_vs_40p | T2 | T1 vs C | time_spent | Under 40 vs 40+ |  | interaction |  | Table S4, Table S22 | In T2, T versus C on time_spent, for Under 40 vs 40+ | p. 19 ✓ “Next, we investigate potential heterogeneity by age, distinguishing between respondents under 40 and those aged 40 years and older.” |
| T2_score_u40_vs_40p | T2 | T1 vs C | grade_gpt4 | Under 40 vs 40+ |  | interaction |  | Table S4, Table S22, Table S14 | In T2, T versus C on grade_gpt4, for Under 40 vs 40+ | p. 19 ✓ “Next, we investigate potential heterogeneity by age, distinguishing between respondents under 40 and those aged 40 years and older.” |
| T3_time_u40_vs_40p | T3 | T1 vs C | time_spent | Under 40 vs 40+ |  | interaction |  | Table S4, Table S22 | In T3, T versus C on time_spent, for Under 40 vs 40+ | p. 19 ✓ “Next, we investigate potential heterogeneity by age, distinguishing between respondents under 40 and those aged 40 years and older.” |
| T3_score_u40_vs_40p | T3 | T1 vs C | grade_gpt4 | Under 40 vs 40+ |  | interaction |  | Table S4, Table S22, Table S15 | In T3, T versus C on grade_gpt4, for Under 40 vs 40+ | p. 19 ✓ “Next, we investigate potential heterogeneity by age, distinguishing between respondents under 40 and those aged 40 years and older.” |
| T1_time_u40 | T1 | T1 vs C | time_spent | Under 40 |  | ai_vs_no_ai |  | Figure 6 | In T1, T versus C on time_spent, for Under 40 | p. 19 ✓ “Next, we investigate potential heterogeneity by age, distinguishing between respondents under 40 and those aged 40 years and older.” |
| T1_score_u40 | T1 | T1 vs C | grade_gpt4 | Under 40 |  | ai_vs_no_ai |  | Figure 7 | In T1, T versus C on grade_gpt4, for Under 40 | p. 19 ✓ “Next, we investigate potential heterogeneity by age, distinguishing between respondents under 40 and those aged 40 years and older.” |
| T1_time_40p | T1 | T1 vs C | time_spent | 40+ |  | ai_vs_no_ai |  | Figure 6 | In T1, T versus C on time_spent, for 40+ | p. 19 ✓ “Next, we investigate potential heterogeneity by age, distinguishing between respondents under 40 and those aged 40 years and older.” |
| T1_score_40p | T1 | T1 vs C | grade_gpt4 | 40+ |  | ai_vs_no_ai |  | Figure 7 | In T1, T versus C on grade_gpt4, for 40+ | p. 19 ✓ “Next, we investigate potential heterogeneity by age, distinguishing between respondents under 40 and those aged 40 years and older.” |
| T1_time_u50_vs_50p | T1 | T1 vs C | time_spent | Under 50 vs 50+ |  | interaction |  | Table S25, Table S20, Table S21 | In T1, T versus C on time_spent, for Under 50 vs 50+ | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| T1_score_u50_vs_50p | T1 | T1 vs C | grade_gpt4 | Under 50 vs 50+ |  | interaction |  | Table S25, Table S20, Table S21 | In T1, T versus C on grade_gpt4, for Under 50 vs 50+ | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| T1_time_deg_vs_nodeg | T1 | T1 vs C | time_spent | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21, Table S22 | In T1, T versus C on time_spent, for Degree vs No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_score_deg_vs_nodeg | T1 | T1 vs C | grade_gpt4 | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21, Table S22, Table S13 | In T1, T versus C on grade_gpt4, for Degree vs No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T2_time_deg_vs_nodeg | T2 | T1 vs C | time_spent | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21, Table S22 | In T2, T versus C on time_spent, for Degree vs No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T2_score_deg_vs_nodeg | T2 | T1 vs C | grade_gpt4 | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21, Table S22, Table S14 | In T2, T versus C on grade_gpt4, for Degree vs No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T3_time_deg_vs_nodeg | T3 | T1 vs C | time_spent | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21, Table S22 | In T3, T versus C on time_spent, for Degree vs No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T3_score_deg_vs_nodeg | T3 | T1 vs C | grade_gpt4 | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21, Table S22, Table S15 | In T3, T versus C on grade_gpt4, for Degree vs No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_time_degree | T1 | T1 vs C | time_spent | Degree |  | ai_vs_no_ai |  | Figure 6 | In T1, T versus C on time_spent, for Degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_score_degree | T1 | T1 vs C | grade_gpt4 | Degree |  | ai_vs_no_ai |  | Figure 7 | In T1, T versus C on grade_gpt4, for Degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_time_nodegree | T1 | T1 vs C | time_spent | No degree |  | ai_vs_no_ai |  | Figure 6 | In T1, T versus C on time_spent, for No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_score_nodegree | T1 | T1 vs C | grade_gpt4 | No degree |  | ai_vs_no_ai |  | Figure 7 | In T1, T versus C on grade_gpt4, for No degree | p. 19 ✓ “we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| T1_time_prof_vs_nonprof | T1 | T1 vs C | time_spent | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21, Table S22 | In T1, T versus C on time_spent, for Professional vs Non-professional | p. 20 ✓ “while professionals and managers in the control group achieve marginally higher scores in all three tasks” |
| T1_score_prof_vs_nonprof | T1 | T1 vs C | grade_gpt4 | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21, Table S22, Table S13 | In T1, T versus C on grade_gpt4, for Professional vs Non-professional | p. 20 ✓ “while professionals and managers in the control group achieve marginally higher scores in all three tasks” |
| T2_time_prof_vs_nonprof | T2 | T1 vs C | time_spent | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21, Table S22 | In T2, T versus C on time_spent, for Professional vs Non-professional | p. 20 ✓ “while professionals and managers in the control group achieve marginally higher scores in all three tasks” |
| T2_score_prof_vs_nonprof | T2 | T1 vs C | grade_gpt4 | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21, Table S22, Table S14 | In T2, T versus C on grade_gpt4, for Professional vs Non-professional | p. 20 ✓ “while professionals and managers in the control group achieve marginally higher scores in all three tasks” |
| T3_time_prof_vs_nonprof | T3 | T1 vs C | time_spent | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21, Table S22 | In T3, T versus C on time_spent, for Professional vs Non-professional | p. 20 ✓ “while professionals and managers in the control group achieve marginally higher scores in all three tasks” |
| T3_score_prof_vs_nonprof | T3 | T1 vs C | grade_gpt4 | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21, Table S22, Table S15 | In T3, T versus C on grade_gpt4, for Professional vs Non-professional | p. 20 ✓ “while professionals and managers in the control group achieve marginally higher scores in all three tasks” |
| T1_time_prof | T1 | T1 vs C | time_spent | Professional |  | ai_vs_no_ai |  | Figure 6 | In T1, T versus C on time_spent, for Professional | p. 20 ✓ “while professionals and managers in the control group achieve marginally higher scores in all three tasks” |
| T1_score_prof | T1 | T1 vs C | grade_gpt4 | Professional |  | ai_vs_no_ai |  | Figure 7 | In T1, T versus C on grade_gpt4, for Professional | p. 20 ✓ “while professionals and managers in the control group achieve marginally higher scores in all three tasks” |
| T1_time_nonprof | T1 | T1 vs C | time_spent | Non-professional |  | ai_vs_no_ai |  | Figure 6 | In T1, T versus C on time_spent, for Non-professional | p. 20 ✓ “while professionals and managers in the control group achieve marginally higher scores in all three tasks” |
| T1_score_nonprof | T1 | T1 vs C | grade_gpt4 | Non-professional |  | ai_vs_no_ai |  | Figure 7 | In T1, T versus C on grade_gpt4, for Non-professional | p. 20 ✓ “while professionals and managers in the control group achieve marginally higher scores in all three tasks” |
| T1_ai_use_mobile | T1 | T1 vs C | ai_use | Mobile device |  | ai_vs_no_ai |  | Table S12 | In T1, T versus C on ai_use, for Mobile device | p. 10 ✓ “we recorded the operating system of the device used to complete the survey, based on which we created a dummy for respondents who used a mobile device” |
| T1_ai_use_other | T1 | T1 vs C | ai_use | Other device |  | ai_vs_no_ai |  | Table S12 | In T1, T versus C on ai_use, for Other device | p. 10 ✓ “we recorded the operating system of the device used to complete the survey, based on which we created a dummy for respondents who used a mobile device” |
| T1_ai_use_15_35 | T1 | T1 vs C | ai_use | 15 - 35 |  | ai_vs_no_ai |  | Table S16 | In T1, T versus C on ai_use, for 15 - 35 | p. 21 ✓ “Cross-classification of age by treatment group and compliance status.” |
| T1_ai_use_36_50 | T1 | T1 vs C | ai_use | 36 - 50 |  | ai_vs_no_ai |  | Table S16 | In T1, T versus C on ai_use, for 36 - 50 | p. 21 ✓ “Cross-classification of age by treatment group and compliance status.” |
| T1_ai_use_51p | T1 | T1 vs C | ai_use | 51+ |  | ai_vs_no_ai |  | Table S16 | In T1, T versus C on ai_use, for 51+ | p. 21 ✓ “Cross-classification of age by treatment group and compliance status.” |
| T1_time_compliers | T1 | T1 vs C | time_spent | Compliers |  | ai_vs_no_ai |  | Figure S7, Table S19 | In T1, T versus C on time_spent, for Compliers | p. 19 ✓ “The overall increase in performance in the treatment group is entirely driven by the compliers.” |
| T1_score_compliers | T1 | T1 vs C | grade_gpt4 | Compliers |  | ai_vs_no_ai |  | Figure S7, Table S19 | In T1, T versus C on grade_gpt4, for Compliers | p. 19 ✓ “The overall increase in performance in the treatment group is entirely driven by the compliers.” |
| T1_time_noncompliers | T1 | T1 vs C | time_spent | Non-compliers |  | ai_vs_no_ai |  | Figure S7 | In T1, T versus C on time_spent, for Non-compliers | p. 19 ✓ “Non-compliers in the treatment group perform very similar to compliers in the control group” |
| T1_score_noncompliers | T1 | T1 vs C | grade_gpt4 | Non-compliers |  | ai_vs_no_ai |  | Figure S7 | In T1, T versus C on grade_gpt4, for Non-compliers | p. 19 ✓ “Non-compliers in the treatment group perform very similar to compliers in the control group” |
| T1_cv_professionals | T1 | T1 vs C | grade_cv | Professionals |  | ai_vs_no_ai |  | Table S18 | In T1, T versus C on grade_cv, for Professionals | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| T1_cv_managers | T1 | T1 vs C | grade_cv | Managers |  | ai_vs_no_ai |  | Table S18 | In T1, T versus C on grade_cv, for Managers | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| T1_cv_clerical | T1 | T1 vs C | grade_cv | Clerical & Service |  | ai_vs_no_ai |  | Table S18 | In T1, T versus C on grade_cv, for Clerical & Service | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| T1_cv_manual | T1 | T1 vs C | grade_cv | Manual |  | ai_vs_no_ai |  | Table S18 | In T1, T versus C on grade_cv, for Manual | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| T1_cv_other | T1 | T1 vs C | grade_cv | Other |  | ai_vs_no_ai |  | Table S18 | In T1, T versus C on grade_cv, for Other | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |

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

### Table S1 (p. 34) — Model results for Figure 3

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -134.010*** | -234.902*** | -101.230*** | 1.262*** | 0.645*** | 2.137*** |
| Used AI (SE) | (14.548) | (18.990) | (17.993) | (0.122) | (0.095) | (0.117) |
| Constant | 314.465*** | 368.981*** | 323.082*** | 2.982*** | 2.392*** | 1.909*** |
| Constant (SE) | (7.554) | (9.599) | (8.625) | (0.063) | (0.048) | (0.056) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.094 | 0.174 | 0.045 | 0.081 | 0.060 | 0.354 |

**Panel Panel B: First stage**

**Panel B: First stage**
|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Treatment | 0.666*** | 0.668*** | 0.631*** | 0.666*** | 0.668*** | 0.631*** |
| Treatment (SE) | (0.022) | (0.022) | (0.023) | (0.022) | (0.022) | (0.023) |
| Constant | 0.076*** | 0.056*** | 0.056*** | 0.076*** | 0.056*** | 0.056*** |
| Constant (SE) | (0.016) | (0.015) | (0.016) | (0.016) | (0.015) | (0.016) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.462 | 0.474 | 0.430 | 0.462 | 0.474 | 0.430 |
| F Statistic (df = 1; 1039) | 891.139*** | 935.435*** | 785.369*** | 891.139*** | 935.435*** | 785.369*** |

*Notes:* Note: Full results for Figure 3. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.*p<0.05; **p<0.01; ***p<0.001.

### Table S2 (p. 34) — Model results for Figure 4

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -139.413*** | -230.298*** | -95.276*** | 1.334*** | 0.459*** | 2.000*** |
| Used AI (SE) | (18.965) | (24.290) | (23.208) | (0.158) | (0.122) | (0.152) |
| Frequent AI user | -10.035 | 18.297 | 5.948 | -0.397* | -0.346** | -0.533*** |
| Frequent AI user (SE) | (20.373) | (25.797) | (23.495) | (0.170) | (0.130) | (0.153) |
| Used AI × Frequent AI user | 17.484 | -19.931 | -17.493 | 0.006 | 0.623** | 0.596* |
| Used AI × Frequent AI user (SE) | (32.306) | (42.510) | (40.234) | (0.270) | (0.214) | (0.263) |
| Constant | 316.339*** | 365.287*** | 322.157*** | 3.070*** | 2.457*** | 2.015*** |
| Constant (SE) | (8.137) | (10.360) | (9.228) | (0.068) | (0.052) | (0.060) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.092 | 0.173 | 0.046 | 0.090 | 0.048 | 0.344 |

**Panel Panel B: First stage**

**Panel B: First stage**
|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Treatment | 0.614*** | 0.628*** | 0.587*** | 0.614*** | 0.628*** | 0.587*** |
| Treatment (SE) | (0.026) | (0.025) | (0.026) | (0.026) | (0.025) | (0.026) |
| Frequent AI user | 0.189*** | 0.174*** | 0.185*** | 0.189*** | 0.174*** | 0.185*** |
| Frequent AI user (SE) | (0.035) | (0.035) | (0.035) | (0.035) | (0.035) | (0.035) |
| Treatment × Frequent AI user | 0.077 | 0.051 | 0.057 | 0.077 | 0.051 | 0.057 |
| Treatment × Frequent AI user (SE) | (0.047) | (0.047) | (0.048) | (0.047) | (0.047) | (0.048) |
| Constant | 0.032 | 0.015 | 0.012 | 0.032 | 0.015 | 0.012 |
| Constant (SE) | (0.017) | (0.017) | (0.017) | (0.017) | (0.017) | (0.017) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.509 | 0.510 | 0.472 | 0.509 | 0.510 | 0.472 |
| F Statistic (df = 3; 1037) | 357.680*** | 359.590*** | 309.546*** | 357.680*** | 359.590*** | 309.546*** |

*Notes:* Note: Full results for Figure 4. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.*p<0.05; **p<0.01; ***p<0.001.

### Table S3 (p. 35) — Model results for Figure 6/7 - Panel A: Sex

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -141.754*** | -245.248*** | -121.829*** | 1.405*** | 0.659*** | 2.091*** |
| Used AI (SE) | (17.851) | (22.665) | (21.717) | (0.151) | (0.113) | (0.141) |
| Female | -1.505 | -20.563 | -22.446 | 0.319* | 0.018 | 0.079 |
| Female (SE) | (15.940) | (20.438) | (18.289) | (0.134) | (0.102) | (0.119) |
| Used AI × Female | 23.157 | 33.796 | 64.484 | -0.441 | -0.045 | 0.137 |
| Used AI × Female (SE) | (30.790) | (41.507) | (38.598) | (0.260) | (0.208) | (0.250) |
| Constant | 315.145*** | 375.628*** | 330.498*** | 2.877*** | 2.387*** | 1.884*** |
| Constant (SE) | (9.300) | (11.720) | (10.522) | (0.078) | (0.059) | (0.068) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.095 | 0.174 | 0.050 | 0.075 | 0.059 | 0.356 |

**Panel Panel B: First stage**

**Panel B: First stage**
|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Treatment | 0.659*** | 0.681*** | 0.633*** | 0.659*** | 0.681*** | 0.633*** |
| Treatment (SE) | (0.027) | (0.027) | (0.027) | (0.027) | (0.027) | (0.027) |
| Female | -0.034 | -0.021 | -0.021 | -0.034 | -0.021 | -0.021 |
| Female (SE) | (0.033) | (0.033) | (0.034) | (0.033) | (0.033) | (0.034) |
| Treatment × Female | 0.021 | -0.037 | -0.008 | 0.021 | -0.037 | -0.008 |
| Treatment × Female (SE) | (0.048) | (0.047) | (0.048) | (0.048) | (0.047) | (0.048) |
| Constant | 0.087*** | 0.063*** | 0.063*** | 0.087*** | 0.063*** | 0.063*** |
| Constant (SE) | (0.019) | (0.018) | (0.019) | (0.019) | (0.018) | (0.019) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.462 | 0.476 | 0.431 | 0.462 | 0.476 | 0.431 |
| F Statistic (df = 3; 1037) | 297.216*** | 313.427*** | 261.953*** | 297.216*** | 313.427*** | 261.953*** |

*Notes:* Note: Full results for Figure 6/7 - Panel A: Sex. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.*p<0.05; **p<0.01; ***p<0.001.

### Table S4 (p. 36) — Model results for Figure 6/7 - Panel B: Age

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -153.773*** | -268.751*** | -103.761*** | 1.218*** | 0.653*** | 2.267*** |
| Used AI (SE) | (21.911) | (28.516) | (28.341) | (0.184) | (0.142) | (0.184) |
| Under 40 | -25.488 | -44.801* | -21.706 | -0.104 | 0.138 | 0.129 |
| Under 40 (SE) | (15.066) | (19.134) | (17.125) | (0.127) | (0.096) | (0.111) |
| Used AI × Under 40 | 36.034 | 61.717 | 3.525 | 0.079 | -0.010 | -0.229 |
| Used AI × Under 40 (SE) | (29.264) | (38.146) | (36.502) | (0.246) | (0.190) | (0.236) |
| Constant | 327.306*** | 391.692*** | 334.533*** | 3.036*** | 2.319*** | 1.844*** |
| Constant (SE) | (10.396) | (13.272) | (11.814) | (0.087) | (0.066) | (0.077) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.093 | 0.175 | 0.048 | 0.080 | 0.064 | 0.356 |

**Panel Panel B: First stage**

**Panel B: First stage**
|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Treatment | 0.639*** | 0.643*** | 0.578*** | 0.639*** | 0.643*** | 0.578*** |
| Treatment (SE) | (0.032) | (0.031) | (0.032) | (0.032) | (0.031) | (0.032) |
| Under 40 | 0.077* | 0.068* | 0.076* | 0.077* | 0.068* | 0.076* |
| Under 40 (SE) | (0.031) | (0.030) | (0.031) | (0.031) | (0.030) | (0.031) |
| Treatment × Under 40 | 0.054 | 0.052 | 0.106* | 0.054 | 0.052 | 0.106* |
| Treatment × Under 40 (SE) | (0.044) | (0.043) | (0.044) | (0.044) | (0.043) | (0.044) |
| Constant | 0.036 | 0.020 | 0.016 | 0.036 | 0.020 | 0.016 |
| Constant (SE) | (0.022) | (0.022) | (0.022) | (0.022) | (0.022) | (0.022) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.474 | 0.484 | 0.451 | 0.474 | 0.484 | 0.451 |
| F Statistic (df = 3; 1037) | 310.992*** | 323.915*** | 283.954*** | 310.992*** | 323.915*** | 283.954*** |

*Notes:* Note: Full results for Figures 6/7 - Panel B: Age. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.*p<0.05; **p<0.01; ***p<0.001.

### Table S5 (p. 37) — Model results for Figure 6/7 - Panel C: Education

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -124.111*** | -191.893*** | -91.311* | 1.094*** | 0.626** | 2.248*** |
| Used AI (SE) | (32.341) | (41.054) | (42.779) | (0.270) | (0.205) | (0.275) |
| Degree | 10.911 | 15.960 | 10.632 | 0.112 | 0.129 | 0.189 |
| Degree (SE) | (18.091) | (22.945) | (20.901) | (0.151) | (0.115) | (0.134) |
| Used AI × Degree | -11.028 | -55.758 | -14.318 | 0.215 | 0.037 | -0.122 |
| Used AI × Degree (SE) | (36.303) | (46.408) | (47.327) | (0.303) | (0.232) | (0.305) |
| Constant | 305.677*** | 357.486*** | 316.082*** | 2.896*** | 2.291*** | 1.758*** |
| Constant (SE) | (15.885) | (20.143) | (18.414) | (0.133) | (0.101) | (0.118) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.094 | 0.176 | 0.044 | 0.085 | 0.063 | 0.358 |

**Panel Panel B: First stage**

**Panel B: First stage**
|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Treatment | 0.665*** | 0.684*** | 0.588*** | 0.665*** | 0.684*** | 0.588*** |
| Treatment (SE) | (0.049) | (0.048) | (0.050) | (0.049) | (0.048) | (0.050) |
| Degree | 0.046 | 0.046 | 0.037 | 0.046 | 0.046 | 0.037 |
| Degree (SE) | (0.038) | (0.038) | (0.039) | (0.038) | (0.038) | (0.039) |
| Treatment × Degree | 0.002 | -0.020 | 0.048 | 0.002 | -0.020 | 0.048 |
| Treatment × Degree (SE) | (0.055) | (0.054) | (0.056) | (0.055) | (0.054) | (0.056) |
| Constant | 0.037 | 0.018 | 0.028 | 0.037 | 0.018 | 0.028 |
| Constant (SE) | (0.034) | (0.034) | (0.035) | (0.034) | (0.034) | (0.035) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.466 | 0.475 | 0.427 | 0.466 | 0.475 | 0.427 |
| F Statistic (df = 3; 1023) | 297.292*** | 307.926*** | 254.539*** | 297.292*** | 307.926*** | 254.539*** |

*Notes:* Note: Full results for Figures 6/7 - Panel C: Education. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.*p<0.05; **p<0.01; ***p<0.001.

### Table S6 (p. 38) — Model results for Figure 6/7 - Panel D: Occupation

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -131.182*** | -205.098*** | -109.294*** | 1.324*** | 0.604*** | 2.161*** |
| Used AI (SE) | (26.415) | (34.547) | (30.318) | (0.222) | (0.172) | (0.196) |
| Professional | 13.961 | 18.813 | -7.477 | 0.138 | 0.155 | 0.203 |
| Professional (SE) | (15.872) | (20.080) | (17.925) | (0.133) | (0.100) | (0.116) |
| Used AI × Professional | -4.803 | -43.670 | 12.397 | -0.095 | 0.050 | -0.048 |
| Used AI × Professional (SE) | (31.667) | (41.413) | (37.703) | (0.266) | (0.206) | (0.243) |
| Constant | 305.279*** | 356.749*** | 327.921*** | 2.891*** | 2.290*** | 1.775*** |
| Constant (SE) | (12.828) | (16.127) | (14.277) | (0.108) | (0.080) | (0.092) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.095 | 0.173 | 0.044 | 0.083 | 0.065 | 0.358 |

**Panel Panel B: First stage**

**Panel B: First stage**
|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Treatment | 0.643*** | 0.645*** | 0.657*** | 0.643*** | 0.645*** | 0.657*** |
| Treatment (SE) | (0.039) | (0.038) | (0.039) | (0.039) | (0.038) | (0.039) |
| Professional | 0.016 | 0.026 | 0.035 | 0.016 | 0.026 | 0.035 |
| Professional (SE) | (0.033) | (0.032) | (0.033) | (0.033) | (0.032) | (0.033) |
| Treatment × Professional | 0.033 | 0.033 | -0.040 | 0.033 | 0.033 | -0.040 |
| Treatment × Professional (SE) | (0.048) | (0.047) | (0.048) | (0.048) | (0.047) | (0.048) |
| Constant | 0.066* | 0.038 | 0.033 | 0.066* | 0.038 | 0.033 |
| Constant (SE) | (0.027) | (0.026) | (0.027) | (0.027) | (0.026) | (0.027) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.463 | 0.476 | 0.431 | 0.463 | 0.476 | 0.431 |
| F Statistic (df = 3; 1037) | 297.833*** | 313.582*** | 261.939*** | 297.833*** | 313.582*** | 261.939*** |

*Notes:* Note: Full results for Figures 6/7 - Panel D: Occupation. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.*p<0.05; **p<0.01; ***p<0.001.

### Table S7 (p. 39) — Sample characteristics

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

### Table S8 (p. 40) — Balance Tests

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

### Table S9 (p. 40) — Inter-coder reliability between ChatGPT and human coders

Cells found on the page: 54/54 (table_cells).

| Task | O | T | C | O | T | C | O | T | C |
|---|---|---|---|---|---|---|---|---|---|
| Email | 0.702 | 0.764 | 0.545 | 0.662 | 0.750 | 0.488 | 0.851 | 0.817 | 0.837 |
| Email (SE) | (5.72) | (7.47) | (3.39) | (4.92) | (6.69) | (2.91) | (12.4) | (9.93) | (11.2) |
| Assessment | 0.720 | 0.670 | 0.784 | 0.770 | 0.741 | 0.788 | 0.905 | 0.893 | 0.924 |
| Assessment (SE) | (6.15) | (5.07) | (8.25) | (7.69) | (6.72) | (8.42) | (20.1) | (17.6) | (25.2) |
| Comprehension | 0.940 | 0.958 | 0.883 | 0.888 | 0.835 | 0.878 | 0.874 | 0.846 | 0.849 |
| Comprehension (SE) | (32.3) | (46.2) | (16.1) | (16.9) | (11.1) | (15.4) | (14.9) | (12.0) | (12.3) |

*Notes:* Note: Intra-class correlations (F-statistics in parentheses) calculated based on a random sample of 100 responses that were also graded by two of the authors (R1 & R2).O: overall sample (N= 100); T: treatment group (N= 51); C: control group (N= 49).

### Table S10 (p. 40) — Comparison of means in the inter-coder subsample

Cells found on the page: 51/51 (table_cells).

| Grader | C | T | ∆ | C | T | ∆ | C | T | ∆ |
|---|---|---|---|---|---|---|---|---|---|
| GPT-4 | 3.3 | 4.1 | 0.8 | 2.4 | 2.9 | 0.5 | 2.1 | 3.5 | 1.4 |
| GPT-4 (SE) | (1.3) | (1.3) | (1.0) | (1.3) | (1.1) | (1.4) |  |  |  |
| R1 | 3.1 | 4.0 | 0.9 | 2.8 | 3.1 | 0.3 | 2.4 | 3.5 | 1.1 |
| R1 (SE) | (1.0) | (1.2) | (1.2) | (1.4) | (1.2) | (1.5) |  |  |  |
| R2 | 3.4 | 4.3 | 0.9 | 2.7 | 3.3 | 0.6 | 2.3 | 3.8 | 1.5 |
| R2 (SE) | (1.2) | (1.1) | (1.1) | (1.3) | (1.1) | (1.3) |  |  |  |

*Notes:* Note: Means (standard deviations in parentheses) calculated based on a random sample of 100 responses that were also graded by two of the authors (R1 & R2). C: control group (N= 49); T: treatment group (N = 51); ∆: mean difference between control and treatment group.

### Table S11 (p. 42) — Performance on the tasks by treatment

Cells found on the page: 18/18 (table_cells).

| Task | Variable | Control | Treatment |
|---|---|---|---|
| Email | Median score | 3 | 5 |
| Email | Mean score (SD) | 3.1 (1.2) | 3.9 (1.4) |
| Email | Median time | 263.2 | 182.4 |
| Assessment | Median score | 2 | 3 |
| Assessment | Mean score (SD) | 2.4 (0.9) | 2.9 (1.2) |
| Assessment | Median time | 287.3 | 132.4 |
| Comprehension | Median score | 1.7 | 3.7 |
| Comprehension | Mean score (SD) | 2.0 (1.0) | 3.4 (1.6) |
| Comprehension | Median time | 272.3 | 212.6 |

### Table S12 (p. 42) — Compliance by treatment group and device type

Cells found on the page: 36/36 (table_cells).

| Task | Mobile device | Other device | Mobile device | Other device |
|---|---|---|---|---|
| Email |  |  |  |  |
| AI: No | 367 (95%) | 129 (85%) | 88 (25%) | 42 (27%) |
| AI: Yes | 19 (5%) | 22 (15%) | 258 (75%) | 116 (73%) |
| Mean score (SD) | 3.1 (1.2) | 3.1 (1.2) | 3.9 (1.4) | 3.9 (1.4) |
| Assessment |  |  |  |  |
| AI: No | 375 (97%) | 132 (87%) | 103 (30%) | 36 (23%) |
| AI: Yes | 11 (3%) | 19 (13%) | 243 (70%) | 122 (77%) |
| Mean score (SD) | 2.4 (0.9) | 2.4 (0.8) | 2.8 (1.2) | 2.9 (1.2) |
| Comprehension |  |  |  |  |
| AI: No | 377 (98%) | 130 (86%) | 115 (33%) | 43 (27%) |
| AI: Yes | 9 (2%) | 21 (14%) | 231 (67%) | 115 (73%) |
| Mean score (SD) | 1.9 (1.0) | 2.3 (1.1) | 3.3 (1.6) | 3.6 (1.5) |

*Notes:* Note: Cross-classification of treatment group by type of device used. The share of mobile device users is slightly higher in the control group, as is compliance with the instructions. Within-treatment group performance is not affected by type of device used, except in the comprehension task.

### Table S13 (p. 49) — Bayes Factors for Interaction Effects (Performance in Email Task)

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

### Table S14 (p. 49) — Bayes Factors for Interaction Effects (Performance in Assessment Task)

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

### Table S15 (p. 50) — Bayes Factors for Interaction Effects (Performance in Comprehension Task)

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

### Table S16 (p. 53) — Compliance by treatment group and age

Cells found on the page: 45/45 (table_cells).

| Task | Age | Complier | Non-complier | Complier | Non-complier |
|---|---|---|---|---|---|
| Email |  |  |  |  |  |
|  | 15 - 35 | 186 (88%) | 26 (12%) | 159 (84%) | 31 (16%) |
|  | 36 - 50 | 219 (95%) | 12 (5%) | 163 (75%) | 53 (25%) |
|  | 51+ | 91 (97%) | 3 (3%) | 52 (53%) | 46 (47%) |
| Assessment |  |  |  |  |  |
|  | 15 - 35 | 194 (92%) | 18 (8%) | 153 (81%) | 37 (19%) |
|  | 36 - 50 | 221 (96%) | 10 (4%) | 154 (71%) | 62 (29%) |
|  | 51+ | 92 (98%) | 2 (2%) | 58 (59%) | 40 (41%) |
| Comprehension |  |  |  |  |  |
|  | 15 - 35 | 194 (92%) | 18 (8%) | 153 (81%) | 37 (19%) |
|  | 36 - 50 | 220 (95%) | 11 (5%) | 144 (67%) | 72 (33%) |
|  | 51+ | 93 (99%) | 1 (1%) | 49 (50%) | 49 (50%) |

*Notes:* Note: Cross-classification of age by treatment group and compliance status. Compliance increases with age in the control group and decreases with age in the treatment group.

### Table S17 (p. 53) — Comparison of Turnitin AI detection scores by treatment

Cells found on the page: 48/48 (table_cells).

| Sample | Treat. | Control | Treat. | Control | Treat. | Control |
|---|---|---|---|---|---|---|
| Sample 1 | 97 | 94 | 37 | 0 | 13 | 0 |
| Sample 2 | 99 | 83 | 37 | 0 | 19 | 0 |
| Sample 3 | 98 | 88 | 8 | 0 | 4 | 0 |
| Sample 4 | 95 | 90 | 24 | 0 | 18 | 0 |
| Sample 5 | 98 | 84 | 21 | 0 | 14 | 0 |
| Sample 6 | 100 | 81 | 24 | 0 | 13 | 0 |
| Mean | 97.8 | 86.7 | 25.2 | 0.0 | 13.5 | 0.0 |

### Table S18 (p. 67) — Within-occupational group variation in performance

Cells found on the page: 60/60 (table_cells).

| Occ. type | Task | CV Treated | CV Control | F-statistic | p-value | Emp. share |
|---|---|---|---|---|---|---|
| Professionals |  |  |  |  |  |  |
|  | Email | 34.072 | 36.407 | 1.142 | 0.171 | 39.7 |
|  | Assess. | 40.196 | 33.423 | 1.446 | 0.004 |  |
|  | Comp. | 44.391 | 48.751 | 1.206 | 0.090 |  |
| Managers |  |  |  |  |  |  |
|  | Email | 37.391 | 37.462 | 1.003 | 0.492 | 27.7 |
|  | Assess. | 40.317 | 37.156 | 1.177 | 0.164 |  |
|  | Comp. | 46.790 | 51.613 | 1.217 | 0.123 |  |
| Clerical & Service |  |  |  |  |  |  |
|  | Email | 31.771 | 39.273 | 1.528 | 0.013 | 22.6 |
|  | Assess. | 40.574 | 36.275 | 1.251 | 0.113 |  |
|  | Comp. | 44.325 | 47.075 | 1.128 | 0.263 |  |
| Manual |  |  |  |  |  |  |
|  | Email | 60.384 | 46.716 | 1.671 | 0.100 | 6.4 |
|  | Assess. | 56.921 | 39.038 | 2.126 | 0.030 |  |
|  | Comp. | 69.474 | 44.183 | 2.473 | 0.012 |  |
| Other |  |  |  |  |  |  |
|  | Email | 25.590 | 46.810 | 3.346 | 0.009 | 3.7 |
|  | Assess. | 31.180 | 32.856 | 1.110 | 0.421 |  |
|  | Comp. | 44.525 | 52.980 | 1.416 | 0.242 |  |

*Notes:* Note: Coefficient of variation (CV) of task quality, by occupational group. Numbers in bold signify significantly higher CV than in the other group. AI tends to reduce variation in performance in all groups except manual workers in the email and comprehension tasks, and increases variation for all groups except "Other" in the assessment task.

### Table S19 (p. 68) — ITT estimates

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Unconditional treatment effects**

**Panel A: Unconditional treatment effects**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -89.212*** | -156.995*** | -63.840*** | 0.840*** | 0.431*** | 1.348*** |
| Treatment (SE) | (9.790) | (13.084) | (11.439) | (0.081) | (0.064) | (0.081) |
| Constant | 304.234*** | 355.858*** | 317.427*** | 3.078*** | 2.428*** | 2.028*** |
| Constant (SE) | (6.812) | (9.104) | (7.959) | (0.056) | (0.045) | (0.057) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.074 | 0.122 | 0.029 | 0.094 | 0.042 | 0.209 |

**Panel Panel B: Interaction treatment x compliance**

**Panel B: Interaction treatment x compliance**
|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Treatment | -41.831** | -44.803* | -36.078* | -0.063 | -0.129 | -0.040 |
| Treatment (SE) | (15.286) | (19.457) | (16.611) | (0.123) | (0.096) | (0.104) |
| AI Use | -102.666*** | -148.783*** | -143.619*** | -0.903*** | -0.560** | 0.088 |
| AI Use (SE) | (25.210) | (38.186) | (34.256) | (0.202) | (0.189) | (0.214) |
| Treatment x AI Use | 28.252 | -17.611 | 91.493** | 2.027*** | 1.289*** | 1.940*** |
| Treatment x AI Use (SE) | (29.750) | (43.225) | (38.470) | (0.239) | (0.214) | (0.240) |
| Constant | 312.072*** | 364.170*** | 325.450*** | 3.147*** | 2.460*** | 2.023*** |
| Constant (SE) | (6.966) | (9.026) | (8.097) | (0.056) | (0.045) | (0.050) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.107 | 0.187 | 0.053 | 0.173 | 0.096 | 0.407 |

**Panel Panel C: Unconditional treatment effects excluding non-compliers**

**Panel C: Unconditional treatment effects excluding non-compliers**
|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Treatment | -116.245*** | -211.197*** | -88.204*** | 1.061*** | 0.601*** | 1.989*** |
| Treatment (SE) | (10.466) | (13.946) | (12.315) | (0.084) | (0.069) | (0.080) |
| Constant | 312.072*** | 364.170*** | 325.450*** | 3.147*** | 2.460*** | 2.023*** |
| Constant (SE) | (6.862) | (9.023) | (7.843) | (0.055) | (0.045) | (0.051) |
| Observations | 870 | 872 | 853 | 870 | 872 | 853 |
| R2 | 0.124 | 0.209 | 0.057 | 0.155 | 0.080 | 0.418 |

*Notes:* Note: Figure S7 is created based on the models in Panels B. Panel C shows that excluding non-compliers increases effect sizes. *p<0.05; **p<0.01; ***p<0.001.

### Table S20 (p. 69) — ITT estimates for heterogeneous effects analyses

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -85.635*** | -144.678*** | -55.944*** | 0.819*** | 0.288*** | 1.174*** |
| Treatment (SE) | (11.717) | (15.662) | (13.720) | (0.097) | (0.077) | (0.097) |
| GPT frequent | -32.496** | -25.621 | -15.089 | -0.144 | -0.148 | -0.047 |
| GPT frequent (SE) | (15.980) | (21.360) | (18.712) | (0.132) | (0.104) | (0.132) |
| Treatment x GPT frequent | 1.307 | -25.266 | -16.657 | 0.108 | 0.446*** | 0.497*** |
| Treatment x GPT frequent (SE) | (21.640) | (28.927) | (25.340) | (0.179) | (0.141) | (0.179) |
| Constant | 311.919*** | 361.917*** | 320.996*** | 3.112*** | 2.463*** | 2.039*** |
| Constant (SE) | (7.771) | (10.388) | (9.100) | (0.064) | (0.051) | (0.064) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.082 | 0.129 | 0.033 | 0.096 | 0.052 | 0.220 |
| Treatment | -119.137*** | -179.803*** | -63.848* | 0.540** | 0.347* | 0.947*** |
| Treatment (SE) | (21.739) | (28.885) | (25.396) | (0.180) | (0.143) | (0.180) |
| Under 50 | -59.251*** | -93.997*** | -51.780* | -0.064 | 0.096 | 0.067 |
| Under 50 (SE) | (17.403) | (23.124) | (20.331) | (0.144) | (0.114) | (0.144) |
| Treatment × Under 50 | 35.910 | 25.498 | -1.975 | 0.381 | 0.110 | 0.514* |
| Treatment × Under 50 (SE) | (24.319) | (32.312) | (28.410) | (0.201) | (0.160) | (0.202) |
| Constant | 352.451*** | 432.351*** | 359.565*** | 3.130*** | 2.350*** | 1.973*** |
| Constant (SE) | (15.700) | (20.860) | (18.340) | (0.130) | (0.103) | (0.130) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.086 | 0.143 | 0.042 | 0.099 | 0.046 | 0.222 |
| Treatment | -93.433*** | -166.938*** | -77.178*** | 0.926*** | 0.448*** | 1.325*** |
| Treatment (SE) | (11.895) | (15.898) | (13.888) | (0.098) | (0.078) | (0.099) |
| Female | 4.576 | -13.900 | -17.172 | 0.247* | 0.002 | 0.039 |
| Female (SE) | (14.649) | (19.580) | (17.104) | (0.121) | (0.096) | (0.122) |
| Treatment x Female | 12.741 | 30.833 | 41.309 | -0.270 | -0.053 | 0.069 |
| Treatment x Female (SE) | (20.959) | (28.013) | (24.471) | (0.173) | (0.137) | (0.174) |
| Constant | 302.785*** | 360.258*** | 322.863*** | 3.000*** | 2.428*** | 2.015*** |
| Constant (SE) | (8.242) | (11.017) | (9.624) | (0.068) | (0.054) | (0.068) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.075 | 0.123 | 0.032 | 0.098 | 0.042 | 0.210 |
| Treatment | -82.562*** | -131.173*** | -53.678* | 0.728*** | 0.428** | 1.321*** |
| Treatment (SE) | (21.767) | (28.944) | (25.337) | (0.178) | (0.141) | (0.179) |
| Uni | 4.230 | 3.598 | 6.371 | 0.181 | 0.160 | 0.264 |
| Uni (SE) | (17.066) | (22.692) | (19.864) | (0.140) | (0.111) | (0.140) |
| Treatment x Uni | -7.644 | -33.169 | -13.461 | 0.146 | 0.012 | 0.030 |
| Treatment x Uni (SE) | (24.451) | (32.513) | (28.461) | (0.200) | (0.159) | (0.201) |
| Constant | 301.123*** | 353.965*** | 313.569*** | 2.936*** | 2.303*** | 1.820*** |
| Constant (SE) | (15.210) | (20.225) | (17.704) | (0.125) | (0.099) | (0.125) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.073 | 0.124 | 0.030 | 0.101 | 0.047 | 0.214 |
| Treatment | -84.341*** | -132.305*** | -71.796*** | 0.851*** | 0.389*** | 1.420*** |
| Treatment (SE) | (17.176) | (22.941) | (20.071) | (0.141) | (0.112) | (0.142) |
| Professional | 11.502 | 10.584 | -10.424 | 0.152 | 0.174 | 0.275* |
| Professional (SE) | (14.401) | (19.234) | (16.828) | (0.119) | (0.094) | (0.119) |
| Treatment x Professional | -7.522 | -36.356 | 11.975 | -0.021 | 0.054 | -0.115 |
| Treatment x Professional (SE) | (20.914) | (27.934) | (24.440) | (0.172) | (0.136) | (0.173) |
| Constant | 296.630*** | 348.861*** | 324.318*** | 2.978*** | 2.313*** | 1.846*** |
| Constant (SE) | (11.709) | (15.639) | (13.683) | (0.096) | (0.076) | (0.097) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.075 | 0.123 | 0.029 | 0.097 | 0.050 | 0.214 |

*Notes:* Note: *p<0.05; **p<0.01; ***p<0.001.

### Table S21 (p. 70) — ITT analyses with weights

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -86.298*** | -156.017*** | -65.938*** | 0.810*** | 0.446*** | 1.424*** |
| Treatment (SE) | (9.925) | (13.113) | (11.491) | (0.082) | (0.064) | (0.082) |
| Constant | 296.744*** | 347.756*** | 312.276*** | 3.068*** | 2.414*** | 1.988*** |
| Constant (SE) | (6.873) | (9.081) | (7.958) | (0.056) | (0.044) | (0.057) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.068 | 0.120 | 0.031 | 0.087 | 0.045 | 0.226 |
| Treatment | -129.860*** | -187.072*** | -73.030* | 0.494* | 0.366* | 0.958*** |
| Treatment (SE) | (26.407) | (34.775) | (30.604) | (0.218) | (0.171) | (0.218) |
| Under 50 | -68.258*** | -97.049*** | -55.518* | -0.017 | 0.114 | 0.042 |
| Under 50 (SE) | (20.470) | (26.958) | (23.724) | (0.169) | (0.133) | (0.169) |
| Treatment × Under 50 | 49.422 | 33.810 | 6.741 | 0.372 | 0.099 | 0.552* |
| Treatment × Under 50 (SE) | (28.476) | (37.501) | (33.003) | (0.235) | (0.184) | (0.235) |
| Constant | 356.261*** | 432.377*** | 360.684*** | 3.082*** | 2.315*** | 1.951*** |
| Constant (SE) | (19.115) | (25.172) | (22.153) | (0.158) | (0.124) | (0.158) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.079 | 0.136 | 0.040 | 0.091 | 0.048 | 0.235 |
| Treatment | -88.236*** | -159.058*** | -72.931*** | 0.863*** | 0.459*** | 1.406*** |
| Treatment (SE) | (11.621) | (15.365) | (13.460) | (0.096) | (0.075) | (0.096) |
| Female | 12.215 | 2.567 | -5.273 | 0.164 | 0.057 | 0.130 |
| Female (SE) | (15.595) | (20.620) | (18.063) | (0.128) | (0.101) | (0.129) |
| Treatment x Female | 6.441 | 10.875 | 25.519 | -0.198 | -0.050 | 0.059 |
| Treatment x Female (SE) | (22.347) | (29.546) | (25.883) | (0.184) | (0.144) | (0.184) |
| Constant | 293.520*** | 347.079*** | 313.668*** | 3.024*** | 2.399*** | 1.954*** |
| Constant (SE) | (8.011) | (10.592) | (9.279) | (0.066) | (0.052) | (0.066) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.070 | 0.120 | 0.032 | 0.088 | 0.045 | 0.228 |
| Treatment | -66.839*** | -106.135*** | -37.459 | 0.683*** | 0.518*** | 1.503*** |
| Treatment (SE) | (19.235) | (25.259) | (22.151) | (0.157) | (0.123) | (0.156) |
| Uni | 15.847 | 25.856 | 27.676 | 0.152 | 0.179 | 0.412*** |
| Uni (SE) | (15.243) | (20.017) | (17.554) | (0.124) | (0.097) | (0.124) |
| Treatment x Uni | -25.873 | -68.680** | -39.357 | 0.174 | -0.090 | -0.117 |
| Treatment x Uni (SE) | (22.569) | (29.637) | (25.990) | (0.184) | (0.144) | (0.183) |
| Constant | 285.749*** | 330.370*** | 293.855*** | 2.961*** | 2.289*** | 1.698*** |
| Constant (SE) | (12.795) | (16.803) | (14.735) | (0.104) | (0.082) | (0.104) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.067 | 0.125 | 0.033 | 0.095 | 0.051 | 0.240 |
| Treatment | -75.754*** | -116.239*** | -59.637** | 0.803*** | 0.408*** | 1.571*** |
| Treatment (SE) | (16.303) | (21.499) | (18.889) | (0.134) | (0.105) | (0.134) |
| Professional | 17.600 | 31.638 | 5.618 | 0.080 | 0.121 | 0.357** |
| Professional (SE) | (14.048) | (18.525) | (16.276) | (0.116) | (0.090) | (0.115) |
| Treatment x Professional | -17.507 | -63.466* | -10.098 | 0.004 | 0.050 | -0.251 |
| Treatment x Professional (SE) | (20.567) | (27.122) | (23.829) | (0.169) | (0.132) | (0.169) |
| Constant | 286.139*** | 328.694*** | 308.891*** | 3.019*** | 2.341*** | 1.773*** |
| Constant (SE) | (10.904) | (14.379) | (12.634) | (0.090) | (0.070) | (0.090) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.069 | 0.125 | 0.031 | 0.087 | 0.049 | 0.233 |

*Notes:* Note: *p<0.05; **p<0.01; ***p<0.001.

### Table S22 (p. 71) — ITT analysis with controls

Cells found on the page: 60/60 (table_cells).

| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | -89.355*** | -157.988*** | -64.704*** | 0.840*** | 0.436*** | 1.344*** |
| Treatment (SE) | (9.892) | (13.135) | (11.510) | (0.081) | (0.064) | (0.081) |
| Under 40 | -26.170** | -46.369*** | -35.266** | 0.059 | 0.220*** | 0.339*** |
| Under 40 (SE) | (10.046) | (13.339) | (11.688) | (0.082) | (0.065) | (0.082) |
| Female | 14.727 | 5.795 | 6.450 | 0.102 | -0.040 | 0.026 |
| Female (SE) | (10.694) | (14.201) | (12.443) | (0.088) | (0.069) | (0.087) |
| Degree | -1.079 | -7.533 | 4.211 | 0.207* | 0.094 | 0.191 |
| Degree (SE) | (12.749) | (16.929) | (14.834) | (0.105) | (0.082) | (0.104) |
| Professional | 5.207 | -10.983 | -10.539 | 0.110 | 0.204** | 0.222* |
| Professional (SE) | (11.093) | (14.730) | (12.907) | (0.091) | (0.072) | (0.091) |
| Constant | 311.031*** | 392.709*** | 338.819*** | 2.778*** | 2.117*** | 1.543*** |
| Constant (SE) | (14.058) | (18.667) | (16.356) | (0.115) | (0.091) | (0.115) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.080 | 0.133 | 0.038 | 0.103 | 0.063 | 0.230 |

*Notes:* Note: *p<0.05; **p<0.01; ***p<0.001.

### Table S23 (p. 71) — LATE analysis with weights

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -128.419*** | -223.851*** | -99.492*** | 1.205*** | 0.640*** | 2.149*** |
| Used AI (SE) | (14.497) | (18.284) | (17.228) | (0.123) | (0.092) | (0.113) |
| Constant | 307.323*** | 361.309*** | 318.341*** | 2.968*** | 2.376*** | 1.857*** |
| Constant (SE) | (7.623) | (9.625) | (8.667) | (0.065) | (0.048) | (0.057) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.102 | 0.169 | 0.043 | 0.062 | 0.050 | 0.351 |

**Panel Panel B: First stage**

**Panel B: First stage**
|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Treatment | 0.672*** | 0.697*** | 0.663*** | 0.672*** | 0.697*** | 0.663*** |
| Treatment (SE) | (0.022) | (0.021) | (0.022) | (0.022) | (0.021) | (0.022) |
| Constant | 0.082*** | 0.061*** | 0.061*** | 0.082*** | 0.061*** | 0.061*** |
| Constant (SE) | (0.015) | (0.015) | (0.015) | (0.015) | (0.015) | (0.015) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.468 | 0.507 | 0.466 | 0.468 | 0.507 | 0.466 |
| F Statistic (df = 1; 1039) | 913.439*** | 1,070.277*** | 906.232*** | 913.439*** | 1,070.277*** | 906.232*** |

*Notes:* Note: Replicating Table S1 using survey weights. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.*p<0.05; **p<0.01; ***p<0.001.

### Table S24 (p. 72) — LATE analysis with controls

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -133.717*** | -236.270*** | -103.046*** | 1.257*** | 0.652*** | 2.141*** |
| Used AI (SE) | (14.679) | (19.151) | (18.236) | (0.122) | (0.095) | (0.117) |
| Female | 9.756 | -5.501 | 1.739 | 0.149 | -0.009 | 0.124 |
| Female (SE) | (10.611) | (13.861) | (12.395) | (0.088) | (0.069) | (0.080) |
| Under 40 | -12.015 | -22.672 | -21.409 | -0.074 | 0.154* | 0.052 |
| Under 40 (SE) | (10.059) | (13.117) | (11.849) | (0.084) | (0.065) | (0.076) |
| Uni degree | 3.621 | -2.488 | 9.539 | 0.163 | 0.080 | 0.080 |
| Uni degree (SE) | (12.646) | (16.504) | (14.776) | (0.105) | (0.082) | (0.095) |
| Professional | 9.578 | -0.908 | -8.708 | 0.069 | 0.176* | 0.184* |
| Professional (SE) | (11.026) | (14.409) | (12.855) | (0.092) | (0.072) | (0.083) |
| Constant | 308.357*** | 386.059*** | 333.392*** | 2.803*** | 2.136*** | 1.656*** |
| Constant (SE) | (13.844) | (18.024) | (15.976) | (0.115) | (0.089) | (0.103) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.095 | 0.176 | 0.048 | 0.092 | 0.074 | 0.362 |

**Panel Panel B: First stage**

**Panel B: First stage**
|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Treatment | 0.668*** | 0.669*** | 0.628*** | 0.668*** | 0.669*** | 0.628*** |
| Treatment (SE) | (0.022) | (0.022) | (0.022) | (0.022) | (0.022) | (0.022) |
| Female | -0.037 | -0.048* | -0.046 | -0.037 | -0.048* | -0.046 |
| Female (SE) | (0.024) | (0.024) | (0.024) | (0.024) | (0.024) | (0.024) |
| Under 40 | 0.106*** | 0.100*** | 0.134*** | 0.106*** | 0.100*** | 0.134*** |
| Under 40 (SE) | (0.022) | (0.022) | (0.023) | (0.022) | (0.022) | (0.023) |
| Uni degree | 0.035 | 0.021 | 0.052 | 0.035 | 0.021 | 0.052 |
| Uni degree (SE) | (0.029) | (0.028) | (0.029) | (0.029) | (0.028) | (0.029) |
| Professional | 0.033 | 0.043 | 0.018 | 0.033 | 0.043 | 0.018 |
| Professional (SE) | (0.025) | (0.024) | (0.025) | (0.025) | (0.024) | (0.025) |
| Constant | -0.020 | -0.028 | -0.053 | -0.020 | -0.028 | -0.053 |
| Constant (SE) | (0.031) | (0.031) | (0.032) | (0.031) | (0.031) | (0.032) |
| Observations | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 | 1,027 |
| R2 | 0.478 | 0.487 | 0.447 | 0.478 | 0.487 | 0.447 |
| F Statistic (df = 5; 1021) | 186.970*** | 193.739*** | 164.906*** | 186.970*** | 193.739*** | 164.906*** |

*Notes:* Note: Analysis in Table S1 with added controls. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.*p<0.05; **p<0.01; ***p<0.001.

### Table S25 (p. 73) — LATE interaction with age - under 50/50+

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Second stage**

**Panel A: Second stage**
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Used AI | -233.015*** | -307.090*** | -131.533* | 1.056** | 0.593* | 1.951*** |
| Used AI (SE) | (42.518) | (48.326) | (52.137) | (0.356) | (0.242) | (0.338) |
| Under 50 | -56.056** | -85.870*** | -46.604* | -0.145 | 0.066 | -0.057 |
| Under 50 (SE) | (18.681) | (23.705) | (21.004) | (0.156) | (0.119) | (0.136) |
| Used AI × Under 50 | 115.879* | 84.392 | 33.710 | 0.241 | 0.067 | 0.220 |
| Used AI × Under 50 (SE) | (45.201) | (52.484) | (55.443) | (0.379) | (0.263) |  |
| Constant | 359.441*** | 438.492*** | 360.880*** | 3.098*** | 2.338*** | 1.954*** |
| Constant (SE) | (16.644) | (21.142) | (18.657) | (0.139) | (0.106) | (0.121) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.086 | 0.178 | 0.049 | 0.078 | 0.060 | 0.354 |

**Panel Panel B: First stage**

**Panel B: First stage**
|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| Treatment | 0.511*** | 0.586*** | 0.485*** | 0.511*** | 0.586*** | 0.485*** |
| Treatment (SE) | (0.049) | (0.048) | (0.049) | (0.049) | (0.048) | (0.049) |
| Under 50 | 0.057 | 0.044 | 0.056 | 0.057 | 0.044 | 0.056 |
| Under 50 (SE) | (0.039) | (0.039) | (0.039) | (0.039) | (0.039) | (0.039) |
| Treatment × Under 50 | 0.199*** | 0.107* | 0.187*** | 0.199*** | 0.107* | 0.187*** |
| Treatment × Under 50 (SE) | (0.055) | (0.054) | (0.055) | (0.055) | (0.054) | (0.055) |
| Constant | 0.030 | 0.020 | 0.010 | 0.030 | 0.020 | 0.010 |
| Constant (SE) | (0.035) | (0.035) | (0.036) | (0.035) | (0.035) | (0.036) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.485 | 0.482 | 0.453 | 0.485 | 0.482 | 0.453 |
| F Statistic (df = 3; 1037) | 325.819*** | 322.176*** | 285.929*** | 325.819*** | 322.176*** | 285.929*** |

*Notes:* Note: Replication of Table S4 with the cutoff at 50 years instead of 40 years. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use.*p<0.05; **p<0.01; ***p<0.001.

### Figure 1 (p. 5) — Stylized within-task skill-based effects

The figure shows four different scenarios linking baseline skills and AI use to performance in a given task.

### Figure 2 (p. 5) — Simulated within- and between-task dynamics

This figure illustrates how the within-task effects of AI use that have been found in previous studies (upward compression) are compatible with different between-task dynamics (dispersion and equalization).

| label | value |
|---|---|
| Productivity y-axis value | 0 |
| Productivity y-axis value | 25 |
| Productivity y-axis value | 50 |
| Productivity y-axis value | 75 |
| Productivity y-axis value | 100 |

Numbers found on the page: 5/5.

### Figure 3 (p. 14) — LATE of AI use in different tasks

The figure shows the local average treatment effects estimated using a 2SLS approach, with 90% and 95% confidence intervals. N = 1,041. Full model output in Table S1.

| label | value |
|---|---|
| Seconds (Time spent x-axis) | -200 |
| Seconds (Time spent x-axis) | -100 |
| Seconds (Time spent x-axis) | 0 |
| Points (Grade achieved x-axis) | 0.0 |
| Points (Grade achieved x-axis) | 0.5 |
| Points (Grade achieved x-axis) | 1.0 |
| Points (Grade achieved x-axis) | 1.5 |
| Points (Grade achieved x-axis) | 2.0 |

Numbers found on the page: 8/8.

### Figure 4 (p. 17) — Frequent users benefit more in ambiguous tasks

The figure shows the LATE of using generative AI by frequency of generative AI use, estimated using a 2SLS approach, with 95% confidence intervals. N = 1,041. Full model output in Table S2.

| label | value |
|---|---|
| Seconds over baseline (Email Time) | -150 |
| Seconds over baseline (Email Time) | -100 |
| Seconds over baseline (Email Time) | -50 |
| Seconds over baseline (Email Time) | 0 |
| Seconds over baseline (Assessment Time) | -200 |
| Seconds over baseline (Assessment Time) | -100 |
| Seconds over baseline (Assessment Time) | 0 |
| Seconds over baseline (Comprehension Time) | -150 |
| Seconds over baseline (Comprehension Time) | -100 |
| Seconds over baseline (Comprehension Time) | -50 |
| Seconds over baseline (Comprehension Time) | 0 |
| Seconds over baseline (Comprehension Time) | 50 |
| Points over baseline (Email Grade) | 0 |
| Points over baseline (Email Grade) | 1 |
| Points over baseline (Assessment Grade) | -0.5 |
| Points over baseline (Assessment Grade) | 0.0 |
| Points over baseline (Assessment Grade) | 0.5 |
| Points over baseline (Assessment Grade) | 1.0 |
| Points over baseline (Comprehension Grade) | 0 |
| Points over baseline (Comprehension Grade) | 1 |
| Points over baseline (Comprehension Grade) | 2 |

Numbers found on the page: 21/21.

### Figure 5 (p. 18) — The time-performance trade-off

This figure shows the relationship between time spent and performance on a task. The predicted values are obtained by fitting a third degree polynomial of time spent on performance.

| label | value |
|---|---|
| Predicted score (all y-axes) | 1 |
| Predicted score (all y-axes) | 2 |
| Predicted score (all y-axes) | 3 |
| Predicted score (all y-axes) | 4 |
| Predicted score (all y-axes) | 5 |
| Frequency (Email top histogram) | 0 |
| Frequency (Email top histogram) | 25 |
| Frequency (Email top histogram) | 50 |
| Frequency (Email top histogram) | 75 |
| Frequency (Email top histogram) | 100 |
| Time spent seconds (all bottom histograms) | 0 |
| Time spent seconds (all bottom histograms) | 250 |
| Time spent seconds (all bottom histograms) | 500 |
| Time spent seconds (all bottom histograms) | 750 |
| Frequency (Assessment top histogram) | 0 |
| Frequency (Assessment top histogram) | 50 |
| Frequency (Assessment top histogram) | 100 |
| Frequency (Assessment top histogram) | 150 |
| Frequency (Comprehension top histogram) | 0 |
| Frequency (Comprehension top histogram) | 25 |
| Frequency (Comprehension top histogram) | 50 |
| Frequency (Comprehension top histogram) | 75 |
| Frequency (Comprehension top histogram) | 100 |

Numbers found on the page: 23/23.

### Figure 6 (p. 22) — AI use reduces time for completion by similar amounts across socio-demographic groups

The figure shows the LATE of using generative AI on answer quality, by socio-demographic characteristics, with 95% confidence intervals. LATE estimated using a 2SLS approach. Full model output in Tables S3 - S6.

| label | value |
|---|---|
| Seconds over baseline (Email) | -200 |
| Seconds over baseline (Email) | -150 |
| Seconds over baseline (Email) | -100 |
| Seconds over baseline (Email) | -50 |
| Seconds over baseline (Email) | 0 |
| Seconds over baseline (Email) | 50 |
| Seconds over baseline (Assessment) | -300 |
| Seconds over baseline (Assessment) | -200 |
| Seconds over baseline (Assessment) | -100 |
| Seconds over baseline (Assessment) | 0 |
| Seconds over baseline (Comprehension) | -150 |
| Seconds over baseline (Comprehension) | -100 |
| Seconds over baseline (Comprehension) | -50 |
| Seconds over baseline (Comprehension) | 0 |
| Seconds over baseline (Comprehension) | 50 |

Numbers found on the page: 15/15.

### Figure 7 (p. 23) — AI use improves answer quality by similar amounts across socio-demographic groups

The figure shows the LATE of using generative AI on answer quality, by socio-demographic characteristics, with 95% confidence intervals. LATE estimated using a 2SLS approach. Full model output in Tables S3 - S6.

| label | value |
|---|---|
| Points over baseline (Email) | 0.0 |
| Points over baseline (Email) | 0.5 |
| Points over baseline (Email) | 1.0 |
| Points over baseline (Email) | 1.5 |
| Points over baseline (Assessment) | 0.00 |
| Points over baseline (Assessment) | 0.25 |
| Points over baseline (Assessment) | 0.50 |
| Points over baseline (Assessment) | 0.75 |
| Points over baseline (Assessment) | 1.00 |
| Points over baseline (Comprehension) | 0 |
| Points over baseline (Comprehension) | 1 |
| Points over baseline (Comprehension) | 2 |

Numbers found on the page: 12/12.

### Figure S1 (p. 44) — Skill self-assessments

Shows density plots/histograms of self-assessed skills without explicitly labelled numeric axes for distributions.

### Figure S2 (p. 45) — English proficiency

Shows the proportion of native speaker, fluent, and intermediate English proficiency.

| label | value |
|---|---|
| Percentage | 0% |
| Percentage | 25% |
| Percentage | 50% |
| Percentage | 75% |
| Percentage | 100% |

Numbers found on the page: 5/5.

### Figure S3 (p. 45) — Familiarity of respondents with the tasks

The figure shows whether respondents perform the task frequently (once a week or more often), sometimes, or never.

| label | value |
|---|---|
| Percentage | 0% |
| Percentage | 20% |
| Percentage | 40% |
| Percentage | 60% |

Numbers found on the page: 4/4.

### Figure S4 (p. 46) — Density plots of performance by treatment group

Density plots showing performance scores between 1 and 5 for Overall, Email, Assessment, and Comprehension groups.

| label | value |
|---|---|
| Density (all y-axes) | 0.0 |
| Density (all y-axes) | 0.2 |
| Density (all y-axes) | 0.4 |
| Density (all y-axes) | 0.6 |
| Density (all y-axes) | 0.8 |
| Performance (all x-axes) | 1 |
| Performance (all x-axes) | 2 |
| Performance (all x-axes) | 3 |
| Performance (all x-axes) | 4 |
| Performance (all x-axes) | 5 |

Numbers found on the page: 10/10.

### Figure S5 (p. 48) — Power Analysis for Realistic Parameters Given Sample Characteristics

Simulated power curves showing the range of detectable interaction effects.

### Figure S6 (p. 48) — Power Analysis for Hypothetical Larger Sample

Simulated power curves showing the range of detectable interaction effects for a hypothetical larger sample.

### Figure S7 (p. 52) — Predicted values by treatment and compliance status

The figure shows predicted values calculated from linear probability models interacting the treatment dummy with a complier dummy, with 90% and 95% confidence intervals (thick and thin lines). N = 1,041. Full model output in Table S19.

| label | value |
|---|---|
| Seconds (Time spent x-axis) | 100 |
| Seconds (Time spent x-axis) | 200 |
| Seconds (Time spent x-axis) | 300 |
| Points (Grade achieved x-axis) | 1 |
| Points (Grade achieved x-axis) | 2 |
| Points (Grade achieved x-axis) | 3 |
| Points (Grade achieved x-axis) | 4 |

Numbers found on the page: 7/7.

### Figure S8 (p. 54) — Usefulness of AI in relation to task complexity and ambiguity

Schematic depiction of the usefulness of AI in relation to task complexity and ambiguity. The potential for AI to improve performance increases as we move from simple and ambiguous tasks to complex and explicit ones.

### Numbers stated in the text

- p. 2 ✓ “In the first study of this kind, we recruited a sample of 1,041 working-age UK residents with a ChatGPT account and randomly allocated them to a treatment group that is incentivized to use ChatGPT and a control group.” — Total sample size recruited for the study.
- p. 8 ✓ “Most remarkable, however, is the gender gap in ChatGPT use, which amounts to 9 percentage points in the US study and 20 percentage points in the Danish study (Humlum and Vestergaard, 2024; Bick, Blandin and Deming, 2024).” — Descriptive statistics on ChatGPT use gender gaps in prior studies.
- p. 10 ✓ “For our pre-registered online experiment, we recruited 1,041 respondents who had ChatGPT accounts through the survey company YouGov.” — Sample size for the pre-registered online experiment.
- p. 10 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT and a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” — Sample sizes for the treatment and control groups.
- p. 10 ✓ “The median time to complete the survey was approximately 28 minutes.” — Median time participants took to complete the survey.
- p. 12 ✓ “Since some respondents spent a large amount of time on a single task, we top-coded the time measure for each task at 900 seconds to avoid obtaining results that are driven by a small number of respondents who likely became distracted.” — Top-coded maximum completion time allowed for individual tasks.
- p. 13 ✓ “Predicted time savings range between 101 and 235 seconds (0.54 to 1.04 standard deviations (SD)), while performance increases amount to between 0.65 to 2.14 points (0.61 to 1.45 SD).” — Estimates of predicted time savings and performance increases across tasks.
- p. 13 ✓ “However, AI use increased the average score in the — arguably least complicated — email task by 1.26 points (0.92 SD), but boosted scores in the assessment task by only 0.65 points (0.61 SD).” — Impact of AI use on average scores in the email and assessment tasks.
- p. 13 ✓ “As expected, the return to AI use was greatest in the comprehension task with 2.14 points (1.45 SD).” — Impact of AI use on average scores in the comprehension task.
- p. 16 ✓ “In the assessment task, where AI use improved performance by only 0.61 SD, the time saved amounts to a full 1.04 SD.” — Effect size of AI on performance and time saved in the assessment task.
- p. 16 ✓ “Conversely, in the comprehension task, where answer quality improved by 1.45 SD, completion time was only 0.54 SD shorter.” — Effect size of AI on answer quality and completion time in the comprehension task.
- p. 19 ✓ “Men, respondents under 40, degree holders, and managers and professionals are between 4 and 9 percentage points more likely to report using ChatGPT at least once per week.” — Differences in reported ChatGPT usage frequency by demographic subgroups.
- p. 39 ✓ “To ensure the feasibility of the study, YouGov asked 34,211 people between 14th April and 4th May 2023 whether they have a ChatGPT account.” — Number of people surveyed by YouGov to assess study feasibility.
- p. 39 ✓ “The study sample is recruited from the 5,350 respondents who stated that they have an account (free or paid).” — Number of feasibility respondents who indicated they have a ChatGPT account.
- p. 39 ✓ “Yes, and I have a paid account (n=865)” — Number of feasibility respondents with a paid ChatGPT account.
- p. 39 ✓ “Yes, and I have a free account (n=4485)” — Number of feasibility respondents with a free ChatGPT account.
- p. 39 ✓ “Yes, but I used someone else’s account (n=774)” — Number of feasibility respondents using someone else's ChatGPT account.
- p. 39 ✓ “No, I have never used ChatGPT (n=28087)” — Number of feasibility respondents who had never used ChatGPT.
- p. 40 ✓ “Two of the authors each coded a random subset of 100 answers to assess the reliability of the ChatGPT grading.” — Sample size for the human inter-coder reliability assessment.
- p. 52 ✓ “In accordance with the maximum word limit, we randomly selected 40 answers for the email task, 100 answers for the assessment task, and 35 answers for the comprehension task.” — Subsample sizes for checking answers via Turnitin AI detection tool.

## c. The estimates mapped to the estimands

### T1_time_full — In T1, T versus C on time_spent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_time_full_main | main | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS |  | 314.465 |  |  |  |  | 1041 | -134.010*** | -134.01 | regression_coefficient | seconds | 14.548 |  |  | *** |  |  | p. 34 ✓ “-134.010***” |  |
| T1_time_full_itt | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Email Time (1), row Treatment | ITT |  | 304.234 |  |  |  |  | 1041 | -89.212*** | -89.212 | regression_coefficient | seconds | 9.79 |  |  | *** |  |  | p. 68 ✓ “-89.212***” |  |
| T1_time_full_median | robustness | Table S11, col Treatment, row Median time | Median |  | 263.2 |  |  | 182.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “182.4” |  |

*Why T1_time_full_main is the main estimate:* 2SLS is the main specification stated in the text

### T1_score_full — In T1, T versus C on grade_gpt4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_score_full_main | main | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI | 2SLS |  | 2.982 |  |  |  |  | 1041 | 1.262*** | 1.262 | regression_coefficient | points | 0.122 |  |  | *** |  |  | p. 34 ✓ “1.262***” |  |
| T1_score_full_mean | robustness | Table S11, col Treatment, row Mean score (SD) | Mean |  | 3.1 | 1.2 |  | 3.9 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “3.9 (1.4)” |  |

*Why T1_score_full_main is the main estimate:* 2SLS is the main specification

### T1_cv_full — In T1, T versus C on grade_cv

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_cv_full_main | main | Table 2, col CV Treated, row Email | Coefficient of variation |  | 38.344 |  |  | 36.227 |  |  |  |  |  |  |  |  | 0.098 | 0.098 | 1.120 |  | p. 15 ✓ “36.227” |  |

*Why T1_cv_full_main is the main estimate:* Only estimate of CV for the full sample

### T2_time_full — In T2, T versus C on time_spent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_time_full_main | main | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI | 2SLS |  | 368.981 |  |  |  |  | 1041 | -234.902*** | -234.902 | regression_coefficient | seconds | 18.99 |  |  | *** |  |  | p. 34 ✓ “-234.902***” |  |

*Why T2_time_full_main is the main estimate:* 2SLS is the main specification

### T2_score_full — In T2, T versus C on grade_gpt4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_score_full_main | main | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI | 2SLS |  | 2.392 |  |  |  |  | 1041 | 0.645*** | 0.645 | regression_coefficient | points | 0.095 |  |  | *** |  |  | p. 34 ✓ “0.645***” |  |

*Why T2_score_full_main is the main estimate:* 2SLS is the main specification

### T2_cv_full — In T2, T versus C on grade_cv

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_cv_full_main | main | Table 2, col CV Treated, row Assessment | Coefficient of variation |  | 35.552 |  |  | 41.525 |  |  |  |  |  |  |  |  | 0.0 | 0.000 | 1.364 |  | p. 15 ✓ “41.525” |  |

*Why T2_cv_full_main is the main estimate:* Only estimate of CV for the full sample

### T3_time_full — In T3, T versus C on time_spent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_time_full_main | main | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS |  | 323.082 |  |  |  |  | 1041 | -101.230*** | -101.23 | regression_coefficient | seconds | 17.993 |  |  | *** |  |  | p. 34 ✓ “-101.230***” |  |

*Why T3_time_full_main is the main estimate:* 2SLS is the main specification

### T3_score_full — In T3, T versus C on grade_gpt4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_score_full_main | main | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS |  | 1.909 |  |  |  |  | 1041 | 2.137*** | 2.137 | regression_coefficient | points | 0.117 |  |  | *** |  |  | p. 34 ✓ “2.137***” |  |

*Why T3_score_full_main is the main estimate:* 2SLS is the main specification

### T3_cv_full — In T3, T versus C on grade_cv

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_cv_full_main | main | Table 2, col CV Treated, row Comprehension | Coefficient of variation |  | 50.028 |  |  | 46.412 |  |  |  |  |  |  |  |  | 0.044 | 0.044 | 1.162 |  | p. 15 ✓ “46.412” |  |

*Why T3_cv_full_main is the main estimate:* Only estimate of CV for the full sample

### T1_ai_use_full — In T1, T versus C on ai_use

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_ai_use_full_main | main | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment | OLS first stage |  | 0.076 |  |  |  |  | 1041 | 0.666*** | 0.666 | regression_coefficient | proportion | 0.022 |  |  | *** |  |  | p. 34 ✓ “0.666***” |  |

*Why T1_ai_use_full_main is the main estimate:* First stage of the main 2SLS specification

### T2_ai_use_full — In T2, T versus C on ai_use

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_ai_use_full_main | main | Table S1, panel Panel B: First stage, col Ass. Time (2), row Treatment | OLS first stage |  | 0.056 |  |  |  |  | 1041 | 0.668*** | 0.668 | regression_coefficient | proportion | 0.022 |  |  | *** |  |  | p. 34 ✓ “0.668***” |  |

*Why T2_ai_use_full_main is the main estimate:* First stage of the main 2SLS specification

### T3_ai_use_full — In T3, T versus C on ai_use

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_ai_use_full_main | main | Table S1, panel Panel B: First stage, col Comp. Time (3), row Treatment | OLS first stage |  | 0.056 |  |  |  |  | 1041 | 0.631*** | 0.631 | regression_coefficient | proportion | 0.023 |  |  | *** |  |  | p. 34 ✓ “0.631***” |  |

*Why T3_ai_use_full_main is the main estimate:* First stage of the main 2SLS specification

### T1_turnitin_full — In T1, T versus C on turnitin_ai

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_turnitin_full_main | main | Table S17, col Treat., row Mean | Raw means |  | 86.7 |  |  | 97.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “97.8” |  |

*Why T1_turnitin_full_main is the main estimate:* Only estimate of Turnitin AI score for this task

### T2_turnitin_full — In T2, T versus C on turnitin_ai

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_turnitin_full_main | main | Table S17, col Treat., row Mean | Raw means |  | 0.0 |  |  | 25.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “25.2” |  |

*Why T2_turnitin_full_main is the main estimate:* Only estimate of Turnitin AI score for this task

### T3_turnitin_full — In T3, T versus C on turnitin_ai

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_turnitin_full_main | main | Table S17, col Treat., row Mean | Raw means |  | 0.0 |  |  | 13.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “13.5” |  |

*Why T3_turnitin_full_main is the main estimate:* Only estimate of Turnitin AI score for this task

### T1_grade_r1_full — In T1, T versus C on grade_human_r1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_grade_r1_full_main | main | Table S10, col C, row R1 | Raw difference of means in subsample |  | 3.1 | 1.0 |  | 4.0 | 1.2 |  | 0.9 | 0.9 | mean_difference | points |  |  |  |  |  |  | p. 40 ✓ “0.9” |  |

*Why T1_grade_r1_full_main is the main estimate:* Only estimate for coder R1 in this task

### T2_grade_r1_full — In T2, T versus C on grade_human_r1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_grade_r1_full_main | main | Table S10, col C, row R1 | Raw difference of means in subsample |  | 2.8 | 1.4 |  | 3.1 | 1.2 |  | 0.3 | 0.3 | mean_difference | points |  |  |  |  |  |  | p. 40 ✓ “0.3” |  |

*Why T2_grade_r1_full_main is the main estimate:* Only estimate for coder R1 in this task

### T3_grade_r1_full — In T3, T versus C on grade_human_r1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_grade_r1_full_main | main | Table S10, col C, row R1 | Raw difference of means in subsample |  | 2.4 |  |  | 3.5 |  |  | 1.1 | 1.1 | mean_difference | points |  |  |  |  |  |  | p. 40 ✓ “1.1” |  |

*Why T3_grade_r1_full_main is the main estimate:* Only estimate for coder R1 in this task

### T1_icc_full — In T1, T versus C on icc

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_icc_full_main | main | Table S9, col T, row Email | Intra-class correlation for GPT-4 & R1 |  | 0.545 |  |  | 0.764 |  |  |  |  |  |  |  |  |  |  |  |  | p. 40 ✓ “0.764” |  |

*Why T1_icc_full_main is the main estimate:* GPT-4 & R1 ICC for full sample

### T2_icc_full — In T2, T versus C on icc

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_icc_full_main | main | Table S9, col T, row Assessment | Intra-class correlation for GPT-4 & R1 |  | 0.784 |  |  | 0.67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 40 ✓ “0.670” |  |

*Why T2_icc_full_main is the main estimate:* GPT-4 & R1 ICC for full sample

### T3_icc_full — In T3, T versus C on icc

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_icc_full_main | main | Table S9, col T, row Comprehension | Intra-class correlation for GPT-4 & R1 |  | 0.883 |  |  | 0.958 |  |  |  |  |  |  |  |  |  |  |  |  | p. 40 ✓ “0.958” |  |

*Why T3_icc_full_main is the main estimate:* GPT-4 & R1 ICC for full sample

### T1_time_freq_vs_infreq — In T1, T versus C on time_spent, for Frequent vs Infrequent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_time_freq_vs_infreq_main | main | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user | 2SLS interaction |  | 316.339 |  |  |  |  | 1041 | 17.484 | 17.484 | interaction | seconds | 32.306 |  |  |  |  |  | p. 34 ✓ “17.484” |  |
| T1_time_freq_vs_infreq_robustness | robustness | Table S20, col Email Time (1), row Treatment x GPT frequent | ITT interaction |  | 311.919 |  |  |  |  | 1041 | 1.307 | 1.307 | interaction | seconds | 21.64 |  |  |  |  |  | p. 69 ✓ “1.307” |  |

*Why T1_time_freq_vs_infreq_main is the main estimate:* 2SLS interaction model

### T1_score_freq_vs_infreq — In T1, T versus C on grade_gpt4, for Frequent vs Infrequent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_score_freq_vs_infreq_main | main | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user | 2SLS interaction |  | 3.07 |  |  |  |  | 1041 | 0.006 | 0.006 | interaction | points | 0.27 |  |  |  |  |  | p. 34 ✓ “0.006” |  |

*Why T1_score_freq_vs_infreq_main is the main estimate:* 2SLS interaction model

### T2_time_freq_vs_infreq — In T2, T versus C on time_spent, for Frequent vs Infrequent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_time_freq_vs_infreq_main | main | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user | 2SLS interaction |  | 365.287 |  |  |  |  | 1041 | -19.931 | -19.931 | interaction | seconds | 42.51 |  |  |  |  |  | p. 34 ✓ “-19.931” |  |

*Why T2_time_freq_vs_infreq_main is the main estimate:* 2SLS interaction model

### T2_score_freq_vs_infreq — In T2, T versus C on grade_gpt4, for Frequent vs Infrequent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_score_freq_vs_infreq_main | main | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user | 2SLS interaction |  | 2.457 |  |  |  |  | 1041 | 0.623** | 0.623 | interaction | points | 0.214 |  |  | ** |  |  | p. 34 ✓ “0.623**” |  |

*Why T2_score_freq_vs_infreq_main is the main estimate:* 2SLS interaction model

### T3_time_freq_vs_infreq — In T3, T versus C on time_spent, for Frequent vs Infrequent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_time_freq_vs_infreq_main | main | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user | 2SLS interaction |  | 322.157 |  |  |  |  | 1041 | -17.493 | -17.493 | interaction | seconds | 40.234 |  |  |  |  |  | p. 34 ✓ “-17.493” |  |

*Why T3_time_freq_vs_infreq_main is the main estimate:* 2SLS interaction model

### T3_score_freq_vs_infreq — In T3, T versus C on grade_gpt4, for Frequent vs Infrequent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_score_freq_vs_infreq_main | main | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user | 2SLS interaction |  | 2.015 |  |  |  |  | 1041 | 0.596* | 0.596 | interaction | points | 0.263 |  |  | * |  |  | p. 34 ✓ “0.596*” |  |

*Why T3_score_freq_vs_infreq_main is the main estimate:* 2SLS interaction model

### T1_time_freq — In T1, T versus C on time_spent, for Frequent

*No estimate mapped.*

### T1_score_freq — In T1, T versus C on grade_gpt4, for Frequent

*No estimate mapped.*

### T1_time_infreq — In T1, T versus C on time_spent, for Infrequent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_time_infreq_main | main | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS |  | 316.339 |  |  |  |  | 1041 | -139.413*** | -139.413 | regression_coefficient | seconds | 18.965 |  |  | *** |  |  | p. 34 ✓ “-139.413***” |  |

*Why T1_time_infreq_main is the main estimate:* Main effect of Used AI in the interaction model gives the effect for Infrequent users

### T1_score_infreq — In T1, T versus C on grade_gpt4, for Infrequent

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_score_infreq_main | main | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI | 2SLS |  | 3.07 |  |  |  |  | 1041 | 1.334*** | 1.334 | regression_coefficient | points | 0.158 |  |  | *** |  |  | p. 34 ✓ “1.334***” |  |

*Why T1_score_infreq_main is the main estimate:* Main effect of Used AI in the interaction model gives the effect for Infrequent users

### T1_time_fem_vs_male — In T1, T versus C on time_spent, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_time_fem_vs_male_main | main | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female | 2SLS interaction |  | 315.145 |  |  |  |  | 1041 | 23.157 | 23.157 | interaction | seconds | 30.79 |  |  |  |  |  | p. 35 ✓ “23.157” |  |
| T1_time_fem_vs_male_itt | robustness | Table S20, col Email Time (1), row Treatment x Female | ITT interaction |  | 302.785 |  |  |  |  | 1041 | 12.741 | 12.741 | interaction | seconds | 20.959 |  |  |  |  |  | p. 69 ✓ “12.741” |  |

*Why T1_time_fem_vs_male_main is the main estimate:* 2SLS interaction model for sex

### T1_score_fem_vs_male — In T1, T versus C on grade_gpt4, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_score_fem_vs_male_LATE | main | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female | 2SLS |  | 2.877 |  |  |  |  | 1041 | -0.441 | -0.441 | regression_coefficient | points | 0.26 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137” |  |
| T1_score_fem_vs_male_ITT | robustness | Table S20, col Email Score (4), row Treatment x Female | ITT |  | 3.0 |  |  |  |  | 1041 | -0.270 | -0.27 | regression_coefficient | points | 0.173 |  |  |  |  |  | p. 69 ✓ “Treatment x Female \| 12.741 \| 30.833 \| 41.309 \| -0.270 \| -0.053 \| 0.069” |  |
| T1_score_fem_vs_male_ITT_weight | robustness | Table S21, col Email Score (4), row Treatment x Female | ITT weighted |  | 3.024 |  |  |  |  | 1041 | -0.198 | -0.198 | regression_coefficient | points | 0.184 |  |  |  |  |  | p. 70 ✓ “Treatment x Female \| 6.441 \| 10.875 \| 25.519 \| -0.198 \| -0.050 \| 0.059” |  |

*Why T1_score_fem_vs_male_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T2_time_fem_vs_male — In T2, T versus C on time_spent, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_time_fem_vs_male_LATE | main | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female | 2SLS |  | 375.628 |  |  |  |  | 1041 | 33.796 | 33.796 | regression_coefficient | seconds | 41.507 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137” |  |
| T2_time_fem_vs_male_ITT | robustness | Table S20, col Ass. Time (2), row Treatment x Female | ITT |  | 360.258 |  |  |  |  | 1041 | 30.833 | 30.833 | regression_coefficient | seconds | 28.013 |  |  |  |  |  | p. 69 ✓ “Treatment x Female \| 12.741 \| 30.833 \| 41.309 \| -0.270 \| -0.053 \| 0.069” |  |
| T2_time_fem_vs_male_ITT_weight | robustness | Table S21, col Ass. Time (2), row Treatment x Female | ITT weighted |  | 347.079 |  |  |  |  | 1041 | 10.875 | 10.875 | regression_coefficient | seconds | 29.546 |  |  |  |  |  | p. 70 ✓ “Treatment x Female \| 6.441 \| 10.875 \| 25.519 \| -0.198 \| -0.050 \| 0.059” |  |

*Why T2_time_fem_vs_male_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T2_score_fem_vs_male — In T2, T versus C on grade_gpt4, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_score_fem_vs_male_LATE | main | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female | 2SLS |  | 2.387 |  |  |  |  | 1041 | -0.045 | -0.045 | regression_coefficient | points | 0.208 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137” |  |
| T2_score_fem_vs_male_ITT | robustness | Table S20, col Ass. Score (5), row Treatment x Female | ITT |  | 2.428 |  |  |  |  | 1041 | -0.053 | -0.053 | regression_coefficient | points | 0.137 |  |  |  |  |  | p. 69 ✓ “Treatment x Female \| 12.741 \| 30.833 \| 41.309 \| -0.270 \| -0.053 \| 0.069” |  |
| T2_score_fem_vs_male_ITT_weight | robustness | Table S21, col Ass. Score (5), row Treatment x Female | ITT weighted |  | 2.399 |  |  |  |  | 1041 | -0.050 | -0.05 | regression_coefficient | points | 0.144 |  |  |  |  |  | p. 70 ✓ “Treatment x Female \| 6.441 \| 10.875 \| 25.519 \| -0.198 \| -0.050 \| 0.059” |  |

*Why T2_score_fem_vs_male_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T3_time_fem_vs_male — In T3, T versus C on time_spent, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_time_fem_vs_male_LATE | main | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female | 2SLS |  | 330.498 |  |  |  |  | 1041 | 64.484 | 64.484 | regression_coefficient | seconds | 38.598 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137” |  |
| T3_time_fem_vs_male_ITT | robustness | Table S20, col Comp. Time (3), row Treatment x Female | ITT |  | 322.863 |  |  |  |  | 1041 | 41.309 | 41.309 | regression_coefficient | seconds | 24.471 |  |  |  |  |  | p. 69 ✓ “Treatment x Female \| 12.741 \| 30.833 \| 41.309 \| -0.270 \| -0.053 \| 0.069” |  |
| T3_time_fem_vs_male_ITT_weight | robustness | Table S21, col Comp. Time (3), row Treatment x Female | ITT weighted |  | 313.668 |  |  |  |  | 1041 | 25.519 | 25.519 | regression_coefficient | seconds | 25.883 |  |  |  |  |  | p. 70 ✓ “Treatment x Female \| 6.441 \| 10.875 \| 25.519 \| -0.198 \| -0.050 \| 0.059” |  |

*Why T3_time_fem_vs_male_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T3_score_fem_vs_male — In T3, T versus C on grade_gpt4, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_score_fem_vs_male_LATE | main | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female | 2SLS |  | 1.884 |  |  |  |  | 1041 | 0.137 | 0.137 | regression_coefficient | points | 0.25 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137” |  |
| T3_score_fem_vs_male_ITT | robustness | Table S20, col Comp. Score (6), row Treatment x Female | ITT |  | 2.015 |  |  |  |  | 1041 | 0.069 | 0.069 | regression_coefficient | points | 0.174 |  |  |  |  |  | p. 69 ✓ “Treatment x Female \| 12.741 \| 30.833 \| 41.309 \| -0.270 \| -0.053 \| 0.069” |  |
| T3_score_fem_vs_male_ITT_weight | robustness | Table S21, col Comp. Score (6), row Treatment x Female | ITT weighted |  | 1.954 |  |  |  |  | 1041 | 0.059 | 0.059 | regression_coefficient | points | 0.184 |  |  |  |  |  | p. 70 ✓ “Treatment x Female \| 6.441 \| 10.875 \| 25.519 \| -0.198 \| -0.050 \| 0.059” |  |

*Why T3_score_fem_vs_male_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T1_time_female — In T1, T versus C on time_spent, for Female

*No estimate mapped.*

### T1_score_female — In T1, T versus C on grade_gpt4, for Female

*No estimate mapped.*

### T1_time_male — In T1, T versus C on time_spent, for Male

*No estimate mapped.*

### T1_score_male — In T1, T versus C on grade_gpt4, for Male

*No estimate mapped.*

### T1_time_u40_vs_40p — In T1, T versus C on time_spent, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_time_u40_vs_40p_LATE | main | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 | 2SLS |  | 327.306 |  |  |  |  | 1041 | 36.034 | 36.034 | regression_coefficient | seconds | 29.264 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229” |  |

*Why T1_time_u40_vs_40p_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T1_score_u40_vs_40p — In T1, T versus C on grade_gpt4, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_score_u40_vs_40p_LATE | main | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 | 2SLS |  | 3.036 |  |  |  |  | 1041 | 0.079 | 0.079 | regression_coefficient | points | 0.246 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229” |  |

*Why T1_score_u40_vs_40p_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T2_time_u40_vs_40p — In T2, T versus C on time_spent, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_time_u40_vs_40p_LATE | main | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 | 2SLS |  | 391.692 |  |  |  |  | 1041 | 61.717 | 61.717 | regression_coefficient | seconds | 38.146 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229” |  |

*Why T2_time_u40_vs_40p_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T2_score_u40_vs_40p — In T2, T versus C on grade_gpt4, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_score_u40_vs_40p_LATE | main | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 | 2SLS |  | 2.319 |  |  |  |  | 1041 | -0.010 | -0.01 | regression_coefficient | points | 0.19 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229” |  |

*Why T2_score_u40_vs_40p_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T3_time_u40_vs_40p — In T3, T versus C on time_spent, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_time_u40_vs_40p_LATE | main | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 | 2SLS |  | 334.533 |  |  |  |  | 1041 | 3.525 | 3.525 | regression_coefficient | seconds | 36.502 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229” |  |

*Why T3_time_u40_vs_40p_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T3_score_u40_vs_40p — In T3, T versus C on grade_gpt4, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_score_u40_vs_40p_LATE | main | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 | 2SLS |  | 1.844 |  |  |  |  | 1041 | -0.229 | -0.229 | regression_coefficient | points | 0.236 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229” |  |

*Why T3_score_u40_vs_40p_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T1_time_u40 — In T1, T versus C on time_spent, for Under 40

*No estimate mapped.*

### T1_score_u40 — In T1, T versus C on grade_gpt4, for Under 40

*No estimate mapped.*

### T1_time_40p — In T1, T versus C on time_spent, for 40+

*No estimate mapped.*

### T1_score_40p — In T1, T versus C on grade_gpt4, for 40+

*No estimate mapped.*

### T1_time_u50_vs_50p — In T1, T versus C on time_spent, for Under 50 vs 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_time_u50_vs_50p_LATE | main | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 | 2SLS |  | 359.441 |  |  |  |  | 1041 | 115.879* | 115.879 | regression_coefficient | seconds | 45.201 |  |  |  |  |  | p. 73 ✓ “Used AI × Under 50 \| 115.879* \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220” |  |
| T1_time_u50_vs_50p_ITT | robustness | Table S20, col Email Time (1), row Treatment × Under 50 | ITT |  | 352.451 |  |  |  |  | 1041 | 35.910 | 35.91 | regression_coefficient | seconds | 24.319 |  |  |  |  |  | p. 69 ✓ “Treatment × Under 50 \| 35.910 \| 25.498 \| -1.975 \| 0.381 \| 0.110 \| 0.514*” |  |
| T1_time_u50_vs_50p_ITT_weight | robustness | Table S21, col Email Time (1), row Treatment × Under 50 | ITT weighted |  | 356.261 |  |  |  |  | 1041 | 49.422 | 49.422 | regression_coefficient | seconds | 28.476 |  |  |  |  |  | p. 70 ✓ “Treatment × Under 50 \| 49.422 \| 33.810 \| 6.741 \| 0.372 \| 0.099 \| 0.552*” |  |

*Why T1_time_u50_vs_50p_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T1_score_u50_vs_50p — In T1, T versus C on grade_gpt4, for Under 50 vs 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_score_u50_vs_50p_LATE | main | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 | 2SLS |  | 3.098 |  |  |  |  | 1041 | 0.241 | 0.241 | regression_coefficient | points | 0.379 |  |  |  |  |  | p. 73 ✓ “Used AI × Under 50 \| 115.879* \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220” |  |
| T1_score_u50_vs_50p_ITT | robustness | Table S20, col Email Score (4), row Treatment × Under 50 | ITT |  | 3.13 |  |  |  |  | 1041 | 0.381 | 0.381 | regression_coefficient | points | 0.201 |  |  |  |  |  | p. 69 ✓ “Treatment × Under 50 \| 35.910 \| 25.498 \| -1.975 \| 0.381 \| 0.110 \| 0.514*” |  |
| T1_score_u50_vs_50p_ITT_weight | robustness | Table S21, col Email Score (4), row Treatment × Under 50 | ITT weighted |  | 3.082 |  |  |  |  | 1041 | 0.372 | 0.372 | regression_coefficient | points | 0.235 |  |  |  |  |  | p. 70 ✓ “Treatment × Under 50 \| 49.422 \| 33.810 \| 6.741 \| 0.372 \| 0.099 \| 0.552*” |  |

*Why T1_score_u50_vs_50p_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T1_time_deg_vs_nodeg — In T1, T versus C on time_spent, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_time_deg_vs_nodeg_LATE | main | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree | 2SLS |  | 305.677 |  |  |  |  | 1027 | -11.028 | -11.028 | regression_coefficient | seconds | 36.303 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122” |  |
| T1_time_deg_vs_nodeg_ITT | robustness | Table S20, col Email Time (1), row Treatment x Uni | ITT |  | 301.123 |  |  |  |  | 1027 | -7.644 | -7.644 | regression_coefficient | seconds | 24.451 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| -7.644 \| -33.169 \| -13.461 \| 0.146 \| 0.012 \| 0.030” |  |
| T1_time_deg_vs_nodeg_ITT_weight | robustness | Table S21, col Email Time (1), row Treatment x Uni | ITT weighted |  | 285.749 |  |  |  |  | 1027 | -25.873 | -25.873 | regression_coefficient | seconds | 22.569 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni \| -25.873 \| -68.680** \| -39.357 \| 0.174 \| -0.090 \| -0.117” |  |

*Why T1_time_deg_vs_nodeg_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T1_score_deg_vs_nodeg — In T1, T versus C on grade_gpt4, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_score_deg_vs_nodeg_LATE | main | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree | 2SLS |  | 2.896 |  |  |  |  | 1027 | 0.215 | 0.215 | regression_coefficient | points | 0.303 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122” |  |
| T1_score_deg_vs_nodeg_ITT | robustness | Table S20, col Email Score (4), row Treatment x Uni | ITT |  | 2.936 |  |  |  |  | 1027 | 0.146 | 0.146 | regression_coefficient | points | 0.2 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| -7.644 \| -33.169 \| -13.461 \| 0.146 \| 0.012 \| 0.030” |  |
| T1_score_deg_vs_nodeg_ITT_weight | robustness | Table S21, col Email Score (4), row Treatment x Uni | ITT weighted |  | 2.961 |  |  |  |  | 1027 | 0.174 | 0.174 | regression_coefficient | points | 0.184 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni \| -25.873 \| -68.680** \| -39.357 \| 0.174 \| -0.090 \| -0.117” |  |

*Why T1_score_deg_vs_nodeg_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T2_time_deg_vs_nodeg — In T2, T versus C on time_spent, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_time_deg_vs_nodeg_LATE | main | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree | 2SLS |  | 357.486 |  |  |  |  | 1027 | -55.758 | -55.758 | regression_coefficient | seconds | 46.408 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122” |  |
| T2_time_deg_vs_nodeg_ITT | robustness | Table S20, col Ass. Time (2), row Treatment x Uni | ITT |  | 353.965 |  |  |  |  | 1027 | -33.169 | -33.169 | regression_coefficient | seconds | 32.513 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| -7.644 \| -33.169 \| -13.461 \| 0.146 \| 0.012 \| 0.030” |  |
| T2_time_deg_vs_nodeg_ITT_weight | robustness | Table S21, col Ass. Time (2), row Treatment x Uni | ITT weighted |  | 330.37 |  |  |  |  | 1027 | -68.680** | -68.68 | regression_coefficient | seconds | 29.637 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni \| -25.873 \| -68.680** \| -39.357 \| 0.174 \| -0.090 \| -0.117” |  |

*Why T2_time_deg_vs_nodeg_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T2_score_deg_vs_nodeg — In T2, T versus C on grade_gpt4, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2_score_deg_vs_nodeg_LATE | main | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree | 2SLS |  | 2.291 |  |  |  |  | 1027 | 0.037 | 0.037 | regression_coefficient | points | 0.232 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122” |  |
| T2_score_deg_vs_nodeg_ITT | robustness | Table S20, col Ass. Score (5), row Treatment x Uni | ITT |  | 2.303 |  |  |  |  | 1027 | 0.012 | 0.012 | regression_coefficient | points | 0.159 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| -7.644 \| -33.169 \| -13.461 \| 0.146 \| 0.012 \| 0.030” |  |
| T2_score_deg_vs_nodeg_ITT_weight | robustness | Table S21, col Ass. Score (5), row Treatment x Uni | ITT weighted |  | 2.289 |  |  |  |  | 1027 | -0.090 | -0.09 | regression_coefficient | points | 0.144 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni \| -25.873 \| -68.680** \| -39.357 \| 0.174 \| -0.090 \| -0.117” |  |

*Why T2_score_deg_vs_nodeg_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T3_time_deg_vs_nodeg — In T3, T versus C on time_spent, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_time_deg_vs_nodeg_LATE | main | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree | 2SLS |  | 316.082 |  |  |  |  | 1027 | -14.318 | -14.318 | regression_coefficient | seconds | 47.327 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122” |  |
| T3_time_deg_vs_nodeg_ITT | robustness | Table S20, col Comp. Time (3), row Treatment x Uni | ITT |  | 313.569 |  |  |  |  | 1027 | -13.461 | -13.461 | regression_coefficient | seconds | 28.461 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| -7.644 \| -33.169 \| -13.461 \| 0.146 \| 0.012 \| 0.030” |  |
| T3_time_deg_vs_nodeg_ITT_weight | robustness | Table S21, col Comp. Time (3), row Treatment x Uni | ITT weighted |  | 293.855 |  |  |  |  | 1027 | -39.357 | -39.357 | regression_coefficient | seconds | 25.99 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni \| -25.873 \| -68.680** \| -39.357 \| 0.174 \| -0.090 \| -0.117” |  |

*Why T3_time_deg_vs_nodeg_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T3_score_deg_vs_nodeg — In T3, T versus C on grade_gpt4, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3_score_deg_vs_nodeg_LATE | main | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree | 2SLS |  | 1.758 |  |  |  |  | 1027 | -0.122 | -0.122 | regression_coefficient | points | 0.305 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122” |  |
| T3_score_deg_vs_nodeg_ITT | robustness | Table S20, col Comp. Score (6), row Treatment x Uni | ITT |  | 1.82 |  |  |  |  | 1027 | 0.030 | 0.03 | regression_coefficient | points | 0.201 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| -7.644 \| -33.169 \| -13.461 \| 0.146 \| 0.012 \| 0.030” |  |
| T3_score_deg_vs_nodeg_ITT_weight | robustness | Table S21, col Comp. Score (6), row Treatment x Uni | ITT weighted |  | 1.698 |  |  |  |  | 1027 | -0.117 | -0.117 | regression_coefficient | points | 0.183 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni \| -25.873 \| -68.680** \| -39.357 \| 0.174 \| -0.090 \| -0.117” |  |

*Why T3_score_deg_vs_nodeg_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T1_time_degree — In T1, T versus C on time_spent, for Degree

*No estimate mapped.*

### T1_score_degree — In T1, T versus C on grade_gpt4, for Degree

*No estimate mapped.*

### T1_time_nodegree — In T1, T versus C on time_spent, for No degree

*No estimate mapped.*

### T1_score_nodegree — In T1, T versus C on grade_gpt4, for No degree

*No estimate mapped.*

### T1_time_prof_vs_nonprof — In T1, T versus C on time_spent, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1_time_prof_vs_nonprof_LATE | main | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional | 2SLS |  | 305.279 |  |  |  |  | 1041 | -4.803 | -4.803 | regression_coefficient | seconds | 31.667 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048” |  |
| T1_time_prof_vs_nonprof_ITT | robustness | Table S20, col Email Time (1), row Treatment x Professional | ITT |  | 296.63 |  |  |  |  | 1041 | -7.522 | -7.522 | regression_coefficient | seconds | 20.914 |  |  |  |  |  | p. 69 ✓ “Treatment x Professional \| -7.522 \| -36.356 \| 11.975 \| -0.021 \| 0.054 \| -0.115” |  |
| T1_time_prof_vs_nonprof_ITT_weight | robustness | Table S21, col Email Time (1), row Treatment x Professional | ITT weighted |  | 286.139 |  |  |  |  | 1041 | -17.507 | -17.507 | regression_coefficient | seconds | 20.567 |  |  |  |  |  | p. 70 ✓ “Treatment x Professional \| -17.507 \| -63.466* \| -10.098 \| 0.004 \| 0.050 \| -0.251” |  |

*Why T1_time_prof_vs_nonprof_LATE is the main estimate:* The text explicitly states they estimated the local average treatment effect (LATE) using a 2SLS approach as their main model.

### T1_score_prof_vs_nonprof — In T1, T versus C on grade_gpt4, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_score_prof_vs_nonprof_main | main | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional | 2SLS interaction |  | 2.891 |  |  |  |  | 1041 | -0.095 | -0.095 | interaction | points | 0.266 |  |  |  |  |  | p. 38 ✓ “\| Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048 \|” |  |
| est_T1_score_prof_vs_nonprof_rob | robustness | Table S20, col Email Score (4), row Treatment x Professional | ITT interaction |  | 2.978 |  |  |  |  | 1041 | -0.021 | -0.021 | interaction | points | 0.172 |  |  |  |  |  | p. 69 ✓ “\| Treatment x Professional \| -7.522 \| -36.356 \| 11.975 \| -0.021 \| 0.054 \| -0.115 \|” |  |

*Why est_T1_score_prof_vs_nonprof_main is the main estimate:* LATE interaction models are the main specifications

### T2_time_prof_vs_nonprof — In T2, T versus C on time_spent, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_time_prof_vs_nonprof_main | main | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional | 2SLS interaction |  | 356.749 |  |  |  |  | 1041 | -43.670 | -43.67 | interaction | seconds | 41.413 |  |  |  |  |  | p. 38 ✓ “\| Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048 \|” |  |
| est_T2_time_prof_vs_nonprof_rob | robustness | Table S20, col Ass. Time (2), row Treatment x Professional | ITT interaction |  | 348.861 |  |  |  |  | 1041 | -36.356 | -36.356 | interaction | seconds | 27.934 |  |  |  |  |  | p. 69 ✓ “\| Treatment x Professional \| -7.522 \| -36.356 \| 11.975 \| -0.021 \| 0.054 \| -0.115 \|” |  |

*Why est_T2_time_prof_vs_nonprof_main is the main estimate:* LATE interaction models are the main specifications

### T2_score_prof_vs_nonprof — In T2, T versus C on grade_gpt4, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_score_prof_vs_nonprof_main | main | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional | 2SLS interaction |  | 2.29 |  |  |  |  | 1041 | 0.050 | 0.05 | interaction | points | 0.206 |  |  |  |  |  | p. 38 ✓ “\| Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048 \|” |  |
| est_T2_score_prof_vs_nonprof_rob | robustness | Table S20, col Ass. Score (5), row Treatment x Professional | ITT interaction |  | 2.313 |  |  |  |  | 1041 | 0.054 | 0.054 | interaction | points | 0.136 |  |  |  |  |  | p. 69 ✓ “\| Treatment x Professional \| -7.522 \| -36.356 \| 11.975 \| -0.021 \| 0.054 \| -0.115 \|” |  |

*Why est_T2_score_prof_vs_nonprof_main is the main estimate:* LATE interaction models are the main specifications

### T3_time_prof_vs_nonprof — In T3, T versus C on time_spent, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_time_prof_vs_nonprof_main | main | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional | 2SLS interaction |  | 327.921 |  |  |  |  | 1041 | 12.397 | 12.397 | interaction | seconds | 37.703 |  |  |  |  |  | p. 38 ✓ “\| Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048 \|” |  |
| est_T3_time_prof_vs_nonprof_rob | robustness | Table S20, col Comp. Time (3), row Treatment x Professional | ITT interaction |  | 324.318 |  |  |  |  | 1041 | 11.975 | 11.975 | interaction | seconds | 24.44 |  |  |  |  |  | p. 69 ✓ “\| Treatment x Professional \| -7.522 \| -36.356 \| 11.975 \| -0.021 \| 0.054 \| -0.115 \|” |  |

*Why est_T3_time_prof_vs_nonprof_main is the main estimate:* LATE interaction models are the main specifications

### T3_score_prof_vs_nonprof — In T3, T versus C on grade_gpt4, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_score_prof_vs_nonprof_main | main | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional | 2SLS interaction |  | 1.775 |  |  |  |  | 1041 | -0.048 | -0.048 | interaction | points | 0.243 |  |  |  |  |  | p. 38 ✓ “\| Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048 \|” |  |
| est_T3_score_prof_vs_nonprof_rob | robustness | Table S20, col Comp. Score (6), row Treatment x Professional | ITT interaction |  | 1.846 |  |  |  |  | 1041 | -0.115 | -0.115 | interaction | points | 0.173 |  |  |  |  |  | p. 69 ✓ “\| Treatment x Professional \| -7.522 \| -36.356 \| 11.975 \| -0.021 \| 0.054 \| -0.115 \|” |  |

*Why est_T3_score_prof_vs_nonprof_main is the main estimate:* LATE interaction models are the main specifications

### T1_time_prof — In T1, T versus C on time_spent, for Professional

*No estimate mapped.*

### T1_score_prof — In T1, T versus C on grade_gpt4, for Professional

*No estimate mapped.*

### T1_time_nonprof — In T1, T versus C on time_spent, for Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_time_nonprof_main | main | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS effect for non-professionals (base term in interaction) |  | 305.279 |  |  |  |  | 1041 | -131.182*** | -131.182 | regression_coefficient | seconds | 26.415 |  |  | *** |  |  | p. 38 ✓ “\| Used AI \| -131.182*** \| -205.098*** \| -109.294*** \| 1.324*** \| 0.604*** \| 2.161*** \|” |  |
| est_T1_time_nonprof_rob | robustness | Table S20, col Email Time (1), row Treatment | ITT effect for non-professionals (base term) |  | 296.63 |  |  |  |  | 1041 | -84.341*** | -84.341 | regression_coefficient | seconds | 17.176 |  |  | *** |  |  | p. 69 ✓ “\| Treatment \| -84.341*** \| -132.305*** \| -71.796*** \| 0.851*** \| 0.389*** \| 1.420*** \|” |  |

*Why est_T1_time_nonprof_main is the main estimate:* LATE effect corresponds to base term in interaction

### T1_score_nonprof — In T1, T versus C on grade_gpt4, for Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_score_nonprof_main | main | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI | 2SLS effect for non-professionals (base term in interaction) |  | 2.891 |  |  |  |  | 1041 | 1.324*** | 1.324 | regression_coefficient | points | 0.222 |  |  | *** |  |  | p. 38 ✓ “\| Used AI \| -131.182*** \| -205.098*** \| -109.294*** \| 1.324*** \| 0.604*** \| 2.161*** \|” |  |
| est_T1_score_nonprof_rob | robustness | Table S20, col Email Score (4), row Treatment | ITT effect for non-professionals (base term) |  | 2.978 |  |  |  |  | 1041 | 0.851*** | 0.851 | regression_coefficient | points | 0.141 |  |  | *** |  |  | p. 69 ✓ “\| Treatment \| -84.341*** \| -132.305*** \| -71.796*** \| 0.851*** \| 0.389*** \| 1.420*** \|” |  |

*Why est_T1_score_nonprof_main is the main estimate:* LATE effect corresponds to base term in interaction

### T1_ai_use_mobile — In T1, T versus C on ai_use, for Mobile device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_ai_use_mobile_main | main | Table S12, col Mobile device, row AI: Yes | Cross-classification of treatment group by type of device |  | 5.0 |  |  | 75.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “\| AI: Yes \| 19 (5%) \| 22 (15%) \| 258 (75%) \| 116 (73%) \|” |  |

*Why est_T1_ai_use_mobile_main is the main estimate:* Descriptive comparison of levels

### T1_ai_use_other — In T1, T versus C on ai_use, for Other device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_ai_use_other_main | main | Table S12, col Other device, row AI: Yes | Cross-classification of treatment group by type of device |  | 15.0 |  |  | 73.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “\| AI: Yes \| 19 (5%) \| 22 (15%) \| 258 (75%) \| 116 (73%) \|” |  |

*Why est_T1_ai_use_other_main is the main estimate:* Descriptive comparison of levels

### T1_ai_use_15_35 — In T1, T versus C on ai_use, for 15 - 35

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_ai_use_15_35_main | main | Table S16, col Control Non-complier / Treatment Complier, row 15 - 35 | Cross-classification of age by treatment group and compliance status |  | 12.0 |  |  | 84.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “\|  \| 15 - 35 \| 186 (88%) \| 26 (12%) \| 159 (84%) \| 31 (16%) \|” |  |

*Why est_T1_ai_use_15_35_main is the main estimate:* Descriptive comparison of levels

### T1_ai_use_36_50 — In T1, T versus C on ai_use, for 36 - 50

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_ai_use_36_50_main | main | Table S16, col Control Non-complier / Treatment Complier, row 36 - 50 | Cross-classification of age by treatment group and compliance status |  | 5.0 |  |  | 75.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “\|  \| 36 - 50 \| 219 (95%) \| 12 (5%) \| 163 (75%) \| 53 (25%) \|” |  |

*Why est_T1_ai_use_36_50_main is the main estimate:* Descriptive comparison of levels

### T1_ai_use_51p — In T1, T versus C on ai_use, for 51+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_ai_use_51p_main | main | Table S16, col Control Non-complier / Treatment Complier, row 51+ | Cross-classification of age by treatment group and compliance status |  | 3.0 |  |  | 53.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “\|  \| 51+ \| 91 (97%) \| 3 (3%) \| 52 (53%) \| 46 (47%) \|” |  |

*Why est_T1_ai_use_51p_main is the main estimate:* Descriptive comparison of levels

### T1_time_compliers — In T1, T versus C on time_spent, for Compliers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_time_compliers_main | main | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment | OLS excluding non-compliers |  | 312.072 |  |  |  |  | 870 | -116.245*** | -116.245 | regression_coefficient | seconds | 10.466 |  |  | *** |  |  | p. 68 ✓ “\| Treatment \| -116.245*** \| -211.197*** \| -88.204*** \| 1.061*** \| 0.601*** \| 1.989*** \|” |  |

*Why est_T1_time_compliers_main is the main estimate:* Unconditional treatment effects excluding non-compliers is the specification

### T1_score_compliers — In T1, T versus C on grade_gpt4, for Compliers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_score_compliers_main | main | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Score (4), row Treatment | OLS excluding non-compliers |  | 3.147 |  |  |  |  | 870 | 1.061*** | 1.061 | regression_coefficient | points | 0.084 |  |  | *** |  |  | p. 68 ✓ “\| Treatment \| -116.245*** \| -211.197*** \| -88.204*** \| 1.061*** \| 0.601*** \| 1.989*** \|” |  |

*Why est_T1_score_compliers_main is the main estimate:* Unconditional treatment effects excluding non-compliers is the specification

### T1_time_noncompliers — In T1, T versus C on time_spent, for Non-compliers

*No estimate mapped.*

### T1_score_noncompliers — In T1, T versus C on grade_gpt4, for Non-compliers

*No estimate mapped.*

### T1_cv_professionals — In T1, T versus C on grade_cv, for Professionals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_cv_professionals_main | main | Table S18, panel Professionals, row Email | Coefficient of variation of task quality |  | 36.407 |  |  | 34.072 |  |  |  |  |  |  |  |  | 0.171 |  | 1.142 |  | p. 67 ✓ “\|  \| Email \| 34.072 \| 36.407 \| 1.142 \| 0.171 \| 39.7 \|” |  |

*Why est_T1_cv_professionals_main is the main estimate:* Descriptive comparison of CVs

### T1_cv_managers — In T1, T versus C on grade_cv, for Managers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_cv_managers_main | main | Table S18, panel Managers, row Email | Coefficient of variation of task quality |  | 37.462 |  |  | 37.391 |  |  |  |  |  |  |  |  | 0.492 |  | 1.003 |  | p. 67 ✓ “\|  \| Email \| 37.391 \| 37.462 \| 1.003 \| 0.492 \| 27.7 \|” |  |

*Why est_T1_cv_managers_main is the main estimate:* Descriptive comparison of CVs

### T1_cv_clerical — In T1, T versus C on grade_cv, for Clerical & Service

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_cv_clerical_main | main | Table S18, panel Clerical & Service, row Email | Coefficient of variation of task quality |  | 39.273 |  |  | 31.771 |  |  |  |  |  |  |  |  | 0.013 |  | 1.528 |  | p. 67 ✓ “\|  \| Email \| 31.771 \| 39.273 \| 1.528 \| 0.013 \| 22.6 \|” |  |

*Why est_T1_cv_clerical_main is the main estimate:* Descriptive comparison of CVs

### T1_cv_manual — In T1, T versus C on grade_cv, for Manual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_cv_manual_main | main | Table S18, panel Manual, row Email | Coefficient of variation of task quality |  | 46.716 |  |  | 60.384 |  |  |  |  |  |  |  |  | 0.1 |  | 1.671 |  | p. 67 ✓ “\|  \| Email \| 60.384 \| 46.716 \| 1.671 \| 0.100 \| 6.4 \|” |  |

*Why est_T1_cv_manual_main is the main estimate:* Descriptive comparison of CVs

### T1_cv_other — In T1, T versus C on grade_cv, for Other

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_cv_other_main | main | Table S18, panel Other, row Email | Coefficient of variation of task quality |  | 46.81 |  |  | 25.59 |  |  |  |  |  |  |  |  | 0.009 |  | 3.346 |  | p. 67 ✓ “\|  \| Email \| 25.590 \| 46.810 \| 3.346 \| 0.009 \| 3.7 \|” |  |

*Why est_T1_cv_other_main is the main estimate:* Descriptive comparison of CVs

### Estimands without a number

- T1_time_freq: Figure 4 displays the results for frequent users in the email task, but no numbers are printed in the figure and the text only mentions the point estimates for the assessment and comprehension tasks.
- T1_score_freq: Figure 4 displays the results for frequent users in the email task, but no numbers are printed in the figure and the text only mentions the point estimates for the assessment and comprehension tasks.
- T1_time_female: Figure 6 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_score_female: Figure 7 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_time_male: Figure 6 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_score_male: Figure 7 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_time_u40: Figure 6 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_score_u40: Figure 7 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_time_40p: Figure 6 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_score_40p: Figure 7 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_time_degree: Figure 6 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_score_degree: Figure 7 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_time_nodegree: Figure 6 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_score_nodegree: Figure 7 plots subgroup margins but explicitly prints no numerical effect sizes.
- T1_time_prof: Figure 6 shows point estimates for the Professional subgroup, but no numbers are printed for them in the text or tables.
- T1_score_prof: Figure 7 shows point estimates for the Professional subgroup, but no numbers are printed for them in the text or tables.
- T1_time_noncompliers: Figure S7 shows predicted values for non-compliers, but no effect sizes or exact numbers are printed.
- T1_score_noncompliers: Figure S7 shows predicted values for non-compliers, but no effect sizes or exact numbers are printed.

### Effect estimates in the exhibits that belong to no estimand

- Table S10, Rows GPT-4 and R2: Treatment effect on GPT-4 and R2 scores in the inter-coder subsample
- Table S12, Rows Mean score (SD): Treatment effect on task scores by device type
- Table S17, Rows Sample 1 to Sample 6: Treatment effect on AI detection scores in sub-samples
- Table S19, Panel B: ITT interaction with compliance

*Pass c was asked in 3 request(s) of 32, 32, 23 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 10 ✓) |
| identification_strategy | "random_assignment" |
| experimental_design | "across_person" (p. 10 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data", "worker_household_survey"] (p. 10 ✓) |
| period_start_year | 2023 (p. 10 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 10 ✓) |
| period_end_month | 7 |
| sample_size | 1041 (p. 2 ✓) |
| preregistered | "yes" (p. 10 ✓) |
| preregistration_id | "https://osf.io/dgh2u/?view_only=f30331b363c64ab883d9f76ae0565c68" (p. 9 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 10 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Improve email addressing a hypothetical workplace dispute" |
| task_label | "writing_editing" (p. 11 ✓) |
| soc_major_group | "43" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 10 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 537 (p. 9 ✓) |
| arm_description | "Instructed to complete the survey without using ChatGPT." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 10 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 10 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "Incentivized or encouraged to use ChatGPT." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Evaluate persuasiveness of two texts presenting opposing views" |
| task_label | "evaluating_classifying" (p. 11 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 10 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 537 (p. 9 ✓) |
| arm_description | "Instructed to complete the survey without using ChatGPT." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 10 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 10 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "Incentivized or encouraged to use ChatGPT." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Answer questions about a complex text" |
| task_label | "finding_information" (p. 11 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✓) |
| task_structure | "closed" (p. 11 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 10 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 537 (p. 9 ✓) |
| arm_description | "Instructed to complete the survey without using ChatGPT." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 10 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 10 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "Incentivized or encouraged to use ChatGPT." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 178 result row(s) (69 reference-arm rows, 138 marked main). Quotes found: 391/391.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time to complete the task | full sample |  | reference | ✓ |  | 314.465 |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time to complete the task | full sample |  | main | ✓ |  |  |  | -134.010*** | 14.548 | *** | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time to complete the task | full sample |  | robustness |  |  |  |  | -89.212*** | 9.79 | *** | Table S19, panel Panel A: Unconditional treatment effects, col Email Time (1), row Treatment |
| T1 | T1 | C | Time to complete the task | full sample |  | robustness |  |  | 182.4 |  |  |  |  | Table S11, col Treatment, row Median time |
| T1 | C |  | Answer quality (graded by GPT-4) | full sample |  | reference | ✓ |  | 2.982 |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality (graded by GPT-4) | full sample |  | main | ✓ |  |  |  | 1.262*** | 0.122 | *** | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality (graded by GPT-4) | full sample |  | robustness |  |  | 3.9 | 1.4 |  |  |  | Table S11, col Treatment, row Mean score (SD) |
| T1 | C |  | Within-task variation in grades | full sample |  | reference | ✓ |  | 38.344 |  |  |  |  | Table 2, col CV Treated, row Email |
| T1 | T1 | C | Within-task variation in grades | full sample |  | main | ✓ |  | 36.227 |  |  |  | 0.098 | Table 2, col CV Treated, row Email |
| T1 | C |  | Self-reported ChatGPT use | full sample |  | reference | ✓ |  | 0.076 |  |  |  |  | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | T1 | C | Self-reported ChatGPT use | full sample |  | main | ✓ |  |  |  | 0.666*** | 0.022 | *** | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | C |  | Turnitin AI detection score | full sample |  | reference | ✓ |  | 86.7 |  |  |  |  | Table S17, col Treat., row Mean |
| T1 | T1 | C | Turnitin AI detection score | full sample |  | main | ✓ |  | 97.8 |  |  |  |  | Table S17, col Treat., row Mean |
| T1 | C |  | Answer quality (graded by human R1) | full sample |  | reference | ✓ |  | 3.1 | 1.0 |  |  |  | Table S10, col C, row R1 |
| T1 | T1 | C | Answer quality (graded by human R1) | full sample |  | main | ✓ |  | 4.0 | 1.2 | 0.9 |  |  | Table S10, col C, row R1 |
| T1 | C |  | Inter-coder reliability | full sample |  | reference | ✓ |  | 0.545 |  |  |  |  | Table S9, col T, row Email |
| T1 | T1 | C | Inter-coder reliability | full sample |  | main | ✓ |  | 0.764 |  |  |  |  | Table S9, col T, row Email |
| T1 | C |  | Time to complete the task | Frequent vs Infrequent |  | reference | ✓ |  | 316.339 |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | T1 | C | Time to complete the task | Frequent vs Infrequent |  | main | ✓ |  |  |  | 17.484 | 32.306 |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | T1 | C | Time to complete the task | Frequent vs Infrequent |  | robustness |  |  |  |  | 1.307 | 21.64 |  | Table S20, col Email Time (1), row Treatment x GPT frequent |
| T1 | C |  | Answer quality (graded by GPT-4) | Frequent vs Infrequent |  | reference | ✓ |  | 3.07 |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Frequent vs Infrequent |  | main | ✓ |  |  |  | 0.006 | 0.27 |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user |
| T1 | C |  | Time to complete the task | Infrequent |  | reference | ✓ |  | 316.339 |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time to complete the task | Infrequent |  | main | ✓ |  |  |  | -139.413*** | 18.965 | *** | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | C |  | Answer quality (graded by GPT-4) | Infrequent |  | reference | ✓ |  | 3.07 |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Infrequent |  | main | ✓ |  |  |  | 1.334*** | 0.158 | *** | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | C |  | Time to complete the task | Female vs Male |  | reference | ✓ |  | 315.145 |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | T1 | C | Time to complete the task | Female vs Male |  | main | ✓ |  |  |  | 23.157 | 30.79 |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | T1 | C | Time to complete the task | Female vs Male |  | robustness |  |  |  |  | 12.741 | 20.959 |  | Table S20, col Email Time (1), row Treatment x Female |
| T1 | C |  | Answer quality (graded by GPT-4) | Female vs Male |  | reference | ✓ |  | 2.877 |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Female vs Male |  | main | ✓ |  |  |  | -0.441 | 0.26 |  | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Female vs Male |  | robustness |  |  |  |  | -0.270 | 0.173 |  | Table S20, col Email Score (4), row Treatment x Female |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Female vs Male |  | robustness |  |  |  |  | -0.198 | 0.184 |  | Table S21, col Email Score (4), row Treatment x Female |
| T1 | C |  | Time to complete the task | Under 40 vs 40+ |  | reference | ✓ |  | 327.306 |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | T1 | C | Time to complete the task | Under 40 vs 40+ |  | main | ✓ |  |  |  | 36.034 | 29.264 |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | C |  | Answer quality (graded by GPT-4) | Under 40 vs 40+ |  | reference | ✓ |  | 3.036 |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Under 40 vs 40+ |  | main | ✓ |  |  |  | 0.079 | 0.246 |  | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 |
| T1 | C |  | Time to complete the task | Under 50 vs 50+ |  | reference | ✓ |  | 359.441 |  |  |  |  | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 |
| T1 | T1 | C | Time to complete the task | Under 50 vs 50+ |  | main | ✓ |  |  |  | 115.879* | 45.201 |  | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 |
| T1 | T1 | C | Time to complete the task | Under 50 vs 50+ |  | robustness |  |  |  |  | 35.910 | 24.319 |  | Table S20, col Email Time (1), row Treatment × Under 50 |
| T1 | T1 | C | Time to complete the task | Under 50 vs 50+ |  | robustness |  |  |  |  | 49.422 | 28.476 |  | Table S21, col Email Time (1), row Treatment × Under 50 |
| T1 | C |  | Answer quality (graded by GPT-4) | Under 50 vs 50+ |  | reference | ✓ |  | 3.098 |  |  |  |  | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.241 | 0.379 |  | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.381 | 0.201 |  | Table S20, col Email Score (4), row Treatment × Under 50 |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.372 | 0.235 |  | Table S21, col Email Score (4), row Treatment × Under 50 |
| T1 | C |  | Time to complete the task | Degree vs No degree |  | reference | ✓ |  | 305.677 |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | T1 | C | Time to complete the task | Degree vs No degree |  | main | ✓ |  |  |  | -11.028 | 36.303 |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | T1 | C | Time to complete the task | Degree vs No degree |  | robustness |  |  |  |  | -7.644 | 24.451 |  | Table S20, col Email Time (1), row Treatment x Uni |
| T1 | T1 | C | Time to complete the task | Degree vs No degree |  | robustness |  |  |  |  | -25.873 | 22.569 |  | Table S21, col Email Time (1), row Treatment x Uni |
| T1 | C |  | Answer quality (graded by GPT-4) | Degree vs No degree |  | reference | ✓ |  | 2.896 |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Degree vs No degree |  | main | ✓ |  |  |  | 0.215 | 0.303 |  | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Degree vs No degree |  | robustness |  |  |  |  | 0.146 | 0.2 |  | Table S20, col Email Score (4), row Treatment x Uni |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Degree vs No degree |  | robustness |  |  |  |  | 0.174 | 0.184 |  | Table S21, col Email Score (4), row Treatment x Uni |
| T1 | C |  | Time to complete the task | Professional vs Non-professional |  | reference | ✓ |  | 305.279 |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | T1 | C | Time to complete the task | Professional vs Non-professional |  | main | ✓ |  |  |  | -4.803 | 31.667 |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | T1 | C | Time to complete the task | Professional vs Non-professional |  | robustness |  |  |  |  | -7.522 | 20.914 |  | Table S20, col Email Time (1), row Treatment x Professional |
| T1 | T1 | C | Time to complete the task | Professional vs Non-professional |  | robustness |  |  |  |  | -17.507 | 20.567 |  | Table S21, col Email Time (1), row Treatment x Professional |
| T1 | C |  | Answer quality (graded by GPT-4) | Professional vs Non-professional |  | reference | ✓ |  | 2.891 |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Professional vs Non-professional |  | main | ✓ |  |  |  | -0.095 | 0.266 |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Professional vs Non-professional |  | robustness |  |  |  |  | -0.021 | 0.172 |  | Table S20, col Email Score (4), row Treatment x Professional |
| T1 | C |  | Time to complete the task | Non-professional |  | reference | ✓ |  | 305.279 |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time to complete the task | Non-professional |  | main | ✓ |  |  |  | -131.182*** | 26.415 | *** | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time to complete the task | Non-professional |  | robustness |  |  |  |  | -84.341*** | 17.176 | *** | Table S20, col Email Time (1), row Treatment |
| T1 | C |  | Answer quality (graded by GPT-4) | Non-professional |  | reference | ✓ |  | 2.891 |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Non-professional |  | main | ✓ |  |  |  | 1.324*** | 0.222 | *** | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Non-professional |  | robustness |  |  |  |  | 0.851*** | 0.141 | *** | Table S20, col Email Score (4), row Treatment |
| T1 | C |  | Self-reported ChatGPT use | Mobile device |  | reference | ✓ |  | 5.0 |  |  |  |  | Table S12, col Mobile device, row AI: Yes |
| T1 | T1 | C | Self-reported ChatGPT use | Mobile device |  | main | ✓ |  | 75.0 |  |  |  |  | Table S12, col Mobile device, row AI: Yes |
| T1 | C |  | Self-reported ChatGPT use | Other device |  | reference | ✓ |  | 15.0 |  |  |  |  | Table S12, col Other device, row AI: Yes |
| T1 | T1 | C | Self-reported ChatGPT use | Other device |  | main | ✓ |  | 73.0 |  |  |  |  | Table S12, col Other device, row AI: Yes |
| T1 | C |  | Self-reported ChatGPT use | 15 - 35 |  | reference | ✓ |  | 12.0 |  |  |  |  | Table S16, col Control Non-complier / Treatment Complier, row 15 - 35 |
| T1 | T1 | C | Self-reported ChatGPT use | 15 - 35 |  | main | ✓ |  | 84.0 |  |  |  |  | Table S16, col Control Non-complier / Treatment Complier, row 15 - 35 |
| T1 | C |  | Self-reported ChatGPT use | 36 - 50 |  | reference | ✓ |  | 5.0 |  |  |  |  | Table S16, col Control Non-complier / Treatment Complier, row 36 - 50 |
| T1 | T1 | C | Self-reported ChatGPT use | 36 - 50 |  | main | ✓ |  | 75.0 |  |  |  |  | Table S16, col Control Non-complier / Treatment Complier, row 36 - 50 |
| T1 | C |  | Self-reported ChatGPT use | 51+ |  | reference | ✓ |  | 3.0 |  |  |  |  | Table S16, col Control Non-complier / Treatment Complier, row 51+ |
| T1 | T1 | C | Self-reported ChatGPT use | 51+ |  | main | ✓ |  | 53.0 |  |  |  |  | Table S16, col Control Non-complier / Treatment Complier, row 51+ |
| T1 | C |  | Time to complete the task | Compliers |  | reference | ✓ |  | 312.072 |  |  |  |  | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment |
| T1 | T1 | C | Time to complete the task | Compliers |  | main | ✓ |  |  |  | -116.245*** | 10.466 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment |
| T1 | C |  | Answer quality (graded by GPT-4) | Compliers |  | reference | ✓ |  | 3.147 |  |  |  |  | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Score (4), row Treatment |
| T1 | T1 | C | Answer quality (graded by GPT-4) | Compliers |  | main | ✓ |  |  |  | 1.061*** | 0.084 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Score (4), row Treatment |
| T1 | C |  | Within-task variation in grades | Professionals |  | reference | ✓ |  | 36.407 |  |  |  |  | Table S18, panel Professionals, row Email |
| T1 | T1 | C | Within-task variation in grades | Professionals |  | main | ✓ |  | 34.072 |  |  |  | 0.171 | Table S18, panel Professionals, row Email |
| T1 | C |  | Within-task variation in grades | Managers |  | reference | ✓ |  | 37.462 |  |  |  |  | Table S18, panel Managers, row Email |
| T1 | T1 | C | Within-task variation in grades | Managers |  | main | ✓ |  | 37.391 |  |  |  | 0.492 | Table S18, panel Managers, row Email |
| T1 | C |  | Within-task variation in grades | Clerical & Service |  | reference | ✓ |  | 39.273 |  |  |  |  | Table S18, panel Clerical & Service, row Email |
| T1 | T1 | C | Within-task variation in grades | Clerical & Service |  | main | ✓ |  | 31.771 |  |  |  | 0.013 | Table S18, panel Clerical & Service, row Email |
| T1 | C |  | Within-task variation in grades | Manual |  | reference | ✓ |  | 46.716 |  |  |  |  | Table S18, panel Manual, row Email |
| T1 | T1 | C | Within-task variation in grades | Manual |  | main | ✓ |  | 60.384 |  |  |  | 0.1 | Table S18, panel Manual, row Email |
| T1 | C |  | Within-task variation in grades | Other |  | reference | ✓ |  | 46.81 |  |  |  |  | Table S18, panel Other, row Email |
| T1 | T1 | C | Within-task variation in grades | Other |  | main | ✓ |  | 25.59 |  |  |  | 0.009 | Table S18, panel Other, row Email |
| T2 | C |  | Time to complete the task | full sample |  | reference | ✓ |  | 368.981 |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Time to complete the task | full sample |  | main | ✓ |  |  |  | -234.902*** | 18.99 | *** | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | C |  | Answer quality (graded by GPT-4) | full sample |  | reference | ✓ |  | 2.392 |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Answer quality (graded by GPT-4) | full sample |  | main | ✓ |  |  |  | 0.645*** | 0.095 | *** | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | C |  | Within-task variation in grades | full sample |  | reference | ✓ |  | 35.552 |  |  |  |  | Table 2, col CV Treated, row Assessment |
| T2 | T1 | C | Within-task variation in grades | full sample |  | main | ✓ |  | 41.525 |  |  |  | 0.0 | Table 2, col CV Treated, row Assessment |
| T2 | C |  | Self-reported ChatGPT use | full sample |  | reference | ✓ |  | 0.056 |  |  |  |  | Table S1, panel Panel B: First stage, col Ass. Time (2), row Treatment |
| T2 | T1 | C | Self-reported ChatGPT use | full sample |  | main | ✓ |  |  |  | 0.668*** | 0.022 | *** | Table S1, panel Panel B: First stage, col Ass. Time (2), row Treatment |
| T2 | C |  | Turnitin AI detection score | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table S17, col Treat., row Mean |
| T2 | T1 | C | Turnitin AI detection score | full sample |  | main | ✓ |  | 25.2 |  |  |  |  | Table S17, col Treat., row Mean |
| T2 | C |  | Answer quality (graded by human R1) | full sample |  | reference | ✓ |  | 2.8 | 1.4 |  |  |  | Table S10, col C, row R1 |
| T2 | T1 | C | Answer quality (graded by human R1) | full sample |  | main | ✓ |  | 3.1 | 1.2 | 0.3 |  |  | Table S10, col C, row R1 |
| T2 | C |  | Inter-coder reliability | full sample |  | reference | ✓ |  | 0.784 |  |  |  |  | Table S9, col T, row Assessment |
| T2 | T1 | C | Inter-coder reliability | full sample |  | main | ✓ |  | 0.67 |  |  |  |  | Table S9, col T, row Assessment |
| T2 | C |  | Time to complete the task | Frequent vs Infrequent |  | reference | ✓ |  | 365.287 |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user |
| T2 | T1 | C | Time to complete the task | Frequent vs Infrequent |  | main | ✓ |  |  |  | -19.931 | 42.51 |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user |
| T2 | C |  | Answer quality (graded by GPT-4) | Frequent vs Infrequent |  | reference | ✓ |  | 2.457 |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user |
| T2 | T1 | C | Answer quality (graded by GPT-4) | Frequent vs Infrequent |  | main | ✓ |  |  |  | 0.623** | 0.214 | ** | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user |
| T2 | C |  | Time to complete the task | Female vs Male |  | reference | ✓ |  | 375.628 |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female |
| T2 | T1 | C | Time to complete the task | Female vs Male |  | main | ✓ |  |  |  | 33.796 | 41.507 |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female |
| T2 | T1 | C | Time to complete the task | Female vs Male |  | robustness |  |  |  |  | 30.833 | 28.013 |  | Table S20, col Ass. Time (2), row Treatment x Female |
| T2 | T1 | C | Time to complete the task | Female vs Male |  | robustness |  |  |  |  | 10.875 | 29.546 |  | Table S21, col Ass. Time (2), row Treatment x Female |
| T2 | C |  | Answer quality (graded by GPT-4) | Female vs Male |  | reference | ✓ |  | 2.387 |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female |
| T2 | T1 | C | Answer quality (graded by GPT-4) | Female vs Male |  | main | ✓ |  |  |  | -0.045 | 0.208 |  | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female |
| T2 | T1 | C | Answer quality (graded by GPT-4) | Female vs Male |  | robustness |  |  |  |  | -0.053 | 0.137 |  | Table S20, col Ass. Score (5), row Treatment x Female |
| T2 | T1 | C | Answer quality (graded by GPT-4) | Female vs Male |  | robustness |  |  |  |  | -0.050 | 0.144 |  | Table S21, col Ass. Score (5), row Treatment x Female |
| T2 | C |  | Time to complete the task | Under 40 vs 40+ |  | reference | ✓ |  | 391.692 |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 |
| T2 | T1 | C | Time to complete the task | Under 40 vs 40+ |  | main | ✓ |  |  |  | 61.717 | 38.146 |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 |
| T2 | C |  | Answer quality (graded by GPT-4) | Under 40 vs 40+ |  | reference | ✓ |  | 2.319 |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 |
| T2 | T1 | C | Answer quality (graded by GPT-4) | Under 40 vs 40+ |  | main | ✓ |  |  |  | -0.010 | 0.19 |  | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 |
| T2 | C |  | Time to complete the task | Degree vs No degree |  | reference | ✓ |  | 357.486 |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree |
| T2 | T1 | C | Time to complete the task | Degree vs No degree |  | main | ✓ |  |  |  | -55.758 | 46.408 |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree |
| T2 | T1 | C | Time to complete the task | Degree vs No degree |  | robustness |  |  |  |  | -33.169 | 32.513 |  | Table S20, col Ass. Time (2), row Treatment x Uni |
| T2 | T1 | C | Time to complete the task | Degree vs No degree |  | robustness |  |  |  |  | -68.680** | 29.637 |  | Table S21, col Ass. Time (2), row Treatment x Uni |
| T2 | C |  | Answer quality (graded by GPT-4) | Degree vs No degree |  | reference | ✓ |  | 2.291 |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree |
| T2 | T1 | C | Answer quality (graded by GPT-4) | Degree vs No degree |  | main | ✓ |  |  |  | 0.037 | 0.232 |  | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree |
| T2 | T1 | C | Answer quality (graded by GPT-4) | Degree vs No degree |  | robustness |  |  |  |  | 0.012 | 0.159 |  | Table S20, col Ass. Score (5), row Treatment x Uni |
| T2 | T1 | C | Answer quality (graded by GPT-4) | Degree vs No degree |  | robustness |  |  |  |  | -0.090 | 0.144 |  | Table S21, col Ass. Score (5), row Treatment x Uni |
| T2 | C |  | Time to complete the task | Professional vs Non-professional |  | reference | ✓ |  | 356.749 |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional |
| T2 | T1 | C | Time to complete the task | Professional vs Non-professional |  | main | ✓ |  |  |  | -43.670 | 41.413 |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional |
| T2 | T1 | C | Time to complete the task | Professional vs Non-professional |  | robustness |  |  |  |  | -36.356 | 27.934 |  | Table S20, col Ass. Time (2), row Treatment x Professional |
| T2 | C |  | Answer quality (graded by GPT-4) | Professional vs Non-professional |  | reference | ✓ |  | 2.29 |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional |
| T2 | T1 | C | Answer quality (graded by GPT-4) | Professional vs Non-professional |  | main | ✓ |  |  |  | 0.050 | 0.206 |  | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional |
| T2 | T1 | C | Answer quality (graded by GPT-4) | Professional vs Non-professional |  | robustness |  |  |  |  | 0.054 | 0.136 |  | Table S20, col Ass. Score (5), row Treatment x Professional |
| T3 | C |  | Time to complete the task | full sample |  | reference | ✓ |  | 323.082 |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time to complete the task | full sample |  | main | ✓ |  |  |  | -101.230*** | 17.993 | *** | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | C |  | Answer quality (graded by GPT-4) | full sample |  | reference | ✓ |  | 1.909 |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality (graded by GPT-4) | full sample |  | main | ✓ |  |  |  | 2.137*** | 0.117 | *** | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | C |  | Within-task variation in grades | full sample |  | reference | ✓ |  | 50.028 |  |  |  |  | Table 2, col CV Treated, row Comprehension |
| T3 | T1 | C | Within-task variation in grades | full sample |  | main | ✓ |  | 46.412 |  |  |  | 0.044 | Table 2, col CV Treated, row Comprehension |
| T3 | C |  | Self-reported ChatGPT use | full sample |  | reference | ✓ |  | 0.056 |  |  |  |  | Table S1, panel Panel B: First stage, col Comp. Time (3), row Treatment |
| T3 | T1 | C | Self-reported ChatGPT use | full sample |  | main | ✓ |  |  |  | 0.631*** | 0.023 | *** | Table S1, panel Panel B: First stage, col Comp. Time (3), row Treatment |
| T3 | C |  | Turnitin AI detection score | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table S17, col Treat., row Mean |
| T3 | T1 | C | Turnitin AI detection score | full sample |  | main | ✓ |  | 13.5 |  |  |  |  | Table S17, col Treat., row Mean |
| T3 | C |  | Answer quality (graded by human R1) | full sample |  | reference | ✓ |  | 2.4 |  |  |  |  | Table S10, col C, row R1 |
| T3 | T1 | C | Answer quality (graded by human R1) | full sample |  | main | ✓ |  | 3.5 |  | 1.1 |  |  | Table S10, col C, row R1 |
| T3 | C |  | Inter-coder reliability | full sample |  | reference | ✓ |  | 0.883 |  |  |  |  | Table S9, col T, row Comprehension |
| T3 | T1 | C | Inter-coder reliability | full sample |  | main | ✓ |  | 0.958 |  |  |  |  | Table S9, col T, row Comprehension |
| T3 | C |  | Time to complete the task | Frequent vs Infrequent |  | reference | ✓ |  | 322.157 |  |  |  |  | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user |
| T3 | T1 | C | Time to complete the task | Frequent vs Infrequent |  | main | ✓ |  |  |  | -17.493 | 40.234 |  | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user |
| T3 | C |  | Answer quality (graded by GPT-4) | Frequent vs Infrequent |  | reference | ✓ |  | 2.015 |  |  |  |  | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user |
| T3 | T1 | C | Answer quality (graded by GPT-4) | Frequent vs Infrequent |  | main | ✓ |  |  |  | 0.596* | 0.263 | * | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user |
| T3 | C |  | Time to complete the task | Female vs Male |  | reference | ✓ |  | 330.498 |  |  |  |  | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female |
| T3 | T1 | C | Time to complete the task | Female vs Male |  | main | ✓ |  |  |  | 64.484 | 38.598 |  | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female |
| T3 | T1 | C | Time to complete the task | Female vs Male |  | robustness |  |  |  |  | 41.309 | 24.471 |  | Table S20, col Comp. Time (3), row Treatment x Female |
| T3 | T1 | C | Time to complete the task | Female vs Male |  | robustness |  |  |  |  | 25.519 | 25.883 |  | Table S21, col Comp. Time (3), row Treatment x Female |
| T3 | C |  | Answer quality (graded by GPT-4) | Female vs Male |  | reference | ✓ |  | 1.884 |  |  |  |  | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female |
| T3 | T1 | C | Answer quality (graded by GPT-4) | Female vs Male |  | main | ✓ |  |  |  | 0.137 | 0.25 |  | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female |
| T3 | T1 | C | Answer quality (graded by GPT-4) | Female vs Male |  | robustness |  |  |  |  | 0.069 | 0.174 |  | Table S20, col Comp. Score (6), row Treatment x Female |
| T3 | T1 | C | Answer quality (graded by GPT-4) | Female vs Male |  | robustness |  |  |  |  | 0.059 | 0.184 |  | Table S21, col Comp. Score (6), row Treatment x Female |
| T3 | C |  | Time to complete the task | Under 40 vs 40+ |  | reference | ✓ |  | 334.533 |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 |
| T3 | T1 | C | Time to complete the task | Under 40 vs 40+ |  | main | ✓ |  |  |  | 3.525 | 36.502 |  | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 |
| T3 | C |  | Answer quality (graded by GPT-4) | Under 40 vs 40+ |  | reference | ✓ |  | 1.844 |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 |
| T3 | T1 | C | Answer quality (graded by GPT-4) | Under 40 vs 40+ |  | main | ✓ |  |  |  | -0.229 | 0.236 |  | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 |
| T3 | C |  | Time to complete the task | Degree vs No degree |  | reference | ✓ |  | 316.082 |  |  |  |  | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree |
| T3 | T1 | C | Time to complete the task | Degree vs No degree |  | main | ✓ |  |  |  | -14.318 | 47.327 |  | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree |
| T3 | T1 | C | Time to complete the task | Degree vs No degree |  | robustness |  |  |  |  | -13.461 | 28.461 |  | Table S20, col Comp. Time (3), row Treatment x Uni |
| T3 | T1 | C | Time to complete the task | Degree vs No degree |  | robustness |  |  |  |  | -39.357 | 25.99 |  | Table S21, col Comp. Time (3), row Treatment x Uni |
| T3 | C |  | Answer quality (graded by GPT-4) | Degree vs No degree |  | reference | ✓ |  | 1.758 |  |  |  |  | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree |
| T3 | T1 | C | Answer quality (graded by GPT-4) | Degree vs No degree |  | main | ✓ |  |  |  | -0.122 | 0.305 |  | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree |
| T3 | T1 | C | Answer quality (graded by GPT-4) | Degree vs No degree |  | robustness |  |  |  |  | 0.030 | 0.201 |  | Table S20, col Comp. Score (6), row Treatment x Uni |
| T3 | T1 | C | Answer quality (graded by GPT-4) | Degree vs No degree |  | robustness |  |  |  |  | -0.117 | 0.183 |  | Table S21, col Comp. Score (6), row Treatment x Uni |
| T3 | C |  | Time to complete the task | Professional vs Non-professional |  | reference | ✓ |  | 327.921 |  |  |  |  | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional |
| T3 | T1 | C | Time to complete the task | Professional vs Non-professional |  | main | ✓ |  |  |  | 12.397 | 37.703 |  | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional |
| T3 | T1 | C | Time to complete the task | Professional vs Non-professional |  | robustness |  |  |  |  | 11.975 | 24.44 |  | Table S20, col Comp. Time (3), row Treatment x Professional |
| T3 | C |  | Answer quality (graded by GPT-4) | Professional vs Non-professional |  | reference | ✓ |  | 1.775 |  |  |  |  | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional |
| T3 | T1 | C | Answer quality (graded by GPT-4) | Professional vs Non-professional |  | main | ✓ |  |  |  | -0.048 | 0.243 |  | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional |
| T3 | T1 | C | Answer quality (graded by GPT-4) | Professional vs Non-professional |  | robustness |  |  |  |  | -0.115 | 0.173 |  | Table S20, col Comp. Score (6), row Treatment x Professional |

### Checks: 81 failing, 445 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 314.465 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 2.982 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 38.344 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 0.076 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 86.7 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 3.1 does not appear in its quote
- **fail** `tasks[0].results[13].stats:sd` number_not_in_quote: sd = 1.0 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 4.0 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 1.2 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 0.545 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 316.339 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 3.07 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 316.339 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 3.07 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 315.145 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 2.877 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 327.306 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 3.036 does not appear in its quote
- **fail** `tasks[0].results[37].stats:mean` number_not_in_quote: mean = 359.441 does not appear in its quote
- **fail** `tasks[0].results[41].stats:mean` number_not_in_quote: mean = 3.098 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 305.677 does not appear in its quote
- **fail** `tasks[0].results[49].stats:mean` number_not_in_quote: mean = 2.896 does not appear in its quote
- **fail** `tasks[0].results[53].stats:mean` number_not_in_quote: mean = 305.279 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 2.891 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 305.279 does not appear in its quote
- **fail** `tasks[0].results[63].stats:mean` number_not_in_quote: mean = 2.891 does not appear in its quote
- **fail** `tasks[0].results[76].stats:mean` number_not_in_quote: mean = 312.072 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = 3.147 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 368.981 does not appear in its quote
- **fail** `tasks[1].results[2].stats:mean` number_not_in_quote: mean = 2.392 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = 35.552 does not appear in its quote
- **fail** `tasks[1].results[6].stats:mean` number_not_in_quote: mean = 0.056 does not appear in its quote
- **fail** `tasks[1].results[8].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[1].results[10].stats:mean` number_not_in_quote: mean = 2.8 does not appear in its quote
- **fail** `tasks[1].results[10].stats:sd` number_not_in_quote: sd = 1.4 does not appear in its quote
- **fail** `tasks[1].results[11].stats:mean` number_not_in_quote: mean = 3.1 does not appear in its quote
- **fail** `tasks[1].results[11].stats:sd` number_not_in_quote: sd = 1.2 does not appear in its quote
- **fail** `tasks[1].results[12].stats:mean` number_not_in_quote: mean = 0.784 does not appear in its quote
- **fail** `tasks[1].results[14].stats:mean` number_not_in_quote: mean = 365.287 does not appear in its quote
- **fail** `tasks[1].results[16].stats:mean` number_not_in_quote: mean = 2.457 does not appear in its quote
- **fail** `tasks[1].results[18].stats:mean` number_not_in_quote: mean = 375.628 does not appear in its quote
- **fail** `tasks[1].results[22].stats:mean` number_not_in_quote: mean = 2.387 does not appear in its quote
- **fail** `tasks[1].results[26].stats:mean` number_not_in_quote: mean = 391.692 does not appear in its quote
- **fail** `tasks[1].results[28].stats:mean` number_not_in_quote: mean = 2.319 does not appear in its quote
- **fail** `tasks[1].results[30].stats:mean` number_not_in_quote: mean = 357.486 does not appear in its quote
- **fail** `tasks[1].results[34].stats:mean` number_not_in_quote: mean = 2.291 does not appear in its quote
- **fail** `tasks[1].results[38].stats:mean` number_not_in_quote: mean = 356.749 does not appear in its quote
- **fail** `tasks[1].results[41].stats:mean` number_not_in_quote: mean = 2.29 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 323.082 does not appear in its quote
- **fail** `tasks[2].results[2].stats:mean` number_not_in_quote: mean = 1.909 does not appear in its quote
- **fail** `tasks[2].results[4].stats:mean` number_not_in_quote: mean = 50.028 does not appear in its quote
- **fail** `tasks[2].results[6].stats:mean` number_not_in_quote: mean = 0.056 does not appear in its quote
- **fail** `tasks[2].results[8].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[2].results[10].stats:mean` number_not_in_quote: mean = 2.4 does not appear in its quote
- **fail** `tasks[2].results[11].stats:mean` number_not_in_quote: mean = 3.5 does not appear in its quote
- **fail** `tasks[2].results[12].stats:mean` number_not_in_quote: mean = 0.883 does not appear in its quote
- **fail** `tasks[2].results[14].stats:mean` number_not_in_quote: mean = 322.157 does not appear in its quote
- **fail** `tasks[2].results[16].stats:mean` number_not_in_quote: mean = 2.015 does not appear in its quote
- **fail** `tasks[2].results[18].stats:mean` number_not_in_quote: mean = 330.498 does not appear in its quote
- **fail** `tasks[2].results[22].stats:mean` number_not_in_quote: mean = 1.884 does not appear in its quote
- **fail** `tasks[2].results[26].stats:mean` number_not_in_quote: mean = 334.533 does not appear in its quote
- **fail** `tasks[2].results[28].stats:mean` number_not_in_quote: mean = 1.844 does not appear in its quote
- **fail** `tasks[2].results[30].stats:mean` number_not_in_quote: mean = 316.082 does not appear in its quote
- **fail** `tasks[2].results[34].stats:mean` number_not_in_quote: mean = 1.758 does not appear in its quote
- **fail** `tasks[2].results[38].stats:mean` number_not_in_quote: mean = 327.921 does not appear in its quote
- **fail** `tasks[2].results[41].stats:mean` number_not_in_quote: mean = 1.775 does not appear in its quote
- **fail** `tasks[0].results[11].outcome_class` not_in_options: 'output' is not a category of outcome_class
- **fail** `tasks[0].results[12].outcome_class` not_in_options: 'output' is not a category of outcome_class
- **fail** `tasks[1].results[8].outcome_class` not_in_options: 'output' is not a category of outcome_class
- **fail** `tasks[1].results[9].outcome_class` not_in_options: 'output' is not a category of outcome_class
- **fail** `tasks[2].results[8].outcome_class` not_in_options: 'output' is not a category of outcome_class
- **fail** `tasks[2].results[9].outcome_class` not_in_options: 'output' is not a category of outcome_class
- **fail** `estimates[T1_grade_r1_full_main]` source_cell_mismatch: effect 0.9 is not printed in the cited cell “3.1” (Table S10, row “R1”, column “C”)
- **fail** `estimates[T2_grade_r1_full_main]` source_cell_mismatch: effect 0.3 is not printed in the cited cell “3.1” (Table S10, row “R1”, column “C”)
- **fail** `estimates[T3_grade_r1_full_main]` source_cell_mismatch: effect 1.1 is not printed in the cited cell “3.1” (Table S10, row “R1”, column “C”)
- **fail** `estimates[est_T1_time_nonprof_rob]` source_cell_mismatch: effect -84.341 is not printed in the cited cell “-85.635***” (Table S20, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_score_nonprof_rob]` source_cell_mismatch: effect 0.851 is not printed in the cited cell “0.819***” (Table S20, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[T1_turnitin_full_main]` duplicate_source_cell: 3 estimates cite the same cell (Table S17, row 6, column 1): T1_turnitin_full_main, T2_turnitin_full_main, T3_turnitin_full_main
- **fail** `estimates[T1_grade_r1_full_main]` duplicate_source_cell: 3 estimates cite the same cell (Table S10, row 2, column 1): T1_grade_r1_full_main, T2_grade_r1_full_main, T3_grade_r1_full_main
- **fail** `estimates[est_T1_time_nonprof_rob]` se_differs_from_table: se 17.176 but the table prints “(11.717)”
- **fail** `estimates[est_T1_score_nonprof_rob]` se_differs_from_table: se 0.141 but the table prints “(0.097)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 14.548 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 9.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:p_value` number_on_page_not_in_quote: p_value = 0.098 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.022 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 32.306 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 21.64 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 18.965 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.158 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 30.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 20.959 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.26 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.173 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.184 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 29.264 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.246 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 45.201 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 24.319 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 28.476 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.379 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.201 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.235 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 36.303 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 24.451 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 22.569 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 0.303 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.184 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 31.667 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 2 of 2; outcomes 7 of 7
- estimands: 87 in both runs, 0 only here, 0 only in r2
- estimates: 109 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 10/12, arms 48/48
- design cells over 0 runs and the primary: 62 agree, 12 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.identification_strategy`: 'random_assignment' by 2 of 3 readings; also instrumental_variable (1)
- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
- `study.focus_topic`: 'inequality' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('inequality',) (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 43 (1)
- `tasks[0].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[1].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[1].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[2].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[2].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[2].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
