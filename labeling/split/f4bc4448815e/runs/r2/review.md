# Split extraction, a trial — Who performs better? Exploring the role of generative AI in creativity and brainstorming (f4bc4448815e)

Four passes run 2026-11-04 05:49 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 39,409 input and 4,864 output tokens, about $0.14. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Student Orientation Brainstorming | A 10-minute brainstorming task to generate ideas to improve a university's student orientation program. | Undergraduate students | p. 4 ✓ “Participants were asked to complete a 10-min context specific brainstorming task aimed at generating ideas to improve the university's Student Orientation, Advising, and Registration (SOAR) program.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Independent ideation | Brainstormed independently. | Undergraduate students | 106 | p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” | p. 4 ✓ “In the independent ideation condition, participants brainstormed alone.” |
| T1 | T1 |  |  | AI-assisted ideation | Used Microsoft Co-pilot (Auto mode) to support idea generation. | Undergraduate students | 106 | p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” | p. 4 ✓ “In the AI-assisted condition, participants used Microsoft Co-pilot (Auto mode), a university-licensed generative AI system, to support their idea generation.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1 | Quantity of ideas | ideas | up | performance | output_count | productivity_time | worker | The total number of unique ideas typed by participants in the Word document. | p. 5 ✓ “The total number of unique ideas typed by participants in the Word document was taken as quantity of ideas.” |
| o2 | Originality of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained undergraduate coders on a five-point scale. | p. 5 ✓ “Ideas were assessed on three dimensions: 1). originality, representing the novelty and uniqueness of the idea... Each coder rated each dimension on a five-point scale ranging from 1 (poor) to 5 (excellent).” |
| o3 | Feasibility of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained undergraduate coders on a five-point scale. | p. 5 ✓ “Ideas were assessed on three dimensions... 2). feasibility, referring to the ease of implementation of the idea... Each coder rated each dimension on a five-point scale ranging from 1 (poor) to 5 (excellent).” |
| o4 | Fun of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained undergraduate coders on a five-point scale. | p. 5 ✓ “Ideas were assessed on three dimensions... 3). fun, representing the perceived enjoyability of the idea. Each coder rated each dimension on a five-point scale ranging from 1 (poor) to 5 (excellent).” |
| o5 | Flexibility of ideas | categories | up | performance | output_count | productivity_time (from the kind; the model said output_diversity) | output | Counted the number of distinct idea categories produced by each participant. | p. 5 ✓ “Idea flexibility was assessed by counting the number of distinct idea categories produced by each participant, reflecting the diversity of their idea pool.” |
| o6 | Impression management | 1-7 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported on a 7-point Likert scale (1 = strongly disagree to 7 = strongly agree). | p. 5 ✓ “Participants' perception of their impression management during the task was measured using eleven items adapted from Wayne and Ferris (1990). All items were rated on a 7-point Likert scale” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o6 | Full sample |  | ai_vs_no_ai | itt | Table 1 | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Impression management, for Full sample. | p. 6 ✓ “The main effect of ideation condition on participants’ impression management was not significant, F (1, 208) = .413, η2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η2 = .003, p = .417.” |
| e2 | T1 | T1 vs C | o6 | Anticipated human vs. AI teammate |  | interaction | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Impression management, for Anticipated human vs. AI teammate. | p. 6 ✓ “The main effect of ideation condition on participants’ impression management was not significant, F (1, 208) = .413, η2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η2 = .003, p = .417.” |
| e3 | T1 | T1 vs C | o1 | Full sample |  | ai_vs_no_ai | itt | Table 1 | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Quantity of ideas, for Full sample. | p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” |
| e4 | T1 | T1 vs C | o1 | Anticipated human vs. AI teammate |  | interaction | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Quantity of ideas, for Anticipated human vs. AI teammate. | p. 6 ✓ “However, the main effect of anticipated teammate was not significant F (1, 208) = .010, η2 = .000, p = .919, nor was the interaction between the two factors, F (1, 208) = 1.53, η2 = .007, p = .217.” |
| e5 | T1 | T1 vs C | o2 | Full sample |  | ai_vs_no_ai | itt | Table 1 | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Originality of ideas, for Full sample. | p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η2 = .075, p < .001, indicating that participants who received AI assistance generated more original ideas than those who worked independently.” |
| e6 | T1 | T1 vs C | o2 | Anticipated human vs. AI teammate |  | interaction | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated human vs. AI teammate. | p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F (1, 208) = 7.61, η2 = .035, p = .006.” |
| e7 | T1 | T1 vs C | o2 | Anticipated human teammate |  | ai_vs_no_ai | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation (M = 2.99, SD = .47), F (1, 135) = 29.94, η2 = .182; p < .001, 95% CI [.32, .68].” |
| e8 | T1 | T1 vs C | o2 | Anticipated AI teammate |  | ai_vs_no_ai | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated AI teammate. | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently (M = 2.99, SD = .48), F (1, 73) = .87, η2 = .012; p = .36.” |
| e9 | T1 | T1 vs C | o3 | Full sample |  | ai_vs_no_ai | itt | Table 1 | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Full sample. | p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η2 = .013, p = .101.” |
| e10 | T1 | T1 vs C | o3 | Anticipated human vs. AI teammate |  | interaction | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated human vs. AI teammate. | p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F (1, 208) = 10.80, η2 = .049, p = .001.” |
| e11 | T1 | T1 vs C | o3 | Anticipated human teammate |  | ai_vs_no_ai | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently (M = 3.37, SD = .59), F (1, 135) = 1.85, η2 = .014; p = .176.” |
| e12 | T1 | T1 vs C | o3 | Anticipated AI teammate |  | ai_vs_no_ai | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated AI teammate. | p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation (M = 3.54, SD = .49), F (1, 73) = 9.94, η2 = .120; p = .002, 95% CI [   .72,   .16].” |
| e13 | T1 | T1 vs C | o4 | Full sample |  | ai_vs_no_ai | itt | Table 1 | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Fun of ideas, for Full sample. | p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η2 = .020, p = .041, indicating that participants who received AI assistance generated ideas that are more fun than those worked independently.” |
| e14 | T1 | T1 vs C | o4 | Anticipated human vs. AI teammate |  | interaction | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated human vs. AI teammate. | p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F (1, 208) = 9.58, η2 = .044, p = .002.” |
| e15 | T1 | T1 vs C | o4 | Anticipated human teammate |  | ai_vs_no_ai | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation (M = 3.23, SD = .58), F (1, 135) = 17.25, η2 = .113; p < .001, 95% CI [.24, .67].” |
| e16 | T1 | T1 vs C | o4 | Anticipated AI teammate |  | ai_vs_no_ai | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated AI teammate. | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently (M = 3.10, SD = .52), F (1, 73) = .50, η2 = .007; p = .48.” |
| e17 | T1 | T1 vs C | o5 | Full sample |  | ai_vs_no_ai | itt | Table 1 | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Flexibility of ideas, for Full sample. | p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η2 = .024, p = .026, indicating that participants who generated ideas independently produced greater variability in idea categories compared to those who received AI assistance.” |
| e18 | T1 | T1 vs C | o5 | Anticipated human vs. AI teammate |  | interaction | itt |  | In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Flexibility of ideas, for Anticipated human vs. AI teammate. | p. 7 ✓ “However, the main effect of anticipated teammate F (1, 208) = .442, η2 = .002, p = .517, and the interaction between the two factors, F (1, 208) = .65, η2 = .003, p = .421, were not significant.” |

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
| 1. Quantity of Ideas | 12.46 | 6.46 | - |  |  |  |  |  |
| 2. Originality of Ideas | 3.17 | .55 | .019 | - |  |  |  |  |
| 3. Feasibility of Ideas | 3.40 | .63 | .034 | .051 | - |  |  |  |
| 4. Fun of Ideas | 3.31 | .66 | .027 | .37** | .33** | - |  |  |
| 5. Flexibility of Ideas | 6.36 | 2.11 | .75** | .078 | .039 | .003 | - |  |
| 6. Impression Management | 4.34 | 1.28 | .045 | .089 | .044 | .036 | .050 | (.75) |

