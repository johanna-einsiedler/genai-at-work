# Split extraction, a trial — Who performs better? Exploring the role of generative AI in creativity and brainstorming (f4bc4448815e)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 87,384 input and 53,684 output tokens, about $0.82. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Brainstorming Task | A 10-minute context-specific brainstorming task aimed at generating ideas to improve the university's SOAR program. | Undergraduate students | p. 4 ✓ “Participants were asked to complete a 10-min context specific brainstorming task aimed at generating ideas to improve the university's Student Orientation, Advising, and Registration (SOAR) program.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Independent ideation | brainstormed alone | Undergraduate students |  |  | p. 4 ✓ “In the independent ideation condition, participants brainstormed alone.” |
| T1 | T1 |  |  | AI-assisted ideation | used Microsoft Co-pilot to support idea generation | Undergraduate students |  |  | p. 4 ✓ “In the AI-assisted condition, participants used Microsoft Co-pilot (Auto mode), a university-licensed generative AI system, to support their idea generation.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_quantity | Quantity of ideas | count | up | performance | output_count | productivity_time | output | The total number of unique ideas typed by participants in the Word document | p. 5 ✓ “The total number of unique ideas typed by participants in the Word document was taken as quantity of ideas.” |
| out_originality | Originality of ideas | 1 to 5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a 5-point scale (1=poor to 5=excellent) | p. 5 ✓ “1). originality, representing the novelty and uniqueness of the idea;” |
| out_feasibility | Feasibility of ideas | 1 to 5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a 5-point scale (1=poor to 5=excellent) | p. 5 ✓ “2). feasibility, referring to the ease of implementation of the idea;” |
| out_fun | Fun of ideas | 1 to 5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a 5-point scale (1=poor to 5=excellent) | p. 5 ✓ “3). fun, representing the perceived enjoyability of the idea.” |
| out_flexibility | Flexibility of ideas | categories | up | performance | other | output_diversity | output | Counting the number of distinct idea categories produced by each participant | p. 5 ✓ “Idea flexibility was assessed by counting the number of distinct idea categories produced by each participant, reflecting the diversity of their idea pool.” |
| out_impression | Impression management | 1 to 7 scale | neutral | subjective |  | secondary_outcome | worker | Averaged responses on five items adapted from Wayne and Ferris (1990), rated on a 7-point Likert scale | p. 5 ✓ “Responses on these five items were averaged to present participants' impression management score during the individual idea generation phase” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_imp_full | T1 | T1 vs C | out_impression | Full sample |  | ai_vs_no_ai |  | Table 1 | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Impression management. | p. 6 ✓ “The main effect of ideation condition on participants ' impression management was not significant, F (1, 208) = .413, η 2 = .002, p = .521” |
| est_imp_int | T1 | T1 vs C | out_impression | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Impression management, for Anticipated human teammate vs Anticipated AI teammate. | p. 6 ✓ “nor was the interaction between the two factors, F (1, 208) = .662, η 2 = .003, p = .417.” |
| est_qty_full | T1 | T1 vs C | out_quantity | Full sample |  | ai_vs_no_ai |  | Table 1 | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Quantity of ideas. | p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η 2 = .020, p = .043” |
| est_qty_int | T1 | T1 vs C | out_quantity | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Quantity of ideas, for Anticipated human teammate vs Anticipated AI teammate. | p. 6 ✓ “nor was the interaction between the two factors, F (1, 208) = 1.53, η 2 = .007, p = .217.” |
| est_orig_full | T1 | T1 vs C | out_originality | Full sample |  | ai_vs_no_ai |  | Table 1 | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Originality of ideas. | p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η 2 = .075, p < .001” |
| est_orig_human | T1 | T1 vs C | out_originality | Anticipated human teammate |  | ai_vs_no_ai |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation” |
| est_orig_ai | T1 | T1 vs C | out_originality | Anticipated AI teammate |  | ai_vs_no_ai |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated AI teammate. | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently” |
| est_orig_int | T1 | T1 vs C | out_originality | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated human teammate vs Anticipated AI teammate. | p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F (1, 208) = 7.61, η 2 = .035, p = .006.” |
| est_feas_full | T1 | T1 vs C | out_feasibility | Full sample |  | ai_vs_no_ai |  | Table 1 | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Feasibility of ideas. | p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η 2 = .013, p = .101.” |
| est_feas_human | T1 | T1 vs C | out_feasibility | Anticipated human teammate |  | ai_vs_no_ai |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently” |
| est_feas_ai | T1 | T1 vs C | out_feasibility | Anticipated AI teammate |  | ai_vs_no_ai |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated AI teammate. | p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation” |
| est_feas_int | T1 | T1 vs C | out_feasibility | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated human teammate vs Anticipated AI teammate. | p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F (1, 208) = 10.80, η 2 = .049, p = .001.” |
| est_fun_full | T1 | T1 vs C | out_fun | Full sample |  | ai_vs_no_ai |  | Table 1 | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Fun of ideas. | p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η 2 = .020, p = .041” |
| est_fun_human | T1 | T1 vs C | out_fun | Anticipated human teammate |  | ai_vs_no_ai |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation” |
| est_fun_ai | T1 | T1 vs C | out_fun | Anticipated AI teammate |  | ai_vs_no_ai |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated AI teammate. | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently” |
| est_fun_int | T1 | T1 vs C | out_fun | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated human teammate vs Anticipated AI teammate. | p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F (1, 208) = 9.58, η 2 = .044, p = .002.” |
| est_flex_full | T1 | T1 vs C | out_flexibility | Full sample |  | ai_vs_no_ai |  | Table 1 | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Flexibility of ideas. | p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η 2 = .024, p = .026” |
| est_flex_int | T1 | T1 vs C | out_flexibility | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In Brainstorming Task, AI-assisted ideation versus Independent ideation on Flexibility of ideas, for Anticipated human teammate vs Anticipated AI teammate. | p. 7 ✓ “and the interaction between the two factors, F (1, 208) = .65, η 2 = .003, p = .421, were not significant.” |

