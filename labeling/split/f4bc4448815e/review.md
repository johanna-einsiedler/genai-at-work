# Split extraction, a trial — Who performs better? Exploring the role of generative AI in creativity and brainstorming (f4bc4448815e)

Four passes run 2026-11-18 00:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 101,389 input and 84,768 output tokens, about $1.22. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | SOAR Brainstorming Task | Participants completed a 10-min brainstorming task to generate ideas to improve the university's SOAR program. They either brainstormed independently or used AI assistance, and anticipated either a human or an AI teammate for a subsequent group session. | Undergraduate students | p. 4 ✓ “Participants were asked to complete a 10-min context specific brainstorming task aimed at generating ideas to improve the university's Student Orientation, Advising, and Registration (SOAR) program.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Independent | Brainstormed alone without AI assistance | Undergraduate students |  |  | p. 4 ✓ “In the independent ideation condition, participants brainstormed alone.” |
| T1 | T1 |  |  | AI-assisted | Used Microsoft Co-pilot (Auto mode) to support idea generation | Undergraduate students |  |  | p. 4 ✓ “In the AI-assisted condition, participants used Microsoft Co-pilot (Auto mode), a university-licensed generative AI system, to support their idea generation.” |
| C2 | T1 | yes | no_ai_concurrent | Anticipated Human Teammate | Anticipated collaborating with a human partner for a subsequent group session | Undergraduate students |  |  | p. 5 ✓ “Participants who anticipated a human teammate were paired randomly according to the sign-up schedule.” |
| T2 | T1 |  |  | Anticipated AI Teammate | Anticipated collaborating with an AI teammate for a subsequent group session | Undergraduate students |  |  | p. 5 ✓ “Participants who arrived alone were assigned to the condition anticipating an AI teammate.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| impression_management | Impression management | 1-7 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported on a 7-point Likert scale, averaged across five items capturing pre-interaction impression management concerns. | p. 5 ✓ “Responses on these five items were averaged to present participants' impression management score during the individual idea generation phase” |
| quantity | Quantity of ideas | count | up | performance | output_count | productivity_time | worker | The total number of unique ideas typed by participants in the Word document. | p. 5 ✓ “The total number of unique ideas typed by participants in the Word document was taken as quantity of ideas.” |
| originality | Originality of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a 5-point scale, averaged across all generated ideas. | p. 5 ✓ “originality, representing the novelty and uniqueness of the idea” |
| feasibility | Feasibility of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a 5-point scale, averaged across all generated ideas. | p. 5 ✓ “feasibility, referring to the ease of implementation of the idea” |
| fun | Fun of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a 5-point scale, averaged across all generated ideas. | p. 5 ✓ “fun, representing the perceived enjoyability of the idea” |
| flexibility | Flexibility of ideas | count | up | performance | other | output_diversity | worker | Count of distinct idea categories produced by each participant. | p. 5 ✓ “Idea flexibility was assessed by counting the number of distinct idea categories produced by each participant” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | impression_management | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, AI-assisted versus Independent on Impression management, for full sample. | p. 6 ✓ “The main effect of ideation condition on participants’ impression management was not significant, F (1, 208) = .413, η2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η2 = .003, p = .417.” |
| E2 | T1 | T2 vs C2 | impression_management | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Impression management, for full sample. | p. 6 ✓ “In contrast, there was a significant main effect of anticipated teammate, F (1, 208) = 93.85, η2 = .311, p < .001” |
| E3 | T1 | T1 vs C | impression_management | Anticipated Human versus Anticipated AI teammate |  | interaction |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Impression management, for Anticipated Human versus Anticipated AI teammate. | p. 6 ✓ “The main effect of ideation condition on participants’ impression management was not significant, F (1, 208) = .413, η2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η2 = .003, p = .417.” |
| E4 | T1 | T1 vs C | quantity | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, AI-assisted versus Independent on Quantity of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” |
| E5 | T1 | T2 vs C2 | quantity | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Quantity of ideas, for full sample. | p. 6 ✓ “However, the main effect of anticipated teammate was not significant F (1, 208) = .010, η2 = .000, p = .919, nor was the interaction between the two factors, F (1, 208) = 1.53, η2 = .007, p = .217.” |
| E6 | T1 | T1 vs C | quantity | Anticipated Human versus Anticipated AI teammate |  | interaction |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Quantity of ideas, for Anticipated Human versus Anticipated AI teammate. | p. 6 ✓ “However, the main effect of anticipated teammate was not significant F (1, 208) = .010, η2 = .000, p = .919, nor was the interaction between the two factors, F (1, 208) = 1.53, η2 = .007, p = .217.” |
| E7 | T1 | T1 vs C | originality | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, AI-assisted versus Independent on Originality of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η2 = .075, p < .001” |
| E8 | T1 | T2 vs C2 | originality | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Originality of ideas, for full sample. | p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 7.47, η2 = .035, p = .007 was significant.” |
| E9 | T1 | T1 vs C | originality | Anticipated Human versus Anticipated AI teammate |  | interaction |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Originality of ideas, for Anticipated Human versus Anticipated AI teammate. | p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F (1, 208) = 7.61, η2 = .035, p = .006.” |
| E10 | T1 | T1 vs C | originality | Anticipated Human teammate |  | ai_vs_no_ai |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Originality of ideas, for Anticipated Human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation” |
| E11 | T1 | T1 vs C | originality | Anticipated AI teammate |  | ai_vs_no_ai |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Originality of ideas, for Anticipated AI teammate. | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance” |
| E12 | T1 | T1 vs C | feasibility | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, AI-assisted versus Independent on Feasibility of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η2 = .013, p = .101.” |
| E13 | T1 | T2 vs C2 | feasibility | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Feasibility of ideas, for full sample. | p. 6 ✓ “The main effect of anticipated teammate F (1, 208) = 1.67, η2 = .008, p = .197 was also not significant” |
| E14 | T1 | T1 vs C | feasibility | Anticipated Human versus Anticipated AI teammate |  | interaction |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Feasibility of ideas, for Anticipated Human versus Anticipated AI teammate. | p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F (1, 208) = 10.80, η2 = .049, p = .001.” |
| E15 | T1 | T1 vs C | feasibility | Anticipated Human teammate |  | ai_vs_no_ai |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Feasibility of ideas, for Anticipated Human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance” |
| E16 | T1 | T1 vs C | feasibility | Anticipated AI teammate |  | ai_vs_no_ai |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Feasibility of ideas, for Anticipated AI teammate. | p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility” |
| E17 | T1 | T1 vs C | fun | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, AI-assisted versus Independent on Fun of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η2 = .020, p = .041” |
| E18 | T1 | T2 vs C2 | fun | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Fun of ideas, for full sample. | p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 20.07, η2 = .088, p < .001 was significant” |
| E19 | T1 | T1 vs C | fun | Anticipated Human versus Anticipated AI teammate |  | interaction |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Fun of ideas, for Anticipated Human versus Anticipated AI teammate. | p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F (1, 208) = 9.58, η2 = .044, p = .002.” |
| E20 | T1 | T1 vs C | fun | Anticipated Human teammate |  | ai_vs_no_ai |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Fun of ideas, for Anticipated Human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation” |
| E21 | T1 | T1 vs C | fun | Anticipated AI teammate |  | ai_vs_no_ai |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Fun of ideas, for Anticipated AI teammate. | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance” |
| E22 | T1 | T1 vs C | flexibility | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, AI-assisted versus Independent on Flexibility of ideas, for full sample. | p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant” |
| E23 | T1 | T2 vs C2 | flexibility | full sample |  | ai_vs_no_ai |  | Table 1 | In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Flexibility of ideas, for full sample. | p. 7 ✓ “However, the main effect of anticipated teammate F (1, 208) = .442, η2 = .002, p = .517, and the interaction between the two factors, F (1, 208) = .65, η2 = .003, p = .421, were not significant.” |
| E24 | T1 | T1 vs C | flexibility | Anticipated Human versus Anticipated AI teammate |  | interaction |  |  | In SOAR Brainstorming Task, AI-assisted versus Independent on Flexibility of ideas, for Anticipated Human versus Anticipated AI teammate. | p. 7 ✓ “However, the main effect of anticipated teammate F (1, 208) = .442, η2 = .002, p = .517, and the interaction between the two factors, F (1, 208) = .65, η2 = .003, p = .421, were not significant.” |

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

