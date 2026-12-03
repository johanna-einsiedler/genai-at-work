# Split extraction, a trial — ChatGPT Access and Writing Skill: A Bayesian Reanalysis of an Online Randomized Experiment (ndf7074ede80)

Four passes run 2026-12-03 05:36 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 117,035 input and 60,480 output tokens, about $0.96. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | occupation-specific writing task | Participants completed an occupation-specific writing task (the second of two tasks) with or without access to ChatGPT, and a follow-up survey two months later. | College-educated professionals | p. 4 ✓ “College-educated professionals recruited on Prolific, working in marketing, grant writing, consulting, data analysis, human resources, and management, completed two occupation-specific writing tasks under a monetary incentive.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Comparison | instructed to create an account on Overleaf, a document editor, and were not given ChatGPT access for the second task | College-educated professionals | 187 | p. 40 ✓ “Primary sample (linear and convex conditions) 172 187” | p. 12 ✓ “Participants in the comparison condition were instructed to create an account on Overleaf, a document editor, and were not given ChatGPT access for the second task” |
| T1 | T1 |  |  | ChatGPT access | instructed to create a ChatGPT account and told they could use it on the second task | College-educated professionals | 172 | p. 40 ✓ “Primary sample (linear and convex conditions) 172” | p. 12 ✓ “After the first task, participants in the access condition were instructed to create a ChatGPT account and told they could use it on the second task.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | second-task writing grade | 1 to 7 scale | up | performance | rating | productivity_quality | output | rated each essay on a 1–7 scale for writing quality | p. 13 ✓ “Graders who were not told the writer’s condition rated each essay on a 1–7 scale for overall quality, writing quality, content quality, and originality.” |
| O2 | content minus writing interaction | difference in standardized interactions | neutral | performance | rating | productivity_quality | output | writing and content grades were modeled jointly with a residual correlation; the estimand is the content interaction minus the writing interaction | p. 17 ✓ “For Hypothesis 2, writing and content grades were modeled jointly with a residual correlation; the estimand is the content interaction minus the writing interaction.” |
| O3 | originality minus writing log standard-deviation ratio | difference in log standard-deviation ratios | neutral | performance | dispersion | performance_dispersion | output | a location-scale model let the mean and the standard deviation of each grade differ by condition | p. 17 ✓ “For Hypothesis 3, a location-scale model let the mean and the standard deviation of each grade differ by condition, with no other predictors” |
| O4 | felt effectiveness | 1 to 10 scale | up | subjective |  | secondary_outcome | worker | single item rated from 1 to 10 asking how skilled or effective the person felt on the task just completed | p. 14 ✓ “Two single items, each rated from 1 to 10, ask how skilled or effective the person felt on the task just completed and how much the person enjoyed it.” |
| O5 | enjoyment | 1 to 10 scale | up | subjective |  | secondary_outcome | worker | single item rated from 1 to 10 asking how much the person enjoyed the task | p. 14 ✓ “Two single items, each rated from 1 to 10, ask how skilled or effective the person felt on the task just completed and how much the person enjoyed it.” |
| O6 | workplace adoption of ChatGPT | percentage points | up | behaviour |  | adoption_usage | worker | self-reported use of ChatGPT or a similar chatbot in their job in the past week | p. 13 ✓ “At the two-month follow-up, participants reported whether they had used ChatGPT or a similar chatbot in their job in the past week.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | first-task writing grade |  | interaction |  | Table 3, Figure 2 | In T1, T1 versus C on O1, for first-task writing grade. | p. 21 ✓ “In the access group, second-task writing grades depended less on first-task writing grades than in the comparison group: the condition-by-baseline interaction was −0.159” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 2 | In T1, T1 versus C on O2. | p. 21 ✓ “The content interaction minus the writing interaction was −0.01 [−0.14, 0.11], with P(direction) = .423, an interval that includes zero” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 2 | In T1, T1 versus C on O3. | p. 21 ✓ “The originality-minus-writing difference in log standard-deviation ratios was −0.01 [−0.14, 0.12], with P(direction) = .576” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 2 | In T1, T1 versus C on O4. | p. 21 ✓ “The condition effect on felt effectiveness on the second task was 0.12 [−0.06, 0.29], with P(direction) = .905” |
| E5 | T1 | T1 vs C | O4 | first-essay overall grade |  | interaction |  | Table 3, Figure 2 | In T1, T1 versus C on O4, for first-essay overall grade. | p. 21 ✓ “the condition-by-grade interaction for felt effectiveness was −0.11 [−0.27, 0.06], with P(direction) = .894” |
| E6 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 2 | In T1, T1 versus C on O5. | p. 21 ✓ “Access was associated with higher enjoyment of the second task, 0.44 [0.29, 0.60], with P(direction) = 1.000” |
| E7 | T1 | T1 vs C | O5 | first-essay overall grade |  | interaction |  | Table 3, Figure 2 | In T1, T1 versus C on O5, for first-essay overall grade. | p. 21 ✓ “the condition-by-grade interaction for enjoyment was 0.04 [−0.11, 0.19], with P(direction) = .299” |
| E8 | T1 | T1 vs C | O6 | full sample | two-month follow-up | ai_vs_no_ai |  | Table 4, Figure 2 | In T1, T1 versus C on O6, at two-month follow-up. | p. 24 ✓ “Two months later, the risk difference in use at work was 13.4 [3.0, 23.5] percentage points, with P(difference > 0) = .994” |

