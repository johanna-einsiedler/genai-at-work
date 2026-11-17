# Split extraction, a trial — The role of (voluntary) large language model use and individual needs in shaping work design (d553d54e8c8b)

Four passes run 2026-11-18 00:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 95,520 input and 70,673 output tokens, about $1.04. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Two HR-related work tasks | Participants completed a decision-making task (assigning tasks to a new job position) and drafted a job advertisement for this position. | German employees from various industries | p. 2 ✓ “participants were randomly assigned to complete two work tasks in one of three conditions: either without LLM use, with explicit instruction to use an LLM, or with the option of voluntary LLM use.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | no LLM use | task completion without LLM use | German employees | 153 | p. 8 ✓ “(1) no LLM use n = 153” | p. 5 ✓ “task completion without LLM use (instruction group 1: “Please complete these tasks without any aids”)” |
| T1 | T1 |  |  | instructed LLM use | task completion with the explicit instruction to work with an LLM | German employees | 178 | p. 8 ✓ “2) instructed LLM use (3) voluntary” | p. 5 ✓ “task completion with the explicit instruction to work with an LLM (group 2: “Please complete these tasks using ChatGPT”)” |
| T2 | T1 |  |  | voluntary LLM use | task completion with voluntary LLM use | German employees | 174 | p. 8 ✓ “3) voluntary LLM use n = 153 n = 178” | p. 5 ✓ “task completion with voluntary LLM use (group 3: “You are free to decide whether to use ChatGPT or to complete the tasks without any aids”).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Decision-making Autonomy | 1-5 scale | up | subjective |  | secondary_outcome | worker | 3-items scale assessing decision-making autonomy from the validated German version of the WDQ | p. 6 ✓ “We used the 3-items scale assessing decision-making autonomy (“The tasks allowed me to make a lot of decisions on my own”, α = .89)” |
| O2 | Information Processing | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | 4-items scale assessing information processing from the validated German version of the WDQ | p. 6 ✓ “We used the 4-items scale assessing information processing (“The tasks required me to monitor a great deal of information”, α = .83)” |
| O3 | Role Overload | 1-5 scale | down | subjective |  | secondary_outcome | worker | three items from the pace and amount of work subscale of the German version of the Questionnaire on the Experience and Evaluation of Work 2.0 | p. 6 ✓ “we assessed role overload using three items from the pace and amount of work subscale (“I had too much work to do”, α = .73)” |
| O4 | Work Methods Autonomy | 1-5 scale | up | subjective |  | secondary_outcome | worker | three items assessing work methods autonomy from the validated German version of the Work Design Questionnaire | p. 6 ✓ “To verify the successful manipulation of voluntary LLM use, participants responded to three items assessing work methods autonomy” |
| O5 | Enriching Task Allocation | count (0-4) | up | performance | rating | productivity_quality | output | counting the number of enriching tasks selected | p. 7 ✓ “Performance in the first work task was operationalized by counting the number of enriching tasks selected (range: 0–4).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Two HR-related work tasks, instructed LLM use versus no LLM use on Decision-making Autonomy. | p. 7 ✓ “decision-making autonomy was significantly lower with instructed LLM use than non-use, t(502) = -6.84, p < .001, d = .76.” |
| E2 | T1 | T2 vs T1 | O1 | full sample |  | ai_variant |  | Table 2, Table 3 | In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Decision-making Autonomy. | p. 7 ✓ “decision-making autonomy was highest with voluntary LLM use and significantly higher than with instructed use, t(502) = 8.48, p < .001, d = .91” |
| E3 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Two HR-related work tasks, voluntary LLM use versus no LLM use on Decision-making Autonomy. | p. 7 ✓ “decision-making autonomy was highest with voluntary LLM use and significantly higher than with instructed use, t(502) = 8.48, p < .001, d = .91, but not significantly higher than with non-use” |
| E4 | T1 | T1 vs C | O1 | by Need for Autonomy |  | interaction |  | Table 4, Figure 1 | In Two HR-related work tasks, instructed LLM use versus no LLM use on Decision-making Autonomy, for Need for Autonomy. | p. 8 ✓ “interactions with contrasts between instructed and no LLM use (β = −.26, p < .001) and voluntary and instructed LLM use (β = .16, p = .016) were significant predictors” |
| E5 | T1 | T2 vs T1 | O1 | by Need for Autonomy |  | interaction |  | Table 4, Figure 1 | In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Decision-making Autonomy, for Need for Autonomy. | p. 8 ✓ “interactions with contrasts between instructed and no LLM use (β = −.26, p < .001) and voluntary and instructed LLM use (β = .16, p = .016) were significant predictors” |
| E6 | T1 | T2 vs C | O1 | by Need for Autonomy |  | interaction |  | Table 4, Figure 1 | In Two HR-related work tasks, voluntary LLM use versus no LLM use on Decision-making Autonomy, for Need for Autonomy. | p. 8 ✓ “The interaction of need for autonomy with the group contrast between voluntary and no LLM use was not a significant predictor, β = .07, p = .286.” |
| E7 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Two HR-related work tasks, instructed LLM use versus no LLM use on Information Processing. | p. 7 ✓ “As postulated in H2, information processing was significantly lower with instructed LLM use than non-use, t(502) = -4.41, p < .001, d = .49.” |
| E8 | T1 | T2 vs T1 | O2 | full sample |  | ai_variant |  | Table 2, Table 3 | In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Information Processing. | p. 7 ✓ “Consistent with H4, information processing was significantly higher with voluntary LLM use than instructed use, t(502) = 2.20, p = .028, d = .24.” |
| E9 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Two HR-related work tasks, voluntary LLM use versus no LLM use on Information Processing. | p. 7 ✓ “information processing was higher with no LLM use than voluntary use, but this difference was not significant at the adjusted level of α = .01” |
| E10 | T1 | T1 vs C | O2 | by Need for Cognition |  | interaction |  | Table 4 | In Two HR-related work tasks, instructed LLM use versus no LLM use on Information Processing, for Need for Cognition. | p. 8 ✓ “the interaction of need for cognition with the group contrast was not a significant predictor, β = .00, p = .994.” |
| E11 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Two HR-related work tasks, instructed LLM use versus no LLM use on Role Overload. | p. 7 ✓ “Regarding ERQ 1, role overload was significantly higher with no LLM use than instructed use, t(502) = -7.34, p < .001, d = .81.” |
| E12 | T1 | T2 vs T1 | O3 | full sample |  | ai_variant |  | Table 2, Table 3 | In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Role Overload. | p. 8 ✓ “overload was significantly lower with voluntary LLM use than non-use, t(502) = -5.56, p < .001, d = .62, but not significantly lower than with instructed use” |
| E13 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Two HR-related work tasks, voluntary LLM use versus no LLM use on Role Overload. | p. 8 ✓ “overload was significantly lower with voluntary LLM use than non-use, t(502) = -5.56, p < .001, d = .62” |
| E14 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In Two HR-related work tasks, voluntary LLM use versus no LLM use on Work Methods Autonomy. | p. 6 ✓ “Work methods autonomy was significantly higher with voluntary use (M = 3.79, SD = .82) than with no LLM use” |
| E15 | T1 | T2 vs T1 | O4 | full sample |  | ai_variant |  |  | In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Work Methods Autonomy. | p. 6 ✓ “Work methods autonomy was significantly higher with voluntary use (M = 3.79, SD = .82) than with no LLM use (M = 3.15, SD = 1.02, tWelch(290.1)= 6.20, p < .001, d = .70) or instructed use” |
| E16 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Two HR-related work tasks, instructed LLM use versus no LLM use on Enriching Task Allocation. | p. 9 ✓ “Regarding ERQ 3, enriching task allocation was significantly higher with no LLM use than instructed use, t(502) = -2.72, p = .007, d = .30.” |
| E17 | T1 | T2 vs T1 | O5 | full sample |  | ai_variant |  | Table 2, Table 3 | In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Enriching Task Allocation. | p. 9 ✓ “H8 was partially supported: enriching task allocation was significantly higher with voluntary LLM use than instructed use, t(502) = 3.85, p = .005, d = .30” |
| E18 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3 | In Two HR-related work tasks, voluntary LLM use versus no LLM use on Enriching Task Allocation. | p. 9 ✓ “but did not differ significantly from non-use, t(502) = 0.03, p = .977, d = .003.” |