### E1 — In SOAR Brainstorming Task, AI-assisted versus Independent on Impression management, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | Table 1, row Impression Management | ANOVA main effect |  | 4.39 | 1.26 |  | 4.3 | 1.37 |  | η2 = .002 | 0.002 | other |  |  |  | 0.521 |  | F (1, 208) = .413 |  | p. 9 ✓ “Impression Management \| 4.39 \| 1.26 \| 4.30 \| 1.37 \| 4.75*** \| 1.09 \| 3.61*** \| 1.29” | p. 6 ✓ “The main effect of ideation condition on participants ’ impression management was not significant, F (1, 208) = .413, η2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η2 = .003, p = .417.” |

*Why est_E1_1 is the main estimate:* Main text reports the primary ANOVA results.

### E2 — In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Impression management, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table 1, row Impression Management | ANOVA main effect |  | 4.75 | 1.09 |  | 3.61 | 1.29 |  | η2 = .311 | 0.311 | other |  |  |  |  | < .001 | F (1, 208) = 93.85 |  | p. 9 ✓ “Impression Management \| 4.39 \| 1.26 \| 4.30 \| 1.37 \| 4.75*** \| 1.09 \| 3.61*** \| 1.29” | p. 6 ✓ “In contrast, there was a significant main effect of anticipated teammate, F (1, 208) = 93.85, η2 = .311, p < .001, such that participants who anticipated collaborating with a human partner reported higher levels of impression management concerns than those anticipating an AI partner.” |

