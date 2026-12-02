# Split extraction, a trial — Leading the Crowd: The Impact of Transformational Leadership and Emotional Capabilities in Conversational Crowdsourcing (2859377fc5f7)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 132,066 input and 44,548 output tokens, about $0.80. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Idea generation for travel cases | Participants generated innovative ideas for travel cases guided by a conversational agent. | 239 crowdworkers on MTurk | p. 14 ✓ “The experimental task was to generate as many ideas for travel cases as possible within ten minutes.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Baseline CA | Baseline CA with no leadership and no emotional capabilities. | Crowdworkers |  |  | p. 15 ✓ “a (1) baseline treatment: the CA has no leadership and no emotional capabilities” |
| T1 | T1 |  |  | Leadership CA | CA with transformational leadership capabilities only. | Crowdworkers |  |  | p. 15 ✓ “a (2) leadership treatment: the CA has transformational leadership capabilities only” |
| T2 | T1 |  |  | Emotional CA | CA with emotional capabilities only. | Crowdworkers |  |  | p. 15 ✓ “an (3) emotional treatment: the CA has emotional capabilities only” |
| T3 | T1 |  |  | Leadership and Emotional CA | CA with transformational leadership and emotional capabilities. | Crowdworkers |  |  | p. 15 ✓ “a (4) full treatment: the CA has transformational leadership and emotional capabilities” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| LMX | Leader-member exchange (LMX) | scale | up | subjective |  | secondary_outcome | worker | LMX-7 questionnaire | p. 16 ✓ “To measure the quality of the exchange relationship between the CA and the participant we adapted the LMX-7 questionnaire.” |
| Idea_quality | Idea quality | scale | up | performance | rating | productivity_quality | output | assessed by independent crowdworkers | p. 17 ✓ “We conducted a second study with a new cohort of crowdworkers (376 participants) in which multiple crowdworkers assessed the quality of each idea.” |
| Idea_elaboration | Idea elaboration | letters per idea | up | performance | other | productivity_quality | output | letters per idea | p. 17 ✓ “Second, we collected the elaboration of each idea in terms of written letters per idea.” |
| Idea_quantity | Idea quantity | ideas | up | performance | output_count | productivity_time | worker | count of ideas produced | p. 17 ✓ “Third, we assessed idea quantity and counted the number of ideas produced by each crowdworker.” |
| Perceived_effectiveness | Perceived effectiveness | scale | up | subjective |  | secondary_outcome | worker | four-item scale | p. 17 ✓ “We measured the subjective performance perceptions of the participants with a four-item scale of perceived effectiveness by Dennis et al.” |
| Perceived_enjoyment | Perceived enjoyment | scale | up | subjective |  | secondary_outcome | worker | three-item scale | p. 17 ✓ “Therefore, we used a three-item scale by F<ller et al. (2009).” |
| Perceived_leadership | Perceived leadership effectiveness | scale | up | subjective |  | secondary_outcome | worker | adapted scale | p. 17 ✓ “To ensure that the manipulation of the transformational leadership capabilities was effective, we collected the perceived leadership effectiveness of the CA with an adapted scale by van Knippenberg and van Knippenberg (2005).” |
| Perceived_empathy | Perceived empathy | scale | up | subjective |  | secondary_outcome | worker | adapted scale | p. 17 ✓ “For emotional capabilities of the CA, we collected the perceived empathy of the CA with an adapted scale by Watson et al. (1998)” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | LMX | full sample |  | ai_variant |  | Table 1, Figure 4 | In Idea generation for travel cases, Leadership CA versus Baseline CA on Leader-member exchange (LMX). | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E2 | T1 | T2 vs C | LMX | full sample |  | ai_variant |  | Table 1, Figure 4 | In Idea generation for travel cases, Emotional CA versus Baseline CA on Leader-member exchange (LMX). | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E3 | T1 | T3 vs C | LMX | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Leader-member exchange (LMX). | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E4 | T1 | T1 vs C | Idea_quality | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Leadership CA versus Baseline CA on Idea quality. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E5 | T1 | T2 vs C | Idea_quality | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Emotional CA versus Baseline CA on Idea quality. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E6 | T1 | T3 vs C | Idea_quality | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Idea quality. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E7 | T1 | T1 vs C | Idea_elaboration | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Leadership CA versus Baseline CA on Idea elaboration. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E8 | T1 | T2 vs C | Idea_elaboration | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Emotional CA versus Baseline CA on Idea elaboration. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E9 | T1 | T3 vs C | Idea_elaboration | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Idea elaboration. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E10 | T1 | T1 vs C | Idea_quantity | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Leadership CA versus Baseline CA on Idea quantity. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E11 | T1 | T2 vs C | Idea_quantity | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Emotional CA versus Baseline CA on Idea quantity. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E12 | T1 | T3 vs C | Idea_quantity | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Idea quantity. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E13 | T1 | T1 vs C | Perceived_effectiveness | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Leadership CA versus Baseline CA on Perceived effectiveness. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E14 | T1 | T2 vs C | Perceived_effectiveness | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Emotional CA versus Baseline CA on Perceived effectiveness. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E15 | T1 | T3 vs C | Perceived_effectiveness | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Perceived effectiveness. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E16 | T1 | T1 vs C | Perceived_enjoyment | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Leadership CA versus Baseline CA on Perceived enjoyment. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E17 | T1 | T2 vs C | Perceived_enjoyment | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Emotional CA versus Baseline CA on Perceived enjoyment. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E18 | T1 | T3 vs C | Perceived_enjoyment | full sample |  | ai_variant |  | Table 1 | In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Perceived enjoyment. | p. 19 ✓ “Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.” |
| E19 | T1 | T1 vs C | Perceived_leadership | full sample |  | ai_variant |  |  | In Idea generation for travel cases, Leadership CA versus Baseline CA on Perceived leadership effectiveness. | p. 42 ✓ “The results of a Tukey HSD post hoc comparison showed that there was a significant difference (p < 0.001) between the baseline condition (M = 3.28, SD = 1.77) and the transformational leadership condition (M = 5.06, SD = 1.61).” |
| E20 | T1 | T2 vs C | Perceived_empathy | full sample |  | ai_variant |  |  | In Idea generation for travel cases, Emotional CA versus Baseline CA on Perceived empathy. | p. 42 ✓ “The results of a Tukey HSD post hoc comparison showed that there was a significant difference (p < 0.05) between the baseline condition (M = 3.62, SD = 1.57) and the emotional capabilities condition (M = 4.39, SD = 1.84).” |