## b. The exhibits as printed

### Table 1 (p. 7) — Table 1. Means, standard deviations, internal consistencies, and correlations among the study variables (N = 505).

Cells found on the page: 55/55 (table_cells).

| Variables | Range | M | SD | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. Decision-making Autonomy | 1 –5 | 3.24 | 1.05 | (.89) |  |  |  |  |  |  |
| 2. Information Processing | 1 –5 | 2.46 | .81 | .32*** | (.83) |  |  |  |  |  |
| 3. Role Overload | 1 –5 | 1.97 | .83 | .18*** | .45*** | (.73) |  |  |  |  |
| 4. Work Methods Autonomy | 1 –5 | 3.14 | 1.10 | .78*** | .25*** | .12** | (.84) |  |  |  |
| 5. Need for Autonomy | 1 –7 | 5.75 | .93 | −.05 | −.07 | −.14** | −.04 | (.88) |  |  |
| 6. Need for Cognition | 1 –7 | 4.92 | 1.01 | −.11* | −.11* | −.14** | −.09* | .32*** | (.82) |  |
| 7. Enriching T ask Allocation | 0 –4 | 2.51 | 1.58 | .14** | .01 | .05 | .10* | .08 | .14** | - a |

*Notes:* Notes. Bivariate Spearman intercorrelations due to deviations from normality for Need for Autonomy. N = 504 for Need for Autonomy. Cronbach ’s α in brackets. aInternal consistency could not be assessed for enriching task allocation due to its single-item measurement. * p < .05. ** p < .01. *** p < .001.

### Table 2 (p. 8) — Table 2. Cell means and standard deviations of the study variables across the experimental conditions and ANOVA results for the dependent variables.

Cells found on the page: 46/46 (table_cells).

|  | Range | (1) no LLM use n = 153 M | (1) no LLM use n = 153 SD | (2) instructed LLM use n = 178 M | (2) instructed LLM use n = 178 SD | (3) voluntary LLM use n = 174 M | (3) voluntary LLM use n = 174 SD | One-Way ANOVA Results |
|---|---|---|---|---|---|---|---|---|
| Decision-making Autonomy | 1 –5 | 3.45 | .98 | 2.72 | 1.03 | 3.60 | .90 | F(2, 502) = 41.02, p < .001, ηp2 = .14 *** |
| Information Processing | 1 –5 | 2.67 | .71 | 2.28 | .86 | 2.47 | .80 | F(2, 502) = 9.73, p < .001, ηp2 = .04 *** |
| Role Overload | 1 –5 | 2.36 | .82 | 1.72 | .74 | 1.87 | .81 | F(2, 502) = 28.80, p < .001, ηp2 = .10 *** |
| Enriching T ask Allocation | 0 –4 | 2.67 | 1.58 | 2.20 | 1.63 | 2.68 | 1.49 | F(2, 502) = 5.26, p = .006, ηp2 = .02 ** |
| Need for Autonomy | 1 –7 | 5.72 | .99 | 5.81 | .94 | 5.72 | .85 |  |
| Need for Cognition | 1 –7 | 4.87 | 1.03 | 4.96 | 1.03 | 4.92 | .98 |  |

*Notes:* Notes. n = 173 for Need for Autonomy in Group 3: V oluntary LLM Use. * p < .05. **p < .01. ***p < .001.

### Table 3 (p. 8) — Table 3. Results of planned contrasts for the dependent variables (work characteristics and decision-making performance).

Cells found on the page: 12/12 (table_cells).

|  | Group 2–1 (Instructed – no LLM use) | Group 3–2 (V oluntary– instructed LLM use) | Group 3–1 (V oluntary– no LLM use) |
|---|---|---|---|
| Decision-making Autonomy | H1: t(502) = -6.84, p < .001, d = .76 *** | H3a: t(502) = 8.48, p < .001, d = .91 *** | H3b: t(502) = 1.35, p = .176, d = .15 |
| Information Processing | H2: t(502) = -4.41, p < .001, d = .49 *** | H4: t(502) = 2.20, p = .028, d = .24 * | ERQ2: t(502) = -2.27, p = .024, d = .25 |
| Role Overload | ERQ1: t(502) = -7.34, p < .001, d = .81 ** | H5a: t(502) = 1.81, p = .070, d = .19 | H5b: t(502) = -5.56, p < .001, d = .62 *** |
| Enriching T ask Allocation | ERQ3: t(502) = -2.72, p = .007, d = .30 * | H8a: t(502) = 3.85, p = .005, d = .30 ** | H8b: t(502) = 0.03, p = .977, d = .003 |