*Why est_E2_1 is the main estimate:* Main text reports the primary ANOVA results.

### E3 — In SOAR Brainstorming Task, AI-assisted versus Independent on Impression management, for Anticipated Human versus Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  | η2 = .003 | 0.003 | other |  |  |  | 0.417 |  | F (1, 208) = .662 |  | p. 6 ✓ “The main effect of ideation condition on participants ’ impression management was not significant, F (1, 208) = .413, η2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η2 = .003, p = .417.” |  |

*Why est_E3_1 is the main estimate:* Main text reports the primary ANOVA results.

### E4 — In SOAR Brainstorming Task, AI-assisted versus Independent on Quantity of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table 1, row Quantity | ANOVA main effect |  | 13.24 | 5.8 |  | 11.69 | 7.0 |  | η2 = .020 | 0.02 | other |  |  |  | 0.043 |  | F (1, 208) = 4.14 |  | p. 9 ✓ “Quantity \| 13.24* \| 5.8 \| 11.69* \| 7.00 \| 12.50 \| 6.80 \| 12.39 \| 6.46” | p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” |

*Why est_E4_1 is the main estimate:* Main text reports the primary ANOVA results.

### E5 — In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Quantity of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 1, row Quantity | ANOVA main effect |  | 12.5 | 6.8 |  | 12.39 | 6.46 |  | η2 = .000 | 0.0 | other |  |  |  | 0.919 |  | F (1, 208) = .010 |  | p. 9 ✓ “Quantity \| 13.24* \| 5.8 \| 11.69* \| 7.00 \| 12.50 \| 6.80 \| 12.39 \| 6.46” | p. 6 ✓ “However, the main effect of anticipated teammate was not significant F (1, 208) = .010, η2 = .000, p = .919, nor was the interaction between the two factors, F (1, 208) = 1.53, η2 = .007, p = .217.” |

*Why est_E5_1 is the main estimate:* Main text reports the primary ANOVA results.

### E6 — In SOAR Brainstorming Task, AI-assisted versus Independent on Quantity of ideas, for Anticipated Human versus Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  | η2 = .007 | 0.007 | other |  |  |  | 0.217 |  | F (1, 208) = 1.53 |  | p. 6 ✓ “However, the main effect of anticipated teammate was not significant F (1, 208) = .010, η2 = .000, p = .919, nor was the interaction between the two factors, F (1, 208) = 1.53, η2 = .007, p = .217.” |  |

*Why est_E6_1 is the main estimate:* Main text reports the primary ANOVA results.

### E7 — In SOAR Brainstorming Task, AI-assisted versus Independent on Originality of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | Table 1, row Quality – Originality | ANOVA main effect |  | 2.99 | 0.47 |  | 3.34 | 0.56 |  | η2 = .075 | 0.075 | other |  |  |  |  | < .001 | F (1, 208) = 16.78 |  | p. 9 ✓ “Quality – Originality \| 2.99*** \| .47 \| 3.34*** \| .56 \| 3.24** \| .59 \| 3.04** \| .45” | p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η2 = .075, p < .001, indicating that participants who received AI assistance generated more original ideas than those who worked independently.” |

*Why est_E7_1 is the main estimate:* Main text reports the primary ANOVA results.

### E8 — In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Originality of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table 1, row Quality – Originality | ANOVA main effect |  | 3.24 | 0.59 |  | 3.04 | 0.45 |  | η2 = .035 | 0.035 | other |  |  |  | 0.007 |  | F (1, 208) = 7.47 |  | p. 9 ✓ “Quality – Originality \| 2.99*** \| .47 \| 3.34*** \| .56 \| 3.24** \| .59 \| 3.04** \| .45” | p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 7.47, η2 = .035, p = .007 was significant.” |