## b. The exhibits as printed

### Table 1 (p. 19) — Table 1. Mean and Standard Deviation of the Experimental Variables depending on the Four Experimental Treatment Conditions.

Cells found on the page: 48/48 (table_cells).

| Variables | Baseline characteristics | Transformational leadership capabilities | Emotional capabilities | Leadership and emotional capabilities |
|---|---|---|---|---|
| LMX Mean | 3.119 | 5.180 | 4.000 | 5.072 |
| LMX SD | 1.493 | 1.394 | 1.719 | 1.429 |
| Objective performance: Idea quality Mean | 4.807 | 4.608 | 4.736 | 4.629 |
| Objective performance: Idea quality SD | 0.682 | 0.813 | 0.741 | 0.788 |
| Objective performance: Idea elaboration Mean | 114.594 | 100.524 | 117.971 | 111.434 |
| Objective performance: Idea elaboration SD | 69.201 | 53.268 | 72.973 | 62.53 |
| Objective performance: Idea quantity Mean | 6.424 | 7.264 | 6.734 | 6.896 |
| Objective performance: Idea quantity SD | 3.292 | 2.811 | 3.02 | 2.477 |
| Perceived effectiveness Mean | 5.441 | 5.599 | 5.465 | 5.635 |
| Perceived effectiveness SD | 0.898 | 1.064 | 1.024 | 1.191 |
| Perceived enjoyment Mean | 5.147 | 5.471 | 5.135 | 5.333 |
| Perceived enjoyment SD | 1.429 | 1.515 | 1.46 | 1.602 |

### Table 2 (p. 21) — Table 2. Summary of Hypotheses Testing.

Cells found on the page: 5/5 (table_cells).

| Hypotheses | Results | Findings |
|---|---|---|
| H1 | Supported | Providing CAs with transformational leadership capabilities in crowd work increases LMX. |
| H2 | Not supported | Providing CAs with emotional capabilities in crowd work negatively moderates the relationship of CAs with transformational leadership capabilities on LMX. |
| H3 | Not supported | (a) Higher quality of LMX decreases objective performance in form of idea quality in conversational crowdsourcing. (b) Higher quality of LMX decreases objective performance in form of idea elaboration in conversational crowdsourcing. (c) Higher quality of LMX has no significant effect on objective performance in form of idea quantity in conversational crowdsourcing. |
| H4 | Supported | Increased LMX increases the subjective performance in form of perceived effectiveness by the crowdworker in conversational crowdsourcing. |
| H5 | Supported | An increase in LMX will increase the perceived enjoyment of the crowdworkers in conversational crowdsourcing. |

### Table A1 (p. 29) — Table A1. Exemplary Conversation between a CA (ChatGPT) and a crowdworker.

Cells found on the page: 14/14 (table_cells).

| Interaction |
|---|
| 1 |
| 2 |
| 3 |
| 4 |
| 5 |
| 6 |
| 7 |
| 8 |
| 9 |
| 10 |
| 11 |
| 12 |
| 13 |
| 14 |

### Table A2 (p. 35) — Table A2. Experimental Treatment Characteristics and Capabilities over Three Experimental Treatment Phases.

Cells found on the page: 3/3 (table_cells).

| Treatment phase | Baseline characteristics* | Transformational leadership capabilities: Inspirational motivation | Transformational leadership capabilities: Individualized consideration | Transformational leadership capabilities: Intellectual stimulation | Emotional capabilities |
|---|---|---|---|---|---|
| ETP1: Traditional introduction screen | Incognito introduction of CA and company by CA. | ▪ Vision statement (e.g., “We want us to be the best manufacturers of travel cases”) ▪ CA as leader (e.g., “I will guide you through this task”) | N/A | N/A | N/A |
| ETP2: Conversational introduction | ▪ User welcome (e.g., “Hello Crowdworker”) ▪ General start message (“This is the start.”) ▪ Final start of task (i.e., “Tell me your ideas”) | ▪ Motivation (e.g., “Our project is a real challenge. It requires your honest dedication.”, “We will be successful!”) | ▪ Enthusiastic user greeting (i.e., “Hey Crowdworker!”) ▪ Personal start message (i.e., “Now we are meeting, finally!”) | N/A | ▪ Empathetic question (e.g., “How do you feel today?”) ▪ Dynamic, empathetic answering based on user answer (e.g., “That's nice to hear” vs. “Well, then let's forget the rest of the day!”) ▪ Dynamic, communication with emojis (e.g., “:-)” ) |
| ETP3: Conversational task execution | ▪ Informative discourse (e.g., “Idea is too short. Please describe your idea in five words or more”) ▪ Objective reactions (e.g., “Thank you”, “I cannot answer this question”) | ▪ Thankful motivation (e.g., “Thank you for uploading this idea.”, “All right, keep going”) | ▪ Process observation (e.g., “I have checked your ideas…”) ▪ Praise and acknowledgement (e.g., “You are fast with your ideas”) ▪ Farewell (e.g., “It was a pleasure working with you!”) | ▪ Solution stimuli (e.g., “Think about what you like.”, “Are there more product ideas where this use case might apply?”) | ▪ Dynamic, communication with emojis (e.g., “:-)” ) |

*Notes:* Note: *Characteristics in the baseline treatment were present in all treatment conditions.

