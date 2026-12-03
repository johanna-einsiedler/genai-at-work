# Split extraction, a trial — Building a better lawyer: Experimental evidence that artificial intelligence can increase legal work efficiency (nde28513d112)

Four passes run 2026-12-03 06:33 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 49,805 input and 23,963 output tokens, about $0.39. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Reading Document 1 (Employment Discrimination) | reading the first legal complaint document about employment discrimination and answering objective and subjective questions | law students | p. 33 ✓ “The three legal complaint documents covered (in order presented) topics of employment discrimination on the basis of race” |
| T2 | Reading Document 2 (Fraud in LLC) | reading the second legal complaint document about fraud in an LLC and answering objective and subjective questions | law students | p. 33 ✓ “fraud by one partner in a limited liability company (LLC) perpetrated against the other partners” |
| T3 | Reading Document 3 (FCRA) | reading the third legal complaint document about the Fair Credit Reporting Act and answering objective and subjective questions | law students | p. 33 ✓ “recovery of attorney’s fees for a previously litigated violation of the Fair Credit Reporting Act (FCRA).” |
| T4 | Reading Three Legal Complaints | pooled over T1, T2, T3: reading three consecutive legal complaint documents and answering questions | law students | p. 13 ✓ “three consecutive self-contained tasks of reading a legal complaint and answering some questions” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T4 | yes | no_ai_concurrent | No AI | No AI assistance provided during the task | law students | 206 | p. 2 ✓ “We conduct an experiment studying the effect of AI assistance in the hands of law students (N = 206).” | p. 14 ✓ “four experimental treatments: No AI, Full AI, Summary Only, and Highlighting Only.” |
| T1 | T4 |  |  | Highlighting Only | AI-generated text highlighting based on word importance | law students |  |  | p. 2 ✓ “AI-generated text highlighting within a legal complaint document” |
| T2 | T4 |  |  | Summary Only | An AI-generated one-sentence summary of the complaint | law students |  |  | p. 2 ✓ “an AI-generated one-sentence summary of the document.” |
| T3 | T4 |  |  | Full AI | Both the AI-generated highlighting and the AI-generated one-sentence summary | law students |  |  | p. 13 ✓ “includes both AI-generated highlighting (shading of text in left window) and AI-generated summary” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| time | Task completion time | seconds | down | performance | duration | productivity_time | worker | recorded timestamps of when participants began and ended each task | p. 16 ✓ “We recorded the time that participants began and ended each individual document’s task” |
| accuracy | Accuracy on textual questions | percent | up | performance | pass_rate | productivity_quality | worker | performance on multiple-choice questions with objective correct answers | p. 16 ✓ “We developed textual questions with clear correct or incorrect answers to gauge participants’ effectiveness” |
| quality_rating | Numerical quality rating | 1-5 scale | neutral | subjective |  | other | worker | a subjective Likert scale assessing if the plaintiff should prevail on the merits | p. 23 ✓ “The last two questions on each task consisted of a Likert scale rating of the quality of the legal complaint” |
| char_count | Character count | count | neutral | behaviour |  | other | worker | counting the number of characters in the participant's freeform text explanation | p. 23 ✓ “Character count represents the number of alpha-numeric characters in a response.” |
| complexity | Complexity score | grade level | up | performance | rating | productivity_quality | output | automatic calculation of the Flesch-Kincaid grade level of the written response | p. 19 ✓ “To calculate sentence complexity, we computed the Flesch–Kincaid grade level score” |
| extractiveness | Extractiveness score | score | down | performance | other | other | output | calculation of the ROUGE-1 score comparing the freeform response to the original document | p. 19 ✓ “To calculate extractiveness of the text sample, we computed the ROUGE-1 score of the freeform text” |
| scroll | Scrolling until end of document | binary | up | behaviour |  | other | worker | binary tracking of whether the participant's scrolling reached the end of the text | p. 24 ✓ “We measure whether participants read to the end of a document before giving an assessment” |
| subjective_perf | Self-reported performance | 1-5 scale | up | subjective |  | secondary_outcome | worker | self-reported rating in the exit survey | p. 26 ✓ “Participants were asked to rate, on a 5-point Likert scale, how strongly they agreed that “I performed well on the tasks in this experiment.”” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T4 | T1 vs C | time | full sample |  | ai_vs_no_ai |  | Table 2, Figure 3, Figure A1 | In TP, T_High versus C on time, for full sample. | p. 20 ✓ “This difference between Highlighting Only and No AI was significant” |
| est_2 | T4 | T2 vs C | time | full sample |  | ai_vs_no_ai |  | Table 2, Figure 3, Figure A1 | In TP, T_Sum versus C on time, for full sample. | p. 20 ✓ “The difference between the time to completion in the No AI and Summary Only treatments was not statistically significant” |
| est_3 | T4 | T3 vs C | time | full sample |  | ai_vs_no_ai |  | Table 2, Figure 3, Figure A1 | In TP, T_Full versus C on time, for full sample. | p. 20 ✓ “All pairwise comparisons are reported in Table 2.” |
| est_4 | T4 | T1 vs T2 | time | full sample |  | ai_vs_ai |  | Table 2 | In TP, T_High versus T_Sum on time, for full sample. | p. 20 ✓ “All pairwise comparisons are reported in Table 2.” |
| est_5 | T4 | T1 vs T3 | time | full sample |  | ai_vs_ai |  | Table 2 | In TP, T_High versus T_Full on time, for full sample. | p. 20 ✓ “as was the difference between Highlighting Only and Full AI” |
| est_6 | T4 | T2 vs T3 | time | full sample |  | ai_vs_ai |  | Table 2 | In TP, T_Sum versus T_Full on time, for full sample. | p. 20 ✓ “All pairwise comparisons are reported in Table 2.” |
| est_7 | T4 | T1 vs C | accuracy | full sample |  | ai_vs_no_ai |  | Figure 4, Figure A2 | In TP, T_High versus C on accuracy, for full sample. | p. 22 ✓ “The mean accuracy in responding to the textual questions was strikingly similar (and high) across treatment groups” |
| est_8 | T4 | T2 vs C | accuracy | full sample |  | ai_vs_no_ai |  | Figure 4, Figure A2 | In TP, T_Sum versus C on accuracy, for full sample. | p. 22 ✓ “The mean accuracy in responding to the textual questions was strikingly similar (and high) across treatment groups” |
| est_9 | T4 | T3 vs C | accuracy | full sample |  | ai_vs_no_ai |  | Figure 4, Figure A2 | In TP, T_Full versus C on accuracy, for full sample. | p. 22 ✓ “The mean accuracy in responding to the textual questions was strikingly similar (and high) across treatment groups” |
| est_10 | T4 | T1 vs T2 | accuracy | full sample |  | ai_vs_ai |  |  | In TP, T_High versus T_Sum on accuracy, for full sample. | p. 22 ✓ “In all pairwise comparisons, the distributions were not statistically different” |
| est_11 | T4 | T1 vs T3 | accuracy | full sample |  | ai_vs_ai |  |  | In TP, T_High versus T_Full on accuracy, for full sample. | p. 22 ✓ “In all pairwise comparisons, the distributions were not statistically different” |
| est_12 | T4 | T2 vs T3 | accuracy | full sample |  | ai_vs_ai |  |  | In TP, T_Sum versus T_Full on accuracy, for full sample. | p. 22 ✓ “In all pairwise comparisons, the distributions were not statistically different” |
| est_13 | T4 | T1 vs C | time | self-reported performance: 1 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_High versus C on time, for self-reported performance: 1. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_14 | T4 | T2 vs C | time | self-reported performance: 1 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_Sum versus C on time, for self-reported performance: 1. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_15 | T4 | T3 vs C | time | self-reported performance: 1 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_Full versus C on time, for self-reported performance: 1. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_16 | T4 | T1 vs C | time | self-reported performance: 2 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_High versus C on time, for self-reported performance: 2. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_17 | T4 | T2 vs C | time | self-reported performance: 2 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_Sum versus C on time, for self-reported performance: 2. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_18 | T4 | T3 vs C | time | self-reported performance: 2 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_Full versus C on time, for self-reported performance: 2. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_19 | T4 | T1 vs C | time | self-reported performance: 3 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_High versus C on time, for self-reported performance: 3. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_20 | T4 | T2 vs C | time | self-reported performance: 3 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_Sum versus C on time, for self-reported performance: 3. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_21 | T4 | T3 vs C | time | self-reported performance: 3 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_Full versus C on time, for self-reported performance: 3. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_22 | T4 | T1 vs C | time | self-reported performance: 4 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_High versus C on time, for self-reported performance: 4. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_23 | T4 | T2 vs C | time | self-reported performance: 4 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_Sum versus C on time, for self-reported performance: 4. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_24 | T4 | T3 vs C | time | self-reported performance: 4 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_Full versus C on time, for self-reported performance: 4. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_25 | T4 | T1 vs C | time | self-reported performance: 5 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_High versus C on time, for self-reported performance: 5. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_26 | T4 | T2 vs C | time | self-reported performance: 5 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_Sum versus C on time, for self-reported performance: 5. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_27 | T4 | T3 vs C | time | self-reported performance: 5 |  | ai_vs_no_ai |  | Figure A4 | In TP, T_Full versus C on time, for self-reported performance: 5. | p. 37 ✓ “Mean task completion time for each experimental treatment for each value of self-reported performance” |
| est_28 | T4 | T1 vs C | accuracy | self-reported performance: 1 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_High versus C on accuracy, for self-reported performance: 1. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_29 | T4 | T2 vs C | accuracy | self-reported performance: 1 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_Sum versus C on accuracy, for self-reported performance: 1. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_30 | T4 | T3 vs C | accuracy | self-reported performance: 1 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_Full versus C on accuracy, for self-reported performance: 1. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_31 | T4 | T1 vs C | accuracy | self-reported performance: 2 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_High versus C on accuracy, for self-reported performance: 2. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_32 | T4 | T2 vs C | accuracy | self-reported performance: 2 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_Sum versus C on accuracy, for self-reported performance: 2. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_33 | T4 | T3 vs C | accuracy | self-reported performance: 2 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_Full versus C on accuracy, for self-reported performance: 2. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_34 | T4 | T1 vs C | accuracy | self-reported performance: 3 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_High versus C on accuracy, for self-reported performance: 3. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_35 | T4 | T2 vs C | accuracy | self-reported performance: 3 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_Sum versus C on accuracy, for self-reported performance: 3. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_36 | T4 | T3 vs C | accuracy | self-reported performance: 3 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_Full versus C on accuracy, for self-reported performance: 3. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_37 | T4 | T1 vs C | accuracy | self-reported performance: 4 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_High versus C on accuracy, for self-reported performance: 4. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_38 | T4 | T2 vs C | accuracy | self-reported performance: 4 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_Sum versus C on accuracy, for self-reported performance: 4. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_39 | T4 | T3 vs C | accuracy | self-reported performance: 4 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_Full versus C on accuracy, for self-reported performance: 4. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_40 | T4 | T1 vs C | accuracy | self-reported performance: 5 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_High versus C on accuracy, for self-reported performance: 5. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_41 | T4 | T2 vs C | accuracy | self-reported performance: 5 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_Sum versus C on accuracy, for self-reported performance: 5. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_42 | T4 | T3 vs C | accuracy | self-reported performance: 5 |  | ai_vs_no_ai |  | Figure A3 | In TP, T_Full versus C on accuracy, for self-reported performance: 5. | p. 37 ✓ “Mean accuracy for each experimental treatment for each value of self-reported performance” |
| est_43 | T4 | T1 vs C | quality_rating | full sample |  | ai_vs_no_ai |  | Table 3, Table A1 | In TP, T_High versus C on quality_rating, for full sample. | p. 24 ✓ “The regression analyses for professional judgment and responsibility ratings uniformly show no effect of the experimental manipulations.” |
| est_44 | T4 | T2 vs C | quality_rating | full sample |  | ai_vs_no_ai |  | Table 3, Table A1 | In TP, T_Sum versus C on quality_rating, for full sample. | p. 24 ✓ “The regression analyses for professional judgment and responsibility ratings uniformly show no effect of the experimental manipulations.” |
| est_45 | T4 | T3 vs C | quality_rating | full sample |  | ai_vs_no_ai |  | Table 3, Table A1 | In TP, T_Full versus C on quality_rating, for full sample. | p. 24 ✓ “The regression analyses for professional judgment and responsibility ratings uniformly show no effect of the experimental manipulations.” |
| est_46 | T4 | T1 vs C | char_count | full sample |  | ai_vs_no_ai |  | Table 3 | In TP, T_High versus C on char_count, for full sample. | p. 23 ✓ “Key to our results we find that participants invested the same amount of effort across treatments, as measured by the character count proxy.” |
| est_47 | T4 | T2 vs C | char_count | full sample |  | ai_vs_no_ai |  | Table 3 | In TP, T_Sum versus C on char_count, for full sample. | p. 23 ✓ “Key to our results we find that participants invested the same amount of effort across treatments, as measured by the character count proxy.” |
| est_48 | T4 | T3 vs C | char_count | full sample |  | ai_vs_no_ai |  | Table 3 | In TP, T_Full versus C on char_count, for full sample. | p. 23 ✓ “Key to our results we find that participants invested the same amount of effort across treatments, as measured by the character count proxy.” |
| est_49 | T4 | T1 vs C | complexity | full sample |  | ai_vs_no_ai |  | Table 3 | In TP, T_High versus C on complexity, for full sample. | p. 23 ✓ “Similar results obtain with respect to the sentence complexity ratings and extractiveness ratings.” |
| est_50 | T4 | T2 vs C | complexity | full sample |  | ai_vs_no_ai |  | Table 3 | In TP, T_Sum versus C on complexity, for full sample. | p. 23 ✓ “Similar results obtain with respect to the sentence complexity ratings and extractiveness ratings.” |
| est_51 | T4 | T3 vs C | complexity | full sample |  | ai_vs_no_ai |  | Table 3 | In TP, T_Full versus C on complexity, for full sample. | p. 23 ✓ “Similar results obtain with respect to the sentence complexity ratings and extractiveness ratings.” |
| est_52 | T4 | T1 vs C | extractiveness | full sample |  | ai_vs_no_ai |  | Table 3 | In TP, T_High versus C on extractiveness, for full sample. | p. 23 ✓ “Similar results obtain with respect to the sentence complexity ratings and extractiveness ratings.” |
| est_53 | T4 | T2 vs C | extractiveness | full sample |  | ai_vs_no_ai |  | Table 3 | In TP, T_Sum versus C on extractiveness, for full sample. | p. 23 ✓ “Similar results obtain with respect to the sentence complexity ratings and extractiveness ratings.” |
| est_54 | T4 | T3 vs C | extractiveness | full sample |  | ai_vs_no_ai |  | Table 3 | In TP, T_Full versus C on extractiveness, for full sample. | p. 23 ✓ “Similar results obtain with respect to the sentence complexity ratings and extractiveness ratings.” |
| est_55 | T4 | T1 vs C | scroll | full sample |  | ai_vs_no_ai |  | Table 4 | In TP, T_High versus C on scroll, for full sample. | p. 24 ✓ “Applying logistic regression analysis, we find no treatment effects on this measure of procedural quality as shown in Table 4.” |
| est_56 | T4 | T2 vs C | scroll | full sample |  | ai_vs_no_ai |  | Table 4 | In TP, T_Sum versus C on scroll, for full sample. | p. 24 ✓ “Applying logistic regression analysis, we find no treatment effects on this measure of procedural quality as shown in Table 4.” |
| est_57 | T4 | T3 vs C | scroll | full sample |  | ai_vs_no_ai |  | Table 4 | In TP, T_Full versus C on scroll, for full sample. | p. 24 ✓ “Applying logistic regression analysis, we find no treatment effects on this measure of procedural quality as shown in Table 4.” |
| est_58 | T4 | T1 vs C | subjective_perf | full sample |  | ai_vs_no_ai |  | Figure A5 | In TP, T_High versus C on subjective_perf, for full sample. | p. 26 ✓ “In the subjective performance assessments, there was no statistically significant difference in the mean rating among the four treatment groups” |
| est_59 | T4 | T2 vs C | subjective_perf | full sample |  | ai_vs_no_ai |  | Figure A5 | In TP, T_Sum versus C on subjective_perf, for full sample. | p. 26 ✓ “In the subjective performance assessments, there was no statistically significant difference in the mean rating among the four treatment groups” |
| est_60 | T4 | T3 vs C | subjective_perf | full sample |  | ai_vs_no_ai |  | Figure A5 | In TP, T_Full versus C on subjective_perf, for full sample. | p. 26 ✓ “In the subjective performance assessments, there was no statistically significant difference in the mean rating among the four treatment groups” |