*Notes:* *p < .05, **p < .001. Cronbach's alphas are shown in the diagonal.

### Fig. 1 (p. 9) — Brainstorming Process with the Incorporation of AI

A schematic diagram showing workflow and stages; it contains no numerical estimates or arm descriptors.

### Numbers stated in the text

- p. 4 ✓ “A priori power analysis indicated that a sample of N = 128 would be sufficient to detect a small-to-medium effect size ( f = .25) with 80% power.” — A priori power analysis for sample size
- p. 4 ✓ “Although the distribution of participants across conditions was uneven due to the study being nested within a larger project, the final sample of N = 212 participants yield an estimated post-hoc power of 95%, indicating adequate sensitivity to detect effects of the targeted magnitude.” — Final sample size and post-hoc power
- p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” — Participant distribution across experimental conditions
- p. 4 ✓ “A total of 224 participants were recruited for this in-person lab experiment at a large public university in the Midwestern United States.” — Total recruited sample size
- p. 4 ✓ “Ten participants failed the condition-check items assessing whether they correctly identified their anticipated partner or if they received the AI assistance and were, therefore, excluded from the analyses.” — Number of participants excluded due to failing condition checks
- p. 4 ✓ “Two participants were also excluded from the study: one due to a facilitator error in failing to provide the required written handout, and the other due to a language barrier that made it difficult for the participant to clearly articulate her ideas in writing.” — Number of participants excluded due to operational errors and language barriers
- p. 4 ✓ “The final sample consisted of 212 undergraduate students (75.5% female, 23.6% male, .9% other).” — Gender demographics of final sample
- p. 4 ✓ “Participants ' average age was 20.02 ( SD = 1.67); 69.3% White, 4.2% Black, 23.1% Asian, 1.9% American Indian; .5% Pacific Islander, and 3.8% preferred not to answer.” — Age and race demographics of final sample
- p. 4 ✓ “In addition, participants could receive a $20 gift card if they were in the top 25% of task performance.” — Reward structure based on performance
- p. 4 ✓ “Participants were asked to complete a 10-min context specific brainstorming task aimed at generating ideas to improve the university's Student Orientation, Advising, and Registration (SOAR) program.” — Task duration and context
- p. 5 ✓ “A pilot test using an 8-min individual ideation session on the same task revealed that the duration was insufficient, particularly in the AI-assisted condition, as participants needed additional time to type and wait for the responses.” — Duration of the pilot test session
- p. 5 ✓ “Hence, the individual idea generation phase was extended to 10 min in the experiment.” — Final duration of individual idea generation phase
- p. 5 ✓ “During the first period, four trained coders jointly coded approximately 16% of the ideas to establish interrater reliability.” — Percentage of ideas coded jointly for initial reliability
- p. 5 ✓ “The interclass correlation coefficient (ICCs) were .76 for originality, .70 for feasibility, and .71 for fun, all exceeding the commonly accepted .70 threshold, indicating strong reliability across the three quality dimensions.” — Interrater reliability scores for the first coding period
- p. 5 ✓ “To re-establish reliability, the new coder and the continuing coder independently coded approximately 20% of the ideas, yielding acceptable intercoder reliability with ICCs = .84, .78, and .75 respectively for originality, feasibility, and fun.” — Percentage of ideas recoded for reliability and new ICC scores
- p. 5 ✓ “After the coding scheme was finalized, trained coders jointly coded ideas from 15 participants to establish consistency, so any discrepancies were discussed and resolved through consensus.” — Number of participants whose ideas were jointly coded for flexibility
- p. 6 ✓ “The main effect of ideation condition on participants ' impression management was not significant, F (1, 208) = .413, η2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η2 = .003, p = .417.” — Main effect of ideation condition and interaction on impression management
- p. 6 ✓ “In contrast, there was a significant main effect of anticipated teammate, F (1, 208) = 93.85, η2 = .311, p < .001, such that participants who anticipated collaborating with a human partner reported higher levels of impression management concerns than those anticipating an AI partner.” — Main effect of anticipated teammate on impression management
- p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” — Main effect of ideation condition on quantity of ideas
- p. 6 ✓ “However, the main effect of anticipated teammate was not significant F (1, 208) = .010, η2 = .000, p = .919, nor was the interaction between the two factors, F (1, 208) = 1.53, η2 = .007, p = .217.” — Main effect of anticipated teammate and interaction on quantity of ideas
- p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η2 = .075, p < .001, indicating that participants who received AI assistance generated more original ideas than those who worked independently.” — Main effect of ideation condition on originality
- p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 7.47, η2 = .035, p = .007 was significant.” — Main effect of anticipated teammate on originality
- p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F (1, 208) = 7.61, η2 = .035, p = .006.” — Interaction effect of ideation condition and anticipated teammate on originality
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation (M = 2.99, SD = .47), F (1, 135) = 29.94, η2 = .182; p < .001, 95% CI [.32, .68].” — Simple effect on originality when anticipating a human teammate
- p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently (M = 2.99, SD = .48), F (1, 73) = .87, η2 = .012; p = .36.” — Simple effect on originality when anticipating an AI teammate
- p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η2 = .013, p = .101.” — Main effect of ideation condition on feasibility
- p. 6 ✓ “The main effect of anticipated teammate F (1, 208) = 1.67, η2 = .008, p = .197 was also not significant, which also fail to provide support for the feasibility component of the quality prediction in Hypothesis 2 .” — Main effect of anticipated teammate on feasibility
- p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F (1, 208) = 10.80, η2 = .049, p = .001.” — Interaction effect on feasibility
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently (M = 3.37, SD = .59), F (1, 135) = 1.85, η2 = .014; p = .176.” — Simple effect on feasibility when anticipating a human teammate
- p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation (M = 3.54, SD = .49), F (1, 73) = 9.94, η2 = .120; p = .002, 95% CI [   .72,   .16].” — Simple effect on feasibility when anticipating an AI teammate
- p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η2 = .020, p = .041, indicating that participants who received AI assistance generated ideas that are more fun than those worked independently.” — Main effect of ideation condition on fun and enjoyableness
- p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 20.07, η2 = .088, p < .001 was significant, suggesting those who anticipating a human partner produced ideas that are more interesting and enjoyable compared to those anticipating an AI teammate.” — Main effect of anticipated teammate on fun and enjoyableness
- p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F (1, 208) = 9.58, η2 = .044, p = .002.” — Interaction effect on fun and enjoyableness
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation (M = 3.23, SD = .58), F (1, 135) = 17.25, η2 = .113; p < .001, 95% CI [.24, .67].” — Simple effect on fun when anticipating a human teammate
- p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently (M = 3.10, SD = .52), F (1, 73) = .50, η2 = .007; p = .48.” — Simple effect on fun when anticipating an AI teammate
- p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η2 = .024, p = .026, indicating that participants who generated ideas independently produced greater variability in idea categories compared to those who received AI assistance.” — Main effect of ideation condition on idea flexibility
- p. 7 ✓ “However, the main effect of anticipated teammate F (1, 208) = .442, η2 = .002, p = .517, and the interaction between the two factors, F (1, 208) = .65, η2 = .003, p = .421, were not significant.” — Main effect of anticipated teammate and interaction on flexibility

