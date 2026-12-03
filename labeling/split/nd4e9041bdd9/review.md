# Split extraction, a trial — Effectiveness of Informed AI Use on Clinical Competence of General Practitioners and Internists: Pre-Post Intervention Study (nd4e9041bdd9)

Four passes run 2026-12-03 05:31 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 85,112 input and 58,020 output tokens, about $0.87. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical competence assessment and perception survey | Participants completed multiple-choice questions evaluating diagnosis, treatment planning, and patient counseling based on clinical cases, and answered a 5-item perception survey about AI. | General practitioners and internists | p. 2 ✓ “Each participant completed a precourse test before accessing the recorded modules, followed by a postcourse test, in which AI assistance was permitted (ChatGPT [version 4.0; OpenAI]), to measure changes in clinical competence.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Precourse (Before AI training and use) | No AI assistance, before the tailored AI training course | General practitioners and internists | 326 | p. 5 ✓ “Of the eligible 1665 participants, 326 (19.6%) completed the precourse test, attended the course, and took the postcourse test.” | p. 3 ✓ “A crossover design was implemented, with participants allocated to 2 groups for the precourse test: group A received 25 MCQs, and group B received 23 MCQs of comparable difficulty.” |
| T1 | T1 |  |  | Postcourse (After AI training and informed use) | Allowed to use ChatGPT (version 4.0) after completing a 1.5-hour online tailored AI training course | General practitioners and internists | 326 | p. 5 ✓ “Of the eligible 1665 participants, 326 (19.6%) completed the precourse test, attended the course, and took the postcourse test.” | p. 4 ✓ “GPT-4.0 was selected as the designated large language model (LLM) for participants to use in the postcourse test.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Test results | Pass or Fail | up | performance | pass_rate | productivity_quality | worker | Passing threshold of 80% on the multiple-choice question test | p. 4 ✓ “the pass or fail status based on an 80% threshold in both tests” |
| O2 | Score | % | up | performance | rating | productivity_quality | worker | Percentage of correct answers on the clinical competence assessment | p. 4 ✓ “Primary outcomes were the clinical competence scores obtained in the precourse and postcourse tests” |
| O3 | Time taken | Minutes | down | performance | duration | productivity_time | worker | Total time taken to complete the test | p. 4 ✓ “and the total test completion time (min) before and after the course.” |
| O4 | Diagnosis score | % | up | performance | rating | productivity_quality | worker | Percentage of correct answers in the diagnosis skill domain | p. 7 ✓ “Significant score increases were observed across skills of diagnosis, treatment planning, and patient counseling” |
| O5 | Treatment planning score | % | up | performance | rating | productivity_quality | worker | Percentage of correct answers in the treatment planning skill domain | p. 7 ✓ “To determine whether the observed improvement was broad across all competencies or specific to certain skill areas, individual skill-specific performance was analyzed.” |
| O6 | Patient counseling score | % | up | performance | rating | productivity_quality | worker | Percentage of correct answers in the patient counseling skill domain | p. 4 ✓ “Secondary outcomes focused on skill-specific performance and included the number of correct answers per skill domain (diagnosis, treatment planning, and patient counseling)” |
| O7 | Average time per correct answer per skill | Minutes | down | performance | duration | productivity_time | worker | Summing the time spent on correct answers across all relevant case scenarios within each skill domain and dividing by the number of correct responses | p. 4 ✓ “The latter was calculated by summing the time spent on correct answers across all relevant case scenarios within each skill domain and dividing by the number of correct responses.” |
| O8 | Perception of AI accuracy in diagnosis | Response category | up | subjective |  | secondary_outcome | worker | Participants' responses to perception question 1 administered before and after the AI training course | p. 8 ✓ “The proportion of participants who believed AI to be highly accurate in diagnosis (question 1) and treatment planning (question 2) (>80% of the time) increased substantially.” |
| O9 | Perception of AI accuracy in treatment planning | Response category | up | subjective |  | secondary_outcome | worker | Participants' responses to perception question 2 administered before and after the AI training course | p. 4 ✓ “Perceptual changes were also evaluated, covering participants’ perceptions of AI accuracy in diagnosis and treatment planning” |
| O10 | Perception of AI time-saving potential | Response category | up | subjective |  | secondary_outcome | worker | Participants' responses to perception question 3 administered before and after the AI training course | p. 3 ✓ “These questions assessed participants’ perceptions of AI accuracy in diagnosis and treatment planning, its time-saving potential in clinical settings” |
| O11 | Perceived need for structured AI training | Response category | up | subjective |  | secondary_outcome | worker | Participants' responses to perception question 4 administered before and after the AI training course | p. 3 ✓ “the perceived need for structured AI training” |
| O12 | Willingness and confidence to incorporate AI into clinical practice | Response category | up | subjective |  | secondary_outcome | worker | Participants' responses to perception question 5 administered before and after the AI training course | p. 3 ✓ “and their willingness and confidence to incorporate AI into clinical practice (Multimedia Appendix 7).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  | Table 2 | In T1, T1 versus C on Test results, for full sample | p. 7 ✓ “Table 2 illustrates the impact of informed AI use on participants’ competence.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | pre_vs_post |  | Table 2 | In T1, T1 versus C on Score, for full sample | p. 7 ✓ “The mean score improved from 56.88% (SD 15.65%) to 77.56% (SD 12.71%), with a mean difference of 20.68% (P<.001).” |
| E3 | T1 | T1 vs C | O2 | GPs vs internists |  | interaction |  |  | In T1, T1 versus C on Score, for GPs vs internists | p. 10 ✓ “GPs demonstrated significantly greater improvement in test scores than internists (23.7% vs 13.7%, respectively).” |
| E4 | T1 | T1 vs C | O3 | full sample |  | pre_vs_post |  | Table 2 | In T1, T1 versus C on Time taken, for full sample | p. 7 ✓ “The mean time taken to complete the test increased slightly (by approximately 2 minutes) from before to after the course (40.25, SD 16.14 vs 42.29, SD 14.02 minutes; P=.03).” |
| E5 | T1 | T1 vs C | O4 | full sample |  | pre_vs_post |  | Table 3, Figure 3 | In T1, T1 versus C on Diagnosis score, for full sample | p. 7 ✓ “Significant score increases were observed across skills of diagnosis, treatment planning, and patient counseling (Table 3; Figure 3; P<.001 for all).” |
| E6 | T1 | T1 vs C | O5 | full sample |  | pre_vs_post |  | Table 3, Figure 3 | In T1, T1 versus C on Treatment planning score, for full sample | p. 8 ✓ “Skill-specific median scores before and after informed artificial intelligence (AI) use (N=326).” |
| E7 | T1 | T1 vs C | O6 | full sample |  | pre_vs_post |  | Table 3, Figure 3 | In T1, T1 versus C on Patient counseling score, for full sample | p. 8 ✓ “Median scores (% for diagnosis, treatment planning, and patient counseling before and after the AI training course.” |
| E8 | T1 | T1 vs C | O7 | full sample |  | pre_vs_post |  |  | In T1, T1 versus C on Average time per correct answer per skill, for full sample | p. 7 ✓ “However, the average time per correct answer per skill increased significantly after informed AI use” |
| E9 | T1 | T1 vs C | O8 | full sample |  | pre_vs_post |  | Figure 4 | In T1, T1 versus C on Perception of AI accuracy in diagnosis, for full sample | p. 8 ✓ “All 5 perception changes (questions 1-5) were statistically significant (Table S5 in Multimedia Appendix 4).” |
| E10 | T1 | T1 vs C | O8 | Unfamiliar vs familiar with AI |  | interaction |  |  | In T1, T1 versus C on Perception of AI accuracy in diagnosis, for Unfamiliar vs familiar with AI | p. 9 ✓ “participants who were unfamiliar with AI before the course exhibited a greater shift in their perception of AI diagnostic accuracy” |
| E11 | T1 | T1 vs C | O9 | full sample |  | pre_vs_post |  | Figure 4 | In T1, T1 versus C on Perception of AI accuracy in treatment planning, for full sample | p. 8 ✓ “participants’ perceptions of AI accuracy, time efficiency, and integration into clinical practice improved markedly in the postcourse perception assessment” |
| E12 | T1 | T1 vs C | O10 | full sample |  | pre_vs_post |  | Figure 4 | In T1, T1 versus C on Perception of AI time-saving potential, for full sample | p. 8 ✓ “More participants also recognized AI’s time-saving potential (question 3), with a significant shift toward believing that AI can reduce health care professionals’ workload by 50% or more.” |
| E13 | T1 | T1 vs C | O11 | full sample |  | pre_vs_post |  | Figure 4 | In T1, T1 versus C on Perceived need for structured AI training, for full sample | p. 8 ✓ “Additionally, structured AI training (question 4) was perceived as highly beneficial, with a notable rise in participants rating it as significantly effective.” |
| E14 | T1 | T1 vs C | O12 | full sample |  | pre_vs_post |  | Figure 4 | In T1, T1 versus C on Willingness and confidence to incorporate AI into clinical practice, for full sample | p. 8 ✓ “Confidence in and willingness to incorporate AI into clinical practice (question 5) also increased, with a greater proportion of participants feeling very willing and confident after the course and informed AI use.” |
| E15 | T1 | T1 vs C | O12 | Unfamiliar vs familiar with AI |  | interaction |  |  | In T1, T1 versus C on Willingness and confidence to incorporate AI into clinical practice, for Unfamiliar vs familiar with AI | p. 9 ✓ “and greater willingness and confidence to incorporate AI tools into clinical practice (P<.001; Table S6 in Multimedia Appendix 4).” |

## b. The exhibits as printed

### Table 1 (p. 6) — Participant demographics and baseline characteristics (n=326)a.

Cells found on the page: 27/27 (table_cells).

| Variable | Values |
|---|---|
| Sex, n (%) |  |
| Male | 193 (59.2) |
| Female | 133 (40.8) |
| Specialty, n (%) |  |
| GPb | 229 (70.2) |
| Internist | 97 (29.8) |
| Use of AIc in clinical practice, n (%) |  |
| Not at all | 139 (42.6) |
| Rarely | 69 (21.2) |
| Sometimes | 87 (26.7) |
| Often | 18 (5.5) |
| Almost every day | 13 (4) |
| Familiarity with AI, n (%) |  |
| GP (n=229) | 84 (36.7) |
| Internist (n=97) | 34 (35.1) |
| Received previous training in AI use, n (%) |  |
| Yes | 18 (5.5) |
| No | 308 (94.5) |
| Type of patients served, n (%) |  |
| Outpatients | 96 (29.4) |
| Inpatients | 57 (17.5) |
| Both | 173 (53.1) |
| Test results before the AI training course, n (%) |  |
| Fail | 305 (93.6) |
| Pass | 21 (6.4) |
| Age (y), median (IQR) | 31.00 (27.75-38.00) |
| GPs | 30.00 (27.00-37.00) |
| Internists | 35.00 (29.00-40.00) |
| Precourse score (%), median (IQR) | 57.00 (47.85-69.60) |
| Precourse score of GPs | 56.00 (44.00-64.00) |
| Precourse score of internists | 68.00 (52.00-74.00) |
| Time taken for precourse test (min), median (IQR) | 41.00 (27.00-56.00) |

*Notes:* aData are presented as counts (percentages) for categorical variables and as medians (IQRs) for continuous variables. bGP: general practitioner. cAI: artificial intelligence.

### Table 2 (p. 7) — Effect of informed artificial intelligence use on the participants’ competencies (n=326). Comparison of participants’ performance before and after the artificial intelligence training course.

Cells found on the page: 16/16 (table_cells).

| Variable | Before course | After course | Mean difference | Test statistic | P value |
|---|---|---|---|---|---|
| Test results, n (%) |  |  |  | χ2 1=153.55a | <.001 |
| Fail | 305 (93.6) | 135 (41.4) | —b |  |  |
| Pass | 21 (6.4) | 191 (58.6) | — |  |  |
| Score (%), mean (SD) | 56.88 (15.65) | 77.56 (12.71) | 20.69 | t=325–19.58c | <.001 |
| Time taken (min), mean (SD) | 40.25 (16.14) | 42.29 (14.02) | 2.04 | t=325–2.17c | .03 |

*Notes:* aMcNemar χ2. bNot applicable. cPaired samples t test.

### Table 3 (p. 7) — Score comparison for each skill (n=326)a.

Cells found on the page: 18/18 (table_cells).

| Skill | Precourse score (%), median (IQR) | Postcourse score (%), median (IQR) | z score | P valueb | Effect size, r |
|---|---|---|---|---|---|
| Skill 1: diagnosis | 61.54 (46.15-69.23) | 84.62 (76.90-92.30) | –12.57 | <.001 | 0.738 |
| Skill 2: treatment planning | 57.10 (42.14-70.00) | 80.00 (70.00-85.71) | –12.39 | <.001 | 0.686 |
| Skill 3: patient counseling | 50.00 (33.33-100.00) | 66.67 (50.00-100.00) | –7.75 | <.001 | 0.420 |

*Notes:* aComparison of participants’ precourse and postcourse scores across 3 assessed competencies: diagnosis, treatment planning, and patient counseling. Data are presented as median (IQR). bWilcoxon signed-rank test.

### Figure 1 (p. 4) — Figure 1. Study flow diagram. Participant recruitment and piloting (including test refinement), followed by precourse perception survey and competence test, artificial intelligence training course, and postcourse competence test and perception survey. Blue indicates preparatory phases, orange the intervention, and green postintervention assessments.

Study flow diagram.

### Figure 2 (p. 5) — Figure 2. Recruitment, eligibility screening, and participant inclusion flowchart. Of 2336 individuals who expressed interest, 671 (28.7%) were ineligible and 1665 (71.3%) were eligible. Among eligible individuals, 1339 (80.4%) did not enroll or did not complete the postcourse test, and 326 (19.6%) completed both tests and attended the artificial intelligence training course. Of these, 76 (23.3%) did not complete both perception assessments and 250 (76.7%) completed all study components. Red boxes indicate attrition or exclusion at each stage.

Recruitment, eligibility screening, and participant inclusion flowchart.

| label | value |
|---|---|
| individuals who expressed interest | 2336 |
| were ineligible | 671 (28.7%) |
| were eligible | 1665 (71.3%) |
| did not enroll or did not complete the postcourse test | 1339 (80.4%) |
| completed both tests and attended the artificial intelligence training course | 326 (19.6%) |
| did not complete both perception assessments | 76 (23.3%) |
| completed all study components | 250 (76.7%) |

Numbers found on the page: 7/7.

### Figure 3 (p. 8) — Figure 3. Skill-specific median scores before and after informed artificial intelligence (AI) use (N=326). Median scores (% for diagnosis, treatment planning, and patient counseling before and after the AI training course. Wilcoxon signed-rank tests showed statistically significant differences for all skills (P<.001).

Skill-specific median scores before and after informed AI use.

| label | value |
|---|---|
| N | 326 |
| P | <.001 |

Numbers found on the page: 2/2.

### Figure 4 (p. 9) — Figure 4. Changes in participants’ perceptions of artificial intelligence (AI) before and after the course. Stacked bar charts show participants’ responses to 5 perception questions administered before and after the AI training course. Each bar represents the percentage of participants selecting each response category. Dark green indicates very positive perceptions (>80%, significantly, or very willing), light green indicates intermediately positive perceptions (50%-80% or moderately; >50% for question 3), orange indicates conservative perceptions (<50% or slightly), and red represents uncertain or negative responses (“I do not know,” “no time saving,” or “not confident”).

Changes in participants' perceptions of artificial intelligence before and after the course.

| label | value |
|---|---|
| very positive perceptions | >80% |
| intermediately positive perceptions | 50%-80% |
| intermediately positive perceptions (question 3) | >50% |
| conservative perceptions | <50% |

Numbers found on the page: 4/4.

### Numbers stated in the text

- p. 3 ✓ “A crossover design was implemented, with participants allocated to 2 groups for the precourse test: group A received 25 MCQs, and group B received 23 MCQs of comparable difficulty.” — Allocation of participants to test groups
- p. 3 ✓ “No significant difference was observed in the GP-to-internist distribution between the 2 test-order groups (P=.11), supporting the comparability of participant composition.” — Comparability of participant composition between test-order groups
- p. 4 ✓ “Before the main study, a pilot group of 15 GPs and internists was recruited to follow the same study procedure, including attending the course and completing the tests.” — Pilot group sample size
- p. 4 ✓ “The 15 pilot participants were excluded from the final analysis.” — Exclusion of pilot participants
- p. 5 ✓ “A total of 2336 individuals completed the recruitment form, of whom 1665 (71.3%) met the eligibility criteria by belonging to the target specialties and providing valid medical licensure.” — Initial recruitment and eligibility numbers
- p. 5 ✓ “The remaining 671 (28.7%) individuals were excluded for lacking licensure or for being medical students, specialists, or professionals outside the core medical field.” — Exclusion numbers for ineligibility
- p. 5 ✓ “Of the eligible 1665 participants, 326 (19.6%) completed the precourse test, attended the course, and took the postcourse test.” — Final cohort completing the main study steps
- p. 5 ✓ “Of the 326 participants, 250 (76.7%) also completed the precourse and postcourse perception assessments.” — Cohort completing perception assessments
- p. 5 ✓ “Table 1 summarizes the demographics of the 326 participants (male: n=193, 59.2%; median age 31, IQR 27.75-38 y).” — Demographics of final sample
- p. 5 ✓ “Most participants (n=208, 63.8%) reported little to no previous use of AI in clinical practice, and 308 (94.5%) had no previous AI training.” — Baseline AI use and training
- p. 5 ✓ “Nearly half (n=173, 53.1%) served both inpatients and outpatients.” — Proportion serving both patient types
- p. 5 ✓ “The baseline median score on the precourse test was 57% (47.9%-69.6%), with a median completion time of 41.0 (27.0-56.0) minutes.” — Baseline test scores and completion time
- p. 6 ✓ “To validate the crossover design, precourse scores (P=.65), postcourse scores (P=.65), and score differences (P=.15) were compared between groups A and B, along with pass and fail comparisons between test sets A and B at both time points (pretest: P=.31; posttest: P=.19; Table S1 in Multimedia Appendix 4).” — Statistical validation of the crossover design
- p. 7 ✓ “The proportion of participants who passed the test after taking the course and being allowed to use AI increased significantly (P<.001).” — Significant increase in pass rate
- p. 7 ✓ “The mean score improved from 56.88% (SD 15.65%) to 77.56% (SD 12.71%), with a mean difference of 20.68% (P<.001).” — Pre- and post-course mean score improvement
- p. 7 ✓ “The mean time taken to complete the test increased slightly (by approximately 2 minutes) from before to after the course (40.25, SD 16.14 vs 42.29, SD 14.02 minutes; P=.03).” — Change in test completion time
- p. 7 ✓ “Score improvements were analyzed across participant characteristics (Table S2 in Multimedia Appendix 4), revealing no significant differences except between GPs and internists, with the former showing significantly greater improvement than the latter (23.7%, SD 19.1% vs 13.7%, SD 17.3%; P<.001).” — Comparison of score improvement by specialty
- p. 7 ✓ “Spearman correlation analysis revealed a statistically significant weak negative correlation between participants’ age and score difference (ρ=–0.143; P=.01).” — Correlation between age and score difference
- p. 9 ✓ “However, participants who were unfamiliar with AI before the course exhibited a greater shift in their perception of AI diagnostic accuracy (P=.01) and greater willingness and confidence to incorporate AI tools into clinical practice (P<.001; Table S6 in Multimedia Appendix 4).” — Perception shift among participants unfamiliar with AI
- p. 10 ✓ “The observed improvement in competence scores (57%-78%) is substantial.” — Substantial improvement in competence scores
- p. 10 ✓ “An interesting finding was that GPs demonstrated significantly greater improvement in test scores than internists (23.7% vs 13.7%, respectively).” — Score improvement difference between GPs and internists
- p. 10 ✓ “Additionally, many participants were new to structured AI use; most (308/326, 94.5%) had no previous AI training, and approximately two-thirds (208/326, 63.8%) reported little to no previous AI use.” — Lack of previous AI training and use
- p. 10 ✓ “Following the intervention, the percentage of participants who perceived high accuracy (>80%) of optimally used AI platforms in diagnosis and treatment planning domains nearly tripled.” — Increased perception of AI diagnostic and treatment accuracy

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on Test results, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Table 2, col P value, row Test results, n (%) | McNemar test for change in pass rate |  | 6.4 |  |  | 58.6 |  |  |  |  | mean_difference | percentage points |  |  |  | <.001 | χ2 1=153.55 |  | p. 7 ✓ “The proportion of participants who passed the test after taking the course and being allowed to use AI increased significantly (P<.001).” | p. 7 ✓ “The proportion of participants who passed the test after taking the course and being allowed to use AI increased significantly (P<.001).” |

*Why est_E1 is the main estimate:* Main table reporting primary outcome.

### E2 — In T1, T1 versus C on Score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | Table 2, col Mean difference, row Score (%), mean (SD) | Paired samples t test |  | 56.88 | 15.65 |  | 77.56 | 12.71 |  | 20.69 | 20.69 | mean_difference | percent |  |  |  | <.001 | t=325–19.58 |  | p. 7 ✓ “The mean score improved from 56.88% (SD 15.65%) to 77.56% (SD 12.71%), with a mean difference of 20.68% (P<.001).” | p. 7 ✓ “The mean score improved from 56.88% (SD 15.65%) to 77.56% (SD 12.71%), with a mean difference of 20.68% (P<.001).” |

*Why est_E2 is the main estimate:* Main table reporting primary outcome.

### E3 — In T1, T1 versus C on Score, for GPs vs internists

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | text | Comparison of score improvements between GPs and internists |  | 13.7 | 17.3 |  | 23.7 | 19.1 |  |  |  | interaction | percent |  |  |  | <.001 |  |  | p. 7 ✓ “Score improvements were analyzed across participant characteristics (Table S2 in Multimedia Appendix 4), revealing no significant differences except between GPs and internists, with the former showing significantly greater improvement than the latter (23.7%, SD 19.1% vs 13.7%, SD 17.3%; P<.001).” |  |

*Why est_E3 is the main estimate:* Only specification reported for this interaction in the main text.

### E4 — In T1, T1 versus C on Time taken, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 2, col Mean difference, row Time taken (min), mean (SD) | Paired samples t test |  | 40.25 | 16.14 |  | 42.29 | 14.02 |  | 2.04 | 2.04 | mean_difference | minutes |  |  | 0.03 | .03 | t=325–2.17 |  | p. 7 ✓ “The mean time taken to complete the test increased slightly (by approximately 2 minutes) from before to after the course (40.25, SD 16.14 vs 42.29, SD 14.02 minutes; P=.03).” | p. 7 ✓ “The mean time taken to complete the test increased slightly (by approximately 2 minutes) from before to after the course (40.25, SD 16.14 vs 42.29, SD 14.02 minutes; P=.03).” |

*Why est_E4 is the main estimate:* Main table reporting primary outcome.

### E5 — In T1, T1 versus C on Diagnosis score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 3, col Effect size, r, row Skill 1: diagnosis | Wilcoxon signed-rank test |  | 61.54 |  |  | 84.62 |  |  | 0.738 | 0.738 | other | r |  |  |  | <.001 | –12.57 |  | p. 7 ✓ “Skill 1: diagnosis \| 61.54 (46.15-69.23) \| 84.62 (76.90-92.30) \| –12.57 \| <.001 \| 0.738” |  |

*Why est_E5 is the main estimate:* Main skill-specific results in Table 3.

### E6 — In T1, T1 versus C on Treatment planning score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 3, col Effect size, r, row Skill 2: treatment planning | Wilcoxon signed-rank test |  | 57.1 |  |  | 80.0 |  |  | 0.686 | 0.686 | other | r |  |  |  | <.001 | –12.39 |  | p. 7 ✓ “Skill 2: treatment planning \| 57.10 (42.14-70.00) \| 80.00 (70.00-85.71) \| –12.39 \| <.001 \| 0.686” |  |

*Why est_E6 is the main estimate:* Main skill-specific results in Table 3.

### E7 — In T1, T1 versus C on Patient counseling score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Table 3, col Effect size, r, row Skill 3: patient counseling | Wilcoxon signed-rank test |  | 50.0 |  |  | 66.67 |  |  | 0.420 | 0.42 | other | r |  |  |  | <.001 | –7.75 |  | p. 7 ✓ “Skill 3: patient counseling \| 50.00 (33.33-100.00) \| 66.67 (50.00-100.00) \| –7.75 \| <.001 \| 0.420” |  |

*Why est_E7 is the main estimate:* Main skill-specific results in Table 3.

### E8 — In T1, T1 versus C on Average time per correct answer per skill, for full sample

*No estimate mapped.*

### E9 — In T1, T1 versus C on Perception of AI accuracy in diagnosis, for full sample

*No estimate mapped.*

### E10 — In T1, T1 versus C on Perception of AI accuracy in diagnosis, for Unfamiliar vs familiar with AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Comparison of perception shift based on familiarity with AI |  |  |  |  |  |  |  |  |  | interaction | response category |  |  | 0.01 | .01 |  |  | p. 9 ✓ “However, participants who were unfamiliar with AI before the course exhibited a greater shift in their perception of AI diagnostic accuracy (P=.01) and greater willingness and confidence to incorporate AI tools into clinical practice (P<.001; Table S6 in Multimedia Appendix 4).” |  |

*Why est_E10 is the main estimate:* Only specification reported for this interaction in the main text.

### E11 — In T1, T1 versus C on Perception of AI accuracy in treatment planning, for full sample

*No estimate mapped.*

### E12 — In T1, T1 versus C on Perception of AI time-saving potential, for full sample

*No estimate mapped.*

### E13 — In T1, T1 versus C on Perceived need for structured AI training, for full sample

*No estimate mapped.*

### E14 — In T1, T1 versus C on Willingness and confidence to incorporate AI into clinical practice, for full sample

*No estimate mapped.*

### E15 — In T1, T1 versus C on Willingness and confidence to incorporate AI into clinical practice, for Unfamiliar vs familiar with AI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | text | Comparison of perception shift based on familiarity with AI |  |  |  |  |  |  |  |  |  | interaction | response category |  |  |  | <.001 |  |  | p. 9 ✓ “However, participants who were unfamiliar with AI before the course exhibited a greater shift in their perception of AI diagnostic accuracy (P=.01) and greater willingness and confidence to incorporate AI tools into clinical practice (P<.001; Table S6 in Multimedia Appendix 4).” |  |

*Why est_E15 is the main estimate:* Only specification reported for this interaction in the main text.

### Estimands without a number

- E8: The effect on average time per correct answer is reported in Table S3 in Multimedia Appendix 4, but no numbers are printed in the main text.
- E9: Figure 4 displays results visually as stacked bar charts without exact effect sizes, and statistical tests are reported in Table S5 in Multimedia Appendix 4.
- E11: Figure 4 displays results visually as stacked bar charts without exact effect sizes, and statistical tests are reported in Table S5 in Multimedia Appendix 4.
- E12: Figure 4 displays results visually as stacked bar charts without exact effect sizes, and statistical tests are reported in Table S5 in Multimedia Appendix 4.
- E13: Figure 4 displays results visually as stacked bar charts without exact effect sizes, and statistical tests are reported in Table S5 in Multimedia Appendix 4.
- E14: Figure 4 displays results visually as stacked bar charts without exact effect sizes, and statistical tests are reported in Table S5 in Multimedia Appendix 4.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "quasi_experiment" (p. 2 ✓) |
| identification_strategy | "pre_post" (p. 2 ✓) |
| experimental_design | "within_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 326 (p. 5 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 3 ✓) |
| focus_topic | "other" [proposed: clinical competence] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates a tailored AI training course alongside AI access, comparing pre-intervention without AI to post-intervention with AI access using a crossover design for test questions." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical competence assessment" |
| task_label | "analytical_problem_solving" (p. 3 ✓) |
| soc_major_group | "29" (p. 3 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Participants completed a test set of MCQs (set A or B) before the course and the alternate set after the course." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Precourse (Before AI training and use)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "GPs, encompassing family medicine specialists and internists, including those pursuing subspecialty training after internal medicine" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Saudi Arabia", "Syria", "Egypt", "Algeria", "Jordan"] (p. 6 ✓) |
| n_arm | 326 (p. 5 ✓) |
| arm_description | "No AI assistance, before the tailored AI training course" (p. 3 ✓) |
| arm_notes | "This arm captures the baseline pre-training and pre-AI access state." |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Postcourse (After AI training and informed use)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "GPs, encompassing family medicine specialists and internists, including those pursuing subspecialty training after internal medicine" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Saudi Arabia", "Syria", "Egypt", "Algeria", "Jordan"] (p. 6 ✓) |
| n_arm | 326 (p. 5 ✓) |
| arm_description | "Allowed to use ChatGPT (version 4.0) after completing a 1.5-hour online tailored AI training course" (p. 4 ✓) |
| arm_notes | "The intervention uniquely combined ChatGPT access with a tailored 1.5-hour AI training course." |
| ai_model | "ChatGPT (version 4.0; OpenAI)" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 18 result row(s) (9 reference-arm rows, 18 marked main). Quotes found: 67/67.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Test results | full sample |  | reference | ✓ |  | 6.4 |  |  |  |  | Table 2, col P value, row Test results, n (%) |
| T1 | T1 | C | Test results | full sample |  | main | ✓ |  | 58.6 |  |  |  | <.001 | Table 2, col P value, row Test results, n (%) |
| T1 | C |  | Score | full sample |  | reference | ✓ |  | 56.88 | 15.65 |  |  |  | Table 2, col Mean difference, row Score (%), mean (SD) |
| T1 | T1 | C | Score | full sample |  | main | ✓ |  | 77.56 | 12.71 | 20.69 |  | <.001 | Table 2, col Mean difference, row Score (%), mean (SD) |
| T1 | C |  | Score | GPs vs internists |  | reference | ✓ |  | 13.7 | 17.3 |  |  |  | text |
| T1 | T1 | C | Score | GPs vs internists |  | main | ✓ |  | 23.7 | 19.1 |  |  | <.001 | text |
| T1 | C |  | Time taken | full sample |  | reference | ✓ |  | 40.25 | 16.14 |  |  |  | Table 2, col Mean difference, row Time taken (min), mean (SD) |
| T1 | T1 | C | Time taken | full sample |  | main | ✓ |  | 42.29 | 14.02 | 2.04 |  | 0.03 | Table 2, col Mean difference, row Time taken (min), mean (SD) |
| T1 | C |  | Diagnosis score | full sample |  | reference | ✓ |  | 61.54 |  |  |  |  | Table 3, col Effect size, r, row Skill 1: diagnosis |
| T1 | T1 | C | Diagnosis score | full sample |  | main | ✓ |  | 84.62 |  | 0.738 |  | <.001 | Table 3, col Effect size, r, row Skill 1: diagnosis |
| T1 | C |  | Treatment planning score | full sample |  | reference | ✓ |  | 57.1 |  |  |  |  | Table 3, col Effect size, r, row Skill 2: treatment planning |
| T1 | T1 | C | Treatment planning score | full sample |  | main | ✓ |  | 80.0 |  | 0.686 |  | <.001 | Table 3, col Effect size, r, row Skill 2: treatment planning |
| T1 | C |  | Patient counseling score | full sample |  | reference | ✓ |  | 50.0 |  |  |  |  | Table 3, col Effect size, r, row Skill 3: patient counseling |
| T1 | T1 | C | Patient counseling score | full sample |  | main | ✓ |  | 66.67 |  | 0.420 |  | <.001 | Table 3, col Effect size, r, row Skill 3: patient counseling |
| T1 | C |  | Perception of AI accuracy in diagnosis | Unfamiliar vs familiar with AI |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perception of AI accuracy in diagnosis | Unfamiliar vs familiar with AI |  | main | ✓ |  |  |  |  |  | 0.01 | text |
| T1 | C |  | Willingness and confidence to incorporate AI into clinical practice | Unfamiliar vs familiar with AI |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Willingness and confidence to incorporate AI into clinical practice | Unfamiliar vs familiar with AI |  | main | ✓ |  |  |  |  |  | <.001 | text |

### Checks: 3 failing, 9 warnings

- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 58.6 does not appear in its quote
- **fail** `tasks[0].results[3].effect:effect_value` number_not_in_quote: effect_value = 20.69 does not appear in its quote
- **fail** `tasks[0].results[7].effect:effect_value` number_not_in_quote: effect_value = 2.04 does not appear in its quote
- **warn** `estimates[est_E1]` number_not_in_source_row: mean_ref = 6.4 is not in the cited row “Test results, n (%)” nor its SE row
- **warn** `estimates[est_E1]` number_not_in_source_row: mean_treat = 58.6 is not in the cited row “Test results, n (%)” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[1]` exhibit_row_unreferenced: row “Fail” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “Pass” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Before course” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “After course” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “Test statistic” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Precourse score (%), median (IQR)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Postcourse score (%), median (IQR)” of Table 3 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 12 of 12
- estimands: 15 in both runs, 0 only here, 0 only in r2
- estimates: 9 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 15/16
- design cells over 0 runs and the primary: 32 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
