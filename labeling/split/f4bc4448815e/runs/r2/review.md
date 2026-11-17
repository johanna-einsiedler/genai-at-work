# Split extraction, a trial — Who performs better? Exploring the role of generative AI in creativity and brainstorming (f4bc4448815e)

Four passes run 2026-11-17 06:16 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 100,852 input and 64,921 output tokens, about $0.98. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | SOAR program improvement brainstorming | A 10-minute individual idea generation task aimed at improving a university student orientation program. Participants generated ideas alone or with AI assistance. | 212 undergraduate students | p. 4 ✓ “Participants were asked to complete a 10-min context specific brainstorming task aimed at generating ideas to improve the university's Student Orientation, Advising, and Registration (SOAR) program.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Independent / Anticipated human teammate | Brainstormed independently while anticipating collaboration with a human partner | Undergraduate students | 69 | p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” | p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” |
| C2 | T1 | yes | no_ai_concurrent | Independent / Anticipated AI teammate | Brainstormed independently while anticipating collaboration with an AI partner | Undergraduate students | 37 | p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” | p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” |
| T1 | T1 |  |  | AI-assisted / Anticipated human teammate | Brainstormed with Microsoft Co-pilot while anticipating collaboration with a human partner | Undergraduate students | 68 | p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” | p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” |
| T2 | T1 |  |  | AI-assisted / Anticipated AI teammate | Brainstormed with Microsoft Co-pilot while anticipating collaboration with an AI partner | Undergraduate students | 38 | p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” | p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” |
| C3 | T1 | yes | no_ai_concurrent | Independent ideation (Main Effect) | Brainstormed independently without AI assistance | Undergraduate students |  |  | p. 4 ✓ “In the independent ideation condition, participants brainstormed alone.” |
| T3 | T1 |  |  | AI-assisted ideation (Main Effect) | Used Microsoft Co-pilot (Auto mode) as an assisting tool to generate ideas | Undergraduate students |  |  | p. 4 ✓ “In the AI-assisted condition, participants used Microsoft Co-pilot (Auto mode), a university-licensed generative AI system, to support their idea generation.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Quantity of ideas | ideas | up | performance | output_count | productivity_time | worker | The total number of unique ideas typed by participants in the Word document | p. 5 ✓ “The total number of unique ideas typed by participants in the Word document was taken as quantity of ideas.” |
| O2 | Originality of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a 5-point scale for novelty and uniqueness | p. 5 ✓ “1). originality, representing the novelty and uniqueness of the idea... Each coder rated each dimension on a five-point scale” |
| O3 | Feasibility of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a 5-point scale for ease of implementation | p. 5 ✓ “2). feasibility, referring to the ease of implementation of the idea... Each coder rated each dimension on a five-point scale” |
| O4 | Fun of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a 5-point scale for perceived enjoyability | p. 5 ✓ “3). fun, representing the perceived enjoyability of the idea. Each coder rated each dimension on a five-point scale” |
| O5 | Flexibility of ideas | categories | up | performance | other | output_diversity | output | Counting the number of distinct idea categories produced by each participant | p. 5 ✓ “Idea flexibility was assessed by counting the number of distinct idea categories produced by each participant, reflecting the diversity of their idea pool.” |
| O6 | Impression management | 1-7 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported on a 7-point Likert scale with five items | p. 5 ✓ “Responses on these five items were averaged to present participants' impression management score during the individual idea generation phase” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T3 vs C3 | O6 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, T_Main versus C_Main on Impression management, for full sample. | p. 6 ✓ “The main effect of ideation condition on participants’ impression management was not significant, F (1, 208) = .413, η2 = .002, p = .521” |
| E2 | T1 | T3 vs C3 | O6 | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In T1, T_Main versus C_Main on Impression management, for Anticipated human teammate vs Anticipated AI teammate. | p. 6 ✓ “nor was the interaction between the two factors, F (1, 208) = .662, η2 = .003, p = .417.” |
| E3 | T1 | T3 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, T_Main versus C_Main on Quantity of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas” |
| E4 | T1 | T3 vs C3 | O1 | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In T1, T_Main versus C_Main on Quantity of ideas, for Anticipated human teammate vs Anticipated AI teammate. | p. 6 ✓ “nor was the interaction between the two factors, F (1, 208) = 1.53, η2 = .007, p = .217.” |
| E5 | T1 | T3 vs C3 | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, T_Main versus C_Main on Originality of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η2 = .075, p < .001” |
| E6 | T1 | T3 vs C3 | O2 | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In T1, T_Main versus C_Main on Originality of ideas, for Anticipated human teammate vs Anticipated AI teammate. | p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F (1, 208) = 7.61, η2 = .035, p = .006.” |
| E7 | T1 | T1 vs C | O2 | Anticipated human teammate |  | ai_vs_no_ai |  |  | In T1, T1 versus C1 on Originality of ideas, for Anticipated human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality” |
| E8 | T1 | T2 vs C2 | O2 | Anticipated AI teammate |  | ai_vs_no_ai |  |  | In T1, T2 versus C2 on Originality of ideas, for Anticipated AI teammate. | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance” |
| E9 | T1 | T3 vs C3 | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, T_Main versus C_Main on Feasibility of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η2 = .013, p = .101.” |
| E10 | T1 | T3 vs C3 | O3 | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In T1, T_Main versus C_Main on Feasibility of ideas, for Anticipated human teammate vs Anticipated AI teammate. | p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F (1, 208) = 10.80, η2 = .049, p = .001.” |
| E11 | T1 | T1 vs C | O3 | Anticipated human teammate |  | ai_vs_no_ai |  |  | In T1, T1 versus C1 on Feasibility of ideas, for Anticipated human teammate. | p. 6 ✓ “when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance” |
| E12 | T1 | T2 vs C2 | O3 | Anticipated AI teammate |  | ai_vs_no_ai |  |  | In T1, T2 versus C2 on Feasibility of ideas, for Anticipated AI teammate. | p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility” |
| E13 | T1 | T3 vs C3 | O4 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, T_Main versus C_Main on Fun of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η2 = .020, p = .041” |
| E14 | T1 | T3 vs C3 | O4 | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In T1, T_Main versus C_Main on Fun of ideas, for Anticipated human teammate vs Anticipated AI teammate. | p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F (1, 208) = 9.58, η2 = .044, p = .002.” |
| E15 | T1 | T1 vs C | O4 | Anticipated human teammate |  | ai_vs_no_ai |  |  | In T1, T1 versus C1 on Fun of ideas, for Anticipated human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation” |
| E16 | T1 | T2 vs C2 | O4 | Anticipated AI teammate |  | ai_vs_no_ai |  |  | In T1, T2 versus C2 on Fun of ideas, for Anticipated AI teammate. | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance” |
| E17 | T1 | T3 vs C3 | O5 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, T_Main versus C_Main on Flexibility of ideas, for full sample. | p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η2 = .024, p = .026” |
| E18 | T1 | T3 vs C3 | O5 | Anticipated human teammate vs Anticipated AI teammate |  | interaction |  |  | In T1, T_Main versus C_Main on Flexibility of ideas, for Anticipated human teammate vs Anticipated AI teammate. | p. 7 ✓ “and the interaction between the two factors, F (1, 208) = .65, η2 = .003, p = .421, were not significant.” |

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