## c. The estimates mapped to the estimands

### e1 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Impression management, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 1, col Independent Mean / AI-Assisted Mean, row Impression Management | ANOVA main effect of ideation condition |  | 4.39 | 1.26 |  | 4.3 | 1.37 |  |  |  |  |  |  |  | 0.521 |  | F (1, 208) = .413 |  | p. 9 ✓ “Impression Management \| 4.39 \| 1.26 \| 4.30 \| 1.37” | p. 6 ✓ “The main effect of ideation condition on participants ' impression management was not significant, F (1, 208) = .413, η2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η2 = .003, p = .417.” |

*Why est_1 is the main estimate:* This is the only estimate reported for this estimand.

### e2 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Impression management, for Anticipated human vs. AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | text | ANOVA interaction between ideation condition and anticipated teammate |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.417 |  | F (1, 208) = .662 |  | p. 6 ✓ “nor was the interaction between the two factors, F (1, 208) = .662, η2 = .003, p = .417.” |  |

*Why est_2 is the main estimate:* This is the only estimate reported for this estimand.

### e3 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Quantity of ideas, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 1, col Independent Mean / AI-Assisted Mean, row Quantity | ANOVA main effect of ideation condition |  | 13.24 | 5.8 |  | 11.69 | 7.0 |  |  |  |  |  |  |  | 0.043 |  | F (1, 208) = 4.14 |  | p. 9 ✓ “Quantity \| 13.24* \| 5.8 \| 11.69* \| 7.00” | p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” |

