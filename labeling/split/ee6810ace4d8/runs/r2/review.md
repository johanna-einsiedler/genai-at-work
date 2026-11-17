# Split extraction, a trial — No Great Equalizer: Experimental Evidence on Productivity Effects of Generative AI Use in the UK Labor Market (ee6810ace4d8)

Four passes run 2026-11-17 06:35 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 242,068 input and 145,370 output tokens, about $2.23. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Email task | Improve email addressing a hypothetical workplace dispute. Low complexity. | 1,041 working-age UK residents with a ChatGPT account | p. 10 ✓ “In the first task, participants were presented with an email addressing a hypothetical workplace dispute and were asked to make any improvements they deemed appropriate.” |
| T2 | Assessment task | Evaluate persuasiveness of two texts presenting opposing views. Medium complexity. | 1,041 working-age UK residents with a ChatGPT account | p. 10 ✓ “In the second task, respondents evaluated the persuasiveness of two texts of about 500 words, each presenting opposing views on the merits of a universal basic income.” |
| T3 | Comprehension task | Answer questions about a complex text. High complexity. | 1,041 working-age UK residents with a ChatGPT account | p. 10 ✓ “In the final task we asked participants to answer three short questions about a complex text on the economic history of Ireland.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_concurrent | Control group | instructed to complete the survey without using ChatGPT | working-age UK residents with a ChatGPT account | 537 | p. 9 ✓ “and a control group (N = 537)” | p. 9 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT and a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” |
| T1 | T1, T2, T3 |  |  | Treatment group | encouraged to use ChatGPT | working-age UK residents with a ChatGPT account | 504 | p. 9 ✓ “The sample was split into a treatment group (N = 504)” | p. 9 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT and a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_TIME | Time spent on the task | seconds | down | performance | duration | productivity_time | worker | recorded the time (in seconds) respondents spent | p. 11 ✓ “As a second measure of productivity, we recorded the time (in seconds) respondents spent on each of the tasks.” |
| O_GRADE | Answer quality | 5-point scale | up | performance | rating | productivity_quality | output | evaluated on a five-point scale using GPT-4 and a detailed grading scheme | p. 11 ✓ “First, we evaluated their answers on a five-point scale using GPT-4 and a detailed grading scheme” |
| O_CV | Coefficient of variation of the grades | CV | neutral | performance | dispersion | performance_dispersion | output | calculated from the grades | p. 13 ✓ “To test this hypothesis, in Table 2 we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| O_USE | Use of ChatGPT (compliance) | binary | neutral | behaviour |  | adoption_usage | worker | self-reported | p. 19 ✓ “we asked respondents after each task to self-report which, if any, online tools they used.” |
| O_TURNITIN | Turnitin AI detection score | % | neutral | behaviour |  | adoption_usage | output | Turnitin's AI detection tool | p. 52 ✓ “Scores range from 0-100 and estimate the percentage of the document that 24Turnitin is a commercial” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_TIME_Full | T1 | T1 vs C | O_TIME | Full sample |  | ai_vs_no_ai |  | Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24, Figure 3 | In Email task, Treatment group versus Control group on Time spent, for Full sample. | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant (p < 0.001) and sizeable for all three tasks.” |
| E_T1_TIME_Freq | T1 | T1 vs C | O_TIME | Frequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Email task, Treatment group versus Control group on Time spent, for Frequent AI user. | p. 15 ✓ “Figure 4 shows that there are no significant differences between frequent and infrequent users in either treatment or control group when it comes to time spent on the tasks.” |
| E_T1_TIME_Infreq | T1 | T1 vs C | O_TIME | Infrequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Email task, Treatment group versus Control group on Time spent, for Infrequent AI user. | p. 15 ✓ “Figure 4 shows that there are no significant differences between frequent and infrequent users in either treatment or control group when it comes to time spent on the tasks.” |
| E_T1_TIME_FreqVsInfreq | T1 | T1 vs C | O_TIME | Frequent AI user vs Infrequent AI user |  | interaction |  | Table S2, Table S20 | In Email task, Treatment group versus Control group on Time spent, for Frequent AI user vs Infrequent AI user. | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| E_T1_TIME_Female | T1 | T1 vs C | O_TIME | Female |  | ai_vs_no_ai |  | Figure 6 | In Email task, Treatment group versus Control group on Time spent, for Female. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_Male | T1 | T1 vs C | O_TIME | Male |  | ai_vs_no_ai |  | Figure 6 | In Email task, Treatment group versus Control group on Time spent, for Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_FemaleVsMale | T1 | T1 vs C | O_TIME | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21 | In Email task, Treatment group versus Control group on Time spent, for Female vs Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_Under40 | T1 | T1 vs C | O_TIME | Under 40 |  | ai_vs_no_ai |  | Figure 6 | In Email task, Treatment group versus Control group on Time spent, for Under 40. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_40Plus | T1 | T1 vs C | O_TIME | 40+ |  | ai_vs_no_ai |  | Figure 6 | In Email task, Treatment group versus Control group on Time spent, for 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_Under40Vs40Plus | T1 | T1 vs C | O_TIME | Under 40 vs 40+ |  | interaction |  | Table S4 | In Email task, Treatment group versus Control group on Time spent, for Under 40 vs 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_Degree | T1 | T1 vs C | O_TIME | Degree |  | ai_vs_no_ai |  | Figure 6 | In Email task, Treatment group versus Control group on Time spent, for Degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_NoDegree | T1 | T1 vs C | O_TIME | No degree |  | ai_vs_no_ai |  | Figure 6 | In Email task, Treatment group versus Control group on Time spent, for No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_DegreeVsNoDegree | T1 | T1 vs C | O_TIME | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21 | In Email task, Treatment group versus Control group on Time spent, for Degree vs No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_Professional | T1 | T1 vs C | O_TIME | Professional |  | ai_vs_no_ai |  | Figure 6 | In Email task, Treatment group versus Control group on Time spent, for Professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_NonProfessional | T1 | T1 vs C | O_TIME | Non-professional |  | ai_vs_no_ai |  | Figure 6 | In Email task, Treatment group versus Control group on Time spent, for Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_ProfVsNonProf | T1 | T1 vs C | O_TIME | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21 | In Email task, Treatment group versus Control group on Time spent, for Professional vs Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_TIME_Under50Vs50Plus | T1 | T1 vs C | O_TIME | Under 50 vs 50+ |  | interaction |  | Table S25, Table S20, Table S21 | In Email task, Treatment group versus Control group on Time spent, for Under 50 vs 50+. | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less” |
| E_T1_TIME_Complier | T1 | T1 vs C | O_TIME | Complier |  | ai_vs_no_ai |  | Table S19, Figure S7 | In Email task, Treatment group versus Control group on Time spent, for Complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T1_TIME_NonComplier | T1 | T1 vs C | O_TIME | Non-complier |  | ai_vs_no_ai |  | Figure S7 | In Email task, Treatment group versus Control group on Time spent, for Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T1_TIME_ComplierVsNonComplier | T1 | T1 vs C | O_TIME | Complier vs Non-complier |  | interaction |  | Table S19 | In Email task, Treatment group versus Control group on Time spent, for Complier vs Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T1_TIME_Mobile | T1 | T1 vs C | O_TIME | Mobile device |  | ai_vs_no_ai |  |  | In Email task, Treatment group versus Control group on Time spent, for Mobile device. | p. 10 ✓ “we find virtually identical treatment effects when we restrict the sample to mobile phone users only” |
| E_T1_GRADE_Full | T1 | T1 vs C | O_GRADE | Full sample |  | ai_vs_no_ai |  | Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24, Figure 3, Figure S4 | In Email task, Treatment group versus Control group on Answer quality, for Full sample. | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant (p < 0.001) and sizeable for all three tasks.” |
| E_T1_GRADE_Freq | T1 | T1 vs C | O_GRADE | Frequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Email task, Treatment group versus Control group on Answer quality, for Frequent AI user. | p. 15 ✓ “To test this argument explicitly, we move outside of our preregistered hypotheses and look at the above logic.” |
| E_T1_GRADE_Infreq | T1 | T1 vs C | O_GRADE | Infrequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Email task, Treatment group versus Control group on Answer quality, for Infrequent AI user. | p. 15 ✓ “To test this argument explicitly, we move outside of our preregistered hypotheses and look at the above logic.” |
| E_T1_GRADE_FreqVsInfreq | T1 | T1 vs C | O_GRADE | Frequent AI user vs Infrequent AI user |  | interaction |  | Table S2, Table S20 | In Email task, Treatment group versus Control group on Answer quality, for Frequent AI user vs Infrequent AI user. | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| E_T1_GRADE_Female | T1 | T1 vs C | O_GRADE | Female |  | ai_vs_no_ai |  | Figure 7 | In Email task, Treatment group versus Control group on Answer quality, for Female. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_Male | T1 | T1 vs C | O_GRADE | Male |  | ai_vs_no_ai |  | Figure 7 | In Email task, Treatment group versus Control group on Answer quality, for Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_FemaleVsMale | T1 | T1 vs C | O_GRADE | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21, Table S13 | In Email task, Treatment group versus Control group on Answer quality, for Female vs Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_Under40 | T1 | T1 vs C | O_GRADE | Under 40 |  | ai_vs_no_ai |  | Figure 7 | In Email task, Treatment group versus Control group on Answer quality, for Under 40. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_40Plus | T1 | T1 vs C | O_GRADE | 40+ |  | ai_vs_no_ai |  | Figure 7 | In Email task, Treatment group versus Control group on Answer quality, for 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_Under40Vs40Plus | T1 | T1 vs C | O_GRADE | Under 40 vs 40+ |  | interaction |  | Table S4, Table S13 | In Email task, Treatment group versus Control group on Answer quality, for Under 40 vs 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_Degree | T1 | T1 vs C | O_GRADE | Degree |  | ai_vs_no_ai |  | Figure 7 | In Email task, Treatment group versus Control group on Answer quality, for Degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_NoDegree | T1 | T1 vs C | O_GRADE | No degree |  | ai_vs_no_ai |  | Figure 7 | In Email task, Treatment group versus Control group on Answer quality, for No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_DegreeVsNoDegree | T1 | T1 vs C | O_GRADE | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21, Table S13 | In Email task, Treatment group versus Control group on Answer quality, for Degree vs No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_Professional | T1 | T1 vs C | O_GRADE | Professional |  | ai_vs_no_ai |  | Figure 7 | In Email task, Treatment group versus Control group on Answer quality, for Professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_NonProfessional | T1 | T1 vs C | O_GRADE | Non-professional |  | ai_vs_no_ai |  | Figure 7 | In Email task, Treatment group versus Control group on Answer quality, for Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_ProfVsNonProf | T1 | T1 vs C | O_GRADE | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21, Table S13 | In Email task, Treatment group versus Control group on Answer quality, for Professional vs Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_GRADE_Under50Vs50Plus | T1 | T1 vs C | O_GRADE | Under 50 vs 50+ |  | interaction |  | Table S25, Table S20, Table S21 | In Email task, Treatment group versus Control group on Answer quality, for Under 50 vs 50+. | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less” |
| E_T1_GRADE_Complier | T1 | T1 vs C | O_GRADE | Complier |  | ai_vs_no_ai |  | Table S19, Figure S7 | In Email task, Treatment group versus Control group on Answer quality, for Complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T1_GRADE_NonComplier | T1 | T1 vs C | O_GRADE | Non-complier |  | ai_vs_no_ai |  | Figure S7 | In Email task, Treatment group versus Control group on Answer quality, for Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T1_GRADE_ComplierVsNonComplier | T1 | T1 vs C | O_GRADE | Complier vs Non-complier |  | interaction |  | Table S19 | In Email task, Treatment group versus Control group on Answer quality, for Complier vs Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T1_GRADE_Mobile | T1 | T1 vs C | O_GRADE | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Email task, Treatment group versus Control group on Answer quality, for Mobile device. | p. 10 ✓ “we find virtually identical treatment effects when we restrict the sample to mobile phone users only” |
| E_T1_GRADE_OtherDevice | T1 | T1 vs C | O_GRADE | Other device |  | ai_vs_no_ai |  | Table S12 | In Email task, Treatment group versus Control group on Answer quality, for Other device. | p. 10 ✓ “we find virtually identical treatment effects when we restrict the sample to mobile phone users only” |
| E_T1_GRADE_InterCoder | T1 | T1 vs C | O_GRADE | inter-coder subsample |  | ai_vs_no_ai |  | Table S10 | In Email task, Treatment group versus Control group on Answer quality, for inter-coder subsample. | p. 11 ✓ “there was no systematic ChatGPT-human difference in the score difference between the treatment and control group (see Table S10).” |
| E_T1_CV_Full | T1 | T1 vs C | O_CV | Full sample |  | ai_vs_no_ai |  | Table 2 | In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Full sample. | p. 13 ✓ “To test this hypothesis, in Table 2 we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| E_T1_CV_Professionals | T1 | T1 vs C | O_CV | Professionals |  | ai_vs_no_ai |  | Table S18 | In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Professionals. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T1_CV_Managers | T1 | T1 vs C | O_CV | Managers |  | ai_vs_no_ai |  | Table S18 | In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Managers. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T1_CV_ClericalService | T1 | T1 vs C | O_CV | Clerical & Service |  | ai_vs_no_ai |  | Table S18 | In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Clerical & Service. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T1_CV_Manual | T1 | T1 vs C | O_CV | Manual |  | ai_vs_no_ai |  | Table S18 | In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Manual. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T1_CV_Other | T1 | T1 vs C | O_CV | Other |  | ai_vs_no_ai |  | Table S18 | In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Other. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T1_USE_Full | T1 | T1 vs C | O_USE | Full sample |  | ai_vs_no_ai |  | Table S1, Table S12, Table S23, Table S24 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Full sample. | p. 19 ✓ “People generally report high compliance with the instructions: well over 90% in the control group state for each task that they did not use AI” |
| E_T1_USE_FreqVsInfreq | T1 | T1 vs C | O_USE | Frequent AI user vs Infrequent AI user |  | interaction |  | Table S2 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Frequent AI user vs Infrequent AI user. | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| E_T1_USE_FemaleVsMale | T1 | T1 vs C | O_USE | Female vs Male |  | interaction |  | Table S3 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Female vs Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_USE_Under40Vs40Plus | T1 | T1 vs C | O_USE | Under 40 vs 40+ |  | interaction |  | Table S4 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 40 vs 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_USE_DegreeVsNoDegree | T1 | T1 vs C | O_USE | Degree vs No degree |  | interaction |  | Table S5 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Degree vs No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_USE_ProfVsNonProf | T1 | T1 vs C | O_USE | Professional vs Non-professional |  | interaction |  | Table S6 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Professional vs Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T1_USE_Under50Vs50Plus | T1 | T1 vs C | O_USE | Under 50 vs 50+ |  | interaction |  | Table S25 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 50 vs 50+. | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less” |
| E_T1_USE_Mobile | T1 | T1 vs C | O_USE | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Mobile device. | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group” |
| E_T1_USE_OtherDevice | T1 | T1 vs C | O_USE | Other device |  | ai_vs_no_ai |  | Table S12 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Other device. | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group” |
| E_T1_USE_Age15_35 | T1 | T1 vs C | O_USE | 15 - 35 |  | ai_vs_no_ai |  | Table S16 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for 15 - 35. | p. 19 ✓ “For example, compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E_T1_USE_Age36_50 | T1 | T1 vs C | O_USE | 36 - 50 |  | ai_vs_no_ai |  | Table S16 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for 36 - 50. | p. 19 ✓ “For example, compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E_T1_USE_Age51Plus | T1 | T1 vs C | O_USE | 51+ |  | ai_vs_no_ai |  | Table S16 | In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for 51+. | p. 19 ✓ “For example, compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E_T1_TURNITIN_Full | T1 | T1 vs C | O_TURNITIN | Full sample |  | ai_vs_no_ai |  | Table S17 | In Email task, Treatment group versus Control group on Turnitin AI detection score, for Full sample. | p. 21 ✓ “As expected, the treatment group consistently received higher AI detection scores than the control group for all three tasks, as outlined in Table S17.” |
| E_T2_TIME_Full | T2 | T1 vs C | O_TIME | Full sample |  | ai_vs_no_ai |  | Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24, Figure 3 | In Assessment task, Treatment group versus Control group on Time spent, for Full sample. | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant (p < 0.001) and sizeable for all three tasks.” |
| E_T2_TIME_Freq | T2 | T1 vs C | O_TIME | Frequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Assessment task, Treatment group versus Control group on Time spent, for Frequent AI user. | p. 15 ✓ “Figure 4 shows that there are no significant differences between frequent and infrequent users in either treatment or control group when it comes to time spent on the tasks.” |
| E_T2_TIME_Infreq | T2 | T1 vs C | O_TIME | Infrequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Assessment task, Treatment group versus Control group on Time spent, for Infrequent AI user. | p. 15 ✓ “Figure 4 shows that there are no significant differences between frequent and infrequent users in either treatment or control group when it comes to time spent on the tasks.” |
| E_T2_TIME_FreqVsInfreq | T2 | T1 vs C | O_TIME | Frequent AI user vs Infrequent AI user |  | interaction |  | Table S2, Table S20 | In Assessment task, Treatment group versus Control group on Time spent, for Frequent AI user vs Infrequent AI user. | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| E_T2_TIME_Female | T2 | T1 vs C | O_TIME | Female |  | ai_vs_no_ai |  | Figure 6 | In Assessment task, Treatment group versus Control group on Time spent, for Female. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_Male | T2 | T1 vs C | O_TIME | Male |  | ai_vs_no_ai |  | Figure 6 | In Assessment task, Treatment group versus Control group on Time spent, for Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_FemaleVsMale | T2 | T1 vs C | O_TIME | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21 | In Assessment task, Treatment group versus Control group on Time spent, for Female vs Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_Under40 | T2 | T1 vs C | O_TIME | Under 40 |  | ai_vs_no_ai |  | Figure 6 | In Assessment task, Treatment group versus Control group on Time spent, for Under 40. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_40Plus | T2 | T1 vs C | O_TIME | 40+ |  | ai_vs_no_ai |  | Figure 6 | In Assessment task, Treatment group versus Control group on Time spent, for 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_Under40Vs40Plus | T2 | T1 vs C | O_TIME | Under 40 vs 40+ |  | interaction |  | Table S4 | In Assessment task, Treatment group versus Control group on Time spent, for Under 40 vs 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_Degree | T2 | T1 vs C | O_TIME | Degree |  | ai_vs_no_ai |  | Figure 6 | In Assessment task, Treatment group versus Control group on Time spent, for Degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_NoDegree | T2 | T1 vs C | O_TIME | No degree |  | ai_vs_no_ai |  | Figure 6 | In Assessment task, Treatment group versus Control group on Time spent, for No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_DegreeVsNoDegree | T2 | T1 vs C | O_TIME | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21 | In Assessment task, Treatment group versus Control group on Time spent, for Degree vs No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_Professional | T2 | T1 vs C | O_TIME | Professional |  | ai_vs_no_ai |  | Figure 6 | In Assessment task, Treatment group versus Control group on Time spent, for Professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_NonProfessional | T2 | T1 vs C | O_TIME | Non-professional |  | ai_vs_no_ai |  | Figure 6 | In Assessment task, Treatment group versus Control group on Time spent, for Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_ProfVsNonProf | T2 | T1 vs C | O_TIME | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21 | In Assessment task, Treatment group versus Control group on Time spent, for Professional vs Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_TIME_Under50Vs50Plus | T2 | T1 vs C | O_TIME | Under 50 vs 50+ |  | interaction |  | Table S25, Table S20, Table S21 | In Assessment task, Treatment group versus Control group on Time spent, for Under 50 vs 50+. | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less” |
| E_T2_TIME_Complier | T2 | T1 vs C | O_TIME | Complier |  | ai_vs_no_ai |  | Table S19, Figure S7 | In Assessment task, Treatment group versus Control group on Time spent, for Complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T2_TIME_NonComplier | T2 | T1 vs C | O_TIME | Non-complier |  | ai_vs_no_ai |  | Figure S7 | In Assessment task, Treatment group versus Control group on Time spent, for Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T2_TIME_ComplierVsNonComplier | T2 | T1 vs C | O_TIME | Complier vs Non-complier |  | interaction |  | Table S19 | In Assessment task, Treatment group versus Control group on Time spent, for Complier vs Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T2_TIME_Mobile | T2 | T1 vs C | O_TIME | Mobile device |  | ai_vs_no_ai |  |  | In Assessment task, Treatment group versus Control group on Time spent, for Mobile device. | p. 10 ✓ “we find virtually identical treatment effects when we restrict the sample to mobile phone users only” |
| E_T2_GRADE_Full | T2 | T1 vs C | O_GRADE | Full sample |  | ai_vs_no_ai |  | Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24, Figure 3, Figure S4 | In Assessment task, Treatment group versus Control group on Answer quality, for Full sample. | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant (p < 0.001) and sizeable for all three tasks.” |
| E_T2_GRADE_Freq | T2 | T1 vs C | O_GRADE | Frequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Assessment task, Treatment group versus Control group on Answer quality, for Frequent AI user. | p. 15 ✓ “To test this argument explicitly, we move outside of our preregistered hypotheses and look at the above logic.” |
| E_T2_GRADE_Infreq | T2 | T1 vs C | O_GRADE | Infrequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Assessment task, Treatment group versus Control group on Answer quality, for Infrequent AI user. | p. 15 ✓ “To test this argument explicitly, we move outside of our preregistered hypotheses and look at the above logic.” |
| E_T2_GRADE_FreqVsInfreq | T2 | T1 vs C | O_GRADE | Frequent AI user vs Infrequent AI user |  | interaction |  | Table S2, Table S20 | In Assessment task, Treatment group versus Control group on Answer quality, for Frequent AI user vs Infrequent AI user. | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| E_T2_GRADE_Female | T2 | T1 vs C | O_GRADE | Female |  | ai_vs_no_ai |  | Figure 7 | In Assessment task, Treatment group versus Control group on Answer quality, for Female. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_Male | T2 | T1 vs C | O_GRADE | Male |  | ai_vs_no_ai |  | Figure 7 | In Assessment task, Treatment group versus Control group on Answer quality, for Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_FemaleVsMale | T2 | T1 vs C | O_GRADE | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21, Table S14 | In Assessment task, Treatment group versus Control group on Answer quality, for Female vs Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_Under40 | T2 | T1 vs C | O_GRADE | Under 40 |  | ai_vs_no_ai |  | Figure 7 | In Assessment task, Treatment group versus Control group on Answer quality, for Under 40. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_40Plus | T2 | T1 vs C | O_GRADE | 40+ |  | ai_vs_no_ai |  | Figure 7 | In Assessment task, Treatment group versus Control group on Answer quality, for 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_Under40Vs40Plus | T2 | T1 vs C | O_GRADE | Under 40 vs 40+ |  | interaction |  | Table S4, Table S14 | In Assessment task, Treatment group versus Control group on Answer quality, for Under 40 vs 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_Degree | T2 | T1 vs C | O_GRADE | Degree |  | ai_vs_no_ai |  | Figure 7 | In Assessment task, Treatment group versus Control group on Answer quality, for Degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_NoDegree | T2 | T1 vs C | O_GRADE | No degree |  | ai_vs_no_ai |  | Figure 7 | In Assessment task, Treatment group versus Control group on Answer quality, for No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_DegreeVsNoDegree | T2 | T1 vs C | O_GRADE | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21, Table S14 | In Assessment task, Treatment group versus Control group on Answer quality, for Degree vs No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_Professional | T2 | T1 vs C | O_GRADE | Professional |  | ai_vs_no_ai |  | Figure 7 | In Assessment task, Treatment group versus Control group on Answer quality, for Professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_NonProfessional | T2 | T1 vs C | O_GRADE | Non-professional |  | ai_vs_no_ai |  | Figure 7 | In Assessment task, Treatment group versus Control group on Answer quality, for Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_ProfVsNonProf | T2 | T1 vs C | O_GRADE | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21, Table S14 | In Assessment task, Treatment group versus Control group on Answer quality, for Professional vs Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_GRADE_Under50Vs50Plus | T2 | T1 vs C | O_GRADE | Under 50 vs 50+ |  | interaction |  | Table S25, Table S20, Table S21 | In Assessment task, Treatment group versus Control group on Answer quality, for Under 50 vs 50+. | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less” |
| E_T2_GRADE_Complier | T2 | T1 vs C | O_GRADE | Complier |  | ai_vs_no_ai |  | Table S19, Figure S7 | In Assessment task, Treatment group versus Control group on Answer quality, for Complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T2_GRADE_NonComplier | T2 | T1 vs C | O_GRADE | Non-complier |  | ai_vs_no_ai |  | Figure S7 | In Assessment task, Treatment group versus Control group on Answer quality, for Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T2_GRADE_ComplierVsNonComplier | T2 | T1 vs C | O_GRADE | Complier vs Non-complier |  | interaction |  | Table S19 | In Assessment task, Treatment group versus Control group on Answer quality, for Complier vs Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T2_GRADE_Mobile | T2 | T1 vs C | O_GRADE | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Assessment task, Treatment group versus Control group on Answer quality, for Mobile device. | p. 10 ✓ “we find virtually identical treatment effects when we restrict the sample to mobile phone users only” |
| E_T2_GRADE_OtherDevice | T2 | T1 vs C | O_GRADE | Other device |  | ai_vs_no_ai |  | Table S12 | In Assessment task, Treatment group versus Control group on Answer quality, for Other device. | p. 10 ✓ “we find virtually identical treatment effects when we restrict the sample to mobile phone users only” |
| E_T2_GRADE_InterCoder | T2 | T1 vs C | O_GRADE | inter-coder subsample |  | ai_vs_no_ai |  | Table S10 | In Assessment task, Treatment group versus Control group on Answer quality, for inter-coder subsample. | p. 11 ✓ “there was no systematic ChatGPT-human difference in the score difference between the treatment and control group (see Table S10).” |
| E_T2_CV_Full | T2 | T1 vs C | O_CV | Full sample |  | ai_vs_no_ai |  | Table 2 | In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Full sample. | p. 13 ✓ “To test this hypothesis, in Table 2 we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| E_T2_CV_Professionals | T2 | T1 vs C | O_CV | Professionals |  | ai_vs_no_ai |  | Table S18 | In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Professionals. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T2_CV_Managers | T2 | T1 vs C | O_CV | Managers |  | ai_vs_no_ai |  | Table S18 | In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Managers. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T2_CV_ClericalService | T2 | T1 vs C | O_CV | Clerical & Service |  | ai_vs_no_ai |  | Table S18 | In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Clerical & Service. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T2_CV_Manual | T2 | T1 vs C | O_CV | Manual |  | ai_vs_no_ai |  | Table S18 | In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Manual. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T2_CV_Other | T2 | T1 vs C | O_CV | Other |  | ai_vs_no_ai |  | Table S18 | In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Other. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T2_USE_Full | T2 | T1 vs C | O_USE | Full sample |  | ai_vs_no_ai |  | Table S1, Table S12, Table S23, Table S24 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Full sample. | p. 19 ✓ “People generally report high compliance with the instructions: well over 90% in the control group state for each task that they did not use AI” |
| E_T2_USE_FreqVsInfreq | T2 | T1 vs C | O_USE | Frequent AI user vs Infrequent AI user |  | interaction |  | Table S2 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Frequent AI user vs Infrequent AI user. | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| E_T2_USE_FemaleVsMale | T2 | T1 vs C | O_USE | Female vs Male |  | interaction |  | Table S3 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Female vs Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_USE_Under40Vs40Plus | T2 | T1 vs C | O_USE | Under 40 vs 40+ |  | interaction |  | Table S4 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 40 vs 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_USE_DegreeVsNoDegree | T2 | T1 vs C | O_USE | Degree vs No degree |  | interaction |  | Table S5 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Degree vs No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_USE_ProfVsNonProf | T2 | T1 vs C | O_USE | Professional vs Non-professional |  | interaction |  | Table S6 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Professional vs Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T2_USE_Under50Vs50Plus | T2 | T1 vs C | O_USE | Under 50 vs 50+ |  | interaction |  | Table S25 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 50 vs 50+. | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less” |
| E_T2_USE_Mobile | T2 | T1 vs C | O_USE | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Mobile device. | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group” |
| E_T2_USE_OtherDevice | T2 | T1 vs C | O_USE | Other device |  | ai_vs_no_ai |  | Table S12 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Other device. | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group” |
| E_T2_USE_Age15_35 | T2 | T1 vs C | O_USE | 15 - 35 |  | ai_vs_no_ai |  | Table S16 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for 15 - 35. | p. 19 ✓ “For example, compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E_T2_USE_Age36_50 | T2 | T1 vs C | O_USE | 36 - 50 |  | ai_vs_no_ai |  | Table S16 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for 36 - 50. | p. 19 ✓ “For example, compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E_T2_USE_Age51Plus | T2 | T1 vs C | O_USE | 51+ |  | ai_vs_no_ai |  | Table S16 | In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for 51+. | p. 19 ✓ “For example, compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E_T2_TURNITIN_Full | T2 | T1 vs C | O_TURNITIN | Full sample |  | ai_vs_no_ai |  | Table S17 | In Assessment task, Treatment group versus Control group on Turnitin AI detection score, for Full sample. | p. 21 ✓ “As expected, the treatment group consistently received higher AI detection scores than the control group for all three tasks, as outlined in Table S17.” |
| E_T3_TIME_Full | T3 | T1 vs C | O_TIME | Full sample |  | ai_vs_no_ai |  | Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24, Figure 3 | In Comprehension task, Treatment group versus Control group on Time spent, for Full sample. | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant (p < 0.001) and sizeable for all three tasks.” |
| E_T3_TIME_Freq | T3 | T1 vs C | O_TIME | Frequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Comprehension task, Treatment group versus Control group on Time spent, for Frequent AI user. | p. 15 ✓ “Figure 4 shows that there are no significant differences between frequent and infrequent users in either treatment or control group when it comes to time spent on the tasks.” |
| E_T3_TIME_Infreq | T3 | T1 vs C | O_TIME | Infrequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Comprehension task, Treatment group versus Control group on Time spent, for Infrequent AI user. | p. 15 ✓ “Figure 4 shows that there are no significant differences between frequent and infrequent users in either treatment or control group when it comes to time spent on the tasks.” |
| E_T3_TIME_FreqVsInfreq | T3 | T1 vs C | O_TIME | Frequent AI user vs Infrequent AI user |  | interaction |  | Table S2, Table S20 | In Comprehension task, Treatment group versus Control group on Time spent, for Frequent AI user vs Infrequent AI user. | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| E_T3_TIME_Female | T3 | T1 vs C | O_TIME | Female |  | ai_vs_no_ai |  | Figure 6 | In Comprehension task, Treatment group versus Control group on Time spent, for Female. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_Male | T3 | T1 vs C | O_TIME | Male |  | ai_vs_no_ai |  | Figure 6 | In Comprehension task, Treatment group versus Control group on Time spent, for Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_FemaleVsMale | T3 | T1 vs C | O_TIME | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21 | In Comprehension task, Treatment group versus Control group on Time spent, for Female vs Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_Under40 | T3 | T1 vs C | O_TIME | Under 40 |  | ai_vs_no_ai |  | Figure 6 | In Comprehension task, Treatment group versus Control group on Time spent, for Under 40. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_40Plus | T3 | T1 vs C | O_TIME | 40+ |  | ai_vs_no_ai |  | Figure 6 | In Comprehension task, Treatment group versus Control group on Time spent, for 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_Under40Vs40Plus | T3 | T1 vs C | O_TIME | Under 40 vs 40+ |  | interaction |  | Table S4 | In Comprehension task, Treatment group versus Control group on Time spent, for Under 40 vs 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_Degree | T3 | T1 vs C | O_TIME | Degree |  | ai_vs_no_ai |  | Figure 6 | In Comprehension task, Treatment group versus Control group on Time spent, for Degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_NoDegree | T3 | T1 vs C | O_TIME | No degree |  | ai_vs_no_ai |  | Figure 6 | In Comprehension task, Treatment group versus Control group on Time spent, for No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_DegreeVsNoDegree | T3 | T1 vs C | O_TIME | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21 | In Comprehension task, Treatment group versus Control group on Time spent, for Degree vs No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_Professional | T3 | T1 vs C | O_TIME | Professional |  | ai_vs_no_ai |  | Figure 6 | In Comprehension task, Treatment group versus Control group on Time spent, for Professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_NonProfessional | T3 | T1 vs C | O_TIME | Non-professional |  | ai_vs_no_ai |  | Figure 6 | In Comprehension task, Treatment group versus Control group on Time spent, for Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_ProfVsNonProf | T3 | T1 vs C | O_TIME | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21 | In Comprehension task, Treatment group versus Control group on Time spent, for Professional vs Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_TIME_Under50Vs50Plus | T3 | T1 vs C | O_TIME | Under 50 vs 50+ |  | interaction |  | Table S25, Table S20, Table S21 | In Comprehension task, Treatment group versus Control group on Time spent, for Under 50 vs 50+. | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less” |
| E_T3_TIME_Complier | T3 | T1 vs C | O_TIME | Complier |  | ai_vs_no_ai |  | Table S19, Figure S7 | In Comprehension task, Treatment group versus Control group on Time spent, for Complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T3_TIME_NonComplier | T3 | T1 vs C | O_TIME | Non-complier |  | ai_vs_no_ai |  | Figure S7 | In Comprehension task, Treatment group versus Control group on Time spent, for Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T3_TIME_ComplierVsNonComplier | T3 | T1 vs C | O_TIME | Complier vs Non-complier |  | interaction |  | Table S19 | In Comprehension task, Treatment group versus Control group on Time spent, for Complier vs Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T3_TIME_Mobile | T3 | T1 vs C | O_TIME | Mobile device |  | ai_vs_no_ai |  |  | In Comprehension task, Treatment group versus Control group on Time spent, for Mobile device. | p. 10 ✓ “we find virtually identical treatment effects when we restrict the sample to mobile phone users only” |
| E_T3_GRADE_Full | T3 | T1 vs C | O_GRADE | Full sample |  | ai_vs_no_ai |  | Table S1, Table S11, Table S19, Table S21, Table S22, Table S23, Table S24, Figure 3, Figure S4 | In Comprehension task, Treatment group versus Control group on Answer quality, for Full sample. | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant (p < 0.001) and sizeable for all three tasks.” |
| E_T3_GRADE_Freq | T3 | T1 vs C | O_GRADE | Frequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Comprehension task, Treatment group versus Control group on Answer quality, for Frequent AI user. | p. 15 ✓ “To test this argument explicitly, we move outside of our preregistered hypotheses and look at the above logic.” |
| E_T3_GRADE_Infreq | T3 | T1 vs C | O_GRADE | Infrequent AI user |  | ai_vs_no_ai |  | Figure 4 | In Comprehension task, Treatment group versus Control group on Answer quality, for Infrequent AI user. | p. 15 ✓ “To test this argument explicitly, we move outside of our preregistered hypotheses and look at the above logic.” |
| E_T3_GRADE_FreqVsInfreq | T3 | T1 vs C | O_GRADE | Frequent AI user vs Infrequent AI user |  | interaction |  | Table S2, Table S20 | In Comprehension task, Treatment group versus Control group on Answer quality, for Frequent AI user vs Infrequent AI user. | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| E_T3_GRADE_Female | T3 | T1 vs C | O_GRADE | Female |  | ai_vs_no_ai |  | Figure 7 | In Comprehension task, Treatment group versus Control group on Answer quality, for Female. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_Male | T3 | T1 vs C | O_GRADE | Male |  | ai_vs_no_ai |  | Figure 7 | In Comprehension task, Treatment group versus Control group on Answer quality, for Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_FemaleVsMale | T3 | T1 vs C | O_GRADE | Female vs Male |  | interaction |  | Table S3, Table S20, Table S21, Table S15 | In Comprehension task, Treatment group versus Control group on Answer quality, for Female vs Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_Under40 | T3 | T1 vs C | O_GRADE | Under 40 |  | ai_vs_no_ai |  | Figure 7 | In Comprehension task, Treatment group versus Control group on Answer quality, for Under 40. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_40Plus | T3 | T1 vs C | O_GRADE | 40+ |  | ai_vs_no_ai |  | Figure 7 | In Comprehension task, Treatment group versus Control group on Answer quality, for 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_Under40Vs40Plus | T3 | T1 vs C | O_GRADE | Under 40 vs 40+ |  | interaction |  | Table S4, Table S15 | In Comprehension task, Treatment group versus Control group on Answer quality, for Under 40 vs 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_Degree | T3 | T1 vs C | O_GRADE | Degree |  | ai_vs_no_ai |  | Figure 7 | In Comprehension task, Treatment group versus Control group on Answer quality, for Degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_NoDegree | T3 | T1 vs C | O_GRADE | No degree |  | ai_vs_no_ai |  | Figure 7 | In Comprehension task, Treatment group versus Control group on Answer quality, for No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_DegreeVsNoDegree | T3 | T1 vs C | O_GRADE | Degree vs No degree |  | interaction |  | Table S5, Table S20, Table S21, Table S15 | In Comprehension task, Treatment group versus Control group on Answer quality, for Degree vs No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_Professional | T3 | T1 vs C | O_GRADE | Professional |  | ai_vs_no_ai |  | Figure 7 | In Comprehension task, Treatment group versus Control group on Answer quality, for Professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_NonProfessional | T3 | T1 vs C | O_GRADE | Non-professional |  | ai_vs_no_ai |  | Figure 7 | In Comprehension task, Treatment group versus Control group on Answer quality, for Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_ProfVsNonProf | T3 | T1 vs C | O_GRADE | Professional vs Non-professional |  | interaction |  | Table S6, Table S20, Table S21, Table S15 | In Comprehension task, Treatment group versus Control group on Answer quality, for Professional vs Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_GRADE_Under50Vs50Plus | T3 | T1 vs C | O_GRADE | Under 50 vs 50+ |  | interaction |  | Table S25, Table S20, Table S21 | In Comprehension task, Treatment group versus Control group on Answer quality, for Under 50 vs 50+. | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less” |
| E_T3_GRADE_Complier | T3 | T1 vs C | O_GRADE | Complier |  | ai_vs_no_ai |  | Table S19, Figure S7 | In Comprehension task, Treatment group versus Control group on Answer quality, for Complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T3_GRADE_NonComplier | T3 | T1 vs C | O_GRADE | Non-complier |  | ai_vs_no_ai |  | Figure S7 | In Comprehension task, Treatment group versus Control group on Answer quality, for Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T3_GRADE_ComplierVsNonComplier | T3 | T1 vs C | O_GRADE | Complier vs Non-complier |  | interaction |  | Table S19 | In Comprehension task, Treatment group versus Control group on Answer quality, for Complier vs Non-complier. | p. 19 ✓ “In Figure S7 we plot the predicted values of time spent and grade achieved by treatment and compliance status.” |
| E_T3_GRADE_Mobile | T3 | T1 vs C | O_GRADE | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Comprehension task, Treatment group versus Control group on Answer quality, for Mobile device. | p. 10 ✓ “we find virtually identical treatment effects when we restrict the sample to mobile phone users only” |
| E_T3_GRADE_OtherDevice | T3 | T1 vs C | O_GRADE | Other device |  | ai_vs_no_ai |  | Table S12 | In Comprehension task, Treatment group versus Control group on Answer quality, for Other device. | p. 10 ✓ “we find virtually identical treatment effects when we restrict the sample to mobile phone users only” |
| E_T3_GRADE_InterCoder | T3 | T1 vs C | O_GRADE | inter-coder subsample |  | ai_vs_no_ai |  | Table S10 | In Comprehension task, Treatment group versus Control group on Answer quality, for inter-coder subsample. | p. 11 ✓ “there was no systematic ChatGPT-human difference in the score difference between the treatment and control group (see Table S10).” |
| E_T3_CV_Full | T3 | T1 vs C | O_CV | Full sample |  | ai_vs_no_ai |  | Table 2 | In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Full sample. | p. 13 ✓ “To test this hypothesis, in Table 2 we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| E_T3_CV_Professionals | T3 | T1 vs C | O_CV | Professionals |  | ai_vs_no_ai |  | Table S18 | In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Professionals. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T3_CV_Managers | T3 | T1 vs C | O_CV | Managers |  | ai_vs_no_ai |  | Table S18 | In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Managers. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T3_CV_ClericalService | T3 | T1 vs C | O_CV | Clerical & Service |  | ai_vs_no_ai |  | Table S18 | In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Clerical & Service. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T3_CV_Manual | T3 | T1 vs C | O_CV | Manual |  | ai_vs_no_ai |  | Table S18 | In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Manual. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T3_CV_Other | T3 | T1 vs C | O_CV | Other |  | ai_vs_no_ai |  | Table S18 | In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Other. | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E_T3_USE_Full | T3 | T1 vs C | O_USE | Full sample |  | ai_vs_no_ai |  | Table S1, Table S12, Table S23, Table S24 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Full sample. | p. 19 ✓ “People generally report high compliance with the instructions: well over 90% in the control group state for each task that they did not use AI” |
| E_T3_USE_FreqVsInfreq | T3 | T1 vs C | O_USE | Frequent AI user vs Infrequent AI user |  | interaction |  | Table S2 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Frequent AI user vs Infrequent AI user. | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently” |
| E_T3_USE_FemaleVsMale | T3 | T1 vs C | O_USE | Female vs Male |  | interaction |  | Table S3 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Female vs Male. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_USE_Under40Vs40Plus | T3 | T1 vs C | O_USE | Under 40 vs 40+ |  | interaction |  | Table S4 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 40 vs 40+. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_USE_DegreeVsNoDegree | T3 | T1 vs C | O_USE | Degree vs No degree |  | interaction |  | Table S5 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Degree vs No degree. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_USE_ProfVsNonProf | T3 | T1 vs C | O_USE | Professional vs Non-professional |  | interaction |  | Table S6 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Professional vs Non-professional. | p. 19 ✓ “To examine H3, which hypothesizes heterogeneous effects by demographic groups, we include interactions of AI use” |
| E_T3_USE_Under50Vs50Plus | T3 | T1 vs C | O_USE | Under 50 vs 50+ |  | interaction |  | Table S25 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 50 vs 50+. | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less” |
| E_T3_USE_Mobile | T3 | T1 vs C | O_USE | Mobile device |  | ai_vs_no_ai |  | Table S12 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Mobile device. | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group” |
| E_T3_USE_OtherDevice | T3 | T1 vs C | O_USE | Other device |  | ai_vs_no_ai |  | Table S12 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Other device. | p. 10 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group” |
| E_T3_USE_Age15_35 | T3 | T1 vs C | O_USE | 15 - 35 |  | ai_vs_no_ai |  | Table S16 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for 15 - 35. | p. 19 ✓ “For example, compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E_T3_USE_Age36_50 | T3 | T1 vs C | O_USE | 36 - 50 |  | ai_vs_no_ai |  | Table S16 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for 36 - 50. | p. 19 ✓ “For example, compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E_T3_USE_Age51Plus | T3 | T1 vs C | O_USE | 51+ |  | ai_vs_no_ai |  | Table S16 | In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for 51+. | p. 19 ✓ “For example, compliance in the control group increases with age, while it decreases with age in the treatment group (see Table S16).” |
| E_T3_TURNITIN_Full | T3 | T1 vs C | O_TURNITIN | Full sample |  | ai_vs_no_ai |  | Table S17 | In Comprehension task, Treatment group versus Control group on Turnitin AI detection score, for Full sample. | p. 21 ✓ “As expected, the treatment group consistently received higher AI detection scores than the control group for all three tasks, as outlined in Table S17.” |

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

