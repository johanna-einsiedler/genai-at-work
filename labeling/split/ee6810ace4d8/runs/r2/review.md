# Split extraction, a trial — No Great Equalizer: Experimental Evidence on Productivity Effects of Generative AI Use in the UK Labor Market (ee6810ace4d8)

Four passes run 2026-11-17 16:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 563,733 input and 306,143 output tokens, about $4.80. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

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
| est_T1_TIME_Full_1 | main | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS estimating LATE of AI use on full sample |  | 314.465 |  |  |  |  | 1041 | -134.010*** | -134.01 | regression_coefficient | seconds | 14.548 |  |  | *** |  |  | p. 34 ✓ “Used AI -134.010∗∗∗ (14.548)” |  |
| est_T1_TIME_Full_2 | robustness | Table S11, col Treatment, row Median time | Median time per arm |  | 263.2 |  |  | 182.4 |  |  |  |  | other | seconds |  |  |  |  |  |  | p. 42 ✓ “Median time 263.2 182.4” |  |
| est_T1_TIME_Full_3 | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Email Time (1), row Treatment | Unconditional ITT |  | 304.234 |  |  |  |  | 1041 | -89.212*** | -89.212 | regression_coefficient | seconds | 9.79 |  |  | *** |  |  | p. 68 ✓ “Treatment -89.212∗∗∗ (9.790)” |  |
| est_T1_TIME_Full_4 | robustness | Table S21, col Email Time (1), row Treatment | ITT with survey weights |  | 296.744 |  |  |  |  | 1041 | -86.298*** | -86.298 | regression_coefficient | seconds | 9.925 |  |  | *** |  |  | p. 70 ✓ “Treatment -86.298∗∗∗ (9.925)” |  |
| est_T1_TIME_Full_5 | robustness | Table S22, col Email Time (1), row Treatment | ITT with controls |  | 311.031 |  |  |  |  | 1027 | -89.355*** | -89.355 | regression_coefficient | seconds | 9.892 |  |  | *** |  |  | p. 71 ✓ “Treatment -89.355∗∗∗ (9.892)” |  |
| est_T1_TIME_Full_6 | robustness | Table S23, panel Panel A: Second stage, col Email Time (1), row Used AI | LATE with survey weights |  | 307.323 |  |  |  |  | 1041 | -128.419*** | -128.419 | regression_coefficient | seconds | 14.497 |  |  | *** |  |  | p. 71 ✓ “Used AI -128.419∗∗∗ (14.497)” |  |
| est_T1_TIME_Full_7 | robustness | Table S24, panel Panel A: Second stage, col Email Time (1), row Used AI | LATE with controls |  | 308.357 |  |  |  |  | 1027 | -133.717*** | -133.717 | regression_coefficient | seconds | 14.679 |  |  | *** |  |  | p. 72 ✓ “Used AI -133.717∗∗∗ (14.679)” |  |

*Why est_T1_TIME_Full_1 is the main estimate:* The specification the results section quotes as its primary analysis (2SLS LATE model for full sample).

### E_T1_TIME_Freq — In Email task, Treatment group versus Control group on Time spent, for Frequent AI user.

*No estimate mapped.*

### E_T1_TIME_Infreq — In Email task, Treatment group versus Control group on Time spent, for Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_Infreq_1 | main | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS estimating LATE for infrequent users |  | 316.339 |  |  |  |  | 1041 | -139.413*** | -139.413 | regression_coefficient | seconds | 18.965 |  |  | *** |  |  | p. 34 ✓ “Used AI -139.413∗∗∗ (18.965)” |  |
| est_T1_TIME_Infreq_2 | robustness | Table S20, col Email Time (1), row Treatment | ITT effect for infrequent users |  | 311.919 |  |  |  |  | 1041 | -85.635*** | -85.635 | regression_coefficient | seconds | 11.717 |  |  | *** |  |  | p. 69 ✓ “Treatment -85.635∗∗∗ (11.717)” |  |

*Why est_T1_TIME_Infreq_1 is the main estimate:* Main 2SLS interaction model effect at baseline (infrequent user)

### E_T1_TIME_FreqVsInfreq — In Email task, Treatment group versus Control group on Time spent, for Frequent AI user vs Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_FreqVsInfreq_1 | main | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user | 2SLS LATE interaction |  |  |  |  |  |  |  | 17.484 | 17.484 | interaction | seconds | 32.306 |  |  |  |  |  | p. 34 ✓ “Used AI × Frequent AI user 17.484 −19.931 −17.493” |  |
| est_T1_TIME_FreqVsInfreq_2 | robustness | Table S20, col Email Time (1), row Treatment x GPT frequent | ITT interaction |  |  |  |  |  |  |  | 1.307 | 1.307 | interaction | seconds | 21.64 |  |  |  |  |  | p. 69 ✓ “Treatment x GPT frequent 1.307 −25.266 −16” |  |

*Why est_T1_TIME_FreqVsInfreq_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_TIME_Female — In Email task, Treatment group versus Control group on Time spent, for Female.

*No estimate mapped.*

### E_T1_TIME_Male — In Email task, Treatment group versus Control group on Time spent, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_Male_1 | main | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS estimating LATE for males |  | 315.145 |  |  |  |  | 1041 | -141.754*** | -141.754 | regression_coefficient | seconds | 17.851 |  |  | *** |  |  | p. 35 ✓ “Used AI -141.754∗∗∗ (17.851)” |  |
| est_T1_TIME_Male_2 | robustness | Table S20, col Email Time (1), row Treatment | ITT effect for males |  | 302.785 |  |  |  |  | 1041 | -93.433*** | -93.433 | regression_coefficient | seconds | 11.895 |  |  | *** |  |  | p. 69 ✓ “Treatment -93.433∗∗∗ (11.895)” |  |
| est_T1_TIME_Male_3 | robustness | Table S21, col Email Time (1), row Treatment | ITT with survey weights for males |  | 293.52 |  |  |  |  | 1041 | -88.236*** | -88.236 | regression_coefficient | seconds | 11.621 |  |  | *** |  |  | p. 70 ✓ “Treatment -88.236∗∗∗ (11.621)” |  |

*Why est_T1_TIME_Male_1 is the main estimate:* Main 2SLS interaction model effect at baseline (male)

### E_T1_TIME_FemaleVsMale — In Email task, Treatment group versus Control group on Time spent, for Female vs Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_FemaleVsMale_1 | main | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female | 2SLS LATE interaction |  |  |  |  |  |  |  | 23.157 | 23.157 | interaction | seconds | 30.79 |  |  |  |  |  | p. 35 ✓ “Used AI × Female 23.157 33.796” |  |
| est_T1_TIME_FemaleVsMale_2 | robustness | Table S20, col Email Time (1), row Treatment x Female | ITT interaction |  |  |  |  |  |  |  | 12.741 | 12.741 | interaction | seconds | 20.959 |  |  |  |  |  | p. 69 ✓ “Treatment x Female 12.741 30.833 41.309” |  |
| est_T1_TIME_FemaleVsMale_3 | robustness | Table S21, col Email Time (1), row Treatment x Female | ITT interaction with survey weights |  |  |  |  |  |  |  | 6.441 | 6.441 | interaction | seconds | 22.347 |  |  |  |  |  | p. 70 ✓ “Treatment x Female 6.441 10.875 25” |  |

*Why est_T1_TIME_FemaleVsMale_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_TIME_Under40 — In Email task, Treatment group versus Control group on Time spent, for Under 40.

*No estimate mapped.*

### E_T1_TIME_40Plus — In Email task, Treatment group versus Control group on Time spent, for 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_40Plus_1 | main | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS estimating LATE for age 40+ |  | 327.306 |  |  |  |  | 1041 | -153.773*** | -153.773 | regression_coefficient | seconds | 21.911 |  |  | *** |  |  | p. 36 ✓ “Used AI -153.773∗∗∗ (21.911)” |  |

*Why est_T1_TIME_40Plus_1 is the main estimate:* Main 2SLS interaction model effect at baseline (40+)

### E_T1_TIME_Under40Vs40Plus — In Email task, Treatment group versus Control group on Time spent, for Under 40 vs 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_Under40Vs40Plus_1 | main | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 | 2SLS LATE interaction |  |  |  |  |  |  |  | 36.034 | 36.034 | interaction | seconds | 29.264 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 36.034 (29.264)” |  |

*Why est_T1_TIME_Under40Vs40Plus_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_TIME_Degree — In Email task, Treatment group versus Control group on Time spent, for Degree.

*No estimate mapped.*

### E_T1_TIME_NoDegree — In Email task, Treatment group versus Control group on Time spent, for No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_NoDegree_1 | main | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS estimating LATE for respondents with no degree |  | 305.677 |  |  |  |  | 1027 | -124.111*** | -124.111 | regression_coefficient | seconds | 32.341 |  |  | *** |  |  | p. 37 ✓ “Used AI -124.111∗∗∗ (32.341)” |  |
| est_T1_TIME_NoDegree_2 | robustness | Table S20, col Email Time (1), row Treatment | ITT effect for respondents with no degree |  | 301.123 |  |  |  |  | 1027 | -82.562*** | -82.562 | regression_coefficient | seconds | 21.767 |  |  | *** |  |  | p. 69 ✓ “Treatment -82.562∗∗∗ (21.767)” |  |
| est_T1_TIME_NoDegree_3 | robustness | Table S21, col Email Time (1), row Treatment | ITT with survey weights for respondents with no degree |  | 285.749 |  |  |  |  | 1027 | -66.839*** | -66.839 | regression_coefficient | seconds | 19.235 |  |  | *** |  |  | p. 70 ✓ “Treatment -66.839∗∗∗ (19.235)” |  |

*Why est_T1_TIME_NoDegree_1 is the main estimate:* Main 2SLS interaction model effect at baseline (no degree)

### E_T1_TIME_DegreeVsNoDegree — In Email task, Treatment group versus Control group on Time spent, for Degree vs No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_DegreeVsNoDegree_1 | main | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree | 2SLS LATE interaction |  |  |  |  |  |  |  | -11.028 | -11.028 | interaction | seconds | 36.303 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree -11.028 (36.303)” |  |
| est_T1_TIME_DegreeVsNoDegree_2 | robustness | Table S20, col Email Time (1), row Treatment x Uni | ITT interaction |  |  |  |  |  |  |  | -7.644 | -7.644 | interaction | seconds | 24.451 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni -7.644 (24.451)” |  |
| est_T1_TIME_DegreeVsNoDegree_3 | robustness | Table S21, col Email Time (1), row Treatment x Uni | ITT interaction with survey weights |  |  |  |  |  |  |  | -25.873 | -25.873 | interaction | seconds | 22.569 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni -25.873 (22.569)” |  |

*Why est_T1_TIME_DegreeVsNoDegree_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_TIME_Professional — In Email task, Treatment group versus Control group on Time spent, for Professional.

*No estimate mapped.*

### E_T1_TIME_NonProfessional — In Email task, Treatment group versus Control group on Time spent, for Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_NonProfessional_1 | main | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS estimating LATE for non-professionals |  | 305.279 |  |  |  |  | 1041 | -131.182*** | -131.182 | regression_coefficient | seconds | 26.415 |  |  | *** |  |  | p. 38 ✓ “Used AI -131.182∗∗∗ (26.415)” |  |
| est_T1_TIME_NonProfessional_2 | robustness | Table S20, col Email Time (1), row Treatment | ITT effect for non-professionals |  | 296.63 |  |  |  |  | 1041 | -84.341*** | -84.341 | regression_coefficient | seconds | 17.176 |  |  | *** |  |  | p. 69 ✓ “Treatment -84.341∗∗∗ (17.176)” |  |
| est_T1_TIME_NonProfessional_3 | robustness | Table S21, col Email Time (1), row Treatment | ITT with survey weights for non-professionals |  | 286.139 |  |  |  |  | 1041 | -75.754*** | -75.754 | regression_coefficient | seconds | 16.303 |  |  | *** |  |  | p. 70 ✓ “Treatment -75.754∗∗∗ (16.303)” |  |

*Why est_T1_TIME_NonProfessional_1 is the main estimate:* Main 2SLS interaction model effect at baseline (non-professional)

### E_T1_TIME_ProfVsNonProf — In Email task, Treatment group versus Control group on Time spent, for Professional vs Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_ProfVsNonProf_1 | main | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional | 2SLS LATE interaction |  |  |  |  |  |  |  | -4.803 | -4.803 | interaction | seconds | 31.667 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional −4.803 −43.670” |  |
| est_T1_TIME_ProfVsNonProf_2 | robustness | Table S20, col Email Time (1), row Treatment x Professional | ITT interaction |  |  |  |  |  |  |  | -7.522 | -7.522 | interaction | seconds | 20.914 |  |  |  |  |  | p. 69 ✓ “Treatment x Professional −7.522 −36.356 11.975” |  |
| est_T1_TIME_ProfVsNonProf_3 | robustness | Table S21, col Email Time (1), row Treatment x Professional | ITT interaction with survey weights |  |  |  |  |  |  |  | -17.507 | -17.507 | interaction | seconds | 20.567 |  |  |  |  |  | p. 70 ✓ “Treatment x Professional −17.507 −63.466∗ −10” |  |

*Why est_T1_TIME_ProfVsNonProf_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_TIME_Under50Vs50Plus — In Email task, Treatment group versus Control group on Time spent, for Under 50 vs 50+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_Under50Vs50Plus_1 | main | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 | 2SLS LATE interaction |  |  |  |  |  |  |  | 115.879* | 115.879 | interaction | seconds | 45.201 |  |  | * |  |  | p. 73 ✓ “Used AI × Under 50 115.879 ∗ 84.392 33.710” |  |
| est_T1_TIME_Under50Vs50Plus_2 | robustness | Table S20, col Email Time (1), row Treatment × Under 50 | ITT interaction |  |  |  |  |  |  |  | 35.910 | 35.91 | interaction | seconds | 24.319 |  |  |  |  |  | p. 69 ✓ “Treatment × Under 50 35.910 25.498 −1.975” |  |
| est_T1_TIME_Under50Vs50Plus_3 | robustness | Table S21, col Email Time (1), row Treatment × Under 50 | ITT interaction with survey weights |  |  |  |  |  |  |  | 49.422 | 49.422 | interaction | seconds | 28.476 |  |  |  |  |  | p. 70 ✓ “Treatment × Under 50 49.422 33.810 6.741” |  |

*Why est_T1_TIME_Under50Vs50Plus_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_TIME_Complier — In Email task, Treatment group versus Control group on Time spent, for Complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_Complier_1 | main | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment | Unconditional treatment effects excluding non-compliers |  | 312.072 |  |  |  |  | 870 | -116.245*** | -116.245 | regression_coefficient | seconds | 10.466 |  |  | *** |  |  | p. 68 ✓ “Treatment -116.245∗∗∗ (10.466)” |  |

*Why est_T1_TIME_Complier_1 is the main estimate:* Only estimate of the effect specifically estimated on the sub-sample of compliers without instrumenting

### E_T1_TIME_NonComplier — In Email task, Treatment group versus Control group on Time spent, for Non-complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_NonComplier_1 | main | Table S19, panel Panel B: Interaction treatment x compliance, col Email Time (1), row Treatment | Interaction treatment x compliance (baseline effect for non-compliers) |  | 312.072 |  |  |  |  | 1041 | -41.831** | -41.831 | regression_coefficient | seconds | 15.286 |  |  | ** |  |  | p. 68 ✓ “Treatment -41.831∗∗ (15.286)” |  |

*Why est_T1_TIME_NonComplier_1 is the main estimate:* Only estimate of the effect specifically for non-compliers

### E_T1_TIME_ComplierVsNonComplier — In Email task, Treatment group versus Control group on Time spent, for Complier vs Non-complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_TIME_ComplierVsNonComplier_1 | main | Table S19, panel Panel B: Interaction treatment x compliance, col Email Time (1), row Treatment x AI Use | Interaction treatment x compliance |  |  |  |  |  |  | 1041 | 28.252 | 28.252 | interaction | seconds | 29.75 |  |  |  |  |  | p. 68 ✓ “Treatment x AI Use 28.252 −17.611 91” |  |

*Why est_T1_TIME_ComplierVsNonComplier_1 is the main estimate:* Only estimate of the difference between compliers and non-compliers

### E_T1_TIME_Mobile — In Email task, Treatment group versus Control group on Time spent, for Mobile device.

*No estimate mapped.*

### E_T1_GRADE_Full — In Email task, Treatment group versus Control group on Answer quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_Full_1 | main | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI | 2SLS estimating LATE of AI use on full sample |  | 2.982 |  |  |  |  | 1041 | 1.262*** | 1.262 | regression_coefficient | points | 0.122 |  |  | *** |  |  | p. 34 ✓ “Used AI 1.262∗∗∗ (0.122)” | p. 13 ✓ “However, AI use increased the average score in the — arguably least complicated — email task by 1.26 points” |
| est_T1_GRADE_Full_2 | robustness | Table S11, col Treatment, row Mean score (SD) | Mean score (SD) per arm |  | 3.1 | 1.2 |  | 3.9 | 1.4 |  |  |  |  | points |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) 3.1 (1.2) 3.9 (1.4)” |  |
| est_T1_GRADE_Full_3 | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Email Score (4), row Treatment | Unconditional ITT |  | 3.078 |  |  |  |  | 1041 | 0.840*** | 0.84 | regression_coefficient | points | 0.081 |  |  | *** |  |  | p. 68 ✓ “Treatment 0.840∗∗∗ (0.081)” |  |
| est_T1_GRADE_Full_4 | robustness | Table S21, col Email Score (4), row Treatment | ITT with survey weights |  | 3.068 |  |  |  |  | 1041 | 0.810*** | 0.81 | regression_coefficient | points | 0.082 |  |  | *** |  |  | p. 70 ✓ “Treatment 0.810∗∗∗ (0.082)” |  |
| est_T1_GRADE_Full_5 | robustness | Table S22, col Email Score (4), row Treatment | ITT with controls |  | 2.778 |  |  |  |  | 1027 | 0.840*** | 0.84 | regression_coefficient | points | 0.081 |  |  | *** |  |  | p. 71 ✓ “Treatment 0.840∗∗∗ (0.081)” |  |
| est_T1_GRADE_Full_6 | robustness | Table S23, panel Panel A: Second stage, col Email Score (4), row Used AI | LATE with survey weights |  | 2.968 |  |  |  |  | 1041 | 1.205*** | 1.205 | regression_coefficient | points | 0.123 |  |  | *** |  |  | p. 71 ✓ “Used AI 1.205∗∗∗ (0.123)” |  |
| est_T1_GRADE_Full_7 | robustness | Table S24, panel Panel A: Second stage, col Email Score (4), row Used AI | LATE with controls |  | 2.803 |  |  |  |  | 1027 | 1.257*** | 1.257 | regression_coefficient | points | 0.122 |  |  | *** |  |  | p. 72 ✓ “Used AI 1.257∗∗∗ (0.122)” |  |

*Why est_T1_GRADE_Full_1 is the main estimate:* The specification the results section quotes as its primary analysis (2SLS LATE model for full sample).

### E_T1_GRADE_Freq — In Email task, Treatment group versus Control group on Answer quality, for Frequent AI user.

*No estimate mapped.*

### E_T1_GRADE_Infreq — In Email task, Treatment group versus Control group on Answer quality, for Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_Infreq_1 | main | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI | 2SLS estimating LATE for infrequent users |  | 3.07 |  |  |  |  | 1041 | 1.334*** | 1.334 | regression_coefficient | points | 0.158 |  |  | *** |  |  | p. 34 ✓ “Used AI 1.334∗∗∗ (0.158)” |  |
| est_T1_GRADE_Infreq_2 | robustness | Table S20, col Email Score (4), row Treatment | ITT effect for infrequent users |  | 3.112 |  |  |  |  | 1041 | 0.819*** | 0.819 | regression_coefficient | points | 0.097 |  |  | *** |  |  | p. 69 ✓ “Treatment 0.819∗∗∗ (0.097)” |  |

*Why est_T1_GRADE_Infreq_1 is the main estimate:* Main 2SLS interaction model effect at baseline (infrequent user)

### E_T1_GRADE_FreqVsInfreq — In Email task, Treatment group versus Control group on Answer quality, for Frequent AI user vs Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_FreqVsInfreq_1 | main | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user | 2SLS LATE interaction |  |  |  |  |  |  |  | 0.006 | 0.006 | interaction | points | 0.27 |  |  |  |  |  | p. 34 ✓ “Used AI × Frequent AI user 17” |  |
| est_T1_GRADE_FreqVsInfreq_2 | robustness | Table S20, col Email Score (4), row Treatment x GPT frequent | ITT interaction |  |  |  |  |  |  |  | 0.108 | 0.108 | interaction | points | 0.179 |  |  |  |  |  | p. 69 ✓ “Treatment x GPT frequent 0.108 (0.179)” |  |

*Why est_T1_GRADE_FreqVsInfreq_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_GRADE_Female — In Email task, Treatment group versus Control group on Answer quality, for Female.

*No estimate mapped.*

### E_T1_GRADE_Male — In Email task, Treatment group versus Control group on Answer quality, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_Male_1 | main | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI | 2SLS estimating LATE for males |  | 2.877 |  |  |  |  | 1041 | 1.405*** | 1.405 | regression_coefficient | points | 0.151 |  |  | *** |  |  | p. 35 ✓ “Used AI 1.405∗∗∗ (0.151)” |  |
| est_T1_GRADE_Male_2 | robustness | Table S20, col Email Score (4), row Treatment | ITT effect for males |  | 3.0 |  |  |  |  | 1041 | 0.926*** | 0.926 | regression_coefficient | points | 0.098 |  |  | *** |  |  | p. 69 ✓ “Treatment 0.926∗∗∗ (0.098)” |  |
| est_T1_GRADE_Male_3 | robustness | Table S21, col Email Score (4), row Treatment | ITT with survey weights for males |  | 3.024 |  |  |  |  | 1041 | 0.863*** | 0.863 | regression_coefficient | points | 0.096 |  |  | *** |  |  | p. 70 ✓ “Treatment 0.863∗∗∗ (0.096)” |  |

*Why est_T1_GRADE_Male_1 is the main estimate:* Main 2SLS interaction model effect at baseline (male)

### E_T1_GRADE_FemaleVsMale — In Email task, Treatment group versus Control group on Answer quality, for Female vs Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_FemaleVsMale_1 | main | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female | 2SLS LATE interaction |  |  |  |  |  |  |  | -0.441 | -0.441 | interaction | points | 0.26 |  |  |  |  |  | p. 35 ✓ “Used AI × Female -0.441 (0.260)” |  |
| est_T1_GRADE_FemaleVsMale_2 | robustness | Table S20, col Email Score (4), row Treatment x Female | ITT interaction |  |  |  |  |  |  |  | -0.270 | -0.27 | interaction | points | 0.173 |  |  |  |  |  | p. 69 ✓ “Treatment x Female -0.270 (0.173)” |  |
| est_T1_GRADE_FemaleVsMale_3 | robustness | Table S21, col Email Score (4), row Treatment x Female | ITT interaction with survey weights |  |  |  |  |  |  |  | -0.198 | -0.198 | interaction | points | 0.184 |  |  |  |  |  | p. 70 ✓ “Treatment x Female -0.198 (0.184)” |  |

*Why est_T1_GRADE_FemaleVsMale_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_GRADE_Under40 — In Email task, Treatment group versus Control group on Answer quality, for Under 40.

*No estimate mapped.*

### E_T1_GRADE_40Plus — In Email task, Treatment group versus Control group on Answer quality, for 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_40Plus_1 | main | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI | 2SLS estimating LATE for age 40+ |  | 3.036 |  |  |  |  | 1041 | 1.218*** | 1.218 | regression_coefficient | points | 0.184 |  |  | *** |  |  | p. 36 ✓ “Used AI 1.218∗∗∗ (0.184)” |  |

*Why est_T1_GRADE_40Plus_1 is the main estimate:* Main 2SLS interaction model effect at baseline (40+)

### E_T1_GRADE_Under40Vs40Plus — In Email task, Treatment group versus Control group on Answer quality, for Under 40 vs 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_Under40Vs40Plus_1 | main | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 | 2SLS LATE interaction |  |  |  |  |  |  |  | 0.079 | 0.079 | interaction | points | 0.246 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 36.034 61” |  |

*Why est_T1_GRADE_Under40Vs40Plus_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_GRADE_Degree — In Email task, Treatment group versus Control group on Answer quality, for Degree.

*No estimate mapped.*

### E_T1_GRADE_NoDegree — In Email task, Treatment group versus Control group on Answer quality, for No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_NoDegree_1 | main | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI | 2SLS estimating LATE for respondents with no degree |  | 2.896 |  |  |  |  | 1027 | 1.094*** | 1.094 | regression_coefficient | points | 0.27 |  |  | *** |  |  | p. 37 ✓ “Used AI 1.094∗∗∗ (0.270)” |  |
| est_T1_GRADE_NoDegree_2 | robustness | Table S20, col Email Score (4), row Treatment | ITT effect for respondents with no degree |  | 2.936 |  |  |  |  | 1027 | 0.728*** | 0.728 | regression_coefficient | points | 0.178 |  |  | *** |  |  | p. 69 ✓ “Treatment 0.728∗∗∗ (0.178)” |  |
| est_T1_GRADE_NoDegree_3 | robustness | Table S21, col Email Score (4), row Treatment | ITT with survey weights for respondents with no degree |  | 2.961 |  |  |  |  | 1027 | 0.683*** | 0.683 | regression_coefficient | points | 0.157 |  |  | *** |  |  | p. 70 ✓ “Treatment 0.683∗∗∗ (0.157)” |  |

*Why est_T1_GRADE_NoDegree_1 is the main estimate:* Main 2SLS interaction model effect at baseline (no degree)

### E_T1_GRADE_DegreeVsNoDegree — In Email task, Treatment group versus Control group on Answer quality, for Degree vs No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_DegreeVsNoDegree_1 | main | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree | 2SLS LATE interaction |  |  |  |  |  |  |  | 0.215 | 0.215 | interaction | points | 0.303 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree 0.215 (0.303)” |  |
| est_T1_GRADE_DegreeVsNoDegree_2 | robustness | Table S20, col Email Score (4), row Treatment x Uni | ITT interaction |  |  |  |  |  |  |  | 0.146 | 0.146 | interaction | points | 0.2 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni 0.146 (0.200)” |  |
| est_T1_GRADE_DegreeVsNoDegree_3 | robustness | Table S21, col Email Score (4), row Treatment x Uni | ITT interaction with survey weights |  |  |  |  |  |  |  | 0.174 | 0.174 | interaction | points | 0.184 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni 0.174 (0.184)” |  |

*Why est_T1_GRADE_DegreeVsNoDegree_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_GRADE_Professional — In Email task, Treatment group versus Control group on Answer quality, for Professional.

*No estimate mapped.*

### E_T1_GRADE_NonProfessional — In Email task, Treatment group versus Control group on Answer quality, for Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_NonProfessional_1 | main | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI | 2SLS estimating LATE for non-professionals |  | 2.891 |  |  |  |  | 1041 | 1.324*** | 1.324 | regression_coefficient | points | 0.222 |  |  | *** |  |  | p. 38 ✓ “Used AI 1.324∗∗∗ (0.222)” |  |
| est_T1_GRADE_NonProfessional_2 | robustness | Table S20, col Email Score (4), row Treatment | ITT effect for non-professionals |  | 2.978 |  |  |  |  | 1041 | 0.851*** | 0.851 | regression_coefficient | points | 0.141 |  |  | *** |  |  | p. 69 ✓ “Treatment 0.851∗∗∗ (0.141)” |  |
| est_T1_GRADE_NonProfessional_3 | robustness | Table S21, col Email Score (4), row Treatment | ITT with survey weights for non-professionals |  | 3.019 |  |  |  |  | 1041 | 0.803*** | 0.803 | regression_coefficient | points | 0.134 |  |  | *** |  |  | p. 70 ✓ “Treatment 0.803∗∗∗ (0.134)” |  |

*Why est_T1_GRADE_NonProfessional_1 is the main estimate:* Main 2SLS interaction model effect at baseline (non-professional)