### Fig. 1. (p. 9) — Brainstorming Process with the Incorporation of AI

Diagram showing brainstorming process with AI incorporation

### Numbers stated in the text

- p. 4 ✓ “A priori power analysis indicated that a sample of N = 128 would be sufficient to detect a small-to-medium effect size ( f = .25) with 80% power.” — Power analysis for sample size
- p. 4 ✓ “Although the distribution of participants across conditions was uneven due to the study being nested within a larger project, the final sample of N = 212 participants yield an estimated post-hoc power of 95%, indicating adequate sensitivity to detect effects of the targeted magnitude.” — Final sample size and post-hoc power
- p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” — Sample size per experimental condition
- p. 4 ✓ “A total of 224 participants were recruited for this in-person lab experiment at a large public university in the Midwestern United States.” — Recruited sample size
- p. 4 ✓ “Ten participants failed the condition-check items assessing whether they correctly identified their anticipated partner or if they received the AI assistance and were, therefore, excluded from the analyses.” — Excluded participants due to condition-check failure
- p. 4 ✓ “Two participants were also excluded from the study: one due to a facilitator error in failing to provide the required written handout, and the other due to a language barrier that made it difficult for the participant to clearly articulate her ideas in writing.” — Excluded participants due to error and language barrier
- p. 4 ✓ “The final sample consisted of 212 undergraduate students (75.5% female, 23.6% male, .9% other).” — Final sample demographics (gender)
- p. 4 ✓ “Participants ’ average age was 20.02 ( SD = 1.67); 69.3% White, 4.2% Black, 23.1% Asian, 1.9% American Indian; .5% Pacific Islander, and 3.8% preferred not to answer.” — Final sample demographics (age and race)
- p. 4 ✓ “In addition, participants could receive a $20 gift card if they were in the top 25% of task performance.” — Performance incentive
- p. 4 ✓ “Participants were asked to complete a 10-min context specific brainstorming task aimed at generating ideas to improve the university's Student Orientation, Advising, and Registration (SOAR) program.” — Task duration
- p. 5 ✓ “After obtaining informed consent, participants watched a brief 2-min video demonstrating traditional group brainstorming techniques developed by IDEO.” — Video duration
- p. 5 ✓ “A pilot test using an 8-min individual ideation session on the same task revealed that the duration was insufficient, particularly in the AI-assisted condition, as participants needed additional time to type and wait for the responses.” — Pilot test task duration
- p. 5 ✓ “Hence, the individual idea generation phase was extended to 10 min in the experiment.” — Final task duration
- p. 5 ✓ “During the first period, four trained coders jointly coded approximately 16% of the ideas to establish interrater reliability.” — Percentage of ideas jointly coded for reliability
- p. 5 ✓ “The interclass correlation coefficient (ICCs) were .76 for originality, .70 for feasibility, and .71 for fun, all exceeding the commonly accepted .70 threshold, indicating strong reliability across the three quality dimensions.” — Interrater reliability for originality, feasibility, and fun
- p. 5 ✓ “To re-establish reliability, the new coder and the continuing coder independently coded approximately 20% of the ideas, yielding acceptable intercoder reliability with ICCs = .84, .78, and .75 respectively for originality, feasibility, and fun.” — Re-established intercoder reliability for ideas
- p. 5 ✓ “After the coding scheme was finalized, trained coders jointly coded ideas from 15 participants to establish consistency, so any discrepancies were discussed and resolved through consensus.” — Number of participants jointly coded for flexibility consistency
- p. 5 ✓ “Responses on these five items were averaged to present participants' impression management score during the individual idea generation phase (Cronbach's alpha = .75).” — Reliability of impression management items
- p. 6 ✓ “The main effect of ideation condition on participants ’ impression management was not significant, F (1, 208) = .413, η 2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η 2 = .003, p = .417.” — Main effect of ideation condition on impression management
- p. 6 ✓ “In contrast, there was a significant main effect of anticipated teammate, F (1, 208) = 93.85, η 2 = .311, p < .001, such that participants who anticipated collaborating with a human partner reported higher levels of impression management concerns than those anticipating an AI partner.” — Main effect of anticipated teammate on impression management
- p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η 2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” — Main effect of ideation condition on quantity of ideas
- p. 6 ✓ “However, the main effect of anticipated teammate was not significant F (1, 208) = .010, η 2 = .000, p = .919, nor was the interaction between the two factors, F (1, 208) = 1.53, η 2 = .007, p = .217.” — Main effect of anticipated teammate and interaction on quantity of ideas
- p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η 2 = .075, p < .001, indicating that participants who received AI assistance generated more original ideas than those who worked independently.” — Main effect of ideation condition on idea originality
- p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 7.47, η 2 = .035, p = .007 was significant.” — Main effect of anticipated teammate on idea originality
- p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F (1, 208) = 7.61, η 2 = .035, p = .006.” — Interaction effect on idea originality
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation (M = 2.99, SD = .47), F (1, 135) = 29.94, η 2 = .182; p < .001, 95% CI [.32, .68].” — Simple effects comparison for originality (human teammate)
- p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently (M = 2.99, SD = .48), F (1, 73) = .87, η 2 = .012; p = .36.” — Simple effects comparison for originality (AI teammate)
- p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η 2 = .013, p = .101.” — Main effect of ideation condition on idea feasibility
- p. 6 ✓ “The main effect of anticipated teammate F (1, 208) = 1.67, η 2 = .008, p = .197 was also not significant, which also fail to provide support for the feasibility component of the quality prediction in Hypothesis 2 .” — Main effect of anticipated teammate on idea feasibility
- p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F (1, 208) = 10.80, η 2 = .049, p = .001.” — Interaction effect on idea feasibility
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently (M = 3.37, SD = .59), F (1, 135) = 1.85, η 2 = .014; p = .176.” — Simple effects comparison for feasibility (human teammate)
- p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation (M = 3.54, SD = .49), F (1, 73) = 9.94, η 2 = .120; p = .002, 95% CI [   .72,   .16].” — Simple effects comparison for feasibility (AI teammate)
- p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η 2 = .020, p = .041, indicating that participants who received AI assistance generated ideas that are more fun than those worked independently.” — Main effect of ideation condition on idea fun
- p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 20.07, η 2 = .088, p < .001 was significant, suggesting those who anticipating a human partner produced ideas that are more interesting and enjoyable compared to those anticipating an AI teammate.” — Main effect of anticipated teammate on idea fun
- p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F (1, 208) = 9.58, η 2 = .044, p = .002.” — Interaction effect on idea fun
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation (M = 3.23, SD = .58), F (1, 135) = 17.25, η 2 = .113; p < .001, 95% CI [.24, .67].” — Simple effects comparison for fun (human teammate)
- p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently (M = 3.10, SD = .52), F (1, 73) = .50, η 2 = .007; p = .48.” — Simple effects comparison for fun (AI teammate)
- p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η 2 = .024, p = .026, indicating that participants who generated ideas independently produced greater variability in idea categories compared to those who received AI assistance.” — Main effect of ideation condition on idea flexibility
- p. 7 ✓ “However, the main effect of anticipated teammate F (1, 208) = .442, η 2 = .002, p = .517, and the interaction between the two factors, F (1, 208) = .65, η 2 = .003, p = .421, were not significant.” — Main effect of anticipated teammate and interaction on idea flexibility