## b. The exhibits as printed

### Table 1 (p. 18) — The variables of interest are computed from the recorded measures, sometimes with an additional layer of analysis to create the performance measure.

Cells found on the page: 5/5 (table_cells).

| Category | Recorded data | Variable for analysis | Motivation/rationale |
|---|---|---|---|
| Objective performance measures | Textual question responses | Correctness/ accuracy | Mastery of case facts and quick text inspection are key in case-law driven legal systems (Cordon, 2011; Gardner, 2021). |
|  | Task completion time | Task completion time | Reducing legal work time can lower costs and increase access to justice (Jain, 2022; Moran, 2021). |
| Exercise of professional judgment | Numerical quality rating | Numerical quality rating | Indicates whether AI assistance affects judgment quality. A shift in ratings between treatments suggests AI-induced bias, requiring normative assessment (Kahneman et al., 2021). |
|  | Freeform text explanation of quality rating | Character count | Proxy for participant effort. A shift suggests AI-induced behavioral bias. |
|  |  | Automatically assessed grade level | Proxy for effort and professional standard adherence. Higher reading level suggests more precise language (Killian, 2019). |
|  |  | Extractiveness of response | Measures text overlap with complaint document. More overlap indicates less effort in rephrasing, akin to student essays expressing original thoughts. |
| Exercise of professional responsibility | Scrolling position in document | Binary indicator of scrolling until end of document | Checks whether participants scrolled through the document to provide an informed opinion on the complaint ’s quality (American Bar Association, 1983). |