### E_T1_GRADE_ProfVsNonProf — In Email task, Treatment group versus Control group on Answer quality, for Professional vs Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_ProfVsNonProf_1 | main | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional | 2SLS LATE interaction |  |  |  |  |  |  |  | -0.095 | -0.095 | interaction | points | 0.266 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional -0.095 (0.266)” |  |
| est_T1_GRADE_ProfVsNonProf_2 | robustness | Table S20, col Email Score (4), row Treatment x Professional | ITT interaction |  |  |  |  |  |  |  | -0.021 | -0.021 | interaction | points | 0.172 |  |  |  |  |  | p. 69 ✓ “Treatment x Professional −7.522 −36.356 11.975” |  |
| est_T1_GRADE_ProfVsNonProf_3 | robustness | Table S21, col Email Score (4), row Treatment x Professional | ITT interaction with survey weights |  |  |  |  |  |  |  | 0.004 | 0.004 | interaction | points | 0.169 |  |  |  |  |  | p. 70 ✓ “Treatment x Professional 0.004 (0.169)” |  |

*Why est_T1_GRADE_ProfVsNonProf_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_GRADE_Under50Vs50Plus — In Email task, Treatment group versus Control group on Answer quality, for Under 50 vs 50+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_Under50Vs50Plus_1 | main | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 | 2SLS LATE interaction |  |  |  |  |  |  |  | 0.241 | 0.241 | interaction | points | 0.379 |  |  |  |  |  | p. 73 ✓ “Used AI × Under 50 115.879” |  |
| est_T1_GRADE_Under50Vs50Plus_2 | robustness | Table S20, col Email Score (4), row Treatment × Under 50 | ITT interaction |  |  |  |  |  |  |  | 0.381 | 0.381 | interaction | points | 0.201 |  |  |  |  |  | p. 69 ✓ “Treatment × Under 50 35.910 25.498 −1” |  |
| est_T1_GRADE_Under50Vs50Plus_3 | robustness | Table S21, col Email Score (4), row Treatment × Under 50 | ITT interaction with survey weights |  |  |  |  |  |  |  | 0.372 | 0.372 | interaction | points | 0.235 |  |  |  |  |  | p. 70 ✓ “Treatment × Under 50 49.422 33” |  |

*Why est_T1_GRADE_Under50Vs50Plus_1 is the main estimate:* Main 2SLS interaction coefficient

### E_T1_GRADE_Complier — In Email task, Treatment group versus Control group on Answer quality, for Complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_Complier_1 | main | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Score (4), row Treatment | Unconditional treatment effects excluding non-compliers |  | 3.147 |  |  |  |  | 870 | 1.061*** | 1.061 | regression_coefficient | points | 0.084 |  |  | *** |  |  | p. 68 ✓ “Treatment 1.061∗∗∗ (0.084)” |  |

*Why est_T1_GRADE_Complier_1 is the main estimate:* Only estimate of the effect specifically estimated on the sub-sample of compliers without instrumenting

### E_T1_GRADE_NonComplier — In Email task, Treatment group versus Control group on Answer quality, for Non-complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_GRADE_NonComplier_1 | main | Table S19, panel Panel B: Interaction treatment x compliance, col Email Score (4), row Treatment | Interaction treatment x compliance (baseline effect for non-compliers) |  | 3.147 |  |  |  |  | 1041 | -0.063 | -0.063 | regression_coefficient | points | 0.123 |  |  |  |  |  | p. 68 ✓ “Treatment -0.063 (0.123)” |  |

*Why est_T1_GRADE_NonComplier_1 is the main estimate:* Only estimate of the effect specifically for non-compliers

### E_T1_GRADE_ComplierVsNonComplier — In Email task, Treatment group versus Control group on Answer quality, for Complier vs Non-complier.

*No estimate mapped.*

### E_T1_GRADE_Mobile — In Email task, Treatment group versus Control group on Answer quality, for Mobile device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_GRADE_Mobile | main | Table S12, panel Email, row Mean score (SD) | Comparison of mean levels for mobile device users |  | 3.1 | 1.2 |  | 3.9 | 1.4 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 3.1 (1.2) \| 3.1 (1.2) \| 3.9 (1.4) \| 3.9 (1.4)” |  |

*Why EST_E_T1_GRADE_Mobile is the main estimate:* Only estimate for this subgroup.

### E_T1_GRADE_OtherDevice — In Email task, Treatment group versus Control group on Answer quality, for Other device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_GRADE_OtherDevice | main | Table S12, panel Email, row Mean score (SD) | Comparison of mean levels for other device users |  | 3.1 | 1.2 |  | 3.9 | 1.4 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 3.1 (1.2) \| 3.1 (1.2) \| 3.9 (1.4) \| 3.9 (1.4)” |  |

*Why EST_E_T1_GRADE_OtherDevice is the main estimate:* Only estimate for this subgroup.

### E_T1_GRADE_InterCoder — In Email task, Treatment group versus Control group on Answer quality, for inter-coder subsample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_GRADE_InterCoder_GPT4 | main | Table S10, col Email ∆, row GPT-4 | GPT-4 evaluation of inter-coder subsample | 49 | 3.3 | 1.3 | 51 | 4.1 | 1.3 | 100 | 0.8 | 0.8 | mean_difference |  |  |  |  |  |  |  | p. 40 ✓ “GPT-4 \| 3.3 \| 4.1 \| 0.8 \| 2.4 \| 2.9 \| 0.5 \| 2.1 \| 3.5 \| 1.4” |  |
| EST_E_T1_GRADE_InterCoder_R1 | robustness | Table S10, col Email ∆, row R1 | Human coder 1 evaluation of inter-coder subsample | 49 | 3.1 | 1.0 | 51 | 4.0 | 1.2 | 100 | 0.9 | 0.9 | mean_difference |  |  |  |  |  |  |  | p. 40 ✓ “R1 \| 3.1 \| 4.0 \| 0.9 \| 2.8 \| 3.1 \| 0.3 \| 2.4 \| 3.5 \| 1.1” |  |
| EST_E_T1_GRADE_InterCoder_R2 | robustness | Table S10, col Email ∆, row R2 | Human coder 2 evaluation of inter-coder subsample | 49 | 3.4 | 1.2 | 51 | 4.3 | 1.1 | 100 | 0.9 | 0.9 | mean_difference |  |  |  |  |  |  |  | p. 40 ✓ “R2 \| 3.4 \| 4.3 \| 0.9 \| 2.7 \| 3.3 \| 0.6 \| 2.3 \| 3.8 \| 1.5” |  |

*Why EST_E_T1_GRADE_InterCoder_GPT4 is the main estimate:* GPT-4 is the main method of grading used throughout the paper.

### E_T1_CV_Full — In Email task, Treatment group versus Control group on Coefficient of variation of the grades, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_CV_Full | main | Table 2, col CV Treated / CV Control, row Email | F-test for equality of coefficient of variation |  | 38.344 |  |  | 36.227 |  |  |  |  | other |  |  |  | 0.098 | 0.098 | 1.120 |  | p. 15 ✓ “Email \| 36.227 \| 38.344 \| 1.120 \| 0.098” |  |

*Why EST_E_T1_CV_Full is the main estimate:* Only estimate of variance contrast for this task in main text.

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
| EST_E_T1_USE_Full | main | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment | First stage regression |  |  |  |  |  |  | 1041 | 0.666*** | 0.666 | regression_coefficient |  | 0.022 |  |  |  |  |  | p. 34 ✓ “Treatment \| 0.666∗∗∗ \| 0.668∗∗∗ \| 0.631∗∗∗ \| 0.666∗∗∗ \| 0.668∗∗∗ \| 0.631∗∗∗” |  |

*Why EST_E_T1_USE_Full is the main estimate:* Main first-stage regression evaluating treatment effect on AI use compliance.

### E_T1_USE_FreqVsInfreq — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Frequent AI user vs Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_USE_FreqVsInfreq | main | Table S2, panel Panel B: First stage, col Email Time (1), row Treatment × Frequent AI user | First stage interaction model |  |  |  |  |  |  | 1041 | 0.077 | 0.077 | interaction |  | 0.047 |  |  |  |  |  | p. 34 ✓ “Treatment × Frequent AI user \| 0.077 \| 0.051 \| 0.057 \| 0.077 \| 0.051 \| 0.057” |  |

*Why EST_E_T1_USE_FreqVsInfreq is the main estimate:* Only estimate of this interaction.

### E_T1_USE_FemaleVsMale — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Female vs Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_USE_FemaleVsMale | main | Table S3, panel Panel B: First stage, col Email Time (1), row Treatment × Female | First stage interaction model |  |  |  |  |  |  | 1041 | 0.021 | 0.021 | interaction |  | 0.048 |  |  |  |  |  | p. 35 ✓ “Treatment × Female \| 0.021 \| -0.037 \| -0.008 \| 0.021 \| -0.037 \| -0.008” |  |

*Why EST_E_T1_USE_FemaleVsMale is the main estimate:* Only estimate of this interaction.

### E_T1_USE_Under40Vs40Plus — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 40 vs 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_USE_Under40Vs40Plus | main | Table S4, panel Panel B: First stage, col Email Time (1), row Treatment × Under 40 | First stage interaction model |  |  |  |  |  |  | 1041 | 0.054 | 0.054 | interaction |  | 0.044 |  |  |  |  |  | p. 36 ✓ “Treatment × Under 40 \| 0.054 \| 0.052 \| 0.106∗ \| 0.054 \| 0.052 \| 0.106∗” |  |

*Why EST_E_T1_USE_Under40Vs40Plus is the main estimate:* Only estimate of this interaction.

### E_T1_USE_DegreeVsNoDegree — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Degree vs No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_USE_DegreeVsNoDegree | main | Table S5, panel Panel B: First stage, col Email Time (1), row Treatment × Degree | First stage interaction model |  |  |  |  |  |  | 1027 | 0.002 | 0.002 | interaction |  | 0.055 |  |  |  |  |  | p. 37 ✓ “Treatment × Degree \| 0.002 \| -0.020 \| 0.048 \| 0.002 \| -0.020 \| 0.048” |  |

*Why EST_E_T1_USE_DegreeVsNoDegree is the main estimate:* Only estimate of this interaction.

### E_T1_USE_ProfVsNonProf — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Professional vs Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_USE_ProfVsNonProf | main | Table S6, panel Panel B: First stage, col Email Time (1), row Treatment × Professional | First stage interaction model |  |  |  |  |  |  | 1041 | 0.033 | 0.033 | interaction |  | 0.048 |  |  |  |  |  | p. 38 ✓ “Treatment × Professional \| 0.033 \| 0.033 \| -0.040 \| 0.033 \| 0.033 \| -0.040” |  |

*Why EST_E_T1_USE_ProfVsNonProf is the main estimate:* Only estimate of this interaction.

### E_T1_USE_Under50Vs50Plus — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 50 vs 50+.

*No estimate mapped.*

### E_T1_USE_Mobile — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Mobile device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_USE_Mobile | main | Table S12, panel Email, row AI: Yes | Compliance proportion comparison for mobile device |  | 5 |  |  | 75 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 42 ✓ “AI: Yes \| 19 (5%) \| 22 (15%) \| 258 (75%) \| 116 (73%)” |  |

*Why EST_E_T1_USE_Mobile is the main estimate:* Only estimate of compliance rate for this subgroup.

### E_T1_USE_OtherDevice — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for Other device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_USE_OtherDevice | main | Table S12, panel Email, row AI: Yes | Compliance proportion comparison for other device |  | 15 |  |  | 73 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 42 ✓ “AI: Yes \| 19 (5%) \| 22 (15%) \| 258 (75%) \| 116 (73%)” |  |

*Why EST_E_T1_USE_OtherDevice is the main estimate:* Only estimate of compliance rate for this subgroup.

### E_T1_USE_Age15_35 — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for 15 - 35.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_USE_Age15_35 | main | Table S16, panel Email, row 15 - 35 | Compliance proportion comparison |  | 12 |  |  | 84 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 53 ✓ “15 - 35 \| 186 (88%) \| 26 (12%) \| 159 (84%) \| 31 (16%)” |  |

*Why EST_E_T1_USE_Age15_35 is the main estimate:* Only estimate of compliance rate for this subgroup.

### E_T1_USE_Age36_50 — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for 36 - 50.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_USE_Age36_50 | main | Table S16, panel Email, row 36 - 50 | Compliance proportion comparison |  | 5 |  |  | 75 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 53 ✓ “36 - 50 \| 219 (95%) \| 12 (5%) \| 163 (75%) \| 53 (25%)” |  |

*Why EST_E_T1_USE_Age36_50 is the main estimate:* Only estimate of compliance rate for this subgroup.

### E_T1_USE_Age51Plus — In Email task, Treatment group versus Control group on Use of ChatGPT (compliance), for 51+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_USE_Age51Plus | main | Table S16, panel Email, row 51+ | Compliance proportion comparison |  | 3 |  |  | 53 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 53 ✓ “51+ \| 91 (97%) \| 3 (3%) \| 52 (53%) \| 46 (47%)” |  |

*Why EST_E_T1_USE_Age51Plus is the main estimate:* Only estimate of compliance rate for this subgroup.

### E_T1_TURNITIN_Full — In Email task, Treatment group versus Control group on Turnitin AI detection score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T1_TURNITIN_Full | main | Table S17, col Email Treat. / Email Control, row Mean | Mean AI detection score level comparison |  | 86.7 |  |  | 97.8 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 53 ✓ “Mean \| 97.8 \| 86.7 \| 25.2 \| 0.0 \| 13.5 \| 0.0” |  |

*Why EST_E_T1_TURNITIN_Full is the main estimate:* Only overall estimate of AI detection score difference.

### E_T2_TIME_Full — In Assessment task, Treatment group versus Control group on Time spent, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T2_TIME_Full | main | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI | 2SLS (LATE) regression |  |  |  |  |  |  | 1041 | -234.902*** | -234.902 | regression_coefficient |  | 18.99 |  |  |  |  |  | p. 34 ✓ “Used AI \| -134.010∗∗∗ \| -234.902∗∗∗ \| -101.230∗∗∗ \| 1.262∗∗∗ \| 0.645∗∗∗ \| 2.137∗∗∗” | p. 13 ✓ “Predicted time savings range between 101 and 235 seconds” |

*Why EST_E_T2_TIME_Full is the main estimate:* 2SLS estimate in main regression table matching Figure 3.

### E_T2_TIME_Freq — In Assessment task, Treatment group versus Control group on Time spent, for Frequent AI user.

*No estimate mapped.*

### E_T2_TIME_Infreq — In Assessment task, Treatment group versus Control group on Time spent, for Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T2_TIME_Infreq | main | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI | 2SLS interaction model base term |  |  |  |  |  |  | 1041 | -230.298*** | -230.298 | regression_coefficient |  | 24.29 |  |  |  |  |  | p. 34 ✓ “Used AI \| -139.413∗∗∗ \| -230.298∗∗∗ \| -95.276∗∗∗ \| 1.334∗∗∗ \| 0.459∗∗∗ \| 2.000∗∗∗” |  |

*Why EST_E_T2_TIME_Infreq is the main estimate:* Baseline interaction term providing effect for infrequent users.

### E_T2_TIME_FreqVsInfreq — In Assessment task, Treatment group versus Control group on Time spent, for Frequent AI user vs Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T2_TIME_FreqVsInfreq | main | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user | 2SLS interaction model |  |  |  |  |  |  | 1041 | -19.931 | -19.931 | interaction |  | 42.51 |  |  |  |  |  | p. 34 ✓ “Used AI × Frequent AI user \| 17.484 \| -19.931 \| -17.493 \| 0.006 \| 0.623∗∗ \| 0.596∗” |  |

*Why EST_E_T2_TIME_FreqVsInfreq is the main estimate:* Only estimate of interaction for this outcome.

### E_T2_TIME_Female — In Assessment task, Treatment group versus Control group on Time spent, for Female.

*No estimate mapped.*

### E_T2_TIME_Male — In Assessment task, Treatment group versus Control group on Time spent, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T2_TIME_Male | main | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI | 2SLS interaction model base term |  |  |  |  |  |  | 1041 | -245.248*** | -245.248 | regression_coefficient |  | 22.665 |  |  |  |  |  | p. 35 ✓ “Used AI \| -141.754∗∗∗ \| -245.248∗∗∗ \| -121.829∗∗∗ \| 1.405∗∗∗ \| 0.659∗∗∗ \| 2.091∗∗∗” |  |

*Why EST_E_T2_TIME_Male is the main estimate:* Baseline interaction term providing effect for male respondents.

### E_T2_TIME_FemaleVsMale — In Assessment task, Treatment group versus Control group on Time spent, for Female vs Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T2_TIME_FemaleVsMale | main | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female | 2SLS interaction model |  |  |  |  |  |  | 1041 | 33.796 | 33.796 | interaction |  | 41.507 |  |  |  |  |  | p. 35 ✓ “Used AI × Female \| 23.157 \| 33.796 \| 64.484 \| -0.441 \| -0.045 \| 0.137” |  |

*Why EST_E_T2_TIME_FemaleVsMale is the main estimate:* Only estimate of interaction for this outcome.

### E_T2_TIME_Under40 — In Assessment task, Treatment group versus Control group on Time spent, for Under 40.

*No estimate mapped.*

### E_T2_TIME_40Plus — In Assessment task, Treatment group versus Control group on Time spent, for 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T2_TIME_40Plus | main | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI | 2SLS interaction model base term |  |  |  |  |  |  | 1041 | -268.751*** | -268.751 | regression_coefficient |  | 28.516 |  |  |  |  |  | p. 36 ✓ “Used AI \| -153.773∗∗∗ \| -268.751∗∗∗ \| -103.761∗∗∗ \| 1.218∗∗∗ \| 0.653∗∗∗ \| 2.267∗∗∗” |  |

*Why EST_E_T2_TIME_40Plus is the main estimate:* Baseline interaction term providing effect for respondents 40+.

### E_T2_TIME_Under40Vs40Plus — In Assessment task, Treatment group versus Control group on Time spent, for Under 40 vs 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T2_TIME_Under40Vs40Plus | main | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 | 2SLS interaction model |  |  |  |  |  |  | 1041 | 61.717 | 61.717 | interaction |  | 38.146 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40 \| 36.034 \| 61.717 \| 3.525 \| 0.079 \| -0.010 \| -0.229” |  |

*Why EST_E_T2_TIME_Under40Vs40Plus is the main estimate:* Only estimate of interaction for this outcome.

### E_T2_TIME_Degree — In Assessment task, Treatment group versus Control group on Time spent, for Degree.

*No estimate mapped.*

### E_T2_TIME_NoDegree — In Assessment task, Treatment group versus Control group on Time spent, for No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T2_TIME_NoDegree | main | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI | 2SLS interaction model base term |  |  |  |  |  |  | 1027 | -191.893*** | -191.893 | regression_coefficient |  | 41.054 |  |  |  |  |  | p. 37 ✓ “Used AI \| -124.111∗∗∗ \| -191.893∗∗∗ \| -91.311∗ \| 1.094∗∗∗ \| 0.626∗∗ \| 2.248∗∗∗” |  |

*Why EST_E_T2_TIME_NoDegree is the main estimate:* Baseline interaction term providing effect for respondents without a degree.

### E_T2_TIME_DegreeVsNoDegree — In Assessment task, Treatment group versus Control group on Time spent, for Degree vs No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T2_TIME_DegreeVsNoDegree | main | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree | 2SLS interaction model |  |  |  |  |  |  | 1027 | -55.758 | -55.758 | interaction |  | 46.408 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree \| -11.028 \| -55.758 \| -14.318 \| 0.215 \| 0.037 \| -0.122” |  |

*Why EST_E_T2_TIME_DegreeVsNoDegree is the main estimate:* Only estimate of interaction for this outcome.

### E_T2_TIME_Professional — In Assessment task, Treatment group versus Control group on Time spent, for Professional.

*No estimate mapped.*

### E_T2_TIME_NonProfessional — In Assessment task, Treatment group versus Control group on Time spent, for Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T2_TIME_NonProfessional | main | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI | 2SLS interaction model base term |  |  |  |  |  |  | 1041 | -205.098*** | -205.098 | regression_coefficient |  | 34.547 |  |  |  |  |  | p. 38 ✓ “Used AI \| -131.182∗∗∗ \| -205.098∗∗∗ \| -109.294∗∗∗ \| 1.324∗∗∗ \| 0.604∗∗∗ \| 2.161∗∗∗” |  |

*Why EST_E_T2_TIME_NonProfessional is the main estimate:* Baseline interaction term providing effect for non-professionals.

### E_T2_TIME_ProfVsNonProf — In Assessment task, Treatment group versus Control group on Time spent, for Professional vs Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T2_TIME_ProfVsNonProf | main | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional | 2SLS interaction model |  |  |  |  |  |  | 1041 | -43.670 | -43.67 | interaction |  | 41.413 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048” |  |

*Why EST_E_T2_TIME_ProfVsNonProf is the main estimate:* Only estimate of interaction for this outcome.

### E_T2_TIME_Under50Vs50Plus — In Assessment task, Treatment group versus Control group on Time spent, for Under 50 vs 50+.

*No estimate mapped.*

### E_T2_TIME_Complier — In Assessment task, Treatment group versus Control group on Time spent, for Complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_time_complier_main | main | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Ass. Time (2), row Treatment | ITT on compliers, excluding non-compliers |  |  |  |  |  |  | 872 | -211.197*** | -211.197 | regression_coefficient | seconds | 13.946 |  |  | *** |  |  | p. 68 ✓ “-211.197*** (13.946)” |  |

*Why est_t2_time_complier_main is the main estimate:* Only estimate for this subgroup.

### E_T2_TIME_NonComplier — In Assessment task, Treatment group versus Control group on Time spent, for Non-complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_time_noncomplier_main | main | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Time (2), row Treatment | ITT for non-compliers (AI Use = 0) |  |  |  |  |  |  | 1041 | -44.803* | -44.803 | regression_coefficient | seconds | 19.457 |  |  | * |  |  | p. 68 ✓ “-44.803* (19.457)” |  |

*Why est_t2_time_noncomplier_main is the main estimate:* Only estimate for this subgroup.

### E_T2_TIME_ComplierVsNonComplier — In Assessment task, Treatment group versus Control group on Time spent, for Complier vs Non-complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_time_compliervsnoncomplier_main | main | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Time (2), row Treatment x AI Use | Interaction of ITT and compliance status |  |  |  |  |  |  | 1041 | -17.611 | -17.611 | interaction | seconds | 43.225 |  |  |  |  |  | p. 68 ✓ “-17.611 (43.225)” |  |

*Why est_t2_time_compliervsnoncomplier_main is the main estimate:* Only estimate for this subgroup.

### E_T2_TIME_Mobile — In Assessment task, Treatment group versus Control group on Time spent, for Mobile device.

*No estimate mapped.*

### E_T2_GRADE_Full — In Assessment task, Treatment group versus Control group on Answer quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_full_main | main | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI | 2SLS LATE estimation |  |  |  |  |  |  | 1041 | 0.645*** | 0.645 | regression_coefficient | points | 0.095 |  |  | *** |  |  | p. 34 ✓ “0.645*** (0.095)” | p. 13 ✓ “boosted scores in the assessment task by only 0.65 points (0.61 SD)” |
| est_t2_grade_full_rob1 | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Ass. Score (5), row Treatment | ITT estimation |  |  |  |  |  |  | 1041 | 0.431*** | 0.431 | regression_coefficient | points | 0.064 |  |  | *** |  |  | p. 68 ✓ “0.431*** (0.064)” |  |
| est_t2_grade_full_rob2 | robustness | Table S21, col Ass. Score (5), row Treatment | ITT analysis with weights |  |  |  |  |  |  | 1041 | 0.446*** | 0.446 | regression_coefficient | points | 0.064 |  |  | *** |  |  | p. 70 ✓ “0.446*** (0.064)” |  |
| est_t2_grade_full_rob3 | robustness | Table S22, col Ass. Score (5), row Treatment | ITT analysis with controls |  |  |  |  |  |  | 1027 | 0.436*** | 0.436 | regression_coefficient | points | 0.064 |  |  | *** |  |  | p. 71 ✓ “0.436*** (0.064)” |  |
| est_t2_grade_full_rob4 | robustness | Table S23, panel Panel A: Second stage, col Ass. Score (5), row Used AI | LATE analysis with weights |  |  |  |  |  |  | 1041 | 0.640*** | 0.64 | regression_coefficient | points | 0.092 |  |  | *** |  |  | p. 71 ✓ “0.640*** (0.092)” |  |
| est_t2_grade_full_rob5 | robustness | Table S24, panel Panel A: Second stage, col Ass. Score (5), row Used AI | LATE analysis with controls |  |  |  |  |  |  | 1027 | 0.652*** | 0.652 | regression_coefficient | points | 0.095 |  |  | *** |  |  | p. 72 ✓ “0.652*** (0.095)” |  |

*Why est_t2_grade_full_main is the main estimate:* Preferred 2SLS estimate in the main text.

### E_T2_GRADE_Freq — In Assessment task, Treatment group versus Control group on Answer quality, for Frequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_freq_main | main | text | LATE for Frequent AI user |  |  |  |  |  |  |  |  | 1.082 | regression_coefficient | points |  |  |  |  |  |  | p. 16 ✓ “0.459 points compared to 1.082 points in the assessment task... see Table S2.” |  |

*Why est_t2_grade_freq_main is the main estimate:* Only estimate for this subgroup.

### E_T2_GRADE_Infreq — In Assessment task, Treatment group versus Control group on Answer quality, for Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_infreq_main | main | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI | LATE for Infrequent AI user |  |  |  |  |  |  | 1041 | 0.459*** | 0.459 | regression_coefficient | points | 0.122 |  |  | *** |  |  | p. 34 ✓ “0.459*** (0.122)” | p. 16 ✓ “0.459 points compared to 1.082 points in the assessment task... see Table S2.” |

*Why est_t2_grade_infreq_main is the main estimate:* Only estimate for this subgroup.

### E_T2_GRADE_FreqVsInfreq — In Assessment task, Treatment group versus Control group on Answer quality, for Frequent AI user vs Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_freqvsinfreq_main | main | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user | Interaction of LATE and frequent AI user |  |  |  |  |  |  | 1041 | 0.623** | 0.623 | interaction | points | 0.214 |  |  | ** |  |  | p. 34 ✓ “0.623** (0.214)” |  |
| est_t2_grade_freqvsinfreq_rob1 | robustness | Table S20, col Ass. Score (5), row Treatment x GPT frequent | Interaction of ITT and frequent AI user |  |  |  |  |  |  | 1041 | 0.446*** | 0.446 | interaction | points | 0.141 |  |  | *** |  |  | p. 69 ✓ “0.446*** (0.141)” |  |

*Why est_t2_grade_freqvsinfreq_main is the main estimate:* Preferred 2SLS interaction estimate in the main text.

### E_T2_GRADE_Female — In Assessment task, Treatment group versus Control group on Answer quality, for Female.

*No estimate mapped.*

### E_T2_GRADE_Male — In Assessment task, Treatment group versus Control group on Answer quality, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_male_main | main | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI | LATE for Male (Female=0) |  |  |  |  |  |  | 1041 | 0.659*** | 0.659 | regression_coefficient | points | 0.113 |  |  | *** |  |  | p. 35 ✓ “0.659*** (0.113)” |  |

*Why est_t2_grade_male_main is the main estimate:* Only estimate for this subgroup.

### E_T2_GRADE_FemaleVsMale — In Assessment task, Treatment group versus Control group on Answer quality, for Female vs Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_femalevsmale_main | main | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female | Interaction of LATE and Female |  |  |  |  |  |  | 1041 | -0.045 | -0.045 | interaction | points | 0.208 |  |  |  |  |  | p. 35 ✓ “-0.045 (0.208)” |  |
| est_t2_grade_femalevsmale_rob1 | robustness | Table S20, col Ass. Score (5), row Treatment x Female | Interaction of ITT and Female |  |  |  |  |  |  | 1041 | -0.053 | -0.053 | interaction | points | 0.137 |  |  |  |  |  | p. 69 ✓ “-0.053 (0.137)” |  |
| est_t2_grade_femalevsmale_rob2 | robustness | Table S21, col Ass. Score (5), row Treatment x Female | Interaction of ITT and Female with weights |  |  |  |  |  |  | 1041 | -0.050 | -0.05 | interaction | points | 0.144 |  |  |  |  |  | p. 70 ✓ “-0.050 (0.144)” |  |

*Why est_t2_grade_femalevsmale_main is the main estimate:* Preferred 2SLS interaction estimate in the main text.

### E_T2_GRADE_Under40 — In Assessment task, Treatment group versus Control group on Answer quality, for Under 40.

