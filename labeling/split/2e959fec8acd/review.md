# Split extraction, a trial — Optimizing academic engagement and mental health through AI: an experimental study on LLM integration in higher education (2e959fec8acd)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 104,395 input and 60,167 output tokens, about $0.93. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Critical essay writing | Participants wrote a critical essay on the impact of globalization on contemporary culture using a computer. | undergraduate students enrolled in humanities and arts programs | p. 5 ✓ “All participants were asked to complete the same academic writing task: a critical essay on the topic “The impact of globalization on contemporary culture”, to be written in 45 m using a computer.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | No access to LLMs or external writing tools. Received standard writing prompt. | undergraduate students |  |  | p. 5 ✓ “In the control condition, students received the following prompt: “Write a critical essay on the impact of globalization, using the provided readings. Structure your argument and support it with speciﬁc examples.”” |
| T1 | T1 |  |  | Unguided LLM use | Access to GPT-4 via a monitored interface with no additional instructions, training, or support. | undergraduate students |  |  | p. 5 ✓ “In the unguided LLM use condition, students were given access to GPT-4 and instructed: “You may use the language model (LLM) in any way you ﬁnd useful to complete your essay.”” |
| T2 | T1 |  |  | Guided LLM use | Access to GPT-4 with a 10-minute orientation on effective prompting, critical evaluation, and ethical use, plus specific instructions. | undergraduate students |  |  | p. 5 ✓ “In the guided LLM use condition, participants received the following prompt: “Write a critical essay on the impact of globalization. Use the language model (LLM) to help you generate ideas, organize your arguments, and improve clarity.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_quality | Academic writing quality | Performance Score | up | performance | rating | productivity_quality | output | Automated scoring using Grammarly for Education platform | p. 6 ✓ “Grammarly automatically generated a Performance Score, ranging from 0 to 100, which served as the primary indicator of overall text quality.” |
| o_mh | Perceived psychological well-being | score on a 5-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported using the Ryff Psychological Well-Being Scale (PWBS) | p. 6 ✓ “Perceived psychological well-being was assessed using the Ryﬀ Psychological Well-Being Scale (PWBS) (Ryﬀ, 1989).” |
| o_eng | Academic engagement | score on a 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported using the Utrecht Work Engagement Scale—Student Version (UWES-S) | p. 6 ✓ “Academic engagement was measured using the Utrecht Work Engagement Scale—Student Version (UWES-S) (Schaufeli et al., 2002).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_qual_g_c | T1 | T2 vs C | o_quality | full sample |  | ai_vs_no_ai |  | TABLE /two.tnum, TABLE /three.tnum | In Critical essay writing, Guided LLM use versus Control on Academic writing quality. | p. 8 ✓ “The results strongly support Hypothesis 1, demonstrating that students who received structured guidance using LLMs achieved signiﬁcantly higher academic writing quality than those in both the unguided and control groups.” |
| e_qual_u_c | T1 | T1 vs C | o_quality | full sample |  | ai_vs_no_ai |  | TABLE /two.tnum, TABLE /three.tnum | In Critical essay writing, Unguided LLM use versus Control on Academic writing quality. | p. 10 ✓ “The unguided group signiﬁcantly outperformed the control group, indicating that basic interaction with the tool—through prompts, content generation, or surface-level feedback—was suﬃcient to raise writing quality.” |
| e_qual_g_u | T1 | T2 vs T1 | o_quality | full sample |  | ai_vs_ai |  | TABLE /two.tnum, TABLE /three.tnum | In Critical essay writing, Guided LLM use versus Unguided LLM use on Academic writing quality. | p. 7 ✓ “All pairwise comparisons were statistically signiﬁcant after Bonferroni correction ( p < 0.001), as Table 3 shows.” |
| e_mh_g_c | T1 | T2 vs C | o_mh | full sample |  | ai_vs_no_ai |  | TABLE /four.tnum, TABLE /five.tnum | In Critical essay writing, Guided LLM use versus Control on Perceived psychological well-being. | p. 7 ✓ “Students in the guided use condition reported signiﬁcantly higher mental health scores ( M = 4.15, SE = 0.076) than the control group ( M = 3.81, SE = 0.069, p = 0.003), as Table 4 shows.” |
| e_mh_u_c | T1 | T1 vs C | o_mh | full sample |  | ai_vs_no_ai |  | TABLE /four.tnum, TABLE /five.tnum | In Critical essay writing, Unguided LLM use versus Control on Perceived psychological well-being. | p. 8 ✓ “However, for perceived mental health, the unguided group ( M = 3.91, SE = 0.076) did not diﬀer signiﬁcantly from the control group ( M = 3.81, SE = 0.069, p = 0.984)” |
| e_mh_g_u | T1 | T2 vs T1 | o_mh | full sample |  | ai_vs_ai |  | TABLE /four.tnum, TABLE /five.tnum | In Critical essay writing, Guided LLM use versus Unguided LLM use on Perceived psychological well-being. | p. 7 ✓ “As Table 5 shows, the diﬀerence between the guided and unguided groups ( M = 3.91, SE = 0.076) approached statistical signiﬁcance (p = 0.070)” |
| e_eng_g_c | T1 | T2 vs C | o_eng | full sample |  | ai_vs_no_ai |  | TABLE /six.tnum, TABLE /seven.tnum | In Critical essay writing, Guided LLM use versus Control on Academic engagement. | p. 7 ✓ “Students in the guided LLM use group reported the highest engagement scores ( M = 14.67, SE = 0.304), signiﬁcantly higher than the control group (M = 13.17, SE = 0.275, p < 0.001), as Table 6 shows.” |
| e_eng_u_c | T1 | T1 vs C | o_eng | full sample |  | ai_vs_no_ai |  | TABLE /six.tnum, TABLE /seven.tnum | In Critical essay writing, Unguided LLM use versus Control on Academic engagement. | p. 7 ✓ “Although the unguided use group ( M = 13.74, SE = 0.302) scored higher than the control group, this diﬀerence was not statistically signiﬁcant (p = 0.485)” |
| e_eng_g_u | T1 | T2 vs T1 | o_eng | full sample |  | ai_vs_ai |  | TABLE /six.tnum, TABLE /seven.tnum | In Critical essay writing, Guided LLM use versus Unguided LLM use on Academic engagement. | p. 8 ✓ “The diﬀerence between the unguided and guided conditions ( M = 14.67, SE = 0.30) was marginal (p = 0.093).” |

