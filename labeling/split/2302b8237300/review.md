# Split extraction, a trial — AI as a cognitive collaborator: Assimilation and accommodation in human–machine teaming for innovation (2302b8237300)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 83,795 input and 60,964 output tokens, about $0.90. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Innovation challenge | Participants completed an open-ended innovation challenge, such as developing a novel digital product or reimagining customer service processes, working either individually or in teams. | 371 mid-career professionals from various industries in South Korea | p. 5 ✓ “Participants engaged in a complex, open-ended innovation challenge intended to mirror the ambiguity and multidimensionality of real-world organizational problems.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No AI | Participants worked on the innovation challenge without any generative AI support. | Professionals working either alone or in dyads |  |  | p. 2 ✓ “Participants completed an open-ended innovation challenge either individually or in teams, with or without GenAI support.” |
| T1 | T1 |  |  | GenAI | Participants received training and used GPT-4 to assist with the innovation challenge. | Professionals working either alone or in dyads |  |  | p. 5 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Solution quality | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale” |
| O2 | Solution novelty | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 6 ✓ “The most significant differences were observed in novelty and integration, suggesting that GenAI’s contributions extend beyond efficiency” |
| O3 | Solution feasibility | 10-point Likert scale | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters blind to participant conditions. | p. 5 ✓ “Independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale adapted from Dell’Acqua et al. (2025).” |
| O4 | Cross-functional knowledge integration | 1 to 7 balance index | up | performance | rating | productivity_quality | output | Evaluated by independent expert raters on a balance index ranging from 1 (functionally skewed) to 7 (fully integrated). | p. 5 ✓ “Cross-functional knowledge integration was also evaluated by experts, who judged the extent to which technical and commercial perspectives were jointly represented.” |
| O5 | Positive emotion change | 7-point Likert change score | up | subjective |  | secondary_outcome | worker | Self-reported change between pre- and post-task surveys. | p. 6 ✓ “Positive emotions like excitement and motivation, as well as negative emotions such as frustration and anxiety, were assessed on a 7-point Likert scale.” |
| O6 | Negative emotion change | 7-point Likert change score | down | subjective |  | secondary_outcome | worker | Self-reported change between pre- and post-task surveys. | p. 6 ✓ “Change scores were computed to capture how the interaction between the innovation task and GenAI shaped affective dynamics.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 4, Table 6 | In Innovation challenge, GenAI versus No AI on Solution quality, for full sample. | p. 6 ✓ “Participants using GenAI consistently outperformed those in non-AI conditions in terms of solution quality, novelty, feasibility, and cross-functional knowledge integration.” |
| E2 | T1 | T1 vs C | O1 | individual |  | ai_vs_no_ai |  | Table 2, Table 3 | In Innovation challenge, GenAI versus No AI on Solution quality, for individual. | p. 6 ✓ “Individuals using GenAI outperformed those without it ( β = 0.41, p < .01)” |
| E3 | T1 | T1 vs C | O1 | team |  | ai_vs_no_ai |  | Table 2 | In Innovation challenge, GenAI versus No AI on Solution quality, for team. | p. 6 ✓ “Teams using GenAI achieved the strongest results overall ( β = 0.58, p < .001).” |
| E4 | T1 | T1 vs C | O1 | team vs individual |  | interaction |  | Table 3 | In Innovation challenge, GenAI versus No AI on Solution quality, for team vs individual. | p. 6 ✓ “Two-way ANOVA and regression analyses confirmed that GenAI significantly improved performance outcomes” |
| E5 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Table 4 | In Innovation challenge, GenAI versus No AI on Solution novelty, for full sample. | p. 6 ✓ “Causal mediation analysis revealed that accommodation mediated the relationship between GenAI use and innovation outcomes” |
| E6 | T1 | T1 vs C | O2 | individual |  | ai_vs_no_ai |  | Table 2, Table 3 | In Innovation challenge, GenAI versus No AI on Solution novelty, for individual. | p. 6 ✓ “Table 3: Regression and ANOVA results (main effects of GenAI and collaboration).” |
| E7 | T1 | T1 vs C | O2 | team |  | ai_vs_no_ai |  | Table 2 | In Innovation challenge, GenAI versus No AI on Solution novelty, for team. | p. 6 ✓ “Team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution” |
| E8 | T1 | T1 vs C | O2 | team vs individual |  | interaction |  | Table 3 | In Innovation challenge, GenAI versus No AI on Solution novelty, for team vs individual. | p. 6 ✓ “These findings support H1–1 and H1–2, establishing that GenAI enhances individual performance and amplifies team-based outcomes” |
| E9 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2, Table 4 | In Innovation challenge, GenAI versus No AI on Solution feasibility, for full sample. | p. 7 ✓ “GenAI users delivered solutions that were higher quality and more novel, feasible, and cross-functionally integrated than those of non-AI users.” |
| E10 | T1 | T1 vs C | O3 | individual |  | ai_vs_no_ai |  | Table 2, Table 3 | In Innovation challenge, GenAI versus No AI on Solution feasibility, for individual. | p. 6 ✓ “Participants using GenAI (whether individually or in teams) produced solutions that were higher in quality, novelty, and feasibility than those in non-AI conditions.” |
| E11 | T1 | T1 vs C | O3 | team |  | ai_vs_no_ai |  | Table 2 | In Innovation challenge, GenAI versus No AI on Solution feasibility, for team. | p. 7 ✓ “Team GenAI use produced the strongest descriptive outcomes, underscoring its potential for collective creativity.” |
| E12 | T1 | T1 vs C | O3 | team vs individual |  | interaction |  | Table 3 | In Innovation challenge, GenAI versus No AI on Solution feasibility, for team vs individual. | p. 6 ✓ “Table 2 summarizes the descriptive results across the four experimental conditions.” |
| E13 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2, Table 4, Table 6 | In Innovation challenge, GenAI versus No AI on Cross-functional knowledge integration, for full sample. | p. 8 ✓ “GenAI groups had significantly higher quality scores” |
| E14 | T1 | T1 vs C | O4 | individual |  | ai_vs_no_ai |  | Table 2, Table 3 | In Innovation challenge, GenAI versus No AI on Cross-functional knowledge integration, for individual. | p. 8 ✓ “Group means support the AI effect; weak main team effect” |
| E15 | T1 | T1 vs C | O4 | team |  | ai_vs_no_ai |  | Table 2 | In Innovation challenge, GenAI versus No AI on Cross-functional knowledge integration, for team. | p. 7 ✓ “Teams with GenAI displayed higher integration scores” |
| E16 | T1 | T1 vs C | O4 | team vs individual |  | interaction |  | Table 3 | In Innovation challenge, GenAI versus No AI on Cross-functional knowledge integration, for team vs individual. | p. 6 ✓ “Teams without GenAI did not significantly outperform individuals without it ( β = 0.11, n.s.), suggesting that collaboration alone does not drive performance gains.” |
| E17 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In Innovation challenge, GenAI versus No AI on Positive emotion change, for full sample. | p. 6 ✓ “Emotional engagement also systematically differed, as individuals and teams using GenAI reported substantial increases in positive emotions.” |
| E18 | T1 | T1 vs C | O5 | individual |  | ai_vs_no_ai |  | Table 2 | In Innovation challenge, GenAI versus No AI on Positive emotion change, for individual. | p. 5 ✓ “Individuals and teams using GenAI will report greater increases in positive emotions (e.g., excitement, engagement).” |
| E19 | T1 | T1 vs C | O5 | team |  | ai_vs_no_ai |  | Table 2, Table 6 | In Innovation challenge, GenAI versus No AI on Positive emotion change, for team. | p. 8 ✓ “Δ Emotion ↑ in GenAI groups (Team: + 1.2)” |
| E20 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In Innovation challenge, GenAI versus No AI on Negative emotion change, for full sample. | p. 6 ✓ “However, they also experienced somewhat greater frustration and anxiety compared to the baseline” |
| E21 | T1 | T1 vs C | O6 | individual |  | ai_vs_no_ai |  | Table 2 | In Innovation challenge, GenAI versus No AI on Negative emotion change, for individual. | p. 6 ✓ “accompanied by somewhat greater reductions in negative emotions.” |
| E22 | T1 | T1 vs C | O6 | team |  | ai_vs_no_ai |  | Table 2 | In Innovation challenge, GenAI versus No AI on Negative emotion change, for team. | p. 6 ✓ “Table 2: Descriptive statistics by experimental condition.” |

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



