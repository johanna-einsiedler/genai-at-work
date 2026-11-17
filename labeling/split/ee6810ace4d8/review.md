# Split extraction, a trial — No Great Equalizer: Experimental Evidence on Productivity Effects of Generative AI Use in the UK Labor Market (ee6810ace4d8)

Four passes run 2026-11-17 02:05 with gemini-3.1-pro-preview, prompt version 6c23d30a34+afbb8492d2; 256,185 input and 161,263 output tokens, about $2.45. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Email task | Improve email addressing a hypothetical workplace dispute | working-age UK residents with a ChatGPT account | p. 11 ✓ “In the first task, participants were presented with an email addressing a hypothetical workplace dispute and were asked to make any improvements they deemed appropriate.” |
| T2 | Assessment task | Evaluate persuasiveness of two texts presenting opposing views | working-age UK residents with a ChatGPT account | p. 11 ✓ “In the second task, respondents evaluated the persuasiveness of two texts of about 500 words, each presenting opposing views on the merits of a universal basic income.” |
| T3 | Comprehension task | Answer questions about a complex text | working-age UK residents with a ChatGPT account | p. 11 ✓ “In the final task we asked participants to answer three short questions about a complex text on the economic history of Ireland.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_concurrent | Control group | instructed to complete the survey without using ChatGPT | working-age UK residents with a ChatGPT account | 537 | p. 10 ✓ “a control group (N = 537) which was instructed to complete the survey without using ChatGPT” | p. 10 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT and a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” |
| T1 | T1, T2, T3 |  |  | Treatment group | encouraged to use ChatGPT | working-age UK residents with a ChatGPT account | 504 | p. 10 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT” | p. 10 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT and a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | time to complete the task | seconds | down | performance | duration | productivity_time | worker | recorded the time (in seconds) respondents spent on each of the tasks | p. 12 ✓ “As a second measure of productivity, we recorded the time (in seconds) respondents spent on each of the tasks.” |
| O2 | answer quality | points (1-5 scale) | up | performance | rating | productivity_quality | output | evaluated their answers on a five-point scale using GPT-4 and a detailed grading scheme | p. 12 ✓ “First, we evaluated their answers on a five-point scale using GPT-4 and a detailed grading scheme” |
| O3 | relative variability of grades | coefficient of variation | neutral | performance | dispersion | performance_dispersion | worker | calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group | p. 14 ✓ “To test this hypothesis, in Table 2 we calculate the coefficient of variation (CV) as a measure of the relative variability of the grades in each task and group.” |
| O4 | compliance with treatment instructions (AI use) | probability | up | behaviour |  | adoption_usage | worker | self-reported compliance with the treatment instructions | p. 12 ✓ “weregressedproductivity Pi onself-reportedcompliancewiththetreatment instructions Ci, instrumented for with treatment assignmentTi” |
| O5 | Turnitin AI detection score | percentage | neutral | behaviour |  | adoption_usage | output | estimate the percentage of the document that is AI generated using Turnitin's AI detection tool | p. 52 ✓ “Scores range from 0-100 and estimate the percentage of the document that 24Turnitin is a commercial” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In T1, T_AI versus C on O1, for full sample | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In T1, T_AI versus C on O2, for full sample | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E3 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In T1, T_AI versus C on O1, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| E4 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In T1, T_AI versus C on O2, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| E5 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In T1, T_AI versus C on O1, for full sample | p. 51 ✓ “The overall increase in performance in the treatment group is entirely driven by the compliers.” |
| E6 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In T1, T_AI versus C on O2, for full sample | p. 51 ✓ “The overall increase in performance in the treatment group is entirely driven by the compliers.” |
| E7 | T1 | T1 vs C | O1 | Frequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T1, T_AI versus C on O1, for Frequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E8 | T1 | T1 vs C | O2 | Frequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T1, T_AI versus C on O2, for Frequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E9 | T1 | T1 vs C | O1 | Infrequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T1, T_AI versus C on O1, for Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E10 | T1 | T1 vs C | O2 | Infrequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T1, T_AI versus C on O2, for Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E11 | T1 | T1 vs C | O1 | Frequent vs Infrequent AI user |  | interaction | tot | Table S2 | In T1, T_AI versus C on O1, for Frequent vs Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E12 | T1 | T1 vs C | O2 | Frequent vs Infrequent AI user |  | interaction | tot | Table S2 | In T1, T_AI versus C on O2, for Frequent vs Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E13 | T1 | T1 vs C | O1 | Frequent vs Infrequent AI user |  | interaction | itt | Table S20 | In T1, T_AI versus C on O1, for Frequent vs Infrequent AI user | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E14 | T1 | T1 vs C | O2 | Frequent vs Infrequent AI user |  | interaction | itt | Table S20 | In T1, T_AI versus C on O2, for Frequent vs Infrequent AI user | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E15 | T1 | T1 vs C | O1 | Female |  | ai_vs_no_ai | tot | Figure 6 | In T1, T_AI versus C on O1, for Female | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E16 | T1 | T1 vs C | O2 | Female |  | ai_vs_no_ai | tot | Figure 7 | In T1, T_AI versus C on O2, for Female | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E17 | T1 | T1 vs C | O1 | Male |  | ai_vs_no_ai | tot | Figure 6 | In T1, T_AI versus C on O1, for Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E18 | T1 | T1 vs C | O2 | Male |  | ai_vs_no_ai | tot | Figure 7 | In T1, T_AI versus C on O2, for Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E19 | T1 | T1 vs C | O1 | Female vs Male |  | interaction | tot | Table S3 | In T1, T_AI versus C on O1, for Female vs Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E20 | T1 | T1 vs C | O2 | Female vs Male |  | interaction | tot | Table S3 | In T1, T_AI versus C on O2, for Female vs Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E21 | T1 | T1 vs C | O1 | Female vs Male |  | interaction | itt | Table S20, Table S21 | In T1, T_AI versus C on O1, for Female vs Male | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E22 | T1 | T1 vs C | O2 | Female vs Male |  | interaction | itt | Table S20, Table S21, Table S13 | In T1, T_AI versus C on O2, for Female vs Male | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E23 | T1 | T1 vs C | O1 | Under 40 |  | ai_vs_no_ai | tot | Figure 6 | In T1, T_AI versus C on O1, for Under 40 | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E24 | T1 | T1 vs C | O2 | Under 40 |  | ai_vs_no_ai | tot | Figure 7 | In T1, T_AI versus C on O2, for Under 40 | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E25 | T1 | T1 vs C | O1 | 40Plus |  | ai_vs_no_ai | tot | Figure 6 | In T1, T_AI versus C on O1, for 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E26 | T1 | T1 vs C | O2 | 40Plus |  | ai_vs_no_ai | tot | Figure 7 | In T1, T_AI versus C on O2, for 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E27 | T1 | T1 vs C | O1 | Under 40 vs 40Plus |  | interaction | tot | Table S4 | In T1, T_AI versus C on O1, for Under 40 vs 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E28 | T1 | T1 vs C | O2 | Under 40 vs 40Plus |  | interaction | tot | Table S4 | In T1, T_AI versus C on O2, for Under 40 vs 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E29 | T1 | T1 vs C | O1 | Under 50 vs 50Plus |  | interaction | tot | Table S25 | In T1, T_AI versus C on O1, for Under 50 vs 50Plus | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E30 | T1 | T1 vs C | O2 | Under 50 vs 50Plus |  | interaction | tot | Table S25 | In T1, T_AI versus C on O2, for Under 50 vs 50Plus | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E31 | T1 | T1 vs C | O1 | Under 50 vs 50Plus |  | interaction | itt | Table S20, Table S21 | In T1, T_AI versus C on O1, for Under 50 vs 50Plus | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E32 | T1 | T1 vs C | O2 | Under 50 vs 50Plus |  | interaction | itt | Table S20, Table S21 | In T1, T_AI versus C on O2, for Under 50 vs 50Plus | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E33 | T1 | T1 vs C | O1 | Degree |  | ai_vs_no_ai | tot | Figure 6 | In T1, T_AI versus C on O1, for Degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E34 | T1 | T1 vs C | O2 | Degree |  | ai_vs_no_ai | tot | Figure 7 | In T1, T_AI versus C on O2, for Degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E35 | T1 | T1 vs C | O1 | No degree |  | ai_vs_no_ai | tot | Figure 6 | In T1, T_AI versus C on O1, for No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E36 | T1 | T1 vs C | O2 | No degree |  | ai_vs_no_ai | tot | Figure 7 | In T1, T_AI versus C on O2, for No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E37 | T1 | T1 vs C | O1 | Degree vs No degree |  | interaction | tot | Table S5 | In T1, T_AI versus C on O1, for Degree vs No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E38 | T1 | T1 vs C | O2 | Degree vs No degree |  | interaction | tot | Table S5 | In T1, T_AI versus C on O2, for Degree vs No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E39 | T1 | T1 vs C | O1 | Degree vs No degree |  | interaction | itt | Table S20, Table S21 | In T1, T_AI versus C on O1, for Degree vs No degree | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E40 | T1 | T1 vs C | O2 | Degree vs No degree |  | interaction | itt | Table S20, Table S21, Table S13 | In T1, T_AI versus C on O2, for Degree vs No degree | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E41 | T1 | T1 vs C | O1 | Professional |  | ai_vs_no_ai | tot | Figure 6 | In T1, T_AI versus C on O1, for Professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E42 | T1 | T1 vs C | O2 | Professional |  | ai_vs_no_ai | tot | Figure 7 | In T1, T_AI versus C on O2, for Professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E43 | T1 | T1 vs C | O1 | Non-professional |  | ai_vs_no_ai | tot | Figure 6 | In T1, T_AI versus C on O1, for Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E44 | T1 | T1 vs C | O2 | Non-professional |  | ai_vs_no_ai | tot | Figure 7 | In T1, T_AI versus C on O2, for Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E45 | T1 | T1 vs C | O1 | Professional vs Non-professional |  | interaction | tot | Table S6 | In T1, T_AI versus C on O1, for Professional vs Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E46 | T1 | T1 vs C | O2 | Professional vs Non-professional |  | interaction | tot | Table S6 | In T1, T_AI versus C on O2, for Professional vs Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E47 | T1 | T1 vs C | O1 | Professional vs Non-professional |  | interaction | itt | Table S20 | In T1, T_AI versus C on O1, for Professional vs Non-professional | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E48 | T1 | T1 vs C | O2 | Professional vs Non-professional |  | interaction | itt | Table S20, Table S13 | In T1, T_AI versus C on O2, for Professional vs Non-professional | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E49 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In T2, T_AI versus C on O1, for full sample | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E50 | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In T2, T_AI versus C on O2, for full sample | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E51 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In T2, T_AI versus C on O1, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| E52 | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In T2, T_AI versus C on O2, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| E53 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In T2, T_AI versus C on O1, for full sample | p. 51 ✓ “The overall increase in performance in the treatment group is entirely driven by the compliers.” |
| E54 | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In T2, T_AI versus C on O2, for full sample | p. 51 ✓ “The overall increase in performance in the treatment group is entirely driven by the compliers.” |
| E55 | T2 | T1 vs C | O1 | Frequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T2, T_AI versus C on O1, for Frequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E56 | T2 | T1 vs C | O2 | Frequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T2, T_AI versus C on O2, for Frequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E57 | T2 | T1 vs C | O1 | Infrequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T2, T_AI versus C on O1, for Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E58 | T2 | T1 vs C | O2 | Infrequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T2, T_AI versus C on O2, for Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E59 | T2 | T1 vs C | O1 | Frequent vs Infrequent AI user |  | interaction | tot | Table S2 | In T2, T_AI versus C on O1, for Frequent vs Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E60 | T2 | T1 vs C | O2 | Frequent vs Infrequent AI user |  | interaction | tot | Table S2 | In T2, T_AI versus C on O2, for Frequent vs Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E61 | T2 | T1 vs C | O1 | Frequent vs Infrequent AI user |  | interaction | itt | Table S20 | In T2, T_AI versus C on O1, for Frequent vs Infrequent AI user | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E62 | T2 | T1 vs C | O2 | Frequent vs Infrequent AI user |  | interaction | itt | Table S20 | In T2, T_AI versus C on O2, for Frequent vs Infrequent AI user | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E63 | T2 | T1 vs C | O1 | Female |  | ai_vs_no_ai | tot | Figure 6 | In T2, T_AI versus C on O1, for Female | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E64 | T2 | T1 vs C | O2 | Female |  | ai_vs_no_ai | tot | Figure 7 | In T2, T_AI versus C on O2, for Female | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E65 | T2 | T1 vs C | O1 | Male |  | ai_vs_no_ai | tot | Figure 6 | In T2, T_AI versus C on O1, for Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E66 | T2 | T1 vs C | O2 | Male |  | ai_vs_no_ai | tot | Figure 7 | In T2, T_AI versus C on O2, for Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E67 | T2 | T1 vs C | O1 | Female vs Male |  | interaction | tot | Table S3 | In T2, T_AI versus C on O1, for Female vs Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E68 | T2 | T1 vs C | O2 | Female vs Male |  | interaction | tot | Table S3 | In T2, T_AI versus C on O2, for Female vs Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E69 | T2 | T1 vs C | O1 | Female vs Male |  | interaction | itt | Table S20, Table S21 | In T2, T_AI versus C on O1, for Female vs Male | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E70 | T2 | T1 vs C | O2 | Female vs Male |  | interaction | itt | Table S20, Table S21, Table S14 | In T2, T_AI versus C on O2, for Female vs Male | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E71 | T2 | T1 vs C | O1 | Under 40 |  | ai_vs_no_ai | tot | Figure 6 | In T2, T_AI versus C on O1, for Under 40 | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E72 | T2 | T1 vs C | O2 | Under 40 |  | ai_vs_no_ai | tot | Figure 7 | In T2, T_AI versus C on O2, for Under 40 | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E73 | T2 | T1 vs C | O1 | 40Plus |  | ai_vs_no_ai | tot | Figure 6 | In T2, T_AI versus C on O1, for 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E74 | T2 | T1 vs C | O2 | 40Plus |  | ai_vs_no_ai | tot | Figure 7 | In T2, T_AI versus C on O2, for 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E75 | T2 | T1 vs C | O1 | Under 40 vs 40Plus |  | interaction | tot | Table S4 | In T2, T_AI versus C on O1, for Under 40 vs 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E76 | T2 | T1 vs C | O2 | Under 40 vs 40Plus |  | interaction | tot | Table S4 | In T2, T_AI versus C on O2, for Under 40 vs 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E77 | T2 | T1 vs C | O1 | Under 50 vs 50Plus |  | interaction | tot | Table S25 | In T2, T_AI versus C on O1, for Under 50 vs 50Plus | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E78 | T2 | T1 vs C | O2 | Under 50 vs 50Plus |  | interaction | tot | Table S25 | In T2, T_AI versus C on O2, for Under 50 vs 50Plus | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E79 | T2 | T1 vs C | O1 | Under 50 vs 50Plus |  | interaction | itt | Table S20, Table S21 | In T2, T_AI versus C on O1, for Under 50 vs 50Plus | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E80 | T2 | T1 vs C | O2 | Under 50 vs 50Plus |  | interaction | itt | Table S20, Table S21 | In T2, T_AI versus C on O2, for Under 50 vs 50Plus | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E81 | T2 | T1 vs C | O1 | Degree |  | ai_vs_no_ai | tot | Figure 6 | In T2, T_AI versus C on O1, for Degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E82 | T2 | T1 vs C | O2 | Degree |  | ai_vs_no_ai | tot | Figure 7 | In T2, T_AI versus C on O2, for Degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E83 | T2 | T1 vs C | O1 | No degree |  | ai_vs_no_ai | tot | Figure 6 | In T2, T_AI versus C on O1, for No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E84 | T2 | T1 vs C | O2 | No degree |  | ai_vs_no_ai | tot | Figure 7 | In T2, T_AI versus C on O2, for No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E85 | T2 | T1 vs C | O1 | Degree vs No degree |  | interaction | tot | Table S5 | In T2, T_AI versus C on O1, for Degree vs No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E86 | T2 | T1 vs C | O2 | Degree vs No degree |  | interaction | tot | Table S5 | In T2, T_AI versus C on O2, for Degree vs No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E87 | T2 | T1 vs C | O1 | Degree vs No degree |  | interaction | itt | Table S20, Table S21 | In T2, T_AI versus C on O1, for Degree vs No degree | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E88 | T2 | T1 vs C | O2 | Degree vs No degree |  | interaction | itt | Table S20, Table S21, Table S14 | In T2, T_AI versus C on O2, for Degree vs No degree | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E89 | T2 | T1 vs C | O1 | Professional |  | ai_vs_no_ai | tot | Figure 6 | In T2, T_AI versus C on O1, for Professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E90 | T2 | T1 vs C | O2 | Professional |  | ai_vs_no_ai | tot | Figure 7 | In T2, T_AI versus C on O2, for Professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E91 | T2 | T1 vs C | O1 | Non-professional |  | ai_vs_no_ai | tot | Figure 6 | In T2, T_AI versus C on O1, for Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E92 | T2 | T1 vs C | O2 | Non-professional |  | ai_vs_no_ai | tot | Figure 7 | In T2, T_AI versus C on O2, for Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E93 | T2 | T1 vs C | O1 | Professional vs Non-professional |  | interaction | tot | Table S6 | In T2, T_AI versus C on O1, for Professional vs Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E94 | T2 | T1 vs C | O2 | Professional vs Non-professional |  | interaction | tot | Table S6 | In T2, T_AI versus C on O2, for Professional vs Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E95 | T2 | T1 vs C | O1 | Professional vs Non-professional |  | interaction | itt | Table S20 | In T2, T_AI versus C on O1, for Professional vs Non-professional | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E96 | T2 | T1 vs C | O2 | Professional vs Non-professional |  | interaction | itt | Table S20, Table S14 | In T2, T_AI versus C on O2, for Professional vs Non-professional | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E97 | T3 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In T3, T_AI versus C on O1, for full sample | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E98 | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | tot | Figure 3, Table S1, Table S23, Table S24 | In T3, T_AI versus C on O2, for full sample | p. 12 ✓ “The difference in time spent and grade achieved between treatment and control group is highly statistically significant” |
| E99 | T3 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In T3, T_AI versus C on O1, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| E100 | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table S19, Table S21, Table S22 | In T3, T_AI versus C on O2, for full sample | p. 12 ✓ “We present intention-to-treat (ITT) estimates (effect of treatment assignment on outcomes) in the supplementary materials” |
| E101 | T3 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In T3, T_AI versus C on O1, for full sample | p. 51 ✓ “The overall increase in performance in the treatment group is entirely driven by the compliers.” |
| E102 | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | per_protocol | Table S19 | In T3, T_AI versus C on O2, for full sample | p. 51 ✓ “The overall increase in performance in the treatment group is entirely driven by the compliers.” |
| E103 | T3 | T1 vs C | O1 | Frequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T3, T_AI versus C on O1, for Frequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E104 | T3 | T1 vs C | O2 | Frequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T3, T_AI versus C on O2, for Frequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E105 | T3 | T1 vs C | O1 | Infrequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T3, T_AI versus C on O1, for Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E106 | T3 | T1 vs C | O2 | Infrequent AI user |  | ai_vs_no_ai | tot | Figure 4 | In T3, T_AI versus C on O2, for Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E107 | T3 | T1 vs C | O1 | Frequent vs Infrequent AI user |  | interaction | tot | Table S2 | In T3, T_AI versus C on O1, for Frequent vs Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E108 | T3 | T1 vs C | O2 | Frequent vs Infrequent AI user |  | interaction | tot | Table S2 | In T3, T_AI versus C on O2, for Frequent vs Infrequent AI user | p. 15 ✓ “We add an interaction term which indicates whether respondents use AI tools such as ChatGPT frequently (at least once per week) to our 2SLS model.” |
| E109 | T3 | T1 vs C | O1 | Frequent vs Infrequent AI user |  | interaction | itt | Table S20 | In T3, T_AI versus C on O1, for Frequent vs Infrequent AI user | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E110 | T3 | T1 vs C | O2 | Frequent vs Infrequent AI user |  | interaction | itt | Table S20 | In T3, T_AI versus C on O2, for Frequent vs Infrequent AI user | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E111 | T3 | T1 vs C | O1 | Female |  | ai_vs_no_ai | tot | Figure 6 | In T3, T_AI versus C on O1, for Female | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E112 | T3 | T1 vs C | O2 | Female |  | ai_vs_no_ai | tot | Figure 7 | In T3, T_AI versus C on O2, for Female | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E113 | T3 | T1 vs C | O1 | Male |  | ai_vs_no_ai | tot | Figure 6 | In T3, T_AI versus C on O1, for Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E114 | T3 | T1 vs C | O2 | Male |  | ai_vs_no_ai | tot | Figure 7 | In T3, T_AI versus C on O2, for Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E115 | T3 | T1 vs C | O1 | Female vs Male |  | interaction | tot | Table S3 | In T3, T_AI versus C on O1, for Female vs Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E116 | T3 | T1 vs C | O2 | Female vs Male |  | interaction | tot | Table S3 | In T3, T_AI versus C on O2, for Female vs Male | p. 20 ✓ “Despite the greater initial familiarity of men with ChatGPT and the well-established “gender digital divide” in favor of men (OECD, 2018), we find remarkably similar treatment effects” |
| E117 | T3 | T1 vs C | O1 | Female vs Male |  | interaction | itt | Table S20, Table S21 | In T3, T_AI versus C on O1, for Female vs Male | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E118 | T3 | T1 vs C | O2 | Female vs Male |  | interaction | itt | Table S20, Table S21, Table S15 | In T3, T_AI versus C on O2, for Female vs Male | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E119 | T3 | T1 vs C | O1 | Under 40 |  | ai_vs_no_ai | tot | Figure 6 | In T3, T_AI versus C on O1, for Under 40 | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E120 | T3 | T1 vs C | O2 | Under 40 |  | ai_vs_no_ai | tot | Figure 7 | In T3, T_AI versus C on O2, for Under 40 | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E121 | T3 | T1 vs C | O1 | 40Plus |  | ai_vs_no_ai | tot | Figure 6 | In T3, T_AI versus C on O1, for 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E122 | T3 | T1 vs C | O2 | 40Plus |  | ai_vs_no_ai | tot | Figure 7 | In T3, T_AI versus C on O2, for 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E123 | T3 | T1 vs C | O1 | Under 40 vs 40Plus |  | interaction | tot | Table S4 | In T3, T_AI versus C on O1, for Under 40 vs 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E124 | T3 | T1 vs C | O2 | Under 40 vs 40Plus |  | interaction | tot | Table S4 | In T3, T_AI versus C on O2, for Under 40 vs 40Plus | p. 19 ✓ “Panel B of Figures 6 and 7 shows that both age groups become significantly more productive on all three tasks when using ChatGPT.” |
| E125 | T3 | T1 vs C | O1 | Under 50 vs 50Plus |  | interaction | tot | Table S25 | In T3, T_AI versus C on O1, for Under 50 vs 50Plus | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E126 | T3 | T1 vs C | O2 | Under 50 vs 50Plus |  | interaction | tot | Table S25 | In T3, T_AI versus C on O2, for Under 50 vs 50Plus | p. 20 ✓ “Even when distinguishing instead between workers under 50 and those aged 50 years and older, there is no evidence that older workers benefit less from using ChatGPT.” |
| E127 | T3 | T1 vs C | O1 | Under 50 vs 50Plus |  | interaction | itt | Table S20, Table S21 | In T3, T_AI versus C on O1, for Under 50 vs 50Plus | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E128 | T3 | T1 vs C | O2 | Under 50 vs 50Plus |  | interaction | itt | Table S20, Table S21 | In T3, T_AI versus C on O2, for Under 50 vs 50Plus | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E129 | T3 | T1 vs C | O1 | Degree |  | ai_vs_no_ai | tot | Figure 6 | In T3, T_AI versus C on O1, for Degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E130 | T3 | T1 vs C | O2 | Degree |  | ai_vs_no_ai | tot | Figure 7 | In T3, T_AI versus C on O2, for Degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E131 | T3 | T1 vs C | O1 | No degree |  | ai_vs_no_ai | tot | Figure 6 | In T3, T_AI versus C on O1, for No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E132 | T3 | T1 vs C | O2 | No degree |  | ai_vs_no_ai | tot | Figure 7 | In T3, T_AI versus C on O2, for No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E133 | T3 | T1 vs C | O1 | Degree vs No degree |  | interaction | tot | Table S5 | In T3, T_AI versus C on O1, for Degree vs No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E134 | T3 | T1 vs C | O2 | Degree vs No degree |  | interaction | tot | Table S5 | In T3, T_AI versus C on O2, for Degree vs No degree | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |
| E135 | T3 | T1 vs C | O1 | Degree vs No degree |  | interaction | itt | Table S20, Table S21 | In T3, T_AI versus C on O1, for Degree vs No degree | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E136 | T3 | T1 vs C | O2 | Degree vs No degree |  | interaction | itt | Table S20, Table S21, Table S15 | In T3, T_AI versus C on O2, for Degree vs No degree | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E137 | T3 | T1 vs C | O1 | Professional |  | ai_vs_no_ai | tot | Figure 6 | In T3, T_AI versus C on O1, for Professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E138 | T3 | T1 vs C | O2 | Professional |  | ai_vs_no_ai | tot | Figure 7 | In T3, T_AI versus C on O2, for Professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E139 | T3 | T1 vs C | O1 | Non-professional |  | ai_vs_no_ai | tot | Figure 6 | In T3, T_AI versus C on O1, for Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E140 | T3 | T1 vs C | O2 | Non-professional |  | ai_vs_no_ai | tot | Figure 7 | In T3, T_AI versus C on O2, for Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E141 | T3 | T1 vs C | O1 | Professional vs Non-professional |  | interaction | tot | Table S6 | In T3, T_AI versus C on O1, for Professional vs Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E142 | T3 | T1 vs C | O2 | Professional vs Non-professional |  | interaction | tot | Table S6 | In T3, T_AI versus C on O2, for Professional vs Non-professional | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |
| E143 | T3 | T1 vs C | O1 | Professional vs Non-professional |  | interaction | itt | Table S20 | In T3, T_AI versus C on O1, for Professional vs Non-professional | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E144 | T3 | T1 vs C | O2 | Professional vs Non-professional |  | interaction | itt | Table S20, Table S15 | In T3, T_AI versus C on O2, for Professional vs Non-professional | p. 69 ✓ “ITT estimates for heterogeneous effects analyses” |
| E145 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table S1, Table S23, Table S24 | In T1, T_AI versus C on O4, for full sample | p. 34 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E146 | T1 | T1 vs C | O4 | Frequent vs Infrequent AI user |  | interaction | itt | Table S2 | In T1, T_AI versus C on O4, for Frequent vs Infrequent AI user | p. 34 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E147 | T1 | T1 vs C | O4 | Female vs Male |  | interaction | itt | Table S3 | In T1, T_AI versus C on O4, for Female vs Male | p. 35 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E148 | T1 | T1 vs C | O4 | Under 40 vs 40Plus |  | interaction | itt | Table S4 | In T1, T_AI versus C on O4, for Under 40 vs 40Plus | p. 36 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E149 | T1 | T1 vs C | O4 | Under 50 vs 50Plus |  | interaction | itt | Table S25 | In T1, T_AI versus C on O4, for Under 50 vs 50Plus | p. 73 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E150 | T1 | T1 vs C | O4 | Degree vs No degree |  | interaction | itt | Table S5 | In T1, T_AI versus C on O4, for Degree vs No degree | p. 37 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E151 | T1 | T1 vs C | O4 | Professional vs Non-professional |  | interaction | itt | Table S6 | In T1, T_AI versus C on O4, for Professional vs Non-professional | p. 38 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E152 | T2 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table S1, Table S23, Table S24 | In T2, T_AI versus C on O4, for full sample | p. 34 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E153 | T2 | T1 vs C | O4 | Frequent vs Infrequent AI user |  | interaction | itt | Table S2 | In T2, T_AI versus C on O4, for Frequent vs Infrequent AI user | p. 34 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E154 | T2 | T1 vs C | O4 | Female vs Male |  | interaction | itt | Table S3 | In T2, T_AI versus C on O4, for Female vs Male | p. 35 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E155 | T2 | T1 vs C | O4 | Under 40 vs 40Plus |  | interaction | itt | Table S4 | In T2, T_AI versus C on O4, for Under 40 vs 40Plus | p. 36 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E156 | T2 | T1 vs C | O4 | Under 50 vs 50Plus |  | interaction | itt | Table S25 | In T2, T_AI versus C on O4, for Under 50 vs 50Plus | p. 73 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E157 | T2 | T1 vs C | O4 | Degree vs No degree |  | interaction | itt | Table S5 | In T2, T_AI versus C on O4, for Degree vs No degree | p. 37 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E158 | T2 | T1 vs C | O4 | Professional vs Non-professional |  | interaction | itt | Table S6 | In T2, T_AI versus C on O4, for Professional vs Non-professional | p. 38 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E159 | T3 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table S1, Table S23, Table S24 | In T3, T_AI versus C on O4, for full sample | p. 34 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E160 | T3 | T1 vs C | O4 | Frequent vs Infrequent AI user |  | interaction | itt | Table S2 | In T3, T_AI versus C on O4, for Frequent vs Infrequent AI user | p. 34 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E161 | T3 | T1 vs C | O4 | Female vs Male |  | interaction | itt | Table S3 | In T3, T_AI versus C on O4, for Female vs Male | p. 35 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E162 | T3 | T1 vs C | O4 | Under 40 vs 40Plus |  | interaction | itt | Table S4 | In T3, T_AI versus C on O4, for Under 40 vs 40Plus | p. 36 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E163 | T3 | T1 vs C | O4 | Under 50 vs 50Plus |  | interaction | itt | Table S25 | In T3, T_AI versus C on O4, for Under 50 vs 50Plus | p. 73 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E164 | T3 | T1 vs C | O4 | Degree vs No degree |  | interaction | itt | Table S5 | In T3, T_AI versus C on O4, for Degree vs No degree | p. 37 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E165 | T3 | T1 vs C | O4 | Professional vs Non-professional |  | interaction | itt | Table S6 | In T3, T_AI versus C on O4, for Professional vs Non-professional | p. 38 ✓ “The first stage is the effect of treatment assignment on reported AI use.” |
| E166 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | not_applicable | Table 2 | In T1, T_AI versus C on O3, for full sample | p. 13 ✓ “Compared to the control group, within-task variation in grades in the treatment group is lower but only marginally statistically significantly different for the email task” |
| E167 | T1 | T1 vs C | O3 | Professionals |  | ai_vs_no_ai | not_applicable | Table S18 | In T1, T_AI versus C on O3, for Professionals | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E168 | T1 | T1 vs C | O3 | Managers |  | ai_vs_no_ai | not_applicable | Table S18 | In T1, T_AI versus C on O3, for Managers | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E169 | T1 | T1 vs C | O3 | Clerical & Service |  | ai_vs_no_ai | not_applicable | Table S18 | In T1, T_AI versus C on O3, for Clerical & Service | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E170 | T1 | T1 vs C | O3 | Manual |  | ai_vs_no_ai | not_applicable | Table S18 | In T1, T_AI versus C on O3, for Manual | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E171 | T1 | T1 vs C | O3 | Other occupation |  | ai_vs_no_ai | not_applicable | Table S18 | In T1, T_AI versus C on O3, for Other occupation | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E172 | T2 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | not_applicable | Table 2 | In T2, T_AI versus C on O3, for full sample | p. 13 ✓ “Compared to the control group, within-task variation in grades in the treatment group is lower but only marginally statistically significantly different for the email task” |
| E173 | T2 | T1 vs C | O3 | Professionals |  | ai_vs_no_ai | not_applicable | Table S18 | In T2, T_AI versus C on O3, for Professionals | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E174 | T2 | T1 vs C | O3 | Managers |  | ai_vs_no_ai | not_applicable | Table S18 | In T2, T_AI versus C on O3, for Managers | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E175 | T2 | T1 vs C | O3 | Clerical & Service |  | ai_vs_no_ai | not_applicable | Table S18 | In T2, T_AI versus C on O3, for Clerical & Service | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E176 | T2 | T1 vs C | O3 | Manual |  | ai_vs_no_ai | not_applicable | Table S18 | In T2, T_AI versus C on O3, for Manual | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E177 | T2 | T1 vs C | O3 | Other occupation |  | ai_vs_no_ai | not_applicable | Table S18 | In T2, T_AI versus C on O3, for Other occupation | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E178 | T3 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | not_applicable | Table 2 | In T3, T_AI versus C on O3, for full sample | p. 13 ✓ “Compared to the control group, within-task variation in grades in the treatment group is lower but only marginally statistically significantly different for the email task” |
| E179 | T3 | T1 vs C | O3 | Professionals |  | ai_vs_no_ai | not_applicable | Table S18 | In T3, T_AI versus C on O3, for Professionals | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E180 | T3 | T1 vs C | O3 | Managers |  | ai_vs_no_ai | not_applicable | Table S18 | In T3, T_AI versus C on O3, for Managers | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E181 | T3 | T1 vs C | O3 | Clerical & Service |  | ai_vs_no_ai | not_applicable | Table S18 | In T3, T_AI versus C on O3, for Clerical & Service | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E182 | T3 | T1 vs C | O3 | Manual |  | ai_vs_no_ai | not_applicable | Table S18 | In T3, T_AI versus C on O3, for Manual | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E183 | T3 | T1 vs C | O3 | Other occupation |  | ai_vs_no_ai | not_applicable | Table S18 | In T3, T_AI versus C on O3, for Other occupation | p. 13 ✓ “Even within broad occupational categories, we see no unambiguous pattern (see Table S18).” |
| E184 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table S17 | In T1, T_AI versus C on O5, for full sample | p. 53 ✓ “As expected, the treatment group consistently received higher AI detection scores than the control group for all three tasks, as outlined in Table S17.” |
| E185 | T2 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table S17 | In T2, T_AI versus C on O5, for full sample | p. 53 ✓ “As expected, the treatment group consistently received higher AI detection scores than the control group for all three tasks, as outlined in Table S17.” |
| E186 | T3 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table S17 | In T3, T_AI versus C on O5, for full sample | p. 53 ✓ “As expected, the treatment group consistently received higher AI detection scores than the control group for all three tasks, as outlined in Table S17.” |