## b. The exhibits as printed

### TABLE /one.tnum (p. 7) — Descriptive statistics and pearson correlations between study variables (N = /two.tnum/eight.tnum/eight.tnum).

Cells found on the page: 18/18 (table_cells).

| Variable | M | SD | /one.tnum | /two.tnum | /three.tnum | /four.tnum |
|---|---|---|---|---|---|---|
| 1. Academic performance | 44.37 | 13.46 | — |  |  |  |
| 2. Text quality | 123.74 | 22.86 | .258∗∗ | — |  |  |
| 3. Mental health | 3.82 | 0.82 | .329∗∗ | .406∗∗ | — |  |
| 4. Academic engagement | 13.64 | 2.86 | .272∗∗ | .280∗∗ | .568∗∗ | — |

*Notes:* N = 288 refers to the total number of participants who completed a ll measures and were included in the descriptive statistics and Pearson correlations. However, only N = 246 participants who passed the manipulation check were retained for the main ANCO V A analyses. M= mean; SD = standard deviation. ∗∗ p < 0.01.

### TABLE /two.tnum (p. 7) — Estimated marginal means for academic writing quality (controlling for academic performance).

Cells found on the page: 12/12 (table_cells).

| Intervention | Mean | SE | /nine.tnum/five.tnum% CI lower | /nine.tnum/five.tnum% CI upper |
|---|---|---|---|---|
| Control | 109.61 | 0.70 | 108.23 | 110.99 |
| Unguided LLM use | 129.61 | 0.77 | 128.10 | 131.13 |
| Guided LLM use | 151.35 | 0.78 | 149.82 | 152.87 |

*Notes:* Note. Means are estimated marginal means adjusted for the covariate (academic performance).

### TABLE /three.tnum (p. 8) — Pairwise comparisons—academic writing quality.

Cells found on the page: 15/15 (table_cells).

| Comparison | Mean diﬀerence (I–J) | SE | p | /nine.tnum/five.tnum%CI Lower | /nine.tnum/five.tnum%CI upper |
|---|---|---|---|---|---|
| Guided LLM use—control | 41.73 | 1.05 | < 0.001 | 39.20 | 44.27 |
| Guided LLM use—unguided use | 21.73 | 1.09 | < 0.001 | 19.11 | 24.36 |
| Unguided LLM use—control | 20.00 | 1.05 | < 0.001 | 17.48 | 22.52 |

*Notes:* SE = standard error; CI = conﬁdence interval. Pairwise comparisons were adjusted us ing the Bonferroni correction.

### TABLE /four.tnum (p. 8) — Estimated marginal means for perceived mental health (controlling for academic performance).

Cells found on the page: 12/12 (table_cells).

| Intervention | Mean | SE | /nine.tnum/five.tnum%CI lower | /nine.tnum/five.tnum%CI upper |
|---|---|---|---|---|
| Control | 3.81 | 0.069 | 3.67 | 3.94 |
| Unguided LLM use | 3.91 | 0.076 | 3.76 | 4.06 |
| Guided LLM use | 4.15 | 0.076 | 4.00 | 4.30 |

*Notes:* Means are estimated marginal means adjusted for the covariate (a cademic performance).

### TABLE /five.tnum (p. 9) — Pairwise Comparisons – Mental Health.

Cells found on the page: 15/15 (table_cells).

| Comparison | Mean diﬀerence (I–J) | SE | p | /nine.tnum/five.tnum% CI Lower | /nine.tnum/five.tnum% CI Upper |
|---|---|---|---|---|---|
| Guided LLM use—control | 0.35 | 0.10 | .003 | 0.10 | 0.59 |
| Guided LLM use—unguided Use | 0.24 | 0.11 | 0.070 | − 0.01 | 0.50 |
| Unguided LLM use—control | 0.10 | 0.10 | 0.984 | − 0.35 | 0.15 |

*Notes:* SE, standard error; CI, conﬁdence interval. Pairwise comparisons w ere adjusted using the Bonferroni correction.

### TABLE /six.tnum (p. 9) — Estimated marginal means for academic engagement (controlling for academic performance).

Cells found on the page: 12/12 (table_cells).

| Intervention | Mean | SE | /nine.tnum/five.tnum%CI lower | /nine.tnum/five.tnum% CI upper |
|---|---|---|---|---|
| Control | 13.17 | 0.28 | 12.62 | 13.71 |
| Unguided LLM use | 13.74 | 0.30 | 13.15 | 14.34 |
| Guided LLM use | 14.67 | 0.30 | 14.07 | 15.27 |

*Notes:* Means are estimated marginal means adjusted for the covariate (a cademic performance).

### TABLE /seven.tnum (p. 10) — Pairwise comparisons—academic engagement.

Cells found on the page: 15/15 (table_cells).

| Comparison | Mean diﬀerence (I–J) | SE | p | /nine.tnum/five.tnum%CI lower | /nine.tnum/five.tnum%CI upper |
|---|---|---|---|---|---|
| Guided LLM use—control | 1.51 | 0.41 | < 0.001 | 0.51 | 2.50 |
| Guided LLM use—unguided use | 0.93 | 0.43 | 0.093 | − 0.10 | 1.96 |
| Unguided LLM use—control | 0.58 | 0.41 | 0.485 | − 0.41 | 1.57 |