## b. The exhibits as printed

### Table 1 (p. 9) — Summary of Study Measurements in Descriptive Statistics

Cells found on the page: 48/48 (table_cells).

| DV | Independent Mean | Independent SD | AI-Assisted Mean | AI-Assisted SD | Human Mean | Human SD | AI Mean | AI SD |
|---|---|---|---|---|---|---|---|---|
| Quantity | 13.24* | 5.8 | 11.69* | 7.00 | 12.50 | 6.80 | 12.39 | 6.46 |
| Quality – Originality | 2.99*** | .47 | 3.34*** | .56 | 3.24** | .59 | 3.04** | .45 |
| Quality – Feasibility | 3.43 | .56 | 3.37 | .70 | 3.44 | .63 | 3.32 | .64 |
| Quality – Fun | 3.18* | .56 | 3.44* | .73 | 3.45*** | .67 | 3.06*** | .56 |
| Flexibility | 6.66* | 1.95 | 6.06* | 2.22 | 6.29 | 2.17 | 6.48 | 2.00 |
| Impression Management | 4.39 | 1.26 | 4.30 | 1.37 | 4.75*** | 1.09 | 3.61*** | 1.29 |

*Notes:* Note: *p < .05, **p < .01, ***p < .001.

### Table 2 (p. 9) — Means, standard deviation and Pearson correlation matrix for continuous variables (N = 212)

Cells found on the page: 34/34 (table_cells).