*No estimate mapped.*

### E_T2_GRADE_40Plus — In Assessment task, Treatment group versus Control group on Answer quality, for 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_40plus_main | main | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI | LATE for 40+ (Under 40=0) |  |  |  |  |  |  | 1041 | 0.653*** | 0.653 | regression_coefficient | points | 0.142 |  |  | *** |  |  | p. 36 ✓ “0.653*** (0.142)” |  |

*Why est_t2_grade_40plus_main is the main estimate:* Only estimate for this subgroup.

### E_T2_GRADE_Under40Vs40Plus — In Assessment task, Treatment group versus Control group on Answer quality, for Under 40 vs 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_under40vs40plus_main | main | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 | Interaction of LATE and Under 40 |  |  |  |  |  |  | 1041 | -0.010 | -0.01 | interaction | points | 0.19 |  |  |  |  |  | p. 36 ✓ “-0.010 (0.190)” |  |

*Why est_t2_grade_under40vs40plus_main is the main estimate:* Only estimate for this interaction.

### E_T2_GRADE_Degree — In Assessment task, Treatment group versus Control group on Answer quality, for Degree.

*No estimate mapped.*

### E_T2_GRADE_NoDegree — In Assessment task, Treatment group versus Control group on Answer quality, for No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_nodegree_main | main | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI | LATE for No degree (Degree=0) |  |  |  |  |  |  | 1027 | 0.626** | 0.626 | regression_coefficient | points | 0.205 |  |  | ** |  |  | p. 37 ✓ “0.626** (0.205)” |  |

*Why est_t2_grade_nodegree_main is the main estimate:* Only estimate for this subgroup.

### E_T2_GRADE_DegreeVsNoDegree — In Assessment task, Treatment group versus Control group on Answer quality, for Degree vs No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_degreevsnodegree_main | main | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree | Interaction of LATE and Degree |  |  |  |  |  |  | 1027 | 0.037 | 0.037 | interaction | points | 0.232 |  |  |  |  |  | p. 37 ✓ “0.037 (0.232)” |  |
| est_t2_grade_degreevsnodegree_rob1 | robustness | Table S20, col Ass. Score (5), row Treatment x Uni | Interaction of ITT and Degree |  |  |  |  |  |  | 1027 | 0.012 | 0.012 | interaction | points | 0.159 |  |  |  |  |  | p. 69 ✓ “0.012 (0.159)” |  |
| est_t2_grade_degreevsnodegree_rob2 | robustness | Table S21, col Ass. Score (5), row Treatment x Uni | Interaction of ITT and Degree with weights |  |  |  |  |  |  | 1027 | -0.090 | -0.09 | interaction | points | 0.144 |  |  |  |  |  | p. 70 ✓ “-0.090 (0.144)” |  |

*Why est_t2_grade_degreevsnodegree_main is the main estimate:* Preferred 2SLS interaction estimate in the main text.

### E_T2_GRADE_Professional — In Assessment task, Treatment group versus Control group on Answer quality, for Professional.

*No estimate mapped.*

### E_T2_GRADE_NonProfessional — In Assessment task, Treatment group versus Control group on Answer quality, for Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_nonprofessional_main | main | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI | LATE for Non-professional (Professional=0) |  |  |  |  |  |  | 1041 | 0.604*** | 0.604 | regression_coefficient | points | 0.172 |  |  | *** |  |  | p. 38 ✓ “0.604*** (0.172)” |  |

*Why est_t2_grade_nonprofessional_main is the main estimate:* Only estimate for this subgroup.

### E_T2_GRADE_ProfVsNonProf — In Assessment task, Treatment group versus Control group on Answer quality, for Professional vs Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_profvsnonprof_main | main | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional | Interaction of LATE and Professional |  |  |  |  |  |  | 1041 | 0.050 | 0.05 | interaction | points | 0.206 |  |  |  |  |  | p. 38 ✓ “0.050 (0.206)” |  |
| est_t2_grade_profvsnonprof_rob1 | robustness | Table S20, col Ass. Score (5), row Treatment x Professional | Interaction of ITT and Professional |  |  |  |  |  |  | 1041 | 0.054 | 0.054 | interaction | points | 0.136 |  |  |  |  |  | p. 69 ✓ “0.054 (0.136)” |  |
| est_t2_grade_profvsnonprof_rob2 | robustness | Table S21, col Ass. Score (5), row Treatment x Professional | Interaction of ITT and Professional with weights |  |  |  |  |  |  | 1041 | 0.050 | 0.05 | interaction | points | 0.132 |  |  |  |  |  | p. 70 ✓ “0.050 (0.132)” |  |

*Why est_t2_grade_profvsnonprof_main is the main estimate:* Preferred 2SLS interaction estimate in the main text.

### E_T2_GRADE_Under50Vs50Plus — In Assessment task, Treatment group versus Control group on Answer quality, for Under 50 vs 50+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_under50vs50plus_main | main | Table S25, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 50 | Interaction of LATE and Under 50 |  |  |  |  |  |  | 1041 | 0.067 | 0.067 | interaction | points | 0.263 |  |  |  |  |  | p. 73 ✓ “0.067 (0.263)” |  |
| est_t2_grade_under50vs50plus_rob1 | robustness | Table S20, col Ass. Score (5), row Treatment × Under 50 | Interaction of ITT and Under 50 |  |  |  |  |  |  | 1041 | 0.110 | 0.11 | interaction | points | 0.16 |  |  |  |  |  | p. 69 ✓ “0.110 (0.160)” |  |
| est_t2_grade_under50vs50plus_rob2 | robustness | Table S21, col Ass. Score (5), row Treatment × Under 50 | Interaction of ITT and Under 50 with weights |  |  |  |  |  |  | 1041 | 0.099 | 0.099 | interaction | points | 0.184 |  |  |  |  |  | p. 70 ✓ “0.099 (0.184)” |  |

*Why est_t2_grade_under50vs50plus_main is the main estimate:* Preferred 2SLS interaction estimate in the main text.

### E_T2_GRADE_Complier — In Assessment task, Treatment group versus Control group on Answer quality, for Complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_complier_main | main | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Ass. Score (5), row Treatment | ITT on compliers, excluding non-compliers |  |  |  |  |  |  | 872 | 0.601*** | 0.601 | regression_coefficient | points | 0.069 |  |  | *** |  |  | p. 68 ✓ “0.601*** (0.069)” |  |

*Why est_t2_grade_complier_main is the main estimate:* Only estimate for this subgroup.

### E_T2_GRADE_NonComplier — In Assessment task, Treatment group versus Control group on Answer quality, for Non-complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_noncomplier_main | main | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Score (5), row Treatment | ITT for non-compliers (AI Use = 0) |  |  |  |  |  |  | 1041 | -0.129 | -0.129 | regression_coefficient | points | 0.096 |  |  |  |  |  | p. 68 ✓ “-0.129 (0.096)” |  |

*Why est_t2_grade_noncomplier_main is the main estimate:* Only estimate for this subgroup.

### E_T2_GRADE_ComplierVsNonComplier — In Assessment task, Treatment group versus Control group on Answer quality, for Complier vs Non-complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_compliervsnoncomplier_main | main | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Score (5), row Treatment x AI Use | Interaction of ITT and compliance status |  |  |  |  |  |  | 1041 | 1.289*** | 1.289 | interaction | points | 0.214 |  |  | *** |  |  | p. 68 ✓ “1.289*** (0.214)” |  |

*Why est_t2_grade_compliervsnoncomplier_main is the main estimate:* Only estimate for this interaction.

### E_T2_GRADE_Mobile — In Assessment task, Treatment group versus Control group on Answer quality, for Mobile device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_mobile_main | main | Table S12, panel Assessment, col Treatment group Mobile device, row Mean score (SD) | Per-arm means for mobile device | 386 | 2.4 | 0.9 | 346 | 2.8 | 1.2 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✗ “2.4 (0.9)” |  |

*Why est_t2_grade_mobile_main is the main estimate:* Only estimate for this subgroup.

### E_T2_GRADE_OtherDevice — In Assessment task, Treatment group versus Control group on Answer quality, for Other device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_otherdevice_main | main | Table S12, panel Assessment, col Treatment group Other device, row Mean score (SD) | Per-arm means for other device | 151 | 2.4 | 0.8 | 158 | 2.9 | 1.2 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✗ “2.4 (0.8)” |  |

*Why est_t2_grade_otherdevice_main is the main estimate:* Only estimate for this subgroup.

### E_T2_GRADE_InterCoder — In Assessment task, Treatment group versus Control group on Answer quality, for inter-coder subsample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_grade_intercoder_gpt4 | main | Table S10, col Assessment ∆, row GPT-4 | GPT-4 grading on inter-coder subsample | 49 | 2.4 | 1.3 | 51 | 2.9 | 1.1 |  | 0.5 | 0.5 | mean_difference | points |  |  |  |  |  |  | p. 40 ✗ “0.5” |  |
| est_t2_grade_intercoder_r1 | robustness | Table S10, col Assessment ∆, row R1 | R1 (human) grading on inter-coder subsample |  | 2.8 | 1.4 |  | 3.1 | 1.2 |  | 0.3 | 0.3 | mean_difference | points |  |  |  |  |  |  | p. 40 ✗ “0.3” |  |
| est_t2_grade_intercoder_r2 | robustness | Table S10, col Assessment ∆, row R2 | R2 (human) grading on inter-coder subsample |  | 2.7 | 1.3 |  | 3.3 | 1.1 |  | 0.6 | 0.6 | mean_difference | points |  |  |  |  |  |  | p. 40 ✗ “0.6” |  |

*Why est_t2_grade_intercoder_gpt4 is the main estimate:* Estimate derived from the primary AI coder.

### E_T2_CV_Full — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_cv_full_main | main | Table 2, col F-statistic, row Assessment | Test of difference in CV |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.0 | 0.000 | 1.364 |  | p. 15 ✗ “1.364” | p. 14 ✓ “significantly higher for the assessment task (p< 0.001)” |

*Why est_t2_cv_full_main is the main estimate:* Only estimate for this estimand.

### E_T2_CV_Professionals — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Professionals.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_cv_professionals_main | main | Table S18, panel Professionals, col F-statistic, row Assess. | Test of difference in CV |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.004 | 0.004 | 1.446 |  | p. 67 ✗ “1.446” |  |

*Why est_t2_cv_professionals_main is the main estimate:* Only estimate for this subgroup.

### E_T2_CV_Managers — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Managers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_cv_managers_main | main | Table S18, panel Managers, col F-statistic, row Assess. | Test of difference in CV |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.164 | 0.164 | 1.177 |  | p. 67 ✗ “1.177” |  |

*Why est_t2_cv_managers_main is the main estimate:* Only estimate for this subgroup.

### E_T2_CV_ClericalService — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Clerical & Service.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_cv_clericalservice_main | main | Table S18, panel Clerical & Service, col F-statistic, row Assess. | Test of difference in CV |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.113 | 0.113 | 1.251 |  | p. 67 ✗ “1.251” |  |

*Why est_t2_cv_clericalservice_main is the main estimate:* Only estimate for this subgroup.

### E_T2_CV_Manual — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Manual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_cv_manual_main | main | Table S18, panel Manual, col F-statistic, row Assess. | Test of difference in CV |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.03 | 0.030 | 2.126 |  | p. 67 ✗ “2.126” |  |

*Why est_t2_cv_manual_main is the main estimate:* Only estimate for this subgroup.

### E_T2_CV_Other — In Assessment task, Treatment group versus Control group on Coefficient of variation of the grades, for Other.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_cv_other_main | main | Table S18, panel Other, col F-statistic, row Assess. | Test of difference in CV |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.421 | 0.421 | 1.110 |  | p. 67 ✗ “1.110” |  |

*Why est_t2_cv_other_main is the main estimate:* Only estimate for this subgroup.

### E_T2_USE_Full — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_full_main | main | Table S1, panel Panel B: First stage, col Ass. Score (5), row Treatment | First stage ITT estimation |  |  |  |  |  |  | 1041 | 0.668*** | 0.668 | regression_coefficient | points | 0.022 |  |  | *** |  |  | p. 34 ✓ “0.668*** (0.022)” |  |
| est_t2_use_full_rob1 | robustness | Table S23, panel Panel B: First stage, col Ass. Score (5), row Treatment | First stage ITT analysis with weights |  |  |  |  |  |  | 1041 | 0.697*** | 0.697 | regression_coefficient | points | 0.021 |  |  | *** |  |  | p. 71 ✓ “0.697*** (0.021)” |  |
| est_t2_use_full_rob2 | robustness | Table S24, panel Panel B: First stage, col Ass. Score (5), row Treatment | First stage ITT analysis with controls |  |  |  |  |  |  | 1027 | 0.669*** | 0.669 | regression_coefficient | points | 0.022 |  |  | *** |  |  | p. 72 ✓ “0.669*** (0.022)” |  |

*Why est_t2_use_full_main is the main estimate:* First stage estimate in the main specification table.

### E_T2_USE_FreqVsInfreq — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Frequent AI user vs Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_freqvsinfreq_main | main | Table S2, panel Panel B: First stage, col Ass. Score (5), row Treatment × Frequent AI user | Interaction of ITT and frequent AI user on compliance |  |  |  |  |  |  | 1041 | 0.051 | 0.051 | interaction | points | 0.047 |  |  |  |  |  | p. 34 ✓ “0.051 (0.047)” |  |

*Why est_t2_use_freqvsinfreq_main is the main estimate:* First stage interaction estimate in the main interaction table.

### E_T2_USE_FemaleVsMale — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Female vs Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_femalevsmale_main | main | Table S3, panel Panel B: First stage, col Ass. Score (5), row Treatment × Female | Interaction of ITT and Female on compliance |  |  |  |  |  |  | 1041 | -0.037 | -0.037 | interaction | points | 0.047 |  |  |  |  |  | p. 35 ✓ “-0.037 (0.047)” |  |

*Why est_t2_use_femalevsmale_main is the main estimate:* First stage interaction estimate in the main interaction table.

### E_T2_USE_Under40Vs40Plus — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 40 vs 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_under40vs40plus_main | main | Table S4, panel Panel B: First stage, col Ass. Score (5), row Treatment × Under 40 | Interaction of ITT and Under 40 on compliance |  |  |  |  |  |  | 1041 | 0.052 | 0.052 | interaction | points | 0.043 |  |  |  |  |  | p. 36 ✓ “0.052 (0.043)” |  |

*Why est_t2_use_under40vs40plus_main is the main estimate:* First stage interaction estimate in the main interaction table.

### E_T2_USE_DegreeVsNoDegree — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Degree vs No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_degreevsnodegree_main | main | Table S5, panel Panel B: First stage, col Ass. Score (5), row Treatment × Degree | Interaction of ITT and Degree on compliance |  |  |  |  |  |  | 1027 | -0.020 | -0.02 | interaction | points | 0.054 |  |  |  |  |  | p. 37 ✓ “-0.020 (0.054)” |  |

*Why est_t2_use_degreevsnodegree_main is the main estimate:* First stage interaction estimate in the main interaction table.

### E_T2_USE_ProfVsNonProf — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Professional vs Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_profvsnonprof_main | main | Table S6, panel Panel B: First stage, col Ass. Score (5), row Treatment × Professional | Interaction of ITT and Professional on compliance |  |  |  |  |  |  | 1041 | 0.033 | 0.033 | interaction | points | 0.047 |  |  |  |  |  | p. 38 ✓ “0.033 (0.047)” |  |

*Why est_t2_use_profvsnonprof_main is the main estimate:* First stage interaction estimate in the main interaction table.

### E_T2_USE_Under50Vs50Plus — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 50 vs 50+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_under50vs50plus_main | main | Table S25, panel Panel B: First stage, col Ass. Score (5), row Treatment × Under 50 | Interaction of ITT and Under 50 on compliance |  |  |  |  |  |  | 1041 | 0.107* | 0.107 | interaction | points | 0.054 |  |  | * |  |  | p. 73 ✓ “0.107* (0.054)” |  |

*Why est_t2_use_under50vs50plus_main is the main estimate:* First stage interaction estimate in the main interaction table.

### E_T2_USE_Mobile — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Mobile device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_mobile_s12 | main | Table S12, panel Assessment, col Mobile device, row AI: Yes | Descriptive proportions of AI use (compliance) by treatment assignment for mobile device users | 386 | 3 |  | 346 | 70 |  | 732 |  |  |  | percentage points |  |  |  |  |  |  | p. 42 ✗ “AI: Yes” |  |

*Why est_t2_use_mobile_s12 is the main estimate:* Sole exhibit reporting AI use per group for mobile device users.

### E_T2_USE_OtherDevice — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for Other device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_other_s12 | main | Table S12, panel Assessment, col Other device, row AI: Yes | Descriptive proportions of AI use (compliance) by treatment assignment for other device users | 151 | 13 |  | 158 | 77 |  | 309 |  |  |  | percentage points |  |  |  |  |  |  | p. 42 ✗ “AI: Yes” |  |

*Why est_t2_use_other_s12 is the main estimate:* Sole exhibit reporting AI use per group for other device users.

### E_T2_USE_Age15_35 — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for 15 - 35.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_age1535_s16 | main | Table S16, panel Assessment, col Complier / Non-complier, row 15 - 35 | Descriptive AI use rates (compliance) by treatment assignment for respondents aged 15-35 | 212 | 8 |  | 190 | 81 |  | 402 |  |  |  | percentage points |  |  |  |  |  |  | p. 53 ✗ “15 - 35” |  |

*Why est_t2_use_age1535_s16 is the main estimate:* Sole exhibit reporting compliance rates for the 15-35 age subgroup.

### E_T2_USE_Age36_50 — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for 36 - 50.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_age3650_s16 | main | Table S16, panel Assessment, col Complier / Non-complier, row 36 - 50 | Descriptive AI use rates (compliance) by treatment assignment for respondents aged 36-50 | 231 | 4 |  | 216 | 71 |  | 447 |  |  |  | percentage points |  |  |  |  |  |  | p. 53 ✗ “36 - 50” |  |

*Why est_t2_use_age3650_s16 is the main estimate:* Sole exhibit reporting compliance rates for the 36-50 age subgroup.

### E_T2_USE_Age51Plus — In Assessment task, Treatment group versus Control group on Use of ChatGPT (compliance), for 51+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_use_age51plus_s16 | main | Table S16, panel Assessment, col Complier / Non-complier, row 51+ | Descriptive AI use rates (compliance) by treatment assignment for respondents aged 51+ | 94 | 2 |  | 98 | 59 |  | 192 |  |  |  | percentage points |  |  |  |  |  |  | p. 53 ✗ “51+” |  |

*Why est_t2_use_age51plus_s16 is the main estimate:* Sole exhibit reporting compliance rates for the 51+ age subgroup.

### E_T2_TURNITIN_Full — In Assessment task, Treatment group versus Control group on Turnitin AI detection score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t2_turnitin_s17 | main | Table S17, col Assessment Control / Assessment Treat., row Mean | Descriptive comparison of Turnitin AI detection mean score by treatment assignment in the Assessment task subsample |  | 0.0 |  |  | 25.2 |  |  |  |  |  | percentage points |  |  |  |  |  |  | p. 53 ✗ “Mean” |  |

*Why est_t2_turnitin_s17 is the main estimate:* Sole exhibit comparing Turnitin detection scores across arms.

### E_T3_TIME_Full — In Comprehension task, Treatment group versus Control group on Time spent, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_s1_late | main | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS estimation of the LATE of AI use without additional controls |  |  |  |  |  |  | 1041 | -101.230*** | -101.23 | regression_coefficient | seconds | 17.993 |  |  | <0.001 |  |  | p. 34 ✗ “Used AI” | p. 13 ✓ “Predicted time savings range between 101 and 235 seconds” |
| est_t3_time_s19_itt | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Comp.Time (3), row Treatment | ITT estimation without additional controls |  |  |  |  |  |  | 1041 | -63.840*** | -63.84 | regression_coefficient | seconds | 11.439 |  |  | <0.001 |  |  | p. 68 ✓ “Treatment” |  |
| est_t3_time_s21_itt_wt | robustness | Table S21, col Comp.Time (3), row Treatment | ITT estimation with sample weights |  |  |  |  |  |  | 1041 | -65.938*** | -65.938 | regression_coefficient | seconds | 11.491 |  |  | <0.001 |  |  | p. 70 ✓ “Treatment” |  |
| est_t3_time_s22_itt_ctrl | robustness | Table S22, col Comp.Time (3), row Treatment | ITT estimation including demographic controls |  |  |  |  |  |  | 1027 | -64.704*** | -64.704 | regression_coefficient | seconds | 11.51 |  |  | <0.001 |  |  | p. 71 ✓ “Treatment” |  |
| est_t3_time_s23_late_wt | robustness | Table S23, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS estimation of the LATE with sample weights |  |  |  |  |  |  | 1041 | -99.492*** | -99.492 | regression_coefficient | seconds | 17.228 |  |  | <0.001 |  |  | p. 71 ✗ “Used AI” |  |
| est_t3_time_s24_late_ctrl | robustness | Table S24, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS estimation of the LATE including demographic controls |  |  |  |  |  |  | 1027 | -103.046*** | -103.046 | regression_coefficient | seconds | 18.236 |  |  | <0.001 |  |  | p. 72 ✗ “Used AI” |  |
| est_t3_time_s11_levels | robustness | Table S11, panel Comprehension, col Control / Treatment, row Median time | Descriptive median time by treatment assignment |  | 272.3 |  |  | 212.6 |  |  |  |  |  | seconds |  |  |  |  |  |  | p. 42 ✓ “Median time” |  |

*Why est_t3_time_s1_late is the main estimate:* The main 2SLS LATE estimation plotted in Figure 3.

### E_T3_TIME_Freq — In Comprehension task, Treatment group versus Control group on Time spent, for Frequent AI user.

*No estimate mapped.*

### E_T3_TIME_Infreq — In Comprehension task, Treatment group versus Control group on Time spent, for Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_infreq_late | main | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS estimation of the LATE of AI use for infrequent users |  |  |  |  |  |  | 1041 | -95.276*** | -95.276 | regression_coefficient | seconds | 23.208 |  |  | <0.001 |  |  | p. 34 ✗ “Used AI” |  |

*Why est_t3_time_infreq_late is the main estimate:* LATE for infrequent AI users, from the 2SLS interaction model.

### E_T3_TIME_FreqVsInfreq — In Comprehension task, Treatment group versus Control group on Time spent, for Frequent AI user vs Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_freq_infreq_late | supporting | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user | 2SLS estimation of the LATE interaction with frequent AI use |  |  |  |  |  |  | 1041 | -17.493 | -17.493 | interaction | seconds | 40.234 |  |  |  |  |  | p. 34 ✓ “Used AI × Frequent AI user” |  |
| est_t3_time_freq_infreq_itt | robustness | Table S20, col Comp.Time (3), row Treatment x GPT frequent | ITT estimation of the interaction with frequent AI use |  |  |  |  |  |  | 1041 | -16.657 | -16.657 | interaction | seconds | 25.34 |  |  |  |  |  | p. 69 ✓ “Treatment x GPT frequent” |  |

### E_T3_TIME_Female — In Comprehension task, Treatment group versus Control group on Time spent, for Female.

*No estimate mapped.*

### E_T3_TIME_Male — In Comprehension task, Treatment group versus Control group on Time spent, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_male_late | main | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS estimation of the LATE of AI use for male respondents |  |  |  |  |  |  | 1041 | -121.829*** | -121.829 | regression_coefficient | seconds | 21.717 |  |  | <0.001 |  |  | p. 35 ✗ “Used AI” |  |

*Why est_t3_time_male_late is the main estimate:* LATE for men, from the 2SLS interaction model.

### E_T3_TIME_FemaleVsMale — In Comprehension task, Treatment group versus Control group on Time spent, for Female vs Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_female_male_late | supporting | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female | 2SLS estimation of the LATE interaction with sex |  |  |  |  |  |  | 1041 | 64.484 | 64.484 | interaction | seconds | 38.598 |  |  |  |  |  | p. 35 ✓ “Used AI × Female” |  |
| est_t3_time_female_male_itt | robustness | Table S20, col Comp.Time (3), row Treatment x Female | ITT estimation of the interaction with sex |  |  |  |  |  |  | 1041 | 41.309 | 41.309 | interaction | seconds | 24.471 |  |  |  |  |  | p. 69 ✓ “Treatment x Female” |  |
| est_t3_time_female_male_itt_wt | robustness | Table S21, col Comp.Time (3), row Treatment x Female | ITT estimation of the interaction with sex, using sample weights |  |  |  |  |  |  | 1041 | 25.519 | 25.519 | interaction | seconds | 25.883 |  |  |  |  |  | p. 70 ✓ “Treatment x Female” |  |

### E_T3_TIME_Under40 — In Comprehension task, Treatment group versus Control group on Time spent, for Under 40.

*No estimate mapped.*

### E_T3_TIME_40Plus — In Comprehension task, Treatment group versus Control group on Time spent, for 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_40plus_late | main | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS estimation of the LATE of AI use for respondents aged 40+ |  |  |  |  |  |  | 1041 | -103.761*** | -103.761 | regression_coefficient | seconds | 28.341 |  |  | <0.001 |  |  | p. 36 ✗ “Used AI” |  |

*Why est_t3_time_40plus_late is the main estimate:* LATE for respondents aged 40 and over, from the 2SLS interaction model.

### E_T3_TIME_Under40Vs40Plus — In Comprehension task, Treatment group versus Control group on Time spent, for Under 40 vs 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_under40_40plus_late | main | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 | 2SLS estimation of the LATE interaction with age under 40 |  |  |  |  |  |  | 1041 | 3.525 | 3.525 | interaction | seconds | 36.502 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40” |  |

*Why est_t3_time_under40_40plus_late is the main estimate:* Interaction coefficient estimating the LATE difference between under 40s and 40+s.

### E_T3_TIME_Degree — In Comprehension task, Treatment group versus Control group on Time spent, for Degree.

*No estimate mapped.*

### E_T3_TIME_NoDegree — In Comprehension task, Treatment group versus Control group on Time spent, for No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_nodegree_late | main | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS estimation of the LATE of AI use for respondents with no degree |  |  |  |  |  |  | 1027 | -91.311* | -91.311 | regression_coefficient | seconds | 42.779 |  |  | <0.05 |  |  | p. 37 ✗ “Used AI” |  |

*Why est_t3_time_nodegree_late is the main estimate:* LATE for respondents without a university degree, from the 2SLS interaction model.

### E_T3_TIME_DegreeVsNoDegree — In Comprehension task, Treatment group versus Control group on Time spent, for Degree vs No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_degree_nodegree_late | supporting | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree | 2SLS estimation of the LATE interaction with degree status |  |  |  |  |  |  | 1027 | -14.318 | -14.318 | interaction | seconds | 47.327 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree” |  |
| est_t3_time_degree_nodegree_itt | robustness | Table S20, col Comp.Time (3), row Treatment x Uni | ITT estimation of the interaction with degree status |  |  |  |  |  |  | 1027 | -13.461 | -13.461 | interaction | seconds | 28.461 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni” |  |
| est_t3_time_degree_nodegree_itt_wt | robustness | Table S21, col Comp.Time (3), row Treatment x Uni | ITT estimation of the interaction with degree status, using sample weights |  |  |  |  |  |  | 1027 | -39.357 | -39.357 | interaction | seconds | 25.99 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni” |  |

### E_T3_TIME_Professional — In Comprehension task, Treatment group versus Control group on Time spent, for Professional.

*No estimate mapped.*

### E_T3_TIME_NonProfessional — In Comprehension task, Treatment group versus Control group on Time spent, for Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_nonprof_late | main | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS estimation of the LATE of AI use for non-professionals |  |  |  |  |  |  | 1041 | -109.294*** | -109.294 | regression_coefficient | seconds | 30.318 |  |  | <0.001 |  |  | p. 38 ✗ “Used AI” |  |

*Why est_t3_time_nonprof_late is the main estimate:* LATE for non-professionals, from the 2SLS interaction model.