*Why est_E8_1 is the main estimate:* Main text reports the primary ANOVA results.

### E9 — In SOAR Brainstorming Task, AI-assisted versus Independent on Originality of ideas, for Anticipated Human versus Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_1 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  | η2 = .035 | 0.035 | other |  |  |  | 0.006 |  | F (1, 208) = 7.61 |  | p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F (1, 208) = 7.61, η2 = .035, p = .006.” |  |

*Why est_E9_1 is the main estimate:* Main text reports the primary ANOVA results.

### E10 — In SOAR Brainstorming Task, AI-assisted versus Independent on Originality of ideas, for Anticipated Human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | text | Simple effects comparison |  | 2.99 | 0.47 |  | 3.49 | 0.59 |  | η2 = .182 | 0.182 | other |  |  | [0.32, 0.68] |  | < .001 | F (1, 135) = 29.94 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation (M = 2.99, SD = .47), F (1, 135) = 29.94, η2 = .182; p < .001, 95% CI [.32, .68].” |  |

*Why est_E10_1 is the main estimate:* Main text reports simple effects for the interaction.

### E11 — In SOAR Brainstorming Task, AI-assisted versus Independent on Originality of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | text | Simple effects comparison |  | 2.99 | 0.48 |  | 3.09 | 0.43 |  | η2 = .012 | 0.012 | other |  |  |  | 0.36 |  | F (1, 73) = .87 |  | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently (M = 2.99, SD = .48), F (1, 73) = .87, η2 = .012; p = .36.” |  |

*Why est_E11_1 is the main estimate:* Main text reports simple effects for the interaction.

### E12 — In SOAR Brainstorming Task, AI-assisted versus Independent on Feasibility of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 1, row Quality – Feasibility | ANOVA main effect |  | 3.43 | 0.56 |  | 3.37 | 0.7 |  | η2 = .013 | 0.013 | other |  |  |  | 0.101 |  | F (1, 208) = 2.71 |  | p. 9 ✓ “Quality – Feasibility \| 3.43 \| .56 \| 3.37 \| .70 \| 3.44 \| .63 \| 3.32 \| .64” | p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η2 = .013, p = .101.” |

*Why est_E12_1 is the main estimate:* Main text reports the primary ANOVA results.

### E13 — In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Feasibility of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | Table 1, row Quality – Feasibility | ANOVA main effect |  | 3.44 | 0.63 |  | 3.32 | 0.64 |  | η2 = .008 | 0.008 | other |  |  |  | 0.197 |  | F (1, 208) = 1.67 |  | p. 9 ✓ “Quality – Feasibility \| 3.43 \| .56 \| 3.37 \| .70 \| 3.44 \| .63 \| 3.32 \| .64” | p. 6 ✓ “The main effect of anticipated teammate F (1, 208) = 1.67, η2 = .008, p = .197 was also not significant, which also fail to provide support for the feasibility component of the quality prediction in Hypothesis 2 .” |

*Why est_E13_1 is the main estimate:* Main text reports the primary ANOVA results.

### E14 — In SOAR Brainstorming Task, AI-assisted versus Independent on Feasibility of ideas, for Anticipated Human versus Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  | η2 = .049 | 0.049 | other |  |  |  | 0.001 |  | F (1, 208) = 10.80 |  | p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F (1, 208) = 10.80, η2 = .049, p = .001.” |  |

*Why est_E14_1 is the main estimate:* Main text reports the primary ANOVA results.

### E15 — In SOAR Brainstorming Task, AI-assisted versus Independent on Feasibility of ideas, for Anticipated Human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | text | Simple effects comparison |  | 3.37 | 0.59 |  | 3.51 | 0.66 |  | η2 = .014 | 0.014 | other |  |  |  | 0.176 |  | F (1, 135) = 1.85 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently (M = 3.37, SD = .59), F (1, 135) = 1.85, η2 = .014; p = .176.” |  |

*Why est_E15_1 is the main estimate:* Main text reports simple effects for the interaction.

### E16 — In SOAR Brainstorming Task, AI-assisted versus Independent on Feasibility of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_1 | main | text | Simple effects comparison |  | 3.54 | 0.49 |  | 3.1 | 0.7 |  | η2 = .120 | 0.12 | other |  |  |  | 0.002 |  | F (1, 73) = 9.94 |  | p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation (M = 3.54, SD = .49), F (1, 73) = 9.94, η2 = .120; p = .002, 95% CI [   .72,   .16].” |  |

