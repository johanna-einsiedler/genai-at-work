# Split extraction, a trial — Leading the Crowd: The Impact of Transformational Leadership and Emotional Capabilities in Conversational Crowdsourcing (2859377fc5f7)

Four passes run 2026-11-18 00:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 159,988 input and 69,542 output tokens, about $1.15. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Travel case idea generation | A 10-minute microtask where crowdworkers generate innovative product ideas for travel cases while conversing with a conversational agent (Crowy). | 239 participants on Amazon Mechanical Turk | p. 4 ✓ “For the experiment, we designed an idea generation task in which the crowdworkers had to collect innovative product ideas.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Baseline treatment | Conversational agent with no leadership and no emotional capabilities. | MTurk crowdworkers |  |  | p. 15 ✓ “a (1) baseline treatment: the CA has no leadership and no emotional capabilities” |
| T1 | T1 |  |  | Leadership treatment | Conversational agent with transformational leadership capabilities only. | MTurk crowdworkers |  |  | p. 15 ✓ “a (2) leadership treatment : the CA has transformational leadership capabilities only” |
| T2 | T1 |  |  | Emotional treatment | Conversational agent with emotional capabilities only. | MTurk crowdworkers |  |  | p. 15 ✓ “an (3) emotional treatment: the CA has emotional capabilities only” |
| T3 | T1 |  |  | Full treatment | Conversational agent with transformational leadership and emotional capabilities. | MTurk crowdworkers |  |  | p. 15 ✓ “a (4) full treatment: the CA has transformational leadership and emotional capabilities.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_LMX | Leader-member exchange (LMX) | 7-point scale | up | subjective |  | secondary_outcome | worker | Adapted LMX-7 questionnaire with four items. | p. 16 ✓ “To measure the quality of the exchange relationship between the CA and the participant we adapted the LMX-7 questionnaire.” |
| O_Quality | Objective performance: Idea quality | rating scale | up | performance | rating | productivity_quality | output | Quality assessed by three independent crowdworkers on a four-dimensional scale. | p. 17 ✓ “We conducted a second study with a new cohort of crowdworkers (376 participants) in which multiple crowdworkers assessed the quality of each idea.” |
| O_Elaboration | Objective performance: Idea elaboration | letters per idea | up | performance | other | productivity_quality | output | Averaged number of letters per idea provided by a participant. | p. 17 ✓ “Second, we collected the elaboration of each idea in terms of written letters per idea.” |
| O_Quantity | Objective performance: Idea quantity | ideas | up | performance | output_count | productivity_time | worker | Number of ideas provided by a participant. | p. 17 ✓ “Third, we assessed idea quantity and counted the number of ideas produced by each crowdworker.” |
| O_Effectiveness | Perceived effectiveness | 7-point scale | up | subjective |  | secondary_outcome | worker | Four-item scale of perceived effectiveness by Dennis et al. | p. 17 ✓ “We measured the subjective performance perceptions of the participants with a four-item scale of perceived effectiveness by Dennis et al.” |
| O_Enjoyment | Perceived enjoyment | 7-point scale | up | subjective |  | secondary_outcome | worker | Three-item scale by Füller et al. | p. 17 ✓ “In addition to performance, we measured the perceived enjoyment of the crowdworkers during task execution to analyze the enjoyment” |
| O_LeadershipEffectiveness | Perceived leadership effectiveness | 7-point scale | up | subjective |  | secondary_outcome | worker | Adapted scale by van Knippenberg and van Knippenberg (2005) with three items. | p. 17 ✓ “To ensure that the manipulation of the transformational leadership capabilities was effective, we collected the perceived leadership effectiveness” |
| O_Empathy | Perceived empathy | 7-point scale | up | subjective |  | secondary_outcome | worker | Adapted scale by Watson et al. (1998) with three items. | p. 17 ✓ “For emotional capabilities of the CA, we collected the perceived empathy of the CA with an adapted scale by Watson et al.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_LMX | full sample |  | ai_variant |  | Table 1, Figure 4, Table 2 | In T1, T1 versus C on O_LMX, for full sample. | p. 20 ✓ “transformational leadership capabilities by a CA have a positive effect on LMX (β = 0.456, f² = 0.267, p < 0.001).” |
| E2 | T1 | T2 vs C | O_LMX | full sample |  | ai_variant |  | Table 1 | In T1, T2 versus C on O_LMX, for full sample. | p. 20 ✓ “we also analyzed the relationship of emotional capabilities by a CA on LMX. To complement our analysis, we see a positive direct effect” |
| E3 | T1 | T3 vs C | O_LMX | full sample |  | ai_variant |  | Table 1 | In T1, T3 versus C on O_LMX, for full sample. | p. 19 ✓ “the treatment with leadership and emotional capabilities is between the mean of the treatments with single capabilities” |
| E4 | T1 | T3 vs C | O_LMX | interaction of leadership and emotional capabilities |  | interaction |  | Figure 4, Table 2 | In T1, T3 versus C on O_LMX, for interaction of leadership and emotional capabilities. | p. 20 ✓ “emotional capabilities in the CA have a small negative moderating effect on the relationship between transformational leadership capabilities in the CA and LMX” |
| E5 | T1 | T1 vs C | O_Quality | full sample |  | ai_variant |  | Table 1 | In T1, T1 versus C on O_Quality, for full sample. | p. 18 ✓ “However, we also see lower values for idea quality and elaboration with the transformational leadership treatments.” |
| E6 | T1 | T2 vs C | O_Quality | full sample |  | ai_variant |  | Table 1 | In T1, T2 versus C on O_Quality, for full sample. | p. 18 ✓ “The treatment with emotional capabilities reveals multifaceted results , since the mean for LMX... is higher... but lower for idea quality and perceived enjoyment.” |
| E7 | T1 | T3 vs C | O_Quality | full sample |  | ai_variant |  | Table 1 | In T1, T3 versus C on O_Quality, for full sample. | p. 19 ✓ “the treatment with leadership and emotional capabilities is between the mean of the treatments with single capabilities” |
| E8 | T1 | T1 vs C | O_Elaboration | full sample |  | ai_variant |  | Table 1 | In T1, T1 versus C on O_Elaboration, for full sample. | p. 18 ✓ “However, we also see lower values for idea quality and elaboration with the transformational leadership treatments.” |
| E9 | T1 | T2 vs C | O_Elaboration | full sample |  | ai_variant |  | Table 1 | In T1, T2 versus C on O_Elaboration, for full sample. | p. 18 ✓ “The treatment with emotional capabilities reveals multifaceted results , since the mean for LMX, idea quantity, idea elaboration, and perceived effectivity is higher than in the baseline treatment” |
| E10 | T1 | T3 vs C | O_Elaboration | full sample |  | ai_variant |  | Table 1 | In T1, T3 versus C on O_Elaboration, for full sample. | p. 19 ✓ “the treatment with leadership and emotional capabilities is between the mean of the treatments with single capabilities” |
| E11 | T1 | T1 vs C | O_Quantity | full sample |  | ai_variant |  | Table 1 | In T1, T1 versus C on O_Quantity, for full sample. | p. 18 ✓ “treatments with transformational leadership capabilities has higher means for LMX, idea quantity, perceived effectiveness, and perceived enjoyment compared to treatments without them” |
| E12 | T1 | T2 vs C | O_Quantity | full sample |  | ai_variant |  | Table 1 | In T1, T2 versus C on O_Quantity, for full sample. | p. 18 ✓ “The treatment with emotional capabilities reveals multifaceted results , since the mean for LMX, idea quantity, idea elaboration, and perceived effectivity is higher than in the baseline treatment” |
| E13 | T1 | T3 vs C | O_Quantity | full sample |  | ai_variant |  | Table 1 | In T1, T3 versus C on O_Quantity, for full sample. | p. 19 ✓ “the treatment with leadership and emotional capabilities is between the mean of the treatments with single capabilities” |
| E14 | T1 | T1 vs C | O_Effectiveness | full sample |  | ai_variant |  | Table 1 | In T1, T1 versus C on O_Effectiveness, for full sample. | p. 18 ✓ “treatments with transformational leadership capabilities has higher means for LMX, idea quantity, perceived effectiveness, and perceived enjoyment compared to treatments without them” |
| E15 | T1 | T2 vs C | O_Effectiveness | full sample |  | ai_variant |  | Table 1 | In T1, T2 versus C on O_Effectiveness, for full sample. | p. 18 ✓ “The treatment with emotional capabilities reveals multifaceted results , since the mean for LMX, idea quantity, idea elaboration, and perceived effectivity is higher than in the baseline treatment” |
| E16 | T1 | T3 vs C | O_Effectiveness | full sample |  | ai_variant |  | Table 1 | In T1, T3 versus C on O_Effectiveness, for full sample. | p. 19 ✓ “the treatment with leadership and emotional capabilities is between the mean of the treatments with single capabilities” |
| E17 | T1 | T1 vs C | O_Enjoyment | full sample |  | ai_variant |  | Table 1 | In T1, T1 versus C on O_Enjoyment, for full sample. | p. 18 ✓ “treatments with transformational leadership capabilities has higher means for LMX, idea quantity, perceived effectiveness, and perceived enjoyment compared to treatments without them” |
| E18 | T1 | T2 vs C | O_Enjoyment | full sample |  | ai_variant |  | Table 1 | In T1, T2 versus C on O_Enjoyment, for full sample. | p. 18 ✓ “The treatment with emotional capabilities reveals multifaceted results , since the mean for LMX... is higher... but lower for idea quality and perceived enjoyment.” |
| E19 | T1 | T3 vs C | O_Enjoyment | full sample |  | ai_variant |  | Table 1 | In T1, T3 versus C on O_Enjoyment, for full sample. | p. 19 ✓ “the treatment with leadership and emotional capabilities is between the mean of the treatments with single capabilities” |
| E20 | T1 | T1 vs C | O_LeadershipEffectiveness | full sample |  | ai_variant |  |  | In T1, T1 versus C on O_LeadershipEffectiveness, for full sample. | p. 42 ✓ “The results of a Tukey HSD post hoc comparison showed that there was a significant difference (p < 0.001) between the baseline condition (M = 3.28, SD = 1.77) and the transformational leadership condition” |
| E21 | T1 | T2 vs C | O_Empathy | full sample |  | ai_variant |  |  | In T1, T2 versus C on O_Empathy, for full sample. | p. 42 ✓ “The results of a Tukey HSD post hoc comparison showed that there was a significant difference (p < 0.05) between the baseline condition (M = 3.62, SD = 1.57) and the emotional capabilities condition” |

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