### Numbers stated in the text

- p. 2 ✓ “To test our hypotheses, we conducted a randomized 2 × 2 factorial field experiment with 371 professionals working in technology, marketing, and R & D in South Korea.” — Sample size and experimental design
- p. 5 ✓ “The study recruited 371 mid-career professionals from various industries, including information technology, manufacturing, consumer goods, healthcare, finance, and digital services.” — Sample size
- p. 5 ✓ “Functional representation was balanced across research and development (32 %), marketing (28 %), planning and strategy (25 %), and other roles like operations and consulting (15 %).” — Sample composition by function
- p. 5 ✓ “The sample included male and female professionals, with a median of 12 years of work experience, capturing perspectives across career stages.” — Sample characteristics (work experience)
- p. 5 ✓ “Those assigned to the AI condition then undertook a 45-minute training module on prompt engineering and hands-on interaction with GPT-4.” — Intervention arm duration
- p. 5 ✓ “Subsequently, all participants entered a 90-minute problem-solving phase, either working alone or in dyads.” — Task duration
- p. 5 ✓ “Innovation outcomes were assessed by independent expert raters who evaluated each solution based on quality, novelty, and feasibility using a 10-point Likert scale adapted from Dell ’ Acqua et al. (2025) .” — Measurement scale
- p. 5 ✓ “Raters were blind to participant conditions and identity, and inter-rater reliability was acceptable (ICC2 = 0.51).” — Inter-rater reliability
- p. 5 ✓ “A balance index ranging from 1 (functionally skewed) to 7 (fully integrated) was applied, with 4 indicating a balanced integration of perspectives.” — Measurement scale
- p. 6 ✓ “To examine the mediating role of cognitive strategy, we conducted causal mediation analyses using the PROCESS macro (Model 4), with bootstrapped confidence intervals (5000 resamples) for each innovation outcome.” — Number of resamples for statistical analysis
- p. 6 ✓ “Independent coders achieved 89 % inter-rater reliability, with discrepancies resolved through consensus.” — Inter-rater reliability
- p. 6 ✓ “As shown in Table 2 , team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” — Team GenAI outcomes
- p. 6 ✓ “Individuals using GenAI outperformed those without it ( β = 0.41, p < .01), and teams using GenAI achieved the strongest results overall ( β = 0.58, p < .001).” — Main effects of GenAI and team
- p. 6 ✓ “Teams without GenAI did not significantly outperform individuals without it ( β = 0.11, n.s.), suggesting that collaboration alone does not drive performance gains.” — Team effect without GenAI
- p. 6 ✓ “Specifically, accommodation explained 37 % of GenAI ’ s indirect effect on novelty and 29 % of its effect on integration.” — Mediation effect sizes
- p. 8 ✓ “Across a randomized 2 × 2 field experiment involving 371 professionals, our findings demonstrate that GenAI consistently enhances innovation outcomes, but its transformative potential is primarily realized through cognitive accommodation.” — Study design and sample size
- p. 9 ✓ “Building on Piaget ’ s framework of assimilation and accommodation, we conducted a randomized 2 × 2 field experiment with 371 professionals.” — Study design and sample size