|  | M | SD | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|
| 1. Quantity of Ideas | 12.46 | 6.46 | - | ​ | ​ | ​ | ​ | ​ |
| 2. Originality of Ideas | 3.17 | .55 | .019 | - | ​ | ​ | ​ | ​ |
| 3. Feasibility of Ideas | 3.40 | .63 | .034 | .051 | - | ​ | ​ | ​ |
| 4. Fun of Ideas | 3.31 | .66 | .027 | .37** | .33** | - | ​ | ​ |
| 5. Flexibility of Ideas | 6.36 | 2.11 | .75** | .078 | .039 | .003 | - | ​ |
| 6. Impression Management | 4.34 | 1.28 | .045 | .089 | .044 | .036 | .050 | (.75) |

*Notes:* *p < .05, **p < .001. Cronbach's alphas are shown in the diagonal.

### Fig. 1 (p. 9) — Brainstorming Process with the Incorporation of AI

Figure mapping the brainstorming process and incorporation of AI.

### Numbers stated in the text

- p. 4 ✓ “A priori power analysis indicated that a sample of N = 128 would be sufficient to detect a small-to-medium effect size ( f = .25) with 80% power.” — A priori power analysis sample size requirement.
- p. 4 ✓ “Although the distribution of participants across conditions was uneven due to the study being nested within a larger project, the final sample of N = 212 participants yield an estimated post-hoc power of 95%, indicating adequate sensitivity to detect effects of the targeted magnitude.” — Final sample size and post-hoc power.
- p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” — Participant assignment breakdown across the four conditions.
- p. 4 ✓ “A total of 224 participants were recruited for this in-person lab experiment at a large public university in the Midwestern United States.” — Total recruited participants.
- p. 4 ✓ “Ten participants failed the condition-check items assessing whether they correctly identified their anticipated partner or if they received the AI assistance and were, therefore, excluded from the analyses.” — Participants excluded for failing condition-check items.
- p. 4 ✓ “Two participants were also excluded from the study: one due to a facilitator error in failing to provide the required written handout, and the other due to a language barrier that made it difficult for the participant to clearly articulate her ideas in writing.” — Additional participants excluded from the study.
- p. 4 ✓ “The final sample consisted of 212 undergraduate students (75.5% female, 23.6% male, .9% other).” — Final sample gender demographics.
- p. 4 ✓ “Participants ’ average age was 20.02 ( SD = 1.67); 69.3% White, 4.2% Black, 23.1% Asian, 1.9% American Indian; .5% Pacific Islander, and 3.8% preferred not to answer.” — Age and racial demographics of the sample.
- p. 4 ✓ “In addition, participants could receive a $20 gift card if they were in the top 25% of task performance.” — Incentive compensation detail.
- p. 4 ✓ “Participants were asked to complete a 10-min context specific brainstorming task aimed at generating ideas to improve the university's Student Orientation, Advising, and Registration (SOAR) program.” — Brainstorming task duration.
- p. 5 ✓ “After obtaining informed consent, participants watched a brief 2-min video demonstrating traditional group brainstorming techniques developed by IDEO.” — Duration of the instructional video.
- p. 5 ✓ “A pilot test using an 8-min individual ideation session on the same task revealed that the duration was insufficient, particularly in the AI-assisted condition, as participants needed additional time to type and wait for the responses.” — Duration of pilot test individual ideation session.
- p. 5 ✓ “Hence, the individual idea generation phase was extended to 10 min in the experiment.” — Adjusted duration of the idea generation phase.
- p. 5 ✓ “Each coder rated each dimension on a five-point scale ranging from 1 ( poor ) to 5 ( excellent ).” — Scale used to rate idea quality dimensions.
- p. 5 ✓ “During the first period, four trained coders jointly coded approximately 16% of the ideas to establish interrater reliability.” — Percentage of ideas coded to establish initial interrater reliability.
- p. 5 ✓ “The interclass correlation coefficient (ICCs) were .76 for originality, .70 for feasibility, and .71 for fun, all exceeding the commonly accepted .70 threshold, indicating strong reliability across the three quality dimensions.” — Initial ICC values for originality, feasibility, and fun.
- p. 5 ✓ “To re-establish reliability, the new coder and the continuing coder independently coded approximately 20% of the ideas, yielding acceptable intercoder reliability with ICCs = .84, .78, and .75 respectively for originality, feasibility, and fun.” — Second round ICC values after a coder was replaced.
- p. 5 ✓ “After the coding scheme was finalized, trained coders jointly coded ideas from 15 participants to establish consistency, so any discrepancies were discussed and resolved through consensus.” — Number of participants' ideas coded jointly to establish coding consistency.
- p. 5 ✓ “All items were rated on a 7-point Likert scale (from 1 = strongly disagree to 7 = strongly agree ).” — Scale used to measure impression management items.
- p. 5 ✓ “Although eleven items were included in the full questionnaire, six of them focused specifically on behaviors occurring during or after the interaction with the partner.” — Number of items focusing on specific behaviors in the questionnaire.
- p. 5 ✓ “Because the present study aimed to assess impression management during the individual idea generation phase, five items most appropriate for capturing pre-interaction impression management were used for this study.” — Number of impression management items used in the study.
- p. 5 ✓ “Responses on these five items were averaged to present participants' impression management score during the individual idea generation phase (Cronbach's alpha = .75).” — Reliability of the impression management measure.
- p. 6 ✓ “The main effect of ideation condition on participants ’ impression management was not significant, F (1, 208) = .413, η2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η2 = .003, p = .417.” — Main and interaction effect test for ideation condition on impression management.
- p. 6 ✓ “In contrast, there was a significant main effect of anticipated teammate, F (1, 208) = 93.85, η2 = .311, p < .001, such that participants who anticipated collaborating with a human partner reported higher levels of impression management concerns than those anticipating an AI partner.” — Main effect of anticipated teammate on impression management concerns.
- p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” — Main effect of ideation condition on idea quantity.
- p. 6 ✓ “However, the main effect of anticipated teammate was not significant F (1, 208) = .010, η2 = .000, p = .919, nor was the interaction between the two factors, F (1, 208) = 1.53, η2 = .007, p = .217.” — Non-significant effects for expected teammate on idea quantity.
- p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η2 = .075, p < .001, indicating that participants who received AI assistance generated more original ideas than those who worked independently.” — Main effect of ideation condition on originality of ideas.
- p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 7.47, η2 = .035, p = .007 was significant.” — Main effect of anticipated teammate on idea originality.
- p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F (1, 208) = 7.61, η2 = .035, p = .006.” — Interaction effect of ideation condition and anticipated teammate on originality.
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation (M = 2.99, SD = .47), F (1, 135) = 29.94, η2 = .182; p < .001, 95% CI [.32, .68].” — Simple effects comparison for originality when expecting a human teammate.
- p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently (M = 2.99, SD = .48), F (1, 73) = .87, η2 = .012; p = .36.” — Simple effects comparison for originality when expecting an AI teammate.
- p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η2 = .013, p = .101.” — Main effect of ideation condition on idea feasibility.
- p. 6 ✓ “The main effect of anticipated teammate F (1, 208) = 1.67, η2 = .008, p = .197 was also not significant, which also fail to provide support for the feasibility component of the quality prediction in Hypothesis 2 .” — Main effect test of expected teammate on feasibility.
- p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F (1, 208) = 10.80, η2 = .049, p = .001.” — Interaction effect of condition and expected teammate on feasibility.
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently (M = 3.37, SD = .59), F (1, 135) = 1.85, η2 = .014; p = .176.” — Simple effects comparison for feasibility when anticipating a human partner.
- p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation (M = 3.54, SD = .49), F (1, 73) = 9.94, η2 = .120; p = .002, 95% CI [   .72,   .16].” — Simple effects comparison for feasibility when anticipating an AI partner.
- p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η2 = .020, p = .041, indicating that participants who received AI assistance generated ideas that are more fun than those worked independently.” — Main effect of ideation condition on the fun dimension.
- p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 20.07, η2 = .088, p < .001 was significant, suggesting those who anticipating a human partner produced ideas that are more interesting and enjoyable compared to those anticipating an AI teammate.” — Main effect of anticipated teammate on fun of ideas.
- p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F (1, 208) = 9.58, η2 = .044, p = .002.” — Interaction effect on the enjoyableness of ideas.
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation (M = 3.23, SD = .58), F (1, 135) = 17.25, η2 = .113; p < .001, 95% CI [.24, .67].” — Simple effects comparison for fun expecting a human teammate.
- p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently (M = 3.10, SD = .52), F (1, 73) = .50, η2 = .007; p = .48.” — Simple effects comparison for fun expecting an AI teammate.
- p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η2 = .024, p = .026, indicating that participants who generated ideas independently produced greater variability in idea categories compared to those who received AI assistance.” — Main effect test of ideation condition on idea flexibility.
- p. 7 ✓ “However, the main effect of anticipated teammate F (1, 208) = .442, η2 = .002, p = .517, and the interaction between the two factors, F (1, 208) = .65, η2 = .003, p = .421, were not significant.” — Null main and interaction effects on idea flexibility.