### E1 — In T1, T1 versus C on O_LMX, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_Fig4 | main | Figure 4, row Transformational leadership capabilities -> Leader-member exchange (LMX) | PLS-SEM |  |  |  |  |  |  |  | 0.456*** | 0.456 | regression_coefficient |  |  |  |  | < 0.001 | f2 = 0.267 |  | p. 20 ✓ “Transformational leadership capabilities Leader-member exchange (LMX” | p. 20 ✓ “As indicated by the descriptive analysis, transformational leadership capabilities by a CA have a positive effect on LMX (β = 0.456, f² = 0.267, p < 0.001).” |
| E1_Tab1 | supporting | Table 1, col Transformational leadership capabilities, row LMX | Raw means and SDs |  | 3.119 | 1.493 |  | 5.18 | 1.394 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “LMX Mean \| 3.119 \| 5.180 \| 4.000 \| 5.072” |  |

*Why E1_Fig4 is the main estimate:* Main structural model results used for hypotheses testing.

### E2 — In T1, T2 versus C on O_LMX, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_Tab1 | main | Table 1, col Emotional capabilities, row LMX | Raw means and SDs |  | 3.119 | 1.493 |  | 4.0 | 1.719 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “LMX Mean \| 3.119 \| 5.180 \| 4.000 \| 5.072” |  |
| E2_text | supporting | text | PLS-SEM direct effect |  |  |  |  |  |  |  | 0.116 | 0.116 | regression_coefficient |  |  |  |  | < 0.05 | f2 = 0.017 |  | p. 20 ✓ “To complement our analysis, we see a positive direct effect (β = 0.116, f² = 0.017, p < 0.05).” |  |