### E_T3_TIME_ProfVsNonProf — In Comprehension task, Treatment group versus Control group on Time spent, for Professional vs Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_prof_nonprof_late | supporting | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional | 2SLS estimation of the LATE interaction with professional occupation |  |  |  |  |  |  | 1041 | 12.397 | 12.397 | interaction | seconds | 37.703 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional” |  |
| est_t3_time_prof_nonprof_itt | robustness | Table S20, col Comp.Time (3), row Treatment x Professional | ITT estimation of the interaction with professional occupation |  |  |  |  |  |  | 1041 | 11.975 | 11.975 | interaction | seconds | 24.44 |  |  |  |  |  | p. 69 ✓ “Treatment x Professional” |  |
| est_t3_time_prof_nonprof_itt_wt | robustness | Table S21, col Comp.Time (3), row Treatment x Professional | ITT estimation of the interaction with professional occupation, using sample weights |  |  |  |  |  |  | 1041 | -10.098 | -10.098 | interaction | seconds | 23.829 |  |  |  |  |  | p. 70 ✓ “Treatment x Professional” |  |

### E_T3_TIME_Under50Vs50Plus — In Comprehension task, Treatment group versus Control group on Time spent, for Under 50 vs 50+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_under50_50plus_late | robustness | Table S25, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 50 | 2SLS estimation of the LATE interaction with age under 50 |  |  |  |  |  |  | 1041 | 33.710 | 33.71 | interaction | seconds | 55.443 |  |  |  |  |  | p. 73 ✓ “Used AI × Under 50” |  |
| est_t3_time_under50_50plus_itt | robustness | Table S20, col Comp.Time (3), row Treatment × Under 50 | ITT estimation of the interaction with age under 50 |  |  |  |  |  |  | 1041 | -1.975 | -1.975 | interaction | seconds | 28.41 |  |  |  |  |  | p. 69 ✓ “Treatment × Under 50” |  |
| est_t3_time_under50_50plus_itt_wt | robustness | Table S21, col Comp.Time (3), row Treatment × Under 50 | ITT estimation of the interaction with age under 50, using sample weights |  |  |  |  |  |  | 1041 | 6.741 | 6.741 | interaction | seconds | 33.003 |  |  |  |  |  | p. 70 ✓ “Treatment × Under 50” |  |

### E_T3_TIME_Complier — In Comprehension task, Treatment group versus Control group on Time spent, for Complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_complier_pp | main | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Comp.Time (3), row Treatment | ITT estimation excluding non-compliers |  |  |  |  |  |  | 853 | -88.204*** | -88.204 | regression_coefficient | seconds | 12.315 |  |  | <0.001 |  |  | p. 68 ✓ “Treatment” |  |

*Why est_t3_time_complier_pp is the main estimate:* Supplementary per-protocol effect estimation dropping non-compliers.

### E_T3_TIME_NonComplier — In Comprehension task, Treatment group versus Control group on Time spent, for Non-complier.

*No estimate mapped.*

### E_T3_TIME_ComplierVsNonComplier — In Comprehension task, Treatment group versus Control group on Time spent, for Complier vs Non-complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_time_complier_vs_non_interaction | main | Table S19, panel Panel B: Interaction treatment x compliance, col Comp.Time (3), row Treatment x AI Use | Linear probability model estimating the interaction between treatment assignment and actual AI use |  |  |  |  |  |  | 1041 | 91.493** | 91.493 | interaction | seconds | 38.47 |  |  | <0.01 |  |  | p. 68 ✓ “Treatment x AI Use” |  |

*Why est_t3_time_complier_vs_non_interaction is the main estimate:* Supplementary interaction model verifying compliance effect logic.

### E_T3_TIME_Mobile — In Comprehension task, Treatment group versus Control group on Time spent, for Mobile device.

*No estimate mapped.*

### E_T3_GRADE_Full — In Comprehension task, Treatment group versus Control group on Answer quality, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_s1_late | main | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS estimation of the LATE of AI use without additional controls |  |  |  |  |  |  | 1041 | 2.137*** | 2.137 | regression_coefficient | points | 0.117 |  |  | <0.001 |  |  | p. 34 ✗ “Used AI” | p. 13 ✓ “As expected, the return to AI use was greatest in the comprehension task with 2.14 points (1.45 SD).” |
| est_t3_grade_s19_itt | robustness | Table S19, panel Panel A: Unconditional treatment effects, col Comp. Score (6), row Treatment | ITT estimation without additional controls |  |  |  |  |  |  | 1041 | 1.348*** | 1.348 | regression_coefficient | points | 0.081 |  |  | <0.001 |  |  | p. 68 ✓ “Treatment” |  |
| est_t3_grade_s21_itt_wt | robustness | Table S21, col Comp. Score (6), row Treatment | ITT estimation with sample weights |  |  |  |  |  |  | 1041 | 1.424*** | 1.424 | regression_coefficient | points | 0.082 |  |  | <0.001 |  |  | p. 70 ✓ “Treatment” |  |
| est_t3_grade_s22_itt_ctrl | robustness | Table S22, col Comp. Score (6), row Treatment | ITT estimation including demographic controls |  |  |  |  |  |  | 1027 | 1.344*** | 1.344 | regression_coefficient | points | 0.081 |  |  | <0.001 |  |  | p. 71 ✓ “Treatment” |  |
| est_t3_grade_s23_late_wt | robustness | Table S23, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS estimation of the LATE with sample weights |  |  |  |  |  |  | 1041 | 2.149*** | 2.149 | regression_coefficient | points | 0.113 |  |  | <0.001 |  |  | p. 71 ✗ “Used AI” |  |
| est_t3_grade_s24_late_ctrl | robustness | Table S24, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS estimation of the LATE including demographic controls |  |  |  |  |  |  | 1027 | 2.141*** | 2.141 | regression_coefficient | points | 0.117 |  |  | <0.001 |  |  | p. 72 ✗ “Used AI” |  |
| est_t3_grade_s11_levels | robustness | Table S11, panel Comprehension, col Control / Treatment, row Mean score (SD) | Descriptive mean scores by treatment assignment |  | 2.0 | 1.0 |  | 3.4 | 1.6 |  |  |  |  | points |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD)” |  |

*Why est_t3_grade_s1_late is the main estimate:* The main 2SLS LATE estimation plotted in Figure 3.

### E_T3_GRADE_Freq — In Comprehension task, Treatment group versus Control group on Answer quality, for Frequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_freq_text | main | text | 2SLS estimation of the LATE of AI use for frequent users |  |  |  |  |  |  |  | 2.596 | 2.596 | regression_coefficient | points |  |  |  |  |  |  | p. 16 ✓ “0.459 points compared to 1.082 points in the assessment task and 2.000 points compared to 2.596 points in the comprehension task, see Table S2.” |  |

*Why est_t3_grade_freq_text is the main estimate:* LATE for frequent AI users stated in the text.

### E_T3_GRADE_Infreq — In Comprehension task, Treatment group versus Control group on Answer quality, for Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_infreq_late | main | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS estimation of the LATE of AI use for infrequent users |  |  |  |  |  |  | 1041 | 2.000*** | 2.0 | regression_coefficient | points | 0.152 |  |  | <0.001 |  |  | p. 34 ✗ “Used AI” | p. 16 ✓ “0.459 points compared to 1.082 points in the assessment task and 2.000 points compared to 2.596 points in the comprehension task, see Table S2.” |

*Why est_t3_grade_infreq_late is the main estimate:* LATE for infrequent AI users, from the 2SLS interaction model.

### E_T3_GRADE_FreqVsInfreq — In Comprehension task, Treatment group versus Control group on Answer quality, for Frequent AI user vs Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_freq_infreq_late | supporting | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user | 2SLS estimation of the LATE interaction with frequent AI use |  |  |  |  |  |  | 1041 | 0.596* | 0.596 | interaction | points | 0.263 |  |  | <0.05 |  |  | p. 34 ✓ “Used AI × Frequent AI user” |  |
| est_t3_grade_freq_infreq_itt | robustness | Table S20, col Comp. Score (6), row Treatment x GPT frequent | ITT estimation of the interaction with frequent AI use |  |  |  |  |  |  | 1041 | 0.497*** | 0.497 | interaction | points | 0.179 |  |  | <0.001 |  |  | p. 69 ✓ “Treatment x GPT frequent” |  |

### E_T3_GRADE_Female — In Comprehension task, Treatment group versus Control group on Answer quality, for Female.

*No estimate mapped.*

### E_T3_GRADE_Male — In Comprehension task, Treatment group versus Control group on Answer quality, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_male_late | main | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS estimation of the LATE of AI use for male respondents |  |  |  |  |  |  | 1041 | 2.091*** | 2.091 | regression_coefficient | points | 0.141 |  |  | <0.001 |  |  | p. 35 ✗ “Used AI” |  |

*Why est_t3_grade_male_late is the main estimate:* LATE for men, from the 2SLS interaction model.

### E_T3_GRADE_FemaleVsMale — In Comprehension task, Treatment group versus Control group on Answer quality, for Female vs Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_female_male_late | supporting | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female | 2SLS estimation of the LATE interaction with sex |  |  |  |  |  |  | 1041 | 0.137 | 0.137 | interaction | points | 0.25 |  |  |  |  |  | p. 35 ✓ “Used AI × Female” |  |
| est_t3_grade_female_male_itt | robustness | Table S20, col Comp. Score (6), row Treatment x Female | ITT estimation of the interaction with sex |  |  |  |  |  |  | 1041 | 0.069 | 0.069 | interaction | points | 0.174 |  |  |  |  |  | p. 69 ✓ “Treatment x Female” |  |
| est_t3_grade_female_male_itt_wt | robustness | Table S21, col Comp. Score (6), row Treatment x Female | ITT estimation of the interaction with sex, using sample weights |  |  |  |  |  |  | 1041 | 0.059 | 0.059 | interaction | points | 0.184 |  |  |  |  |  | p. 70 ✓ “Treatment x Female” |  |

### E_T3_GRADE_Under40 — In Comprehension task, Treatment group versus Control group on Answer quality, for Under 40.

*No estimate mapped.*

### E_T3_GRADE_40Plus — In Comprehension task, Treatment group versus Control group on Answer quality, for 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_40plus_late | main | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS estimation of the LATE of AI use for respondents aged 40+ |  |  |  |  |  |  | 1041 | 2.267*** | 2.267 | regression_coefficient | points | 0.184 |  |  | <0.001 |  |  | p. 36 ✗ “Used AI” |  |

*Why est_t3_grade_40plus_late is the main estimate:* LATE for respondents aged 40 and over, from the 2SLS interaction model.

### E_T3_GRADE_Under40Vs40Plus — In Comprehension task, Treatment group versus Control group on Answer quality, for Under 40 vs 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_under40_40plus_late | main | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 | 2SLS estimation of the LATE interaction with age under 40 |  |  |  |  |  |  | 1041 | -0.229 | -0.229 | interaction | points | 0.236 |  |  |  |  |  | p. 36 ✓ “Used AI × Under 40” |  |

*Why est_t3_grade_under40_40plus_late is the main estimate:* Interaction coefficient estimating the LATE difference between under 40s and 40+s.

### E_T3_GRADE_Degree — In Comprehension task, Treatment group versus Control group on Answer quality, for Degree.

*No estimate mapped.*

### E_T3_GRADE_NoDegree — In Comprehension task, Treatment group versus Control group on Answer quality, for No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_nodegree_late | main | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS estimation of the LATE of AI use for respondents with no degree |  |  |  |  |  |  | 1027 | 2.248*** | 2.248 | regression_coefficient | points | 0.275 |  |  | <0.001 |  |  | p. 37 ✗ “Used AI” |  |

*Why est_t3_grade_nodegree_late is the main estimate:* LATE for respondents without a university degree, from the 2SLS interaction model.

### E_T3_GRADE_DegreeVsNoDegree — In Comprehension task, Treatment group versus Control group on Answer quality, for Degree vs No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_degree_nodegree_late | supporting | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree | 2SLS estimation of the LATE interaction with degree status |  |  |  |  |  |  | 1027 | -0.122 | -0.122 | interaction | points | 0.305 |  |  |  |  |  | p. 37 ✓ “Used AI × Degree” |  |
| est_t3_grade_degree_nodegree_itt | robustness | Table S20, col Comp. Score (6), row Treatment x Uni | ITT estimation of the interaction with degree status |  |  |  |  |  |  | 1027 | 0.030 | 0.03 | interaction | points | 0.201 |  |  |  |  |  | p. 69 ✓ “Treatment x Uni” |  |
| est_t3_grade_degree_nodegree_itt_wt | robustness | Table S21, col Comp. Score (6), row Treatment x Uni | ITT estimation of the interaction with degree status, using sample weights |  |  |  |  |  |  | 1027 | -0.117 | -0.117 | interaction | points | 0.183 |  |  |  |  |  | p. 70 ✓ “Treatment x Uni” |  |

### E_T3_GRADE_Professional — In Comprehension task, Treatment group versus Control group on Answer quality, for Professional.

*No estimate mapped.*

### E_T3_GRADE_NonProfessional — In Comprehension task, Treatment group versus Control group on Answer quality, for Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_nonprof_late | main | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS regression of Score on Used AI and Used AI x Professional; coefficient on Used AI represents the effect for Non-professionals |  |  |  |  |  |  | 1041 | 2.161*** | 2.161 | regression_coefficient | points | 0.196 |  |  | *** |  |  | p. 38 ✓ “Used AI \| -131.182∗∗∗ \| -205.098∗∗∗ \| -109.294∗∗∗ \| 1.324∗∗∗ \| 0.604∗∗∗ \| 2.161∗∗∗” |  |
| est_t3_grade_nonprof_itt | robustness | Table S20, col Comp. Score (6), row Treatment | ITT regression of Score on Treatment and Treatment x Professional; coefficient on Treatment represents the effect for Non-professionals |  |  |  |  |  |  | 1041 | 1.420*** | 1.42 | regression_coefficient | points | 0.142 |  |  | *** |  |  | p. 37 ✓ “Treatment \| -84.341∗∗∗ \| -132.305∗∗∗ \| -71.796∗∗∗ \| 0.851∗∗∗ \| 0.389∗∗∗ \| 1.420∗∗∗” |  |

*Why est_t3_grade_nonprof_late is the main estimate:* 2SLS is the paper's preferred specification for evaluating productivity.

### E_T3_GRADE_ProfVsNonProf — In Comprehension task, Treatment group versus Control group on Answer quality, for Professional vs Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_prof_vs_nonprof_late | main | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional | Interaction term in 2SLS regression |  |  |  |  |  |  | 1041 | -0.048 | -0.048 | interaction | points | 0.243 |  |  |  |  |  | p. 38 ✓ “Used AI × Professional \| -4.803 \| -43.670 \| 12.397 \| -0.095 \| 0.050 \| -0.048” |  |
| est_t3_grade_prof_vs_nonprof_itt | robustness | Table S20, col Comp. Score (6), row Treatment x Professional | Interaction term in ITT regression |  |  |  |  |  |  | 1041 | -0.115 | -0.115 | interaction | points | 0.173 |  |  |  |  |  | p. 37 ✓ “Treatment x Professional \| -7.522 \| -36.356 \| 11.975 \| -0.021 \| 0.054 \| -0.115” |  |

*Why est_t3_grade_prof_vs_nonprof_late is the main estimate:* 2SLS is the paper's preferred specification.

### E_T3_GRADE_Under50Vs50Plus — In Comprehension task, Treatment group versus Control group on Answer quality, for Under 50 vs 50+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_under50_vs_50plus_late | main | Table S25, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 50 | Interaction term in 2SLS regression |  |  |  |  |  |  | 1041 | 0.220 | 0.22 | interaction | points |  |  |  |  |  |  | p. 41 ✓ “Used AI × Under 50 \| 115.879 ∗ \| 84.392 \| 33.710 \| 0.241 \| 0.067 \| 0.220” |  |
| est_t3_grade_under50_vs_50plus_itt | robustness | Table S20, col Comp. Score (6), row Treatment × Under 50 | Interaction term in ITT regression |  |  |  |  |  |  | 1041 | 0.514* | 0.514 | interaction | points | 0.202 |  |  | * |  |  | p. 37 ✓ “Treatment × Under 50 \| 35.910 \| 25.498 \| -1.975 \| 0.381 \| 0.110 \| 0.514 ∗” |  |

*Why est_t3_grade_under50_vs_50plus_late is the main estimate:* 2SLS is the paper's preferred specification.

### E_T3_GRADE_Complier — In Comprehension task, Treatment group versus Control group on Answer quality, for Complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_complier | main | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Comp. Score (6), row Treatment | Unconditional treatment effects excluding non-compliers |  |  |  |  |  |  | 853 | 1.989*** | 1.989 | mean_difference | points | 0.08 |  |  | *** |  |  | p. 36 ✓ “Treatment \| -116.245∗∗∗ \| -211.197∗∗∗ \| -88.204∗∗∗ \| 1.061∗∗∗ \| 0.601∗∗∗ \| 1.989∗∗∗” |  |

*Why est_t3_grade_complier is the main estimate:* Explicit calculation of the treatment effect excluding non-compliers in the main text.

### E_T3_GRADE_NonComplier — In Comprehension task, Treatment group versus Control group on Answer quality, for Non-complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_noncomplier | main | Table S19, panel Panel B: Interaction treatment x compliance, col Comp. Score (6), row Treatment | Treatment effect evaluated at AI Use = 0 |  |  |  |  |  |  | 1041 | -0.040 | -0.04 | mean_difference | points | 0.104 |  |  |  |  |  | p. 36 ✓ “Treatment \| -41.831∗∗ \| -44.803∗ \| -36.078∗ \| -0.063 \| -0.129 \| -0.040” |  |

*Why est_t3_grade_noncomplier is the main estimate:* Calculated interaction effect evaluating non-compliers.

### E_T3_GRADE_ComplierVsNonComplier — In Comprehension task, Treatment group versus Control group on Answer quality, for Complier vs Non-complier.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_complier_vs_noncomplier | main | Table S19, panel Panel B: Interaction treatment x compliance, col Comp. Score (6), row Treatment x AI Use | Interaction term between Treatment and AI Use |  |  |  |  |  |  | 1041 | 1.940*** | 1.94 | interaction | points | 0.24 |  |  | *** |  |  | p. 36 ✓ “Treatment x AI Use \| 28.252 \| -17.611 \| 91.493 ∗∗ \| 2.027∗∗∗ \| 1.289∗∗∗ \| 1.940∗∗∗” |  |

*Why est_t3_grade_complier_vs_noncomplier is the main estimate:* Primary interaction term identifying differential effect by compliance.

### E_T3_GRADE_Mobile — In Comprehension task, Treatment group versus Control group on Answer quality, for Mobile device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_mobile | main | Table S12, col Treatment group Mobile device / Control group Mobile device, row Mean score (SD) | Comparison of raw means by device type | 386 | 1.9 | 1.0 | 346 | 3.3 | 1.6 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 1.9 (1.0) \| 2.3 (1.1) \| 3.3 (1.6) \| 3.6 (1.5)” |  |

*Why est_t3_grade_mobile is the main estimate:* Primary cross-tabulation of outcomes by device.

### E_T3_GRADE_OtherDevice — In Comprehension task, Treatment group versus Control group on Answer quality, for Other device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_otherdevice | main | Table S12, col Treatment group Other device / Control group Other device, row Mean score (SD) | Comparison of raw means by device type | 151 | 2.3 | 1.1 | 158 | 3.6 | 1.5 |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “Mean score (SD) \| 1.9 (1.0) \| 2.3 (1.1) \| 3.3 (1.6) \| 3.6 (1.5)” |  |

*Why est_t3_grade_otherdevice is the main estimate:* Primary cross-tabulation of outcomes by device.

### E_T3_GRADE_InterCoder — In Comprehension task, Treatment group versus Control group on Answer quality, for inter-coder subsample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_grade_intercoder_gpt | main | Table S10, col Comprehension ∆, row GPT-4 | Mean difference between control and treatment group in the inter-coder subsample using GPT-4 | 49 | 2.1 |  | 51 | 3.5 |  | 100 | 1.4 | 1.4 | mean_difference | points |  |  |  |  |  |  | p. 40 ✓ “GPT-4 \| 3.3 \| 4.1 \| 0.8 \| 2.4 \| 2.9 \| 0.5 \| 2.1 \| 3.5 \| 1.4” |  |
| est_t3_grade_intercoder_r1 | robustness | Table S10, col Comprehension ∆, row R1 | Mean difference between control and treatment group in the inter-coder subsample using human coder 1 | 49 | 2.4 | 1.4 | 51 | 3.5 | 1.5 | 100 | 1.1 | 1.1 | mean_difference | points |  |  |  |  |  |  | p. 40 ✓ “R1 \| 3.1 \| 4.0 \| 0.9 \| 2.8 \| 3.1 \| 0.3 \| 2.4 \| 3.5 \| 1.1” |  |
| est_t3_grade_intercoder_r2 | robustness | Table S10, col Comprehension ∆, row R2 | Mean difference between control and treatment group in the inter-coder subsample using human coder 2 | 49 | 2.3 | 1.3 | 51 | 3.8 | 1.3 | 100 | 1.5 | 1.5 | mean_difference | points |  |  |  |  |  |  | p. 40 ✓ “R2 \| 3.4 \| 4.3 \| 0.9 \| 2.7 \| 3.3 \| 0.6 \| 2.3 \| 3.8 \| 1.5” |  |

*Why est_t3_grade_intercoder_gpt is the main estimate:* GPT-4 scoring is the main method evaluated.

### E_T3_CV_Full — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_cv_full | main | Table 2, row Comprehension | Raw difference in coefficient of variation between groups |  | 50.028 |  |  | 46.412 |  |  |  |  |  |  |  |  | 0.044 |  | 1.162 |  | p. 15 ✓ “Comprehension \| 46.412 \| 50.028 \| 1.162 \| 0.044” |  |

*Why est_t3_cv_full is the main estimate:* Primary comparison of coefficients of variation between groups.

### E_T3_CV_Professionals — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Professionals.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_cv_prof | main | Table S18, panel Professionals, row Comp. | Raw difference in coefficient of variation between groups for professionals |  | 48.751 |  |  | 44.391 |  |  |  |  |  |  |  |  | 0.09 |  | 1.206 |  | p. 35 ✓ “Comp. \| 44.391 \| 48.751 \| 1.206 \| 0.090” |  |

*Why est_t3_cv_prof is the main estimate:* Primary subgroup CV comparison.

### E_T3_CV_Managers — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Managers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_cv_man | main | Table S18, panel Managers, row Comp. | Raw difference in coefficient of variation between groups for managers |  | 51.613 |  |  | 46.79 |  |  |  |  |  |  |  |  | 0.123 |  | 1.217 |  | p. 35 ✓ “Comp. \| 46.790 \| 51.613 \| 1.217 \| 0.123” |  |

*Why est_t3_cv_man is the main estimate:* Primary subgroup CV comparison.

### E_T3_CV_ClericalService — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Clerical & Service.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_cv_cler | main | Table S18, panel Clerical & Service, row Comp. | Raw difference in coefficient of variation between groups for clerical and service workers |  | 47.075 |  |  | 44.325 |  |  |  |  |  |  |  |  | 0.263 |  | 1.128 |  | p. 35 ✓ “Comp. \| 44.325 \| 47.075 \| 1.128 \| 0.263” |  |

*Why est_t3_cv_cler is the main estimate:* Primary subgroup CV comparison.

### E_T3_CV_Manual — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Manual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_cv_manul | main | Table S18, panel Manual, row Comp. | Raw difference in coefficient of variation between groups for manual workers |  | 44.183 |  |  | 69.474 |  |  |  |  |  |  |  |  | 0.012 |  | 2.473 |  | p. 35 ✓ “Comp. \| 69.474 \| 44.183 \| 2.473 \| 0.012” |  |

*Why est_t3_cv_manul is the main estimate:* Primary subgroup CV comparison.

### E_T3_CV_Other — In Comprehension task, Treatment group versus Control group on Coefficient of variation of the grades, for Other.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_cv_other | main | Table S18, panel Other, row Comp. | Raw difference in coefficient of variation between groups for other workers |  | 52.98 |  |  | 44.525 |  |  |  |  |  |  |  |  | 0.242 |  | 1.416 |  | p. 35 ✓ “Comp. \| 44.525 \| 52.980 \| 1.416 \| 0.242” |  |

*Why est_t3_cv_other is the main estimate:* Primary subgroup CV comparison.

### E_T3_USE_Full — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_full | main | Table S1, panel Panel B: First stage, col Comp. Time (3), row Treatment | First stage regression of AI Use on Treatment dummy |  |  |  |  |  |  | 1041 | 0.631*** | 0.631 | regression_coefficient |  | 0.023 |  |  | *** |  |  | p. 34 ✓ “Treatment \| 0.666∗∗∗ \| 0.668∗∗∗ \| 0.631∗∗∗ \| 0.666∗∗∗ \| 0.668∗∗∗ \| 0.631∗∗∗” |  |
| est_t3_use_full_controls | robustness | Table S24, panel Panel B: First stage, col Comp. Time (3), row Treatment | First stage regression of AI Use on Treatment dummy with controls |  |  |  |  |  |  | 1027 | 0.628*** | 0.628 | regression_coefficient |  | 0.022 |  |  | *** |  |  | p. 40 ✓ “Treatment \| 0.668∗∗∗ \| 0.669∗∗∗ \| 0.628∗∗∗ \| 0.668∗∗∗ \| 0.669∗∗∗ \| 0.628∗∗∗” |  |

*Why est_t3_use_full is the main estimate:* Primary first-stage estimate.

### E_T3_USE_FreqVsInfreq — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Frequent AI user vs Infrequent AI user.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_freq_vs_infreq | main | Table S2, panel Panel B: First stage, col Comp. Time (3), row Treatment × Frequent AI user | First stage interaction regression |  |  |  |  |  |  | 1041 | 0.057 | 0.057 | interaction |  | 0.048 |  |  |  |  |  | p. 34 ✓ “Treatment × Frequent AI user \| 0.077 \| 0.051 \| 0.057 \| 0.077 \| 0.051 \| 0.057” |  |

*Why est_t3_use_freq_vs_infreq is the main estimate:* First-stage interaction coefficient.

### E_T3_USE_FemaleVsMale — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Female vs Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_female_vs_male | main | Table S3, panel Panel B: First stage, col Comp. Time (3), row Treatment × Female | First stage interaction regression |  |  |  |  |  |  | 1041 | -0.008 | -0.008 | interaction |  | 0.048 |  |  |  |  |  | p. 35 ✓ “Treatment × Female \| 0.021 \| -0.037 \| -0.008 \| 0.021 \| -0.037 \| -0.008” |  |

*Why est_t3_use_female_vs_male is the main estimate:* First-stage interaction coefficient.

### E_T3_USE_Under40Vs40Plus — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 40 vs 40+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_under40_vs_40plus | main | Table S4, panel Panel B: First stage, col Comp. Time (3), row Treatment × Under 40 | First stage interaction regression |  |  |  |  |  |  | 1041 | 0.106* | 0.106 | interaction |  | 0.044 |  |  | * |  |  | p. 36 ✓ “Treatment × Under 40 \| 0.054 \| 0.052 \| 0.106 ∗ \| 0.054 \| 0.052 \| 0.106 ∗” |  |

*Why est_t3_use_under40_vs_40plus is the main estimate:* First-stage interaction coefficient.

### E_T3_USE_DegreeVsNoDegree — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Degree vs No degree.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_degree_vs_nodegree | main | Table S5, panel Panel B: First stage, col Comp. Time (3), row Treatment × Degree | First stage interaction regression |  |  |  |  |  |  | 1027 | 0.048 | 0.048 | interaction |  | 0.056 |  |  |  |  |  | p. 37 ✓ “Treatment × Degree \| 0.002 \| -0.020 \| 0.048 \| 0.002 \| -0.020 \| 0.048” |  |

*Why est_t3_use_degree_vs_nodegree is the main estimate:* First-stage interaction coefficient.

### E_T3_USE_ProfVsNonProf — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Professional vs Non-professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_prof_vs_nonprof | main | Table S6, panel Panel B: First stage, col Comp. Time (3), row Treatment × Professional | First stage interaction regression |  |  |  |  |  |  | 1041 | -0.040 | -0.04 | interaction |  | 0.048 |  |  |  |  |  | p. 38 ✓ “Treatment × Professional \| 0.033 \| 0.033 \| -0.040 \| 0.033 \| 0.033 \| -0.040” |  |

*Why est_t3_use_prof_vs_nonprof is the main estimate:* First-stage interaction coefficient.