## b. The exhibits as printed

### Table 1 (p. 39) — Baseline Characteristics by Condition

Cells found on the page: 60/60 (table_cells).

| Characteristic | ChatGPT access | Comparison | Std. diff. |
|---|---|---|---|
| Occupation, n (%) |  |  |  |
| Marketing | 20 (9.2) | 27 (11.5) | −0.08 |
| Grant writing | 37 (17.0) | 37 (15.7) | 0.03 |
| Consulting | 25 (11.5) | 30 (12.8) | −0.04 |
| Data analysis | 23 (10.6) | 26 (11.1) | −0.02 |
| Human resources | 23 (10.6) | 14 (6.0) | 0.17 |
| Management | 90 (41.3) | 101 (43.0) | −0.03 |
| Employment status: full-time, n (%) | 182 (86.7) | 176 (77.9) | 0.23 |
| Tenure in occupation, M (SD) | 10.07 (8.45) | 10.49 (9.24) | −0.05 |
| Weekly hours, M (SD) | 38.29 (9.62) | 37.74 (10.73) | 0.05 |
| Did similar task in job, n (%) | 144 (67.0) | 163 (69.7) | −0.06 |
| Prior use of ChatGPT before Task 1a, n (%) | 69 (32.9) | 69 (30.4) | 0.05 |
| Aware of ChatGPT before Task 1a, n (%) | 146 (68.2) | 168 (71.8) | −0.08 |
| Reported ChatGPT use, Task 2b,c, n (%) | 173 (80.5) | 21 (9.0) | — |
| Task realism, M (SD) | 4.01 (0.76) | 4.07 (0.86) | −0.07 |
| Payment: linear, n (%) | 81 (37.2) | 90 (38.3) | — |
| Payment: convex, n (%) | 91 (41.7) | 97 (41.3) | — |
| Payment: exact-time, n (%) | 46 (21.1) | 48 (20.4) | — |
| Task order: Task A first, n (%) | 107 (49.1) | 132 (56.2) | −0.14 |
| First-essay writing grade (1–7), M (SD) | 4.05 (1.48) | 3.88 (1.51) | 0.11 |
| First-essay content grade (1–7), M (SD) | 3.77 (1.49) | 3.64 (1.53) | 0.09 |
| First-essay originality grade (1–7), M (SD) | 3.74 (1.39) | 3.68 (1.42) | 0.04 |
| First-essay overall grade (1–7), M (SD) | 3.77 (1.46) | 3.63 (1.46) | 0.10 |
| Felt effectiveness, Task 1 (1–10), M (SD) | 6.90 (2.13) | 6.89 (2.09) | 0.00 |
| Enjoyment, Task 1 (1–10), M (SD) | 6.34 (2.37) | 6.30 (2.54) | 0.02 |
| Two-month follow-up completedb, n (%) | 174 (79.8) | 186 (79.1) | — |

*Notes:* Note. n = 218 (ChatGPT access) and 235 (comparison). Percentages, means, and standard deviations are computed among the participants who answered each item, so for items with missing responses the denominator is smaller than n. Age, gender, and race or ethnicity were not released in the archival data. Standardized differences are shown for characteristics measured before assignment with two levels or a mean; the payment condition has three levels and the two rows marked b were measured after assignment, so those cells are left blank. Grader agreement on writing grades: ICC(1) = .38, ICC(k) = .63; mean graders per essay = 2.72. ICC = intraclass correlation coefficient; Std. diff. = standardized difference.a Asked before Task 1; adoption-model covariate only (missing values imputed). b Measured after assignment; descriptive only. c Options: yes, no, does not know ChatGPT.

### Table 2 (p. 40) — Samples and Outcome Availability by Condition

Cells found on the page: 18/18 (table_cells).

|  | ChatGPT access | Comparison | Total |
|---|---|---|---|
| Randomized | 218 | 235 | 453 |
| Primary sample (linear and convex conditions) | 172 | 187 | 359 |
| Exact-time condition (exploratory) | 46 | 48 | 94 |
| Writing, content, and originality grades available | 167 | 186 | 353 |
| Felt effectiveness and enjoyment available | 170 | 187 | 357 |
| Two-month adoption item answered | 139 | 150 | 289 |

*Notes:* Note. Counts correspond to Figure 1. Small counts are reported exactly.

### Table 3 (p. 41) — Posterior Summaries for Hypotheses 1–5

Cells found on the page: 21/21 (table_cells).

| Hypothesis and estimand | Mdn [95% CrI] | P(direction) |
|---|---|---|
| H1: condition × first-task writing grade | −0.159 [−0.317, −0.002] | .976 |
| H2: content minus writing interaction | −0.01 [−0.14, 0.11] | .423 |
| H3: originality minus writing log SD ratio | −0.01 [−0.14, 0.12] | .576 |
| H4: condition, felt effectiveness | 0.12 [−0.06, 0.29] | .905 |
| H4: condition × first-essay overall grade | −0.11 [−0.27, 0.06] | .894 |
| H5: condition, enjoyment | 0.44 [0.29, 0.60] | 1.000 |
| H5: condition × first-essay overall grade | 0.04 [−0.11, 0.19] | .299 |