## c. The estimates mapped to the estimands

### est_imp_full — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Impression management.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_imp_full_1 | main | Table 1, col Independent Mean, row Impression Management | ANOVA main effect comparison |  | 4.39 | 1.26 |  | 4.3 | 1.37 |  |  |  |  |  |  |  | 0.521 |  | F (1, 208) = .413 |  | p. 9 ✓ “\| Impression Management \| 4.39 \| 1.26 \| 4.30 \| 1.37 \| 4.75*** \| 1.09 \| 3.61*** \| 1.29 \|” | p. 6 ✓ “The main effect of ideation condition on participants ’ impression management was not significant, F (1, 208) = .413, η2 = .002, p = .521...” |

*Why est_imp_full_1 is the main estimate:* Main result for the full sample.

### est_imp_int — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Impression management, for Anticipated human teammate vs Anticipated AI teammate.

*No estimate mapped.*

### est_qty_full — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Quantity of ideas.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qty_full_1 | main | Table 1, col Independent Mean, row Quantity | ANOVA main effect comparison |  | 13.24 | 5.8 |  | 11.69 | 7.0 |  |  |  |  |  |  |  | 0.043 |  | F (1, 208) = 4.14 |  | p. 9 ✓ “\| Quantity \| 13.24* \| 5.8 \| 11.69* \| 7.00 \| 12.50 \| 6.80 \| 12.39 \| 6.46 \|” | p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” |