## c. The estimates mapped to the estimands

### E1 — In Innovation challenge, GenAI versus No AI on Solution quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_T4 | main | Table 4, col Direct Effect of GenAI, row Quality | Direct effect (controlling for accommodation) |  |  |  |  |  |  | 371 | .28** | 0.28 | regression_coefficient | sd_units |  |  |  | ** |  |  | p. 7 ✓ “Quality \| .28**” |  |

*Why est_E1_T4 is the main estimate:* Direct effect from mediation analysis; no total effect for full sample reported.

### E2 — In Innovation challenge, GenAI versus No AI on Solution quality, for individual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_T2 | supporting | Table 2, col Quality M/SD, row Individual AI | Descriptive means | 92 | 6.2 | 0.8 | 90 | 7.3 | 0.7 | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “7.3 / 0.7” |  |
| est_E2_T3 | main | Table 3, panel Quality, col β, row GenAI (vs. no AI) | Main effect in ANOVA/regression |  | 6.2 |  |  |  |  | 371 | .41 | 0.41 | regression_coefficient | sd_units | 0.12 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI (vs. no AI) \| .41 \| .12 \| < 0.01” | p. 6 ✓ “Individuals using GenAI outperformed those without it ( β = 0.41, p < .01)” |

*Why est_E2_T3 is the main estimate:* Main text quotes this as the effect for individuals