### Table B1 (p. 38) — Table B1. Measurement Items.

Cells found on the page: 17/17 (table_cells).

| Construct | Nr. | Description |
|---|---|---|
| LMX | 1 | Do you know how satisfied the crowd work agent Crowy was with what you did? |
| LMX | 2 | How well did the crowd work agent Crowy understand your problems and needs? |
| LMX | 3 | How well did the crowd work agent Crowy recognize your potential? |
| LMX | 4 | How would you characterize your working relationship with the crowd work agent Crowy? |
| Objective performance: Idea quality | - | Quality assessed by three independent crowdworkers. Idea quality assessment items from the Idea Quality Evaluation Study:* Please rate the extent… • …to which the idea is novel • …to which the idea can be implemented easily (considering costs, time, infrastructure, legal issues etc.) • …to which the idea's utility is clearly described …to which the idea clearly applies to the stated problem |
| Objective performance: Idea elaboration | - | Averaged number of letters per idea provided by a participant. |
| Objective performance: Idea quantity | - | Number of ideas provided by a participant. |
| Perceived effectiveness | 1 | How effective have you been at generating ideas? |
| Perceived effectiveness | 2 | How effective have you been at making up ideas? |
| Perceived effectiveness | 3 | How effective have you been at bringing in your skills? |
| Perceived effectiveness | 4 | How effective was this session for conducting the task? |
| Perceived enjoyment | 1 | Participation was: fun - not fun |
| Perceived enjoyment | 2 | Participation was: exciting - dull |
| Perceived enjoyment | 3 | Participation was: enjoyable - not enjoyable |
| Perceived leadership effectiveness | 1 | My supervisor Crowy was an excellent supervisor. |
| Perceived leadership effectiveness | 2 | Crowy is effective as a leader. |
| Perceived leadership effectiveness | 3 | Crowy is a good leader. |
| Perceived empathy | 1 | Crowy gave you individual attention. |
| Perceived empathy | 2 | Crowy had your best interests at heart. |
| Perceived empathy | 3 | Crowy understood your specific needs. |
| Controls: Experience with crowd work | - | How much experience do you have with crowd work tasks? |
| Controls: Experience with CAs | - | How much experience do you have with conversational agents? |
| Demographics | - | We asked for the participants’ age, gender, and educational background. |

*Notes:* Note: *The items were used in the second HIT to assess the idea quality of the collected ideas from the first HIT.

### Table B2 (p. 39) — Table B2. Outer Loadings and Cross-Loadings.

Cells found on the page: 44/44 (table_cells).

| Items | LMX | Perceived effectiveness | Perceived enjoyment |
|---|---|---|---|
| LMX 1 | 0.893 | 0.43 | 0.609 |
| LMX 2 | 0.900 | 0.363 | 0.486 |
| LMX 3 | 0.918 | 0.392 | 0.549 |
| LMX 4 | 0.951 | 0.372 | 0.524 |
| Perceived effectiveness 1 | 0.342 | 0.937 | 0.545 |
| Perceived effectiveness 2 | 0.314 | 0.921 | 0.528 |
| Perceived effectiveness 3 | 0.365 | 0.9 | 0.541 |
| Perceived effectiveness 4 | 0.478 | 0.877 | 0.643 |
| Perceived enjoyment 1 | 0.506 | 0.608 | 0.961 |
| Perceived enjoyment 2 | 0.639 | 0.6 | 0.95 |
| Perceived enjoyment 3 | 0.539 | 0.605 | 0.96 |

### Table B3 (p. 40) — Table B3. Validity and Reliability Measurement Characteristics of the Measurement Model.

Cells found on the page: 15/15 (table_cells).

| Latent variable | Cronb. α | CR | AVE | Fornell-Larcker Criterion LMX | Fornell-Larcker Criterion Perceived effectiveness | Fornell-Larcker Criterion Perceived enjoyment |
|---|---|---|---|---|---|---|
| LMX | 0.936 | 0.954 | 0.838 | 0.916 | - | - |
| Perceived effectiveness | 0.931 | 0.95 | 0.826 | 0.425 | 0.909 | - |
| Perceived enjoyment | 0.955 | 0.97 | 0.916 | 0.592 | 0.631 | 0.957 |

*Notes:* (lower triangle: correlations; diagonal: square root of AVE)

### Table B4 (p. 40) — Table B4. Latent Variable Correlations for SEM.

Cells found on the page: 36/36 (table_cells).

| Latent Variable | Leadership capabilities | Emotional capabilities | LMX | Idea quality | Idea elaboration | Idea quantity | Perceived effectiveness | Perceived enjoyment |
|---|---|---|---|---|---|---|---|---|
| Leadership capabilities | 1.000 | -0.107 | 0.444 | -0.101 | -0.087 | 0.090 | 0.079 | 0.094 |
| Emotional capabilities | - | 1.000 | 0.070 | -0.007 | 0.063 | -0.012 | 0.004 | -0.029 |
| LMX | - | - | 1.000 | -0.387 | -0.170 | -0.005 | 0.425 | 0.592 |
| Idea quality | - | - | - | 1.000 | 0.383 | -0.077 | -0.131 | -0.237 |
| Idea elaboration | - | - | - | - | 1.000 | -0.293 | 0.061 | -0.044 |
| Idea quantity | - | - | - | - | - | 1.000 | 0.080 | 0.036 |
| Perceived effectiveness | - | - | - | - | - | - | 1.000 | 0.631 |
| Perceived enjoyment | - | - | - | - | - | - | - | 1.000 |

### Table C1 (p. 41) — Table C1. Results of Marker Variable Analysis for Common-Method Variance.

Cells found on the page: 10/10 (table_cells).