### Table S2 (p. 34) — Model results for Figure 4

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

### Table S3 (p. 35) — Model results for Figure 6/7 - Panel A: Sex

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

### Table S4 (p. 36) — Model results for Figure 6/7 - Panel B: Age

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

### Table S5 (p. 37) — Model results for Figure 6/7 - Panel C: Education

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

### Table S6 (p. 38) — Model results for Figure 6/7 - Panel D: Occupation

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

| Task | GPT-4 & R1 O | GPT-4 & R1 T | GPT-4 & R1 C | GPT-4 & R2 O | GPT-4 & R2 T | GPT-4 & R2 C | R1 & R2 O | R1 & R2 T | R1 & R2 C |
|---|---|---|---|---|---|---|---|---|---|
| Email | 0.702 | 0.764 | 0.545 | 0.662 | 0.750 | 0.488 | 0.851 | 0.817 | 0.837 |
| Email (F) | (5.72) | (7.47) | (3.39) | (4.92) | (6.69) | (2.91) | (12.4) | (9.93) | (11.2) |
| Assessment | 0.720 | 0.670 | 0.784 | 0.770 | 0.741 | 0.788 | 0.905 | 0.893 | 0.924 |
| Assessment (F) | (6.15) | (5.07) | (8.25) | (7.69) | (6.72) | (8.42) | (20.1) | (17.6) | (25.2) |
| Comprehension | 0.940 | 0.958 | 0.883 | 0.888 | 0.835 | 0.878 | 0.874 | 0.846 | 0.849 |
| Comprehension (F) | (32.3) | (46.2) | (16.1) | (16.9) | (11.1) | (15.4) | (14.9) | (12.0) | (12.3) |