*Notes:* SE, standard error; CI, conﬁdence interval. Pairwise comparisons w ere adjusted using the Bonferroni correction.

### Numbers stated in the text

- p. 4 ✓ “Setting the alpha level at 0.05, power at 0.80, and anticipating a small to medium eﬀect size ( f = 0.20), the estimated minimum sample size was N = 246.” — power analysis for minimum sample size
- p. 4 ✓ “The ﬁnal sample consisted of two hundred and eighty eight undergraduate students enrolled in humanities and arts programs at an international university in China.” — final sample size of students
- p. 5 ✓ “Of the approximately three hundred and twenty ﬁve students approached across the four courses, two hundred and eighty eight undergraduate (88.6%) agreed to participate and completed all study components.” — recruitment and participation rate
- p. 5 ✓ “The ﬁnal sample included one hundred and sixty eight male students (58.3%) and one hundred and twenty female students (41.7%), ranging in age from 18 to 22 years ( M = 19.88, SD = 1.50).” — demographic breakdown by gender and age
- p. 5 ✓ “On average, participants in the experimental conditions spent between 25 and 35 m actively interacting with the LLM during the task.” — time spent interacting with LLM
- p. 6 ✓ “As a result, the ﬁnal sample included two hundred and forty six participants who successfully passed the manipulation check and were eligible for analysis.” — sample size after manipulation check
- p. 6 ✓ “In the current sample, internal consistency was acceptable (α = 0.78).” — internal consistency of measurement scale
- p. 6 ✓ “In the present study, the scale demonstrated good internal consistency ( α = 0.89).” — internal consistency of engagement scale
- p. 6 ✓ “The scores ranged from 18 to 78, with a mean of 44.37 (SD = 13.46), indicating moderate variability across the sample.” — baseline academic performance scores
- p. 6 ✓ “Academic performance was positively correlated with text quality ( r = 0.258, p < 0.001), mental health (r = 0.329, p < 0.001), and engagement (r = 0.272, p < 0.001).” — correlation between academic performance and outcomes
- p. 6 ✓ “Text quality also showed moderate positive correlations with mental health ( r = 0.406, p < 0.001) and engagement (r = 0.280, p < 0.001).” — correlation between text quality, mental health, and engagement
- p. 6 ✓ “The strongest association was observed between mental health and academic engagement ( r = 0.568, p < 0.001), suggesting a meaningful link between students’ psychological wellbeing and their engagement with academic tasks.” — correlation between mental health and engagement
- p. 7 ✓ “The ANCOV A revealed a signiﬁcant eﬀect of intervention condition on writing quality, F (2,253) = 789.53, p < 0.001, with a very large eﬀect size ( R² adj = 0.863).” — ANCOVA effect of intervention on writing quality
- p. 7 ✓ “This indicates that the intervention condition explained approximately 86% of the variance in writing performance, reﬂecting a strong and practically meaningful impact of structured LLM integration.” — variance in writing performance explained by intervention
- p. 7 ✓ “Estimated marginal means showed that students in the guided LLM use condition produced signiﬁcantly higher quality texts ( M = 151.35, SE = 0.775) than those in the unguided use (M = 129.61, SE = 0.770) and control groups ( M = 109.61, SE = 0.700), as Table 2 shows.” — estimated marginal means for writing quality by condition
- p. 7 ✓ “Eﬀect sizes computed with pooled standard deviations showed a very large diﬀerence between the guided LLM use and control groups (Cohen’s d = 5.16), a large diﬀerence between the guided and unguided groups (d = 2.53), and a large diﬀerence between the unguided and control groups (d = 3.83).” — effect sizes for writing quality differences between conditions
- p. 7 ✓ “The analysis also showed a signiﬁcant eﬀect of intervention condition on perceived mental health, F (2,253) = 5.78, p = 0.004, with a small to moderate eﬀect size ( R² adj = 0.097).” — ANCOVA effect of intervention on perceived mental health
- p. 7 ✓ “This suggests that nearly 10% of the variability in self-reported mental wellbeing was attributable to the diﬀerent LLM conditions, indicating a modest yet meaningful contribution of guided use to students’ perceived psychological health.” — variability in mental wellbeing explained by LLM condition
- p. 7 ✓ “Students in the guided use condition reported signiﬁcantly higher mental health scores ( M = 4.15, SE = 0.076) than the control group ( M = 3.81, SE = 0.069, p = 0.003), as Table 4 shows.” — mental health scores for guided use vs control
- p. 7 ✓ “As Table 5 shows, the diﬀerence between the guided and unguided groups ( M = 3.91, SE = 0.076) approached statistical signiﬁcance (p = 0.070), whereas no signiﬁcant diﬀerence was observed between the unguided and control conditions (p = 0.984).” — mental health scores comparisons for unguided vs other groups
- p. 7 ✓ “Eﬀect size estimates indicated a moderate diﬀerence between the guided LLM use and control conditions (Cohen’s d = 0.53), a small to moderate eﬀect between guided and unguided use ( d = 0.31), and a negligible eﬀect between unguided use and control (d = 0.14).” — effect sizes for mental health differences between conditions
- p. 7 ✓ “Lastly, the ANCOV A for academic engagement indicated a signiﬁcant eﬀect of intervention condition, F (2,253) = 6.70, p = 0.001, with a modest eﬀect size ( R² adj = 0.101).” — ANCOVA effect of intervention on academic engagement
- p. 7 ✓ “This means that around 10% of the variance in engagement was explained by the intervention condition, pointing to a small but practically relevant eﬀect of structured LLM integration on students’ involvement in academic activities.” — variance in engagement explained by intervention
- p. 7 ✓ “Students in the guided LLM use group reported the highest engagement scores ( M = 14.67, SE = 0.304), signiﬁcantly higher than the control group (M = 13.17, SE = 0.275, p < 0.001), as Table 6 shows.” — engagement scores for guided use vs control
- p. 7 ✓ “Although the unguided use group ( M = 13.74, SE = 0.302) scored higher than the control group, this diﬀerence was not statistically signiﬁcant (p = 0.485), and the diﬀerence between the guided and unguided groups was marginal ( p = 0.093), as Table 7 shows.” — engagement score comparisons involving unguided group
- p. 7 ✓ “For engagement, the contrast between guided use and control yielded a moderate eﬀect size (Cohen’s d = 0.55), while the eﬀect between guided and unguided use was small to moderate ( d = 0.32), and the diﬀerence between unguided use and control was small ( d = 0.21).” — effect sizes for engagement differences between conditions
- p. 8 ✓ “In terms of academic writing quality, the unguided group ( M = 129.61, SE = 0.77) scored signiﬁcantly higher than the control group (M = 109.61, SE = 0.70, p < 0.001), but signiﬁcantly lower than the guided group ( M = 151.35, SE = 0.78, p < 0.001).” — writing quality scores for unguided group versus other groups
- p. 8 ✓ “However, for perceived mental health, the unguided group ( M = 3.91, SE = 0.076) did not diﬀer signiﬁcantly from the control group ( M = 3.81, SE = 0.069, p = 0.984), although it trended lower than the guided group ( M = 4.15, SE = 0.076), with this comparison approaching statistical signiﬁcance ( p = 0.070).” — mental health scores for unguided group versus other groups
- p. 8 ✓ “Similarly, regarding academic engagement, the unguided group (M = 13.74, SE = 0.30) did not signiﬁcantly diﬀer from the control group (M = 13.17, SE = 0.28, p = 0.485).” — engagement scores for unguided group vs control
- p. 8 ✓ “The diﬀerence between the unguided and guided conditions ( M = 14.67, SE = 0.30) was marginal (p = 0.093).” — marginal difference in engagement between unguided and guided conditions