### Table 2 (p. 21) — Post hoc pairwise comparisons of mean time to task completion.

Cells found on the page: 12/12 (table_cells).

|  | Mean (SD) | Highlighting | Summary | Full ML |
|---|---|---|---|---|
| No ML | 1338 (948) | <0.01 * (<0.01*) | 1 (0.8) | 0.4 (0.2) |
| Highlighting | 933 (468) |  | <0.001 ** | <0.10 |
|  |  |  | <0.01* | <0.10 |
| Summary | 1294 (818) |  |  | 0.3 (0.3) |
| Full ML | 1136 (580) |  |  |  |

*Notes:* Note: The Highlighting Only treatment reduces task completion time significantly relative to all other treatments. Primary indicators report significance levels for Wilcoxon rank sum tests. Indicators in parentheses report significance levels for t-tests. 0 p < 0.1; *p < 0.01; ** p < 0.001.

### Table 3 (p. 24) — The regression analyses for professional judgment and responsibility ratings uniformly show no effect of the experimental manipulations.

Cells found on the page: 23/27 (table_cells).

|  | Quality rating | Character count | Complexity score | Extractiveness score |
|---|---|---|---|---|
| Document 1 | 4.35*** (0.08) | 161.8*** (11.3) | 10.04*** (0.48) | 0.17*** (0.01) |
| Document 2 | 3.87*** (0.08) | 120.1*** (11.3) | 9.84*** (0.48) | 0.17*** (0.01) |
| Document 3 | 3.87*** (0.08) | 116.9*** (11.3) | 8.96*** (0.48) | 0.15*** (0.01) |
| Highlighting | /C00.07 (0.09) | /C06.1 (12.6) | /C00.38 (0.53) | 0.009 (0.01) |
| Summary | /C00.09 (0.10) | 13.3 (12.9) | /C00.19 (0.55) | 0.002 (0.01) |
| Highlighting * Summary | 0.13 (0.14) | /C020.4 (17.7) | 0.49 (0.75) | /C00.02 (0.02) |

*Notes:* Note: Bolded values had significance corresponding to p < .01 0 p < 0.05; *p < 0.01; ** p < 0.001; *** p < 0.0001.

### Table 4 (p. 25) — Logistic regression analyses for odds likelihood ratio of reading legal complaint document through to completion.

Cells found on the page: 4/9 (not_found).

| Variable | Estimate |
|---|---|
| Document 1 | /C00.37 (0.22) |
| Document 2 | /C01.24*** (0.25) |
| Document 3 | 0.61 ** (0.22) |
| Highlighting | /C00.08 (0.25) |
| Summary | /C00.15 (0.26) |
| Highlighting * Summary | /C00.05 (0.36) |

*Notes:* 0 p < 0.05; *p< 0.01; ** p< 0.001; *** p< 0.0001.

### Table A1 (p. 39) — Logistic ordinal regression for the subjective complaint quality ratings shows significant predictive value only of the document identifier, confirming the results presented in Table 3 with a standard linear regression.

Cells found on the page: 4/7 (not_found).

| Variable | Estimate |
|---|---|
| Document 2 | /C01.42*** (0.20) |
| Document 3 | /C01.39*** (0.20) |
| Highlighting | /C00.13 (0.22) |
| Summary | /C00.22 (0.23) |
| Highlighting * Summary | 0.37 (0.32) |

*Notes:* 0 p < 0.05; *p < 0.01; ** p < 0.001; *** p < 0.0001.

### Figure 1 (p. 13) — A screenshot of the experimental interface presents an example interface that includes both AI-generated highlighting (shading of text in left window) and AI-generated summary (sentence in box in upper right-hand corner of screen).

Screenshot of the experimental interface.

### Figure 2 (p. 14) — The experimental flow included informed consent, a tutorial customized to a participant’s assigned experimental treatment, three consecutive self-contained tasks of reading a legal complaint and answering some questions, and an exit survey.

Experimental flow diagram.

### Figure 3 (p. 21) — The mean time to complete experiment varied significantly by experimental treatment.

Bar chart of mean time to complete experiment by experimental treatment.

### Figure 4 (p. 23) — Mean accuracy across treatment groups was statistically equivalent.

Bar chart of mean accuracy across treatment groups.

### Figure A1 (p. 35) — The distribution of task completion time for the four experimental treatments.

Distribution plots of task completion time.

### Figure A2 (p. 35) — The distribution of accuracy for the four experimental treatments.

Distribution plots of accuracy.

### Figure A3 (p. 37) — Mean accuracy for each experimental treatment for each value of self-reported performance

Line chart of mean accuracy per self-reported performance bin.

### Figure A4 (p. 37) — Mean task completion time for each experimental treatment for each value of self-reported performance

Line chart of mean task completion time per self-reported performance bin.

### Figure A5 (p. 38) — Distribution of self-reported performance ratings for the four experimental treatments.

Distribution plots of self-reported performance ratings.

### Figure A6 (p. 38) — Distribution of responses for No AI treatment.

Histogram of distribution of responses for No AI treatment.

### Figure A7 (p. 39) — Distribution of answers for Highlighting Only treatment.

Histogram of distribution of answers for Highlighting Only treatment.

### Numbers stated in the text