*Why est_3 is the main estimate:* This is the only estimate reported for this estimand.

### e4 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Quantity of ideas, for Anticipated human vs. AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | ANOVA interaction between ideation condition and anticipated teammate |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.217 |  | F (1, 208) = 1.53 |  | p. 6 ✓ “However, the main effect of anticipated teammate was not significant F (1, 208) = .010, η2 = .000, p = .919, nor was the interaction between the two factors, F (1, 208) = 1.53, η2 = .007, p = .217.” |  |

*Why est_4 is the main estimate:* This is the only estimate reported for this estimand.

### e5 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Originality of ideas, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 1, col Independent Mean / AI-Assisted Mean, row Quality – Originality | ANOVA main effect of ideation condition |  | 2.99 | 0.47 |  | 3.34 | 0.56 |  |  |  |  |  |  |  |  | < .001 | F (1, 208) = 16.78 |  | p. 9 ✓ “Quality – Originality \| 2.99*** \| .47 \| 3.34*** \| .56” | p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η2 = .075, p < .001, indicating that participants who received AI assistance generated more original ideas than those who worked independently.” |

*Why est_5 is the main estimate:* This is the only estimate reported for this estimand.

### e6 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated human vs. AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | text | ANOVA interaction between ideation condition and anticipated teammate |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.006 |  | F (1, 208) = 7.61 |  | p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F (1, 208) = 7.61, η2 = .035, p = .006.” |  |