## c. The estimates mapped to the estimands

### e_qual_g_c — In Critical essay writing, Guided LLM use versus Control on Academic writing quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_qual_g_c_main | main | TABLE /three.tnum, col Mean diﬀerence (I–J), row Guided LLM use—control | ANCOVA controlling for academic performance, pairwise comparisons adjusted using Bonferroni correction |  | 109.61 |  |  |  |  | 246 | 41.73 | 41.73 | mean_difference | points | 1.05 | [39.2, 44.27] |  | < 0.001 |  |  | p. 8 ✓ “Guided LLM use—control \| 41.73 \| 1.05 \| < 0.001 \| 39.20 \| 44.27” | p. 7 ✓ “Estimated marginal means showed that students in the guided LLM use condition produced signiﬁcantly higher quality texts ( M = 151.35, SE = 0.775) than those in the unguided use (M = 129.61, SE = 0.770) and control groups ( M = 109.61, SE = 0.700), as Table 2 shows.” |
| e_qual_g_c_means | supporting | TABLE /two.tnum, col Mean, row Guided LLM use | Estimated marginal means adjusted for academic performance |  | 109.61 |  |  | 151.35 |  | 246 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Guided LLM use \| 151.35 \| 0.78 \| 149.82 \| 152.87” |  |
| e_qual_g_c_d | supporting | text | Cohen's d computed with pooled standard deviations |  | 109.61 |  |  |  |  | 246 | 5.16 | 5.16 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Eﬀect sizes computed with pooled standard deviations showed a very large diﬀerence between the guided LLM use and control groups (Cohen’s d = 5.16)” |  |

*Why e_qual_g_c_main is the main estimate:* Main table of pairwise differences for academic writing quality.

### e_qual_u_c — In Critical essay writing, Unguided LLM use versus Control on Academic writing quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_qual_u_c_main | main | TABLE /three.tnum, col Mean diﬀerence (I–J), row Unguided LLM use—control | ANCOVA controlling for academic performance, pairwise comparisons adjusted using Bonferroni correction |  | 109.61 |  |  |  |  | 246 | 20.00 | 20.0 | mean_difference | points | 1.05 | [17.48, 22.52] |  | < 0.001 |  |  | p. 8 ✓ “Unguided LLM use—control \| 20.00 \| 1.05 \| < 0.001 \| 17.48 \| 22.52” | p. 8 ✓ “In terms of academic writing quality, the unguided group ( M = 129.61, SE = 0.77) scored signiﬁcantly higher than the control group (M = 109.61, SE = 0.70, p < 0.001)” |
| e_qual_u_c_means | supporting | TABLE /two.tnum, col Mean, row Unguided LLM use | Estimated marginal means adjusted for academic performance |  | 109.61 |  |  | 129.61 |  | 246 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Unguided LLM use \| 129.61 \| 0.77 \| 128.10 \| 131.13” |  |
| e_qual_u_c_d | supporting | text | Cohen's d computed with pooled standard deviations |  | 109.61 |  |  |  |  | 246 | 3.83 | 3.83 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “a large diﬀerence between the unguided and control groups (d = 3.83).” |  |

*Why e_qual_u_c_main is the main estimate:* Main table of pairwise differences for academic writing quality.

### e_qual_g_u — In Critical essay writing, Guided LLM use versus Unguided LLM use on Academic writing quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_qual_g_u_main | main | TABLE /three.tnum, col Mean diﬀerence (I–J), row Guided LLM use—unguided use | ANCOVA controlling for academic performance, pairwise comparisons adjusted using Bonferroni correction |  | 129.61 |  |  |  |  | 246 | 21.73 | 21.73 | mean_difference | points | 1.09 | [19.11, 24.36] |  | < 0.001 |  |  | p. 8 ✓ “Guided LLM use—unguided use \| 21.73 \| 1.09 \| < 0.001 \| 19.11 \| 24.36” | p. 8 ✓ “but signiﬁcantly lower than the guided group ( M = 151.35, SE = 0.78, p < 0.001).” |
| e_qual_g_u_means | supporting | TABLE /two.tnum, col Mean, row Guided LLM use | Estimated marginal means adjusted for academic performance |  | 129.61 |  |  | 151.35 |  | 246 |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “Guided LLM use \| 151.35 \| 0.78 \| 149.82 \| 152.87” |  |
| e_qual_g_u_d | supporting | text | Cohen's d computed with pooled standard deviations |  | 129.61 |  |  |  |  | 246 | 2.53 | 2.53 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “a large diﬀerence between the guided and unguided groups (d = 2.53)” |  |