### E3 — In Innovation challenge, GenAI versus No AI on Solution quality, for team.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_T2 | supporting | Table 2, col Quality M/SD, row Team AI | Descriptive means | 95 | 6.5 | 0.9 | 94 | 7.5 | 0.6 | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “7.5 / 0.6” | p. 6 ✓ “team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” |
| est_E3_T3 | main | Table 3, panel Quality, col β, row GenAI × Team | Effect for teams |  | 6.5 |  |  |  |  | 371 | .58 | 0.58 | regression_coefficient | sd_units | 0.15 |  |  | < 0.001 |  |  | p. 6 ✓ “GenAI × Team \| .58 \| .15 \| < 0.001” | p. 6 ✓ “teams using GenAI achieved the strongest results overall ( β = 0.58, p < .001).” |

*Why est_E3_T3 is the main estimate:* Main text interprets this row as the effect for teams

### E4 — In Innovation challenge, GenAI versus No AI on Solution quality, for team vs individual.

*No estimate mapped.*

### E5 — In Innovation challenge, GenAI versus No AI on Solution novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_T4 | main | Table 4, col Direct Effect of GenAI, row Novelty | Direct effect (controlling for accommodation) |  |  |  |  |  |  | 371 | .32** | 0.32 | regression_coefficient | sd_units |  |  |  | ** |  |  | p. 7 ✓ “Novelty \| .32**” |  |

*Why est_E5_T4 is the main estimate:* Direct effect from mediation analysis

### E6 — In Innovation challenge, GenAI versus No AI on Solution novelty, for individual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_T2 | supporting | Table 2, col Novelty M/SD, row Individual AI | Descriptive means | 92 | 5.8 | 0.9 | 90 | 7.1 | 0.8 | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “7.1 / 0.8” |  |
| est_E6_T3 | main | Table 3, panel Novelty, col β, row GenAI (vs. no AI) | Main effect in ANOVA/regression |  | 5.8 |  |  |  |  | 371 | .44 | 0.44 | regression_coefficient | sd_units | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI (vs. no AI) \| .44 \| .13 \| < 0.01” |  |

*Why est_E6_T3 is the main estimate:* Main regression table

### E7 — In Innovation challenge, GenAI versus No AI on Solution novelty, for team.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_T2 | supporting | Table 2, col Novelty M/SD, row Team AI | Descriptive means | 95 | 6.1 | 1.0 | 94 | 7.4 | 0.7 | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “7.4 / 0.7” |  |
| est_E7_T3 | main | Table 3, panel Novelty, col β, row GenAI × Team | Effect for teams |  | 6.1 |  |  |  |  | 371 | .52 | 0.52 | regression_coefficient | sd_units | 0.14 |  |  | < 0.001 |  |  | p. 6 ✓ “GenAI × Team \| .52 \| .14 \| < 0.001” |  |

*Why est_E7_T3 is the main estimate:* Main text interprets this row as the effect for teams

### E8 — In Innovation challenge, GenAI versus No AI on Solution novelty, for team vs individual.

*No estimate mapped.*

### E9 — In Innovation challenge, GenAI versus No AI on Solution feasibility, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_T4 | main | Table 4, col Direct Effect of GenAI, row Feasibility | Direct effect (controlling for accommodation) |  |  |  |  |  |  | 371 | .26** | 0.26 | regression_coefficient | sd_units |  |  |  | ** |  |  | p. 7 ✓ “Feasibility \| .26**” |  |

*Why est_E9_T4 is the main estimate:* Direct effect from mediation analysis