## c. The estimates mapped to the estimands

### E1 — In T1, T_Main versus C_Main on Impression management, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 1, col Independent / AI-Assisted, row Impression Management | ANOVA main effect |  | 4.39 | 1.26 |  | 4.3 | 1.37 |  |  |  | mean_difference |  |  |  | 0.521 |  | F (1, 208) = .413 |  | p. 9 ✓ “Impression Management \| 4.39 \| 1.26 \| 4.30 \| 1.37” | p. 6 ✓ “The main effect of ideation condition on participants ’ impression management was not significant, F (1, 208) = .413, η 2 = .002, p = .521” |

*Why est_1 is the main estimate:* This is the only estimate of the main effect of AI on impression management.

### E2 — In T1, T_Main versus C_Main on Impression management, for Anticipated human teammate vs Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.417 |  | F (1, 208) = .662 |  | p. 6 ✓ “nor was the interaction between the two factors, F (1, 208) = .662, η 2 = .003, p = .417.” |  |

*Why est_2 is the main estimate:* This is the only estimate of the interaction effect on impression management.

### E3 — In T1, T_Main versus C_Main on Quantity of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 1, col Independent / AI-Assisted, row Quantity | ANOVA main effect |  | 13.24 | 5.8 |  | 11.69 | 7.0 |  |  |  | mean_difference |  |  |  | 0.043 |  | F (1, 208) = 4.14 |  | p. 9 ✓ “Quantity \| 13.24* \| 5.8 \| 11.69* \| 7.00” | p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η 2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” |