*Notes:* Notes. For hypotheses (H): * p < .05. **p < .01. ***p < .001. For exploratory research questions (ERQ) an adapted signi ﬁcance level α = .01 was used: * p < .01. **p < .001.

### Table 4 (p. 9) — Table 4. Outcomes of the moderated regression analyses for variables predicting work characteristics.

Cells found on the page: 45/45 (table_cells).

| Variables | Model 1 (n = 331) B(SE) | Model 1 (n = 331) β | Model 2 (n = 351) B(SE) | Model 2 (n = 351) β | Model 3 (n = 326) B(SE) | Model 3 (n = 326) β | Model 4 (n = 331) B(SE) | Model 4 (n = 331) β |
|---|---|---|---|---|---|---|---|---|
| Need for Autonomy | .12 (.08) | .12 | −.25 (.07) | −.24*** |  |  | .12 (.07) | .12 |
| Need for Cognition |  |  |  |  | −.09 (.06) | −.11 |  |  |
| Contrast 1 a: Instructed – No LLM Use | −.72 (.11) | −.35*** |  |  | −.38 (.09) | −.24*** |  |  |
| Contrast 2 b: V oluntary – Instructed LLM Use |  |  | .86 (.10) | .41*** |  |  |  |  |
| Contrast 3 c: V oluntary – No LLM Use |  |  | .14 (.10) | .07 |  |  |  |  |
| Contrast 1 a x Need for Autonomy | −.37 (.11) | −.26*** |  |  |  |  |  |  |
| Contrast 2 b x Need for Autonomy |  |  | .26 (.11) | .16* |  |  |  |  |
| Contrast 3 c x Need for Autonomy |  |  | −.11 (.11) | .07 |  |  |  |  |
| Contrast 1 a x Need for Cognition |  |  |  |  | .00 (.09) | .00 |  |  |
| F | 19.82 |  | 28.78 |  | 1.61 |  | 7.87 |  |
| df1, df2 | 3, 327 |  | 3, 347 |  | 3, 322 |  | 3, 327 |  |
| Adjusted R 2 | .15*** |  | .19*** |  | .01 |  | .06*** |  |

*Notes:* Notes. aDummy: 1 = Instructed LLM Use, 0 = No LLM Use. bDummy: 1 = V oluntary LLM Use, 0= Instructed LLM Use. cDummy: 1 = Voluntary LLM Use, 0 = No LLM Use. * p < .05. **p < .01. ***p < .001.

### Figure 1 (p. 9) — Figure 1. Mean decision-making Autonomy for Group Contrasts Moderated by Need for Autonomy.

Line graph showing the interaction effects of Need for Autonomy and group contrasts on decision-making autonomy.

### Numbers stated in the text

