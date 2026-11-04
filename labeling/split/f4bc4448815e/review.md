# Split extraction, a trial — Who performs better? Exploring the role of generative AI in creativity and brainstorming (f4bc4448815e)

Four passes run 2026-11-04 05:37 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 105,538 input and 69,551 output tokens, about $1.05. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Idea generation for SOAR program | Participants completed a 10-minute brainstorming task to generate ideas to improve the university's Student Orientation, Advising, and Registration (SOAR) program. | 212 undergraduate students | p. 4 ✓ “Participants were asked to complete a 10-min context specific brainstorming task aimed at generating ideas to improve the university's Student Orientation, Advising, and Registration (SOAR) program.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Independent ideation | Participants brainstormed alone. | Undergraduate students |  |  | p. 4 ✓ “In the independent ideation condition, participants brainstormed alone.” |
| T1 | T1 |  |  | AI-assisted ideation | Participants used Microsoft Co-pilot (Auto mode) as an assisting tool to ask questions and get suggestions for generating ideas. | Undergraduate students |  |  | p. 4 ✓ “In the AI-assisted condition, participants used Microsoft Co-pilot (Auto mode), a university-licensed generative AI system, to support their idea generation.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Quantity of ideas | ideas | up | performance | output_count | productivity_time | worker | The total number of unique ideas typed by participants. | p. 5 ✓ “The total number of unique ideas typed by participants in the Word document was taken as quantity of ideas.” |
| O2 | Originality of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a five-point scale for novelty and uniqueness. | p. 5 ✓ “Ideas were assessed on three dimensions: 1). originality, representing the novelty and uniqueness of the idea” |
| O3 | Feasibility of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a five-point scale for ease of implementation. | p. 5 ✓ “2). feasibility, referring to the ease of implementation of the idea;” |
| O4 | Fun of ideas | 1-5 scale | up | performance | rating | productivity_quality | output | Rated by trained coders on a five-point scale for perceived enjoyability. | p. 5 ✓ “3). fun, representing the perceived enjoyability of the idea.” |
| O5 | Flexibility of ideas | categories | up | performance | other | output_diversity | worker | Count of distinct idea categories produced by each participant. | p. 5 ✓ “Idea flexibility was assessed by counting the number of distinct idea categories produced by each participant, reflecting the diversity of their idea pool.” |
| O6 | Impression management | 1-7 scale | up | subjective |  | secondary_outcome | worker | Self-reported pre-interaction concerns on five items, averaged. | p. 5 ✓ “Responses on these five items were averaged to present participants' impression management score during the individual idea generation phase” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Quantity of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition was significant, F(1, 208) = 4.14, η2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” |
| E2 | T1 | T1 vs C | O1 | full sample |  | interaction | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Quantity of ideas, for full sample. | p. 6 ✓ “However, the main effect of anticipated teammate was not significant F(1, 208) = .010, η2 = .000, p = .919, nor was the interaction between the two factors, F(1, 208) = 1.53, η2 = .007, p = .217.” |
| E3 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Originality of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F(1, 208) = 16.78, η2 = .075, p < .001, indicating that participants who received AI assistance generated more original ideas than those who worked independently.” |
| E4 | T1 | T1 vs C | O2 | full sample |  | interaction | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Originality of ideas, for full sample. | p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F(1, 208) = 7.61, η2 = .035, p = .006.” |
| E5 | T1 | T1 vs C | O2 | anticipated human teammate |  | ai_vs_no_ai | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Originality of ideas, for anticipated human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation (M = 2.99, SD = .47)” |
| E6 | T1 | T1 vs C | O2 | anticipated AI teammate |  | ai_vs_no_ai | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Originality of ideas, for anticipated AI teammate. | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently” |
| E7 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F(1, 208) = 2.71, η2 = .013, p = .101.” |
| E8 | T1 | T1 vs C | O3 | full sample |  | interaction | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for full sample. | p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F(1, 208) = 10.80, η2 = .049, p = .001.” |
| E9 | T1 | T1 vs C | O3 | anticipated human teammate |  | ai_vs_no_ai | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for anticipated human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently (M = 3.37, SD = .59)” |
| E10 | T1 | T1 vs C | O3 | anticipated AI teammate |  | ai_vs_no_ai | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for anticipated AI teammate. | p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation (M = 3.54, SD = .49)” |
| E11 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Fun of ideas, for full sample. | p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F(1, 208) = 4.23, η2 = .020, p = .041, indicating that participants who received AI assistance generated ideas that are more fun than those worked independently.” |
| E12 | T1 | T1 vs C | O4 | full sample |  | interaction | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Fun of ideas, for full sample. | p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F(1, 208) = 9.58, η2 = .044, p = .002.” |
| E13 | T1 | T1 vs C | O4 | anticipated human teammate |  | ai_vs_no_ai | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Fun of ideas, for anticipated human teammate. | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation” |
| E14 | T1 | T1 vs C | O4 | anticipated AI teammate |  | ai_vs_no_ai | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Fun of ideas, for anticipated AI teammate. | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently (M = 3.10, SD = .52)” |
| E15 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Flexibility of ideas, for full sample. | p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F(1, 208) = 5.05, η2 = .024, p = .026, indicating that participants who generated ideas independently produced greater variability in idea categories compared to those who received AI assistance.” |
| E16 | T1 | T1 vs C | O5 | full sample |  | interaction | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Flexibility of ideas, for full sample. | p. 7 ✓ “However, the main effect of anticipated teammate F(1, 208) = .442, η2 = .002, p = .517, and the interaction between the two factors, F(1, 208) = .65, η2 = .003, p = .421, were not significant.” |
| E17 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Impression management, for full sample. | p. 6 ✓ “The main effect of ideation condition on participants’ impression management was not significant, F(1, 208) = .413, η2 = .002, p = .521” |
| E18 | T1 | T1 vs C | O6 | full sample |  | interaction | itt |  | In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Impression management, for full sample. | p. 6 ✓ “nor was the interaction between the two factors, F(1, 208) = .662, η2 = .003, p = .417.” |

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