*Why e_qual_g_u_main is the main estimate:* Main table of pairwise differences for academic writing quality.

### e_mh_g_c — In Critical essay writing, Guided LLM use versus Control on Perceived psychological well-being.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_mh_g_c_main | main | TABLE /five.tnum, col Mean diﬀerence (I–J), row Guided LLM use—control | ANCOVA controlling for academic performance, pairwise comparisons adjusted using Bonferroni correction |  | 3.81 |  |  |  |  | 246 | 0.35 | 0.35 | mean_difference | points | 0.1 | [0.1, 0.59] | 0.003 | .003 |  |  | p. 9 ✓ “Guided LLM use—control \| 0.35 \| 0.10 \| .003 \| 0.10 \| 0.59” | p. 7 ✓ “Students in the guided use condition reported signiﬁcantly higher mental health scores ( M = 4.15, SE = 0.076) than the control group ( M = 3.81, SE = 0.069, p = 0.003), as Table 4 shows.” |
| e_mh_g_c_means | supporting | TABLE /four.tnum, col Mean, row Guided LLM use | Estimated marginal means adjusted for academic performance |  | 3.81 |  |  | 4.15 |  | 246 |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Guided LLM use \| 4.15 \| 0.076 \| 4.00 \| 4.30” |  |
| e_mh_g_c_d | supporting | text | Cohen's d computed with pooled standard deviations |  | 3.81 |  |  |  |  | 246 | 0.53 | 0.53 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “Eﬀect size estimates indicated a moderate diﬀerence between the guided LLM use and control conditions (Cohen’s d = 0.53)” |  |

*Why e_mh_g_c_main is the main estimate:* Main table of pairwise differences for mental health.

### e_mh_u_c — In Critical essay writing, Unguided LLM use versus Control on Perceived psychological well-being.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_mh_u_c_main | main | TABLE /five.tnum, col Mean diﬀerence (I–J), row Unguided LLM use—control | ANCOVA controlling for academic performance, pairwise comparisons adjusted using Bonferroni correction |  | 3.81 |  |  |  |  | 246 | 0.10 | 0.1 | mean_difference | points | 0.1 | [-0.35, 0.15] | 0.984 | 0.984 |  |  | p. 9 ✓ “Unguided LLM use—control \| 0.10 \| 0.10 \| 0.984 \| − 0.35 \| 0.15” | p. 7 ✓ “whereas no signiﬁcant diﬀerence was observed between the unguided and control conditions (p = 0.984).” |
| e_mh_u_c_means | supporting | TABLE /four.tnum, col Mean, row Unguided LLM use | Estimated marginal means adjusted for academic performance |  | 3.81 |  |  | 3.91 |  | 246 |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Unguided LLM use \| 3.91 \| 0.076 \| 3.76 \| 4.06” |  |
| e_mh_u_c_d | supporting | text | Cohen's d computed with pooled standard deviations |  | 3.81 |  |  |  |  | 246 | 0.14 | 0.14 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “and a negligible eﬀect between unguided use and control (d = 0.14).” |  |

*Why e_mh_u_c_main is the main estimate:* Main table of pairwise differences for mental health.

### e_mh_g_u — In Critical essay writing, Guided LLM use versus Unguided LLM use on Perceived psychological well-being.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_mh_g_u_main | main | TABLE /five.tnum, col Mean diﬀerence (I–J), row Guided LLM use—unguided Use | ANCOVA controlling for academic performance, pairwise comparisons adjusted using Bonferroni correction |  | 3.91 |  |  |  |  | 246 | 0.24 | 0.24 | mean_difference | points | 0.11 | [-0.01, 0.5] | 0.07 | 0.070 |  |  | p. 9 ✓ “Guided LLM use—unguided Use \| 0.24 \| 0.11 \| 0.070 \| − 0.01 \| 0.50” | p. 7 ✓ “As Table 5 shows, the diﬀerence between the guided and unguided groups ( M = 3.91, SE = 0.076) approached statistical signiﬁcance (p = 0.070)” |
| e_mh_g_u_means | supporting | TABLE /four.tnum, col Mean, row Guided LLM use | Estimated marginal means adjusted for academic performance |  | 3.91 |  |  | 4.15 |  | 246 |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Guided LLM use \| 4.15 \| 0.076 \| 4.00 \| 4.30” |  |
| e_mh_g_u_d | supporting | text | Cohen's d computed with pooled standard deviations |  | 3.91 |  |  |  |  | 246 | 0.31 | 0.31 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “a small to moderate eﬀect between guided and unguided use ( d = 0.31)” |  |

*Why e_mh_g_u_main is the main estimate:* Main table of pairwise differences for mental health.