## b. The exhibits as printed

### Table 1 (p. 10) — Overview of the tasks

Cells found on the page: 0/0 (empty).

| Task | Description | Skills tested | Complexity |
|---|---|---|---|
| Email | Improve email addressing a hypothetical workplace dispute | Professional communication, diligence, knowledge of spelling and grammar | Low |
| Assessment | Evaluate persuasiveness of two texts presenting opposing views | Appraisal of conflicting information, persuasive reasoning | Medium |
| Comprehension | Answer questions about a complex text | Dealing with complex information, precision | High |

*Notes:* Note: Please refer to Appendix E for more details.

### Table 2 (p. 14) — Within-task variation in grades, by group

Cells found on the page: 12/12 (table_cells).

| Task | CV Treated | CV Control | F-statistic | p-value |
|---|---|---|---|---|
| Email | 36.227 | 38.344 | 1.120 | 0.098 |
| Assessment | 41.525 | 35.552 | 1.364 | 0.000 |
| Comprehension | 46.412 | 50.028 | 1.162 | 0.044 |

*Notes:* Note: CV: coefficient of variation.

### Table 3 (p. 18) — Frequent users of ChatGPT by demographic characteristics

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
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.666*** | 0.668*** | 0.631*** | 0.666*** | 0.668*** | 0.631*** |
| Treatment (SE) | (0.022) | (0.022) | (0.023) | (0.022) | (0.022) | (0.023) |
| Constant | 0.076*** | 0.056*** | 0.056*** | 0.076*** | 0.056*** | 0.056*** |
| Constant (SE) | (0.016) | (0.015) | (0.016) | (0.016) | (0.015) | (0.016) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.462 | 0.474 | 0.430 | 0.462 | 0.474 | 0.430 |
| F Statistic (df = 1; 1039) | 891.139*** | 935.435*** | 785.369*** | 891.139*** | 935.435*** | 785.369*** |