Flowchart representing the experimental workflow; no numerical results or arm estimates are printed.

### Numbers stated in the text

- p. 1 ✓ “In organizations, over half of employees report frequent AI use at work and even outside the workplace ( McKinsey & Company, 2023 ; Vuong, 2026 ), suggesting a trend of increasing adaptation and incorporation of GenAI in the workplace.” — Employees reporting frequent AI use.
- p. 4 ✓ “A priori power analysis indicated that a sample of N = 128 would be sufficient to detect a small-to-medium effect size ( f = .25) with 80% power.” — A priori power analysis.
- p. 4 ✓ “Although the distribution of participants across conditions was uneven due to the study being nested within a larger project, the final sample of N = 212 participants yield an estimated post-hoc power of 95%, indicating adequate sensitivity to detect effects of the targeted magnitude.” — Final sample size and post-hoc power.
- p. 4 ✓ “Participants were randomly assigned to one of the four conditions (Independent/Anticipated human teammate = 69; AI-assisted/Anticipated human teammate = 68; Independent/Anticipated AI teammate = 37; AI-assisted/Anticipated AI teammate = 38).” — Participant distribution across conditions.
- p. 4 ✓ “A total of 224 participants were recruited for this in-person lab experiment at a large public university in the Midwestern United States.” — Number of participants recruited.
- p. 4 ✓ “Ten participants failed the condition-check items assessing whether they correctly identified their anticipated partner or if they received the AI assistance and were, therefore, excluded from the analyses.” — Number of participants excluded for failing condition checks.
- p. 4 ✓ “Two participants were also excluded from the study: one due to a facilitator error in failing to provide the required written handout, and the other due to a language barrier that made it difficult for the participant to clearly articulate her ideas in writing.” — Number of participants excluded due to other issues.
- p. 4 ✓ “The final sample consisted of 212 undergraduate students (75.5% female, 23.6% male, .9% other).” — Final sample size and gender breakdown.
- p. 4 ✓ “Participants ’ average age was 20.02 ( SD = 1.67); 69.3% White, 4.2% Black, 23.1% Asian, 1.9% American Indian; .5% Pacific Islander, and 3.8% preferred not to answer.” — Age and racial demographics of participants.
- p. 4 ✓ “In addition, participants could receive a $20 gift card if they were in the top 25% of task performance.” — Monetary reward for top task performance.
- p. 4 ✓ “Participants were asked to complete a 10-min context specific brainstorming task aimed at generating ideas to improve the university's Student Orientation, Advising, and Registration (SOAR) program.” — Duration of the brainstorming task.
- p. 5 ✓ “After obtaining informed consent, participants watched a brief 2-min video demonstrating traditional group brainstorming techniques developed by IDEO.” — Duration of the brainstorming video.
- p. 5 ✓ “A pilot test using an 8-min individual ideation session on the same task revealed that the duration was insufficient, particularly in the AI-assisted condition, as participants needed additional time to type and wait for the responses.” — Duration of the pilot test individual ideation session.
- p. 5 ✓ “Hence, the individual idea generation phase was extended to 10 min in the experiment.” — Extended duration of the individual idea generation phase.
- p. 5 ✓ “Each coder rated each dimension on a five-point scale ranging from 1 ( poor ) to 5 ( excellent ).” — Scale used to rate idea dimensions.
- p. 5 ✓ “During the first period, four trained coders jointly coded approximately 16% of the ideas to establish interrater reliability.” — Coders and percentage of ideas jointly coded in the first period.
- p. 5 ✓ “The interclass correlation coefficient (ICCs) were .76 for originality, .70 for feasibility, and .71 for fun, all exceeding the commonly accepted .70 threshold, indicating strong reliability across the three quality dimensions.” — ICC scores for originality, feasibility, and fun.
- p. 5 ✓ “To re-establish reliability, the new coder and the continuing coder independently coded approximately 20% of the ideas, yielding acceptable intercoder reliability with ICCs = .84, .78, and .75 respectively for originality, feasibility, and fun.” — Percentage of ideas independently coded in the second period and their ICC scores.
- p. 5 ✓ “The team first generated preliminary notes on recurring idea types, then through discussion, refined these observations into a comprehensive set of thirteen mutually exclusive categories that captured the full range of responses without imposing overly narrow distinctions.” — Number of mutually exclusive idea categories.
- p. 5 ✓ “After the coding scheme was finalized, trained coders jointly coded ideas from 15 participants to establish consistency, so any discrepancies were discussed and resolved through consensus.” — Number of participants whose ideas were jointly coded.
- p. 5 ✓ “Participants' perception of their impression management during the task was measured using eleven items adapted from Wayne and Ferris (1990) .” — Number of items measuring impression management.
- p. 5 ✓ “All items were rated on a 7-point Likert scale (from 1 = strongly disagree to 7 = strongly agree ).” — Scale used for rating items.
- p. 5 ✓ “Although eleven items were included in the full questionnaire, six of them focused specifically on behaviors occurring during or after the interaction with the partner.” — Number of items focusing on specific behaviors.
- p. 5 ✓ “Because the present study aimed to assess impression management during the individual idea generation phase, five items most appropriate for capturing pre-interaction impression management were used for this study.” — Number of items capturing pre-interaction impression management.
- p. 5 ✓ “Responses on these five items were averaged to present participants' impression management score during the individual idea generation phase (Cronbach's alpha = .75).” — Cronbach's alpha for impression management score.
- p. 6 ✓ “The main effect of ideation condition on participants ’ impression management was not significant, F (1, 208) = .413, η 2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η 2 = .003, p = .417.” — Main effect and interaction of ideation condition on impression management.
- p. 6 ✓ “In contrast, there was a significant main effect of anticipated teammate, F (1, 208) = 93.85, η 2 = .311, p < .001, such that participants who anticipated collaborating with a human partner reported higher levels of impression management concerns than those anticipating an AI partner.” — Main effect of anticipated teammate on impression management.
- p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η 2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” — Main effect of ideation condition on quantity of ideas.
- p. 6 ✓ “However, the main effect of anticipated teammate was not significant F (1, 208) = .010, η 2 = .000, p = .919, nor was the interaction between the two factors, F (1, 208) = 1.53, η 2 = .007, p = .217.” — Main effect of anticipated teammate and interaction on quantity of ideas.
- p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η 2 = .075, p < .001, indicating that participants who received AI assistance generated more original ideas than those who worked independently.” — Main effect of ideation condition on originality of ideas.
- p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 7.47, η 2 = .035, p = .007 was significant.” — Main effect of anticipated teammate on originality of ideas.
- p. 6 ✓ “Additionally, the interaction between ideation condition and the anticipated teammate was significant, F (1, 208) = 7.61, η 2 = .035, p = .006.” — Interaction effect on originality of ideas.
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation (M = 2.99, SD = .47), F (1, 135) = 29.94, η 2 = .182; p < .001, 95% CI [.32, .68].” — Simple effects on originality for anticipated human teammate.
- p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently (M = 2.99, SD = .48), F (1, 73) = .87, η 2 = .012; p = .36.” — Simple effects on originality for anticipated AI teammate.
- p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η 2 = .013, p = .101.” — Main effect of ideation condition on feasibility of ideas.
- p. 6 ✓ “The main effect of anticipated teammate F (1, 208) = 1.67, η 2 = .008, p = .197 was also not significant, which also fail to provide support for the feasibility component of the quality prediction in Hypothesis 2 .” — Main effect of anticipated teammate on feasibility of ideas.
- p. 6 ✓ “However, there was a significant interaction effect between the ideation condition and anticipated teammate, F (1, 208) = 10.80, η 2 = .049, p = .001.” — Interaction effect on feasibility of ideas.
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently (M = 3.37, SD = .59), F (1, 135) = 1.85, η 2 = .014; p = .176.” — Simple effects on feasibility for anticipated human teammate.
- p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation (M = 3.54, SD = .49), F (1, 73) = 9.94, η 2 = .120; p = .002, 95% CI [   .72,   .16].” — Simple effects on feasibility for anticipated AI teammate.
- p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η 2 = .020, p = .041, indicating that participants who received AI assistance generated ideas that are more fun than those worked independently.” — Main effect of ideation condition on fun of ideas.
- p. 6 ✓ “Additionally, the main effect of anticipated teammate F (1, 208) = 20.07, η 2 = .088, p < .001 was significant, suggesting those who anticipating a human partner produced ideas that are more interesting and enjoyable compared to those anticipating an AI teammate.” — Main effect of anticipated teammate on fun of ideas.
- p. 6 ✓ “Moreover, a significant interaction emerged between ideation condition and anticipated teammate, F (1, 208) = 9.58, η 2 = .044, p = .002.” — Interaction effect on fun of ideas.
- p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation (M = 3.23, SD = .58), F (1, 135) = 17.25, η 2 = .113; p < .001, 95% CI [.24, .67].” — Simple effects on fun for anticipated human teammate.
- p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently (M = 3.10, SD = .52), F (1, 73) = .50, η 2 = .007; p = .48.” — Simple effects on fun for anticipated AI teammate.
- p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η 2 = .024, p = .026, indicating that participants who generated ideas independently produced greater variability in idea categories compared to those who received AI assistance.” — Main effect of ideation condition on flexibility of ideas.
- p. 7 ✓ “However, the main effect of anticipated teammate F (1, 208) = .442, η 2 = .002, p = .517, and the interaction between the two factors, F (1, 208) = .65, η 2 = .003, p = .421, were not significant.” — Main effect of anticipated teammate and interaction on flexibility of ideas.