*Why est_qty_full_1 is the main estimate:* Main result for the full sample.

### est_qty_int — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Quantity of ideas, for Anticipated human teammate vs Anticipated AI teammate.

*No estimate mapped.*

### est_orig_full — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Originality of ideas.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_orig_full_1 | main | Table 1, col Independent Mean, row Quality – Originality | ANOVA main effect comparison |  | 2.99 | 0.47 |  | 3.34 | 0.56 |  |  |  |  |  |  |  |  | < .001 | F (1, 208) = 16.78 |  | p. 9 ✓ “\| Quality – Originality \| 2.99*** \| .47 \| 3.34*** \| .56 \| 3.24** \| .59 \| 3.04** \| .45 \|” | p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η2 = .075, p < .001, indicating that participants who received AI assistance generated more original ideas than those who worked independently.” |

*Why est_orig_full_1 is the main estimate:* Main result for the full sample.

### est_orig_human — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_orig_human_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 2.99 | 0.47 |  | 3.49 | 0.59 |  |  |  |  |  |  | [0.32, 0.68] |  | < .001 | F (1, 135) = 29.94 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation (M = 2.99, SD = .47), F (1, 135) = 29.94, η2 = .182; p < .001, 95% CI [.32, .68].” |  |

*Why est_orig_human_1 is the main estimate:* Main simple effect analysis for human teammate subgroup.

