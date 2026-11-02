# Split extraction, a trial — AI as a cognitive collaborator: Assimilation and accommodation in human–machine teaming for innovation (2302b8237300)

Four passes run 2026-11-02 06:59 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 99,434 input and 66,190 output tokens, about $0.99. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Open-ended innovation challenge | Participants completed a 90-minute open-ended innovation challenge either individually or in teams, such as developing a novel digital product or reimagining customer service processes. | 371 mid-career professionals | p. 5 ✓ “Participants engaged in a complex, open-ended innovation challenge intended to mirror the ambiguity and multidimensionality of real-world organizational problems.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Individual No AI | Working individually without GenAI support. | Mid-career professionals | 92 | p. 6 ✓ “Individual No AI 92 6.2 / 0.8” | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support.” |
| T1 | T1 |  |  | Team No AI | Working in dyads without GenAI support. | Mid-career professionals | 95 | p. 6 ✓ “Team No AI 95 6.5 / 0.9” | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support.” |
| T2 | T1 |  |  | Individual AI | Working individually with a 45-minute training module on prompt engineering and access to GPT-4. | Mid-career professionals | 90 | p. 6 ✓ “Individual AI 90 7.3 / 0.7” | p. 5 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” |
| T3 | T1 |  |  | Team AI | Working in dyads with a 45-minute training module on prompt engineering and access to GPT-4. | Mid-career professionals | 94 | p. 6 ✓ “Team AI 94 7.5 / 0.6” | p. 5 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Quality | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale” |
| O2 | Novelty | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale” |
| O3 | Feasibility | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale” |
| O4 | Integration | 1 to 7 index | up | performance | rating | productivity_quality | output | Evaluated by experts rating the balance of functional integration. | p. 5 ✓ “Cross-functional knowledge integration was also evaluated by experts, who judged the extent to which technical and commercial perspectives were jointly represented.” |
| O5 | Positive Emotion Change | 7-point Likert scale change | up | subjective |  | secondary_outcome | worker | Change scores computed from pre- and post-task self-reports. | p. 6 ✓ “Emotional engagement was measured by comparing participants’ pre- and post-task self-reports of affective states. Positive emotions like excitement and motivation” |
| O6 | Negative Emotion Change | 7-point Likert scale change | down | subjective |  | secondary_outcome | worker | Change scores computed from pre- and post-task self-reports. | p. 6 ✓ “Emotional engagement was measured by comparing participants’ pre- and post-task self-reports of affective states. ... negative emotions such as frustration and anxiety” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 3 | In T1, T2 versus C1 on Quality, for full sample | p. 6 ✓ “Individuals using GenAI outperformed those without it (β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall (β = 0.58, p < .001).” |
| E2 | T1 | T1 vs C | O1 | full sample |  | other | itt | Table 3 | In T1, T1 versus C1 on Quality, for full sample | p. 6 ✓ “Teams without GenAI did not significantly outperform individuals without it (β = 0.11, n.s.), suggesting that collaboration alone does not drive performance gains.” |
| E3 | T1 | T3 vs T1 | O1 | full sample |  | ai_vs_no_ai | itt | Table 2 | In T1, T3 versus T1 on Quality, for full sample | p. 6 ✓ “Notably, participants using GenAI consistently outperformed those in non-AI conditions in terms of solution quality, novelty, feasibility, and cross-functional knowledge integration.” |
| E4 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 3 | In T1, T2 versus C1 on Novelty, for full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E5 | T1 | T1 vs C | O2 | full sample |  | other | itt | Table 3 | In T1, T1 versus C1 on Novelty, for full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E6 | T1 | T3 vs T1 | O2 | full sample |  | ai_vs_no_ai | itt | Table 2 | In T1, T3 versus T1 on Novelty, for full sample | p. 6 ✓ “Notably, participants using GenAI consistently outperformed those in non-AI conditions in terms of solution quality, novelty, feasibility, and cross-functional knowledge integration.” |
| E7 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 3 | In T1, T2 versus C1 on Feasibility, for full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E8 | T1 | T1 vs C | O3 | full sample |  | other | itt | Table 3 | In T1, T1 versus C1 on Feasibility, for full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E9 | T1 | T3 vs T1 | O3 | full sample |  | ai_vs_no_ai | itt | Table 2 | In T1, T3 versus T1 on Feasibility, for full sample | p. 6 ✓ “Notably, participants using GenAI consistently outperformed those in non-AI conditions in terms of solution quality, novelty, feasibility, and cross-functional knowledge integration.” |
| E10 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai | itt | Table 3 | In T1, T2 versus C1 on Integration, for full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E11 | T1 | T1 vs C | O4 | full sample |  | other | itt | Table 3 | In T1, T1 versus C1 on Integration, for full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E12 | T1 | T3 vs T1 | O4 | full sample |  | ai_vs_no_ai | itt | Table 2 | In T1, T3 versus T1 on Integration, for full sample | p. 6 ✓ “Notably, participants using GenAI consistently outperformed those in non-AI conditions in terms of solution quality, novelty, feasibility, and cross-functional knowledge integration.” |
| E13 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai | itt | Table 2 | In T1, T2 versus C1 on Positive Emotion Change, for full sample | p. 6 ✓ “Emotional engagement also systematically differed, as individuals and teams using GenAI reported substantial increases in positive emotions.” |
| E14 | T1 | T3 vs T1 | O5 | full sample |  | ai_vs_no_ai | itt | Table 2 | In T1, T3 versus T1 on Positive Emotion Change, for full sample | p. 6 ✓ “Emotional engagement also systematically differed, as individuals and teams using GenAI reported substantial increases in positive emotions.” |
| E15 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai | itt | Table 2 | In T1, T2 versus C1 on Negative Emotion Change, for full sample | p. 6 ✓ “However, they also experienced somewhat greater frustration and anxiety compared to the baseline, reflecting the emotionally complex nature of accommodation.” |
| E16 | T1 | T3 vs T1 | O6 | full sample |  | ai_vs_no_ai | itt | Table 2 | In T1, T3 versus T1 on Negative Emotion Change, for full sample | p. 6 ✓ “However, they also experienced somewhat greater frustration and anxiety compared to the baseline, reflecting the emotionally complex nature of accommodation.” |
| E17 | T1 | T3 vs T2 | O1 | full sample |  | interaction | itt | Table 3 | In T1, T3 versus T2 on Quality, for full sample | p. 6 ✓ “Individuals using GenAI outperformed those without it (β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall (β = 0.58, p < .001).” |
| E18 | T1 | T3 vs T2 | O2 | full sample |  | interaction | itt | Table 3 | In T1, T3 versus T2 on Novelty, for full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E19 | T1 | T3 vs T2 | O3 | full sample |  | interaction | itt | Table 3 | In T1, T3 versus T2 on Feasibility, for full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |
| E20 | T1 | T3 vs T2 | O4 | full sample |  | interaction | itt | Table 3 | In T1, T3 versus T2 on Integration, for full sample | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes (see Table 3).” |

## b. The exhibits as printed

### Table 1 (p. 2) — Research flow of the study.

Cells found on the page: 2/2 (table_cells).

| Stage | Content | Key Elements |
|---|---|---|
| Theoretical Framework | Piaget ’ s assimilation vs. accommodation applied to GenAI | Defines dual cognitive pathways for human – AI teaming |
| Hypotheses Development | Hypotheses 1 through 3 | Demonstrates the effects on innovation performance, knowledge integration, and emotional engagement |
| Methodology | 2 t 2 factorial field experiment ( N = 371 professionals) | Conditions: Individual vs. Team t GenAI vs. No GenAI |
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
|  | GenAI t Team | .58 | .15 | < 0.001 |
| Novelty | GenAI (vs. no AI) | .44 | .13 | < 0.01 |
|  | Collaboration (team) | .14 | .11 | n.s. |
|  | GenAI t Team | .52 | .14 | < 0.001 |
| Feasibility | GenAI (vs. no AI) | .38 | .11 | < 0.01 |
|  | Collaboration (team) | .09 | .12 | n.s. |
|  | GenAI t Team | .49 | .13 | < 0.01 |
| Integration | GenAI (vs. no AI) | .46 | .12 | < 0.01 |
|  | Collaboration (team) | .10 | .10 | n.s. |
|  | GenAI t Team | .50 | .13 | < 0.01 |

### Table 4 (p. 7) — Mediation analysis (accommodation as a mediator).

Cells found on the page: 16/16 (table_cells).

| Outcome Variable | Direct Effect of GenAI | Indirect Effect via Accommodation | % Mediated | Bootstrapped 95 % CI |
|---|---|---|---|---|
| Quality | .28** | .12* | 30 % | [.05, 0.21] |
| Novelty | .32** | .19** | 37 % | [.10, 0.28] |
| Feasibility | .26** | .08 | 24 % | [.01, 0.16] |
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

Theoretical diagram depicting the relationships between variables, showing no numerical estimates.

### Numbers stated in the text

- p. 2 ✓ “To test our hypotheses, we conducted a randomized 2 × 2 factorial field experiment with 371 professionals working in technology, mar keting, and R & D in South Korea” — Sample size and experimental design.
- p. 5 ✓ “The study recruited 371 mid-career professionals from various industries, including information technology, manufacturing, consumer goods, healthcare, finance, and digital services.” — Sample size and participant background.
- p. 5 ✓ “Functional representation was balanced across research and development (32 %), marketing (28 %), planning and strategy (25 %), and other roles like operations and consulting (15 %).” — Distribution of sample by job function.
- p. 5 ✓ “The sample included male and female professionals, with a median of 12 years of work experience, capturing perspectives across career stages.” — Median years of work experience of participants.
- p. 5 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” — Duration of the AI training module.
- p. 5 ✓ “Subsequently, all participants entered a 90-minute problem-solving phase, either working alone or in dyads.” — Duration of the problem-solving task.
- p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale adapted from Dell ’ Acqua et al. (2025).” — Scale used to measure innovation outcomes.
- p. 5 ✓ “Raters were blind to participant conditions and identity, and inter-rater reliability was acceptable (ICC2 = 0.51).” — Inter-rater reliability score for expert assessments.
- p. 5 ✓ “A balance index ranging from 1 (functionally skewed) to 7 (fully integrated) was applied, with 4 indicating a balanced integration of perspectives.” — Measurement scale for cross-functional knowledge integration.
- p. 6 ✓ “Independent coders achieved 89 % inter-rater reliability, with discrepancies resolved through consensus.” — Inter-rater reliability score for qualitative thematic coding.
- p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” — Descriptive statistics for outcomes in the team-based GenAI condition.
- p. 6 ✓ “Individuals using GenAI outperformed those without it ( β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall ( β = 0.58, p < .001).” — Effect sizes of GenAI on innovation outcomes for individuals and teams.
- p. 6 ✓ “Teams without GenAI did not significantly outperform individuals without it ( β = 0.11, n.s.), suggesting that collaboration alone does not drive performance gains.” — Performance comparison between teams without GenAI and individuals without GenAI.
- p. 6 ✓ “Specifically, accommodation explained 37 % of GenAI ’ s indirect effect on novelty and 29 % of its effect on integration.” — Percentage of GenAI's effect mediated by cognitive accommodation.
- p. 9 ✓ “Building on Piaget ’ s framework of assimilation and accommo dation, we conducted a randomized 2 × 2 field experiment with 371 professionals” — Sample size and experimental design summary.

## c. The estimates mapped to the estimands

### E1 — In T1, T2 versus C1 on Quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | Table 3, col β, row GenAI (vs. no AI) | OLS regression |  |  |  |  |  |  | 371 | .41 | 0.41 | regression_coefficient |  | 0.12 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI (vs. no AI) \| .41 \| .12 \| < 0.01” | p. 6 ✓ “Individuals using GenAI outperformed those without it ( β = 0.41, p < .01)” |
| est_E1_means | robustness | Table 2, col Quality M/SD, row Individual AI | Raw means | 92 | 6.2 | 0.8 | 90 | 7.3 | 0.7 | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| 6.2 / 0.8  Individual AI \| 90 \| 7.3 / 0.7” |  |

*Why est_E1_main is the main estimate:* Reported as the primary regression coefficient for the main effect of GenAI in the results table and text.

### E2 — In T1, T1 versus C1 on Quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | Table 3, col β, row Collaboration (team) | OLS regression |  |  |  |  |  |  | 371 | .11 | 0.11 | regression_coefficient |  | 0.1 |  |  | n.s. |  |  | p. 6 ✓ “Collaboration (team) \| .11 \| .10 \| n.s.” | p. 6 ✓ “Teams without GenAI did not significantly outperform individuals without it ( β = 0.11, n.s.)” |
| est_E2_means | robustness | Table 2, col Quality M/SD, row Team No AI | Raw means | 92 | 6.2 | 0.8 | 95 | 6.5 | 0.9 | 187 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| 6.2 / 0.8  Team No AI \| 95 \| 6.5 / 0.9” |  |

*Why est_E2_main is the main estimate:* Reported as the primary regression coefficient for the main effect of collaboration.

### E3 — In T1, T3 versus T1 on Quality, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | Table 2, col Quality M/SD, row Team AI | Raw means | 95 | 6.5 | 0.9 | 94 | 7.5 | 0.6 | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team No AI \| 95 \| 6.5 / 0.9  Team AI \| 94 \| 7.5 / 0.6” | p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” |

*Why est_E3_main is the main estimate:* Only descriptive raw means are reported for this particular contrast in the exhibits.

### E4 — In T1, T2 versus C1 on Novelty, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_main | main | Table 3, col β, row GenAI (vs. no AI) | OLS regression |  |  |  |  |  |  | 371 | .44 | 0.44 | regression_coefficient |  | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI (vs. no AI) \| .44 \| .13 \| < 0.01” |  |
| est_E4_means | robustness | Table 2, col Novelty M/SD, row Individual AI | Raw means | 92 | 5.8 | 0.9 | 90 | 7.1 | 0.8 | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| ... 5.8 / 0.9  Individual AI \| 90 \| ... 7.1 / 0.8” |  |

*Why est_E4_main is the main estimate:* Reported as the primary regression coefficient in the main results table.

### E5 — In T1, T1 versus C1 on Novelty, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_main | main | Table 3, col β, row Collaboration (team) | OLS regression |  |  |  |  |  |  | 371 | .14 | 0.14 | regression_coefficient |  | 0.11 |  |  | n.s. |  |  | p. 6 ✓ “Collaboration (team) \| .14 \| .11 \| n.s.” |  |
| est_E5_means | robustness | Table 2, col Novelty M/SD, row Team No AI | Raw means | 92 | 5.8 | 0.9 | 95 | 6.1 | 1.0 | 187 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| ... 5.8 / 0.9  Team No AI \| 95 \| ... 6.1 / 1.0” |  |

*Why est_E5_main is the main estimate:* Reported as the primary regression coefficient in the main results table.

### E6 — In T1, T3 versus T1 on Novelty, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_main | main | Table 2, col Novelty M/SD, row Team AI | Raw means | 95 | 6.1 | 1.0 | 94 | 7.4 | 0.7 | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team No AI \| 95 \| ... 6.1 / 1.0  Team AI \| 94 \| ... 7.4 / 0.7” |  |

*Why est_E6_main is the main estimate:* Only descriptive raw means are reported for this particular contrast in the exhibits.

### E7 — In T1, T2 versus C1 on Feasibility, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_main | main | Table 3, col β, row GenAI (vs. no AI) | OLS regression |  |  |  |  |  |  | 371 | .38 | 0.38 | regression_coefficient |  | 0.11 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI (vs. no AI) \| .38 \| .11 \| < 0.01” |  |
| est_E7_means | robustness | Table 2, col Feasibility M/SD, row Individual AI | Raw means | 92 | 6.4 | 0.7 | 90 | 7.1 | 0.6 | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| ... 6.4 / 0.7  Individual AI \| 90 \| ... 7.1 / 0.6” |  |

*Why est_E7_main is the main estimate:* Reported as the primary regression coefficient in the main results table.

### E8 — In T1, T1 versus C1 on Feasibility, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_main | main | Table 3, col β, row Collaboration (team) | OLS regression |  |  |  |  |  |  | 371 | .09 | 0.09 | regression_coefficient |  | 0.12 |  |  | n.s. |  |  | p. 6 ✓ “Collaboration (team) \| .09 \| .12 \| n.s.” |  |
| est_E8_means | robustness | Table 2, col Feasibility M/SD, row Team No AI | Raw means | 92 | 6.4 | 0.7 | 95 | 6.7 | 0.8 | 187 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| ... 6.4 / 0.7  Team No AI \| 95 \| ... 6.7 / 0.8” |  |

*Why est_E8_main is the main estimate:* Reported as the primary regression coefficient in the main results table.

### E9 — In T1, T3 versus T1 on Feasibility, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_main | main | Table 2, col Feasibility M/SD, row Team AI | Raw means | 95 | 6.7 | 0.8 | 94 | 7.3 | 0.5 | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team No AI \| 95 \| ... 6.7 / 0.8  Team AI \| 94 \| ... 7.3 / 0.5” |  |

*Why est_E9_main is the main estimate:* Only descriptive raw means are reported for this particular contrast in the exhibits.

### E10 — In T1, T2 versus C1 on Integration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_main | main | Table 3, col β, row GenAI (vs. no AI) | OLS regression |  |  |  |  |  |  | 371 | .46 | 0.46 | regression_coefficient |  | 0.12 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI (vs. no AI) \| .46 \| .12 \| < 0.01” |  |
| est_E10_means | robustness | Table 2, col Integration M/SD, row Individual AI | Raw means | 92 | 4.2 | 0.6 | 90 | 5.8 | 0.5 | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| ... 4.2 / 0.6  Individual AI \| 90 \| ... 5.8 / 0.5” |  |

*Why est_E10_main is the main estimate:* Reported as the primary regression coefficient in the main results table.

### E11 — In T1, T1 versus C1 on Integration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_main | main | Table 3, col β, row Collaboration (team) | OLS regression |  |  |  |  |  |  | 371 | .10 | 0.1 | regression_coefficient |  | 0.1 |  |  | n.s. |  |  | p. 6 ✓ “Collaboration (team) \| .10 \| .10 \| n.s.” |  |
| est_E11_means | robustness | Table 2, col Integration M/SD, row Team No AI | Raw means | 92 | 4.2 | 0.6 | 95 | 4.5 | 0.7 | 187 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| ... 4.2 / 0.6  Team No AI \| 95 \| ... 4.5 / 0.7” |  |

*Why est_E11_main is the main estimate:* Reported as the primary regression coefficient in the main results table.

### E12 — In T1, T3 versus T1 on Integration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_main | main | Table 2, col Integration M/SD, row Team AI | Raw means | 95 | 4.5 | 0.7 | 94 | 6.1 | 0.5 | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team No AI \| 95 \| ... 4.5 / 0.7  Team AI \| 94 \| ... 6.1 / 0.5” | p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” |

*Why est_E12_main is the main estimate:* Only descriptive raw means are reported for this particular contrast in the exhibits.

### E13 — In T1, T2 versus C1 on Positive Emotion Change, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_main | main | Table 2, col Positive Emotion Δ, row Individual AI | Raw means | 92 | 0.1 |  | 90 | 0.9 |  | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| ... + 0.1  Individual AI \| 90 \| ... + 0.9” |  |

*Why est_E13_main is the main estimate:* Only descriptive raw means are reported for this contrast.

### E14 — In T1, T3 versus T1 on Positive Emotion Change, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_main | main | Table 2, col Positive Emotion Δ, row Team AI | Raw means | 95 | 0.3 |  | 94 | 1.2 |  | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team No AI \| 95 \| ... + 0.3  Team AI \| 94 \| ... + 1.2” | p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” |

*Why est_E14_main is the main estimate:* Only descriptive raw means are reported for this contrast.

### E15 — In T1, T2 versus C1 on Negative Emotion Change, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_main | main | Table 2, col Negative Emotion Δ, row Individual AI | Raw means | 92 | 0.2 |  | 90 | 0.6 |  | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Individual No AI \| 92 \| ... 0.2  Individual AI \| 90 \| ... 0.6” |  |

*Why est_E15_main is the main estimate:* Only descriptive raw means are reported for this contrast.

### E16 — In T1, T3 versus T1 on Negative Emotion Change, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_main | main | Table 2, col Negative Emotion Δ, row Team AI | Raw means | 95 | 0.3 |  | 94 | 0.8 |  | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “Team No AI \| 95 \| ... 0.3  Team AI \| 94 \| ... 0.8” |  |

*Why est_E16_main is the main estimate:* Only descriptive raw means are reported for this contrast.

### E17 — In T1, T3 versus T2 on Quality, for full sample

*No estimate mapped.*

### E18 — In T1, T3 versus T2 on Novelty, for full sample

*No estimate mapped.*

### E19 — In T1, T3 versus T2 on Feasibility, for full sample

*No estimate mapped.*

### E20 — In T1, T3 versus T2 on Integration, for full sample

*No estimate mapped.*

### Estimands without a number

- E17: Table 3 reports main effects and interactions but does not directly report the simple effect of T3 vs T2.
- E18: Table 3 reports main effects and interactions but does not directly report the simple effect of T3 vs T2.
- E19: Table 3 reports main effects and interactions but does not directly report the simple effect of T3 vs T2.
- E20: Table 3 reports main effects and interactions but does not directly report the simple effect of T3 vs T2.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Row 'GenAI t Team', Column 'Quality': Interaction between GenAI and Team collaboration (difference-in-differences) on Quality.
- Table 3, Row 'GenAI t Team', Column 'Novelty': Interaction between GenAI and Team collaboration (difference-in-differences) on Novelty.
- Table 3, Row 'GenAI t Team', Column 'Feasibility': Interaction between GenAI and Team collaboration (difference-in-differences) on Feasibility.
- Table 3, Row 'GenAI t Team', Column 'Integration': Interaction between GenAI and Team collaboration (difference-in-differences) on Integration.
- Table 4, Row 'Quality', Column 'Direct Effect of GenAI': Direct effect of GenAI on Quality, unmediated by accommodation.
- Table 4, Row 'Quality', Column 'Indirect Effect via Accommodation': Indirect effect of GenAI on Quality mediated by accommodation.
- Table 4, Row 'Novelty', Column 'Direct Effect of GenAI': Direct effect of GenAI on Novelty, unmediated by accommodation.
- Table 4, Row 'Novelty', Column 'Indirect Effect via Accommodation': Indirect effect of GenAI on Novelty mediated by accommodation.
- Table 4, Row 'Feasibility', Column 'Direct Effect of GenAI': Direct effect of GenAI on Feasibility, unmediated by accommodation.
- Table 4, Row 'Feasibility', Column 'Indirect Effect via Accommodation': Indirect effect of GenAI on Feasibility mediated by accommodation.
- Table 4, Row 'Integration', Column 'Direct Effect of GenAI': Direct effect of GenAI on Integration, unmediated by accommodation.
- Table 4, Row 'Integration', Column 'Indirect Effect via Accommodation': Indirect effect of GenAI on Integration mediated by accommodation.
- Table 5, Row 'Quality', Column 'Interaction β': Moderation effect of emotional engagement on the path from accommodation to Quality.
- Table 5, Row 'Novelty', Column 'Interaction β': Moderation effect of emotional engagement on the path from accommodation to Novelty.
- Table 5, Row 'Feasibility', Column 'Interaction β': Moderation effect of emotional engagement on the path from accommodation to Feasibility.
- Table 5, Row 'Integration', Column 'Interaction β': Moderation effect of emotional engagement on the path from accommodation to Integration.
- Table 6, Row 'H1 – 2', Column 'Key Evidence': Main effect of team collaboration on innovation quality.
- Table 6, Row 'H1 – 3', Column 'Key Evidence': Effect of accommodation on innovation performance.
- Table 6, Row 'H2 – 2', Column 'Key Evidence': Effect of accommodation on knowledge integration.
- Table 6, Row 'H3 – 2', Column 'Key Evidence': Effect of accommodation on emotional engagement.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null (p. 9 ✓) |
| period_start_month | null |
| period_end_year | null (p. 9 ✓) |
| period_end_month | null |
| sample_size | 371 (p. 5 ✓) |
| preregistered | "not_stated" (p. 9 ✓) |
| incentivized | "not_stated" (p. 5 ✓) |
| focus_topic | ["productivity", "other"] [proposed: innovation] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study is a 2x2 factorial experiment assessing AI presence (GenAI vs. no GenAI) and structure (individual vs. team) on innovation outputs." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Open-ended innovation challenge" |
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
| sample_population | "mid-career professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 92 (p. 6 ✓) |
| arm_description | "Working individually without GenAI support." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✓) |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null (p. 2 ✓) |
| ai_measure | null (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Team No AI" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "mid-career professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 95 (p. 6 ✓) |
| arm_description | "Working in dyads without GenAI support." (p. 2 ✓) |
| arm_notes | "Count of 95 represents individuals randomly assigned to this team-based arm." |
| ai_model | null (p. 2 ✓) |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null (p. 2 ✓) |
| ai_measure | null (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Individual AI" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "mid-career professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 90 (p. 6 ✓) |
| arm_description | "Working individually with a 45-minute training module on prompt engineering and access to GPT-4." (p. 5 ✓) |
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
| control_type | null (p. 5 ✓) |
| sample_population | "mid-career professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "Working in dyads with a 45-minute training module on prompt engineering and access to GPT-4." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 36 result row(s) (12 reference-arm rows, 28 marked main). Quotes found: 128/128.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Quality | full sample |  | main | ✓ |  |  |  | .41 | 0.12 | < 0.01 | Table 3, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Quality | full sample |  | robustness |  | 90 | 7.3 | 0.7 |  |  |  | Table 2, col Quality M/SD, row Individual AI |
| T1 | T1 | C | Quality | full sample |  | main | ✓ |  |  |  | .11 | 0.1 | n.s. | Table 3, col β, row Collaboration (team) |
| T1 | T1 | C | Quality | full sample |  | robustness |  | 95 | 6.5 | 0.9 |  |  |  | Table 2, col Quality M/SD, row Team No AI |
| T1 | T1 |  | Quality | full sample |  | reference | ✓ | 95 | 6.5 | 0.9 |  |  |  | Table 2, col Quality M/SD, row Team AI |
| T1 | T3 | T1 | Quality | full sample |  | main | ✓ | 94 | 7.5 | 0.6 |  |  |  | Table 2, col Quality M/SD, row Team AI |
| T1 | C |  | Novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Novelty | full sample |  | main | ✓ |  |  |  | .44 | 0.13 | < 0.01 | Table 3, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Novelty | full sample |  | robustness |  | 90 | 7.1 | 0.8 |  |  |  | Table 2, col Novelty M/SD, row Individual AI |
| T1 | T1 | C | Novelty | full sample |  | main | ✓ |  |  |  | .14 | 0.11 | n.s. | Table 3, col β, row Collaboration (team) |
| T1 | T1 | C | Novelty | full sample |  | robustness |  | 95 | 6.1 | 1.0 |  |  |  | Table 2, col Novelty M/SD, row Team No AI |
| T1 | T1 |  | Novelty | full sample |  | reference | ✓ | 95 | 6.1 | 1.0 |  |  |  | Table 2, col Novelty M/SD, row Team AI |
| T1 | T3 | T1 | Novelty | full sample |  | main | ✓ | 94 | 7.4 | 0.7 |  |  |  | Table 2, col Novelty M/SD, row Team AI |
| T1 | C |  | Feasibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Feasibility | full sample |  | main | ✓ |  |  |  | .38 | 0.11 | < 0.01 | Table 3, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Feasibility | full sample |  | robustness |  | 90 | 7.1 | 0.6 |  |  |  | Table 2, col Feasibility M/SD, row Individual AI |
| T1 | T1 | C | Feasibility | full sample |  | main | ✓ |  |  |  | .09 | 0.12 | n.s. | Table 3, col β, row Collaboration (team) |
| T1 | T1 | C | Feasibility | full sample |  | robustness |  | 95 | 6.7 | 0.8 |  |  |  | Table 2, col Feasibility M/SD, row Team No AI |
| T1 | T1 |  | Feasibility | full sample |  | reference | ✓ | 95 | 6.7 | 0.8 |  |  |  | Table 2, col Feasibility M/SD, row Team AI |
| T1 | T3 | T1 | Feasibility | full sample |  | main | ✓ | 94 | 7.3 | 0.5 |  |  |  | Table 2, col Feasibility M/SD, row Team AI |
| T1 | C |  | Integration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Integration | full sample |  | main | ✓ |  |  |  | .46 | 0.12 | < 0.01 | Table 3, col β, row GenAI (vs. no AI) |
| T1 | T2 | C | Integration | full sample |  | robustness |  | 90 | 5.8 | 0.5 |  |  |  | Table 2, col Integration M/SD, row Individual AI |
| T1 | T1 | C | Integration | full sample |  | main | ✓ |  |  |  | .10 | 0.1 | n.s. | Table 3, col β, row Collaboration (team) |
| T1 | T1 | C | Integration | full sample |  | robustness |  | 95 | 4.5 | 0.7 |  |  |  | Table 2, col Integration M/SD, row Team No AI |
| T1 | T1 |  | Integration | full sample |  | reference | ✓ | 95 | 4.5 | 0.7 |  |  |  | Table 2, col Integration M/SD, row Team AI |
| T1 | T3 | T1 | Integration | full sample |  | main | ✓ | 94 | 6.1 | 0.5 |  |  |  | Table 2, col Integration M/SD, row Team AI |
| T1 | C |  | Positive Emotion Change | full sample |  | reference | ✓ | 92 | 0.1 |  |  |  |  | Table 2, col Positive Emotion Δ, row Individual AI |
| T1 | T2 | C | Positive Emotion Change | full sample |  | main | ✓ | 90 | 0.9 |  |  |  |  | Table 2, col Positive Emotion Δ, row Individual AI |
| T1 | T1 |  | Positive Emotion Change | full sample |  | reference | ✓ | 95 | 0.3 |  |  |  |  | Table 2, col Positive Emotion Δ, row Team AI |
| T1 | T3 | T1 | Positive Emotion Change | full sample |  | main | ✓ | 94 | 1.2 |  |  |  |  | Table 2, col Positive Emotion Δ, row Team AI |
| T1 | C |  | Negative Emotion Change | full sample |  | reference | ✓ | 92 | 0.2 |  |  |  |  | Table 2, col Negative Emotion Δ, row Individual AI |
| T1 | T2 | C | Negative Emotion Change | full sample |  | main | ✓ | 90 | 0.6 |  |  |  |  | Table 2, col Negative Emotion Δ, row Individual AI |
| T1 | T1 |  | Negative Emotion Change | full sample |  | reference | ✓ | 95 | 0.3 |  |  |  |  | Table 2, col Negative Emotion Δ, row Team AI |
| T1 | T3 | T1 | Negative Emotion Change | full sample |  | main | ✓ | 94 | 0.8 |  |  |  |  | Table 2, col Negative Emotion Δ, row Team AI |

### Checks: 0 failing, 65 warnings

- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 187 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 187 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 187 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` n_not_in_quote: n_obs = 187 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[33].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[35].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[4].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[10].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[11].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[17].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[18].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[24].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `tasks[0].results[25].contrast_type` other_without_term: contrast_type is other without a proposed term
- **warn** `estimates[est_E1_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_E1_means]` number_not_in_source_row: mean_ref = 6.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E2_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'β', 'row': 'Collaboration (team)', 'page': 6}
- **warn** `estimates[est_E2_means]` number_not_in_source_row: mean_ref = 6.2 is not in the cited row “Team No AI” nor its SE row
- **warn** `estimates[est_E3_main]` number_not_in_source_row: mean_ref = 6.5 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E3_main]` number_not_in_source_row: sd_ref = 0.9 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E4_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_E5_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'β', 'row': 'Collaboration (team)', 'page': 6}
- **warn** `estimates[est_E5_means]` number_not_in_source_row: mean_ref = 5.8 is not in the cited row “Team No AI” nor its SE row
- **warn** `estimates[est_E7_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_E7_means]` number_not_in_source_row: mean_ref = 6.4 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E8_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'β', 'row': 'Collaboration (team)', 'page': 6}
- **warn** `estimates[est_E8_means]` number_not_in_source_row: mean_ref = 6.4 is not in the cited row “Team No AI” nor its SE row
- **warn** `estimates[est_E9_main]` number_not_in_source_row: mean_ref = 6.7 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E10_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_E10_means]` number_not_in_source_row: mean_ref = 4.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E11_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'β', 'row': 'Collaboration (team)', 'page': 6}
- **warn** `estimates[est_E11_means]` number_not_in_source_row: mean_ref = 4.2 is not in the cited row “Team No AI” nor its SE row
- **warn** `estimates[est_E11_means]` number_not_in_source_row: sd_ref = 0.6 is not in the cited row “Team No AI” nor its SE row
- **warn** `estimates[est_E12_main]` number_not_in_source_row: mean_ref = 4.5 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E13_main]` number_not_in_source_row: mean_ref = 0.1 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E14_main]` number_not_in_source_row: mean_ref = 0.3 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E15_main]` number_not_in_source_row: mean_ref = 0.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E16_main]` number_not_in_source_row: mean_ref = 0.3 is not in the cited row “Team AI” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “Individual No AI” of Table 2 carries coefficients but no estimate cites it
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O3
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 6 of 6
- estimands: 4 in both runs, 16 only here, 10 only in r2
- estimates: 4 stable, 4 with a differing field, 16 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/12, tasks 4/4, arms 24/32

Disagreements:

- `study.focus_topic`: the runs give ('other', 'productivity') and ('productivity', 'substitute_complement')
- `tasks[0].arms[0].sample_expertise`: the runs give 'intermediate' and 'expert'
- `tasks[0].arms[1].sample_expertise`: the runs give 'intermediate' and 'expert'
- `tasks[0].arms[1].ai_model`: the runs give None and 'GPT-4'
- `tasks[0].arms[1].ai_role`: the runs give 'none' and 'open_ended_assistance'
- `tasks[0].arms[1].is_agentic`: the runs give None and False
- `tasks[0].arms[1].ai_measure`: the runs give None and 'experimental_access'
- `tasks[0].arms[2].sample_expertise`: the runs give 'intermediate' and 'expert'
- `tasks[0].arms[3].sample_expertise`: the runs give 'intermediate' and 'expert'
- `tasks[0].results[2]`: estimate est_E1_means: run r2 gives n_obs=None, role=supporting
- `tasks[0].results[9]`: estimate est_E4_means: run r2 gives n_obs=None, role=supporting
- `tasks[0].results[16]`: estimate est_E7_means: run r2 gives n_obs=None, role=supporting
- `tasks[0].results[23]`: estimate est_E10_means: run r2 gives n_obs=None, role=supporting