## c. The estimates mapped to the estimands

### E1 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Quantity of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1 | supporting | Table 1, col Independent Mean, AI-Assisted Mean, row Quantity | Raw means |  | 13.24 | 5.8 |  | 11.69 | 7.0 |  |  |  |  |  |  |  |  | * |  |  | p. 9 ✓ “Quantity \| 13.24* \| 5.8 \| 11.69* \| 7.00 \| 12.50 \| 6.80 \| 12.39 \| 6.46” |  |
| est_1_2 | main | text | ANOVA main effect of ideation condition |  |  |  |  |  |  | 212 |  | 0.02 | other | η2 |  |  | 0.043 |  | F (1, 208) = 4.14 |  | p. 6 ✓ “The main effect of ideation condition was significant, F (1, 208) = 4.14, η 2 = .020, p = .043, indicating that participants who generated ideas independently produced significantly more ideas than those using AI assistance.” |  |

*Why est_1_2 is the main estimate:* The authors use this ANOVA main effect as the formal test of the hypothesis.

### E2 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Quantity of ideas, for full sample.

*No estimate mapped.*

### E3 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Originality of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_1 | supporting | Table 1, col Independent Mean, AI-Assisted Mean, row Quality – Originality | Raw means |  | 2.99 | 0.47 |  | 3.34 | 0.56 |  |  |  |  |  |  |  |  | *** |  |  | p. 9 ✓ “Quality – Originality \| 2.99*** \| .47 \| 3.34*** \| .56 \| 3.24** \| .59 \| 3.04** \| .45” |  |
| est_3_2 | main | text | ANOVA main effect of ideation condition |  |  |  |  |  |  | 212 |  | 0.075 | other | η2 |  |  |  | < .001 | F (1, 208) = 16.78 |  | p. 6 ✓ “The main effect of ideation condition on originality of ideas generated was significant, F (1, 208) = 16.78, η 2 = .075, p < .001, indicating that participants who received AI assistance generated more original ideas than those who worked independently.” |  |