- p. 2 ✓ “For this, we administered an online experiment with German employees ( N = 505) from various industries, in which participants were randomly assigned to complete two work tasks in one of three conditions: either without LLM use, with explicit instruction to use an LLM, or with the option of voluntary LLM use.” — Study sample size and assignment arms
- p. 6 ✓ “First, ﬁve participants had to be excluded because they actively declined data processing at the end of the survey: after survey completion, participants were debriefed about the LLM manipulation and asked to reconﬁrm their initial consent for study participation.” — Number of participants excluded due to declining data processing
- p. 6 ✓ “Second, 54 participants were excluded based on our eligibility criteria: one participant failed to indicate their age,ﬁve participants reported less than 10 working hours per week, and 48 participants did not pass the attention check.” — Number of participants excluded due to eligibility criteria and attention checks
- p. 6 ✓ “Third, 30 participants in the no LLM condition were excluded for reporting LLM use, while 17 par ticipants in the instructed LLM condition were excluded for not using an LLM.” — Number of participants excluded for non-compliance with experimental conditions
- p. 6 ✓ “Forth, seven participants were excluded due to job advertisements that failed to meet prede ﬁned criteria (covering at least two of the three key aspects included in the instructions), suggesting inattentive task completion.” — Number of participants excluded for inattentive task completion
- p. 6 ✓ “Women were overrepresented (67%) compared to men (32%); two participants (1%) identi ﬁed as non-binary.” — Gender distribution of the final sample
- p. 6 ✓ “Participants’ age ranged from 18 to 64 ( M = 29.26, SD = 9.79) years.” — Age range, mean, and standard deviation of participants
- p. 6 ✓ “The sample was predominantly academic, with 42% holding a university degree, while 36% reported vocational training as their highest quali ﬁcation.” — Educational background of the sample
- p. 6 ✓ “The most represented occupational sector was business, management, and administration (15%), followed by ﬁnance (13%), marketing and sales (11%), and healthcare (7%).” — Occupational sector distribution of the sample
- p. 6 ✓ “On average, participants worked 34.45 h per week ( SD = 10.12), with 80% in of ﬁce-based roles.” — Average working hours and office-based role percentage
- p. 6 ✓ “Work methods autonomy was signiﬁcantly higher with voluntary use ( M = 3.79, SD = .82) than with no LLM use ( M = 3.15, SD = 1.02, tWelch(290.1)= 6.20, p < .001, d = .70) or instructed use ( M = 2.48, SD = 1.02, tWelch(336.68)= 13.35, p < .001, d = 1.42), indicating the successful manipulation of voluntariness.” — Differences in work methods autonomy across experimental conditions
- p. 7 ✓ “Results revealed that only 10 participants (3%) reported no prior experience, and the extent of experience did not differ signiﬁcantly between the two groups (t(349) = 1.12, p = .262, d = .12).” — Prior LLM experience differences between groups
- p. 7 ✓ “Table 2 presents the cell means and standard deviations for each group, and ANOVA results, revealing signi ﬁcant differences between our three experimental groups for decision-making autonomy ( F(2, 502) = 41.02, p < .001, ηp2 = .14), information processing ( F(2, 502) = 9.73, p < .001, ηp2 = .04), and role overload ( F(2, 502) = 28.80, p < .001, ηp2 = .10).” — ANOVA results showing significant group differences on work characteristics
- p. 7 ✓ “As predicted in H1, decision-making autonomy was signi ﬁcantly lower with instructed LLM use than non-use, t(502) = -6.84, p < .001, d = .76.” — Effect of instructed LLM use on decision-making autonomy
- p. 7 ✓ “H3 received partial support: decision-making autonomy was highest with voluntary LLM use and signi ﬁcantly higher than with instructed use, t(502) = 8.48, p < .001, d = .91, but not signi ﬁcantly higher than with non-use, t(502) = 1.35, p = .176, d = .15.” — Effect of voluntary LLM use on decision-making autonomy
- p. 7 ✓ “As postulated in H2, information processing was signi ﬁcantly lower with instructed LLM use than non-use, t(502) = -4.41, p < .001, d = .49.” — Effect of instructed LLM use on information processing
- p. 7 ✓ “Consistent with H4, information processing was signi ﬁcantly higher with voluntary LLM use than instructed use, t(502) = 2.20, p = .028, d = .24.” — Effect of voluntary LLM use on information processing
- p. 7 ✓ “Regarding ERQ 2, information processing was higher with no LLM use than voluntary use, but this difference was not signi ﬁcant at the adjusted level of α = .01, t(502) = -2.27, p = .024, d = .25.” — Information processing differences between no LLM use and voluntary LLM use
- p. 7 ✓ “Regarding ERQ 1, role overload was signi ﬁcantly higher with no LLM use than instructed use, t(502) = -7.34, p < .001, d = .81.” — Effect of instructed LLM use on role overload
- p. 8 ✓ “overload was signi ﬁcantly lower with voluntary LLM use than non-use, t(502) = -5.56, p < .001, d = .62, but not signiﬁcantly lower than with instructed use, t(502) = 1.81, p = .070, d = .19” — Effect of voluntary LLM use on role overload
- p. 8 ✓ “Regression analyses revealed that need for autonomy signi ﬁcantly moderated both signi ﬁcant group differences in decision-making autonomy: interactions with contrasts between instructed and no LLM use (β = −.26, p < .001) and voluntary and instructed LLM use ( β = .16, p = .016) were signi ﬁcant predictors of decision-making autonomy.” — Moderating effects of need for autonomy on decision-making autonomy group contrasts
- p. 8 ✓ “The interaction of need for autonomy with the group contrast between voluntary and no LLM use was not a signi ﬁcant predictor, β = .07, p = .286.” — Interaction effect of need for autonomy with voluntary vs no LLM use
- p. 8 ✓ “Regression analyses indicated that need for cognition did not signi ﬁcantly moderate the group differences in information processing between instructed and no LLM use: the interaction of need for cognition with the group contrast was not a signi ﬁcant predictor, β = .00, p = .994.” — Moderating effect of need for cognition on information processing
- p. 8 ✓ “To assess differences in decision-making performance, we conducted a one-way ANOVA (Table 2), which revealed signiﬁcant group differences, F(2, 502) = 5.26, p = .006, η p 2 = .02.” — ANOVA results for decision-making performance
- p. 9 ✓ “H8 was partially supported: enriching task allocation was signi ﬁcantly higher with voluntary LLM use than instructed use, t(502) = 3.85, p = .005, d = .30, but did not differ signi ﬁcantly from non-use, t(502) = 0.03, p = .977, d = .003.” — Effect of voluntary LLM use on decision-making performance
- p. 9 ✓ “Regarding ERQ 3, enriching task allocation was signi ﬁcantly higher with no LLM use than instructed use, t(502) = -2.72, p = .007, d = .30.” — Differences in enriching task allocation between no LLM use and instructed use

## c. The estimates mapped to the estimands

### E1 — In Two HR-related work tasks, instructed LLM use versus no LLM use on Decision-making Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 3, col Group 2–1 (Instructed – no LLM use), row Decision-making Autonomy | Pairwise planned contrast | 153 | 3.45 | 0.98 | 178 | 2.72 | 1.03 | 505 | d = .76 *** | 0.76 | standardized_difference | SDs |  |  |  | < .001 | -6.84 |  | p. 8 ✓ “H1: t(502) = -6.84, p < .001, d = .76 ***” | p. 7 ✓ “As predicted in H1, decision-making autonomy was signi ﬁcantly lower with instructed LLM use than non-use, t(502) = -6.84, p < .001, d = .76.” |
| est_2 | supporting | Table 4, col Model 1 (n = 331) B(SE), row Contrast 1 a: Instructed – No LLM Use | Moderated regression controlling for Need for Autonomy |  |  |  |  |  |  | 331 |  | -0.72 | regression_coefficient |  | 0.11 |  |  |  |  |  | p. 9 ✗ “−.72 (.11)” |  |

*Why est_1 is the main estimate:* Table 3 presents the planned contrasts directly testing the authors' hypotheses.

### E2 — In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Decision-making Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Decision-making Autonomy | Pairwise planned contrast | 178 | 2.72 | 1.03 | 174 | 3.6 | 0.9 | 505 | d = .91 *** | 0.91 | standardized_difference | SDs |  |  |  | < .001 | 8.48 |  | p. 8 ✓ “H3a: t(502) = 8.48, p < .001, d = .91 ***” | p. 7 ✓ “H3 received partial support: decision-making autonomy was highest with voluntary LLM use and signi ﬁcantly higher than with instructed use, t(502) = 8.48, p < .001, d = .91” |
| est_4 | supporting | Table 4, col Model 2 (n = 351) B(SE), row Contrast 2 b: V oluntary – Instructed LLM Use | Moderated regression controlling for Need for Autonomy |  |  |  |  |  |  | 351 |  | 0.86 | regression_coefficient |  | 0.1 |  |  |  |  |  | p. 9 ✗ “.86 (.10)” |  |

*Why est_3 is the main estimate:* Table 3 presents the planned contrasts directly testing the authors' hypotheses.

### E3 — In Two HR-related work tasks, voluntary LLM use versus no LLM use on Decision-making Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 3, col Group 3–1 (V oluntary– no LLM use), row Decision-making Autonomy | Pairwise planned contrast | 153 | 3.45 | 0.98 | 174 | 3.6 | 0.9 | 505 | d = .15 | 0.15 | standardized_difference | SDs |  |  | 0.176 | = .176 | 1.35 |  | p. 8 ✓ “H3b: t(502) = 1.35, p = .176, d = .15” | p. 7 ✓ “but not signi ﬁcantly higher than with non-use, t(502) = 1.35, p = .176, d = .15.” |
| est_6 | supporting | Table 4, col Model 2 (n = 351) B(SE), row Contrast 3 c: V oluntary – No LLM Use | Moderated regression controlling for Need for Autonomy |  |  |  |  |  |  | 351 |  | 0.14 | regression_coefficient |  | 0.1 |  |  |  |  |  | p. 9 ✗ “.14 (.10)” |  |