*Notes:* Note: Intra-class correlations (F-statistics in parentheses) calculated based on a random sample of 100 responses that were also graded by two of the authors (R1 & R2).O: overall sample (N= 100); T: treatment group (N= 51); C: control group (N= 49).

### Table S10 (p. 40) — Comparison of means in the inter-coder subsample

Cells found on the page: 51/51 (table_cells).

| Grader | Email C | Email T | Email ∆ | Assessment C | Assessment T | Assessment ∆ | Comprehension C | Comprehension T | Comprehension ∆ |
|---|---|---|---|---|---|---|---|---|---|
| GPT-4 | 3.3 | 4.1 | 0.8 | 2.4 | 2.9 | 0.5 | 2.1 | 3.5 | 1.4 |
| GPT-4 (SD) | (1.3) | (1.3) | (1.0) | (1.3) | (1.1) | (1.4) |  |  |  |
| R1 | 3.1 | 4.0 | 0.9 | 2.8 | 3.1 | 0.3 | 2.4 | 3.5 | 1.1 |
| R1 (SD) | (1.0) | (1.2) | (1.2) | (1.4) | (1.2) | (1.5) |  |  |  |
| R2 | 3.4 | 4.3 | 0.9 | 2.7 | 3.3 | 0.6 | 2.3 | 3.8 | 1.5 |
| R2 (SD) | (1.2) | (1.1) | (1.1) | (1.3) | (1.1) | (1.3) |  |  |  |