- p. 2 ✓ “We conduct an experiment studying the effect of AI assistance in the hands of law students ( N = 206).” — Sample size of law students.
- p. 2 ✓ “However, we also discovered that AI highlighting makes task completion about 30% faster, supporting the possibility that legal AI can make lawyers drastically more efficient without diminishing work quality.” — Percentage faster task completion due to AI highlighting.
- p. 4 ✓ “These 22 studies covered more than 1.4 million individuals subject to AI-assisted confinement decisions across 30 separate study locations.” — Number of studies, individuals, and locations in a meta-analysis.
- p. 4 ✓ “Viljoen et al. found that 11 of the 22 studies had a risk of bias (with an inter-rater agreement of 0.85).” — Proportion of studies with risk of bias and inter-rater agreement.
- p. 5 ✓ “The risk instrument was implemented with the policy goal of diverting 25% of nonviolent offenders to non-carceral outcomes.” — Target percentage of nonviolent offenders to divert.
- p. 5 ✓ “In January 2013, Travis County changed its policies from not providing risk assessments at all to providing them for 75% of defendants.” — Percentage of defendants provided with risk assessments.
- p. 6 ✓ “The first-ever experimental study of the pretrial PSA took place in Dane County, Wisconsin, for a 30-month period from 2017 to 2019.” — Duration and timeframe of Dane County study.
- p. 8 ✓ “The attention-based highlighting reduced the task completion time from 148 to 83 s per complaint document, a 44% reduction, whereas abstractive highlighting failed to reduce task completion time.” — Reduction in task completion time for attention-based highlighting.
- p. 9 ✓ “We use a larger ( N = 206) study pool than that of Choi and Schwarcz ( N = 48) and that of Choi et al. ( N = 59), and unlike Chien and Kim ( N = 202) we use observed rather than self-reported measures of work quality and productivity.” — Sample size comparison across different studies.
- p. 14 ✓ “Our industry partner provided 100 randomly selected complaints along with the AI model outputs for those complaints and with quality ratings of the summaries as independently assessed by two expert attorneys.” — Number of randomly selected complaints.
- p. 14 ✓ “Fifty-eight out of 100 documents were rated by both attorneys as publication-ready, while 91 out of 100 were rated as such by at least one attorney reviewer.” — Number of documents rated as publication-ready.
- p. 17 ✓ “Data was collected via snowball sampling from January to April 21 of 2022, with a total of 206 participants recruited from nine US law schools, ranging from a law school ranked in the 70s nationally to a law school ranked in the top 5.” — Data collection period, total participant count, and law school demographics.
- p. 19 ✓ “All 206 participants passed the pre-registered inclusion criteria.” — Number of participants passing inclusion criteria.
- p. 19 ✓ “The mean age of participants was 25.2 years, with a standard deviation of 2.8 years.” — Mean and standard deviation of participants' age.
- p. 19 ✓ “Sixty-nine percent of participants identified as women, 26% as men, and 2% as non-binary, with 3% declining to answer.” — Gender identity demographics of participants.
- p. 20 ✓ “Sixty-four percent of participants identified as white, 19% as Asian, 8% as Black, and 12% as Hispanic or Latino.” — Racial demographics of participants.
- p. 20 ✓ “Ninety-three percent of participants were pursuing a J.D. degree, with the rest pursuing a master’s degree.” — Percentage of participants pursuing a J.D. degree.
- p. 20 ✓ “Of the J.D. degree participants, 49% were 1Ls, 26% were 2Ls, and 21% were 3Ls.” — Breakdown of J.D. participants by year of study.
- p. 20 ✓ “The mean times to complete the experiment ranged from under 16 min (941 s) for the Highlighting Only group to over 22 min (1338 s) for the No AI treatment, reflecting a 29.7% reduction in task completion time for the Highlighting Only group.” — Mean task completion times and percentage reduction for Highlighting Only group.
- p. 22 ✓ “The mean accuracy in responding to the textual questions was strikingly similar (and high) across treatment groups, ranging from M = 85.4% (SD = 14.6%) in the Full AI condition to M = 87.7% (SD = 12.5%) in the Summary Only condition.” — Mean accuracy and standard deviation for Full AI and Summary Only groups.
- p. 23 ✓ “Participants were required to write a minimum of 20 characters to advance to the next task, but as Table 3 shows, they wrote more, with a mean count of around 160 characters.” — Character count requirements and actual mean character count for explanations.
- p. 26 ✓ “We introduced a subjective self-assessment to the exit survey that includes data from approximately 1/3 of the total participant pool ( N = 68).” — Sample size for subjective self-assessment.
- p. 27 ✓ “In the subjective performance assessments, there was no statistically significant difference in the mean rating among the four treatment groups, which ranged from M = 3.5 (SD = 1.2) in the case of No AI to a mean of M = 4.1 (SD = 1.0) in the case of Full AI (post hoc, W = 171, p = 0.2).” — Mean rating of subjective performance assessments across treatment groups.
- p. 27 ✓ “Subjective performance was predictive of accuracy (post hoc, β = 0.68, SD = 0.30, p < 0.05), while the experimental treatments again showed a null effect.” — Regression results for subjective performance predicting accuracy.
- p. 33 ✓ “As reported by Norkute et al. ( 2021), in a blinded study conducted by expert attorney labeling, 75% of the one-sentence summaries generated by the model were judged acceptable for publication, as compared to 88% of those created by humans.” — Percentage of AI-generated vs human-generated summaries judged acceptable for publication.
- p. 34 ✓ “Winnowing the cases based on the publication-ready rating left 58 complaints for review.” — Number of complaints left after winnowing based on publication-ready rating.
- p. 34 ✓ “Next, without knowledge of the content of the AI summaries or highlighting, one of us manually reviewed 22 cases.” — Number of cases manually reviewed.
- p. 34 ✓ “Of the 22 cases that were manually reviewed, 3 cases were discarded because their length ran longer than the model ’s maximum input length.” — Number of manually reviewed cases discarded due to length.
- p. 34 ✓ “Of these 22 cases reviewed by an author, 8 documents were selected and assigned to several legal student research assistants for review and question generation as representing a range of difficulties and topic areas.” — Number of documents selected and assigned to research assistants.

## c. The estimates mapped to the estimands

### est_1 — In TP, T_High versus C on time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_table2 | main | Table 2, col Highlighting, row No ML | Wilcoxon rank sum test |  | 1338 | 948 |  | 933 | 468 |  |  |  |  |  |  |  |  | <0.01 * |  |  | p. 21 ✓ “No ML \| 1338 (948) \| <0.01 * (<0.01*) \| 1 (0.8) \| 0.4 (0.2) \|” |  |
| est_1_text | supporting | text | Relative change in mean task completion time |  | 1338 |  |  | 941 |  |  | 29.7% | 29.7 | percent_change | percent |  |  |  |  |  |  | p. 20 ✓ “The mean times to complete the experiment ranged from under 16 min (941 s) for the Highlighting Only group to over 22 min (1338 s) for the No AI treatment, reflecting a 29.7% reduction in task completion time for the Highlighting Only group.” |  |

*Why est_1_table2 is the main estimate:* the results section presents this as the main table for pairwise comparisons

### est_2 — In TP, T_Sum versus C on time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_table2 | main | Table 2, col Summary, row No ML | Wilcoxon rank sum test |  | 1338 | 948 |  | 1294 | 818 |  |  |  |  |  |  |  |  | 1 |  |  | p. 21 ✓ “No ML \| 1338 (948) \| <0.01 * (<0.01*) \| 1 (0.8) \| 0.4 (0.2) \|” |  |

*Why est_2_table2 is the main estimate:* the results section presents this as the main table for pairwise comparisons

### est_3 — In TP, T_Full versus C on time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_table2 | main | Table 2, col Full ML, row No ML | Wilcoxon rank sum test |  | 1338 | 948 |  | 1136 | 580 |  |  |  |  |  |  |  |  | 0.4 |  |  | p. 21 ✓ “No ML \| 1338 (948) \| <0.01 * (<0.01*) \| 1 (0.8) \| 0.4 (0.2) \|” |  |

*Why est_3_table2 is the main estimate:* the results section presents this as the main table for pairwise comparisons

### est_4 — In TP, T_High versus T_Sum on time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_table2 | main | Table 2, col Summary, row Highlighting | Wilcoxon rank sum test |  | 1294 | 818 |  | 933 | 468 |  |  |  |  |  |  |  |  | <0.001 ** |  |  | p. 21 ✓ “Highlighting \| 933 (468) \|  \| <0.001 ** \| <0.10 \|” |  |

*Why est_4_table2 is the main estimate:* the results section presents this as the main table for pairwise comparisons

### est_5 — In TP, T_High versus T_Full on time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_table2 | main | Table 2, col Full ML, row Highlighting | Wilcoxon rank sum test |  | 1136 | 580 |  | 933 | 468 |  |  |  |  |  |  |  |  | <0.10 |  |  | p. 21 ✓ “Highlighting \| 933 (468) \|  \| <0.001 ** \| <0.10 \|” |  |

*Why est_5_table2 is the main estimate:* the results section presents this as the main table for pairwise comparisons