*Notes:* Note: Full results for Figure 3. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use. *p<0.05; **p<0.01; ***p<0.001.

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
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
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

*Notes:* Note: Full results for Figure 4. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use. *p<0.05; **p<0.01; ***p<0.001.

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
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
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

*Notes:* Note: Full results for Figure 6/7 - Panel A: Sex. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use. *p<0.05; **p<0.01; ***p<0.001.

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
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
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

*Notes:* Note: Full results for Figures 6/7 - Panel B: Age. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use. *p<0.05; **p<0.01; ***p<0.001.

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
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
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

*Notes:* Note: Full results for Figures 6/7 - Panel C: Education. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use. *p<0.05; **p<0.01; ***p<0.001.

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
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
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

*Notes:* Note: Full results for Figures 6/7 - Panel D: Occupation. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use. *p<0.05; **p<0.01; ***p<0.001.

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
| Email (SE) | (5.72) | (7.47) | (3.39) | (4.92) | (6.69) | (2.91) | (12.4) | (9.93) | (11.2) |
| Assessment | 0.720 | 0.670 | 0.784 | 0.770 | 0.741 | 0.788 | 0.905 | 0.893 | 0.924 |
| Assessment (SE) | (6.15) | (5.07) | (8.25) | (7.69) | (6.72) | (8.42) | (20.1) | (17.6) | (25.2) |
| Comprehension | 0.940 | 0.958 | 0.883 | 0.888 | 0.835 | 0.878 | 0.874 | 0.846 | 0.849 |
| Comprehension (SE) | (32.3) | (46.2) | (16.1) | (16.9) | (11.1) | (15.4) | (14.9) | (12.0) | (12.3) |

*Notes:* Note: Intra-class correlations (F-statistics in parentheses) calculated based on a random sample of 100 responses that were also graded by two of the authors (R1 & R2). O: overall sample (N= 100); T: treatment group (N= 51); C: control group (N= 49).

### Table S10 (p. 40) — Comparison of means in the inter-coder subsample

Cells found on the page: 51/51 (table_cells).

| Grader | Email C | Email T | Email ∆ | Assessment C | Assessment T | Assessment ∆ | Comprehension C | Comprehension T | Comprehension ∆ |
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

**Panel Email**

**Email**
| Task Variable | Control | Treatment |
|---|---|---|
| Median score | 3 | 5 |
| Mean score (SD) | 3.1 (1.2) | 3.9 (1.4) |
| Median time | 263.2 | 182.4 |

**Panel Assessment**

**Assessment**
| Task Variable | Control | Treatment |
|---|---|---|
| Median score | 2 | 3 |
| Mean score (SD) | 2.4 (0.9) | 2.9 (1.2) |
| Median time | 287.3 | 132.4 |

**Panel Comprehension**

**Comprehension**
| Task Variable | Control | Treatment |
|---|---|---|
| Median score | 1.7 | 3.7 |
| Mean score (SD) | 2.0 (1.0) | 3.4 (1.6) |
| Median time | 272.3 | 212.6 |

### Table S12 (p. 42) — Compliance by treatment group and device type

Cells found on the page: 36/36 (table_cells).

**Panel Email**

**Email**
| Task | Control group Mobile device | Control group Other device | Treatment group Mobile device | Treatment group Other device |
|---|---|---|---|---|
| AI: No | 367 (95%) | 129 (85%) | 88 (25%) | 42 (27%) |
| AI: Yes | 19 (5%) | 22 (15%) | 258 (75%) | 116 (73%) |
| Mean score (SD) | 3.1 (1.2) | 3.1 (1.2) | 3.9 (1.4) | 3.9 (1.4) |

**Panel Assessment**

**Assessment**
| Task | Control group Mobile device | Control group Other device | Treatment group Mobile device | Treatment group Other device |
|---|---|---|---|---|
| AI: No | 375 (97%) | 132 (87%) | 103 (30%) | 36 (23%) |
| AI: Yes | 11 (3%) | 19 (13%) | 243 (70%) | 122 (77%) |
| Mean score (SD) | 2.4 (0.9) | 2.4 (0.8) | 2.8 (1.2) | 2.9 (1.2) |

**Panel Comprehension**

**Comprehension**
| Task | Control group Mobile device | Control group Other device | Treatment group Mobile device | Treatment group Other device |
|---|---|---|---|---|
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

**Panel Email**

**Email**
| Task Age | Control group Complier | Control group Non-complier | Treatment group Complier | Treatment group Non-complier |
|---|---|---|---|---|
| 15 - 35 | 186 (88%) | 26 (12%) | 159 (84%) | 31 (16%) |
| 36 - 50 | 219 (95%) | 12 (5%) | 163 (75%) | 53 (25%) |
| 51+ | 91 (97%) | 3 (3%) | 52 (53%) | 46 (47%) |

**Panel Assessment**

**Assessment**
| Task Age | Control group Complier | Control group Non-complier | Treatment group Complier | Treatment group Non-complier |
|---|---|---|---|---|
| 15 - 35 | 194 (92%) | 18 (8%) | 153 (81%) | 37 (19%) |
| 36 - 50 | 221 (96%) | 10 (4%) | 154 (71%) | 62 (29%) |
| 51+ | 92 (98%) | 2 (2%) | 58 (59%) | 40 (41%) |

**Panel Comprehension**

**Comprehension**
| Task Age | Control group Complier | Control group Non-complier | Treatment group Complier | Treatment group Non-complier |
|---|---|---|---|---|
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

### Table S18 (p. 67) — Within-occupational group variation in performance

Cells found on the page: 60/60 (table_cells).

**Panel Professionals**

**Professionals**
| Task | CV Treated | CV Control | F-statistic | p-value | Emp. share |
|---|---|---|---|---|---|
| Email | 34.072 | 36.407 | 1.142 | 0.171 |  |
| 39.7 Assess. | 40.196 | 33.423 | 1.446 | 0.004 |  |
| Comp. | 44.391 | 48.751 | 1.206 | 0.090 |  |

**Panel Managers**

**Managers**
| Task | CV Treated | CV Control | F-statistic | p-value | Emp. share |
|---|---|---|---|---|---|
| Email | 37.391 | 37.462 | 1.003 | 0.492 |  |
| 27.7 Assess. | 40.317 | 37.156 | 1.177 | 0.164 |  |
| Comp. | 46.790 | 51.613 | 1.217 | 0.123 |  |

**Panel Clerical & Service**

**Clerical & Service**
| Task | CV Treated | CV Control | F-statistic | p-value | Emp. share |
|---|---|---|---|---|---|
| Email | 31.771 | 39.273 | 1.528 | 0.013 |  |
| 22.6 Assess. | 40.574 | 36.275 | 1.251 | 0.113 |  |
| Comp. | 44.325 | 47.075 | 1.128 | 0.263 |  |

**Panel Manual**

**Manual**
| Task | CV Treated | CV Control | F-statistic | p-value | Emp. share |
|---|---|---|---|---|---|
| Email | 60.384 | 46.716 | 1.671 | 0.100 |  |
| 6.4 Assess. | 56.921 | 39.038 | 2.126 | 0.030 |  |
| Comp. | 69.474 | 44.183 | 2.473 | 0.012 |  |

**Panel Other**

**Other**
| Task | CV Treated | CV Control | F-statistic | p-value | Emp. share |
|---|---|---|---|---|---|
| Email | 25.590 | 46.810 | 3.346 | 0.009 |  |
| 3.7 Assess. | 31.180 | 32.856 | 1.110 | 0.421 |  |
| Comp. | 44.525 | 52.980 | 1.416 | 0.242 |  |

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
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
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
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp.Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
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
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.672*** | 0.697*** | 0.663*** | 0.672*** | 0.697*** | 0.663*** |
| Treatment (SE) | (0.022) | (0.021) | (0.022) | (0.022) | (0.021) | (0.022) |
| Constant | 0.082*** | 0.061*** | 0.061*** | 0.082*** | 0.061*** | 0.061*** |
| Constant (SE) | (0.015) | (0.015) | (0.015) | (0.015) | (0.015) | (0.015) |
| Observations | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 | 1,041 |
| R2 | 0.468 | 0.507 | 0.466 | 0.468 | 0.507 | 0.466 |
| F Statistic (df = 1; 1039) | 913.439*** | 1,070.277*** | 906.232*** | 913.439*** | 1,070.277*** | 906.232*** |

*Notes:* Note: Replicating Table S1 using survey weights. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use. *p<0.05; **p<0.01; ***p<0.001.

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
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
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

*Notes:* Note: Analysis in Table S1 with added controls. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use. *p<0.05; **p<0.01; ***p<0.001.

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
| Dependent variable: | Email Time (1) | Ass. Time (2) | Comp. Time (3) | Email Score (4) | Ass. Score (5) | Comp. Score (6) |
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

*Notes:* Note: Replication of Table S4 with the cutoff at 50 years instead of 40 years. The second stage is the effect of reported AI use on productivity. The first stage is the effect of treatment assignment on reported AI use. *p<0.05; **p<0.01; ***p<0.001.

### Figure 1 (p. 5) — Stylized within-task skill-based effects

Four different scenarios linking baseline skills and AI use to performance in a given task.

### Figure 2 (p. 5) — Simulated within- and between-task dynamics

Illustrates how within-task effects of AI use are compatible with different between-task dynamics.

| label | value |
|---|---|
| Productivity | 0 |
| Productivity | 25 |
| Productivity | 50 |
| Productivity | 75 |
| Productivity | 100 |

Numbers found on the page: 5/5.

### Figure 3 (p. 13) — LATE of AI use in different tasks

Local average treatment effects estimated using a 2SLS approach.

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

LATE of using generative AI by frequency of generative AI use.

| label | value |
|---|---|
| Seconds over baseline | -150 |
| Seconds over baseline | -100 |
| Seconds over baseline | -50 |
| Seconds over baseline | 0 |
| Seconds over baseline | -200 |
| Seconds over baseline | 50 |
| Points over baseline | 1 |
| Points over baseline | -0.5 |
| Points over baseline | 0.0 |
| Points over baseline | 0.5 |
| Points over baseline | 1.0 |
| Points over baseline | 2 |

Numbers found on the page: 12/12.

### Figure 5 (p. 18) — The time-performance trade-off

Shows the relationship between time spent and performance on a task.

| label | value |
|---|---|
| Predicted score | 1 |
| Predicted score | 2 |
| Predicted score | 3 |
| Predicted score | 4 |
| Predicted score | 5 |
| Frequency | 0 |
| Frequency | 25 |
| Frequency | 50 |
| Frequency | 75 |
| Frequency | 100 |
| Frequency | 150 |
| Time spent (seconds) | 0 |
| Time spent (seconds) | 250 |
| Time spent (seconds) | 500 |
| Time spent (seconds) | 750 |

Numbers found on the page: 15/15.

### Figure 6 (p. 22) — AI use reduces time for completion by similar amounts across socio-demographic groups

LATE of using generative AI on answer quality by socio-demographic characteristics.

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

LATE of using generative AI on answer quality by socio-demographic characteristics.

| label | value |
|---|---|
| Points over baseline | 0.0 |
| Points over baseline | 0.5 |
| Points over baseline | 1.0 |
| Points over baseline | 1.5 |
| Points over baseline | 0.00 |
| Points over baseline | 0.25 |
| Points over baseline | 0.50 |
| Points over baseline | 0.75 |
| Points over baseline | 1.00 |
| Points over baseline | 0 |
| Points over baseline | 1 |
| Points over baseline | 2 |

Numbers found on the page: 12/12.

### Figure S1 (p. 43) — Skill self-assessments

Skill self-assessments.

### Figure S2 (p. 44) — English proficiency

Self-assessed English proficiency of control and treatment groups.

| label | value |
|---|---|
| Percentage | 0% |
| Percentage | 25% |
| Percentage | 50% |
| Percentage | 75% |
| Percentage | 100% |

Numbers found on the page: 5/5.

### Figure S3 (p. 44) — Familiarity of respondents with the tasks

Shows whether respondents perform the task frequently, sometimes, or never.

| label | value |
|---|---|
| Percentage | 0% |
| Percentage | 20% |
| Percentage | 40% |
| Percentage | 60% |

Numbers found on the page: 4/4.

### Figure S4 (p. 45) — Density plots of performance by treatment group

Density plots of performance by treatment and control group.

| label | value |
|---|---|
| Density | 0.0 |
| Density | 0.2 |
| Density | 0.4 |
| Density | 0.6 |
| Density | 0.8 |
| Performance | 1 |
| Performance | 2 |
| Performance | 3 |
| Performance | 4 |
| Performance | 5 |

Numbers found on the page: 10/10.

### Figure S5 (p. 47) — Power Analysis for Realistic Parameters Given Sample Characteristics

Simulated power curves showing the range of detectable interaction effects given sample characteristics.

### Figure S6 (p. 47) — Power Analysis for Hypothetical Larger Sample

Simulated power curves showing statistical power for a hypothetical larger sample.

### Figure S7 (p. 52) — Predicted values by treatment and compliance status

Predicted values calculated from linear probability models interacting treatment dummy with a complier dummy.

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

Schematic depiction of the usefulness of AI in relation to task complexity and ambiguity.

### Numbers stated in the text

- p. 2 ✓ “In the first study of this kind, we recruited a sample of 1,041 working-age UKresidentswithaChatGPTaccountandrandomlyallocatedthemtoatreatmentgroupthatisincentivized” — sample size
- p. 8 ✓ “Most remarkable, however, is the gender gap in ChatGPT use, which amounts to 9 percentage points in the US study and 20 percentage points in the Danish study (Humlum and Vestergaard, 2024; Bick, Blandin and Deming, 2024).” — past research effect size
- p. 9 ✓ “For our pre-registered online experiment, we recruited 1,041 respondents who had ChatGPT accounts through the survey company YouGov.” — sample size
- p. 9 ✓ “The sample was split into a treatment group (N = 504) which was encouraged to use ChatGPT and a control group (N = 537) which was instructed to complete the survey without using ChatGPT.” — sample split
- p. 9 ✓ “The median time to complete the survey was approximately 28 minutes.” — survey duration
- p. 9 ✓ “In addition, we offered a performance-based reward equal to 50% of the participation reward to the top 10% of respondents in each group.” — reward structure
- p. 11 ✓ “First, we evaluated their answers on a five-point scale using GPT-4 and a detailed grading scheme (a detailed documentation of the tasks and grading scheme is provided in Appendix E).” — grading scale
- p. 11 ✓ “To assess the reliability of this approach, two of the authors coded a random subset of 100 answers based on the same grading scheme.” — inter-coder sample
- p. 11 ✓ “Since some respondents spent a large amount of time on a single task, we top-coded the time measure for each task at 900 seconds to avoid obtaining results that are driven by a small number of respondents who likely became distracted.” — data cleaning
- p. 12 ✓ “Predicted time savings range between 101 and 235 seconds (0.54 to 1.04 standard deviations (SD)), while performance increases amount to between 0.65 to 2.14 points (0.61 to 1.45 SD).” — time and performance effects
- p. 12 ✓ “As Table S11 shows, respondents in the control group achieved the highest average scores in the email task (3.1), with successively lower grades in the assessment task (2.4) and the comprehension task (2.0), validating our assessment of task complexity.” — control group average scores
- p. 12 ✓ “However, AI use increased the average score in the — arguably least complicated — email task by 1.26 points (0.92 SD), but boosted scores in the assessment task by only 0.65 points (0.61 SD).” — AI use score effect
- p. 12 ✓ “As expected, the return to AI use was greatest in the comprehension task with 2.14 points (1.45 SD).” — AI use score effect
- p. 15 ✓ “For instance, one field experiment with Kenyan entrepreneurs found that, compared to their pre-treatment performance, access to an AI-powered business mentor improved the revenue and profits of high-performing businesses by about 15%, while reducing those of low-performing businesses by about 8% (Otis et al., 2024).” — past research effect size
- p. 15 ✓ “In the comprehension task, the treatment effect is 30 percent larger for frequent users, erasing the performance differential observed in the control group.” — treatment effect interaction
- p. 15 ✓ “In the assessment task, where AI use improved performance by only 0.61 SD, the time saved amounts to a full 1.04 SD.” — AI use effect
- p. 15 ✓ “Conversely, in the comprehension task, where answer quality improved by 1.45 SD, completion time was only 0.54 SD shorter.” — AI use effect
- p. 18 ✓ “Men, respondents under 40, degree holders, and managers and professionals are between 4 and 9 percentage points more likely to report using ChatGPT at least once per week.” — baseline use rates
- p. 39 ✓ “YouGov asked 34,211 people between 14th April and 4th May 2023 whether they have a ChatGPT account.” — screening sample
- p. 39 ✓ “The study sample is recruited from the 5,350 respondents who stated that they have an account (free or paid).” — recruitment pool
- p. 39 ✓ “– Yes, and I have a paid account (n=865)” — subsample
- p. 39 ✓ “– Yes, and I have a free account (n=4485)” — subsample
- p. 39 ✓ “– Yes, but I used someone else’s account (n=774)” — subsample
- p. 39 ✓ “– No, I have never used ChatGPT (n=28087)” — subsample
- p. 42 ✓ “based on which we created a dummy for respondents who used a mobile device (approximately 70% of the sample).” — mobile device users
- p. 42 ✓ “Self-reported AI uptake indeed tends to be slightly lower among users of mobile devices, by about 10 percentage points in the control group and by up to 7 percentage points in the treatment group.” — compliance by device
- p. 46 ✓ “We apply the conventional threshold of 80 percent power and a significance level of 0.05.” — power analysis assumptions
- p. 46 ✓ “We perform 1000 simulations for each of the 216 combinations of parameters.” — simulation parameters
- p. 46 ✓ “Figure S6 shows that even with 4000 participants, we would not find these effects to be statistically significant at the 5 percent level and with 80 percent power.” — power analysis inference
- p. 51 ✓ “well over 90% in the control group state for each task that they did not use AI, and between two thirds and three quarters of respondents in the treatment group report that they did” — compliance rates
- p. 51 ✓ “The low performance of the few non-compliers in the control group (between 30 and 41 individuals) is likely due to a number of inattentive respondents who exerted low effort on the tasks and selected random answers to the self-report question.” — non-complier sample size
- p. 52 ✓ “In accordance with the maximum word limit, we randomly selected 40 answers for the email task, 100 answers for the assessment task, and 35 answers for the comprehension task.” — AI detection sample
- p. 53 ✓ “In the control group, over 600 answers to the assessment task and 210 answers to the comprehension task, the algorithm found no evidence of AI use.” — AI detection results