### e_eng_g_c — In Critical essay writing, Guided LLM use versus Control on Academic engagement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_eng_g_c_main | main | TABLE /seven.tnum, col Mean diﬀerence (I–J), row Guided LLM use—control | ANCOVA controlling for academic performance, pairwise comparisons adjusted using Bonferroni correction |  | 13.17 |  |  |  |  | 246 | 1.51 | 1.51 | mean_difference | points | 0.41 | [0.51, 2.5] |  | < 0.001 |  |  | p. 10 ✓ “Guided LLM use—control \| 1.51 \| 0.41 \| < 0.001 \| 0.51 \| 2.50” | p. 7 ✓ “Students in the guided LLM use group reported the highest engagement scores ( M = 14.67, SE = 0.304), signiﬁcantly higher than the control group (M = 13.17, SE = 0.275, p < 0.001), as Table 6 shows.” |
| e_eng_g_c_means | supporting | TABLE /six.tnum, col Mean, row Guided LLM use | Estimated marginal means adjusted for academic performance |  | 13.17 |  |  | 14.67 |  | 246 |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Guided LLM use \| 14.67 \| 0.30 \| 14.07 \| 15.27” |  |
| e_eng_g_c_d | supporting | text | Cohen's d computed with pooled standard deviations |  | 13.17 |  |  |  |  | 246 | 0.55 | 0.55 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “For engagement, the contrast between guided use and control yielded a moderate eﬀect size (Cohen’s d = 0.55)” |  |

*Why e_eng_g_c_main is the main estimate:* Main table of pairwise differences for academic engagement.

### e_eng_u_c — In Critical essay writing, Unguided LLM use versus Control on Academic engagement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_eng_u_c_main | main | TABLE /seven.tnum, col Mean diﬀerence (I–J), row Unguided LLM use—control | ANCOVA controlling for academic performance, pairwise comparisons adjusted using Bonferroni correction |  | 13.17 |  |  |  |  | 246 | 0.58 | 0.58 | mean_difference | points | 0.41 | [-0.41, 1.57] | 0.485 | 0.485 |  |  | p. 10 ✓ “Unguided LLM use—control \| 0.58 \| 0.41 \| 0.485 \| − 0.41 \| 1.57” | p. 7 ✓ “Although the unguided use group ( M = 13.74, SE = 0.302) scored higher than the control group, this diﬀerence was not statistically signiﬁcant (p = 0.485), and the diﬀerence between the guided and unguided groups was marginal ( p = 0.093), as Table 7 shows.” |
| e_eng_u_c_means | supporting | TABLE /six.tnum, col Mean, row Unguided LLM use | Estimated marginal means adjusted for academic performance |  | 13.17 |  |  | 13.74 |  | 246 |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Unguided LLM use \| 13.74 \| 0.30 \| 13.15 \| 14.34” |  |
| e_eng_u_c_d | supporting | text | Cohen's d computed with pooled standard deviations |  | 13.17 |  |  |  |  | 246 | 0.21 | 0.21 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “and the diﬀerence between unguided use and control was small ( d = 0.21).” |  |

*Why e_eng_u_c_main is the main estimate:* Main table of pairwise differences for academic engagement.

### e_eng_g_u — In Critical essay writing, Guided LLM use versus Unguided LLM use on Academic engagement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_eng_g_u_main | main | TABLE /seven.tnum, col Mean diﬀerence (I–J), row Guided LLM use—unguided use | ANCOVA controlling for academic performance, pairwise comparisons adjusted using Bonferroni correction |  | 13.74 |  |  |  |  | 246 | 0.93 | 0.93 | mean_difference | points | 0.43 | [-0.1, 1.96] | 0.093 | 0.093 |  |  | p. 10 ✓ “Guided LLM use—unguided use \| 0.93 \| 0.43 \| 0.093 \| − 0.10 \| 1.96” |  |
| e_eng_g_u_means | supporting | TABLE /six.tnum, col Mean, row Guided LLM use | Estimated marginal means adjusted for academic performance |  | 13.74 |  |  | 14.67 |  | 246 |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Guided LLM use \| 14.67 \| 0.30 \| 14.07 \| 15.27” |  |
| e_eng_g_u_d | supporting | text | Cohen's d computed with pooled standard deviations |  | 13.74 |  |  |  |  | 246 | 0.32 | 0.32 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “while the eﬀect between guided and unguided use was small to moderate ( d = 0.32)” |  |