*Why E2_Tab1 is the main estimate:* Only raw means reported for this specific estimand in the table.

### E3 — In T1, T3 versus C on O_LMX, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_Tab1 | main | Table 1, col Leadership and emotional capabilities, row LMX | Raw means and SDs |  | 3.119 | 1.493 |  | 5.072 | 1.429 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “LMX Mean \| 3.119 \| 5.180 \| 4.000 \| 5.072” |  |

*Why E3_Tab1 is the main estimate:* Only raw means reported for this specific estimand.

### E4 — In T1, T3 versus C on O_LMX, for interaction of leadership and emotional capabilities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_Fig4 | main | Figure 4, row Emotional capabilities -> Leader-member exchange (LMX) | PLS-SEM |  |  |  |  |  |  |  | -0.141* | -0.141 | interaction |  |  |  |  | < 0.05 | f2 = 0.026 |  | p. 20 ✓ “leadership capabilities Leader-member exchange (LMX” | p. 20 ✓ “Contrary to our expectation, emotional capabilities in the CA have a small negative moderating effect on the relationship between transformational leadership capabilities in the CA and LMX (β = -0.141, f² = 0.026, p < 0.05).” |

*Why E4_Fig4 is the main estimate:* Main structural model results used for hypotheses testing.

### E5 — In T1, T1 versus C on O_Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_Tab1 | main | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quality | Raw means and SDs |  | 4.807 | 0.682 |  | 4.608 | 0.813 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quality Mean \| 4.807 \| 4.608 \| 4.736 \| 4.629” |  |