### E10 — In Innovation challenge, GenAI versus No AI on Solution feasibility, for individual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_T2 | supporting | Table 2, col Feasibility M/SD, row Individual AI | Descriptive means | 92 | 6.4 | 0.7 | 90 | 7.1 | 0.6 | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “7.1 / 0.6” |  |
| est_E10_T3 | main | Table 3, panel Feasibility, col β, row GenAI (vs. no AI) | Main effect in ANOVA/regression |  | 6.4 |  |  |  |  | 371 | .38 | 0.38 | regression_coefficient | sd_units | 0.11 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI (vs. no AI) \| .38 \| .11 \| < 0.01” |  |

*Why est_E10_T3 is the main estimate:* Main regression table

### E11 — In Innovation challenge, GenAI versus No AI on Solution feasibility, for team.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_T2 | supporting | Table 2, col Feasibility M/SD, row Team AI | Descriptive means | 95 | 6.7 | 0.8 | 94 | 7.3 | 0.5 | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “7.3 / 0.5” |  |
| est_E11_T3 | main | Table 3, panel Feasibility, col β, row GenAI × Team | Effect for teams |  | 6.7 |  |  |  |  | 371 | .49 | 0.49 | regression_coefficient | sd_units | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI × Team \| .49 \| .13 \| < 0.01” |  |

*Why est_E11_T3 is the main estimate:* Main text interprets this row as the effect for teams

### E12 — In Innovation challenge, GenAI versus No AI on Solution feasibility, for team vs individual.

*No estimate mapped.*

### E13 — In Innovation challenge, GenAI versus No AI on Cross-functional knowledge integration, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_T4 | main | Table 4, col Direct Effect of GenAI, row Integration | Direct effect (controlling for accommodation) |  |  |  |  |  |  | 371 | .31** | 0.31 | regression_coefficient | sd_units |  |  |  | ** |  |  | p. 7 ✓ “Integration \| .31**” |  |

*Why est_E13_T4 is the main estimate:* Direct effect from mediation analysis

### E14 — In Innovation challenge, GenAI versus No AI on Cross-functional knowledge integration, for individual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_T2 | supporting | Table 2, col Integration M/SD, row Individual AI | Descriptive means | 92 | 4.2 | 0.6 | 90 | 5.8 | 0.5 | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “5.8 / 0.5” |  |
| est_E14_T3 | main | Table 3, panel Integration, col β, row GenAI (vs. no AI) | Main effect in ANOVA/regression |  | 4.2 |  |  |  |  | 371 | .46 | 0.46 | regression_coefficient | sd_units | 0.12 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI (vs. no AI) \| .46 \| .12 \| < 0.01” |  |

*Why est_E14_T3 is the main estimate:* Main regression table

### E15 — In Innovation challenge, GenAI versus No AI on Cross-functional knowledge integration, for team.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_T2 | supporting | Table 2, col Integration M/SD, row Team AI | Descriptive means | 95 | 4.5 | 0.7 | 94 | 6.1 | 0.5 | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “6.1 / 0.5” | p. 6 ✓ “team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” |
| est_E15_T3 | main | Table 3, panel Integration, col β, row GenAI × Team | Effect for teams |  | 4.5 |  |  |  |  | 371 | .50 | 0.5 | regression_coefficient | sd_units | 0.13 |  |  | < 0.01 |  |  | p. 6 ✓ “GenAI × Team \| .50 \| .13 \| < 0.01” |  |

*Why est_E15_T3 is the main estimate:* Main text interprets this row as the effect for teams

### E16 — In Innovation challenge, GenAI versus No AI on Cross-functional knowledge integration, for team vs individual.

*No estimate mapped.*

### E17 — In Innovation challenge, GenAI versus No AI on Positive emotion change, for full sample.

*No estimate mapped.*

### E18 — In Innovation challenge, GenAI versus No AI on Positive emotion change, for individual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_T2 | main | Table 2, col Positive Emotion Δ, row Individual AI | Descriptive means | 92 | 0.1 |  | 90 | 0.9 |  | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “+ 0.9” |  |

*Why est_E18_T2 is the main estimate:* Only printed estimate for this estimand