### E_T3_USE_Under50Vs50Plus — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Under 50 vs 50+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_under50_vs_50plus | main | Table S25, panel Panel B: First stage, col Comp. Time (3), row Treatment × Under 50 | First stage interaction regression |  |  |  |  |  |  | 1041 | 0.187*** | 0.187 | interaction |  | 0.055 |  |  | *** |  |  | p. 41 ✓ “Treatment × Under 50 \| 0.199 ∗∗∗ \| 0.107∗ \| 0.187∗∗∗ \| 0.199∗∗∗ \| 0.107∗ \| 0.187∗∗∗” |  |

*Why est_t3_use_under50_vs_50plus is the main estimate:* First-stage interaction coefficient.

### E_T3_USE_Mobile — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Mobile device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_mobile | main | Table S12, col Treatment group Mobile device / Control group Mobile device, row AI: Yes | Comparison of use rates by device | 386 | 2 |  | 346 | 67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “AI: Yes \| 9 (2%) \| 21 (14%) \| 231 (67%) \| 115 (73%)” |  |

*Why est_t3_use_mobile is the main estimate:* Descriptive statistics detailing use of AI by device.

### E_T3_USE_OtherDevice — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for Other device.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_otherdevice | main | Table S12, col Treatment group Other device / Control group Other device, row AI: Yes | Comparison of use rates by device | 151 | 14 |  | 158 | 73 |  |  |  |  |  |  |  |  |  |  |  |  | p. 42 ✓ “AI: Yes \| 9 (2%) \| 21 (14%) \| 231 (67%) \| 115 (73%)” |  |

*Why est_t3_use_otherdevice is the main estimate:* Descriptive statistics detailing use of AI by device.

### E_T3_USE_Age15_35 — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for 15 - 35.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_age15_35 | main | Table S16, col Treatment group Complier / Control group Non-complier, row 15 - 35 | Comparison of use (non-compliance in control, compliance in treatment) by age group | 212 | 8 |  | 190 | 81 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “15 - 35 \| 194 (92%) \| 18 (8%) \| 153 (81%) \| 37 (19%)” |  |

*Why est_t3_use_age15_35 is the main estimate:* Descriptive statistics of compliance by age.

### E_T3_USE_Age36_50 — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for 36 - 50.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_age36_50 | main | Table S16, col Treatment group Complier / Control group Non-complier, row 36 - 50 | Comparison of use (non-compliance in control, compliance in treatment) by age group | 231 | 5 |  | 216 | 67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “36 - 50 \| 220 (95%) \| 11 (5%) \| 144 (67%) \| 72 (33%)” |  |

*Why est_t3_use_age36_50 is the main estimate:* Descriptive statistics of compliance by age.

### E_T3_USE_Age51Plus — In Comprehension task, Treatment group versus Control group on Use of ChatGPT (compliance), for 51+.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_use_age51plus | main | Table S16, col Treatment group Complier / Control group Non-complier, row 51+ | Comparison of use (non-compliance in control, compliance in treatment) by age group | 94 | 1 |  | 98 | 50 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “51+ \| 93 (99%) \| 1 (1%) \| 49 (50%) \| 49 (50%)” |  |

*Why est_t3_use_age51plus is the main estimate:* Descriptive statistics of compliance by age.

### E_T3_TURNITIN_Full — In Comprehension task, Treatment group versus Control group on Turnitin AI detection score, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_t3_turnitin_full | main | Table S17, col Comprehension Treat. / Comprehension Control, row Mean | Mean Turnitin AI detection score comparison between groups | 35 | 0.0 |  | 35 | 13.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 53 ✓ “Mean \| 97.8 \| 86.7 \| 25.2 \| 0.0 \| 13.5 \| 0.0” |  |

*Why est_t3_turnitin_full is the main estimate:* Primary comparison using Turnitin scores.

### Estimands without a number

- E_T1_TIME_Freq: Figure 4 presents the estimate graphically but prints no number.
- E_T1_TIME_Female: Figure 6 presents the estimate graphically but prints no number.
- E_T1_TIME_Under40: Figure 6 presents the estimate graphically but prints no number.
- E_T1_TIME_Degree: Figure 6 presents the estimate graphically but prints no number.
- E_T1_TIME_Professional: Figure 6 presents the estimate graphically but prints no number.
- E_T1_TIME_Mobile: The paper mentions device type does not affect performance, but does not estimate the treatment effect for time spent by mobile users.
- E_T1_GRADE_Freq: Figure 4 presents the estimate graphically but prints no number.
- E_T1_GRADE_Female: Figure 7 presents the estimate graphically but prints no number.
- E_T1_GRADE_Under40: Figure 7 presents the estimate graphically but prints no number.
- E_T1_GRADE_Degree: Figure 7 presents the estimate graphically but prints no number.
- E_T1_GRADE_Professional: Figure 7 presents the estimate graphically but prints no number.
- E_T1_GRADE_ComplierVsNonComplier: The exhibit Table S19 holds the only estimate but is missing from the transcription in Pass b.
- E_T1_CV_Professionals: The exhibit Table S18 holds the only estimate but is missing from the transcription in Pass b.
- E_T1_CV_Managers: The exhibit Table S18 holds the only estimate but is missing from the transcription in Pass b.
- E_T1_CV_ClericalService: The exhibit Table S18 holds the only estimate but is missing from the transcription in Pass b.
- E_T1_CV_Manual: The exhibit Table S18 holds the only estimate but is missing from the transcription in Pass b.
- E_T1_CV_Other: The exhibit Table S18 holds the only estimate but is missing from the transcription in Pass b.
- E_T1_USE_Under50Vs50Plus: The exhibit Table S25 holds the only estimate but is missing from the transcription in Pass b.
- E_T2_TIME_Freq: The estimate is shown in Figure 4 but no numerical value is printed.
- E_T2_TIME_Female: The estimate is shown in Figure 6 but no numerical value is printed.
- E_T2_TIME_Under40: The estimate is shown in Figure 6 but no numerical value is printed.
- E_T2_TIME_Degree: The estimate is shown in Figure 6 but no numerical value is printed.
- E_T2_TIME_Professional: The estimate is shown in Figure 6 but no numerical value is printed.
- E_T2_TIME_Under50Vs50Plus: The exhibit Table S25 holds the only estimate but is missing from the transcription in Pass b.
- E_T2_TIME_Mobile: The text states the effects are identical but provides no number.
- E_T2_GRADE_Female: Figure 7 plots the effect but prints no numbers, and the table prints the effect for Male.
- E_T2_GRADE_Under40: Figure 7 plots the effect but prints no numbers, and the table prints the effect for 40+.
- E_T2_GRADE_Degree: Figure 7 plots the effect but prints no numbers, and the table prints the effect for No degree.
- E_T2_GRADE_Professional: Figure 7 plots the effect but prints no numbers, and the table prints the effect for Non-professional.
- E_T3_TIME_Freq: The LATE of generative AI use on time spent for frequent users is plotted in Figure 4 but no numerical value is printed for the point estimate.
- E_T3_TIME_Female: The LATE of generative AI use on time spent for female respondents is plotted in Figure 6 but no numerical value is printed for the point estimate.
- E_T3_TIME_Under40: The LATE of generative AI use on time spent for respondents under 40 is plotted in Figure 6 but no numerical value is printed for the point estimate.
- E_T3_TIME_Degree: The LATE of generative AI use on time spent for respondents with a university degree is plotted in Figure 6 but no numerical value is printed for the point estimate.
- E_T3_TIME_Professional: The LATE of generative AI use on time spent for professionals is plotted in Figure 6 but no numerical value is printed for the point estimate.
- E_T3_TIME_NonComplier: The effect on non-compliers is plotted in Figure S7 but no numerical value is printed for the exact contrast between the assigned arms in this subgroup.
- E_T3_TIME_Mobile: The text states that within-treatment group performance is not affected by the type of device used, except in the comprehension task, but it prints no specific effect estimate for mobile device users.
- E_T3_GRADE_Female: The LATE of generative AI use on answer quality for female respondents is plotted in Figure 7 but no numerical value is printed for the point estimate.
- E_T3_GRADE_Under40: The LATE of generative AI use on answer quality for respondents under 40 is plotted in Figure 7 but no numerical value is printed for the point estimate.
- E_T3_GRADE_Degree: The LATE of generative AI use on answer quality for respondents with a university degree is plotted in Figure 7 but no numerical value is printed for the point estimate.
- E_T3_GRADE_Professional: The effect for professionals is presented in Figure 7 which provides visual points and confidence intervals but no exact numerical estimate, and the text does not supply the number.

*Pass c was asked in 5 request(s) of 40, 40, 40, 40, 29 estimands.*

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