*Why E5_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E6 — In T1, T2 versus C on O_Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_Tab1 | main | Table 1, col Emotional capabilities, row Objective performance: Idea quality | Raw means and SDs |  | 4.807 | 0.682 |  | 4.736 | 0.741 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quality Mean \| 4.807 \| 4.608 \| 4.736 \| 4.629” |  |

*Why E6_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E7 — In T1, T3 versus C on O_Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_Tab1 | main | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea quality | Raw means and SDs |  | 4.807 | 0.682 |  | 4.629 | 0.788 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quality Mean \| 4.807 \| 4.608 \| 4.736 \| 4.629” |  |

*Why E7_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E8 — In T1, T1 versus C on O_Elaboration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_Tab1 | main | Table 1, col Transformational leadership capabilities, row Objective performance: Idea elaboration | Raw means and SDs |  | 114.594 | 69.201 |  | 100.524 | 53.268 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea elaboration Mean \| 114.594 \| 100.524 \| 117.971 \| 111.434” |  |

*Why E8_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E9 — In T1, T2 versus C on O_Elaboration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_Tab1 | main | Table 1, col Emotional capabilities, row Objective performance: Idea elaboration | Raw means and SDs |  | 114.594 | 69.201 |  | 117.971 | 72.973 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea elaboration Mean \| 114.594 \| 100.524 \| 117.971 \| 111.434” |  |

*Why E9_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E10 — In T1, T3 versus C on O_Elaboration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_Tab1 | main | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea elaboration | Raw means and SDs |  | 114.594 | 69.201 |  | 111.434 | 62.53 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea elaboration Mean \| 114.594 \| 100.524 \| 117.971 \| 111.434” |  |

*Why E10_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E11 — In T1, T1 versus C on O_Quantity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_Tab1 | main | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quantity | Raw means and SDs |  | 6.424 | 3.292 |  | 7.264 | 2.811 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quantity Mean \| 6.424 \| 7.264 \| 6.734 \| 6.896” |  |

*Why E11_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E12 — In T1, T2 versus C on O_Quantity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_Tab1 | main | Table 1, col Emotional capabilities, row Objective performance: Idea quantity | Raw means and SDs |  | 6.424 | 3.292 |  | 6.734 | 3.02 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quantity Mean \| 6.424 \| 7.264 \| 6.734 \| 6.896” |  |

*Why E12_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E13 — In T1, T3 versus C on O_Quantity, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_Tab1 | main | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea quantity | Raw means and SDs |  | 6.424 | 3.292 |  | 6.896 | 2.477 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Objective performance: Idea quantity Mean \| 6.424 \| 7.264 \| 6.734 \| 6.896” |  |

*Why E13_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E14 — In T1, T1 versus C on O_Effectiveness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_Tab1 | main | Table 1, col Transformational leadership capabilities, row Perceived effectiveness | Raw means and SDs |  | 5.441 | 0.898 |  | 5.599 | 1.064 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Perceived effectiveness Mean \| 5.441 \| 5.599 \| 5.465 \| 5.635” |  |

*Why E14_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E15 — In T1, T2 versus C on O_Effectiveness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_Tab1 | main | Table 1, col Emotional capabilities, row Perceived effectiveness | Raw means and SDs |  | 5.441 | 0.898 |  | 5.465 | 1.024 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Perceived effectiveness Mean \| 5.441 \| 5.599 \| 5.465 \| 5.635” |  |

*Why E15_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E16 — In T1, T3 versus C on O_Effectiveness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_Tab1 | main | Table 1, col Leadership and emotional capabilities, row Perceived effectiveness | Raw means and SDs |  | 5.441 | 0.898 |  | 5.635 | 1.191 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Perceived effectiveness Mean \| 5.441 \| 5.599 \| 5.465 \| 5.635” |  |