## c. The estimates mapped to the estimands

### E1 — In T1, T_AI versus C on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI | 2SLS LATE without controls |  |  |  |  |  |  | 1041 | -134.010*** | -134.01 | regression_coefficient | seconds | 14.548 |  |  | *** |  |  | p. 34 ✓ “-134.010*** \| (14.548)” | p. 12 ✓ “Predicted time savings range between 101 and 235 seconds” |

*Why E1_main is the main estimate:* This represents the main specification using 2SLS LATE estimation, as stated in the results section.

### E2 — In T1, T_AI versus C on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI | 2SLS LATE without controls |  |  |  |  |  |  | 1041 | 1.262*** | 1.262 | regression_coefficient | points | 0.122 |  |  | *** |  |  | p. 34 ✓ “1.262*** \| (0.122)” | p. 12 ✓ “AI use increased the average score in the — arguably least complicated — email task by 1.26 points” |

*Why E2_main is the main estimate:* This represents the main specification using 2SLS LATE estimation, as stated in the results section.

### E3 — In T1, T_AI versus C on O1, for full sample

*No estimate mapped.*

### E4 — In T1, T_AI versus C on O2, for full sample

*No estimate mapped.*

### E5 — In T1, T_AI versus C on O1, for full sample

*No estimate mapped.*

### E6 — In T1, T_AI versus C on O2, for full sample

*No estimate mapped.*

### E7 — In T1, T_AI versus C on O1, for Frequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Figure 4, panel Email, row Frequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 17 ✓ “Infrequent, treated” | p. 15 ✓ “frequent users moreover experienced no greater performance boost than infrequent users.” |

*Why E7_main is the main estimate:* Main specification showing LATE by frequent user subgroup

### E8 — In T1, T_AI versus C on O2, for Frequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Figure 4, panel Email, row Frequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 17 ✓ “Infrequent, treated” |  |

*Why E8_main is the main estimate:* Main specification showing LATE by frequent user subgroup

### E9 — In T1, T_AI versus C on O1, for Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Figure 4, panel Email, row Infrequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 17 ✗ “Email \| Infrequent, treated” |  |

*Why E9_main is the main estimate:* Main specification showing LATE by infrequent user subgroup

### E10 — In T1, T_AI versus C on O2, for Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Figure 4, panel Email, row Infrequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 17 ✗ “Email \| Infrequent, treated” |  |

*Why E10_main is the main estimate:* Main specification showing LATE by infrequent user subgroup

### E11 — In T1, T_AI versus C on O1, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user | 2SLS LATE interaction with frequency of use |  |  |  |  |  |  | 1041 | 17.484 | 17.484 | interaction | seconds | 32.306 |  |  |  |  |  | p. 34 ✓ “17.484 \| (32.306)” |  |

*Why E11_main is the main estimate:* The interaction coefficient is the primary estimate for subgroup differences as discussed in the text.

### E12 — In T1, T_AI versus C on O2, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user | 2SLS LATE interaction with frequency of use |  |  |  |  |  |  | 1041 | 0.006 | 0.006 | interaction | points | 0.27 |  |  |  |  |  | p. 34 ✓ “0.006 \| (0.270)” |  |

*Why E12_main is the main estimate:* The interaction coefficient is the primary estimate for subgroup differences as discussed in the text.

### E13 — In T1, T_AI versus C on O1, for Frequent vs Infrequent AI user

*No estimate mapped.*

### E14 — In T1, T_AI versus C on O2, for Frequent vs Infrequent AI user

*No estimate mapped.*

### E15 — In T1, T_AI versus C on O1, for Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Figure 6, panel A: Sex, row Female, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Email \| Female, treated” | p. 19 ✓ “While men who used AI experienced a greater reduction in time spent in all tasks compared to the control group” |

*Why E15_main is the main estimate:* Main specification showing LATE by sex subgroup

### E16 — In T1, T_AI versus C on O2, for Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Figure 7, panel A: Sex, row Female, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Email \| Female, treated” |  |

*Why E16_main is the main estimate:* Main specification showing LATE by sex subgroup

### E17 — In T1, T_AI versus C on O1, for Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Figure 6, panel A: Sex, row Male, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Email \| Male, treated” |  |

*Why E17_main is the main estimate:* Main specification showing LATE by sex subgroup

### E18 — In T1, T_AI versus C on O2, for Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Figure 7, panel A: Sex, row Male, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Email \| Male, treated” |  |

*Why E18_main is the main estimate:* Main specification showing LATE by sex subgroup

### E19 — In T1, T_AI versus C on O1, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female | 2SLS LATE interaction with Sex |  |  |  |  |  |  | 1041 | 23.157 | 23.157 | interaction | seconds | 30.79 |  |  |  |  |  | p. 35 ✓ “23.157 \| (30.790)” | p. 19 ✓ “the difference in differences is never statistically significant.” |

*Why E19_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E20 — In T1, T_AI versus C on O2, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female | 2SLS LATE interaction with Sex |  |  |  |  |  |  | 1041 | -0.441 | -0.441 | interaction | points | 0.26 |  |  |  |  |  | p. 35 ✓ “-0.441 \| (0.260)” |  |

*Why E20_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E21 — In T1, T_AI versus C on O1, for Female vs Male

*No estimate mapped.*

### E22 — In T1, T_AI versus C on O2, for Female vs Male

*No estimate mapped.*

### E23 — In T1, T_AI versus C on O1, for Under 40

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Figure 6, panel B: Age, row Under 40, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✓ “Email \| Under 40, treated” | p. 19 ✓ “both age groups become significantly more productive on all three tasks when using ChatGPT.” |

*Why E23_main is the main estimate:* Main specification showing LATE by age subgroup

### E24 — In T1, T_AI versus C on O2, for Under 40

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Figure 7, panel B: Age, row Under 40, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✓ “Email \| Under 40, treated” |  |

*Why E24_main is the main estimate:* Main specification showing LATE by age subgroup

### E25 — In T1, T_AI versus C on O1, for 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Figure 6, panel B: Age, row 40+, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✓ “Email \| 40+, treated” |  |

*Why E25_main is the main estimate:* Main specification showing LATE by age subgroup

### E26 — In T1, T_AI versus C on O2, for 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Figure 7, panel B: Age, row 40+, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✓ “Email \| 40+, treated” |  |

*Why E26_main is the main estimate:* Main specification showing LATE by age subgroup

### E27 — In T1, T_AI versus C on O1, for Under 40 vs 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 | 2SLS LATE interaction with Age |  |  |  |  |  |  | 1041 | 36.034 | 36.034 | interaction | seconds | 29.264 |  |  |  |  |  | p. 36 ✓ “36.034 \| (29.264)” | p. 19 ✗ “neither for time spent nor for grades achieved do we find significant interaction effects” |

*Why E27_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E28 — In T1, T_AI versus C on O2, for Under 40 vs 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 | 2SLS LATE interaction with Age |  |  |  |  |  |  | 1041 | 0.079 | 0.079 | interaction | points | 0.246 |  |  |  |  |  | p. 36 ✓ “0.079 \| (0.246)” |  |

*Why E28_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E29 — In T1, T_AI versus C on O1, for Under 50 vs 50Plus

*No estimate mapped.*

### E30 — In T1, T_AI versus C on O2, for Under 50 vs 50Plus

*No estimate mapped.*

### E31 — In T1, T_AI versus C on O1, for Under 50 vs 50Plus

*No estimate mapped.*

### E32 — In T1, T_AI versus C on O2, for Under 50 vs 50Plus

*No estimate mapped.*

### E33 — In T1, T_AI versus C on O1, for Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Figure 6, panel C: Education, row Degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Email \| Degree, treated” | p. 20 ✓ “AI use improves scores and reduces completion times in both education groups by approximately the same amount” |

*Why E33_main is the main estimate:* Main specification showing LATE by degree subgroup

### E34 — In T1, T_AI versus C on O2, for Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Figure 7, panel C: Education, row Degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Email \| Degree, treated” |  |

*Why E34_main is the main estimate:* Main specification showing LATE by degree subgroup

### E35 — In T1, T_AI versus C on O1, for No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Figure 6, panel C: Education, row No degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Email \| No degree, treated” |  |

*Why E35_main is the main estimate:* Main specification showing LATE by no degree subgroup

### E36 — In T1, T_AI versus C on O2, for No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Figure 7, panel C: Education, row No degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Email \| No degree, treated” |  |

*Why E36_main is the main estimate:* Main specification showing LATE by no degree subgroup

### E37 — In T1, T_AI versus C on O1, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree | 2SLS LATE interaction with Education |  |  |  |  |  |  | 1027 | -11.028 | -11.028 | interaction | seconds | 36.303 |  |  |  |  |  | p. 37 ✓ “-11.028 \| (36.303)” | p. 20 ✓ “The difference in differences is statistically insignificant in all cases.” |

*Why E37_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E38 — In T1, T_AI versus C on O2, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree | 2SLS LATE interaction with Education |  |  |  |  |  |  | 1027 | 0.215 | 0.215 | interaction | points | 0.303 |  |  |  |  |  | p. 37 ✓ “0.215 \| (0.303)” |  |

*Why E38_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E39 — In T1, T_AI versus C on O1, for Degree vs No degree

*No estimate mapped.*

### E40 — In T1, T_AI versus C on O2, for Degree vs No degree

*No estimate mapped.*

### E41 — In T1, T_AI versus C on O1, for Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_main | main | Figure 6, panel D: Occupation, row Professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✓ “Non−professional, treated” | p. 20 ✓ “the treatment only leads to a statistically insignificant reduction in the performance differential” |

*Why E41_main is the main estimate:* Main specification showing LATE by professional subgroup

### E42 — In T1, T_AI versus C on O2, for Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_main | main | Figure 7, panel D: Occupation, row Professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✓ “Non−professional, treated” |  |

*Why E42_main is the main estimate:* Main specification showing LATE by professional subgroup

### E43 — In T1, T_AI versus C on O1, for Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_main | main | Figure 6, panel D: Occupation, row Non-professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✓ “control Non−professional, treated” |  |

*Why E43_main is the main estimate:* Main specification showing LATE by non-professional subgroup

### E44 — In T1, T_AI versus C on O2, for Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_main | main | Figure 7, panel D: Occupation, row Non-professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✓ “control Non−professional, treated” |  |

*Why E44_main is the main estimate:* Main specification showing LATE by non-professional subgroup

### E45 — In T1, T_AI versus C on O1, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_main | main | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional | 2SLS LATE interaction with Occupation |  |  |  |  |  |  | 1041 | -4.803 | -4.803 | interaction | seconds | 31.667 |  |  |  |  |  | p. 38 ✓ “-4.803 \| (31.667)” | p. 20 ✓ “There are no significant occupational differences in time spent, nor differential treatment effects.” |

*Why E45_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E46 — In T1, T_AI versus C on O2, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_main | main | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional | 2SLS LATE interaction with Occupation |  |  |  |  |  |  | 1041 | -0.095 | -0.095 | interaction | points | 0.266 |  |  |  |  |  | p. 38 ✓ “-0.095 \| (0.266)” |  |

*Why E46_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E47 — In T1, T_AI versus C on O1, for Professional vs Non-professional

*No estimate mapped.*

### E48 — In T1, T_AI versus C on O2, for Professional vs Non-professional

*No estimate mapped.*

### E49 — In T2, T_AI versus C on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_main | main | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI | 2SLS LATE without controls |  |  |  |  |  |  | 1041 | -234.902*** | -234.902 | regression_coefficient | seconds | 18.99 |  |  | *** |  |  | p. 34 ✓ “-234.902*** \| (18.990)” |  |

*Why E49_main is the main estimate:* This represents the main specification using 2SLS LATE estimation, as stated in the results section.

### E50 — In T2, T_AI versus C on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_main | main | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI | 2SLS LATE without controls |  |  |  |  |  |  | 1041 | 0.645*** | 0.645 | regression_coefficient | points | 0.095 |  |  | *** |  |  | p. 34 ✓ “0.645*** \| (0.095)” | p. 12 ✓ “boosted scores in the assessment task by only 0.65 points” |

*Why E50_main is the main estimate:* This represents the main specification using 2SLS LATE estimation, as stated in the results section.

### E51 — In T2, T_AI versus C on O1, for full sample

*No estimate mapped.*

### E52 — In T2, T_AI versus C on O2, for full sample

*No estimate mapped.*

### E53 — In T2, T_AI versus C on O1, for full sample

*No estimate mapped.*

### E54 — In T2, T_AI versus C on O2, for full sample

*No estimate mapped.*

### E55 — In T2, T_AI versus C on O1, for Frequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E55_main | main | Figure 4, panel Assessment, row Frequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 17 ✗ “Assessment \| Frequent, treated” |  |

*Why E55_main is the main estimate:* Main specification showing LATE by frequent user subgroup

### E56 — In T2, T_AI versus C on O2, for Frequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E56_main | main | Figure 4, panel Assessment, row Frequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 17 ✗ “Assessment \| Frequent, treated” | p. 15 ✓ “In the assessment task, the LATE for frequent users is more than double that for infrequent users” |

*Why E56_main is the main estimate:* Main specification showing LATE by frequent user subgroup

### E57 — In T2, T_AI versus C on O1, for Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_main | main | Figure 4, panel Assessment, row Infrequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 17 ✗ “Assessment \| Infrequent, treated” |  |

*Why E57_main is the main estimate:* Main specification showing LATE by infrequent user subgroup

### E58 — In T2, T_AI versus C on O2, for Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_main | main | Figure 4, panel Assessment, row Infrequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 17 ✗ “Assessment \| Infrequent, treated” |  |

*Why E58_main is the main estimate:* Main specification showing LATE by infrequent user subgroup

### E59 — In T2, T_AI versus C on O1, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E59_main | main | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user | 2SLS LATE interaction with frequency of use |  |  |  |  |  |  | 1041 | -19.931 | -19.931 | interaction | seconds | 42.51 |  |  |  |  |  | p. 34 ✓ “-19.931 \| (42.510)” |  |

*Why E59_main is the main estimate:* The interaction coefficient is the primary estimate for subgroup differences as discussed in the text.

### E60 — In T2, T_AI versus C on O2, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_main | main | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user | 2SLS LATE interaction with frequency of use |  |  |  |  |  |  | 1041 | 0.623** | 0.623 | interaction | points | 0.214 |  |  | ** |  |  | p. 34 ✓ “0.623** \| (0.214)” |  |

*Why E60_main is the main estimate:* The interaction coefficient is the primary estimate for subgroup differences as discussed in the text.

### E61 — In T2, T_AI versus C on O1, for Frequent vs Infrequent AI user

*No estimate mapped.*

### E62 — In T2, T_AI versus C on O2, for Frequent vs Infrequent AI user

*No estimate mapped.*

### E63 — In T2, T_AI versus C on O1, for Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E63_main | main | Figure 6, panel A: Sex, row Female, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Assessment \| Female, treated” |  |

*Why E63_main is the main estimate:* Main specification showing LATE by sex subgroup

### E64 — In T2, T_AI versus C on O2, for Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_main | main | Figure 7, panel A: Sex, row Female, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Assessment \| Female, treated” |  |

*Why E64_main is the main estimate:* Main specification showing LATE by sex subgroup

### E65 — In T2, T_AI versus C on O1, for Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_main | main | Figure 6, panel A: Sex, row Male, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Assessment \| Male, treated” |  |

*Why E65_main is the main estimate:* Main specification showing LATE by sex subgroup

### E66 — In T2, T_AI versus C on O2, for Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_main | main | Figure 7, panel A: Sex, row Male, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Assessment \| Male, treated” |  |

*Why E66_main is the main estimate:* Main specification showing LATE by sex subgroup

### E67 — In T2, T_AI versus C on O1, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E67_main | main | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female | 2SLS LATE interaction with Sex |  |  |  |  |  |  | 1041 | 33.796 | 33.796 | interaction | seconds | 41.507 |  |  |  |  |  | p. 35 ✓ “33.796 \| (41.507)” |  |

*Why E67_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E68 — In T2, T_AI versus C on O2, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E68_main | main | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female | 2SLS LATE interaction with Sex |  |  |  |  |  |  | 1041 | -0.045 | -0.045 | interaction | points | 0.208 |  |  |  |  |  | p. 35 ✓ “-0.045 \| (0.208)” |  |

*Why E68_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E69 — In T2, T_AI versus C on O1, for Female vs Male

*No estimate mapped.*

### E70 — In T2, T_AI versus C on O2, for Female vs Male

*No estimate mapped.*

### E71 — In T2, T_AI versus C on O1, for Under 40

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_main | main | Figure 6, panel B: Age, row Under 40, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✓ “Assessment \| Under 40, treated” |  |

*Why E71_main is the main estimate:* Main specification showing LATE by age subgroup

### E72 — In T2, T_AI versus C on O2, for Under 40

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E72_main | main | Figure 7, panel B: Age, row Under 40, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✓ “Assessment \| Under 40, treated” |  |

*Why E72_main is the main estimate:* Main specification showing LATE by age subgroup

### E73 — In T2, T_AI versus C on O1, for 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_main | main | Figure 6, panel B: Age, row 40+, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✓ “Assessment \| 40+, treated” |  |

*Why E73_main is the main estimate:* Main specification showing LATE by age subgroup