*Why est_5 is the main estimate:* Table 3 presents the planned contrasts testing the authors' hypotheses.

### E4 — In Two HR-related work tasks, instructed LLM use versus no LLM use on Decision-making Autonomy, for Need for Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 4, col Model 1 (n = 331) B(SE), row Contrast 1 a x Need for Autonomy | Moderated regression analysis |  |  |  |  |  |  | 331 |  | -0.37 | interaction |  | 0.11 |  |  |  |  |  | p. 9 ✗ “−.37 (.11)” | p. 8 ✓ “interactions with contrasts between instructed and no LLM use (β = −.26, p < .001)” |

*Why est_7 is the main estimate:* The table reports the regression model designed to test this interaction.

### E5 — In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Decision-making Autonomy, for Need for Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 4, col Model 2 (n = 351) B(SE), row Contrast 2 b x Need for Autonomy | Moderated regression analysis |  |  |  |  |  |  | 351 |  | 0.26 | interaction |  | 0.11 |  |  |  |  |  | p. 9 ✗ “.26 (.11)” | p. 8 ✓ “and voluntary and instructed LLM use ( β = .16, p = .016) were signi ﬁcant predictors of decision-making autonomy.” |

*Why est_8 is the main estimate:* The table reports the regression model designed to test this interaction.

### E6 — In Two HR-related work tasks, voluntary LLM use versus no LLM use on Decision-making Autonomy, for Need for Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 4, col Model 2 (n = 351) B(SE), row Contrast 3 c x Need for Autonomy | Moderated regression analysis |  |  |  |  |  |  | 351 |  | -0.11 | interaction |  | 0.11 |  |  |  |  |  | p. 9 ✗ “−.11 (.11)” | p. 8 ✓ “The interaction of need for autonomy with the group contrast between voluntary and no LLM use was not a signi ﬁcant predictor, β = .07, p = .286.” |

*Why est_9 is the main estimate:* The table reports the regression model designed to test this interaction.

### E7 — In Two HR-related work tasks, instructed LLM use versus no LLM use on Information Processing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 3, col Group 2–1 (Instructed – no LLM use), row Information Processing | Pairwise planned contrast | 153 | 2.67 | 0.71 | 178 | 2.28 | 0.86 | 505 | d = .49 *** | 0.49 | standardized_difference | SDs |  |  |  | < .001 | -4.41 |  | p. 8 ✓ “H2: t(502) = -4.41, p < .001, d = .49 ***” | p. 7 ✓ “As postulated in H2, information processing was signi ﬁcantly lower with instructed LLM use than non-use, t(502) = -4.41, p < .001, d = .49.” |
| est_11 | supporting | Table 4, col Model 3 (n = 326) B(SE), row Contrast 1 a: Instructed – No LLM Use | Moderated regression controlling for Need for Cognition |  |  |  |  |  |  | 326 |  | -0.38 | regression_coefficient |  | 0.09 |  |  |  |  |  | p. 9 ✗ “−.38 (.09)” |  |

*Why est_10 is the main estimate:* Table 3 presents the planned contrasts directly testing the authors' hypotheses.

### E8 — In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Information Processing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Information Processing | Pairwise planned contrast | 178 | 2.28 | 0.86 | 174 | 2.47 | 0.8 | 505 | d = .24 * | 0.24 | standardized_difference | SDs |  |  | 0.028 | = .028 | 2.20 |  | p. 8 ✓ “H4: t(502) = 2.20, p = .028, d = .24 *” | p. 7 ✓ “Consistent with H4, information processing was signi ﬁcantly higher with voluntary LLM use than instructed use, t(502) = 2.20, p = .028, d = .24.” |

*Why est_12 is the main estimate:* Table 3 presents the planned contrasts directly testing the hypotheses.

### E9 — In Two HR-related work tasks, voluntary LLM use versus no LLM use on Information Processing.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 3, col Group 3–1 (V oluntary– no LLM use), row Information Processing | Pairwise planned contrast | 153 | 2.67 | 0.71 | 174 | 2.47 | 0.8 | 505 | d = .25 | 0.25 | standardized_difference | SDs |  |  | 0.024 | = .024 | -2.27 |  | p. 8 ✓ “ERQ2: t(502) = -2.27, p = .024, d = .25” | p. 7 ✓ “Regarding ERQ 2, information processing was higher with no LLM use than voluntary use, but this difference was not signi ﬁcant at the adjusted level of α = .01, t(502) = -2.27, p = .024, d = .25.” |

*Why est_13 is the main estimate:* Table 3 presents the planned contrasts directly testing the exploratory questions.

### E10 — In Two HR-related work tasks, instructed LLM use versus no LLM use on Information Processing, for Need for Cognition.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 4, col Model 3 (n = 326) B(SE), row Contrast 1 a x Need for Cognition | Moderated regression analysis |  |  |  |  |  |  | 326 |  | 0.0 | interaction |  | 0.09 |  |  |  |  |  | p. 9 ✗ “.00 (.09)” | p. 8 ✓ “the interaction of need for cognition with the group contrast was not a signi ﬁcant predictor, β = .00, p = .994.” |

*Why est_14 is the main estimate:* The table reports the regression model designed to test this interaction.

### E11 — In Two HR-related work tasks, instructed LLM use versus no LLM use on Role Overload.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 3, col Group 2–1 (Instructed – no LLM use), row Role Overload | Pairwise planned contrast | 153 | 2.36 | 0.82 | 178 | 1.72 | 0.74 | 505 | d = .81 ** | 0.81 | standardized_difference | SDs |  |  |  | < .001 | -7.34 |  | p. 8 ✓ “ERQ1: t(502) = -7.34, p < .001, d = .81 **” | p. 7 ✓ “Regarding ERQ 1, role overload was signi ﬁcantly higher with no LLM use than instructed use, t(502) = -7.34, p < .001, d = .81.” |

*Why est_15 is the main estimate:* Table 3 presents the planned contrasts directly testing the exploratory questions.