*Notes:* Note: Means (standard deviations in parentheses) calculated based on a random sample of 100 responses that were also graded by two of the authors (R1 & R2). C: control group (N= 49); T: treatment group (N = 51); ∆: mean difference between control and treatment group.

### Table S11 (p. 42) — Performance on the tasks by treatment

Cells found on the page: 18/18 (table_cells).

| Task | Variable | Control | Treatment |
|---|---|---|---|
| Email | Median score | 3 | 5 |
|  | Mean score (SD) | 3.1 (1.2) | 3.9 (1.4) |
|  | Median time | 263.2 | 182.4 |
| Assessment | Median score | 2 | 3 |
|  | Mean score (SD) | 2.4 (0.9) | 2.9 (1.2) |
|  | Median time | 287.3 | 132.4 |
| Comprehension | Median score | 1.7 | 3.7 |
|  | Mean score (SD) | 2.0 (1.0) | 3.4 (1.6) |
|  | Median time | 272.3 | 212.6 |

### Table S12 (p. 42) — Compliance by treatment group and device type

Cells found on the page: 36/36 (table_cells).

| Task | Control group Mobile device | Control group Other device | Treatment group Mobile device | Treatment group Other device |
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

| Task Age | Control group Complier | Control group Non-complier | Treatment group Complier | Treatment group Non-complier |
|---|---|---|---|---|
| Email |  |  |  |  |
| 15 - 35 | 186 (88%) | 26 (12%) | 159 (84%) | 31 (16%) |
| 36 - 50 | 219 (95%) | 12 (5%) | 163 (75%) | 53 (25%) |
| 51+ | 91 (97%) | 3 (3%) | 52 (53%) | 46 (47%) |
| Assessment |  |  |  |  |
| 15 - 35 | 194 (92%) | 18 (8%) | 153 (81%) | 37 (19%) |
| 36 - 50 | 221 (96%) | 10 (4%) | 154 (71%) | 62 (29%) |
| 51+ | 92 (98%) | 2 (2%) | 58 (59%) | 40 (41%) |
| Comprehension |  |  |  |  |
| 15 - 35 | 194 (92%) | 18 (8%) | 153 (81%) | 37 (19%) |
| 36 - 50 | 220 (95%) | 11 (5%) | 144 (67%) | 72 (33%) |
| 51+ | 93 (99%) | 1 (1%) | 49 (50%) | 49 (50%) |

*Notes:* Note: Cross-classification of age by treatment group and compliance status. Compliance increases with age in the control group and decreases with age in the treatment group.

### Table S17 (p. 53) — Comparison of Turnitin AI detection scores by treatment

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

### Figure 1 (p. 5) — Stylized within-task skill-based effects

The figure shows four different scenarios linking baseline skills and AI use to performance in a given task.

### Figure 2 (p. 5) — Simulated within- and between-task dynamics

This figure illustrates how the within-task effects of AI use that have been found in previous studies (upward compression) are compatible with different between-task dynamics (dispersion and equalization).

| label | value |
|---|---|
| Productivity | 0 |
| Productivity | 25 |
| Productivity | 50 |
| Productivity | 75 |
| Productivity | 100 |

Numbers found on the page: 5/5.

### Figure 3 (p. 14) — LATE of AI use in different tasks

The figure shows the local average treatment effects estimated using a 2SLS approach, with 90% and 95% confidence intervals. N = 1,041. Full model output in Table S1.

| label | value |
|---|---|
| Seconds | -200 |
| Seconds | -100 |
| Seconds | 0 |
| Points (1 - 5 scale) | 0.0 |
| Points (1 - 5 scale) | 0.5 |
| Points (1 - 5 scale) | 1.0 |
| Points (1 - 5 scale) | 1.5 |
| Points (1 - 5 scale) | 2.0 |

Numbers found on the page: 8/8.

### Figure 4 (p. 17) — Frequent users benefit more in ambiguous tasks

The figure shows the LATE of using generative AI by frequency of generative AI use, estimated using a 2SLS approach, with 95% confidence intervals. N = 1,041. Full model output in Table S2.

| label | value |
|---|---|
| Seconds over baseline | -150 |
| Seconds over baseline | -100 |
| Seconds over baseline | -50 |
| Seconds over baseline | 0 |
| Seconds over baseline | -200 |
| Seconds over baseline | 50 |
| Points over baseline | 0 |
| Points over baseline | 1 |
| Points over baseline | -0.5 |
| Points over baseline | 0.0 |
| Points over baseline | 0.5 |
| Points over baseline | 1.0 |
| Points over baseline | 2 |

Numbers found on the page: 13/13.

### Figure 5 (p. 18) — The time-performance trade-off

This figure shows the relationship between time spent and performance on a task. The predicted values are obtained by fitting a third degree polynomial of time spent on performance.

| label | value |
|---|---|
| Predicted score | 1 |
| Predicted score | 2 |
| Predicted score | 3 |
| Predicted score | 4 |
| Predicted score | 5 |
| Time spent (seconds) | 0 |
| Time spent (seconds) | 250 |
| Time spent (seconds) | 500 |
| Time spent (seconds) | 750 |
| Frequency | 0 |
| Frequency | 25 |
| Frequency | 50 |
| Frequency | 75 |
| Frequency | 100 |
| Frequency | 150 |

Numbers found on the page: 15/15.

### Figure 6 (p. 22) — AI use reduces time for completion by similar amounts across socio-demographic groups

The figure shows the LATE of using generative AI on answer quality, by socio-demographic characteristics, with 95% confidence intervals. LATE estimated using a 2SLS approach. Full model output in Tables S3 - S6.

| label | value |
|---|---|
| Seconds over baseline | -300 |
| Seconds over baseline | -200 |
| Seconds over baseline | -150 |
| Seconds over baseline | -100 |
| Seconds over baseline | -50 |
| Seconds over baseline | 0 |
| Seconds over baseline | 50 |

Numbers found on the page: 7/7.

### Figure 7 (p. 23) — AI use improves answer quality by similar amounts across socio-demographic groups

The figure shows the LATE of using generative AI on answer quality, by socio-demographic characteristics, with 95% confidence intervals. LATE estimated using a 2SLS approach. Full model output in Tables S3 - S6.

| label | value |
|---|---|
| Points over baseline | 0.0 |
| Points over baseline | 0.25 |
| Points over baseline | 0.5 |
| Points over baseline | 0.50 |
| Points over baseline | 0.75 |
| Points over baseline | 1.0 |
| Points over baseline | 1.00 |
| Points over baseline | 1.5 |
| Points over baseline | 2 |
| Points over baseline | 0 |
| Points over baseline | 1 |

Numbers found on the page: 11/11.

### Figure S1 (p. 43) — Skill self-assessments

No note provided.

| label | value |
|---|---|
| Percentage | 0% |
| Percentage | 25% |
| Percentage | 50% |
| Percentage | 75% |

Numbers found on the page: 4/4.

### Figure S2 (p. 44) — English proficiency

No note provided.

| label | value |
|---|---|
| Percentage | 0% |
| Percentage | 25% |
| Percentage | 50% |
| Percentage | 75% |
| Percentage | 100% |

Numbers found on the page: 5/5.

### Figure S3 (p. 44) — Familiarity of respondents with the tasks

The figure shows whether respondents perform the task frequently (once a week or more often), sometimes, or never.

| label | value |
|---|---|
| Percentage | 0% |
| Percentage | 20% |
| Percentage | 40% |
| Percentage | 60% |

Numbers found on the page: 4/4.

### Figure S4 (p. 45) — Density plots of performance by treatment group

No note provided.

| label | value |
|---|---|
| Performance | 1 |
| Performance | 2 |
| Performance | 3 |
| Performance | 4 |
| Performance | 5 |
| Density | 0.0 |
| Density | 0.2 |
| Density | 0.4 |
| Density | 0.6 |
| Density | 0.8 |

Numbers found on the page: 10/10.

### Figure S5 (p. 47) — Power Analysis for Realistic Parameters Given Sample Characteristics

No note provided.

### Figure S6 (p. 47) — Power Analysis for Hypothetical Larger Sample

No note provided.

### Figure S7 (p. 52) — Predicted values by treatment and compliance status

The figure shows predicted values calculated from linear probability models interacting the treatment dummy with a complier dummy, with 90% and 95% confidence intervals (thick and thin lines). N = 1,041. Full model output in Table S19.

| label | value |
|---|---|
| Seconds | 100 |
| Seconds | 200 |
| Seconds | 300 |
| Points (1 - 5 scale) | 1 |
| Points (1 - 5 scale) | 2 |
| Points (1 - 5 scale) | 3 |
| Points (1 - 5 scale) | 4 |

Numbers found on the page: 7/7.

### Figure S8 (p. 54) — Usefulness of AI in relation to task complexity and ambiguity

Schematic depiction of the usefulness of AI in relation to task complexity and ambiguity. The potential for AI to improve performance increases as we move from simple and ambiguous tasks to complex and explicit ones. Approximate placement of our tasks in the coordinate system for illustrative purposes.

### Numbers stated in the text