### E74 — In T2, T_AI versus C on O2, for 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E74_main | main | Figure 7, panel B: Age, row 40+, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✓ “Assessment \| 40+, treated” |  |

*Why E74_main is the main estimate:* Main specification showing LATE by age subgroup

### E75 — In T2, T_AI versus C on O1, for Under 40 vs 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E75_main | main | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 | 2SLS LATE interaction with Age |  |  |  |  |  |  | 1041 | 61.717 | 61.717 | interaction | seconds | 38.146 |  |  |  |  |  | p. 36 ✓ “61.717 \| (38.146)” |  |

*Why E75_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E76 — In T2, T_AI versus C on O2, for Under 40 vs 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E76_main | main | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 | 2SLS LATE interaction with Age |  |  |  |  |  |  | 1041 | -0.010 | -0.01 | interaction | points | 0.19 |  |  |  |  |  | p. 36 ✓ “-0.010 \| (0.190)” |  |

*Why E76_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E77 — In T2, T_AI versus C on O1, for Under 50 vs 50Plus

*No estimate mapped.*

### E78 — In T2, T_AI versus C on O2, for Under 50 vs 50Plus

*No estimate mapped.*

### E79 — In T2, T_AI versus C on O1, for Under 50 vs 50Plus

*No estimate mapped.*

### E80 — In T2, T_AI versus C on O2, for Under 50 vs 50Plus

*No estimate mapped.*

### E81 — In T2, T_AI versus C on O1, for Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81_main | main | Figure 6, panel C: Education, row Degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Assessment \| Degree, treated” |  |

*Why E81_main is the main estimate:* Main specification showing LATE by degree subgroup

### E82 — In T2, T_AI versus C on O2, for Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E82_main | main | Figure 7, panel C: Education, row Degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Assessment \| Degree, treated” |  |

*Why E82_main is the main estimate:* Main specification showing LATE by degree subgroup

### E83 — In T2, T_AI versus C on O1, for No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E83_main | main | Figure 6, panel C: Education, row No degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Assessment \| No degree, treated” |  |

*Why E83_main is the main estimate:* Main specification showing LATE by no degree subgroup

### E84 — In T2, T_AI versus C on O2, for No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E84_main | main | Figure 7, panel C: Education, row No degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Assessment \| No degree, treated” |  |

*Why E84_main is the main estimate:* Main specification showing LATE by no degree subgroup

### E85 — In T2, T_AI versus C on O1, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E85_main | main | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree | 2SLS LATE interaction with Education |  |  |  |  |  |  | 1027 | -55.758 | -55.758 | interaction | seconds | 46.408 |  |  |  |  |  | p. 37 ✓ “-55.758 \| (46.408)” |  |

*Why E85_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E86 — In T2, T_AI versus C on O2, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E86_main | main | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree | 2SLS LATE interaction with Education |  |  |  |  |  |  | 1027 | 0.037 | 0.037 | interaction | points | 0.232 |  |  |  |  |  | p. 37 ✓ “0.037 \| (0.232)” |  |

*Why E86_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E87 — In T2, T_AI versus C on O1, for Degree vs No degree

*No estimate mapped.*

### E88 — In T2, T_AI versus C on O2, for Degree vs No degree

*No estimate mapped.*

### E89 — In T2, T_AI versus C on O1, for Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E89_main | main | Figure 6, panel D: Occupation, row Professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Assessment \| Professional, treated” |  |

*Why E89_main is the main estimate:* Main specification showing LATE by professional subgroup

### E90 — In T2, T_AI versus C on O2, for Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E90_main | main | Figure 7, panel D: Occupation, row Professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Assessment \| Professional, treated” |  |

*Why E90_main is the main estimate:* Main specification showing LATE by professional subgroup

### E91 — In T2, T_AI versus C on O1, for Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_main | main | Figure 6, panel D: Occupation, row Non-professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Assessment \| Non-professional, treated” |  |

*Why E91_main is the main estimate:* Main specification showing LATE by non-professional subgroup

### E92 — In T2, T_AI versus C on O2, for Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_main | main | Figure 7, panel D: Occupation, row Non-professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Assessment \| Non-professional, treated” |  |

*Why E92_main is the main estimate:* Main specification showing LATE by non-professional subgroup

### E93 — In T2, T_AI versus C on O1, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E93_main | main | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional | 2SLS LATE interaction with Occupation |  |  |  |  |  |  | 1041 | -43.670 | -43.67 | interaction | seconds | 41.413 |  |  |  |  |  | p. 38 ✓ “-43.670 \| (41.413)” |  |

*Why E93_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E94 — In T2, T_AI versus C on O2, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E94_main | main | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional | 2SLS LATE interaction with Occupation |  |  |  |  |  |  | 1041 | 0.050 | 0.05 | interaction | points | 0.206 |  |  |  |  |  | p. 38 ✓ “0.050 \| (0.206)” |  |

*Why E94_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E95 — In T2, T_AI versus C on O1, for Professional vs Non-professional

*No estimate mapped.*

### E96 — In T2, T_AI versus C on O2, for Professional vs Non-professional

*No estimate mapped.*

### E97 — In T3, T_AI versus C on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E97_main | main | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI | 2SLS LATE without controls |  |  |  |  |  |  | 1041 | -101.230*** | -101.23 | regression_coefficient | seconds | 17.993 |  |  | *** |  |  | p. 34 ✓ “-101.230*** \| (17.993)” |  |

*Why E97_main is the main estimate:* This represents the main specification using 2SLS LATE estimation, as stated in the results section.

### E98 — In T3, T_AI versus C on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E98_main | main | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI | 2SLS LATE without controls |  |  |  |  |  |  | 1041 | 2.137*** | 2.137 | regression_coefficient | points | 0.117 |  |  | *** |  |  | p. 34 ✓ “2.137*** \| (0.117)” | p. 12 ✓ “As expected, the return to AI use was greatest in the comprehension task with 2.14 points” |

*Why E98_main is the main estimate:* This represents the main specification using 2SLS LATE estimation, as stated in the results section.

### E99 — In T3, T_AI versus C on O1, for full sample

*No estimate mapped.*

### E100 — In T3, T_AI versus C on O2, for full sample

*No estimate mapped.*

### E101 — In T3, T_AI versus C on O1, for full sample

*No estimate mapped.*

### E102 — In T3, T_AI versus C on O2, for full sample

*No estimate mapped.*

### E103 — In T3, T_AI versus C on O1, for Frequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E103_main | main | Figure 4, panel Comprehension, row Frequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 17 ✗ “Comprehension \| Frequent, treated” |  |

*Why E103_main is the main estimate:* Main specification showing LATE by frequent user subgroup

### E104 — In T3, T_AI versus C on O2, for Frequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E104_main | main | Figure 4, panel Comprehension, row Frequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 17 ✗ “Comprehension \| Frequent, treated” | p. 15 ✓ “In the comprehension task, the treatment effect is 30 percent larger for frequent users” |

*Why E104_main is the main estimate:* Main specification showing LATE by frequent user subgroup

### E105 — In T3, T_AI versus C on O1, for Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E105_main | main | Figure 4, panel Comprehension, row Infrequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 17 ✗ “Comprehension \| Infrequent, treated” |  |

*Why E105_main is the main estimate:* Main specification showing LATE by infrequent user subgroup

### E106 — In T3, T_AI versus C on O2, for Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E106_main | main | Figure 4, panel Comprehension, row Infrequent, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 17 ✗ “Comprehension \| Infrequent, treated” |  |

*Why E106_main is the main estimate:* Main specification showing LATE by infrequent user subgroup

### E107 — In T3, T_AI versus C on O1, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E107_main | main | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user | 2SLS LATE interaction with frequency of use |  |  |  |  |  |  | 1041 | -17.493 | -17.493 | interaction | seconds | 40.234 |  |  |  |  |  | p. 34 ✓ “-17.493 \| (40.234)” |  |

*Why E107_main is the main estimate:* The interaction coefficient is the primary estimate for subgroup differences as discussed in the text.

### E108 — In T3, T_AI versus C on O2, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E108_main | main | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user | 2SLS LATE interaction with frequency of use |  |  |  |  |  |  | 1041 | 0.596* | 0.596 | interaction | points | 0.263 |  |  | * |  |  | p. 34 ✓ “0.596* \| (0.263)” |  |

*Why E108_main is the main estimate:* The interaction coefficient is the primary estimate for subgroup differences as discussed in the text.

### E109 — In T3, T_AI versus C on O1, for Frequent vs Infrequent AI user

*No estimate mapped.*

### E110 — In T3, T_AI versus C on O2, for Frequent vs Infrequent AI user

*No estimate mapped.*

### E111 — In T3, T_AI versus C on O1, for Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E111_main | main | Figure 6, panel A: Sex, row Female, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✓ “Comprehension Female, control Male, treated” |  |

*Why E111_main is the main estimate:* Main specification showing LATE by sex subgroup

### E112 — In T3, T_AI versus C on O2, for Female

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E112_main | main | Figure 7, panel A: Sex, row Female, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✓ “Comprehension Female, control Male, treated” |  |

*Why E112_main is the main estimate:* Main specification showing LATE by sex subgroup

### E113 — In T3, T_AI versus C on O1, for Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E113_main | main | Figure 6, panel A: Sex, row Male, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Comprehension \| Male, treated” |  |

*Why E113_main is the main estimate:* Main specification showing LATE by sex subgroup

### E114 — In T3, T_AI versus C on O2, for Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E114_main | main | Figure 7, panel A: Sex, row Male, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Comprehension \| Male, treated” |  |

*Why E114_main is the main estimate:* Main specification showing LATE by sex subgroup

### E115 — In T3, T_AI versus C on O1, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E115_main | main | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female | 2SLS LATE interaction with Sex |  |  |  |  |  |  | 1041 | 64.484 | 64.484 | interaction | seconds | 38.598 |  |  |  |  |  | p. 35 ✓ “64.484 \| (38.598)” |  |

*Why E115_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E116 — In T3, T_AI versus C on O2, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E116_main | main | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female | 2SLS LATE interaction with Sex |  |  |  |  |  |  | 1041 | 0.137 | 0.137 | interaction | points | 0.25 |  |  |  |  |  | p. 35 ✓ “0.137 \| (0.250)” |  |

*Why E116_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E117 — In T3, T_AI versus C on O1, for Female vs Male

*No estimate mapped.*

### E118 — In T3, T_AI versus C on O2, for Female vs Male

*No estimate mapped.*

### E119 — In T3, T_AI versus C on O1, for Under 40

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E119_main | main | Figure 6, panel B: Age, row Under 40, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✓ “Comprehension \| Under 40, treated” |  |

*Why E119_main is the main estimate:* Main specification showing LATE by age subgroup

### E120 — In T3, T_AI versus C on O2, for Under 40

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E120_main | main | Figure 7, panel B: Age, row Under 40, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✓ “Comprehension \| Under 40, treated” |  |

*Why E120_main is the main estimate:* Main specification showing LATE by age subgroup

### E121 — In T3, T_AI versus C on O1, for 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E121_main | main | Figure 6, panel B: Age, row 40+, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 41 ✓ “comprehension task. This” |  |

*Why E121_main is the main estimate:* Main specification showing LATE by age subgroup

### E122 — In T3, T_AI versus C on O2, for 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E122_main | main | Figure 7, panel B: Age, row 40+, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 41 ✓ “comprehension task. This” |  |

*Why E122_main is the main estimate:* Main specification showing LATE by age subgroup

### E123 — In T3, T_AI versus C on O1, for Under 40 vs 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E123_main | main | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 | 2SLS LATE interaction with Age |  |  |  |  |  |  | 1041 | 3.525 | 3.525 | interaction | seconds | 36.502 |  |  |  |  |  | p. 36 ✓ “3.525 \| (36.502)” |  |

*Why E123_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E124 — In T3, T_AI versus C on O2, for Under 40 vs 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E124_main | main | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 | 2SLS LATE interaction with Age |  |  |  |  |  |  | 1041 | -0.229 | -0.229 | interaction | points | 0.236 |  |  |  |  |  | p. 36 ✓ “-0.229 \| (0.236)” |  |

*Why E124_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E125 — In T3, T_AI versus C on O1, for Under 50 vs 50Plus

*No estimate mapped.*

### E126 — In T3, T_AI versus C on O2, for Under 50 vs 50Plus

*No estimate mapped.*

### E127 — In T3, T_AI versus C on O1, for Under 50 vs 50Plus

*No estimate mapped.*

### E128 — In T3, T_AI versus C on O2, for Under 50 vs 50Plus

*No estimate mapped.*

### E129 — In T3, T_AI versus C on O1, for Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E129_main | main | Figure 6, panel C: Education, row Degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Comprehension \| Degree, treated” |  |

*Why E129_main is the main estimate:* Main specification showing LATE by degree subgroup

### E130 — In T3, T_AI versus C on O2, for Degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E130_main | main | Figure 7, panel C: Education, row Degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Comprehension \| Degree, treated” |  |

*Why E130_main is the main estimate:* Main specification showing LATE by degree subgroup

### E131 — In T3, T_AI versus C on O1, for No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E131_main | main | Figure 6, panel C: Education, row No degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Comprehension \| No degree, treated” |  |

*Why E131_main is the main estimate:* Main specification showing LATE by no degree subgroup

### E132 — In T3, T_AI versus C on O2, for No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E132_main | main | Figure 7, panel C: Education, row No degree, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Comprehension \| No degree, treated” |  |

*Why E132_main is the main estimate:* Main specification showing LATE by no degree subgroup

### E133 — In T3, T_AI versus C on O1, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E133_main | main | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree | 2SLS LATE interaction with Education |  |  |  |  |  |  | 1027 | -14.318 | -14.318 | interaction | seconds | 47.327 |  |  |  |  |  | p. 37 ✓ “-14.318 \| (47.327)” |  |

*Why E133_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E134 — In T3, T_AI versus C on O2, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E134_main | main | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree | 2SLS LATE interaction with Education |  |  |  |  |  |  | 1027 | -0.122 | -0.122 | interaction | points | 0.305 |  |  |  |  |  | p. 37 ✓ “-0.122 \| (0.305)” |  |

*Why E134_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E135 — In T3, T_AI versus C on O1, for Degree vs No degree

*No estimate mapped.*

### E136 — In T3, T_AI versus C on O2, for Degree vs No degree

*No estimate mapped.*

### E137 — In T3, T_AI versus C on O1, for Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E137_main | main | Figure 6, panel D: Occupation, row Professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✓ “Comprehension Professional, control” |  |

*Why E137_main is the main estimate:* Main specification showing LATE by professional subgroup

### E138 — In T3, T_AI versus C on O2, for Professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E138_main | main | Figure 7, panel D: Occupation, row Professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✓ “Comprehension Professional, control” |  |

*Why E138_main is the main estimate:* Main specification showing LATE by professional subgroup

### E139 — In T3, T_AI versus C on O1, for Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E139_main | main | Figure 6, panel D: Occupation, row Non-professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | seconds |  |  |  |  |  |  | p. 22 ✗ “Comprehension \| Non-professional, treated” |  |

*Why E139_main is the main estimate:* Main specification showing LATE by non-professional subgroup

### E140 — In T3, T_AI versus C on O2, for Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E140_main | main | Figure 7, panel D: Occupation, row Non-professional, treated | 2SLS LATE subgroup |  |  |  |  |  |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 23 ✗ “Comprehension \| Non-professional, treated” |  |

*Why E140_main is the main estimate:* Main specification showing LATE by non-professional subgroup

### E141 — In T3, T_AI versus C on O1, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E141_main | main | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional | 2SLS LATE interaction with Occupation |  |  |  |  |  |  | 1041 | 12.397 | 12.397 | interaction | seconds | 37.703 |  |  |  |  |  | p. 38 ✓ “12.397 \| (37.703)” |  |

*Why E141_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E142 — In T3, T_AI versus C on O2, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E142_main | main | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional | 2SLS LATE interaction with Occupation |  |  |  |  |  |  | 1041 | -0.048 | -0.048 | interaction | points | 0.243 |  |  |  |  |  | p. 38 ✓ “-0.048 \| (0.243)” |  |

*Why E142_main is the main estimate:* Interaction coefficient is the primary estimate for subgroup differences

### E143 — In T3, T_AI versus C on O1, for Professional vs Non-professional

*No estimate mapped.*

### E144 — In T3, T_AI versus C on O2, for Professional vs Non-professional

*No estimate mapped.*

### E145 — In T1, T_AI versus C on O4, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E145_main | main | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment | First stage ITT on compliance |  |  |  |  |  |  | 1041 | 0.666*** | 0.666 | regression_coefficient | probability | 0.022 |  |  | *** |  |  | p. 34 ✓ “0.666*** \| (0.022)” | p. 51 ✓ “between two thirds and three quarters of respondents in the treatment group report that they did” |

*Why E145_main is the main estimate:* This represents the main first stage effect of treatment assignment on AI use as reported.

### E146 — In T1, T_AI versus C on O4, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E146_main | main | Table S2, panel Panel B: First stage, col Email Time (1), row Treatment × Frequent AI user | First stage ITT interaction with frequency |  |  |  |  |  |  | 1041 | 0.077 | 0.077 | interaction | probability | 0.047 |  |  |  |  |  | p. 34 ✓ “0.077 \| (0.047)” |  |

*Why E146_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E147 — In T1, T_AI versus C on O4, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E147_main | main | Table S3, panel Panel B: First stage, col Email Time (1), row Treatment × Female | First stage ITT interaction with Sex |  |  |  |  |  |  | 1041 | 0.021 | 0.021 | interaction | probability | 0.048 |  |  |  |  |  | p. 35 ✓ “0.021 \| (0.048)” |  |

*Why E147_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E148 — In T1, T_AI versus C on O4, for Under 40 vs 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E148_main | main | Table S4, panel Panel B: First stage, col Email Time (1), row Treatment × Under 40 | First stage ITT interaction with Age |  |  |  |  |  |  | 1041 | 0.054 | 0.054 | interaction | probability | 0.044 |  |  |  |  |  | p. 36 ✓ “0.054 \| (0.044)” |  |