### E19 — In Innovation challenge, GenAI versus No AI on Positive emotion change, for team.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_T2 | main | Table 2, col Positive Emotion Δ, row Team AI | Descriptive means | 95 | 0.3 |  | 94 | 1.2 |  | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “+ 1.2” | p. 6 ✓ “team-based GenAI users exhibited the strongest outcomes overall, combining the highest quality solution ( M = 7.5, SD = 0.6) and integration ( M = 6.1, SD = 0.5) with the largest positive emotional shift ( + 1.2).” |

*Why est_E19_T2 is the main estimate:* Only printed estimate for this estimand

### E20 — In Innovation challenge, GenAI versus No AI on Negative emotion change, for full sample.

*No estimate mapped.*

### E21 — In Innovation challenge, GenAI versus No AI on Negative emotion change, for individual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_T2 | main | Table 2, col Negative Emotion Δ, row Individual AI | Descriptive means | 92 | 0.2 |  | 90 | 0.6 |  | 182 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “0.6” |  |

*Why est_E21_T2 is the main estimate:* Only printed estimate for this estimand

### E22 — In Innovation challenge, GenAI versus No AI on Negative emotion change, for team.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_T2 | main | Table 2, col Negative Emotion Δ, row Team AI | Descriptive means | 95 | 0.3 |  | 94 | 0.8 |  | 189 |  |  |  |  |  |  |  |  |  |  | p. 6 ✓ “0.8” |  |

*Why est_E22_T2 is the main estimate:* Only printed estimate for this estimand

### Estimands without a number