*Why est_3 is the main estimate:* This is the only estimate of the main effect of AI on quantity.

### E4 — In T1, T_Main versus C_Main on Quantity of ideas, for Anticipated human teammate vs Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.217 |  | F (1, 208) = 1.53 |  | p. 6 ✓ “However, the main effect of anticipated teammate was not significant F (1, 208) = .010, η 2 = .000, p = .919, nor was the interaction between the two factors, F (1, 208) = 1.53, η 2 = .007, p = .217.” |  |

*Why est_4 is the main estimate:* This is the only estimate of the interaction effect on quantity.

### E5 — In T1, T_Main versus C_Main on Originality of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 1, col Independent / AI-Assisted, row Quality – Originality | ANOVA main effect |  | 2.99 | 0.47 |  | 3.34 | 0.56 |  |  |  | mean_difference |  |  |  |  | <.001 | F (1, 208) = 16.78 |  | p. 9 ✓ “Quality – Originality \| 2.99*** \| .47 \| 3.34*** \| .56” | p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η 2 = .075, p < .001” |

*Why est_5 is the main estimate:* This is the only estimate of the main effect of AI on originality.

### E6 — In T1, T_Main versus C_Main on Originality of ideas, for Anticipated human teammate vs Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.006 |  | F (1, 208) = 7.61 |  | p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F (1, 208) = 7.61, η 2 = .035, p = .006.” |  |