### E12 — In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Role Overload.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Role Overload | Pairwise planned contrast | 178 | 1.72 | 0.74 | 174 | 1.87 | 0.81 | 505 | d = .19 | 0.19 | standardized_difference | SDs |  |  | 0.07 | = .070 | 1.81 |  | p. 8 ✓ “H5a: t(502) = 1.81, p = .070, d = .19” | p. 8 ✓ “but not signiﬁcantly lower than with instructed use, t(502) = 1.81, p = .070, d = .19” |

*Why est_16 is the main estimate:* Table 3 presents the planned contrasts testing the hypotheses.

### E13 — In Two HR-related work tasks, voluntary LLM use versus no LLM use on Role Overload.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 3, col Group 3–1 (V oluntary– no LLM use), row Role Overload | Pairwise planned contrast | 153 | 2.36 | 0.82 | 174 | 1.87 | 0.81 | 505 | d = .62 *** | 0.62 | standardized_difference | SDs |  |  |  | < .001 | -5.56 |  | p. 8 ✓ “H5b: t(502) = -5.56, p < .001, d = .62 ***” | p. 8 ✓ “overload was signi ﬁcantly lower with voluntary LLM use than non-use, t(502) = -5.56, p < .001, d = .62” |

*Why est_17 is the main estimate:* Table 3 presents the planned contrasts testing the hypotheses.

### E14 — In Two HR-related work tasks, voluntary LLM use versus no LLM use on Work Methods Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | text | Welch t-test | 153 | 3.15 | 1.02 | 174 | 3.79 | 0.82 |  | d = .70 | 0.7 | standardized_difference | SDs |  |  |  | < .001 | 6.20 |  | p. 6 ✓ “Work methods autonomy was signiﬁcantly higher with voluntary use ( M = 3.79, SD = .82) than with no LLM use ( M = 3.15, SD = 1.02, tWelch(290.1)= 6.20, p < .001, d = .70)” |  |

*Why est_18 is the main estimate:* Reported in text as manipulation check for voluntariness.

### E15 — In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Work Methods Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | text | Welch t-test | 178 | 2.48 | 1.02 | 174 | 3.79 | 0.82 |  | d = 1.42 | 1.42 | standardized_difference | SDs |  |  |  | < .001 | 13.35 |  | p. 6 ✓ “or instructed use ( M = 2.48, SD = 1.02, tWelch(336.68)= 13.35, p < .001, d = 1.42), indicating the successful manipulation of voluntariness.” |  |

*Why est_19 is the main estimate:* Reported in text as manipulation check for voluntariness.

### E16 — In Two HR-related work tasks, instructed LLM use versus no LLM use on Enriching Task Allocation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 3, col Group 2–1 (Instructed – no LLM use), row Enriching T ask Allocation | Pairwise planned contrast | 153 | 2.67 | 1.58 | 178 | 2.2 | 1.63 | 505 | d = .30 * | 0.3 | standardized_difference | SDs |  |  | 0.007 | = .007 | -2.72 |  | p. 8 ✓ “ERQ3: t(502) = -2.72, p = .007, d = .30 *” | p. 9 ✓ “Regarding ERQ 3, enriching task allocation was signi ﬁcantly higher with no LLM use than instructed use, t(502) = -2.72, p = .007, d = .30.” |

*Why est_20 is the main estimate:* Table 3 presents the planned contrasts testing the hypotheses.

### E17 — In Two HR-related work tasks, voluntary LLM use versus instructed LLM use on Enriching Task Allocation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Enriching T ask Allocation | Pairwise planned contrast | 178 | 2.2 | 1.63 | 174 | 2.68 | 1.49 | 505 | d = .30 ** | 0.3 | standardized_difference | SDs |  |  | 0.005 | = .005 | 3.85 |  | p. 8 ✓ “H8a: t(502) = 3.85, p = .005, d = .30 **” | p. 9 ✓ “H8 was partially supported: enriching task allocation was signi ﬁcantly higher with voluntary LLM use than instructed use, t(502) = 3.85, p = .005, d = .30” |

*Why est_21 is the main estimate:* Table 3 presents the planned contrasts testing the hypotheses.

### E18 — In Two HR-related work tasks, voluntary LLM use versus no LLM use on Enriching Task Allocation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 3, col Group 3–1 (V oluntary– no LLM use), row Enriching T ask Allocation | Pairwise planned contrast | 153 | 2.67 | 1.58 | 174 | 2.68 | 1.49 | 505 | d = .003 | 0.003 | standardized_difference | SDs |  |  | 0.977 | = .977 | 0.03 |  | p. 8 ✓ “H8b: t(502) = 0.03, p = .977, d = .003” | p. 9 ✓ “but did not differ signi ﬁcantly from non-use, t(502) = 0.03, p = .977, d = .003.” |