*Why est_3_2 is the main estimate:* The authors use this ANOVA main effect as the formal test of the hypothesis.

### E4 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Originality of ideas, for full sample.

*No estimate mapped.*

### E5 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Originality of ideas, for anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 2.99 | 0.47 |  | 3.49 | 0.59 | 137 |  | 0.182 | other | η2 |  | [0.32, 0.68] |  | < .001 | F (1, 135) = 29.94 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in originality for AI-assisted ideation with substantially higher originality (M = 3.49, SD = .59) compared to independent ideation (M = 2.99, SD = .47), F (1, 135) = 29.94, η 2 = .182; p < .001, 95% CI [.32, .68].” |  |

*Why est_5_1 is the main estimate:* This simple effect test is the sole explicit estimate provided for this subgroup.

### E6 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Originality of ideas, for anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 2.99 | 0.48 |  | 3.09 | 0.43 | 75 |  | 0.012 | other | η2 |  |  | 0.36 |  | F (1, 73) = .87 |  | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of originality for those who received the AI assistance (M = 3.09, SD = .43) compared to those who worked independently (M = 2.99, SD = .48), F (1, 73) = .87, η 2 = .012; p = .36.” |  |

*Why est_6_1 is the main estimate:* This simple effect test is the sole explicit estimate provided for this subgroup.