*Why est_6 is the main estimate:* This is the only estimate of the interaction effect on originality.

### E7 — In T1, T1 versus C1 on Originality of ideas, for Anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | text | Simple effects comparison |  | 2.99 | 0.47 |  | 3.49 | 0.59 |  |  |  | mean_difference |  |  | [0.32, 0.68] |  | <.001 | F (1, 135) = 29.94 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation (M = 2.99, SD = .47), F (1, 135) = 29.94, η 2 = .182; p < .001, 95% CI [.32, .68].” |  |

*Why est_7 is the main estimate:* This is the simple effect of AI for those anticipating a human teammate.

### E8 — In T1, T2 versus C2 on Originality of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | text | Simple effects comparison |  | 2.99 | 0.48 |  | 3.09 | 0.43 |  |  |  | mean_difference |  |  |  | 0.36 |  | F (1, 73) = .87 |  | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently (M = 2.99, SD = .48), F (1, 73) = .87, η 2 = .012; p = .36.” |  |

*Why est_8 is the main estimate:* This is the simple effect of AI for those anticipating an AI teammate.

### E9 — In T1, T_Main versus C_Main on Feasibility of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 1, col Independent / AI-Assisted, row Quality – Feasibility | ANOVA main effect |  | 3.43 | 0.56 |  | 3.37 | 0.7 |  |  |  | mean_difference |  |  |  | 0.101 |  | F (1, 208) = 2.71 |  | p. 9 ✓ “Quality – Feasibility \| 3.43 \| .56 \| 3.37 \| .70” | p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η 2 = .013, p = .101.” |

*Why est_9 is the main estimate:* This is the only estimate of the main effect of AI on feasibility.

### E10 — In T1, T_Main versus C_Main on Feasibility of ideas, for Anticipated human teammate vs Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.001 |  | F (1, 208) = 10.80 |  | p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F (1, 208) = 10.80, η 2 = .049, p = .001.” |  |

*Why est_10 is the main estimate:* This is the only estimate of the interaction effect on feasibility.

### E11 — In T1, T1 versus C1 on Feasibility of ideas, for Anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | text | Simple effects comparison |  | 3.37 | 0.59 |  | 3.51 | 0.66 |  |  |  | mean_difference |  |  |  | 0.176 |  | F (1, 135) = 1.85 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently (M = 3.37, SD = .59), F (1, 135) = 1.85, η 2 = .014; p = .176.” |  |

