# Split extraction, a trial — No Great Equalizer: Experimental Evidence on Productivity Effects of Generative AI Use in the UK Labor Market (ee6810ace4d8)

Four passes run 2026-11-18 00:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 420,405 input and 252,225 output tokens, about $3.87. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Email task | Improve an email addressing a hypothetical workplace dispute. | working-age UK residents with a ChatGPT account | p. 10 ✓ “In the first task, participants were presented with an email addressing a hypothetical workplace dispute and were asked to make any improvements they deemed appropriate.” |
| T2 | Assessment task | Evaluate the persuasiveness of two texts presenting opposing views. | working-age UK residents with a ChatGPT account | p. 10 ✓ “In the second task, respondents evaluated the persuasiveness of two texts of about 500 words, each presenting opposing views on the merits of a universal basic income.” |
| T3 | Comprehension task | Answer questions about a complex text. | working-age UK residents with a ChatGPT account | p. 10 ✓ “In the final task we asked participants to answer three short questions about a complex text on the economic history of Ireland.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_concurrent | Control group | instructed to complete the survey without using ChatGPT | working-age UK residents with a ChatGPT account | 537 | p. 9 ✓ “a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” | p. 9 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT and a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” |
| T1 | T1, T2, T3 |  |  | Treatment group | incentivized and encouraged to use ChatGPT | working-age UK residents with a ChatGPT account | 504 | p. 9 ✓ “a treatment group (N = 504) which was encouraged to use ChatGPT” | p. 9 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT and a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Email time spent | seconds | down | performance | duration | productivity_time | worker | time recorded automatically by the survey platform, top-coded at 900 seconds | p. 11 ✓ “As a second measure of productivity, we recorded the time (in seconds) respondents spent on each of the tasks.” |
| O2 | Assessment time spent | seconds | down | performance | duration | productivity_time | worker | time recorded automatically by the survey platform, top-coded at 900 seconds | p. 11 ✓ “As a second measure of productivity, we recorded the time (in seconds) respondents spent on each of the tasks.” |
| O3 | Comprehension time spent | seconds | down | performance | duration | productivity_time | worker | time recorded automatically by the survey platform, top-coded at 900 seconds | p. 11 ✓ “As a second measure of productivity, we recorded the time (in seconds) respondents spent on each of the tasks.” |
| O4 | Email score | Points (1-5 scale) | up | performance | rating | productivity_quality | output | evaluated on a 1 to 5 scale using GPT-4 according to a detailed grading rubric | p. 11 ✓ “First, we evaluated their answers on a five-point scale using GPT-4 and a detailed grading scheme” |
| O5 | Assessment score | Points (1-5 scale) | up | performance | rating | productivity_quality | output | evaluated on a 1 to 5 scale using GPT-4 according to a detailed grading rubric | p. 11 ✓ “First, we evaluated their answers on a five-point scale using GPT-4 and a detailed grading scheme” |
| O6 | Comprehension score | Points (1-5 scale) | up | performance | rating | productivity_quality | output | evaluated on a 1 to 5 scale using GPT-4 according to a detailed grading rubric | p. 11 ✓ “First, we evaluated their answers on a five-point scale using GPT-4 and a detailed grading scheme” |
| O7 | Email score coefficient of variation | CV | neutral | performance | dispersion | performance_dispersion | output | calculated as the ratio of the standard deviation to the mean of the scores | p. 13 ✓ “we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| O8 | Assessment score coefficient of variation | CV | neutral | performance | dispersion | performance_dispersion | output | calculated as the ratio of the standard deviation to the mean of the scores | p. 13 ✓ “we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| O9 | Comprehension score coefficient of variation | CV | neutral | performance | dispersion | performance_dispersion | output | calculated as the ratio of the standard deviation to the mean of the scores | p. 13 ✓ “we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| O10 | Email task compliance | percentage | up | behaviour |  | adoption_usage | worker | self-reported use of AI tools to complete the task | p. 19 ✓ “In addition to visually inspecting the answers, we asked respondents after each task to self-report which, if any, online tools they used.” |
| O11 | Assessment task compliance | percentage | up | behaviour |  | adoption_usage | worker | self-reported use of AI tools to complete the task | p. 19 ✓ “In addition to visually inspecting the answers, we asked respondents after each task to self-report which, if any, online tools they used.” |
| O12 | Comprehension task compliance | percentage | up | behaviour |  | adoption_usage | worker | self-reported use of AI tools to complete the task | p. 19 ✓ “In addition to visually inspecting the answers, we asked respondents after each task to self-report which, if any, online tools they used.” |
| O13 | Email task Turnitin AI detection score | percentage | up | behaviour |  | adoption_usage | output | computed by Turnitin AI detection tool on a random sample of responses | p. 52 ✓ “Scores range from 0-100 and estimate the percentage of the document that 24Turnitin is a commercial” |
| O14 | Assessment task Turnitin AI detection score | percentage | up | behaviour |  | adoption_usage | output | computed by Turnitin AI detection tool on a random sample of responses | p. 52 ✓ “Scores range from 0-100 and estimate the percentage of the document that 24Turnitin is a commercial” |
| O15 | Comprehension task Turnitin AI detection score | percentage | up | behaviour |  | adoption_usage | output | computed by Turnitin AI detection tool on a random sample of responses | p. 52 ✓ “Scores range from 0-100 and estimate the percentage of the document that 24Turnitin is a commercial” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Figure 3, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In Email task, Treatment group versus Control group on Email time spent, for Full sample | p. 13 ✓ “Figure 3 shows the LATE of using AI.15 The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E2 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Figure 3, Figure S4, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In Email task, Treatment group versus Control group on Email score, for Full sample | p. 13 ✓ “Figure 3 shows the LATE of using AI.15 The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E3 | T1 | T1 vs C | O1 | Frequent vs Infrequent AI user |  | interaction |  | Figure 4, Table S2, Table S20 | In Email task, Treatment group versus Control group on Email time spent, for Frequent vs Infrequent AI user | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E4 | T1 | T1 vs C | O4 | Frequent vs Infrequent AI user |  | interaction |  | Figure 4, Table S2, Table S20 | In Email task, Treatment group versus Control group on Email score, for Frequent vs Infrequent AI user | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E5 | T1 | T1 vs C | O1 | Female vs Male |  | interaction |  | Figure 6, Table S3, Table S20, Table S21 | In Email task, Treatment group versus Control group on Email time spent, for Female vs Male | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E6 | T1 | T1 vs C | O4 | Female vs Male |  | interaction |  | Figure 7, Table S3, Table S13, Table S20, Table S21 | In Email task, Treatment group versus Control group on Email score, for Female vs Male | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E7 | T1 | T1 vs C | O1 | Under 40 vs 40+ |  | interaction |  | Figure 6, Table S4 | In Email task, Treatment group versus Control group on Email time spent, for Under 40 vs 40+ | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E8 | T1 | T1 vs C | O4 | Under 40 vs 40+ |  | interaction |  | Figure 7, Table S4, Table S13 | In Email task, Treatment group versus Control group on Email score, for Under 40 vs 40+ | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E9 | T1 | T1 vs C | O1 | Degree vs No Degree |  | interaction |  | Figure 6, Table S5, Table S20, Table S21 | In Email task, Treatment group versus Control group on Email time spent, for Degree vs No Degree | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E10 | T1 | T1 vs C | O4 | Degree vs No Degree |  | interaction |  | Figure 7, Table S5, Table S13, Table S20, Table S21 | In Email task, Treatment group versus Control group on Email score, for Degree vs No Degree | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E11 | T1 | T1 vs C | O1 | Professional vs Non-Professional |  | interaction |  | Figure 6, Table S6, Table S20, Table S21 | In Email task, Treatment group versus Control group on Email time spent, for Professional vs Non-Professional | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E12 | T1 | T1 vs C | O4 | Professional vs Non-Professional |  | interaction |  | Figure 7, Table S6, Table S13, Table S20, Table S21 | In Email task, Treatment group versus Control group on Email score, for Professional vs Non-Professional | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E13 | T1 | T1 vs C | O1 | Under 50 vs 50+ |  | interaction |  | Table S20, Table S21, Table S25 | In Email task, Treatment group versus Control group on Email time spent, for Under 50 vs 50+ | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E14 | T1 | T1 vs C | O4 | Under 50 vs 50+ |  | interaction |  | Table S20, Table S21, Table S25 | In Email task, Treatment group versus Control group on Email score, for Under 50 vs 50+ | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E15 | T1 | T1 vs C | O1 | Complier vs Non-Complier |  | interaction |  | Figure S7, Table S19 | In Email task, Treatment group versus Control group on Email time spent, for Complier vs Non-Complier | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E16 | T1 | T1 vs C | O4 | Complier vs Non-Complier |  | interaction |  | Figure S7, Table S19 | In Email task, Treatment group versus Control group on Email score, for Complier vs Non-Complier | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E17 | T1 | T1 vs C | O7 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Email task, Treatment group versus Control group on Email score coefficient of variation, for Full sample | p. 13 ✓ “Compared to the control group, within-task variation in grades in the treatment group is lower but only marginally statistically significantly different for the email task” |
| E18 | T1 | T1 vs C | O7 | Professionals |  | ai_vs_no_ai |  | Table S18 | In Email task, Treatment group versus Control group on Email score coefficient of variation, for Professionals | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E19 | T1 | T1 vs C | O7 | Managers |  | ai_vs_no_ai |  | Table S18 | In Email task, Treatment group versus Control group on Email score coefficient of variation, for Managers | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E20 | T1 | T1 vs C | O7 | Clerical & Service |  | ai_vs_no_ai |  | Table S18 | In Email task, Treatment group versus Control group on Email score coefficient of variation, for Clerical & Service | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E21 | T1 | T1 vs C | O7 | Manual |  | ai_vs_no_ai |  | Table S18 | In Email task, Treatment group versus Control group on Email score coefficient of variation, for Manual | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E22 | T1 | T1 vs C | O7 | Other |  | ai_vs_no_ai |  | Table S18 | In Email task, Treatment group versus Control group on Email score coefficient of variation, for Other | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E23 | T1 | T1 vs C | O10 | Full sample |  | ai_vs_no_ai |  | Table S1, Table S12, Table S19, Table S23, Table S24 | In Email task, Treatment group versus Control group on Email task compliance, for Full sample | p. 19 ✓ “people generally report high compliance with the instructions: well over 90% in the control group state for each task that they did not use AI, and between two thirds and three quarters of respondents in the treatment group report that they did” |
| E24 | T1 | T1 vs C | O10 | Frequent vs Infrequent AI user |  | interaction |  | Table S2 | In Email task, Treatment group versus Control group on Email task compliance, for Frequent vs Infrequent AI user | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E25 | T1 | T1 vs C | O10 | Female vs Male |  | interaction |  | Table S3 | In Email task, Treatment group versus Control group on Email task compliance, for Female vs Male | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E26 | T1 | T1 vs C | O10 | Under 40 vs 40+ |  | interaction |  | Table S4 | In Email task, Treatment group versus Control group on Email task compliance, for Under 40 vs 40+ | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E27 | T1 | T1 vs C | O10 | Degree vs No Degree |  | interaction |  | Table S5 | In Email task, Treatment group versus Control group on Email task compliance, for Degree vs No Degree | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E28 | T1 | T1 vs C | O10 | Professional vs Non-Professional |  | interaction |  | Table S6 | In Email task, Treatment group versus Control group on Email task compliance, for Professional vs Non-Professional | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E29 | T1 | T1 vs C | O10 | Under 50 vs 50+ |  | interaction |  | Table S25 | In Email task, Treatment group versus Control group on Email task compliance, for Under 50 vs 50+ | p. 20 ✓ “The first-stage regressions in this analysis indicate that workers aged 50 and older in the treatment group are less likely to actually use AI” |
| E30 | T1 | T1 vs C | O10 | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Email task, Treatment group versus Control group on Email task compliance, for Mobile device | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group and by up to 7 percentage points in the treatment group.” |
| E31 | T1 | T1 vs C | O10 | Other device |  | ai_vs_no_ai |  | Table S12 | In Email task, Treatment group versus Control group on Email task compliance, for Other device | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group and by up to 7 percentage points in the treatment group.” |
| E32 | T1 | T1 vs C | O4 | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Email task, Treatment group versus Control group on Email score, for Mobile device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E33 | T1 | T1 vs C | O4 | Other device |  | ai_vs_no_ai |  | Table S12 | In Email task, Treatment group versus Control group on Email score, for Other device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E34 | T1 | T1 vs C | O1 | Mobile device |  | ai_vs_no_ai |  |  | In Email task, Treatment group versus Control group on Email time spent, for Mobile device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E35 | T1 | T1 vs C | O1 | Other device |  | ai_vs_no_ai |  |  | In Email task, Treatment group versus Control group on Email time spent, for Other device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E36 | T1 | T1 vs C | O10 | Age 15-35 |  | ai_vs_no_ai |  | Table S16 | In Email task, Treatment group versus Control group on Email task compliance, for Age 15-35 | p. 19 ✓ “compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E37 | T1 | T1 vs C | O10 | Age 36-50 |  | ai_vs_no_ai |  | Table S16 | In Email task, Treatment group versus Control group on Email task compliance, for Age 36-50 | p. 19 ✓ “compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E38 | T1 | T1 vs C | O10 | Age 51+ |  | ai_vs_no_ai |  | Table S16 | In Email task, Treatment group versus Control group on Email task compliance, for Age 51+ | p. 19 ✓ “compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E39 | T1 | T1 vs C | O13 | Full sample |  | ai_vs_no_ai |  | Table S17 | In Email task, Treatment group versus Control group on Email task Turnitin AI detection score, for Full sample | p. 20 ✓ “As expected, the treatment group consistently received higher AI detection scores than the control group for all three tasks, as outlined in Table S17.” |
| E40 | T2 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Figure 3, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In Assessment task, Treatment group versus Control group on Assessment time spent, for Full sample | p. 13 ✓ “Figure 3 shows the LATE of using AI.15 The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E41 | T2 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  | Figure 3, Figure S4, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In Assessment task, Treatment group versus Control group on Assessment score, for Full sample | p. 13 ✓ “Figure 3 shows the LATE of using AI.15 The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E42 | T2 | T1 vs C | O2 | Frequent vs Infrequent AI user |  | interaction |  | Figure 4, Table S2, Table S20 | In Assessment task, Treatment group versus Control group on Assessment time spent, for Frequent vs Infrequent AI user | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E43 | T2 | T1 vs C | O5 | Frequent vs Infrequent AI user |  | interaction |  | Figure 4, Table S2, Table S20 | In Assessment task, Treatment group versus Control group on Assessment score, for Frequent vs Infrequent AI user | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E44 | T2 | T1 vs C | O2 | Female vs Male |  | interaction |  | Figure 6, Table S3, Table S20, Table S21 | In Assessment task, Treatment group versus Control group on Assessment time spent, for Female vs Male | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E45 | T2 | T1 vs C | O5 | Female vs Male |  | interaction |  | Figure 7, Table S3, Table S14, Table S20, Table S21 | In Assessment task, Treatment group versus Control group on Assessment score, for Female vs Male | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E46 | T2 | T1 vs C | O2 | Under 40 vs 40+ |  | interaction |  | Figure 6, Table S4 | In Assessment task, Treatment group versus Control group on Assessment time spent, for Under 40 vs 40+ | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E47 | T2 | T1 vs C | O5 | Under 40 vs 40+ |  | interaction |  | Figure 7, Table S4, Table S14 | In Assessment task, Treatment group versus Control group on Assessment score, for Under 40 vs 40+ | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E48 | T2 | T1 vs C | O2 | Degree vs No Degree |  | interaction |  | Figure 6, Table S5, Table S20, Table S21 | In Assessment task, Treatment group versus Control group on Assessment time spent, for Degree vs No Degree | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E49 | T2 | T1 vs C | O5 | Degree vs No Degree |  | interaction |  | Figure 7, Table S5, Table S14, Table S20, Table S21 | In Assessment task, Treatment group versus Control group on Assessment score, for Degree vs No Degree | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E50 | T2 | T1 vs C | O2 | Professional vs Non-Professional |  | interaction |  | Figure 6, Table S6, Table S20, Table S21 | In Assessment task, Treatment group versus Control group on Assessment time spent, for Professional vs Non-Professional | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E51 | T2 | T1 vs C | O5 | Professional vs Non-Professional |  | interaction |  | Figure 7, Table S6, Table S14, Table S20, Table S21 | In Assessment task, Treatment group versus Control group on Assessment score, for Professional vs Non-Professional | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E52 | T2 | T1 vs C | O2 | Under 50 vs 50+ |  | interaction |  | Table S20, Table S21, Table S25 | In Assessment task, Treatment group versus Control group on Assessment time spent, for Under 50 vs 50+ | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E53 | T2 | T1 vs C | O5 | Under 50 vs 50+ |  | interaction |  | Table S20, Table S21, Table S25 | In Assessment task, Treatment group versus Control group on Assessment score, for Under 50 vs 50+ | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E54 | T2 | T1 vs C | O2 | Complier vs Non-Complier |  | interaction |  | Figure S7, Table S19 | In Assessment task, Treatment group versus Control group on Assessment time spent, for Complier vs Non-Complier | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E55 | T2 | T1 vs C | O5 | Complier vs Non-Complier |  | interaction |  | Figure S7, Table S19 | In Assessment task, Treatment group versus Control group on Assessment score, for Complier vs Non-Complier | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E56 | T2 | T1 vs C | O8 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Full sample | p. 13 ✓ “Compared to the control group, within-task variation in grades in the treatment group is lower but only marginally statistically significantly different for the email task” |
| E57 | T2 | T1 vs C | O8 | Professionals |  | ai_vs_no_ai |  | Table S18 | In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Professionals | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E58 | T2 | T1 vs C | O8 | Managers |  | ai_vs_no_ai |  | Table S18 | In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Managers | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E59 | T2 | T1 vs C | O8 | Clerical & Service |  | ai_vs_no_ai |  | Table S18 | In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Clerical & Service | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E60 | T2 | T1 vs C | O8 | Manual |  | ai_vs_no_ai |  | Table S18 | In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Manual | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E61 | T2 | T1 vs C | O8 | Other |  | ai_vs_no_ai |  | Table S18 | In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Other | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E62 | T2 | T1 vs C | O11 | Full sample |  | ai_vs_no_ai |  | Table S1, Table S12, Table S19, Table S23, Table S24 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Full sample | p. 19 ✓ “people generally report high compliance with the instructions: well over 90% in the control group state for each task that they did not use AI, and between two thirds and three quarters of respondents in the treatment group report that they did” |
| E63 | T2 | T1 vs C | O11 | Frequent vs Infrequent AI user |  | interaction |  | Table S2 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Frequent vs Infrequent AI user | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E64 | T2 | T1 vs C | O11 | Female vs Male |  | interaction |  | Table S3 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Female vs Male | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E65 | T2 | T1 vs C | O11 | Under 40 vs 40+ |  | interaction |  | Table S4 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Under 40 vs 40+ | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E66 | T2 | T1 vs C | O11 | Degree vs No Degree |  | interaction |  | Table S5 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Degree vs No Degree | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E67 | T2 | T1 vs C | O11 | Professional vs Non-Professional |  | interaction |  | Table S6 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Professional vs Non-Professional | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E68 | T2 | T1 vs C | O11 | Under 50 vs 50+ |  | interaction |  | Table S25 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Under 50 vs 50+ | p. 20 ✓ “The first-stage regressions in this analysis indicate that workers aged 50 and older in the treatment group are less likely to actually use AI” |
| E69 | T2 | T1 vs C | O11 | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Mobile device | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group and by up to 7 percentage points in the treatment group.” |
| E70 | T2 | T1 vs C | O11 | Other device |  | ai_vs_no_ai |  | Table S12 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Other device | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group and by up to 7 percentage points in the treatment group.” |
| E71 | T2 | T1 vs C | O5 | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Assessment task, Treatment group versus Control group on Assessment score, for Mobile device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E72 | T2 | T1 vs C | O5 | Other device |  | ai_vs_no_ai |  | Table S12 | In Assessment task, Treatment group versus Control group on Assessment score, for Other device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E73 | T2 | T1 vs C | O2 | Mobile device |  | ai_vs_no_ai |  |  | In Assessment task, Treatment group versus Control group on Assessment time spent, for Mobile device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E74 | T2 | T1 vs C | O2 | Other device |  | ai_vs_no_ai |  |  | In Assessment task, Treatment group versus Control group on Assessment time spent, for Other device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E75 | T2 | T1 vs C | O11 | Age 15-35 |  | ai_vs_no_ai |  | Table S16 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Age 15-35 | p. 19 ✓ “compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E76 | T2 | T1 vs C | O11 | Age 36-50 |  | ai_vs_no_ai |  | Table S16 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Age 36-50 | p. 19 ✓ “compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E77 | T2 | T1 vs C | O11 | Age 51+ |  | ai_vs_no_ai |  | Table S16 | In Assessment task, Treatment group versus Control group on Assessment task compliance, for Age 51+ | p. 19 ✓ “compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E78 | T2 | T1 vs C | O14 | Full sample |  | ai_vs_no_ai |  | Table S17 | In Assessment task, Treatment group versus Control group on Assessment task Turnitin AI detection score, for Full sample | p. 20 ✓ “As expected, the treatment group consistently received higher AI detection scores than the control group for all three tasks, as outlined in Table S17.” |
| E79 | T3 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Figure 3, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Full sample | p. 13 ✓ “Figure 3 shows the LATE of using AI.15 The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E80 | T3 | T1 vs C | O6 | Full sample |  | ai_vs_no_ai |  | Figure 3, Figure S4, Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24 | In Comprehension task, Treatment group versus Control group on Comprehension score, for Full sample | p. 13 ✓ “Figure 3 shows the LATE of using AI.15 The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E81 | T3 | T1 vs C | O3 | Frequent vs Infrequent AI user |  | interaction |  | Figure 4, Table S2, Table S20 | In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Frequent vs Infrequent AI user | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E82 | T3 | T1 vs C | O6 | Frequent vs Infrequent AI user |  | interaction |  | Figure 4, Table S2, Table S20 | In Comprehension task, Treatment group versus Control group on Comprehension score, for Frequent vs Infrequent AI user | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E83 | T3 | T1 vs C | O3 | Female vs Male |  | interaction |  | Figure 6, Table S3, Table S20, Table S21 | In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Female vs Male | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E84 | T3 | T1 vs C | O6 | Female vs Male |  | interaction |  | Figure 7, Table S3, Table S15, Table S20, Table S21 | In Comprehension task, Treatment group versus Control group on Comprehension score, for Female vs Male | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E85 | T3 | T1 vs C | O3 | Under 40 vs 40+ |  | interaction |  | Figure 6, Table S4 | In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Under 40 vs 40+ | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E86 | T3 | T1 vs C | O6 | Under 40 vs 40+ |  | interaction |  | Figure 7, Table S4, Table S15 | In Comprehension task, Treatment group versus Control group on Comprehension score, for Under 40 vs 40+ | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E87 | T3 | T1 vs C | O3 | Degree vs No Degree |  | interaction |  | Figure 6, Table S5, Table S20, Table S21 | In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Degree vs No Degree | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E88 | T3 | T1 vs C | O6 | Degree vs No Degree |  | interaction |  | Figure 7, Table S5, Table S15, Table S20, Table S21 | In Comprehension task, Treatment group versus Control group on Comprehension score, for Degree vs No Degree | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E89 | T3 | T1 vs C | O3 | Professional vs Non-Professional |  | interaction |  | Figure 6, Table S6, Table S20, Table S21 | In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Professional vs Non-Professional | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E90 | T3 | T1 vs C | O6 | Professional vs Non-Professional |  | interaction |  | Figure 7, Table S6, Table S15, Table S20, Table S21 | In Comprehension task, Treatment group versus Control group on Comprehension score, for Professional vs Non-Professional | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E91 | T3 | T1 vs C | O3 | Under 50 vs 50+ |  | interaction |  | Table S20, Table S21, Table S25 | In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Under 50 vs 50+ | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E92 | T3 | T1 vs C | O6 | Under 50 vs 50+ |  | interaction |  | Table S20, Table S21, Table S25 | In Comprehension task, Treatment group versus Control group on Comprehension score, for Under 50 vs 50+ | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E93 | T3 | T1 vs C | O3 | Complier vs Non-Complier |  | interaction |  | Figure S7, Table S19 | In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Complier vs Non-Complier | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E94 | T3 | T1 vs C | O6 | Complier vs Non-Complier |  | interaction |  | Figure S7, Table S19 | In Comprehension task, Treatment group versus Control group on Comprehension score, for Complier vs Non-Complier | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E95 | T3 | T1 vs C | O9 | Full sample |  | ai_vs_no_ai |  | Table 2 | In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Full sample | p. 13 ✓ “Compared to the control group, within-task variation in grades in the treatment group is lower but only marginally statistically significantly different for the email task” |
| E96 | T3 | T1 vs C | O9 | Professionals |  | ai_vs_no_ai |  | Table S18 | In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Professionals | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E97 | T3 | T1 vs C | O9 | Managers |  | ai_vs_no_ai |  | Table S18 | In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Managers | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E98 | T3 | T1 vs C | O9 | Clerical & Service |  | ai_vs_no_ai |  | Table S18 | In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Clerical & Service | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E99 | T3 | T1 vs C | O9 | Manual |  | ai_vs_no_ai |  | Table S18 | In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Manual | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E100 | T3 | T1 vs C | O9 | Other |  | ai_vs_no_ai |  | Table S18 | In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Other | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E101 | T3 | T1 vs C | O12 | Full sample |  | ai_vs_no_ai |  | Table S1, Table S12, Table S19, Table S23, Table S24 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Full sample | p. 19 ✓ “people generally report high compliance with the instructions: well over 90% in the control group state for each task that they did not use AI, and between two thirds and three quarters of respondents in the treatment group report that they did” |
| E102 | T3 | T1 vs C | O12 | Frequent vs Infrequent AI user |  | interaction |  | Table S2 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Frequent vs Infrequent AI user | p. 15 ✓ “we add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E103 | T3 | T1 vs C | O12 | Female vs Male |  | interaction |  | Table S3 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Female vs Male | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E104 | T3 | T1 vs C | O12 | Under 40 vs 40+ |  | interaction |  | Table S4 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Under 40 vs 40+ | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E105 | T3 | T1 vs C | O12 | Degree vs No Degree |  | interaction |  | Table S5 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Degree vs No Degree | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E106 | T3 | T1 vs C | O12 | Professional vs Non-Professional |  | interaction |  | Table S6 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Professional vs Non-Professional | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use (instrumented by treatment assignment) with sex, age, education, or occupation” |
| E107 | T3 | T1 vs C | O12 | Under 50 vs 50+ |  | interaction |  | Table S25 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Under 50 vs 50+ | p. 20 ✓ “The first-stage regressions in this analysis indicate that workers aged 50 and older in the treatment group are less likely to actually use AI” |
| E108 | T3 | T1 vs C | O12 | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Mobile device | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group and by up to 7 percentage points in the treatment group.” |
| E109 | T3 | T1 vs C | O12 | Other device |  | ai_vs_no_ai |  | Table S12 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Other device | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group and by up to 7 percentage points in the treatment group.” |
| E110 | T3 | T1 vs C | O6 | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Comprehension task, Treatment group versus Control group on Comprehension score, for Mobile device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E111 | T3 | T1 vs C | O6 | Other device |  | ai_vs_no_ai |  | Table S12 | In Comprehension task, Treatment group versus Control group on Comprehension score, for Other device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E112 | T3 | T1 vs C | O3 | Mobile device |  | ai_vs_no_ai |  |  | In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Mobile device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E113 | T3 | T1 vs C | O3 | Other device |  | ai_vs_no_ai |  |  | In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Other device | p. 10 ✓ “performance, both in terms of grades and time spent on the tasks, is very similar for respondents who used a mobile device and those who used a laptop or desktop computer” |
| E114 | T3 | T1 vs C | O12 | Age 15-35 |  | ai_vs_no_ai |  | Table S16 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Age 15-35 | p. 19 ✓ “compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E115 | T3 | T1 vs C | O12 | Age 36-50 |  | ai_vs_no_ai |  | Table S16 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Age 36-50 | p. 19 ✓ “compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E116 | T3 | T1 vs C | O12 | Age 51+ |  | ai_vs_no_ai |  | Table S16 | In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Age 51+ | p. 19 ✓ “compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E117 | T3 | T1 vs C | O15 | Full sample |  | ai_vs_no_ai |  | Table S17 | In Comprehension task, Treatment group versus Control group on Comprehension task Turnitin AI detection score, for Full sample | p. 20 ✓ “As expected, the treatment group consistently received higher AI detection scores than the control group for all three tasks, as outlined in Table S17.” |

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