*Why E148_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E149 — In T1, T_AI versus C on O4, for Under 50 vs 50Plus

*No estimate mapped.*

### E150 — In T1, T_AI versus C on O4, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E150_main | main | Table S5, panel Panel B: First stage, col Email Time (1), row Treatment × Degree | First stage ITT interaction with Education |  |  |  |  |  |  | 1027 | 0.002 | 0.002 | interaction | probability | 0.055 |  |  |  |  |  | p. 37 ✓ “0.002 \| (0.055)” |  |

*Why E150_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E151 — In T1, T_AI versus C on O4, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E151_main | main | Table S6, panel Panel B: First stage, col Email Time (1), row Treatment × Professional | First stage ITT interaction with Occupation |  |  |  |  |  |  | 1041 | 0.033 | 0.033 | interaction | probability | 0.048 |  |  |  |  |  | p. 38 ✓ “0.033 \| (0.048)” |  |

*Why E151_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E152 — In T2, T_AI versus C on O4, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E152_main | main | Table S1, panel Panel B: First stage, col Ass. Time (2), row Treatment | First stage ITT on compliance |  |  |  |  |  |  | 1041 | 0.668*** | 0.668 | regression_coefficient | probability | 0.022 |  |  | *** |  |  | p. 34 ✓ “0.668*** \| (0.022)” |  |

*Why E152_main is the main estimate:* This represents the main first stage effect of treatment assignment on AI use as reported.

### E153 — In T2, T_AI versus C on O4, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E153_main | main | Table S2, panel Panel B: First stage, col Ass. Time (2), row Treatment × Frequent AI user | First stage ITT interaction with frequency |  |  |  |  |  |  | 1041 | 0.051 | 0.051 | interaction | probability | 0.047 |  |  |  |  |  | p. 34 ✓ “0.051 \| (0.047)” |  |

*Why E153_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E154 — In T2, T_AI versus C on O4, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E154_main | main | Table S3, panel Panel B: First stage, col Ass. Time (2), row Treatment × Female | First stage ITT interaction with Sex |  |  |  |  |  |  | 1041 | -0.037 | -0.037 | interaction | probability | 0.047 |  |  |  |  |  | p. 35 ✓ “-0.037 \| (0.047)” |  |

*Why E154_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E155 — In T2, T_AI versus C on O4, for Under 40 vs 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E155_main | main | Table S4, panel Panel B: First stage, col Ass. Time (2), row Treatment × Under 40 | First stage ITT interaction with Age |  |  |  |  |  |  | 1041 | 0.052 | 0.052 | interaction | probability | 0.043 |  |  |  |  |  | p. 36 ✓ “0.052 \| (0.043)” |  |

*Why E155_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E156 — In T2, T_AI versus C on O4, for Under 50 vs 50Plus

*No estimate mapped.*

### E157 — In T2, T_AI versus C on O4, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E157_main | main | Table S5, panel Panel B: First stage, col Ass. Time (2), row Treatment × Degree | First stage ITT interaction with Education |  |  |  |  |  |  | 1027 | -0.020 | -0.02 | interaction | probability | 0.054 |  |  |  |  |  | p. 37 ✓ “-0.020 \| (0.054)” |  |

*Why E157_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E158 — In T2, T_AI versus C on O4, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E158_main | main | Table S6, panel Panel B: First stage, col Ass. Time (2), row Treatment × Professional | First stage ITT interaction with Occupation |  |  |  |  |  |  | 1041 | 0.033 | 0.033 | interaction | probability | 0.047 |  |  |  |  |  | p. 38 ✓ “0.033 \| (0.047)” |  |

*Why E158_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E159 — In T3, T_AI versus C on O4, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E159_main | main | Table S1, panel Panel B: First stage, col Comp. Time (3), row Treatment | First stage ITT on compliance |  |  |  |  |  |  | 1041 | 0.631*** | 0.631 | regression_coefficient | probability | 0.023 |  |  | *** |  |  | p. 34 ✓ “0.631*** \| (0.023)” |  |

*Why E159_main is the main estimate:* This represents the main first stage effect of treatment assignment on AI use as reported.

### E160 — In T3, T_AI versus C on O4, for Frequent vs Infrequent AI user

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E160_main | main | Table S2, panel Panel B: First stage, col Comp. Time (3), row Treatment × Frequent AI user | First stage ITT interaction with frequency |  |  |  |  |  |  | 1041 | 0.057 | 0.057 | interaction | probability | 0.048 |  |  |  |  |  | p. 34 ✓ “0.057 \| (0.048)” |  |

*Why E160_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E161 — In T3, T_AI versus C on O4, for Female vs Male

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E161_main | main | Table S3, panel Panel B: First stage, col Comp. Time (3), row Treatment × Female | First stage ITT interaction with Sex |  |  |  |  |  |  | 1041 | -0.008 | -0.008 | interaction | probability | 0.048 |  |  |  |  |  | p. 35 ✓ “-0.008 \| (0.048)” |  |

*Why E161_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E162 — In T3, T_AI versus C on O4, for Under 40 vs 40Plus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E162_main | main | Table S4, panel Panel B: First stage, col Comp. Time (3), row Treatment × Under 40 | First stage ITT interaction with Age |  |  |  |  |  |  | 1041 | 0.106* | 0.106 | interaction | probability | 0.044 |  |  | * |  |  | p. 36 ✓ “0.106* \| (0.044)” |  |

*Why E162_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E163 — In T3, T_AI versus C on O4, for Under 50 vs 50Plus

*No estimate mapped.*

### E164 — In T3, T_AI versus C on O4, for Degree vs No degree

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E164_main | main | Table S5, panel Panel B: First stage, col Comp. Time (3), row Treatment × Degree | First stage ITT interaction with Education |  |  |  |  |  |  | 1027 | 0.048 | 0.048 | interaction | probability | 0.056 |  |  |  |  |  | p. 37 ✓ “0.048 \| (0.056)” |  |

*Why E164_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E165 — In T3, T_AI versus C on O4, for Professional vs Non-professional

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E165_main | main | Table S6, panel Panel B: First stage, col Comp. Time (3), row Treatment × Professional | First stage ITT interaction with Occupation |  |  |  |  |  |  | 1041 | -0.040 | -0.04 | interaction | probability | 0.048 |  |  |  |  |  | p. 38 ✓ “-0.040 \| (0.048)” |  |

*Why E165_main is the main estimate:* First stage coefficient for interaction to examine compliance differences.

### E166 — In T1, T_AI versus C on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E166_main | main | Table 2, col F-statistic, row Email | F-test comparing CVs |  |  |  |  |  |  |  | 1.120 | 1.12 | ratio |  |  |  | 0.098 |  |  |  | p. 14 ✓ “1.120 \| 0.098” | p. 14 ✓ “within-task variation in grades in the treatment group is lower but only marginally statistically significantly different for the email task (p< 0.1)” |

*Why E166_main is the main estimate:* Main table showing variation in performance.

### E167 — In T1, T_AI versus C on O3, for Professionals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E167_main | main | Table S18, panel Professionals, col F-statistic, row Email | F-test comparing CVs |  |  |  |  |  |  |  | 1.142 | 1.142 | ratio |  |  |  | 0.171 |  |  |  | p. 67 ✓ “1.142 \| 0.171” |  |

*Why E167_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E168 — In T1, T_AI versus C on O3, for Managers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E168_main | main | Table S18, panel Managers, col F-statistic, row Email | F-test comparing CVs |  |  |  |  |  |  |  | 1.003 | 1.003 | ratio |  |  |  | 0.492 |  |  |  | p. 67 ✓ “1.003 \| 0.492” |  |

*Why E168_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E169 — In T1, T_AI versus C on O3, for Clerical & Service

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E169_main | main | Table S18, panel Clerical & Service, col F-statistic, row Email | F-test comparing CVs |  |  |  |  |  |  |  | 1.528 | 1.528 | ratio |  |  |  | 0.013 |  |  |  | p. 67 ✓ “1.528 \| 0.013” |  |

*Why E169_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E170 — In T1, T_AI versus C on O3, for Manual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E170_main | main | Table S18, panel Manual, col F-statistic, row Email | F-test comparing CVs |  |  |  |  |  |  |  | 1.671 | 1.671 | ratio |  |  |  | 0.1 |  |  |  | p. 67 ✓ “1.671 \| 0.100” |  |

*Why E170_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E171 — In T1, T_AI versus C on O3, for Other occupation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E171_main | main | Table S18, panel Other, col F-statistic, row Email | F-test comparing CVs |  |  |  |  |  |  |  | 3.346 | 3.346 | ratio |  |  |  | 0.009 |  |  |  | p. 67 ✓ “3.346 \| 0.009” |  |

*Why E171_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E172 — In T2, T_AI versus C on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E172_main | main | Table 2, col F-statistic, row Assessment | F-test comparing CVs |  |  |  |  |  |  |  | 1.364 | 1.364 | ratio |  |  |  | 0.0 |  |  |  | p. 14 ✓ “1.364 \| 0.000” | p. 14 ✓ “significantly higher for the assessment task (p< 0.001)” |

*Why E172_main is the main estimate:* Main table showing variation in performance.

### E173 — In T2, T_AI versus C on O3, for Professionals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E173_main | main | Table S18, panel Professionals, col F-statistic, row 39.7 Assess. | F-test comparing CVs |  |  |  |  |  |  |  | 1.446 | 1.446 | ratio |  |  |  | 0.004 |  |  |  | p. 67 ✓ “1.446 \| 0.004” |  |

*Why E173_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E174 — In T2, T_AI versus C on O3, for Managers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E174_main | main | Table S18, panel Managers, col F-statistic, row 27.7 Assess. | F-test comparing CVs |  |  |  |  |  |  |  | 1.177 | 1.177 | ratio |  |  |  | 0.164 |  |  |  | p. 67 ✓ “1.177 \| 0.164” |  |

*Why E174_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E175 — In T2, T_AI versus C on O3, for Clerical & Service

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E175_main | main | Table S18, panel Clerical & Service, col F-statistic, row 22.6 Assess. | F-test comparing CVs |  |  |  |  |  |  |  | 1.251 | 1.251 | ratio |  |  |  | 0.113 |  |  |  | p. 67 ✓ “1.251 \| 0.113” |  |

*Why E175_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E176 — In T2, T_AI versus C on O3, for Manual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E176_main | main | Table S18, panel Manual, col F-statistic, row 6.4 Assess. | F-test comparing CVs |  |  |  |  |  |  |  | 2.126 | 2.126 | ratio |  |  |  | 0.03 |  |  |  | p. 67 ✓ “2.126 \| 0.030” |  |

*Why E176_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E177 — In T2, T_AI versus C on O3, for Other occupation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E177_main | main | Table S18, panel Other, col F-statistic, row 3.7 Assess. | F-test comparing CVs |  |  |  |  |  |  |  | 1.110 | 1.11 | ratio |  |  |  | 0.421 |  |  |  | p. 67 ✓ “1.110 \| 0.421” |  |

*Why E177_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E178 — In T3, T_AI versus C on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E178_main | main | Table 2, col F-statistic, row Comprehension | F-test comparing CVs |  |  |  |  |  |  |  | 1.162 | 1.162 | ratio |  |  |  | 0.044 |  |  |  | p. 14 ✓ “1.162 \| 0.044” | p. 14 ✓ “and significantly lower for the comprehension task (p< 0.05)” |

*Why E178_main is the main estimate:* Main table showing variation in performance.

### E179 — In T3, T_AI versus C on O3, for Professionals

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E179_main | main | Table S18, panel Professionals, col F-statistic, row Comp. | F-test comparing CVs |  |  |  |  |  |  |  | 1.206 | 1.206 | ratio |  |  |  | 0.09 |  |  |  | p. 67 ✓ “1.206 \| 0.090” |  |

*Why E179_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E180 — In T3, T_AI versus C on O3, for Managers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E180_main | main | Table S18, panel Managers, col F-statistic, row Comp. | F-test comparing CVs |  |  |  |  |  |  |  | 1.217 | 1.217 | ratio |  |  |  | 0.123 |  |  |  | p. 67 ✓ “1.217 \| 0.123” |  |

*Why E180_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E181 — In T3, T_AI versus C on O3, for Clerical & Service

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E181_main | main | Table S18, panel Clerical & Service, col F-statistic, row Comp. | F-test comparing CVs |  |  |  |  |  |  |  | 1.128 | 1.128 | ratio |  |  |  | 0.263 |  |  |  | p. 67 ✓ “1.128 \| 0.263” |  |

*Why E181_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E182 — In T3, T_AI versus C on O3, for Manual

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E182_main | main | Table S18, panel Manual, col F-statistic, row Comp. | F-test comparing CVs |  |  |  |  |  |  |  | 2.473 | 2.473 | ratio |  |  |  | 0.012 |  |  |  | p. 67 ✓ “2.473 \| 0.012” |  |

*Why E182_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E183 — In T3, T_AI versus C on O3, for Other occupation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E183_main | main | Table S18, panel Other, col F-statistic, row Comp. | F-test comparing CVs |  |  |  |  |  |  |  | 1.416 | 1.416 | ratio |  |  |  | 0.242 |  |  |  | p. 67 ✓ “1.416 \| 0.242” |  |

*Why E183_main is the main estimate:* F-test statistic is the primary measure of difference in variability

### E184 — In T1, T_AI versus C on O5, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E184_main | main | Table S17, col Email Treat., row Mean | Comparison of means of Turnitin AI score |  | 86.7 |  |  | 97.8 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 53 ✗ “97.8 \| 86.7” | p. 53 ✓ “the treatment group consistently received higher AI detection scores than the control group for all three tasks” |

*Why E184_main is the main estimate:* Main table comparing means for this outcome.

### E185 — In T2, T_AI versus C on O5, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E185_main | main | Table S17, col Assessment Treat., row Mean | Comparison of means of Turnitin AI score |  | 0.0 |  |  | 25.2 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 53 ✗ “25.2 \| 0.0” |  |

*Why E185_main is the main estimate:* Main table comparing means for this outcome.

### E186 — In T3, T_AI versus C on O5, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E186_main | main | Table S17, col Comprehension Treat., row Mean | Comparison of means of Turnitin AI score |  | 0.0 |  |  | 13.5 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 53 ✗ “13.5 \| 0.0” |  |

*Why E186_main is the main estimate:* Main table comparing means for this outcome.

### Estimands without a number

- E13: Estimates exist but were not selected as main
- E14: Estimates exist but were not selected as main
- E21: Estimates exist but were not selected as main
- E22: Estimates exist but were not selected as main
- E29: Estimates exist but were not selected as main
- E30: Estimates exist but were not selected as main
- E31: Estimates exist but were not selected as main
- E32: Estimates exist but were not selected as main
- E39: Estimates exist but were not selected as main
- E40: Estimates exist but were not selected as main
- E47: Estimates exist but were not selected as main
- E48: Estimates exist but were not selected as main
- E51: Estimates exist but were not selected as main
- E52: Estimates exist but were not selected as main
- E53: Estimates exist but were not selected as main
- E54: Estimates exist but were not selected as main
- E61: Estimates exist but were not selected as main
- E62: Estimates exist but were not selected as main
- E69: Estimates exist but were not selected as main
- E70: Estimates exist but were not selected as main
- E77: Estimates exist but were not selected as main
- E78: Estimates exist but were not selected as main
- E79: Estimates exist but were not selected as main
- E80: Estimates exist but were not selected as main
- E87: Estimates exist but were not selected as main
- E88: Estimates exist but were not selected as main
- E95: Estimates exist but were not selected as main
- E96: Estimates exist but were not selected as main
- E99: Estimates exist but were not selected as main
- E100: Estimates exist but were not selected as main
- E101: Estimates exist but were not selected as main
- E102: Estimates exist but were not selected as main
- E109: Estimates exist but were not selected as main
- E110: Estimates exist but were not selected as main
- E117: Estimates exist but were not selected as main
- E118: Estimates exist but were not selected as main
- E125: Estimates exist but were not selected as main
- E126: Estimates exist but were not selected as main
- E127: Estimates exist but were not selected as main
- E128: Estimates exist but were not selected as main
- E135: Estimates exist but were not selected as main
- E136: Estimates exist but were not selected as main
- E143: Estimates exist but were not selected as main
- E144: Estimates exist but were not selected as main
- E149: Estimates exist but were not selected as main
- E156: Estimates exist but were not selected as main
- E163: Estimates exist but were not selected as main

### Effect estimates in the exhibits that belong to no estimand