### est_6 — In TP, T_Sum versus T_Full on time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_table2 | main | Table 2, col Full ML, row Summary | Wilcoxon rank sum test |  | 1136 | 580 |  | 1294 | 818 |  |  |  |  |  |  |  |  | 0.3 |  |  | p. 21 ✓ “Summary \| 1294 (818) \|  \|  \| 0.3 (0.3) \|” |  |

*Why est_6_table2 is the main estimate:* the results section presents this as the main table for pairwise comparisons

### est_7 — In TP, T_High versus C on accuracy, for full sample.

*No estimate mapped.*

### est_8 — In TP, T_Sum versus C on accuracy, for full sample.

*No estimate mapped.*

### est_9 — In TP, T_Full versus C on accuracy, for full sample.

*No estimate mapped.*

### est_10 — In TP, T_High versus T_Sum on accuracy, for full sample.

*No estimate mapped.*

### est_11 — In TP, T_High versus T_Full on accuracy, for full sample.

*No estimate mapped.*

### est_12 — In TP, T_Sum versus T_Full on accuracy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_text | main | text | Wilcoxon rank sum test |  | 85.4 | 14.6 |  | 87.7 | 12.5 |  |  |  |  |  |  |  | 0.7 |  |  |  | p. 22 ✓ “The mean accuracy in responding to the textual questions was strikingly similar (and high) across treatment groups, ranging from M = 85.4% (SD = 14.6%) in the Full AI condition to M = 87.7% (SD = 12.5%) in the Summary Only condition. The difference between the highest and lowest performing groups was not statistically significant (Wilcoxon, p = 0.7; t-test, p = 0.8).” |  |

*Why est_12_text is the main estimate:* reported in text as the main test for accuracy differences between extreme groups

### est_13 — In TP, T_High versus C on time, for self-reported performance: 1.

*No estimate mapped.*

### est_14 — In TP, T_Sum versus C on time, for self-reported performance: 1.

*No estimate mapped.*

### est_15 — In TP, T_Full versus C on time, for self-reported performance: 1.

*No estimate mapped.*

### est_16 — In TP, T_High versus C on time, for self-reported performance: 2.

*No estimate mapped.*

### est_17 — In TP, T_Sum versus C on time, for self-reported performance: 2.

*No estimate mapped.*

### est_18 — In TP, T_Full versus C on time, for self-reported performance: 2.

*No estimate mapped.*

### est_19 — In TP, T_High versus C on time, for self-reported performance: 3.

*No estimate mapped.*

### est_20 — In TP, T_Sum versus C on time, for self-reported performance: 3.

*No estimate mapped.*

### est_21 — In TP, T_Full versus C on time, for self-reported performance: 3.

*No estimate mapped.*

### est_22 — In TP, T_High versus C on time, for self-reported performance: 4.

*No estimate mapped.*

### est_23 — In TP, T_Sum versus C on time, for self-reported performance: 4.

*No estimate mapped.*

### est_24 — In TP, T_Full versus C on time, for self-reported performance: 4.

*No estimate mapped.*

### est_25 — In TP, T_High versus C on time, for self-reported performance: 5.

*No estimate mapped.*

### est_26 — In TP, T_Sum versus C on time, for self-reported performance: 5.

*No estimate mapped.*

### est_27 — In TP, T_Full versus C on time, for self-reported performance: 5.

*No estimate mapped.*

### est_28 — In TP, T_High versus C on accuracy, for self-reported performance: 1.

*No estimate mapped.*

### est_29 — In TP, T_Sum versus C on accuracy, for self-reported performance: 1.

*No estimate mapped.*

### est_30 — In TP, T_Full versus C on accuracy, for self-reported performance: 1.

*No estimate mapped.*

### est_31 — In TP, T_High versus C on accuracy, for self-reported performance: 2.

*No estimate mapped.*

### est_32 — In TP, T_Sum versus C on accuracy, for self-reported performance: 2.

*No estimate mapped.*

### est_33 — In TP, T_Full versus C on accuracy, for self-reported performance: 2.

*No estimate mapped.*

### est_34 — In TP, T_High versus C on accuracy, for self-reported performance: 3.

*No estimate mapped.*

### est_35 — In TP, T_Sum versus C on accuracy, for self-reported performance: 3.

*No estimate mapped.*

### est_36 — In TP, T_Full versus C on accuracy, for self-reported performance: 3.

*No estimate mapped.*

### est_37 — In TP, T_High versus C on accuracy, for self-reported performance: 4.

*No estimate mapped.*

### est_38 — In TP, T_Sum versus C on accuracy, for self-reported performance: 4.

*No estimate mapped.*

### est_39 — In TP, T_Full versus C on accuracy, for self-reported performance: 4.

*No estimate mapped.*

### est_40 — In TP, T_High versus C on accuracy, for self-reported performance: 5.

*No estimate mapped.*

### est_41 — In TP, T_Sum versus C on accuracy, for self-reported performance: 5.

*No estimate mapped.*

### est_42 — In TP, T_Full versus C on accuracy, for self-reported performance: 5.

*No estimate mapped.*

### est_43 — In TP, T_High versus C on quality_rating, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43_table3 | main | Table 3, col Quality rating, row Highlighting | Linear regression with document fixed effects |  |  |  |  |  |  |  | /C00.07 | -0.07 | regression_coefficient | outcome_units | 0.09 |  |  |  |  | participant | p. 24 ✓ “Highlighting \| /C00.07 (0.09) \| /C06.1 (12.6) \| /C00.38 (0.53) \| 0.009 (0.01) \|” |  |
| est_43_tablea1 | robustness | Table A1, col Estimate, row Highlighting | Logistic ordinal regression |  |  |  |  |  |  |  | /C00.13 | -0.13 | regression_coefficient | logit_or_probit | 0.22 |  |  |  |  | participant | p. 39 ✓ “Highlighting \| /C00.13 (0.22) \|” |  |

*Why est_43_table3 is the main estimate:* main regression table presented in the text

### est_44 — In TP, T_Sum versus C on quality_rating, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44_table3 | main | Table 3, col Quality rating, row Summary | Linear regression with document fixed effects |  |  |  |  |  |  |  | /C00.09 | -0.09 | regression_coefficient | outcome_units | 0.1 |  |  |  |  | participant | p. 24 ✓ “Summary \| /C00.09 (0.10) \| 13.3 (12.9) \| /C00.19 (0.55) \| 0.002 (0.01) \|” |  |
| est_44_tablea1 | robustness | Table A1, col Estimate, row Summary | Logistic ordinal regression |  |  |  |  |  |  |  | /C00.22 | -0.22 | regression_coefficient | logit_or_probit | 0.23 |  |  |  |  | participant | p. 39 ✓ “Summary \| /C00.22 (0.23) \|” |  |

*Why est_44_table3 is the main estimate:* main regression table presented in the text

### est_45 — In TP, T_Full versus C on quality_rating, for full sample.

*No estimate mapped.*

### est_46 — In TP, T_High versus C on char_count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46_table3 | main | Table 3, col Character count, row Highlighting | Linear regression with document fixed effects |  |  |  |  |  |  |  | /C06.1 | -6.1 | regression_coefficient | outcome_units | 12.6 |  |  |  |  | participant | p. 24 ✓ “Highlighting \| /C00.07 (0.09) \| /C06.1 (12.6) \| /C00.38 (0.53) \| 0.009 (0.01) \|” |  |

*Why est_46_table3 is the main estimate:* main regression table presented in the text

### est_47 — In TP, T_Sum versus C on char_count, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47_table3 | main | Table 3, col Character count, row Summary | Linear regression with document fixed effects |  |  |  |  |  |  |  | 13.3 | 13.3 | regression_coefficient | outcome_units | 12.9 |  |  |  |  | participant | p. 24 ✓ “Summary \| /C00.09 (0.10) \| 13.3 (12.9) \| /C00.19 (0.55) \| 0.002 (0.01) \|” |  |

*Why est_47_table3 is the main estimate:* main regression table presented in the text

### est_48 — In TP, T_Full versus C on char_count, for full sample.

*No estimate mapped.*