|  | Uncorrected correlation | Corrected correlation 𝒓𝑴 = 0.104 | Sensitivity analysis 𝒓𝑴 = 0.15 | Sensitivity analysis 𝒓𝑴 = 0.2 | Sensitivity analysis 𝒓𝑴 = 0.3 |
|---|---|---|---|---|---|
| 𝑟𝑈(LMX, Perceived effectiveness) | 0.409*** | 0.341*** | 0.305*** | 0.262*** | 0.156* |
| 𝑟𝑈(LMX, Perceived enjoyment) | 0.580*** | 0.531*** | 0.506*** | 0.475*** | 0.400*** |

*Notes:* Note: Corrected correlation (Malhotra et al., 2006): (𝑟𝑈 − 𝑟𝑀)/ (1 − 𝑟𝑀); *p < 0.05; **p < 0.01; ***p < 0.001 (two-tailed test)

### Figure 1 (p. 9) — Figure 1. Research Model.



### Figure 2 (p. 14) — Figure 2. Summary of the Experimental Procedure.



### Figure 3 (p. 16) — Figure 3. Examplary Transformational Leadership and Emotional Treatment Capabilities.



### Figure 4 (p. 20) — Figure 4. Structural Equation Model of the Research Model.

Shows the path coefficients, f-squared and R-squared values for the structural equation model.

| label | value |
|---|---|
| Transformational leadership capabilities -> Leader-member exchange (LMX) | 0.456*** |
| f2 for Transformational leadership capabilities | 0.267 |
| Emotional capabilities -> Leader-member exchange (LMX) | -0.141* |
| f2 for Emotional capabilities | 0.026 |
| R2 for Leader-member exchange (LMX) | 0.231 |
| Leader-member exchange (LMX) -> Idea quality | -0.387*** |
| f2 for Idea quality | 0.176 |
| Leader-member exchange (LMX) -> Idea quantity | -0.005 |
| f2 for Idea quantity | < 0.001 |
| Leader-member exchange (LMX) -> Idea elaboration | -0.170** |
| f2 for Idea elaboration | 0.03 |
| Leader-member exchange (LMX) -> Perceived effectiveness | 0.425*** |
| f2 for Perceived effectiveness | 0.221 |
| Leader-member exchange (LMX) -> Perceived enjoyment | 0.592*** |
| f2 for Perceived enjoyment | 0.54 |
| R2 for Idea quality | 0.15 |
| R2 for Idea quantity | < 0.001 |
| R2 for Idea elaboration | 0.029 |
| R2 for Perceived effectiveness | 0.181 |
| R2 for Perceived enjoyment | 0.35 |

Numbers found on the page: 20/20.

### Figure A1 (p. 28) — Figure A1. Representation of the Female (left) and Male (right) Conversational Agent.



### Figure A2 (p. 34) — Figure A2. Summary of the Three Experimental Treatment Phases.



### Figure A3 (p. 36) — Figure A3. Interaction Screens in Two Experimental Treatment Phases (top: ETP1; bottom: ETP2).



### Figure A4 (p. 37) — Figure A4. Examplary Treatment Capabilities over the Experimental Treatment Phases ETP1, ETP2, and ETP3.



### Numbers stated in the text