- p. 2 ✓ “In the first study of this kind, we recruited a sample of 1,041 working-age UKresidentswithaChatGPTaccountandrandomlyallocatedthemtoatreatmentgroupthatisincentivized” — Sample size and study design
- p. 2 ✓ “We then asked them to perform three realistic text-based work tasks of increasing complexity and evaluated the quality of their answers and the time they took to answer.” — Number of tasks
- p. 8 ✓ “The gender gap in ChatGPT use, which amounts to 9 percentage points in the US study and 20 percentage points in the Danish study (Humlum and Vestergaard, 2024; Bick, Blandin and Deming, 2024).” — Gender gap in ChatGPT use
- p. 9 ✓ “For our pre-registered online experiment, we recruited 1,041 respondents who had ChatGPT accounts through the survey company YouGov.” — Sample size
- p. 9 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT and a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” — Group sizes
- p. 9 ✓ “Fieldwork for the survey took place from 19th – 28th July 2023, following a pre-test in early July 2023.” — Survey dates
- p. 9 ✓ “The median time to complete the survey was approximately 28 minutes.” — Survey duration
- p. 9 ✓ “In addition, we offered a performance-based reward equal to 50% of the participation reward to the top 10% of respondents in each group.” — Performance reward
- p. 11 ✓ “In the second task, respondents evaluated the persuasiveness of two texts of about 500 words, each presenting opposing views on the merits of a universal basic income.” — Length of texts in the second task
- p. 11 ✓ “In the final task we asked participants to answer three short questions about a complex text on the economic history of Ireland.” — Number of questions in the final task
- p. 12 ✓ “First, we evaluated their answers on a five-point scale using GPT-4 and a detailed grading scheme” — Grading scale
- p. 12 ✓ “To assess the reliability of this approach, two of the authors coded a random subset of 100 answers based on the same grading scheme.” — Number of answers coded by human coders
- p. 12 ✓ “Since some respondents spent a large amount of time on a single task, we top-coded the time measure for each task at 900 seconds to avoid obtaining results that are driven by a small number of respondents who likely became distracted.” — Top-coding threshold for time
- p. 13 ✓ “Predicted time savings range between 101 and 235 seconds (0.54 to 1.04 standard deviations (SD)), while performance increases amount to between 0.65 to 2.14 points (0.61 to 1.45 SD).” — Treatment effects on time and performance
- p. 13 ✓ “As Table S11 shows, respondents in the control group achieved the highest average scores in the email task (3.1), with successively lower grades in the assessment task (2.4) and the comprehension task (2.0), validating our assessment of task complexity.” — Average scores in the control group
- p. 13 ✓ “However, AI use increased the average score in the — arguably least complicated — email task by 1.26 points (0.92 SD), but boosted scores in the assessment task by only 0.65 points (0.61 SD).” — AI treatment effect on email and assessment tasks
- p. 13 ✓ “As expected, the return to AI use was greatest in the comprehension task with 2.14 points (1.45 SD).” — AI treatment effect on comprehension task
- p. 14 ✓ “Compared to the control group, within-task variation in grades in the treatment group is lower but only marginally statistically significantly different for the email task (p< 0.1), significantly higher for the assessment task (p< 0.001), and significantly lower for the comprehension task (p< 0.05).” — Significance of differences in within-task variation
- p. 16 ✓ “For instance, one field experiment with Kenyan entrepreneurs found that, compared to their pre-treatment performance, access to an AI-powered business mentor improved the revenue and profits of high-performing businesses by about 15%, while reducing those of low-performing businesses by about 8% (Otis et al., 2024).” — Effect of AI mentor on business performance
- p. 16 ✓ “In the assessment task, the LATE for frequent users is more than double that for infrequent users, reversing the difference observed in the control group.” — Treatment effect difference between frequent and infrequent users
- p. 16 ✓ “In the comprehension task, the treatment effect is 30 percent larger for frequent users, erasing the performance differential observed in the control group.” — Treatment effect difference between frequent and infrequent users
- p. 16 ✓ “0.459 points compared to 1.082 points in the assessment task and 2.000 points compared to 2.596 points in the comprehension task, see Table S2.” — LATE for frequent vs infrequent users
- p. 16 ✓ “In the assessment task, where AI use improved performance by only 0.61 SD, the time saved amounts to a full 1.04 SD.” — Standardized effects on assessment task
- p. 16 ✓ “Conversely, in the comprehension task, where answer quality improved by 1.45 SD, completion time was only 0.54 SD shorter.” — Standardized effects on comprehension task
- p. 18 ✓ “Respondents in the control group generally see positive, albeit decreasing, returns to time spent, whereas in the treatment group, spending more than approximately 5 minutes on a task is, if anything, associated with a lower score.” — Relationship between time spent and score
- p. 19 ✓ “Men, respondents under 40, degree holders, and managers and professionals are between 4 and 9 percentage points more likely to report using ChatGPT at least once per week.” — Difference in frequency of ChatGPT use
- p. 21 ✓ “The power analysis indicates that, at the conventional threshold of 80 percent power and a significance level of p < 0.05, we can detect small- to medium-sized interaction effects.” — Statistical power thresholds
- p. 39 ✓ “To ensure the feasibility of the study, YouGov asked 34,211 people between 14th April and 4th May 2023 whether they have a ChatGPT account.” — Initial pool size for the study
- p. 39 ✓ “The study sample is recruited from the 5,350 respondents who stated that they have an account (free or paid).” — Number of respondents with an account
- p. 39 ✓ “–Yes, and I have a paid account (n=865)” — Respondents with paid account
- p. 39 ✓ “–Yes, and I have a free account (n=4485)” — Respondents with free account
- p. 39 ✓ “–Yes, but I used someone else’s account (n=774)” — Respondents using someone else's account
- p. 39 ✓ “–No, I have never used ChatGPT (n=28087)” — Respondents who never used ChatGPT
- p. 42 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group and by up to 7 percentage points in the treatment group.” — Difference in AI uptake by device type
- p. 46 ✓ “We apply the conventional threshold of 80 percent power and a significance level of 0.05.” — Power and significance level
- p. 46 ✓ “While the probability of being assigned to the treatment group is always 0.5, the we run simulations for three different splits of the moderator variable: 50/50, 65/35, and 80/20.” — Parameters for simulation
- p. 46 ✓ “We perform 1000 simulations for each of the 216 combinations of parameters.” — Number of simulations
- p. 46 ✓ “Conventionally, a Cohen’s d of 0.2 is considered a small effect, while 0.5 and 0.8 are considered a medium and large effect, respectively.” — Cohen's d effect sizes
- p. 48 ✓ “The posterior probabilities of the hypothesis that there is no interaction with the treatment are above 0.9 in most cases, providing additional evidence that the null relationships we find are not merely due to a limited sample size.” — Posterior probabilities of null hypothesis
- p. 51 ✓ “well over 90% in the control group state for each task that they did not use AI, and between two thirds and three quarters of respondents in the treatment group report that they did (see Table S12).” — Compliance rates
- p. 51 ✓ “The low performance of the few non-compliers in the control group (between 30 and 41 individuals) is likely due to a number of inattentive respondents who exerted low effort on the tasks and selected random answers to the self-report question.” — Number of non-compliers in control group
- p. 52 ✓ “In accordance with the maximum word limit, we randomly selected 40 answers for the email task, 100 answers for the assessment task, and 35 answers for the comprehension task.” — Number of answers selected for Turnitin AI detection
- p. 52 ✓ “Scores range from 0-100 and estimate the percentage of the document that 24Turnitin is a commercial” — AI detection scores range
- p. 53 ✓ “In the control group, over 600 answers to the assessment task and 210 answers to the comprehension task, the algorithm found no evidence of AI use.” — Turnitin algorithm findings on control group answers

## c. The estimates mapped to the estimands

### E_T1_TIME_Full — In Email task, Treatment group versus Control group on Time spent, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_Full_S1 | main | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS LATE |  |  |  |  |  |  | 1041 | -134.010*** | -134.01 | regression_coefficient | seconds | 14.548 |  |  | *** |  |  | p. 34 ✓ “Used AI -134.010*** (14.548)” | p. 13 ✓ “Predicted time savings range between 101 and 235 seconds” |
| est_T1_TIME_Full_S19 | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Email Time (1), row Treatment | OLS ITT |  |  |  |  |  |  | 1041 | -89.212*** | -89.212 | regression_coefficient | seconds | 9.79 |  |  | *** |  |  | p. 68 ✓ “Treatment -89.212*** (9.790)” |  |

*Why est_T1_TIME_Full_S1 is the main estimate:* Main specification the text leads with

### E_T1_TIME_Freq — In Email task, Treatment group versus Control group on Time spent, for Frequent AI user.

*No estimate mapped.*

### E_T1_TIME_Infreq — In Email task, Treatment group versus Control group on Time spent, for Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_Infreq_S2 | main | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS LATE |  |  |  |  |  |  | 1041 | -139.413*** | -139.413 | regression_coefficient | seconds | 18.965 |  |  | *** |  |  | p. 34 ✓ “Used AI -139.413*** (18.965)” |  |

*Why est_T1_TIME_Infreq_S2 is the main estimate:* Main table for subgroup

### E_T1_TIME_FreqVsInfreq — In Email task, Treatment group versus Control group on Time spent, for Frequent AI user vs Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_FreqVsInfreq_S2 | main | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user | 2SLS LATE interaction |  |  |  |  |  |  | 1041 | 17.484 | 17.484 | interaction | seconds | 32.306 |  |  |  |  |  | p. 34 ✓ “Used AI × Frequent AI user 17.484 −19.931 −17.493” |  |

*Why est_T1_TIME_FreqVsInfreq_S2 is the main estimate:* Main table for subgroup

### E_T1_TIME_Female — In Email task, Treatment group versus Control group on Time spent, for Female.

*No estimate mapped.*

### E_T1_TIME_Male — In Email task, Treatment group versus Control group on Time spent, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_Male_S3 | main | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS LATE |  |  |  |  |  |  | 1041 | -141.754*** | -141.754 | regression_coefficient | seconds | 17.851 |  |  | *** |  |  | p. 35 ✓ “Used AI -141.754*** (17.851)” |  |

*Why est_T1_TIME_Male_S3 is the main estimate:* Main table for subgroup

### E_T1_TIME_FemaleVsMale — In Email task, Treatment group versus Control group on Time spent, for Female vs Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_FemaleVsMale_S3 | main | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female | 2SLS LATE interaction |  |  |  |  |  |  | 1041 | 23.157 | 23.157 | interaction | seconds | 30.79 |  |  |  |  |  | p. 35 ✓ “Used AI × Female 23.157 33.796” |  |

*Why est_T1_TIME_FemaleVsMale_S3 is the main estimate:* Main table for subgroup interaction

### E_T1_TIME_Under40 — In Email task, Treatment group versus Control group on Time spent, for Under 40.

*No estimate mapped.*

### E_T1_TIME_40Plus — In Email task, Treatment group versus Control group on Time spent, for 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_40Plus_S4 | main | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS LATE |  |  |  |  |  |  | 1041 | -153.773*** | -153.773 | regression_coefficient | seconds | 21.911 |  |  | *** |  |  | p. 36 ✓ “Used AI -153.773*** (21.911)” |  |

*Why est_T1_TIME_40Plus_S4 is the main estimate:* Main table for subgroup

### E_T1_TIME_Under40Vs40Plus — In Email task, Treatment group versus Control group on Time spent, for Under 40 vs 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_Under40Vs40Plus_S4 | main | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 | 2SLS LATE interaction |  |  |  |  |  |  | 1041 | 36.034 | 36.034 | interaction | seconds | 29.264 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 36.034 (29.264)” |  |

*Why est_T1_TIME_Under40Vs40Plus_S4 is the main estimate:* Main table for subgroup interaction

### E_T1_TIME_Degree — In Email task, Treatment group versus Control group on Time spent, for Degree.

*No estimate mapped.*

### E_T1_TIME_NoDegree — In Email task, Treatment group versus Control group on Time spent, for No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_NoDegree_S5 | main | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS LATE |  |  |  |  |  |  | 1027 | -124.111*** | -124.111 | regression_coefficient | seconds | 32.341 |  |  | *** |  |  | p. 37 ✓ “Used AI -124.111*** (32.341)” |  |

*Why est_T1_TIME_NoDegree_S5 is the main estimate:* Main table for subgroup

### E_T1_TIME_DegreeVsNoDegree — In Email task, Treatment group versus Control group on Time spent, for Degree vs No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_DegreeVsNoDegree_S5 | main | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree | 2SLS LATE interaction |  |  |  |  |  |  | 1027 | -11.028 | -11.028 | interaction | seconds | 36.303 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree -11.028 (36.303)” |  |

*Why est_T1_TIME_DegreeVsNoDegree_S5 is the main estimate:* Main table for subgroup interaction

### E_T1_TIME_Professional — In Email task, Treatment group versus Control group on Time spent, for Professional.

*No estimate mapped.*

### E_T1_TIME_NonProfessional — In Email task, Treatment group versus Control group on Time spent, for Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_NonProfessional_S6 | main | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS LATE |  |  |  |  |  |  | 1041 | -131.182*** | -131.182 | regression_coefficient | seconds | 26.415 |  |  | *** |  |  | p. 38 ✓ “Used AI -131.182*** (26.415)” |  |

*Why est_T1_TIME_NonProfessional_S6 is the main estimate:* Main table for subgroup

### E_T1_TIME_ProfVsNonProf — In Email task, Treatment group versus Control group on Time spent, for Professional vs Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_ProfVsNonProf_S6 | main | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional | 2SLS LATE interaction |  |  |  |  |  |  | 1041 | -4.803 | -4.803 | interaction | seconds | 31.667 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional −4.803 −43.670” |  |

*Why est_T1_TIME_ProfVsNonProf_S6 is the main estimate:* Main table for subgroup interaction

### E_T1_TIME_Under50Vs50Plus — In Email task, Treatment group versus Control group on Time spent, for Under 50 vs 50+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_Under50Vs50Plus_S25 | main | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 | 2SLS LATE interaction |  |  |  |  |  |  | 1041 | 115.879* | 115.879 | interaction | seconds | 45.201 |  |  | * |  |  | p. 73 ✓ “Used AI × Under 50 115.879 ∗ 84.392 33.710” |  |

*Why est_T1_TIME_Under50Vs50Plus_S25 is the main estimate:* Main table for alternative age split

### E_T1_TIME_Complier — In Email task, Treatment group versus Control group on Time spent, for Complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_Complier_S19 | main | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment | ITT excluding non-compliers |  |  |  |  |  |  | 870 | -116.245*** | -116.245 | regression_coefficient | seconds | 10.466 |  |  | *** |  |  | p. 68 ✓ “Treatment -116.245*** (10.466)” |  |

*Why est_T1_TIME_Complier_S19 is the main estimate:* Main table for per-protocol estimation

### E_T1_TIME_NonComplier — In Email task, Treatment group versus Control group on Time spent, for Non-complier.

*No estimate mapped.*

### E_T1_TIME_ComplierVsNonComplier — In Email task, Treatment group versus Control group on Time spent, for Complier vs Non-complier.

*No estimate mapped.*