*Why est_11 is the main estimate:* This is the simple effect on feasibility for those anticipating a human teammate.

### E12 — In T1, T2 versus C2 on Feasibility of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | text | Simple effects comparison |  | 3.54 | 0.49 |  | 3.1 | 0.7 |  |  |  | mean_difference |  |  |  | 0.002 |  | F (1, 73) = 9.94 |  | p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation (M = 3.54, SD = .49), F (1, 73) = 9.94, η 2 = .120; p = .002, 95% CI [   .72,   .16].” |  |

*Why est_12 is the main estimate:* This is the simple effect on feasibility for those anticipating an AI teammate.

### E13 — In T1, T_Main versus C_Main on Fun of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 1, col Independent / AI-Assisted, row Quality – Fun | ANOVA main effect |  | 3.18 | 0.56 |  | 3.44 | 0.73 |  |  |  | mean_difference |  |  |  | 0.041 |  | F (1, 208) = 4.23 |  | p. 9 ✓ “Quality – Fun \| 3.18* \| .56 \| 3.44* \| .73” | p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η 2 = .020, p = .041” |

*Why est_13 is the main estimate:* This is the only estimate of the main effect of AI on fun.

### E14 — In T1, T_Main versus C_Main on Fun of ideas, for Anticipated human teammate vs Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.002 |  | F (1, 208) = 9.58 |  | p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F (1, 208) = 9.58, η 2 = .044, p = .002.” |  |

*Why est_14 is the main estimate:* This is the only estimate of the interaction effect on fun.

### E15 — In T1, T1 versus C1 on Fun of ideas, for Anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | text | Simple effects comparison |  | 3.23 | 0.58 |  | 3.68 | 0.69 |  |  |  | mean_difference |  |  | [0.24, 0.67] |  | <.001 | F (1, 135) = 17.25 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation (M = 3.23, SD = .58), F (1, 135) = 17.25, η 2 = .113; p < .001, 95% CI [.24, .67].” |  |

*Why est_15 is the main estimate:* This is the simple effect on fun for those anticipating a human teammate.

### E16 — In T1, T2 versus C2 on Fun of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | text | Simple effects comparison |  | 3.1 | 0.52 |  | 3.01 | 0.59 |  |  |  | mean_difference |  |  |  | 0.48 |  | F (1, 73) = .50 |  | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently (M = 3.10, SD = .52), F (1, 73) = .50, η 2 = .007; p = .48.” |  |

*Why est_16 is the main estimate:* This is the simple effect on fun for those anticipating an AI teammate.

### E17 — In T1, T_Main versus C_Main on Flexibility of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 1, col Independent / AI-Assisted, row Flexibility | ANOVA main effect |  | 6.66 | 1.95 |  | 6.06 | 2.22 |  |  |  | mean_difference |  |  |  | 0.026 |  | F (1, 208) = 5.05 |  | p. 9 ✓ “Flexibility \| 6.66* \| 1.95 \| 6.06* \| 2.22” | p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η 2 = .024, p = .026” |

*Why est_17 is the main estimate:* This is the only estimate of the main effect of AI on flexibility.

### E18 — In T1, T_Main versus C_Main on Flexibility of ideas, for Anticipated human teammate vs Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | text | ANOVA interaction effect |  |  |  |  |  |  |  |  |  | interaction |  |  |  | 0.421 |  | F (1, 208) = .65 |  | p. 7 ✓ “and the interaction between the two factors, F (1, 208) = .65, η 2 = .003, p = .421, were not significant.” |  |