- Table S1, All models except Treatment / Used AI: Coefficients for constant and other model statistics
- Table S2, All models except Treatment / Used AI and their interactions: Main effects of subgroup indicators and model statistics
- Table S3, All models except Treatment / Used AI and their interactions: Main effects of subgroup indicators and model statistics
- Table S4, All models except Treatment / Used AI and their interactions: Main effects of subgroup indicators and model statistics
- Table S5, All models except Treatment / Used AI and their interactions: Main effects of subgroup indicators and model statistics
- Table S6, All models except Treatment / Used AI and their interactions: Main effects of subgroup indicators and model statistics
- Table S13, All rows: Bayes factors for interaction effects
- Table S14, All rows: Bayes factors for interaction effects
- Table S15, All rows: Bayes factors for interaction effects
- Table S19, All models except Treatment / Used AI and their interactions: Constants, effects of AI Use, and model statistics
- Table S20, All models except Treatment / Used AI and their interactions: Main effects of subgroup indicators and model statistics
- Table S21, All models except Treatment / Used AI and their interactions: Main effects of subgroup indicators and model statistics
- Table S22, All models except Treatment / Used AI and their interactions: Main effects of subgroup indicators and model statistics
- Table S23, All models except Treatment / Used AI: Coefficients for constant and other model statistics
- Table S24, All models except Treatment / Used AI: Main effects of subgroup indicators and model statistics
- Table S25, All models except Treatment / Used AI and their interactions: Main effects of subgroup indicators and model statistics

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 9 ✓) |
| identification_strategy | "random_assignment" |
| experimental_design | "across_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data", "worker_household_survey"] (p. 9 ✓) |
| period_start_year | 2023 (p. 9 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 9 ✓) |
| period_end_month | 7 |
| sample_size | 1041 (p. 9 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Email task" |
| task_label | "editing_feedback" (p. 11 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "respondents who had ChatGPT accounts" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 11 ✓) |
| sample_representativeness | "representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 537 (p. 10 ✓) |
| arm_description | "instructed to complete the survey without using ChatGPT" (p. 10 ✓) |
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
| control_type | null (p. 10 ✓) |
| sample_population | "respondents who had ChatGPT accounts" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 11 ✓) |
| sample_representativeness | "representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 504 (p. 10 ✓) |
| arm_description | "encouraged to use ChatGPT" (p. 10 ✓) |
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
| task_label | "evaluation_selection" (p. 11 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "respondents who had ChatGPT accounts" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 11 ✓) |
| sample_representativeness | "representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 537 (p. 10 ✓) |
| arm_description | "instructed to complete the survey without using ChatGPT" (p. 10 ✓) |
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
| control_type | null (p. 10 ✓) |
| sample_population | "respondents who had ChatGPT accounts" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 11 ✓) |
| sample_representativeness | "representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 504 (p. 10 ✓) |
| arm_description | "encouraged to use ChatGPT" (p. 10 ✓) |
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
| task_label | "problem_solving_reasoning" (p. 11 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "respondents who had ChatGPT accounts" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 11 ✓) |
| sample_representativeness | "representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 537 (p. 10 ✓) |
| arm_description | "instructed to complete the survey without using ChatGPT" (p. 10 ✓) |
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
| control_type | null (p. 10 ✓) |
| sample_population | "respondents who had ChatGPT accounts" (p. 9 ✓) |
| sample_population_type | "general_population" (p. 2 ✓) |
| sample_expertise | "not_applicable" (p. 11 ✓) |
| sample_representativeness | "representative_sample" (p. 9 ✓) |
| countries | ["United Kingdom"] (p. 9 ✓) |
| n_arm | 504 (p. 10 ✓) |
| arm_description | "encouraged to use ChatGPT" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 270 result row(s) (135 reference-arm rows, 270 marked main). Quotes found: 512/514.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | time to complete the task | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | T1 | C | time to complete the task | full sample |  | main | ✓ |  |  |  | -134.010*** | 14.548 | *** | Table S1, panel Panel A: Second stage, col Email Time (1), row Used AI |
| T1 | C |  | answer quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | T1 | C | answer quality | full sample |  | main | ✓ |  |  |  | 1.262*** | 0.122 | *** | Table S1, panel Panel A: Second stage, col Email Score (4), row Used AI |
| T1 | C |  | time to complete the task | Frequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Email, row Frequent, treated |
| T1 | T1 | C | time to complete the task | Frequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Email, row Frequent, treated |
| T1 | C |  | answer quality | Frequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Email, row Frequent, treated |
| T1 | T1 | C | answer quality | Frequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Email, row Frequent, treated |
| T1 | C |  | time to complete the task | Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Email, row Infrequent, treated |
| T1 | T1 | C | time to complete the task | Infrequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Email, row Infrequent, treated |
| T1 | C |  | answer quality | Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Email, row Infrequent, treated |
| T1 | T1 | C | answer quality | Infrequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Email, row Infrequent, treated |
| T1 | C |  | time to complete the task | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | T1 | C | time to complete the task | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 17.484 | 32.306 |  | Table S2, panel Panel A: Second stage, col Email Time (1), row Used AI × Frequent AI user |
| T1 | C |  | answer quality | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user |
| T1 | T1 | C | answer quality | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.006 | 0.27 |  | Table S2, panel Panel A: Second stage, col Email Score (4), row Used AI × Frequent AI user |
| T1 | C |  | time to complete the task | Female |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Female, treated |
| T1 | T1 | C | time to complete the task | Female |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Female, treated |
| T1 | C |  | answer quality | Female |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Female, treated |
| T1 | T1 | C | answer quality | Female |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Female, treated |
| T1 | C |  | time to complete the task | Male |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Male, treated |
| T1 | T1 | C | time to complete the task | Male |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Male, treated |
| T1 | C |  | answer quality | Male |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Male, treated |
| T1 | T1 | C | answer quality | Male |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Male, treated |
| T1 | C |  | time to complete the task | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | T1 | C | time to complete the task | Female vs Male |  | main | ✓ |  |  |  | 23.157 | 30.79 |  | Table S3, panel Panel A: Second stage, col Email Time (1), row Used AI × Female |
| T1 | C |  | answer quality | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female |
| T1 | T1 | C | answer quality | Female vs Male |  | main | ✓ |  |  |  | -0.441 | 0.26 |  | Table S3, panel Panel A: Second stage, col Email Score (4), row Used AI × Female |
| T1 | C |  | time to complete the task | Under 40 |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row Under 40, treated |
| T1 | T1 | C | time to complete the task | Under 40 |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row Under 40, treated |
| T1 | C |  | answer quality | Under 40 |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row Under 40, treated |
| T1 | T1 | C | answer quality | Under 40 |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row Under 40, treated |
| T1 | C |  | time to complete the task | 40Plus |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row 40+, treated |
| T1 | T1 | C | time to complete the task | 40Plus |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row 40+, treated |
| T1 | C |  | answer quality | 40Plus |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row 40+, treated |
| T1 | T1 | C | answer quality | 40Plus |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row 40+, treated |
| T1 | C |  | time to complete the task | Under 40 vs 40Plus |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | T1 | C | time to complete the task | Under 40 vs 40Plus |  | main | ✓ |  |  |  | 36.034 | 29.264 |  | Table S4, panel Panel A: Second stage, col Email Time (1), row Used AI × Under 40 |
| T1 | C |  | answer quality | Under 40 vs 40Plus |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 |
| T1 | T1 | C | answer quality | Under 40 vs 40Plus |  | main | ✓ |  |  |  | 0.079 | 0.246 |  | Table S4, panel Panel A: Second stage, col Email Score (4), row Used AI × Under 40 |
| T1 | C |  | time to complete the task | Degree |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row Degree, treated |
| T1 | T1 | C | time to complete the task | Degree |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row Degree, treated |
| T1 | C |  | answer quality | Degree |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row Degree, treated |
| T1 | T1 | C | answer quality | Degree |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row Degree, treated |
| T1 | C |  | time to complete the task | No degree |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row No degree, treated |
| T1 | T1 | C | time to complete the task | No degree |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row No degree, treated |
| T1 | C |  | answer quality | No degree |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row No degree, treated |
| T1 | T1 | C | answer quality | No degree |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row No degree, treated |
| T1 | C |  | time to complete the task | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | T1 | C | time to complete the task | Degree vs No degree |  | main | ✓ |  |  |  | -11.028 | 36.303 |  | Table S5, panel Panel A: Second stage, col Email Time (1), row Used AI × Degree |
| T1 | C |  | answer quality | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree |
| T1 | T1 | C | answer quality | Degree vs No degree |  | main | ✓ |  |  |  | 0.215 | 0.303 |  | Table S5, panel Panel A: Second stage, col Email Score (4), row Used AI × Degree |
| T1 | C |  | time to complete the task | Professional |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Professional, treated |
| T1 | T1 | C | time to complete the task | Professional |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Professional, treated |
| T1 | C |  | answer quality | Professional |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Professional, treated |
| T1 | T1 | C | answer quality | Professional |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Professional, treated |
| T1 | C |  | time to complete the task | Non-professional |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Non-professional, treated |
| T1 | T1 | C | time to complete the task | Non-professional |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Non-professional, treated |
| T1 | C |  | answer quality | Non-professional |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Non-professional, treated |
| T1 | T1 | C | answer quality | Non-professional |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Non-professional, treated |
| T1 | C |  | time to complete the task | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | T1 | C | time to complete the task | Professional vs Non-professional |  | main | ✓ |  |  |  | -4.803 | 31.667 |  | Table S6, panel Panel A: Second stage, col Email Time (1), row Used AI × Professional |
| T1 | C |  | answer quality | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional |
| T1 | T1 | C | answer quality | Professional vs Non-professional |  | main | ✓ |  |  |  | -0.095 | 0.266 |  | Table S6, panel Panel A: Second stage, col Email Score (4), row Used AI × Professional |
| T1 | C |  | compliance with treatment instructions (AI use) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | T1 | C | compliance with treatment instructions (AI use) | full sample |  | main | ✓ |  |  |  | 0.666*** | 0.022 | *** | Table S1, panel Panel B: First stage, col Email Time (1), row Treatment |
| T1 | C |  | compliance with treatment instructions (AI use) | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel B: First stage, col Email Time (1), row Treatment × Frequent AI user |
| T1 | T1 | C | compliance with treatment instructions (AI use) | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.077 | 0.047 |  | Table S2, panel Panel B: First stage, col Email Time (1), row Treatment × Frequent AI user |
| T1 | C |  | compliance with treatment instructions (AI use) | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel B: First stage, col Email Time (1), row Treatment × Female |
| T1 | T1 | C | compliance with treatment instructions (AI use) | Female vs Male |  | main | ✓ |  |  |  | 0.021 | 0.048 |  | Table S3, panel Panel B: First stage, col Email Time (1), row Treatment × Female |
| T1 | C |  | compliance with treatment instructions (AI use) | Under 40 vs 40Plus |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel B: First stage, col Email Time (1), row Treatment × Under 40 |
| T1 | T1 | C | compliance with treatment instructions (AI use) | Under 40 vs 40Plus |  | main | ✓ |  |  |  | 0.054 | 0.044 |  | Table S4, panel Panel B: First stage, col Email Time (1), row Treatment × Under 40 |
| T1 | C |  | compliance with treatment instructions (AI use) | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel B: First stage, col Email Time (1), row Treatment × Degree |
| T1 | T1 | C | compliance with treatment instructions (AI use) | Degree vs No degree |  | main | ✓ |  |  |  | 0.002 | 0.055 |  | Table S5, panel Panel B: First stage, col Email Time (1), row Treatment × Degree |
| T1 | C |  | compliance with treatment instructions (AI use) | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel B: First stage, col Email Time (1), row Treatment × Professional |
| T1 | T1 | C | compliance with treatment instructions (AI use) | Professional vs Non-professional |  | main | ✓ |  |  |  | 0.033 | 0.048 |  | Table S6, panel Panel B: First stage, col Email Time (1), row Treatment × Professional |
| T1 | C |  | relative variability of grades | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col F-statistic, row Email |
| T1 | T1 | C | relative variability of grades | full sample |  | main | ✓ |  |  |  | 1.120 |  | 0.098 | Table 2, col F-statistic, row Email |
| T1 | C |  | relative variability of grades | Professionals |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Professionals, col F-statistic, row Email |
| T1 | T1 | C | relative variability of grades | Professionals |  | main | ✓ |  |  |  | 1.142 |  | 0.171 | Table S18, panel Professionals, col F-statistic, row Email |
| T1 | C |  | relative variability of grades | Managers |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Managers, col F-statistic, row Email |
| T1 | T1 | C | relative variability of grades | Managers |  | main | ✓ |  |  |  | 1.003 |  | 0.492 | Table S18, panel Managers, col F-statistic, row Email |
| T1 | C |  | relative variability of grades | Clerical & Service |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Clerical & Service, col F-statistic, row Email |
| T1 | T1 | C | relative variability of grades | Clerical & Service |  | main | ✓ |  |  |  | 1.528 |  | 0.013 | Table S18, panel Clerical & Service, col F-statistic, row Email |
| T1 | C |  | relative variability of grades | Manual |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Manual, col F-statistic, row Email |
| T1 | T1 | C | relative variability of grades | Manual |  | main | ✓ |  |  |  | 1.671 |  | 0.1 | Table S18, panel Manual, col F-statistic, row Email |
| T1 | C |  | relative variability of grades | Other occupation |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Other, col F-statistic, row Email |
| T1 | T1 | C | relative variability of grades | Other occupation |  | main | ✓ |  |  |  | 3.346 |  | 0.009 | Table S18, panel Other, col F-statistic, row Email |
| T1 | C |  | Turnitin AI detection score | full sample |  | reference | ✓ |  | 86.7 |  |  |  |  | Table S17, col Email Treat., row Mean |
| T1 | T1 | C | Turnitin AI detection score | full sample |  | main | ✓ |  | 97.8 |  |  |  |  | Table S17, col Email Treat., row Mean |
| T2 | C |  | time to complete the task | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | T1 | C | time to complete the task | full sample |  | main | ✓ |  |  |  | -234.902*** | 18.99 | *** | Table S1, panel Panel A: Second stage, col Ass. Time (2), row Used AI |
| T2 | C |  | answer quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | T1 | C | answer quality | full sample |  | main | ✓ |  |  |  | 0.645*** | 0.095 | *** | Table S1, panel Panel A: Second stage, col Ass. Score (5), row Used AI |
| T2 | C |  | time to complete the task | Frequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Assessment, row Frequent, treated |
| T2 | T1 | C | time to complete the task | Frequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Assessment, row Frequent, treated |
| T2 | C |  | answer quality | Frequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Assessment, row Frequent, treated |
| T2 | T1 | C | answer quality | Frequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Assessment, row Frequent, treated |
| T2 | C |  | time to complete the task | Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Assessment, row Infrequent, treated |
| T2 | T1 | C | time to complete the task | Infrequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Assessment, row Infrequent, treated |
| T2 | C |  | answer quality | Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Assessment, row Infrequent, treated |
| T2 | T1 | C | answer quality | Infrequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Assessment, row Infrequent, treated |
| T2 | C |  | time to complete the task | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user |
| T2 | T1 | C | time to complete the task | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | -19.931 | 42.51 |  | Table S2, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Frequent AI user |
| T2 | C |  | answer quality | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user |
| T2 | T1 | C | answer quality | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.623** | 0.214 | ** | Table S2, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Frequent AI user |
| T2 | C |  | time to complete the task | Female |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Female, treated |
| T2 | T1 | C | time to complete the task | Female |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Female, treated |
| T2 | C |  | answer quality | Female |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Female, treated |
| T2 | T1 | C | answer quality | Female |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Female, treated |
| T2 | C |  | time to complete the task | Male |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Male, treated |
| T2 | T1 | C | time to complete the task | Male |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Male, treated |
| T2 | C |  | answer quality | Male |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Male, treated |
| T2 | T1 | C | answer quality | Male |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Male, treated |
| T2 | C |  | time to complete the task | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female |
| T2 | T1 | C | time to complete the task | Female vs Male |  | main | ✓ |  |  |  | 33.796 | 41.507 |  | Table S3, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Female |
| T2 | C |  | answer quality | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female |
| T2 | T1 | C | answer quality | Female vs Male |  | main | ✓ |  |  |  | -0.045 | 0.208 |  | Table S3, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Female |
| T2 | C |  | time to complete the task | Under 40 |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row Under 40, treated |
| T2 | T1 | C | time to complete the task | Under 40 |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row Under 40, treated |
| T2 | C |  | answer quality | Under 40 |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row Under 40, treated |
| T2 | T1 | C | answer quality | Under 40 |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row Under 40, treated |
| T2 | C |  | time to complete the task | 40Plus |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row 40+, treated |
| T2 | T1 | C | time to complete the task | 40Plus |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row 40+, treated |
| T2 | C |  | answer quality | 40Plus |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row 40+, treated |
| T2 | T1 | C | answer quality | 40Plus |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row 40+, treated |
| T2 | C |  | time to complete the task | Under 40 vs 40Plus |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 |
| T2 | T1 | C | time to complete the task | Under 40 vs 40Plus |  | main | ✓ |  |  |  | 61.717 | 38.146 |  | Table S4, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Under 40 |
| T2 | C |  | answer quality | Under 40 vs 40Plus |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 |
| T2 | T1 | C | answer quality | Under 40 vs 40Plus |  | main | ✓ |  |  |  | -0.010 | 0.19 |  | Table S4, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Under 40 |
| T2 | C |  | time to complete the task | Degree |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row Degree, treated |
| T2 | T1 | C | time to complete the task | Degree |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row Degree, treated |
| T2 | C |  | answer quality | Degree |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row Degree, treated |
| T2 | T1 | C | answer quality | Degree |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row Degree, treated |
| T2 | C |  | time to complete the task | No degree |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row No degree, treated |
| T2 | T1 | C | time to complete the task | No degree |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row No degree, treated |
| T2 | C |  | answer quality | No degree |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row No degree, treated |
| T2 | T1 | C | answer quality | No degree |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row No degree, treated |
| T2 | C |  | time to complete the task | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree |
| T2 | T1 | C | time to complete the task | Degree vs No degree |  | main | ✓ |  |  |  | -55.758 | 46.408 |  | Table S5, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Degree |
| T2 | C |  | answer quality | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree |
| T2 | T1 | C | answer quality | Degree vs No degree |  | main | ✓ |  |  |  | 0.037 | 0.232 |  | Table S5, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Degree |
| T2 | C |  | time to complete the task | Professional |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Professional, treated |
| T2 | T1 | C | time to complete the task | Professional |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Professional, treated |
| T2 | C |  | answer quality | Professional |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Professional, treated |
| T2 | T1 | C | answer quality | Professional |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Professional, treated |
| T2 | C |  | time to complete the task | Non-professional |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Non-professional, treated |
| T2 | T1 | C | time to complete the task | Non-professional |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Non-professional, treated |
| T2 | C |  | answer quality | Non-professional |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Non-professional, treated |
| T2 | T1 | C | answer quality | Non-professional |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Non-professional, treated |
| T2 | C |  | time to complete the task | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional |
| T2 | T1 | C | time to complete the task | Professional vs Non-professional |  | main | ✓ |  |  |  | -43.670 | 41.413 |  | Table S6, panel Panel A: Second stage, col Ass. Time (2), row Used AI × Professional |
| T2 | C |  | answer quality | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional |
| T2 | T1 | C | answer quality | Professional vs Non-professional |  | main | ✓ |  |  |  | 0.050 | 0.206 |  | Table S6, panel Panel A: Second stage, col Ass. Score (5), row Used AI × Professional |
| T2 | C |  | compliance with treatment instructions (AI use) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel B: First stage, col Ass. Time (2), row Treatment |
| T2 | T1 | C | compliance with treatment instructions (AI use) | full sample |  | main | ✓ |  |  |  | 0.668*** | 0.022 | *** | Table S1, panel Panel B: First stage, col Ass. Time (2), row Treatment |
| T2 | C |  | compliance with treatment instructions (AI use) | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel B: First stage, col Ass. Time (2), row Treatment × Frequent AI user |
| T2 | T1 | C | compliance with treatment instructions (AI use) | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.051 | 0.047 |  | Table S2, panel Panel B: First stage, col Ass. Time (2), row Treatment × Frequent AI user |
| T2 | C |  | compliance with treatment instructions (AI use) | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel B: First stage, col Ass. Time (2), row Treatment × Female |
| T2 | T1 | C | compliance with treatment instructions (AI use) | Female vs Male |  | main | ✓ |  |  |  | -0.037 | 0.047 |  | Table S3, panel Panel B: First stage, col Ass. Time (2), row Treatment × Female |
| T2 | C |  | compliance with treatment instructions (AI use) | Under 40 vs 40Plus |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel B: First stage, col Ass. Time (2), row Treatment × Under 40 |
| T2 | T1 | C | compliance with treatment instructions (AI use) | Under 40 vs 40Plus |  | main | ✓ |  |  |  | 0.052 | 0.043 |  | Table S4, panel Panel B: First stage, col Ass. Time (2), row Treatment × Under 40 |
| T2 | C |  | compliance with treatment instructions (AI use) | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel B: First stage, col Ass. Time (2), row Treatment × Degree |
| T2 | T1 | C | compliance with treatment instructions (AI use) | Degree vs No degree |  | main | ✓ |  |  |  | -0.020 | 0.054 |  | Table S5, panel Panel B: First stage, col Ass. Time (2), row Treatment × Degree |
| T2 | C |  | compliance with treatment instructions (AI use) | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel B: First stage, col Ass. Time (2), row Treatment × Professional |
| T2 | T1 | C | compliance with treatment instructions (AI use) | Professional vs Non-professional |  | main | ✓ |  |  |  | 0.033 | 0.047 |  | Table S6, panel Panel B: First stage, col Ass. Time (2), row Treatment × Professional |
| T2 | C |  | relative variability of grades | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col F-statistic, row Assessment |
| T2 | T1 | C | relative variability of grades | full sample |  | main | ✓ |  |  |  | 1.364 |  | 0.0 | Table 2, col F-statistic, row Assessment |
| T2 | C |  | relative variability of grades | Professionals |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Professionals, col F-statistic, row 39.7 Assess. |
| T2 | T1 | C | relative variability of grades | Professionals |  | main | ✓ |  |  |  | 1.446 |  | 0.004 | Table S18, panel Professionals, col F-statistic, row 39.7 Assess. |
| T2 | C |  | relative variability of grades | Managers |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Managers, col F-statistic, row 27.7 Assess. |
| T2 | T1 | C | relative variability of grades | Managers |  | main | ✓ |  |  |  | 1.177 |  | 0.164 | Table S18, panel Managers, col F-statistic, row 27.7 Assess. |
| T2 | C |  | relative variability of grades | Clerical & Service |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Clerical & Service, col F-statistic, row 22.6 Assess. |
| T2 | T1 | C | relative variability of grades | Clerical & Service |  | main | ✓ |  |  |  | 1.251 |  | 0.113 | Table S18, panel Clerical & Service, col F-statistic, row 22.6 Assess. |
| T2 | C |  | relative variability of grades | Manual |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Manual, col F-statistic, row 6.4 Assess. |
| T2 | T1 | C | relative variability of grades | Manual |  | main | ✓ |  |  |  | 2.126 |  | 0.03 | Table S18, panel Manual, col F-statistic, row 6.4 Assess. |
| T2 | C |  | relative variability of grades | Other occupation |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Other, col F-statistic, row 3.7 Assess. |
| T2 | T1 | C | relative variability of grades | Other occupation |  | main | ✓ |  |  |  | 1.110 |  | 0.421 | Table S18, panel Other, col F-statistic, row 3.7 Assess. |
| T2 | C |  | Turnitin AI detection score | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table S17, col Assessment Treat., row Mean |
| T2 | T1 | C | Turnitin AI detection score | full sample |  | main | ✓ |  | 25.2 |  |  |  |  | Table S17, col Assessment Treat., row Mean |
| T3 | C |  | time to complete the task | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | T1 | C | time to complete the task | full sample |  | main | ✓ |  |  |  | -101.230*** | 17.993 | *** | Table S1, panel Panel A: Second stage, col Comp. Time (3), row Used AI |
| T3 | C |  | answer quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | T1 | C | answer quality | full sample |  | main | ✓ |  |  |  | 2.137*** | 0.117 | *** | Table S1, panel Panel A: Second stage, col Comp. Score (6), row Used AI |
| T3 | C |  | time to complete the task | Frequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Comprehension, row Frequent, treated |
| T3 | T1 | C | time to complete the task | Frequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Comprehension, row Frequent, treated |
| T3 | C |  | answer quality | Frequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Comprehension, row Frequent, treated |
| T3 | T1 | C | answer quality | Frequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Comprehension, row Frequent, treated |
| T3 | C |  | time to complete the task | Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Comprehension, row Infrequent, treated |
| T3 | T1 | C | time to complete the task | Infrequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Comprehension, row Infrequent, treated |
| T3 | C |  | answer quality | Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Figure 4, panel Comprehension, row Infrequent, treated |
| T3 | T1 | C | answer quality | Infrequent AI user |  | main | ✓ |  |  |  |  |  |  | Figure 4, panel Comprehension, row Infrequent, treated |
| T3 | C |  | time to complete the task | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user |
| T3 | T1 | C | time to complete the task | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | -17.493 | 40.234 |  | Table S2, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Frequent AI user |
| T3 | C |  | answer quality | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user |
| T3 | T1 | C | answer quality | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.596* | 0.263 | * | Table S2, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Frequent AI user |
| T3 | C |  | time to complete the task | Female |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Female, treated |
| T3 | T1 | C | time to complete the task | Female |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Female, treated |
| T3 | C |  | answer quality | Female |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Female, treated |
| T3 | T1 | C | answer quality | Female |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Female, treated |
| T3 | C |  | time to complete the task | Male |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Male, treated |
| T3 | T1 | C | time to complete the task | Male |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel A: Sex, row Male, treated |
| T3 | C |  | answer quality | Male |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Male, treated |
| T3 | T1 | C | answer quality | Male |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel A: Sex, row Male, treated |
| T3 | C |  | time to complete the task | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female |
| T3 | T1 | C | time to complete the task | Female vs Male |  | main | ✓ |  |  |  | 64.484 | 38.598 |  | Table S3, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Female |
| T3 | C |  | answer quality | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female |
| T3 | T1 | C | answer quality | Female vs Male |  | main | ✓ |  |  |  | 0.137 | 0.25 |  | Table S3, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Female |
| T3 | C |  | time to complete the task | Under 40 |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row Under 40, treated |
| T3 | T1 | C | time to complete the task | Under 40 |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row Under 40, treated |
| T3 | C |  | answer quality | Under 40 |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row Under 40, treated |
| T3 | T1 | C | answer quality | Under 40 |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row Under 40, treated |
| T3 | C |  | time to complete the task | 40Plus |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row 40+, treated |
| T3 | T1 | C | time to complete the task | 40Plus |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel B: Age, row 40+, treated |
| T3 | C |  | answer quality | 40Plus |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row 40+, treated |
| T3 | T1 | C | answer quality | 40Plus |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel B: Age, row 40+, treated |
| T3 | C |  | time to complete the task | Under 40 vs 40Plus |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 |
| T3 | T1 | C | time to complete the task | Under 40 vs 40Plus |  | main | ✓ |  |  |  | 3.525 | 36.502 |  | Table S4, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Under 40 |
| T3 | C |  | answer quality | Under 40 vs 40Plus |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 |
| T3 | T1 | C | answer quality | Under 40 vs 40Plus |  | main | ✓ |  |  |  | -0.229 | 0.236 |  | Table S4, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Under 40 |
| T3 | C |  | time to complete the task | Degree |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row Degree, treated |
| T3 | T1 | C | time to complete the task | Degree |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row Degree, treated |
| T3 | C |  | answer quality | Degree |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row Degree, treated |
| T3 | T1 | C | answer quality | Degree |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row Degree, treated |
| T3 | C |  | time to complete the task | No degree |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row No degree, treated |
| T3 | T1 | C | time to complete the task | No degree |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel C: Education, row No degree, treated |
| T3 | C |  | answer quality | No degree |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row No degree, treated |
| T3 | T1 | C | answer quality | No degree |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel C: Education, row No degree, treated |
| T3 | C |  | time to complete the task | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree |
| T3 | T1 | C | time to complete the task | Degree vs No degree |  | main | ✓ |  |  |  | -14.318 | 47.327 |  | Table S5, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Degree |
| T3 | C |  | answer quality | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree |
| T3 | T1 | C | answer quality | Degree vs No degree |  | main | ✓ |  |  |  | -0.122 | 0.305 |  | Table S5, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Degree |
| T3 | C |  | time to complete the task | Professional |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Professional, treated |
| T3 | T1 | C | time to complete the task | Professional |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Professional, treated |
| T3 | C |  | answer quality | Professional |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Professional, treated |
| T3 | T1 | C | answer quality | Professional |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Professional, treated |
| T3 | C |  | time to complete the task | Non-professional |  | reference | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Non-professional, treated |
| T3 | T1 | C | time to complete the task | Non-professional |  | main | ✓ |  |  |  |  |  |  | Figure 6, panel D: Occupation, row Non-professional, treated |
| T3 | C |  | answer quality | Non-professional |  | reference | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Non-professional, treated |
| T3 | T1 | C | answer quality | Non-professional |  | main | ✓ |  |  |  |  |  |  | Figure 7, panel D: Occupation, row Non-professional, treated |
| T3 | C |  | time to complete the task | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional |
| T3 | T1 | C | time to complete the task | Professional vs Non-professional |  | main | ✓ |  |  |  | 12.397 | 37.703 |  | Table S6, panel Panel A: Second stage, col Comp. Time (3), row Used AI × Professional |
| T3 | C |  | answer quality | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional |
| T3 | T1 | C | answer quality | Professional vs Non-professional |  | main | ✓ |  |  |  | -0.048 | 0.243 |  | Table S6, panel Panel A: Second stage, col Comp. Score (6), row Used AI × Professional |
| T3 | C |  | compliance with treatment instructions (AI use) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table S1, panel Panel B: First stage, col Comp. Time (3), row Treatment |
| T3 | T1 | C | compliance with treatment instructions (AI use) | full sample |  | main | ✓ |  |  |  | 0.631*** | 0.023 | *** | Table S1, panel Panel B: First stage, col Comp. Time (3), row Treatment |
| T3 | C |  | compliance with treatment instructions (AI use) | Frequent vs Infrequent AI user |  | reference | ✓ |  |  |  |  |  |  | Table S2, panel Panel B: First stage, col Comp. Time (3), row Treatment × Frequent AI user |
| T3 | T1 | C | compliance with treatment instructions (AI use) | Frequent vs Infrequent AI user |  | main | ✓ |  |  |  | 0.057 | 0.048 |  | Table S2, panel Panel B: First stage, col Comp. Time (3), row Treatment × Frequent AI user |
| T3 | C |  | compliance with treatment instructions (AI use) | Female vs Male |  | reference | ✓ |  |  |  |  |  |  | Table S3, panel Panel B: First stage, col Comp. Time (3), row Treatment × Female |
| T3 | T1 | C | compliance with treatment instructions (AI use) | Female vs Male |  | main | ✓ |  |  |  | -0.008 | 0.048 |  | Table S3, panel Panel B: First stage, col Comp. Time (3), row Treatment × Female |
| T3 | C |  | compliance with treatment instructions (AI use) | Under 40 vs 40Plus |  | reference | ✓ |  |  |  |  |  |  | Table S4, panel Panel B: First stage, col Comp. Time (3), row Treatment × Under 40 |
| T3 | T1 | C | compliance with treatment instructions (AI use) | Under 40 vs 40Plus |  | main | ✓ |  |  |  | 0.106* | 0.044 | * | Table S4, panel Panel B: First stage, col Comp. Time (3), row Treatment × Under 40 |
| T3 | C |  | compliance with treatment instructions (AI use) | Degree vs No degree |  | reference | ✓ |  |  |  |  |  |  | Table S5, panel Panel B: First stage, col Comp. Time (3), row Treatment × Degree |
| T3 | T1 | C | compliance with treatment instructions (AI use) | Degree vs No degree |  | main | ✓ |  |  |  | 0.048 | 0.056 |  | Table S5, panel Panel B: First stage, col Comp. Time (3), row Treatment × Degree |
| T3 | C |  | compliance with treatment instructions (AI use) | Professional vs Non-professional |  | reference | ✓ |  |  |  |  |  |  | Table S6, panel Panel B: First stage, col Comp. Time (3), row Treatment × Professional |
| T3 | T1 | C | compliance with treatment instructions (AI use) | Professional vs Non-professional |  | main | ✓ |  |  |  | -0.040 | 0.048 |  | Table S6, panel Panel B: First stage, col Comp. Time (3), row Treatment × Professional |
| T3 | C |  | relative variability of grades | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col F-statistic, row Comprehension |
| T3 | T1 | C | relative variability of grades | full sample |  | main | ✓ |  |  |  | 1.162 |  | 0.044 | Table 2, col F-statistic, row Comprehension |
| T3 | C |  | relative variability of grades | Professionals |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Professionals, col F-statistic, row Comp. |
| T3 | T1 | C | relative variability of grades | Professionals |  | main | ✓ |  |  |  | 1.206 |  | 0.09 | Table S18, panel Professionals, col F-statistic, row Comp. |
| T3 | C |  | relative variability of grades | Managers |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Managers, col F-statistic, row Comp. |
| T3 | T1 | C | relative variability of grades | Managers |  | main | ✓ |  |  |  | 1.217 |  | 0.123 | Table S18, panel Managers, col F-statistic, row Comp. |
| T3 | C |  | relative variability of grades | Clerical & Service |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Clerical & Service, col F-statistic, row Comp. |
| T3 | T1 | C | relative variability of grades | Clerical & Service |  | main | ✓ |  |  |  | 1.128 |  | 0.263 | Table S18, panel Clerical & Service, col F-statistic, row Comp. |
| T3 | C |  | relative variability of grades | Manual |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Manual, col F-statistic, row Comp. |
| T3 | T1 | C | relative variability of grades | Manual |  | main | ✓ |  |  |  | 2.473 |  | 0.012 | Table S18, panel Manual, col F-statistic, row Comp. |
| T3 | C |  | relative variability of grades | Other occupation |  | reference | ✓ |  |  |  |  |  |  | Table S18, panel Other, col F-statistic, row Comp. |
| T3 | T1 | C | relative variability of grades | Other occupation |  | main | ✓ |  |  |  | 1.416 |  | 0.242 | Table S18, panel Other, col F-statistic, row Comp. |
| T3 | C |  | Turnitin AI detection score | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table S17, col Comprehension Treat., row Mean |
| T3 | T1 | C | Turnitin AI detection score | full sample |  | main | ✓ |  | 13.5 |  |  |  |  | Table S17, col Comprehension Treat., row Mean |