- p. 4 ✓ “Therefore, we conducted a between-subject online field experiment with 239 participants on the online platform Amazon Mechanical Turk.” — Sample size for the online field experiment.
- p. 14 ✓ “We recruited 256 participants via MTurk.” — Initial sample size recruited for the first study.
- p. 14 ✓ “Each participant received a fixed amount of $4.50 for task completion and a variable amount of up to $0.30 depending on the total number of ideas generated.” — Compensation given to each participant.
- p. 14 ✓ “To ensure the collection of high-quality data we rigorously excluded 17 participants who failed one of multiple attention checks (one reverse-coded item, one control item instructing participants to check the second leftmost answer option , an introductory question regarding the nature of the task).” — Number of participants excluded for failing attention checks.
- p. 15 ✓ “participants (MAge = 38.85, SDAge = 10.49) of which 111 participants were female (46.44%) and 128 male (53.56” — Final sample size and demographic breakdown for the main experiment.
- p. 17 ✓ “We conducted a second study with a new cohort of crowdworkers (376 participants) in which multiple crowdworkers assessed the quality of each idea.” — Sample size of a second cohort used to evaluate idea quality.
- p. 18 ✓ “For this study, we recruited 376 participants via MTurk.” — Sample size recruited for the idea quality evaluation study.
- p. 18 ✓ “Participants received a fixed payment of $2.00.” — Compensation given to participants in the idea quality evaluation study.
- p. 18 ✓ “To maintain idea quality, we excluded 42 participants who failed one of the two attention checks (i.e., two instructional control questions which requested not to answer them).” — Number of participants excluded from the second study.
- p. 18 ✓ “The final data set consisted of 334 participants (meanAge = 39.5, SDAge = 11.33), of whom 139 (41.62%) were female and 195 (58.38%) were male.” — Final sample size and demographic breakdown for the second study.
- p. 20 ✓ “As indicated by the descriptive analysis, transformational leadership capabilities by a CA have a positive effect on LMX (β = 0.456, f² = 0.267, p < 0.001).” — Effect of transformational leadership capabilities on LMX.
- p. 20 ✓ “Contrary to our expectation, emotional capabilities in the CA have a small negative moderating effect on the relationship between transformational leadership capabilities in the CA and LMX (β = -0.141, f² = 0.026, p < 0.05).” — Moderating effect of emotional capabilities on LMX.
- p. 20 ✓ “To complement our analysis, we see a positive direct effect (β = 0.116, f² = 0.017, p < 0.05).” — Direct effect of emotional capabilities on LMX.
- p. 20 ✓ “The effect of LMX on idea quality shows a medium significant negative effect on idea quality (β = -0.387, f² = 0.176, p < 0.001) and small significant negative effect on idea elaboration (β = -0.170, f² = 0.030, p = 0.008).” — Effects of LMX on idea quality and elaboration.
- p. 21 ✓ “For the effect of LMX on idea quantity we find no significant effect (β = -0.005, f² < 0.001, p = 0.937).” — Effect of LMX on idea quantity.
- p. 21 ✓ “In contrast, for the effect of LMX on the subjective performance perception, we report a medium significant positive effect the for perceived effectiveness (β = 0.425, f² = 0.221, p < 0.001).” — Effect of LMX on perceived effectiveness.
- p. 21 ✓ “Finally, the results show a strong positive effect between LMX and perceived enjoyment of the crowdworkers during the task (β = 0.592, f² = 0.54, p < 0.001).” — Effect of LMX on perceived enjoyment.
- p. 41 ✓ “In our case, the second smallest correlation was between LMX and the experience with crowd work ( rM = 0.104).” — Smallest correlation used to identify the marker variable.
- p. 42 ✓ “An analysis of variance (ANOVA) with this statement as the dependent variable revealed a significant difference in perceived leadership effectiveness between the treatment conditions (F(1, 125) = 35.36, p < 0.001).” — ANOVA result indicating difference in perceived leadership effectiveness.
- p. 42 ✓ “The results of a Tukey HSD post hoc comparison showed that there was a significant difference (p < 0.001) between the baseline condition (M = 3.28, SD = 1.77) and the transformational leadership condition (M = 5.06, SD = 1.61).” — Post hoc comparison of perceived leadership effectiveness between baseline and transformational leadership conditions.
- p. 42 ✓ “An ANOVA with this statement as the dependent variable revealed a significant difference in perceived empathy between the experimental treatments (F(1, 121) = 6.25, p < 0.05).” — ANOVA result indicating difference in perceived empathy.
- p. 42 ✓ “The results of a Tukey HSD post hoc comparison showed that there was a significant difference (p < 0.05) between the baseline condition (M = 3.62, SD = 1.57) and the emotional capabilities condition (M = 4.39, SD = 1.84).” — Post hoc comparison of perceived empathy between baseline and emotional capabilities conditions.

## c. The estimates mapped to the estimands

### E1 — In Idea generation for travel cases, Leadership CA versus Baseline CA on Leader-member exchange (LMX).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_Table1 | main | Table 1, col Transformational leadership capabilities, row LMX Mean | Descriptive means and standard deviations |  | 3.119 | 1.493 |  | 5.18 | 1.394 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “LMX Mean \| 3.119 \| 5.180 \| 4.000 \| 5.072” |  |

*Why est_E1_Table1 is the main estimate:* The only estimate reported for this estimand.

### E2 — In Idea generation for travel cases, Emotional CA versus Baseline CA on Leader-member exchange (LMX).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_Table1 | main | Table 1, col Emotional capabilities, row LMX Mean | Descriptive means and standard deviations |  | 3.119 | 1.493 |  | 4.0 | 1.719 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “LMX Mean \| 3.119 \| 5.180 \| 4.000 \| 5.072” |  |

*Why est_E2_Table1 is the main estimate:* The only estimate reported for this estimand.

### E3 — In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Leader-member exchange (LMX).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_Table1 | main | Table 1, col Leadership and emotional capabilities, row LMX Mean | Descriptive means and standard deviations |  | 3.119 | 1.493 |  | 5.072 | 1.429 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “LMX Mean \| 3.119 \| 5.180 \| 4.000 \| 5.072” |  |

*Why est_E3_Table1 is the main estimate:* The only estimate reported for this estimand.

### E4 — In Idea generation for travel cases, Leadership CA versus Baseline CA on Idea quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_Table1 | main | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quality Mean | Descriptive means and standard deviations |  | 4.807 | 0.682 |  | 4.608 | 0.813 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quality Mean \| 4.807 \| 4.608 \| 4.736 \| 4.629” |  |

*Why est_E4_Table1 is the main estimate:* The only estimate reported for this estimand.

### E5 — In Idea generation for travel cases, Emotional CA versus Baseline CA on Idea quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_Table1 | main | Table 1, col Emotional capabilities, row Objective performance: Idea quality Mean | Descriptive means and standard deviations |  | 4.807 | 0.682 |  | 4.736 | 0.741 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quality Mean \| 4.807 \| 4.608 \| 4.736 \| 4.629” |  |

*Why est_E5_Table1 is the main estimate:* The only estimate reported for this estimand.

### E6 — In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Idea quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_Table1 | main | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea quality Mean | Descriptive means and standard deviations |  | 4.807 | 0.682 |  | 4.629 | 0.788 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quality Mean \| 4.807 \| 4.608 \| 4.736 \| 4.629” |  |

*Why est_E6_Table1 is the main estimate:* The only estimate reported for this estimand.

### E7 — In Idea generation for travel cases, Leadership CA versus Baseline CA on Idea elaboration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_Table1 | main | Table 1, col Transformational leadership capabilities, row Objective performance: Idea elaboration Mean | Descriptive means and standard deviations |  | 114.594 | 69.201 |  | 100.524 | 53.268 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea elaboration Mean \| 114.594 \| 100.524 \| 117.971 \| 111.434” |  |

*Why est_E7_Table1 is the main estimate:* The only estimate reported for this estimand.

### E8 — In Idea generation for travel cases, Emotional CA versus Baseline CA on Idea elaboration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_Table1 | main | Table 1, col Emotional capabilities, row Objective performance: Idea elaboration Mean | Descriptive means and standard deviations |  | 114.594 | 69.201 |  | 117.971 | 72.973 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea elaboration Mean \| 114.594 \| 100.524 \| 117.971 \| 111.434” |  |

*Why est_E8_Table1 is the main estimate:* The only estimate reported for this estimand.

### E9 — In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Idea elaboration.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_Table1 | main | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea elaboration Mean | Descriptive means and standard deviations |  | 114.594 | 69.201 |  | 111.434 | 62.53 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea elaboration Mean \| 114.594 \| 100.524 \| 117.971 \| 111.434” |  |

*Why est_E9_Table1 is the main estimate:* The only estimate reported for this estimand.

### E10 — In Idea generation for travel cases, Leadership CA versus Baseline CA on Idea quantity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_Table1 | main | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quantity Mean | Descriptive means and standard deviations |  | 6.424 | 3.292 |  | 7.264 | 2.811 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quantity Mean \| 6.424 \| 7.264 \| 6.734 \| 6.896” |  |

*Why est_E10_Table1 is the main estimate:* The only estimate reported for this estimand.

### E11 — In Idea generation for travel cases, Emotional CA versus Baseline CA on Idea quantity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_Table1 | main | Table 1, col Emotional capabilities, row Objective performance: Idea quantity Mean | Descriptive means and standard deviations |  | 6.424 | 3.292 |  | 6.734 | 3.02 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quantity Mean \| 6.424 \| 7.264 \| 6.734 \| 6.896” |  |

*Why est_E11_Table1 is the main estimate:* The only estimate reported for this estimand.

### E12 — In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Idea quantity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_Table1 | main | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea quantity Mean | Descriptive means and standard deviations |  | 6.424 | 3.292 |  | 6.896 | 2.477 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quantity Mean \| 6.424 \| 7.264 \| 6.734 \| 6.896” |  |

*Why est_E12_Table1 is the main estimate:* The only estimate reported for this estimand.

### E13 — In Idea generation for travel cases, Leadership CA versus Baseline CA on Perceived effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_Table1 | main | Table 1, col Transformational leadership capabilities, row Perceived effectiveness Mean | Descriptive means and standard deviations |  | 5.441 | 0.898 |  | 5.599 | 1.064 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Perceived effectiveness Mean \| 5.441 \| 5.599 \| 5.465 \| 5.635” |  |

*Why est_E13_Table1 is the main estimate:* The only estimate reported for this estimand.

### E14 — In Idea generation for travel cases, Emotional CA versus Baseline CA on Perceived effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_Table1 | main | Table 1, col Emotional capabilities, row Perceived effectiveness Mean | Descriptive means and standard deviations |  | 5.441 | 0.898 |  | 5.465 | 1.024 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Perceived effectiveness Mean \| 5.441 \| 5.599 \| 5.465 \| 5.635” |  |

*Why est_E14_Table1 is the main estimate:* The only estimate reported for this estimand.

### E15 — In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Perceived effectiveness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_Table1 | main | Table 1, col Leadership and emotional capabilities, row Perceived effectiveness Mean | Descriptive means and standard deviations |  | 5.441 | 0.898 |  | 5.635 | 1.191 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Perceived effectiveness Mean \| 5.441 \| 5.599 \| 5.465 \| 5.635” |  |

*Why est_E15_Table1 is the main estimate:* The only estimate reported for this estimand.

### E16 — In Idea generation for travel cases, Leadership CA versus Baseline CA on Perceived enjoyment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_Table1 | main | Table 1, col Transformational leadership capabilities, row Perceived enjoyment Mean | Descriptive means and standard deviations |  | 5.147 | 1.429 |  | 5.471 | 1.515 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Perceived enjoyment Mean \| 5.147 \| 5.471 \| 5.135 \| 5.333” |  |

*Why est_E16_Table1 is the main estimate:* The only estimate reported for this estimand.

### E17 — In Idea generation for travel cases, Emotional CA versus Baseline CA on Perceived enjoyment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_Table1 | main | Table 1, col Emotional capabilities, row Perceived enjoyment Mean | Descriptive means and standard deviations |  | 5.147 | 1.429 |  | 5.135 | 1.46 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Perceived enjoyment Mean \| 5.147 \| 5.471 \| 5.135 \| 5.333” |  |

*Why est_E17_Table1 is the main estimate:* The only estimate reported for this estimand.

### E18 — In Idea generation for travel cases, Leadership and Emotional CA versus Baseline CA on Perceived enjoyment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_Table1 | main | Table 1, col Leadership and emotional capabilities, row Perceived enjoyment Mean | Descriptive means and standard deviations |  | 5.147 | 1.429 |  | 5.333 | 1.602 |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Perceived enjoyment Mean \| 5.147 \| 5.471 \| 5.135 \| 5.333” |  |

*Why est_E18_Table1 is the main estimate:* The only estimate reported for this estimand.

### E19 — In Idea generation for travel cases, Leadership CA versus Baseline CA on Perceived leadership effectiveness.

*No estimate mapped.*

### E20 — In Idea generation for travel cases, Emotional CA versus Baseline CA on Perceived empathy.

*No estimate mapped.*

### Estimands without a number

- E19: The outcome is a manipulation check, which the prompt instructs to exclude from estimates.
- E20: The outcome is a manipulation check, which the prompt instructs to exclude from estimates.

### Effect estimates in the exhibits that belong to no estimand

- Figure 4, Path Transformational leadership capabilities -> Leader-member exchange (LMX): Main effect of transformational leadership capabilities on LMX
- Figure 4, Path Emotional capabilities -> Leader-member exchange (LMX): Main effect or moderating effect of emotional capabilities on LMX
- Figure 4, Path Leader-member exchange (LMX) -> Idea quality: Association between LMX and idea quality
- Figure 4, Path Leader-member exchange (LMX) -> Idea quantity: Association between LMX and idea quantity
- Figure 4, Path Leader-member exchange (LMX) -> Idea elaboration: Association between LMX and idea elaboration
- Figure 4, Path Leader-member exchange (LMX) -> Perceived effectiveness: Association between LMX and perceived effectiveness
- Figure 4, Path Leader-member exchange (LMX) -> Perceived enjoyment: Association between LMX and perceived enjoyment
- text, p. 20: Direct effect of emotional capabilities on LMX

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 13 ✓) |
| experimental_design | "across_person" (p. 13 ✓) |
| unit_of_analysis | "individual" (p. 15 ✓) |
| data_source | ["experimental_data"] (p. 13 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 239 (p. 14 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 14 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "A separate sample of 376 crowdworkers was used to evaluate the idea quality; the main sample doing the work is 239." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Idea generation for travel cases" |
| task_label | "thinking_creatively" (p. 14 ✓) |
| soc_major_group | "not_applicable" (p. 14 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants interact with a conversational agent to generate and submit ideas." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Baseline CA" |
| is_baseline | true |
| control_type | "other_ai" (p. 15 ✓) |
| sample_population | "participants via MTurk" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Baseline CA with no leadership and no emotional capabilities." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Bot framework" (p. 28 ✓) |
| ai_role | "ai_as_counterpart" (p. 3 ✓) |
| ai_use_required | "required" (p. 28 ✓) |
| is_agentic | false (p. 28 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Leadership CA" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "participants via MTurk" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "CA with transformational leadership capabilities only." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Bot framework" (p. 28 ✓) |
| ai_role | "ai_as_counterpart" (p. 3 ✓) |
| ai_use_required | "required" (p. 28 ✓) |
| is_agentic | false (p. 28 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Emotional CA" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "participants via MTurk" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "CA with emotional capabilities only." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Bot framework" (p. 28 ✓) |
| ai_role | "ai_as_counterpart" (p. 3 ✓) |
| ai_use_required | "required" (p. 28 ✓) |
| is_agentic | false (p. 28 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Leadership and Emotional CA" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "participants via MTurk" (p. 14 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 14 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "CA with transformational leadership and emotional capabilities." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Bot framework" (p. 28 ✓) |
| ai_role | "ai_as_counterpart" (p. 3 ✓) |
| ai_use_required | "required" (p. 28 ✓) |
| is_agentic | false (p. 28 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 24 result row(s) (6 reference-arm rows, 24 marked main). Quotes found: 112/112.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Leader-member exchange (LMX) | full sample |  | reference | ✓ |  | 3.119 | 1.493 |  |  |  | Table 1, col Transformational leadership capabilities, row LMX Mean |
| T1 | T1 | C | Leader-member exchange (LMX) | full sample |  | main | ✓ |  | 5.18 | 1.394 |  |  |  | Table 1, col Transformational leadership capabilities, row LMX Mean |
| T1 | T2 | C | Leader-member exchange (LMX) | full sample |  | main | ✓ |  | 4.0 | 1.719 |  |  |  | Table 1, col Emotional capabilities, row LMX Mean |
| T1 | T3 | C | Leader-member exchange (LMX) | full sample |  | main | ✓ |  | 5.072 | 1.429 |  |  |  | Table 1, col Leadership and emotional capabilities, row LMX Mean |
| T1 | C |  | Idea quality | full sample |  | reference | ✓ |  | 4.807 | 0.682 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quality Mean |
| T1 | T1 | C | Idea quality | full sample |  | main | ✓ |  | 4.608 | 0.813 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quality Mean |
| T1 | T2 | C | Idea quality | full sample |  | main | ✓ |  | 4.736 | 0.741 |  |  |  | Table 1, col Emotional capabilities, row Objective performance: Idea quality Mean |
| T1 | T3 | C | Idea quality | full sample |  | main | ✓ |  | 4.629 | 0.788 |  |  |  | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea quality Mean |
| T1 | C |  | Idea elaboration | full sample |  | reference | ✓ |  | 114.594 | 69.201 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea elaboration Mean |
| T1 | T1 | C | Idea elaboration | full sample |  | main | ✓ |  | 100.524 | 53.268 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea elaboration Mean |
| T1 | T2 | C | Idea elaboration | full sample |  | main | ✓ |  | 117.971 | 72.973 |  |  |  | Table 1, col Emotional capabilities, row Objective performance: Idea elaboration Mean |
| T1 | T3 | C | Idea elaboration | full sample |  | main | ✓ |  | 111.434 | 62.53 |  |  |  | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea elaboration Mean |
| T1 | C |  | Idea quantity | full sample |  | reference | ✓ |  | 6.424 | 3.292 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quantity Mean |
| T1 | T1 | C | Idea quantity | full sample |  | main | ✓ |  | 7.264 | 2.811 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quantity Mean |
| T1 | T2 | C | Idea quantity | full sample |  | main | ✓ |  | 6.734 | 3.02 |  |  |  | Table 1, col Emotional capabilities, row Objective performance: Idea quantity Mean |
| T1 | T3 | C | Idea quantity | full sample |  | main | ✓ |  | 6.896 | 2.477 |  |  |  | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea quantity Mean |
| T1 | C |  | Perceived effectiveness | full sample |  | reference | ✓ |  | 5.441 | 0.898 |  |  |  | Table 1, col Transformational leadership capabilities, row Perceived effectiveness Mean |
| T1 | T1 | C | Perceived effectiveness | full sample |  | main | ✓ |  | 5.599 | 1.064 |  |  |  | Table 1, col Transformational leadership capabilities, row Perceived effectiveness Mean |
| T1 | T2 | C | Perceived effectiveness | full sample |  | main | ✓ |  | 5.465 | 1.024 |  |  |  | Table 1, col Emotional capabilities, row Perceived effectiveness Mean |
| T1 | T3 | C | Perceived effectiveness | full sample |  | main | ✓ |  | 5.635 | 1.191 |  |  |  | Table 1, col Leadership and emotional capabilities, row Perceived effectiveness Mean |
| T1 | C |  | Perceived enjoyment | full sample |  | reference | ✓ |  | 5.147 | 1.429 |  |  |  | Table 1, col Transformational leadership capabilities, row Perceived enjoyment Mean |
| T1 | T1 | C | Perceived enjoyment | full sample |  | main | ✓ |  | 5.471 | 1.515 |  |  |  | Table 1, col Transformational leadership capabilities, row Perceived enjoyment Mean |
| T1 | T2 | C | Perceived enjoyment | full sample |  | main | ✓ |  | 5.135 | 1.46 |  |  |  | Table 1, col Emotional capabilities, row Perceived enjoyment Mean |
| T1 | T3 | C | Perceived enjoyment | full sample |  | main | ✓ |  | 5.333 | 1.602 |  |  |  | Table 1, col Leadership and emotional capabilities, row Perceived enjoyment Mean |

### Checks: 24 failing, 47 warnings

- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 1.493 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 1.394 does not appear in its quote
- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 1.719 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 1.429 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 0.682 does not appear in its quote
- **fail** `tasks[0].results[5].stats:sd` number_not_in_quote: sd = 0.813 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 0.741 does not appear in its quote
- **fail** `tasks[0].results[7].stats:sd` number_not_in_quote: sd = 0.788 does not appear in its quote
- **fail** `tasks[0].results[8].stats:sd` number_not_in_quote: sd = 69.201 does not appear in its quote
- **fail** `tasks[0].results[9].stats:sd` number_not_in_quote: sd = 53.268 does not appear in its quote
- **fail** `tasks[0].results[10].stats:sd` number_not_in_quote: sd = 72.973 does not appear in its quote
- **fail** `tasks[0].results[11].stats:sd` number_not_in_quote: sd = 62.53 does not appear in its quote
- **fail** `tasks[0].results[12].stats:sd` number_not_in_quote: sd = 3.292 does not appear in its quote
- **fail** `tasks[0].results[13].stats:sd` number_not_in_quote: sd = 2.811 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 3.02 does not appear in its quote
- **fail** `tasks[0].results[15].stats:sd` number_not_in_quote: sd = 2.477 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 0.898 does not appear in its quote
- **fail** `tasks[0].results[17].stats:sd` number_not_in_quote: sd = 1.064 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 1.024 does not appear in its quote
- **fail** `tasks[0].results[19].stats:sd` number_not_in_quote: sd = 1.191 does not appear in its quote
- **fail** `tasks[0].results[20].stats:sd` number_not_in_quote: sd = 1.429 does not appear in its quote
- **fail** `tasks[0].results[21].stats:sd` number_not_in_quote: sd = 1.515 does not appear in its quote
- **fail** `tasks[0].results[22].stats:sd` number_not_in_quote: sd = 1.46 does not appear in its quote
- **fail** `tasks[0].results[23].stats:sd` number_not_in_quote: sd = 1.602 does not appear in its quote
- **warn** `estimates[est_E1_Table1]` number_not_in_source_row: sd_ref = 1.493 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[est_E1_Table1]` number_not_in_source_row: sd_treat = 1.394 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[est_E2_Table1]` number_not_in_source_row: sd_ref = 1.493 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[est_E2_Table1]` number_not_in_source_row: sd_treat = 1.719 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[est_E3_Table1]` number_not_in_source_row: sd_ref = 1.493 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[est_E3_Table1]` number_not_in_source_row: sd_treat = 1.429 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[est_E4_Table1]` number_not_in_source_row: sd_ref = 0.682 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[est_E4_Table1]` number_not_in_source_row: sd_treat = 0.813 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[est_E5_Table1]` number_not_in_source_row: sd_ref = 0.682 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[est_E5_Table1]` number_not_in_source_row: sd_treat = 0.741 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[est_E6_Table1]` number_not_in_source_row: sd_ref = 0.682 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[est_E6_Table1]` number_not_in_source_row: sd_treat = 0.788 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[est_E7_Table1]` number_not_in_source_row: sd_ref = 69.201 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[est_E7_Table1]` number_not_in_source_row: sd_treat = 53.268 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[est_E8_Table1]` number_not_in_source_row: sd_ref = 69.201 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[est_E8_Table1]` number_not_in_source_row: sd_treat = 72.973 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[est_E9_Table1]` number_not_in_source_row: sd_ref = 69.201 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[est_E9_Table1]` number_not_in_source_row: sd_treat = 62.53 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[est_E10_Table1]` number_not_in_source_row: sd_ref = 3.292 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[est_E10_Table1]` number_not_in_source_row: sd_treat = 2.811 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[est_E11_Table1]` number_not_in_source_row: sd_ref = 3.292 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[est_E11_Table1]` number_not_in_source_row: sd_treat = 3.02 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[est_E12_Table1]` number_not_in_source_row: sd_ref = 3.292 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[est_E12_Table1]` number_not_in_source_row: sd_treat = 2.477 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[est_E13_Table1]` number_not_in_source_row: sd_ref = 0.898 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[est_E13_Table1]` number_not_in_source_row: sd_treat = 1.064 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[est_E14_Table1]` number_not_in_source_row: sd_ref = 0.898 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[est_E14_Table1]` number_not_in_source_row: sd_treat = 1.024 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[est_E15_Table1]` number_not_in_source_row: sd_ref = 0.898 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[est_E15_Table1]` number_not_in_source_row: sd_treat = 1.191 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[est_E16_Table1]` number_not_in_source_row: sd_ref = 1.429 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `estimates[est_E16_Table1]` number_not_in_source_row: sd_treat = 1.515 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `estimates[est_E17_Table1]` number_not_in_source_row: sd_ref = 1.429 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `estimates[est_E17_Table1]` number_not_in_source_row: sd_treat = 1.46 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `estimates[est_E18_Table1]` number_not_in_source_row: sd_ref = 1.429 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `estimates[est_E18_Table1]` number_not_in_source_row: sd_treat = 1.602 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “LMX SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Objective performance: Idea quality SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[5]` exhibit_row_unreferenced: row “Objective performance: Idea elaboration SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “Objective performance: Idea quantity SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[9]` exhibit_row_unreferenced: row “Perceived effectiveness SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[11]` exhibit_row_unreferenced: row “Perceived enjoyment SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “Baseline characteristics” of Table 1 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on Perceived_empathy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on Perceived_leadership
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on Perceived_leadership
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on Perceived_empathy

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 8 of 8
- estimands: 20 in both runs, 0 only here, 0 only in r2
- estimates: 18 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 28/32
- design cells over 0 runs and the primary: 44 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