*Why est_6 is the main estimate:* This is the only estimate reported for this estimand.

### e7 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | text | ANOVA simple effect comparison |  | 2.99 | 0.47 |  | 3.49 | 0.59 |  |  |  | mean_difference |  |  | [0.32, 0.68] |  | < .001 | F (1, 135) = 29.94 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation (M = 2.99, SD = .47), F (1, 135) = 29.94, η2 = .182; p < .001, 95% CI [.32, .68].” |  |

*Why est_7 is the main estimate:* This is the only estimate reported for this estimand.

### e8 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Originality of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | text | ANOVA simple effect comparison |  | 2.99 | 0.48 |  | 3.09 | 0.43 |  |  |  |  |  |  |  | 0.36 |  | F (1, 73) = .87 |  | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently (M = 2.99, SD = .48), F (1, 73) = .87, η2 = .012; p = .36.” |  |

*Why est_8 is the main estimate:* This is the only estimate reported for this estimand.

### e9 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 1, col Independent Mean / AI-Assisted Mean, row Quality – Feasibility | ANOVA main effect of ideation condition |  | 3.43 | 0.56 |  | 3.37 | 0.7 |  |  |  |  |  |  |  | 0.101 |  | F (1, 208) = 2.71 |  | p. 9 ✓ “Quality – Feasibility \| 3.43 \| .56 \| 3.37 \| .70” | p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η2 = .013, p = .101.” |