- p. 2 ✓ “In the first study of this kind, we recruited a sample of 1,041 working-age UKresidentswithaChatGPTaccountandrandomlyallocatedthemtoatreatmentgroupthatisincentivized” — Total sample size recruited for the study.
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

### E1 — In Email task, Treatment group versus Control group on Email time spent, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_S1 | main | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI | LATE, basic |  |  |  |  |  |  | 1041 | -134.010*** | -134.01 | regression_coefficient | seconds | 14.548 |  |  | *** |  |  | p. 34 ✓ “Used AI \| -134.010*** \| -234.902*** \| -101.230*** \| 1.262*** \| 0.645*** \| 2.137***” |  |
| E1_S11 | supporting | Table S11, col Control \| Treatment, row Email \| Median time | Descriptive medians by arm |  | 263.2 |  |  | 182.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Median time 263.2 182.4” |  |
| E1_S19A | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Email Time (1), row Treatment | ITT, unconditional |  |  |  |  |  |  | 1041 | -89.212*** | -89.212 | regression_coefficient | seconds | 9.79 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -89.212*** \| -156.995*** \| -63.840*** \| 0.840*** \| 0.431*** \| 1.348***” |  |
| E1_S19C | robustness | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment | ITT, excluding non-compliers |  |  |  |  |  |  | 870 | -116.245*** | -116.245 | regression_coefficient | seconds | 10.466 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -116.245*** \| -211.197*** \| -88.204*** \| 1.061*** \| 0.601*** \| 1.989***” |  |
| E1_S21 | robustness | Table S21, col Email Time (1), row Treatment | ITT with weights |  |  |  |  |  |  | 1041 | -86.298*** | -86.298 | regression_coefficient | seconds | 9.925 |  |  | *** |  |  | p. 70 ✓ “Treatment \| -86.298*** \| -156.017*** \| -65.938*** \| 0.810*** \| 0.446*** \| 1.424***” |  |
| E1_S22 | robustness | Table S22, col Email Time (1), row Treatment | ITT with controls |  |  |  |  |  |  | 1027 | -89.355*** | -89.355 | regression_coefficient | seconds | 9.892 |  |  | *** |  |  | p. 71 ✓ “Treatment \| -89.355*** \| -157.988*** \| -64.704*** \| 0.840*** \| 0.436*** \| 1.344***” |  |
| E1_S23 | robustness | Table S23, panel Panel A: Second stage, col Email Time (1), row Used AI | LATE with weights |  |  |  |  |  |  | 1041 | -128.419*** | -128.419 | regression_coefficient | seconds | 14.497 |  |  | *** |  |  | p. 71 ✓ “Used AI \| -128.419*** \| -223.851*** \| -99.492*** \| 1.205*** \| 0.640*** \| 2.149***” |  |
| E1_S24 | robustness | Table S24, panel Panel A: Second stage, col Email Time (1), row Used AI | LATE with controls |  |  |  |  |  |  | 1027 | -133.717*** | -133.717 | regression_coefficient | seconds | 14.679 |  |  | *** |  |  | p. 72 ✓ “Used AI \| -133.717*** \| -236.270*** \| -103.046*** \| 1.257*** \| 0.652*** \| 2.141***” |  |

*Why E1_S1 is the main estimate:* The authors state they use a LATE (2SLS) approach as their main specification.