### est_orig_ai — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_orig_ai_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 2.99 | 0.48 |  | 3.09 | 0.43 |  |  |  |  |  |  |  | 0.36 |  | F (1, 73) = .87 |  | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently (M = 2.99, SD = .48), F (1, 73) = .87, η2 = .012; p = .36.” |  |

*Why est_orig_ai_1 is the main estimate:* Main simple effect analysis for AI teammate subgroup.

### est_orig_int — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated human teammate vs Anticipated AI teammate.

*No estimate mapped.*

### est_feas_full — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Feasibility of ideas.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_feas_full_1 | main | Table 1, col Independent Mean, row Quality – Feasibility | ANOVA main effect comparison |  | 3.43 | 0.56 |  | 3.37 | 0.7 |  |  |  |  |  |  |  | 0.101 |  | F (1, 208) = 2.71 |  | p. 9 ✓ “\| Quality – Feasibility \| 3.43 \| .56 \| 3.37 \| .70 \| 3.44 \| .63 \| 3.32 \| .64 \|” | p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η2 = .013, p = .101.” |

*Why est_feas_full_1 is the main estimate:* Main result for the full sample.

### est_feas_human — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_feas_human_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 3.37 | 0.59 |  | 3.51 | 0.66 |  |  |  |  |  |  |  | 0.176 |  | F (1, 135) = 1.85 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently (M = 3.37, SD = .59), F (1, 135) = 1.85, η2 = .014; p = .176.” |  |

*Why est_feas_human_1 is the main estimate:* Main simple effect analysis for human teammate subgroup.

### est_feas_ai — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_feas_ai_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 3.54 | 0.49 |  | 3.1 | 0.7 |  |  |  |  |  |  |  | 0.002 |  | F (1, 73) = 9.94 |  | p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation (M = 3.54, SD = .49), F (1, 73) = 9.94, η2 = .120; p = .002, 95% CI [   .72,   .16].” |  |

*Why est_feas_ai_1 is the main estimate:* Main simple effect analysis for AI teammate subgroup.

### est_feas_int — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated human teammate vs Anticipated AI teammate.

*No estimate mapped.*

### est_fun_full — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Fun of ideas.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fun_full_1 | main | Table 1, col Independent Mean, row Quality – Fun | ANOVA main effect comparison |  | 3.18 | 0.56 |  | 3.44 | 0.73 |  |  |  |  |  |  |  | 0.041 |  | F (1, 208) = 4.23 |  | p. 9 ✓ “\| Quality – Fun \| 3.18* \| .56 \| 3.44* \| .73 \| 3.45*** \| .67 \| 3.06*** \| .56 \|” | p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η2 = .020, p = .041, indicating that participants who received AI assistance generated ideas that are more fun than those worked independently.” |

*Why est_fun_full_1 is the main estimate:* Main result for the full sample.

### est_fun_human — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fun_human_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 3.23 | 0.58 |  | 3.68 | 0.69 |  |  |  |  |  |  | [0.24, 0.67] |  | < .001 | F (1, 135) = 17.25 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation (M = 3.23, SD = .58), F (1, 135) = 17.25, η2 = .113; p < .001, 95% CI [.24, .67].” |  |

*Why est_fun_human_1 is the main estimate:* Main simple effect analysis for human teammate subgroup.

### est_fun_ai — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_fun_ai_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 3.1 | 0.52 |  | 3.01 | 0.59 |  |  |  |  |  |  |  | 0.48 |  | F (1, 73) = .50 |  | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently (M = 3.10, SD = .52), F (1, 73) = .50, η2 = .007; p = .48.” |  |

*Why est_fun_ai_1 is the main estimate:* Main simple effect analysis for AI teammate subgroup.