*Why est_9 is the main estimate:* This is the only estimate reported for this estimand.

### e10 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated human vs. AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | text | ANOVA interaction between ideation condition and anticipated teammate |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 |  | F (1, 208) = 10.80 |  | p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F (1, 208) = 10.80, η2 = .049, p = .001.” |  |

*Why est_10 is the main estimate:* This is the only estimate reported for this estimand.

### e11 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | text | ANOVA simple effect comparison |  | 3.37 | 0.59 |  | 3.51 | 0.66 |  |  |  |  |  |  |  | 0.176 |  | F (1, 135) = 1.85 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently (M = 3.37, SD = .59), F (1, 135) = 1.85, η2 = .014; p = .176.” |  |

*Why est_11 is the main estimate:* This is the only estimate reported for this estimand.

### e12 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | text | ANOVA simple effect comparison |  | 3.54 | 0.49 |  | 3.1 | 0.7 |  |  |  | mean_difference |  |  |  | 0.002 |  | F (1, 73) = 9.94 |  | p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation (M = 3.54, SD = .49), F (1, 73) = 9.94, η2 = .120; p = .002, 95% CI [   .72,   .16].” |  |

*Why est_12 is the main estimate:* This is the only estimate reported for this estimand.

### e13 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Fun of ideas, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 1, col Independent Mean / AI-Assisted Mean, row Quality – Fun | ANOVA main effect of ideation condition |  | 3.18 | 0.56 |  | 3.44 | 0.73 |  |  |  |  |  |  |  | 0.041 |  | F (1, 208) = 4.23 |  | p. 9 ✓ “Quality – Fun \| 3.18* \| .56 \| 3.44* \| .73” | p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η2 = .020, p = .041, indicating that participants who received AI assistance generated ideas that are more fun than those worked independently.” |

*Why est_13 is the main estimate:* This is the only estimate reported for this estimand.

### e14 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated human vs. AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | text | ANOVA interaction between ideation condition and anticipated teammate |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.002 |  | F (1, 208) = 9.58 |  | p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F (1, 208) = 9.58, η2 = .044, p = .002.” |  |

*Why est_14 is the main estimate:* This is the only estimate reported for this estimand.

### e15 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | text | ANOVA simple effect comparison |  | 3.23 | 0.58 |  | 3.68 | 0.69 |  |  |  | mean_difference |  |  | [0.24, 0.67] |  | < .001 | F (1, 135) = 17.25 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation (M = 3.23, SD = .58), F (1, 135) = 17.25, η2 = .113; p < .001, 95% CI [.24, .67].” |  |

*Why est_15 is the main estimate:* This is the only estimate reported for this estimand.

### e16 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Fun of ideas, for Anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | text | ANOVA simple effect comparison |  | 3.1 | 0.52 |  | 3.01 | 0.59 |  |  |  |  |  |  |  | 0.48 |  | F (1, 73) = .50 |  | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently (M = 3.10, SD = .52), F (1, 73) = .50, η2 = .007; p = .48.” |  |

*Why est_16 is the main estimate:* This is the only estimate reported for this estimand.

### e17 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Flexibility of ideas, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 1, col Independent Mean / AI-Assisted Mean, row Flexibility | ANOVA main effect of ideation condition |  | 6.66 | 1.95 |  | 6.06 | 2.22 |  |  |  |  |  |  |  | 0.026 |  | F (1, 208) = 5.05 |  | p. 9 ✓ “Flexibility \| 6.66* \| 1.95 \| 6.06* \| 2.22” | p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η2 = .024, p = .026, indicating that participants who generated ideas independently produced greater variability in idea categories compared to those who received AI assistance.” |

*Why est_17 is the main estimate:* This is the only estimate reported for this estimand.