### Checks: 2 failing, 128 warnings

- **fail** `tasks[0].results[37].stats` quote_not_found: quote not found in the PDF text (p. 36): "36.034 | (29.264) | neither for time spent nor for grades achieved do we find significant interaction effects"
- **fail** `tasks[0].results[37].effect` quote_not_found: quote not found in the PDF text (p. 36): "36.034 | (29.264) | neither for time spent nor for grades achieved do we find significant interaction effects"
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[1].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[1].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[67].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[69].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[1].results[73].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[1].results[75].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[2].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[2].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[67].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[69].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `tasks[2].results[73].effect:n_obs` number_on_page_not_in_quote: n_obs = 1027 is on the cited page but not in the quote
- **warn** `tasks[2].results[75].effect:n_obs` number_on_page_not_in_quote: n_obs = 1041 is on the cited page but not in the quote
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “CV Treated” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “CV Control” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table S1].panels[0].rows[2]` exhibit_row_unreferenced: row “Constant” of Table S1 Panel A: Second stage carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[1].rows[2]` exhibit_row_unreferenced: row “Constant” of Table S1 Panel B: First stage carries coefficients but no estimate cites it
- **warn** `exhibits[Table S1].panels[1].header[4]` exhibit_column_unreferenced: column “Email Score (4)” of Table S1 Panel B: First stage is never cited although the panel is in use
- **warn** `exhibits[Table S1].panels[1].header[5]` exhibit_column_unreferenced: column “Ass. Score (5)” of Table S1 Panel B: First stage is never cited although the panel is in use
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 2 of 2; outcomes 3 of 5
- estimands: 102 in both runs, 84 only here, 0 only in r2
- estimates: 36 stable, 3 with a differing field, 96 without a counterpart in r2, 27 extra in r2
- design cells equal: study 12/14, tasks 12/12, arms 36/48
- design cells over 0 runs and the primary: 60 agree, 14 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[77]`: estimate E166_main: run r2 gives mean_ref=38.344, mean_treat=36.227, effect_value=None
- `tasks[1].results[77]`: estimate E172_main: run r2 gives mean_ref=35.552, mean_treat=41.525, effect_value=None
- `tasks[2].results[77]`: estimate E178_main: run r2 gives mean_ref=50.028, mean_treat=46.412, effect_value=None
- `study.identification_strategy`: 'random_assignment' by 2 of 3 readings; also instrumental_variable (1)
- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[1].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[2].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[2].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
- `tasks[2].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[2].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also representative_sample (1)