### E_T1_TIME_Mobile — In Email task, Treatment group versus Control group on Time spent, for Mobile device.

*No estimate mapped.*

### E_T1_GRADE_Full — In Email task, Treatment group versus Control group on Answer quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_Full_S1 | main | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI | 2SLS LATE |  |  |  |  |  |  | 1041 | 1.262*** | 1.262 | regression_coefficient | points | 0.122 |  |  | *** |  |  | p. 34 ✓ “Used AI 1.262*** (0.122)” | p. 13 ✓ “email task by 1.26 points” |
| est_T1_GRADE_Full_S11 | robustness | Table S11, col Control / Treatment, row Mean score (SD) | Descriptive means |  | 3.1 | 1.2 |  | 3.9 | 1.4 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) 3.1 (1.2) 3.9 (1.4)” | p. 13 ✓ “respondents in the control group achieved the highest average scores in the email task (3.1)” |

*Why est_T1_GRADE_Full_S1 is the main estimate:* Main specification the text leads with

### E_T1_GRADE_Freq — In Email task, Treatment group versus Control group on Answer quality, for Frequent AI user.

*No estimate mapped.*

### E_T1_GRADE_Infreq — In Email task, Treatment group versus Control group on Answer quality, for Infrequent AI user.

*No estimate mapped.*

### E_T1_GRADE_FreqVsInfreq — In Email task, Treatment group versus Control group on Answer quality, for Frequent AI user vs Infrequent AI user.

*No estimate mapped.*

### E_T1_GRADE_Female — In Email task, Treatment group versus Control group on Answer quality, for Female.

*No estimate mapped.*

### E_T1_GRADE_Male — In Email task, Treatment group versus Control group on Answer quality, for Male.

*No estimate mapped.*

### E_T1_GRADE_FemaleVsMale — In Email task, Treatment group versus Control group on Answer quality, for Female vs Male.

*No estimate mapped.*

### E_T1_GRADE_Under40 — In Email task, Treatment group versus Control group on Answer quality, for Under 40.

*No estimate mapped.*

### E_T1_GRADE_40Plus — In Email task, Treatment group versus Control group on Answer quality, for 40+.

*No estimate mapped.*

### E_T1_GRADE_Under40Vs40Plus — In Email task, Treatment group versus Control group on Answer quality, for Under 40 vs 40+.

*No estimate mapped.*

### E_T1_GRADE_Degree — In Email task, Treatment group versus Control group on Answer quality, for Degree.

*No estimate mapped.*

### E_T1_GRADE_NoDegree — In Email task, Treatment group versus Control group on Answer quality, for No degree.

*No estimate mapped.*

### E_T1_GRADE_DegreeVsNoDegree — In Email task, Treatment group versus Control group on Answer quality, for Degree vs No degree.

*No estimate mapped.*

### E_T1_GRADE_Professional — In Email task, Treatment group versus Control group on Answer quality, for Professional.

*No estimate mapped.*

### E_T1_GRADE_NonProfessional — In Email task, Treatment group versus Control group on Answer quality, for Non-professional.

*No estimate mapped.*

### E_T1_GRADE_ProfVsNonProf — In Email task, Treatment group versus Control group on Answer quality, for Professional vs Non-professional.

*No estimate mapped.*

### E_T1_GRADE_Under50Vs50Plus — In Email task, Treatment group versus Control group on Answer quality, for Under 50 vs 50+.

*No estimate mapped.*

### E_T1_GRADE_Complier — In Email task, Treatment group versus Control group on Answer quality, for Complier.

*No estimate mapped.*

### E_T1_GRADE_NonComplier — In Email task, Treatment group versus Control group on Answer quality, for Non-complier.

*No estimate mapped.*

### E_T1_GRADE_ComplierVsNonComplier — In Email task, Treatment group versus Control group on Answer quality, for Complier vs Non-complier.

*No estimate mapped.*

### E_T1_GRADE_Mobile — In Email task, Treatment group versus Control group on Answer quality, for Mobile device.

*No estimate mapped.*

### E_T1_GRADE_OtherDevice — In Email task, Treatment group versus Control group on Answer quality, for Other device.

*No estimate mapped.*

### E_T1_GRADE_InterCoder — In Email task, Treatment group versus Control group on Answer quality, for inter-coder subsample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_InterCoder_S10 | main | Table S10, col Email ∆, row GPT-4 | Difference in means in random subsample | 49 | 3.3 | 1.3 | 51 | 4.1 | 1.3 | 100 | 0.8 | 0.8 | mean_difference | points |  |  |  |  |  |  | p. 40 ✓ “GPT-4 3.3 4.1 0.8” |  |

*Why est_T1_GRADE_InterCoder_S10 is the main estimate:* Main table for inter-coder agreement

### E_T1_CV_Full — In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_CV_Full_T2 | main | Table 2, col CV Treated / CV Control, row Email | Coefficient of variation ratio test |  | 38.344 |  |  | 36.227 |  |  |  |  |  |  |  |  | 0.098 |  | 1.120 |  | p. 15 ✓ “Email 36.227 38.344 1.120 0.098” | p. 14 ✓ “within-task variation in grades in the treatment group is lower but only marginally statistically significantly different for the email task (p< 0.1)” |

*Why est_T1_CV_Full_T2 is the main estimate:* Main table for CV

### E_T1_CV_Professionals — In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Professionals.

*No estimate mapped.*

### E_T1_CV_Managers — In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Managers.

*No estimate mapped.*

### E_T1_CV_ClericalService — In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Clerical & Service.

*No estimate mapped.*

### E_T1_CV_Manual — In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Manual.

*No estimate mapped.*

### E_T1_CV_Other — In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Other.

*No estimate mapped.*

### E_T1_USE_Full — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_USE_Full_S1 | main | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment | First stage OLS |  |  |  |  |  |  | 1041 | 0.666*** | 0.666 | regression_coefficient | percentage points | 0.022 |  |  | *** |  |  | p. 34 ✓ “Treatment 0.666*** (0.022)” |  |

*Why est_T1_USE_Full_S1 is the main estimate:* Main specification for first stage

### E_T1_USE_FreqVsInfreq — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Frequent AI user vs Infrequent AI user.

*No estimate mapped.*

### E_T1_USE_FemaleVsMale — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Female vs Male.

*No estimate mapped.*

### E_T1_USE_Under40Vs40Plus — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 40 vs 40+.

*No estimate mapped.*

### E_T1_USE_DegreeVsNoDegree — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Degree vs No degree.

*No estimate mapped.*

### E_T1_USE_ProfVsNonProf — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Professional vs Non-professional.

*No estimate mapped.*

### E_T1_USE_Under50Vs50Plus — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 50 vs 50+.

*No estimate mapped.*

### E_T1_USE_Mobile — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Mobile device.

*No estimate mapped.*

### E_T1_USE_OtherDevice — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Other device.

*No estimate mapped.*

### E_T1_USE_Age15_35 — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for 15 - 35.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_USE_Age15_35_S16 | main | Table S16, col Control / Treatment Non-complier / Complier, row 15 - 35 | Descriptive compliance proportions |  | 12 |  |  | 84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “15 - 35 186 (88%) 26 (12%) 159 (84%) 31 (16%)” |  |

*Why est_T1_USE_Age15_35_S16 is the main estimate:* Main table for compliance by age

### E_T1_USE_Age36_50 — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for 36 - 50.

*No estimate mapped.*

### E_T1_USE_Age51Plus — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for 51+.

*No estimate mapped.*

### E_T1_TURNITIN_Full — In Email task, Treatment group versus Control group on Turnitin AI detection score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TURNITIN_Full_S17 | main | Table S17, col Email Treat. / Control, row Mean | Descriptive means |  | 86.7 |  |  | 97.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Mean 97.8 86.7” |  |

*Why est_T1_TURNITIN_Full_S17 is the main estimate:* Main table for AI detection

### E_T2_TIME_Full — In Assessment task, Treatment group versus Control group on Time spent, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_TIME_Full_S1 | main | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI | 2SLS LATE |  |  |  |  |  |  | 1041 | -234.902*** | -234.902 | regression_coefficient | seconds | 18.99 |  |  | *** |  |  | p. 34 ✓ “Used AI -234.902*** (18.990)” | p. 13 ✓ “Predicted time savings range between 101 and 235 seconds” |

*Why est_T2_TIME_Full_S1 is the main estimate:* Main specification the text leads with

### E_T2_TIME_Freq — In Assessment task, Treatment group versus Control group on Time spent, for Frequent AI user.

*No estimate mapped.*

### E_T2_TIME_Infreq — In Assessment task, Treatment group versus Control group on Time spent, for Infrequent AI user.

*No estimate mapped.*

### E_T2_TIME_FreqVsInfreq — In Assessment task, Treatment group versus Control group on Time spent, for Frequent AI user vs Infrequent AI user.

*No estimate mapped.*

### E_T2_TIME_Female — In Assessment task, Treatment group versus Control group on Time spent, for Female.

*No estimate mapped.*

### E_T2_TIME_Male — In Assessment task, Treatment group versus Control group on Time spent, for Male.

*No estimate mapped.*

### E_T2_TIME_FemaleVsMale — In Assessment task, Treatment group versus Control group on Time spent, for Female vs Male.

*No estimate mapped.*

### E_T2_TIME_Under40 — In Assessment task, Treatment group versus Control group on Time spent, for Under 40.

*No estimate mapped.*

### E_T2_TIME_40Plus — In Assessment task, Treatment group versus Control group on Time spent, for 40+.

*No estimate mapped.*

### E_T2_TIME_Under40Vs40Plus — In Assessment task, Treatment group versus Control group on Time spent, for Under 40 vs 40+.

*No estimate mapped.*

### E_T2_TIME_Degree — In Assessment task, Treatment group versus Control group on Time spent, for Degree.

*No estimate mapped.*

### E_T2_TIME_NoDegree — In Assessment task, Treatment group versus Control group on Time spent, for No degree.

*No estimate mapped.*

### E_T2_TIME_DegreeVsNoDegree — In Assessment task, Treatment group versus Control group on Time spent, for Degree vs No degree.

*No estimate mapped.*

### E_T2_TIME_Professional — In Assessment task, Treatment group versus Control group on Time spent, for Professional.

*No estimate mapped.*

### E_T2_TIME_NonProfessional — In Assessment task, Treatment group versus Control group on Time spent, for Non-professional.

*No estimate mapped.*

### E_T2_TIME_ProfVsNonProf — In Assessment task, Treatment group versus Control group on Time spent, for Professional vs Non-professional.

*No estimate mapped.*

### E_T2_TIME_Under50Vs50Plus — In Assessment task, Treatment group versus Control group on Time spent, for Under 50 vs 50+.

*No estimate mapped.*

### E_T2_TIME_Complier — In Assessment task, Treatment group versus Control group on Time spent, for Complier.

*No estimate mapped.*

### E_T2_TIME_NonComplier — In Assessment task, Treatment group versus Control group on Time spent, for Non-complier.

*No estimate mapped.*

### E_T2_TIME_ComplierVsNonComplier — In Assessment task, Treatment group versus Control group on Time spent, for Complier vs Non-complier.

*No estimate mapped.*

### E_T2_TIME_Mobile — In Assessment task, Treatment group versus Control group on Time spent, for Mobile device.

*No estimate mapped.*

### E_T2_GRADE_Full — In Assessment task, Treatment group versus Control group on Answer quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_GRADE_Full_S1 | main | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI | 2SLS LATE |  |  |  |  |  |  | 1041 | 0.645*** | 0.645 | regression_coefficient | points | 0.095 |  |  | *** |  |  | p. 34 ✓ “Used AI 0.645*** (0.095)” | p. 13 ✓ “assessment task by only 0.65 points” |

*Why est_T2_GRADE_Full_S1 is the main estimate:* Main specification the text leads with

### E_T2_GRADE_Freq — In Assessment task, Treatment group versus Control group on Answer quality, for Frequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_GRADE_Freq_text | main | text | LATE for frequent users |  |  |  |  |  |  |  | 1.082 | 1.082 | regression_coefficient | points |  |  |  |  |  |  | p. 16 ✓ “0.459 points compared to 1.082 points in the assessment task” |  |

*Why est_T2_GRADE_Freq_text is the main estimate:* Stated in text derived from Table S2

### E_T2_GRADE_Infreq — In Assessment task, Treatment group versus Control group on Answer quality, for Infrequent AI user.

*No estimate mapped.*

### E_T2_GRADE_FreqVsInfreq — In Assessment task, Treatment group versus Control group on Answer quality, for Frequent AI user vs Infrequent AI user.

*No estimate mapped.*

### E_T2_GRADE_Female — In Assessment task, Treatment group versus Control group on Answer quality, for Female.

*No estimate mapped.*

### E_T2_GRADE_Male — In Assessment task, Treatment group versus Control group on Answer quality, for Male.

*No estimate mapped.*

### E_T2_GRADE_FemaleVsMale — In Assessment task, Treatment group versus Control group on Answer quality, for Female vs Male.

*No estimate mapped.*

### E_T2_GRADE_Under40 — In Assessment task, Treatment group versus Control group on Answer quality, for Under 40.

*No estimate mapped.*

### E_T2_GRADE_40Plus — In Assessment task, Treatment group versus Control group on Answer quality, for 40+.

*No estimate mapped.*

### E_T2_GRADE_Under40Vs40Plus — In Assessment task, Treatment group versus Control group on Answer quality, for Under 40 vs 40+.

*No estimate mapped.*

### E_T2_GRADE_Degree — In Assessment task, Treatment group versus Control group on Answer quality, for Degree.

*No estimate mapped.*

### E_T2_GRADE_NoDegree — In Assessment task, Treatment group versus Control group on Answer quality, for No degree.

*No estimate mapped.*

### E_T2_GRADE_DegreeVsNoDegree — In Assessment task, Treatment group versus Control group on Answer quality, for Degree vs No degree.

*No estimate mapped.*

### E_T2_GRADE_Professional — In Assessment task, Treatment group versus Control group on Answer quality, for Professional.

*No estimate mapped.*

### E_T2_GRADE_NonProfessional — In Assessment task, Treatment group versus Control group on Answer quality, for Non-professional.

*No estimate mapped.*

### E_T2_GRADE_ProfVsNonProf — In Assessment task, Treatment group versus Control group on Answer quality, for Professional vs Non-professional.