### e18 — In Student Orientation Brainstorming, AI-assisted ideation versus Independent ideation on Flexibility of ideas, for Anticipated human vs. AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | text | ANOVA interaction between ideation condition and anticipated teammate |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.421 |  | F (1, 208) = .65 |  | p. 7 ✓ “and the interaction between the two factors, F (1, 208) = .65, η2 = .003, p = .421, were not significant.” |  |

*Why est_18 is the main estimate:* This is the only estimate reported for this estimand.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Columns 'Human Mean', 'Human SD', 'AI Mean', 'AI SD': Main effect of anticipated teammate (Human vs. AI) across outcomes.
- Table 2, Entire table: Sample means, standard deviations, and Pearson correlation matrix for continuous variables.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "lab_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null (p. 8 ✓) |
| period_start_month | null |
| period_end_year | null (p. 8 ✓) |
| period_end_month | null |
| sample_size | 212 (p. 4 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Student Orientation Brainstorming" |
| task_label | "ideation" (p. 4 ✓) |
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
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 106 (p. 4 ✓) |
| arm_description | "Brainstormed independently." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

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
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 106 (p. 4 ✓) |
| arm_description | "Used Microsoft Co-pilot (Auto mode) to support idea generation." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Co-pilot (Auto mode)" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 36 result row(s) (18 reference-arm rows, 36 marked main). Quotes found: 100/100.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Impression management | Full sample |  | reference | ✓ |  | 4.39 | 1.26 |  |  |  | Table 1, col Independent Mean / AI-Assisted Mean, row Impression Management |
| T1 | T1 | C | Impression management | Full sample |  | main | ✓ |  | 4.3 | 1.37 |  |  | 0.521 | Table 1, col Independent Mean / AI-Assisted Mean, row Impression Management |
| T1 | C |  | Impression management | Anticipated human vs. AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Impression management | Anticipated human vs. AI teammate |  | main | ✓ |  |  |  |  |  | 0.417 | text |
| T1 | C |  | Quantity of ideas | Full sample |  | reference | ✓ |  | 13.24 | 5.8 |  |  |  | Table 1, col Independent Mean / AI-Assisted Mean, row Quantity |
| T1 | T1 | C | Quantity of ideas | Full sample |  | main | ✓ |  | 11.69 | 7.0 |  |  | 0.043 | Table 1, col Independent Mean / AI-Assisted Mean, row Quantity |
| T1 | C |  | Quantity of ideas | Anticipated human vs. AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Quantity of ideas | Anticipated human vs. AI teammate |  | main | ✓ |  |  |  |  |  | 0.217 | text |
| T1 | C |  | Originality of ideas | Full sample |  | reference | ✓ |  | 2.99 | 0.47 |  |  |  | Table 1, col Independent Mean / AI-Assisted Mean, row Quality – Originality |
| T1 | T1 | C | Originality of ideas | Full sample |  | main | ✓ |  | 3.34 | 0.56 |  |  | < .001 | Table 1, col Independent Mean / AI-Assisted Mean, row Quality – Originality |
| T1 | C |  | Originality of ideas | Anticipated human vs. AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Originality of ideas | Anticipated human vs. AI teammate |  | main | ✓ |  |  |  |  |  | 0.006 | text |
| T1 | C |  | Originality of ideas | Anticipated human teammate |  | reference | ✓ |  | 2.99 | 0.47 |  |  |  | text |
| T1 | T1 | C | Originality of ideas | Anticipated human teammate |  | main | ✓ |  | 3.49 | 0.59 |  |  | < .001 | text |
| T1 | C |  | Originality of ideas | Anticipated AI teammate |  | reference | ✓ |  | 2.99 | 0.48 |  |  |  | text |
| T1 | T1 | C | Originality of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.09 | 0.43 |  |  | 0.36 | text |
| T1 | C |  | Feasibility of ideas | Full sample |  | reference | ✓ |  | 3.43 | 0.56 |  |  |  | Table 1, col Independent Mean / AI-Assisted Mean, row Quality – Feasibility |
| T1 | T1 | C | Feasibility of ideas | Full sample |  | main | ✓ |  | 3.37 | 0.7 |  |  | 0.101 | Table 1, col Independent Mean / AI-Assisted Mean, row Quality – Feasibility |
| T1 | C |  | Feasibility of ideas | Anticipated human vs. AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Feasibility of ideas | Anticipated human vs. AI teammate |  | main | ✓ |  |  |  |  |  | 0.001 | text |
| T1 | C |  | Feasibility of ideas | Anticipated human teammate |  | reference | ✓ |  | 3.37 | 0.59 |  |  |  | text |
| T1 | T1 | C | Feasibility of ideas | Anticipated human teammate |  | main | ✓ |  | 3.51 | 0.66 |  |  | 0.176 | text |
| T1 | C |  | Feasibility of ideas | Anticipated AI teammate |  | reference | ✓ |  | 3.54 | 0.49 |  |  |  | text |
| T1 | T1 | C | Feasibility of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.1 | 0.7 |  |  | 0.002 | text |
| T1 | C |  | Fun of ideas | Full sample |  | reference | ✓ |  | 3.18 | 0.56 |  |  |  | Table 1, col Independent Mean / AI-Assisted Mean, row Quality – Fun |
| T1 | T1 | C | Fun of ideas | Full sample |  | main | ✓ |  | 3.44 | 0.73 |  |  | 0.041 | Table 1, col Independent Mean / AI-Assisted Mean, row Quality – Fun |
| T1 | C |  | Fun of ideas | Anticipated human vs. AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Fun of ideas | Anticipated human vs. AI teammate |  | main | ✓ |  |  |  |  |  | 0.002 | text |
| T1 | C |  | Fun of ideas | Anticipated human teammate |  | reference | ✓ |  | 3.23 | 0.58 |  |  |  | text |
| T1 | T1 | C | Fun of ideas | Anticipated human teammate |  | main | ✓ |  | 3.68 | 0.69 |  |  | < .001 | text |
| T1 | C |  | Fun of ideas | Anticipated AI teammate |  | reference | ✓ |  | 3.1 | 0.52 |  |  |  | text |
| T1 | T1 | C | Fun of ideas | Anticipated AI teammate |  | main | ✓ |  | 3.01 | 0.59 |  |  | 0.48 | text |
| T1 | C |  | Flexibility of ideas | Full sample |  | reference | ✓ |  | 6.66 | 1.95 |  |  |  | Table 1, col Independent Mean / AI-Assisted Mean, row Flexibility |
| T1 | T1 | C | Flexibility of ideas | Full sample |  | main | ✓ |  | 6.06 | 2.22 |  |  | 0.026 | Table 1, col Independent Mean / AI-Assisted Mean, row Flexibility |
| T1 | C |  | Flexibility of ideas | Anticipated human vs. AI teammate |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Flexibility of ideas | Anticipated human vs. AI teammate |  | main | ✓ |  |  |  |  |  | 0.421 | text |

### Checks: 2 failing, 12 warnings

- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 106 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 106 does not appear in its quote
- **warn** `estimates[est_1]` number_not_in_source_row: p_value = 0.521 is not in the cited row “Impression Management” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: p_value = 0.043 is not in the cited row “Quantity” nor its SE row
- **warn** `estimates[est_9]` number_not_in_source_row: p_value = 0.101 is not in the cited row “Quality – Feasibility” nor its SE row
- **warn** `estimates[est_13]` number_not_in_source_row: p_value = 0.041 is not in the cited row “Quality – Fun” nor its SE row
- **warn** `estimates[est_17]` number_not_in_source_row: p_value = 0.026 is not in the cited row “Flexibility” nor its SE row
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Independent SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[3]` exhibit_column_unreferenced: column “AI-Assisted Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “AI-Assisted SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[5]` exhibit_column_unreferenced: column “Human Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[6]` exhibit_column_unreferenced: column “Human SD” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[7]` exhibit_column_unreferenced: column “AI Mean” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[8]` exhibit_column_unreferenced: column “AI SD” of Table 1 is never cited although the panel is in use