*Notes:* Note. Primary sample. First-task writing, content, and overall grades are centered at the primary-sample mean and divided by the comparison group’s standard deviation of the same grade, second-task writing and content grades are rescaled with the mean and standard deviation of the matching first-task grade, and second-task originality grades and the felt effectiveness and enjoyment ratings of both tasks are standardized to a mean of 0 and a standard deviation of 1 in the primary sample. Hypothesis 5 is secondary. Estimates are on the standardized scale defined in Method, so no separate standardized column is shown; the Hypothesis 3 estimate is a difference of log SD ratios. Analysis ns (complete case): Hypothesis 1 = 352; Hypothesis 2 = 352; Hypothesis 3 = 353; Hypothesis 4 = 352; Hypothesis 5 = 352. Mdn = posterior median; CrI = 95% equal-tailed credible interval; P(direction) = posterior probability that the effect is in the predicted direction; SD = standard deviation.

### Table 4 (p. 42) — Two-Month Adoption by Condition

Cells found on the page: 11/11 (table_cells).

| Analysis | Access % | Comparison % | RD, pp [95% CrI] | P(RD > 0) |
|---|---|---|---|---|
| MI (primary) | 42.2 | 28.8 | 13.4 [3.0, 23.5] | .994 |
| Complete case | 41.8 | 28.3 | 13.5 [3.1, 23.7] | .995 |
| Tipping-point range | — | — | 10.1 to 17.2 | — |
| Lee (2009) trim | — | — | 14.3 to 15.7 | — |

*Notes:* Note. Secondary outcome. Condition percentages are model-standardized margins; their difference need not equal the median risk difference. Tipping-point and trimming rows give ranges of the risk difference; condition percentages and P are not defined for them, so those cells are left blank. The multiple-imputation (primary) estimate uses n = 359 and the complete-case estimate n = 276. CrI = 95% equal-tailed credible interval; MI = multiple imputation; P = posterior probability that the risk difference is greater than zero; pp = percentage points; RD = risk difference.

### Figure 1 (p. 43) — Participant Flow (CONSORT 2025)

Flow chart depicting participant counts from randomization to analyzed samples, detailed in the caption text.

### Figure 2 (p. 44) — Effects of ChatGPT Access on Grades, Ratings, and Adoption

Forest plot visualizing the posterior medians, 95% credible intervals, and P(direction) for effects on grades, ratings, and adoption outcomes.

### Numbers stated in the text