*Why est_E16_1 is the main estimate:* Main text reports simple effects for the interaction.

### E17 — In SOAR Brainstorming Task, AI-assisted versus Independent on Fun of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | Table 1, row Quality – Fun | ANOVA main effect |  | 3.18 | 0.56 |  | 3.44 | 0.73 |  | η2 = .020 | 0.02 | other |  |  |  | 0.041 |  | F (1, 208) = 4.23 |  | p. 9 ✓ “Quality – Fun \| 3.18* \| .56 \| 3.44* \| .73 \| 3.45*** \| .67 \| 3.06*** \| .56” | p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η2 = .020, p = .041, indicating that participants who received AI assistance generated ideas that are more fun than those worked independently.” |

*Why est_E17_1 is the main estimate:* Main text reports the primary ANOVA results.

### E18 — In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Fun of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | Table 1, row Quality – Fun | ANOVA main effect |  | 3.45 | 0.67 |  | 3.06 | 0.56 |  | η2 = .088 | 0.088 | other |  |  |  |  | < .001 | F (1, 208) = 20.07 |  | p. 9 ✓ “Quality – Fun \| 3.18* \| .56 \| 3.44* \| .73 \| 3.45*** \| .67 \| 3.06*** \| .56” | p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 20.07, η2 = .088, p < .001 was significant, suggesting those who anticipating a human partner produced ideas that are more interesting and enjoyable compared to those anticipating an AI teammate.” |

*Why est_E18_1 is the main estimate:* Main text reports the primary ANOVA results.

### E19 — In SOAR Brainstorming Task, AI-assisted versus Independent on Fun of ideas, for Anticipated Human versus Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  | η2 = .044 | 0.044 | other |  |  |  | 0.002 |  | F (1, 208) = 9.58 |  | p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F (1, 208) = 9.58, η2 = .044, p = .002.” |  |

*Why est_E19_1 is the main estimate:* Main text reports the primary ANOVA results.

### E20 — In SOAR Brainstorming Task, AI-assisted versus Independent on Fun of ideas, for Anticipated Human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | text | Simple effects comparison |  | 3.23 | 0.58 |  | 3.68 | 0.69 |  | η2 = .113 | 0.113 | other |  |  | [0.24, 0.67] |  | < .001 | F (1, 135) = 17.25 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation (M = 3.23, SD = .58), F (1, 135) = 17.25, η2 = .113; p < .001, 95% CI [.24, .67].” |  |

*Why est_E20_1 is the main estimate:* Main text reports simple effects for the interaction.

### E21 — In SOAR Brainstorming Task, AI-assisted versus Independent on Fun of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | text | Simple effects comparison |  | 3.1 | 0.52 |  | 3.01 | 0.59 |  | η2 = .007 | 0.007 | other |  |  |  | 0.48 |  | F (1, 73) = .50 |  | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently (M = 3.10, SD = .52), F (1, 73) = .50, η2 = .007; p = .48.” |  |

*Why est_E21_1 is the main estimate:* Main text reports simple effects for the interaction.

### E22 — In SOAR Brainstorming Task, AI-assisted versus Independent on Flexibility of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | Table 1, row Flexibility | ANOVA main effect |  | 6.66 | 1.95 |  | 6.06 | 2.22 |  | η2 = .024 | 0.024 | other |  |  |  | 0.026 |  | F (1, 208) = 5.05 |  | p. 9 ✓ “Flexibility \| 6.66* \| 1.95 \| 6.06* \| 2.22 \| 6.29 \| 2.17 \| 6.48 \| 2.00” | p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η2 = .024, p = .026, indicating that participants who generated ideas independently produced greater variability in idea categories compared to those who received AI assistance.” |

*Why est_E22_1 is the main estimate:* Main text reports the primary ANOVA results.

### E23 — In SOAR Brainstorming Task, Anticipated AI Teammate versus Anticipated Human Teammate on Flexibility of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_1 | main | Table 1, row Flexibility | ANOVA main effect |  | 6.29 | 2.17 |  | 6.48 | 2.0 |  | η2 = .002 | 0.002 | other |  |  |  | 0.517 |  | F (1, 208) = .442 |  | p. 9 ✓ “Flexibility \| 6.66* \| 1.95 \| 6.06* \| 2.22 \| 6.29 \| 2.17 \| 6.48 \| 2.00” | p. 7 ✓ “However, the main effect of anticipated teammate F (1, 208) = .442, η2 = .002, p = .517, and the interaction between the two factors, F (1, 208) = .65, η2 = .003, p = .421, were not significant.” |