*Why E16_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E17 — In T1, T1 versus C on O_Enjoyment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_Tab1 | main | Table 1, col Transformational leadership capabilities, row Perceived enjoyment | Raw means and SDs |  | 5.147 | 1.429 |  | 5.471 | 1.515 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Perceived enjoyment Mean \| 5.147 \| 5.471 \| 5.135 \| 5.333” |  |

*Why E17_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E18 — In T1, T2 versus C on O_Enjoyment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_Tab1 | main | Table 1, col Emotional capabilities, row Perceived enjoyment | Raw means and SDs |  | 5.147 | 1.429 |  | 5.135 | 1.46 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Perceived enjoyment Mean \| 5.147 \| 5.471 \| 5.135 \| 5.333” |  |

*Why E18_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E19 — In T1, T3 versus C on O_Enjoyment, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_Tab1 | main | Table 1, col Leadership and emotional capabilities, row Perceived enjoyment | Raw means and SDs |  | 5.147 | 1.429 |  | 5.333 | 1.602 |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 19 ✓ “Perceived enjoyment Mean \| 5.147 \| 5.471 \| 5.135 \| 5.333” |  |

*Why E19_Tab1 is the main estimate:* Descriptive statistics are the only reported estimates for the treatment effects on this outcome.

### E20 — In T1, T1 versus C on O_LeadershipEffectiveness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_text | main | text | Tukey HSD post hoc comparison |  | 3.28 | 1.77 |  | 5.06 | 1.61 |  |  |  | mean_difference |  |  |  |  | < 0.001 |  |  | p. 42 ✓ “The results of a Tukey HSD post hoc comparison showed that there was a significant difference (p < 0.001) between the baseline condition (M = 3.28, SD = 1.77) and the transformational leadership condition (M = 5.06, SD = 1.61).” |  |

*Why E20_text is the main estimate:* Text alone reports this manipulation check.

### E21 — In T1, T2 versus C on O_Empathy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_text | main | text | Tukey HSD post hoc comparison |  | 3.62 | 1.57 |  | 4.39 | 1.84 |  |  |  | mean_difference |  |  |  |  | < 0.05 |  |  | p. 42 ✓ “The results of a Tukey HSD post hoc comparison showed that there was a significant difference (p < 0.05) between the baseline condition (M = 3.62, SD = 1.57) and the emotional capabilities condition (M = 4.39, SD = 1.84).” |  |

*Why E21_text is the main estimate:* Text alone reports this manipulation check.

### Effect estimates in the exhibits that belong to no estimand