- p. 4 ✓ “A follow-up survey two months later invited everyone who completed the main survey (Noy & Zhang, 2023b, p. 6), and 42% of the access group and 27% of the comparison group reported using ChatGPT in their jobs in the past week (Noy & Zhang, 2023a, p. 190).” — ChatGPT usage rates at the two-month follow-up
- p. 5 ✓ “ACCESS TO CHATGPT AND WRITING SKILL 5 raised issues resolved per hour by 15% on average, and the gains accrued disproportionately to less experienced and lower-skill agents (Brynjolfsson et al., 2025, pp. 889–890” — Conversational assistant productivity effects on support agents
- p. 5 ✓ “In an experiment with 758 consultants, those given access to an artificial intelligence (AI) tool completed 12.2% more tasks, 25.1% more quickly, with higher quality on tasks inside the tool’s capabilities, but were 19% less likely to reach a correct solution on a task chosen to lie outside them (Dell’Acqua et al., 2026, p. 403), and relatively lower-skilled consultants gained the most (Dell’Acqua et al., 2026, pp. 410–411).” — Effect of an AI tool on consultants' task performance
- p. 5 ✓ “Developers with an AI pair programmer completed a coding task 55.8% faster, and those with less programming experience benefited the most (Peng et al., 2023, pp. 1–2).” — Effect of an AI pair programmer on coding speed
- p. 5 ✓ “High school students with GPT-4 access improved their grades while they had it, but when access was taken away, students who had used an interface that mimicked standard ChatGPT performed 17% worse than students who never had access (Bastani et al., 2025, p. 1).” — Performance drop among students after ChatGPT access removed
- p. 5 ✓ “In a study of 54 participants writing essays, reported in a preprint that has not been peer reviewed, those who used a language model showed the weakest neural connectivity, reported low ownership of their essays, and were less able to quote from essays they had just written (Kosmyna et al., 2025, p. 2).” — Cognitive and ownership effects on participants writing essays
- p. 10 ✓ “The original authors’ published analysis sample is 453 participants (Noy & Zhang, 2023a, p. 187), whereas the supplement reports that recruitment stopped at 450 responses (Noy & Zhang, 2023b, p. 8); neither source explains the difference.” — Discrepancy in original published sample size
- p. 11 ✓ “The primary sample is the participants in the linear and convex incentive conditions, 359; the exact-time condition is described but not modeled (see Appendix, Exploratory Analyses and Model Checks Not Built).” — Participant count in the primary sample
- p. 11 ✓ “Each complete-case model analyzes the participants in the primary sample with the outcome and all baseline covariates observed: n = 352 for Hypothesis 1, 352 for Hypothesis 2, 353 for Hypothesis 3, 352 for Hypothesis 4, 352 for Hypothesis 5, and 276 for adoption; the adoption count is for the complete-case adoption model, and the primary adoption estimate, by multiple imputation, uses all 359 participants in the primary sample.” — Sample sizes for the complete-case models and multiple imputation
- p. 12 ✓ “For payment scheme, the first 189 respondents were assigned with a Qualtrics random-integer function; because it did not produce the intended 40/40/20 split, the original authors then used the Qualtrics randomly present element feature with allocations of 36% linear, 42% convex, and 22% exact-time (Noy & Zhang, 2023b, p. 8).” — Randomization assignment proportions for payment schemes
- p. 13 ✓ “Following the original authors’ code (Noy, 2023), every grader whose grades correlate below .10 with those of the other graders who saw the same essays was screened out (in the original report, 23 of 148 graders; Noy & Zhang, 2023b, p. 7), and each person-level score was the mean of the remaining graders’ ratings.” — Number of graders excluded for low correlation
- p. 13 ✓ “In the original report, each essay had three graders, and the mean within-essay correlation among graders was .44 (Noy & Zhang, 2023a, p. 187).” — Number of graders per essay and their mean correlation
- p. 15 ✓ “Recruitment ended when the original authors ran out of funds at 450 responses, short of the 600 they had registered, because screening and grading cost more than expected (Noy & Zhang, 2023b, p. 8).” — Actual versus registered number of responses
- p. 18 ✓ “TO CHATGPT AND WRITING SKILL 18 95% of their mass between −1 and 1; the coefficients of the covariates receive Normal(0, 1) priors in every model, including the adoption model; and the residual standard deviations in the models for Hypotheses 1, 2, 4, and 5 receive Exponential(1) priors” — Prior distribution definitions for model parameters
- p. 18 ✓ “This Hypothesis 3 log-SD prior places about 95% of its mass on multiplicative factors for the access-to-comparison ratio of standard deviations between about 0.38 and 2.66.” — Prior probability mass for standard deviation ratios
- p. 18 ✓ “Each model was run with 8 chains of 4,000 warmup and 4,000 sampling iterations, a target acceptance rate of .99, and a maximum tree depth of 15.” — Sampler parameters for Bayesian models
- p. 18 ✓ “A model was reported only if every parameter had R-hat of 1.01 or less (Vehtari et al., 2021), bulk and tail effective sample sizes of at least 400, no divergent transitions, an energy Bayesian fraction of missing information (E-BFMI) of at least 0.3, and a Monte Carlo standard error (MCSE) of the posterior median” — Diagnostic criteria used for reporting Bayesian models
- p. 20 ✓ “For adoption, missing follow-up responses were multiply imputed (50 imputations), and the result was compared with complete-case estimates, a tipping-point analysis that shifted the imputed values, and bounds that trimmed the group with more respondents (Lee, 2009).” — Number of imputations for missing adoption data
- p. 20 ✓ “The exploratory analyses were the censored models for Hypotheses 1 and 3, the ordinal models for Hypotheses 4 and 5 (see Models), and a multilevel refit of the Hypothesis 1 model on the individual writing ratings, with grader and person random intercepts, fit to the ratings of both essays without restriction to the second essay (1,918 ratings of 705 essays), which was reported as an exploratory grader-level model and not as a check on Hypothesis 1.” — Sample size in terms of ratings and essays for the grader-level exploratory model
- p. 21 ✓ “In the access group, second-task writing grades depended less on first-task writing grades than in the comparison group: the condition-by-baseline interaction was −0.159 [−0.317, −0.002], with P(direction) = .976 (Hypothesis 1).” — Posterior estimate for the Hypothesis 1 interaction
- p. 21 ✓ “The content interaction minus the writing interaction was −0.01 [−0.14, 0.11], with P(direction) = .423, an interval that includes zero, so the data do not distinguish the two interactions (Hypothesis 2).” — Posterior estimate for the Hypothesis 2 contrast
- p. 21 ✓ “The originality-minus-writing difference in log standard-deviation ratios was −0.01 [−0.14, 0.12], with P(direction) = .576 (Hypothesis 3).” — Posterior estimate for the Hypothesis 3 contrast
- p. 21 ✓ “The condition effect on felt effectiveness on the second task was 0.12 [−0.06, 0.29], with P(direction) = .905, an interval that includes zero, and the condition-by-grade interaction for felt effectiveness was −0.11 [−0.27, 0.06], with P(direction) = .894 (Hypothesis 4).” — Posterior estimates for Hypothesis 4 on felt effectiveness
- p. 21 ✓ “Access was associated with higher enjoyment of the second task, 0.44 [0.29, 0.60], with P(direction) = 1.000, and the condition-by-grade interaction for enjoyment was 0.04 [−0.11, 0.19], with P(direction) = .299 (Hypothesis 5).” — Posterior estimates for Hypothesis 5 on enjoyment
- p. 22 ✓ “Under the three alternative priors, the complete-case adoption risk difference from the corrected follow-up analysis ranged from 12.2 to 14.0 percentage points.” — Sensitivity range of the complete-case adoption risk difference
- p. 22 ✓ “The ordinary least squares estimates had the same signs as the posterior medians; for Hypothesis 1 the estimate was −0.17, with an HC3 95% confidence interval of [−0.35, 0.02] and a person-bootstrap interval of [−0.35, 0.02], and for the condition effect on enjoyment it was 0.45, with intervals of [0.28, 0.61] and [0.28, 0.61].” — Ordinary least squares estimates for H1 and enjoyment
- p. 22 ✓ “Among the exploratory models, censored models for the bounded grades gave a Hypothesis 1 interaction of −0.18 [−0.34, −0.01], with P(direction) = .983, and a Hypothesis 3 contrast of −0.03 [−0.24, 0.19], with P(direction) = .595.” — Exploratory censored model estimates for Hypotheses 1 and 3
- p. 22 ✓ “Ordinal models gave, on the log-odds scale, condition effects of 0.38 [0.00, 0.75], with P(direction) = .977, on felt effectiveness and 1.17 [0.79, 1.57], with P(direction) = 1.000, on enjoyment, and condition-by-grade interactions of −0.28 [−0.63, 0.07], with P(direction) = .937, and 0.14 [−0.22, 0.50], with P(direction) = .227, respectively.” — Exploratory ordinal model estimates for felt effectiveness and enjoyment
- p. 22 ✓ “The grader-level model with grader and person random intercepts gave −0.09 [−0.18, −0.01], with P(direction) = .981, but because it pooled the ratings of the first and second essays, it is not a direct check on Hypothesis 1.” — Exploratory grader-level model estimate
- p. 22 ✓ “The adoption item was answered by 139 of 172 participants in the access group and 150 of 187 in the comparison group (Table 2).” — Follow-up response counts for the adoption item by condition
- p. 23 ✗ “Over all 359 participants in the primary sample, the multiple-imputation risk difference was 13.4 [3.0, 23.5] percentage points, with P(difference > 0) = .994, and model-standardized adoption was 42.2% in the access group and 28.8% in the comparison group.” — Multiple-imputation risk difference and group adoption rates
- p. 23 ✓ “Among the 276 participants with the adoption item and every covariate observed, the complete-case risk difference was 13.5 [3.1, 23.7] percentage points, with P(difference > 0) = .995.” — Complete-case risk difference in adoption
- p. 23 ✓ “The tipping-point analysis gave risk differences of 10.1 to 17.2 percentage points, and the trimming bounds, which assume that access moved follow-up response in one direction only, were 14.3 to 15.7 percentage points.” — Risk differences from tipping-point and trimming analyses
- p. 24 ✓ “Two months later, the risk difference in use at work was 13.4 [3.0, 23.5] percentage points, with P(difference > 0) = .994, estimated in the corrected follow-up analysis after a disclosed code correction (see Appendix, Adoption Analyses Reestimated After a Code Correction).” — Effect estimate of early access on workplace adoption at two months
- p. 37 ✓ “The corrected complete-case analysis used 276 participants, and the tipping-point analysis used 345 of the 359 participants in the primary sample (14 left out for a missing covariate).” — Participant counts for corrected complete-case and tipping-point analyses

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on O1, for first-task writing grade.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1 | main | Table 3, col Mdn [95% CrI], row H1: condition × first-task writing grade | Bayesian regression |  |  |  |  |  |  | 352 | −0.159 | -0.159 | regression_coefficient | sd_units |  | [-0.317, -0.002] |  | .976 |  |  | p. 41 ✓ “H1: condition × first-task writing grade \| −0.159 [−0.317, −0.002] \| .976” | p. 21 ✓ “In the access group, second-task writing grades depended less on first-task writing grades than in the comparison group: the condition-by-baseline interaction was −0.159 [−0.317, −0.002], with P(direction) = .976 (Hypothesis 1).” |
| est_1_2 | robustness | text | Ordinary least squares |  |  |  |  |  |  |  | −0.17 | -0.17 | regression_coefficient | sd_units |  | [-0.35, 0.02] |  |  |  |  | p. 22 ✓ “The ordinary least squares estimates had the same signs as the posterior medians; for Hypothesis 1 the estimate was −0.17, with an HC3 95% confidence interval of [−0.35, 0.02] and a person-bootstrap interval of [−0.35, 0.02]” |  |
| est_1_3 | robustness | text | Censored model |  |  |  |  |  |  |  | −0.18 | -0.18 | regression_coefficient | sd_units |  | [-0.34, -0.01] |  | .983 |  |  | p. 22 ✓ “Among the exploratory models, censored models for the bounded grades gave a Hypothesis 1 interaction of −0.18 [−0.34, −0.01], with P(direction) = .983” |  |
| est_1_4 | robustness | text | Grader-level model with random intercepts |  |  |  |  |  |  |  | −0.09 | -0.09 | regression_coefficient | sd_units |  | [-0.18, -0.01] |  | .981 |  |  | p. 22 ✓ “The grader-level model with grader and person random intercepts gave −0.09 [−0.18, −0.01], with P(direction) = .981” |  |
| est_1_5 | robustness | text | Bayesian regression with halved prior scales |  |  |  |  |  |  |  | −0.147 | -0.147 | regression_coefficient | sd_units |  | [-0.301, 0.004] |  | .972 |  |  | p. 22 ✓ “the largest change was for Hypothesis 1 under halved scales, −0.147 [−0.301, 0.004], with P(direction) = .972” |  |

*Why est_1_1 is the main estimate:* Main table reporting Bayesian posteriors for the hypotheses.

### E2 — In T1, T1 versus C on O2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_1 | main | Table 3, col Mdn [95% CrI], row H2: content minus writing interaction | Joint model of correlated grades |  |  |  |  |  |  | 352 | −0.01 | -0.01 | other | sd_units |  | [-0.14, 0.11] |  | .423 |  |  | p. 41 ✓ “H2: content minus writing interaction \| −0.01 [−0.14, 0.11] \| .423” | p. 21 ✓ “The content interaction minus the writing interaction was −0.01 [−0.14, 0.11], with P(direction) = .423, an interval that includes zero, so the data do not distinguish the two interactions (Hypothesis 2).” |

*Why est_2_1 is the main estimate:* Main table reporting Bayesian posteriors.

### E3 — In T1, T1 versus C on O3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_1 | main | Table 3, col Mdn [95% CrI], row H3: originality minus writing log SD ratio | Location-scale model |  |  |  |  |  |  | 353 | −0.01 | -0.01 | other | difference of log SD ratios |  | [-0.14, 0.12] |  | .576 |  |  | p. 41 ✓ “H3: originality minus writing log SD ratio \| −0.01 [−0.14, 0.12] \| .576” | p. 21 ✓ “The originality-minus-writing difference in log standard-deviation ratios was −0.01 [−0.14, 0.12], with P(direction) = .576 (Hypothesis 3).” |
| est_3_2 | robustness | text | Censored model |  |  |  |  |  |  |  | −0.03 | -0.03 | other | difference of log SD ratios |  | [-0.24, 0.19] |  | .595 |  |  | p. 22 ✓ “and a Hypothesis 3 contrast of −0.03 [−0.24, 0.19], with P(direction) = .595.” |  |

*Why est_3_1 is the main estimate:* Main table reporting Bayesian posteriors.

### E4 — In T1, T1 versus C on O4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_1 | main | Table 3, col Mdn [95% CrI], row H4: condition, felt effectiveness | Bayesian regression |  |  |  |  |  |  | 352 | 0.12 | 0.12 | regression_coefficient | sd_units |  | [-0.06, 0.29] |  | .905 |  |  | p. 41 ✓ “H4: condition, felt effectiveness \| 0.12 [−0.06, 0.29] \| .905” | p. 21 ✓ “The condition effect on felt effectiveness on the second task was 0.12 [−0.06, 0.29], with P(direction) = .905” |
| est_4_2 | robustness | text | Ordinal model |  |  |  |  |  |  |  | 0.38 | 0.38 | regression_coefficient | log odds |  | [0.0, 0.75] |  | .977 |  |  | p. 22 ✓ “Ordinal models gave, on the log-odds scale, condition effects of 0.38 [0.00, 0.75], with P(direction) = .977, on felt effectiveness” |  |

*Why est_4_1 is the main estimate:* Main table reporting Bayesian posteriors.

### E5 — In T1, T1 versus C on O4, for first-essay overall grade.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1 | main | Table 3, col Mdn [95% CrI], row H4: condition × first-essay overall grade | Bayesian regression |  |  |  |  |  |  | 352 | −0.11 | -0.11 | regression_coefficient | sd_units |  | [-0.27, 0.06] |  | .894 |  |  | p. 41 ✓ “H4: condition × first-essay overall grade \| −0.11 [−0.27, 0.06] \| .894” | p. 21 ✓ “and the condition-by-grade interaction for felt effectiveness was −0.11 [−0.27, 0.06], with P(direction) = .894 (Hypothesis 4).” |
| est_5_2 | robustness | text | Ordinal model |  |  |  |  |  |  |  | −0.28 | -0.28 | regression_coefficient | log odds |  | [-0.63, 0.07] |  | .937 |  |  | p. 22 ✓ “and condition-by-grade interactions of −0.28 [−0.63, 0.07], with P(direction) = .937, and 0.14 [−0.22, 0.50], with P(direction) = .227, respectively.” |  |

*Why est_5_1 is the main estimate:* Main table reporting Bayesian posteriors.

### E6 — In T1, T1 versus C on O5.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1 | main | Table 3, col Mdn [95% CrI], row H5: condition, enjoyment | Bayesian regression |  |  |  |  |  |  | 352 | 0.44 | 0.44 | regression_coefficient | sd_units |  | [0.29, 0.6] |  | 1.000 |  |  | p. 41 ✓ “H5: condition, enjoyment \| 0.44 [0.29, 0.60] \| 1.000” | p. 21 ✓ “Access was associated with higher enjoyment of the second task, 0.44 [0.29, 0.60], with P(direction) = 1.000” |
| est_6_2 | robustness | text | Ordinary least squares |  |  |  |  |  |  |  | 0.45 | 0.45 | regression_coefficient | sd_units |  | [0.28, 0.61] |  |  |  |  | p. 22 ✓ “and for the condition effect on enjoyment it was 0.45, with intervals of [0.28, 0.61] and [0.28, 0.61].” |  |
| est_6_3 | robustness | text | Ordinal model |  |  |  |  |  |  |  | 1.17 | 1.17 | regression_coefficient | log odds |  | [0.79, 1.57] |  | 1.000 |  |  | p. 22 ✓ “and 1.17 [0.79, 1.57], with P(direction) = 1.000, on enjoyment” |  |

*Why est_6_1 is the main estimate:* Main table reporting Bayesian posteriors.

### E7 — In T1, T1 versus C on O5, for first-essay overall grade.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1 | main | Table 3, col Mdn [95% CrI], row H5: condition × first-essay overall grade | Bayesian regression |  |  |  |  |  |  | 352 | 0.04 | 0.04 | regression_coefficient | sd_units |  | [-0.11, 0.19] |  | .299 |  |  | p. 41 ✓ “H5: condition × first-essay overall grade \| 0.04 [−0.11, 0.19] \| .299” | p. 21 ✓ “and the condition-by-grade interaction for enjoyment was 0.04 [−0.11, 0.19], with P(direction) = .299 (Hypothesis 5).” |
| est_7_2 | robustness | text | Ordinal model |  |  |  |  |  |  |  | 0.14 | 0.14 | regression_coefficient | log odds |  | [-0.22, 0.5] |  | .227 |  |  | p. 22 ✓ “and condition-by-grade interactions of −0.28 [−0.63, 0.07], with P(direction) = .937, and 0.14 [−0.22, 0.50], with P(direction) = .227, respectively.” |  |

*Why est_7_1 is the main estimate:* Main table reporting Bayesian posteriors.

### E8 — In T1, T1 versus C on O6, at two-month follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_1 | main | Table 4, col RD, pp [95% CrI], row MI (primary) | Multiple imputation |  | 28.8 |  |  | 42.2 |  | 359 | 13.4 | 13.4 | mean_difference | percentage points |  | [3.0, 23.5] |  | .994 |  |  | p. 42 ✓ “MI (primary) \| 42.2 \| 28.8 \| 13.4 [3.0, 23.5] \| .994” | p. 23 ✗ “Over all 359 participants in the primary sample, the multiple-imputation risk difference was 13.4 [3.0, 23.5] percentage points, with P(difference > 0) = .994, and model-standardized adoption was 42.2% in the access group and 28.8% in the comparison group.” |
| est_8_2 | robustness | Table 4, col RD, pp [95% CrI], row Complete case | Complete case |  | 28.3 |  |  | 41.8 |  | 276 | 13.5 | 13.5 | mean_difference | percentage points |  | [3.1, 23.7] |  | .995 |  |  | p. 42 ✓ “Complete case \| 41.8 \| 28.3 \| 13.5 [3.1, 23.7] \| .995” | p. 23 ✓ “Among the 276 participants with the adoption item and every covariate observed, the complete-case risk difference was 13.5 [3.1, 23.7] percentage points, with P(difference > 0) = .995.” |

*Why est_8_1 is the main estimate:* Multiple imputation model indicated as primary in table note.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 12 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 10 ✓) |
| period_start_year | 2023 (p. 15 ✓) |
| period_start_month | 1 |
| period_end_year | 2023 (p. 15 ✓) |
| period_end_month | 4 |
| sample_size | 359 (p. 11 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| preregistration_id | "AEARCTR-0010882" (p. 9 ✓) |
| also_reported_in | "Noy & Zhang, 2023a" (p. 1 ✓) |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | ["substitute_complement", "inequality"] (p. 6 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "This is a reanalysis of the Noy & Zhang (2023) experiment using Bayesian models to explore heterogeneous effects on productivity and well-being." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "occupation-specific writing task" |
| task_label | "writing_editing" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Participants completed a first writing task (pretest) and then a second task (posttest). The treatment interventions were applied to the second task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Comparison" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 12 ✓) |
| sample_population | "College-educated professionals" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 187 (p. 40 ✓) |
| arm_description | "instructed to create an account on Overleaf, a document editor, and were not given ChatGPT access for the second task" (p. 12 ✓) |
| arm_notes | "Completed the same two tasks as the treatment group but using Overleaf for the second task instead of ChatGPT." |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT access" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "College-educated professionals" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 172 (p. 40 ✓) |
| arm_description | "instructed to create a ChatGPT account and told they could use it on the second task" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| ai_use_required | "optional" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 27 result row(s) (8 reference-arm rows, 16 marked main). Quotes found: 89/92.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | second-task writing grade | first-task writing grade |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Mdn [95% CrI], row H1: condition × first-task writing grade |
| T1 | T1 | C | second-task writing grade | first-task writing grade |  | main | ✓ |  |  |  | −0.159 |  | .976 | Table 3, col Mdn [95% CrI], row H1: condition × first-task writing grade |
| T1 | T1 | C | second-task writing grade | first-task writing grade |  | robustness |  |  |  |  | −0.17 |  |  | text |
| T1 | T1 | C | second-task writing grade | first-task writing grade |  | robustness |  |  |  |  | −0.18 |  | .983 | text |
| T1 | T1 | C | second-task writing grade | first-task writing grade |  | robustness |  |  |  |  | −0.09 |  | .981 | text |
| T1 | T1 | C | second-task writing grade | first-task writing grade |  | robustness |  |  |  |  | −0.147 |  | .972 | text |
| T1 | C |  | content minus writing interaction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Mdn [95% CrI], row H2: content minus writing interaction |
| T1 | T1 | C | content minus writing interaction | full sample |  | main | ✓ |  |  |  | −0.01 |  | .423 | Table 3, col Mdn [95% CrI], row H2: content minus writing interaction |
| T1 | C |  | originality minus writing log standard-deviation ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Mdn [95% CrI], row H3: originality minus writing log SD ratio |
| T1 | T1 | C | originality minus writing log standard-deviation ratio | full sample |  | main | ✓ |  |  |  | −0.01 |  | .576 | Table 3, col Mdn [95% CrI], row H3: originality minus writing log SD ratio |
| T1 | T1 | C | originality minus writing log standard-deviation ratio | full sample |  | robustness |  |  |  |  | −0.03 |  | .595 | text |
| T1 | C |  | felt effectiveness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Mdn [95% CrI], row H4: condition, felt effectiveness |
| T1 | T1 | C | felt effectiveness | full sample |  | main | ✓ |  |  |  | 0.12 |  | .905 | Table 3, col Mdn [95% CrI], row H4: condition, felt effectiveness |
| T1 | T1 | C | felt effectiveness | full sample |  | robustness |  |  |  |  | 0.38 |  | .977 | text |
| T1 | C |  | felt effectiveness | first-essay overall grade |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Mdn [95% CrI], row H4: condition × first-essay overall grade |
| T1 | T1 | C | felt effectiveness | first-essay overall grade |  | main | ✓ |  |  |  | −0.11 |  | .894 | Table 3, col Mdn [95% CrI], row H4: condition × first-essay overall grade |
| T1 | T1 | C | felt effectiveness | first-essay overall grade |  | robustness |  |  |  |  | −0.28 |  | .937 | text |
| T1 | C |  | enjoyment | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Mdn [95% CrI], row H5: condition, enjoyment |
| T1 | T1 | C | enjoyment | full sample |  | main | ✓ |  |  |  | 0.44 |  | 1.000 | Table 3, col Mdn [95% CrI], row H5: condition, enjoyment |
| T1 | T1 | C | enjoyment | full sample |  | robustness |  |  |  |  | 0.45 |  |  | text |
| T1 | T1 | C | enjoyment | full sample |  | robustness |  |  |  |  | 1.17 |  | 1.000 | text |
| T1 | C |  | enjoyment | first-essay overall grade |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Mdn [95% CrI], row H5: condition × first-essay overall grade |
| T1 | T1 | C | enjoyment | first-essay overall grade |  | main | ✓ |  |  |  | 0.04 |  | .299 | Table 3, col Mdn [95% CrI], row H5: condition × first-essay overall grade |
| T1 | T1 | C | enjoyment | first-essay overall grade |  | robustness |  |  |  |  | 0.14 |  | .227 | text |
| T1 | C |  | workplace adoption of ChatGPT | full sample | two-month follow-up | reference | ✓ |  | 28.8 |  |  |  |  | Table 4, col RD, pp [95% CrI], row MI (primary) |
| T1 | T1 | C | workplace adoption of ChatGPT | full sample | two-month follow-up | main | ✓ |  | 42.2 |  | 13.4 |  | .994 | Table 4, col RD, pp [95% CrI], row MI (primary) |
| T1 | T1 | C | workplace adoption of ChatGPT | full sample | two-month follow-up | robustness |  |  | 41.8 |  | 13.5 |  | .995 | Table 4, col RD, pp [95% CrI], row Complete case |

### Checks: 4 failing, 20 warnings

- **fail** `tasks[0].results[24].stats` quote_not_found: quote not found in the PDF text (p. 42): "MI (primary) | 42.2 | 28.8 | 13.4 [3.0, 23.5] | .994 | Over all 359 participants in the primary sample, the multiple-imp"
- **fail** `tasks[0].results[25].stats` quote_not_found: quote not found in the PDF text (p. 42): "MI (primary) | 42.2 | 28.8 | 13.4 [3.0, 23.5] | .994 | Over all 359 participants in the primary sample, the multiple-imp"
- **fail** `tasks[0].results[25].effect` quote_not_found: quote not found in the PDF text (p. 42): "MI (primary) | 42.2 | 28.8 | 13.4 [3.0, 23.5] | .994 | Over all 359 participants in the primary sample, the multiple-imp"
- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2023 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 352 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 352 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 353 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 352 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 352 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Access %” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “Comparison %” of Table 4 is never cited although the panel is in use
- **info** `estimates[est_1_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_1_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_1_3]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_1_4]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_1_5]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_5_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_5_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_7_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_7_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_8_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_8_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 6 of 6
- estimands: 8 in both runs, 0 only here, 0 only in r2
- estimates: 19 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 14/16
- design cells over 0 runs and the primary: 29 agree, 4 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.preregistered`: 'no' by 2 of 3 readings; also yes (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also inequality (1)
- `study.focus_topic_secondary`: 3 readings, no majority: ('inequality', 'substitute_complement') (1), ('inequality',) (1), ('productivity',) (1)
- `tasks[0].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