*Why est_22 is the main estimate:* Table 3 presents the planned contrasts testing the hypotheses.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Row 'Decision-making Autonomy', Column 'One-Way ANOVA Results': Omnibus difference between the three groups on Decision-making Autonomy.
- Table 2, Row 'Information Processing', Column 'One-Way ANOVA Results': Omnibus difference between the three groups on Information Processing.
- Table 2, Row 'Role Overload', Column 'One-Way ANOVA Results': Omnibus difference between the three groups on Role Overload.
- Table 2, Row 'Enriching T ask Allocation', Column 'One-Way ANOVA Results': Omnibus difference between the three groups on Enriching Task Allocation.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 6 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | 2025 (p. 6 ✓) |
| period_start_month | 12 |
| period_end_year | 2026 (p. 6 ✓) |
| period_end_month | 2 |
| sample_size | 505 (p. 6 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| incentivized | "no" (p. 6 ✓) |
| focus_topic | "other" [proposed: work design] (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper uses the wording 'ChatGPT (model: gpt-5-nano)', which may be an anonymized or fake model name, but is captured exactly as written." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Two HR-related work tasks" |
| task_label | "other" [proposed: decision-making and text generation] (p. 6 ✓) |
| soc_major_group | "13" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Two tasks completed sequentially." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "no LLM use" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "German employees across diverse industries" (p. 6 ✓) |
| sample_population_type | "general_population" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Germany"] (p. 6 ✓) |
| n_arm | 153 (p. 8 ✓) |
| arm_description | "task completion without LLM use" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "instructed LLM use" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "German employees across diverse industries" (p. 6 ✓) |
| sample_population_type | "general_population" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Germany"] (p. 6 ✓) |
| n_arm | 178 (p. 8 ✓) |
| arm_description | "task completion with the explicit instruction to work with an LLM" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT (model: gpt-5-nano)" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "voluntary LLM use" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "German employees across diverse industries" (p. 6 ✓) |
| sample_population_type | "general_population" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Germany"] (p. 6 ✓) |
| n_arm | 174 (p. 8 ✓) |
| arm_description | "task completion with voluntary LLM use" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT (model: gpt-5-nano)" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 35 result row(s) (13 reference-arm rows, 31 marked main). Quotes found: 110/112.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Decision-making Autonomy | full sample |  | reference | ✓ | 153 | 3.45 | 0.98 |  |  |  | Table 3, col Group 2–1 (Instructed – no LLM use), row Decision-making Autonomy |
| T1 | T1 | C | Decision-making Autonomy | full sample |  | main | ✓ | 178 | 2.72 | 1.03 | d = .76 *** |  | < .001 | Table 3, col Group 2–1 (Instructed – no LLM use), row Decision-making Autonomy |
| T1 | T1 | C | Decision-making Autonomy | full sample |  | supporting |  |  |  |  |  | 0.11 |  | Table 4, col Model 1 (n = 331) B(SE), row Contrast 1 a: Instructed – No LLM Use |
| T1 | T1 |  | Decision-making Autonomy | full sample |  | reference | ✓ | 178 | 2.72 | 1.03 |  |  |  | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Decision-making Autonomy |
| T1 | T2 | T1 | Decision-making Autonomy | full sample |  | main | ✓ | 174 | 3.6 | 0.9 | d = .91 *** |  | < .001 | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Decision-making Autonomy |
| T1 | T2 | T1 | Decision-making Autonomy | full sample |  | supporting |  |  |  |  |  | 0.1 |  | Table 4, col Model 2 (n = 351) B(SE), row Contrast 2 b: V oluntary – Instructed LLM Use |
| T1 | T2 | C | Decision-making Autonomy | full sample |  | main | ✓ | 174 | 3.6 | 0.9 | d = .15 |  | 0.176 | Table 3, col Group 3–1 (V oluntary– no LLM use), row Decision-making Autonomy |
| T1 | T2 | C | Decision-making Autonomy | full sample |  | supporting |  |  |  |  |  | 0.1 |  | Table 4, col Model 2 (n = 351) B(SE), row Contrast 3 c: V oluntary – No LLM Use |
| T1 | C |  | Decision-making Autonomy | by Need for Autonomy |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Model 1 (n = 331) B(SE), row Contrast 1 a x Need for Autonomy |
| T1 | T1 | C | Decision-making Autonomy | by Need for Autonomy |  | main | ✓ |  |  |  |  | 0.11 |  | Table 4, col Model 1 (n = 331) B(SE), row Contrast 1 a x Need for Autonomy |
| T1 | T1 |  | Decision-making Autonomy | by Need for Autonomy |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Model 2 (n = 351) B(SE), row Contrast 2 b x Need for Autonomy |
| T1 | T2 | T1 | Decision-making Autonomy | by Need for Autonomy |  | main | ✓ |  |  |  |  | 0.11 |  | Table 4, col Model 2 (n = 351) B(SE), row Contrast 2 b x Need for Autonomy |
| T1 | T2 | C | Decision-making Autonomy | by Need for Autonomy |  | main | ✓ |  |  |  |  | 0.11 |  | Table 4, col Model 2 (n = 351) B(SE), row Contrast 3 c x Need for Autonomy |
| T1 | C |  | Information Processing | full sample |  | reference | ✓ | 153 | 2.67 | 0.71 |  |  |  | Table 3, col Group 2–1 (Instructed – no LLM use), row Information Processing |
| T1 | T1 | C | Information Processing | full sample |  | main | ✓ | 178 | 2.28 | 0.86 | d = .49 *** |  | < .001 | Table 3, col Group 2–1 (Instructed – no LLM use), row Information Processing |
| T1 | T1 | C | Information Processing | full sample |  | supporting |  |  |  |  |  | 0.09 |  | Table 4, col Model 3 (n = 326) B(SE), row Contrast 1 a: Instructed – No LLM Use |
| T1 | T1 |  | Information Processing | full sample |  | reference | ✓ | 178 | 2.28 | 0.86 |  |  |  | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Information Processing |
| T1 | T2 | T1 | Information Processing | full sample |  | main | ✓ | 174 | 2.47 | 0.8 | d = .24 * |  | 0.028 | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Information Processing |
| T1 | T2 | C | Information Processing | full sample |  | main | ✓ | 174 | 2.47 | 0.8 | d = .25 |  | 0.024 | Table 3, col Group 3–1 (V oluntary– no LLM use), row Information Processing |
| T1 | C |  | Information Processing | by Need for Cognition |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Model 3 (n = 326) B(SE), row Contrast 1 a x Need for Cognition |
| T1 | T1 | C | Information Processing | by Need for Cognition |  | main | ✓ |  |  |  |  | 0.09 |  | Table 4, col Model 3 (n = 326) B(SE), row Contrast 1 a x Need for Cognition |
| T1 | C |  | Role Overload | full sample |  | reference | ✓ | 153 | 2.36 | 0.82 |  |  |  | Table 3, col Group 2–1 (Instructed – no LLM use), row Role Overload |
| T1 | T1 | C | Role Overload | full sample |  | main | ✓ | 178 | 1.72 | 0.74 | d = .81 ** |  | < .001 | Table 3, col Group 2–1 (Instructed – no LLM use), row Role Overload |
| T1 | T1 |  | Role Overload | full sample |  | reference | ✓ | 178 | 1.72 | 0.74 |  |  |  | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Role Overload |
| T1 | T2 | T1 | Role Overload | full sample |  | main | ✓ | 174 | 1.87 | 0.81 | d = .19 |  | 0.07 | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Role Overload |
| T1 | T2 | C | Role Overload | full sample |  | main | ✓ | 174 | 1.87 | 0.81 | d = .62 *** |  | < .001 | Table 3, col Group 3–1 (V oluntary– no LLM use), row Role Overload |
| T1 | C |  | Work Methods Autonomy | full sample |  | reference | ✓ | 153 | 3.15 | 1.02 |  |  |  | text |
| T1 | T2 | C | Work Methods Autonomy | full sample |  | main | ✓ | 174 | 3.79 | 0.82 | d = .70 |  | < .001 | text |
| T1 | T1 |  | Work Methods Autonomy | full sample |  | reference | ✓ | 178 | 2.48 | 1.02 |  |  |  | text |
| T1 | T2 | T1 | Work Methods Autonomy | full sample |  | main | ✓ | 174 | 3.79 | 0.82 | d = 1.42 |  | < .001 | text |
| T1 | C |  | Enriching Task Allocation | full sample |  | reference | ✓ | 153 | 2.67 | 1.58 |  |  |  | Table 3, col Group 2–1 (Instructed – no LLM use), row Enriching T ask Allocation |
| T1 | T1 | C | Enriching Task Allocation | full sample |  | main | ✓ | 178 | 2.2 | 1.63 | d = .30 * |  | 0.007 | Table 3, col Group 2–1 (Instructed – no LLM use), row Enriching T ask Allocation |
| T1 | T1 |  | Enriching Task Allocation | full sample |  | reference | ✓ | 178 | 2.2 | 1.63 |  |  |  | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Enriching T ask Allocation |
| T1 | T2 | T1 | Enriching Task Allocation | full sample |  | main | ✓ | 174 | 2.68 | 1.49 | d = .30 ** |  | 0.005 | Table 3, col Group 3–2 (V oluntary– instructed LLM use), row Enriching T ask Allocation |
| T1 | T2 | C | Enriching Task Allocation | full sample |  | main | ✓ | 174 | 2.68 | 1.49 | d = .003 |  | 0.977 | Table 3, col Group 3–1 (V oluntary– no LLM use), row Enriching T ask Allocation |

### Checks: 46 failing, 101 warnings

- **fail** `tasks[0].results[9].effect` quote_not_found: quote not found in the PDF text (p. 9): "−.37 (.11) | interactions with contrasts between instructed and no LLM use (β = −.26, p < .001)"
- **fail** `tasks[0].results[12].effect` quote_not_found: quote not found in the PDF text (p. 9): "−.11 (.11) | The interaction of need for autonomy with the group contrast between voluntary and no LLM use was not a sig"
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 178 does not appear in its quote
- **fail** `tasks[0].arms[2].n_arm` number_not_in_quote: n_arm = 174 does not appear in its quote
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 3.45 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 0.98 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 2.72 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 1.03 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 2.72 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 1.03 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 3.6 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 0.9 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 3.6 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 0.9 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 2.67 does not appear in its quote
- **fail** `tasks[0].results[13].stats:sd` number_not_in_quote: sd = 0.71 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 2.28 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 0.86 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 2.28 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 0.86 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 2.47 does not appear in its quote
- **fail** `tasks[0].results[17].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 2.47 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 2.36 does not appear in its quote
- **fail** `tasks[0].results[21].stats:sd` number_not_in_quote: sd = 0.82 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 1.72 does not appear in its quote
- **fail** `tasks[0].results[22].stats:sd` number_not_in_quote: sd = 0.74 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 1.72 does not appear in its quote
- **fail** `tasks[0].results[23].stats:sd` number_not_in_quote: sd = 0.74 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 1.87 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 0.81 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 1.87 does not appear in its quote
- **fail** `tasks[0].results[25].stats:sd` number_not_in_quote: sd = 0.81 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 3.79 does not appear in its quote
- **fail** `tasks[0].results[29].stats:sd` number_not_in_quote: sd = 0.82 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 2.67 does not appear in its quote
- **fail** `tasks[0].results[30].stats:sd` number_not_in_quote: sd = 1.58 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 2.2 does not appear in its quote
- **fail** `tasks[0].results[31].stats:sd` number_not_in_quote: sd = 1.63 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 2.2 does not appear in its quote
- **fail** `tasks[0].results[32].stats:sd` number_not_in_quote: sd = 1.63 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 2.68 does not appear in its quote
- **fail** `tasks[0].results[33].stats:sd` number_not_in_quote: sd = 1.49 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = 2.68 does not appear in its quote
- **fail** `tasks[0].results[34].stats:sd` number_not_in_quote: sd = 1.49 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 153 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 505 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 331 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 174 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 505 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 351 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 174 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 505 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 351 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 331 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 351 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 351 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 153 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 505 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 326 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 174 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 505 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 174 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 505 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 326 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 153 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 505 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 174 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 505 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 174 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 505 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 153 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 174 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].stats:n` n_not_in_quote: n = 178 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 174 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 153 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 505 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 178 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 174 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` n_not_in_quote: n_obs = 505 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[34].stats:n` number_on_page_not_in_quote: n = 174 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` n_not_in_quote: n_obs = 505 is not in the quote (counts are often stated elsewhere)
- **warn** `estimates[est_1]` number_not_in_source_row: mean_ref = 3.45 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_1]` number_not_in_source_row: mean_treat = 2.72 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_1]` number_not_in_source_row: sd_ref = 0.98 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_1]` number_not_in_source_row: sd_treat = 1.03 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: mean_ref = 2.72 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: mean_treat = 3.6 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: sd_ref = 1.03 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: sd_treat = 0.9 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_5]` number_not_in_source_row: mean_ref = 3.45 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_5]` number_not_in_source_row: mean_treat = 3.6 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_5]` number_not_in_source_row: sd_ref = 0.98 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_5]` number_not_in_source_row: sd_treat = 0.9 is not in the cited row “Decision-making Autonomy” nor its SE row
- **warn** `estimates[est_10]` number_not_in_source_row: mean_ref = 2.67 is not in the cited row “Information Processing” nor its SE row
- **warn** `estimates[est_10]` number_not_in_source_row: mean_treat = 2.28 is not in the cited row “Information Processing” nor its SE row
- **warn** `estimates[est_10]` number_not_in_source_row: sd_ref = 0.71 is not in the cited row “Information Processing” nor its SE row
- **warn** `estimates[est_10]` number_not_in_source_row: sd_treat = 0.86 is not in the cited row “Information Processing” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 5 of 5
- estimands: 18 in both runs, 0 only here, 0 only in r2
- estimates: 22 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 3/4, arms 24/24
- design cells over 0 runs and the primary: 40 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also () (1)
- `tasks[0].task_label`: 'evaluation_selection' by 2 of 3 readings; also other (1)