### E7 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1 | supporting | Table 1, col Independent Mean, AI-Assisted Mean, row Quality – Feasibility | Raw means |  | 3.43 | 0.56 |  | 3.37 | 0.7 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Quality – Feasibility \| 3.43 \| .56 \| 3.37 \| .70 \| 3.44 \| .63 \| 3.32 \| .64” |  |
| est_7_2 | main | text | ANOVA main effect of ideation condition |  |  |  |  |  |  | 212 |  | 0.013 | other | η2 |  |  | 0.101 |  | F (1, 208) = 2.71 |  | p. 6 ✓ “The main effect of ideation condition on feasibility of ideas generated was not significant, F (1, 208) = 2.71, η 2 = .013, p = .101.” |  |

*Why est_7_2 is the main estimate:* The authors use this ANOVA main effect as the formal test of the hypothesis.

### E8 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for full sample.

*No estimate mapped.*

### E9 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 3.37 | 0.59 |  | 3.51 | 0.66 | 137 |  | 0.014 | other | η2 |  |  | 0.176 |  | F (1, 135) = 1.85 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was no significant difference in levels of feasibility for those who received the AI assistance (M = 3.51, SD = .66) compared to those who worked independently (M = 3.37, SD = .59), F (1, 135) = 1.85, η 2 = .014; p = .176.” |  |

*Why est_9_1 is the main estimate:* This simple effect test is the sole explicit estimate provided for this subgroup.

### E10 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Feasibility of ideas, for anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 3.54 | 0.49 |  | 3.1 | 0.7 | 75 |  | 0.12 | other | η2 |  |  | 0.002 |  | F (1, 73) = 9.94 |  | p. 6 ✓ “In contrast, when participants anticipated an AI teammate, AI-assisted ideation resulted in significantly lower feasibility (M = 3.10, SD = .70) compared to independent ideation (M = 3.54, SD = .49), F (1, 73) = 9.94, η 2 = .120; p = .002, 95% CI [   .72,   .16].” |  |

*Why est_10_1 is the main estimate:* This simple effect test is the sole explicit estimate provided for this subgroup.

### E11 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Fun of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_1 | supporting | Table 1, col Independent Mean, AI-Assisted Mean, row Quality – Fun | Raw means |  | 3.18 | 0.56 |  | 3.44 | 0.73 |  |  |  |  |  |  |  |  | * |  |  | p. 9 ✓ “Quality – Fun \| 3.18* \| .56 \| 3.44* \| .73 \| 3.45*** \| .67 \| 3.06*** \| .56” |  |
| est_11_2 | main | text | ANOVA main effect of ideation condition |  |  |  |  |  |  | 212 |  | 0.02 | other | η2 |  |  | 0.041 |  | F (1, 208) = 4.23 |  | p. 6 ✓ “The main effect of ideation condition on overall fun and enjoyableness of ideas generated was significant, F (1, 208) = 4.23, η 2 = .020, p = .041, indicating that participants who received AI assistance generated ideas that are more fun than those worked independently.” |  |

*Why est_11_2 is the main estimate:* The authors use this ANOVA main effect as the formal test of the hypothesis.

### E12 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Fun of ideas, for full sample.

*No estimate mapped.*