*No estimate mapped.*

### E_T2_GRADE_Under50Vs50Plus — In Assessment task, Treatment group versus Control group on Answer quality, for Under 50 vs 50+.

*No estimate mapped.*

### E_T2_GRADE_Complier — In Assessment task, Treatment group versus Control group on Answer quality, for Complier.

*No estimate mapped.*

### E_T2_GRADE_NonComplier — In Assessment task, Treatment group versus Control group on Answer quality, for Non-complier.

*No estimate mapped.*

### E_T2_GRADE_ComplierVsNonComplier — In Assessment task, Treatment group versus Control group on Answer quality, for Complier vs Non-complier.

*No estimate mapped.*

### E_T2_GRADE_Mobile — In Assessment task, Treatment group versus Control group on Answer quality, for Mobile device.

*No estimate mapped.*

### E_T2_GRADE_OtherDevice — In Assessment task, Treatment group versus Control group on Answer quality, for Other device.

*No estimate mapped.*

### E_T2_GRADE_InterCoder — In Assessment task, Treatment group versus Control group on Answer quality, for inter-coder subsample.

*No estimate mapped.*

### E_T2_CV_Full — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Full sample.

*No estimate mapped.*

### E_T2_CV_Professionals — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Professionals.

*No estimate mapped.*

### E_T2_CV_Managers — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Managers.

*No estimate mapped.*

### E_T2_CV_ClericalService — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Clerical & Service.

*No estimate mapped.*

### E_T2_CV_Manual — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Manual.

*No estimate mapped.*

### E_T2_CV_Other — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Other.

*No estimate mapped.*

### E_T2_USE_Full — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Full sample.

*No estimate mapped.*

### E_T2_USE_FreqVsInfreq — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Frequent AI user vs Infrequent AI user.

*No estimate mapped.*

### E_T2_USE_FemaleVsMale — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Female vs Male.

*No estimate mapped.*

### E_T2_USE_Under40Vs40Plus — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 40 vs 40+.

*No estimate mapped.*

### E_T2_USE_DegreeVsNoDegree — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Degree vs No degree.

*No estimate mapped.*

### E_T2_USE_ProfVsNonProf — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Professional vs Non-professional.

*No estimate mapped.*

### E_T2_USE_Under50Vs50Plus — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 50 vs 50+.

*No estimate mapped.*

### E_T2_USE_Mobile — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Mobile device.

*No estimate mapped.*

### E_T2_USE_OtherDevice — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Other device.

*No estimate mapped.*

### E_T2_USE_Age15_35 — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for 15 - 35.

*No estimate mapped.*

### E_T2_USE_Age36_50 — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for 36 - 50.

*No estimate mapped.*

### E_T2_USE_Age51Plus — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for 51+.

*No estimate mapped.*

### E_T2_TURNITIN_Full — In Assessment task, Treatment group versus Control group on Turnitin AI detection score, for Full sample.

*No estimate mapped.*

### E_T3_TIME_Full — In Comprehension task, Treatment group versus Control group on Time spent, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_TIME_Full_S1 | main | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS LATE |  |  |  |  |  |  | 1041 | -101.230*** | -101.23 | regression_coefficient | seconds | 17.993 |  |  | *** |  |  | p. 34 ✓ “Used AI -101.230*** (17.993)” | p. 13 ✓ “Predicted time savings range between 101 and 235 seconds” |

*Why est_T3_TIME_Full_S1 is the main estimate:* Main specification the text leads with

### E_T3_TIME_Freq — In Comprehension task, Treatment group versus Control group on Time spent, for Frequent AI user.

*No estimate mapped.*

### E_T3_TIME_Infreq — In Comprehension task, Treatment group versus Control group on Time spent, for Infrequent AI user.

*No estimate mapped.*

### E_T3_TIME_FreqVsInfreq — In Comprehension task, Treatment group versus Control group on Time spent, for Frequent AI user vs Infrequent AI user.

*No estimate mapped.*

### E_T3_TIME_Female — In Comprehension task, Treatment group versus Control group on Time spent, for Female.

*No estimate mapped.*

### E_T3_TIME_Male — In Comprehension task, Treatment group versus Control group on Time spent, for Male.

*No estimate mapped.*

### E_T3_TIME_FemaleVsMale — In Comprehension task, Treatment group versus Control group on Time spent, for Female vs Male.

*No estimate mapped.*

### E_T3_TIME_Under40 — In Comprehension task, Treatment group versus Control group on Time spent, for Under 40.

*No estimate mapped.*

### E_T3_TIME_40Plus — In Comprehension task, Treatment group versus Control group on Time spent, for 40+.

*No estimate mapped.*

### E_T3_TIME_Under40Vs40Plus — In Comprehension task, Treatment group versus Control group on Time spent, for Under 40 vs 40+.

*No estimate mapped.*

### E_T3_TIME_Degree — In Comprehension task, Treatment group versus Control group on Time spent, for Degree.

*No estimate mapped.*

### E_T3_TIME_NoDegree — In Comprehension task, Treatment group versus Control group on Time spent, for No degree.

*No estimate mapped.*

### E_T3_TIME_DegreeVsNoDegree — In Comprehension task, Treatment group versus Control group on Time spent, for Degree vs No degree.

*No estimate mapped.*

### E_T3_TIME_Professional — In Comprehension task, Treatment group versus Control group on Time spent, for Professional.

*No estimate mapped.*

### E_T3_TIME_NonProfessional — In Comprehension task, Treatment group versus Control group on Time spent, for Non-professional.

*No estimate mapped.*

### E_T3_TIME_ProfVsNonProf — In Comprehension task, Treatment group versus Control group on Time spent, for Professional vs Non-professional.

*No estimate mapped.*

### E_T3_TIME_Under50Vs50Plus — In Comprehension task, Treatment group versus Control group on Time spent, for Under 50 vs 50+.

*No estimate mapped.*

### E_T3_TIME_Complier — In Comprehension task, Treatment group versus Control group on Time spent, for Complier.

*No estimate mapped.*

### E_T3_TIME_NonComplier — In Comprehension task, Treatment group versus Control group on Time spent, for Non-complier.

*No estimate mapped.*

### E_T3_TIME_ComplierVsNonComplier — In Comprehension task, Treatment group versus Control group on Time spent, for Complier vs Non-complier.

*No estimate mapped.*

### E_T3_TIME_Mobile — In Comprehension task, Treatment group versus Control group on Time spent, for Mobile device.

*No estimate mapped.*

### E_T3_GRADE_Full — In Comprehension task, Treatment group versus Control group on Answer quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_GRADE_Full_S1 | main | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS LATE |  |  |  |  |  |  | 1041 | 2.137*** | 2.137 | regression_coefficient | points | 0.117 |  |  | *** |  |  | p. 34 ✓ “Used AI 2.137*** (0.117)” | p. 13 ✓ “comprehension task with 2.14 points” |

*Why est_T3_GRADE_Full_S1 is the main estimate:* Main specification the text leads with

### E_T3_GRADE_Freq — In Comprehension task, Treatment group versus Control group on Answer quality, for Frequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_GRADE_Freq_text | main | text | LATE for frequent users |  |  |  |  |  |  |  | 2.596 | 2.596 | regression_coefficient | points |  |  |  |  |  |  | p. 16 ✓ “2.000 points compared to 2.596 points in the comprehension task” |  |

*Why est_T3_GRADE_Freq_text is the main estimate:* Stated in text derived from Table S2

### E_T3_GRADE_Infreq — In Comprehension task, Treatment group versus Control group on Answer quality, for Infrequent AI user.

*No estimate mapped.*

### E_T3_GRADE_FreqVsInfreq — In Comprehension task, Treatment group versus Control group on Answer quality, for Frequent AI user vs Infrequent AI user.

*No estimate mapped.*

### E_T3_GRADE_Female — In Comprehension task, Treatment group versus Control group on Answer quality, for Female.

*No estimate mapped.*

### E_T3_GRADE_Male — In Comprehension task, Treatment group versus Control group on Answer quality, for Male.

*No estimate mapped.*

### E_T3_GRADE_FemaleVsMale — In Comprehension task, Treatment group versus Control group on Answer quality, for Female vs Male.

*No estimate mapped.*

### E_T3_GRADE_Under40 — In Comprehension task, Treatment group versus Control group on Answer quality, for Under 40.

*No estimate mapped.*

### E_T3_GRADE_40Plus — In Comprehension task, Treatment group versus Control group on Answer quality, for 40+.

*No estimate mapped.*

### E_T3_GRADE_Under40Vs40Plus — In Comprehension task, Treatment group versus Control group on Answer quality, for Under 40 vs 40+.

*No estimate mapped.*

### E_T3_GRADE_Degree — In Comprehension task, Treatment group versus Control group on Answer quality, for Degree.

*No estimate mapped.*

### E_T3_GRADE_NoDegree — In Comprehension task, Treatment group versus Control group on Answer quality, for No degree.

*No estimate mapped.*

### E_T3_GRADE_DegreeVsNoDegree — In Comprehension task, Treatment group versus Control group on Answer quality, for Degree vs No degree.

*No estimate mapped.*

### E_T3_GRADE_Professional — In Comprehension task, Treatment group versus Control group on Answer quality, for Professional.

*No estimate mapped.*

### E_T3_GRADE_NonProfessional — In Comprehension task, Treatment group versus Control group on Answer quality, for Non-professional.

*No estimate mapped.*

### E_T3_GRADE_ProfVsNonProf — In Comprehension task, Treatment group versus Control group on Answer quality, for Professional vs Non-professional.

*No estimate mapped.*

### E_T3_GRADE_Under50Vs50Plus — In Comprehension task, Treatment group versus Control group on Answer quality, for Under 50 vs 50+.

*No estimate mapped.*

### E_T3_GRADE_Complier — In Comprehension task, Treatment group versus Control group on Answer quality, for Complier.

*No estimate mapped.*

### E_T3_GRADE_NonComplier — In Comprehension task, Treatment group versus Control group on Answer quality, for Non-complier.

*No estimate mapped.*

### E_T3_GRADE_ComplierVsNonComplier — In Comprehension task, Treatment group versus Control group on Answer quality, for Complier vs Non-complier.

*No estimate mapped.*

### E_T3_GRADE_Mobile — In Comprehension task, Treatment group versus Control group on Answer quality, for Mobile device.

*No estimate mapped.*

### E_T3_GRADE_OtherDevice — In Comprehension task, Treatment group versus Control group on Answer quality, for Other device.

*No estimate mapped.*

### E_T3_GRADE_InterCoder — In Comprehension task, Treatment group versus Control group on Answer quality, for inter-coder subsample.

*No estimate mapped.*

### E_T3_CV_Full — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Full sample.

*No estimate mapped.*

### E_T3_CV_Professionals — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Professionals.

*No estimate mapped.*

### E_T3_CV_Managers — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Managers.

*No estimate mapped.*

### E_T3_CV_ClericalService — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Clerical & Service.

*No estimate mapped.*

### E_T3_CV_Manual — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Manual.

*No estimate mapped.*

### E_T3_CV_Other — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Other.

*No estimate mapped.*

### E_T3_USE_Full — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Full sample.

*No estimate mapped.*

### E_T3_USE_FreqVsInfreq — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Frequent AI user vs Infrequent AI user.

*No estimate mapped.*

### E_T3_USE_FemaleVsMale — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Female vs Male.

*No estimate mapped.*

### E_T3_USE_Under40Vs40Plus — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 40 vs 40+.

*No estimate mapped.*

### E_T3_USE_DegreeVsNoDegree — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Degree vs No degree.

*No estimate mapped.*

### E_T3_USE_ProfVsNonProf — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Professional vs Non-professional.

*No estimate mapped.*

### E_T3_USE_Under50Vs50Plus — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 50 vs 50+.

*No estimate mapped.*

### E_T3_USE_Mobile — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Mobile device.

*No estimate mapped.*

### E_T3_USE_OtherDevice — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Other device.

*No estimate mapped.*

### E_T3_USE_Age15_35 — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for 15 - 35.

*No estimate mapped.*

### E_T3_USE_Age36_50 — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for 36 - 50.

*No estimate mapped.*

### E_T3_USE_Age51Plus — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for 51+.

*No estimate mapped.*

### E_T3_TURNITIN_Full — In Comprehension task, Treatment group versus Control group on Turnitin AI detection score, for Full sample.

*No estimate mapped.*

### Estimands without a number