### est_49 — In TP, T_High versus C on complexity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49_table3 | main | Table 3, col Complexity score, row Highlighting | Linear regression with document fixed effects |  |  |  |  |  |  |  | /C00.38 | -0.38 | regression_coefficient | outcome_units | 0.53 |  |  |  |  | participant | p. 24 ✓ “Highlighting \| /C00.07 (0.09) \| /C06.1 (12.6) \| /C00.38 (0.53) \| 0.009 (0.01) \|” |  |

*Why est_49_table3 is the main estimate:* main regression table presented in the text

### est_50 — In TP, T_Sum versus C on complexity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50_table3 | main | Table 3, col Complexity score, row Summary | Linear regression with document fixed effects |  |  |  |  |  |  |  | /C00.19 | -0.19 | regression_coefficient | outcome_units | 0.55 |  |  |  |  | participant | p. 24 ✓ “Summary \| /C00.09 (0.10) \| 13.3 (12.9) \| /C00.19 (0.55) \| 0.002 (0.01) \|” |  |

*Why est_50_table3 is the main estimate:* main regression table presented in the text

### est_51 — In TP, T_Full versus C on complexity, for full sample.

*No estimate mapped.*

### est_52 — In TP, T_High versus C on extractiveness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52_table3 | main | Table 3, col Extractiveness score, row Highlighting | Linear regression with document fixed effects |  |  |  |  |  |  |  | 0.009 | 0.009 | regression_coefficient | outcome_units | 0.01 |  |  |  |  | participant | p. 24 ✓ “Highlighting \| /C00.07 (0.09) \| /C06.1 (12.6) \| /C00.38 (0.53) \| 0.009 (0.01) \|” |  |

*Why est_52_table3 is the main estimate:* main regression table presented in the text

### est_53 — In TP, T_Sum versus C on extractiveness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53_table3 | main | Table 3, col Extractiveness score, row Summary | Linear regression with document fixed effects |  |  |  |  |  |  |  | 0.002 | 0.002 | regression_coefficient | outcome_units | 0.01 |  |  |  |  | participant | p. 24 ✓ “Summary \| /C00.09 (0.10) \| 13.3 (12.9) \| /C00.19 (0.55) \| 0.002 (0.01) \|” |  |

*Why est_53_table3 is the main estimate:* main regression table presented in the text

### est_54 — In TP, T_Full versus C on extractiveness, for full sample.

*No estimate mapped.*

### est_55 — In TP, T_High versus C on scroll, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55_table4 | main | Table 4, col Estimate, row Highlighting | Logistic regression |  |  |  |  |  |  |  | /C00.08 | -0.08 | regression_coefficient | logit_or_probit | 0.25 |  |  |  |  | participant | p. 25 ✓ “Highlighting \| /C00.08 (0.25) \|” |  |

*Why est_55_table4 is the main estimate:* main regression table presented in the text

### est_56 — In TP, T_Sum versus C on scroll, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_56_table4 | main | Table 4, col Estimate, row Summary | Logistic regression |  |  |  |  |  |  |  | /C00.15 | -0.15 | regression_coefficient | logit_or_probit | 0.26 |  |  |  |  | participant | p. 25 ✓ “Summary \| /C00.15 (0.26) \|” |  |

*Why est_56_table4 is the main estimate:* main regression table presented in the text

### est_57 — In TP, T_Full versus C on scroll, for full sample.

*No estimate mapped.*

### est_58 — In TP, T_High versus C on subjective_perf, for full sample.

*No estimate mapped.*

### est_59 — In TP, T_Sum versus C on subjective_perf, for full sample.

*No estimate mapped.*

### est_60 — In TP, T_Full versus C on subjective_perf, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_60_text | main | text | Wilcoxon rank sum test |  | 3.5 | 1.2 |  | 4.1 | 1.0 |  |  |  |  |  |  |  | 0.2 |  | W = 171 |  | p. 27 ✓ “In the subjective performance assessments, there was no statistically significant difference in the mean rating among the four treatment groups, which ranged from M = 3.5 (SD = 1.2) in the case of No AI to a mean of M = 4.1 (SD = 1.0) in the case of Full AI (post hoc, W = 171, p = 0.2).” |  |

*Why est_60_text is the main estimate:* reported in text as the main test for subjective performance

### Estimands without a number