*Why est_18 is the main estimate:* This is the only estimate of the interaction effect on flexibility.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Columns 'Human Mean', 'Human SD', 'AI Mean', 'AI SD' and corresponding F-tests in text: Main effect of anticipated teammate type on outcomes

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
| study_notes | "The study investigates how AI assistance and anticipated teammate type affect individual brainstorming performance in a lab setting." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "SOAR program improvement brainstorming" |
| task_label | "ideation" (p. 4 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Independent / Anticipated human teammate" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 69 (p. 4 ✓) |
| arm_description | "Brainstormed independently while anticipating collaboration with a human partner" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Independent / Anticipated AI teammate" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 37 (p. 4 ✓) |
| arm_description | "Brainstormed independently while anticipating collaboration with an AI partner" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-assisted / Anticipated human teammate" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 68 (p. 4 ✓) |
| arm_description | "Brainstormed with Microsoft Co-pilot while anticipating collaboration with a human partner" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Co-pilot (Auto mode)" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-assisted / Anticipated AI teammate" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 38 (p. 4 ✓) |
| arm_description | "Brainstormed with Microsoft Co-pilot while anticipating collaboration with an AI partner" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Co-pilot (Auto mode)" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Independent ideation (Main Effect)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Brainstormed independently without AI assistance" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI-assisted ideation (Main Effect)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "undergraduate students" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Used Microsoft Co-pilot (Auto mode) as an assisting tool to generate ideas" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Co-pilot (Auto mode)" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 36 result row(s) (18 reference-arm rows, 36 marked main). Quotes found: 136/136.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C3 |  | Impression management | full sample |  | reference | ✓ |  | 4.39 | 1.26 |  |  |  | Table 1, col Independent / AI-Assisted, row Impression Management |
| T1 | T3 | C3 | Impression management | full sample |  | main | ✓ |  | 4.3 | 1.37 |  |  | 0.521 | Table 1, col Independent / AI-Assisted, row Impression Management |
| T1 | C3 |  | Impression management | Anticipated human teammate vs Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C3 | Impression management | Anticipated human teammate vs Anticipated AI teammate |  | main | ✓ |  |  |  |  |  | 0.417 | text |
| T1 | C3 |  | Quantity of ideas | full sample |  | reference | ✓ |  | 13.24 | 5.8 |  |  |  | Table 1, col Independent / AI-Assisted, row Quantity |
| T1 | T3 | C3 | Quantity of ideas | full sample |  | main | ✓ |  | 11.69 | 7.0 |  |  | 0.043 | Table 1, col Independent / AI-Assisted, row Quantity |
| T1 | C3 |  | Quantity of ideas | Anticipated human teammate vs Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C3 | Quantity of ideas | Anticipated human teammate vs Anticipated AI teammate |  | main | ✓ |  |  |  |  |  | 0.217 | text |
| T1 | C3 |  | Originality of ideas | full sample |  | reference | ✓ |  | 2.99 | 0.47 |  |  |  | Table 1, col Independent / AI-Assisted, row Quality – Originality |
| T1 | T3 | C3 | Originality of ideas | full sample |  | main | ✓ |  | 3.34 | 0.56 |  |  | <.001 | Table 1, col Independent / AI-Assisted, row Quality – Originality |
| T1 | C3 |  | Originality of ideas | Anticipated human teammate vs Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C3 | Originality of ideas | Anticipated human teammate vs Anticipated AI teammate |  | main | ✓ |  |  |  |  |  | 0.006 | text |
| T1 | C |  | Originality of ideas | Anticipated human teammate |  | reference | ✓ |  | 2.99 | 0.47 |  |  |  | text |
| T1 | T1 | C | Originality of ideas | Anticipated human teammate |  | main | ✓ |  | 3.49 | 0.59 |  |  | <.001 | text |
| T1 | C2 |  | Originality of ideas | Anticipated AI teammate |  | reference | ✓ |  | 2.99 | 0.48 |  |  |  | text |
| T1 | T2 | C2 | Originality of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.09 | 0.43 |  |  | 0.36 | text |
| T1 | C3 |  | Feasibility of ideas | full sample |  | reference | ✓ |  | 3.43 | 0.56 |  |  |  | Table 1, col Independent / AI-Assisted, row Quality – Feasibility |
| T1 | T3 | C3 | Feasibility of ideas | full sample |  | main | ✓ |  | 3.37 | 0.7 |  |  | 0.101 | Table 1, col Independent / AI-Assisted, row Quality – Feasibility |
| T1 | C3 |  | Feasibility of ideas | Anticipated human teammate vs Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C3 | Feasibility of ideas | Anticipated human teammate vs Anticipated AI teammate |  | main | ✓ |  |  |  |  |  | 0.001 | text |
| T1 | C |  | Feasibility of ideas | Anticipated human teammate |  | reference | ✓ |  | 3.37 | 0.59 |  |  |  | text |
| T1 | T1 | C | Feasibility of ideas | Anticipated human teammate |  | main | ✓ |  | 3.51 | 0.66 |  |  | 0.176 | text |
| T1 | C2 |  | Feasibility of ideas | Anticipated AI teammate |  | reference | ✓ |  | 3.54 | 0.49 |  |  |  | text |
| T1 | T2 | C2 | Feasibility of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.1 | 0.7 |  |  | 0.002 | text |
| T1 | C3 |  | Fun of ideas | full sample |  | reference | ✓ |  | 3.18 | 0.56 |  |  |  | Table 1, col Independent / AI-Assisted, row Quality – Fun |
| T1 | T3 | C3 | Fun of ideas | full sample |  | main | ✓ |  | 3.44 | 0.73 |  |  | 0.041 | Table 1, col Independent / AI-Assisted, row Quality – Fun |
| T1 | C3 |  | Fun of ideas | Anticipated human teammate vs Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C3 | Fun of ideas | Anticipated human teammate vs Anticipated AI teammate |  | main | ✓ |  |  |  |  |  | 0.002 | text |
| T1 | C |  | Fun of ideas | Anticipated human teammate |  | reference | ✓ |  | 3.23 | 0.58 |  |  |  | text |
| T1 | T1 | C | Fun of ideas | Anticipated human teammate |  | main | ✓ |  | 3.68 | 0.69 |  |  | <.001 | text |
| T1 | C2 |  | Fun of ideas | Anticipated AI teammate |  | reference | ✓ |  | 3.1 | 0.52 |  |  |  | text |
| T1 | T2 | C2 | Fun of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.01 | 0.59 |  |  | 0.48 | text |
| T1 | C3 |  | Flexibility of ideas | full sample |  | reference | ✓ |  | 6.66 | 1.95 |  |  |  | Table 1, col Independent / AI-Assisted, row Flexibility |
| T1 | T3 | C3 | Flexibility of ideas | full sample |  | main | ✓ |  | 6.06 | 2.22 |  |  | 0.026 | Table 1, col Independent / AI-Assisted, row Flexibility |
| T1 | C3 |  | Flexibility of ideas | Anticipated human teammate vs Anticipated AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T3 | C3 | Flexibility of ideas | Anticipated human teammate vs Anticipated AI teammate |  | main | ✓ |  |  |  |  |  | 0.421 | text |

### Checks: 0 failing, 54 warnings

- **warn** `estimates[est_1]` number_not_in_source_row: p_value = 0.521 is not in the cited row “Impression Management” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: p_value = 0.043 is not in the cited row “Quantity” nor its SE row
- **warn** `estimates[est_9]` number_not_in_source_row: p_value = 0.101 is not in the cited row “Quality – Feasibility” nor its SE row
- **warn** `estimates[est_13]` number_not_in_source_row: p_value = 0.041 is not in the cited row “Quality – Fun” nor its SE row
- **warn** `estimates[est_17]` number_not_in_source_row: p_value = 0.026 is not in the cited row “Flexibility” nor its SE row
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “Independent Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[3]` exhibit_column_unreferenced: column “AI-Assisted Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “AI-Assisted SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[5]` exhibit_column_unreferenced: column “Human Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[6]` exhibit_column_unreferenced: column “Human SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[7]` exhibit_column_unreferenced: column “AI Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[8]` exhibit_column_unreferenced: column “AI SD” of Table 1 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on O2