### est_fun_int — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated human teammate vs Anticipated AI teammate.

*No estimate mapped.*

### est_flex_full — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Flexibility of ideas.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_flex_full_1 | main | Table 1, col Independent Mean, row Flexibility | ANOVA main effect comparison |  | 6.66 | 1.95 |  | 6.06 | 2.22 |  |  |  |  |  |  |  | 0.026 |  | F (1, 208) = 5.05 |  | p. 9 ✓ “\| Flexibility \| 6.66* \| 1.95 \| 6.06* \| 2.22 \| 6.29 \| 2.17 \| 6.48 \| 2.00 \|” | p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η2 = .024, p = .026, indicating that participants who generated ideas independently produced greater variability in idea categories compared to those who received AI assistance.” |

*Why est_flex_full_1 is the main estimate:* Main result for the full sample.

### est_flex_int — In Brainstorming Task, AI-assisted ideation versus Independent ideation on Flexibility of ideas, for Anticipated human teammate vs Anticipated AI teammate.

*No estimate mapped.*

### Estimands without a number

- est_imp_int: The paper reports an F-statistic for the interaction effect in the text but does not report the point estimate or effect size for the interaction contrast itself.
- est_qty_int: The paper reports an F-statistic for the interaction effect in the text but does not report the point estimate or effect size for the interaction contrast itself.
- est_orig_int: The paper reports an F-statistic for the interaction effect in the text but does not report the point estimate or effect size for the interaction contrast itself.
- est_feas_int: The paper reports an F-statistic for the interaction effect in the text but does not report the point estimate or effect size for the interaction contrast itself.
- est_fun_int: The paper reports an F-statistic for the interaction effect in the text but does not report the point estimate or effect size for the interaction contrast itself.
- est_flex_int: The paper reports an F-statistic for the interaction effect in the text but does not report the point estimate or effect size for the interaction contrast itself.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Columns 'Human Mean', 'Human SD', 'AI Mean', 'AI SD': The main effect of the anticipated teammate manipulation (Human vs AI teammate) across outcomes.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 212 (p. 4 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| preregistration_id | "https://osf.io/h6ztr/" (p. 9 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "other" [proposed: creativity] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Brainstorming task" |
| task_label | "thinking_creatively" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Independent ideation" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "brainstormed alone" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-assisted ideation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "used Microsoft Co-pilot to support idea generation" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Co-pilot" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 24 result row(s) (12 reference-arm rows, 24 marked main). Quotes found: 78/78.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Impression management | Full sample |  | reference | ✓ |  | 4.39 | 1.26 |  |  |  | Table 1, col Independent Mean, row Impression Management |
| T1 | T1 | C | Impression management | Full sample |  | main | ✓ |  | 4.3 | 1.37 |  |  | 0.521 | Table 1, col Independent Mean, row Impression Management |
| T1 | C |  | Quantity of ideas | Full sample |  | reference | ✓ |  | 13.24 | 5.8 |  |  |  | Table 1, col Independent Mean, row Quantity |
| T1 | T1 | C | Quantity of ideas | Full sample |  | main | ✓ |  | 11.69 | 7.0 |  |  | 0.043 | Table 1, col Independent Mean, row Quantity |
| T1 | C |  | Originality of ideas | Full sample |  | reference | ✓ |  | 2.99 | 0.47 |  |  |  | Table 1, col Independent Mean, row Quality – Originality |
| T1 | T1 | C | Originality of ideas | Full sample |  | main | ✓ |  | 3.34 | 0.56 |  |  | < .001 | Table 1, col Independent Mean, row Quality – Originality |
| T1 | C |  | Feasibility of ideas | Full sample |  | reference | ✓ |  | 3.43 | 0.56 |  |  |  | Table 1, col Independent Mean, row Quality – Feasibility |
| T1 | T1 | C | Feasibility of ideas | Full sample |  | main | ✓ |  | 3.37 | 0.7 |  |  | 0.101 | Table 1, col Independent Mean, row Quality – Feasibility |
| T1 | C |  | Fun of ideas | Full sample |  | reference | ✓ |  | 3.18 | 0.56 |  |  |  | Table 1, col Independent Mean, row Quality – Fun |
| T1 | T1 | C | Fun of ideas | Full sample |  | main | ✓ |  | 3.44 | 0.73 |  |  | 0.041 | Table 1, col Independent Mean, row Quality – Fun |
| T1 | C |  | Flexibility of ideas | Full sample |  | reference | ✓ |  | 6.66 | 1.95 |  |  |  | Table 1, col Independent Mean, row Flexibility |
| T1 | T1 | C | Flexibility of ideas | Full sample |  | main | ✓ |  | 6.06 | 2.22 |  |  | 0.026 | Table 1, col Independent Mean, row Flexibility |
| T1 | C |  | Originality of ideas | Anticipated human teammate |  | reference | ✓ |  | 2.99 | 0.47 |  |  |  | text |
| T1 | T1 | C | Originality of ideas | Anticipated human teammate |  | main | ✓ |  | 3.49 | 0.59 |  |  | < .001 | text |
| T1 | C |  | Originality of ideas | Anticipated AI teammate |  | reference | ✓ |  | 2.99 | 0.48 |  |  |  | text |
| T1 | T1 | C | Originality of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.09 | 0.43 |  |  | 0.36 | text |
| T1 | C |  | Feasibility of ideas | Anticipated human teammate |  | reference | ✓ |  | 3.37 | 0.59 |  |  |  | text |
| T1 | T1 | C | Feasibility of ideas | Anticipated human teammate |  | main | ✓ |  | 3.51 | 0.66 |  |  | 0.176 | text |
| T1 | C |  | Feasibility of ideas | Anticipated AI teammate |  | reference | ✓ |  | 3.54 | 0.49 |  |  |  | text |
| T1 | T1 | C | Feasibility of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.1 | 0.7 |  |  | 0.002 | text |
| T1 | C |  | Fun of ideas | Anticipated human teammate |  | reference | ✓ |  | 3.23 | 0.58 |  |  |  | text |
| T1 | T1 | C | Fun of ideas | Anticipated human teammate |  | main | ✓ |  | 3.68 | 0.69 |  |  | < .001 | text |
| T1 | C |  | Fun of ideas | Anticipated AI teammate |  | reference | ✓ |  | 3.1 | 0.52 |  |  |  | text |
| T1 | T1 | C | Fun of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.01 | 0.59 |  |  | 0.48 | text |

### Checks: 0 failing, 12 warnings

- **warn** `estimates[est_imp_full_1]` number_not_in_source_row: p_value = 0.521 is not in the cited row “Impression Management” nor its SE row
- **warn** `estimates[est_qty_full_1]` number_not_in_source_row: p_value = 0.043 is not in the cited row “Quantity” nor its SE row
- **warn** `estimates[est_feas_full_1]` number_not_in_source_row: p_value = 0.101 is not in the cited row “Quality – Feasibility” nor its SE row
- **warn** `estimates[est_fun_full_1]` number_not_in_source_row: p_value = 0.041 is not in the cited row “Quality – Fun” nor its SE row
- **warn** `estimates[est_flex_full_1]` number_not_in_source_row: p_value = 0.026 is not in the cited row “Flexibility” nor its SE row
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Independent SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[3]` exhibit_column_unreferenced: column “AI-Assisted Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “AI-Assisted SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[5]` exhibit_column_unreferenced: column “Human Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[6]` exhibit_column_unreferenced: column “Human SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[7]` exhibit_column_unreferenced: column “AI Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[8]` exhibit_column_unreferenced: column “AI SD” of Table 1 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 6 of 6
- estimands: 18 in both runs, 0 only here, 0 only in r2
- estimates: 12 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 31 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