- E_T1_TIME_Freq: Reported in Figure 4 but no numerical values are printed
- E_T1_TIME_Female: Reported in Figure 6 but no numerical values are printed; table only provides Male baseline and interaction
- E_T1_TIME_Under40: Reported in Figure 6 but no numerical values are printed; table only provides 40+ baseline and interaction
- E_T1_TIME_Degree: Reported in Figure 6 but no numerical values are printed; table only provides No Degree baseline and interaction
- E_T1_TIME_Professional: Reported in Figure 6 but no numerical values are printed; table only provides Non-professional baseline and interaction
- E_T1_TIME_Mobile: Table S12 prints Grade and Use for Mobile devices but Time spent is not estimated for this subgroup
- E_T1_GRADE_Freq: Reported in Figure 4 but no numerical values are printed
- E_T1_GRADE_Female: Reported in Figure 7 but no numerical values are printed
- E_T1_GRADE_Under40: Reported in Figure 7 but no numerical values are printed
- E_T1_GRADE_Degree: Reported in Figure 7 but no numerical values are printed
- E_T1_GRADE_Professional: Reported in Figure 7 but no numerical values are printed
- E_T2_TIME_Freq: Reported in Figure 4 but no numerical values are printed
- E_T2_TIME_Female: Reported in Figure 6 but no numerical values are printed
- E_T2_TIME_Under40: Reported in Figure 6 but no numerical values are printed
- E_T2_TIME_Degree: Reported in Figure 6 but no numerical values are printed
- E_T2_TIME_Professional: Reported in Figure 6 but no numerical values are printed
- E_T2_TIME_Mobile: Table S12 prints Grade and Use for Mobile devices but Time spent is not estimated for this subgroup
- E_T2_GRADE_Female: Reported in Figure 7 but no numerical values are printed
- E_T2_GRADE_Under40: Reported in Figure 7 but no numerical values are printed
- E_T2_GRADE_Degree: Reported in Figure 7 but no numerical values are printed
- E_T2_GRADE_Professional: Reported in Figure 7 but no numerical values are printed
- E_T3_TIME_Freq: Reported in Figure 4 but no numerical values are printed
- E_T3_TIME_Female: Reported in Figure 6 but no numerical values are printed
- E_T3_TIME_Under40: Reported in Figure 6 but no numerical values are printed
- E_T3_TIME_Degree: Reported in Figure 6 but no numerical values are printed
- E_T3_TIME_Professional: Reported in Figure 6 but no numerical values are printed
- E_T3_TIME_Mobile: Table S12 prints Grade and Use for Mobile devices but Time spent is not estimated for this subgroup
- E_T3_GRADE_Female: Reported in Figure 7 but no numerical values are printed
- E_T3_GRADE_Under40: Reported in Figure 7 but no numerical values are printed
- E_T3_GRADE_Degree: Reported in Figure 7 but no numerical values are printed
- E_T3_GRADE_Professional: Reported in Figure 7 but no numerical values are printed

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 9 ✓) |
| identification_strategy | "random_assignment" (p. 9 ✓) |
| experimental_design | "across_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data", "worker_household_survey"] (p. 9 ✓) |
| period_start_year | 2023 (p. 9 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 9 ✓) |
| period_end_month | 7 |
| sample_size | 1041 (p. 2 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | "inequality" (p. 3 ✓) |
| focus_topic_secondary | ["productivity"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Email task" |
| task_label | "editing_feedback" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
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
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "encouraged to use ChatGPT" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Assessment task" |
| task_label | "evaluation_selection" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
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
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "encouraged to use ChatGPT" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Comprehension task" |
| task_label | "problem_solving_reasoning" (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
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
| sample_population | "working-age UK residents with a ChatGPT account" (p. 2 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 9 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 2 ✓) |
| n_arm | 504 (p. 9 ✓) |
| arm_description | "encouraged to use ChatGPT" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 52 result row(s) (25 reference-arm rows, 50 marked main). Quotes found: 180/180.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time spent on the task | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Full sample |  | main | ✓ |  |  |  | -134.010*** | 14.548 | *** | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | C |  | Answer quality | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | Full sample |  | main | ✓ |  |  |  | 1.262*** | 0.122 | *** | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  |  |  | -89.212*** | 9.79 | *** | Table S19, panel Panel A: Unconditional treatment effects, col Email Time (1), row Treatment |
| T1 | T1 | C | Answer quality | Full sample |  | robustness |  |  | 3.9 | 1.4 |  |  |  | Table S11, col Control / Treatment, row Mean score (SD) |
| T1 | C |  | Time spent on the task | Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Infrequent AI user |  | main | ✓ |  |  |  | -139.413*** | 18.965 | *** | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | C |  | Time spent on the task | Frequent AI user vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | T1 | C | Time spent on the task | Frequent AI user vs Infrequent AI user |  | main | ✓ |  |  |  | 17.484 | 32.306 |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | C |  | Time spent on the task | Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Male |  | main | ✓ |  |  |  | -141.754*** | 17.851 | *** | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | C |  | Time spent on the task | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | T1 | C | Time spent on the task | Female vs Male |  | main | ✓ |  |  |  | 23.157 | 30.79 |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | C |  | Time spent on the task | 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | 40+ |  | main | ✓ |  |  |  | -153.773*** | 21.911 | *** | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | C |  | Time spent on the task | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | T1 | C | Time spent on the task | Under 40 vs 40+ |  | main | ✓ |  |  |  | 36.034 | 29.264 |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | C |  | Time spent on the task | No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | No degree |  | main | ✓ |  |  |  | -124.111*** | 32.341 | *** | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | C |  | Time spent on the task | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | T1 | C | Time spent on the task | Degree vs No degree |  | main | ✓ |  |  |  | -11.028 | 36.303 |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | C |  | Time spent on the task | Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Non-professional |  | main | ✓ |  |  |  | -131.182*** | 26.415 | *** | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | C |  | Time spent on the task | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | T1 | C | Time spent on the task | Professional vs Non-professional |  | main | ✓ |  |  |  | -4.803 | 31.667 |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | C |  | Time spent on the task | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 |
| T1 | T1 | C | Time spent on the task | Under 50 vs 50+ |  | main | ✓ |  |  |  | 115.879* | 45.201 | * | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 |
| T1 | C |  | Time spent on the task | Complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment |
| T1 | T1 | C | Time spent on the task | Complier |  | main | ✓ |  |  |  | -116.245*** | 10.466 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment |
| T1 | C |  | Coefficient of variation of the grades | Full sample |  | reference | ✓ |  | 38.344 |  |  |  |  | Table 2, col CV Treated / CV Control, row Email |
| T1 | T1 | C | Coefficient of variation of the grades | Full sample |  | main | ✓ |  | 36.227 |  |  |  | 0.098 | Table 2, col CV Treated / CV Control, row Email |
| T1 | C |  | Use of ChatGPT (compliance) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | T1 | C | Use of ChatGPT (compliance) | Full sample |  | main | ✓ |  |  |  | 0.666*** | 0.022 | *** | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | C |  | Use of ChatGPT (compliance) | 15 - 35 |  | reference | ✓ |  | 12 |  |  |  |  | Table S16, col Control / Treatment Non-complier / Complier, row 15 - 35 |
| T1 | T1 | C | Use of ChatGPT (compliance) | 15 - 35 |  | main | ✓ |  | 84 |  |  |  |  | Table S16, col Control / Treatment Non-complier / Complier, row 15 - 35 |
| T1 | C |  | Turnitin AI detection score | Full sample |  | reference | ✓ |  | 86.7 |  |  |  |  | Table S17, col Email Treat. / Control, row Mean |
| T1 | T1 | C | Turnitin AI detection score | Full sample |  | main | ✓ |  | 97.8 |  |  |  |  | Table S17, col Email Treat. / Control, row Mean |
| T1 | C |  | Answer quality | inter-coder subsample |  | reference | ✓ | 49 | 3.3 | 1.3 |  |  |  | Table S10, col Email ∆, row GPT-4 |
| T1 | T1 | C | Answer quality | inter-coder subsample |  | main | ✓ | 51 | 4.1 | 1.3 | 0.8 |  |  | Table S10, col Email ∆, row GPT-4 |
| T2 | C |  | Time spent on the task | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Time spent on the task | Full sample |  | main | ✓ |  |  |  | -234.902*** | 18.99 | *** | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | C |  | Answer quality | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Answer quality | Full sample |  | main | ✓ |  |  |  | 0.645*** | 0.095 | *** | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | C |  | Answer quality | Frequent AI user |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Answer quality | Frequent AI user |  | main | ✓ |  |  |  | 1.082 |  |  | text |
| T3 | C |  | Time spent on the task | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Full sample |  | main | ✓ |  |  |  | -101.230*** | 17.993 | *** | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | C |  | Answer quality | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Full sample |  | main | ✓ |  |  |  | 2.137*** | 0.117 | *** | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | C |  | Answer quality | Frequent AI user |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C | Answer quality | Frequent AI user |  | main | ✓ |  |  |  | 2.596 |  |  | text |

### Checks: 10 failing, 248 warnings

- **fail** `tasks[0].results[38].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[0].results[39].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `estimates[est_T1_TIME_Full_S19]` source_cell_mismatch: effect -89.212 is not printed in the cited cell “0.666∗∗∗” (Table S19, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_Under50Vs50Plus_S25]` source_cell_mismatch: effect 115.879 is not printed in the cited cell “-139.413∗∗∗” (Table S25, row “Used AI”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_Complier_S19]` source_cell_mismatch: effect -116.245 is not printed in the cited cell “0.666∗∗∗” (Table S19, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_Full_S19]` duplicate_source_cell: 3 estimates cite the same cell (Table S1, row 0, column 1): est_T1_TIME_Full_S19, est_T1_TIME_Complier_S19, est_T1_USE_Full_S1
- **fail** `estimates[est_T1_TIME_Infreq_S2]` duplicate_source_cell: 2 estimates cite the same cell (Table S2, row 0, column 1): est_T1_TIME_Infreq_S2, est_T1_TIME_Under50Vs50Plus_S25
- **fail** `estimates[est_T1_TIME_Full_S19]` se_differs_from_table: se 9.79 but the table prints “(0.022)”
- **fail** `estimates[est_T1_TIME_Under50Vs50Plus_S25]` se_differs_from_table: se 45.201 but the table prints “(18.965)”
- **fail** `estimates[est_T1_TIME_Complier_S19]` se_differs_from_table: se 10.466 but the table prints “(0.022)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 32.306 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 30.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 31.667 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 45.201 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 870 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].stats:n` number_on_page_not_in_quote: n = 49 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 51 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 100 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `estimates[est_T1_TIME_Full_S19]` source_page_off: source page off: {'exhibit': 'Table S19', 'panel': 'Panel A: Unconditional treatment effects', 'column': 'Email Time (1)', 'row': 'Treatment', 'page': 68}
- **warn** `estimates[est_T1_TIME_Full_S19]` number_not_in_source_row: se = 9.79 is not in the cited row “Treatment” nor its SE row
- **warn** `estimates[est_T1_GRADE_Full_S11]` source_row_unresolved: source row unresolved: {'exhibit': 'Table S11', 'panel': None, 'column': 'Control / Treatment', 'row': 'Mean score (SD)', 'page': 42}
- **warn** `estimates[est_T1_TIME_Under50Vs50Plus_S25]` source_page_off: source page off: {'exhibit': 'Table S25', 'panel': 'Panel A: Second stage', 'column': 'Email Time (1)', 'row': 'Used AI × Under 50', 'page': 73}
- **warn** `estimates[est_T1_TIME_Under50Vs50Plus_S25]` number_not_in_source_row: se = 45.201 is not in the cited row “Used AI” nor its SE row
- **warn** `estimates[est_T1_TIME_Complier_S19]` source_page_off: source page off: {'exhibit': 'Table S19', 'panel': 'Panel C: Unconditional treatment effects excluding non-compliers', 'column': 'Email Time (1)', 'row': 'Treatment', 'page': 68}
- **warn** `estimates[est_T1_TIME_Complier_S19]` number_not_in_source_row: se = 10.466 is not in the cited row “Treatment” nor its SE row
- **warn** `estimates[est_T1_USE_Age15_35_S16]` source_column_unresolved: source column unresolved: {'exhibit': 'Table S16', 'panel': None, 'column': 'Control / Treatment Non-complier / Complier', 'row': '15 - 35', 'page': 53}
- **warn** `estimates[est_T1_GRADE_InterCoder_S10]` number_not_in_source_row: sd_ref = 1.3 is not in the cited row “GPT-4” nor its SE row
- **warn** `estimates[est_T1_GRADE_InterCoder_S10]` number_not_in_source_row: sd_treat = 1.3 is not in the cited row “GPT-4” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[1]` exhibit_row_unreferenced: row “Assessment” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Comprehension” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “CV Control” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[3]` exhibit_column_unreferenced: column “F-statistic” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table S1].panels[0].rows[2]` exhibit_row_unreferenced: row “Constant” of Table S1 Panel A: Second stage carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[1].rows[2]` exhibit_row_unreferenced: row “Constant” of Table S1 Panel B: First stage carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[1].header[2]` exhibit_column_unreferenced: column “Ass. Time (2)” of Table S1 Panel B: First stage is never cited although the panel is in use
- **warn** `exhibits[Table S1].panels[1].header[3]` exhibit_column_unreferenced: column “Comp. Time (3)” of Table S1 Panel B: First stage is never cited although the panel is in use
- **warn** `exhibits[Table S1].panels[1].header[4]` exhibit_column_unreferenced: column “Email Score (4)” of Table S1 Panel B: First stage is never cited although the panel is in use
- **warn** `exhibits[Table S1].panels[1].header[5]` exhibit_column_unreferenced: column “Ass. Score (5)” of Table S1 Panel B: First stage is never cited although the panel is in use
- **warn** `exhibits[Table S1].panels[1].header[6]` exhibit_column_unreferenced: column “Comp. Score (6)” of Table S1 Panel B: First stage is never cited although the panel is in use
- **warn** `exhibits[Table S2].panels[0].rows[2]` exhibit_row_unreferenced: row “Frequent AI user” of Table S2 Panel A: Second stage carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].rows[6]` exhibit_row_unreferenced: row “Constant” of Table S2 Panel A: Second stage carries coefficients but no estimate cites it
- **warn** `exhibits[Table S2].panels[0].header[2]` exhibit_column_unreferenced: column “Ass. Time (2)” of Table S2 Panel A: Second stage is never cited although the panel is in use
- **warn** `exhibits[Table S2].panels[0].header[3]` exhibit_column_unreferenced: column “Comp. Time (3)” of Table S2 Panel A: Second stage is never cited although the panel is in use
- **warn** `exhibits[Table S2].panels[0].header[4]` exhibit_column_unreferenced: column “Email Score (4)” of Table S2 Panel A: Second stage is never cited although the panel is in use
- **warn** `exhibits[Table S2].panels[0].header[5]` exhibit_column_unreferenced: column “Ass. Score (5)” of Table S2 Panel A: Second stage is never cited although the panel is in use
- **warn** `exhibits[Table S2].panels[0].header[6]` exhibit_column_unreferenced: column “Comp. Score (6)” of Table S2 Panel A: Second stage is never cited although the panel is in use
- **warn** `exhibits[Table S3].panels[0].rows[2]` exhibit_row_unreferenced: row “Female” of Table S3 Panel A: Second stage carries coefficients but no estimate cites it
- **warn** `exhibits[Table S3].panels[0].rows[6]` exhibit_row_unreferenced: row “Constant” of Table S3 Panel A: Second stage carries coefficients but no estimate cites it
- **warn** `exhibits[Table S3].panels[0].header[2]` exhibit_column_unreferenced: column “Ass. Time (2)” of Table S3 Panel A: Second stage is never cited although the panel is in use
- **warn** `exhibits[Table S3].panels[0].header[3]` exhibit_column_unreferenced: column “Comp. Time (3)” of Table S3 Panel A: Second stage is never cited although the panel is in use
- **warn** `exhibits[Table S3].panels[0].header[4]` exhibit_column_unreferenced: column “Email Score (4)” of Table S3 Panel A: Second stage is never cited although the panel is in use
- …