### E13 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Fun of ideas, for anticipated human teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 3.23 | 0.58 |  | 3.68 | 0.69 | 137 |  | 0.113 | other | η2 |  | [0.24, 0.67] |  | < .001 | F (1, 135) = 17.25 |  | p. 6 ✓ “Bonferroni-adjusted simple effects comparisons showed that, when participants anticipated a human teammate, there was a significant difference in idea enjoyableness for AI-assisted ideation which led to substantially higher score (M = 3.68, SD = .69) compared to independent ideation (M = 3.23, SD = .58), F (1, 135) = 17.25, η 2 = .113; p < .001, 95% CI [.24, .67].” |  |

*Why est_13_1 is the main estimate:* This simple effect test is the sole explicit estimate provided for this subgroup.

### E14 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Fun of ideas, for anticipated AI teammate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_1 | main | text | Bonferroni-adjusted simple effects comparison |  | 3.1 | 0.52 |  | 3.01 | 0.59 | 75 |  | 0.007 | other | η2 |  |  | 0.48 |  | F (1, 73) = .50 |  | p. 6 ✓ “However, when participants anticipated an AI teammate, there was no significant difference in levels of fun for those who received the AI assistance (M = 3.01, SD = .59) compared to those who worked independently (M = 3.10, SD = .52), F (1, 73) = .50, η 2 = .007; p = .48.” |  |

*Why est_14_1 is the main estimate:* This simple effect test is the sole explicit estimate provided for this subgroup.

### E15 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Flexibility of ideas, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_1 | supporting | Table 1, col Independent Mean, AI-Assisted Mean, row Flexibility | Raw means |  | 6.66 | 1.95 |  | 6.06 | 2.22 |  |  |  |  |  |  |  |  | * |  |  | p. 9 ✓ “Flexibility \| 6.66* \| 1.95 \| 6.06* \| 2.22 \| 6.29 \| 2.17 \| 6.48 \| 2.00” |  |
| est_15_2 | main | text | ANOVA main effect of ideation condition |  |  |  |  |  |  | 212 |  | 0.024 | other | η2 |  |  | 0.026 |  | F (1, 208) = 5.05 |  | p. 7 ✓ “The main effect of ideation condition on the flexibility of ideas generated was significant, F (1, 208) = 5.05, η 2 = .024, p = .026, indicating that participants who generated ideas independently produced greater variability in idea categories compared to those who received AI assistance.” |  |

*Why est_15_2 is the main estimate:* The authors use this ANOVA main effect as the formal test of the hypothesis.

### E16 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Flexibility of ideas, for full sample.

*No estimate mapped.*

### E17 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Impression management, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_1 | supporting | Table 1, col Independent Mean, AI-Assisted Mean, row Impression Management | Raw means |  | 4.39 | 1.26 |  | 4.3 | 1.37 |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Impression Management \| 4.39 \| 1.26 \| 4.30 \| 1.37 \| 4.75*** \| 1.09 \| 3.61*** \| 1.29” |  |
| est_17_2 | main | text | ANOVA main effect of ideation condition |  |  |  |  |  |  | 212 |  | 0.002 | other | η2 |  |  | 0.521 |  | F (1, 208) = .413 |  | p. 6 ✓ “The main effect of ideation condition on participants ’ impression management was not significant, F (1, 208) = .413, η 2 = .002, p = .521, nor was the interaction between the two factors, F (1, 208) = .662, η 2 = .003, p = .417.” |  |

*Why est_17_2 is the main estimate:* The authors use this ANOVA main effect as the formal test of the hypothesis.

### E18 — In Idea generation for SOAR program, AI-assisted ideation versus Independent ideation on Impression management, for full sample.

*No estimate mapped.*

### Estimands without a number