### E2 — In Email task, Treatment group versus Control group on Email score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_S1 | main | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI | LATE, basic |  |  |  |  |  |  | 1041 | 1.262*** | 1.262 | regression_coefficient | Points (1-5 scale) | 0.122 |  |  | *** |  |  | p. 34 ✓ “Used AI \| -134.010*** \| -234.902*** \| -101.230*** \| 1.262*** \| 0.645*** \| 2.137***” | p. 13 ✓ “AI use increased the average score in the — arguably least complicated — email task by 1.26 points (0.92 SD)” |
| E2_S11 | supporting | Table S11, col Control \| Treatment, row Email \| Mean score (SD) | Descriptive means by arm |  | 3.1 | 1.2 |  | 3.9 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “3 5 Mean score (SD) 3.1 (1.2) 3.9 (1.4” |  |
| E2_S19A | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Email Score (4), row Treatment | ITT, unconditional |  |  |  |  |  |  | 1041 | 0.840*** | 0.84 | regression_coefficient | Points (1-5 scale) | 0.081 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -89.212*** \| -156.995*** \| -63.840*** \| 0.840*** \| 0.431*** \| 1.348***” |  |
| E2_S19C | robustness | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Score (4), row Treatment | ITT, excluding non-compliers |  |  |  |  |  |  | 870 | 1.061*** | 1.061 | regression_coefficient | Points (1-5 scale) | 0.084 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -116.245*** \| -211.197*** \| -88.204*** \| 1.061*** \| 0.601*** \| 1.989***” |  |
| E2_S21 | robustness | Table S21, col Email Score (4), row Treatment | ITT with weights |  |  |  |  |  |  | 1041 | 0.810*** | 0.81 | regression_coefficient | Points (1-5 scale) | 0.082 |  |  | *** |  |  | p. 70 ✓ “Treatment \| -86.298*** \| -156.017*** \| -65.938*** \| 0.810*** \| 0.446*** \| 1.424***” |  |
| E2_S22 | robustness | Table S22, col Email Score (4), row Treatment | ITT with controls |  |  |  |  |  |  | 1027 | 0.840*** | 0.84 | regression_coefficient | Points (1-5 scale) | 0.081 |  |  | *** |  |  | p. 71 ✓ “Treatment \| -89.355*** \| -157.988*** \| -64.704*** \| 0.840*** \| 0.436*** \| 1.344***” |  |
| E2_S23 | robustness | Table S23, panel Panel A: Second stage, col Email Score (4), row Used AI | LATE with weights |  |  |  |  |  |  | 1041 | 1.205*** | 1.205 | regression_coefficient | Points (1-5 scale) | 0.123 |  |  | *** |  |  | p. 71 ✓ “Used AI \| -128.419*** \| -223.851*** \| -99.492*** \| 1.205*** \| 0.640*** \| 2.149***” |  |
| E2_S24 | robustness | Table S24, panel Panel A: Second stage, col Email Score (4), row Used AI | LATE with controls |  |  |  |  |  |  | 1027 | 1.257*** | 1.257 | regression_coefficient | Points (1-5 scale) | 0.122 |  |  | *** |  |  | p. 72 ✓ “Used AI \| -133.717*** \| -236.270*** \| -103.046*** \| 1.257*** \| 0.652*** \| 2.141***” |  |

*Why E2_S1 is the main estimate:* The authors state they use a LATE (2SLS) approach as their main specification.

### E3 — In Email task, Treatment group versus Control group on Email time spent, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_S2 | main | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user | LATE interaction with Frequent AI user |  |  |  |  |  |  | 1041 | 17.484 | 17.484 | interaction | seconds | 32.306 |  |  |  |  |  | p. 34 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493 \| 0.006 \| 0.623** \| 0.596*” |  |
| E3_S20 | robustness | Table S20, col Email Time (1), row Treatment x GPT frequent | ITT interaction with GPT frequent |  |  |  |  |  |  | 1041 | 1.307 | 1.307 | interaction | seconds | 21.64 |  |  |  |  |  | p. 69 ✓ “Treatment x GPT frequent \| 1.307 \| -25.266 \| -16.657 \| 0.108 \| 0.446*** \| 0.497***” |  |

*Why E3_S2 is the main estimate:* Main text discusses Figure 4, referring to this table for LATE interaction effects.

### E4 — In Email task, Treatment group versus Control group on Email score, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_S2 | main | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user | LATE interaction with Frequent AI user |  |  |  |  |  |  | 1041 | 0.006 | 0.006 | interaction | Points (1-5 scale) | 0.27 |  |  |  |  |  | p. 34 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493 \| 0.006 \| 0.623** \| 0.596*” |  |
| E4_S20 | robustness | Table S20, col Email Score (4), row Treatment x GPT frequent | ITT interaction with GPT frequent |  |  |  |  |  |  | 1041 | 0.108 | 0.108 | interaction | Points (1-5 scale) | 0.179 |  |  |  |  |  | p. 69 ✓ “Treatment x GPT frequent \| 1.307 \| -25.266 \| -16.657 \| 0.108 \| 0.446*** \| 0.497***” |  |

*Why E4_S2 is the main estimate:* Main text discusses Figure 4, referring to this table for LATE interaction effects.

### E5 — In Email task, Treatment group versus Control group on Email time spent, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_S3 | main | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female | LATE interaction with Female |  |  |  |  |  |  | 1041 | 23.157 | 23.157 | interaction | seconds | 30.79 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137” |  |
| E5_S20 | robustness | Table S20, col Email Time (1), row Treatment x Female | ITT interaction with Female |  |  |  |  |  |  | 1041 | 12.741 | 12.741 | interaction | seconds | 20.959 |  |  |  |  |  | p. 69 ✓ “Treatment x Female \| 12.741 \| 30.833 \| 41.309 \| -0.270 \| -0.053 \| 0.069” |  |
| E5_S21 | robustness | Table S21, col Email Time (1), row Treatment x Female | ITT interaction with Female, weighted |  |  |  |  |  |  | 1041 | 6.441 | 6.441 | interaction | seconds | 22.347 |  |  |  |  |  | p. 70 ✓ “Treatment x Female \| 6.441 \| 10.875 \| 25.519 \| -0.198 \| -0.050 \| 0.059” |  |

*Why E5_S3 is the main estimate:* Main text discusses Figure 6 and 7, referring to this table for LATE interaction effects.

### E6 — In Email task, Treatment group versus Control group on Email score, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_S3 | main | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female | LATE interaction with Female |  |  |  |  |  |  | 1041 | -0.441 | -0.441 | interaction | Points (1-5 scale) | 0.26 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137” |  |
| E6_S20 | robustness | Table S20, col Email Score (4), row Treatment x Female | ITT interaction with Female |  |  |  |  |  |  | 1041 | -0.270 | -0.27 | interaction | Points (1-5 scale) | 0.173 |  |  |  |  |  | p. 69 ✓ “Treatment x Female \| 12.741 \| 30.833 \| 41.309 \| -0.270 \| -0.053 \| 0.069” |  |
| E6_S21 | robustness | Table S21, col Email Score (4), row Treatment x Female | ITT interaction with Female, weighted |  |  |  |  |  |  | 1041 | -0.198 | -0.198 | interaction | Points (1-5 scale) | 0.184 |  |  |  |  |  | p. 70 ✓ “Treatment x Female \| 6.441 \| 10.875 \| 25.519 \| -0.198 \| -0.050 \| 0.059” |  |

*Why E6_S3 is the main estimate:* Main text discusses Figure 6 and 7, referring to this table for LATE interaction effects.

### E7 — In Email task, Treatment group versus Control group on Email time spent, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_S4 | main | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 | LATE interaction with Under 40 |  |  |  |  |  |  | 1041 | 36.034 | 36.034 | interaction | seconds | 29.264 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229” |  |

*Why E7_S4 is the main estimate:* Main text discusses Figure 6 and 7, referring to this table for LATE interaction effects.

### E8 — In Email task, Treatment group versus Control group on Email score, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_S4 | main | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 | LATE interaction with Under 40 |  |  |  |  |  |  | 1041 | 0.079 | 0.079 | interaction | Points (1-5 scale) | 0.246 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229” |  |

*Why E8_S4 is the main estimate:* Main text discusses Figure 6 and 7, referring to this table for LATE interaction effects.

### E9 — In Email task, Treatment group versus Control group on Email time spent, for Degree vs No Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_S5 | main | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree | LATE interaction with Degree |  |  |  |  |  |  | 1027 | -11.028 | -11.028 | interaction | seconds | 36.303 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122” |  |
| E9_S20 | robustness | Table S20, col Email Time (1), row Treatment x Uni | ITT interaction with Uni degree |  |  |  |  |  |  | 1027 | -7.644 | -7.644 | interaction | seconds | 24.451 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| -7.644 \| -33.169 \| -13.461 \| 0.146 \| 0.012 \| 0.030” |  |
| E9_S21 | robustness | Table S21, col Email Time (1), row Treatment x Uni | ITT interaction with Uni degree, weighted |  |  |  |  |  |  | 1027 | -25.873 | -25.873 | interaction | seconds | 22.569 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni \| -25.873 \| -68.680** \| -39.357 \| 0.174 \| -0.090 \| -0.117” |  |

*Why E9_S5 is the main estimate:* Main text discusses Figure 6 and 7, referring to this table for LATE interaction effects.

### E10 — In Email task, Treatment group versus Control group on Email score, for Degree vs No Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_S5 | main | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree | LATE interaction with Degree |  |  |  |  |  |  | 1027 | 0.215 | 0.215 | interaction | Points (1-5 scale) | 0.303 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122” |  |
| E10_S20 | robustness | Table S20, col Email Score (4), row Treatment x Uni | ITT interaction with Uni degree |  |  |  |  |  |  | 1027 | 0.146 | 0.146 | interaction | Points (1-5 scale) | 0.2 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| -7.644 \| -33.169 \| -13.461 \| 0.146 \| 0.012 \| 0.030” |  |
| E10_S21 | robustness | Table S21, col Email Score (4), row Treatment x Uni | ITT interaction with Uni degree, weighted |  |  |  |  |  |  | 1027 | 0.174 | 0.174 | interaction | Points (1-5 scale) | 0.184 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni \| -25.873 \| -68.680** \| -39.357 \| 0.174 \| -0.090 \| -0.117” |  |

*Why E10_S5 is the main estimate:* Main text discusses Figure 6 and 7, referring to this table for LATE interaction effects.

### E11 — In Email task, Treatment group versus Control group on Email time spent, for Professional vs Non-Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_S6 | main | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional | LATE interaction with Professional |  |  |  |  |  |  | 1041 | -4.803 | -4.803 | interaction | seconds | 31.667 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048” |  |
| E11_S20 | robustness | Table S20, col Email Time (1), row Treatment x Professional | ITT interaction with Professional |  |  |  |  |  |  | 1041 | -7.522 | -7.522 | interaction | seconds | 20.914 |  |  |  |  |  | p. 69 ✓ “Treatment x Professional \| -7.522 \| -36.356 \| 11.975 \| -0.021 \| 0.054 \| -0.115” |  |
| E11_S21 | robustness | Table S21, col Email Time (1), row Treatment x Professional | ITT interaction with Professional, weighted |  |  |  |  |  |  | 1041 | -17.507 | -17.507 | interaction | seconds | 20.567 |  |  |  |  |  | p. 70 ✓ “Treatment x Professional \| -17.507 \| -63.466* \| -10.098 \| 0.004 \| 0.050 \| -0.251” |  |

*Why E11_S6 is the main estimate:* Main text discusses Figure 6 and 7, referring to this table for LATE interaction effects.

### E12 — In Email task, Treatment group versus Control group on Email score, for Professional vs Non-Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_S6 | main | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional | LATE interaction with Professional |  |  |  |  |  |  | 1041 | -0.095 | -0.095 | interaction | Points (1-5 scale) | 0.266 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048” |  |
| E12_S20 | robustness | Table S20, col Email Score (4), row Treatment x Professional | ITT interaction with Professional |  |  |  |  |  |  | 1041 | -0.021 | -0.021 | interaction | Points (1-5 scale) | 0.172 |  |  |  |  |  | p. 69 ✓ “Treatment x Professional \| -7.522 \| -36.356 \| 11.975 \| -0.021 \| 0.054 \| -0.115” |  |
| E12_S21 | robustness | Table S21, col Email Score (4), row Treatment x Professional | ITT interaction with Professional, weighted |  |  |  |  |  |  | 1041 | 0.004 | 0.004 | interaction | Points (1-5 scale) | 0.169 |  |  |  |  |  | p. 70 ✓ “Treatment x Professional \| -17.507 \| -63.466* \| -10.098 \| 0.004 \| 0.050 \| -0.251” |  |

*Why E12_S6 is the main estimate:* Main text discusses Figure 6 and 7, referring to this table for LATE interaction effects.

### E13 — In Email task, Treatment group versus Control group on Email time spent, for Under 50 vs 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_S25 | main | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 | LATE interaction with Under 50 |  |  |  |  |  |  | 1041 | 115.879* | 115.879 | interaction | seconds | 45.201 |  |  | * |  |  | p. 73 ✓ “Used AI × Under 50 \| 115.879* \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220” |  |
| E13_S20 | robustness | Table S20, col Email Time (1), row Treatment × Under 50 | ITT interaction with Under 50 |  |  |  |  |  |  | 1041 | 35.910 | 35.91 | interaction | seconds | 24.319 |  |  |  |  |  | p. 69 ✓ “Treatment × Under 50 \| 35.910 \| 25.498 \| -1.975 \| 0.381 \| 0.110 \| 0.514*” |  |
| E13_S21 | robustness | Table S21, col Email Time (1), row Treatment × Under 50 | ITT interaction with Under 50, weighted |  |  |  |  |  |  | 1041 | 49.422 | 49.422 | interaction | seconds | 28.476 |  |  |  |  |  | p. 70 ✓ “Treatment × Under 50 \| 49.422 \| 33.810 \| 6.741 \| 0.372 \| 0.099 \| 0.552*” |  |

*Why E13_S25 is the main estimate:* Main text introduces the age 50 threshold as a robustness check for LATE effects.

### E14 — In Email task, Treatment group versus Control group on Email score, for Under 50 vs 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_S25 | main | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 | LATE interaction with Under 50 |  |  |  |  |  |  | 1041 | 0.241 | 0.241 | interaction | Points (1-5 scale) | 0.379 |  |  |  |  |  | p. 73 ✓ “Used AI × Under 50 \| 115.879* \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220” |  |
| E14_S20 | robustness | Table S20, col Email Score (4), row Treatment × Under 50 | ITT interaction with Under 50 |  |  |  |  |  |  | 1041 | 0.381 | 0.381 | interaction | Points (1-5 scale) | 0.201 |  |  |  |  |  | p. 69 ✓ “Treatment × Under 50 \| 35.910 \| 25.498 \| -1.975 \| 0.381 \| 0.110 \| 0.514*” |  |
| E14_S21 | robustness | Table S21, col Email Score (4), row Treatment × Under 50 | ITT interaction with Under 50, weighted |  |  |  |  |  |  | 1041 | 0.372 | 0.372 | interaction | Points (1-5 scale) | 0.235 |  |  |  |  |  | p. 70 ✓ “Treatment × Under 50 \| 49.422 \| 33.810 \| 6.741 \| 0.372 \| 0.099 \| 0.552*” |  |

*Why E14_S25 is the main estimate:* Main text introduces the age 50 threshold as a robustness check for LATE effects.

### E15 — In Email task, Treatment group versus Control group on Email time spent, for Complier vs Non-Complier

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_S19B | main | Table S19, panel Panel B: Interaction treatment x compliance, col Email Time (1), row Treatment x AI Use | ITT compliance interaction |  |  |  |  |  |  | 1041 | 28.252 | 28.252 | interaction | seconds | 29.75 |  |  |  |  |  | p. 68 ✓ “Treatment x AI Use \| 28.252 \| -17.611 \| 91.493** \| 2.027*** \| 1.289*** \| 1.940***” |  |

*Why E15_S19B is the main estimate:* This is the main test of interaction with compliance presented in the text.

### E16 — In Email task, Treatment group versus Control group on Email score, for Complier vs Non-Complier

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_S19B | main | Table S19, panel Panel B: Interaction treatment x compliance, col Email Score (4), row Treatment x AI Use | ITT compliance interaction |  |  |  |  |  |  | 1041 | 2.027*** | 2.027 | interaction | Points (1-5 scale) | 0.239 |  |  | *** |  |  | p. 68 ✓ “Treatment x AI Use \| 28.252 \| -17.611 \| 91.493** \| 2.027*** \| 1.289*** \| 1.940***” |  |

*Why E16_S19B is the main estimate:* This is the main test of interaction with compliance presented in the text.

### E17 — In Email task, Treatment group versus Control group on Email score coefficient of variation, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_T2 | main | Table 2, col CV Treated \| CV Control \| F-statistic \| p-value, row Email | Coefficient of variation comparison |  | 38.344 |  |  | 36.227 |  |  |  |  |  | CV |  |  | 0.098 | 0.098 | 1.120 |  | p. 15 ✓ “Email \| 36.227 \| 38.344 \| 1.120 \| 0.098” |  |

*Why E17_T2 is the main estimate:* Main exhibit comparing coefficient of variation.

### E18 — In Email task, Treatment group versus Control group on Email score coefficient of variation, for Professionals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_S18 | main | Table S18, panel Professionals, col CV Treated \| CV Control \| F-statistic \| p-value, row Email | Within-occupational group variation |  | 36.407 |  |  | 34.072 |  |  |  |  |  | CV |  |  | 0.171 | 0.171 | 1.142 |  | p. 67 ✓ “Email \| 34.072 \| 36.407 \| 1.142 \| 0.171 \| 39.7” |  |

*Why E18_S18 is the main estimate:* Only estimate provided.

### E19 — In Email task, Treatment group versus Control group on Email score coefficient of variation, for Managers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_S18 | main | Table S18, panel Managers, col CV Treated \| CV Control \| F-statistic \| p-value, row Email | Within-occupational group variation |  | 37.462 |  |  | 37.391 |  |  |  |  |  | CV |  |  | 0.492 | 0.492 | 1.003 |  | p. 67 ✓ “Email \| 37.391 \| 37.462 \| 1.003 \| 0.492 \| 27.7” |  |

*Why E19_S18 is the main estimate:* Only estimate provided.

### E20 — In Email task, Treatment group versus Control group on Email score coefficient of variation, for Clerical & Service

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_S18 | main | Table S18, panel Clerical & Service, col CV Treated \| CV Control \| F-statistic \| p-value, row Email | Within-occupational group variation |  | 39.273 |  |  | 31.771 |  |  |  |  |  | CV |  |  | 0.013 | 0.013 | 1.528 |  | p. 67 ✓ “Email \| 31.771 \| 39.273 \| 1.528 \| 0.013 \| 22.6” |  |

*Why E20_S18 is the main estimate:* Only estimate provided.

### E21 — In Email task, Treatment group versus Control group on Email score coefficient of variation, for Manual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_S18 | main | Table S18, panel Manual, col CV Treated \| CV Control \| F-statistic \| p-value, row Email | Within-occupational group variation |  | 46.716 |  |  | 60.384 |  |  |  |  |  | CV |  |  | 0.1 | 0.100 | 1.671 |  | p. 67 ✓ “Email \| 60.384 \| 46.716 \| 1.671 \| 0.100 \| 6.4” |  |

*Why E21_S18 is the main estimate:* Only estimate provided.

### E22 — In Email task, Treatment group versus Control group on Email score coefficient of variation, for Other

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_S18 | main | Table S18, panel Other, col CV Treated \| CV Control \| F-statistic \| p-value, row Email | Within-occupational group variation |  | 46.81 |  |  | 25.59 |  |  |  |  |  | CV |  |  | 0.009 | 0.009 | 3.346 |  | p. 67 ✓ “Email \| 25.590 \| 46.810 \| 3.346 \| 0.009 \| 3.7” |  |

*Why E22_S18 is the main estimate:* Only estimate provided.

### E23 — In Email task, Treatment group versus Control group on Email task compliance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_S1 | main | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment | First stage, basic |  |  |  |  |  |  | 1041 | 0.666*** | 0.666 | regression_coefficient |  | 0.022 |  |  | *** |  |  | p. 34 ✓ “Treatment \| 0.666*** \| 0.668*** \| 0.631*** \| 0.666*** \| 0.668*** \| 0.631***” |  |
| E23_S23 | robustness | Table S23, panel Panel B: First stage, col Email Time (1), row Treatment | First stage with weights |  |  |  |  |  |  | 1041 | 0.672*** | 0.672 | regression_coefficient |  | 0.022 |  |  | *** |  |  | p. 71 ✓ “Treatment \| 0.672*** \| 0.697*** \| 0.663*** \| 0.672*** \| 0.697*** \| 0.663***” |  |
| E23_S24 | robustness | Table S24, panel Panel B: First stage, col Email Time (1), row Treatment | First stage with controls |  |  |  |  |  |  | 1027 | 0.668*** | 0.668 | regression_coefficient |  | 0.022 |  |  | *** |  |  | p. 72 ✓ “Treatment \| 0.668*** \| 0.669*** \| 0.628*** \| 0.668*** \| 0.669*** \| 0.628***” |  |

*Why E23_S1 is the main estimate:* First stage estimate corresponding to the main LATE model.

### E24 — In Email task, Treatment group versus Control group on Email task compliance, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_S2 | main | Table S2, panel Panel B: First stage, col Email Time (1), row Treatment × Frequent AI user | First stage interaction with Frequent AI user |  |  |  |  |  |  | 1041 | 0.077 | 0.077 | interaction |  | 0.047 |  |  |  |  |  | p. 34 ✓ “Treatment × Frequent AI user \| 0.077 \| 0.051 \| 0.057 \| 0.077 \| 0.051 \| 0.057” |  |

*Why E24_S2 is the main estimate:* First stage estimate for the respective interaction model.

### E25 — In Email task, Treatment group versus Control group on Email task compliance, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_S3 | main | Table S3, panel Panel B: First stage, col Email Time (1), row Treatment × Female | First stage interaction with Female |  |  |  |  |  |  | 1041 | 0.021 | 0.021 | interaction |  | 0.048 |  |  |  |  |  | p. 35 ✓ “Treatment × Female \| 0.021 \| -0.037 \| -0.008 \| 0.021 \| -0.037 \| -0.008” |  |

*Why E25_S3 is the main estimate:* First stage estimate for the respective interaction model.

### E26 — In Email task, Treatment group versus Control group on Email task compliance, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_S4 | main | Table S4, panel Panel B: First stage, col Email Time (1), row Treatment × Under 40 | First stage interaction with Under 40 |  |  |  |  |  |  | 1041 | 0.054 | 0.054 | interaction |  | 0.044 |  |  |  |  |  | p. 36 ✓ “Treatment × Under 40 \| 0.054 \| 0.052 \| 0.106* \| 0.054 \| 0.052 \| 0.106*” |  |

*Why E26_S4 is the main estimate:* First stage estimate for the respective interaction model.

### E27 — In Email task, Treatment group versus Control group on Email task compliance, for Degree vs No Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_S5 | main | Table S5, panel Panel B: First stage, col Email Time (1), row Treatment × Degree | First stage interaction with Degree |  |  |  |  |  |  | 1027 | 0.002 | 0.002 | interaction |  | 0.055 |  |  |  |  |  | p. 37 ✓ “Treatment × Degree \| 0.002 \| -0.020 \| 0.048 \| 0.002 \| -0.020 \| 0.048” |  |

*Why E27_S5 is the main estimate:* First stage estimate for the respective interaction model.

### E28 — In Email task, Treatment group versus Control group on Email task compliance, for Professional vs Non-Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_S6 | main | Table S6, panel Panel B: First stage, col Email Time (1), row Treatment × Professional | First stage interaction with Professional |  |  |  |  |  |  | 1041 | 0.033 | 0.033 | interaction |  | 0.048 |  |  |  |  |  | p. 38 ✓ “Treatment × Professional \| 0.033 \| 0.033 \| -0.040 \| 0.033 \| 0.033 \| -0.040” |  |

*Why E28_S6 is the main estimate:* First stage estimate for the respective interaction model.

### E29 — In Email task, Treatment group versus Control group on Email task compliance, for Under 50 vs 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_S25 | main | Table S25, panel Panel B: First stage, col Email Time (1), row Treatment × Under 50 | First stage interaction with Under 50 |  |  |  |  |  |  | 1041 | 0.199*** | 0.199 | interaction |  | 0.055 |  |  | *** |  |  | p. 73 ✓ “Treatment × Under 50 \| 0.199*** \| 0.107* \| 0.187*** \| 0.199*** \| 0.107* \| 0.187***” |  |

*Why E29_S25 is the main estimate:* First stage estimate for the respective interaction model.

### E30 — In Email task, Treatment group versus Control group on Email task compliance, for Mobile device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_S12 | main | Table S12, panel Email, col Mobile device, row AI: Yes | Descriptive compliance by device type |  | 5 |  |  | 75 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 42 ✓ “AI: Yes \| 19 (5%) \| 22 (15%) \| 258 (75%) \| 116 (73%)” |  |

*Why E30_S12 is the main estimate:* Only estimate provided.

### E31 — In Email task, Treatment group versus Control group on Email task compliance, for Other device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_S12 | main | Table S12, panel Email, col Other device, row AI: Yes | Descriptive compliance by device type |  | 15 |  |  | 73 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 42 ✓ “AI: Yes \| 19 (5%) \| 22 (15%) \| 258 (75%) \| 116 (73%)” |  |

*Why E31_S12 is the main estimate:* Only estimate provided.

### E32 — In Email task, Treatment group versus Control group on Email score, for Mobile device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_S12 | main | Table S12, panel Email, col Mobile device, row Mean score (SD) | Descriptive mean by device type |  | 3.1 | 1.2 |  | 3.9 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 3.1 (1.2) \| 3.1 (1.2) \| 3.9 (1.4) \| 3.9 (1.4)” |  |

*Why E32_S12 is the main estimate:* Only estimate provided.

### E33 — In Email task, Treatment group versus Control group on Email score, for Other device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_S12 | main | Table S12, panel Email, col Other device, row Mean score (SD) | Descriptive mean by device type |  | 3.1 | 1.2 |  | 3.9 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 3.1 (1.2) \| 3.1 (1.2) \| 3.9 (1.4) \| 3.9 (1.4)” |  |

*Why E33_S12 is the main estimate:* Only estimate provided.

### E34 — In Email task, Treatment group versus Control group on Email time spent, for Mobile device

*No estimate mapped.*

### E35 — In Email task, Treatment group versus Control group on Email time spent, for Other device

*No estimate mapped.*

### E36 — In Email task, Treatment group versus Control group on Email task compliance, for Age 15-35

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_S16 | main | Table S16, panel Email, col Complier, row 15 - 35 | Descriptive compliance by age group |  | 88 |  |  | 84 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 53 ✓ “15 - 35 \| 186 (88%) \| 26 (12%) \| 159 (84%) \| 31 (16%)” |  |

*Why E36_S16 is the main estimate:* Only estimate provided.

### E37 — In Email task, Treatment group versus Control group on Email task compliance, for Age 36-50

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_S16 | main | Table S16, panel Email, col Complier, row 36 - 50 | Descriptive compliance by age group |  | 95 |  |  | 75 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 53 ✓ “36 - 50 \| 219 (95%) \| 12 (5%) \| 163 (75%) \| 53 (25%)” |  |

*Why E37_S16 is the main estimate:* Only estimate provided.

### E38 — In Email task, Treatment group versus Control group on Email task compliance, for Age 51+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_S16 | main | Table S16, panel Email, col Complier, row 51+ | Descriptive compliance by age group |  | 97 |  |  | 53 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 53 ✓ “51+ \| 91 (97%) \| 3 (3%) \| 52 (53%) \| 46 (47%)” |  |

*Why E38_S16 is the main estimate:* Only estimate provided.

### E39 — In Email task, Treatment group versus Control group on Email task Turnitin AI detection score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_S17 | main | Table S17, col Treat. \| Control, row Mean | Descriptive mean Turnitin AI detection score |  | 86.7 |  |  | 97.8 |  |  |  |  |  | percentage |  |  |  |  |  |  | p. 53 ✓ “Mean \| 97.8 \| 86.7 \| 25.2 \| 0.0 \| 13.5 \| 0.0” |  |

*Why E39_S17 is the main estimate:* Only estimate provided.

### E40 — In Assessment task, Treatment group versus Control group on Assessment time spent, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_S1 | main | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI | LATE, basic |  |  |  |  |  |  | 1041 | -234.902*** | -234.902 | regression_coefficient | seconds | 18.99 |  |  | *** |  |  | p. 34 ✓ “Used AI \| -134.010*** \| -234.902*** \| -101.230*** \| 1.262*** \| 0.645*** \| 2.137***” | p. 13 ✓ “Predicted time savings range between 101 and 235 seconds” |
| E40_S11 | supporting | Table S11, col Control \| Treatment, row Assessment \| Median time | Descriptive medians by arm |  | 287.3 |  |  | 132.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Assessment \| Median time \| 287.3 \| 132.4” |  |
| E40_S19A | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Ass. Time (2), row Treatment | ITT, unconditional |  |  |  |  |  |  | 1041 | -156.995*** | -156.995 | regression_coefficient | seconds | 13.084 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -89.212*** \| -156.995*** \| -63.840*** \| 0.840*** \| 0.431*** \| 1.348***” |  |
| E40_S19C | robustness | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Ass. Time (2), row Treatment | ITT, excluding non-compliers |  |  |  |  |  |  | 872 | -211.197*** | -211.197 | regression_coefficient | seconds | 13.946 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -116.245*** \| -211.197*** \| -88.204*** \| 1.061*** \| 0.601*** \| 1.989***” |  |
| E40_S21 | robustness | Table S21, col Ass. Time (2), row Treatment | ITT with weights |  |  |  |  |  |  | 1041 | -156.017*** | -156.017 | regression_coefficient | seconds | 13.113 |  |  | *** |  |  | p. 70 ✓ “Treatment \| -86.298*** \| -156.017*** \| -65.938*** \| 0.810*** \| 0.446*** \| 1.424***” |  |
| E40_S22 | robustness | Table S22, col Ass. Time (2), row Treatment | ITT with controls |  |  |  |  |  |  | 1027 | -157.988*** | -157.988 | regression_coefficient | seconds | 13.135 |  |  | *** |  |  | p. 71 ✓ “Treatment \| -89.355*** \| -157.988*** \| -64.704*** \| 0.840*** \| 0.436*** \| 1.344***” |  |
| E40_S23 | robustness | Table S23, panel Panel A: Second stage, col Ass. Time (2), row Used AI | LATE with weights |  |  |  |  |  |  | 1041 | -223.851*** | -223.851 | regression_coefficient | seconds | 18.284 |  |  | *** |  |  | p. 71 ✓ “Used AI \| -128.419*** \| -223.851*** \| -99.492*** \| 1.205*** \| 0.640*** \| 2.149***” |  |
| E40_S24 | robustness | Table S24, panel Panel A: Second stage, col Ass. Time (2), row Used AI | LATE with controls |  |  |  |  |  |  | 1027 | -236.270*** | -236.27 | regression_coefficient | seconds | 19.151 |  |  | *** |  |  | p. 72 ✓ “Used AI \| -133.717*** \| -236.270*** \| -103.046*** \| 1.257*** \| 0.652*** \| 2.141***” |  |

*Why E40_S1 is the main estimate:* The authors state they use a LATE (2SLS) approach as their main specification.

### E41 — In Assessment task, Treatment group versus Control group on Assessment score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_1 | main | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI | 2SLS estimation of LATE (second stage) |  |  |  |  |  |  | 1041 | 0.645*** | 0.645 | regression_coefficient | Points | 0.095 |  |  | *** |  |  | p. 34 ✓ “Used AI \| -134.010*** \| -234.902*** \| -101.230*** \| 1.262*** \| 0.645*** \| 2.137***” | p. 13 ✓ “boosted scores in the assessment task by only 0.65 points” |
| E41_2 | supporting | Table S11, row Assessment Mean score (SD) | Comparison of unadjusted means |  | 2.4 | 0.9 |  | 2.9 | 1.2 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 2.4 (0.9) \| 2.9 (1.2)” |  |
| E41_3 | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Ass. Score (5), row Treatment | Unconditional ITT |  |  |  |  |  |  | 1041 | 0.431*** | 0.431 | regression_coefficient | Points | 0.064 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -89.212*** \| -156.995*** \| -63.840*** \| 0.840*** \| 0.431*** \| 1.348***” |  |
| E41_4 | robustness | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Ass. Score (5), row Treatment | Unconditional ITT excluding non-compliers |  |  |  |  |  |  | 872 | 0.601*** | 0.601 | regression_coefficient | Points | 0.069 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -116.245*** \| -211.197*** \| -88.204*** \| 1.061*** \| 0.601*** \| 1.989***” |  |
| E41_5 | robustness | Table S21, col Ass. Score (5), row Treatment | ITT with weights |  |  |  |  |  |  | 1041 | 0.446*** | 0.446 | regression_coefficient | Points | 0.064 |  |  | *** |  |  | p. 70 ✓ “Treatment \| -86.298*** \| -156.017*** \| -65.938*** \| 0.810*** \| 0.446*** \| 1.424***” |  |
| E41_6 | robustness | Table S22, col Ass. Score (5), row Treatment | ITT with controls |  |  |  |  |  |  | 1027 | 0.436*** | 0.436 | regression_coefficient | Points | 0.064 |  |  | *** |  |  | p. 71 ✓ “Treatment \| -89.355*** \| -157.988*** \| -64.704*** \| 0.840*** \| 0.436*** \| 1.344***” |  |
| E41_7 | robustness | Table S23, panel Panel A: Second stage, col Ass. Score (5), row Used AI | LATE with weights |  |  |  |  |  |  | 1041 | 0.640*** | 0.64 | regression_coefficient | Points | 0.092 |  |  | *** |  |  | p. 71 ✓ “Used AI \| -128.419*** \| -223.851*** \| -99.492*** \| 1.205*** \| 0.640*** \| 2.149***” |  |
| E41_8 | robustness | Table S24, panel Panel A: Second stage, col Ass. Score (5), row Used AI | LATE with controls |  |  |  |  |  |  | 1027 | 0.652*** | 0.652 | regression_coefficient | Points | 0.095 |  |  | *** |  |  | p. 72 ✓ “Used AI \| -133.717*** \| -236.270*** \| -103.046*** \| 1.257*** \| 0.652*** \| 2.141***” |  |

*Why E41_1 is the main estimate:* The 2SLS estimate is the main specification the text quotes to present the effect of AI use on assessment scores.

### E42 — In Assessment task, Treatment group versus Control group on Assessment time spent, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_1 | main | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user | 2SLS interaction |  |  |  |  |  |  | 1041 | -19.931 | -19.931 | interaction | seconds | 42.51 |  |  |  |  |  | p. 34 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493 \| 0.006 \| 0.623** \| 0.596*” |  |
| E42_2 | robustness | Table S20, col Ass. Time (2), row Treatment x GPT frequent | ITT interaction |  |  |  |  |  |  | 1041 | -25.266 | -25.266 | interaction | seconds | 28.927 |  |  |  |  |  | p. 69 ✓ “Treatment x GPT frequent \| 1.307 \| -25.266 \| -16.657 \| 0.108 \| 0.446*** \| 0.497***” |  |

*Why E42_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test of this interaction as presented in the text.

### E43 — In Assessment task, Treatment group versus Control group on Assessment score, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_1 | main | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user | 2SLS interaction |  |  |  |  |  |  | 1041 | 0.623** | 0.623 | interaction | Points | 0.214 |  |  | ** |  |  | p. 34 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493 \| 0.006 \| 0.623** \| 0.596*” |  |
| E43_2 | robustness | Table S20, col Ass. Score (5), row Treatment x GPT frequent | ITT interaction |  |  |  |  |  |  | 1041 | 0.446*** | 0.446 | interaction | Points | 0.141 |  |  | *** |  |  | p. 69 ✓ “Treatment x GPT frequent \| 1.307 \| -25.266 \| -16.657 \| 0.108 \| 0.446*** \| 0.497***” |  |

*Why E43_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test.

### E44 — In Assessment task, Treatment group versus Control group on Assessment time spent, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_1 | main | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female | 2SLS interaction |  |  |  |  |  |  | 1041 | 33.796 | 33.796 | interaction | seconds | 41.507 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137” |  |
| E44_2 | robustness | Table S20, col Ass. Time (2), row Treatment x Female | ITT interaction |  |  |  |  |  |  | 1041 | 30.833 | 30.833 | interaction | seconds | 28.013 |  |  |  |  |  | p. 69 ✓ “Treatment x Female \| 12.741 \| 30.833 \| 41.309 \| -0.270 \| -0.053 \| 0.069” |  |
| E44_3 | robustness | Table S21, col Ass. Time (2), row Treatment x Female | ITT interaction with weights |  |  |  |  |  |  | 1041 | 10.875 | 10.875 | interaction | seconds | 29.546 |  |  |  |  |  | p. 70 ✓ “Treatment x Female \| 6.441 \| 10.875 \| 25.519 \| -0.198 \| -0.050 \| 0.059” |  |

*Why E44_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test.

### E45 — In Assessment task, Treatment group versus Control group on Assessment score, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_1 | main | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female | 2SLS interaction |  |  |  |  |  |  | 1041 | -0.045 | -0.045 | interaction | Points | 0.208 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137” |  |
| E45_2 | robustness | Table S20, col Ass. Score (5), row Treatment x Female | ITT interaction |  |  |  |  |  |  | 1041 | -0.053 | -0.053 | interaction | Points | 0.137 |  |  |  |  |  | p. 69 ✓ “Treatment x Female \| 12.741 \| 30.833 \| 41.309 \| -0.270 \| -0.053 \| 0.069” |  |
| E45_3 | robustness | Table S21, col Ass. Score (5), row Treatment x Female | ITT interaction with weights |  |  |  |  |  |  | 1041 | -0.050 | -0.05 | interaction | Points | 0.144 |  |  |  |  |  | p. 70 ✓ “Treatment x Female \| 6.441 \| 10.875 \| 25.519 \| -0.198 \| -0.050 \| 0.059” |  |

*Why E45_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test.

### E46 — In Assessment task, Treatment group versus Control group on Assessment time spent, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_1 | main | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 | 2SLS interaction |  |  |  |  |  |  | 1041 | 61.717 | 61.717 | interaction | seconds | 38.146 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229” |  |

*Why E46_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test.

### E47 — In Assessment task, Treatment group versus Control group on Assessment score, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E47_1 | main | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 | 2SLS interaction |  |  |  |  |  |  | 1041 | -0.010 | -0.01 | interaction | Points | 0.19 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229” |  |

*Why E47_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test.

### E48 — In Assessment task, Treatment group versus Control group on Assessment time spent, for Degree vs No Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E48_1 | main | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree | 2SLS interaction |  |  |  |  |  |  | 1027 | -55.758 | -55.758 | interaction | seconds | 46.408 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122” |  |
| E48_2 | robustness | Table S20, col Ass. Time (2), row Treatment x Uni | ITT interaction |  |  |  |  |  |  | 1027 | -33.169 | -33.169 | interaction | seconds | 32.513 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| -7.644 \| -33.169 \| -13.461 \| 0.146 \| 0.012 \| 0.030” |  |
| E48_3 | robustness | Table S21, col Ass. Time (2), row Treatment x Uni | ITT interaction with weights |  |  |  |  |  |  | 1027 | -68.680** | -68.68 | interaction | seconds | 29.637 |  |  | ** |  |  | p. 70 ✓ “Treatment x Uni \| -25.873 \| -68.680** \| -39.357 \| 0.174 \| -0.090 \| -0.117” |  |

*Why E48_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test.

### E49 — In Assessment task, Treatment group versus Control group on Assessment score, for Degree vs No Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_1 | main | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree | 2SLS interaction |  |  |  |  |  |  | 1027 | 0.037 | 0.037 | interaction | Points | 0.232 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122” |  |
| E49_2 | robustness | Table S20, col Ass. Score (5), row Treatment x Uni | ITT interaction |  |  |  |  |  |  | 1027 | 0.012 | 0.012 | interaction | Points | 0.159 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| -7.644 \| -33.169 \| -13.461 \| 0.146 \| 0.012 \| 0.030” |  |
| E49_3 | robustness | Table S21, col Ass. Score (5), row Treatment x Uni | ITT interaction with weights |  |  |  |  |  |  | 1027 | -0.090 | -0.09 | interaction | Points | 0.144 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni \| -25.873 \| -68.680** \| -39.357 \| 0.174 \| -0.090 \| -0.117” |  |

*Why E49_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test.

### E50 — In Assessment task, Treatment group versus Control group on Assessment time spent, for Professional vs Non-Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_1 | main | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional | 2SLS interaction |  |  |  |  |  |  | 1041 | -43.670 | -43.67 | interaction | seconds | 41.413 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048” |  |
| E50_2 | robustness | Table S20, col Ass. Time (2), row Treatment x Professional | ITT interaction |  |  |  |  |  |  | 1041 | -36.356 | -36.356 | interaction | seconds | 27.934 |  |  |  |  |  | p. 69 ✓ “Treatment x Professional \| -7.522 \| -36.356 \| 11.975 \| -0.021 \| 0.054 \| -0.115” |  |
| E50_3 | robustness | Table S21, col Ass. Time (2), row Treatment x Professional | ITT interaction with weights |  |  |  |  |  |  | 1041 | -63.466* | -63.466 | interaction | seconds | 27.122 |  |  | * |  |  | p. 70 ✓ “Treatment x Professional \| -17.507 \| -63.466* \| -10.098 \| 0.004 \| 0.050 \| -0.251” |  |

*Why E50_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test.

### E51 — In Assessment task, Treatment group versus Control group on Assessment score, for Professional vs Non-Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_1 | main | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional | 2SLS interaction |  |  |  |  |  |  | 1041 | 0.050 | 0.05 | interaction | Points | 0.206 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048” |  |
| E51_2 | robustness | Table S20, col Ass. Score (5), row Treatment x Professional | ITT interaction |  |  |  |  |  |  | 1041 | 0.054 | 0.054 | interaction | Points | 0.136 |  |  |  |  |  | p. 69 ✓ “Treatment x Professional \| -7.522 \| -36.356 \| 11.975 \| -0.021 \| 0.054 \| -0.115” |  |
| E51_3 | robustness | Table S21, col Ass. Score (5), row Treatment x Professional | ITT interaction with weights |  |  |  |  |  |  | 1041 | 0.050 | 0.05 | interaction | Points | 0.132 |  |  |  |  |  | p. 70 ✓ “Treatment x Professional \| -17.507 \| -63.466* \| -10.098 \| 0.004 \| 0.050 \| -0.251” |  |

*Why E51_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test.

### E52 — In Assessment task, Treatment group versus Control group on Assessment time spent, for Under 50 vs 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_1 | main | Table S25, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 50 | LATE interaction with age |  |  |  |  |  |  | 1041 | 84.392 | 84.392 | interaction | seconds | 52.484 |  |  |  |  |  | p. 73 ✓ “Used AI × Under 50 \| 115.879* \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220” |  |
| E52_2 | robustness | Table S20, col Ass. Time (2), row Treatment × Under 50 | ITT interaction |  |  |  |  |  |  | 1041 | 25.498 | 25.498 | interaction | seconds | 32.312 |  |  |  |  |  | p. 69 ✓ “Treatment × Under 50 \| 35.910 \| 25.498 \| -1.975 \| 0.381 \| 0.110 \| 0.514*” |  |
| E52_3 | robustness | Table S21, col Ass. Time (2), row Treatment × Under 50 | ITT interaction with weights |  |  |  |  |  |  | 1041 | 33.810 | 33.81 | interaction | seconds | 37.501 |  |  |  |  |  | p. 70 ✓ “Treatment × Under 50 \| 49.422 \| 33.810 \| 6.741 \| 0.372 \| 0.099 \| 0.552*” |  |

*Why E52_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test for this robustness check mentioned in the text.

### E53 — In Assessment task, Treatment group versus Control group on Assessment score, for Under 50 vs 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_1 | main | Table S25, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 50 | LATE interaction with age |  |  |  |  |  |  | 1041 | 0.067 | 0.067 | interaction | Points | 0.263 |  |  |  |  |  | p. 73 ✓ “Used AI × Under 50 \| 115.879* \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220” |  |
| E53_2 | robustness | Table S20, col Ass. Score (5), row Treatment × Under 50 | ITT interaction |  |  |  |  |  |  | 1041 | 0.110 | 0.11 | interaction | Points | 0.16 |  |  |  |  |  | p. 69 ✓ “Treatment × Under 50 \| 35.910 \| 25.498 \| -1.975 \| 0.381 \| 0.110 \| 0.514*” |  |
| E53_3 | robustness | Table S21, col Ass. Score (5), row Treatment × Under 50 | ITT interaction with weights |  |  |  |  |  |  | 1041 | 0.099 | 0.099 | interaction | Points | 0.184 |  |  |  |  |  | p. 70 ✓ “Treatment × Under 50 \| 49.422 \| 33.810 \| 6.741 \| 0.372 \| 0.099 \| 0.552*” |  |

*Why E53_1 is the main estimate:* The 2SLS interaction model represents the paper's preferred test.

### E54 — In Assessment task, Treatment group versus Control group on Assessment time spent, for Complier vs Non-Complier

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E54_1 | main | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Time (2), row Treatment x AI Use | ITT Interaction treatment x compliance |  |  |  |  |  |  | 1041 | -17.611 | -17.611 | interaction | seconds | 43.225 |  |  |  |  |  | p. 68 ✓ “Treatment x AI Use \| 28.252 \| -17.611 \| 91.493** \| 2.027*** \| 1.289*** \| 1.940***” |  |

*Why E54_1 is the main estimate:* Only available estimate of this interaction.

### E55 — In Assessment task, Treatment group versus Control group on Assessment score, for Complier vs Non-Complier

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_1 | main | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Score (5), row Treatment x AI Use | ITT Interaction treatment x compliance |  |  |  |  |  |  | 1041 | 1.289*** | 1.289 | interaction | Points | 0.214 |  |  | *** |  |  | p. 68 ✓ “Treatment x AI Use \| 28.252 \| -17.611 \| 91.493** \| 2.027*** \| 1.289*** \| 1.940***” |  |

*Why E55_1 is the main estimate:* Only available estimate of this interaction.

### E56 — In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_1 | main | Table 2, row Assessment | Comparison of CV |  | 35.552 |  |  | 41.525 |  |  |  |  | other |  |  |  | 0.0 |  | 1.364 |  | p. 15 ✓ “Assessment \| 41.525 \| 35.552 \| 1.364 \| 0.000” |  |

*Why E56_1 is the main estimate:* The main exhibit testing within-task variation in the sample.

### E57 — In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Professionals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_1 | main | Table S18, panel Professionals, row Assess. | Comparison of CV |  | 33.423 |  |  | 40.196 |  |  |  |  | other |  |  |  | 0.004 |  | 1.446 |  | p. 67 ✓ “ \| Assess. \| 40.196 \| 33.423 \| 1.446 \| 0.004 \| \|” |  |

*Why E57_1 is the main estimate:* Only available estimate for this subgroup.

### E58 — In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Managers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_1 | main | Table S18, panel Managers, row Assess. | Comparison of CV |  | 37.156 |  |  | 40.317 |  |  |  |  | other |  |  |  | 0.164 |  | 1.177 |  | p. 67 ✓ “ \| Assess. \| 40.317 \| 37.156 \| 1.177 \| 0.164 \| \|” |  |

*Why E58_1 is the main estimate:* Only available estimate for this subgroup.

### E59 — In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Clerical & Service

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_1 | main | Table S18, panel Clerical & Service, row Assess. | Comparison of CV |  | 36.275 |  |  | 40.574 |  |  |  |  | other |  |  |  | 0.113 |  | 1.251 |  | p. 67 ✓ “ \| Assess. \| 40.574 \| 36.275 \| 1.251 \| 0.113 \| \|” |  |

*Why E59_1 is the main estimate:* Only available estimate for this subgroup.

### E60 — In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Manual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_1 | main | Table S18, panel Manual, row Assess. | Comparison of CV |  | 39.038 |  |  | 56.921 |  |  |  |  | other |  |  |  | 0.03 |  | 2.126 |  | p. 67 ✓ “ \| Assess. \| 56.921 \| 39.038 \| 2.126 \| 0.030 \| \|” |  |

*Why E60_1 is the main estimate:* Only available estimate for this subgroup.

### E61 — In Assessment task, Treatment group versus Control group on Assessment score coefficient of variation, for Other

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E61_1 | main | Table S18, panel Other, row Assess. | Comparison of CV |  | 32.856 |  |  | 31.18 |  |  |  |  | other |  |  |  | 0.421 |  | 1.110 |  | p. 67 ✓ “ \| Assess. \| 31.180 \| 32.856 \| 1.110 \| 0.421 \| \|” |  |

*Why E61_1 is the main estimate:* Only available estimate for this subgroup.

### E62 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E62_1 | main | Table S1, panel Panel B: First stage, col Ass. Time (2), row Treatment | First stage |  |  |  |  |  |  | 1041 | 0.668*** | 0.668 | regression_coefficient | percentage points | 0.022 |  |  | *** |  |  | p. 34 ✓ “Treatment \| 0.666*** \| 0.668*** \| 0.631*** \| 0.666*** \| 0.668*** \| 0.631***” |  |
| E62_2 | robustness | Table S23, panel Panel B: First stage, col Ass. Time (2), row Treatment | First stage with weights |  |  |  |  |  |  | 1041 | 0.697*** | 0.697 | regression_coefficient | percentage points | 0.021 |  |  | *** |  |  | p. 71 ✓ “Treatment \| 0.672*** \| 0.697*** \| 0.663*** \| 0.672*** \| 0.697*** \| 0.663***” |  |
| E62_3 | robustness | Table S24, panel Panel B: First stage, col Ass. Time (2), row Treatment | First stage with controls |  |  |  |  |  |  | 1027 | 0.669*** | 0.669 | regression_coefficient | percentage points | 0.022 |  |  | *** |  |  | p. 72 ✓ “Treatment \| 0.668*** \| 0.669*** \| 0.628*** \| 0.668*** \| 0.669*** \| 0.628***” |  |

*Why E62_1 is the main estimate:* The first stage of the preferred 2SLS model estimates the treatment effect on compliance.

### E63 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_1 | main | Table S2, panel Panel B: First stage, col Ass. Time (2), row Treatment × Frequent AI user | First stage interaction |  |  |  |  |  |  | 1041 | 0.051 | 0.051 | interaction | percentage points | 0.047 |  |  |  |  |  | p. 34 ✓ “Treatment × Frequent AI user \| 0.077 \| 0.051 \| 0.057 \| 0.077 \| 0.051 \| 0.057” |  |

*Why E63_1 is the main estimate:* The first stage interaction of the paper's preferred model.

### E64 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_1 | main | Table S3, panel Panel B: First stage, col Ass. Time (2), row Treatment × Female | First stage interaction |  |  |  |  |  |  | 1041 | -0.037 | -0.037 | interaction | percentage points | 0.047 |  |  |  |  |  | p. 35 ✓ “Treatment × Female \| 0.021 \| -0.037 \| -0.008 \| 0.021 \| -0.037 \| -0.008” |  |

*Why E64_1 is the main estimate:* The first stage interaction of the paper's preferred model.

### E65 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_1 | main | Table S4, panel Panel B: First stage, col Ass. Time (2), row Treatment × Under 40 | First stage interaction |  |  |  |  |  |  | 1041 | 0.052 | 0.052 | interaction | percentage points | 0.043 |  |  |  |  |  | p. 36 ✓ “Treatment × Under 40 \| 0.054 \| 0.052 \| 0.106* \| 0.054 \| 0.052 \| 0.106*” |  |

*Why E65_1 is the main estimate:* The first stage interaction of the paper's preferred model.

### E66 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Degree vs No Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_1 | main | Table S5, panel Panel B: First stage, col Ass. Time (2), row Treatment × Degree | First stage interaction |  |  |  |  |  |  | 1027 | -0.020 | -0.02 | interaction | percentage points | 0.054 |  |  |  |  |  | p. 37 ✓ “Treatment × Degree \| 0.002 \| -0.020 \| 0.048 \| 0.002 \| -0.020 \| 0.048” |  |

*Why E66_1 is the main estimate:* The first stage interaction of the paper's preferred model.

### E67 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Professional vs Non-Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_1 | main | Table S6, panel Panel B: First stage, col Ass. Time (2), row Treatment × Professional | First stage interaction |  |  |  |  |  |  | 1041 | 0.033 | 0.033 | interaction | percentage points | 0.047 |  |  |  |  |  | p. 38 ✓ “Treatment × Professional \| 0.033 \| 0.033 \| -0.040 \| 0.033 \| 0.033 \| -0.040” |  |

*Why E67_1 is the main estimate:* The first stage interaction of the paper's preferred model.

### E68 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Under 50 vs 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_1 | main | Table S25, panel Panel B: First stage, col Ass. Time (2), row Treatment × Under 50 | First stage interaction |  |  |  |  |  |  | 1041 | 0.107* | 0.107 | interaction | percentage points | 0.054 |  |  | * |  |  | p. 73 ✓ “Treatment × Under 50 \| 0.199*** \| 0.107* \| 0.187*** \| 0.199*** \| 0.107* \| 0.187***” |  |

*Why E68_1 is the main estimate:* Only available estimate for this interaction.

### E69 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Mobile device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E69_1 | main | Table S12, col Mobile device, row AI: Yes | Descriptive cross-tabulation | 386 | 3.0 |  | 346 | 70.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “AI: Yes \| 11 (3%) \| 19 (13%) \| 243 (70%) \| 122 (77%)” |  |

*Why E69_1 is the main estimate:* Only available estimate for this subgroup.

### E70 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Other device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_1 | main | Table S12, col Other device, row AI: Yes | Descriptive cross-tabulation | 151 | 13.0 |  | 158 | 77.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “AI: Yes \| 11 (3%) \| 19 (13%) \| 243 (70%) \| 122 (77%)” |  |

*Why E70_1 is the main estimate:* Only available estimate for this subgroup.

### E71 — In Assessment task, Treatment group versus Control group on Assessment score, for Mobile device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_1 | main | Table S12, col Mobile device, row Mean score (SD) | Descriptive cross-tabulation |  | 2.4 | 0.9 |  | 2.8 | 1.2 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 2.4 (0.9) \| 2.4 (0.8) \| 2.8 (1.2) \| 2.9 (1.2)” |  |

*Why E71_1 is the main estimate:* Only available estimate for this subgroup.

### E72 — In Assessment task, Treatment group versus Control group on Assessment score, for Other device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_1 | main | Table S12, col Other device, row Mean score (SD) | Descriptive cross-tabulation |  | 2.4 | 0.8 |  | 2.9 | 1.2 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 2.4 (0.9) \| 2.4 (0.8) \| 2.8 (1.2) \| 2.9 (1.2)” |  |

*Why E72_1 is the main estimate:* Only available estimate for this subgroup.

### E73 — In Assessment task, Treatment group versus Control group on Assessment time spent, for Mobile device

*No estimate mapped.*

### E74 — In Assessment task, Treatment group versus Control group on Assessment time spent, for Other device

*No estimate mapped.*

### E75 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Age 15-35

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_1 | main | Table S16, panel Assessment, col 15 - 35, row 15 - 35 | Descriptive cross-tabulation |  | 8.0 |  |  | 81.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “ \| 15 - 35 \| 194 (92%) \| 18 (8%) \| 153 (81%) \| 37 (19%) \|” |  |

*Why E75_1 is the main estimate:* Only available estimate for this subgroup.

### E76 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Age 36-50

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E76_1 | main | Table S16, panel Assessment, col 36 - 50, row 36 - 50 | Descriptive cross-tabulation |  | 4.0 |  |  | 71.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “ \| 36 - 50 \| 221 (96%) \| 10 (4%) \| 154 (71%) \| 62 (29%) \|” |  |

*Why E76_1 is the main estimate:* Only available estimate for this subgroup.

### E77 — In Assessment task, Treatment group versus Control group on Assessment task compliance, for Age 51+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E77_1 | main | Table S16, panel Assessment, col 51+, row 51+ | Descriptive cross-tabulation |  | 2.0 |  |  | 59.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “ \| 51+ \| 92 (98%) \| 2 (2%) \| 58 (59%) \| 40 (41%) \|” |  |

*Why E77_1 is the main estimate:* Only available estimate for this subgroup.

### E78 — In Assessment task, Treatment group versus Control group on Assessment task Turnitin AI detection score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E78_1 | main | Table S17, col Assessment, row Mean | Descriptive comparison |  | 0.0 |  |  | 25.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Mean \| 97.8 \| 86.7 \| 25.2 \| 0.0 \| 13.5 \| 0.0” |  |

*Why E78_1 is the main estimate:* Only available estimate for this comparison.

### E79 — In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E79_1 | main | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS estimation of LATE (second stage) |  |  |  |  |  |  | 1041 | -101.230*** | -101.23 | regression_coefficient | seconds | 17.993 |  |  | *** |  |  | p. 34 ✓ “Used AI \| -134.010*** \| -234.902*** \| -101.230*** \| 1.262*** \| 0.645*** \| 2.137***” | p. 16 ✓ “completion time was only 0.54 SD shorter” |
| E79_2 | supporting | Table S11, row Comprehension Median time | Comparison of medians |  | 272.3 |  |  | 212.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Median time \| 272.3 \| 212.6” |  |
| E79_3 | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Comp.Time (3), row Treatment | Unconditional ITT |  |  |  |  |  |  | 1041 | -63.840*** | -63.84 | regression_coefficient | seconds | 11.439 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -89.212*** \| -156.995*** \| -63.840*** \| 0.840*** \| 0.431*** \| 1.348***” |  |
| E79_4 | robustness | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Comp.Time (3), row Treatment | Unconditional ITT excluding non-compliers |  |  |  |  |  |  | 853 | -88.204*** | -88.204 | regression_coefficient | seconds | 12.315 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -116.245*** \| -211.197*** \| -88.204*** \| 1.061*** \| 0.601*** \| 1.989***” |  |
| E79_5 | robustness | Table S21, col Comp.Time (3), row Treatment | ITT with weights |  |  |  |  |  |  | 1041 | -65.938*** | -65.938 | regression_coefficient | seconds | 11.491 |  |  | *** |  |  | p. 70 ✓ “Treatment \| -86.298*** \| -156.017*** \| -65.938*** \| 0.810*** \| 0.446*** \| 1.424***” |  |
| E79_6 | robustness | Table S22, col Comp.Time (3), row Treatment | ITT with controls |  |  |  |  |  |  | 1027 | -64.704*** | -64.704 | regression_coefficient | seconds | 11.51 |  |  | *** |  |  | p. 71 ✓ “Treatment \| -89.355*** \| -157.988*** \| -64.704*** \| 0.840*** \| 0.436*** \| 1.344***” |  |
| E79_7 | robustness | Table S23, panel Panel A: Second stage, col Comp. Time (3), row Used AI | LATE with weights |  |  |  |  |  |  | 1041 | -99.492*** | -99.492 | regression_coefficient | seconds | 17.228 |  |  | *** |  |  | p. 71 ✓ “Used AI \| -128.419*** \| -223.851*** \| -99.492*** \| 1.205*** \| 0.640*** \| 2.149***” |  |
| E79_8 | robustness | Table S24, panel Panel A: Second stage, col Comp. Time (3), row Used AI | LATE with controls |  |  |  |  |  |  | 1027 | -103.046*** | -103.046 | regression_coefficient | seconds | 18.236 |  |  | *** |  |  | p. 72 ✓ “Used AI \| -133.717*** \| -236.270*** \| -103.046*** \| 1.257*** \| 0.652*** \| 2.141***” |  |

*Why E79_1 is the main estimate:* The 2SLS estimate is the main specification the text quotes to present the effect of AI use on completion time.

### E80 — In Comprehension task, Treatment group versus Control group on Comprehension score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E80_1 | main | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS estimation of LATE (second stage) |  |  |  |  |  |  | 1041 | 2.137*** | 2.137 | regression_coefficient | Points | 0.117 |  |  | *** |  |  | p. 34 ✓ “Used AI \| -134.010*** \| -234.902*** \| -101.230*** \| 1.262*** \| 0.645*** \| 2.137***” | p. 13 ✓ “return to AI use was greatest in the comprehension task with 2.14 points” |
| E80_2 | supporting | Table S11, row Comprehension Mean score (SD) | Comparison of unadjusted means |  | 2.0 | 1.0 |  | 3.4 | 1.6 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 2.0 (1.0) \| 3.4 (1.6)” |  |
| E80_3 | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Comp. Score (6), row Treatment | Unconditional ITT |  |  |  |  |  |  | 1041 | 1.348*** | 1.348 | regression_coefficient | Points | 0.081 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -89.212*** \| -156.995*** \| -63.840*** \| 0.840*** \| 0.431*** \| 1.348***” |  |
| E80_4 | robustness | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Comp. Score (6), row Treatment | Unconditional ITT excluding non-compliers |  |  |  |  |  |  | 853 | 1.989*** | 1.989 | regression_coefficient | Points | 0.08 |  |  | *** |  |  | p. 68 ✓ “Treatment \| -116.245*** \| -211.197*** \| -88.204*** \| 1.061*** \| 0.601*** \| 1.989***” |  |
| E80_5 | robustness | Table S21, col Comp. Score (6), row Treatment | ITT with weights |  |  |  |  |  |  | 1041 | 1.424*** | 1.424 | regression_coefficient | Points | 0.082 |  |  | *** |  |  | p. 70 ✓ “Treatment \| -86.298*** \| -156.017*** \| -65.938*** \| 0.810*** \| 0.446*** \| 1.424***” |  |
| E80_6 | robustness | Table S22, col Comp. Score (6), row Treatment | ITT with controls |  |  |  |  |  |  | 1027 | 1.344*** | 1.344 | regression_coefficient | Points | 0.081 |  |  | *** |  |  | p. 71 ✓ “Treatment \| -89.355*** \| -157.988*** \| -64.704*** \| 0.840*** \| 0.436*** \| 1.344***” |  |
| E80_7 | robustness | Table S23, panel Panel A: Second stage, col Comp. Score (6), row Used AI | LATE with weights |  |  |  |  |  |  | 1041 | 2.149*** | 2.149 | regression_coefficient | Points | 0.113 |  |  | *** |  |  | p. 71 ✓ “Used AI \| -128.419*** \| -223.851*** \| -99.492*** \| 1.205*** \| 0.640*** \| 2.149***” |  |
| E80_8 | robustness | Table S24, panel Panel A: Second stage, col Comp. Score (6), row Used AI | LATE with controls |  |  |  |  |  |  | 1027 | 2.141*** | 2.141 | regression_coefficient | Points | 0.117 |  |  | *** |  |  | p. 72 ✓ “Used AI \| -133.717*** \| -236.270*** \| -103.046*** \| 1.257*** \| 0.652*** \| 2.141***” |  |

*Why E80_1 is the main estimate:* The 2SLS estimate is the main specification the text quotes to present the effect of AI use on comprehension scores.

### E81 — In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81_main | main | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1041 | -17.493 | -17.493 | interaction | seconds | 40.234 |  |  |  |  |  | p. 34 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493” |  |
| E81_itt | robustness | Table S20, col Comp.Time (3), row Treatment x GPT frequent | ITT interaction model |  |  |  |  |  |  | 1041 | -16.657 | -16.657 | interaction | seconds | 25.34 |  |  |  |  |  | p. 69 ✓ “Treatment x GPT frequent \| 1.307 \| -25.266 \| -16.657” |  |

*Why E81_main is the main estimate:* Main specification (LATE without controls) plotted in the paper's main figures.

### E82 — In Comprehension task, Treatment group versus Control group on Comprehension score, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E82_main | main | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1041 | 0.596* | 0.596 | interaction | Points (1-5 scale) | 0.263 |  |  |  |  |  | p. 34 ✓ “Used AI × Frequent AI user \| 0.006 \| 0.623** \| 0.596*” | p. 16 ✓ “In the comprehension task, the treatment effect is 30 percent larger for frequent users, erasing the performance differential observed in the control group.17” |
| E82_itt | robustness | Table S20, col Comp. Score (6), row Treatment x GPT frequent | ITT interaction model |  |  |  |  |  |  | 1041 | 0.497*** | 0.497 | interaction | Points (1-5 scale) | 0.179 |  |  |  |  |  | p. 69 ✓ “Treatment x GPT frequent \| 0.108 \| 0.446*** \| 0.497***” |  |

*Why E82_main is the main estimate:* Main specification (LATE without controls) plotted in the paper's main figures.

### E83 — In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E83_main | main | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1041 | 64.484 | 64.484 | interaction | seconds | 38.598 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484” |  |
| E83_itt | robustness | Table S20, col Comp.Time (3), row Treatment x Female | ITT interaction model |  |  |  |  |  |  | 1041 | 41.309 | 41.309 | interaction | seconds | 24.471 |  |  |  |  |  | p. 69 ✓ “Treatment x Female \| 12.741 \| 30.833 \| 41.309” |  |
| E83_itt_weights | robustness | Table S21, col Comp.Time (3), row Treatment x Female | ITT interaction model with survey weights |  |  |  |  |  |  | 1041 | 25.519 | 25.519 | interaction | seconds | 25.883 |  |  |  |  |  | p. 70 ✓ “Treatment x Female \| 6.441 \| 10.875 \| 25.519” |  |

*Why E83_main is the main estimate:* Main specification (LATE without controls) plotted in the paper's main figures.

### E84 — In Comprehension task, Treatment group versus Control group on Comprehension score, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E84_main | main | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1041 | 0.137 | 0.137 | interaction | Points (1-5 scale) | 0.25 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| -0.441 \| -0.045 \| 0.137” |  |
| E84_itt | robustness | Table S20, col Comp. Score (6), row Treatment x Female | ITT interaction model |  |  |  |  |  |  | 1041 | 0.069 | 0.069 | interaction | Points (1-5 scale) | 0.174 |  |  |  |  |  | p. 69 ✓ “Treatment x Female \| -0.270 \| -0.053 \| 0.069” |  |
| E84_itt_weights | robustness | Table S21, col Comp. Score (6), row Treatment x Female | ITT interaction model with survey weights |  |  |  |  |  |  | 1041 | 0.059 | 0.059 | interaction | Points (1-5 scale) | 0.184 |  |  |  |  |  | p. 70 ✓ “Treatment x Female \| -0.198 \| -0.050 \| 0.059” |  |

*Why E84_main is the main estimate:* Main specification (LATE without controls) plotted in the paper's main figures.

### E85 — In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E85_main | main | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1041 | 3.525 | 3.525 | interaction | seconds | 36.502 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525” |  |

*Why E85_main is the main estimate:* Main specification (LATE without controls) plotted in the paper's main figures.

### E86 — In Comprehension task, Treatment group versus Control group on Comprehension score, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E86_main | main | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1041 | -0.229 | -0.229 | interaction | Points (1-5 scale) | 0.236 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 0.079 \| -0.010 \| -0.229” |  |

*Why E86_main is the main estimate:* Main specification (LATE without controls) plotted in the paper's main figures.

### E87 — In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Degree vs No Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E87_main | main | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1027 | -14.318 | -14.318 | interaction | seconds | 47.327 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318” |  |
| E87_itt | robustness | Table S20, col Comp.Time (3), row Treatment x Uni | ITT interaction model |  |  |  |  |  |  | 1027 | -13.461 | -13.461 | interaction | seconds | 28.461 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| -7.644 \| -33.169 \| -13.461” |  |
| E87_itt_weights | robustness | Table S21, col Comp.Time (3), row Treatment x Uni | ITT interaction model with survey weights |  |  |  |  |  |  | 1027 | -39.357 | -39.357 | interaction | seconds | 25.99 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni \| -25.873 \| -68.680** \| -39.357” |  |

*Why E87_main is the main estimate:* Main specification (LATE without controls) plotted in the paper's main figures.

### E88 — In Comprehension task, Treatment group versus Control group on Comprehension score, for Degree vs No Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E88_main | main | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1027 | -0.122 | -0.122 | interaction | Points (1-5 scale) | 0.305 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| 0.215 \| 0.037 \| -0.122” |  |
| E88_itt | robustness | Table S20, col Comp. Score (6), row Treatment x Uni | ITT interaction model |  |  |  |  |  |  | 1027 | 0.030 | 0.03 | interaction | Points (1-5 scale) | 0.201 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni \| 0.146 \| 0.012 \| 0.030” |  |
| E88_itt_weights | robustness | Table S21, col Comp. Score (6), row Treatment x Uni | ITT interaction model with survey weights |  |  |  |  |  |  | 1027 | -0.117 | -0.117 | interaction | Points (1-5 scale) | 0.183 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni \| 0.174 \| -0.090 \| -0.117” |  |

*Why E88_main is the main estimate:* Main specification (LATE without controls) plotted in the paper's main figures.

### E89 — In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Professional vs Non-Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E89_main | main | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1041 | 12.397 | 12.397 | interaction | seconds | 37.703 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397” |  |
| E89_itt | robustness | Table S20, col Comp.Time (3), row Treatment x Professional | ITT interaction model |  |  |  |  |  |  | 1041 | 11.975 | 11.975 | interaction | seconds | 24.44 |  |  |  |  |  | p. 69 ✓ “Treatment x Professional \| -7.522 \| -36.356 \| 11.975” |  |
| E89_itt_weights | robustness | Table S21, col Comp.Time (3), row Treatment x Professional | ITT interaction model with survey weights |  |  |  |  |  |  | 1041 | -10.098 | -10.098 | interaction | seconds | 23.829 |  |  |  |  |  | p. 70 ✓ “Treatment x Professional \| -17.507 \| -63.466* \| -10.098” |  |

*Why E89_main is the main estimate:* Main specification (LATE without controls) plotted in the paper's main figures.

### E90 — In Comprehension task, Treatment group versus Control group on Comprehension score, for Professional vs Non-Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E90_main | main | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1041 | -0.048 | -0.048 | interaction | Points (1-5 scale) | 0.243 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional \| -0.095 \| 0.050 \| -0.048” |  |
| E90_itt | robustness | Table S20, col Comp. Score (6), row Treatment x Professional | ITT interaction model |  |  |  |  |  |  | 1041 | -0.115 | -0.115 | interaction | Points (1-5 scale) | 0.173 |  |  |  |  |  | p. 69 ✓ “Treatment x Professional \| -0.021 \| 0.054 \| -0.115” |  |
| E90_itt_weights | robustness | Table S21, col Comp. Score (6), row Treatment x Professional | ITT interaction model with survey weights |  |  |  |  |  |  | 1041 | -0.251 | -0.251 | interaction | Points (1-5 scale) | 0.169 |  |  |  |  |  | p. 70 ✓ “Treatment x Professional \| 0.004 \| 0.050 \| -0.251” |  |

*Why E90_main is the main estimate:* Main specification (LATE without controls) plotted in the paper's main figures.

### E91 — In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Under 50 vs 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_main | main | Table S25, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 50 | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1041 | 33.710 | 33.71 | interaction | seconds | 55.443 |  |  |  |  |  | p. 73 ✓ “Used AI × Under 50 \| 115.879* \| 84.392 \| 33.710” |  |
| E91_itt | robustness | Table S20, col Comp.Time (3), row Treatment × Under 50 | ITT interaction model |  |  |  |  |  |  | 1041 | -1.975 | -1.975 | interaction | seconds | 28.41 |  |  |  |  |  | p. 69 ✓ “Treatment × Under 50 \| 35.910 \| 25.498 \| -1.975” |  |
| E91_itt_weights | robustness | Table S21, col Comp.Time (3), row Treatment × Under 50 | ITT interaction model with survey weights |  |  |  |  |  |  | 1041 | 6.741 | 6.741 | interaction | seconds | 33.003 |  |  |  |  |  | p. 70 ✓ “Treatment × Under 50 \| 49.422 \| 33.810 \| 6.741” |  |

*Why E91_main is the main estimate:* Main text preferred specification (LATE for subgroup Under 50 vs 50+).

### E92 — In Comprehension task, Treatment group versus Control group on Comprehension score, for Under 50 vs 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_main | main | Table S25, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 50 | 2SLS (LATE) interaction model without controls |  |  |  |  |  |  | 1041 | 0.220 | 0.22 | interaction | Points (1-5 scale) |  |  |  |  |  |  | p. 73 ✓ “Used AI × Under 50 \| 0.241 \| 0.067 \| 0.220” |  |
| E92_itt | robustness | Table S20, col Comp. Score (6), row Treatment × Under 50 | ITT interaction model |  |  |  |  |  |  | 1041 | 0.514* | 0.514 | interaction | Points (1-5 scale) | 0.202 |  |  |  |  |  | p. 69 ✓ “Treatment × Under 50 \| 0.381 \| 0.110 \| 0.514*” |  |
| E92_itt_weights | robustness | Table S21, col Comp. Score (6), row Treatment × Under 50 | ITT interaction model with survey weights |  |  |  |  |  |  | 1041 | 0.552* | 0.552 | interaction | Points (1-5 scale) | 0.235 |  |  |  |  |  | p. 73 ✓ “Treatment × Under 50 0.199 ∗∗∗ 0” |  |

*Why E92_main is the main estimate:* Main text preferred specification (LATE for subgroup Under 50 vs 50+).

### E93 — In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Complier vs Non-Complier

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E93_main | main | Table S19, panel Panel B: Interaction treatment x compliance, col Comp.Time (3), row Treatment x AI Use | Linear model interacting treatment assignment with compliance indicator |  |  |  |  |  |  | 1041 | 91.493** | 91.493 | interaction | seconds | 38.47 |  |  |  |  |  | p. 68 ✓ “Treatment x AI Use \| 28.252 \| -17.611 \| 91.493**” |  |

*Why E93_main is the main estimate:* Main specification for treatment and compliance interaction.

### E94 — In Comprehension task, Treatment group versus Control group on Comprehension score, for Complier vs Non-Complier

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E94_main | main | Table S19, panel Panel B: Interaction treatment x compliance, col Comp. Score (6), row Treatment x AI Use | Linear model interacting treatment assignment with compliance indicator |  |  |  |  |  |  | 1041 | 1.940*** | 1.94 | interaction | Points (1-5 scale) | 0.24 |  |  |  |  |  | p. 68 ✓ “Treatment x AI Use \| 2.027*** \| 1.289*** \| 1.940***” |  |

*Why E94_main is the main estimate:* Main specification for treatment and compliance interaction.

### E95 — In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E95_main | main | Table 2, row Comprehension | Comparison of coefficient of variation (CV) between groups |  | 50.028 |  |  | 46.412 |  |  |  |  |  |  |  |  | 0.044 |  | 1.162 |  | p. 15 ✓ “Comprehension \| 46.412 \| 50.028 \| 1.162 \| 0.044” |  |

*Why E95_main is the main estimate:* The only table presenting variation in scores.

### E96 — In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Professionals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E96_main | main | Table S18, panel Professionals, row Comp. | Comparison of coefficient of variation (CV) between groups within subgroup |  | 48.751 |  |  | 44.391 |  |  |  |  |  |  |  |  | 0.09 |  | 1.206 |  | p. 67 ✓ “Comp. \| 44.391 \| 48.751 \| 1.206 \| 0.090 \|” |  |

*Why E96_main is the main estimate:* The only table presenting variation in scores for this subgroup.

### E97 — In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Managers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E97_main | main | Table S18, panel Managers, row Comp. | Comparison of coefficient of variation (CV) between groups within subgroup |  | 51.613 |  |  | 46.79 |  |  |  |  |  |  |  |  | 0.123 |  | 1.217 |  | p. 67 ✓ “Comp. \| 46.790 \| 51.613 \| 1.217 \| 0.123 \|” |  |

*Why E97_main is the main estimate:* The only table presenting variation in scores for this subgroup.

### E98 — In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Clerical & Service

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E98_main | main | Table S18, panel Clerical & Service, row Comp. | Comparison of coefficient of variation (CV) between groups within subgroup |  | 47.075 |  |  | 44.325 |  |  |  |  |  |  |  |  | 0.263 |  | 1.128 |  | p. 67 ✓ “Comp. \| 44.325 \| 47.075 \| 1.128 \| 0.263 \|” |  |

*Why E98_main is the main estimate:* The only table presenting variation in scores for this subgroup.

### E99 — In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Manual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E99_main | main | Table S18, panel Manual, row Comp. | Comparison of coefficient of variation (CV) between groups within subgroup |  | 44.183 |  |  | 69.474 |  |  |  |  |  |  |  |  | 0.012 |  | 2.473 |  | p. 67 ✓ “Comp. \| 69.474 \| 44.183 \| 2.473 \| 0.012 \|” |  |

*Why E99_main is the main estimate:* The only table presenting variation in scores for this subgroup.

### E100 — In Comprehension task, Treatment group versus Control group on Comprehension score coefficient of variation, for Other

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E100_main | main | Table S18, panel Other, row Comp. | Comparison of coefficient of variation (CV) between groups within subgroup |  | 52.98 |  |  | 44.525 |  |  |  |  |  |  |  |  | 0.242 |  | 1.416 |  | p. 67 ✓ “Comp. \| 44.525 \| 52.980 \| 1.416 \| 0.242 \|” |  |

*Why E100_main is the main estimate:* The only table presenting variation in scores for this subgroup.

### E101 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E101_main | main | Table S1, panel Panel B: First stage, col Comp. Score (6), row Treatment | First-stage regression without controls estimating effect of assignment on AI use |  |  |  |  |  |  | 1041 | 0.631*** | 0.631 | regression_coefficient | percentage points | 0.023 |  |  |  |  |  | p. 34 ✓ “Treatment \| 0.666*** \| 0.668*** \| 0.631***” |  |
| E101_weights | robustness | Table S23, panel Panel B: First stage, col Comp. Score (6), row Treatment | First-stage regression with survey weights |  |  |  |  |  |  | 1041 | 0.663*** | 0.663 | regression_coefficient | percentage points | 0.022 |  |  |  |  |  | p. 71 ✓ “Treatment \| 0.672*** \| 0.697*** \| 0.663***” |  |
| E101_controls | robustness | Table S24, panel Panel B: First stage, col Comp. Score (6), row Treatment | First-stage regression with controls |  |  |  |  |  |  | 1027 | 0.628*** | 0.628 | regression_coefficient | percentage points | 0.022 |  |  |  |  |  | p. 72 ✓ “Treatment \| 0.668*** \| 0.669*** \| 0.628***” |  |

*Why E101_main is the main estimate:* Main specification (First stage without controls).

### E102 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E102_main | main | Table S2, panel Panel B: First stage, col Comp. Score (6), row Treatment × Frequent AI user | First-stage interaction model |  |  |  |  |  |  | 1041 | 0.057 | 0.057 | interaction | percentage points | 0.048 |  |  |  |  |  | p. 34 ✓ “Treatment × Frequent AI user \| 0.077 \| 0.051 \| 0.057” |  |

*Why E102_main is the main estimate:* Main specification (First stage interaction).

### E103 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E103_main | main | Table S3, panel Panel B: First stage, col Comp. Score (6), row Treatment × Female | First-stage interaction model |  |  |  |  |  |  | 1041 | -0.008 | -0.008 | interaction | percentage points | 0.048 |  |  |  |  |  | p. 35 ✓ “Treatment × Female \| 0.021 \| -0.037 \| -0.008” |  |

*Why E103_main is the main estimate:* Main specification (First stage interaction).

### E104 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Under 40 vs 40+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E104_main | main | Table S4, panel Panel B: First stage, col Comp. Score (6), row Treatment × Under 40 | First-stage interaction model |  |  |  |  |  |  | 1041 | 0.106* | 0.106 | interaction | percentage points | 0.044 |  |  |  |  |  | p. 36 ✓ “Treatment × Under 40 \| 0.054 \| 0.052 \| 0.106*” |  |

*Why E104_main is the main estimate:* Main specification (First stage interaction).

### E105 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Degree vs No Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E105_main | main | Table S5, panel Panel B: First stage, col Comp. Score (6), row Treatment × Degree | First-stage interaction model |  |  |  |  |  |  | 1027 | 0.048 | 0.048 | interaction | percentage points | 0.056 |  |  |  |  |  | p. 37 ✓ “Treatment × Degree \| 0.002 \| -0.020 \| 0.048” |  |

*Why E105_main is the main estimate:* Main specification (First stage interaction).

### E106 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Professional vs Non-Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E106_main | main | Table S6, panel Panel B: First stage, col Comp. Score (6), row Treatment × Professional | First-stage interaction model |  |  |  |  |  |  | 1041 | -0.040 | -0.04 | interaction | percentage points | 0.048 |  |  |  |  |  | p. 38 ✓ “Treatment × Professional \| 0.033 \| 0.033 \| -0.040” |  |

*Why E106_main is the main estimate:* Main specification (First stage interaction).

### E107 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Under 50 vs 50+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E107_main | main | Table S25, panel Panel B: First stage, col Comp. Score (6), row Treatment × Under 50 | First-stage interaction model |  |  |  |  |  |  | 1041 | 0.187*** | 0.187 | interaction | percentage points | 0.055 |  |  |  |  |  | p. 73 ✓ “Treatment × Under 50 \| 0.199*** \| 0.107* \| 0.187***” |  |

*Why E107_main is the main estimate:* Main specification (First stage interaction).

### E108 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Mobile device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E108_main | main | Table S12, panel Comprehension, col Mobile device, row AI: Yes | Descriptive comparison of compliance rates by subgroup | 386 | 2 |  | 346 | 67 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 42 ✓ “AI: Yes \| 9 (2%) \| 21 (14%) \| 231 (67%) \| 115 (73%)” |  |

*Why E108_main is the main estimate:* The only table presenting compliance descriptive statistics by device type.

### E109 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Other device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E109_main | main | Table S12, panel Comprehension, col Other device, row AI: Yes | Descriptive comparison of compliance rates by subgroup | 151 | 14 |  | 158 | 73 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 42 ✓ “AI: Yes \| 9 (2%) \| 21 (14%) \| 231 (67%) \| 115 (73%)” |  |

*Why E109_main is the main estimate:* The only table presenting compliance descriptive statistics by device type.

### E110 — In Comprehension task, Treatment group versus Control group on Comprehension score, for Mobile device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E110_main | main | Table S12, panel Comprehension, col Mobile device, row Mean score (SD) | Descriptive comparison of performance by subgroup | 386 | 1.9 | 1.0 | 346 | 3.3 | 1.6 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 1.9 (1.0) \| 2.3 (1.1) \| 3.3 (1.6) \| 3.6 (1.5)” |  |

*Why E110_main is the main estimate:* The only table presenting descriptive statistics on performance by device type.

### E111 — In Comprehension task, Treatment group versus Control group on Comprehension score, for Other device

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E111_main | main | Table S12, panel Comprehension, col Other device, row Mean score (SD) | Descriptive comparison of performance by subgroup | 151 | 2.3 | 1.1 | 158 | 3.6 | 1.5 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 1.9 (1.0) \| 2.3 (1.1) \| 3.3 (1.6) \| 3.6 (1.5)” |  |

*Why E111_main is the main estimate:* The only table presenting descriptive statistics on performance by device type.

### E112 — In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Mobile device

*No estimate mapped.*

### E113 — In Comprehension task, Treatment group versus Control group on Comprehension time spent, for Other device

*No estimate mapped.*

### E114 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Age 15-35

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E114_main | main | Table S16, panel Comprehension, col 15 - 35, row 15 - 35 | Descriptive comparison of compliance rates by age group | 212 | 8 |  | 190 | 81 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 53 ✓ “15 - 35 \| 194 (92%) \| 18 (8%) \| 153 (81%) \| 37 (19%)” |  |

*Why E114_main is the main estimate:* The only table presenting compliance rates by age.

### E115 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Age 36-50

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E115_main | main | Table S16, panel Comprehension, col 36 - 50, row 36 - 50 | Descriptive comparison of compliance rates by age group | 231 | 5 |  | 216 | 67 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 53 ✓ “36 - 50 \| 220 (95%) \| 11 (5%) \| 144 (67%) \| 72 (33%)” |  |

*Why E115_main is the main estimate:* The only table presenting compliance rates by age.

### E116 — In Comprehension task, Treatment group versus Control group on Comprehension task compliance, for Age 51+

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E116_main | main | Table S16, panel Comprehension, col 51+, row 51+ | Descriptive comparison of compliance rates by age group | 94 | 1 |  | 98 | 50 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 53 ✓ “51+ \| 93 (99%) \| 1 (1%) \| 49 (50%) \| 49 (50%)” |  |

*Why E116_main is the main estimate:* The only table presenting compliance rates by age.

### E117 — In Comprehension task, Treatment group versus Control group on Comprehension task Turnitin AI detection score, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E117_main | main | Table S17, col Comprehension, row Mean | Descriptive comparison of mean Turnitin AI detection score by arm |  | 0.0 |  |  | 13.5 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 53 ✓ “Mean \| 97.8 \| 86.7 \| 25.2 \| 0.0 \| 13.5 \| 0.0” |  |

*Why E117_main is the main estimate:* The only table presenting Turnitin AI detection scores.

### Estimands without a number

- E34: The text states that within-treatment group performance is not affected by type of device used (except in the comprehension task), but no numbers are printed for this outcome and subgroup.
- E35: The text states that within-treatment group performance is not affected by type of device used (except in the comprehension task), but no numbers are printed for this outcome and subgroup.
- E73: The paper does not report completion times by device type, only performance scores and compliance rates.
- E74: The paper does not report completion times by device type, only performance scores and compliance rates.
- E112: Table S12 reports scores and compliance by device type but does not print completion times. The text merely notes that performance is not affected.
- E113: Table S12 reports scores and compliance by device type but does not print completion times. The text merely notes that performance is not affected.

### Effect estimates in the exhibits that belong to no estimand

- Table S2, Panel A, row 'Used AI': LATE effect of AI use on tasks for Infrequent AI users (the reference group in the interaction model)
- Table S3, Panel A, row 'Used AI': LATE effect of AI use on tasks for Males (the reference group in the interaction model)
- Table S4, Panel A, row 'Used AI': LATE effect of AI use on tasks for 40+ (the reference group in the interaction model)
- Table S5, Panel A, row 'Used AI': LATE effect of AI use on tasks for No Degree (the reference group in the interaction model)
- Table S6, Panel A, row 'Used AI': LATE effect of AI use on tasks for Non-Professional (the reference group in the interaction model)
- Table S20, First block, row 'Treatment': ITT effect of AI use on tasks for Infrequent AI users (the reference group in the interaction model)
- Table S21, Third block, row 'Treatment': ITT effect of AI use on tasks for Males with survey weights (the reference group in the interaction model)
- Table S25, Panel A, row 'Used AI': LATE effect of AI use on tasks for 50+ (the reference group in the interaction model)

*Pass c was asked in 3 request(s) of 40, 40, 37 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 9 ✓) |
| identification_strategy | "instrumental_variable" (p. 11 ✓) |
| experimental_design | "across_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 11 ✓) |
| data_source | ["experimental_data"] (p. 9 ✓) |
| period_start_year | 2023 (p. 9 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 9 ✓) |
| period_end_month | 7 |
| sample_size | 1041 (p. 9 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | "inequality" (p. 3 ✓) |
| focus_topic_secondary | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper uses an instrumental variable approach (2SLS) on an online randomized control trial data to account for non-compliance in the usage of ChatGPT." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Improve an email addressing a hypothetical workplace dispute" |
| task_label | "editing_feedback" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "A simple generic editing task assigned to a broad population sample." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 39 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 537 (p. 9 ✓) |
| arm_description | "instructed to complete the survey without using ChatGPT" (p. 9 ✓) |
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
| control_type | null (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 39 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "incentivized and encouraged to use ChatGPT" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Evaluate the persuasiveness of two texts presenting opposing views" |
| task_label | "evaluation_selection" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Participants read texts and decided which was more persuasive, providing a reasoned argument." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 39 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 537 (p. 9 ✓) |
| arm_description | "instructed to complete the survey without using ChatGPT" (p. 9 ✓) |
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
| control_type | null (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 39 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "incentivized and encouraged to use ChatGPT" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Answer questions about a complex text" |
| task_label | "problem_solving_reasoning" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 64 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Participants read a text on Irish economic history and answered three comprehension questions, graded on a specific rubric for accuracy." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 39 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 537 (p. 9 ✓) |
| arm_description | "instructed to complete the survey without using ChatGPT" (p. 9 ✓) |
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
| control_type | null (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 9 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 39 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "incentivized and encouraged to use ChatGPT" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 324 result row(s) (111 reference-arm rows, 222 marked main). Quotes found: 638/638.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Email time spent | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Email time spent | Full sample |  | main | ✓ |  |  |  | -134.010*** | 14.548 | *** | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Email time spent | Full sample |  | supporting |  |  | 182.4 |  |  |  |  | Table S11, col Control \| Treatment, row Email \| Median time |
| T1 | T1 | C | Email time spent | Full sample |  | robustness |  |  |  |  | -89.212*** | 9.79 | *** | Table S19, panel Panel A: Unconditional treatment effects, col Email Time (1), row Treatment |
| T1 | T1 | C | Email time spent | Full sample |  | robustness |  |  |  |  | -116.245*** | 10.466 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment |
| T1 | T1 | C | Email time spent | Full sample |  | robustness |  |  |  |  | -86.298*** | 9.925 | *** | Table S21, col Email Time (1), row Treatment |
| T1 | T1 | C | Email time spent | Full sample |  | robustness |  |  |  |  | -89.355*** | 9.892 | *** | Table S22, col Email Time (1), row Treatment |
| T1 | T1 | C | Email time spent | Full sample |  | robustness |  |  |  |  | -128.419*** | 14.497 | *** | Table S23, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Email time spent | Full sample |  | robustness |  |  |  |  | -133.717*** | 14.679 | *** | Table S24, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | C |  | Email score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Email score | Full sample |  | main | ✓ |  |  |  | 1.262*** | 0.122 | *** | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Email score | Full sample |  | supporting |  |  | 3.9 | 1.4 |  |  |  | Table S11, col Control \| Treatment, row Email \| Mean score (SD) |
| T1 | T1 | C | Email score | Full sample |  | robustness |  |  |  |  | 0.840*** | 0.081 | *** | Table S19, panel Panel A: Unconditional treatment effects, col Email Score (4), row Treatment |
| T1 | T1 | C | Email score | Full sample |  | robustness |  |  |  |  | 1.061*** | 0.084 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Score (4), row Treatment |
| T1 | T1 | C | Email score | Full sample |  | robustness |  |  |  |  | 0.810*** | 0.082 | *** | Table S21, col Email Score (4), row Treatment |
| T1 | T1 | C | Email score | Full sample |  | robustness |  |  |  |  | 0.840*** | 0.081 | *** | Table S22, col Email Score (4), row Treatment |
| T1 | T1 | C | Email score | Full sample |  | robustness |  |  |  |  | 1.205*** | 0.123 | *** | Table S23, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Email score | Full sample |  | robustness |  |  |  |  | 1.257*** | 0.122 | *** | Table S24, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | C |  | Email time spent | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | T1 | C | Email time spent | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 17.484 | 32.306 |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | T1 | C | Email time spent | Frequent vs Infrequent AI user |  | robustness |  |  |  |  | 1.307 | 21.64 |  | Table S20, col Email Time (1), row Treatment x GPT frequent |
| T1 | C |  | Email score | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user |
| T1 | T1 | C | Email score | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.006 | 0.27 |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user |
| T1 | T1 | C | Email score | Frequent vs Infrequent AI user |  | robustness |  |  |  |  | 0.108 | 0.179 |  | Table S20, col Email Score (4), row Treatment x GPT frequent |
| T1 | C |  | Email time spent | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | T1 | C | Email time spent | Female vs Male |  | main | ✓ |  |  |  | 23.157 | 30.79 |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | T1 | C | Email time spent | Female vs Male |  | robustness |  |  |  |  | 12.741 | 20.959 |  | Table S20, col Email Time (1), row Treatment x Female |
| T1 | T1 | C | Email time spent | Female vs Male |  | robustness |  |  |  |  | 6.441 | 22.347 |  | Table S21, col Email Time (1), row Treatment x Female |
| T1 | C |  | Email score | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female |
| T1 | T1 | C | Email score | Female vs Male |  | main | ✓ |  |  |  | -0.441 | 0.26 |  | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female |
| T1 | T1 | C | Email score | Female vs Male |  | robustness |  |  |  |  | -0.270 | 0.173 |  | Table S20, col Email Score (4), row Treatment x Female |
| T1 | T1 | C | Email score | Female vs Male |  | robustness |  |  |  |  | -0.198 | 0.184 |  | Table S21, col Email Score (4), row Treatment x Female |
| T1 | C |  | Email time spent | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | T1 | C | Email time spent | Under 40 vs 40+ |  | main | ✓ |  |  |  | 36.034 | 29.264 |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | C |  | Email score | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 |
| T1 | T1 | C | Email score | Under 40 vs 40+ |  | main | ✓ |  |  |  | 0.079 | 0.246 |  | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 |
| T1 | C |  | Email time spent | Degree vs No Degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | T1 | C | Email time spent | Degree vs No Degree |  | main | ✓ |  |  |  | -11.028 | 36.303 |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | T1 | C | Email time spent | Degree vs No Degree |  | robustness |  |  |  |  | -7.644 | 24.451 |  | Table S20, col Email Time (1), row Treatment x Uni |
| T1 | T1 | C | Email time spent | Degree vs No Degree |  | robustness |  |  |  |  | -25.873 | 22.569 |  | Table S21, col Email Time (1), row Treatment x Uni |
| T1 | C |  | Email score | Degree vs No Degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree |
| T1 | T1 | C | Email score | Degree vs No Degree |  | main | ✓ |  |  |  | 0.215 | 0.303 |  | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree |
| T1 | T1 | C | Email score | Degree vs No Degree |  | robustness |  |  |  |  | 0.146 | 0.2 |  | Table S20, col Email Score (4), row Treatment x Uni |
| T1 | T1 | C | Email score | Degree vs No Degree |  | robustness |  |  |  |  | 0.174 | 0.184 |  | Table S21, col Email Score (4), row Treatment x Uni |
| T1 | C |  | Email time spent | Professional vs Non-Professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | T1 | C | Email time spent | Professional vs Non-Professional |  | main | ✓ |  |  |  | -4.803 | 31.667 |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | T1 | C | Email time spent | Professional vs Non-Professional |  | robustness |  |  |  |  | -7.522 | 20.914 |  | Table S20, col Email Time (1), row Treatment x Professional |
| T1 | T1 | C | Email time spent | Professional vs Non-Professional |  | robustness |  |  |  |  | -17.507 | 20.567 |  | Table S21, col Email Time (1), row Treatment x Professional |
| T1 | C |  | Email score | Professional vs Non-Professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional |
| T1 | T1 | C | Email score | Professional vs Non-Professional |  | main | ✓ |  |  |  | -0.095 | 0.266 |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional |
| T1 | T1 | C | Email score | Professional vs Non-Professional |  | robustness |  |  |  |  | -0.021 | 0.172 |  | Table S20, col Email Score (4), row Treatment x Professional |
| T1 | T1 | C | Email score | Professional vs Non-Professional |  | robustness |  |  |  |  | 0.004 | 0.169 |  | Table S21, col Email Score (4), row Treatment x Professional |
| T1 | C |  | Email time spent | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 |
| T1 | T1 | C | Email time spent | Under 50 vs 50+ |  | main | ✓ |  |  |  | 115.879* | 45.201 | * | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 |
| T1 | T1 | C | Email time spent | Under 50 vs 50+ |  | robustness |  |  |  |  | 35.910 | 24.319 |  | Table S20, col Email Time (1), row Treatment × Under 50 |
| T1 | T1 | C | Email time spent | Under 50 vs 50+ |  | robustness |  |  |  |  | 49.422 | 28.476 |  | Table S21, col Email Time (1), row Treatment × Under 50 |
| T1 | C |  | Email score | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 |
| T1 | T1 | C | Email score | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.241 | 0.379 |  | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 |
| T1 | T1 | C | Email score | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.381 | 0.201 |  | Table S20, col Email Score (4), row Treatment × Under 50 |
| T1 | T1 | C | Email score | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.372 | 0.235 |  | Table S21, col Email Score (4), row Treatment × Under 50 |
| T1 | C |  | Email time spent | Complier vs Non-Complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Email Time (1), row Treatment x AI Use |
| T1 | T1 | C | Email time spent | Complier vs Non-Complier |  | main | ✓ |  |  |  | 28.252 | 29.75 |  | Table S19, panel Panel B: Interaction treatment x compliance, col Email Time (1), row Treatment x AI Use |
| T1 | C |  | Email score | Complier vs Non-Complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Email Score (4), row Treatment x AI Use |
| T1 | T1 | C | Email score | Complier vs Non-Complier |  | main | ✓ |  |  |  | 2.027*** | 0.239 | *** | Table S19, panel Panel B: Interaction treatment x compliance, col Email Score (4), row Treatment x AI Use |
| T1 | C |  | Email score coefficient of variation | Full sample |  | reference | ✓ |  | 38.344 |  |  |  |  | Table 2, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | T1 | C | Email score coefficient of variation | Full sample |  | main | ✓ |  | 36.227 |  |  |  | 0.098 | Table 2, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | C |  | Email score coefficient of variation | Professionals |  | reference | ✓ |  | 36.407 |  |  |  |  | Table S18, panel Professionals, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | T1 | C | Email score coefficient of variation | Professionals |  | main | ✓ |  | 34.072 |  |  |  | 0.171 | Table S18, panel Professionals, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | C |  | Email score coefficient of variation | Managers |  | reference | ✓ |  | 37.462 |  |  |  |  | Table S18, panel Managers, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | T1 | C | Email score coefficient of variation | Managers |  | main | ✓ |  | 37.391 |  |  |  | 0.492 | Table S18, panel Managers, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | C |  | Email score coefficient of variation | Clerical & Service |  | reference | ✓ |  | 39.273 |  |  |  |  | Table S18, panel Clerical & Service, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | T1 | C | Email score coefficient of variation | Clerical & Service |  | main | ✓ |  | 31.771 |  |  |  | 0.013 | Table S18, panel Clerical & Service, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | C |  | Email score coefficient of variation | Manual |  | reference | ✓ |  | 46.716 |  |  |  |  | Table S18, panel Manual, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | T1 | C | Email score coefficient of variation | Manual |  | main | ✓ |  | 60.384 |  |  |  | 0.1 | Table S18, panel Manual, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | C |  | Email score coefficient of variation | Other |  | reference | ✓ |  | 46.81 |  |  |  |  | Table S18, panel Other, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | T1 | C | Email score coefficient of variation | Other |  | main | ✓ |  | 25.59 |  |  |  | 0.009 | Table S18, panel Other, col CV Treated \| CV Control \| F-statistic \| p-value, row Email |
| T1 | C |  | Email task compliance | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | T1 | C | Email task compliance | Full sample |  | main | ✓ |  |  |  | 0.666*** | 0.022 | *** | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | T1 | C | Email task compliance | Full sample |  | robustness |  |  |  |  | 0.672*** | 0.022 | *** | Table S23, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | T1 | C | Email task compliance | Full sample |  | robustness |  |  |  |  | 0.668*** | 0.022 | *** | Table S24, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | C |  | Email task compliance | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel B: First stage, col Email Time (1), row Treatment × Frequent AI user |
| T1 | T1 | C | Email task compliance | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.077 | 0.047 |  | Table S2, panel Panel B: First stage, col Email Time (1), row Treatment × Frequent AI user |
| T1 | C |  | Email task compliance | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel B: First stage, col Email Time (1), row Treatment × Female |
| T1 | T1 | C | Email task compliance | Female vs Male |  | main | ✓ |  |  |  | 0.021 | 0.048 |  | Table S3, panel Panel B: First stage, col Email Time (1), row Treatment × Female |
| T1 | C |  | Email task compliance | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel B: First stage, col Email Time (1), row Treatment × Under 40 |
| T1 | T1 | C | Email task compliance | Under 40 vs 40+ |  | main | ✓ |  |  |  | 0.054 | 0.044 |  | Table S4, panel Panel B: First stage, col Email Time (1), row Treatment × Under 40 |
| T1 | C |  | Email task compliance | Degree vs No Degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel B: First stage, col Email Time (1), row Treatment × Degree |
| T1 | T1 | C | Email task compliance | Degree vs No Degree |  | main | ✓ |  |  |  | 0.002 | 0.055 |  | Table S5, panel Panel B: First stage, col Email Time (1), row Treatment × Degree |
| T1 | C |  | Email task compliance | Professional vs Non-Professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel B: First stage, col Email Time (1), row Treatment × Professional |
| T1 | T1 | C | Email task compliance | Professional vs Non-Professional |  | main | ✓ |  |  |  | 0.033 | 0.048 |  | Table S6, panel Panel B: First stage, col Email Time (1), row Treatment × Professional |
| T1 | C |  | Email task compliance | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel B: First stage, col Email Time (1), row Treatment × Under 50 |
| T1 | T1 | C | Email task compliance | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.199*** | 0.055 | *** | Table S25, panel Panel B: First stage, col Email Time (1), row Treatment × Under 50 |
| T1 | C |  | Email task compliance | Mobile device |  | reference | ✓ |  | 5 |  |  |  |  | Table S12, panel Email, col Mobile device, row AI: Yes |
| T1 | T1 | C | Email task compliance | Mobile device |  | main | ✓ |  | 75 |  |  |  |  | Table S12, panel Email, col Mobile device, row AI: Yes |
| T1 | C |  | Email task compliance | Other device |  | reference | ✓ |  | 15 |  |  |  |  | Table S12, panel Email, col Other device, row AI: Yes |
| T1 | T1 | C | Email task compliance | Other device |  | main | ✓ |  | 73 |  |  |  |  | Table S12, panel Email, col Other device, row AI: Yes |
| T1 | C |  | Email score | Mobile device |  | reference | ✓ |  | 3.1 | 1.2 |  |  |  | Table S12, panel Email, col Mobile device, row Mean score (SD) |
| T1 | T1 | C | Email score | Mobile device |  | main | ✓ |  | 3.9 | 1.4 |  |  |  | Table S12, panel Email, col Mobile device, row Mean score (SD) |
| T1 | C |  | Email score | Other device |  | reference | ✓ |  | 3.1 | 1.2 |  |  |  | Table S12, panel Email, col Other device, row Mean score (SD) |
| T1 | T1 | C | Email score | Other device |  | main | ✓ |  | 3.9 | 1.4 |  |  |  | Table S12, panel Email, col Other device, row Mean score (SD) |
| T1 | C |  | Email task compliance | Age 15-35 |  | reference | ✓ |  | 88 |  |  |  |  | Table S16, panel Email, col Complier, row 15 - 35 |
| T1 | T1 | C | Email task compliance | Age 15-35 |  | main | ✓ |  | 84 |  |  |  |  | Table S16, panel Email, col Complier, row 15 - 35 |
| T1 | C |  | Email task compliance | Age 36-50 |  | reference | ✓ |  | 95 |  |  |  |  | Table S16, panel Email, col Complier, row 36 - 50 |
| T1 | T1 | C | Email task compliance | Age 36-50 |  | main | ✓ |  | 75 |  |  |  |  | Table S16, panel Email, col Complier, row 36 - 50 |
| T1 | C |  | Email task compliance | Age 51+ |  | reference | ✓ |  | 97 |  |  |  |  | Table S16, panel Email, col Complier, row 51+ |
| T1 | T1 | C | Email task compliance | Age 51+ |  | main | ✓ |  | 53 |  |  |  |  | Table S16, panel Email, col Complier, row 51+ |
| T1 | C |  | Email task Turnitin AI detection score | Full sample |  | reference | ✓ |  | 86.7 |  |  |  |  | Table S17, col Treat. \| Control, row Mean |
| T1 | T1 | C | Email task Turnitin AI detection score | Full sample |  | main | ✓ |  | 97.8 |  |  |  |  | Table S17, col Treat. \| Control, row Mean |
| T2 | C |  | Assessment time spent | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Assessment time spent | Full sample |  | main | ✓ |  |  |  | -234.902*** | 18.99 | *** | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Assessment time spent | Full sample |  | supporting |  |  | 132.4 |  |  |  |  | Table S11, col Control \| Treatment, row Assessment \| Median time |
| T2 | T1 | C | Assessment time spent | Full sample |  | robustness |  |  |  |  | -156.995*** | 13.084 | *** | Table S19, panel Panel A: Unconditional treatment effects, col Ass. Time (2), row Treatment |
| T2 | T1 | C | Assessment time spent | Full sample |  | robustness |  |  |  |  | -211.197*** | 13.946 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Ass. Time (2), row Treatment |
| T2 | T1 | C | Assessment time spent | Full sample |  | robustness |  |  |  |  | -156.017*** | 13.113 | *** | Table S21, col Ass. Time (2), row Treatment |
| T2 | T1 | C | Assessment time spent | Full sample |  | robustness |  |  |  |  | -157.988*** | 13.135 | *** | Table S22, col Ass. Time (2), row Treatment |
| T2 | T1 | C | Assessment time spent | Full sample |  | robustness |  |  |  |  | -223.851*** | 18.284 | *** | Table S23, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Assessment time spent | Full sample |  | robustness |  |  |  |  | -236.270*** | 19.151 | *** | Table S24, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | C |  | Assessment score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Assessment score | Full sample |  | main | ✓ |  |  |  | 0.645*** | 0.095 | *** | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Assessment score | Full sample |  | supporting |  |  | 2.9 | 1.2 |  |  |  | Table S11, row Assessment Mean score (SD) |
| T2 | T1 | C | Assessment score | Full sample |  | robustness |  |  |  |  | 0.431*** | 0.064 | *** | Table S19, panel Panel A: Unconditional treatment effects, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Assessment score | Full sample |  | robustness |  |  |  |  | 0.601*** | 0.069 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Assessment score | Full sample |  | robustness |  |  |  |  | 0.446*** | 0.064 | *** | Table S21, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Assessment score | Full sample |  | robustness |  |  |  |  | 0.436*** | 0.064 | *** | Table S22, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Assessment score | Full sample |  | robustness |  |  |  |  | 0.640*** | 0.092 | *** | Table S23, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Assessment score | Full sample |  | robustness |  |  |  |  | 0.652*** | 0.095 | *** | Table S24, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | C |  | Assessment time spent | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user |
| T2 | T1 | C | Assessment time spent | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | -19.931 | 42.51 |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user |
| T2 | T1 | C | Assessment time spent | Frequent vs Infrequent AI user |  | robustness |  |  |  |  | -25.266 | 28.927 |  | Table S20, col Ass. Time (2), row Treatment x GPT frequent |
| T2 | C |  | Assessment score | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user |
| T2 | T1 | C | Assessment score | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.623** | 0.214 | ** | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user |
| T2 | T1 | C | Assessment score | Frequent vs Infrequent AI user |  | robustness |  |  |  |  | 0.446*** | 0.141 | *** | Table S20, col Ass. Score (5), row Treatment x GPT frequent |
| T2 | C |  | Assessment time spent | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female |
| T2 | T1 | C | Assessment time spent | Female vs Male |  | main | ✓ |  |  |  | 33.796 | 41.507 |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female |
| T2 | T1 | C | Assessment time spent | Female vs Male |  | robustness |  |  |  |  | 30.833 | 28.013 |  | Table S20, col Ass. Time (2), row Treatment x Female |
| T2 | T1 | C | Assessment time spent | Female vs Male |  | robustness |  |  |  |  | 10.875 | 29.546 |  | Table S21, col Ass. Time (2), row Treatment x Female |
| T2 | C |  | Assessment score | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female |
| T2 | T1 | C | Assessment score | Female vs Male |  | main | ✓ |  |  |  | -0.045 | 0.208 |  | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female |
| T2 | T1 | C | Assessment score | Female vs Male |  | robustness |  |  |  |  | -0.053 | 0.137 |  | Table S20, col Ass. Score (5), row Treatment x Female |
| T2 | T1 | C | Assessment score | Female vs Male |  | robustness |  |  |  |  | -0.050 | 0.144 |  | Table S21, col Ass. Score (5), row Treatment x Female |
| T2 | C |  | Assessment time spent | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 |
| T2 | T1 | C | Assessment time spent | Under 40 vs 40+ |  | main | ✓ |  |  |  | 61.717 | 38.146 |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 |
| T2 | C |  | Assessment score | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 |
| T2 | T1 | C | Assessment score | Under 40 vs 40+ |  | main | ✓ |  |  |  | -0.010 | 0.19 |  | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 |
| T2 | C |  | Assessment time spent | Degree vs No Degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree |
| T2 | T1 | C | Assessment time spent | Degree vs No Degree |  | main | ✓ |  |  |  | -55.758 | 46.408 |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree |
| T2 | T1 | C | Assessment time spent | Degree vs No Degree |  | robustness |  |  |  |  | -33.169 | 32.513 |  | Table S20, col Ass. Time (2), row Treatment x Uni |
| T2 | T1 | C | Assessment time spent | Degree vs No Degree |  | robustness |  |  |  |  | -68.680** | 29.637 | ** | Table S21, col Ass. Time (2), row Treatment x Uni |
| T2 | C |  | Assessment score | Degree vs No Degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree |
| T2 | T1 | C | Assessment score | Degree vs No Degree |  | main | ✓ |  |  |  | 0.037 | 0.232 |  | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree |
| T2 | T1 | C | Assessment score | Degree vs No Degree |  | robustness |  |  |  |  | 0.012 | 0.159 |  | Table S20, col Ass. Score (5), row Treatment x Uni |
| T2 | T1 | C | Assessment score | Degree vs No Degree |  | robustness |  |  |  |  | -0.090 | 0.144 |  | Table S21, col Ass. Score (5), row Treatment x Uni |
| T2 | C |  | Assessment time spent | Professional vs Non-Professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional |
| T2 | T1 | C | Assessment time spent | Professional vs Non-Professional |  | main | ✓ |  |  |  | -43.670 | 41.413 |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional |
| T2 | T1 | C | Assessment time spent | Professional vs Non-Professional |  | robustness |  |  |  |  | -36.356 | 27.934 |  | Table S20, col Ass. Time (2), row Treatment x Professional |
| T2 | T1 | C | Assessment time spent | Professional vs Non-Professional |  | robustness |  |  |  |  | -63.466* | 27.122 | * | Table S21, col Ass. Time (2), row Treatment x Professional |
| T2 | C |  | Assessment score | Professional vs Non-Professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional |
| T2 | T1 | C | Assessment score | Professional vs Non-Professional |  | main | ✓ |  |  |  | 0.050 | 0.206 |  | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional |
| T2 | T1 | C | Assessment score | Professional vs Non-Professional |  | robustness |  |  |  |  | 0.054 | 0.136 |  | Table S20, col Ass. Score (5), row Treatment x Professional |
| T2 | T1 | C | Assessment score | Professional vs Non-Professional |  | robustness |  |  |  |  | 0.050 | 0.132 |  | Table S21, col Ass. Score (5), row Treatment x Professional |
| T2 | C |  | Assessment time spent | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 50 |
| T2 | T1 | C | Assessment time spent | Under 50 vs 50+ |  | main | ✓ |  |  |  | 84.392 | 52.484 |  | Table S25, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 50 |
| T2 | T1 | C | Assessment time spent | Under 50 vs 50+ |  | robustness |  |  |  |  | 25.498 | 32.312 |  | Table S20, col Ass. Time (2), row Treatment × Under 50 |
| T2 | T1 | C | Assessment time spent | Under 50 vs 50+ |  | robustness |  |  |  |  | 33.810 | 37.501 |  | Table S21, col Ass. Time (2), row Treatment × Under 50 |
| T2 | C |  | Assessment score | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 50 |
| T2 | T1 | C | Assessment score | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.067 | 0.263 |  | Table S25, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 50 |
| T2 | T1 | C | Assessment score | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.110 | 0.16 |  | Table S20, col Ass. Score (5), row Treatment × Under 50 |
| T2 | T1 | C | Assessment score | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.099 | 0.184 |  | Table S21, col Ass. Score (5), row Treatment × Under 50 |
| T2 | C |  | Assessment time spent | Complier vs Non-Complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Time (2), row Treatment x AI Use |
| T2 | T1 | C | Assessment time spent | Complier vs Non-Complier |  | main | ✓ |  |  |  | -17.611 | 43.225 |  | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Time (2), row Treatment x AI Use |
| T2 | C |  | Assessment score | Complier vs Non-Complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Score (5), row Treatment x AI Use |
| T2 | T1 | C | Assessment score | Complier vs Non-Complier |  | main | ✓ |  |  |  | 1.289*** | 0.214 | *** | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Score (5), row Treatment x AI Use |
| T2 | C |  | Assessment score coefficient of variation | Full sample |  | reference | ✓ |  | 35.552 |  |  |  |  | Table 2, row Assessment |
| T2 | T1 | C | Assessment score coefficient of variation | Full sample |  | main | ✓ |  | 41.525 |  |  |  | 0.0 | Table 2, row Assessment |
| T2 | C |  | Assessment score coefficient of variation | Professionals |  | reference | ✓ |  | 33.423 |  |  |  |  | Table S18, panel Professionals, row Assess. |
| T2 | T1 | C | Assessment score coefficient of variation | Professionals |  | main | ✓ |  | 40.196 |  |  |  | 0.004 | Table S18, panel Professionals, row Assess. |
| T2 | C |  | Assessment score coefficient of variation | Managers |  | reference | ✓ |  | 37.156 |  |  |  |  | Table S18, panel Managers, row Assess. |
| T2 | T1 | C | Assessment score coefficient of variation | Managers |  | main | ✓ |  | 40.317 |  |  |  | 0.164 | Table S18, panel Managers, row Assess. |
| T2 | C |  | Assessment score coefficient of variation | Clerical & Service |  | reference | ✓ |  | 36.275 |  |  |  |  | Table S18, panel Clerical & Service, row Assess. |
| T2 | T1 | C | Assessment score coefficient of variation | Clerical & Service |  | main | ✓ |  | 40.574 |  |  |  | 0.113 | Table S18, panel Clerical & Service, row Assess. |
| T2 | C |  | Assessment score coefficient of variation | Manual |  | reference | ✓ |  | 39.038 |  |  |  |  | Table S18, panel Manual, row Assess. |
| T2 | T1 | C | Assessment score coefficient of variation | Manual |  | main | ✓ |  | 56.921 |  |  |  | 0.03 | Table S18, panel Manual, row Assess. |
| T2 | C |  | Assessment score coefficient of variation | Other |  | reference | ✓ |  | 32.856 |  |  |  |  | Table S18, panel Other, row Assess. |
| T2 | T1 | C | Assessment score coefficient of variation | Other |  | main | ✓ |  | 31.18 |  |  |  | 0.421 | Table S18, panel Other, row Assess. |
| T2 | C |  | Assessment task compliance | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel B: First stage, col Ass. Time (2), row Treatment |
| T2 | T1 | C | Assessment task compliance | Full sample |  | main | ✓ |  |  |  | 0.668*** | 0.022 | *** | Table S1, panel Panel B: First stage, col Ass. Time (2), row Treatment |
| T2 | T1 | C | Assessment task compliance | Full sample |  | robustness |  |  |  |  | 0.697*** | 0.021 | *** | Table S23, panel Panel B: First stage, col Ass. Time (2), row Treatment |
| T2 | T1 | C | Assessment task compliance | Full sample |  | robustness |  |  |  |  | 0.669*** | 0.022 | *** | Table S24, panel Panel B: First stage, col Ass. Time (2), row Treatment |
| T2 | C |  | Assessment task compliance | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel B: First stage, col Ass. Time (2), row Treatment × Frequent AI user |
| T2 | T1 | C | Assessment task compliance | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.051 | 0.047 |  | Table S2, panel Panel B: First stage, col Ass. Time (2), row Treatment × Frequent AI user |
| T2 | C |  | Assessment task compliance | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel B: First stage, col Ass. Time (2), row Treatment × Female |
| T2 | T1 | C | Assessment task compliance | Female vs Male |  | main | ✓ |  |  |  | -0.037 | 0.047 |  | Table S3, panel Panel B: First stage, col Ass. Time (2), row Treatment × Female |
| T2 | C |  | Assessment task compliance | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel B: First stage, col Ass. Time (2), row Treatment × Under 40 |
| T2 | T1 | C | Assessment task compliance | Under 40 vs 40+ |  | main | ✓ |  |  |  | 0.052 | 0.043 |  | Table S4, panel Panel B: First stage, col Ass. Time (2), row Treatment × Under 40 |
| T2 | C |  | Assessment task compliance | Degree vs No Degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel B: First stage, col Ass. Time (2), row Treatment × Degree |
| T2 | T1 | C | Assessment task compliance | Degree vs No Degree |  | main | ✓ |  |  |  | -0.020 | 0.054 |  | Table S5, panel Panel B: First stage, col Ass. Time (2), row Treatment × Degree |
| T2 | C |  | Assessment task compliance | Professional vs Non-Professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel B: First stage, col Ass. Time (2), row Treatment × Professional |
| T2 | T1 | C | Assessment task compliance | Professional vs Non-Professional |  | main | ✓ |  |  |  | 0.033 | 0.047 |  | Table S6, panel Panel B: First stage, col Ass. Time (2), row Treatment × Professional |
| T2 | C |  | Assessment task compliance | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel B: First stage, col Ass. Time (2), row Treatment × Under 50 |
| T2 | T1 | C | Assessment task compliance | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.107* | 0.054 | * | Table S25, panel Panel B: First stage, col Ass. Time (2), row Treatment × Under 50 |
| T2 | C |  | Assessment task compliance | Mobile device |  | reference | ✓ | 386 | 3.0 |  |  |  |  | Table S12, col Mobile device, row AI: Yes |
| T2 | T1 | C | Assessment task compliance | Mobile device |  | main | ✓ | 346 | 70.0 |  |  |  |  | Table S12, col Mobile device, row AI: Yes |
| T2 | C |  | Assessment task compliance | Other device |  | reference | ✓ | 151 | 13.0 |  |  |  |  | Table S12, col Other device, row AI: Yes |
| T2 | T1 | C | Assessment task compliance | Other device |  | main | ✓ | 158 | 77.0 |  |  |  |  | Table S12, col Other device, row AI: Yes |
| T2 | C |  | Assessment score | Mobile device |  | reference | ✓ |  | 2.4 | 0.9 |  |  |  | Table S12, col Mobile device, row Mean score (SD) |
| T2 | T1 | C | Assessment score | Mobile device |  | main | ✓ |  | 2.8 | 1.2 |  |  |  | Table S12, col Mobile device, row Mean score (SD) |
| T2 | C |  | Assessment score | Other device |  | reference | ✓ |  | 2.4 | 0.8 |  |  |  | Table S12, col Other device, row Mean score (SD) |
| T2 | T1 | C | Assessment score | Other device |  | main | ✓ |  | 2.9 | 1.2 |  |  |  | Table S12, col Other device, row Mean score (SD) |
| T2 | C |  | Assessment task compliance | Age 15-35 |  | reference | ✓ |  | 8.0 |  |  |  |  | Table S16, panel Assessment, col 15 - 35, row 15 - 35 |
| T2 | T1 | C | Assessment task compliance | Age 15-35 |  | main | ✓ |  | 81.0 |  |  |  |  | Table S16, panel Assessment, col 15 - 35, row 15 - 35 |
| T2 | C |  | Assessment task compliance | Age 36-50 |  | reference | ✓ |  | 4.0 |  |  |  |  | Table S16, panel Assessment, col 36 - 50, row 36 - 50 |
| T2 | T1 | C | Assessment task compliance | Age 36-50 |  | main | ✓ |  | 71.0 |  |  |  |  | Table S16, panel Assessment, col 36 - 50, row 36 - 50 |
| T2 | C |  | Assessment task compliance | Age 51+ |  | reference | ✓ |  | 2.0 |  |  |  |  | Table S16, panel Assessment, col 51+, row 51+ |
| T2 | T1 | C | Assessment task compliance | Age 51+ |  | main | ✓ |  | 59.0 |  |  |  |  | Table S16, panel Assessment, col 51+, row 51+ |
| T2 | C |  | Assessment task Turnitin AI detection score | Full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table S17, col Assessment, row Mean |
| T2 | T1 | C | Assessment task Turnitin AI detection score | Full sample |  | main | ✓ |  | 25.2 |  |  |  |  | Table S17, col Assessment, row Mean |
| T3 | C |  | Comprehension time spent | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Comprehension time spent | Full sample |  | main | ✓ |  |  |  | -101.230*** | 17.993 | *** | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Comprehension time spent | Full sample |  | supporting |  |  | 212.6 |  |  |  |  | Table S11, row Comprehension Median time |
| T3 | T1 | C | Comprehension time spent | Full sample |  | robustness |  |  |  |  | -63.840*** | 11.439 | *** | Table S19, panel Panel A: Unconditional treatment effects, col Comp.Time (3), row Treatment |
| T3 | T1 | C | Comprehension time spent | Full sample |  | robustness |  |  |  |  | -88.204*** | 12.315 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Comp.Time (3), row Treatment |
| T3 | T1 | C | Comprehension time spent | Full sample |  | robustness |  |  |  |  | -65.938*** | 11.491 | *** | Table S21, col Comp.Time (3), row Treatment |
| T3 | T1 | C | Comprehension time spent | Full sample |  | robustness |  |  |  |  | -64.704*** | 11.51 | *** | Table S22, col Comp.Time (3), row Treatment |
| T3 | T1 | C | Comprehension time spent | Full sample |  | robustness |  |  |  |  | -99.492*** | 17.228 | *** | Table S23, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Comprehension time spent | Full sample |  | robustness |  |  |  |  | -103.046*** | 18.236 | *** | Table S24, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | C |  | Comprehension score | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Comprehension score | Full sample |  | main | ✓ |  |  |  | 2.137*** | 0.117 | *** | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Comprehension score | Full sample |  | supporting |  |  | 3.4 | 1.6 |  |  |  | Table S11, row Comprehension Mean score (SD) |
| T3 | T1 | C | Comprehension score | Full sample |  | robustness |  |  |  |  | 1.348*** | 0.081 | *** | Table S19, panel Panel A: Unconditional treatment effects, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Comprehension score | Full sample |  | robustness |  |  |  |  | 1.989*** | 0.08 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Comprehension score | Full sample |  | robustness |  |  |  |  | 1.424*** | 0.082 | *** | Table S21, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Comprehension score | Full sample |  | robustness |  |  |  |  | 1.344*** | 0.081 | *** | Table S22, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Comprehension score | Full sample |  | robustness |  |  |  |  | 2.149*** | 0.113 | *** | Table S23, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Comprehension score | Full sample |  | robustness |  |  |  |  | 2.141*** | 0.117 | *** | Table S24, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | C |  | Comprehension time spent | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user |
| T3 | T1 | C | Comprehension time spent | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | -17.493 | 40.234 |  | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user |
| T3 | T1 | C | Comprehension time spent | Frequent vs Infrequent AI user |  | robustness |  |  |  |  | -16.657 | 25.34 |  | Table S20, col Comp.Time (3), row Treatment x GPT frequent |
| T3 | C |  | Comprehension score | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user |
| T3 | T1 | C | Comprehension score | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.596* | 0.263 |  | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user |
| T3 | T1 | C | Comprehension score | Frequent vs Infrequent AI user |  | robustness |  |  |  |  | 0.497*** | 0.179 |  | Table S20, col Comp. Score (6), row Treatment x GPT frequent |
| T3 | C |  | Comprehension time spent | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female |
| T3 | T1 | C | Comprehension time spent | Female vs Male |  | main | ✓ |  |  |  | 64.484 | 38.598 |  | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female |
| T3 | T1 | C | Comprehension time spent | Female vs Male |  | robustness |  |  |  |  | 41.309 | 24.471 |  | Table S20, col Comp.Time (3), row Treatment x Female |
| T3 | T1 | C | Comprehension time spent | Female vs Male |  | robustness |  |  |  |  | 25.519 | 25.883 |  | Table S21, col Comp.Time (3), row Treatment x Female |
| T3 | C |  | Comprehension score | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female |
| T3 | T1 | C | Comprehension score | Female vs Male |  | main | ✓ |  |  |  | 0.137 | 0.25 |  | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female |
| T3 | T1 | C | Comprehension score | Female vs Male |  | robustness |  |  |  |  | 0.069 | 0.174 |  | Table S20, col Comp. Score (6), row Treatment x Female |
| T3 | T1 | C | Comprehension score | Female vs Male |  | robustness |  |  |  |  | 0.059 | 0.184 |  | Table S21, col Comp. Score (6), row Treatment x Female |
| T3 | C |  | Comprehension time spent | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 |
| T3 | T1 | C | Comprehension time spent | Under 40 vs 40+ |  | main | ✓ |  |  |  | 3.525 | 36.502 |  | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 |
| T3 | C |  | Comprehension score | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 |
| T3 | T1 | C | Comprehension score | Under 40 vs 40+ |  | main | ✓ |  |  |  | -0.229 | 0.236 |  | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 |
| T3 | C |  | Comprehension time spent | Degree vs No Degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree |
| T3 | T1 | C | Comprehension time spent | Degree vs No Degree |  | main | ✓ |  |  |  | -14.318 | 47.327 |  | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree |
| T3 | T1 | C | Comprehension time spent | Degree vs No Degree |  | robustness |  |  |  |  | -13.461 | 28.461 |  | Table S20, col Comp.Time (3), row Treatment x Uni |
| T3 | T1 | C | Comprehension time spent | Degree vs No Degree |  | robustness |  |  |  |  | -39.357 | 25.99 |  | Table S21, col Comp.Time (3), row Treatment x Uni |
| T3 | C |  | Comprehension score | Degree vs No Degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree |
| T3 | T1 | C | Comprehension score | Degree vs No Degree |  | main | ✓ |  |  |  | -0.122 | 0.305 |  | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree |
| T3 | T1 | C | Comprehension score | Degree vs No Degree |  | robustness |  |  |  |  | 0.030 | 0.201 |  | Table S20, col Comp. Score (6), row Treatment x Uni |
| T3 | T1 | C | Comprehension score | Degree vs No Degree |  | robustness |  |  |  |  | -0.117 | 0.183 |  | Table S21, col Comp. Score (6), row Treatment x Uni |
| T3 | C |  | Comprehension time spent | Professional vs Non-Professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional |
| T3 | T1 | C | Comprehension time spent | Professional vs Non-Professional |  | main | ✓ |  |  |  | 12.397 | 37.703 |  | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional |
| T3 | T1 | C | Comprehension time spent | Professional vs Non-Professional |  | robustness |  |  |  |  | 11.975 | 24.44 |  | Table S20, col Comp.Time (3), row Treatment x Professional |
| T3 | T1 | C | Comprehension time spent | Professional vs Non-Professional |  | robustness |  |  |  |  | -10.098 | 23.829 |  | Table S21, col Comp.Time (3), row Treatment x Professional |
| T3 | C |  | Comprehension score | Professional vs Non-Professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional |
| T3 | T1 | C | Comprehension score | Professional vs Non-Professional |  | main | ✓ |  |  |  | -0.048 | 0.243 |  | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional |
| T3 | T1 | C | Comprehension score | Professional vs Non-Professional |  | robustness |  |  |  |  | -0.115 | 0.173 |  | Table S20, col Comp. Score (6), row Treatment x Professional |
| T3 | T1 | C | Comprehension score | Professional vs Non-Professional |  | robustness |  |  |  |  | -0.251 | 0.169 |  | Table S21, col Comp. Score (6), row Treatment x Professional |
| T3 | C |  | Comprehension time spent | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 50 |
| T3 | T1 | C | Comprehension time spent | Under 50 vs 50+ |  | main | ✓ |  |  |  | 33.710 | 55.443 |  | Table S25, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 50 |
| T3 | T1 | C | Comprehension time spent | Under 50 vs 50+ |  | robustness |  |  |  |  | -1.975 | 28.41 |  | Table S20, col Comp.Time (3), row Treatment × Under 50 |
| T3 | T1 | C | Comprehension time spent | Under 50 vs 50+ |  | robustness |  |  |  |  | 6.741 | 33.003 |  | Table S21, col Comp.Time (3), row Treatment × Under 50 |
| T3 | C |  | Comprehension score | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 50 |
| T3 | T1 | C | Comprehension score | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.220 |  |  | Table S25, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 50 |
| T3 | T1 | C | Comprehension score | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.514* | 0.202 |  | Table S20, col Comp. Score (6), row Treatment × Under 50 |
| T3 | T1 | C | Comprehension score | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.552* | 0.235 |  | Table S21, col Comp. Score (6), row Treatment × Under 50 |
| T3 | C |  | Comprehension time spent | Complier vs Non-Complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Comp.Time (3), row Treatment x AI Use |
| T3 | T1 | C | Comprehension time spent | Complier vs Non-Complier |  | main | ✓ |  |  |  | 91.493** | 38.47 |  | Table S19, panel Panel B: Interaction treatment x compliance, col Comp.Time (3), row Treatment x AI Use |
| T3 | C |  | Comprehension score | Complier vs Non-Complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Comp. Score (6), row Treatment x AI Use |
| T3 | T1 | C | Comprehension score | Complier vs Non-Complier |  | main | ✓ |  |  |  | 1.940*** | 0.24 |  | Table S19, panel Panel B: Interaction treatment x compliance, col Comp. Score (6), row Treatment x AI Use |
| T3 | C |  | Comprehension score coefficient of variation | Full sample |  | reference | ✓ |  | 50.028 |  |  |  |  | Table 2, row Comprehension |
| T3 | T1 | C | Comprehension score coefficient of variation | Full sample |  | main | ✓ |  | 46.412 |  |  |  | 0.044 | Table 2, row Comprehension |
| T3 | C |  | Comprehension score coefficient of variation | Professionals |  | reference | ✓ |  | 48.751 |  |  |  |  | Table S18, panel Professionals, row Comp. |
| T3 | T1 | C | Comprehension score coefficient of variation | Professionals |  | main | ✓ |  | 44.391 |  |  |  | 0.09 | Table S18, panel Professionals, row Comp. |
| T3 | C |  | Comprehension score coefficient of variation | Managers |  | reference | ✓ |  | 51.613 |  |  |  |  | Table S18, panel Managers, row Comp. |
| T3 | T1 | C | Comprehension score coefficient of variation | Managers |  | main | ✓ |  | 46.79 |  |  |  | 0.123 | Table S18, panel Managers, row Comp. |
| T3 | C |  | Comprehension score coefficient of variation | Clerical & Service |  | reference | ✓ |  | 47.075 |  |  |  |  | Table S18, panel Clerical & Service, row Comp. |
| T3 | T1 | C | Comprehension score coefficient of variation | Clerical & Service |  | main | ✓ |  | 44.325 |  |  |  | 0.263 | Table S18, panel Clerical & Service, row Comp. |
| T3 | C |  | Comprehension score coefficient of variation | Manual |  | reference | ✓ |  | 44.183 |  |  |  |  | Table S18, panel Manual, row Comp. |
| T3 | T1 | C | Comprehension score coefficient of variation | Manual |  | main | ✓ |  | 69.474 |  |  |  | 0.012 | Table S18, panel Manual, row Comp. |
| T3 | C |  | Comprehension score coefficient of variation | Other |  | reference | ✓ |  | 52.98 |  |  |  |  | Table S18, panel Other, row Comp. |
| T3 | T1 | C | Comprehension score coefficient of variation | Other |  | main | ✓ |  | 44.525 |  |  |  | 0.242 | Table S18, panel Other, row Comp. |
| T3 | C |  | Comprehension task compliance | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel B: First stage, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Comprehension task compliance | Full sample |  | main | ✓ |  |  |  | 0.631*** | 0.023 |  | Table S1, panel Panel B: First stage, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Comprehension task compliance | Full sample |  | robustness |  |  |  |  | 0.663*** | 0.022 |  | Table S23, panel Panel B: First stage, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Comprehension task compliance | Full sample |  | robustness |  |  |  |  | 0.628*** | 0.022 |  | Table S24, panel Panel B: First stage, col Comp. Score (6), row Treatment |
| T3 | C |  | Comprehension task compliance | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel B: First stage, col Comp. Score (6), row Treatment × Frequent AI user |
| T3 | T1 | C | Comprehension task compliance | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.057 | 0.048 |  | Table S2, panel Panel B: First stage, col Comp. Score (6), row Treatment × Frequent AI user |
| T3 | C |  | Comprehension task compliance | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel B: First stage, col Comp. Score (6), row Treatment × Female |
| T3 | T1 | C | Comprehension task compliance | Female vs Male |  | main | ✓ |  |  |  | -0.008 | 0.048 |  | Table S3, panel Panel B: First stage, col Comp. Score (6), row Treatment × Female |
| T3 | C |  | Comprehension task compliance | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel B: First stage, col Comp. Score (6), row Treatment × Under 40 |
| T3 | T1 | C | Comprehension task compliance | Under 40 vs 40+ |  | main | ✓ |  |  |  | 0.106* | 0.044 |  | Table S4, panel Panel B: First stage, col Comp. Score (6), row Treatment × Under 40 |
| T3 | C |  | Comprehension task compliance | Degree vs No Degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel B: First stage, col Comp. Score (6), row Treatment × Degree |
| T3 | T1 | C | Comprehension task compliance | Degree vs No Degree |  | main | ✓ |  |  |  | 0.048 | 0.056 |  | Table S5, panel Panel B: First stage, col Comp. Score (6), row Treatment × Degree |
| T3 | C |  | Comprehension task compliance | Professional vs Non-Professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel B: First stage, col Comp. Score (6), row Treatment × Professional |
| T3 | T1 | C | Comprehension task compliance | Professional vs Non-Professional |  | main | ✓ |  |  |  | -0.040 | 0.048 |  | Table S6, panel Panel B: First stage, col Comp. Score (6), row Treatment × Professional |
| T3 | C |  | Comprehension task compliance | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel B: First stage, col Comp. Score (6), row Treatment × Under 50 |
| T3 | T1 | C | Comprehension task compliance | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.187*** | 0.055 |  | Table S25, panel Panel B: First stage, col Comp. Score (6), row Treatment × Under 50 |
| T3 | C |  | Comprehension task compliance | Mobile device |  | reference | ✓ | 386 | 2 |  |  |  |  | Table S12, panel Comprehension, col Mobile device, row AI: Yes |
| T3 | T1 | C | Comprehension task compliance | Mobile device |  | main | ✓ | 346 | 67 |  |  |  |  | Table S12, panel Comprehension, col Mobile device, row AI: Yes |
| T3 | C |  | Comprehension task compliance | Other device |  | reference | ✓ | 151 | 14 |  |  |  |  | Table S12, panel Comprehension, col Other device, row AI: Yes |
| T3 | T1 | C | Comprehension task compliance | Other device |  | main | ✓ | 158 | 73 |  |  |  |  | Table S12, panel Comprehension, col Other device, row AI: Yes |
| T3 | C |  | Comprehension score | Mobile device |  | reference | ✓ | 386 | 1.9 | 1.0 |  |  |  | Table S12, panel Comprehension, col Mobile device, row Mean score (SD) |
| T3 | T1 | C | Comprehension score | Mobile device |  | main | ✓ | 346 | 3.3 | 1.6 |  |  |  | Table S12, panel Comprehension, col Mobile device, row Mean score (SD) |
| T3 | C |  | Comprehension score | Other device |  | reference | ✓ | 151 | 2.3 | 1.1 |  |  |  | Table S12, panel Comprehension, col Other device, row Mean score (SD) |
| T3 | T1 | C | Comprehension score | Other device |  | main | ✓ | 158 | 3.6 | 1.5 |  |  |  | Table S12, panel Comprehension, col Other device, row Mean score (SD) |
| T3 | C |  | Comprehension task compliance | Age 15-35 |  | reference | ✓ | 212 | 8 |  |  |  |  | Table S16, panel Comprehension, col 15 - 35, row 15 - 35 |
| T3 | T1 | C | Comprehension task compliance | Age 15-35 |  | main | ✓ | 190 | 81 |  |  |  |  | Table S16, panel Comprehension, col 15 - 35, row 15 - 35 |
| T3 | C |  | Comprehension task compliance | Age 36-50 |  | reference | ✓ | 231 | 5 |  |  |  |  | Table S16, panel Comprehension, col 36 - 50, row 36 - 50 |
| T3 | T1 | C | Comprehension task compliance | Age 36-50 |  | main | ✓ | 216 | 67 |  |  |  |  | Table S16, panel Comprehension, col 36 - 50, row 36 - 50 |
| T3 | C |  | Comprehension task compliance | Age 51+ |  | reference | ✓ | 94 | 1 |  |  |  |  | Table S16, panel Comprehension, col 51+, row 51+ |
| T3 | T1 | C | Comprehension task compliance | Age 51+ |  | main | ✓ | 98 | 50 |  |  |  |  | Table S16, panel Comprehension, col 51+, row 51+ |
| T3 | C |  | Comprehension task Turnitin AI detection score | Full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table S17, col Comprehension, row Mean |
| T3 | T1 | C | Comprehension task Turnitin AI detection score | Full sample |  | main | ✓ |  | 13.5 |  |  |  |  | Table S17, col Comprehension, row Mean |

### Checks: 6 failing, 644 warnings

- **fail** `tasks[2].results[59].effect:effect_value` number_not_in_quote: effect_value = 0.552 does not appear in its quote
- **fail** `estimates[E1_S11]` duplicate_source_cell: 2 estimates cite the same cell (Table S11, row 0, column 2): E1_S11, E2_S11
- **fail** `estimates[E30_S12]` duplicate_source_cell: 3 estimates cite the same cell (Table S12, row 2, column 1): E30_S12, E69_1, E108_main
- **fail** `estimates[E31_S12]` duplicate_source_cell: 3 estimates cite the same cell (Table S12, row 2, column 2): E31_S12, E70_1, E109_main
- **fail** `estimates[E32_S12]` duplicate_source_cell: 3 estimates cite the same cell (Table S12, row 3, column 1): E32_S12, E71_1, E110_main
- **fail** `estimates[E33_S12]` duplicate_source_cell: 3 estimates cite the same cell (Table S12, row 3, column 2): E33_S12, E72_1, E111_main
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 14.548 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 9.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 870 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 10.466 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 9.925 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 9.892 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 14.497 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 14.679 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 870 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.084 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.082 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.123 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 32.306 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 21.64 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.179 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 30.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 20.959 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 22.347 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.26 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.173 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.184 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 29.264 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.246 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 36.303 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 24.451 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 22.569 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.303 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 2 of 2; outcomes 5 of 15
- estimands: 115 in both runs, 2 only here, 74 only in r2
- estimates: 107 stable, 73 with a differing field, 33 without a counterpart in r2, 7 extra in r2 (6 matched by their cell under another estimand)
- design cells equal: study 12/14, tasks 12/12, arms 42/48
- design cells over 0 runs and the primary: 66 agree, 8 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate E1_S1: run r2 gives mean_ref=314.465
- `tasks[0].results[3]`: estimate E1_S19A: run r2 gives mean_ref=304.234
- `tasks[0].results[4]`: estimate E1_S19C: run r2 gives mean_ref=312.072, role=main
- `tasks[0].results[5]`: estimate E1_S21: run r2 gives mean_ref=296.744
- `tasks[0].results[6]`: estimate E1_S22: run r2 gives mean_ref=311.031
- `tasks[0].results[7]`: estimate E1_S23: run r2 gives mean_ref=307.323
- `tasks[0].results[8]`: estimate E1_S24: run r2 gives mean_ref=308.357
- `tasks[0].results[10]`: estimate E2_S1: run r2 gives mean_ref=2.982
- `tasks[0].results[12]`: estimate E2_S19A: run r2 gives mean_ref=3.078
- `tasks[0].results[13]`: estimate E2_S19C: run r2 gives mean_ref=3.147, role=main
- `tasks[0].results[14]`: estimate E2_S21: run r2 gives mean_ref=3.068
- `tasks[0].results[15]`: estimate E2_S22: run r2 gives mean_ref=2.778
- `tasks[0].results[16]`: estimate E2_S23: run r2 gives mean_ref=2.968
- `tasks[0].results[17]`: estimate E2_S24: run r2 gives mean_ref=2.803
- `tasks[0].results[19]`: estimate E3_S2: run r2 gives n_obs=None
- `tasks[0].results[20]`: estimate E3_S20: run r2 gives n_obs=None
- `tasks[0].results[22]`: estimate E4_S2: run r2 gives n_obs=None
- `tasks[0].results[23]`: estimate E4_S20: run r2 gives n_obs=None
- `tasks[0].results[25]`: estimate E5_S3: run r2 gives n_obs=None
- `tasks[0].results[26]`: estimate E5_S20: run r2 gives n_obs=None
- `tasks[0].results[27]`: estimate E5_S21: run r2 gives n_obs=None
- `tasks[0].results[29]`: estimate E6_S3: run r2 gives n_obs=None
- `tasks[0].results[30]`: estimate E6_S20: run r2 gives n_obs=None
- `tasks[0].results[31]`: estimate E6_S21: run r2 gives n_obs=None
- `tasks[0].results[33]`: estimate E7_S4: run r2 gives n_obs=None
- `tasks[0].results[35]`: estimate E8_S4: run r2 gives n_obs=None
- `tasks[0].results[37]`: estimate E9_S5: run r2 gives n_obs=None
- `tasks[0].results[38]`: estimate E9_S20: run r2 gives n_obs=None
- `tasks[0].results[39]`: estimate E9_S21: run r2 gives n_obs=None
- `tasks[0].results[41]`: estimate E10_S5: run r2 gives n_obs=None
- `tasks[0].results[42]`: estimate E10_S20: run r2 gives n_obs=None
- `tasks[0].results[43]`: estimate E10_S21: run r2 gives n_obs=None
- `tasks[0].results[45]`: estimate E11_S6: run r2 gives n_obs=None
- `tasks[0].results[46]`: estimate E11_S20: run r2 gives n_obs=None
- `tasks[0].results[47]`: estimate E11_S21: run r2 gives n_obs=None
- `tasks[0].results[49]`: estimate E12_S6: run r2 gives n_obs=None
- `tasks[0].results[50]`: estimate E12_S20: run r2 gives n_obs=None
- `tasks[0].results[51]`: estimate E12_S21: run r2 gives n_obs=None
- `tasks[0].results[53]`: estimate E13_S25: run r2 gives n_obs=None
- `tasks[0].results[54]`: estimate E13_S20: run r2 gives n_obs=None
- `tasks[0].results[55]`: estimate E13_S21: run r2 gives n_obs=None
- `tasks[0].results[57]`: estimate E14_S25: run r2 gives n_obs=None
- `tasks[0].results[58]`: estimate E14_S20: run r2 gives n_obs=None
- `tasks[0].results[59]`: estimate E14_S21: run r2 gives n_obs=None
- `tasks[0].results[101]`: estimate E36_S16: run r2 gives mean_ref=12
- `tasks[0].results[103]`: estimate E37_S16: run r2 gives mean_ref=5
- `tasks[0].results[105]`: estimate E38_S16: run r2 gives mean_ref=3
- `tasks[1].results[4]`: estimate E40_S19C: run r2 gives role=main
- `tasks[1].results[13]`: estimate E41_4: run r2 gives role=main
- `tasks[1].results[65]`: estimate E56_1: run r2 gives mean_ref=None, mean_treat=None
- `tasks[1].results[67]`: estimate E57_1: run r2 gives mean_ref=None, mean_treat=None
- `tasks[1].results[69]`: estimate E58_1: run r2 gives mean_ref=None, mean_treat=None
- `tasks[1].results[71]`: estimate E59_1: run r2 gives mean_ref=None, mean_treat=None
- `tasks[1].results[73]`: estimate E60_1: run r2 gives mean_ref=None, mean_treat=None
- `tasks[1].results[75]`: estimate E61_1: run r2 gives mean_ref=None, mean_treat=None
- `tasks[1].results[93]`: estimate E69_1: run r2 gives mean_ref=3, mean_treat=70, n_obs=732
- `tasks[1].results[95]`: estimate E70_1: run r2 gives mean_ref=13, mean_treat=77, n_obs=309
- `tasks[1].results[97]`: estimate E71_1: run r2 gives n_ref=386, n_treat=346
- `tasks[1].results[99]`: estimate E72_1: run r2 gives n_ref=151, n_treat=158
- `tasks[1].results[101]`: estimate E75_1: run r2 gives n_ref=212, mean_ref=8, n_treat=190, mean_treat=81, n_obs=402
- `tasks[1].results[103]`: estimate E76_1: run r2 gives n_ref=231, mean_ref=4, n_treat=216, mean_treat=71, n_obs=447
- `tasks[1].results[105]`: estimate E77_1: run r2 gives n_ref=94, mean_ref=2, n_treat=98, mean_treat=59, n_obs=192
- `tasks[2].results[4]`: estimate E79_4: run r2 gives role=main
- `tasks[2].results[13]`: estimate E80_4: run r2 gives role=main
- `tasks[2].results[19]`: estimate E81_main: run r2 gives role=supporting
- `tasks[2].results[22]`: estimate E82_main: run r2 gives role=supporting
- `tasks[2].results[25]`: estimate E83_main: run r2 gives role=supporting
- `tasks[2].results[29]`: estimate E84_main: run r2 gives role=supporting
- `tasks[2].results[37]`: estimate E87_main: run r2 gives role=supporting
- `tasks[2].results[41]`: estimate E88_main: run r2 gives role=supporting
- `tasks[2].results[45]`: estimate E89_main: run r2 gives role=supporting
- `tasks[2].results[53]`: estimate E91_main: run r2 gives role=robustness
- `tasks[2].results[107]`: estimate E117_main: run r2 gives n_ref=35, n_treat=35
- `study.identification_strategy`: 'random_assignment' by 2 of 3 readings; also instrumental_variable (1)
- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
- `tasks[0].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[0].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[1].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[1].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[2].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also crowdworkers_online_panel (1)
- … 1 more