*Why e_eng_g_u_main is the main estimate:* Main table of pairwise differences for academic engagement.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 246 (p. 6 ✓) |
| preregistered | "no" (p. 4 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 5 ✓) |
| focus_topic | "other" [proposed: academic writing and mental health] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Critical essay writing" |
| task_label | "writing_editing" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "undergraduate students enrolled in humanities and arts programs" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No access to LLMs or external writing tools. Received standard writing prompt." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Unguided LLM use" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "undergraduate students enrolled in humanities and arts programs" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Access to GPT-4 via a monitored interface with no additional instructions, training, or support." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s GPT-4, accessed via a monitored institutional interface" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Guided LLM use" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "undergraduate students enrolled in humanities and arts programs" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Access to GPT-4 with a 10-minute orientation on effective prompting, critical evaluation, and ethical use, plus specific instructions." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s GPT-4, accessed via a monitored institutional interface" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 33 result row(s) (6 reference-arm rows, 15 marked main). Quotes found: 114/114.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Academic writing quality | full sample |  | reference | ✓ |  | 109.61 |  |  |  |  | TABLE /three.tnum, col Mean diﬀerence (I–J), row Guided LLM use—control |
| T1 | T2 | C | Academic writing quality | full sample |  | main | ✓ |  |  |  | 41.73 | 1.05 | < 0.001 | TABLE /three.tnum, col Mean diﬀerence (I–J), row Guided LLM use—control |
| T1 | T2 | C | Academic writing quality | full sample |  | supporting |  |  | 151.35 |  |  |  |  | TABLE /two.tnum, col Mean, row Guided LLM use |
| T1 | T2 | C | Academic writing quality | full sample |  | supporting |  |  |  |  | 5.16 |  |  | text |
| T1 | T1 | C | Academic writing quality | full sample |  | main | ✓ |  |  |  | 20.00 | 1.05 | < 0.001 | TABLE /three.tnum, col Mean diﬀerence (I–J), row Unguided LLM use—control |
| T1 | T1 | C | Academic writing quality | full sample |  | supporting |  |  | 129.61 |  |  |  |  | TABLE /two.tnum, col Mean, row Unguided LLM use |
| T1 | T1 | C | Academic writing quality | full sample |  | supporting |  |  |  |  | 3.83 |  |  | text |
| T1 | T1 |  | Academic writing quality | full sample |  | reference | ✓ |  | 129.61 |  |  |  |  | TABLE /three.tnum, col Mean diﬀerence (I–J), row Guided LLM use—unguided use |
| T1 | T2 | T1 | Academic writing quality | full sample |  | main | ✓ |  |  |  | 21.73 | 1.09 | < 0.001 | TABLE /three.tnum, col Mean diﬀerence (I–J), row Guided LLM use—unguided use |
| T1 | T2 | T1 | Academic writing quality | full sample |  | supporting |  |  | 151.35 |  |  |  |  | TABLE /two.tnum, col Mean, row Guided LLM use |
| T1 | T2 | T1 | Academic writing quality | full sample |  | supporting |  |  |  |  | 2.53 |  |  | text |
| T1 | C |  | Perceived psychological well-being | full sample |  | reference | ✓ |  | 3.81 |  |  |  |  | TABLE /five.tnum, col Mean diﬀerence (I–J), row Guided LLM use—control |
| T1 | T2 | C | Perceived psychological well-being | full sample |  | main | ✓ |  |  |  | 0.35 | 0.1 | 0.003 | TABLE /five.tnum, col Mean diﬀerence (I–J), row Guided LLM use—control |
| T1 | T2 | C | Perceived psychological well-being | full sample |  | supporting |  |  | 4.15 |  |  |  |  | TABLE /four.tnum, col Mean, row Guided LLM use |
| T1 | T2 | C | Perceived psychological well-being | full sample |  | supporting |  |  |  |  | 0.53 |  |  | text |
| T1 | T1 | C | Perceived psychological well-being | full sample |  | main | ✓ |  |  |  | 0.10 | 0.1 | 0.984 | TABLE /five.tnum, col Mean diﬀerence (I–J), row Unguided LLM use—control |
| T1 | T1 | C | Perceived psychological well-being | full sample |  | supporting |  |  | 3.91 |  |  |  |  | TABLE /four.tnum, col Mean, row Unguided LLM use |
| T1 | T1 | C | Perceived psychological well-being | full sample |  | supporting |  |  |  |  | 0.14 |  |  | text |
| T1 | T1 |  | Perceived psychological well-being | full sample |  | reference | ✓ |  | 3.91 |  |  |  |  | TABLE /five.tnum, col Mean diﬀerence (I–J), row Guided LLM use—unguided Use |
| T1 | T2 | T1 | Perceived psychological well-being | full sample |  | main | ✓ |  |  |  | 0.24 | 0.11 | 0.07 | TABLE /five.tnum, col Mean diﬀerence (I–J), row Guided LLM use—unguided Use |
| T1 | T2 | T1 | Perceived psychological well-being | full sample |  | supporting |  |  | 4.15 |  |  |  |  | TABLE /four.tnum, col Mean, row Guided LLM use |
| T1 | T2 | T1 | Perceived psychological well-being | full sample |  | supporting |  |  |  |  | 0.31 |  |  | text |
| T1 | C |  | Academic engagement | full sample |  | reference | ✓ |  | 13.17 |  |  |  |  | TABLE /seven.tnum, col Mean diﬀerence (I–J), row Guided LLM use—control |
| T1 | T2 | C | Academic engagement | full sample |  | main | ✓ |  |  |  | 1.51 | 0.41 | < 0.001 | TABLE /seven.tnum, col Mean diﬀerence (I–J), row Guided LLM use—control |
| T1 | T2 | C | Academic engagement | full sample |  | supporting |  |  | 14.67 |  |  |  |  | TABLE /six.tnum, col Mean, row Guided LLM use |
| T1 | T2 | C | Academic engagement | full sample |  | supporting |  |  |  |  | 0.55 |  |  | text |
| T1 | T1 | C | Academic engagement | full sample |  | main | ✓ |  |  |  | 0.58 | 0.41 | 0.485 | TABLE /seven.tnum, col Mean diﬀerence (I–J), row Unguided LLM use—control |
| T1 | T1 | C | Academic engagement | full sample |  | supporting |  |  | 13.74 |  |  |  |  | TABLE /six.tnum, col Mean, row Unguided LLM use |
| T1 | T1 | C | Academic engagement | full sample |  | supporting |  |  |  |  | 0.21 |  |  | text |
| T1 | T1 |  | Academic engagement | full sample |  | reference | ✓ |  | 13.74 |  |  |  |  | TABLE /seven.tnum, col Mean diﬀerence (I–J), row Guided LLM use—unguided use |
| T1 | T2 | T1 | Academic engagement | full sample |  | main | ✓ |  |  |  | 0.93 | 0.43 | 0.093 | TABLE /seven.tnum, col Mean diﬀerence (I–J), row Guided LLM use—unguided use |
| T1 | T2 | T1 | Academic engagement | full sample |  | supporting |  |  | 14.67 |  |  |  |  | TABLE /six.tnum, col Mean, row Guided LLM use |
| T1 | T2 | T1 | Academic engagement | full sample |  | supporting |  |  |  |  | 0.32 |  |  | text |