*Why est_E23_1 is the main estimate:* Main text reports the primary ANOVA results.

### E24 — In SOAR Brainstorming Task, AI-assisted versus Independent on Flexibility of ideas, for Anticipated Human versus Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_1 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  | η2 = .003 | 0.003 | other |  |  |  | 0.421 |  | F (1, 208) = .65 |  | p. 7 ✓ “However, the main effect of anticipated teammate F (1, 208) = .442, η2 = .002, p = .517, and the interaction between the two factors, F (1, 208) = .65, η2 = .003, p = .421, were not significant.” |  |

*Why est_E24_1 is the main estimate:* Main text reports the primary ANOVA results.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 212 (p. 4 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "A 2x2 between-subjects lab experiment assessing the effect of AI assistance and an anticipated AI vs. human teammate on individual brainstorming performance." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "SOAR Brainstorming Task" |
| task_label | "ideation" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Task involved individual idea generation (typing in Word) prior to an anticipated group phase." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Independent" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Brainstormed alone without AI assistance" (p. 4 ✓) |
| arm_notes | "Pooled main effect for the independent ideation condition across teammate anticipation." |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-assisted" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Used Microsoft Co-pilot (Auto mode) to support idea generation" (p. 4 ✓) |
| arm_notes | "Pooled main effect for the AI-assisted ideation condition across teammate anticipation." |
| ai_model | "Microsoft Co-pilot (Auto mode)" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Anticipated Human Teammate" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Anticipated collaborating with a human partner for a subsequent group session" (p. 5 ✓) |
| arm_notes | "Main effect for anticipating a human teammate." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Anticipated AI Teammate" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Anticipated collaborating with an AI teammate for a subsequent group session" (p. 5 ✓) |
| arm_notes | "Main effect for anticipating an AI teammate. Participants expected an AI partner next, influencing their motivation." |
| ai_model | null |
| ai_role | "other" [proposed: anticipated teammate] (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 48 result row(s) (24 reference-arm rows, 48 marked main). Quotes found: 132/132.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Impression management | full sample |  | reference | ✓ |  | 4.39 | 1.26 |  |  |  | Table 1, row Impression Management |
| T1 | T1 | C | Impression management | full sample |  | main | ✓ |  | 4.3 | 1.37 | η2 = .002 |  | 0.521 | Table 1, row Impression Management |
| T1 | C2 |  | Impression management | full sample |  | reference | ✓ |  | 4.75 | 1.09 |  |  |  | Table 1, row Impression Management |
| T1 | T2 | C2 | Impression management | full sample |  | main | ✓ |  | 3.61 | 1.29 | η2 = .311 |  | < .001 | Table 1, row Impression Management |
| T1 | C |  | Impression management | Anticipated Human versus Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Impression management | Anticipated Human versus Anticipated AI teammate |  | main | ✓ |  |  |  | η2 = .003 |  | 0.417 | text |
| T1 | C |  | Quantity of ideas | full sample |  | reference | ✓ |  | 13.24 | 5.8 |  |  |  | Table 1, row Quantity |
| T1 | T1 | C | Quantity of ideas | full sample |  | main | ✓ |  | 11.69 | 7.0 | η2 = .020 |  | 0.043 | Table 1, row Quantity |
| T1 | C2 |  | Quantity of ideas | full sample |  | reference | ✓ |  | 12.5 | 6.8 |  |  |  | Table 1, row Quantity |
| T1 | T2 | C2 | Quantity of ideas | full sample |  | main | ✓ |  | 12.39 | 6.46 | η2 = .000 |  | 0.919 | Table 1, row Quantity |
| T1 | C |  | Quantity of ideas | Anticipated Human versus Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Quantity of ideas | Anticipated Human versus Anticipated AI teammate |  | main | ✓ |  |  |  | η2 = .007 |  | 0.217 | text |
| T1 | C |  | Originality of ideas | full sample |  | reference | ✓ |  | 2.99 | 0.47 |  |  |  | Table 1, row Quality – Originality |
| T1 | T1 | C | Originality of ideas | full sample |  | main | ✓ |  | 3.34 | 0.56 | η2 = .075 |  | < .001 | Table 1, row Quality – Originality |
| T1 | C2 |  | Originality of ideas | full sample |  | reference | ✓ |  | 3.24 | 0.59 |  |  |  | Table 1, row Quality – Originality |
| T1 | T2 | C2 | Originality of ideas | full sample |  | main | ✓ |  | 3.04 | 0.45 | η2 = .035 |  | 0.007 | Table 1, row Quality – Originality |
| T1 | C |  | Originality of ideas | Anticipated Human versus Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Originality of ideas | Anticipated Human versus Anticipated AI teammate |  | main | ✓ |  |  |  | η2 = .035 |  | 0.006 | text |
| T1 | C |  | Originality of ideas | Anticipated Human teammate |  | reference | ✓ |  | 2.99 | 0.47 |  |  |  | text |
| T1 | T1 | C | Originality of ideas | Anticipated Human teammate |  | main | ✓ |  | 3.49 | 0.59 | η2 = .182 |  | < .001 | text |
| T1 | C |  | Originality of ideas | Anticipated AI teammate |  | reference | ✓ |  | 2.99 | 0.48 |  |  |  | text |
| T1 | T1 | C | Originality of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.09 | 0.43 | η2 = .012 |  | 0.36 | text |
| T1 | C |  | Feasibility of ideas | full sample |  | reference | ✓ |  | 3.43 | 0.56 |  |  |  | Table 1, row Quality – Feasibility |
| T1 | T1 | C | Feasibility of ideas | full sample |  | main | ✓ |  | 3.37 | 0.7 | η2 = .013 |  | 0.101 | Table 1, row Quality – Feasibility |
| T1 | C2 |  | Feasibility of ideas | full sample |  | reference | ✓ |  | 3.44 | 0.63 |  |  |  | Table 1, row Quality – Feasibility |
| T1 | T2 | C2 | Feasibility of ideas | full sample |  | main | ✓ |  | 3.32 | 0.64 | η2 = .008 |  | 0.197 | Table 1, row Quality – Feasibility |
| T1 | C |  | Feasibility of ideas | Anticipated Human versus Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Feasibility of ideas | Anticipated Human versus Anticipated AI teammate |  | main | ✓ |  |  |  | η2 = .049 |  | 0.001 | text |
| T1 | C |  | Feasibility of ideas | Anticipated Human teammate |  | reference | ✓ |  | 3.37 | 0.59 |  |  |  | text |
| T1 | T1 | C | Feasibility of ideas | Anticipated Human teammate |  | main | ✓ |  | 3.51 | 0.66 | η2 = .014 |  | 0.176 | text |
| T1 | C |  | Feasibility of ideas | Anticipated AI teammate |  | reference | ✓ |  | 3.54 | 0.49 |  |  |  | text |
| T1 | T1 | C | Feasibility of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.1 | 0.7 | η2 = .120 |  | 0.002 | text |
| T1 | C |  | Fun of ideas | full sample |  | reference | ✓ |  | 3.18 | 0.56 |  |  |  | Table 1, row Quality – Fun |
| T1 | T1 | C | Fun of ideas | full sample |  | main | ✓ |  | 3.44 | 0.73 | η2 = .020 |  | 0.041 | Table 1, row Quality – Fun |
| T1 | C2 |  | Fun of ideas | full sample |  | reference | ✓ |  | 3.45 | 0.67 |  |  |  | Table 1, row Quality – Fun |
| T1 | T2 | C2 | Fun of ideas | full sample |  | main | ✓ |  | 3.06 | 0.56 | η2 = .088 |  | < .001 | Table 1, row Quality – Fun |
| T1 | C |  | Fun of ideas | Anticipated Human versus Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Fun of ideas | Anticipated Human versus Anticipated AI teammate |  | main | ✓ |  |  |  | η2 = .044 |  | 0.002 | text |
| T1 | C |  | Fun of ideas | Anticipated Human teammate |  | reference | ✓ |  | 3.23 | 0.58 |  |  |  | text |
| T1 | T1 | C | Fun of ideas | Anticipated Human teammate |  | main | ✓ |  | 3.68 | 0.69 | η2 = .113 |  | < .001 | text |
| T1 | C |  | Fun of ideas | Anticipated AI teammate |  | reference | ✓ |  | 3.1 | 0.52 |  |  |  | text |
| T1 | T1 | C | Fun of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.01 | 0.59 | η2 = .007 |  | 0.48 | text |
| T1 | C |  | Flexibility of ideas | full sample |  | reference | ✓ |  | 6.66 | 1.95 |  |  |  | Table 1, row Flexibility |
| T1 | T1 | C | Flexibility of ideas | full sample |  | main | ✓ |  | 6.06 | 2.22 | η2 = .024 |  | 0.026 | Table 1, row Flexibility |
| T1 | C2 |  | Flexibility of ideas | full sample |  | reference | ✓ |  | 6.29 | 2.17 |  |  |  | Table 1, row Flexibility |
| T1 | T2 | C2 | Flexibility of ideas | full sample |  | main | ✓ |  | 6.48 | 2.0 | η2 = .002 |  | 0.517 | Table 1, row Flexibility |
| T1 | C |  | Flexibility of ideas | Anticipated Human versus Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Flexibility of ideas | Anticipated Human versus Anticipated AI teammate |  | main | ✓ |  |  |  | η2 = .003 |  | 0.421 | text |

### Checks: 2 failing, 29 warnings

- **fail** `tasks[0].results[19]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[0].results[39]` effect_outside_ci: effect_value lies outside its interval
- **warn** `estimates[est_E1_1]` number_not_in_source_row: p_value = 0.521 is not in the cited row “Impression Management” nor its SE row
- **warn** `estimates[est_E4_1]` number_not_in_source_row: p_value = 0.043 is not in the cited row “Quantity” nor its SE row
- **warn** `estimates[est_E5_1]` number_not_in_source_row: p_value = 0.919 is not in the cited row “Quantity” nor its SE row
- **warn** `estimates[est_E8_1]` number_not_in_source_row: p_value = 0.007 is not in the cited row “Quality – Originality” nor its SE row
- **warn** `estimates[est_E12_1]` number_not_in_source_row: p_value = 0.101 is not in the cited row “Quality – Feasibility” nor its SE row
- **warn** `estimates[est_E13_1]` number_not_in_source_row: p_value = 0.197 is not in the cited row “Quality – Feasibility” nor its SE row
- **warn** `estimates[est_E17_1]` number_not_in_source_row: p_value = 0.041 is not in the cited row “Quality – Fun” nor its SE row
- **warn** `estimates[est_E22_1]` number_not_in_source_row: p_value = 0.026 is not in the cited row “Flexibility” nor its SE row
- **warn** `estimates[est_E23_1]` number_not_in_source_row: p_value = 0.517 is not in the cited row “Flexibility” nor its SE row
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “Independent Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Independent SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[3]` exhibit_column_unreferenced: column “AI-Assisted Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “AI-Assisted SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[5]` exhibit_column_unreferenced: column “Human Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[6]` exhibit_column_unreferenced: column “Human SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[7]` exhibit_column_unreferenced: column “AI Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[8]` exhibit_column_unreferenced: column “AI SD” of Table 1 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on impression_management
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on originality
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on quantity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on fun
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on flexibility
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on feasibility
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on impression_management
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on originality
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on quantity
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on fun
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on flexibility
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on feasibility

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 6 of 6
- estimands: 18 in both runs, 6 only here, 0 only in r2
- estimates: 0 stable, 18 with a differing field, 6 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 3/4, arms 30/32
- design cells over 0 runs and the primary: 44 agree, 4 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_E1_1: run r2 gives effect_value=None
- `tasks[0].results[5]`: estimate est_E3_1: run r2 gives effect_value=None
- `tasks[0].results[7]`: estimate est_E4_1: run r2 gives effect_value=None
- `tasks[0].results[11]`: estimate est_E6_1: run r2 gives effect_value=None
- `tasks[0].results[13]`: estimate est_E7_1: run r2 gives effect_value=None
- `tasks[0].results[17]`: estimate est_E9_1: run r2 gives effect_value=None
- `tasks[0].results[19]`: estimate est_E10_1: run r2 gives effect_value=None
- `tasks[0].results[21]`: estimate est_E11_1: run r2 gives effect_value=None
- `tasks[0].results[23]`: estimate est_E12_1: run r2 gives effect_value=None
- `tasks[0].results[27]`: estimate est_E14_1: run r2 gives effect_value=None
- `tasks[0].results[29]`: estimate est_E15_1: run r2 gives effect_value=None
- `tasks[0].results[31]`: estimate est_E16_1: run r2 gives effect_value=None
- `tasks[0].results[33]`: estimate est_E17_1: run r2 gives effect_value=None
- `tasks[0].results[37]`: estimate est_E19_1: run r2 gives effect_value=None
- `tasks[0].results[39]`: estimate est_E20_1: run r2 gives effect_value=None
- `tasks[0].results[41]`: estimate est_E21_1: run r2 gives effect_value=None
- `tasks[0].results[43]`: estimate est_E22_1: run r2 gives effect_value=None
- `tasks[0].results[47]`: estimate est_E24_1: run r2 gives effect_value=None
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 13 (1)
- `tasks[0].arms[3].ai_role`: 3 readings, no majority: other (1), open_ended_assistance (1), none (1)
- `tasks[0].arms[3].is_agentic`: False by 2 of 3 readings; also None (1)
