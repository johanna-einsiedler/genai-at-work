# Split extraction, a trial — AI as a cognitive collaborator: Assimilation and accommodation in human–machine teaming for innovation (2302b8237300)

Four passes run 2026-11-04 01:04 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 38,289 input and 10,627 output tokens, about $0.20. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Innovation challenge | Participants engaged in a complex, open-ended innovation challenge, such as developing a novel digital product, reimagining customer service processes, or integrating sustainability principles. | Mid-career professionals in South Korea | p. 4 ✓ “Participants engaged in a complex, open-ended innovation challenge intended to mirror the ambiguity and multidimensionality of real-world organizational problems.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Individual No AI | Participants worked individually on the innovation challenge without access to GenAI. | Mid-career professionals | 92 | p. 6 ✓ “Individual No AI \| 92” | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support.” |
| T1 | T1 | yes | no_ai_concurrent | Team No AI | Participants worked in dyads on the innovation challenge without access to GenAI. | Mid-career professionals | 95 | p. 6 ✓ “Team No AI \| 95” | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support.” |
| T2 | T1 |  |  | Individual AI | Participants worked individually with access to GenAI (GPT-4) after a training module. | Mid-career professionals | 90 | p. 6 ✓ “Individual AI \| 90” | p. 4 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” |
| T3 | T1 |  |  | Team AI | Participants worked in dyads with access to GenAI (GPT-4) after a training module. | Mid-career professionals | 94 | p. 6 ✓ “Team AI \| 94” | p. 4 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” |
| T4 | T1 | yes | no_ai_concurrent | Pooled No AI | Participants worked on the innovation challenge without access to GenAI (pooled across individual and team conditions). | Mid-career professionals |  |  | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support.” |
| T5 | T1 |  |  | Pooled GenAI | Participants worked on the innovation challenge with access to GenAI (pooled across individual and team conditions). | Mid-career professionals |  |  | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Solution quality | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale adapted from Dell’Acqua et al. (2025).” |
| O2 | Solution novelty | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale adapted from Dell’Acqua et al. (2025).” |
| O3 | Solution feasibility | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale adapted from Dell’Acqua et al. (2025).” |
| O4 | Cross-functional knowledge integration | 7-point balance index | up | performance | rating | productivity_quality | output | Evaluated by experts who assigned a balance index ranging from 1 to 7. | p. 5 ✓ “Cross-functional knowledge integration was also evaluated by experts, who judged the extent to which technical and commercial perspectives were jointly represented.” |
| O5 | Positive emotional change | 7-point Likert change score | up | subjective |  | secondary_outcome | worker | Self-reports comparing pre- and post-task affective states. | p. 6 ✓ “Positive emotions like excitement and motivation, as well as negative emotions such as frustration and anxiety, were assessed on a 7-point Likert scale.” |
| O6 | Negative emotional change | 7-point Likert change score | down | subjective |  | secondary_outcome | worker | Self-reports comparing pre- and post-task affective states. | p. 6 ✓ “Positive emotions like excitement and motivation, as well as negative emotions such as frustration and anxiety, were assessed on a 7-point Likert scale.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 3 | In Innovation challenge, Individual AI versus Individual No AI on Solution quality, for full sample. | p. 6 ✓ “Individuals using GenAI outperformed those without it (β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall (β = 0.58, p < .001).” |
| E2 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 3 | In Innovation challenge, Individual AI versus Individual No AI on Solution novelty, for full sample. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E3 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 3 | In Innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for full sample. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E4 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 3 | In Innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for full sample. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E5 | T1 | T3 vs T1 | O1 | difference in AI effect by team vs individual structure |  | interaction | itt | Table 3 | In Innovation challenge, Team AI versus Team No AI on Solution quality, for difference in AI effect by team vs individual structure. | p. 6 ✓ “Individuals using GenAI outperformed those without it (β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall (β = 0.58, p < .001).” |
| E6 | T1 | T3 vs T1 | O2 | difference in AI effect by team vs individual structure |  | interaction | itt | Table 3 | In Innovation challenge, Team AI versus Team No AI on Solution novelty, for difference in AI effect by team vs individual structure. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E7 | T1 | T3 vs T1 | O3 | difference in AI effect by team vs individual structure |  | interaction | itt | Table 3 | In Innovation challenge, Team AI versus Team No AI on Solution feasibility, for difference in AI effect by team vs individual structure. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E8 | T1 | T3 vs T1 | O4 | difference in AI effect by team vs individual structure |  | interaction | itt | Table 3 | In Innovation challenge, Team AI versus Team No AI on Cross-functional knowledge integration, for difference in AI effect by team vs individual structure. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E9 | T1 | T5 vs T4 | O1 | full sample |  | ai_vs_no_ai | itt | Table 4 | In Innovation challenge, Pooled GenAI versus Pooled No AI on Solution quality, for full sample. | p. 6 ✓ “Causal mediation analysis revealed that accommodation mediated the relationship between GenAI use and innovation outcomes (see Table 4).” |
| E10 | T1 | T5 vs T4 | O2 | full sample |  | ai_vs_no_ai | itt | Table 4 | In Innovation challenge, Pooled GenAI versus Pooled No AI on Solution novelty, for full sample. | p. 6 ✓ “Causal mediation analysis revealed that accommodation mediated the relationship between GenAI use and innovation outcomes (see Table 4).” |
| E11 | T1 | T5 vs T4 | O3 | full sample |  | ai_vs_no_ai | itt | Table 4 | In Innovation challenge, Pooled GenAI versus Pooled No AI on Solution feasibility, for full sample. | p. 6 ✓ “Causal mediation analysis revealed that accommodation mediated the relationship between GenAI use and innovation outcomes (see Table 4).” |
| E12 | T1 | T5 vs T4 | O4 | full sample |  | ai_vs_no_ai | itt | Table 4 | In Innovation challenge, Pooled GenAI versus Pooled No AI on Cross-functional knowledge integration, for full sample. | p. 6 ✓ “Causal mediation analysis revealed that accommodation mediated the relationship between GenAI use and innovation outcomes (see Table 4).” |
| E13 | T1 | T5 vs T4 | O5 | full sample |  | ai_vs_no_ai | itt | Table 6 | In Innovation challenge, Pooled GenAI versus Pooled No AI on Positive emotional change, for full sample. | p. 6 ✓ “Emotional engagement also systematically differed, as individuals and teams using GenAI reported substantial increases in positive emotions.” |
| E14 | T1 | T5 vs T4 | O6 | full sample |  | ai_vs_no_ai | itt | Table 2 | In Innovation challenge, Pooled GenAI versus Pooled No AI on Negative emotional change, for full sample. | p. 6 ✓ “However, they also experienced somewhat greater frustration and anxiety compared to the baseline, reflecting the emotionally complex nature of accommodation.” |

## b. The exhibits as printed

### Table 1 (p. 2) — Research flow of the study.

Cells found on the page: 2/2 (table_cells).

| Stage | Content | Key Elements |
|---|---|---|
| Theoretical Framework | Piaget ’ s assimilation vs. accommodation applied to GenAI | Defines dual cognitive pathways for human – AI teaming |
| Hypotheses Development | Hypotheses 1 through 3 | Demonstrates the effects on innovation performance, knowledge integration, and emotional engagement |
| Methodology | 2 × 2 factorial field experiment ( N = 371 professionals) | Conditions: Individual vs. Team × GenAI vs. No GenAI |
| Data Collection | Multi-method approach | Surveys (cognitive strategy, affect), behavioral traces, qualitative interviews |
| Analysis | Quantitative & qualitative integration | OLS regression, mediation, robustness checks, thematic coding |
| Results | Empirical findings | GenAI improves outcomes; the accommodation pathway is the strongest driver |
| Qualitative Insights | Illustrative evidence | Participant quotes, contrasting prompt sequences |
| Discussion & Implications | Theoretical and practical contributions | Risks of over-accommodation, cultural boundary conditions, TOE, training, and ethics |
| Conclusion & Future Research | Contributions and agenda | Assimilation → accommodation as a temporal path; longitudinal studies |

### Table 2 (p. 6) — Descriptive statistics by experimental condition.

Cells found on the page: 28/28 (table_cells).

| Group | N | Quality M/SD | Novelty M/SD | Feasibility M/SD | Integration M/SD | Positive Emotion Δ | Negative Emotion Δ |
|---|---|---|---|---|---|---|---|
| Individual No AI | 92 | 6.2 / 0.8 | 5.8 / 0.9 | 6.4 / 0.7 | 4.2 / 0.6 | + 0.1 | 0.2 |
| Team No AI | 95 | 6.5 / 0.9 | 6.1 / 1.0 | 6.7 / 0.8 | 4.5 / 0.7 | + 0.3 | 0.3 |
| Individual AI | 90 | 7.3 / 0.7 | 7.1 / 0.8 | 7.1 / 0.6 | 5.8 / 0.5 | + 0.9 | 0.6 |
| Team AI | 94 | 7.5 / 0.6 | 7.4 / 0.7 | 7.3 / 0.5 | 6.1 / 0.5 | + 1.2 | 0.8 |

### Table 3 (p. 6) — Regression and ANOVA results (main effects of GenAI and collaboration).

Cells found on the page: 32/32 (table_cells).

| Dependent Variable | Predictor | β | SE | p-value |
|---|---|---|---|---|
| Quality | GenAI (vs. no AI) | .41 | .12 | < 0.01 |
|  | Collaboration (team) | .11 | .10 | n.s. |
|  | GenAI × Team | .58 | .15 | < 0.001 |
| Novelty | GenAI (vs. no AI) | .44 | .13 | < 0.01 |
|  | Collaboration (team) | .14 | .11 | n.s. |
|  | GenAI × Team | .52 | .14 | < 0.001 |
| Feasibility | GenAI (vs. no AI) | .38 | .11 | < 0.01 |
|  | Collaboration (team) | .09 | .12 | n.s. |
|  | GenAI × Team | .49 | .13 | < 0.01 |
| Integration | GenAI (vs. no AI) | .46 | .12 | < 0.01 |
|  | Collaboration (team) | .10 | .10 | n.s. |
|  | GenAI × Team | .50 | .13 | < 0.01 |

### Table 4 (p. 7) — Mediation analysis (accommodation as a mediator).

Cells found on the page: 16/16 (table_cells).

| Outcome Variable | Direct Effect of GenAI | Indirect Effect via Accommodation | % Mediated | Bootstrapped 95 % CI |
|---|---|---|---|---|
| Quality | .28** | .12* | 30 % | [.05, 0.21] |
| Novelty | .32** | .19** | 37 % | [.10, 0.28] |
| Feasibility | .26** | .08 | 24 % | [[.01, 0.16] |
| Integration | .31** | .13* | 29 % | [.06, 0.22] |

*Notes:* *Note : ** p < .01; p < .05. Indirect effects estimated via bootstrapping with 5000 resamples.

### Table 5 (p. 8) — Moderated mediation (emotional engagement as a moderator).

Cells found on the page: 10/10 (table_cells).

| Outcome Variable | Pathway | Interaction β | SE | p-value | Interpretation |
|---|---|---|---|---|---|
| Quality | Accommodation → Quality | .22 | .09 | < 0.05 | Positive emotions amplified accommodation ’ s effect |
| Novelty | Accommodation → Novelty | .19 | .08 | < 0.05 | Higher positive emotions strengthened novelty outcomes |
| Feasibility | Accommodation → Feasibility | .07 | .10 | n.s. | No significant moderation effect |
| Integration | Accommodation → Integration | .11 | .09 | n.s. | Moderation effects are weaker for integration outcomes |

### Table 6 (p. 8) — Summary of hypothesis test results.

Cells found on the page: 14/14 (table_cells).

| Hypothesis | Statement | Result | Support | Key Evidence |
|---|---|---|---|---|
| H1 – 1 | GenAI users show higher innovation performance | Confirmed | Yes | GenAI groups had significantly higher quality scores |
| H1 – 2 | Teams outperform individuals in innovation quality | Confirmed | Yes | Team effect: β = 0.336, p < .001 |
| H1 – 3 | Accommodation leads to higher innovation performance than assimilation | Confirmed | Yes | Accommodation effect: β = 0.337, p < .001 |
| H2 – 1 | GenAI use improves cross- functional knowledge integration | Partially Confirmed | Partial | Group means support the AI effect; weak main team effect |
| H2 – 2 | Accommodation improves knowledge integration more than assimilation | Confirmed | Yes | β = 0.642, p < .001 |
| H2 – 3 | Teams using GenAI show stronger integration than individuals | Not confirmed | No | Team effect not significant |
| H3 – 1 | GenAI use increases positive emotional engagement | Confirmed | Yes | Δ Emotion ↑ in GenAI groups (Team: + 1.2) |
| H3 – 2 | Accommodation improves emotional engagement more than assimilation | Confirmed | Yes | β = 0.520, p < .001 |
| H3 – 3 | Emotional engagement mediates the effect of accommodation on innovation | Supported (via mediation) | Yes | Mediation models show indirect effects via Δ emotion |

### Appendix A (p. 10) — Survey instruments and measurement details.

Cells found on the page: 16/16 (table_cells).

| Section | Variable | Sample Item | Scale | Purpose / Use |
|---|---|---|---|---|
| Pre-task | Demographics | Age, gender, job function, years of work experience | Open-ended / MCQ | Control variables |
|  | Prior GenAI experience | “ Have you used GenAI before? ” | 4-point categorical | Covariate; stratification |
|  | Digital literacy | “ I am confident in using digital platforms. ” | 7-point Likert | Control variable |
|  | Baseline emotion | “ I feel energized for the upcoming task. ” | 7-point Likert | Baseline for Δ emotion |
|  | Baseline anxiety | “ I feel anxious about the upcoming task. ” | 7-point Likert | Reverse-coded; baseline control |
| Post- task | Cognitive Strategy | “ GenAI helped me rethink the nature of the task. ” | 7-point Likert | Mediator (Accommodation) |
|  |  | “ I applied GenAI without changing how I usually work. ” | 7-point Likert | Mediator (Assimilation) |
|  |  | “ Interacting with GenAI made me redefine my approach. ” | 7-point Likert | Mediator (Accommodation) |
|  |  | “ I used GenAI primarily to speed up tasks I already knew how to do. ” | 7-point Likert | Mediator (Assimilation) |
|  | Emotional Engagement | “ After the task, I feel more excited and energized. ” | 7-point Likert | Outcome (Positive affect) |
|  |  | “ I feel more motivated to solve similar problems. ” | 7-point Likert | Outcome (Positive affect) |
|  |  | “ I experienced moments of frustration. ” | 7-point Likert | Outcome (Negative affect; reverse-coded) |
|  |  | “ I felt anxious during the task. ” | 7-point Likert | Outcome (Negative affect) |
|  | Perceived Performance | “ I believe my solution was among the best 10 %. ” | Likert / Binary | Supplementary outcome |
|  |  | “ My final solution is highly feasible in practice. ” | 7-point Likert | Supplementary outcome |
|  | Technology Acceptance | “ I would use GenAI again for a similar task. ” | 7-point Likert | Exploratory measure |
|  |  | “ I am confident in using GenAI as a collaborator. ” | 7-point Likert | Exploratory measure |
|  | Open-Ended Reflection | “ Did GenAI change how you approached the problem? ” | Open-ended | Qualitative validation of cognitive strategy |

### Fig. 1 (p. 4) — Research Framework.

Conceptual framework diagram showing theoretical pathways between AI use, collaboration structure, and innovation performance.

### Numbers stated in the text

- p. 2 ✓ “To test our hypotheses, we conducted a randomized 2 × 2 factorial field experiment with 371 professionals working in technology, marketing, and R & D in South Korea.” — Sample size for the study
- p. 5 ✓ “The study recruited 371 mid-career professionals from various industries, including information technology, manufacturing, consumer goods, healthcare, finance, and digital services.” — Details of the sample recruited
- p. 5 ✓ “Functional representation was balanced across research and development (32 %), marketing (28 %), planning and strategy (25 %), and other roles like operations and consulting (15 %).” — Functional roles representation in the sample
- p. 5 ✓ “The sample included male and female professionals, with a median of 12 years of work experience, capturing perspectives across career stages.” — Median work experience of participants
- p. 5 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” — Duration of the training module for the AI arm
- p. 5 ✓ “Subsequently, all participants entered a 90-minute problem-solving phase, either working alone or in dyads.” — Duration of the problem-solving task arm
- p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale adapted from Dell ’ Acqua et al. (2025) .” — Scale used to measure innovation outcomes
- p. 5 ✓ “Raters were blind to participant conditions and identity, and inter-rater reliability was acceptable (ICC2 = 0.51).” — Inter-rater reliability score for assessments
- p. 5 ✓ “A balance index ranging from 1 (functionally skewed) to 7 (fully integrated) was applied, with 4 indicating a balanced integration of perspectives.” — Scoring details for cross-functional knowledge integration
- p. 6 ✓ “Independent coders achieved 89 % inter-rater reliability, with discrepancies resolved through consensus.” — Inter-rater reliability of qualitative thematic coding
- p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” — Outcome scores for team-based GenAI users
- p. 6 ✓ “Individuals using GenAI outperformed those without it ( β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall ( β = 0.58, p < .001).” — Performance regression effects for individuals and teams using GenAI
- p. 6 ✓ “Teams without GenAI did not significantly outperform individuals without it ( β = 0.11, n.s.), suggesting that collaboration alone does not drive performance gains.” — Performance regression effect comparing teams without AI to individuals without AI
- p. 7 ✓ “Specifically, accommodation explained 37 % of GenAI ’ s indirect effect on novelty and 29 % of its effect on integration.” — Mediation effect sizes of accommodation on novelty and integration
- p. 8 ✓ “Across a randomized 2 × 2 field experiment involving 371 professionals, our findings demonstrate that GenAI consistently enhances innovation outcomes, but its transformative potential is primarily realized through cognitive accommodation.” — Sample size mentioned summarizing the experiment
- p. 9 ✓ “Building on Piaget ’ s framework of assimilation and accommodation, we conducted a randomized 2 × 2 field experiment with 371 professionals.” — Sample size restated in the conclusion

## c. The estimates mapped to the estimands

### E1 — In Innovation challenge, Individual AI versus Individual No AI on Solution quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 3, panel Quality, col β, row GenAI (vs. no AI) | OLS regression for main effects of GenAI |  |  |  |  |  |  | 371 | .41 | 0.41 | regression_coefficient |  | 0.12 |  |  | < 0.01 |  |  | p. 6 ✓ “Quality \| GenAI (vs. no AI) \| .41 \| .12 \| < 0.01” | p. 6 ✓ “Individuals using GenAI outperformed those without it ( β = 0.41, p < .01)” |
| est_1b | supporting | Table 2, col Quality M/SD, row Individual AI | Descriptive group means | 92 | 6.2 | 0.8 | 90 | 7.3 | 0.7 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| 6.2 / 0.8 ... Individual AI \| 90 \| 7.3 / 0.7” |  |

*Why est_1 is the main estimate:* Main regression table testing the study's primary hypotheses, explicitly highlighted in the text.

### E2 — In Innovation challenge, Individual AI versus Individual No AI on Solution novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 3, panel Novelty, col β, row GenAI (vs. no AI) | OLS regression for main effects of GenAI |  |  |  |  |  |  | 371 | .44 | 0.44 | regression_coefficient |  | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “Novelty \| GenAI (vs. no AI) \| .44 \| .13 \| < 0.01” |  |
| est_2b | supporting | Table 2, col Novelty M/SD, row Individual AI | Descriptive group means | 92 | 5.8 | 0.9 | 90 | 7.1 | 0.8 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| 5.8 / 0.9 ... Individual AI \| 90 \| 7.1 / 0.8” |  |

*Why est_2 is the main estimate:* Reported in the main regression table used to test the study's hypotheses.

### E3 — In Innovation challenge, Individual AI versus Individual No AI on Solution feasibility, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 3, panel Feasibility, col β, row GenAI (vs. no AI) | OLS regression for main effects of GenAI |  |  |  |  |  |  | 371 | .38 | 0.38 | regression_coefficient |  | 0.11 |  |  | < 0.01 |  |  | p. 6 ✓ “Feasibility \| GenAI (vs. no AI) \| .38 \| .11 \| < 0.01” |  |
| est_3b | supporting | Table 2, col Feasibility M/SD, row Individual AI | Descriptive group means | 92 | 6.4 | 0.7 | 90 | 7.1 | 0.6 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| 6.4 / 0.7 ... Individual AI \| 90 \| 7.1 / 0.6” |  |

*Why est_3 is the main estimate:* Reported in the main regression table used to test the study's hypotheses.

### E4 — In Innovation challenge, Individual AI versus Individual No AI on Cross-functional knowledge integration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 3, panel Integration, col β, row GenAI (vs. no AI) | OLS regression for main effects of GenAI |  |  |  |  |  |  | 371 | .46 | 0.46 | regression_coefficient |  | 0.12 |  |  | < 0.01 |  |  | p. 6 ✓ “Integration \| GenAI (vs. no AI) \| .46 \| .12 \| < 0.01” |  |
| est_4b | supporting | Table 2, col Integration M/SD, row Individual AI | Descriptive group means | 92 | 4.2 | 0.6 | 90 | 5.8 | 0.5 |  |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| 4.2 / 0.6 ... Individual AI \| 90 \| 5.8 / 0.5” |  |

*Why est_4 is the main estimate:* Reported in the main regression table used to test the study's hypotheses.

### E5 — In Innovation challenge, Team AI versus Team No AI on Solution quality, for difference in AI effect by team vs individual structure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 3, panel Quality, col β, row GenAI × Team | OLS regression for interaction effect of GenAI and Team collaboration |  |  |  |  |  |  | 371 | .58 | 0.58 | interaction |  | 0.15 |  |  | < 0.001 |  |  | p. 6 ✓ “Quality \| GenAI × Team \| .58 \| .15 \| < 0.001” | p. 6 ✓ “and teams using GenAI achieved the strongest results overall ( β = 0.58, p < .001).” |

*Why est_5 is the main estimate:* Text emphasizes that teams using GenAI achieved the strongest results overall, confirming the interaction effect.

### E6 — In Innovation challenge, Team AI versus Team No AI on Solution novelty, for difference in AI effect by team vs individual structure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 3, panel Novelty, col β, row GenAI × Team | OLS regression for interaction effect of GenAI and Team collaboration |  |  |  |  |  |  | 371 | .52 | 0.52 | interaction |  | 0.14 |  |  | < 0.001 |  |  | p. 6 ✓ “Novelty \| GenAI × Team \| .52 \| .14 \| < 0.001” |  |

*Why est_6 is the main estimate:* Reported in the main regression table used to test the study's hypotheses.

### E7 — In Innovation challenge, Team AI versus Team No AI on Solution feasibility, for difference in AI effect by team vs individual structure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 3, panel Feasibility, col β, row GenAI × Team | OLS regression for interaction effect of GenAI and Team collaboration |  |  |  |  |  |  | 371 | .49 | 0.49 | interaction |  | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “Feasibility \| GenAI × Team \| .49 \| .13 \| < 0.01” |  |

*Why est_7 is the main estimate:* Reported in the main regression table used to test the study's hypotheses.

### E8 — In Innovation challenge, Team AI versus Team No AI on Cross-functional knowledge integration, for difference in AI effect by team vs individual structure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 3, panel Integration, col β, row GenAI × Team | OLS regression for interaction effect of GenAI and Team collaboration |  |  |  |  |  |  | 371 | .50 | 0.5 | interaction |  | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “Integration \| GenAI × Team \| .50 \| .13 \| < 0.01” |  |

*Why est_8 is the main estimate:* Reported in the main regression table used to test the study's hypotheses.

### E9 — In Innovation challenge, Pooled GenAI versus Pooled No AI on Solution quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 4, col Direct Effect of GenAI, row Quality | Mediation analysis, direct effect path of GenAI |  |  |  |  |  |  | 371 | .28** | 0.28 | regression_coefficient |  |  |  |  | ** |  |  | p. 7 ✓ “Quality \| .28** \| .12* \| 30 % \| [.05, 0.21]” |  |

*Why est_9 is the main estimate:* Reported as the direct effect in the main mediation analysis table.

### E10 — In Innovation challenge, Pooled GenAI versus Pooled No AI on Solution novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 4, col Direct Effect of GenAI, row Novelty | Mediation analysis, direct effect path of GenAI |  |  |  |  |  |  | 371 | .32** | 0.32 | regression_coefficient |  |  |  |  | ** |  |  | p. 7 ✓ “Novelty \| .32** \| .19** \| 37 % \| [.10, 0.28]” |  |

*Why est_10 is the main estimate:* Reported as the direct effect in the main mediation analysis table.

### E11 — In Innovation challenge, Pooled GenAI versus Pooled No AI on Solution feasibility, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 4, col Direct Effect of GenAI, row Feasibility | Mediation analysis, direct effect path of GenAI |  |  |  |  |  |  | 371 | .26** | 0.26 | regression_coefficient |  |  |  |  | ** |  |  | p. 7 ✓ “Feasibility \| .26** \| .08 \| 24 % \| [[.01, 0.16]” |  |

*Why est_11 is the main estimate:* Reported as the direct effect in the main mediation analysis table.

### E12 — In Innovation challenge, Pooled GenAI versus Pooled No AI on Cross-functional knowledge integration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 4, col Direct Effect of GenAI, row Integration | Mediation analysis, direct effect path of GenAI |  |  |  |  |  |  | 371 | .31** | 0.31 | regression_coefficient |  |  |  |  | ** |  |  | p. 7 ✓ “Integration \| .31** \| .13* \| 29 % \| [.06, 0.22]” |  |

*Why est_12 is the main estimate:* Reported as the direct effect in the main mediation analysis table.

### E13 — In Innovation challenge, Pooled GenAI versus Pooled No AI on Positive emotional change, for full sample.

*No estimate mapped.*

### E14 — In Innovation challenge, Pooled GenAI versus Pooled No AI on Negative emotional change, for full sample.

*No estimate mapped.*

### Estimands without a number

- E13: The exhibits do not report a pooled group effect or pooled means for GenAI versus No AI on positive emotional change. Table 2 reports means for the four separate subgroups only, and Table 6 only quotes the team mean.
- E14: The exhibits do not report a pooled group effect or pooled means for GenAI versus No AI on negative emotional change. Table 2 reports means for the four separate subgroups only.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Rows 'Team No AI' and 'Team AI' for all outcomes, and rows 'Individual No AI' and 'Individual AI' for Positive Emotion Δ and Negative Emotion Δ: Descriptive means for team-based conditions on all outcomes, and individual-based conditions on emotional change, which lack corresponding estimands.
- Table 3, Row 'Collaboration (team)' for Quality, Novelty, Feasibility, Integration: Main effect of team collaboration versus individual structure on innovation outcomes in the absence of AI.
- Table 4, Columns 'Indirect Effect via Accommodation', '% Mediated', and 'Bootstrapped 95 % CI' for all rows: Mediation effect of accommodation on the relationship between GenAI use and innovation outcomes.
- Table 5, Columns 'Interaction β', 'SE', 'p-value' for all rows: Moderating effect of emotional engagement on the pathway from accommodation to innovation outcomes.
- Table 6, Row 'H1 – 2', result 'β = 0.336': Overall regression effect of teams on innovation quality.
- Table 6, Row 'H1 – 3', result 'β = 0.337': Overall effect of cognitive accommodation on innovation performance.
- Table 6, Row 'H2 – 2', result 'β = 0.642': Effect of accommodation on cross-functional knowledge integration.
- Table 6, Row 'H3 – 2', result 'β = 0.520': Effect of accommodation on emotional engagement.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null (p. 5 ✓) |
| period_start_month | null |
| period_end_year | null (p. 5 ✓) |
| period_end_month | null |
| sample_size | 371 (p. 2 ✓) |
| preregistered | "not_stated" (p. 2 ✓) |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | ["productivity", "substitute_complement"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Innovation challenge" |
| task_label | "ideation" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Individual No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "mid-career professionals from various industries" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 92 (p. 6 ✓) |
| arm_description | "Participants worked individually on the innovation challenge without access to GenAI." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Team No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "mid-career professionals from various industries" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 95 (p. 6 ✓) |
| arm_description | "Participants worked in dyads on the innovation challenge without access to GenAI." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Individual AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "mid-career professionals from various industries" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 90 (p. 6 ✓) |
| arm_description | "Participants worked individually with access to GenAI (GPT-4) after a training module." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Team AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "mid-career professionals from various industries" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "Participants worked in dyads with access to GenAI (GPT-4) after a training module." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Pooled No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "mid-career professionals from various industries" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Participants worked on the innovation challenge without access to GenAI (pooled across individual and team conditions)." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✗) |
| ai_role | "none" (p. 6 ✗) |
| is_agentic | null (p. 6 ✗) |
| ai_measure | null (p. 6 ✗) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Pooled GenAI" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "mid-career professionals from various industries" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Participants worked on the innovation challenge with access to GenAI (pooled across individual and team conditions)." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 28 result row(s) (12 reference-arm rows, 24 marked main). Quotes found: 133/137.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Solution quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Quality, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Solution quality | full sample |  | main | ✓ |  |  |  | .41 | 0.12 | < 0.01 | Table 3, panel Quality, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Solution quality | full sample |  | supporting |  | 90 | 7.3 | 0.7 |  |  |  | Table 2, col Quality M/SD, row Individual AI |
| T1 | C |  | Solution novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Novelty, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Solution novelty | full sample |  | main | ✓ |  |  |  | .44 | 0.13 | < 0.01 | Table 3, panel Novelty, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Solution novelty | full sample |  | supporting |  | 90 | 7.1 | 0.8 |  |  |  | Table 2, col Novelty M/SD, row Individual AI |
| T1 | C |  | Solution feasibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Feasibility, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Solution feasibility | full sample |  | main | ✓ |  |  |  | .38 | 0.11 | < 0.01 | Table 3, panel Feasibility, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Solution feasibility | full sample |  | supporting |  | 90 | 7.1 | 0.6 |  |  |  | Table 2, col Feasibility M/SD, row Individual AI |
| T1 | C |  | Cross-functional knowledge integration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Integration, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Cross-functional knowledge integration | full sample |  | main | ✓ |  |  |  | .46 | 0.12 | < 0.01 | Table 3, panel Integration, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Cross-functional knowledge integration | full sample |  | supporting |  | 90 | 5.8 | 0.5 |  |  |  | Table 2, col Integration M/SD, row Individual AI |
| T1 | T1 |  | Solution quality | difference in AI effect by team vs individual structure |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Quality, col β, row GenAI × Team |
| T1 | T3 | T1 | Solution quality | difference in AI effect by team vs individual structure |  | main | ✓ |  |  |  | .58 | 0.15 | < 0.001 | Table 3, panel Quality, col β, row GenAI × Team |
| T1 | T1 |  | Solution novelty | difference in AI effect by team vs individual structure |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Novelty, col β, row GenAI × Team |
| T1 | T3 | T1 | Solution novelty | difference in AI effect by team vs individual structure |  | main | ✓ |  |  |  | .52 | 0.14 | < 0.001 | Table 3, panel Novelty, col β, row GenAI × Team |
| T1 | T1 |  | Solution feasibility | difference in AI effect by team vs individual structure |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Feasibility, col β, row GenAI × Team |
| T1 | T3 | T1 | Solution feasibility | difference in AI effect by team vs individual structure |  | main | ✓ |  |  |  | .49 | 0.13 | < 0.01 | Table 3, panel Feasibility, col β, row GenAI × Team |
| T1 | T1 |  | Cross-functional knowledge integration | difference in AI effect by team vs individual structure |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Integration, col β, row GenAI × Team |
| T1 | T3 | T1 | Cross-functional knowledge integration | difference in AI effect by team vs individual structure |  | main | ✓ |  |  |  | .50 | 0.13 | < 0.01 | Table 3, panel Integration, col β, row GenAI × Team |
| T1 | T4 |  | Solution quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Quality |
| T1 | T5 | T4 | Solution quality | full sample |  | main | ✓ |  |  |  | .28** |  | ** | Table 4, col Direct Effect of GenAI, row Quality |
| T1 | T4 |  | Solution novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Novelty |
| T1 | T5 | T4 | Solution novelty | full sample |  | main | ✓ |  |  |  | .32** |  | ** | Table 4, col Direct Effect of GenAI, row Novelty |
| T1 | T4 |  | Solution feasibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Feasibility |
| T1 | T5 | T4 | Solution feasibility | full sample |  | main | ✓ |  |  |  | .26** |  | ** | Table 4, col Direct Effect of GenAI, row Feasibility |
| T1 | T4 |  | Cross-functional knowledge integration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Integration |
| T1 | T5 | T4 | Cross-functional knowledge integration | full sample |  | main | ✓ |  |  |  | .31** |  | ** | Table 4, col Direct Effect of GenAI, row Integration |

### Checks: 5 failing, 71 warnings

- **fail** `tasks[0].arms[4].ai_model` quote_not_found: quote not found in the PDF text (p. 6): "participants in non-AI conditions"
- **fail** `tasks[0].arms[4].ai_role` quote_not_found: quote not found in the PDF text (p. 6): "participants in non-AI conditions"
- **fail** `tasks[0].arms[4].is_agentic` quote_not_found: quote not found in the PDF text (p. 6): "participants in non-AI conditions"
- **fail** `tasks[0].arms[4].ai_measure` quote_not_found: quote not found in the PDF text (p. 6): "participants in non-AI conditions"
- **fail** `tasks[0].arms` several_baselines: more than one baseline arm
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `estimates[est_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Quality', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_1b]` number_not_in_source_row: mean_ref = 6.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Novelty', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Feasibility', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_3b]` number_not_in_source_row: mean_ref = 6.4 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_4]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Integration', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_4b]` number_not_in_source_row: mean_ref = 4.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_5]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Quality', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[est_6]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Novelty', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[est_7]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Feasibility', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[est_8]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Integration', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **info** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “Individual No AI” of Table 2 carries coefficients but no estimate cites it
- **info** `exhibits[Table 2].panels[0].rows[1]` exhibit_row_unreferenced: row “Team No AI” of Table 2 carries coefficients but no estimate cites it
- **info** `exhibits[Table 2].panels[0].rows[3]` exhibit_row_unreferenced: row “Team AI” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[6]` exhibit_column_unreferenced: column “Positive Emotion Δ” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[7]` exhibit_column_unreferenced: column “Negative Emotion Δ” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “Indirect Effect via Accommodation” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “% Mediated” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[4]` exhibit_column_unreferenced: column “Bootstrapped 95 % CI” of Table 4 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T1 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T1 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T1 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T1 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T1 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T1 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T4 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T4 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T4 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T4 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T4 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs T4 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T1 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T4 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T4 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T4 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T4 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T4 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs T4 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C on O6
- …