### Checks: 4 failing, 68 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 246 does not appear in its quote
- **fail** `estimates[e_qual_g_c_means]` duplicate_source_cell: 2 estimates cite the same cell (TABLE /two.tnum, row 2, column 1): e_qual_g_c_means, e_qual_g_u_means
- **fail** `estimates[e_mh_g_c_means]` duplicate_source_cell: 2 estimates cite the same cell (TABLE /four.tnum, row 2, column 1): e_mh_g_c_means, e_mh_g_u_means
- **fail** `estimates[e_eng_g_c_means]` duplicate_source_cell: 2 estimates cite the same cell (TABLE /six.tnum, row 2, column 1): e_eng_g_c_means, e_eng_g_u_means
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 246 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 246 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` n_not_in_quote: n_obs = 246 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[24].effect:n_obs` n_not_in_quote: n_obs = 246 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` n_not_in_quote: n_obs = 246 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 246 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` n_not_in_quote: n_obs = 246 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 246 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect_value` implausible_smd: a standardised difference of 5.16: check the scale and the denominator
- **warn** `tasks[0].results[6].effect_value` implausible_smd: a standardised difference of 3.83: check the scale and the denominator
- **warn** `estimates[e_qual_g_c_main]` number_not_in_source_row: mean_ref = 109.61 is not in the cited row “Guided LLM use—control” nor its SE row
- **warn** `estimates[e_qual_g_c_means]` number_not_in_source_row: mean_ref = 109.61 is not in the cited row “Guided LLM use” nor its SE row
- **warn** `estimates[e_qual_u_c_main]` number_not_in_source_row: mean_ref = 109.61 is not in the cited row “Unguided LLM use—control” nor its SE row
- **warn** `estimates[e_qual_u_c_means]` number_not_in_source_row: mean_ref = 109.61 is not in the cited row “Unguided LLM use” nor its SE row
- **warn** `estimates[e_qual_g_u_main]` number_not_in_source_row: mean_ref = 129.61 is not in the cited row “Guided LLM use—unguided use” nor its SE row
- **warn** `estimates[e_qual_g_u_means]` number_not_in_source_row: mean_ref = 129.61 is not in the cited row “Guided LLM use” nor its SE row
- **warn** `estimates[e_mh_g_c_main]` number_not_in_source_row: mean_ref = 3.81 is not in the cited row “Guided LLM use—control” nor its SE row
- **warn** `estimates[e_mh_g_c_means]` number_not_in_source_row: mean_ref = 3.81 is not in the cited row “Guided LLM use” nor its SE row
- **warn** `estimates[e_mh_u_c_main]` number_not_in_source_row: mean_ref = 3.81 is not in the cited row “Unguided LLM use—control” nor its SE row
- **warn** `estimates[e_mh_u_c_means]` number_not_in_source_row: mean_ref = 3.81 is not in the cited row “Unguided LLM use” nor its SE row
- **warn** `estimates[e_mh_g_u_main]` number_not_in_source_row: mean_ref = 3.91 is not in the cited row “Guided LLM use—unguided Use” nor its SE row
- **warn** `estimates[e_mh_g_u_means]` number_not_in_source_row: mean_ref = 3.91 is not in the cited row “Guided LLM use” nor its SE row
- **warn** `estimates[e_eng_g_c_main]` number_not_in_source_row: mean_ref = 13.17 is not in the cited row “Guided LLM use—control” nor its SE row
- **warn** `estimates[e_eng_g_c_means]` number_not_in_source_row: mean_ref = 13.17 is not in the cited row “Guided LLM use” nor its SE row
- **warn** `estimates[e_eng_u_c_main]` number_not_in_source_row: mean_ref = 13.17 is not in the cited row “Unguided LLM use—control” nor its SE row
- **warn** `estimates[e_eng_u_c_means]` number_not_in_source_row: mean_ref = 13.17 is not in the cited row “Unguided LLM use” nor its SE row
- **warn** `estimates[e_eng_g_u_main]` number_not_in_source_row: mean_ref = 13.74 is not in the cited row “Guided LLM use—unguided use” nor its SE row
- **warn** `estimates[e_eng_g_u_means]` number_not_in_source_row: mean_ref = 13.74 is not in the cited row “Guided LLM use” nor its SE row
- **warn** `exhibits[TABLE /two.tnum].panels[0].header[3]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum% CI lower” of TABLE /two.tnum is never cited although the panel is in use
- **warn** `exhibits[TABLE /two.tnum].panels[0].header[4]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum% CI upper” of TABLE /two.tnum is never cited although the panel is in use
- **warn** `exhibits[TABLE /three.tnum].panels[0].header[4]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum%CI Lower” of TABLE /three.tnum is never cited although the panel is in use
- **warn** `exhibits[TABLE /three.tnum].panels[0].header[5]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum%CI upper” of TABLE /three.tnum is never cited although the panel is in use
- **warn** `exhibits[TABLE /four.tnum].panels[0].header[3]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum%CI lower” of TABLE /four.tnum is never cited although the panel is in use
- **warn** `exhibits[TABLE /four.tnum].panels[0].header[4]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum%CI upper” of TABLE /four.tnum is never cited although the panel is in use
- **warn** `exhibits[TABLE /five.tnum].panels[0].header[4]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum% CI Lower” of TABLE /five.tnum is never cited although the panel is in use
- **warn** `exhibits[TABLE /five.tnum].panels[0].header[5]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum% CI Upper” of TABLE /five.tnum is never cited although the panel is in use
- **warn** `exhibits[TABLE /six.tnum].panels[0].header[3]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum%CI lower” of TABLE /six.tnum is never cited although the panel is in use
- **warn** `exhibits[TABLE /six.tnum].panels[0].header[4]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum% CI upper” of TABLE /six.tnum is never cited although the panel is in use
- **warn** `exhibits[TABLE /seven.tnum].panels[0].header[4]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum%CI lower” of TABLE /seven.tnum is never cited although the panel is in use
- **warn** `exhibits[TABLE /seven.tnum].panels[0].header[5]` exhibit_column_unreferenced: column “/nine.tnum/five.tnum%CI upper” of TABLE /seven.tnum is never cited although the panel is in use
- **warn** `estimates[e_qual_g_c_main]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 2.41
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 3 of 3
- estimands: 9 in both runs, 0 only here, 0 only in r2
- estimates: 27 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 24/24
- design cells over 0 runs and the primary: 39 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].arms[0].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[1].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[2].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