- E2: This estimand is a duplicate of E1 (same task, arms, outcome, subgroup, horizon). Both its estimates (raw means from Table 1 and ANOVA from text) are recorded under E1.
- E4: This estimand is a duplicate of E3 (same task, arms, outcome, subgroup, horizon). Both its estimates (raw means from Table 1 and ANOVA from text) are recorded under E3.
- E8: This estimand is a duplicate of E7 (same task, arms, outcome, subgroup, horizon). Both its estimates (raw means from Table 1 and ANOVA from text) are recorded under E7.
- E12: This estimand is a duplicate of E11 (same task, arms, outcome, subgroup, horizon). Both its estimates (raw means from Table 1 and ANOVA from text) are recorded under E11.
- E16: This estimand is a duplicate of E15 (same task, arms, outcome, subgroup, horizon). Both its estimates (raw means from Table 1 and ANOVA from text) are recorded under E15.
- E18: This estimand is a duplicate of E17 (same task, arms, outcome, subgroup, horizon). Both its estimates (raw means from Table 1 and ANOVA from text) are recorded under E17.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Columns 'Human Mean', 'Human SD', 'AI Mean', 'AI SD' for all rows: Main effect of anticipated teammate (Human vs AI) on all outcome variables.
- Table 2, All cells in the correlation matrix: Pearson correlations between continuous outcome variables.
- text, ANOVA results reported throughout pages 6 and 7: Main effects of anticipated teammate (Human vs AI) and interaction effects between ideation condition and anticipated teammate across all outcome variables.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null (p. 5 ✓) |
| period_start_month | null |
| period_end_year | null (p. 5 ✓) |
| period_end_month | null |
| sample_size | 212 (p. 4 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "other" [proposed: creativity] (p. 1 ✓) |
| focus_topic_secondary | ["productivity"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study employs a 2x2 between-subjects design: ideation condition (independent vs. AI-assisted) crossed with anticipated teammate (human vs. AI)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Idea generation for SOAR program" |
| task_label | "ideation" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants engaged in a 10-minute brainstorming task to generate ideas for improving the university's orientation program." |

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
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants brainstormed alone." (p. 4 ✓) |
| arm_notes | "Total N across the two sub-conditions for the independent ideation arm is 106 (69 + 37)." |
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
| n_arm | null (p. 4 ✓) |
| arm_description | "Participants used Microsoft Co-pilot (Auto mode) as an assisting tool to ask questions and get suggestions for generating ideas." (p. 4 ✓) |
| arm_notes | "Total N across the two sub-conditions for the AI-assisted ideation arm is 106 (68 + 38)." |
| ai_model | "Microsoft Co-pilot (Auto mode)" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 30 result row(s) (12 reference-arm rows, 18 marked main). Quotes found: 94/94.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Quantity of ideas | full sample |  | reference |  |  | 13.24 | 5.8 |  |  |  | Table 1, col Independent Mean, AI-Assisted Mean, row Quantity |
| T1 | T1 | C | Quantity of ideas | full sample |  | supporting |  |  | 11.69 | 7.0 |  |  | * | Table 1, col Independent Mean, AI-Assisted Mean, row Quantity |
| T1 | T1 | C | Quantity of ideas | full sample |  | main | ✓ |  |  |  |  |  | 0.043 | text |
| T1 | C |  | Originality of ideas | full sample |  | reference |  |  | 2.99 | 0.47 |  |  |  | Table 1, col Independent Mean, AI-Assisted Mean, row Quality – Originality |
| T1 | T1 | C | Originality of ideas | full sample |  | supporting |  |  | 3.34 | 0.56 |  |  | *** | Table 1, col Independent Mean, AI-Assisted Mean, row Quality – Originality |
| T1 | T1 | C | Originality of ideas | full sample |  | main | ✓ |  |  |  |  |  | < .001 | text |
| T1 | C |  | Originality of ideas | anticipated human teammate |  | reference | ✓ |  | 2.99 | 0.47 |  |  |  | text |
| T1 | T1 | C | Originality of ideas | anticipated human teammate |  | main | ✓ |  | 3.49 | 0.59 |  |  | < .001 | text |
| T1 | C |  | Originality of ideas | anticipated AI teammate |  | reference | ✓ |  | 2.99 | 0.48 |  |  |  | text |
| T1 | T1 | C | Originality of ideas | anticipated AI teammate |  | main | ✓ |  | 3.09 | 0.43 |  |  | 0.36 | text |
| T1 | C |  | Feasibility of ideas | full sample |  | reference |  |  | 3.43 | 0.56 |  |  |  | Table 1, col Independent Mean, AI-Assisted Mean, row Quality – Feasibility |
| T1 | T1 | C | Feasibility of ideas | full sample |  | supporting |  |  | 3.37 | 0.7 |  |  |  | Table 1, col Independent Mean, AI-Assisted Mean, row Quality – Feasibility |
| T1 | T1 | C | Feasibility of ideas | full sample |  | main | ✓ |  |  |  |  |  | 0.101 | text |
| T1 | C |  | Feasibility of ideas | anticipated human teammate |  | reference | ✓ |  | 3.37 | 0.59 |  |  |  | text |
| T1 | T1 | C | Feasibility of ideas | anticipated human teammate |  | main | ✓ |  | 3.51 | 0.66 |  |  | 0.176 | text |
| T1 | C |  | Feasibility of ideas | anticipated AI teammate |  | reference | ✓ |  | 3.54 | 0.49 |  |  |  | text |
| T1 | T1 | C | Feasibility of ideas | anticipated AI teammate |  | main | ✓ |  | 3.1 | 0.7 |  |  | 0.002 | text |
| T1 | C |  | Fun of ideas | full sample |  | reference |  |  | 3.18 | 0.56 |  |  |  | Table 1, col Independent Mean, AI-Assisted Mean, row Quality – Fun |
| T1 | T1 | C | Fun of ideas | full sample |  | supporting |  |  | 3.44 | 0.73 |  |  | * | Table 1, col Independent Mean, AI-Assisted Mean, row Quality – Fun |
| T1 | T1 | C | Fun of ideas | full sample |  | main | ✓ |  |  |  |  |  | 0.041 | text |
| T1 | C |  | Fun of ideas | anticipated human teammate |  | reference | ✓ |  | 3.23 | 0.58 |  |  |  | text |
| T1 | T1 | C | Fun of ideas | anticipated human teammate |  | main | ✓ |  | 3.68 | 0.69 |  |  | < .001 | text |
| T1 | C |  | Fun of ideas | anticipated AI teammate |  | reference | ✓ |  | 3.1 | 0.52 |  |  |  | text |
| T1 | T1 | C | Fun of ideas | anticipated AI teammate |  | main | ✓ |  | 3.01 | 0.59 |  |  | 0.48 | text |
| T1 | C |  | Flexibility of ideas | full sample |  | reference |  |  | 6.66 | 1.95 |  |  |  | Table 1, col Independent Mean, AI-Assisted Mean, row Flexibility |
| T1 | T1 | C | Flexibility of ideas | full sample |  | supporting |  |  | 6.06 | 2.22 |  |  | * | Table 1, col Independent Mean, AI-Assisted Mean, row Flexibility |
| T1 | T1 | C | Flexibility of ideas | full sample |  | main | ✓ |  |  |  |  |  | 0.026 | text |
| T1 | C |  | Impression management | full sample |  | reference |  |  | 4.39 | 1.26 |  |  |  | Table 1, col Independent Mean, AI-Assisted Mean, row Impression Management |
| T1 | T1 | C | Impression management | full sample |  | supporting |  |  | 4.3 | 1.37 |  |  |  | Table 1, col Independent Mean, AI-Assisted Mean, row Impression Management |
| T1 | T1 | C | Impression management | full sample |  | main | ✓ |  |  |  |  |  | 0.521 | text |

### Checks: 2 failing, 34 warnings

- **fail** `tasks[0].results[7]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[0].results[21]` effect_outside_ci: effect_value lies outside its interval
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 137 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` n_not_in_quote: n_obs = 137 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 137 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 75 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 212 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[5].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[7].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[9].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[12].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[14].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[16].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[19].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[21].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[23].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[24].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[25].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[26].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[26].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[29].effect_type` other_without_term: effect_type is other without a proposed term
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
- estimates: 0 stable, 12 with a differing field, 6 without a counterpart in r2, 6 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 32 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_1_1: run r2 gives p_value=0.043, role=main
- `tasks[0].results[4]`: estimate est_3_1: run r2 gives role=main
- `tasks[0].results[7]`: estimate est_5_1: run r2 gives n_obs=None, effect_value=None
- `tasks[0].results[9]`: estimate est_6_1: run r2 gives n_obs=None, effect_value=None
- `tasks[0].results[11]`: estimate est_7_1: run r2 gives p_value=0.101, role=main
- `tasks[0].results[14]`: estimate est_9_1: run r2 gives n_obs=None, effect_value=None
- `tasks[0].results[16]`: estimate est_10_1: run r2 gives n_obs=None, effect_value=None
- `tasks[0].results[18]`: estimate est_11_1: run r2 gives p_value=0.041, role=main
- `tasks[0].results[21]`: estimate est_13_1: run r2 gives n_obs=None, effect_value=None
- `tasks[0].results[23]`: estimate est_14_1: run r2 gives n_obs=None, effect_value=None
- `tasks[0].results[25]`: estimate est_15_1: run r2 gives p_value=0.026, role=main
- `tasks[0].results[28]`: estimate est_17_1: run r2 gives p_value=0.521, role=main
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