- E4: The authors interpret the interaction term as the effect for teams; the true interaction effect (difference-in-differences) is not reported.
- E8: The authors interpret the interaction term as the effect for teams; the true interaction effect is not reported.
- E12: The authors interpret the interaction term as the effect for teams; the true interaction effect is not reported.
- E16: The authors interpret the interaction term as the effect for teams; the true interaction effect is not reported.
- E17: The text mentions an increase in positive emotions for GenAI groups but prints no aggregate number for the full sample.
- E20: No numbers for negative emotion change are printed or pooled for the full sample.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, row Collaboration (team) across all panels: The main effect of being in a team (vs individual) without AI support.
- Table 4, columns Indirect Effect via Accommodation and % Mediated: The mediation effect of GenAI via cognitive accommodation.
- Table 5, all rows: The moderating effect of emotional engagement on the relationship between accommodation and outcomes.
- Table 6, rows H1-2, H1-3, H2-2, H3-2: Various coefficients corresponding to team effects, mediation, and moderation tested in the hypotheses.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 371 (p. 5 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: innovation] (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | "The study uses a 2x2 design comparing GenAI vs. no GenAI crossed with individual vs. team collaboration structures." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Innovation challenge" |
| task_label | "thinking_creatively" (p. 5 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "The task aggregates both the individual and team-based completion into a single task entry as requested." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "mid-career professionals from various industries" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Participants worked on the innovation challenge without any generative AI support." (p. 2 ✓) |
| arm_notes | "The combined sample size for the No AI groups (Individual and Team) is 187 according to Table 2, but the exact pooled number is not stated in the text." |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GenAI" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "mid-career professionals from various industries" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["South Korea"] (p. 2 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Participants received training and used GPT-4 to assist with the innovation challenge." (p. 5 ✓) |
| arm_notes | "The combined sample size for the GenAI groups (Individual and Team) is 184 according to Table 2, but the exact pooled number is not stated in the text." |
| ai_model | "GPT-4" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "not_stated" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 40 result row(s) (16 reference-arm rows, 24 marked main). Quotes found: 102/102.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Solution quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Quality |
| T1 | T1 | C | Solution quality | full sample |  | main | ✓ |  |  |  | .28** |  | ** | Table 4, col Direct Effect of GenAI, row Quality |
| T1 | C |  | Solution quality | individual |  | reference |  | 92 | 6.2 | 0.8 |  |  |  | Table 2, col Quality M/SD, row Individual AI |
| T1 | T1 | C | Solution quality | individual |  | supporting |  | 90 | 7.3 | 0.7 |  |  |  | Table 2, col Quality M/SD, row Individual AI |
| T1 | T1 | C | Solution quality | individual |  | main | ✓ |  |  |  | .41 | 0.12 | < 0.01 | Table 3, panel Quality, col β, row GenAI (vs. no AI) |
| T1 | C |  | Solution quality | team |  | reference |  | 95 | 6.5 | 0.9 |  |  |  | Table 2, col Quality M/SD, row Team AI |
| T1 | T1 | C | Solution quality | team |  | supporting |  | 94 | 7.5 | 0.6 |  |  |  | Table 2, col Quality M/SD, row Team AI |
| T1 | T1 | C | Solution quality | team |  | main | ✓ |  |  |  | .58 | 0.15 | < 0.001 | Table 3, panel Quality, col β, row GenAI × Team |
| T1 | C |  | Solution novelty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Novelty |
| T1 | T1 | C | Solution novelty | full sample |  | main | ✓ |  |  |  | .32** |  | ** | Table 4, col Direct Effect of GenAI, row Novelty |
| T1 | C |  | Solution novelty | individual |  | reference |  | 92 | 5.8 | 0.9 |  |  |  | Table 2, col Novelty M/SD, row Individual AI |
| T1 | T1 | C | Solution novelty | individual |  | supporting |  | 90 | 7.1 | 0.8 |  |  |  | Table 2, col Novelty M/SD, row Individual AI |
| T1 | T1 | C | Solution novelty | individual |  | main | ✓ |  |  |  | .44 | 0.13 | < 0.01 | Table 3, panel Novelty, col β, row GenAI (vs. no AI) |
| T1 | C |  | Solution novelty | team |  | reference |  | 95 | 6.1 | 1.0 |  |  |  | Table 2, col Novelty M/SD, row Team AI |
| T1 | T1 | C | Solution novelty | team |  | supporting |  | 94 | 7.4 | 0.7 |  |  |  | Table 2, col Novelty M/SD, row Team AI |
| T1 | T1 | C | Solution novelty | team |  | main | ✓ |  |  |  | .52 | 0.14 | < 0.001 | Table 3, panel Novelty, col β, row GenAI × Team |
| T1 | C |  | Solution feasibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Feasibility |
| T1 | T1 | C | Solution feasibility | full sample |  | main | ✓ |  |  |  | .26** |  | ** | Table 4, col Direct Effect of GenAI, row Feasibility |
| T1 | C |  | Solution feasibility | individual |  | reference |  | 92 | 6.4 | 0.7 |  |  |  | Table 2, col Feasibility M/SD, row Individual AI |
| T1 | T1 | C | Solution feasibility | individual |  | supporting |  | 90 | 7.1 | 0.6 |  |  |  | Table 2, col Feasibility M/SD, row Individual AI |
| T1 | T1 | C | Solution feasibility | individual |  | main | ✓ |  |  |  | .38 | 0.11 | < 0.01 | Table 3, panel Feasibility, col β, row GenAI (vs. no AI) |
| T1 | C |  | Solution feasibility | team |  | reference |  | 95 | 6.7 | 0.8 |  |  |  | Table 2, col Feasibility M/SD, row Team AI |
| T1 | T1 | C | Solution feasibility | team |  | supporting |  | 94 | 7.3 | 0.5 |  |  |  | Table 2, col Feasibility M/SD, row Team AI |
| T1 | T1 | C | Solution feasibility | team |  | main | ✓ |  |  |  | .49 | 0.13 | < 0.01 | Table 3, panel Feasibility, col β, row GenAI × Team |
| T1 | C |  | Cross-functional knowledge integration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Direct Effect of GenAI, row Integration |
| T1 | T1 | C | Cross-functional knowledge integration | full sample |  | main | ✓ |  |  |  | .31** |  | ** | Table 4, col Direct Effect of GenAI, row Integration |
| T1 | C |  | Cross-functional knowledge integration | individual |  | reference |  | 92 | 4.2 | 0.6 |  |  |  | Table 2, col Integration M/SD, row Individual AI |
| T1 | T1 | C | Cross-functional knowledge integration | individual |  | supporting |  | 90 | 5.8 | 0.5 |  |  |  | Table 2, col Integration M/SD, row Individual AI |
| T1 | T1 | C | Cross-functional knowledge integration | individual |  | main | ✓ |  |  |  | .46 | 0.12 | < 0.01 | Table 3, panel Integration, col β, row GenAI (vs. no AI) |
| T1 | C |  | Cross-functional knowledge integration | team |  | reference |  | 95 | 4.5 | 0.7 |  |  |  | Table 2, col Integration M/SD, row Team AI |
| T1 | T1 | C | Cross-functional knowledge integration | team |  | supporting |  | 94 | 6.1 | 0.5 |  |  |  | Table 2, col Integration M/SD, row Team AI |
| T1 | T1 | C | Cross-functional knowledge integration | team |  | main | ✓ |  |  |  | .50 | 0.13 | < 0.01 | Table 3, panel Integration, col β, row GenAI × Team |
| T1 | C |  | Positive emotion change | individual |  | reference | ✓ | 92 | 0.1 |  |  |  |  | Table 2, col Positive Emotion Δ, row Individual AI |
| T1 | T1 | C | Positive emotion change | individual |  | main | ✓ | 90 | 0.9 |  |  |  |  | Table 2, col Positive Emotion Δ, row Individual AI |
| T1 | C |  | Positive emotion change | team |  | reference | ✓ | 95 | 0.3 |  |  |  |  | Table 2, col Positive Emotion Δ, row Team AI |
| T1 | T1 | C | Positive emotion change | team |  | main | ✓ | 94 | 1.2 |  |  |  |  | Table 2, col Positive Emotion Δ, row Team AI |
| T1 | C |  | Negative emotion change | individual |  | reference | ✓ | 92 | 0.2 |  |  |  |  | Table 2, col Negative Emotion Δ, row Individual AI |
| T1 | T1 | C | Negative emotion change | individual |  | main | ✓ | 90 | 0.6 |  |  |  |  | Table 2, col Negative Emotion Δ, row Individual AI |
| T1 | C |  | Negative emotion change | team |  | reference | ✓ | 95 | 0.3 |  |  |  |  | Table 2, col Negative Emotion Δ, row Team AI |
| T1 | T1 | C | Negative emotion change | team |  | main | ✓ | 94 | 0.8 |  |  |  |  | Table 2, col Negative Emotion Δ, row Team AI |

### Checks: 0 failing, 92 warnings

- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 90 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 90 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 90 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 90 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 371 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[34].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[36].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].stats:n` number_on_page_not_in_quote: n = 90 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` n_not_in_quote: n_obs = 182 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[38].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` n_not_in_quote: n_obs = 189 is not in the quote (counts are often stated elsewhere)
- **warn** `estimates[est_E2_T2]` number_not_in_source_row: mean_ref = 6.2 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E2_T3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Quality', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_E3_T2]` number_not_in_source_row: mean_ref = 6.5 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E3_T2]` number_not_in_source_row: sd_ref = 0.9 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E3_T3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Quality', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[est_E6_T3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Novelty', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_E7_T2]` number_not_in_source_row: sd_ref = 1.0 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E7_T3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Novelty', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[est_E10_T2]` number_not_in_source_row: mean_ref = 6.4 is not in the cited row “Individual AI” nor its SE row
- **warn** `estimates[est_E10_T3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Feasibility', 'column': 'β', 'row': 'GenAI (vs. no AI)', 'page': 6}
- **warn** `estimates[est_E11_T2]` number_not_in_source_row: mean_ref = 6.7 is not in the cited row “Team AI” nor its SE row
- **warn** `estimates[est_E11_T3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': 'Feasibility', 'column': 'β', 'row': 'GenAI × Team', 'page': 6}
- **warn** `estimates[est_E14_T2]` number_not_in_source_row: mean_ref = 4.2 is not in the cited row “Individual AI” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 6 of 6
- estimands: 22 in both runs, 0 only here, 0 only in r2
- estimates: 24 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 32 agree, 1 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.unit_of_analysis`: 'individual' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: 3 readings, no majority: () (1), ('productivity',) (1), ('substitute_complement',) (1)