3 task(s), 6 arm(s), 386 result row(s) (141 reference-arm rows, 282 marked main). Quotes found: 699/732.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time spent on the task | Full sample |  | reference | ✓ |  | 314.465 |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Full sample |  | main | ✓ |  |  |  | -134.010*** | 14.548 | *** | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  | 182.4 |  |  |  |  | Table S11, col Treatment, row Median time |
| T1 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  |  |  | -89.212*** | 9.79 | *** | Table S19, panel Panel A: Unconditional treatment effects, col Email Time (1), row Treatment |
| T1 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  |  |  | -86.298*** | 9.925 | *** | Table S21, col Email Time (1), row Treatment |
| T1 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  |  |  | -89.355*** | 9.892 | *** | Table S22, col Email Time (1), row Treatment |
| T1 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  |  |  | -128.419*** | 14.497 | *** | Table S23, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  |  |  | -133.717*** | 14.679 | *** | Table S24, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | C |  | Answer quality | Full sample |  | reference | ✓ |  | 2.982 |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | Full sample |  | main | ✓ |  |  |  | 1.262*** | 0.122 | *** | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | Full sample |  | robustness |  |  | 3.9 | 1.4 |  |  |  | Table S11, col Treatment, row Mean score (SD) |
| T1 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 0.840*** | 0.081 | *** | Table S19, panel Panel A: Unconditional treatment effects, col Email Score (4), row Treatment |
| T1 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 0.810*** | 0.082 | *** | Table S21, col Email Score (4), row Treatment |
| T1 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 0.840*** | 0.081 | *** | Table S22, col Email Score (4), row Treatment |
| T1 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 1.205*** | 0.123 | *** | Table S23, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 1.257*** | 0.122 | *** | Table S24, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | C |  | Time spent on the task | Infrequent AI user |  | reference | ✓ |  | 316.339 |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Infrequent AI user |  | main | ✓ |  |  |  | -139.413*** | 18.965 | *** | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Infrequent AI user |  | robustness |  |  |  |  | -85.635*** | 11.717 | *** | Table S20, col Email Time (1), row Treatment |
| T1 | C |  | Answer quality | Infrequent AI user |  | reference | ✓ |  | 3.07 |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | Infrequent AI user |  | main | ✓ |  |  |  | 1.334*** | 0.158 | *** | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | Infrequent AI user |  | robustness |  |  |  |  | 0.819*** | 0.097 | *** | Table S20, col Email Score (4), row Treatment |
| T1 | C |  | Time spent on the task | Frequent AI user vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | T1 | C | Time spent on the task | Frequent AI user vs Infrequent AI user |  | main | ✓ |  |  |  | 17.484 | 32.306 |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | T1 | C | Time spent on the task | Frequent AI user vs Infrequent AI user |  | robustness |  |  |  |  | 1.307 | 21.64 |  | Table S20, col Email Time (1), row Treatment x GPT frequent |
| T1 | C |  | Answer quality | Frequent AI user vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user |
| T1 | T1 | C | Answer quality | Frequent AI user vs Infrequent AI user |  | main | ✓ |  |  |  | 0.006 | 0.27 |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user |
| T1 | T1 | C | Answer quality | Frequent AI user vs Infrequent AI user |  | robustness |  |  |  |  | 0.108 | 0.179 |  | Table S20, col Email Score (4), row Treatment x GPT frequent |
| T1 | C |  | Time spent on the task | Male |  | reference | ✓ |  | 315.145 |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Male |  | main | ✓ |  |  |  | -141.754*** | 17.851 | *** | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Male |  | robustness |  |  |  |  | -93.433*** | 11.895 | *** | Table S20, col Email Time (1), row Treatment |
| T1 | T1 | C | Time spent on the task | Male |  | robustness |  |  |  |  | -88.236*** | 11.621 | *** | Table S21, col Email Time (1), row Treatment |
| T1 | C |  | Answer quality | Male |  | reference | ✓ |  | 2.877 |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | Male |  | main | ✓ |  |  |  | 1.405*** | 0.151 | *** | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | Male |  | robustness |  |  |  |  | 0.926*** | 0.098 | *** | Table S20, col Email Score (4), row Treatment |
| T1 | T1 | C | Answer quality | Male |  | robustness |  |  |  |  | 0.863*** | 0.096 | *** | Table S21, col Email Score (4), row Treatment |
| T1 | C |  | Time spent on the task | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | T1 | C | Time spent on the task | Female vs Male |  | main | ✓ |  |  |  | 23.157 | 30.79 |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | T1 | C | Time spent on the task | Female vs Male |  | robustness |  |  |  |  | 12.741 | 20.959 |  | Table S20, col Email Time (1), row Treatment x Female |
| T1 | T1 | C | Time spent on the task | Female vs Male |  | robustness |  |  |  |  | 6.441 | 22.347 |  | Table S21, col Email Time (1), row Treatment x Female |
| T1 | C |  | Answer quality | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female |
| T1 | T1 | C | Answer quality | Female vs Male |  | main | ✓ |  |  |  | -0.441 | 0.26 |  | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female |
| T1 | T1 | C | Answer quality | Female vs Male |  | robustness |  |  |  |  | -0.270 | 0.173 |  | Table S20, col Email Score (4), row Treatment x Female |
| T1 | T1 | C | Answer quality | Female vs Male |  | robustness |  |  |  |  | -0.198 | 0.184 |  | Table S21, col Email Score (4), row Treatment x Female |
| T1 | C |  | Time spent on the task | 40+ |  | reference | ✓ |  | 327.306 |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | 40+ |  | main | ✓ |  |  |  | -153.773*** | 21.911 | *** | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | C |  | Answer quality | 40+ |  | reference | ✓ |  | 3.036 |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | 40+ |  | main | ✓ |  |  |  | 1.218*** | 0.184 | *** | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | C |  | Time spent on the task | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | T1 | C | Time spent on the task | Under 40 vs 40+ |  | main | ✓ |  |  |  | 36.034 | 29.264 |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | C |  | Answer quality | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 |
| T1 | T1 | C | Answer quality | Under 40 vs 40+ |  | main | ✓ |  |  |  | 0.079 | 0.246 |  | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 |
| T1 | C |  | Time spent on the task | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 |
| T1 | T1 | C | Time spent on the task | Under 50 vs 50+ |  | main | ✓ |  |  |  | 115.879* | 45.201 | * | Table S25, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 50 |
| T1 | T1 | C | Time spent on the task | Under 50 vs 50+ |  | robustness |  |  |  |  | 35.910 | 24.319 |  | Table S20, col Email Time (1), row Treatment × Under 50 |
| T1 | T1 | C | Time spent on the task | Under 50 vs 50+ |  | robustness |  |  |  |  | 49.422 | 28.476 |  | Table S21, col Email Time (1), row Treatment × Under 50 |
| T1 | C |  | Answer quality | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 |
| T1 | T1 | C | Answer quality | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.241 | 0.379 |  | Table S25, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 50 |
| T1 | T1 | C | Answer quality | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.381 | 0.201 |  | Table S20, col Email Score (4), row Treatment × Under 50 |
| T1 | T1 | C | Answer quality | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.372 | 0.235 |  | Table S21, col Email Score (4), row Treatment × Under 50 |
| T1 | C |  | Time spent on the task | No degree |  | reference | ✓ |  | 305.677 |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | No degree |  | main | ✓ |  |  |  | -124.111*** | 32.341 | *** | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | No degree |  | robustness |  |  |  |  | -82.562*** | 21.767 | *** | Table S20, col Email Time (1), row Treatment |
| T1 | T1 | C | Time spent on the task | No degree |  | robustness |  |  |  |  | -66.839*** | 19.235 | *** | Table S21, col Email Time (1), row Treatment |
| T1 | C |  | Answer quality | No degree |  | reference | ✓ |  | 2.896 |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | No degree |  | main | ✓ |  |  |  | 1.094*** | 0.27 | *** | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | No degree |  | robustness |  |  |  |  | 0.728*** | 0.178 | *** | Table S20, col Email Score (4), row Treatment |
| T1 | T1 | C | Answer quality | No degree |  | robustness |  |  |  |  | 0.683*** | 0.157 | *** | Table S21, col Email Score (4), row Treatment |
| T1 | C |  | Time spent on the task | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | T1 | C | Time spent on the task | Degree vs No degree |  | main | ✓ |  |  |  | -11.028 | 36.303 |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | T1 | C | Time spent on the task | Degree vs No degree |  | robustness |  |  |  |  | -7.644 | 24.451 |  | Table S20, col Email Time (1), row Treatment x Uni |
| T1 | T1 | C | Time spent on the task | Degree vs No degree |  | robustness |  |  |  |  | -25.873 | 22.569 |  | Table S21, col Email Time (1), row Treatment x Uni |
| T1 | C |  | Answer quality | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree |
| T1 | T1 | C | Answer quality | Degree vs No degree |  | main | ✓ |  |  |  | 0.215 | 0.303 |  | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree |
| T1 | T1 | C | Answer quality | Degree vs No degree |  | robustness |  |  |  |  | 0.146 | 0.2 |  | Table S20, col Email Score (4), row Treatment x Uni |
| T1 | T1 | C | Answer quality | Degree vs No degree |  | robustness |  |  |  |  | 0.174 | 0.184 |  | Table S21, col Email Score (4), row Treatment x Uni |
| T1 | C |  | Time spent on the task | Non-professional |  | reference | ✓ |  | 305.279 |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Non-professional |  | main | ✓ |  |  |  | -131.182*** | 26.415 | *** | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | Time spent on the task | Non-professional |  | robustness |  |  |  |  | -84.341*** | 17.176 | *** | Table S20, col Email Time (1), row Treatment |
| T1 | T1 | C | Time spent on the task | Non-professional |  | robustness |  |  |  |  | -75.754*** | 16.303 | *** | Table S21, col Email Time (1), row Treatment |
| T1 | C |  | Answer quality | Non-professional |  | reference | ✓ |  | 2.891 |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | Non-professional |  | main | ✓ |  |  |  | 1.324*** | 0.222 | *** | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | Answer quality | Non-professional |  | robustness |  |  |  |  | 0.851*** | 0.141 | *** | Table S20, col Email Score (4), row Treatment |
| T1 | T1 | C | Answer quality | Non-professional |  | robustness |  |  |  |  | 0.803*** | 0.134 | *** | Table S21, col Email Score (4), row Treatment |
| T1 | C |  | Time spent on the task | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | T1 | C | Time spent on the task | Professional vs Non-professional |  | main | ✓ |  |  |  | -4.803 | 31.667 |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | T1 | C | Time spent on the task | Professional vs Non-professional |  | robustness |  |  |  |  | -7.522 | 20.914 |  | Table S20, col Email Time (1), row Treatment x Professional |
| T1 | T1 | C | Time spent on the task | Professional vs Non-professional |  | robustness |  |  |  |  | -17.507 | 20.567 |  | Table S21, col Email Time (1), row Treatment x Professional |
| T1 | C |  | Answer quality | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional |
| T1 | T1 | C | Answer quality | Professional vs Non-professional |  | main | ✓ |  |  |  | -0.095 | 0.266 |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional |
| T1 | T1 | C | Answer quality | Professional vs Non-professional |  | robustness |  |  |  |  | -0.021 | 0.172 |  | Table S20, col Email Score (4), row Treatment x Professional |
| T1 | T1 | C | Answer quality | Professional vs Non-professional |  | robustness |  |  |  |  | 0.004 | 0.169 |  | Table S21, col Email Score (4), row Treatment x Professional |
| T1 | C |  | Time spent on the task | Complier |  | reference | ✓ |  | 312.072 |  |  |  |  | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment |
| T1 | T1 | C | Time spent on the task | Complier |  | main | ✓ |  |  |  | -116.245*** | 10.466 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Time (1), row Treatment |
| T1 | C |  | Answer quality | Complier |  | reference | ✓ |  | 3.147 |  |  |  |  | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Score (4), row Treatment |
| T1 | T1 | C | Answer quality | Complier |  | main | ✓ |  |  |  | 1.061*** | 0.084 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Email Score (4), row Treatment |
| T1 | C |  | Time spent on the task | Non-complier |  | reference | ✓ |  | 312.072 |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Email Time (1), row Treatment |
| T1 | T1 | C | Time spent on the task | Non-complier |  | main | ✓ |  |  |  | -41.831** | 15.286 | ** | Table S19, panel Panel B: Interaction treatment x compliance, col Email Time (1), row Treatment |
| T1 | C |  | Answer quality | Non-complier |  | reference | ✓ |  | 3.147 |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Email Score (4), row Treatment |
| T1 | T1 | C | Answer quality | Non-complier |  | main | ✓ |  |  |  | -0.063 | 0.123 |  | Table S19, panel Panel B: Interaction treatment x compliance, col Email Score (4), row Treatment |
| T1 | C |  | Time spent on the task | Complier vs Non-complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Email Time (1), row Treatment x AI Use |
| T1 | T1 | C | Time spent on the task | Complier vs Non-complier |  | main | ✓ |  |  |  | 28.252 | 29.75 |  | Table S19, panel Panel B: Interaction treatment x compliance, col Email Time (1), row Treatment x AI Use |
| T1 | C |  | Answer quality | Mobile device |  | reference | ✓ |  | 3.1 | 1.2 |  |  |  | Table S12, panel Email, row Mean score (SD) |
| T1 | T1 | C | Answer quality | Mobile device |  | main | ✓ |  | 3.9 | 1.4 |  |  |  | Table S12, panel Email, row Mean score (SD) |
| T1 | C |  | Answer quality | Other device |  | reference | ✓ |  | 3.1 | 1.2 |  |  |  | Table S12, panel Email, row Mean score (SD) |
| T1 | T1 | C | Answer quality | Other device |  | main | ✓ |  | 3.9 | 1.4 |  |  |  | Table S12, panel Email, row Mean score (SD) |
| T1 | C |  | Answer quality | inter-coder subsample |  | reference | ✓ | 49 | 3.3 | 1.3 |  |  |  | Table S10, col Email ∆, row GPT-4 |
| T1 | T1 | C | Answer quality | inter-coder subsample |  | main | ✓ | 51 | 4.1 | 1.3 | 0.8 |  |  | Table S10, col Email ∆, row GPT-4 |
| T1 | T1 | C | Answer quality | inter-coder subsample |  | robustness |  | 51 | 4.0 | 1.2 | 0.9 |  |  | Table S10, col Email ∆, row R1 |
| T1 | T1 | C | Answer quality | inter-coder subsample |  | robustness |  | 51 | 4.3 | 1.1 | 0.9 |  |  | Table S10, col Email ∆, row R2 |
| T1 | C |  | Coefficient of variation of the grades | Full sample |  | reference | ✓ |  | 38.344 |  |  |  |  | Table 2, col CV Treated / CV Control, row Email |
| T1 | T1 | C | Coefficient of variation of the grades | Full sample |  | main | ✓ |  | 36.227 |  |  |  | 0.098 | Table 2, col CV Treated / CV Control, row Email |
| T1 | C |  | Use of ChatGPT (compliance) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | T1 | C | Use of ChatGPT (compliance) | Full sample |  | main | ✓ |  |  |  | 0.666*** | 0.022 |  | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | C |  | Use of ChatGPT (compliance) | Frequent AI user vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel B: First stage, col Email Time (1), row Treatment × Frequent AI user |
| T1 | T1 | C | Use of ChatGPT (compliance) | Frequent AI user vs Infrequent AI user |  | main | ✓ |  |  |  | 0.077 | 0.047 |  | Table S2, panel Panel B: First stage, col Email Time (1), row Treatment × Frequent AI user |
| T1 | C |  | Use of ChatGPT (compliance) | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel B: First stage, col Email Time (1), row Treatment × Female |
| T1 | T1 | C | Use of ChatGPT (compliance) | Female vs Male |  | main | ✓ |  |  |  | 0.021 | 0.048 |  | Table S3, panel Panel B: First stage, col Email Time (1), row Treatment × Female |
| T1 | C |  | Use of ChatGPT (compliance) | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel B: First stage, col Email Time (1), row Treatment × Under 40 |
| T1 | T1 | C | Use of ChatGPT (compliance) | Under 40 vs 40+ |  | main | ✓ |  |  |  | 0.054 | 0.044 |  | Table S4, panel Panel B: First stage, col Email Time (1), row Treatment × Under 40 |
| T1 | C |  | Use of ChatGPT (compliance) | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel B: First stage, col Email Time (1), row Treatment × Degree |
| T1 | T1 | C | Use of ChatGPT (compliance) | Degree vs No degree |  | main | ✓ |  |  |  | 0.002 | 0.055 |  | Table S5, panel Panel B: First stage, col Email Time (1), row Treatment × Degree |
| T1 | C |  | Use of ChatGPT (compliance) | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel B: First stage, col Email Time (1), row Treatment × Professional |
| T1 | T1 | C | Use of ChatGPT (compliance) | Professional vs Non-professional |  | main | ✓ |  |  |  | 0.033 | 0.048 |  | Table S6, panel Panel B: First stage, col Email Time (1), row Treatment × Professional |
| T1 | C |  | Use of ChatGPT (compliance) | Mobile device |  | reference | ✓ |  | 5 |  |  |  |  | Table S12, panel Email, row AI: Yes |
| T1 | T1 | C | Use of ChatGPT (compliance) | Mobile device |  | main | ✓ |  | 75 |  |  |  |  | Table S12, panel Email, row AI: Yes |
| T1 | C |  | Use of ChatGPT (compliance) | Other device |  | reference | ✓ |  | 15 |  |  |  |  | Table S12, panel Email, row AI: Yes |
| T1 | T1 | C | Use of ChatGPT (compliance) | Other device |  | main | ✓ |  | 73 |  |  |  |  | Table S12, panel Email, row AI: Yes |
| T1 | C |  | Use of ChatGPT (compliance) | 15 - 35 |  | reference | ✓ |  | 12 |  |  |  |  | Table S16, panel Email, row 15 - 35 |
| T1 | T1 | C | Use of ChatGPT (compliance) | 15 - 35 |  | main | ✓ |  | 84 |  |  |  |  | Table S16, panel Email, row 15 - 35 |
| T1 | C |  | Use of ChatGPT (compliance) | 36 - 50 |  | reference | ✓ |  | 5 |  |  |  |  | Table S16, panel Email, row 36 - 50 |
| T1 | T1 | C | Use of ChatGPT (compliance) | 36 - 50 |  | main | ✓ |  | 75 |  |  |  |  | Table S16, panel Email, row 36 - 50 |
| T1 | C |  | Use of ChatGPT (compliance) | 51+ |  | reference | ✓ |  | 3 |  |  |  |  | Table S16, panel Email, row 51+ |
| T1 | T1 | C | Use of ChatGPT (compliance) | 51+ |  | main | ✓ |  | 53 |  |  |  |  | Table S16, panel Email, row 51+ |
| T1 | C |  | Turnitin AI detection score | Full sample |  | reference | ✓ |  | 86.7 |  |  |  |  | Table S17, col Email Treat. / Email Control, row Mean |
| T1 | T1 | C | Turnitin AI detection score | Full sample |  | main | ✓ |  | 97.8 |  |  |  |  | Table S17, col Email Treat. / Email Control, row Mean |
| T2 | C |  | Time spent on the task | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Time spent on the task | Full sample |  | main | ✓ |  |  |  | -234.902*** | 18.99 |  | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | C |  | Time spent on the task | Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Time spent on the task | Infrequent AI user |  | main | ✓ |  |  |  | -230.298*** | 24.29 |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | C |  | Time spent on the task | Frequent AI user vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user |
| T2 | T1 | C | Time spent on the task | Frequent AI user vs Infrequent AI user |  | main | ✓ |  |  |  | -19.931 | 42.51 |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user |
| T2 | C |  | Time spent on the task | Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Time spent on the task | Male |  | main | ✓ |  |  |  | -245.248*** | 22.665 |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | C |  | Time spent on the task | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female |
| T2 | T1 | C | Time spent on the task | Female vs Male |  | main | ✓ |  |  |  | 33.796 | 41.507 |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female |
| T2 | C |  | Time spent on the task | 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Time spent on the task | 40+ |  | main | ✓ |  |  |  | -268.751*** | 28.516 |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | C |  | Time spent on the task | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 |
| T2 | T1 | C | Time spent on the task | Under 40 vs 40+ |  | main | ✓ |  |  |  | 61.717 | 38.146 |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 |
| T2 | C |  | Time spent on the task | No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Time spent on the task | No degree |  | main | ✓ |  |  |  | -191.893*** | 41.054 |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | C |  | Time spent on the task | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree |
| T2 | T1 | C | Time spent on the task | Degree vs No degree |  | main | ✓ |  |  |  | -55.758 | 46.408 |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree |
| T2 | C |  | Time spent on the task | Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | Time spent on the task | Non-professional |  | main | ✓ |  |  |  | -205.098*** | 34.547 |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | C |  | Time spent on the task | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional |
| T2 | T1 | C | Time spent on the task | Professional vs Non-professional |  | main | ✓ |  |  |  | -43.670 | 41.413 |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional |
| T2 | C |  | Time spent on the task | Complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Ass. Time (2), row Treatment |
| T2 | T1 | C | Time spent on the task | Complier |  | main | ✓ |  |  |  | -211.197*** | 13.946 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Ass. Time (2), row Treatment |
| T2 | C |  | Time spent on the task | Non-complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Time (2), row Treatment |
| T2 | T1 | C | Time spent on the task | Non-complier |  | main | ✓ |  |  |  | -44.803* | 19.457 | * | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Time (2), row Treatment |
| T2 | C |  | Time spent on the task | Complier vs Non-complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Time (2), row Treatment x AI Use |
| T2 | T1 | C | Time spent on the task | Complier vs Non-complier |  | main | ✓ |  |  |  | -17.611 | 43.225 |  | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Time (2), row Treatment x AI Use |
| T2 | C |  | Answer quality | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Answer quality | Full sample |  | main | ✓ |  |  |  | 0.645*** | 0.095 | *** | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 0.431*** | 0.064 | *** | Table S19, panel Panel A: Unconditional treatment effects, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 0.446*** | 0.064 | *** | Table S21, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 0.436*** | 0.064 | *** | Table S22, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 0.640*** | 0.092 | *** | Table S23, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 0.652*** | 0.095 | *** | Table S24, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | C |  | Answer quality | Frequent AI user |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Answer quality | Frequent AI user |  | main | ✓ |  |  |  |  |  |  | text |
| T2 | C |  | Answer quality | Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Answer quality | Infrequent AI user |  | main | ✓ |  |  |  | 0.459*** | 0.122 | *** | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | C |  | Answer quality | Frequent AI user vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user |
| T2 | T1 | C | Answer quality | Frequent AI user vs Infrequent AI user |  | main | ✓ |  |  |  | 0.623** | 0.214 | ** | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user |
| T2 | T1 | C | Answer quality | Frequent AI user vs Infrequent AI user |  | robustness |  |  |  |  | 0.446*** | 0.141 | *** | Table S20, col Ass. Score (5), row Treatment x GPT frequent |
| T2 | C |  | Answer quality | Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Answer quality | Male |  | main | ✓ |  |  |  | 0.659*** | 0.113 | *** | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | C |  | Answer quality | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female |
| T2 | T1 | C | Answer quality | Female vs Male |  | main | ✓ |  |  |  | -0.045 | 0.208 |  | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female |
| T2 | T1 | C | Answer quality | Female vs Male |  | robustness |  |  |  |  | -0.053 | 0.137 |  | Table S20, col Ass. Score (5), row Treatment x Female |
| T2 | T1 | C | Answer quality | Female vs Male |  | robustness |  |  |  |  | -0.050 | 0.144 |  | Table S21, col Ass. Score (5), row Treatment x Female |
| T2 | C |  | Answer quality | 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Answer quality | 40+ |  | main | ✓ |  |  |  | 0.653*** | 0.142 | *** | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | C |  | Answer quality | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 |
| T2 | T1 | C | Answer quality | Under 40 vs 40+ |  | main | ✓ |  |  |  | -0.010 | 0.19 |  | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 |
| T2 | C |  | Answer quality | No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Answer quality | No degree |  | main | ✓ |  |  |  | 0.626** | 0.205 | ** | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | C |  | Answer quality | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree |
| T2 | T1 | C | Answer quality | Degree vs No degree |  | main | ✓ |  |  |  | 0.037 | 0.232 |  | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree |
| T2 | T1 | C | Answer quality | Degree vs No degree |  | robustness |  |  |  |  | 0.012 | 0.159 |  | Table S20, col Ass. Score (5), row Treatment x Uni |
| T2 | T1 | C | Answer quality | Degree vs No degree |  | robustness |  |  |  |  | -0.090 | 0.144 |  | Table S21, col Ass. Score (5), row Treatment x Uni |
| T2 | C |  | Answer quality | Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | Answer quality | Non-professional |  | main | ✓ |  |  |  | 0.604*** | 0.172 | *** | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | C |  | Answer quality | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional |
| T2 | T1 | C | Answer quality | Professional vs Non-professional |  | main | ✓ |  |  |  | 0.050 | 0.206 |  | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional |
| T2 | T1 | C | Answer quality | Professional vs Non-professional |  | robustness |  |  |  |  | 0.054 | 0.136 |  | Table S20, col Ass. Score (5), row Treatment x Professional |
| T2 | T1 | C | Answer quality | Professional vs Non-professional |  | robustness |  |  |  |  | 0.050 | 0.132 |  | Table S21, col Ass. Score (5), row Treatment x Professional |
| T2 | C |  | Answer quality | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 50 |
| T2 | T1 | C | Answer quality | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.067 | 0.263 |  | Table S25, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 50 |
| T2 | T1 | C | Answer quality | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.110 | 0.16 |  | Table S20, col Ass. Score (5), row Treatment × Under 50 |
| T2 | T1 | C | Answer quality | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.099 | 0.184 |  | Table S21, col Ass. Score (5), row Treatment × Under 50 |
| T2 | C |  | Answer quality | Complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Answer quality | Complier |  | main | ✓ |  |  |  | 0.601*** | 0.069 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Ass. Score (5), row Treatment |
| T2 | C |  | Answer quality | Non-complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Answer quality | Non-complier |  | main | ✓ |  |  |  | -0.129 | 0.096 |  | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Score (5), row Treatment |
| T2 | C |  | Answer quality | Complier vs Non-complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Score (5), row Treatment x AI Use |
| T2 | T1 | C | Answer quality | Complier vs Non-complier |  | main | ✓ |  |  |  | 1.289*** | 0.214 | *** | Table S19, panel Panel B: Interaction treatment x compliance, col Ass. Score (5), row Treatment x AI Use |
| T2 | C |  | Answer quality | Mobile device |  | reference | ✓ | 386 | 2.4 | 0.9 |  |  |  | Table S12, panel Assessment, col Treatment group Mobile device, row Mean score (SD) |
| T2 | T1 | C | Answer quality | Mobile device |  | main | ✓ | 346 | 2.8 | 1.2 |  |  |  | Table S12, panel Assessment, col Treatment group Mobile device, row Mean score (SD) |
| T2 | C |  | Answer quality | Other device |  | reference | ✓ | 151 | 2.4 | 0.8 |  |  |  | Table S12, panel Assessment, col Treatment group Other device, row Mean score (SD) |
| T2 | T1 | C | Answer quality | Other device |  | main | ✓ | 158 | 2.9 | 1.2 |  |  |  | Table S12, panel Assessment, col Treatment group Other device, row Mean score (SD) |
| T2 | C |  | Answer quality | inter-coder subsample |  | reference | ✓ | 49 | 2.4 | 1.3 |  |  |  | Table S10, col Assessment ∆, row GPT-4 |
| T2 | T1 | C | Answer quality | inter-coder subsample |  | main | ✓ | 51 | 2.9 | 1.1 | 0.5 |  |  | Table S10, col Assessment ∆, row GPT-4 |
| T2 | T1 | C | Answer quality | inter-coder subsample |  | robustness |  |  | 3.1 | 1.2 | 0.3 |  |  | Table S10, col Assessment ∆, row R1 |
| T2 | T1 | C | Answer quality | inter-coder subsample |  | robustness |  |  | 3.3 | 1.1 | 0.6 |  |  | Table S10, col Assessment ∆, row R2 |
| T2 | C |  | Coefficient of variation of the grades | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col F-statistic, row Assessment |
| T2 | T1 | C | Coefficient of variation of the grades | Full sample |  | main | ✓ |  |  |  |  |  | 0.0 | Table 2, col F-statistic, row Assessment |
| T2 | C |  | Coefficient of variation of the grades | Professionals |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Professionals, col F-statistic, row Assess. |
| T2 | T1 | C | Coefficient of variation of the grades | Professionals |  | main | ✓ |  |  |  |  |  | 0.004 | Table S18, panel Professionals, col F-statistic, row Assess. |
| T2 | C |  | Coefficient of variation of the grades | Managers |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Managers, col F-statistic, row Assess. |
| T2 | T1 | C | Coefficient of variation of the grades | Managers |  | main | ✓ |  |  |  |  |  | 0.164 | Table S18, panel Managers, col F-statistic, row Assess. |
| T2 | C |  | Coefficient of variation of the grades | Clerical & Service |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Clerical & Service, col F-statistic, row Assess. |
| T2 | T1 | C | Coefficient of variation of the grades | Clerical & Service |  | main | ✓ |  |  |  |  |  | 0.113 | Table S18, panel Clerical & Service, col F-statistic, row Assess. |
| T2 | C |  | Coefficient of variation of the grades | Manual |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Manual, col F-statistic, row Assess. |
| T2 | T1 | C | Coefficient of variation of the grades | Manual |  | main | ✓ |  |  |  |  |  | 0.03 | Table S18, panel Manual, col F-statistic, row Assess. |
| T2 | C |  | Coefficient of variation of the grades | Other |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Other, col F-statistic, row Assess. |
| T2 | T1 | C | Coefficient of variation of the grades | Other |  | main | ✓ |  |  |  |  |  | 0.421 | Table S18, panel Other, col F-statistic, row Assess. |
| T2 | C |  | Use of ChatGPT (compliance) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel B: First stage, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Use of ChatGPT (compliance) | Full sample |  | main | ✓ |  |  |  | 0.668*** | 0.022 | *** | Table S1, panel Panel B: First stage, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Use of ChatGPT (compliance) | Full sample |  | robustness |  |  |  |  | 0.697*** | 0.021 | *** | Table S23, panel Panel B: First stage, col Ass. Score (5), row Treatment |
| T2 | T1 | C | Use of ChatGPT (compliance) | Full sample |  | robustness |  |  |  |  | 0.669*** | 0.022 | *** | Table S24, panel Panel B: First stage, col Ass. Score (5), row Treatment |
| T2 | C |  | Use of ChatGPT (compliance) | Frequent AI user vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel B: First stage, col Ass. Score (5), row Treatment × Frequent AI user |
| T2 | T1 | C | Use of ChatGPT (compliance) | Frequent AI user vs Infrequent AI user |  | main | ✓ |  |  |  | 0.051 | 0.047 |  | Table S2, panel Panel B: First stage, col Ass. Score (5), row Treatment × Frequent AI user |
| T2 | C |  | Use of ChatGPT (compliance) | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel B: First stage, col Ass. Score (5), row Treatment × Female |
| T2 | T1 | C | Use of ChatGPT (compliance) | Female vs Male |  | main | ✓ |  |  |  | -0.037 | 0.047 |  | Table S3, panel Panel B: First stage, col Ass. Score (5), row Treatment × Female |
| T2 | C |  | Use of ChatGPT (compliance) | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel B: First stage, col Ass. Score (5), row Treatment × Under 40 |
| T2 | T1 | C | Use of ChatGPT (compliance) | Under 40 vs 40+ |  | main | ✓ |  |  |  | 0.052 | 0.043 |  | Table S4, panel Panel B: First stage, col Ass. Score (5), row Treatment × Under 40 |
| T2 | C |  | Use of ChatGPT (compliance) | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel B: First stage, col Ass. Score (5), row Treatment × Degree |
| T2 | T1 | C | Use of ChatGPT (compliance) | Degree vs No degree |  | main | ✓ |  |  |  | -0.020 | 0.054 |  | Table S5, panel Panel B: First stage, col Ass. Score (5), row Treatment × Degree |
| T2 | C |  | Use of ChatGPT (compliance) | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel B: First stage, col Ass. Score (5), row Treatment × Professional |
| T2 | T1 | C | Use of ChatGPT (compliance) | Professional vs Non-professional |  | main | ✓ |  |  |  | 0.033 | 0.047 |  | Table S6, panel Panel B: First stage, col Ass. Score (5), row Treatment × Professional |
| T2 | C |  | Use of ChatGPT (compliance) | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel B: First stage, col Ass. Score (5), row Treatment × Under 50 |
| T2 | T1 | C | Use of ChatGPT (compliance) | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.107* | 0.054 | * | Table S25, panel Panel B: First stage, col Ass. Score (5), row Treatment × Under 50 |
| T2 | C |  | Use of ChatGPT (compliance) | Mobile device |  | reference | ✓ | 386 | 3 |  |  |  |  | Table S12, panel Assessment, col Mobile device, row AI: Yes |
| T2 | T1 | C | Use of ChatGPT (compliance) | Mobile device |  | main | ✓ | 346 | 70 |  |  |  |  | Table S12, panel Assessment, col Mobile device, row AI: Yes |
| T2 | C |  | Use of ChatGPT (compliance) | Other device |  | reference | ✓ | 151 | 13 |  |  |  |  | Table S12, panel Assessment, col Other device, row AI: Yes |
| T2 | T1 | C | Use of ChatGPT (compliance) | Other device |  | main | ✓ | 158 | 77 |  |  |  |  | Table S12, panel Assessment, col Other device, row AI: Yes |
| T2 | C |  | Use of ChatGPT (compliance) | 15 - 35 |  | reference | ✓ | 212 | 8 |  |  |  |  | Table S16, panel Assessment, col Complier / Non-complier, row 15 - 35 |
| T2 | T1 | C | Use of ChatGPT (compliance) | 15 - 35 |  | main | ✓ | 190 | 81 |  |  |  |  | Table S16, panel Assessment, col Complier / Non-complier, row 15 - 35 |
| T2 | C |  | Use of ChatGPT (compliance) | 36 - 50 |  | reference | ✓ | 231 | 4 |  |  |  |  | Table S16, panel Assessment, col Complier / Non-complier, row 36 - 50 |
| T2 | T1 | C | Use of ChatGPT (compliance) | 36 - 50 |  | main | ✓ | 216 | 71 |  |  |  |  | Table S16, panel Assessment, col Complier / Non-complier, row 36 - 50 |
| T2 | C |  | Use of ChatGPT (compliance) | 51+ |  | reference | ✓ | 94 | 2 |  |  |  |  | Table S16, panel Assessment, col Complier / Non-complier, row 51+ |
| T2 | T1 | C | Use of ChatGPT (compliance) | 51+ |  | main | ✓ | 98 | 59 |  |  |  |  | Table S16, panel Assessment, col Complier / Non-complier, row 51+ |
| T2 | C |  | Turnitin AI detection score | Full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table S17, col Assessment Control / Assessment Treat., row Mean |
| T2 | T1 | C | Turnitin AI detection score | Full sample |  | main | ✓ |  | 25.2 |  |  |  |  | Table S17, col Assessment Control / Assessment Treat., row Mean |
| T3 | C |  | Time spent on the task | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Full sample |  | main | ✓ |  |  |  | -101.230*** | 17.993 | <0.001 | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  |  |  | -63.840*** | 11.439 | <0.001 | Table S19, panel Panel A: Unconditional treatment effects, col Comp.Time (3), row Treatment |
| T3 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  |  |  | -65.938*** | 11.491 | <0.001 | Table S21, col Comp.Time (3), row Treatment |
| T3 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  |  |  | -64.704*** | 11.51 | <0.001 | Table S22, col Comp.Time (3), row Treatment |
| T3 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  |  |  | -99.492*** | 17.228 | <0.001 | Table S23, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  |  |  | -103.046*** | 18.236 | <0.001 | Table S24, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Full sample |  | robustness |  |  | 212.6 |  |  |  |  | Table S11, panel Comprehension, col Control / Treatment, row Median time |
| T3 | C |  | Time spent on the task | Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Infrequent AI user |  | main | ✓ |  |  |  | -95.276*** | 23.208 | <0.001 | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Frequent AI user vs Infrequent AI user |  | supporting |  |  |  |  | -17.493 | 40.234 |  | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user |
| T3 | T1 | C | Time spent on the task | Frequent AI user vs Infrequent AI user |  | robustness |  |  |  |  | -16.657 | 25.34 |  | Table S20, col Comp.Time (3), row Treatment x GPT frequent |
| T3 | C |  | Time spent on the task | Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Male |  | main | ✓ |  |  |  | -121.829*** | 21.717 | <0.001 | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Female vs Male |  | supporting |  |  |  |  | 64.484 | 38.598 |  | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female |
| T3 | T1 | C | Time spent on the task | Female vs Male |  | robustness |  |  |  |  | 41.309 | 24.471 |  | Table S20, col Comp.Time (3), row Treatment x Female |
| T3 | T1 | C | Time spent on the task | Female vs Male |  | robustness |  |  |  |  | 25.519 | 25.883 |  | Table S21, col Comp.Time (3), row Treatment x Female |
| T3 | C |  | Time spent on the task | 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | 40+ |  | main | ✓ |  |  |  | -103.761*** | 28.341 | <0.001 | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | C |  | Time spent on the task | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 |
| T3 | T1 | C | Time spent on the task | Under 40 vs 40+ |  | main | ✓ |  |  |  | 3.525 | 36.502 |  | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 |
| T3 | C |  | Time spent on the task | No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | No degree |  | main | ✓ |  |  |  | -91.311* | 42.779 | <0.05 | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Degree vs No degree |  | supporting |  |  |  |  | -14.318 | 47.327 |  | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree |
| T3 | T1 | C | Time spent on the task | Degree vs No degree |  | robustness |  |  |  |  | -13.461 | 28.461 |  | Table S20, col Comp.Time (3), row Treatment x Uni |
| T3 | T1 | C | Time spent on the task | Degree vs No degree |  | robustness |  |  |  |  | -39.357 | 25.99 |  | Table S21, col Comp.Time (3), row Treatment x Uni |
| T3 | C |  | Time spent on the task | Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Non-professional |  | main | ✓ |  |  |  | -109.294*** | 30.318 | <0.001 | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | Time spent on the task | Professional vs Non-professional |  | supporting |  |  |  |  | 12.397 | 37.703 |  | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional |
| T3 | T1 | C | Time spent on the task | Professional vs Non-professional |  | robustness |  |  |  |  | 11.975 | 24.44 |  | Table S20, col Comp.Time (3), row Treatment x Professional |
| T3 | T1 | C | Time spent on the task | Professional vs Non-professional |  | robustness |  |  |  |  | -10.098 | 23.829 |  | Table S21, col Comp.Time (3), row Treatment x Professional |
| T3 | T1 | C | Time spent on the task | Under 50 vs 50+ |  | robustness |  |  |  |  | 33.710 | 55.443 |  | Table S25, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 50 |
| T3 | T1 | C | Time spent on the task | Under 50 vs 50+ |  | robustness |  |  |  |  | -1.975 | 28.41 |  | Table S20, col Comp.Time (3), row Treatment × Under 50 |
| T3 | T1 | C | Time spent on the task | Under 50 vs 50+ |  | robustness |  |  |  |  | 6.741 | 33.003 |  | Table S21, col Comp.Time (3), row Treatment × Under 50 |
| T3 | C |  | Time spent on the task | Complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Comp.Time (3), row Treatment |
| T3 | T1 | C | Time spent on the task | Complier |  | main | ✓ |  |  |  | -88.204*** | 12.315 | <0.001 | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Comp.Time (3), row Treatment |
| T3 | C |  | Time spent on the task | Complier vs Non-complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Comp.Time (3), row Treatment x AI Use |
| T3 | T1 | C | Time spent on the task | Complier vs Non-complier |  | main | ✓ |  |  |  | 91.493** | 38.47 | <0.01 | Table S19, panel Panel B: Interaction treatment x compliance, col Comp.Time (3), row Treatment x AI Use |
| T3 | C |  | Answer quality | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Full sample |  | main | ✓ |  |  |  | 2.137*** | 0.117 | <0.001 | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 1.348*** | 0.081 | <0.001 | Table S19, panel Panel A: Unconditional treatment effects, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 1.424*** | 0.082 | <0.001 | Table S21, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 1.344*** | 0.081 | <0.001 | Table S22, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 2.149*** | 0.113 | <0.001 | Table S23, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Full sample |  | robustness |  |  |  |  | 2.141*** | 0.117 | <0.001 | Table S24, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Full sample |  | robustness |  |  | 3.4 | 1.6 |  |  |  | Table S11, panel Comprehension, col Control / Treatment, row Mean score (SD) |
| T3 | C |  | Answer quality | Frequent AI user |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C | Answer quality | Frequent AI user |  | main | ✓ |  |  |  | 2.596 |  |  | text |
| T3 | C |  | Answer quality | Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Infrequent AI user |  | main | ✓ |  |  |  | 2.000*** | 0.152 | <0.001 | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Frequent AI user vs Infrequent AI user |  | supporting |  |  |  |  | 0.596* | 0.263 | <0.05 | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user |
| T3 | T1 | C | Answer quality | Frequent AI user vs Infrequent AI user |  | robustness |  |  |  |  | 0.497*** | 0.179 | <0.001 | Table S20, col Comp. Score (6), row Treatment x GPT frequent |
| T3 | C |  | Answer quality | Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Male |  | main | ✓ |  |  |  | 2.091*** | 0.141 | <0.001 | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Female vs Male |  | supporting |  |  |  |  | 0.137 | 0.25 |  | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female |
| T3 | T1 | C | Answer quality | Female vs Male |  | robustness |  |  |  |  | 0.069 | 0.174 |  | Table S20, col Comp. Score (6), row Treatment x Female |
| T3 | T1 | C | Answer quality | Female vs Male |  | robustness |  |  |  |  | 0.059 | 0.184 |  | Table S21, col Comp. Score (6), row Treatment x Female |
| T3 | C |  | Answer quality | 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | 40+ |  | main | ✓ |  |  |  | 2.267*** | 0.184 | <0.001 | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | C |  | Answer quality | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 |
| T3 | T1 | C | Answer quality | Under 40 vs 40+ |  | main | ✓ |  |  |  | -0.229 | 0.236 |  | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 |
| T3 | C |  | Answer quality | No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | No degree |  | main | ✓ |  |  |  | 2.248*** | 0.275 | <0.001 | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Degree vs No degree |  | supporting |  |  |  |  | -0.122 | 0.305 |  | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree |
| T3 | T1 | C | Answer quality | Degree vs No degree |  | robustness |  |  |  |  | 0.030 | 0.201 |  | Table S20, col Comp. Score (6), row Treatment x Uni |
| T3 | T1 | C | Answer quality | Degree vs No degree |  | robustness |  |  |  |  | -0.117 | 0.183 |  | Table S21, col Comp. Score (6), row Treatment x Uni |
| T3 | C |  | Answer quality | Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Non-professional |  | main | ✓ |  |  |  | 2.161*** | 0.196 | *** | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | Answer quality | Non-professional |  | robustness |  |  |  |  | 1.420*** | 0.142 | *** | Table S20, col Comp. Score (6), row Treatment |
| T3 | C |  | Answer quality | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional |
| T3 | T1 | C | Answer quality | Professional vs Non-professional |  | main | ✓ |  |  |  | -0.048 | 0.243 |  | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional |
| T3 | T1 | C | Answer quality | Professional vs Non-professional |  | robustness |  |  |  |  | -0.115 | 0.173 |  | Table S20, col Comp. Score (6), row Treatment x Professional |
| T3 | C |  | Answer quality | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 50 |
| T3 | T1 | C | Answer quality | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.220 |  |  | Table S25, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 50 |
| T3 | T1 | C | Answer quality | Under 50 vs 50+ |  | robustness |  |  |  |  | 0.514* | 0.202 | * | Table S20, col Comp. Score (6), row Treatment × Under 50 |
| T3 | C |  | Answer quality | Complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Answer quality | Complier |  | main | ✓ |  |  |  | 1.989*** | 0.08 | *** | Table S19, panel Panel C: Unconditional treatment effects excluding non-compliers, col Comp. Score (6), row Treatment |
| T3 | C |  | Answer quality | Non-complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Comp. Score (6), row Treatment |
| T3 | T1 | C | Answer quality | Non-complier |  | main | ✓ |  |  |  | -0.040 | 0.104 |  | Table S19, panel Panel B: Interaction treatment x compliance, col Comp. Score (6), row Treatment |
| T3 | C |  | Answer quality | Complier vs Non-complier |  | reference | ✓ |  |  |  |  |  |  | Table S19, panel Panel B: Interaction treatment x compliance, col Comp. Score (6), row Treatment x AI Use |
| T3 | T1 | C | Answer quality | Complier vs Non-complier |  | main | ✓ |  |  |  | 1.940*** | 0.24 | *** | Table S19, panel Panel B: Interaction treatment x compliance, col Comp. Score (6), row Treatment x AI Use |
| T3 | C |  | Answer quality | Mobile device |  | reference | ✓ | 386 | 1.9 | 1.0 |  |  |  | Table S12, col Treatment group Mobile device / Control group Mobile device, row Mean score (SD) |
| T3 | T1 | C | Answer quality | Mobile device |  | main | ✓ | 346 | 3.3 | 1.6 |  |  |  | Table S12, col Treatment group Mobile device / Control group Mobile device, row Mean score (SD) |
| T3 | C |  | Answer quality | Other device |  | reference | ✓ | 151 | 2.3 | 1.1 |  |  |  | Table S12, col Treatment group Other device / Control group Other device, row Mean score (SD) |
| T3 | T1 | C | Answer quality | Other device |  | main | ✓ | 158 | 3.6 | 1.5 |  |  |  | Table S12, col Treatment group Other device / Control group Other device, row Mean score (SD) |
| T3 | C |  | Answer quality | inter-coder subsample |  | reference | ✓ | 49 | 2.1 |  |  |  |  | Table S10, col Comprehension ∆, row GPT-4 |
| T3 | T1 | C | Answer quality | inter-coder subsample |  | main | ✓ | 51 | 3.5 |  | 1.4 |  |  | Table S10, col Comprehension ∆, row GPT-4 |
| T3 | T1 | C | Answer quality | inter-coder subsample |  | robustness |  | 51 | 3.5 | 1.5 | 1.1 |  |  | Table S10, col Comprehension ∆, row R1 |
| T3 | T1 | C | Answer quality | inter-coder subsample |  | robustness |  | 51 | 3.8 | 1.3 | 1.5 |  |  | Table S10, col Comprehension ∆, row R2 |
| T3 | C |  | Coefficient of variation of the grades | Full sample |  | reference | ✓ |  | 50.028 |  |  |  |  | Table 2, row Comprehension |
| T3 | T1 | C | Coefficient of variation of the grades | Full sample |  | main | ✓ |  | 46.412 |  |  |  | 0.044 | Table 2, row Comprehension |
| T3 | C |  | Coefficient of variation of the grades | Professionals |  | reference | ✓ |  | 48.751 |  |  |  |  | Table S18, panel Professionals, row Comp. |
| T3 | T1 | C | Coefficient of variation of the grades | Professionals |  | main | ✓ |  | 44.391 |  |  |  | 0.09 | Table S18, panel Professionals, row Comp. |
| T3 | C |  | Coefficient of variation of the grades | Managers |  | reference | ✓ |  | 51.613 |  |  |  |  | Table S18, panel Managers, row Comp. |
| T3 | T1 | C | Coefficient of variation of the grades | Managers |  | main | ✓ |  | 46.79 |  |  |  | 0.123 | Table S18, panel Managers, row Comp. |
| T3 | C |  | Coefficient of variation of the grades | Clerical & Service |  | reference | ✓ |  | 47.075 |  |  |  |  | Table S18, panel Clerical & Service, row Comp. |
| T3 | T1 | C | Coefficient of variation of the grades | Clerical & Service |  | main | ✓ |  | 44.325 |  |  |  | 0.263 | Table S18, panel Clerical & Service, row Comp. |
| T3 | C |  | Coefficient of variation of the grades | Manual |  | reference | ✓ |  | 44.183 |  |  |  |  | Table S18, panel Manual, row Comp. |
| T3 | T1 | C | Coefficient of variation of the grades | Manual |  | main | ✓ |  | 69.474 |  |  |  | 0.012 | Table S18, panel Manual, row Comp. |
| T3 | C |  | Coefficient of variation of the grades | Other |  | reference | ✓ |  | 52.98 |  |  |  |  | Table S18, panel Other, row Comp. |
| T3 | T1 | C | Coefficient of variation of the grades | Other |  | main | ✓ |  | 44.525 |  |  |  | 0.242 | Table S18, panel Other, row Comp. |
| T3 | C |  | Use of ChatGPT (compliance) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel B: First stage, col Comp. Time (3), row Treatment |
| T3 | T1 | C | Use of ChatGPT (compliance) | Full sample |  | main | ✓ |  |  |  | 0.631*** | 0.023 | *** | Table S1, panel Panel B: First stage, col Comp. Time (3), row Treatment |
| T3 | T1 | C | Use of ChatGPT (compliance) | Full sample |  | robustness |  |  |  |  | 0.628*** | 0.022 | *** | Table S24, panel Panel B: First stage, col Comp. Time (3), row Treatment |
| T3 | C |  | Use of ChatGPT (compliance) | Frequent AI user vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel B: First stage, col Comp. Time (3), row Treatment × Frequent AI user |
| T3 | T1 | C | Use of ChatGPT (compliance) | Frequent AI user vs Infrequent AI user |  | main | ✓ |  |  |  | 0.057 | 0.048 |  | Table S2, panel Panel B: First stage, col Comp. Time (3), row Treatment × Frequent AI user |
| T3 | C |  | Use of ChatGPT (compliance) | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel B: First stage, col Comp. Time (3), row Treatment × Female |
| T3 | T1 | C | Use of ChatGPT (compliance) | Female vs Male |  | main | ✓ |  |  |  | -0.008 | 0.048 |  | Table S3, panel Panel B: First stage, col Comp. Time (3), row Treatment × Female |
| T3 | C |  | Use of ChatGPT (compliance) | Under 40 vs 40+ |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel B: First stage, col Comp. Time (3), row Treatment × Under 40 |
| T3 | T1 | C | Use of ChatGPT (compliance) | Under 40 vs 40+ |  | main | ✓ |  |  |  | 0.106* | 0.044 | * | Table S4, panel Panel B: First stage, col Comp. Time (3), row Treatment × Under 40 |
| T3 | C |  | Use of ChatGPT (compliance) | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel B: First stage, col Comp. Time (3), row Treatment × Degree |
| T3 | T1 | C | Use of ChatGPT (compliance) | Degree vs No degree |  | main | ✓ |  |  |  | 0.048 | 0.056 |  | Table S5, panel Panel B: First stage, col Comp. Time (3), row Treatment × Degree |
| T3 | C |  | Use of ChatGPT (compliance) | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel B: First stage, col Comp. Time (3), row Treatment × Professional |
| T3 | T1 | C | Use of ChatGPT (compliance) | Professional vs Non-professional |  | main | ✓ |  |  |  | -0.040 | 0.048 |  | Table S6, panel Panel B: First stage, col Comp. Time (3), row Treatment × Professional |
| T3 | C |  | Use of ChatGPT (compliance) | Under 50 vs 50+ |  | reference | ✓ |  |  |  |  |  |  | Table S25, panel Panel B: First stage, col Comp. Time (3), row Treatment × Under 50 |
| T3 | T1 | C | Use of ChatGPT (compliance) | Under 50 vs 50+ |  | main | ✓ |  |  |  | 0.187*** | 0.055 | *** | Table S25, panel Panel B: First stage, col Comp. Time (3), row Treatment × Under 50 |
| T3 | C |  | Use of ChatGPT (compliance) | Mobile device |  | reference | ✓ | 386 | 2 |  |  |  |  | Table S12, col Treatment group Mobile device / Control group Mobile device, row AI: Yes |
| T3 | T1 | C | Use of ChatGPT (compliance) | Mobile device |  | main | ✓ | 346 | 67 |  |  |  |  | Table S12, col Treatment group Mobile device / Control group Mobile device, row AI: Yes |
| T3 | C |  | Use of ChatGPT (compliance) | Other device |  | reference | ✓ | 151 | 14 |  |  |  |  | Table S12, col Treatment group Other device / Control group Other device, row AI: Yes |
| T3 | T1 | C | Use of ChatGPT (compliance) | Other device |  | main | ✓ | 158 | 73 |  |  |  |  | Table S12, col Treatment group Other device / Control group Other device, row AI: Yes |
| T3 | C |  | Use of ChatGPT (compliance) | 15 - 35 |  | reference | ✓ | 212 | 8 |  |  |  |  | Table S16, col Treatment group Complier / Control group Non-complier, row 15 - 35 |
| T3 | T1 | C | Use of ChatGPT (compliance) | 15 - 35 |  | main | ✓ | 190 | 81 |  |  |  |  | Table S16, col Treatment group Complier / Control group Non-complier, row 15 - 35 |
| T3 | C |  | Use of ChatGPT (compliance) | 36 - 50 |  | reference | ✓ | 231 | 5 |  |  |  |  | Table S16, col Treatment group Complier / Control group Non-complier, row 36 - 50 |
| T3 | T1 | C | Use of ChatGPT (compliance) | 36 - 50 |  | main | ✓ | 216 | 67 |  |  |  |  | Table S16, col Treatment group Complier / Control group Non-complier, row 36 - 50 |
| T3 | C |  | Use of ChatGPT (compliance) | 51+ |  | reference | ✓ | 94 | 1 |  |  |  |  | Table S16, col Treatment group Complier / Control group Non-complier, row 51+ |
| T3 | T1 | C | Use of ChatGPT (compliance) | 51+ |  | main | ✓ | 98 | 50 |  |  |  |  | Table S16, col Treatment group Complier / Control group Non-complier, row 51+ |
| T3 | C |  | Turnitin AI detection score | Full sample |  | reference | ✓ | 35 | 0.0 |  |  |  |  | Table S17, col Comprehension Treat. / Comprehension Control, row Mean |
| T3 | T1 | C | Turnitin AI detection score | Full sample |  | main | ✓ | 35 | 13.5 |  |  |  |  | Table S17, col Comprehension Treat. / Comprehension Control, row Mean |