- Figure 4, Leader-member exchange (LMX) -> Idea quality: -0.387***: Association between LMX and Idea quality
- Figure 4, Leader-member exchange (LMX) -> Idea quantity: -0.005: Association between LMX and Idea quantity
- Figure 4, Leader-member exchange (LMX) -> Idea elaboration: -0.170**: Association between LMX and Idea elaboration
- Figure 4, Leader-member exchange (LMX) -> Perceived effectiveness: 0.425***: Association between LMX and Perceived effectiveness
- Figure 4, Leader-member exchange (LMX) -> Perceived enjoyment: 0.592***: Association between LMX and Perceived enjoyment

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 13 ✓) |
| experimental_design | "across_person" (p. 13 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["experimental_data"] (p. 12 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 239 (p. 14 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 13 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Travel case idea generation" |
| task_label | "ideation" (p. 13 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Baseline treatment" |
| is_baseline | true |
| control_type | "other_ai" (p. 15 ✓) |
| sample_population | "participants on the online platform Amazon Mechanical Turk" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Conversational agent with no leadership and no emotional capabilities." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Bot framework" (p. 27 ✓) |
| ai_role | "other" [proposed: task_supervisor] (p. 4 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Leadership treatment" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "participants on the online platform Amazon Mechanical Turk" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Conversational agent with transformational leadership capabilities only." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Bot framework" (p. 27 ✓) |
| ai_role | "other" [proposed: task_supervisor] (p. 4 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Emotional treatment" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "participants on the online platform Amazon Mechanical Turk" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Conversational agent with emotional capabilities only." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Bot framework" (p. 27 ✓) |
| ai_role | "other" [proposed: task_supervisor] (p. 4 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Full treatment" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "participants on the online platform Amazon Mechanical Turk" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Conversational agent with transformational leadership and emotional capabilities." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Bot framework" (p. 27 ✓) |
| ai_role | "other" [proposed: task_supervisor] (p. 4 ✓) |
| is_agentic | false (p. 27 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 32 result row(s) (9 reference-arm rows, 30 marked main). Quotes found: 121/121.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Leader-member exchange (LMX) | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 4, row Transformational leadership capabilities -> Leader-member exchange (LMX) |
| T1 | T1 | C | Leader-member exchange (LMX) | full sample |  | main | ✓ |  |  |  | 0.456*** |  | < 0.001 | Figure 4, row Transformational leadership capabilities -> Leader-member exchange (LMX) |
| T1 | T1 | C | Leader-member exchange (LMX) | full sample |  | supporting |  |  | 5.18 | 1.394 |  |  |  | Table 1, col Transformational leadership capabilities, row LMX |
| T1 | T2 | C | Leader-member exchange (LMX) | full sample |  | main | ✓ |  | 4.0 | 1.719 |  |  |  | Table 1, col Emotional capabilities, row LMX |
| T1 | T2 | C | Leader-member exchange (LMX) | full sample |  | supporting |  |  |  |  | 0.116 |  | < 0.05 | text |
| T1 | T3 | C | Leader-member exchange (LMX) | full sample |  | main | ✓ |  | 5.072 | 1.429 |  |  |  | Table 1, col Leadership and emotional capabilities, row LMX |
| T1 | C |  | Leader-member exchange (LMX) | interaction of leadership and emotional capabilities |  | reference | ✓ |  |  |  |  |  |  | Figure 4, row Emotional capabilities -> Leader-member exchange (LMX) |
| T1 | T3 | C | Leader-member exchange (LMX) | interaction of leadership and emotional capabilities |  | main | ✓ |  |  |  | -0.141* |  | < 0.05 | Figure 4, row Emotional capabilities -> Leader-member exchange (LMX) |
| T1 | C |  | Objective performance: Idea quality | full sample |  | reference | ✓ |  | 4.807 | 0.682 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quality |
| T1 | T1 | C | Objective performance: Idea quality | full sample |  | main | ✓ |  | 4.608 | 0.813 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quality |
| T1 | T2 | C | Objective performance: Idea quality | full sample |  | main | ✓ |  | 4.736 | 0.741 |  |  |  | Table 1, col Emotional capabilities, row Objective performance: Idea quality |
| T1 | T3 | C | Objective performance: Idea quality | full sample |  | main | ✓ |  | 4.629 | 0.788 |  |  |  | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea quality |
| T1 | C |  | Objective performance: Idea elaboration | full sample |  | reference | ✓ |  | 114.594 | 69.201 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea elaboration |
| T1 | T1 | C | Objective performance: Idea elaboration | full sample |  | main | ✓ |  | 100.524 | 53.268 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea elaboration |
| T1 | T2 | C | Objective performance: Idea elaboration | full sample |  | main | ✓ |  | 117.971 | 72.973 |  |  |  | Table 1, col Emotional capabilities, row Objective performance: Idea elaboration |
| T1 | T3 | C | Objective performance: Idea elaboration | full sample |  | main | ✓ |  | 111.434 | 62.53 |  |  |  | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea elaboration |
| T1 | C |  | Objective performance: Idea quantity | full sample |  | reference | ✓ |  | 6.424 | 3.292 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quantity |
| T1 | T1 | C | Objective performance: Idea quantity | full sample |  | main | ✓ |  | 7.264 | 2.811 |  |  |  | Table 1, col Transformational leadership capabilities, row Objective performance: Idea quantity |
| T1 | T2 | C | Objective performance: Idea quantity | full sample |  | main | ✓ |  | 6.734 | 3.02 |  |  |  | Table 1, col Emotional capabilities, row Objective performance: Idea quantity |
| T1 | T3 | C | Objective performance: Idea quantity | full sample |  | main | ✓ |  | 6.896 | 2.477 |  |  |  | Table 1, col Leadership and emotional capabilities, row Objective performance: Idea quantity |
| T1 | C |  | Perceived effectiveness | full sample |  | reference | ✓ |  | 5.441 | 0.898 |  |  |  | Table 1, col Transformational leadership capabilities, row Perceived effectiveness |
| T1 | T1 | C | Perceived effectiveness | full sample |  | main | ✓ |  | 5.599 | 1.064 |  |  |  | Table 1, col Transformational leadership capabilities, row Perceived effectiveness |
| T1 | T2 | C | Perceived effectiveness | full sample |  | main | ✓ |  | 5.465 | 1.024 |  |  |  | Table 1, col Emotional capabilities, row Perceived effectiveness |
| T1 | T3 | C | Perceived effectiveness | full sample |  | main | ✓ |  | 5.635 | 1.191 |  |  |  | Table 1, col Leadership and emotional capabilities, row Perceived effectiveness |
| T1 | C |  | Perceived enjoyment | full sample |  | reference | ✓ |  | 5.147 | 1.429 |  |  |  | Table 1, col Transformational leadership capabilities, row Perceived enjoyment |
| T1 | T1 | C | Perceived enjoyment | full sample |  | main | ✓ |  | 5.471 | 1.515 |  |  |  | Table 1, col Transformational leadership capabilities, row Perceived enjoyment |
| T1 | T2 | C | Perceived enjoyment | full sample |  | main | ✓ |  | 5.135 | 1.46 |  |  |  | Table 1, col Emotional capabilities, row Perceived enjoyment |
| T1 | T3 | C | Perceived enjoyment | full sample |  | main | ✓ |  | 5.333 | 1.602 |  |  |  | Table 1, col Leadership and emotional capabilities, row Perceived enjoyment |
| T1 | C |  | Perceived leadership effectiveness | full sample |  | reference | ✓ |  | 3.28 | 1.77 |  |  |  | text |
| T1 | T1 | C | Perceived leadership effectiveness | full sample |  | main | ✓ |  | 5.06 | 1.61 |  |  | < 0.001 | text |
| T1 | C |  | Perceived empathy | full sample |  | reference | ✓ |  | 3.62 | 1.57 |  |  |  | text |
| T1 | T2 | C | Perceived empathy | full sample |  | main | ✓ |  | 4.39 | 1.84 |  |  | < 0.05 | text |

### Checks: 23 failing, 47 warnings

- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 1.394 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 1.719 does not appear in its quote
- **fail** `tasks[0].results[5].stats:sd` number_not_in_quote: sd = 1.429 does not appear in its quote
- **fail** `tasks[0].results[8].stats:sd` number_not_in_quote: sd = 0.682 does not appear in its quote
- **fail** `tasks[0].results[9].stats:sd` number_not_in_quote: sd = 0.813 does not appear in its quote
- **fail** `tasks[0].results[10].stats:sd` number_not_in_quote: sd = 0.741 does not appear in its quote
- **fail** `tasks[0].results[11].stats:sd` number_not_in_quote: sd = 0.788 does not appear in its quote
- **fail** `tasks[0].results[12].stats:sd` number_not_in_quote: sd = 69.201 does not appear in its quote
- **fail** `tasks[0].results[13].stats:sd` number_not_in_quote: sd = 53.268 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 72.973 does not appear in its quote
- **fail** `tasks[0].results[15].stats:sd` number_not_in_quote: sd = 62.53 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 3.292 does not appear in its quote
- **fail** `tasks[0].results[17].stats:sd` number_not_in_quote: sd = 2.811 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 3.02 does not appear in its quote
- **fail** `tasks[0].results[19].stats:sd` number_not_in_quote: sd = 2.477 does not appear in its quote
- **fail** `tasks[0].results[20].stats:sd` number_not_in_quote: sd = 0.898 does not appear in its quote
- **fail** `tasks[0].results[21].stats:sd` number_not_in_quote: sd = 1.064 does not appear in its quote
- **fail** `tasks[0].results[22].stats:sd` number_not_in_quote: sd = 1.024 does not appear in its quote
- **fail** `tasks[0].results[23].stats:sd` number_not_in_quote: sd = 1.191 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 1.429 does not appear in its quote
- **fail** `tasks[0].results[25].stats:sd` number_not_in_quote: sd = 1.515 does not appear in its quote
- **fail** `tasks[0].results[26].stats:sd` number_not_in_quote: sd = 1.46 does not appear in its quote
- **fail** `tasks[0].results[27].stats:sd` number_not_in_quote: sd = 1.602 does not appear in its quote
- **warn** `estimates[E1_Tab1]` number_not_in_source_row: sd_ref = 1.493 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[E1_Tab1]` number_not_in_source_row: sd_treat = 1.394 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[E2_Tab1]` number_not_in_source_row: sd_ref = 1.493 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[E2_Tab1]` number_not_in_source_row: sd_treat = 1.719 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[E3_Tab1]` number_not_in_source_row: sd_ref = 1.493 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[E3_Tab1]` number_not_in_source_row: sd_treat = 1.429 is not in the cited row “LMX Mean” nor its SE row
- **warn** `estimates[E5_Tab1]` number_not_in_source_row: sd_ref = 0.682 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[E5_Tab1]` number_not_in_source_row: sd_treat = 0.813 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[E6_Tab1]` number_not_in_source_row: sd_ref = 0.682 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[E6_Tab1]` number_not_in_source_row: sd_treat = 0.741 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[E7_Tab1]` number_not_in_source_row: sd_ref = 0.682 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[E7_Tab1]` number_not_in_source_row: sd_treat = 0.788 is not in the cited row “Objective performance: Idea quality Mean” nor its SE row
- **warn** `estimates[E8_Tab1]` number_not_in_source_row: sd_ref = 69.201 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[E8_Tab1]` number_not_in_source_row: sd_treat = 53.268 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[E9_Tab1]` number_not_in_source_row: sd_ref = 69.201 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[E9_Tab1]` number_not_in_source_row: sd_treat = 72.973 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[E10_Tab1]` number_not_in_source_row: sd_ref = 69.201 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[E10_Tab1]` number_not_in_source_row: sd_treat = 62.53 is not in the cited row “Objective performance: Idea elaboration Mean” nor its SE row
- **warn** `estimates[E11_Tab1]` number_not_in_source_row: sd_ref = 3.292 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[E11_Tab1]` number_not_in_source_row: sd_treat = 2.811 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[E12_Tab1]` number_not_in_source_row: sd_ref = 3.292 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[E12_Tab1]` number_not_in_source_row: sd_treat = 3.02 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[E13_Tab1]` number_not_in_source_row: sd_ref = 3.292 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[E13_Tab1]` number_not_in_source_row: sd_treat = 2.477 is not in the cited row “Objective performance: Idea quantity Mean” nor its SE row
- **warn** `estimates[E14_Tab1]` number_not_in_source_row: sd_ref = 0.898 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[E14_Tab1]` number_not_in_source_row: sd_treat = 1.064 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[E15_Tab1]` number_not_in_source_row: sd_ref = 0.898 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[E15_Tab1]` number_not_in_source_row: sd_treat = 1.024 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[E16_Tab1]` number_not_in_source_row: sd_ref = 0.898 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[E16_Tab1]` number_not_in_source_row: sd_treat = 1.191 is not in the cited row “Perceived effectiveness Mean” nor its SE row
- **warn** `estimates[E17_Tab1]` number_not_in_source_row: sd_ref = 1.429 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `estimates[E17_Tab1]` number_not_in_source_row: sd_treat = 1.515 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `estimates[E18_Tab1]` number_not_in_source_row: sd_ref = 1.429 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `estimates[E18_Tab1]` number_not_in_source_row: sd_treat = 1.46 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `estimates[E19_Tab1]` number_not_in_source_row: sd_ref = 1.429 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `estimates[E19_Tab1]` number_not_in_source_row: sd_treat = 1.602 is not in the cited row “Perceived enjoyment Mean” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “LMX SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Objective performance: Idea quality SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[5]` exhibit_row_unreferenced: row “Objective performance: Idea elaboration SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “Objective performance: Idea quantity SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[9]` exhibit_row_unreferenced: row “Perceived effectiveness SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[11]` exhibit_row_unreferenced: row “Perceived enjoyment SD” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “Baseline characteristics” of Table 1 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_Empathy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O_LeadershipEffectiveness
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_LeadershipEffectiveness
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O_Empathy

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 8 of 8
- estimands: 21 in both runs, 0 only here, 0 only in r2
- estimates: 23 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 32/32
- design cells over 0 runs and the primary: 45 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
- `tasks[0].arms[0].ai_role`: 'other' by 2 of 3 readings; also ai_review (1)
- `tasks[0].arms[1].ai_role`: 'other' by 2 of 3 readings; also ai_review (1)
- `tasks[0].arms[2].ai_role`: 'other' by 2 of 3 readings; also ai_review (1)
- `tasks[0].arms[3].ai_role`: 'other' by 2 of 3 readings; also ai_review (1)