- est_7: Figure 4 is a bar chart that prints no precise numeric values for the per-arm levels or effects.
- est_8: Figure 4 is a bar chart that prints no precise numeric values for the per-arm levels or effects.
- est_9: Figure 4 is a bar chart that prints no precise numeric values for the per-arm levels or effects.
- est_10: The comparison is implicitly covered by the discussion of Figure 4 and textual statements of similarity, but no precise numeric test is printed.
- est_11: The comparison is implicitly covered by the discussion of Figure 4 and textual statements of similarity, but no precise numeric test is printed.
- est_13: Figure A4 is a line chart without printed numbers.
- est_14: Figure A4 is a line chart without printed numbers.
- est_15: Figure A4 is a line chart without printed numbers.
- est_16: Figure A4 is a line chart without printed numbers.
- est_17: Figure A4 is a line chart without printed numbers.
- est_18: Figure A4 is a line chart without printed numbers.
- est_19: Figure A4 is a line chart without printed numbers.
- est_20: Figure A4 is a line chart without printed numbers.
- est_21: Figure A4 is a line chart without printed numbers.
- est_22: Figure A4 is a line chart without printed numbers.
- est_23: Figure A4 is a line chart without printed numbers.
- est_24: Figure A4 is a line chart without printed numbers.
- est_25: Figure A4 is a line chart without printed numbers.
- est_26: Figure A4 is a line chart without printed numbers.
- est_27: Figure A4 is a line chart without printed numbers.
- est_28: Figure A3 is a line chart without printed numbers.
- est_29: Figure A3 is a line chart without printed numbers.
- est_30: Figure A3 is a line chart without printed numbers.
- est_31: Figure A3 is a line chart without printed numbers.
- est_32: Figure A3 is a line chart without printed numbers.
- est_33: Figure A3 is a line chart without printed numbers.
- est_34: Figure A3 is a line chart without printed numbers.
- est_35: Figure A3 is a line chart without printed numbers.
- est_36: Figure A3 is a line chart without printed numbers.
- est_37: Figure A3 is a line chart without printed numbers.
- est_38: Figure A3 is a line chart without printed numbers.
- est_39: Figure A3 is a line chart without printed numbers.
- est_40: Figure A3 is a line chart without printed numbers.
- est_41: Figure A3 is a line chart without printed numbers.
- est_42: Figure A3 is a line chart without printed numbers.
- est_45: The main effect of Full AI vs Control is not printed in the regression tables (only individual treatments and their interaction).
- est_48: The main effect of Full AI vs Control is not printed in the regression tables (only individual treatments and their interaction).
- est_51: The main effect of Full AI vs Control is not printed in the regression tables (only individual treatments and their interaction).
- est_54: The main effect of Full AI vs Control is not printed in the regression tables (only individual treatments and their interaction).
- est_57: The main effect of Full AI vs Control is not printed in the regression tables (only individual treatments and their interaction).
- est_58: Figure A5 prints distributions without explicit number summaries for this pairwise comparison.
- est_59: Figure A5 prints distributions without explicit number summaries for this pairwise comparison.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, row Highlighting * Summary, column Quality rating: interaction effect of Highlighting and Summary
- Table 3, row Highlighting * Summary, column Character count: interaction effect of Highlighting and Summary
- Table 3, row Highlighting * Summary, column Complexity score: interaction effect of Highlighting and Summary
- Table 3, row Highlighting * Summary, column Extractiveness score: interaction effect of Highlighting and Summary
- Table 4, row Highlighting * Summary, column Estimate: interaction effect of Highlighting and Summary
- Table A1, row Highlighting * Summary, column Estimate: interaction effect of Highlighting and Summary

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 11 ✓) |
| identification_strategy | "random_assignment" (p. 14 ✓) |
| experimental_design | "across_person" (p. 14 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2022 (p. 17 ✓) |
| period_start_month | 1 |
| period_end_year | 2022 (p. 17 ✓) |
| period_end_month | 4 |
| sample_size | 206 (p. 2 ✓) |
| preregistered | "yes" (p. 11 ✓) |
| preregistration_id | "https://osf.io/4nf9q" (p. 11 ✓) |
| also_reported_in | "Nielsen et al., 2023" (p. 8 ✓) |
| incentivized | "no" (p. 18 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Reading Document 1 (Employment Discrimination)" |
| task_label | "finding_information" (p. 10 ✓) |
| soc_major_group | "23" (p. 10 ✓) |
| task_structure | "closed" (p. 16 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Reading Document 2 (Fraud in LLC)" |
| task_label | "finding_information" (p. 10 ✓) |
| soc_major_group | "23" (p. 10 ✓) |
| task_structure | "closed" (p. 16 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | null |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Reading Document 3 (FCRA)" |
| task_label | "finding_information" (p. 10 ✓) |
| soc_major_group | "23" (p. 10 ✓) |
| task_structure | "closed" (p. 16 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | null |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Reading Three Legal Complaints" |
| task_label | null (p. 10 ✓) |
| soc_major_group | "23" (p. 10 ✓) |
| task_structure | "closed" (p. 16 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "law students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 19 ✓) |
| n_arm | 206 (p. 2 ✓) |
| arm_description | "No AI assistance provided during the task" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null (p. 14 ✓) |
| ai_role | "none" (p. 14 ✓) |
| ai_use_required | null (p. 14 ✓) |
| is_agentic | null (p. 14 ✓) |
| ai_measure | null (p. 14 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Highlighting Only" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "law students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 19 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "AI-generated text highlighting based on word importance" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "proprietary legal editorial tool" (p. 10 ✓) |
| ai_role | "ai_prepares_inputs" (p. 12 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Summary Only" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "law students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 19 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "An AI-generated one-sentence summary of the complaint" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "proprietary legal editorial tool" (p. 10 ✓) |
| ai_role | "ai_prepares_inputs" (p. 12 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Full AI" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "law students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States"] (p. 19 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Both the AI-generated highlighting and the AI-generated one-sentence summary" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "proprietary legal editorial tool" (p. 10 ✓) |
| ai_role | "ai_prepares_inputs" (p. 12 ✓) |
| ai_use_required | "optional" (p. 14 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

## The assembled record and its checks

4 task(s), 4 arm(s), 31 result row(s) (10 reference-arm rows, 28 marked main). Quotes found: 140/152.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T4 | C |  | Task completion time | full sample |  | reference | ✓ |  | 1338 | 948 |  |  |  | Table 2, col Highlighting, row No ML |
| T4 | T1 | C | Task completion time | full sample |  | main | ✓ |  | 933 | 468 |  |  | <0.01 * | Table 2, col Highlighting, row No ML |
| T4 | T1 | C | Task completion time | full sample |  | supporting |  |  | 941 |  | 29.7% |  |  | text |
| T4 | T2 | C | Task completion time | full sample |  | main | ✓ |  | 1294 | 818 |  |  | 1 | Table 2, col Summary, row No ML |
| T4 | T3 | C | Task completion time | full sample |  | main | ✓ |  | 1136 | 580 |  |  | 0.4 | Table 2, col Full ML, row No ML |
| T4 | T2 |  | Task completion time | full sample |  | reference | ✓ |  | 1294 | 818 |  |  |  | Table 2, col Summary, row Highlighting |
| T4 | T1 | T2 | Task completion time | full sample |  | main | ✓ |  | 933 | 468 |  |  | <0.001 ** | Table 2, col Summary, row Highlighting |
| T4 | T3 |  | Task completion time | full sample |  | reference | ✓ |  | 1136 | 580 |  |  |  | Table 2, col Full ML, row Highlighting |
| T4 | T1 | T3 | Task completion time | full sample |  | main | ✓ |  | 933 | 468 |  |  | <0.10 | Table 2, col Full ML, row Highlighting |
| T4 | T2 | T3 | Task completion time | full sample |  | main | ✓ |  | 1294 | 818 |  |  | 0.3 | Table 2, col Full ML, row Summary |
| T4 | T3 |  | Accuracy on textual questions | full sample |  | reference | ✓ |  | 85.4 | 14.6 |  |  |  | text |
| T4 | T2 | T3 | Accuracy on textual questions | full sample |  | main | ✓ |  | 87.7 | 12.5 |  |  | 0.7 | text |
| T4 | C |  | Numerical quality rating | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Quality rating, row Highlighting |
| T4 | T1 | C | Numerical quality rating | full sample |  | main | ✓ |  |  |  | /C00.07 | 0.09 |  | Table 3, col Quality rating, row Highlighting |
| T4 | T1 | C | Numerical quality rating | full sample |  | robustness |  |  |  |  | /C00.13 | 0.22 |  | Table A1, col Estimate, row Highlighting |
| T4 | T2 | C | Numerical quality rating | full sample |  | main | ✓ |  |  |  | /C00.09 | 0.1 |  | Table 3, col Quality rating, row Summary |
| T4 | T2 | C | Numerical quality rating | full sample |  | robustness |  |  |  |  | /C00.22 | 0.23 |  | Table A1, col Estimate, row Summary |
| T4 | C |  | Character count | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Character count, row Highlighting |
| T4 | T1 | C | Character count | full sample |  | main | ✓ |  |  |  | /C06.1 | 12.6 |  | Table 3, col Character count, row Highlighting |
| T4 | T2 | C | Character count | full sample |  | main | ✓ |  |  |  | 13.3 | 12.9 |  | Table 3, col Character count, row Summary |
| T4 | C |  | Complexity score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Complexity score, row Highlighting |
| T4 | T1 | C | Complexity score | full sample |  | main | ✓ |  |  |  | /C00.38 | 0.53 |  | Table 3, col Complexity score, row Highlighting |
| T4 | T2 | C | Complexity score | full sample |  | main | ✓ |  |  |  | /C00.19 | 0.55 |  | Table 3, col Complexity score, row Summary |
| T4 | C |  | Extractiveness score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Extractiveness score, row Highlighting |
| T4 | T1 | C | Extractiveness score | full sample |  | main | ✓ |  |  |  | 0.009 | 0.01 |  | Table 3, col Extractiveness score, row Highlighting |
| T4 | T2 | C | Extractiveness score | full sample |  | main | ✓ |  |  |  | 0.002 | 0.01 |  | Table 3, col Extractiveness score, row Summary |
| T4 | C |  | Scrolling until end of document | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Estimate, row Highlighting |
| T4 | T1 | C | Scrolling until end of document | full sample |  | main | ✓ |  |  |  | /C00.08 | 0.25 |  | Table 4, col Estimate, row Highlighting |
| T4 | T2 | C | Scrolling until end of document | full sample |  | main | ✓ |  |  |  | /C00.15 | 0.26 |  | Table 4, col Estimate, row Summary |
| T4 | C |  | Self-reported performance | full sample |  | reference | ✓ |  | 3.5 | 1.2 |  |  |  | text |
| T4 | T3 | C | Self-reported performance | full sample |  | main | ✓ |  | 4.1 | 1.0 |  |  | 0.2 | text |

### Checks: 49 failing, 29 warnings

- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 16): "Participants were tasked with reading a legal complaint and answering multiple-choice questions with objective answers, "
- **fail** `tasks[0].interdependence` quote_not_found: quote not found in the PDF text (p. 16): "The work involved reading a document and answering discrete, independent questions."
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 12): "The text of the legal complaint was provided in a web interface alongside the questions."
- **fail** `tasks[1].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 16): "Participants were tasked with reading a legal complaint and answering multiple-choice questions with objective answers, "
- **fail** `tasks[1].interdependence` quote_not_found: quote not found in the PDF text (p. 16): "The work involved reading a document and answering discrete, independent questions."
- **fail** `tasks[1].resources_context` quote_not_found: quote not found in the PDF text (p. 12): "The text of the legal complaint was provided in a web interface alongside the questions."
- **fail** `tasks[2].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 16): "Participants were tasked with reading a legal complaint and answering multiple-choice questions with objective answers, "
- **fail** `tasks[2].interdependence` quote_not_found: quote not found in the PDF text (p. 16): "The work involved reading a document and answering discrete, independent questions."
- **fail** `tasks[2].resources_context` quote_not_found: quote not found in the PDF text (p. 12): "The text of the legal complaint was provided in a web interface alongside the questions."
- **fail** `tasks[3].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 16): "Participants were tasked with reading a legal complaint and answering multiple-choice questions with objective answers, "
- **fail** `tasks[3].interdependence` quote_not_found: quote not found in the PDF text (p. 16): "The work involved reading a document and answering discrete, independent questions."
- **fail** `tasks[3].resources_context` quote_not_found: quote not found in the PDF text (p. 12): "The text of the legal complaint was provided in a web interface alongside the questions."
- **fail** `tasks[3].results[1].stats:mean` number_not_in_quote: mean = 933 does not appear in its quote
- **fail** `tasks[3].results[1].stats:sd` number_not_in_quote: sd = 468 does not appear in its quote
- **fail** `tasks[3].results[3].stats:mean` number_not_in_quote: mean = 1294 does not appear in its quote
- **fail** `tasks[3].results[3].stats:sd` number_not_in_quote: sd = 818 does not appear in its quote
- **fail** `tasks[3].results[4].stats:mean` number_not_in_quote: mean = 1136 does not appear in its quote
- **fail** `tasks[3].results[4].stats:sd` number_not_in_quote: sd = 580 does not appear in its quote
- **fail** `tasks[3].results[5].stats:mean` number_not_in_quote: mean = 1294 does not appear in its quote
- **fail** `tasks[3].results[5].stats:sd` number_not_in_quote: sd = 818 does not appear in its quote
- **fail** `tasks[3].results[7].stats:mean` number_not_in_quote: mean = 1136 does not appear in its quote
- **fail** `tasks[3].results[7].stats:sd` number_not_in_quote: sd = 580 does not appear in its quote
- **fail** `tasks[3].results[13].effect:effect_value` number_not_in_quote: effect_value = -0.07 does not appear in its quote
- **fail** `tasks[3].results[14].effect:effect_value` number_not_in_quote: effect_value = -0.13 does not appear in its quote
- **fail** `tasks[3].results[15].effect:effect_value` number_not_in_quote: effect_value = -0.09 does not appear in its quote
- **fail** `tasks[3].results[16].effect:effect_value` number_not_in_quote: effect_value = -0.22 does not appear in its quote
- **fail** `tasks[3].results[18].effect:effect_value` number_not_in_quote: effect_value = -6.1 does not appear in its quote
- **fail** `tasks[3].results[21].effect:effect_value` number_not_in_quote: effect_value = -0.38 does not appear in its quote
- **fail** `tasks[3].results[22].effect:effect_value` number_not_in_quote: effect_value = -0.19 does not appear in its quote
- **fail** `tasks[3].results[27].effect:effect_value` number_not_in_quote: effect_value = -0.08 does not appear in its quote
- **fail** `tasks[3].results[28].effect:effect_value` number_not_in_quote: effect_value = -0.15 does not appear in its quote
- **fail** `estimates[est_43_table3]` source_cell_mismatch: effect -0.07 is not printed in the cited cell “/C00.07 (0.09)” (Table 3, row “Highlighting”, column “Quality rating”)
- **fail** `estimates[est_43_tablea1]` source_cell_mismatch: effect -0.13 is not printed in the cited cell “/C00.13 (0.22)” (Table A1, row “Highlighting”, column “Estimate”)
- **fail** `estimates[est_44_table3]` source_cell_mismatch: effect -0.09 is not printed in the cited cell “/C00.09 (0.10)” (Table 3, row “Summary”, column “Quality rating”)
- **fail** `estimates[est_44_tablea1]` source_cell_mismatch: effect -0.22 is not printed in the cited cell “/C00.22 (0.23)” (Table A1, row “Summary”, column “Estimate”)
- **fail** `estimates[est_46_table3]` source_cell_mismatch: effect -6.1 is not printed in the cited cell “/C06.1 (12.6)” (Table 3, row “Highlighting”, column “Character count”)
- **fail** `estimates[est_49_table3]` source_cell_mismatch: effect -0.38 is not printed in the cited cell “/C00.38 (0.53)” (Table 3, row “Highlighting”, column “Complexity score”)
- **fail** `estimates[est_50_table3]` source_cell_mismatch: effect -0.19 is not printed in the cited cell “/C00.19 (0.55)” (Table 3, row “Summary”, column “Complexity score”)
- **fail** `estimates[est_55_table4]` source_cell_mismatch: effect -0.08 is not printed in the cited cell “/C00.08 (0.25)” (Table 4, row “Highlighting”, column “Estimate”)
- **fail** `estimates[est_56_table4]` source_cell_mismatch: effect -0.15 is not printed in the cited cell “/C00.15 (0.26)” (Table 4, row “Summary”, column “Estimate”)
- **fail** `estimates[est_43_table3]` effect_reported_mismatch: effect_value -0.07 is not in effect_reported “/C00.07”
- **fail** `estimates[est_43_tablea1]` effect_reported_mismatch: effect_value -0.13 is not in effect_reported “/C00.13”
- **fail** `estimates[est_44_table3]` effect_reported_mismatch: effect_value -0.09 is not in effect_reported “/C00.09”
- **fail** `estimates[est_44_tablea1]` effect_reported_mismatch: effect_value -0.22 is not in effect_reported “/C00.22”
- **fail** `estimates[est_46_table3]` effect_reported_mismatch: effect_value -6.1 is not in effect_reported “/C06.1”
- **fail** `estimates[est_49_table3]` effect_reported_mismatch: effect_value -0.38 is not in effect_reported “/C00.38”
- **fail** `estimates[est_50_table3]` effect_reported_mismatch: effect_value -0.19 is not in effect_reported “/C00.19”
- **fail** `estimates[est_55_table4]` effect_reported_mismatch: effect_value -0.08 is not in effect_reported “/C00.08”
- **fail** `estimates[est_56_table4]` effect_reported_mismatch: effect_value -0.15 is not in effect_reported “/C00.15”
- **info** `tasks[3].results[2].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **warn** `estimates[est_1_table2]` number_not_in_source_row: mean_treat = 933 is not in the cited row “No ML” nor its SE row
- **warn** `estimates[est_1_table2]` number_not_in_source_row: sd_treat = 468 is not in the cited row “No ML” nor its SE row
- **warn** `estimates[est_2_table2]` number_not_in_source_row: mean_treat = 1294 is not in the cited row “No ML” nor its SE row
- **warn** `estimates[est_2_table2]` number_not_in_source_row: sd_treat = 818 is not in the cited row “No ML” nor its SE row
- **warn** `estimates[est_3_table2]` number_not_in_source_row: mean_treat = 1136 is not in the cited row “No ML” nor its SE row
- **warn** `estimates[est_3_table2]` number_not_in_source_row: sd_treat = 580 is not in the cited row “No ML” nor its SE row
- **warn** `estimates[est_4_table2]` number_not_in_source_row: mean_ref = 1294 is not in the cited row “Highlighting” nor its SE row
- **warn** `estimates[est_4_table2]` number_not_in_source_row: sd_ref = 818 is not in the cited row “Highlighting” nor its SE row
- **warn** `estimates[est_5_table2]` number_not_in_source_row: mean_ref = 1136 is not in the cited row “Highlighting” nor its SE row
- **warn** `estimates[est_5_table2]` number_not_in_source_row: sd_ref = 580 is not in the cited row “Highlighting” nor its SE row
- **warn** `estimates[est_6_table2]` number_not_in_source_row: mean_ref = 1136 is not in the cited row “Summary” nor its SE row
- **warn** `estimates[est_6_table2]` number_not_in_source_row: sd_ref = 580 is not in the cited row “Summary” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Mean (SD)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].rows[0]` exhibit_row_unreferenced: row “Document 1” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[1]` exhibit_row_unreferenced: row “Document 2” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[2]` exhibit_row_unreferenced: row “Document 3” of Table 3 carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[0].rows[5]` exhibit_row_unreferenced: row “Highlighting * Summary” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4]` exhibit_unverified: Table 4: 4 of 9 transcribed cells found on the page
- **warn** `exhibits[Table A1]` exhibit_unverified: Table A1: 4 of 7 transcribed cells found on the page
- **info** `estimates[est_43_table3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_44_table3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_46_table3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_47_table3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_49_table3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_50_table3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_52_table3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_53_table3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