### Checks: 369 failing, 879 warnings

- **fail** `tasks[1].results[110].stats` quote_not_found: quote not found in the PDF text (p. 42): "AI: Yes"
- **fail** `tasks[1].results[111].stats` quote_not_found: quote not found in the PDF text (p. 42): "AI: Yes"
- **fail** `tasks[1].results[111].effect` quote_not_found: quote not found in the PDF text (p. 42): "AI: Yes"
- **fail** `tasks[1].results[112].stats` quote_not_found: quote not found in the PDF text (p. 42): "AI: Yes"
- **fail** `tasks[1].results[113].stats` quote_not_found: quote not found in the PDF text (p. 42): "AI: Yes"
- **fail** `tasks[1].results[113].effect` quote_not_found: quote not found in the PDF text (p. 42): "AI: Yes"
- **fail** `tasks[1].results[120].stats` quote_not_found: quote not found in the PDF text (p. 53): "Mean"
- **fail** `tasks[1].results[121].stats` quote_not_found: quote not found in the PDF text (p. 53): "Mean"
- **fail** `tasks[1].results[121].effect` quote_not_found: quote not found in the PDF text (p. 53): "Mean"
- **fail** `tasks[2].results[5].stats` quote_not_found: quote not found in the PDF text (p. 71): "Used AI"
- **fail** `tasks[2].results[5].effect` quote_not_found: quote not found in the PDF text (p. 71): "Used AI"
- **fail** `tasks[2].results[6].stats` quote_not_found: quote not found in the PDF text (p. 72): "Used AI"
- **fail** `tasks[2].results[6].effect` quote_not_found: quote not found in the PDF text (p. 72): "Used AI"
- **fail** `tasks[2].results[9].stats` quote_not_found: quote not found in the PDF text (p. 34): "Used AI"
- **fail** `tasks[2].results[9].effect` quote_not_found: quote not found in the PDF text (p. 34): "Used AI"
- **fail** `tasks[2].results[13].stats` quote_not_found: quote not found in the PDF text (p. 35): "Used AI"
- **fail** `tasks[2].results[13].effect` quote_not_found: quote not found in the PDF text (p. 35): "Used AI"
- **fail** `tasks[2].results[18].stats` quote_not_found: quote not found in the PDF text (p. 36): "Used AI"
- **fail** `tasks[2].results[18].effect` quote_not_found: quote not found in the PDF text (p. 36): "Used AI"
- **fail** `tasks[2].results[22].stats` quote_not_found: quote not found in the PDF text (p. 37): "Used AI"
- **fail** `tasks[2].results[22].effect` quote_not_found: quote not found in the PDF text (p. 37): "Used AI"
- **fail** `tasks[2].results[27].stats` quote_not_found: quote not found in the PDF text (p. 38): "Used AI"
- **fail** `tasks[2].results[27].effect` quote_not_found: quote not found in the PDF text (p. 38): "Used AI"
- **fail** `tasks[2].results[43].stats` quote_not_found: quote not found in the PDF text (p. 71): "Used AI"
- **fail** `tasks[2].results[43].effect` quote_not_found: quote not found in the PDF text (p. 71): "Used AI"
- **fail** `tasks[2].results[44].stats` quote_not_found: quote not found in the PDF text (p. 72): "Used AI"
- **fail** `tasks[2].results[44].effect` quote_not_found: quote not found in the PDF text (p. 72): "Used AI"
- **fail** `tasks[2].results[53].stats` quote_not_found: quote not found in the PDF text (p. 35): "Used AI"
- **fail** `tasks[2].results[53].effect` quote_not_found: quote not found in the PDF text (p. 35): "Used AI"
- **fail** `tasks[2].results[58].stats` quote_not_found: quote not found in the PDF text (p. 36): "Used AI"
- **fail** `tasks[2].results[58].effect` quote_not_found: quote not found in the PDF text (p. 36): "Used AI"
- **fail** `tasks[2].results[62].stats` quote_not_found: quote not found in the PDF text (p. 37): "Used AI"
- **fail** `tasks[2].results[62].effect` quote_not_found: quote not found in the PDF text (p. 37): "Used AI"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 314.465 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 2.982 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 316.339 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 3.07 does not appear in its quote
- **fail** `tasks[0].results[26].effect:effect_value` number_not_in_quote: effect_value = 0.006 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 315.145 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 2.877 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 327.306 does not appear in its quote
- **fail** `tasks[0].results[46].stats:mean` number_not_in_quote: mean = 3.036 does not appear in its quote
- **fail** `tasks[0].results[51].effect:effect_value` number_not_in_quote: effect_value = 0.079 does not appear in its quote
- **fail** `tasks[0].results[57].effect:effect_value` number_not_in_quote: effect_value = 0.241 does not appear in its quote
- **fail** `tasks[0].results[58].effect:effect_value` number_not_in_quote: effect_value = 0.381 does not appear in its quote
- **fail** `tasks[0].results[59].effect:effect_value` number_not_in_quote: effect_value = 0.372 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 305.677 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 2.896 does not appear in its quote
- **fail** `tasks[0].results[76].stats:mean` number_not_in_quote: mean = 305.279 does not appear in its quote
- **fail** `tasks[0].results[80].stats:mean` number_not_in_quote: mean = 2.891 does not appear in its quote
- **fail** `tasks[0].results[90].effect:effect_value` number_not_in_quote: effect_value = -0.021 does not appear in its quote
- **fail** `tasks[0].results[92].stats:mean` number_not_in_quote: mean = 312.072 does not appear in its quote
- **fail** `tasks[0].results[94].stats:mean` number_not_in_quote: mean = 3.147 does not appear in its quote
- **fail** `tasks[0].results[96].stats:mean` number_not_in_quote: mean = 312.072 does not appear in its quote
- **fail** `tasks[0].results[98].stats:mean` number_not_in_quote: mean = 3.147 does not appear in its quote
- **fail** `tasks[0].results[106].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[0].results[107].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[0].results[108].stats:sd` number_not_in_quote: sd = 1.2 does not appear in its quote
- **fail** `tasks[0].results[109].stats:sd` number_not_in_quote: sd = 1.1 does not appear in its quote
- **fail** `tasks[1].results[75].stats:mean` number_not_in_quote: mean = 2.8 does not appear in its quote
- **fail** `tasks[1].results[75].stats:sd` number_not_in_quote: sd = 1.2 does not appear in its quote
- **fail** `tasks[1].results[77].stats:mean` number_not_in_quote: mean = 2.9 does not appear in its quote
- **fail** `tasks[1].results[77].stats:sd` number_not_in_quote: sd = 1.2 does not appear in its quote
- **fail** `tasks[1].results[78].stats:mean` number_not_in_quote: mean = 2.4 does not appear in its quote
- **fail** `tasks[1].results[78].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `tasks[1].results[79].stats:mean` number_not_in_quote: mean = 2.9 does not appear in its quote
- **fail** `tasks[1].results[79].stats:sd` number_not_in_quote: sd = 1.1 does not appear in its quote
- **fail** `tasks[1].results[80].stats:mean` number_not_in_quote: mean = 3.1 does not appear in its quote
- **fail** `tasks[1].results[80].stats:sd` number_not_in_quote: sd = 1.2 does not appear in its quote
- **fail** `tasks[1].results[81].stats:mean` number_not_in_quote: mean = 3.3 does not appear in its quote
- **fail** `tasks[1].results[81].stats:sd` number_not_in_quote: sd = 1.1 does not appear in its quote
- **fail** `tasks[1].results[110].stats:mean` number_not_in_quote: mean = 3 does not appear in its quote
- **fail** `tasks[1].results[111].stats:mean` number_not_in_quote: mean = 70 does not appear in its quote
- **fail** `tasks[1].results[112].stats:mean` number_not_in_quote: mean = 13 does not appear in its quote
- **fail** `tasks[1].results[113].stats:mean` number_not_in_quote: mean = 77 does not appear in its quote
- **fail** `tasks[1].results[114].stats:mean` number_not_in_quote: mean = 8 does not appear in its quote
- **fail** `tasks[1].results[115].stats:mean` number_not_in_quote: mean = 81 does not appear in its quote
- **fail** `tasks[1].results[116].stats:mean` number_not_in_quote: mean = 4 does not appear in its quote
- **fail** `tasks[1].results[117].stats:mean` number_not_in_quote: mean = 71 does not appear in its quote
- **fail** `tasks[1].results[118].stats:mean` number_not_in_quote: mean = 2 does not appear in its quote
- **fail** `tasks[1].results[119].stats:mean` number_not_in_quote: mean = 59 does not appear in its quote
- **fail** `tasks[1].results[120].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[1].results[121].stats:mean` number_not_in_quote: mean = 25.2 does not appear in its quote
- **fail** `tasks[2].results[1].effect:effect_value` number_not_in_quote: effect_value = -101.23 does not appear in its quote
- **fail** `tasks[2].results[1].effect:se` number_not_in_quote: se = 17.993 does not appear in its quote
- **fail** `tasks[2].results[2].effect:effect_value` number_not_in_quote: effect_value = -63.84 does not appear in its quote
- **fail** `tasks[2].results[3].effect:effect_value` number_not_in_quote: effect_value = -65.938 does not appear in its quote
- **fail** `tasks[2].results[4].effect:effect_value` number_not_in_quote: effect_value = -64.704 does not appear in its quote
- **fail** `tasks[2].results[5].effect:effect_value` number_not_in_quote: effect_value = -99.492 does not appear in its quote
- **fail** `tasks[2].results[6].effect:effect_value` number_not_in_quote: effect_value = -103.046 does not appear in its quote
- **fail** `tasks[2].results[7].stats:mean` number_not_in_quote: mean = 212.6 does not appear in its quote
- **fail** `tasks[2].results[9].effect:effect_value` number_not_in_quote: effect_value = -95.276 does not appear in its quote
- **fail** `tasks[2].results[10].effect:effect_value` number_not_in_quote: effect_value = -17.493 does not appear in its quote
- **fail** `tasks[2].results[11].effect:effect_value` number_not_in_quote: effect_value = -16.657 does not appear in its quote
- **fail** `tasks[2].results[13].effect:effect_value` number_not_in_quote: effect_value = -121.829 does not appear in its quote
- **fail** `tasks[2].results[14].effect:effect_value` number_not_in_quote: effect_value = 64.484 does not appear in its quote
- **fail** `tasks[2].results[15].effect:effect_value` number_not_in_quote: effect_value = 41.309 does not appear in its quote
- **fail** `tasks[2].results[16].effect:effect_value` number_not_in_quote: effect_value = 25.519 does not appear in its quote
- **fail** `tasks[2].results[18].effect:effect_value` number_not_in_quote: effect_value = -103.761 does not appear in its quote
- **fail** `tasks[2].results[20].effect:effect_value` number_not_in_quote: effect_value = 3.525 does not appear in its quote
- **fail** `tasks[2].results[22].effect:effect_value` number_not_in_quote: effect_value = -91.311 does not appear in its quote
- **fail** `tasks[2].results[23].effect:effect_value` number_not_in_quote: effect_value = -14.318 does not appear in its quote
- **fail** `tasks[2].results[24].effect:effect_value` number_not_in_quote: effect_value = -13.461 does not appear in its quote
- **fail** `tasks[2].results[25].effect:effect_value` number_not_in_quote: effect_value = -39.357 does not appear in its quote
- **fail** `tasks[2].results[27].effect:effect_value` number_not_in_quote: effect_value = -109.294 does not appear in its quote
- **fail** `tasks[2].results[28].effect:effect_value` number_not_in_quote: effect_value = 12.397 does not appear in its quote
- **fail** `tasks[2].results[29].effect:effect_value` number_not_in_quote: effect_value = 11.975 does not appear in its quote
- **fail** `tasks[2].results[30].effect:effect_value` number_not_in_quote: effect_value = -10.098 does not appear in its quote
- **fail** `tasks[2].results[31].effect:effect_value` number_not_in_quote: effect_value = 33.71 does not appear in its quote
- **fail** `tasks[2].results[32].effect:effect_value` number_not_in_quote: effect_value = -1.975 does not appear in its quote
- **fail** `tasks[2].results[33].effect:effect_value` number_not_in_quote: effect_value = 6.741 does not appear in its quote
- **fail** `tasks[2].results[35].effect:effect_value` number_not_in_quote: effect_value = -88.204 does not appear in its quote
- **fail** `tasks[2].results[37].effect:effect_value` number_not_in_quote: effect_value = 91.493 does not appear in its quote
- **fail** `tasks[2].results[40].effect:effect_value` number_not_in_quote: effect_value = 1.348 does not appear in its quote
- **fail** `tasks[2].results[41].effect:effect_value` number_not_in_quote: effect_value = 1.424 does not appear in its quote
- **fail** `tasks[2].results[42].effect:effect_value` number_not_in_quote: effect_value = 1.344 does not appear in its quote
- **fail** `tasks[2].results[43].effect:effect_value` number_not_in_quote: effect_value = 2.149 does not appear in its quote
- **fail** `tasks[2].results[44].effect:effect_value` number_not_in_quote: effect_value = 2.141 does not appear in its quote
- **fail** `tasks[2].results[45].stats:mean` number_not_in_quote: mean = 3.4 does not appear in its quote
- **fail** `tasks[2].results[45].stats:sd` number_not_in_quote: sd = 1.6 does not appear in its quote
- **fail** `tasks[2].results[50].effect:effect_value` number_not_in_quote: effect_value = 0.596 does not appear in its quote
- **fail** `tasks[2].results[51].effect:effect_value` number_not_in_quote: effect_value = 0.497 does not appear in its quote
- **fail** `tasks[2].results[53].effect:effect_value` number_not_in_quote: effect_value = 2.091 does not appear in its quote
- **fail** `tasks[2].results[54].effect:effect_value` number_not_in_quote: effect_value = 0.137 does not appear in its quote
- **fail** `tasks[2].results[55].effect:effect_value` number_not_in_quote: effect_value = 0.069 does not appear in its quote
- **fail** `tasks[2].results[56].effect:effect_value` number_not_in_quote: effect_value = 0.059 does not appear in its quote
- **fail** `tasks[2].results[58].effect:effect_value` number_not_in_quote: effect_value = 2.267 does not appear in its quote
- **fail** `tasks[2].results[60].effect:effect_value` number_not_in_quote: effect_value = -0.229 does not appear in its quote
- **fail** `tasks[2].results[62].effect:effect_value` number_not_in_quote: effect_value = 2.248 does not appear in its quote
- **fail** `tasks[2].results[63].effect:effect_value` number_not_in_quote: effect_value = -0.122 does not appear in its quote
- **fail** `tasks[2].results[64].effect:effect_value` number_not_in_quote: effect_value = 0.03 does not appear in its quote
- **fail** `tasks[2].results[65].effect:effect_value` number_not_in_quote: effect_value = -0.117 does not appear in its quote
- **fail** `tasks[2].results[87].stats:sd` number_not_in_quote: sd = 1.5 does not appear in its quote
- **fail** `tasks[2].results[88].stats:sd` number_not_in_quote: sd = 1.3 does not appear in its quote
- **fail** `estimates[est_T1_TIME_Full_3]` source_cell_mismatch: effect -89.212 is not printed in the cited cell “0.666∗∗∗” (Table S19, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_Full_4]` source_cell_mismatch: effect -86.298 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_Full_5]` source_cell_mismatch: effect -89.355 is not printed in the cited cell “0.614∗∗∗” (Table S22, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_Full_6]` source_cell_mismatch: effect -128.419 is not printed in the cited cell “-139.413∗∗∗” (Table S23, row “Used AI”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_Full_7]` source_cell_mismatch: effect -133.717 is not printed in the cited cell “-139.413∗∗∗” (Table S24, row “Used AI”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_Full_3]` source_cell_mismatch: effect 0.84 is not printed in the cited cell “0.666∗∗∗” (Table S19, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_Full_4]` source_cell_mismatch: effect 0.81 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_Full_5]` source_cell_mismatch: effect 0.84 is not printed in the cited cell “0.614∗∗∗” (Table S22, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_Full_6]` source_cell_mismatch: effect 1.205 is not printed in the cited cell “1.334∗∗∗” (Table S23, row “Used AI”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_Full_7]` source_cell_mismatch: effect 1.257 is not printed in the cited cell “1.334∗∗∗” (Table S24, row “Used AI”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_Infreq_2]` source_cell_mismatch: effect -85.635 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_Infreq_2]` source_cell_mismatch: effect 0.819 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_FreqVsInfreq_2]` source_cell_mismatch: effect 1.307 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_FreqVsInfreq_2]` source_cell_mismatch: effect 0.108 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_Male_2]` source_cell_mismatch: effect -93.433 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_Male_3]` source_cell_mismatch: effect -88.236 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_Male_2]` source_cell_mismatch: effect 0.926 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_Male_3]` source_cell_mismatch: effect 0.863 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_FemaleVsMale_2]` source_cell_mismatch: effect 12.741 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_FemaleVsMale_3]` source_cell_mismatch: effect 6.441 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_FemaleVsMale_2]` source_cell_mismatch: effect -0.27 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_FemaleVsMale_3]` source_cell_mismatch: effect -0.198 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_Under50Vs50Plus_1]` source_cell_mismatch: effect 115.879 is not printed in the cited cell “-139.413∗∗∗” (Table S25, row “Used AI”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_Under50Vs50Plus_2]` source_cell_mismatch: effect 35.91 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_Under50Vs50Plus_3]` source_cell_mismatch: effect 49.422 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_Under50Vs50Plus_1]` source_cell_mismatch: effect 0.241 is not printed in the cited cell “1.334∗∗∗” (Table S25, row “Used AI”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_Under50Vs50Plus_2]` source_cell_mismatch: effect 0.381 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_Under50Vs50Plus_3]` source_cell_mismatch: effect 0.372 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_NoDegree_2]` source_cell_mismatch: effect -82.562 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_NoDegree_3]` source_cell_mismatch: effect -66.839 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_NoDegree_2]` source_cell_mismatch: effect 0.728 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_NoDegree_3]` source_cell_mismatch: effect 0.683 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_DegreeVsNoDegree_2]` source_cell_mismatch: effect -7.644 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_DegreeVsNoDegree_3]` source_cell_mismatch: effect -25.873 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_DegreeVsNoDegree_2]` source_cell_mismatch: effect 0.146 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_DegreeVsNoDegree_3]` source_cell_mismatch: effect 0.174 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_NonProfessional_2]` source_cell_mismatch: effect -84.341 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_NonProfessional_3]` source_cell_mismatch: effect -75.754 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_NonProfessional_2]` source_cell_mismatch: effect 0.851 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_NonProfessional_3]` source_cell_mismatch: effect 0.803 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_ProfVsNonProf_2]` source_cell_mismatch: effect -7.522 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_TIME_ProfVsNonProf_3]` source_cell_mismatch: effect -17.507 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_ProfVsNonProf_2]` source_cell_mismatch: effect -0.021 is not printed in the cited cell “0.614∗∗∗” (Table S20, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_GRADE_ProfVsNonProf_3]` source_cell_mismatch: effect 0.004 is not printed in the cited cell “0.614∗∗∗” (Table S21, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_Complier_1]` source_cell_mismatch: effect -116.245 is not printed in the cited cell “0.666∗∗∗” (Table S19, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_Complier_1]` source_cell_mismatch: effect 1.061 is not printed in the cited cell “0.666∗∗∗” (Table S19, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_NonComplier_1]` source_cell_mismatch: effect -41.831 is not printed in the cited cell “0.666∗∗∗” (Table S19, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_T1_GRADE_NonComplier_1]` source_cell_mismatch: effect -0.063 is not printed in the cited cell “0.666∗∗∗” (Table S19, row “Treatment”, column “Email Score (4)”)
- **fail** `estimates[est_T1_TIME_ComplierVsNonComplier_1]` source_cell_mismatch: effect 28.252 is not printed in the cited cell “0.666∗∗∗” (Table S19, row “Treatment”, column “Email Time (1)”)
- **fail** `estimates[est_t2_time_complier_main]` source_cell_mismatch: effect -211.197 is not printed in the cited cell “0.668∗∗∗” (Table S19, row “Treatment”, column “Ass. Time (2)”)
- **fail** `estimates[est_t2_time_noncomplier_main]` source_cell_mismatch: effect -44.803 is not printed in the cited cell “0.668∗∗∗” (Table S19, row “Treatment”, column “Ass. Time (2)”)
- **fail** `estimates[est_t2_time_compliervsnoncomplier_main]` source_cell_mismatch: effect -17.611 is not printed in the cited cell “0.668∗∗∗” (Table S19, row “Treatment”, column “Ass. Time (2)”)
- **fail** `estimates[est_t2_grade_full_rob1]` source_cell_mismatch: effect 0.431 is not printed in the cited cell “0.668∗∗∗” (Table S19, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_full_rob2]` source_cell_mismatch: effect 0.446 is not printed in the cited cell “0.628∗∗∗” (Table S21, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_full_rob3]` source_cell_mismatch: effect 0.436 is not printed in the cited cell “0.628∗∗∗” (Table S22, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_full_rob4]` source_cell_mismatch: effect 0.64 is not printed in the cited cell “0.459∗∗∗” (Table S23, row “Used AI”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_full_rob5]` source_cell_mismatch: effect 0.652 is not printed in the cited cell “0.459∗∗∗” (Table S24, row “Used AI”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_freqvsinfreq_rob1]` source_cell_mismatch: effect 0.446 is not printed in the cited cell “0.628∗∗∗” (Table S20, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_femalevsmale_rob1]` source_cell_mismatch: effect -0.053 is not printed in the cited cell “0.628∗∗∗” (Table S20, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_femalevsmale_rob2]` source_cell_mismatch: effect -0.05 is not printed in the cited cell “0.628∗∗∗” (Table S21, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_degreevsnodegree_rob1]` source_cell_mismatch: effect 0.012 is not printed in the cited cell “0.628∗∗∗” (Table S20, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_degreevsnodegree_rob2]` source_cell_mismatch: effect -0.09 is not printed in the cited cell “0.628∗∗∗” (Table S21, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_profvsnonprof_rob1]` source_cell_mismatch: effect 0.054 is not printed in the cited cell “0.628∗∗∗” (Table S20, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_profvsnonprof_rob2]` source_cell_mismatch: effect 0.05 is not printed in the cited cell “0.628∗∗∗” (Table S21, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_under50vs50plus_main]` source_cell_mismatch: effect 0.067 is not printed in the cited cell “0.459∗∗∗” (Table S25, row “Used AI”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_under50vs50plus_rob1]` source_cell_mismatch: effect 0.11 is not printed in the cited cell “0.628∗∗∗” (Table S20, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_under50vs50plus_rob2]` source_cell_mismatch: effect 0.099 is not printed in the cited cell “0.628∗∗∗” (Table S21, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_complier_main]` source_cell_mismatch: effect 0.601 is not printed in the cited cell “0.668∗∗∗” (Table S19, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_noncomplier_main]` source_cell_mismatch: effect -0.129 is not printed in the cited cell “0.668∗∗∗” (Table S19, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_grade_compliervsnoncomplier_main]` source_cell_mismatch: effect 1.289 is not printed in the cited cell “0.668∗∗∗” (Table S19, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_use_full_rob1]` source_cell_mismatch: effect 0.697 is not printed in the cited cell “0.628∗∗∗” (Table S23, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_use_full_rob2]` source_cell_mismatch: effect 0.669 is not printed in the cited cell “0.628∗∗∗” (Table S24, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t2_use_under50vs50plus_main]` source_cell_mismatch: effect 0.107 is not printed in the cited cell “0.628∗∗∗” (Table S25, row “Treatment”, column “Ass. Score (5)”)
- **fail** `estimates[est_t3_time_s19_itt]` source_cell_mismatch: effect -63.84 is not printed in the cited cell “0.631∗∗∗” (Table S19, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_s21_itt_wt]` source_cell_mismatch: effect -65.938 is not printed in the cited cell “0.587∗∗∗” (Table S21, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_s22_itt_ctrl]` source_cell_mismatch: effect -64.704 is not printed in the cited cell “0.587∗∗∗” (Table S22, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_s23_late_wt]` source_cell_mismatch: effect -99.492 is not printed in the cited cell “-95.276∗∗∗” (Table S23, row “Used AI”, column “Comp. Time (3)”)
- **fail** `estimates[est_t3_time_s24_late_ctrl]` source_cell_mismatch: effect -103.046 is not printed in the cited cell “-95.276∗∗∗” (Table S24, row “Used AI”, column “Comp. Time (3)”)
- **fail** `estimates[est_t3_time_freq_infreq_itt]` source_cell_mismatch: effect -16.657 is not printed in the cited cell “0.587∗∗∗” (Table S20, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_female_male_itt]` source_cell_mismatch: effect 41.309 is not printed in the cited cell “0.587∗∗∗” (Table S20, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_female_male_itt_wt]` source_cell_mismatch: effect 25.519 is not printed in the cited cell “0.587∗∗∗” (Table S21, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_degree_nodegree_itt]` source_cell_mismatch: effect -13.461 is not printed in the cited cell “0.587∗∗∗” (Table S20, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_degree_nodegree_itt_wt]` source_cell_mismatch: effect -39.357 is not printed in the cited cell “0.587∗∗∗” (Table S21, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_prof_nonprof_itt]` source_cell_mismatch: effect 11.975 is not printed in the cited cell “0.587∗∗∗” (Table S20, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_prof_nonprof_itt_wt]` source_cell_mismatch: effect -10.098 is not printed in the cited cell “0.587∗∗∗” (Table S21, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_under50_50plus_late]` source_cell_mismatch: effect 33.71 is not printed in the cited cell “-95.276∗∗∗” (Table S25, row “Used AI”, column “Comp. Time (3)”)
- **fail** `estimates[est_t3_time_under50_50plus_itt]` source_cell_mismatch: effect -1.975 is not printed in the cited cell “0.587∗∗∗” (Table S20, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_under50_50plus_itt_wt]` source_cell_mismatch: effect 6.741 is not printed in the cited cell “0.587∗∗∗” (Table S21, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_complier_pp]` source_cell_mismatch: effect -88.204 is not printed in the cited cell “0.631∗∗∗” (Table S19, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_time_complier_vs_non_interaction]` source_cell_mismatch: effect 91.493 is not printed in the cited cell “0.631∗∗∗” (Table S19, row “Treatment”, column “Comp.Time (3)”)
- **fail** `estimates[est_t3_grade_s19_itt]` source_cell_mismatch: effect 1.348 is not printed in the cited cell “0.631∗∗∗” (Table S19, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_s21_itt_wt]` source_cell_mismatch: effect 1.424 is not printed in the cited cell “0.587∗∗∗” (Table S21, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_s22_itt_ctrl]` source_cell_mismatch: effect 1.344 is not printed in the cited cell “0.587∗∗∗” (Table S22, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_s23_late_wt]` source_cell_mismatch: effect 2.149 is not printed in the cited cell “2.000∗∗∗” (Table S23, row “Used AI”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_s24_late_ctrl]` source_cell_mismatch: effect 2.141 is not printed in the cited cell “2.000∗∗∗” (Table S24, row “Used AI”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_freq_infreq_itt]` source_cell_mismatch: effect 0.497 is not printed in the cited cell “0.587∗∗∗” (Table S20, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_female_male_itt]` source_cell_mismatch: effect 0.069 is not printed in the cited cell “0.587∗∗∗” (Table S20, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_female_male_itt_wt]` source_cell_mismatch: effect 0.059 is not printed in the cited cell “0.587∗∗∗” (Table S21, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_degree_nodegree_itt]` source_cell_mismatch: effect 0.03 is not printed in the cited cell “0.587∗∗∗” (Table S20, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_degree_nodegree_itt_wt]` source_cell_mismatch: effect -0.117 is not printed in the cited cell “0.587∗∗∗” (Table S21, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_nonprof_itt]` source_cell_mismatch: effect 1.42 is not printed in the cited cell “0.587∗∗∗” (Table S20, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_prof_vs_nonprof_itt]` source_cell_mismatch: effect -0.115 is not printed in the cited cell “0.587∗∗∗” (Table S20, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_under50_vs_50plus_late]` source_cell_mismatch: effect 0.22 is not printed in the cited cell “2.000∗∗∗” (Table S25, row “Used AI”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_under50_vs_50plus_itt]` source_cell_mismatch: effect 0.514 is not printed in the cited cell “0.587∗∗∗” (Table S20, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_complier]` source_cell_mismatch: effect 1.989 is not printed in the cited cell “0.631∗∗∗” (Table S19, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_noncomplier]` source_cell_mismatch: effect -0.04 is not printed in the cited cell “0.631∗∗∗” (Table S19, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_grade_complier_vs_noncomplier]` source_cell_mismatch: effect 1.94 is not printed in the cited cell “0.631∗∗∗” (Table S19, row “Treatment”, column “Comp. Score (6)”)
- **fail** `estimates[est_t3_use_full_controls]` source_cell_mismatch: effect 0.628 is not printed in the cited cell “0.587∗∗∗” (Table S24, row “Treatment”, column “Comp. Time (3)”)
- **fail** `estimates[est_t3_use_under50_vs_50plus]` source_cell_mismatch: effect 0.187 is not printed in the cited cell “0.587∗∗∗” (Table S25, row “Treatment”, column “Comp. Time (3)”)
- **fail** `estimates[est_T1_TIME_Full_3]` duplicate_source_cell: 5 estimates cite the same cell (Table S1, row 0, column 1): est_T1_TIME_Full_3, est_T1_TIME_Complier_1, est_T1_TIME_NonComplier_1, est_T1_TIME_ComplierVsNonComplier_1, EST_E_T1_USE_Full
- **fail** `estimates[est_T1_TIME_Full_4]` duplicate_source_cell: 18 estimates cite the same cell (Table S2, row 0, column 1): est_T1_TIME_Full_4, est_T1_TIME_Full_5, est_T1_TIME_Infreq_2, est_T1_TIME_FreqVsInfreq_2, est_T1_TIME_Male_2, est_T1_TIME_Male_3, est_T1_TIME_FemaleVsMale_2, est_T1_TIME_FemaleVsMale_3, est_T1_TIME_Under50Vs50Plus_2, est_T1_TIME_Under50Vs50Plus_3, est_T1_TIME_NoDegree_2, est_T1_TIME_NoDegree_3, est_T1_TIME_DegreeVsNoDegree_2, est_T1_TIME_DegreeVsNoDegree_3, est_T1_TIME_NonProfessional_2, est_T1_TIME_NonProfessional_3, est_T1_TIME_ProfVsNonProf_2, est_T1_TIME_ProfVsNonProf_3
- **fail** `estimates[est_T1_TIME_Full_6]` duplicate_source_cell: 4 estimates cite the same cell (Table S2, row 0, column 1): est_T1_TIME_Full_6, est_T1_TIME_Full_7, est_T1_TIME_Infreq_1, est_T1_TIME_Under50Vs50Plus_1
- **fail** `estimates[est_T1_GRADE_Full_3]` duplicate_source_cell: 3 estimates cite the same cell (Table S1, row 0, column 4): est_T1_GRADE_Full_3, est_T1_GRADE_Complier_1, est_T1_GRADE_NonComplier_1
- **fail** `estimates[est_T1_GRADE_Full_4]` duplicate_source_cell: 18 estimates cite the same cell (Table S2, row 0, column 4): est_T1_GRADE_Full_4, est_T1_GRADE_Full_5, est_T1_GRADE_Infreq_2, est_T1_GRADE_FreqVsInfreq_2, est_T1_GRADE_Male_2, est_T1_GRADE_Male_3, est_T1_GRADE_FemaleVsMale_2, est_T1_GRADE_FemaleVsMale_3, est_T1_GRADE_Under50Vs50Plus_2, est_T1_GRADE_Under50Vs50Plus_3, est_T1_GRADE_NoDegree_2, est_T1_GRADE_NoDegree_3, est_T1_GRADE_DegreeVsNoDegree_2, est_T1_GRADE_DegreeVsNoDegree_3, est_T1_GRADE_NonProfessional_2, est_T1_GRADE_NonProfessional_3, est_T1_GRADE_ProfVsNonProf_2, est_T1_GRADE_ProfVsNonProf_3
- **fail** `estimates[est_T1_GRADE_Full_6]` duplicate_source_cell: 4 estimates cite the same cell (Table S2, row 0, column 4): est_T1_GRADE_Full_6, est_T1_GRADE_Full_7, est_T1_GRADE_Infreq_1, est_T1_GRADE_Under50Vs50Plus_1
- **fail** `estimates[est_t2_time_complier_main]` duplicate_source_cell: 3 estimates cite the same cell (Table S1, row 0, column 2): est_t2_time_complier_main, est_t2_time_noncomplier_main, est_t2_time_compliervsnoncomplier_main
- **fail** `estimates[est_t2_grade_full_rob1]` duplicate_source_cell: 5 estimates cite the same cell (Table S1, row 0, column 5): est_t2_grade_full_rob1, est_t2_grade_complier_main, est_t2_grade_noncomplier_main, est_t2_grade_compliervsnoncomplier_main, est_t2_use_full_main
- **fail** `estimates[est_t2_grade_full_rob2]` duplicate_source_cell: 14 estimates cite the same cell (Table S2, row 0, column 5): est_t2_grade_full_rob2, est_t2_grade_full_rob3, est_t2_grade_freqvsinfreq_rob1, est_t2_grade_femalevsmale_rob1, est_t2_grade_femalevsmale_rob2, est_t2_grade_degreevsnodegree_rob1, est_t2_grade_degreevsnodegree_rob2, est_t2_grade_profvsnonprof_rob1, est_t2_grade_profvsnonprof_rob2, est_t2_grade_under50vs50plus_rob1, est_t2_grade_under50vs50plus_rob2, est_t2_use_full_rob1, est_t2_use_full_rob2, est_t2_use_under50vs50plus_main
- **fail** `estimates[est_t2_grade_full_rob4]` duplicate_source_cell: 4 estimates cite the same cell (Table S2, row 0, column 5): est_t2_grade_full_rob4, est_t2_grade_full_rob5, est_t2_grade_infreq_main, est_t2_grade_under50vs50plus_main
- **fail** `estimates[est_t2_use_mobile_s12]` duplicate_source_cell: 2 estimates cite the same cell (Table S12, row 2, column 1): est_t2_use_mobile_s12, est_t3_use_mobile
- **fail** `estimates[est_t2_use_other_s12]` duplicate_source_cell: 2 estimates cite the same cell (Table S12, row 2, column 2): est_t2_use_other_s12, est_t3_use_otherdevice
- **fail** `estimates[est_t3_time_s19_itt]` duplicate_source_cell: 4 estimates cite the same cell (Table S1, row 0, column 3): est_t3_time_s19_itt, est_t3_time_complier_pp, est_t3_time_complier_vs_non_interaction, est_t3_use_full
- **fail** `estimates[est_t3_time_s21_itt_wt]` duplicate_source_cell: 13 estimates cite the same cell (Table S2, row 0, column 3): est_t3_time_s21_itt_wt, est_t3_time_s22_itt_ctrl, est_t3_time_freq_infreq_itt, est_t3_time_female_male_itt, est_t3_time_female_male_itt_wt, est_t3_time_degree_nodegree_itt, est_t3_time_degree_nodegree_itt_wt, est_t3_time_prof_nonprof_itt, est_t3_time_prof_nonprof_itt_wt, est_t3_time_under50_50plus_itt, est_t3_time_under50_50plus_itt_wt, est_t3_use_full_controls, est_t3_use_under50_vs_50plus
- **fail** `estimates[est_t3_time_s23_late_wt]` duplicate_source_cell: 4 estimates cite the same cell (Table S2, row 0, column 3): est_t3_time_s23_late_wt, est_t3_time_s24_late_ctrl, est_t3_time_infreq_late, est_t3_time_under50_50plus_late
- **fail** `estimates[est_t3_grade_s19_itt]` duplicate_source_cell: 4 estimates cite the same cell (Table S1, row 0, column 6): est_t3_grade_s19_itt, est_t3_grade_complier, est_t3_grade_noncomplier, est_t3_grade_complier_vs_noncomplier
- **fail** `estimates[est_t3_grade_s21_itt_wt]` duplicate_source_cell: 10 estimates cite the same cell (Table S2, row 0, column 6): est_t3_grade_s21_itt_wt, est_t3_grade_s22_itt_ctrl, est_t3_grade_freq_infreq_itt, est_t3_grade_female_male_itt, est_t3_grade_female_male_itt_wt, est_t3_grade_degree_nodegree_itt, est_t3_grade_degree_nodegree_itt_wt, est_t3_grade_nonprof_itt, est_t3_grade_prof_vs_nonprof_itt, est_t3_grade_under50_vs_50plus_itt
- **fail** `estimates[est_t3_grade_s23_late_wt]` duplicate_source_cell: 4 estimates cite the same cell (Table S2, row 0, column 6): est_t3_grade_s23_late_wt, est_t3_grade_s24_late_ctrl, est_t3_grade_infreq_late, est_t3_grade_under50_vs_50plus_late
- **fail** `estimates[est_T1_TIME_Full_3]` se_differs_from_table: se 9.79 but the table prints “(0.022)”
- **fail** `estimates[est_T1_TIME_Full_4]` se_differs_from_table: se 9.925 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_Full_5]` se_differs_from_table: se 9.892 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_Full_6]` se_differs_from_table: se 14.497 but the table prints “(18.965)”
- **fail** `estimates[est_T1_TIME_Full_7]` se_differs_from_table: se 14.679 but the table prints “(18.965)”
- **fail** `estimates[est_T1_GRADE_Full_3]` se_differs_from_table: se 0.081 but the table prints “(0.022)”
- **fail** `estimates[est_T1_GRADE_Full_4]` se_differs_from_table: se 0.082 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_Full_5]` se_differs_from_table: se 0.081 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_Full_6]` se_differs_from_table: se 0.123 but the table prints “(0.158)”
- **fail** `estimates[est_T1_GRADE_Full_7]` se_differs_from_table: se 0.122 but the table prints “(0.158)”
- **fail** `estimates[est_T1_TIME_Infreq_2]` se_differs_from_table: se 11.717 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_Infreq_2]` se_differs_from_table: se 0.097 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_FreqVsInfreq_2]` se_differs_from_table: se 21.64 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_FreqVsInfreq_2]` se_differs_from_table: se 0.179 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_Male_2]` se_differs_from_table: se 11.895 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_Male_3]` se_differs_from_table: se 11.621 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_Male_2]` se_differs_from_table: se 0.098 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_Male_3]` se_differs_from_table: se 0.096 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_FemaleVsMale_2]` se_differs_from_table: se 20.959 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_FemaleVsMale_3]` se_differs_from_table: se 22.347 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_FemaleVsMale_2]` se_differs_from_table: se 0.173 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_FemaleVsMale_3]` se_differs_from_table: se 0.184 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_Under50Vs50Plus_1]` se_differs_from_table: se 45.201 but the table prints “(18.965)”
- **fail** `estimates[est_T1_TIME_Under50Vs50Plus_2]` se_differs_from_table: se 24.319 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_Under50Vs50Plus_3]` se_differs_from_table: se 28.476 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_Under50Vs50Plus_1]` se_differs_from_table: se 0.379 but the table prints “(0.158)”
- **fail** `estimates[est_T1_GRADE_Under50Vs50Plus_2]` se_differs_from_table: se 0.201 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_Under50Vs50Plus_3]` se_differs_from_table: se 0.235 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_NoDegree_2]` se_differs_from_table: se 21.767 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_NoDegree_3]` se_differs_from_table: se 19.235 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_NoDegree_2]` se_differs_from_table: se 0.178 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_NoDegree_3]` se_differs_from_table: se 0.157 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_DegreeVsNoDegree_2]` se_differs_from_table: se 24.451 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_DegreeVsNoDegree_3]` se_differs_from_table: se 22.569 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_DegreeVsNoDegree_2]` se_differs_from_table: se 0.2 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_DegreeVsNoDegree_3]` se_differs_from_table: se 0.184 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_NonProfessional_2]` se_differs_from_table: se 17.176 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_NonProfessional_3]` se_differs_from_table: se 16.303 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_NonProfessional_2]` se_differs_from_table: se 0.141 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_NonProfessional_3]` se_differs_from_table: se 0.134 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_ProfVsNonProf_2]` se_differs_from_table: se 20.914 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_ProfVsNonProf_3]` se_differs_from_table: se 20.567 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_ProfVsNonProf_2]` se_differs_from_table: se 0.172 but the table prints “(0.026)”
- **fail** `estimates[est_T1_GRADE_ProfVsNonProf_3]` se_differs_from_table: se 0.169 but the table prints “(0.026)”
- **fail** `estimates[est_T1_TIME_Complier_1]` se_differs_from_table: se 10.466 but the table prints “(0.022)”
- **fail** `estimates[est_T1_GRADE_Complier_1]` se_differs_from_table: se 0.084 but the table prints “(0.022)”
- **fail** `estimates[est_T1_TIME_NonComplier_1]` se_differs_from_table: se 15.286 but the table prints “(0.022)”
- **fail** `estimates[est_T1_GRADE_NonComplier_1]` se_differs_from_table: se 0.123 but the table prints “(0.022)”
- **fail** `estimates[est_T1_TIME_ComplierVsNonComplier_1]` se_differs_from_table: se 29.75 but the table prints “(0.022)”
- **fail** `estimates[est_t2_time_complier_main]` se_differs_from_table: se 13.946 but the table prints “(0.022)”
- **fail** `estimates[est_t2_time_noncomplier_main]` se_differs_from_table: se 19.457 but the table prints “(0.022)”
- **fail** `estimates[est_t2_time_compliervsnoncomplier_main]` se_differs_from_table: se 43.225 but the table prints “(0.022)”
- **fail** `estimates[est_t2_grade_full_rob1]` se_differs_from_table: se 0.064 but the table prints “(0.022)”
- **fail** `estimates[est_t2_grade_full_rob2]` se_differs_from_table: se 0.064 but the table prints “(0.025)”
- **fail** `estimates[est_t2_grade_full_rob3]` se_differs_from_table: se 0.064 but the table prints “(0.025)”
- **fail** `estimates[est_t2_grade_full_rob4]` se_differs_from_table: se 0.092 but the table prints “(0.122)”
- **fail** `estimates[est_t2_grade_full_rob5]` se_differs_from_table: se 0.095 but the table prints “(0.122)”
- **fail** `estimates[est_t2_grade_freqvsinfreq_rob1]` se_differs_from_table: se 0.141 but the table prints “(0.025)”
- **fail** `estimates[est_t2_grade_femalevsmale_rob1]` se_differs_from_table: se 0.137 but the table prints “(0.025)”
- **fail** `estimates[est_t2_grade_femalevsmale_rob2]` se_differs_from_table: se 0.144 but the table prints “(0.025)”
- **fail** `estimates[est_t2_grade_degreevsnodegree_rob1]` se_differs_from_table: se 0.159 but the table prints “(0.025)”
- **fail** `estimates[est_t2_grade_degreevsnodegree_rob2]` se_differs_from_table: se 0.144 but the table prints “(0.025)”
- **fail** `estimates[est_t2_grade_profvsnonprof_rob1]` se_differs_from_table: se 0.136 but the table prints “(0.025)”
- **fail** `estimates[est_t2_grade_profvsnonprof_rob2]` se_differs_from_table: se 0.132 but the table prints “(0.025)”
- **fail** `estimates[est_t2_grade_under50vs50plus_main]` se_differs_from_table: se 0.263 but the table prints “(0.122)”
- **fail** `estimates[est_t2_grade_under50vs50plus_rob1]` se_differs_from_table: se 0.16 but the table prints “(0.025)”
- **fail** `estimates[est_t2_grade_under50vs50plus_rob2]` se_differs_from_table: se 0.184 but the table prints “(0.025)”
- **fail** `estimates[est_t2_grade_complier_main]` se_differs_from_table: se 0.069 but the table prints “(0.022)”
- **fail** `estimates[est_t2_grade_noncomplier_main]` se_differs_from_table: se 0.096 but the table prints “(0.022)”
- **fail** `estimates[est_t2_grade_compliervsnoncomplier_main]` se_differs_from_table: se 0.214 but the table prints “(0.022)”
- **fail** `estimates[est_t2_use_full_rob1]` se_differs_from_table: se 0.021 but the table prints “(0.025)”
- **fail** `estimates[est_t2_use_full_rob2]` se_differs_from_table: se 0.022 but the table prints “(0.025)”
- **fail** `estimates[est_t2_use_under50vs50plus_main]` se_differs_from_table: se 0.054 but the table prints “(0.025)”
- **fail** `estimates[est_t3_time_s19_itt]` se_differs_from_table: se 11.439 but the table prints “(0.023)”
- **fail** `estimates[est_t3_time_s21_itt_wt]` se_differs_from_table: se 11.491 but the table prints “(0.026)”
- **fail** `estimates[est_t3_time_s22_itt_ctrl]` se_differs_from_table: se 11.51 but the table prints “(0.026)”
- **fail** `estimates[est_t3_time_s23_late_wt]` se_differs_from_table: se 17.228 but the table prints “(23.208)”
- **fail** `estimates[est_t3_time_s24_late_ctrl]` se_differs_from_table: se 18.236 but the table prints “(23.208)”
- **fail** `estimates[est_t3_time_freq_infreq_itt]` se_differs_from_table: se 25.34 but the table prints “(0.026)”
- **fail** `estimates[est_t3_time_female_male_itt]` se_differs_from_table: se 24.471 but the table prints “(0.026)”
- **fail** `estimates[est_t3_time_female_male_itt_wt]` se_differs_from_table: se 25.883 but the table prints “(0.026)”
- **fail** `estimates[est_t3_time_degree_nodegree_itt]` se_differs_from_table: se 28.461 but the table prints “(0.026)”
- **fail** `estimates[est_t3_time_degree_nodegree_itt_wt]` se_differs_from_table: se 25.99 but the table prints “(0.026)”
- **fail** `estimates[est_t3_time_prof_nonprof_itt]` se_differs_from_table: se 24.44 but the table prints “(0.026)”
- **fail** `estimates[est_t3_time_prof_nonprof_itt_wt]` se_differs_from_table: se 23.829 but the table prints “(0.026)”
- **fail** `estimates[est_t3_time_under50_50plus_late]` se_differs_from_table: se 55.443 but the table prints “(23.208)”
- **fail** `estimates[est_t3_time_under50_50plus_itt]` se_differs_from_table: se 28.41 but the table prints “(0.026)”
- **fail** `estimates[est_t3_time_under50_50plus_itt_wt]` se_differs_from_table: se 33.003 but the table prints “(0.026)”
- **fail** `estimates[est_t3_time_complier_pp]` se_differs_from_table: se 12.315 but the table prints “(0.023)”
- **fail** `estimates[est_t3_time_complier_vs_non_interaction]` se_differs_from_table: se 38.47 but the table prints “(0.023)”
- **fail** `estimates[est_t3_grade_s19_itt]` se_differs_from_table: se 0.081 but the table prints “(0.023)”
- **fail** `estimates[est_t3_grade_s21_itt_wt]` se_differs_from_table: se 0.082 but the table prints “(0.026)”
- **fail** `estimates[est_t3_grade_s22_itt_ctrl]` se_differs_from_table: se 0.081 but the table prints “(0.026)”
- **fail** `estimates[est_t3_grade_s23_late_wt]` se_differs_from_table: se 0.113 but the table prints “(0.152)”
- **fail** `estimates[est_t3_grade_s24_late_ctrl]` se_differs_from_table: se 0.117 but the table prints “(0.152)”
- **fail** `estimates[est_t3_grade_freq_infreq_itt]` se_differs_from_table: se 0.179 but the table prints “(0.026)”
- **fail** `estimates[est_t3_grade_female_male_itt]` se_differs_from_table: se 0.174 but the table prints “(0.026)”
- **fail** `estimates[est_t3_grade_female_male_itt_wt]` se_differs_from_table: se 0.184 but the table prints “(0.026)”
- **fail** `estimates[est_t3_grade_degree_nodegree_itt]` se_differs_from_table: se 0.201 but the table prints “(0.026)”
- **fail** `estimates[est_t3_grade_degree_nodegree_itt_wt]` se_differs_from_table: se 0.183 but the table prints “(0.026)”
- **fail** `estimates[est_t3_grade_nonprof_itt]` se_differs_from_table: se 0.142 but the table prints “(0.026)”
- **fail** `estimates[est_t3_grade_prof_vs_nonprof_itt]` se_differs_from_table: se 0.173 but the table prints “(0.026)”
- **fail** `estimates[est_t3_grade_under50_vs_50plus_itt]` se_differs_from_table: se 0.202 but the table prints “(0.026)”
- **fail** `estimates[est_t3_grade_complier]` se_differs_from_table: se 0.08 but the table prints “(0.023)”
- **fail** `estimates[est_t3_grade_noncomplier]` se_differs_from_table: se 0.104 but the table prints “(0.023)”
- **fail** `estimates[est_t3_grade_complier_vs_noncomplier]` se_differs_from_table: se 0.24 but the table prints “(0.023)”
- **fail** `estimates[est_t3_use_full_controls]` se_differs_from_table: se 0.022 but the table prints “(0.026)”
- **fail** `estimates[est_t3_use_under50_vs_50plus]` se_differs_from_table: se 0.055 but the table prints “(0.026)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 32.306 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 21.64 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 30.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 20.959 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 22.347 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.246 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 45.201 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 24.319 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 28.476 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.379 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 0.201 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.235 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[85].effect:se` number_on_page_not_in_quote: se = 31.667 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].effect:se` number_on_page_not_in_quote: se = 20.914 is on the cited page but not in the quote
- **warn** `tasks[0].results[87].effect:se` number_on_page_not_in_quote: se = 20.567 is on the cited page but not in the quote
- **warn** `tasks[0].results[90].effect:se` number_on_page_not_in_quote: se = 0.172 is on the cited page but not in the quote
- **warn** `tasks[0].results[93].effect:n_obs` number_on_page_not_in_quote: n_obs = 870 is on the cited page but not in the quote
- **warn** `tasks[0].results[95].effect:n_obs` number_on_page_not_in_quote: n_obs = 870 is on the cited page but not in the quote
- **warn** `tasks[0].results[97].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[99].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[101].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[101].effect:se` number_on_page_not_in_quote: se = 29.75 is on the cited page but not in the quote
- **warn** `tasks[0].results[106].stats:n` number_on_page_not_in_quote: n = 49 is on the cited page but not in the quote
- …
